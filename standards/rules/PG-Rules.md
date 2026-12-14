# PG Rules

The rules for building a D365 procedure guide (PG): how a guide is written, how it is checked and reviewed, and how its files are kept. One set for everyone who builds guides, people and Claude alike (D-109).

| Field | Value |
|---|---|
| PG Admin | Daniel Moreira. Rules change only with the PG Admin's approval. |
| Version | 1.14 (14 December 2026): headings keep the template's spacing, an empty paragraph before each Heading 4 and Heading 5 that does not start a page; `tools/pg_check.py` checks it (D-132). 1.13 (13 December 2026): QRG master template release 1.1, a line-spacing fix (D-128). 1.12 (12 December 2026): master template and authoring guide release 2.4 name the support route *Raise a D365 support ticket* (D-130). 1.11 (12 December 2026): quick reference guides, section 11, with the QRG master template release 1.0 and Q-series codes (D-128, D-129); the support route is *Raise a D365 support ticket* (D-130). 1.10 (11 December 2026): each Topic Overview row says what the user does in the subtopic, then an **Output:** line, as master template release 2.3 shows (D-127). 1.9 (10 December 2026): off-system topics are written as procedures, with numbered steps, as master template release 2.2 shows (D-126). 1.8: the reports rule covers Part 3 only; a report that drives a process step is a Part 2 procedure (D-125). 1.7 (9 December 2026): master template release 2.1, with a Cases example (D-121). 1.6: a Cases table allows up to four short actions for each case (D-120). 1.5: a third kind of nested table, If… \| Then… (D-119). 1.4: the owner of the rules and registers is called the PG Admin (D-117). 1.3: ADO ticket fields, PG owners and taking over, /final-check levels (D-114); manual page breaks allowed (D-115) |
| Decisions | Each rule cites its decision IDs. The [decision log](../decisions/README.md) lists every ID and what became of it. |
| Related | [Master template and authoring guide](../../templates/) · [QRG master template](../../templates/QRG/README.md) · [numbering standards](../numbering/README.md) · [stakeholder register](../stakeholders/README.md) · [Training Hub links](../training-hub/README.md) |

Where this file and the authoring guide differ, this file governs.

