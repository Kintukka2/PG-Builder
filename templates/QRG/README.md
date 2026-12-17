# QRG master template

A quick reference guide (QRG) is a short, scannable guide to one task: the steps, the key facts and where to get help (D-128). Every QRG is a Save As copy of one of these masters, completed according to [PG-Rules section 11](../../standards/rules/PG-Rules.md#11-quick-reference-guides). The template changes only as a numbered release the PG Admin approves, recorded below.

| File | Role |
|---|---|
| [`QRG_Word_Template-MASTER TEMPLATE.docx`](QRG_Word_Template-MASTER%20TEMPLATE.docx) | The portrait master. Current release: **1.1**. |
| [`QRG_Word_Template-MASTER TEMPLATE (Landscape).docx`](QRG_Word_Template-MASTER%20TEMPLATE%20(Landscape).docx) | The landscape master, the same layout and styles on A4 landscape. Current release: **1.1**. |
| [`Preview-TEMPLATE.md`](Preview-TEMPLATE.md) | The Markdown preview a new QRG starts with. |
| [`build/`](build/) | The source both masters are built from: `build.js` and `fix.py`, with the white logo. Change the masters there, never by hand. `build.js` also exports `qrgDocument()` and the components, so a QRG can be built from the same parts (see Q3401's `build/`). `add_comments.py` adds a QRG's review comments, anchored round its ACTION notes, after `fix.py`. `/build-qrg` builds a QRG this way (D-134). |

The design was settled on the [QRG mockups canvas](https://claude.ai/artifact/CndN7uuV6b5NjsDfBUgGu2): directions C (page 1) and C3 (later pages).

## Layout

| Part | What it holds |
|---|---|
| Page 1 sidebar | A navy panel down the left edge, in the page header (double-click it to edit). From the top: the logo; **Who**, **When**, **Where**; a divider; **Need help?** (every QRG); **Watch out** (only when there is a trap to flag; delete it otherwise); **Links** at the bottom, which always include *Procedure Guides* and *Raise a D365 support ticket*. |
| Page 1 main area | The top line *QUICK REFERENCE GUIDE · Q[CODE] · [STREAM]*, the title, the **Description** box, then numbered sections (`01`, `02` …) of steps. |
| Later pages | A section break starts them. No sidebar: a slim navy band with the logo, *QUICK REFERENCE GUIDE · Q[CODE]* and the title, then full-width content. A **Need help?** or **Watch out** box that belongs to the page sits on that page. |
| Footer, every page | *For internal use only · © 2026 WiseTech Global*, and *Q[CODE] · V[x.y] · page / pages*. The version appears only here. |

## Styles

| Use | Style |
|---|---|
| Body text | QRG Body |
| Top line | QRG Top Line |
| Title | QRG Title |
| Section heading (`01 Title`) | QRG Heading 1, with the number in the character style QRG Section Number |
| Step | The step table: QRG Step Number in the first column, QRG Step Text in the second; *italic* verbs (QRG Verb) and **bold** UI labels (QRG UI Label) |
| Example, Note, Need help, Watch out boxes | A pale-blue single-cell table with QRG Box Note text and a QRG Box Label (*EXAMPLE*, *NOTE*, *NEED HELP?*, *WATCH OUT*). Each box is its own table, so two boxes never merge. |
| Description box | A grey single-cell table with QRG Box Label and QRG Box Text |
| Field \| What to do, Check \| Confirm tables | QRG Table Header and QRG Table Text |
| Screenshot caption | QRG Caption |
| Sidebar | QRG Sidebar Label (Need help: QRG Sidebar Label Need Help; Watch out: QRG Sidebar Label Watch Out), QRG Sidebar Text, QRG Sidebar Link, QRG Sidebar Divider |
| Later-page band | QRG Band Line, QRG Band Title |
| Footer | QRG Footer |
| Notes to the author | ACTION: REVIEW REQUIREMENT Char (yellow fill, red text), as in PGs |

The fonts are DM Sans and DM Mono, as in the PG master template; the colours are the WiseTech Global palette (navy `#1D1765`, Cobalt `#371EE1`, pale blue `#D7E6FA`, with Violet, Sky and Peach for the sidebar labels).

## Releases

| Release | Date | Change |
|---|---|---|
| 1.0 | 2026-12-12 | First release (D-128): portrait and landscape masters, the page 1 sidebar and the later-page band, the styles above, and the Q-series code in the top line and footer (D-129). |
| 1.1 | 2026-12-13 | Fix, found building the first QRG (Q3401): every style's line height now says *auto*, so a wrapped title and inline screenshots are no longer clipped where a reader takes an unruled line height as exact. Nothing else changes; the build source can now be reused by a QRG's own build. |
