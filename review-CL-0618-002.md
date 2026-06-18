# Compliance Review — CL-0618-002

**Reviewer:** Compliance Reviewer
**Date:** 2026-06-18
**Case:** CL-0618-002
**Creative:** Acme Finance Ltd Personal Loan Ad
**Rulebooks applied:** RBI-FPC, ASCI-FIN
**Scope:** 10 claims (C1–C10). SEBI-AD confirmed not in scope by Planner — all claims are lending and advertising claims.

---

## VERDICT: RETURNED

One Critical finding (C7) blocks clearance. Two Risk findings (C4/C5, C6) and one mandatory disclosure Gap (C10) must also be resolved before resubmission. No finding requires SEBI specialist referral.

---

## Findings by Claim

### C1 — "Personal loans up to Rs 5 lakh"
- **Verdict:** PASS
- Factual product description. No rule violated.

---

### C2 — "from Acme Finance Ltd (NBFC)"
- **Verdict:** PASS
- **Rule checked:** RBI-FPC-15
- Legal entity name and NBFC status are stated. Compliant.

---

### C3 — "Quick digital application"
- **Verdict:** PASS
- "Quick" is a general qualifier, not a superlative. ASCI-FIN-04 does not apply. "Digital" is a process description, not a comparative against competitors. ASCI-FIN-09 does not apply.

---

### C4 + C5 — "indicative disbursal in 10 minutes" / "for pre-approved customers"
- **Verdict:** FAIL
- **Category:** Risk
- **Rules:** ASCI-FIN-11, ASCI-FIN-06
- **Finding:** The 10-minute disbursal claim is headline copy. ASCI-FIN-11 requires conditions of conditional offers to be stated clearly in the same creative. "For pre-approved customers" is a material condition that scopes the entire headline promise. If this condition is visually subordinate to "10 minutes," the creative misleads a general audience about typical disbursal speed.

  Additionally, the scope of "pre-approved" is undefined. Consumers cannot determine whether they qualify. The unspecified pre-approved population size is a material omission under ASCI-FIN-06 — a reasonable consumer cannot assess the probability that the headline time applies to them.

  The "indicative" qualifier on C4 is noted and is appropriate, but it does not cure the prominence and scope failures on the condition.

- **Fix required:** Place "for pre-approved customers" at the same visual prominence as "10 minutes" — adjacent, same font weight, not in fine print. Alternatively, revise to a clearly qualified single statement (e.g., "indicative disbursal in 10 minutes for pre-approved customers, subject to KYC and credit assessment"). Do not promote the 10-minute figure in isolation.

---

### C6 — "Interest from 14% p.a."
- **Verdict:** FAIL
- **Category:** Risk
- **Rule:** ASCI-FIN-06
- **Finding:** The rate floor (14% p.a.) is stated but no upper bound on the interest rate range is disclosed. A consumer reading "from 14% p.a." cannot determine their maximum interest cost. The omission of the rate ceiling is a material omission about cost under ASCI-FIN-06.

  Note: RBI-FPC-08 is satisfied — the rate is stated as an annualized figure. The violation is the missing range ceiling, not the annualization format.

- **Fix required:** State the full interest rate range alongside the floor (e.g., "14%–XX% p.a." where XX is the actual ceiling). "From 14% p.a." alone is insufficient.

---

### C7 — "(APR 14.6%)"
- **Verdict:** FAIL
- **Category:** Critical
- **Rules:** RBI-FPC-08, ASCI-FIN-06
- **Finding:** The APR arithmetic is materially misleading. The full cost to the borrower is: 14% p.a. interest plus 2% processing fee plus 18% GST on the processing fee (0.36%), totalling a 2.36% upfront charge on the principal.

  The effective APR depends on loan tenure. Working backwards from the stated 14.6%, the 0.6% contribution from upfront fees implies a tenure of approximately 4 years (2.36% / 0.6% per year). The creative does not state this tenure.

  At shorter tenures the APR is materially higher:
  - 1-year loan: APR approximately 16.4% (14% + 2.36%)
  - 2-year loan: APR approximately 15.2% (14% + 1.18%)
  - 3-year loan: APR approximately 14.8% (14% + 0.79%)

  A borrower taking a 1-year or 2-year loan who sees "APR 14.6%" will be significantly misled about their true cost of credit. RBI-FPC-08 requires the APR to be stated accurately. A single APR figure presented without the tenure it applies to is not an accurate annualized disclosure — it is an understatement for most borrowers.

  Compounding this: since C6 states "from 14% p.a." (rates can be higher), the APR of 14.6% is also only the minimum-rate-scenario APR. Borrowers charged above 14% will face a higher APR than stated. The creative presents one APR figure that is accurate for neither the majority of loan tenures nor for borrowers not offered the minimum rate.

