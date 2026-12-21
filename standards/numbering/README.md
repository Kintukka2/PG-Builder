# PG Numbering Standards

Guide codes and file names for every Procedure Guide (PG) follow these standards (D-070). They replace the O2C PG Numbering Standard v1.3, which was held outside this repository (D-046).

## What is here

| File | Role |
|---|---|
| [`PG_Numbering_Master_Register.json`](PG_Numbering_Master_Register.json) | **The authority.** The single allocation register for all six standards: families, assigned codes, withdrawn codes, historical mappings, the common rules and the Other series. Version 2.8. |
| [`CLAUDE-O2C_PG_Numbering_Standard_v2.1.docx`](CLAUDE-O2C_PG_Numbering_Standard_v2.1.docx) | O2C (200-series), the readable view of the register. Version 2.1 records 221 as withdrawn. The `CLAUDE-` prefix comes off when it is published (D-056). |
| [`P2P_PG_Numbering_Standard_v2.0.docx`](P2P_PG_Numbering_Standard_v2.0.docx) | P2P (300-series, shared) |
| [`Procurement_PG_Numbering_Standard_v2.0.docx`](Procurement_PG_Numbering_Standard_v2.0.docx) | Procurement (300-series, shared) |
| [`RCTI_PG_Numbering_Standard_v2.0.docx`](RCTI_PG_Numbering_Standard_v2.0.docx) | RCTI (398 and 399, shared) |
| [`R2R_PG_Numbering_Standard_v2.0.docx`](R2R_PG_Numbering_Standard_v2.0.docx) | R2R (400-series) |
| [`Tax_PG_Numbering_Standard_v2.0.docx`](Tax_PG_Numbering_Standard_v2.0.docx) | Tax (500-series) |
| [`Audit_and_Read_Me.txt`](Audit_and_Read_Me.txt) | The audit note that came with the v2.0 pack, unchanged |

The PG Admin is Daniel Moreira. The Word standards are views of the register: when the register changes, the affected Word standard changes in the same pull request.

## Editions

| Version | Date | Change |
|---|---|---|
| 2.0 | 2026-11-17 | Supplied by the user. Aligns all six standards, records completed numbering, adds the 260–269 O2C Getting Started family, records 460 to 462, and replaces permanent code protection with controlled reuse. |
| 2.1 | 2026-11-17 | **221 Customer Payment Corrections is withdrawn**, with 220 Customer Payments as its successor, instead of on a consolidation hold (D-070). It is not released for reuse until 220 v3.0 is published and no maintained document refers to 221 as a current guide. **Test series added** (D-071). Only the O2C standard changes; the other five stay at v2.0. |
| 2.2 | 2026-11-17 | **The test series becomes the Other series** (O-NNNN) for documents that are not procedure guides; T-0001 becomes O-0001 (D-076). No Word standard changes. |
| 2.3 | 2026-12-08 | **The General family 100-109 is recorded as planned** for high-level D365 guides (D-102). No code is allocated from it until the legacy fixed assets guides at 100 to 102 are retired and released. **Codes are proposed by [`tools/pg_number.py`](../../tools/pg_number.py)** and recorded as *Provisional* until the PG Admin confirms them (D-112). No Word standard changes. |
| 2.4 | 2026-12-08 | **101 Capital Development and 102 Asset Leasing moved to 901 and 902** on the Training Hub ahead of archiving, and are recorded as historical mappings, so the General family 100-109 has no clash on the Hub (D-116). No Word standard changes. |
| 2.5 | 2026-12-09 | **431 is renamed Prepaid Expense and Deferrals** (was *Prepaid Expense and Deferral Process*), at the PG Admin's decision (D-122). The R2R Word standard's 431 row changes to match. |
| 2.6 | 2026-12-12 | **The QRG series** for quick reference guides: Q and four digits, the family's first two digits then a running number (D-128, D-129). The allocation list starts empty; the codes on the QRG mockups are examples. No Word standard changes. |
| 2.7 | 2026-12-17 | **The General family 100–109 opens for QRG codes** (Q10NN), for quick reference guides for every D365 user; PG codes in the family stay planned (D-102, D-135). `tools/pg_number.py --qrg` allocates from a family marked `qrg_open`. No Word standard changes. |
| 2.8 | 2026-12-21 | **Acquire to Retire merges into R2R.** Asset Leasing takes its assigned code **462** and Capital Development is proposed **463** (*Provisional*) in 460–469 Asset Accounting; the Training Hub files 902 and 901 take those codes when the PG Admin renames them (D-137). The R2R Word standard changes when 463 is confirmed. |

## Other series: O-NNNN

Documents that are not procedure guides, such as go-live manuals and cutover runbooks, get an O-number instead of a stream code when they are converted to the PG master template (D-071, D-076).

