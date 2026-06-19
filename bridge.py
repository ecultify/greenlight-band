"""bridge.py - mirror a Band chat room's live activity into the GreenLight dashboard.

METHOD CHOSEN: REST polling (not streaming). Verified against band-sdk 1.0.0 in this .venv.
  Auth/read via band.client.rest.RestClient(api_key=..., base_url="https://app.band.ai"):
    rooms   = rc.agent_api_chats.list_agent_chats(...).data        (.id .title .updated_at)
    history = rc.agent_api_messages.list_agent_messages(chat_id, status="all", ...).data
              (.id .content .sender_id .sender_name .sender_type .inserted_at)
  A room-level streaming path also exists and is real, not unclear:
  band.client.streaming.WebSocketClient.join_chat_room_channel(room_id, on_message_created).
  REST polling every 2s was chosen because it sidesteps Band's @mention routing (a passive
  watcher still sees all messages), it is read-only so it does NOT consume the agents' own
  message queue, and room discovery needs REST regardless. No em dashes are used anywhere.

OBSERVED MESSAGE REALITY (calibrated against the live rooms, not assumed):
  The planner emits no "CASE OPENED" line; the case id is in the "CASE: CL-..." line of each
  HANDOFF block, so a case is opened from that using the human's quoted creative. There is no
  recruit message either: Band adds the SEBI specialist as a participant out-of-band, so a
  RECRUIT event is synthesized the first time that agent speaks. Agents appear as @[[uuid]];
  the four agent UUIDs live in agent_config.yaml, so senders/targets resolve reliably.
"""

import os, re, sys, json, time, urllib.request, urllib.error
import yaml
from dotenv import load_dotenv
from band.client.rest import RestClient
from openai import OpenAI

load_dotenv()
DASHBOARD_URL = os.environ.get("DASHBOARD_URL", "http://localhost:3000").rstrip("/")
INGEST_TOKEN = os.environ.get("INGEST_TOKEN", "changeme")
REST_BASE = "https://app.band.ai"
POLL_SECONDS = 2
# AI/ML API is where the bridge produces the authoritative SEBI-AD ruling, so the SEBI
# review is genuinely served by AI/ML API and not by a Band agent.
AIML_BASE_URL = "https://api.aimlapi.com/v1"
AIML_MODEL = "claude-opus-4-8"
SEBI_SOURCE = "AI/ML SEBI reviewer"
# Used only if rulebooks/SEBI-AD.md cannot be read.
SEBI_AD_FALLBACK = """SEBI-AD-03  Market-linked products must carry the standard risk disclaimer that investments are subject to market risks.
SEBI-AD-05  Past performance must not be presented as indicative or a guarantee of future returns.
SEBI-AD-07  Assured, guaranteed, or fixed return language for market-linked products is prohibited.
SEBI-AD-10  Any return figure must state assumptions, period, and whether it is pre or post fees and tax."""

# key in agent_config.yaml -> (dashboard handle, role, framework)
AGENT_META = {
    "planner": ("@98abrai/planner", "Case Desk", "Claude SDK"),
    "executor": ("@98abrai/analyst", "Claims Analyst", "Claude SDK"),
    "reviewer": ("@98abrai/compliance-reviewer", "Compliance Reviewer", "Claude SDK"),
    "sebi": ("@98abrai/sebi-specialist", "SEBI-AD Specialist", "LangGraph + AI/ML API"),
}
CFG = yaml.safe_load(open(os.path.join(os.path.dirname(__file__), "agent_config.yaml")))
KEY_BY_ID = {CFG[k]["agent_id"]: k for k in AGENT_META if k in CFG}

CASE_RE = re.compile(r"CL-\d{4}-\d{3}")
RULE_RE = re.compile(r"\b(?:RBI-FPC|ASCI-FIN|SEBI-AD|RBI-KYC)-\d+\b")
QUOTE_RE = re.compile(r'"([^"]{15,})"')
CLAIM_RE = re.compile(r"\bC\d+\b")
UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
SEV_WORDS = ["Critical", "Risk", "Gap", "Suggestion", "Compliant"]
# Agents emit machine-read JSON in fenced blocks tagged case or findings; capture the object.
BLOCK_RE = re.compile(r"```(?:case|findings)\s*(\{.*?\})\s*```", re.DOTALL)


