---
name: build-pg
description: Take a procedure guide from "I need a guide" to a first draft and its first round of SME questions. Use when someone wants to start, create, build, write or update a PG, or pastes an ADO ticket link for a guide waiting in Initial Ticket Created.
---

# /build-pg

One guided run from intake to a first draft with its round 1 questions, following `standards/rules/PG-Rules.md`. It stops once, at the ADO ticket, and picks up again when the PG owner pastes the ticket link (rule 7.1).

The person running it is the PG owner: one of the PG owners in `standards/stakeholders/PG_Stakeholder_Register.json`. If they are not listed, say so and stop: the PG Admin adds PG owners.

## Picking up again

If the person pastes an ADO link, or says the ticket is done, find their card in **Initial Ticket Created** (`stage: intake`) with no `ticket`, and go to step 5. If they have more than one, ask which.

## 1. Intake

Ask, in one message, only what you do not already have:

- New guide, or an update to an existing one?
- The stream (O2C, P2P, Procurement, R2R, Tax, General, …).
- The working title. For an update, the code or title of the guide.
- The sources: files, recordings, transcripts, links, published or legacy guides. Ask them to attach or point to them.

## 2. Checks

- **New guide.** Read the numbering register (`standards/numbering/`), the board's cards and the Training Hub list (`standards/training-hub/`). If the task already belongs in an existing guide, say which and suggest updating it instead (rule 2.1). Then pick the family from the guide's main business outcome (rule 5.2) and run `python3 tools/pg_number.py --family <family>`. High-level D365 guides use `TBC` while the 100 family is planned (D-102). Never propose a code by hand.
- **Update.** Use the guide's code, title and folder. Read its register and card first.
- **People** (rule 7.2): the stream's BPO and default approver (or the approver's nominee) from the stakeholder register; suggest the SME from the register. Show them for the PG owner to confirm or change.

Show the result in one short table (code, title, stream, folder, BPO, approver, SME) and ask the PG owner to confirm before anything is written.

## 3. The ADO ticket checklist

Fill in the fields from `standards/ado/README.md`, ready to copy:

| Field | Enter |
|---|---|
| Title | `PG Creation - <code> - <Guide name>`, or `PG Update - <code> - <Guide name>` |
| Description | A short block: purpose and scope (two or three sentences), stream, sources, BPO and approver, and the board link |
| Activity | from the ADO file |
| Assigned To | the PG owner |
| Iteration | from the ADO file |

End with: *When it's created, paste the ticket link here. It contains the ticket number.*

## 4. The card, then wait

- New guide with a code: `python3 tools/pg_number.py --family <family> --record "<Title>" --area <stream>` records it as *Provisional*. The PG Admin confirms it (rule 5.2). Refresh the board's `meta/register` in the same turn.
- Create the board card (`guides`, id `g-<code>`, or `g-<slug>` while `TBC`; see `board/README.md`): `title`, `code`, `streams`, `stage: "intake"`, `confirmed: true`, `assignedTo` (the PG owner), `bpo`, `approver`, `source` (the SME), `version`, `next` (*Create the ADO ticket and paste its link*), and a `log` entry with `by: "claude"`, `kind: "create"`. An update moves the existing card to `intake` instead.
- **Stop here.** Nothing is drafted until the ticket is linked (rule 7.1).

## 5. Link the ticket

Take the number after `_workitems/edit/` in the link. Put it on the card (`ticket`) with a `log` entry. If `meta/settings.adoPattern` is empty, set it from the link with `{id}` in place of the number.

## 6. Draft

1. **Branch.** Work on the session's development branch.
2. **Folder.** New guide: `python3 tools/pg_new.py --stream <stream> --code <code> --title "<Title>" --ticket <n> --owner "<PG owner>" --bpo "<BPO>" --approver "<approver>" --sme "<SME>"`. It copies the master template, names the files to rule 5.3 and creates the register and preview. Add the guide to the stream's README. An update keeps its folder and its version until the draft goes out (rule 5.5).
3. **Card.** Move it to `drafting`, with the Word, preview and register links.
4. **Read everything first** (rule 8.2): every source in full, the published and legacy guides, related guides, recordings and transcripts, and the PG Admin's decisions in the stream's `Decisions.md`.
5. **Write the guide** in the Word file, to the PG Rules and the authoring guide (`templates/`): Part 1 key concepts in the form each needs (3.2), Part 2 topics with Action and Description rows and the navigation pattern (3.1), nested tables only of the three kinds: Fields, Options and Cases (3.6), Part 3 as a quick-access summary (2.4), links to other guides (3.5, `python3 tools/pg_links.py "<guide>.docx" --fix`), roles and never people's names (4.1), no security roles (4.2). Every Part, topic and subtopic starts on a new page (2.3). Fill the version history row (5.5) and the cover. **Nothing invented** (1.1): where a fact is missing, the step names the action without inventing a label, and the gap becomes an item.
6. **Items.** Each gap goes in the register with a stable ID (`G<code>-01`), its place, priority and route (6.1). An open item that needs an answer gets one review comment at the place it matters most, starting with its ID (6.3). Text that speaks to the author uses the ACTION: REVIEW REQUIREMENT style and keeps its comment and item (6.2). Record drafting choices in the register's *Drafting decisions*, not as items.
7. **Preview.** Update the Markdown preview from the Word file.

## 7. Round 1 questions

1. Sort every open item with the table in rule 8.2: close what a source answers, write in what is answered elsewhere, resolve editorial choices, and ask only what is ambiguous, contradictory, or missing and material.
2. Get each item's place reference: `python3 tools/question_locations.py "<guide>.docx"`.
3. Write the questions to rule 8.3: `Q01 — Short topic label (Topic 2 > 2.1 > step 11)`, one or two sentences, then the decision needed. One point per question; usually fewer than ten. If nothing is left to ask, say so and ask for a factual review instead.
4. Start each asked item's review comment with its number, for example *[Q01]*. List the round in the register (section 4), with the route of every open item not asked (8.6).
5. Save the round on the board (`rounds`, id `r-<code>-1`), `status: "draft"`, with `askTo`, `ticket`, `intro` (address the SME, name the guide, say what the answers are for), the `questions` with `ref`, and `outro` (reply against each number, say if any do not apply, assign the ticket back to the PG owner). Never invent recipients, dates or ticket numbers (8.4).
6. Build the review copy in the scratchpad, never in the repository (8.5): `python3 tools/review_copy.py "<CLAUDE- file>" "<scratchpad>/REVIEW COPY-<code>-<Title> PG v<x.y>.docx"`, and send it to the PG owner.

## 8. Finish

1. Run **/final-check** at draft level and fix what it finds.
2. Update the card: `stage: "updating"` (the PG owner reviews the draft and round), `confirmed: false`, version, item counts, `next` (*Review the draft and round 1, then mark the round Ready*), links, and a `log` entry.
3. Commit and push, and open a draft pull request. A change to the guide's folder and its card only is merged by Claude once ready (D-109); a Provisional code in the numbering register, or a new stream folder, waits for the PG Admin. Say which applies.
4. Tell the PG owner, briefly: the draft, how many items, the round's questions, the review copy, and what they do next.

## Never

- Draft before the ticket is linked (7.1), confirm a code, or change the rules, standards or templates.
- Mark a round *Ready* or *Sent*, or move a card to Sent for sign-off, Ready to publish or Published (7.3).
- Commit a review copy or a PDF (5.4, 8.5).
