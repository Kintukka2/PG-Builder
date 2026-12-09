# Project Context and Decisions: P2P (Procure to Pay)

| Field | Value |
|---|---|
| Topic | D365 Procure to Pay: Accounts Payable |
| Last updated | 2026-12-09 |
| Current focus | **330 PTRS (Payment Times Reporting Scheme) v1.1**: the BPO-reviewed v1.0 converted to master template v2.0, with her five changes applied. Topics 3 and 4 wait for the report testing and config changes. |

This file records the stream's context and the decisions made while building its guides. Decision IDs come from the [decision log](../../standards/decisions/README.md). A guide's own drafting choices are in the *Drafting decisions* section of its validation register.

---

## 1. Guides

| Guide | Status | Register |
|---|---|---|
| 330 PTRS (Payment Times Reporting Scheme) | v1.1 working draft, round 1 drafted (2026-12-09). ADO 13416, P1, WAVE 2. | [Validation register](330-ptrs-payment-times-reporting-scheme/330-PTRS-Payment-Times-Reporting-Scheme-Validation.md) |

## 2. Context

- **9 December 2026.** The PG Admin unblocked ADO 13416: the BPO's review changes can be made now, while the testing and config changes on the PTRS reports are still in progress. Code **330** was proposed by `tools/pg_number.py` in 330–339, AP Reconciliation and Close, because PTRS is periodic, statutory AP reporting, and the PG Admin confirmed it the same day (D-112).
- **9 December 2026.** The PG owner removed the v1.0 *Vendor Master Data Sanity Check* (topic 0.1) from 330: it was the PG owner's own suggestion, not something the BPO asked for. Recorded in the guide's register (D4, G330-02).

## 3. Decisions log

No stream-level decisions yet.
