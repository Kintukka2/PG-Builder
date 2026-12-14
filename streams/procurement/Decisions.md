# Project Context and Decisions: Procurement

| Field | Value |
|---|---|
| Topic | D365 Procurement: purchase requisitions, purchase agreements and purchase orders |
| Last updated | 2026-12-14 |
| Current focus | **360 Purchase Order Amendments and Maintenance v0.1** (ADO 17891) drafted; **340 Procurement (Purchase Requisitions) v3.5** (ADO 17890): the published 340 rebuilt on template 2.4 with **361 RLPO folded in**, and the Procurement Operations SOPs added; round 1 (10 questions) drafted for the SME. Next: a PO amendments and maintenance guide in the 360 family. |

This file records the stream's context and the decisions made while building its guides. Decision IDs come from the [decision log](../../standards/decisions/README.md). A guide's own drafting choices are in the *Drafting decisions* section of its validation register.

---

## 1. Guides

| Guide | Status | Word file |
|---|---|---|
| 340 Procurement (Purchase Requisitions) | **v3.5 working draft** (14 December 2026, ADO 17890): rebuilt on template 2.4 with 361 folded in; 12 items, round 1 drafted ([register](340-procurement-purchase-requisitions/340-Procurement-Purchase-Requisitions-Validation.md)). Published v2.4 stays live until v3.5 is signed off. | [v3.5](340-procurement-purchase-requisitions/CLAUDE-340-Procurement%20%28Purchase%20Requisitions%29%20PG%20v3.5.docx) |
| 350 Procurement (Purchase Agreements) | Published on the Training Hub. Working copy stored 9 December 2026; uplift not started. | [v1.0](350-procurement-purchase-agreements/CLAUDE-350-Procurement%20%28Purchase%20Agreements%29%20PG%20v1.0.docx) |
| 361 RLPO (Reverse-Logic POs) | Published on the Training Hub. **Folded into 340 v3.5** (ADO 17890); retired when 340 v3.5 is published, with 340 as its successor. Not updated on its own. | [v1.0](361-rlpo-reverse-logic-pos/CLAUDE-361-RLPO%20%28Reverse-Logic%20POs%29%20PG%20v1.0.docx) |
| 360 Purchase Order Amendments and Maintenance | **v0.1 working draft** (14 December 2026, ADO 17891; code Provisional): request, review and approval of PO amendments, the currency and tax invoice matching changes, and closing out remaining value on an RLPO. 8 items; round 1 (4 questions) drafted, 3 more asked in 340 round 1 ([register](360-purchase-order-amendments-and-maintenance/360-Purchase-Order-Amendments-and-Maintenance-Validation.md)). | [v0.1](360-purchase-order-amendments-and-maintenance/CLAUDE-360-Purchase%20Order%20Amendments%20and%20Maintenance%20PG%20v0.1.docx) |

## 2. Context

- **9 December 2026. Stream folder created** when its first guides arrived, as the repository README planned. The PG Admin supplied the Word files of the published guides, with their codes corrected, and asked for them to be stored first and uplifted one at a time.
- **Stored unchanged.** Each Word file is the PG Admin's copy, renamed to PG-Rules 5.3 with the version the PG Admin gave it (340 v3.5, 350 v1.0, 361 v1.0). The version history inside 340 ends at 2.4 and inside 350 at 2.2, the versions on the Training Hub; the row for the stored version is added at each guide's uplift, when the PG Admin says what the version stands for. Until then `tools/pg_check.py` reports the mismatch.
- **Procurement Operations SOPs (November 2026)** from Nicholas Barnes, Procurement Operations Specialist and SME, are stored as sources, by the guide each one feeds. Their review against the published guides (9 December 2026):

  | SOP | Stored in | Finding |
  |---|---|---|
  | Creating and submitting a Purchase Requisition | 340 `sources/` | Covered by 340 2.1 to 2.3. Differs on the PR name, the Activity 999999 default and the currency reset when the vendor is selected. |
  | Adding additional information to a PO (Attention information) | 340 `sources/` | Not covered by any guide. |
  | Reassigning PR approvals | 340 `sources/` | Not covered: 340 has only the approver's own Delegate. Names a security role (PG-Rules 4.2) and was in UAT only on 23 November 2026. |
  | Recalling a PR in review for another user | 340 `sources/` | Not covered: 340 2.3.1 covers recalling your own PR. Same role and UAT note. |
  | Amending the currency on a PO | 360 `sources/` (moved from 340, 14 December 2026) | Not covered. Home not decided: 340 5.1 and 350 5.1 both hold *Request Purchase Order Amendment* (PG-Rules 2.1), and a 360-family PO guide was proposed. |
  | Amending invoice matching on a PO | 360 `sources/` (moved from 340, 14 December 2026) | Not covered. Same open home as the currency SOP. |
  | Suppressing the automatic PO email to a vendor (Site = RLPO) | 361 `sources/` | Not covered, and contradicted: 340 and 361 2.3 say the approved PO is always emailed to the vendor. |
  | Closing out remaining value on an RLPO | 360 `sources/` (moved from 361, 14 December 2026) | Not covered: 361 ends at the product receipt. |
  | Configuring PO-exempt vendors to Cost invoice in the OCR tool | P2P [310 `sources/`](../p2p/310-vendor-invoices/sources/) | Not covered, and contradicted by 310 ("Cost Invoice – not in scope"; "No PO, No Pay"). |
  | Delegating approvals | General, [Getting Started `sources/procurement-sops/`](../general/d365-fo-getting-started/sources/procurement-sops/) | Covered by D365 F&O Getting Started 11.3; may inform its open company-rules item (Q06). |

