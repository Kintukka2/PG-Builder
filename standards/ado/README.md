# ADO tickets for guides

Every guide is built or updated against an ADO work item (PG-Rules 7.1, D-114). `/build-pg` and `/build-qrg` give the PG owner this checklist, filled in, and waits for the ticket link before drafting. The PG Admin keeps these values current: when a new wave starts, change the iteration here and nothing else.

| Field | Value |
|---|---|
| **Title**, new guide | `PG Creation - <code> - <Guide name>`, for example `PG Creation - 222 - Customer Refunds`. A guide with no code yet uses `TBC`. |
| **Title**, update | `PG Update - <code> - <Guide name>`, for example `PG Update - 410 - Bank Reconciliation` |
| **Title**, new QRG | `QRG Creation - <code> - <QRG title>`, for example `QRG Creation - Q3401 - Add a Document Reference to a Purchase Order` (D-134) |
| **Description** | Pasted from `/build-pg` or `/build-qrg`: purpose and scope, stream, sources and who approved them, BPO and approver, and the board card |
| **Activity** | `Training` |
| **Assigned To** | The PG owner (see the PG owners in the [stakeholder register](../stakeholders/README.md)) |
| **Iteration** | `Atlas D365\WAVE 2` |

Nothing else is mandatory.

## After the ticket is created

The PG owner pastes the ticket's link into the chat. Claude takes the ticket number from it (the number after `_workitems/edit/`), records it on the board card, and sets the board's ADO link pattern from it if it is not set yet.
