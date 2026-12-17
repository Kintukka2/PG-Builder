# Project Context and Decisions: Tax (Direct and Indirect Tax)

| Field | Value |
|---|---|
| Topic | D365 Tax: direct and indirect tax procedures |
| Last updated | 2026-12-17 |
| Current focus | **Q5101 Run the EU Sales List v0.1** (QRG): first draft from the walkthrough with April Pei; approved-source path, no SME rounds. **Q5102** (VAT return) blocked. |

This file records the stream's context and the decisions made while building its guides. Decision IDs come from the [decision log](../../standards/decisions/README.md). A guide's own drafting choices are in the *Drafting decisions* section of its validation register.

---

## 1. Guides

| Guide | Status | Register |
|---|---|---|
| 500 Tax | Published on the Training Hub (the umbrella Tax guide). Not stored here. | Not yet |
| Q5102 Run the VAT Return for a Settlement Period (QRG) | Blocked (2026-12-17): the report is a pilot. v0.1 drafted with what is known, at the PG owner's request; revisited once the VAT logic and mapping fix is in. ADO 17933. | [Validation register](q5102-run-the-vat-return-for-a-settlement-period/Q5102-Run%20the%20VAT%20Return%20for%20a%20Settlement%20Period-Validation.md) |
| Q5101 Run the EU Sales List (QRG) | v0.1 working draft (2026-12-17), approved-source path (11.6). ADO 17871, for user story 15371, WAVE 2. | [Validation register](q5101-run-the-eu-sales-list/Q5101-Run%20the%20EU%20Sales%20List-Validation.md) |

## 2. Context

- **7 December 2026.** April Pei asked on user story 15371 for a guide to the EU sales list: the same process for every country that needs one, covering the report and the mapping behind it. The PG Admin created ADO 17871 on 10 December.
- **17 December 2026.** Walkthrough with April Pei and Robie Cochon (recorded). The EU sales list is live for the Finland legal entity (234A) only; other European entities will use the same page when they go live. April Pei added to the stakeholder register as a Tax SME (register 0.5), at the PG Admin's request; Ciara Brady stays a Tax SME.
- **17 December 2026.** The PG Admin made the guide a QRG, **Q5101 Run the EU Sales List** (D-129, first in 510–519 Indirect Tax), renamed ADO 17871 *QRG Creation - Q5101 - Run the EU Sales List*, and approved the walkthrough as its source, so it follows the approved-source path with no SME rounds (PG-Rules 11.6). Copilot's notes on the recording and the PG owner's screenshots supplied the screen labels.
- **17 December 2026.** Part 2 of the walkthrough covered the VAT return (*Report sales tax for settlement period*). April Pei called it a pilot: the Tax team reports from Power BI, the sales side takes calculated VAT instead of the actual VAT from Ntrax, and Chris is investigating the logic and mappings. The PG Admin set it up as **Q5102 Run the VAT Return for a Settlement Period** (D-129), blocked until the fix is in, with the sources stored. Copilot's notes and the PG owner's screenshots show the run only in parts: the menu and first dialog in UAT, where it failed, and the output in SIT.

## 3. Decisions log

No stream-level decisions yet.