def build_agents(recruited_sebi):
    out = []
    for key, (handle, role, fw) in AGENT_META.items():
        out.append({"handle": handle, "role": role, "framework": fw,
                    "recruited": key == "sebi" and recruited_sebi})
    return out


def classify(text):
    t = (text or "").lower()
    inv = any(k in t for k in ("invest", "deposit", "saving", "return", "wealth", "mutual", "fund"))
    lend = any(k in t for k in ("loan", "lending", "credit", "emi"))
    if inv and lend:
        return "mixed", ["RBI-FPC", "ASCI-FIN", "SEBI-AD"]
    if inv:
        return "investment", ["SEBI-AD", "ASCI-FIN"]
    if lend:
        return "lending", ["RBI-FPC", "ASCI-FIN"]
    return "mixed", ["RBI-FPC", "ASCI-FIN", "SEBI-AD"]


def resolve_token(token):
    m = UUID_RE.search(token or "")
    if m and m.group(0) in KEY_BY_ID:
        return AGENT_META[KEY_BY_ID[m.group(0)]][0]
    low = (token or "").lower()
    for key, (handle, _r, _f) in AGENT_META.items():
        if key in low or handle.split("/")[-1] in low:
            return handle
    return token if token.startswith("@") else "@" + token.strip().strip("@")


def resolve_sender(msg):
    if (getattr(msg, "sender_type", "") or "").lower() == "user":
        first = (getattr(msg, "sender_name", "") or "human").split()
        return ("@" + (first[0].lower() if first else "human"), "Human")
    key = KEY_BY_ID.get(getattr(msg, "sender_id", None))
    if key:
        h, role, _ = AGENT_META[key]
        return h, role
    return "@" + (getattr(msg, "sender_name", "") or "agent"), "Agent"


def summarize(content):
    lines = [l.strip() for l in content.splitlines() if l.strip()]
    for pref in ("DONE:", "SUMMARY:", "VERDICT:", "NEXT:", "FINDINGS:"):
        for l in lines:
            if l.upper().startswith(pref):
                return l[:180]
    for l in lines:
        u = l.upper()
        if u == "HANDOFF" or l.startswith(("@", "TO:", "CASE:", "FILES:", "RISKS:")):
            continue
        return l[:180]
    return (lines[0][:180] if lines else "")


def extract_blocks(content):
    """Return the parsed JSON dicts from every case or findings block in content.

    Blocks that are not valid JSON are silently skipped so a malformed block from
    one agent never blocks the rest.
    """
    out = []
    for raw in BLOCK_RE.findall(content or ""):
        try:
            obj = json.loads(raw)
        except Exception:
            continue
        if isinstance(obj, dict):
            out.append(obj)
    return out


def apply_block(case, block):
    """Merge one parsed case/findings block into the case state. Returns True if changed."""
    changed = False

    verdict = block.get("verdict")
    if verdict in ("RETURNED", "CLEARED", "IN_REVIEW") and verdict != case.get("verdict"):
        case["verdict"] = verdict
        changed = True

    ptype = block.get("productType")
    if ptype and ptype != case.get("productType"):
        case["productType"] = ptype
        changed = True

    for c in block.get("claims") or []:
        cid = c.get("id")
        if not cid or any(existing["id"] == cid for existing in case["claims"]):
            continue
        case["claims"].append({"id": cid, "phrase": str(c.get("phrase", ""))[:120],
                               "type": c.get("type", ""), "sebiFlag": bool(c.get("sebiFlag"))})
        changed = True

    seen = set()
    for f in case["findings"]:
        seen.add((f.get("claimId"), tuple(sorted(f.get("ruleIds") or []))))
    for f in block.get("findings") or []:
        rids = sorted(set(f.get("ruleIds") or []))
        key = (f.get("claimId"), tuple(rids))
        if key in seen:
            continue
        seen.add(key)
        case["findings"].append({"claimId": f.get("claimId"),
                                 "severity": f.get("severity") or "Risk",
                                 "ruleIds": rids,
                                 "note": str(f.get("note", ""))[:240]})
        for r in rids:
            fam = r.rsplit("-", 1)[0]
            if fam and fam not in case["rulebooks"]:
                case["rulebooks"].append(fam)
        changed = True

    case["criticalCount"] = sum(1 for f in case["findings"] if f.get("severity") == "Critical")
    return changed


