---
name: pg-promote
description: Hand a Generator draft over to the PG Builder so it gets a code, an owner, SME questions, review and sign-off. Use when a Generator draft needs to go to an SME, a reviewer or an approver, or be published on the Training Hub.
argument-hint: "<the Generator draft's Word file>"
---

# /pg-promote

A Generator draft is untracked. Before it goes to an SME, a reviewer or for sign-off, it joins the PG Builder: it gets a code from the numbering register, a PG owner, a card on the PG Builder Board and an ADO ticket, and its open points become SME questions. This command prepares the handover; a PG owner takes it from there.

## 1. Check it first

Run `/pg-check` on the draft. Fix anything that fails, so the PG owner starts from a clean draft.

## 2. Write the handover note

Write a short note the person can paste into an email or a Teams message to the PG Admin (Daniel Moreira) or a PG owner:

- **Guide:** the working title, the stream, and the task and role it covers.
- **Draft:** the file name, and that it is a Generator draft (v0.1, code TBC).
- **Sources:** what it was written from, and where those sources are.
- **Open points:** the numbered list of gaps marked in the draft.
- **Ask:** *Please promote this draft: give it a code and an owner, and start the SME questions.* Name the SME, BPO or approver only if the person already knows them.

## 3. Say what happens next

- The PG owner runs `/build-pg` in the PG Builder with this draft and its sources. It proposes the code, fills in the people, raises the ADO ticket and turns the open points into SME questions.
- The draft keeps its content; the file is renamed with its code when it is promoted.
- From then on the guide is tracked on the PG Builder Board, and the SME questions, review and sign-off follow the full PG Rules.

Attach the draft and its sources to the message. Do not send the draft to an SME or approver yourself before it is promoted.