**Contents:** [1 Evidence](#1-evidence) · [2 Scope and structure](#2-scope-and-structure) · [3 Writing the guide](#3-writing-the-guide) · [4 What a guide never says](#4-what-a-guide-never-says) · [5 Files, names and versions](#5-files-names-and-versions) · [6 Notes, items and comments](#6-notes-items-and-comments) · [7 Starting a guide](#7-starting-a-guide) · [8 Questions to the SME](#8-questions-to-the-sme) · [9 Review, sign-off and publication](#9-review-sign-off-and-publication) · [10 Before a guide is committed or sent](#10-before-a-guide-is-committed-or-sent) · [11 Quick reference guides](#11-quick-reference-guides)

---

## 1. Evidence

**1.1 Nothing is invented** (D-001, D-020). The sources are the truth for process content. No D365 step, label, business rule, approval, owner, role or system behavior is added without evidence. A missing fact becomes an item in the guide's validation register. Where a control label or location was not captured, the step names the user action without inventing a label, and carries an item.

**1.2 Weighing sources** (D-035, D-044, D-109).

- A newer source overrides an older one only where it covers the same case.
- A legacy or published guide closes an item when no newer source covers the same case and nothing contradicts it. The SME's final review of the guide is the check.
- AI-generated meeting or training notes are a starting point to check against the recording, not confirmation.

**1.3 Screen evidence** (D-109). Screen labels, navigation paths and control names come from the recordings, screenshots and published guides. A **screen check** (someone opens the page in D365, or shares their screen) is asked for only when the evidence cannot be read, for example a low-quality screenshot or an unreadable recording. There is no separate D365 test to pass.

**1.4 Higher-risk topics.** Settlement, write-offs, customer maintenance, exclusions, payment terms and account transfers are not finalized until their open items are resolved.

## 2. Scope and structure

**2.1 One task, one topic, one guide** (D-045). Each D365 task and its controls is one topic, or a subtopic, in a process-level guide. A task lives in one guide only; other guides link to it. The published version of a guide stays live until its next draft is signed off.

**2.2 The master template** (D-013, D-121, D-126, D-127, D-130, D-132). Every guide is a Save As copy of the [master template](../../templates/README.md) (v2.4), completed according to the authoring guide. The template changes only as a numbered release the PG Admin approves, with a change log. Headings keep the template's spacing: an empty paragraph before each Heading 4 and Heading 5, except one that starts a page or sits directly under the Off-system box (D-132). The Word file is the editable source; the Markdown preview beside it is updated after the Word file changes. Guide text uses English (United States); UI labels match the D365 screen exactly. Working notes may use UK/AU spelling.

**2.3 Page breaks** (D-022, D-086, D-087, D-115). Part 1, Part 2 and Part 3 each start on a new page, and so does every topic and subtopic in Part 2: Heading 3, Heading 4 and PG Further Subdivision. A heading that directly follows its parent heading stays on that page. Set it while drafting, with **Page break before** on the heading's paragraph or a manual page break just before the heading. Either is fine: use a manual break where Page break before causes layout problems.

**2.4 Reports** (D-081, D-109, D-125). Part 3 is a quick-access summary that gets the user to each report the guide's work uses. How and when the user runs a report listed in Part 3 is up to them, so Part 3 does not describe it. When a process step is carried out by running a report, for example a month-end reconciliation report or a report the user reads to complete a match, running and reading that report is a task like any other: it is a topic in Part 2, with its own procedure, and Part 3 still lists the report.

## 3. Writing the guide

**3.1 Procedure steps** (D-011, D-015, D-024, D-026, D-027, D-109).

- Action and Description rows, one action per row: an *italic* verb, **bold** UI labels and business objects.
- PROCESS START, STEP COMPLETE and PROCESS COMPLETE boundary rows, as the template shows.
- The standard navigation pattern: *Check* the **Entity**, then *Click* **Modules**. Three exceptions: **Workspaces** replaces **Modules** when the task opens a workspace; a utility task done on many pages opens "the page that holds the data"; switching legal entity skips the pattern, because the switch is the task.
- No separate *Locate* steps: where to find something goes in the Description of the action step.
- Where the role already has a working method of its own, the guide says what must happen, not how.

**3.2 Key concepts** (D-059). The template's Key concepts section shows each form a concept can take. For each concept under its Heading 5, use the form that reads best:

- a table with as many columns as the information has, two columns only for pairs such as terms and meanings;
- a paragraph for an explanation or a reason;
- a bulleted list for rules or items in no particular order, a numbered list when the order matters;
- or a mix, for example a lead paragraph, a table and an Important box.

Tables copy the concept table (dark blue header row), paragraphs use **PG Body Text**, and warnings use the **PG Important Box**. Size table columns so that no word breaks across lines.

**3.3 Lists** (D-061, D-109, D-111). Bulleted lists use **Bullet 1.2**, in body text and in tables. Navigation paths use **Bullet-nav**. Numbered lists use **Numbered list 1.1**. CW_Bullet 1 is not used.

**3.4 Links to topics** (D-061). When a link names a topic, the topic number is part of the link text, written as the heading shows it: **1. Map the CW1 Ledger to TM1**, **4.1 Complete the TB OB Tab**. This applies to the roles matrix, Topic Overview tables, checklists, *Continue to* links and cross-references. The Process table keeps the number in its own **#** column and links the title only.

**3.5 Links to other guides** (D-096). Every reference to another procedure guide is a hyperlink to that guide's published file on the Training Hub, from [`standards/training-hub/`](../training-hub/README.md).

- The link text is the guide's code and title, as in **200 Customer Onboarding and Maintenance**. A topic or section after it stays plain text (", section 3.4"). A guide is never named by its code alone.
- When a referenced guide is not on the Training Hub, or the guide refers to another document (a spreadsheet, a scheduling file, a recording) whose link is not known, it is an item for the PG owner, with a review comment at the main place.
- Each guide's Additional Resources keeps the template's links to AVA, the Procedure Guides library and the Training Hub.

**3.6 Nested tables** (D-111, D-119, D-120). A step may hold one nested table, in the **PG Nested Table** table style, of one of three kinds:

| Kind | Columns | Use when |
|---|---|---|
| Fields | **Field** \| **What to do** | One step sets three or more fields: a filter pane, a form, a parameters dialog. The step names the action once, for example *Enter* the relevant **Filters**. One or two fields get their own steps. |
| Options | **Option** \| **Meaning** (or **Code** \| **Meaning**) | The user chooses from listed values or codes. |
| Cases | **If…** \| **Then…** | What the user does next depends on what they see or on the case: an error message or none, approval required or not, a line kept or left out. Each **If…** row is one case the user can tell apart; **Then…** says what it means and the next move: up to four short actions, where to continue, or *End of the procedure.* |

- Text uses the template's nested-table styles, as the template shows them: nested-table-heading for the header row, nested-table-line for the first column, nested-table-bullet for each point in the second column.
- Each cell gives the value or the rule for choosing it, never a vague "select the appropriate value" (1.1). A field that defaults reads *Leave the default.*
- A warning goes in a **PG Important Box** after the nested table, not inside a cell; a cross-reference is a normal topic link (3.4).
- A nested table never holds steps: actions in sequence are numbered steps. A Cases table holds up to four short actions for each case, one bullet each in nested-table-bullet; where a case needs more, they are numbered steps (or a subtopic) and **Then…** points to them. One level of nesting only.

**3.7 Screenshots** (D-008, D-012, D-017, D-109). Use screenshots where they add context. Capture them in a screen check or screen share. A screenshot still to be captured is tracked in the screenshot register, not held in the guide. Sensitive data is raised by the SME or BPO while the guide's information is gathered.

**3.8 Off-system topics** (D-126). A topic or subtopic carried out outside D365, for example in a bank portal, Excel or Outlook, is written as a procedure like any other topic, so the reader follows it the same way:

- The Off-system callout, in the **PG Off-System Box** style, directly under the heading, naming the system or location where the sources give it.
- A **Procedure** table: PROCESS START with **Pre-requisites** and **Responsibility**; one numbered action per row, with an *italic* verb and **bold** objects (3.1); then STEP COMPLETE, or PROCESS COMPLETE where the process ends there.
- No summary in place of steps: an *Activity summary* row or a Step \| Description summary table becomes numbered steps.
- A file, template or workbook the user opens is linked in the step that opens it, not in a separate box.
- The closing row says what the next topic uses and, when the process continues, links to it (*Continue to* …, 3.4).
- The D365 navigation pattern does not apply: the steps start in the external system. They go as far as the sources do (1.1): the steps the sources give, not a click-by-click account of a system the sources do not describe.
- A single off-system action inside a D365 procedure stays one row, highlighted in light gray as the template shows.

The template's *[Off-system activity]* topic shows the pattern, and the authoring guide's *Document work outside D365* explains it.

**3.9 Topic Overview** (D-127). A topic with subtopics lists them in its Topic Overview table, one row each, with the subtopic's number and title as the link (3.4). Each Description has two parts, as the template shows:

- what the user does in the subtopic, in the order they do it, naming the page and the key controls as the screen shows them, in one or two sentences; *Optional.* comes first when the subtopic can be skipped;
- a separate line, **Output:** then what the subtopic produces or leaves in place, which is where the next subtopic starts.

The Description sums up the subtopic's own steps, adds nothing they do not say (1.1), and is never a single generic line such as *Review customer balances*.

## 4. What a guide never says

**4.1 People's names** (D-099). A guide names roles, never people: **Group Billing and Credit Manager**, not the person who holds the role. This covers everything the reader sees. The version history, notes to the author, the register and the board may name people. The roles and the people who hold them are in the [stakeholder register](../stakeholders/README.md). When a source names a person whose role is not known, it is an item for the PG owner.

**4.2 Security roles, access and support** (D-018, D-083, D-109, D-130). A guide never names a security role and never asks about one. Where it needs to say how a user gets access, it says that their manager requests their D365 profile, which gives them the access they need. For a missing page, module or control, or any other problem, the user raises a D365 support ticket with the **BAU Support team**: the link text is **Raise a D365 support ticket**, to the support form. No item, comment or question asks for a security role; any that come in from a source are closed under this rule.

**4.3 Favorites reminders** (D-084). The Getting Started guide teaches Favorites. Other guides give the navigation path only and never add "you can also open … from your Favorites". A guide may still list the pages worth adding to Favorites for its work.

## 5. Files, names and versions

**5.1 Where files live** (D-110). Each guide has its own folder: `streams/<stream>/<code>-<title>/`, or `<title>` until it has a code. The folder holds the Word guide, its Markdown preview and its validation register, with `screenshots/`, `sources/` or `build/` only when needed. Each stream keeps its history in `Decisions.md`. Frozen and withdrawn work is in `archive/`.

**5.2 Codes** (D-070, D-076, D-112). Guide codes come from the [numbering register](../numbering/README.md), the single allocation authority. Claude picks the family from the guide's main business outcome; `tools/pg_number.py` proposes the next free code and records it as *Provisional*; the PG Admin confirms it. A document that is not a procedure guide takes the next number in the Other series, O-0001 onwards. The 100 series is planned for high-level D365 guides and is not allocated from yet (D-102).

**5.3 File names** (D-056, D-100).

| File | Name |
|---|---|
| Working Word guide | `CLAUDE-<code>-<Title> PG v<x.y>.docx`, for example `CLAUDE-220-Customer Payments PG v3.1.docx` |
| Review copy sent to the SME with a question round | `REVIEW COPY-<code>-<Title> PG v<x.y>.docx` |
| Published PDF | `<code>-<Title> PG.pdf`, without a prefix |
| Markdown preview, validation register | `PG-<code>-<Title>-DRAFT.md`, `<code>-<Title>-Validation.md` |

The `CLAUDE-` prefix marks a working file and comes off at publication. A rebuilt file without it gets it, with every link updated. Previews, registers and project notes keep their names. Source files keep the names they arrived with.

**5.4 Word file only** (D-064). Claude produces the Word guide and its companions. The publisher makes the PDF. A PDF already beside a guide stays until it is replaced; when the Word guide changes, it is out of date.

**5.5 Versions** (D-092, D-095). A draft keeps its version number once it goes out for review. Each round of answers applied to it moves it up one minor version (v3.0 → v3.1), in the same change:

- the Word file is renamed and every link to it updated;
- the version history gets a row: **Author/s** lists the SME first, then the PG owner (`SME; PG owner`), and **Description of change** is a few words, for example *SME round 1 answers (draft)*;
- the register's *Versions of the guide* section lists what changed;
- the board card's version and Word link change.

Changes made before a draft first goes out keep its number.

## 6. Notes, items and comments

**6.1 The validation register** (D-007, D-016, D-038, D-048). Each guide's register holds every open question about it as an item with a stable ID: a guide prefix (`G220-01`) or a scope prefix. IDs never change, also after a merge.

**6.2 Notes to the author** (D-060). Text that speaks to the author or reviewer rather than the reader uses the template's **ACTION: REVIEW REQUIREMENT** style (yellow fill, red text): a paragraph for a standalone note, the linked character style for a phrase inside a sentence, list or table cell. Each note keeps its review comment and register item. Text that stays in the published guide keeps its normal style and carries only the review comment.

**6.3 Review comments** (D-067). One Word review comment per open item that still needs an answer, at the place it matters most; the register lists the other places. Answered items and non-blocking items have no comment. Every ACTION note keeps its comment.

## 7. Starting a guide

**7.1 The ticket comes first** (D-105, D-109, D-114). A card can be created before its ADO ticket, but nothing is drafted until the ticket is linked to the card. The ticket's title, description, activity, assignee and iteration follow [`standards/ado/`](../ado/README.md); the PG owner pastes the ticket link back and the ticket number goes on the card.

**7.2 People** (D-108). When a card is created or a guide update starts, the BPO and approver are filled in from the [stakeholder register](../stakeholders/README.md): the stream's BPO is the default approver and may nominate someone to review for them. Reviewers and SMEs are suggested from the register, and the PG owner confirms them. Keep the roles apart: the source contributor, the person who does the task, the transaction approver, the BPO and the guide's approver are different roles, and approving the guide does not make someone the approver of every transaction in it.

**7.3 Lanes** (D-068). The [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf) is the single status tracker. A card sits in the lane for whose turn it is: Initial Ticket Created (PG owner), Drafting (Claude), Waiting for SME feedback (SME), Updating draft (Claude), Sent for sign-off (approver and BPO), Ready to publish (publisher), Published; Blocked and Withdrawn open from pills above the board. Only the PG Admin moves a card to Sent for sign-off, Ready to publish or Published.

**7.4 PG Admin, PG owners and taking over** (D-114, D-117). The **PG Admin**, Daniel Moreira, owns these rules, the template, the registers and the board: they confirm codes, approve rule and template changes, and move guides into sign-off and publication. The PG owners, the people who build guides, are listed in the stakeholder register. Each guide has one PG owner, the card's assignee, and only they change it. A PG owner may take over any guide, assigned or not; the card's history records who took it from whom, and when.

## 8. Questions to the SME

**8.1 Rounds** (D-069, D-085). Questions go to the SME in rounds, one message per SME, kept on the board and opened from the card's questions link. A round asks only what the guide needs and the sources cannot give: usually fewer than ten questions.

**8.2 Read everything first.** The draft (comments, tables and images, not only the text), the published and legacy guides, the ADO ticket, related guides, recordings and transcripts, and the PG Admin's decisions. Then sort every open item:

| Evidence | What to do |
|---|---|
| A current, relevant source answers it | Use it and close the item. Do not ask. |
| Answered elsewhere, missing from the draft | Write it in or cross-reference it, then close the item. |
| Screen labels, navigation, control names | Take them from the recordings and screenshots. A screen check only if they cannot be read. |
| From AI-generated notes | Check it against the recording. Do not ask. |
| Only an editorial or drafting choice | Resolve it while drafting. |
| Explicitly out of scope | Record the decision and close it. |
| Ambiguous, contradictory, or missing and material | Ask. |
| An interpretation made during conversion that changes the process | Ask to confirm it. |

An item is material when the answer changes what the reader does or understands: scope, responsibility, initiation, a missing system step, values and how to choose them, approval, sequence, completion checks, exceptions in scope, conflicting terms, or the guide's boundary. Do not ask an SME to reconfirm content carried over faithfully from their own or a published source: their final review is the check.

**8.3 Writing a question** (D-085, D-109).

```
Q01 — Short topic label (Topic 2 > 2.1 > step 11)
One or two sentences on what the guide says or lacks. Then the specific decision or instruction needed.
```

- Each question names where to look as a place in the guide, not a page: *Topic 2 > 2.1 > step 11*, or *Part 1 > Key concepts > Settlement*.
- One coherent point per question. Combine closely connected points, including across topics; keep unrelated decisions apart. Lettered parts only when a question cannot be answered without them.
- Proportionate: one missing control, ask for that control; a whole missing procedure, ask for a demonstration covering the path, actions, fields and values, approvals and the result.
- Plain, neutral wording with the exact system labels. Offer alternatives only when the evidence supports them. No vague asks and no editing preferences framed as process questions.
- No fixed number of questions. If nothing is left to ask, say so and ask for a factual review instead.
- When the same gap sits in several guides, one question covers all of them, in one ticket, and the other cards point to it.

**8.4 The message.** Address the SME, name the guide and say briefly what the answers are for. Then the questions. Then: reply against each question number, say if any do not apply, and assign the ticket back to the PG owner. Never invent recipients, dates or ticket numbers.

**8.5 The review copy** (D-079, D-100, D-109). The round goes with a review copy of the Word guide, named `REVIEW COPY-…`, with the review comments taken out (the questions replace them). SME round copies keep their notes to the author, which show the SME what a question is about. The review copy is a send file and is not committed.

**8.6 Keeping the record.** The register lists the round's questions and the route of every open item not asked. The review comment of each asked item starts with its question number, for example *[Q04]*. Question numbers are stable once a round is sent: follow-ups refer to the original number, and a closed number is never reused.

**8.7 Answers.** Apply them to the Word guide and the register, close the items they answer, and carry anything still open into the next round. A reply closes an item only if it gives the missing fact; an explicit scope decision, another verified source, or an agreed decision to keep the source wording can also close one. After an answer, check the roles, prerequisites, approvals and reports it affects. Never ask again for what a source already confirms.

## 9. Review, sign-off and publication

**9.1 Clean copies for review and sign-off** (D-109). A guide goes to reviewers and for sign-off complete: no inline annotations, no ACTION placeholders, no review comments.

**9.2 Publication.** Every ACTION note is removed with its item closed, every review comment is gone, the publisher makes the PDF, removes the `CLAUDE-` prefix and publishes to the Training Hub, and the Hub link goes on the card.

## 10. Before a guide is committed or sent

`/final-check` runs these checks: `tools/pg_check.py` checks the mechanical ones, and Claude reads the guide for the judgement ones (D-114). There are two levels.

- **Draft**, run automatically after a guide is built or a round of answers is applied: notes to the author and review comments are allowed.
- **Final**, run by the PG owner before reviewers, sign-off or publication: no notes to the author, no review comments, no template prompts, no `TBC`, and the code confirmed (9.1).

**Mechanical (`tools/pg_check.py`):**

- [ ] File named to 5.3; the last version history row matches the file's version and its description is a few words (5.5).
- [ ] Bulleted lists in Bullet 1.2, navigation paths in Bullet-nav, numbered lists in Numbered list 1.1; no CW_Bullet 1 (3.3).
- [ ] Nested tables in PG Nested Table, of the three kinds only (Fields, Options, Cases), with no steps inside and no vague values (3.6).
- [ ] Off-system topics written as procedures: numbered steps, no Activity summary or summary section, no separate template box (3.8).
- [ ] Every Topic Overview row has an **Output:** line (3.9).
- [ ] Every Part, and every topic and subtopic in Part 2, starts on a new page (Page break before or a manual break); Contents page numbers refreshed (2.3).
- [ ] Each Heading 4 and Heading 5 has the template's empty paragraph before it, unless it starts a page or follows the Off-system box (2.2).
- [ ] No registered person's name in reader-facing text (4.1).
- [ ] No security role or user group named; the support route is a D365 support ticket to the BAU Support team (4.2).
- [ ] No Favorites reminders outside the Getting Started guide (4.3).
- [ ] Notes to the author and review comments: at draft level each note has its comment and item; at final level none are left (6.2, 6.3, 9.1).
- [ ] No template prompts left at final level (9.1).
- [ ] `tools/pg_links.py`: every reference to another guide is linked or has its item; the Additional Resources links are intact (3.5).

**Judgement (Claude reads the guide):**

- [ ] Nothing invented: every step, label, value, role and approval has a source or an item (1.1).
- [ ] One action per row; the navigation pattern; no separate Locate steps; what, not how, where the role has its own method (3.1).
- [ ] Topic Overview rows say what the user does, in order, with the screen labels (3.9). Key concepts in the form the content needs (3.2); Part 3 a quick-access summary (2.4); Responsibility names a role (4.2).
- [ ] At draft level, one review comment per open item in the register (6.3).
- [ ] The board card: ticket linked (7.1), BPO and approver filled in (7.2), version and Word link match the file (5.5); open rounds use place references (8.3).

## 11. Quick reference guides

A quick reference guide (QRG) is a short, scannable guide to one task: the steps, the key facts and where to get help (D-128). Sections 1 to 10 apply to a QRG as they apply to a PG, except where this section says otherwise.

**11.1 What a QRG covers** (D-128). One user goal per QRG, such as *delegate a work item*. It may hold a few routes to that goal, one numbered section each, but never a whole process. A QRG does not depend on a PG: it may be drawn from an approved guide or written from sources of its own. Where a related guide exists, the QRG links to it (3.5); a task still has one home guide (2.1).

**11.2 The QRG master template** (D-128). Every QRG is a Save As copy of the [QRG master template](../../templates/QRG/README.md) (release 1.1), portrait or landscape, and changes only as a numbered release, as in 2.2. A QRG is as short as the task allows, usually one or two pages; there is no fixed limit.

**11.3 Layout** (D-128).

- **Page 1 sidebar**, in this order: **Who**, **When**, **Where**, a divider, **Need help?**, **Watch out**, and **Links** at the bottom. Every QRG has Need help: *Raise a D365 support ticket* (4.2), plus any contact for the task. Watch out appears only when there is a trap worth flagging. Links always holds *Procedure Guides* and *Raise a D365 support ticket*, then the related guides, templates and pages.
- **Page 1 main area:** the top line *QUICK REFERENCE GUIDE · Q-code · stream*, the title, the **Description** box (what the task achieves and when, with the key terms in bold), then numbered sections of steps.
- **Later pages** start with a section break. They have no sidebar: a slim band carries the logo, *QUICK REFERENCE GUIDE · Q-code* and the title, and the content runs full width. A callout that belongs to a later page (Need help, Watch out) sits on that page in a box, so the reader never has to go back to page 1 for it.
- **Footer on every page:** the code, the version and the page count. The version appears only in the footer.

**11.4 Writing a QRG** (D-128). Steps follow 3.1: one action per step, an *italic* verb, **bold** UI labels and the navigation pattern, in the template's step table. An example value or a note sits in its own box under the step it belongs to (**EXAMPLE**, **NOTE**). Three or more fields go in a Field \| What to do table (3.6). Screenshots are cropped to the controls the steps use, carry a caption, and show no person's name or sensitive data (3.7, 4.1). Sections 1, 3.5, 4 and 6 apply unchanged.

**11.5 Codes and file names** (D-129). A QRG code is **Q** and four digits: the first two are the family of the QRG's main business outcome (5.2), the last two a running number within that family. Q3401 is the first QRG in 340–349 Purchase Requisitions. The code never encodes a related PG and never changes. The QRG list in the [numbering register](../numbering/README.md) is the allocation authority: Claude proposes the next free number there and records it as *Provisional*, and the PG Admin confirms it. Files follow 5.3 with *QRG* in place of *PG*: `CLAUDE-Q3401-<Title> QRG v0.1.docx`, `REVIEW COPY-Q3401-<Title> QRG v0.1.docx`, and the published `Q3401-<Title> QRG.pdf`. Versions follow 5.5; release 1.x of the template has no version history table, so each version is recorded in the QRG's register and on its card.

**11.6 Review and publication** (D-128). A QRG has a card on the board and follows the lanes of 7.3. When all its content comes from an approved source, such as a published PG, the SME rounds are skipped: Drafting, then the PG owner's `/final-check`, then Ready to publish, which only the PG Admin moves. Otherwise it goes through every lane, SME rounds included (section 8). Sections 9 and 10 apply, except the checks that concern a PG's Parts, Topic Overviews and page breaks.
