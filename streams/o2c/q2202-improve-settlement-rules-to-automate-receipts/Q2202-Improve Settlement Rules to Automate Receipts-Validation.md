# Validation Register: Q2202 Improve Settlement Rules to Automate Receipts

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q2202-Improve Settlement Rules to Automate Receipts QRG v0.1.docx`](CLAUDE-Q2202-Improve%20Settlement%20Rules%20to%20Automate%20Receipts%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q2202-Improve Settlement Rules to Automate Receipts-DRAFT.md`](QRG-Q2202-Improve%20Settlement%20Rules%20to%20Automate%20Receipts-DRAFT.md) |
| Ticket | ADO [17896](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17896) |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): 220 and 230 are signed off (PG Admin, 14 December 2026), so there are no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Christopher Clarke; approver Maria Pabalan (nominee); SME Maria Pabalan |
| Code | Q2202 (Provisional, 220–229 Customer Payments; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | None open. |
| Last updated | 2026-12-14 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3).

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [220 Customer Payments](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/220-Customer%20Payments%20PG.pdf) (signed off), topic 4 Maintain Settlement Configuration | Description, Responsibility and Initiation; 4.3 Review Remittance Text Analysis Rules (steps 1–11 and the next-action cases); 4.4 Search for Customer using Alternate Name; 4.5 Create or Update Customer Alternate Name; 4.2 Maintain Customer Parse Rules; 4.1 Maintain Customer Settlement Rules; the outcomes of 4.1 and 4.2. |
| O2C SME note (Teams, 14 December 2026; kept with Q2201) | The need: improving the rules to help automate receipts. |

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Sections follow the order a Receipting Officer works: find out why (4.3), then the fix: alternate name (4.4, 4.5), then a recurring pattern (4.2, 4.1). | 220 topic 4 lists them as separate procedures; the QRG joins them into one path. |
| 2 | Section 04 joins 4.1 and 4.2: an If… | Then… table picks the rule, then three shared steps (review, update or create, save). | Their steps are the same apart from the page and what the rule defines. |
| 3 | **Watch out**: change a parse or settlement rule only for a recurring pattern. | The prerequisites of 4.1 and 4.2 (recurring issue; consistent narrative pattern). |
| 4 | Step 02.2 uses the search option **Invoice account** (4.4 step 3) and step 03.1 **Alternate customer name** (4.5 step 5), each as 220 gives it. | Kept as the signed-off source says; noted for the PG owner, as the two options differ. |
| 5 | The 4.5 field **Company / Legal entity** keeps 220's example, 115A. | Faithful to the source. |

---

## 3. Items (`Q2202`)

**Priority:** **B** = blocks publication. **N** = non-blocking.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| — | None. | | | | |

---

## 4. Question rounds

None: the sources are approved, so the QRG follows the approved-source path (PG-Rules 11.6).

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | Author/s | What changed |
|---|---|---|---|
| 0.1 | 2026-12-14 | Daniel Moreira | First draft, from the signed-off 220 and 230 guides. |
