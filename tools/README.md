# Tools

Scripts Claude uses on the Word guides. They need Python 3 with `lxml`; the layout checks also need LibreOffice (`soffice`) and `pdftotext`.

| Script | What it does |
|---|---|
| [`pg_number.py`](pg_number.py) | Proposes the next free guide code in a family from the numbering register, checking the register, the Training Hub and the guide folders; `--other` gives the next O-number; `--record` writes it as *Provisional* for the register owner to confirm (PG-Rules 5.2, D-112). `python3 tools/pg_number.py --family 220`. |
| [`question_locations.py`](question_locations.py) | Reads a Word guide and returns, for each review comment, where it sits as a place reference: *Topic 2 > 2.1 > step 11*, *Part 1 > Key concepts > Settlement* or *Part 3 > report name*. Questions use these references, not pages (PG-Rules 8.3, D-109). `python3 tools/question_locations.py "<guide>.docx"` prints the list. |
| [`review_copy.py`](review_copy.py) | Builds the `REVIEW COPY-` file that goes to the SME with a question round (PG-Rules 8.5): every review comment is taken out, and each comment that starts with a question number, for example *[Q04]*, becomes a small yellow **[Q04]** tag at the end of the text it marked (never inside a heading). Notes to the author stay. `python3 tools/review_copy.py "CLAUDE-220-Customer Payments PG v3.1.docx" "REVIEW COPY-220-Customer Payments PG v3.1.docx"`. Uses [`docx_edit.py`](docx_edit.py). |
| [`pg_links.py`](pg_links.py) | Counts the hyperlinks in a guide and finds each reference to another procedure guide, with where it sits and what it links to (PG-Rules 3.5, D-096). `python3 tools/pg_links.py "<guide>.docx"` reports; `--fix` links every titled reference that has no link to the guide's published file on the Training Hub ([`standards/training-hub/`](../standards/training-hub/README.md)); `--json` prints the data the board's Links pill shows. A reference with no title is reported for rewording. |
| [`install_fonts.sh`](install_fonts.sh) | Installs DM Sans, the font of the master template. Run it once per session before rendering a guide to check its layout; without it LibreOffice uses another font. |
| [`question_pages.py`](question_pages.py) | **Only for the Contents page numbers now.** `python3 tools/question_pages.py "<guide>.docx" --contents --write-contents` renders the guide and writes the page of each heading into its Contents (PG-Rules 2.3, the checklist). Its page lookup for questions is retired: questions point to places, not pages (D-109). |

The renders stay in the scratchpad and are deleted after the check: Claude never commits or sends a PDF (PG-Rules 5.4).
