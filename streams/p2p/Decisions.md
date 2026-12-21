# Project Context and Decisions: P2P (Procure to Pay)

| Field | Value |
|---|---|
| Topic | D365 Procure to Pay: Accounts Payable |
| Last updated | 2026-12-21 |
| Current focus | **330 PTRS (Payment Times Reporting Scheme) v1.1**: the BPO-reviewed v1.0 converted to master template v2.0, with her five changes applied. Topics 3 and 4 wait for the report testing and config changes. |

This file records the stream's context and the decisions made while building its guides. Decision IDs come from the [decision log](../../standards/decisions/README.md). A guide's own drafting choices are in the *Drafting decisions* section of its validation register.

---

## 1. Guides

| Guide | Status | Register |
|---|---|---|
| 310 Vendor Invoices | Published on the Training Hub. Working copy [v2.8](310-vendor-invoices/CLAUDE-310-Vendor%20Invoices%20PG%20v2.8.docx) stored 9 December 2026; uplift not started. | Not yet |
| 320 Vendor Payments | Published on the Training Hub. Working copy [v2.2](320-vendor-payments/CLAUDE-320-Vendor%20Payments%20PG%20v2.2.docx) stored 9 December 2026; uplift not started. | Not yet |
| 330 PTRS (Payment Times Reporting Scheme) | v1.1 working draft, round 1 drafted (2026-12-09). ADO 13416, P1, WAVE 2. | [Validation register](330-ptrs-payment-times-reporting-scheme/330-PTRS-Payment-Times-Reporting-Scheme-Validation.md) |
| 398 RCTI and RCI (shared O2C/P2P, former 298) | Published v1.0 on the Training Hub. [v1.1](398-rcti-and-rci/CLAUDE-398-RCTI%20and%20RCI%20PG%20v1.1.docx) working draft (2026-12-21): v1.0 on master template 2.4; 2 non-blocking items. | [Validation register](398-rcti-and-rci/398-RCTI%20and%20RCI-Validation.md) |
| 399 Customer and Supplier Netting (shared O2C/P2P, former 299) | Published v1.0 on the Training Hub. [v1.1](399-customer-and-supplier-netting/CLAUDE-399-Customer%20and%20Supplier%20Netting%20PG%20v1.1.docx) working draft (2026-12-21): v1.0 on master template 2.4; no items. | [Validation register](399-customer-and-supplier-netting/399-Customer%20and%20Supplier%20Netting-Validation.md) |

## 2. Context

- **9 December 2026.** The PG Admin supplied the Word files of the published 310 and 320 guides, with their codes corrected, to be stored and then uplifted one at a time. Each is stored unchanged, renamed to PG-Rules 5.3 with the version the PG Admin gave it (310 v2.8, 320 v2.2). The version history inside 310 ends at 2.4, the version on the Training Hub; the row for v2.8 is added at its uplift. The Procurement Operations SOP on PO-exempt vendors and the OCR Cost invoice group is in 310 `sources/`: 310 says Cost invoices are not in scope and "No PO, No Pay", so the policy is confirmed with the BPO before it goes in. The review of all the Procurement Operations SOPs is in the [Procurement Decisions.md](../procurement/Decisions.md).
- **9 December 2026.** The PG Admin unblocked ADO 13416: the BPO's review changes can be made now, while the testing and config changes on the PTRS reports are still in progress. Code **330** was proposed by `tools/pg_number.py` in 330–339, AP Reconciliation and Close, because PTRS is periodic, statutory AP reporting, and the PG Admin confirmed it the same day (D-112).
- **21 December 2026.** The PG Admin supplied the Word files of the published 398 RCTI and RCI and 399 Customer and Supplier Netting (v1.0, still named 298 and 299) and asked for both to be updated to the latest PG template. Both are rebuilt on master template 2.4 as v1.1 working drafts, in new folders here: the 300 series holds the shared 398-399 family, so the P2P stream keeps them (numbering register: *Shared 300*, RCTI area; both streams stay on the board cards). Content is v1.0's; the template and rule changes are listed in each register's section 2. v1.0 stays published until v1.1 is signed off.
- **9 December 2026.** The PG owner removed the v1.0 *Vendor Master Data Sanity Check* (topic 0.1) from 330: it was the PG owner's own suggestion, not something the BPO asked for. Recorded in the guide's register (D4, G330-02).

## 3. Decisions log

No stream-level decisions yet.
