---
name: build-qrg
description: Take a quick reference guide (QRG) from a source, such as an SOP or a signed-off PG, to a checked v0.1 draft with its code, card, register and preview. Use when someone wants to start, create, build, write or convert something into a QRG or quick reference guide, sends SOPs or a zip of SOPs to turn into QRGs, or pastes an ADO ticket link for a QRG waiting in Initial Ticket Created.
---

# /build-qrg

One guided run from a source to a checked QRG v0.1, following `standards/rules/PG-Rules.md`, section 11 above all. The QRGs built so far are the worked examples: Q3401 and Q3402 to Q3406 in `streams/procurement/`, Q3601 to Q3603 in the same folder, Q3101 in `streams/p2p/`, and Q2201 and Q2202 in `streams/o2c/`.

The person running it is the PG owner: one of the PG owners in `standards/stakeholders/PG_Stakeholder_Register.json`. If they are not listed, say so and stop: the PG Admin adds PG owners.

Several sources at once (a zip of SOPs) make a batch: one QRG per user goal. Steps 1 to 5 run once for the whole batch, with one table and one set of answers; step 6 can run one QRG at a time or in parallel (see *Batches*).

## Picking up again

If the person pastes ADO links, or says the tickets are done, find their QRG cards (`docType: "QRG"`) with no `ticket`, and go to step 5. If more than one could match, ask which.

## 1. Intake

Ask, in one message, only what you do not already have:

- The source for each QRG: an SOP, a signed-off or published PG (and which topic), a recording, or a request such as a Teams note. Ask them to attach or point to it.
- The stream, if the source does not make it clear.
- Who approved the source, and whether it is in use. This decides the path (step 2).
- The SME for questions, if any.

