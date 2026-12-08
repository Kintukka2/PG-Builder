---
name: take-over
description: Assign a guide's board card to a PG owner, assigned or not, record the handover in the card's history, and brief them on where it stands. Use when someone says they are taking, picking up or taking over a guide.
---

# /take-over

Assign a guide to a PG owner and brief them (PG-Rules 7.4, D-114).

1. **Who and which guide.** The person must be one of the PG owners in `standards/stakeholders/PG_Stakeholder_Register.json` (stream `PG owners`). If they are not, stop and say the PG Admin adds them to the register first. Find the card on the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf) by code or title.
2. **Assign it.** Unassigned or assigned to someone else, no confirmation is needed. With ArtifactData, update the card's `assignedTo` (pin the write to the version you read) and add a `log` entry with `by: "claude"`, the current time in `at`, and who took it from whom, for example *Taken over by Ken Lee from Daniel Moreira*. The entry shows in the card's Recent updates. If the card had another assignee, say so in the briefing, so the person knows whose work they are picking up.
3. **Brief them** from the card, the guide's folder under `streams/` and its validation register:
   - the guide, its code, version, lane and ticket;
   - the BPO and approver;
   - open items in the register, how many are blocking;
   - the question round: its status and questions;
   - the files: Word guide, preview, register;
   - the next action, and the command for it (`/apply-answers`, `/final-check`, or review the draft and round).
4. **Nothing else changes.** Do not move the lane, edit the guide or mark a round. Those come with the next command.
