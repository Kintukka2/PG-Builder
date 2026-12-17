# Working rules for Claude in this repository

The rules for building guides are in one file, owned by Daniel Moreira and shared with everyone who builds guides. Follow them in full:

@standards/rules/PG-Rules.md

This file holds only how Claude works in the repository.

## Decisions (D-109)

Every decision ID is in the [decision log](standards/decisions/README.md). A new decision takes the next ID there first, then goes into the `Decisions.md` of the stream it concerns. A new or changed rule goes into `standards/rules/PG-Rules.md` in the same change, and bumps its version. IDs are never reused.

## Pull requests: who merges (D-109)

Claude merges a pull request it opens only when it changes nothing but the author's own guide files (the guide's folder under `streams/` and its board card), once it is ready: no merge conflict, every check that runs on it passed, and no review comment left open. A pull request that changes CLAUDE.md, `standards/`, `templates/`, `tools/`, `board/` or the repository layout waits for the PG Admin to review and merge. Claude says which applies when it opens the pull request. [`.github/CODEOWNERS`](.github/CODEOWNERS) names the PG Admin as reviewer for everything except a guide's own folder (D-112).

## The board (D-068)

The [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf) page code is [`board/PG-Board.html`](board/PG-Board.html); its data is in the board's database ([`board/README.md`](board/README.md)).

- **Start of a session that touches guides:** read what changed since `meta/sync.lastSyncAt`: `log` entries not written by `claude`, rounds with status `answered`, and meetings with `processed: false`. Carry them into the repository, then set `meta/sync.lastSyncAt`.
- **Every change Claude commits to a guide updates its card in the same turn:** lane, version, next action, item counts and links, plus a `log` entry with `by: "claude"`.
- **Lanes:** Claude never moves a card to Sent for sign-off, Ready to publish or Published, and never marks a round sent, unless the PG Admin says it happened. A lane Claude infers gets `confirmed: false`.
- **Numbering and stakeholders** are read-only on the board. When the register in `standards/numbering/` or `standards/stakeholders/` changes, refresh `meta/register` or `meta/stakeholders` in the same turn. When `standards/rules/PG-Rules.md` changes, refresh `meta/rules` from `tools/board_rules.py`, which the PG Rules tab shows.
- **Page code:** before republishing the board, read the live version and work from it.

## Guided commands (D-114, D-134)

The skills in [`.claude/skills/`](.claude/skills/) are the PG owners' commands: `/my-guides` (what is assigned to me), `/take-over` (assign a guide and brief me) and `/final-check` (rule 10, at draft or final level). `/build-pg` (intake, code, ADO ticket, first draft and round 1 questions), `/build-qrg` (a quick reference guide from an SOP or a signed-off PG: code, ADO ticket, card and checked v0.1 draft, one QRG or a batch) and `/apply-answers` (apply a round, raise the version, draft the next round) run /final-check at draft level when they finish. Each command follows these rules and the PG Rules; none moves a card into sign-off, changes the rules, standards or templates, or confirms a code.

## Tools

The scripts in [`tools/`](tools/README.md): `pg_number.py` (proposes the next free code, D-112, or Q-code with `--qrg`, D-129), `pg_check.py` (the mechanical checks behind /final-check, D-114), `pg_new.py` (a new guide's folder from the template), `pg_bump.py` (the next version, with every link updated), `board_rules.py` (the PG Rules for the board's PG Rules tab), `build_generator.py` (the PG Generator plugin, from [`generator/`](generator/README.md): rebuild and offer to republish it when the rules, template or Training Hub links change), `pg_links.py` (links to other guides), `review_copy.py` (the `REVIEW COPY-` file), `question_locations.py` (where each review comment sits, for question references), and `docx_edit.py`. Render a PDF only in the scratchpad, to check layout or refresh the Contents page numbers, then delete it: never commit or send one (D-064).