- Numbered in order from **O-0001**. An O-number is never reused.
- O-numbers belong to the PG builder, not to a stream: the six stream standards do not list them.
- Where an O-series document is published is decided for each document. If one becomes a procedure guide in a stream, it gets a code in that series under the common rules, and its O-number is recorded as its predecessor.
- Working files are named `O-NNNN-Title PG vX.Y.docx`, with the `CLAUDE-` prefix while Claude maintains them.

| O-number | Document | Allocated | Status |
|---|---|---|---|
| O-0001 | CW1 to D365 Migration (allocated as T-0001, renumbered by D-076) | 2026-11-17 | v0.1 working draft ([folder](../../streams/other/o-0001-cw1-to-d365-migration/)) |

## QRG series: QFFNN

Quick reference guides (QRGs) get a Q-code (D-128, D-129, [PG-Rules 11.5](../rules/PG-Rules.md#11-quick-reference-guides)).

- **Q** and four digits: the first two digits are the family of the QRG's main business outcome, the last two a running number within that family from 01. **Q3401** is the first QRG in 340–349 Purchase Requisitions; **Q2201** the first in 220–229 Customer Payments.
- The code never encodes a related PG and never changes. A QRG links to related guides instead.
- Claude proposes the next free number in the family with `python3 tools/pg_number.py --qrg <family>`, and records it in the register's `qrg_series.allocations` as *Provisional* with `--record "<Title>" --area <stream> --source "<source>"`; the PG Admin confirms it. A Q-code is never reused.
- Working files are named `CLAUDE-QFFNN-Title QRG vX.Y.docx`; the published file is `QFFNN-Title QRG.pdf`.

| Q-code | QRG | Allocated | Status |
|---|---|---|---|
| Q3401 | Add a Document Reference to a Purchase Order (Procurement, 340–349 Purchase Requisitions) | 2026-12-12 | Assigned (2026-12-14) |
| Q2201 | Clear Open Payment Journals and Unallocated Payments Before Collection Letters (O2C, 220–229 Customer Payments) | 2026-12-14 | Assigned (2026-12-14) |
| Q2202 | Improve Settlement Rules to Automate Receipts (O2C, 220–229 Customer Payments) | 2026-12-14 | Assigned (2026-12-14) |
| Q3402 | Delegate Purchase Requisition Approvals Before Leave (Procurement, 340–349 Purchase Requisitions) | 2026-12-14 | Assigned (2026-12-16) |
| Q3403 | Create and Submit a Purchase Requisition (Procurement, 340–349 Purchase Requisitions) | 2026-12-14 | Assigned (2026-12-14) |
| Q3404 | Reassign a PR Approval (Procurement, 340–349 Purchase Requisitions) | 2026-12-14 | Assigned (2026-12-14) |
| Q3405 | Recall a PR in Review for Another User (Procurement, 340–349 Purchase Requisitions) | 2026-12-14 | Assigned (2026-12-14) |
| Q3406 | Stop D365 Emailing a PO to the Vendor (Procurement, 340–349 Purchase Requisitions) | 2026-12-14 | Assigned (2026-12-14) |
| Q3601 | Amend Invoice Matching on a PO (Procurement, 360–369 Purchase Orders) | 2026-12-14 | Assigned (2026-12-14) |
| Q3602 | Amend the Currency on a PO (Procurement, 360–369 Purchase Orders) | 2026-12-14 | Assigned (2026-12-14) |
| Q3603 | Close Out Remaining Value on an RLPO (Procurement, 360–369 Purchase Orders) | 2026-12-14 | Assigned (2026-12-14) |
| Q3101 | Set PO-Exempt Vendors to Cost Invoice in the OCR Tool (P2P, 310–319 Vendor Invoices) | 2026-12-14 | Assigned (2026-12-14) |
| Q5101 | Run the EU Sales List (Tax, 510–519 Indirect Tax) | 2026-12-17 | Assigned (2026-12-17) |
| Q5102 | Run the VAT Return for a Settlement Period (Tax, 510–519 Indirect Tax) | 2026-12-17 | Assigned (2026-12-17) |
| Q1001 | Get D365 Help from AVA (General, 100–109 High-level and general D365 guides) | 2026-12-17 | Assigned (2026-12-17) |

## Getting a code (D-112)

1. Claude picks the family from the guide's main business outcome (rule *Classify by process outcome*).
2. `python3 tools/pg_number.py --family <code or family name>` proposes the next free code. It skips codes that are assigned, provisional, withdrawn, on hold, former codes not yet released, on the Training Hub, or used by a guide folder; it never allocates from an unallocated or planned family. `--other` gives the next O-number; `--families` lists every family and what is used.
3. `--record "<Title>" --area <stream>` writes the code to the register as **Provisional**.
4. The PG Admin confirms it in the pull request, and it becomes **Assigned**.