def load_sebi_rulebook():
    """Return the SEBI-AD rule text from rulebooks/SEBI-AD.md, or the hardcoded fallback."""
    path = os.path.join(os.path.dirname(__file__), "rulebooks", "SEBI-AD.md")
    try:
        with open(path) as fh:
            text = fh.read().strip()
        if text:
            return text
    except Exception:
        pass
    return SEBI_AD_FALLBACK


def sebi_rule(case):
    """Produce the SEBI-AD ruling for a case via AI/ML API. Returns a findings list or None.

    The ruling is genuinely served by AI/ML API (model claude-opus-4-8 at api.aimlapi.com),
    not by a Band agent. Uses case claims when present, otherwise asks the model to identify
    candidate claims from the creative itself. Never crashes: on any API or parse failure it
    logs and returns None.
    """
    creative = case.get("creative", "") or ""
    claims = case.get("claims") or []
    if claims:
        claims_text = "\n".join(f'{c.get("id", "?")}: "{c.get("phrase", "")}"' for c in claims)
    else:
        claims_text = "(no pre-extracted claims; identify the candidate claims from the creative yourself)"

    rulebook = load_sebi_rulebook()
    system = (
        "You are a SEBI-AD compliance reviewer for Indian investment advertising. You rule "
        "investment, deposit, savings, and returns claims against the SEBI advertisement code "
        "below. This is a workflow product, not legal advice. Never use em dashes.\n\n"
        "SEBI-AD rulebook (authoritative for your rulings):\n" + rulebook + "\n\n"
        "Deposit-solicitation escalation: if the creative solicits public deposits (for example "
        '"deposit" or "park your savings") with no banking, NBFC-D, or SEBI registration '
        "evidenced, raise a Critical finding for possible unlicensed deposit-taking.\n"
        "Severity guidance: assured, guaranteed, or fixed returns and capital-safety guarantees "
        "are Critical; a return figure with no stated period is Critical; a named investment or "
        "wealth plan with no SEBI registration reference is Critical."
    )
    user = (
        "Creative under review:\n" + creative + "\n\n"
        "Claims to rule:\n" + claims_text + "\n\n"
        "Return ONLY a JSON object of this exact shape and nothing else, no prose, no fences:\n"
        '{"findings":[{"claimId":"C1","phrase":"...",'
        '"severity":"Critical|Risk|Gap|Suggestion|Compliant",'
        '"ruleIds":["SEBI-AD-07"],"note":"one plain sentence, no markdown, no pipes"}]}'
    )

    try:
        client = OpenAI(api_key=os.environ["AIML_API_KEY"], base_url=AIML_BASE_URL)
        resp = client.chat.completions.create(
            model=AIML_MODEL,
            messages=[{"role": "system", "content": system},
                      {"role": "user", "content": user}],
        )
        raw = (resp.choices[0].message.content or "").strip()
    except Exception as e:
        print(f"[aiml] SEBI ruling via {AIML_MODEL} at api.aimlapi.com -> ERROR {e}")
        return None

    text = raw
    if text.startswith("```"):
        text = re.sub(r"^```[a-zA-Z]*\s*", "", text)
        text = re.sub(r"\s*```$", "", text).strip()
    try:
        data = json.loads(text)
    except Exception:
        m = re.search(r"\{.*\}", text, re.DOTALL)
        if not m:
            print(f"[aiml] SEBI ruling via {AIML_MODEL} at api.aimlapi.com -> JSON parse failed, no object found")
            return None
        try:
            data = json.loads(m.group(0))
        except Exception as e:
            print(f"[aiml] SEBI ruling via {AIML_MODEL} at api.aimlapi.com -> JSON parse failed: {e}")
            return None

    findings = data.get("findings", []) if isinstance(data, dict) else []
    print(f"[aiml] SEBI ruling via {AIML_MODEL} at api.aimlapi.com -> HTTP ok, {len(findings)} findings")
    return findings


