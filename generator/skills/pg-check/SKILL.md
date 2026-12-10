---
name: pg-check
description: Check a D365 procedure guide Word file against the PG Rules and list what to fix. Use when someone asks whether their PG or Generator draft follows the template and rules, or before they promote it.
argument-hint: "<the guide's Word file>"
---

# /pg-check

Check one procedure guide against the PG Rules and report what passes and what to fix. The plugin's files are two folders above this skill's base directory (the plugin root).

## 1. The mechanical checks

Run from the plugin root:

```
python3 tools/pg_check.py "<guide>.docx"
```

It checks the file name and version history, list styles, nested tables, off-system topics, page breaks, people's names, security roles and the support route, Favorites reminders, notes to the author and comments, template prompts, links to other guides and the Additional Resources links. In a Generator draft, three results are expected and are not problems: the code warning (a Generator draft is `TBC` until it is promoted), notes to the author, and review comments. Leave them out of the list of things to fix.

If Python 3 with `lxml` is not available, read the guide and check the same points by hand against rule 10 of `standards/rules/PG-Rules.md`.

## 2. The judgement checks

Read the guide for what a script cannot check (rule 10, judgement list):

- Nothing invented: every step, label, value, role and approval comes from a source, or carries a note to the author (1.1).
- One action per row, an italic verb, bold UI labels; the navigation pattern; no separate Locate steps (3.1).
- Key concepts in the form the content needs (3.2); Part 3 a quick-access summary (2.4).
- The Generator stamp is the first paragraph of Part 1.

## 3. Report

One table, every line PASS, WARN or FAIL, with where and the fix:

| Status | Check | Where | Fix |
|---|---|---|---|

Then one line: **Ready to promote**, **Ready after the warnings**, or **Not ready: N to fix**. Offer to fix the safe ones (list styles, page breaks, links, the file name) if the person agrees.
