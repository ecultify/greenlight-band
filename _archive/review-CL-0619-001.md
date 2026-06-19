# Compliance Review — CL-0619-001

**Reviewer:** Compliance Reviewer  
**Date:** 2026-06-19  
**Creative:** "Personal loans from Acme Finance Ltd (NBFC). Interest rate range 14% to 24% p.a. on reducing balance, depending on profile and tenure. Representative example: Rs 1,00,000 for 12 months at 14% p.a., processing fee 2% plus GST, total APR 16.4%, total repayable Rs 1,09,200. Approval subject to KYC and credit assessment. Full terms at acmefinance.in/terms."  
**Rulebooks applied:** RBI-FPC.md, ASCI-FIN.md  
**SEBI-AD:** Not triggered — no investment, deposit, or return claims present  
**Scope:** All lending and advertising claims (C1–C11, G1–G6)

---

## Verdict

**RETURNED**

Two Critical findings block clearance. C8 (APR 16.4%) and C9 (total repayable Rs 1,09,200) carry an unresolved arithmetic discrepancy: the stated total repayable of Rs 1,09,200 does not reconcile with an independent reducing-balance calculation yielding approximately Rs 1,10,108, a gap of Rs 908. Until Acme Finance supplies the actual EMI schedule and full fee itemisation, neither the APR nor the total repayable can be certified accurate. Three Gap findings also require remediation before resubmission.

**Required before resubmission:**
1. Acme Finance to provide EMI schedule and fee itemisation to resolve C8 and C9
2. Add co-located disclaimer to representative example (G2)
3. Itemise APR components (G5)
4. Specify GST rate on processing fee (G6)
5. Confirm prepayment/foreclosure charge coverage at terms URL (G3 Risk)

---

## Findings

### CRITICAL

**C8 — "total APR 16.4%"**  
Rules: RBI-FPC-08, ASCI-FIN-06  
The APR of 16.4% cannot be independently verified. An independent reducing-balance calculation for Rs 1,00,000 at 14% p.a. over 12 months yields total interest of approximately Rs 7,748 (EMI approx Rs 8,979/month x 12 = Rs 1,07,748 total repaid), plus processing fee Rs 2,000 plus GST at 18% = Rs 2,360, totalling approximately Rs 1,10,108. That implies an effective APR higher than 16.4%. RBI-FPC-08 requires the annualised rate to be accurate. ASCI-FIN-06 prohibits material omissions or misstatements that mislead a reasonable consumer about cost. The discrepancy of approximately Rs 908 is material on a Rs 1,00,000 loan. APR cannot be cleared until Acme Finance supplies the EMI schedule and APR calculation methodology.  
**Action required: Acme Finance to provide EMI schedule, fee itemisation, and APR calculation basis.**

---

**C9 — "total repayable Rs 1,09,200"**  
Rules: ASCI-FIN-06, RBI-FPC-08  
The stated total repayable of Rs 1,09,200 is arithmetically inconsistent with the stated terms (Rs 1,00,000 principal, 14% p.a. reducing balance, 12 months, 2% processing fee plus GST at 18%). Independent calculation yields approximately Rs 1,10,108. Understating the total repayable by approximately Rs 908 understates the consumer's actual cost burden. This is a material omission under ASCI-FIN-06 and inconsistent with accurate APR disclosure under RBI-FPC-08.  
**Action required: Acme Finance to provide EMI schedule and reconcile total repayable figure.**

---

### RISK

**G3 — Prepayment and foreclosure charges absent from creative**  
Rule: RBI-FPC-09  
RBI-FPC-09 requires processing fees, prepayment charges, and other material costs to be disclosed in the creative or via a clearly linked schedule. The creative discloses the processing fee but makes no reference to prepayment or foreclosure charges, which are material to a consumer evaluating a 12-month personal loan. The terms URL (acmefinance.in/terms) may contain this disclosure and would satisfy the "clearly linked schedule" limb of RBI-FPC-09, but the URL content is unverified at the time of this review. If prepayment or foreclosure charges exist and are absent from both the creative and the terms URL, this escalates to Critical.  
**Action required: Confirm that prepayment and foreclosure charge schedule is accessible at the terms URL, or add disclosure to the creative.**

**C11 — "Full terms at acmefinance.in/terms"**  
Rule: RBI-FPC-09  
A terms URL is present, satisfying the "clearly linked schedule" requirement of RBI-FPC-09 in form. However, the accessibility, currency, and completeness of the content at that URL cannot be verified from the creative alone. If the URL is broken, out of date, or materially incomplete, the linked-schedule limb of RBI-FPC-09 is not met.  
**Action required: Confirm URL is live, accessible, and contains current full terms including fee schedules and prepayment charges.**

---

### GAP

**G2 — Representative example uses floor rate without co-located disclaimer**  
Rules: ASCI-FIN-06, ASCI-FIN-11  
The representative example is built on 14% p.a., the floor of the advertised range (14%–24%). The general qualifier "depending on profile and tenure" appears earlier in the creative but is not co-located with the example. A reasonable consumer reading the example is likely to anchor on 14% as a typical or achievable rate. ASCI-FIN-06 prohibits material omissions that mislead on eligibility or cost. ASCI-FIN-11 requires conditions of conditional offers to be stated clearly in the same creative. The example must carry an explicit co-located note that 14% p.a. is the minimum rate and that actual rates vary by applicant profile.  
**Action required: Add co-located disclaimer to the representative example stating 14% p.a. is the minimum rate; individual rates will vary.**

