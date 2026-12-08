# PG Generator: plugin sources

The **PG Generator** is an organization plugin for people who need a D365 procedure guide drafted in the house template without the full PG Builder workflow: no board, no SME rounds, no register, no versions. It is the Generator tier of the sharing plan (D-118).

| Command | What it does |
|---|---|
| `/pg-draft` | Writes a guide in the master template from the person's sources, following PG Rules 1 to 4 and 6.2. Every gap gets a note to the author and a comment; the draft is stamped *Generator draft: not tracked*. |
| `/pg-check` | Runs `pg_check.py` and the judgement checks of rule 10. |
| `/pg-promote` | Prepares the handover to a PG owner, who runs `/build-pg` with the draft as a source: code, ticket, card and SME questions follow. |

## What is here

Only what the plugin adds: the three commands in [`skills/`](skills/) and the plugin's readme ([`PLUGIN-README.md`](PLUGIN-README.md)). Everything else (the template, authoring guide, PG Rules, Training Hub links, numbering register, the names from the stakeholder register, and the checking tools) is copied from the repository when the plugin is built, so it never drifts from the method.

## Build and publish

```
python3 tools/build_generator.py --out <scratch folder> --version <x.y.z> --zip
```

This builds `<scratch folder>/pg-generator` and, with `--zip`, `<scratch folder>/pg-generator-<x.y.z>.zip`. Share it one of two ways:

- **Zip (pilot):** each person uploads the zip in Claude: Settings, Plugins, Upload a plugin. Use the zip the script writes: Windows PowerShell 5.1's `Compress-Archive` stores paths with backslashes, which the uploader rejects as *invalid characters*.
- **Organization:** publish the `pg-generator` folder with Claude's PublishPlugin tool, from the Claude app or a terminal on your own computer (not from a cloud session). An administrator approves it, or it is published at once where the organization skips review.

The build is never committed.

Rebuild and republish when the PG Rules, the master template, the authoring guide or the Training Hub link list change, or when a command here changes. Raise the minor version for content changes and the patch version for fixes. `BUILD.json` in the plugin records the commit, the PG Rules version and the template release it was built from.