Open every source in full before step 2, images included. Extract a docx's images into the scratchpad (`unzip -o <file> 'word/media/*'`), each source in its own new folder, and look at them.

## 2. Checks

- **One goal per QRG** (11.1). A source that covers two user goals becomes two QRGs; a whole process is a PG, not a QRG. A source that is already a QRG (a code in the register's QRG list, or a folder `streams/*/q<code>-*`) is not built again: say which it is.
- **Overlap** (2.1). Read the previews of the PGs in the same family under `streams/`, and the Training Hub list (`standards/training-hub/`). Where a PG already covers the task, the QRG still stands as its short form (11.1); the PG stays the task's home and the QRG's register says so. Where a PG disagrees with a newer source, the QRG follows the newer source (1.2) and the conflict becomes an item.
- **Path** (11.6). The **approved-source path** applies when all the content comes from an approved source: an SOP the BPO wrote or approved and is in use, or a signed-off or published PG. It skips the SME rounds: Drafting, then the PG owner's `/final-check`, then Ready to publish. Anything else goes through every lane, SME rounds included.
- **Code** (11.5). Pick the family from the QRG's main business outcome (5.2), then run `python3 tools/pg_number.py --qrg <family>`. A task done on a requisition line for the sake of the PO still belongs where its business outcome is; when unsure, follow the nearest built QRG. Never propose a code by hand.
- **Title.** A verb phrase for the user's goal, in title case, short enough for two lines: *Add a Document Reference to a Purchase Order*, *Close Out Remaining Value on an RLPO*. The source's own title is a starting point, not the answer.
- **People** (7.2): the stream's BPO and default approver from the stakeholder register; the SME, suggested from the register. Show them for the PG owner to confirm.

Show the result in one short table (code, title, stream, family, path, source and who approved it, BPO, approver, SME, related PG) and ask the PG owner to confirm before anything is written. Ask in the same message about anything the rules say only the PG Admin can decide, for example a source that names a security role (4.2).

## 3. The ADO ticket

Fill in the fields from `standards/ado/README.md`, ready to copy, one block per QRG:

| Field | Enter |
|---|---|
| Title | `QRG Creation - <code> - <Title>` |
| Description | Two or three sentences: *Quick reference guide:* what the user does and why; then the stream; the source, named as it arrived and who approved it, by name; BPO and approver; the path; and the board link |
| Activity | from the ADO file |
| Assigned To | the PG owner |
| Iteration | from the ADO file |

With several tickets, give the common fields once, then each Title and Description. End with: *When they're created, paste the ticket links here.*

## 4. The card, then wait

- Record each code: `python3 tools/pg_number.py --qrg <family> --record "<Title>" --area <stream> --source "<source, and who approved it>"`. It writes the register as *Provisional*; add the row to the README's *QRG series* table, and refresh the board's `meta/register` (`qrg_series.allocations`) in the same turn. The PG Admin confirms the code (11.5).
- Create the board card (`guides`, id `g-q<code digits>`, for example `g-q3401`): `docType: "QRG"`, `title`, `code`, `streams`, `stage: "intake"`, `confirmed: true`, `assignedTo` (the PG owner), `bpo`, `approver`, `source`, `version` (`<code> · QRG v0.1`), `items`, `links`, `next` (*Create the ADO ticket and paste its link*), and a `history` entry; then a `log` entry with `by: "claude"`. Follow `board/README.md` and the existing QRG cards.
- **Stop here.** Nothing is drafted until the ticket is linked (7.1). Only the PG Admin can waive that, for a named batch. Record the waiver in each register's Ticket field and as a non-blocking item for the ticket.

## 5. Link the ticket

Take the number after `_workitems/edit/` in each link. Put it on the card (`ticket`), with a `history` entry and a `log` entry, and in the register's Ticket field as a link. Close the ticket item if there is one. If `meta/settings.adoPattern` is empty, set it from the link with `{id}` in place of the number.

## 6. Draft

1. **Branch.** Work on the session's development branch.
2. **Folder** (5.1): `streams/<stream>/q<code digits>-<title-slug>/`, holding `sources/` (the source as it arrived, same file name), `build/` and, if used, `screenshots/`. Add the QRG to the stream's README table. Move the card to `drafting`.
3. **Read** everything again with the rules beside it (8.2): the source, the related PGs, and the stream's `Decisions.md`.
4. **Build script.** Copy the build script of the closest built QRG into `build/build_q<code digits>.js` and rewrite its `spec`. The components come from `templates/QRG/build/build.js`: `P`, `box` (EXAMPLE, NOTE, WATCH OUT, Need help), `descriptionBox`, `heading`, `stepTable`, `fieldTable`, `link`, `FORM` (the support ticket form), `PGLIB` (Procedure Guides). Portrait unless the content needs landscape. Then:
   ```
   node streams/<stream>/<folder>/build/build_q<code digits>.js
   python3 templates/QRG/build/fix.py "<CLAUDE- file>"
   python3 templates/QRG/build/add_comments.py "<CLAUDE- file>" streams/<stream>/<folder>/build/comments_q<code digits>.json
   ```
   Run the last line only when the QRG has review comments; keep the JSON in `build/` so a rebuild adds them again. Write those three commands at the top of the build script.
5. **Write the QRG** to section 11 and the rules it points to:
   - **Page 1 sidebar** (11.3): **Who** names roles or teams, never people (4.1) and never a security role (4.2). **When** is the trigger. **Where** is the navigation path, then the page area. **Need help?** always has *Raise a D365 support ticket*, plus the task's contact from the source; a mailbox is linked as `mailto:`. Add **Watch out** only for a real trap. **Links**: the build library adds *Procedure Guides* and *Raise a D365 support ticket*; add each related PG, linked to its Training Hub file with code and title as the text (3.5).
   - **Main area**: the top line `Quick Reference Guide · <code> · <stream>`, the title, the **Description** box (what the task achieves and when, with the key terms in bold), then numbered sections. A later page carries its own Need help or Watch out box when its content needs one (11.3). End with a **Final check** table (Check | Confirm) where the source has a checklist.
   - **Steps** (3.1, 11.4): one action per step, an *italic* verb, **bold** labels exactly as the source shows them. The navigation pattern: *Check* the **Entity**, then *Click* **Modules** › … › …, and *open* the record. A task that starts outside D365 F&O (Excel, another app) starts there instead (3.8). No separate *Locate* steps.
   - **Tables and boxes** (3.6, 11.4): three or more fields in one step make a Field | What to do table; values to choose from make an Option | Meaning table; outcomes that change the next move make an If… | Then… table, with up to four short actions per case. An example value goes in an **EXAMPLE** box and a note in a **NOTE** box, under the step it belongs to. A warning that must not be missed goes in a **WATCH OUT** box.
   - **Screenshots** (3.7, 11.4): only where they help, cropped to the controls the steps use, each with a caption. Crop or blank every person's name, photo or initials, and any personal view name, address, tax number or bank detail. Drop a screenshot you cannot clean.
   - **Leave out** what the reader does not act on: Records/Outputs (fold anything useful into the Description or Final check), Key Roles tables, change-version tables, and any access or permission wording (4.2). US spelling (2.2).
   - **Nothing invented** (1.1). A missing fact the reader needs (a navigation path, a value list, a link, a sentence the source leaves unfinished) becomes an item: an ACTION note in the text, `'a:[What is missing: item <code>-NN]'`, with a review comment from the JSON, starting with the ID (6.2, 6.3). A document the source refers to whose link is not known is an item for the PG owner (3.5).
6. **Register** `<code>-<Title>-Validation.md`, laid out like the built ones: the header table (QRG file, preview, Ticket, Status with the path, People, Code, Template release, Items, Last updated); **Sources** (what the QRG takes from each); **Drafting decisions** (editorial choices, so they are not asked); **Items** (ID, item, location as a place in the QRG, priority B or N, route, status); **Question rounds** (*None: approved source (11.6)*, or the rounds); **Versions of the QRG** (release 1.x has no version history table, so versions live here and on the card, 11.5).
7. **Preview** `QRG-<code>-<Title>-DRAFT.md`, laid out like the built ones: the sidebar as a table, then the page content, from the Word file.

## 7. Check

1. **Look at it.** Render it in the scratchpad only, never in the repository (5.4): `python3 /mnt/skills/public/docx/scripts/office/soffice.py --headless --convert-to pdf <copy>.docx`, then `pdftoppm -r 60 -png`. Open every page and check four things. Nothing is clipped. The sidebar's Links block fits. Screenshots are legible. No name shows anywhere. Fix it and build again until it is clean, then delete the PDF.
2. `python3 /mnt/skills/public/docx/scripts/office/validate.py "<CLAUDE- file>"` passes.
3. Run **/final-check** at draft level (`python3 tools/pg_check.py "<CLAUDE- file>"`) and fix what it finds. A Provisional code is a WARN until the PG Admin confirms it.
4. **Questions** (approved-source path skipped): when the QRG goes through every lane, write round 1 to section 8, as `/build-pg` step 7 does, with place references like *Section 02 > step 4*.

## 8. Finish

1. Update the card: `stage: "drafting"`, `confirmed: false`, version, item counts (`open`, `blocking`, `comments`), links, `next` (*Close the blocking items, then run /final-check at final level*, or *Review the draft and round 1*), a `history` entry and a `log` entry.
2. Commit and push, and open a draft pull request. A change to the QRG's folder and its card only is merged by Claude once ready (D-109). A Provisional code in the numbering register, or a stream README, waits for the PG Admin. Say which applies.
3. Send the PG owner the Word file(s) if they ask, and tell them, briefly, per QRG: pages, blocking items, the related PG and any overlap or conflict, and what they do next.

## Batches

For several QRGs, steps 1 to 5 stay with you. Step 6, for each QRG, can go to parallel agents, two QRGs each. Give them:
- a written brief: these steps; the facts from steps 2 to 5; the rules that bite on their sources; the models to copy; *never commit or touch shared files*; *report back pages, sidebar, sections, items, what was dropped and why*.
- the folders already made, each with its source in `sources/`.

Agents never touch the numbering register, READMEs, `Decisions.md` or the board; you do those. Look at every rendered page yourself before you commit a QRG, above all where its source showed people's names.

## Never

- Draft before the ticket is linked (7.1), unless the PG Admin waived it for that batch.
- Confirm a code, or change the rules, standards or templates.
- Name a person or a security role in the QRG (4.1, 4.2).
- Mark a round *Ready* or *Sent*, or move a card to Sent for sign-off, Ready to publish or Published (7.3).
- Commit a PDF, a review copy or a scratch file (5.4, 8.5).
