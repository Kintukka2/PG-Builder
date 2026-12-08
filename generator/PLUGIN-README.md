# PG Generator

Draft a D365 procedure guide (PG) in the house template, following the PG Rules, without the full PG Builder workflow. For anyone in change and training who needs a guide drafted.

| Command | What it does |
|---|---|
| `/pg-draft` | Writes a guide in the master template from your sources: Part 1 key concepts, Part 2 procedures, Part 3 reports. Every gap is marked for the SME. |
| `/pg-check` | Checks a guide against the PG Rules and lists what to fix. |
| `/pg-promote` | Prepares the handover when the draft needs SME questions, review or sign-off. |

## What a Generator draft is

A Word file named `CLAUDE-TBC-<Title> PG v0.1.docx`, stamped *Generator draft: not tracked*. It has no code, no owner and no card on the PG Builder Board, and nobody reviews it until it is promoted. Before it goes to an SME, a reviewer or an approver, run `/pg-promote`: a PG owner gives it a code, an ADO ticket and a card, and the full workflow takes over.

## What is inside

- `templates/`: the master template and its authoring guide.
- `standards/rules/PG-Rules.md`: the PG Rules. Sections 1 to 4 and 6.2 apply to a Generator draft.
- `standards/training-hub/`: the published guides and their links, for links between guides.
- `standards/numbering/`, `standards/stakeholders/`: what the checker reads (codes, and the names a guide must not use).
- `tools/`: the checker (`pg_check.py`) and the link checker (`pg_links.py`). They need Python 3 with `lxml`.

`BUILD.json` says which version of the rules and template this copy was built from.

## Questions

The PG Admin, Daniel Moreira. This plugin is built from the PG Builder repository; do not edit it by hand.
