---
name: pg-draft
description: Draft a D365 procedure guide in the master template from your sources, as an untracked Generator draft. Use when someone needs a procedure guide, a PG, a how-to or work instructions for a D365 task in the house template, and is not working in the PG Builder repository.
argument-hint: "<the task or process the guide covers>"
---

# /pg-draft

Write one D365 procedure guide (PG) in the master template, from the person's sources, following the PG Rules. The result is a **Generator draft**: a Word file in the right template, with every gap marked, that nobody tracks yet. When it needs SME questions, review or sign-off, it is promoted (`/pg-promote`).

The plugin's files are two folders above this skill's base directory (the plugin root). Everything below is relative to it:

| What | Where |
|---|---|
| The master template | `templates/PG_Word_Template-MASTER_TEMPLATE.docx` |
| How to complete it | `templates/PG_Template_Authoring_Guide_v2.docx` |
| The rules | `standards/rules/PG-Rules.md`: sections 1 to 4 and 6.2 apply to a Generator draft. Sections 5 and 7 to 10 (codes, tickets, SME rounds, review and sign-off) apply after promotion. |
| Published guides to link to | `standards/training-hub/README.md` |
| The checker | `tools/pg_check.py` (needs Python 3 with `lxml`) |

## 1. Ask

In one message, ask only what you do not already have:

- The task or process, and who does it (the role, never a person's name).
- The stream: O2C, P2P, Procurement, R2R, Tax or General.
- The sources: recordings or transcripts, screenshots, existing documents, notes. Ask them to attach them.

If no source is given, say that a guide is written from sources (rule 1.1) and ask for one. Do not write from general knowledge of D365.

## 2. Check it is not already covered

Read `standards/training-hub/README.md`. If a published guide already covers the task (rule 2.1: a task lives in one guide only), say which, with its link, and ask whether they still want a separate draft.

## 3. Read first

Read the sources in full, then the authoring guide and rules 1 to 4 and 6.2. The sources are the only truth for the process (1.1).

## 4. Write the guide

1. Copy the master template to `CLAUDE-TBC-<Title> PG v0.1.docx`, in the folder the person works in (or your output folder). `TBC` stands in for the code until the guide is promoted. Never edit the template itself.
2. Complete it as the authoring guide shows, keeping the template's styles:
   - **Part 1**: what the reader needs to know. Key concepts in the form each needs (3.2).
   - **Part 2**: one topic per task. Action and Description rows, one action per row, an *italic* verb and **bold** UI labels, the boundary rows, the navigation pattern (3.1). Nested tables only of the three kinds: Fields, Options and Cases (3.6). A topic done outside D365 is a procedure too: the Off-system callout, PROCESS START with Responsibility, numbered steps, the file linked in the step that opens it, and the hand-off to the next topic (3.8). Every Part, topic and subtopic starts on a new page (2.3).
   - **Part 3**: a quick-access summary of the reports (2.4).
   - Roles, never people's names (4.1). No security roles; access through the manager's D365 profile request, problems raised as a D365 support ticket with the BAU Support team (4.2, D-130). No Favorites reminders (4.3).
   - A reference to another published guide is a link to it, with its code and title (3.5).
   - The version history: one row, `0.1`, the person's name, *Generator draft*.
3. **Mark every gap.** Where a fact is missing (a label, a value, an approval, a step), write the action without inventing it, and add a note to the author in the **ACTION: REVIEW REQUIREMENT** style with a Word comment saying what is needed (6.2). Keep a numbered list of these open points as you go.
4. **Stamp it.** The first paragraph of Part 1 is a note in the ACTION: REVIEW REQUIREMENT style: *Generator draft: not tracked. Promote before review or sign-off.*

To edit the Word file, work on its XML with Python (`zipfile` and `lxml`) or `python-docx`, copying the paragraphs and table rows of the template so its styles carry over.

## 5. Check

Run `python3 tools/pg_check.py "<file>.docx"` from the plugin root (draft level), and fix what it flags. Then read the guide for what a script cannot check: nothing invented, one action per row, the navigation pattern, no separate Locate steps (rule 10, judgement list). If Python or `lxml` is not available, do these checks by reading the guide.

## 6. Hand it over

Give the person the Word file, and say briefly:

- what the guide covers, and how many open points are marked, with the list;
- that it is an untracked Generator draft;
- that to send it to an SME, a reviewer or for sign-off, they run `/pg-promote`.

## Never

- Invent a D365 step, label, value, role or approval (1.1).
- Name a person in the guide, or a security role (4.1, 4.2).
- Give the draft a code, or call it reviewed, approved or published. Codes and sign-off come with promotion.