- **Fix required:**
  1. State the representative loan tenure for which 14.6% APR is calculated (e.g., "APR 14.6% for a 4-year loan at minimum rate").
  2. Disclose that APR varies by tenure and applicable interest rate.
  3. Confirm and document whether GST on the processing fee is included in the APR calculation; if it is excluded, the stated APR is understated and must be recalculated.
  4. Alongside the interest rate range (see C6 fix), state the corresponding APR range.

---

### C8 — "processing fee 2% plus GST"
- **Verdict:** PASS
- **Rule checked:** RBI-FPC-09
- Processing fee explicitly disclosed in the creative. Compliant. GST applicability noted. The APR implications of this fee are addressed under C7.

---

### C9 — "Approval is subject to KYC and credit assessment"
- **Verdict:** PASS
- **Rules checked:** RBI-FPC-12, RBI-KYC-02
- Affirmative disclosure. No guaranteed or assured approval claim. KYC and credit assessment conditions explicitly stated. Compliant.

---

### C10 — "T&C apply"
- **Verdict:** FAIL
- **Category:** Gap (mandatory disclosure)
- **Rules:** ASCI-FIN-06, ASCI-FIN-11
- **Finding:** "T&C apply" references governing conditions but provides no means of accessing them. No URL, QR code, short code, or document reference is present. A consumer cannot read the terms from the creative.

  ASCI-FIN-11 requires conditions of conditional offers to be stated clearly in the same creative. ASCI-FIN-06 prohibits material omissions that would mislead about cost, risk, or eligibility. The governing terms directly affect cost, eligibility, and risk — their inaccessibility in the creative is a material omission.

- **Fix required:** Add a working URL or QR code linking to the full terms and conditions. "T&C apply" alone does not satisfy disclosure obligations.

---

## Summary Table

| ID | Phrase | Verdict | Category | Rule(s) |
|----|--------|---------|----------|---------|
| C1 | "Personal loans up to Rs 5 lakh" | PASS | — | — |
| C2 | "from Acme Finance Ltd (NBFC)" | PASS | — | RBI-FPC-15 (compliant) |
| C3 | "Quick digital application" | PASS | — | — |
| C4+C5 | "indicative disbursal in 10 minutes" / "for pre-approved customers" | FAIL | Risk | ASCI-FIN-11, ASCI-FIN-06 |
| C6 | "Interest from 14% p.a." | FAIL | Risk | ASCI-FIN-06 |
| C7 | "(APR 14.6%)" | FAIL | Critical | RBI-FPC-08, ASCI-FIN-06 |
| C8 | "processing fee 2% plus GST" | PASS | — | RBI-FPC-09 (compliant) |
| C9 | "Approval is subject to KYC and credit assessment" | PASS | — | RBI-FPC-12, RBI-KYC-02 (compliant) |
| C10 | "T&C apply" | FAIL | Gap | ASCI-FIN-06, ASCI-FIN-11 |

**Critical: 1 (C7)**
**Risk: 2 (C4/C5, C6)**
**Gap (mandatory disclosure): 1 (C10)**
**Pass: 6 (C1, C2, C3, C8, C9, and partial pass on C4 phrase)**

---

## Required Fixes Before Resubmission

1. **C7 (Critical) — APR misstatement / RBI-FPC-08, ASCI-FIN-06:** Restate the APR with the loan tenure it applies to. Disclose APR varies by tenure and rate. Confirm GST on processing fee is included in the APR basis. Add the full APR range alongside the rate range required for C6.

2. **C6 (Risk) — Rate ceiling absent / ASCI-FIN-06:** Disclose the maximum interest rate alongside the 14% floor. "From 14% p.a." must become a stated range.

3. **C4/C5 (Risk) — Prominence failure on conditional / ASCI-FIN-11, ASCI-FIN-06:** Place "for pre-approved customers" at the same visual prominence as "indicative disbursal in 10 minutes." The eligibility condition may not be subordinate to the headline performance claim.

4. **C10 (Gap) — Terms inaccessible / ASCI-FIN-06, ASCI-FIN-11:** Add a URL or QR code giving consumers direct access to the full terms and conditions. "T&C apply" without an access path does not satisfy disclosure obligations.

---

*This review is a workflow product, not legal advice. Rule citations reference the sanitized rulebook versions in the workspace.*
