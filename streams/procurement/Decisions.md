# Project Context and Decisions: Procurement

| Field | Value |
|---|---|
| Topic | D365 Procurement: purchase requisitions, purchase agreements and purchase orders |
| Last updated | 2026-12-09 |
| Current focus | **Uplift of the published guides**, one at a time, with the Procurement Operations SOPs as new sources. |

This file records the stream's context and the decisions made while building its guides. Decision IDs come from the [decision log](../../standards/decisions/README.md). A guide's own drafting choices are in the *Drafting decisions* section of its validation register.

---

## 1. Guides

| Guide | Status | Word file |
|---|---|---|
| 340 Procurement (Purchase Requisitions) | Published on the Training Hub. Working copy stored 9 December 2026; uplift not started. | [v3.5](340-procurement-purchase-requisitions/CLAUDE-340-Procurement%20%28Purchase%20Requisitions%29%20PG%20v3.5.docx) |
| 350 Procurement (Purchase Agreements) | Published on the Training Hub. Working copy stored 9 December 2026; uplift not started. | [v1.0](350-procurement-purchase-agreements/CLAUDE-350-Procurement%20%28Purchase%20Agreements%29%20PG%20v1.0.docx) |
| 361 RLPO (Reverse-Logic POs) | Published on the Training Hub. Working copy stored 9 December 2026; uplift not started. | [v1.0](361-rlpo-reverse-logic-pos/CLAUDE-361-RLPO%20%28Reverse-Logic%20POs%29%20PG%20v1.0.docx) |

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
  | Amending the currency on a PO | 340 `sources/` | Not covered. Home not decided: 340 5.1 and 350 5.1 both hold *Request Purchase Order Amendment* (PG-Rules 2.1), and a 360-family PO guide was proposed. |
  | Amending invoice matching on a PO | 340 `sources/` | Not covered. Same open home as the currency SOP. |
  | Suppressing the automatic PO email to a vendor (Site = RLPO) | 361 `sources/` | Not covered, and contradicted: 340 and 361 2.3 say the approved PO is always emailed to the vendor. |
  | Closing out remaining value on an RLPO | 361 `sources/` | Not covered: 361 ends at the product receipt. |
  | Configuring PO-exempt vendors to Cost invoice in the OCR tool | P2P [310 `sources/`](../p2p/310-vendor-invoices/sources/) | Not covered, and contradicted by 310 ("Cost Invoice – not in scope"; "No PO, No Pay"). |
  | Delegating approvals | General, [Getting Started `sources/procurement-sops/`](../general/d365-fo-getting-started/sources/procurement-sops/) | Covered by D365 F&O Getting Started 11.3; may inform its open company-rules item (Q06). |

- **The board's blocked card *PR/PA - PO Amendment Workflow* (ADO 13575)** is an existing update to the PO amendment content, blocked by user story 13560 (L1 approval for OH cost centres). It is taken into account when the home of the PO amendment content is decided.

## 3. Decisions log

No stream-level decisions yet.
