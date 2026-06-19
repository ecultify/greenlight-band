# Claims Matrix — CL-0619-001

**Creative:** "Personal loans from Acme Finance Ltd (NBFC). Interest rate range 14% to 24% p.a. on reducing balance, depending on profile and tenure. Representative example: Rs 1,00,000 for 12 months at 14% p.a., processing fee 2% plus GST, total APR 16.4%, total repayable Rs 1,09,200. Approval subject to KYC and credit assessment. Full terms at acmefinance.in/terms."

**Analyst:** @98abrai/analyst
**Date:** 2026-06-19
**Rulebooks in scope:** RBI-FPC, ASCI-FIN
**SEBI-AD:** Not triggered

---

## Claims Matrix

| ID | Exact Phrase | Checkable Assertion | Claim Type |
|----|-------------|---------------------|------------|
| C1 | "Acme Finance Ltd (NBFC)" | The entity holds a valid, current NBFC registration with RBI | Entity / Regulatory Status |
| C2 | "Personal loans" | The product is classified and regulated as a personal loan under RBI guidelines | Product Classification |
| C3 | "Interest rate range 14% to 24% p.a." | The advertised rate range is accurate and all loan offers fall within these bounds | Numerical Rate Range |
| C4 | "on reducing balance" | Interest is calculated on the outstanding (reducing) balance, not on the original principal (flat rate) | Rate Methodology |
| C5 | "depending on profile and tenure" | Rate varies by applicant; no consumer is guaranteed the floor rate of 14% | Rate Variability Qualifier |
| C6 | "Representative example: Rs 1,00,000 for 12 months at 14% p.a." | This loan amount, tenure, and rate constitute a genuine, achievable product offering — not a best-case-only construct | Representative Example — Principal / Tenure / Rate |
| C7 | "processing fee 2% plus GST" | The processing fee is exactly 2% of the loan principal; GST is charged additionally at the applicable statutory rate | Fee Disclosure |
| C8 | "total APR 16.4%" | The APR of 16.4% correctly aggregates the 14% p.a. interest and the 2% processing fee (plus GST) for the stated example; the calculation methodology and included cost components are accurate | Composite Cost Rate (APR) |
| C9 | "total repayable Rs 1,09,200" | The total repayable amount of Rs 1,09,200 is arithmetically consistent with the stated principal (Rs 1,00,000), tenure (12 months), rate (14% p.a. reducing balance), and processing fee (2% plus GST) | Total Repayable Amount |
| C10 | "Approval subject to KYC and credit assessment" | Approval is conditional and not guaranteed; KYC and credit assessment are disclosed as the decision criteria | Approval Conditionality |
| C11 | "Full terms at acmefinance.in/terms" | A complete, accessible, and current set of loan terms exists at the stated URL at the time of publication | Disclosure Reference / Terms Availability |

---

## SEBI Specialist Trigger

**Not triggered.** No claim touches investments, deposits, savings, or returns in the investment-product sense. The product is a lending instrument (personal loan) issued by an NBFC. All claims are within RBI-FPC and ASCI-FIN scope only.

---

## Disclosure Gaps Noted

These are absences in the creative that may constitute separate violations — each must be checked against applicable rules:

| # | Gap | Applicable Rule Area |
|---|-----|----------------------|
| G1 | No RBI NBFC registration number cited in the creative | RBI-FPC disclosure requirement |
| G2 | No statement that 14% p.a. is not guaranteed to all applicants beyond "depending on profile and tenure" | ASCI-FIN substantiation / RBI-FPC fair practice |
| G3 | No mention of prepayment or foreclosure charges | RBI-FPC fair practice code |
| G4 | No grievance redressal mechanism or contact referenced | RBI-FPC customer service requirement |
| G5 | APR calculation components not itemised (what is and is not included in 16.4%) | RBI-FPC transparency / ASCI-FIN |
| G6 | GST rate not specified — "plus GST" leaves the effective fee amount indeterminate for consumers | ASCI-FIN substantiation |

---

## Arithmetic Cross-Check (C8 and C9)

The matrix flags C8 and C9 for independent arithmetic verification. Preliminary check:

- Reducing-balance EMI for Rs 1,00,000 at 14% p.a. over 12 months = approximately Rs 8,979/month; total = approximately Rs 1,07,748
- Processing fee 2% of Rs 1,00,000 = Rs 2,000 (plus GST at 18% = Rs 360; total fee = Rs 2,360)
- Total repayable = Rs 1,07,748 + Rs 2,360 = approximately Rs 1,10,108

The advertised total repayable of Rs 1,09,200 does not match this preliminary calculation. The compliance reviewer must request Acme's exact EMI schedule and fee basis to resolve the discrepancy. This is flagged as a material arithmetic risk on C9, and by extension on C8 (APR accuracy).

---

*This matrix isolates claims only. No compliance ruling is made here.*
