# PG Stakeholder Register

Who is involved in each stream's procedure guides: the business process owners (BPOs), reviewers and subject matter experts (SMEs), plus the program leadership for reference (D-108). It is guidance for the people building the guides, not a fixed list.

| Field | Value |
|---|---|
| Authority | [`PG_Stakeholder_Register.json`](PG_Stakeholder_Register.json). This page is its readable view; they change together. |
| Version | 0.5 (2026-12-17): April Pei is an SME in Tax as well as O2C. 0.4 (2026-12-10): Taran Crowley-Sweet is a Reviewer and SME in P2P and R2R. 0.3 (2026-12-08): PG owners added (D-114) |
| PG Admin | Daniel Moreira, as for the [numbering register](../numbering/README.md) |
| Source | Copilot directory lookups (job titles as listed in Teams) and its stakeholder table of 2 December 2026, reviewed and curated by the PG Admin |

## How it is used

- **Stakeholder types:** **BPO**, **Reviewer**, **SME** and **PG owner**. Source contributors count as SMEs. **Program leadership** is for reference only.
- **Approver:** the stream's BPO is the default approver of a guide and may nominate someone to review it for them.
- **On a new card or guide update:** Claude fills in the BPO and approver from this register and suggests reviewers and SMEs from the stream; the PG owner confirms them. Program leadership is never suggested.
- **Guides name roles, never people** (D-099). This register holds the people; a guide uses their role, for example **Group Billing and Credit Manager**.
- **Job titles** are as Teams lists them. Titles starting with *Acting* may change.
- **On the board:** the *PG Stakeholders* tab shows this register read-only, from a copy in the board's `meta/stakeholders`, refreshed whenever the register changes.

## Default approvers

| Stream | Default approver (BPO) | Nominated reviewer |
|---|---|---|
| O2C | Christopher Clarke | Maria Pabalan |
| P2P | Ghada Boulos | — |
| Procurement | Wayne Louys | — |
| R2R | Sarah Ge or Joe Turner | Ken Lee |
| Tax | Gareth Kirkby or Eric Yuen | — |
| General | Ken Lee | — |

## Stakeholders by stream

### PG owners

The people who build guides: the assignee on a card and on its ADO ticket, and the people who run the guided commands (PG-Rules 7.4). Not suggested as reviewers or SMEs by this entry.

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Daniel Moreira | PG owner and PG Admin | PG owner |
| Ken Lee | Finance Transformation Leader | PG owner |
| Robie Cochon | Accounting Transformation Manager | PG owner |

### O2C: Order to Cash (200-269)

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Christopher Clarke | Group Billing and Credit Manager | BPO |
| Arash Najafi | Collections Manager | Reviewer; SME |
| Donnie Ranti | Billing Manager | Reviewer; SME |
| Ken Lee | Finance Transformation Leader | Reviewer |
| April Pei | ERP implementation finance leader | SME |
| Maria Pabalan | Senior Collections Specialist | SME |
| Robie Cochon | Accounting Transformation Manager | SME |
| Jo Shua Ooi | Senior Transformation Analyst - O2C | SME |
| Laura Nguyen | Senior Collections Specialist | SME |
| Cynthia Kazan | Accounts Receivable Specialist | SME |
| Zi Chen | Group Financial Controller | SME |

### P2P: Procure to Pay (300-339, 398-399)

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Ghada Boulos | Accounts Payable Manager | BPO; Reviewer; SME |
| Carmel Rizzo | Accounts Payable Specialist | SME |
| Ken Lee | Finance Transformation Leader | Reviewer |
| Lena Rulli | Accounts Payable Specialist | SME |
| Robie Cochon | Accounting Transformation Manager | SME |
| Taran Crowley-Sweet | Accounting Process & Simplification Leader | Reviewer; SME |

### Procurement: Procurement (340-389)

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Wayne Louys | Procurement Operations Lead | BPO; SME |
| Ken Lee | Finance Transformation Leader | Reviewer |
| Alizar Johnston | Procurement Operations Specialist | SME |
| Nicholas Barnes | Procurement Operations Specialist | SME |

### R2R: Record to Report (400-469)

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Joe Turner | Acting Corporate Accounting Manager | BPO |
| Sarah Ge | Acting Group Accounting Manager | BPO |
| Brandon Nash | External Professional | SME |
| Ken Lee | Finance Transformation Leader | Reviewer; SME |
| Maria Florencia Ruiz | Group Accounting Transformation Lead | Reviewer; SME |
| Robie Cochon | Accounting Transformation Manager | Reviewer; SME |
| Taran Crowley-Sweet | Accounting Process & Simplification Leader | Reviewer; SME |
| Norah Qi | Senior Financial Accountant | SME |
| Wilson Yan | Functional Consultant | SME |
| Zac Douglas | Graduate Accountant | SME |

### Tax: Direct and Indirect Tax (500-549)

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Eric Yuen | Tax Manager | BPO; Reviewer; SME |
| Gareth Kirkby | Global Head of Tax | BPO; Reviewer |
| Ken Lee | Finance Transformation Leader | Reviewer |
| Anna Shurapey | Tax Manager - Indirect Tax | SME |
| Arash Najafi | Collections Manager | SME |
| April Pei | ERP implementation finance leader | SME |
| Ciara Brady | Tax Manager - Indirect Tax | SME |
| Maria Pabalan | Senior Collections Specialist | SME |
| Ryan Zhang | Tax Manager | SME |

### General: High-level D365 guides (100, planned)

Guides for every D365 user, such as D365 F&O Getting Started and D365 Finance Basics (D-101, D-106).

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Ken Lee | Finance Transformation Leader | BPO |

### P2A: Plan to Analyze

No guides planned; listed for the full picture.

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Tiffany Han | Head of Financial Planning & Analysis | BPO |

### Treasury: Treasury

No guides planned; listed for the full picture.

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Jason Canning | Treasury Manager & Transformation Lead | BPO |

### Program: Atlas program leadership

Reference only; never suggested on a card.

| Name | Teams job title | Stakeholder type |
|---|---|---|
| Mark Dunham | Program Manager | Program leadership |
| Sally Vukoja | Program Coordinator | Program leadership |
| Nikhil Sehgal | Release Manager | Program leadership |
| Chris Spiropoulos | Functional Consultant Lead | Program leadership |
| Ken Lee | Finance Transformation Leader | Program leadership |
| Jun Hung Lee | Group Finance Systems Lead | Program leadership |
| Adam Buckle | Senior Finance Reporting System Manager | Program leadership |
| Neil Werry | Data Lead | Program leadership |
| Trent Walsh | Senior Microsoft Engineer | Program leadership |
| Jerry Lui | Microsoft D365 F&O Team Lead | Program leadership |
