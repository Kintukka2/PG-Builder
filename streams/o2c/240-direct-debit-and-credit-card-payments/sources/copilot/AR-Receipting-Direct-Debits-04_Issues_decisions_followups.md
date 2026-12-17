# Issues, controls, gaps and validation register

## Concrete issues from meeting
- **ADO 17617 TAS - NZ DD:** inbound NZ response missing / misrouted to AU folder; update existing ticket with entity, journal and missing status screenshot.
- **HKDD:** existing Hong Kong DD issue; find and update ticket; bank-side manual processing not preferred.
- **South Africa:** missing offset account, source code and Citibank 35-character name limit; warning-only workaround unproven.
- **SGD rejected DD:** one rejection; collections/Laura mandate and bank conversation pending. Do not resubmit until approval.
- **Bank routing:** negative bounce-backs/refunds can fail to enter customer settlement; bank statement independent review needed.
- **Potential customer allocation conflicts:** unposted journals may reserve balances; root cause not established.

## PG validation questions
1. Current TAS menu path and exact page names, buttons and field labels?
2. Which accounts/entities correspond to 45/46 and other direct debit ledgers today?
3. Which file Format IDs map to each bank/entity? Validate 120/160 and HSBC labels.
4. Exact status values and distinctions between file status, inbound status and journal posting status?
5. Does 'Accepted' later transition to 'Rejected' and under what bank response timing?
6. Exact steps to regenerate, workflow submit, approve and post a rejected DD, including segregation of duties?
7. Who can authorise resubmission and what written evidence is required?
8. When to manually post a bank reversal vs rely on automated reversal?
9. How to create a payment journal and settle an invoice after a rejection/reversal?
10. Confirm three-day/five-day windows and 8:30 a.m. cut-off by region.
11. Which incident form, mandatory ADO fields, tags and escalation SLA?
12. Are NZ/HK/ZA defects still active or resolved? This recording is from November 2026.
13. Confirm which actions are part of Direct Debit PG versus AR Receipting/Bank Statement PG.

## Evidence quality
- High: explicitly narrated menu route, monitoring pattern, rejection communication, 3-business-day check, ticket 17617.
- Medium: account numbers, file format mappings, automated posting details, regional timings, because speaker qualified some examples.
- Low/unverified: technical root causes, workaround outcomes, names inferred from noisy speech, precise button labels not visible in transcript.