def merge_sebi_findings(case, findings):
    """Merge authoritative AI/ML SEBI findings into the case and recompute criticalCount.

    AI/ML findings win on conflict: any prior SEBI-AD finding for a claim the AI/ML reviewer
    ruled that did not come from the AI/ML reviewer is dropped first. The remaining merge uses
    the same dedup-by-(claimId, sorted ruleIds) logic as apply_block. Merged findings are
    tagged with source so the dashboard can see they came from the AI/ML SEBI reviewer.
    """
    incoming_claims = {f.get("claimId") for f in findings}
    case["findings"] = [
        f for f in case["findings"]
        if not (f.get("claimId") in incoming_claims
                and f.get("source") != SEBI_SOURCE
                and any(str(r).startswith("SEBI-AD") for r in (f.get("ruleIds") or [])))
    ]
    seen = {(f.get("claimId"), tuple(sorted(f.get("ruleIds") or []))) for f in case["findings"]}
    for f in findings:
        rids = sorted(set(f.get("ruleIds") or []))
        key = (f.get("claimId"), tuple(rids))
        if key in seen:
            continue
        seen.add(key)
        case["findings"].append({"claimId": f.get("claimId"),
                                 "severity": f.get("severity") or "Risk",
                                 "ruleIds": rids,
                                 "note": str(f.get("note", ""))[:240],
                                 "source": SEBI_SOURCE})
        for r in rids:
            fam = r.rsplit("-", 1)[0]
            if fam and fam not in case["rulebooks"]:
                case["rulebooks"].append(fam)
    case["criticalCount"] = sum(1 for f in case["findings"] if f.get("severity") == "Critical")


def run_sebi_ruling(case, sebi_ruled):
    """Run the AI/ML SEBI ruling once per case, merge findings, and POST the updated case."""
    cid = case["caseId"]
    if cid in sebi_ruled:
        return
    findings = sebi_rule(case)
    if not findings:
        return  # not marked done, so a transient failure can retry on a later poll
    sebi_ruled.add(cid)
    merge_sebi_findings(case, findings)
    post_case(case)


def post_case(case):
    body = json.dumps({k: v for k, v in case.items() if not k.startswith("_")}).encode()
    req = urllib.request.Request(f"{DASHBOARD_URL}/api/cases", data=body, method="POST",
                                 headers={"Content-Type": "application/json", "x-ingest-token": INGEST_TOKEN})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"[POST] {case['caseId']} verdict={case['verdict']} criticals={case['criticalCount']} -> {r.status}")
    except urllib.error.HTTPError as e:
        print(f"[POST] {case['caseId']} -> HTTP {e.code} {e.read().decode()[:140]}")
    except Exception as e:
        print(f"[POST] {case['caseId']} -> ERROR {e}")


def iso(value):
    return value.isoformat() if hasattr(value, "isoformat") else str(value)


def handle_message(msg, cases, current, last_creative, seen_findings, recruited):
    """Parse one message into structured case state. Returns affected caseId or None."""
    content = getattr(msg, "content", "") or ""
    low = content.lower()
    planner_handle = AGENT_META["planner"][0]
    sebi_handle = AGENT_META["sebi"][0]
    sender_handle, sender_role = resolve_sender(msg)
    sender_is_sebi = KEY_BY_ID.get(getattr(msg, "sender_id", None)) == "sebi"
    ts = iso(getattr(msg, "inserted_at", ""))

    qm = QUOTE_RE.search(content)
    if sender_role == "Human" and qm:
        last_creative[0] = qm.group(1)

    # A case id is declared by the HANDOFF "CASE:" line (planner emits no CASE OPENED text).
    case_line = re.search(r"(?mi)^\s*CASE:\s*(CL-\d{4}-\d{3})", content)
    any_cid = CASE_RE.search(content)
    decl_cid = case_line.group(1) if case_line else (
        any_cid.group(0) if ("case opened" in low and any_cid) else None)

    changed = False
    if decl_cid and decl_cid not in cases:
        creative = last_creative[0] or (qm.group(1) if qm else "(creative not captured)")
        ptype, rb = classify(creative)
        cases[decl_cid] = {"caseId": decl_cid, "createdAt": ts, "creative": creative,
                           "productType": ptype, "rulebooks": rb, "verdict": "IN_REVIEW",
                           "criticalCount": 0, "agents": build_agents(False),
                           "timeline": [{"ts": ts, "type": "OPEN", "from": planner_handle,
                                         "to": None,
                                         "summary": f"Case opened for clearance. Rulebooks: {', '.join(rb)}."}],
                           "claims": [], "findings": [], "humanSignoff": None}
        seen_findings[decl_cid] = set()
        print(f"[event] {decl_cid} OPEN creative=\"{creative[:60]}...\"")
        changed = True

    cid = decl_cid
    if not cid:
        cid = any_cid.group(0) if (any_cid and any_cid.group(0) in cases) else current[0]
    if not cid or cid not in cases:
        return None
    current[0] = cid
    case = cases[cid]

    # Recruitment: the SEBI specialist is added out-of-band, so its first message in the
    # case is the recruit signal. Synthesize the RECRUIT event once.
    if not recruited.get(cid) and (sender_is_sebi or
            ("sebi" in low and any(w in low for w in ("recruit", "add", "participant")))):
        recruited[cid] = True
        case["agents"] = build_agents(True)
        case["timeline"].append({"ts": ts, "type": "RECRUIT", "from": planner_handle,
                                  "to": sebi_handle,
                                  "summary": "Specialist recruited into room for investment and returns claims."})
        print(f"[event] {cid} RECRUIT to={sebi_handle}")
        changed = True

    to_match = re.search(r"TO:\s*(@?\S+)", content)
    to_handle = resolve_token(to_match.group(1)) if to_match else None
    verdict_val = "RETURNED" if "RETURNED" in content else ("CLEARED" if "CLEARED" in content else None)
    is_verdict_event = "VERDICT" in content.upper() or (verdict_val and verdict_val != case["verdict"])
    if verdict_val:
        case["verdict"] = verdict_val
    summary = summarize(content)

    event = None
    if is_verdict_event:
        event = ("VERDICT", sender_handle, to_handle, summary or "Verdict issued.")
    elif "HANDOFF" in content:
        event = ("HANDOFF", sender_handle, to_handle, summary or "Handoff.")

    if event:
        case["timeline"].append({"ts": ts, "type": event[0], "from": event[1],
                                 "to": event[2], "summary": event[3]})
        print(f"[event] {cid} {event[0]} from={event[1]} to={event[2]} :: {event[3][:80]}")
        changed = True
    for block in extract_blocks(content):
        apply_block(case, block)
        changed = True
    return cid if changed else None