- **13 December 2026. 361 is folded into 340** (PG Admin, after the SME agreed in Teams to the review's proposal). Raising a reverse-logic PR is a variant of raising a PR, on the same page and by the same role, so it belongs in one guide (PG-Rules 2.1): 361's key concepts go into 340 Part 1, its Blanket PR procedure becomes 340 2.4 and its receipting 340 6.2. 361 stays live until 340 v3.5 is published; then its Training Hub PDF is removed, its card moves to Withdrawn and its code is recorded as withdrawn in the numbering register, with 340 as successor. Its retirement is on the 340 ticket, ADO 17890.
- **13 December 2026. The 340 version history restarts at v3.5** (PG Admin): the gap between the stored v3.5 and the published v2.4 came from internal and external updates, and versions stay aligned from now on.
- **13 December 2026. Order of work:** 340 first (with 361), then a **PO amendments and maintenance guide** in the 360 family for the currency, invoice-matching and close-out SOPs, taking 340 5.1 and 350 5.1 (the same task in two guides) and the blocked *PR/PA - PO Amendment Workflow* card (ADO 13575); then 350's update to link to it. 310 waits for the P2P BPO on PO-exempt vendors.
- **14 December 2026. 340 v3.5 drafted** with a builder kept in [`340-procurement-purchase-requisitions/build/`](340-procurement-purchase-requisitions/build/README.md). The SME's questions are rewritten with the exact place in v3.5 and in his SOP, as he asked (round 1, 10 questions, in the [register](340-procurement-purchase-requisitions/340-Procurement-Purchase-Requisitions-Validation.md#4-question-rounds)). The proposed question on Activity 999999 is closed by his SOP.
- **14 December 2026. 360 Purchase Order Amendments and Maintenance started** (PG Admin). Code 360 proposed by `tools/pg_number.py` in 360–369 Purchase Orders and recorded as *Provisional* (D-112). It will hold requesting and reviewing a PO amendment (from 340 5.1–5.2 and 350 5.1–5.2) and the SOPs on the PO currency, tax invoice matching and closing out remaining value. People: PG owner Daniel Moreira, BPO and approver Wayne Louys, SME Nicholas Barnes. A new ADO ticket is raised; ADO 13575 stays blocked and points to 360. The approved Procurement resources (approval thresholds and cost center approvers, procurement categories, Super User teams, No PO No Pay Policy v2.0) are in [340 `sources/`](340-procurement-purchase-requisitions/sources/).
- **14 December 2026. 360 v0.1 drafted** (ADO 17891) on template 2.4, with a builder in [`360-purchase-order-amendments-and-maintenance/build/`](360-purchase-order-amendments-and-maintenance/build/README.md). The currency, invoice-matching and close-out SOPs moved to its `sources/`. Its gaps shared with 340 are asked once, in 340 round 1 (Q04, Q05, Q08), and 340's Q05 now also asks about a posted invoice before a currency change; 360 round 1 asks the other four.
- **14 December 2026. Heading spacing** (PG Admin): the builders left out the master template's empty paragraph before each Heading 4 and Heading 5, so headings sat tight against the text above. Added in place to 340 v3.5 (14) and 360 v0.1 (30), keeping the PG Admin's edits; both builders' `pgparts.py` now add it.
- **The board's blocked card *PR/PA - PO Amendment Workflow* (ADO 13575)** is an existing update to the PO amendment content, blocked by user story 13560 (L1 approval for OH cost centres). It is taken into account when the home of the PO amendment content is decided.

## 3. Decisions log

| ID | Date | Decision | Source | Status |
|---|---|---|---|---|
| D-132 | 2026-12-14 | **Headings keep the master template's spacing, and `tools/pg_check.py` checks it.** The PG Admin found headings sitting tight against the text above them in 360 v0.1, as in other guides ("this keeps happening"). The master template has an empty paragraph before each Heading 4 and Heading 5; the 340 and 360 builders left it out. Each Heading 4 and Heading 5 now needs that empty paragraph unless it starts a page (Page break before) or sits directly under the Off-system box, as the template's off-system topic has it. `pg_check.py` reports a missing one as WARN at draft level and FAIL at final level. PG-Rules 2.2 and rule 10, v1.14. On 14 December 2026, 18 other stored guides had at least one such heading; each is fixed at its next change. | PG Admin ("add the heading spacing check to pg_check") | Rule |
| D-133 | 2026-12-14 | **PO amendments move from 340 to 360 before the drafts are sent.** 340 v3.5 and 360 v0.1 go to the SME (Nicholas Barnes) and BPO (Wayne Louys) together and are signed off together, so keeping 340 5.1 and 5.2 would put the same task in both drafts (PG-Rules 2.1). 340 v3.5 drops 5.1, 5.2 and topic 5's Topic Overview, with their roles-matrix rows, Contents entries and the PO amendment approval rows, and links to 360 from topic 4, the topic 5 PROCESS COMPLETE row and P2P Approval Workflow Rules. The PG Admin put a 360 placeholder on the Training Hub, whose link stays the same when the guide is published, and it is in `standards/training-hub/` (3.5). The questions on who can request a change, the PO currency and tax invoice matching move from 340 round 1 (Q04, Q05, Q08) to 360 round 1 (Q05 to Q07); 340's round is renumbered to six questions. The published 340 v2.4 keeps 5.1 and 5.2 until both are signed off; 350 5.1–5.2 move to links at 350's next update. | PG Admin, 14 December 2026 | Done |
