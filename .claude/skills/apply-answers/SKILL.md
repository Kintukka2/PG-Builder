---
name: apply-answers
description: Apply an SME's answers to a guide, raise its version, and draft the next round of questions. Use when someone says an SME answered, pastes answers to a question round, or a round on the board is marked answered.
---

# /apply-answers

Apply one round of answers to the Word guide and its register, following `standards/rules/PG-Rules.md` (rules 5.5, 8.6 and 8.7), then draft the next round.

Only the guide's PG owner (the card's assignee) runs this. If the person is not the assignee, say who is, and suggest /take-over.

## 1. Find the round and the answers

- The guide: a code, title or file. Its folder under `streams/`, its newest `CLAUDE-` Word file, its register and its card.
- The round: the card's latest round with status `answered`, or the round the person names. The answers: the round's `answer` field, text the person pastes, or a file or reply they attach.
- Match each answer to its question number. If an answer cannot be matched, ask.

## 2. Read before applying

Read the answers against the guide, the register and the sources. For each question decide, with the person where it is unclear:

- **Closes the item:** the reply gives the missing fact, makes an explicit scope decision, or agrees to keep the source wording (8.7).
- **Partly closes it:** apply what it gives; the rest stays open and is carried to the next round under the same question number.
- **Does not close it:** carried forward as it is.
- **Changes something else:** check the roles, prerequisites, approvals and reports it affects (8.7).

A question about a security role is closed under rule 4.2, whatever the answer.

## 3. Raise the version

The draft went out for review, so this round moves it up one minor version (5.5):

1. `python3 tools/pg_bump.py "<guide>.docx"` renames the Word file (v3.1 → v3.2) and updates every link to it in the repository.
2. Add a version history row in the Word file: **Author/s** lists the SME first, then the PG owner (`SME; PG owner`), and **Description of change** is a few words, for example *SME round 1 answers (draft)*.

## 4. Apply

1. Write each answer into the Word guide, to the PG Rules. Nothing beyond what the answer and the sources say (1.1).
2. Remove the review comment and any ACTION note of each closed item. A partly closed item keeps its comment, reworded to what is still open.
3. Register: close each item with the date and the answer, record partly closed items, add any new items the answers raise (new IDs, never reused), and add a row to *Versions of the guide* listing what changed.
4. Update the Markdown preview from the Word file.

## 5. The next round

1. Sort every item still open with the table in rule 8.2. Never ask again for what a source or an answer already confirms (8.7).
2. Carried questions keep their original numbers; new questions take the next number. A closed number is never reused (8.6).
3. Write the questions to rule 8.3 with place references from `python3 tools/question_locations.py "<guide>.docx"`. If nothing is left to ask, say so and draft a request for the SME's factual review instead.
4. Start each asked item's review comment with its number. List the round in the register.
5. Save the round on the board (`rounds`, id `r-<code>-<n>`), `status: "draft"`, with intro and outro as in rule 8.4. Set the answered round to `closed`.
6. Build the review copy in the scratchpad (8.5): `python3 tools/review_copy.py "<CLAUDE- file>" "<scratchpad>/REVIEW COPY-<code>-<Title> PG v<x.y>.docx"`, and send it to the PG owner.

## 6. Finish

1. Run **/final-check** at draft level and fix what it finds.
2. Update the card in the same turn: `stage: "updating"`, `confirmed: false`, the new version and Word link, item counts, `next` (*Review v<x.y> and round <n>, then mark the round Ready*), and a `log` entry with `by: "claude"`.
3. Commit and push, and open a draft pull request. Changes to the guide's folder and its card only are merged by Claude once ready (D-109). Say so.
4. Tell the PG owner, briefly: what each answer changed, which items closed and which carry forward, the new version, the next round and the review copy.

## Never

- Close an item the answer does not settle (8.7).
- Mark a round *Ready* or *Sent*, or move a card to Sent for sign-off, Ready to publish or Published (7.3).
- Commit a review copy or a PDF (5.4, 8.5).
