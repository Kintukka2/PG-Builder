# Validation Register: 260 O2C Getting Started

| Field | Value |
|---|---|
| Guide (editable source) | [`CLAUDE-260-O2C Getting Started PG v0.2.docx`](CLAUDE-260-O2C%20Getting%20Started%20PG%20v0.2.docx) |
| Markdown preview | [`PG-260-O2C-Getting-Started-DRAFT.md`](PG-260-O2C-Getting-Started-DRAFT.md) |
| Status | Working draft v0.2, **with Maria Pabalan for final approval**. The master copy is Daniel Moreira’s v0.2 of 12 November 2026, built from Maria Pabalan’s Word review of v0.1 (D-054; section 6) and made the master on 2026-11-18 (D-078; section 6.1). The repository copy adds to it: O2C End-user throughout, the topic bookmarks its links need, topic numbers in link text and the template step format (D-061), the note to the author for export limits (D-060), and one review comment per open blocking item (D-067). Code 260 is assigned in the PG numbering register v2.0 (D-070), and the BPO is recorded: Christopher Clarke (`G260-02` closed). It does not circulate beyond the project team until the BPO confirms its scope (D-048, `G260-01`). The PDF beside the Word file is out of date (D-064). |
| Last updated | 2026-12-08 |
| Items | 8 guide-level items (`G260`): 7 open (all blocking), 1 closed. **38 Word review comments** (D-067): 7 guide-level and 31 carried from the topic drafts; 25 removed (section 4.1). |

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
| A2 | The role is **O2C End-user** throughout (v0.1 used *O2C user*), and the stream is Order to Cash (O2C). | The guide serves every O2C role. The drafts' Collections Officer label covers AR Collections only. The SME set the label in the review of 10 November 2026 (D-054; `G260-05`). |
| A3 | Topic 3 *Add/Remove Pages to Favorites* gives the general steps for any page. The AR Collections page list is not in this guide. | General skills go in a Getting Started guide; role-specific content stays in the role's guide (suite plan, section 1). |
| A4 | Personalized Views and Export to Excel point to 230 Collections Part 1 for the AR Collections columns and pages. | Same rule as A3. |
| A5 | Part 3 says no reports apply. | A Getting Started guide has no process of its own to report on. |
| A6 | Carried review comments keep their draft name and ID, for example *Legal Entities VG-01*. | Suite plan section 1: item IDs stay stable after a merge. |
| A7 | **Superseded by D-078:** removing a page from Favorites is a second procedure inside topic 3 *Add/Remove Pages to Favorites*, as in Daniel Moreira’s v0.2, not a topic 7. | The master v0.2 (D-078). Topics 1 to 6 keep the numbers used in the SME review pack and in the 221 and 230 cross-references. |

---

## 3. Guide-level items (`G260`)

**Priority:** **B** = blocks publication. **N** = non-blocking. **Method:** **Test** = D365 test in a clean session. **Rec** = recording or transcript review. **SME** = subject-matter expert or process owner. **Dec** = project decision.

| ID | Item to confirm | Location | Priority | Method | Status |
|---|---|---|---|---|---|
| G260-01 | Code 260 and the title O2C Getting Started are assigned in the PG numbering register v2.0 (D-070). The BPO confirms the scope before this guide circulates beyond the project team. | Cover | B | SME | Open. The code half is answered (D-070); the scope confirmation remains. |
| G260-02 | Confirm the business process owner (BPO) for this guide. The O2C PG numbering standard lists Christopher Clarke as BPO for the six existing O2C guides. | Version history | B | SME | **Closed 2026-11-17:** the O2C PG Numbering Standard v2.0 records Christopher Clarke as BPO and Maria Pabalan as PG approver, as confirmed by Daniel Moreira (D-070). Both *To be confirmed* BPO entries in the version history now read Christopher Clarke; comment removed. |
| G260-03 | Confirm the audience: all O2C roles now, or AR Collections first, with other streams added once they confirm the steps on their own pages. | Part 1 High-level process | B | Dec | Open |
| G260-04 | Confirm the events that start these tasks. The SME review of 10 November 2026 kept one for the guide: initial set-up by a new O2C user. The topic drafts also gave work in another legal entity, a page that does not show the information needed, and grid data needed in Excel; each topic's own Initiation keeps its event. | Part 1 High-level process | B | SME | Open. SME edit applied in v0.2: Part 1 Initiation keeps the new-user set-up event only. |
| G260-05 | Confirm the stream, process area and roles. The role label O2C End-user comes from the SME review of 10 November 2026. The topic drafts use Accounts Receivable, AR Collections and Collections Officer, which cover AR Collections only. | Part 1 Stream | B | SME | Open. SME edit applied in v0.2: role label O2C End-user. Stream and process area still to confirm. |
| G260-06 | Confirm the general steps. The recording demonstrates them on four AR Collections pages (Favorites topic draft); that page list moves to 230 Collections Part 1. | Topic 3 Add/Remove Pages to Favorites | B | Test | Open |
| G260-07 | Confirm the exact label and location of the option that sets a view as the default across all legal entities, and whether it is in the Save as dialog or the view selector. Added at the SME's request in the 10 November 2026 review (Personalized Views VG-14). | Topic 4.4 Save and Pin the View | B | Test | Open |
| G260-08 | Test the steps to remove a page from Favorites. They were added at the SME's request in the 10 November 2026 review (Favorites VG-14, deferred until then) and are not demonstrated in the recording. Confirm that clicking a filled favorite star removes the favorite (Favorites VG-07). Since D-078 the steps are the second procedure in topic 3; its step 2 action reads *Confirm the page is listed* while its description removes the page, so confirm the action in the same test. | Topic 3, procedure *Remove a Page from Favorites* | B | Test | Open |

---

## 4. Review comments by section

Every review comment in the master Word guide (D-078), in document order: one comment per open blocking item (D-067, D-073). IDs not starting `G260` are carried from the topic drafts.

| Section | Items |
|---|---|
| Cover and version history | `G260-01` |
| Part 1 High-level process | `G260-03`, `G260-04`, `G260-05` |
| Part 1 Key concepts | `Export to Excel VG-06`, `Export to Excel VG-08` |
| Topic 1 Switch Legal Entity with the Selector | `Legal Entities VG-01`, `Legal Entities VG-02`, `Legal Entities VG-04` |
| Topic 2 Switch Legal Entity Using the Ledger Code | `Legal Entities VG-07`, `Legal Entities VG-05`, `Legal Entities VG-06` |
| Topic 3 Add/Remove Pages to Favorites | `G260-06`, `Favorites VG-07`, `Favorites VG-02 / VG-06`, `Favorites VG-09 / VG-28`, `Favorites VG-13`, `G260-08` |
| 4.1 Arrange the Columns | `Personalized Views VG-01`, `Personalized Views VG-03`, `Personalized Views VG-04`, `Personalized Views VG-05`, `Personalized Views VG-06` |
| 4.2 Filter the List | `Personalized Views VG-07`, `Personalized Views VG-08` |
| 4.3 Add a Footer Total | `Personalized Views VG-09`, `Personalized Views VG-10` |
| 4.4 Save and Pin the View | `Personalized Views VG-11`, `Personalized Views VG-13`, `Personalized Views VG-14`, `G260-07`, `Personalized Views VG-15`, `Personalized Views VG-18 / VG-19` |
| Topic 5 Update a Saved View | `Personalized Views VG-16`, `Personalized Views VG-17` |
| Topic 6 Export All Rows from a Grid | `Export to Excel VG-02`, `Export to Excel VG-01`, `Export to Excel VG-03` |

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
