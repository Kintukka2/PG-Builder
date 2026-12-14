# Validation Register: 260 O2C Getting Started

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-260-O2C Getting Started PG v1.0.docx`](CLAUDE-260-O2C%20Getting%20Started%20PG%20v1.0.docx) |
| Markdown preview | [`PG-260-O2C-Getting-Started-DRAFT.md`](PG-260-O2C-Getting-Started-DRAFT.md) |
| Status | **Published** to the Training Hub on 14 December 2026 as v1.0 (PG Admin). **v1.0** (14 December 2026): v0.4 as approved by Maria Pabalan (SME and approver) with Christopher Clarke (BPO) in ADO 16994, released as v1.0 by the PG Admin; version history cleared to the single v1.0 row. Ready to publish. Code 260 is assigned (D-070). The PDF beside the Word file is out of date (D-064). |
| Last updated | 2026-12-11 |
| Items | 9 guide-level items (`G260`): 5 open (all blocking: `G260-01`, `G260-03`, `G260-04`, `G260-05`, `G260-09`), 4 closed. **10 Word review comments** (D-067): 5 guide-level and 5 carried from the topic drafts (section 4); 26 carried items closed by Maria Pabalan's screenshots on 11 December (section 6.2). |

This file is the guide's **question log** (D-016). It holds the guide-level items, which are scoped to this guide and never renumbered. Review comments carried from the topic drafts keep their ID and draft name, for example *Legal Entities VG-01*, and their source register stays the record for them: an answer recorded there applies here (D-048). Each open item that affects the text is a Word review comment by "Validation register" (VR).

---

## 1. Sources

| Source | Draft register | What this guide takes from it |
|---|---|---|
| [Legal Entities](../../../archive/o2c-topic-drafts/drafts/TBC-AR%20Collections%20Legal%20Entities%20PG%20v0.1.docx) | [PG-AR-Legal-Entities-Validation.md](../../../archive/o2c-topic-drafts/registers/PG-AR-Legal-Entities-Validation.md) | Topics 1 and 2, with the example URL from the SME review (D-054); Key concepts *Legal entities* and *Working in the correct legal entity*. |
| [Favorites](../../../archive/o2c-topic-drafts/drafts/TBC-AR%20Collections%20Favorites%20PG%20v0.2.docx) | [PG-AR-Configure-Collections-Favourites-Validation.md](../../../archive/o2c-topic-drafts/registers/PG-AR-Configure-Collections-Favourites-Validation.md) | Topic 3, rewritten as general steps for any page; topic 7, new removal steps (`VG-14`, D-054); Key concept *Navigation Pane options*. The four AR Collections pages stay in the topic draft for 230 Collections Part 1. |
| [Personalized Views](../../../archive/o2c-topic-drafts/drafts/TBC-AR%20Collections%20Personalized%20Views%20PG%20v0.1.docx) | [PG-AR-Personalized-Views-Validation.md](../../../archive/o2c-topic-drafts/registers/PG-AR-Personalized-Views-Validation.md) | Topics 4 (with subtopics 4.1 to 4.4) and 5, with the SME review changes (D-054); Key concepts *What a view contains* and *Filter operators* (the full operator list from the SME review). The recommended AR Collections columns stay in the topic draft for 230 Collections Part 1. |
| [Export to Excel](../../../archive/o2c-topic-drafts/drafts/TBC-AR%20Collections%20Export%20to%20Excel%20PG%20v0.1.docx) | [PG-AR-Export-to-Excel-Validation.md](../../../archive/o2c-topic-drafts/registers/PG-AR-Export-to-Excel-Validation.md) | Topic 6; Key concepts *Grid exports* and *Using exported data*. |

---

## 2. Assembly decisions

| # | Decision | Reason |
|---|---|---|
| A1 | One task per topic: the two legal entity methods stay separate topics (1 and 2), as in the topic draft. Six topics since D-078; the repository build of 10 November had seven. | D-045; Legal Entities decision L1: each method is complete on its own. |
| A2 | **Superseded 2026-12-11 (PG owner, v0.3):** the role is **O2C user** throughout, as in the PG owner's 27 November copy (v0.2 used *O2C End-user*). The stream is Order to Cash (O2C). | The guide serves every O2C role. The drafts' Collections Officer label covers AR Collections only. The SME set the label in the review of 10 November 2026 (D-054; `G260-05`). |
| A3 | Topic 3 *Add/Remove Pages to Favorites* gives the general steps for any page. The AR Collections page list is not in this guide. | General skills go in a Getting Started guide; role-specific content stays in the role's guide (suite plan, section 1). |
| A4 | Personalized Views and Export to Excel point to 230 Collections Part 1 for the AR Collections columns and pages. | Same rule as A3. |
| A5 | Part 3 says no reports apply. | A Getting Started guide has no process of its own to report on. |
| A6 | Carried review comments keep their draft name and ID, for example *Legal Entities VG-01*. | Suite plan section 1: item IDs stay stable after a merge. |
| A7 | **Superseded by D-078:** removing a page from Favorites is a second procedure inside topic 3 *Add/Remove Pages to Favorites*, as in Daniel Moreira’s v0.2, not a topic 7. | The master v0.2 (D-078). Topics 1 to 6 kept the numbers used in the SME review pack (since v0.3, *Update a Saved View* is 4.5 and *Export All Rows from a Grid* is topic 5) and in the 221 and 230 cross-references. |

---

## 3. Guide-level items (`G260`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Method:** **Test** = D365 test in a clean session. **Rec** = recording or transcript review. **SME** = subject-matter expert or process owner. **Dec** = project decision.

| ID | Item to confirm | Location | Priority | Method | Status |
|---|---|---|---|---|---|
| G260-01 | Code 260 and the title O2C Getting Started are assigned in the PG numbering register v2.0 (D-070). The BPO confirms the scope before this guide circulates beyond the project team. | Cover | B | SME | **Closed 2026-12-14:** reviewed and approved by Maria Pabalan (SME and approver), with Christopher Clarke (BPO) and Arash Najafi (ADO 16994, 14 December 2026; PG Admin). |
| G260-02 | Confirm the business process owner (BPO) for this guide. The O2C PG numbering standard lists Christopher Clarke as BPO for the six existing O2C guides. | Version history | B | SME | **Closed 2026-11-17:** the O2C PG Numbering Standard v2.0 records Christopher Clarke as BPO and Maria Pabalan as PG approver, as confirmed by Daniel Moreira (D-070). Both *To be confirmed* BPO entries in the version history now read Christopher Clarke; comment removed. |
| G260-03 | Confirm the audience: all O2C roles now, or AR Collections first, with other streams added once they confirm the steps on their own pages. | Part 1 High-level process | B | Dec | Closed 2026-12-14: accepted as written with the approval of v0.4 (ADO 16994); on the follow-up list for the next version (section *Publication readiness*). |
| G260-04 | Confirm the events that start these tasks. The SME review of 10 November 2026 kept one for the guide: initial set-up by a new O2C user. The topic drafts also gave work in another legal entity, a page that does not show the information needed, and grid data needed in Excel; each topic's own Initiation keeps its event. | Part 1 High-level process | B | SME | Closed 2026-12-14: accepted as written with the approval of v0.4 (ADO 16994); on the follow-up list for the next version (section *Publication readiness*). |
| G260-05 | Confirm the stream, process area and roles. The role label O2C End-user comes from the SME review of 10 November 2026. The topic drafts use Accounts Receivable, AR Collections and Collections Officer, which cover AR Collections only. | Part 1 Stream | B | SME | Closed 2026-12-14: accepted as written with the approval of v0.4 (ADO 16994); on the follow-up list for the next version (section *Publication readiness*). |
| G260-06 | Confirm the general steps. The recording demonstrates them on four AR Collections pages (Favorites topic draft); that page list moves to 230 Collections Part 1. | Topic 3 Add/Remove Pages to Favorites | B | Test | **Closed 2026-12-11:** Maria Pabalan's step screenshots (December 2026) show each step of topic 3 in D365, on Credit and collections pages. |
| G260-07 | Confirm the exact label and location of the option that sets a view as the default across all legal entities, and whether it is in the Save as dialog or the view selector. Added at the SME's request in the 10 November 2026 review (Personalized Views VG-14). | Topic 4.4 Save and Pin the View | B | Test | **Closed 2026-12-11:** Maria Pabalan's screenshots show it in the **Save view as** dialog: **Pin as default view** (Yes) and **Legal entity access** with All, Current only and Selected only. 4.4 steps 5 and 6 now use these labels, and step 5 no longer offers the current-entity scope that step 6 overrides. |
| G260-08 | Test the steps to remove a page from Favorites. They were added at the SME's request in the 10 November 2026 review (Favorites VG-14, deferred until then) and are not demonstrated in the recording. Confirm that clicking a filled favorite star removes the favorite (Favorites VG-07). Since D-078 the steps are the second procedure in topic 3; its step 2 action reads *Confirm the page is listed* while its description removes the page, so confirm the action in the same test. | Topic 3, procedure *Remove a Page from Favorites* | B | Test | **Closed 2026-12-11:** Maria Pabalan's screenshots show the removal: in **Favourites**, click the filled star beside the page. The step's typo is fixed (*Find the page and click its selected star*). |
| G260-09 | PG owner: say what the user changes in **Manage my views** at 4.5 step 5. The 27 November copy ends the description "…then click Manage my views, to"; v0.3 ends it at **Manage my views**. The location (the ellipses in the bottom-right corner of the view selector) is from Maria Pabalan's screenshot. | 4.5 Update a Saved View, step 5 | B | Owner | Closed 2026-12-14: accepted as written with the approval of v0.4 (ADO 16994); on the follow-up list for the next version (section *Publication readiness*). |

---

## 4. Review comments by section

Every review comment in v0.3, in document order: one comment per open item (D-067). IDs not starting `G260` are carried from the topic drafts. The 27 November master came with no comments; these were added back on 11 December for the items still open.

| Section | Items |
|---|---|
| About this guide | `G260-01` |
| Part 1 High-level process | `G260-03`, `G260-04`, `G260-05` |
| Part 1 Process table (topic 2 row) | `Legal Entities VG-07` |
| Part 1 Key concepts | `Export to Excel VG-06`, `Export to Excel VG-08` |
| Topic 3 Add/Remove Pages to Favorites, step 5 | `Favorites VG-09 / VG-28` (narrowed: the screen reads **Favourites**) |
| 4.4 Save and Pin the View, PROCESS COMPLETE | `Personalized Views VG-18 / VG-19` |
| 4.5 Update a Saved View, step 5 | `G260-09` |

### 4.1 Comments removed under D-067 (17 November 2026)

The items stay open in their registers; only the Word comment is gone. The section names are those of the repository build of 10 November, which had a topic 7. An item commented in several places keeps one comment, at the place it matters most.

| Item | Where the comment was | Why it was removed |
|---|---|---|
| `G260-02` | Cover and version history | Closed 2026-11-17: the BPO is recorded (`G260-02`) |
| `Legal Entities VG-22` | Part 1 Key concepts | Non-blocking: stays open in the [Legal Entities register](../../../archive/o2c-topic-drafts/registers/PG-AR-Legal-Entities-Validation.md) |
| `Legal Entities VG-08` | Part 1 Key concepts | Non-blocking: stays open in the [Legal Entities register](../../../archive/o2c-topic-drafts/registers/PG-AR-Legal-Entities-Validation.md) |
| `Legal Entities VG-09` | Part 1 Key concepts | Non-blocking: stays open in the [Legal Entities register](../../../archive/o2c-topic-drafts/registers/PG-AR-Legal-Entities-Validation.md) |
| `Legal Entities VG-10` | Part 1 Key concepts | Non-blocking: stays open in the [Legal Entities register](../../../archive/o2c-topic-drafts/registers/PG-AR-Legal-Entities-Validation.md) |
| `Personalized Views VG-18` | Part 1 Key concepts | Duplicate: the comment in Topic 4 Create a Personalized View covers it |
| `Personalized Views VG-14` | Part 1 Key concepts | Duplicate: the comment in Topic 4 Create a Personalized View covers it |
| `Personalized Views VG-02` | Part 1 Key concepts | Non-blocking: stays open in the [Personalized Views register](../../../archive/o2c-topic-drafts/registers/PG-AR-Personalized-Views-Validation.md) |
| `Personalized Views VG-08` | Part 1 Key concepts | Duplicate: the comment in Topic 4 Create a Personalized View covers it |
| `Export to Excel VG-01 / VG-05` | Part 1 Key concepts | Duplicate: the comment in Topic 6 Export All Rows from a Grid covers it |
| `Export to Excel VG-04` | Part 1 Key concepts | Non-blocking: stays open in the [Export to Excel register](../../../archive/o2c-topic-drafts/registers/PG-AR-Export-to-Excel-Validation.md) |
| `Export to Excel VG-09` | Part 1 Key concepts | Non-blocking: stays open in the [Export to Excel register](../../../archive/o2c-topic-drafts/registers/PG-AR-Export-to-Excel-Validation.md) |
| `Legal Entities VG-03` | Topic 1 Switch Legal Entity with the Selector | Non-blocking: stays open in the [Legal Entities register](../../../archive/o2c-topic-drafts/registers/PG-AR-Legal-Entities-Validation.md) |
| `Favorites VG-12` | Topic 3 Add Pages to Favorites | Non-blocking: stays open in the [Favorites register](../../../archive/o2c-topic-drafts/registers/PG-AR-Configure-Collections-Favourites-Validation.md) |
| `Favorites VG-23 / VG-10` | Topic 3 Add Pages to Favorites | Non-blocking: stays open in the [Favorites register](../../../archive/o2c-topic-drafts/registers/PG-AR-Configure-Collections-Favourites-Validation.md) |
| `Favorites VG-08` | Topic 3 Add Pages to Favorites | Non-blocking: stays open in the [Favorites register](../../../archive/o2c-topic-drafts/registers/PG-AR-Configure-Collections-Favourites-Validation.md) |
| `Favorites VG-10 / VG-11` | Topic 3 Add Pages to Favorites | Non-blocking: stays open in the [Favorites register](../../../archive/o2c-topic-drafts/registers/PG-AR-Configure-Collections-Favourites-Validation.md) |
| `Personalized Views VG-02` | Topic 4 Create a Personalized View | Non-blocking: stays open in the [Personalized Views register](../../../archive/o2c-topic-drafts/registers/PG-AR-Personalized-Views-Validation.md) |
| `Personalized Views VG-29` | Topic 4 Create a Personalized View | Non-blocking: stays open in the [Personalized Views register](../../../archive/o2c-topic-drafts/registers/PG-AR-Personalized-Views-Validation.md) |
| `Personalized Views VG-12` | Topic 4 Create a Personalized View | Non-blocking: stays open in the [Personalized Views register](../../../archive/o2c-topic-drafts/registers/PG-AR-Personalized-Views-Validation.md) |
| `Personalized Views VG-28` | Topic 5 Update a Saved View | Non-blocking: stays open in the [Personalized Views register](../../../archive/o2c-topic-drafts/registers/PG-AR-Personalized-Views-Validation.md) |
| `Personalized Views VG-02` | Topic 5 Update a Saved View | Non-blocking: stays open in the [Personalized Views register](../../../archive/o2c-topic-drafts/registers/PG-AR-Personalized-Views-Validation.md) |
| `Export to Excel VG-10 / VG-11` | Topic 6 Export All Rows from a Grid | Non-blocking: stays open in the [Export to Excel register](../../../archive/o2c-topic-drafts/registers/PG-AR-Export-to-Excel-Validation.md) |
| `Export to Excel VG-07` | Topic 6 Export All Rows from a Grid | Non-blocking: stays open in the [Export to Excel register](../../../archive/o2c-topic-drafts/registers/PG-AR-Export-to-Excel-Validation.md) |
| `Favorites VG-23 / VG-10` | Topic 7 Remove a Page from Favorites | Non-blocking: stays open in the [Favorites register](../../../archive/o2c-topic-drafts/registers/PG-AR-Configure-Collections-Favourites-Validation.md) |

---

## 5. Draft items not carried as comments

Review comments in the four topic drafts that are not review comments in this guide, and where each one is answered. Draft register items that were never Word comments (tests, recording checks, approval) stay open in the draft registers.

| Draft | Item | Disposition |
|---|---|---|
| Legal Entities | `VG-17`: Destination guide and topic (D-045). Proposed: 260 O2C Getting Started, topics 1 Switch Legal Entity with the Selector and 2 Switch Legal Entity Using the Ledger Code. Merged into the 260 v0.1 working draft (D-048). | Guide-level: `G260-01` |
| Legal Entities | `VG-16`: Confirm the business process owner (BPO) for this guide. | Guide-level: `G260-02` |
| Legal Entities | `VG-14`: Confirm the events that start this task. Source 2 supports switching to a nominated legal entity before processing. | Guide-level: `G260-04` |
| Legal Entities | `VG-15`: Confirm the stream name, process area and business role name. These match the other AR Collections guides, where the same question is open. | Guide-level: `G260-05` |
| Legal Entities | `VG-18`: Confirm whether any reports or inquiries apply to this process. If none apply, this section will read "No applicable reports". | Part 3 now states that no reports apply (decision A5) |
| Favorites | `VG-22`: Destination guide and topic (D-045). Proposed: 260 O2C Getting Started, topic 3 Add Pages to Favorites. The four AR Collections pages go in 230 Collections Part 1 (Set up D365 for collections work). Merged into the 260 v0.1 working draft (D-048); the four pages are in the 230 v3.0 working draft (D-052). | Guide-level: `G260-01` |
| Favorites | `VG-33`: Confirm the business process owner (BPO) for this guide. | Guide-level: `G260-02` |
| Favorites | `VG-30`: Confirm the events that start this task. The source material supports only initial setup by a new AR Collections user. Are there others, for example a role change? | Guide-level: `G260-04` |
| Favorites | `VG-31`: Confirm the stream name, process area and business role name. "Accounts Receivable", "AR Collections" and "Collections Officer" come from the training source and may not match the team's standard labels. | Guide-level: `G260-05` |
| Favorites | `VG-01`: Confirm the exact menu label: "Aged balances" or "Age balances". | Stays open in the topic draft register; applies to the AR Collections page list in 230 Collections v3.0 Part 1 (D-052) |
| Favorites | `VG-18`: Confirm what AR Collections users use Customer payment journal for. This description is limited to what the training source states. | Stays open in the topic draft register; applies to the AR Collections page list in 230 Collections v3.0 Part 1 (D-052) |
| Favorites | `VG-19`: Confirm this description against the training recording. | Stays open in the topic draft register; applies to the AR Collections page list in 230 Collections v3.0 Part 1 (D-052) |
| Favorites | `VG-01 / VG-03`: Confirm the exact label and the menu location of Aged balances. | Stays open in the topic draft register; applies to the AR Collections page list in 230 Collections v3.0 Part 1 (D-052) |
| Favorites | `VG-04`: Confirm that Customer payment journal is available in the Credit and collections module, and confirm its menu location. | Stays open in the topic draft register; applies to the AR Collections page list in 230 Collections v3.0 Part 1 (D-052) |
| Favorites | `VG-05`: Confirm the menu location of Open customer invoices in the Accounts receivable module. | Stays open in the topic draft register; applies to the AR Collections page list in 230 Collections v3.0 Part 1 (D-052) |
| Favorites | `VG-32`: Confirm whether any reports or inquiries apply to this process. If none apply, this section will read "No applicable reports". | Part 3 now states that no reports apply (decision A5) |
| Personalized Views | `VG-24`: Destination guide and topic (D-045). Proposed: 260 O2C Getting Started, topics 4 Create a Personalized View and 5 Update a Saved View. The recommended columns go in 230 Collections Part 1. Merged into the 260 v0.1 working draft (D-048); the columns are in the 230 v3.0 working draft (D-052). | Guide-level: `G260-01` |
| Personalized Views | `VG-23`: Confirm the business process owner (BPO) for this guide. | Guide-level: `G260-02` |
| Personalized Views | `VG-21`: Confirm the events that start this task. The source material supports setting up views that show the information needed for collection work. | Guide-level: `G260-04` |
| Personalized Views | `VG-22`: Confirm the stream name, process area and business role name. These match the AR Collections Favorites guide, where the same question is open. | Guide-level: `G260-05` |
| Personalized Views | `VG-20`: Confirm whether any reports or inquiries apply to this process. If none apply, this section will read "No applicable reports". | Part 3 now states that no reports apply (decision A5) |
| Export to Excel | `VG-15`: Destination guide and topic (D-045). Proposed: 260 O2C Getting Started, topic 6 Export All Rows from a Grid. Merged into the 260 v0.1 working draft (D-048). | Guide-level: `G260-01` |
| Export to Excel | `VG-14`: Confirm the business process owner (BPO) for this guide. | Guide-level: `G260-02` |
| Export to Excel | `VG-12`: Confirm the events that start this task. Source 1 supports exporting information for operational analysis. | Guide-level: `G260-04` |
| Export to Excel | `VG-13`: Confirm the stream name, process area and business role name. These match the other AR Collections guides, where the same question is open. | Guide-level: `G260-05` |
| Export to Excel | `VG-16`: Confirm whether any reports or inquiries apply to this process. If none apply, this section will read "No applicable reports". The custom all-customer transaction report is a separate guide (VG-20). | Part 3 now states that no reports apply (decision A5) |

---

## 6. SME review of 10 November 2026

Maria Pabalan reviewed v0.1 in Word (seven comments, and three direct edits made without tracked changes). v0.2 applies all of them (D-054). Her answers are also recorded against the carried items in the source registers (D-048); items with a test part stay open until the clean-session test confirms the labels.

| # | Where | Comment or edit | Change in v0.2 | Items |
|---|---|---|---|---|
| 1 | Comment, topic 1 step 4 | Gap: add an example URL with the number highlighted (`?cmp=112a&mi=LedgerJournalTable_CustPaym`). | Topic 2 step 2 shows the example URL with the ledger code after **cmp=** highlighted; step 3 says to replace the code after **cmp=**. Topic 1 step 4 notes that the code in the address bar changes too. | `Legal Entities VG-05` (test still confirms) |
| 2 | Comment, topic 4.4 step 1 | Add where to find and save the view: a new user's view is *My view*, and an asterisk marks unsaved changes. | New step 1 *Click the view name* (beside the page title; **My view** if no view is saved yet; the asterisk). Step 2 says **Save as** is in the view selector. Topic 5 steps 3 and 5 use the same location. | `Personalized Views VG-11`, `VG-16`, `VG-17` (tests still confirm) |
| 3 | Comment, topic 4.4 step 5 | Add the option to select the default view across all legal entities. | New optional step 6 *Set the default for all legal entities*; step 7 checks it. | New `G260-07` (label and location); `Personalized Views VG-14` |
| 4 | Comment, topic 4.3 step 2 | Hover over the footer of the column until a + symbol appears to add the total. | Step 2 now says to hover over the footer under the column until **+** appears, then click it. | `Personalized Views VG-10` (test still confirms) |
| 5, 6 | Comments, topic 4.2 step 2 | Should all the operators be listed? Then the full list for text, number and amount, and date columns. | Key concepts *Filter operators* lists every operator in three tables by column type. Steps 2 and 3 use **does not equal** (it replaces *not equal to*) and point to the full list. | `Personalized Views VG-08` (labels still confirmed in the test) |
| 7 | Comment, topic 3 step 7 | Add how to remove a page from Favorites. | New topic 7 *Remove a Page from Favorites*; topic 3 ends with a note pointing to it. | New `G260-08` (test); `Favorites VG-14` reopened, `VG-07` |
| E1 | Edit, Part 1 Initiation | Three of the four events deleted. | Kept: the guide-level Initiation lists the new-user set-up event only. Each topic keeps its own Initiation. | `G260-04` |
| E2 | Edit, Part 1 Process table | *Who* changed from O2C user to O2C End-user. | Applied to every role label: Process and Roles tables, Responsibility and PROCESS START. Prose such as "a new O2C user" is unchanged. | `G260-05` |
| E3 | Edit, topic 4 Topic Overview | The four step descriptions expanded. | Kept as edited. | None |

---

### 6.1 The master v0.2 (D-078)

Daniel Moreira applied the same review in his own v0.2 of 12 November 2026, outside the repository, and sent it to Maria Pabalan for final approval. On 2026-11-18 it became the master copy (D-078). It differs from the repository build of 10 November in these ways, all kept:

| Area | Daniel Moreira’s v0.2 |
|---|---|
| Structure | Six topics: removing a page from Favorites is a second procedure in topic 3, renamed *Add/Remove Pages to Favorites* (decision A7 superseded). |
| Version history | One row: authors Maria Pabalan and Daniel Moreira, BPO Christopher Clarke, "Updated following Maria Pabalan’s review comments. Pending final approval." |
| Key concepts | *View scope* says to choose whether a default applies to the current legal entity or all legal entities. *Filter operators* is one table: Filter Type, Filter Operator, What it does. |
| Topic 1 | Step 4 adds a note with the example URL, showing that the URL also shows the active legal entity. |
| Topic 2 | Steps 2 and 3 reworded: find the value after **cmp=**, and replace only that value. |
| Topic 4 | Topic Overview links carry the subtopic numbers. 4.2 points to the operator table in a note. 4.3 splits the total into steps: hover over the footer, click **+**, select **Sum**. 4.4 opens the view selector above the grid, and pin and all-legal-entities default are one step. |
| Topic 5 | Steps reworded to use the view selector above the grid. |

What the repository copy adds to it (D-078): **O2C End-user** in every role label (Daniel’s copy kept *O2C user* inside the topics; decision A2); the ten topic bookmarks its internal links point to, which were missing; topic numbers in the roles matrix and *Continue to* links, and the topic 3 title in the Process table (D-061); the italic verb and bold labels on the new steps in 4.3 and 4.4; the *Responsibility* label in the removal procedure as a label, not a bullet; three typos (a stray quote before **contains**, a space before **after**, "Find the and click"); the export-limits sentence as a note to the author (D-060); and the 39 review comments, one per open blocking item (D-067).

### 6.2 v0.3: the 27 November master and Maria Pabalan's screenshots (11 December 2026)

Maria Pabalan sent 56 step screenshots for the guide, with the PG owner's 27 November copy of v0.2 that she worked from (received 11 December through the PG owner). The PG owner chose that copy as the master, with the rule items put back (11 December). The file was renamed to v0.3 with every link updated (5.5).

**What the 27 November copy changes from the 12 November master:** *Update a Saved View* becomes subtopic 4.5 and *Export All Rows from a Grid* becomes topic 5; *O2C user* is the role label (replacing decision A2's *O2C End-user*); 3 adds steps to remove a page from Favorites; 4.1 adds *Click Update* and removes a column with **Hide this column**; 4.3 opens the footer from the grid's ellipses and **Show footer**; 4.4 adds the view **Description**, **Legal entity access** and **Save**; 4.5 adds *Make high-level changes to the view*; Part 3 is removed; the version row reads *1.0 First published version*.

**What v0.3 puts back or fixes:** the ten topic bookmarks (every internal link pointed at a missing bookmark); topic numbers in 23 link texts (3.4); Responsibility (*O2C user*) in the nine PROCESS START rows without it, and the *Responsibility:* label styled like *Pre-requisites:* in all ten; the Part 3 stub and its Contents line (2.4); topic 3 step 6 support route: the **BAU Support team** through the **D365 issue form** (4.2); a v0.3 row (*PG owner revision; SME screenshots (draft)*) in place of 1.0, since the guide is not published; *O2C user* in every role label; typos (*Find the page and click*, two quote marks in *Filter operators*); the 230 Collections link in 4.1 step 4 set to its Training Hub address (3.5).

**From the screenshots (labels, 1.3):** 2 step 3 notes that the selector lists each legal entity's ledger code beside its business name; 4.1 step 3 *Right-click a column header and select* **Insert columns...**; 4.2 step 3 ends *Then click* **Apply**; 4.3 step 2 **Show footer**, headed **Total**; 4.4 step 2 **Save as...** opens **Save view as**, step 5 *Turn on* **Pin as default view**, step 6 *Set* **Legal entity access** *to* **All**; 4.5 step 5 the ellipses then **Manage my views** (`G260-09`); 5 step 6 **Download** in the **Export to Excel** pane. Screenshots are cropped to the part that matters, as for 220 and 230.

**Master template 2.2 (PG Admin, 11 December):** the template's styles and lists (2.2); the guide has no navigation paths, nested tables or off-system topics to convert. Released as **v0.4** (PG Admin): file renamed and a version history row *Master template 2.2 (draft)*.

**Closed by the screenshots:** `G260-06`, `G260-07`, `G260-08`; `Legal Entities VG-01`, `VG-02`, `VG-04`, `VG-05`, `VG-06`; `Favorites VG-07`, `VG-02 / VG-06`, `VG-13` (the list is alphabetical); `Personalized Views VG-01` (the guide stays general; the screenshots use Aged balances), `VG-03`, `VG-04`, `VG-05`, `VG-06`, `VG-07`, `VG-08`, `VG-09`, `VG-10`, `VG-11`, `VG-13`, `VG-14`, `VG-15`, `VG-16`, `VG-17`; `Export to Excel VG-01`, `VG-02`, `VG-03`. Still open: `G260-01`, `G260-03` to `G260-05` (for the review on 14 December), `G260-09` (new), `Legal Entities VG-07`, `Favorites VG-09 / VG-28`, `Personalized Views VG-18 / VG-19`, `Export to Excel VG-06`, `VG-08`.

---

## Publication readiness (2026-12-14)

Released as **v1.0** (PG Admin, 14 December): `CLAUDE-260-O2C Getting Started PG v1.0.docx`, version history cleared to the v1.0 row.

v0.4 was reviewed and approved in ADO 16994 on 14 December 2026 by Maria Pabalan (SME and approver), with Christopher Clarke (BPO) and Arash Najafi. On the PG Admin's decision (14 December), every item still open is closed as accepted wording (rule 1.2: the SME's final review is the check), and every review comment is removed: 4 guide-level items and the carried items `Legal Entities VG-07`, `Favorites VG-09 / VG-28`, `Personalized Views VG-18 / VG-19`, `Export to Excel VG-06`, `Export to Excel VG-08`. PG Admin's decisions (14 December): 4.5 step 5 ends *…then click **Manage my views** to make high-level changes to your saved views.* (`G260-09` closed), and the control is named **Favourites**, as the screen shows it, in the 14 places the guide gives it as a UI label; guide text keeps US English (2.2; `Favorites VG-09 / VG-28` closed). Round 1 (`r-260-1`) closes without being sent. The final check passes: pg_check at final level, 16 pass, 0 warn, 0 fail. Contents refreshed.

**Follow-up for the next version** (not blocking publication):

- When to switch legal entity through the URL (`Legal Entities VG-07`).
- Export volume limits and the rule for exported customer data (`Export to Excel VG-06`, `VG-08`).
- Whether filters and totals save with a view and who sees a saved view (`Personalized Views VG-18 / VG-19`).
- Stream, audience and start events (`G260-03` to `G260-05`).

---

## 7. Change log

| Date | Change |
|---|---|
| 2026-11-01 | Register created with the v0.1 working draft, assembled from the topic drafts (D-045, D-046, D-048). |
| 2026-11-01 | Guide added to the SME review pack (v2) for review only (D-048 amendment). |
| 2026-11-03 | Section 5: the Favorites page-list items now point to 230 Collections v3.0 Part 1 (D-052). |
| 2026-11-10 | v0.2: SME review by Maria Pabalan applied (D-054; section 6). New items `G260-07` and `G260-08`; `G260-04` and `G260-05` updated with the SME edits; decision A7 added; role label O2C End-user. |
| 2026-11-16 | Formatting brought in line with D-059 to D-061 (D-066): Bullet 1.2 bullets (the 15 Initiation and Responsibility bullets, which used CW_Bullet 1), topic numbers in link text (25 links), and the two *To be confirmed* BPO entries in the version history and the pending export limits in the ACTION: REVIEW REQUIREMENT style. The version history table no longer splits a row across pages. Word file renamed with the `CLAUDE-` prefix (D-056); the PDF is now out of date (D-064). |
| 2026-11-17 | Review comments cut under D-067 (D-073): 64 → 39, one per open blocking item at the place it matters most; the 25 removed are listed in section 4.1 and their items stay open in their registers. `G260-02` closed from the O2C numbering standard v2.0 (BPO Christopher Clarke, D-070), and the version history updated; `G260-01` updated (code assigned, D-070). First question round prepared on the board (D-069). The PDF beside the Word file is out of date (D-064). |
| 2026-11-18 | **Daniel Moreira’s v0.2 of 12 November becomes the master** (D-078; section 6.1): it replaces the repository build of 10 November, with the formatting rules, O2C End-user throughout, the missing topic bookmarks, three typo fixes, the export-limits note and the 39 review comments added; six topics, with removal as a procedure in topic 3. Section 4 regenerated; A1, A3, A7, `G260-06` and `G260-08` updated. The guide is with Maria Pabalan for final approval. The Markdown preview is regenerated from the Word file. |
| 2026-11-18 | `Favorites VG-16` and `Favorites VG-17` closed in the Favorites register (D-083): the guides do not name security roles, and a user who cannot see a module or page contacts the BAU Support team. Topic 3 step 6 now says so instead of pointing to the D365 issue form. The `VG-17` review comment is removed and the `VG-13 / VG-16` comment keeps `VG-13` only: 39 → 38 comments. Round 1 question 3 (a) and (b) are dropped. |
| 2026-11-22 | Links to other guides (D-096): the three references to 230 Collections now link to its published file on the Training Hub. No content or item changes; the version stays v0.2. |
| 2026-12-08 | Ken Lee reviewed v0.2 in ADO 16994: "this one is ok, pretty straightforward", and asked Christopher Clarke (BPO) whether he wants to review and sign off before it is published (cc Maria Pabalan). Waiting for Christopher Clarke. No content or item changes. |
| 2026-12-11 | **v0.3**: the PG owner's 27 November copy becomes the master, with the rule items put back; Maria Pabalan's 56 step screenshots added (cropped); labels from them; `G260-06` to `G260-08` and 23 carried items closed; `G260-09` opened; 10 review comments. Contents refreshed. For the joint review by Maria Pabalan and Christopher Clarke on 14 December (section 6.2). |
| 2026-12-11 | Brought onto master template 2.2 (PG Admin): template styles and lists. Still v0.3. |
| 2026-12-11 | **v0.4** (PG Admin): the master template 2.2 change takes its own version; file renamed, version history row *Master template 2.2 (draft)*. |
| 2026-12-11 | v0.4 review copy sent (Daniel Moreira, ADO 16994): to Maria Pabalan and Christopher Clarke for their review next week; cc Mark Dunham, Robie Cochon, Ken Lee. |
| 2026-12-14 | **Approved** (PG Admin): Maria Pabalan reviewed and approved v0.4 in ADO 16994, with Christopher Clarke (BPO) and Arash Najafi; cc Daniel Moreira, Mark Dunham, Robie Cochon, Ken Lee. `G260-01` closed. The other open items and the review comments are settled before publication. |
| 2026-12-14 | Publication readiness (PG Admin): open items closed as accepted with the approval, review comments removed; final check passes. Follow-up list for the next version. |
| 2026-12-14 | **v1.0** (PG Admin): approved v0.4 released as v1.0; file renamed `CLAUDE-…PG v1.0.docx` with every link updated; version history cleared to the single v1.0 row. pg_check at final level: 16 pass, 0 fail; Contents refreshed. |
| 2026-12-14 | **Published** (PG Admin): v1.0 on the Training Hub as `260-…PG.pdf`; Hub link on the board card, card moved to Published. |