def pick_room(rc, argv_room):
    rooms = rc.agent_api_chats.list_agent_chats(page_size=50).data or []
    print("[band] rooms available:")
    for r in rooms:
        print(f"  {r.id}  {getattr(r, 'title', '') or '(untitled)'}  updated={iso(getattr(r, 'updated_at', ''))}")
    if argv_room:
        return argv_room
    if not rooms:
        raise SystemExit("[band] no rooms found. Pass a room id as argv[1].")
    return sorted(rooms, key=lambda r: iso(getattr(r, "updated_at", "")))[-1].id


def main():
    argv_room = sys.argv[1] if len(sys.argv) > 1 else None
    planner_id = CFG["planner"]["agent_id"]
    rc = RestClient(api_key=CFG["planner"]["api_key"], base_url=REST_BASE)
    try:
        rc.agent_api_identity.get_agent_me()
        print(f"[band] connected as planner agent_id={planner_id}")
    except Exception as e:
        print(f"[band] auth check warning: {e}")
    room = pick_room(rc, argv_room)
    print(f"[band] watching room {room}")
    print(f"[band] posting to {DASHBOARD_URL}/api/cases")

    seen, cases, current, last_creative, seen_findings, recruited = set(), {}, [None], [None], {}, {}
    sebi_ruled = set()
    while True:
        try:
            msgs = rc.agent_api_messages.list_agent_messages(room, status="all", page_size=100).data or []
            for m in sorted(msgs, key=lambda x: iso(getattr(x, "inserted_at", ""))):
                if m.id in seen:
                    continue
                seen.add(m.id)
                try:
                    cid = handle_message(m, cases, current, last_creative, seen_findings, recruited)
                    if cid:
                        post_case(cases[cid])
                        # Once the SEBI specialist is recruited or a verdict is in, the bridge
                        # produces the authoritative SEBI ruling via AI/ML API, once per case.
                        case = cases[cid]
                        if recruited.get(cid) or case["verdict"] in ("RETURNED", "CLEARED"):
                            run_sebi_ruling(case, sebi_ruled)
                except Exception as e:
                    print(f"[parse-skip] message {getattr(m, 'id', '?')}: {e}")
            time.sleep(POLL_SECONDS)
        except KeyboardInterrupt:
            print("\n[band] stopped.")
            return
        except Exception as e:
            print(f"[reconnect] poll error: {e}. Retrying in {POLL_SECONDS}s.")
            time.sleep(POLL_SECONDS)
            try:
                rc = RestClient(api_key=CFG["planner"]["api_key"], base_url=REST_BASE)
            except Exception as re_err:
                print(f"[reconnect] client rebuild failed: {re_err}")


if __name__ == "__main__":
    main()
