---
name: my-guides
description: Show a PG owner the guides assigned to them on the PG Builder Board and what to do next on each. Use when someone asks what is on their plate, what they are working on, or which guides are theirs.
---

# /my-guides

Read-only. Changes nothing.

1. **Who is asking.** Use the name the person gave. If they have not said, ask which PG owner they are; the PG owners are listed in `standards/stakeholders/PG_Stakeholder_Register.json` (stream `PG owners`).
2. **Read the board.** With the ArtifactData tool, list the `guides` and `rounds` collections of the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf). Keep the cards whose `assignedTo` is that person. Leave out Published and Withdrawn unless they ask.
3. **Show them**, one row per card, most urgent first (Updating draft, then Drafting, Initial Ticket Created, Waiting for SME feedback, Sent for sign-off, Blocked):

| Guide | Lane | Version | Ticket | Questions | Next action | Next command |
|---|---|---|---|---|---|---|

   - **Questions:** the open round's status, for example *Draft: 6 questions to review*, *Sent, awaiting SME*, *Answers to apply*.
   - **Next command:**
     - no ticket linked: finish the ticket, then `/build-pg` picks up from there;
     - answers back: `/apply-answers`;
     - a draft or round to review: review it, then mark the round Ready on the card;
     - before sign-off: `/final-check` at final level;
     - waiting on someone else: nothing to do, and say who.
4. **Unassigned cards.** End with one line: how many cards have no assignee, and that `/take-over` assigns one.
