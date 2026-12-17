---
name: final-check
description: Check a PG Word guide against the PG Rules before it goes to an SME, a reviewer or sign-off. Use when someone asks whether a guide is ready, says "final check", or before a guide is sent. Runs at draft level automatically after /build-pg, /build-qrg and /apply-answers; the PG owner runs it at final level before sign-off or publication.
---

# /final-check

Check one guide against rule 10 of `standards/rules/PG-Rules.md` and report what passes and what to fix.

## 1. Which guide and which level

- The guide: a code (`240`), a title or a file. Find its folder under `streams/` and its working Word file (`CLAUDE-<code>-… PG v<x.y>.docx`). If more than one Word file is there, use the highest version.
- A quick reference guide (QRG, PG-Rules section 11) works the same way: a code (`Q3401`), a title or a file; its working file is `CLAUDE-Q<4 digits>-… QRG v<x.y>.docx`.
- The level:
  - **draft** (default): a draft going to an SME. Notes to the author and review comments are allowed.
  - **final**: before reviewers, sign-off or publication. No notes, no comments, no prompts, no `TBC`, code confirmed. Use it when the person says final, sign-off, publish or reviewer.

## 2. The mechanical checks

Run:

```
python3 tools/pg_check.py "<guide>.docx" --level <draft|final>
```

It checks the file name and version history, list styles, nested tables, off-system topics, page breaks, people's names (against the stakeholder register), security roles and the support route, Favorites reminders, notes to the author, review comments, template prompts, links to other guides and the Additional Resources links.

For a QRG it runs the QRG checks instead of the PG-only ones (11.6): the file name and Q-code (11.5; the code must be Assigned at final level), the top line, the page 1 sidebar (Who, When, Where, Need help?, an optional Watch out, Links with *Procedure Guides* and *Raise a D365 support ticket*), the later-page band and the footer (11.3), and the boxes and tables (11.4). The shared checks run on both.

## 3. The judgement checks

Read the guide and check what a script cannot:

- Nothing invented (1.1): every step, label, value, role and approval has a source or an item in the register.
- One action per row, an italic verb, bold UI labels (3.1).
- The navigation pattern and its exceptions; no separate Locate steps; where the role has its own method, the guide says what, not how (3.1).
- Key concepts in the form the content needs (3.2).
- Part 3 is a quick-access summary (2.4).
- For a QRG, in place of Key concepts and Part 3: one user goal (11.1); each later-page callout sits on its page (11.3); screenshots cropped, captioned and free of names (11.4).
- Responsibility names a role (4.2).
- Draft level: each review comment matches an open item in the register, one per item (6.3); each note to the author has its comment and item (6.2).
- The board card: ticket linked (7.1), BPO and approver filled in (7.2), version and Word link match the file (5.5).
- Open question rounds on the card use place references, not pages (8.3).

## 4. Report

One table, every line PASS, WARN or FAIL, with where and the fix:

| Status | Check | Where | Fix |
|---|---|---|---|

Then a one-line verdict: **Ready**, **Ready after the warnings are looked at**, or **Not ready: N to fix**.

Offer to fix the safe ones (list styles, page breaks, links with `tools/pg_links.py --fix`, the file name). Fix them only when the person agrees, and only when they own the guide (the card's assignee). Never send, publish or move a card into sign-off: those belong to the PG Admin (7.3).
