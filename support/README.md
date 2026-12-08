# Support documents

Documents for the people who build guides: quick references, how-tos and onboarding material. They explain the PG Builder; they are not procedure guides, so the guide rules on file names and PDFs (PG-Rules 5.3, 5.4) do not apply to them (D-118).

| Document | For | Source |
|---|---|---|
| [PG Builder Commands - Cheat Sheet.pdf](PG%20Builder%20Commands%20-%20Cheat%20Sheet.pdf) | PG owners: the five guided commands, who does what, how a guide moves and how to send SME questions on the board. One A4 page. | [HTML](PG%20Builder%20Commands%20-%20Cheat%20Sheet.html) |

## Changing a document

Edit the HTML source, then render the PDF again and commit both:

```
bash tools/install_fonts.sh
node support/render.js "support/PG Builder Commands - Cheat Sheet.html"
```

Update the cheat sheet whenever a command, a board button or the PG Rules change what it says. Its date and the PG Rules version are in the header.