**G5 — APR components not itemised**  
Rule: ASCI-FIN-06  
The creative states a total APR of 16.4% but does not itemise which cost components are included (interest, processing fee, GST, any other charges). A reasonable consumer cannot determine whether all material costs are captured or whether additional charges apply. This is a material omission under ASCI-FIN-06 regarding cost. It also compounds the C8 Critical finding: without itemisation, the APR calculation cannot be independently verified.  
**Action required: Itemise APR components in the creative or in a prominently linked schedule.**

**G6 — GST rate not specified; effective processing fee indeterminate**  
Rule: ASCI-FIN-06  
The creative states "processing fee 2% plus GST" without specifying the applicable GST rate. A consumer cannot calculate the effective fee. On Rs 1,00,000, the difference between 2% (Rs 2,000) and 2% plus 18% GST (Rs 2,360) is Rs 360 — material at this loan size. ASCI-FIN-06 prohibits material omissions on cost. The GST rate must be stated explicitly (e.g., "2% plus GST at 18%") or the all-in fee quantum must be disclosed.  
**Action required: Specify the applicable GST rate alongside the processing fee percentage.**

---

### SUGGESTION

**G1 — NBFC registration number absent from creative**  
Rule: RBI-FPC-15 (best practice)  
RBI-FPC-15 requires the legal name of the NBFC to appear. "Acme Finance Ltd (NBFC)" satisfies this requirement. No rule in the applicable rulebook explicitly mandates the RBI registration number in advertising creative. Including the registration number is industry best practice and aids consumer verification.  
**Action: Optional but recommended.**

**G4 — No grievance redressal mechanism referenced**  
Rule: General RBI fair practice principles (no specific rule ID in provided rulebook)  
No rule in the sanitized rulebook explicitly mandates a grievance contact in advertising creative. Recommending inclusion as best practice — a grievance officer contact or RBI Sachet portal reference on the terms page is standard for NBFC advertising.  
**Action: Optional but recommended.**

---

## Claim and Gap Disposition Table

| ID | Phrase / Gap | Disposition | Rules Cited |
|----|-------------|-------------|-------------|
| C1 | "Acme Finance Ltd (NBFC)" | Compliant | RBI-FPC-15 met — legal name present |
| C2 | "Personal loans" | Compliant | Product correctly classified |
| C3 | "Interest rate range 14% to 24% p.a." | Compliant | RBI-FPC-08 met — annualised rate stated |
| C4 | "on reducing balance" | Compliant | Methodology disclosed |
| C5 | "depending on profile and tenure" | Compliant | Variability qualifier present |
| C6 | "Representative example: Rs 1,00,000 for 12 months at 14% p.a." | Partial — see G2 Gap | Floor rate used without co-located disclaimer (ASCI-FIN-06, ASCI-FIN-11) |
| C7 | "processing fee 2% plus GST" | Partial — see G6 Gap | Fee % disclosed; GST rate absent, total fee indeterminate (ASCI-FIN-06, RBI-FPC-09) |
| C8 | "total APR 16.4%" | CRITICAL | Arithmetic accuracy unconfirmed — discrepancy present (RBI-FPC-08, ASCI-FIN-06) |
| C9 | "total repayable Rs 1,09,200" | CRITICAL | Rs 1,09,200 stated vs ~Rs 1,10,108 calculated (ASCI-FIN-06, RBI-FPC-08) |
| C10 | "Approval subject to KYC and credit assessment" | Compliant | RBI-FPC-12 met, RBI-KYC-02 met |
| C11 | "Full terms at acmefinance.in/terms" | Risk | URL present; content accessibility unverified (RBI-FPC-09) |
| G1 | NBFC registration number absent | Suggestion | RBI-FPC-15 met on legal name; registration number best practice |
| G2 | Floor rate example without co-located disclaimer | Gap | ASCI-FIN-06, ASCI-FIN-11 |
| G3 | Prepayment/foreclosure charges absent | Risk | RBI-FPC-09 — may be covered by URL; unverified |
| G4 | No grievance redressal contact | Suggestion | No specific rule in provided rulebook |
| G5 | APR components not itemised | Gap | ASCI-FIN-06 |
| G6 | GST rate unspecified | Gap | ASCI-FIN-06 |

---

## Finding Count

| Severity | Count | IDs |
|----------|-------|-----|
| Critical | 2 | C8, C9 |
| Risk | 2 | G3, C11 |
| Gap | 4 | G2, G5, G6; C6/C7 partial |
| Suggestion | 2 | G1, G4 |
| Compliant | 7 | C1, C2, C3, C4, C5, C10; C11 on form |

CLEARED condition: zero Critical findings AND all mandatory disclosures present. Neither condition is met.

---

*This review covers RBI-FPC and ASCI-FIN scope only. SEBI-AD was not triggered. This is a workflow compliance product, not legal advice.*
