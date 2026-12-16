# Validation Register: Q3101 Set PO-Exempt Vendors to Cost Invoice in the OCR Tool

| Field | Value |
|---|---|
| QRG (editable source) | [`CLAUDE-Q3101-Set PO-Exempt Vendors to Cost Invoice in the OCR Tool QRG v0.1.docx`](CLAUDE-Q3101-Set%20PO-Exempt%20Vendors%20to%20Cost%20Invoice%20in%20the%20OCR%20Tool%20QRG%20v0.1.docx) |
| Markdown preview | [`QRG-Q3101-Set PO-Exempt Vendors to Cost Invoice in the OCR Tool-DRAFT.md`](QRG-Q3101-Set%20PO-Exempt%20Vendors%20to%20Cost%20Invoice%20in%20the%20OCR%20Tool-DRAFT.md) |
| Ticket | ADO [17928](https://dev.azure.com/wtg-finance/Atlas%20D365/_workitems/edit/17928) (QRG Creation - Q3101), linked 2026-12-16. Drafting started before the ticket at the PG Admin's decision (7.1). |
| Status | **Working draft v0.1** (14 December 2026). Approved-source path (PG-Rules 11.6): the SOP is approved by the Procurement BPO and in use in Procurement, so there are no SME rounds; next is the PG owner's `/final-check`. |
| People | PG owner Daniel Moreira; BPO Wayne Louys; approver Wayne Louys; SME Nicholas Barnes |
| Code | Q3101 (Assigned 2026-12-14, 310–319 Vendor Invoices; D-129) |
| Template | QRG master template release 1.1, portrait |
| Items | 3 open: 2 blocking (Q3101-01, Q3101-02), each with an ACTION note and a review comment; 1 non-blocking (Q3101-03). Q3101-04 closed 2026-12-16. |
| Last updated | 2026-12-16 |

This file is the QRG's question log (PG-Rules 6.1). Item IDs are stable and never reused. Each open item that still needs an answer has one Word review comment at the place it matters most, starting with its ID (6.3); non-blocking items have none.

---

## 1. Sources

| Source | What the QRG takes from it |
|---|---|
| [`sources/Configuring PO exempted vendors to Cost invoice in the OCR tool - SOP.docx`](sources/Configuring%20PO%20exempted%20vendors%20to%20Cost%20invoice%20in%20the%20OCR%20tool%20-%20SOP.docx), *Configuring PO exempted vendors to Cost invoice in the OCR tool* SOP, V0.1, 24 November 2026; approved by Wayne Louys (Procurement BPO) and in use in Procurement | Everything: who it applies to, when to use it, the exemption workbook and tab, the seven process steps, the exceptions and notes (only exempt vendors, vendor accounts per legal entity, check before saving, removing a vendor, clear the filter), the worked example and five of its seven screenshots. |
| [310 Vendor Invoices](https://wisetechglobal.sharepoint.com/sites/Atlas/Training/D365%20Procedure%20Guides/310-Vendor%20Invoices%20PG.pdf) (v2.8, [`../310-vendor-invoices/`](../310-vendor-invoices/)) | Related guide, linked under Links: how Accounts Payable processes captured invoices in Invoice Capture. It does not cover configuration group assignments, so there is no overlap (2.1); see Q3101-02 and Q3101-03. |

Searched for how to open the app: `streams/` has no source for the *Invoice capture configuration group assignments* app. 310 (3.1 step 1) opens the Invoice Capture dashboard from the D365 Finance homepage, a different app; the Getting Started sources list *Invoice capture* only as a workspace.

## 2. Drafting decisions

Editorial and drafting choices made while writing, so they are not asked (8.2).

| # | Decision | Reason |
|---|---|---|
| 1 | Family **310–319 Vendor Invoices**, code Q3101: the outcome is that an exempt vendor's invoices are captured as cost invoices without a PO. Stream line P2P. | 11.5, D-129. |
| 2 | **Who**: Procurement Operations and P2P Shared Services (the SOP's *Applies to*). Accounts Payable (Key roles: processes the invoices and flags vendors not captured as cost invoices) is left out of Who: it does not do the task. | 11.3. |
| 3 | No D365 F&O navigation pattern (*Check* the **Entity**, *Click* **Modules**): the task starts in Excel and continues in the Invoice capture configuration group assignments app, where the legal entity is part of each vendor account. Section 01 starts in the workbook, as the SOP does. | 3.1, 3.8: off-system steps start in the external system. |
| 4 | The SOP's seven steps become section 01 (step 1), 02 (steps 2 to 6, one action per step), 03 (step 7, with *clear the filter*), and 04 (the removal note). The checks the SOP asks for before saving are their own steps (02 step 8). | 11.3, 11.4. |
| 5 | Section 02 step 4 joins *leave the condition as Equals* to the paste step: Equals is the default and the reader does nothing to it. | 3.6: a field that defaults reads *Leave the default*. |
| 6 | Section 03 step 3: *Clear* the **Vendor account** filter. The SOP says only *Clear the filter*; the **Clear** button shows in the Filter by pane (SOP figure 3), so no further control is named. | 1.1, 1.3. |
| 7 | Sidebar Watch out: only vendors on the current ApprovedExemptionList get Cost invoice; others keep a blank Configuration group. The per-entity rule is a Note under section 01 step 3, where the reader copies the account. | 11.3, 11.4. |
| 8 | Need help: Procurement Operations maintains the exemption list (Key roles); *Raise a D365 support ticket* for access. The SOP names no other contact. | 4.2, 11.3. |
| 9 | Example: vendor account 100A-VEN000000513 in legal entity 100A. The vendor name is left out of the text; it shows in the screenshots, which is a company, not a person. | 4.1, 11.4. |
| 10 | Screenshots: SOP figures 1, 3, 4, 5 and 7, cropped. Figure 1 is cut to the table and the sheet tabs (the user's initials in the Excel title bar are out); figures 4 and 7 lose the D365 top bar (the user's photo) and the empty columns; figure 5 is cut to the fields. Figures 2 (the column menu, which also shows the photo) and 6 (saved record, with the vendor's address and tax number) are left out: the steps say what they show. | 3.7, 4.1, 11.4. |
| 11 | Left out: Records / Outputs (its content is in the Final check), the SOP's change version table and *What You'll Need* (access rights: 4.2). | A QRG keeps what the reader acts on (11.1). |

---

## 3. Items (`Q3101`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Route** says how the item is closed.

| ID | Item to confirm | Location | Priority | Route | Status |
|---|---|---|---|---|---|
| Q3101-01 | The link to the **D365_PR-PA-PO_TransExempt** workbook. The SOP says it is on the Procurement SharePoint site but gives no link, and it is not in `standards/training-hub/`. Add the link to section 01 step 1 and to Links. | Section 01 > step 1 (ACTION note and review comment); Sidebar > Where, Links | B | PG owner (3.5). No SME round (11.6). | Open |
| Q3101-02 | How the user opens the **Invoice capture configuration group assignments** app. The SOP says only *Open the app in Dynamics 365*; no source in `streams/` gives the route (see Sources). | Section 02 > step 1 (ACTION note and review comment) | B | PG owner: from the BPO, or a screen check (1.3). No SME round (11.6). | Open |
| Q3101-03 | 310 Vendor Invoices (Key concepts, OCR Invoice Types) says **Cost Invoice** is *not in scope for the current OCR process. Ignore this type.* The newer SOP (24 November 2026) sets exempt vendors to Cost invoice so their invoices are captured as cost invoices. The QRG follows the SOP (1.2); 310 needs updating to match, and its approver may want to know. | 310 > Key concepts; Q3101 Description | N | PG owner, at the next 310 update | Open |
| Q3101-04 | The ADO ticket for this QRG. The PG Admin waived 7.1 for this batch on 2026-12-14. | Card | N | PG owner (7.1) | Closed 2026-12-16: ADO 17928 linked. |

---

## 4. Question rounds

None: approved source (11.6). The SOP is approved by the Procurement BPO and in use in Procurement, so the QRG follows the approved-source path.

---

## 5. Versions of the QRG

Release 1.x of the QRG template has no version history table, so versions are recorded here and on the card (11.5).

| Version | Date | What changed |
|---|---|---|
| 0.1 | 2026-12-14 | First draft, from the BPO-approved *Configuring PO exempted vendors to Cost invoice in the OCR tool* SOP (V0.1). Three pages. Review comments for Q3101-01 and Q3101-02 added after the build, anchored to their ACTION notes. |
