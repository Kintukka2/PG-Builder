---
name: take-over
description: Assign a guide's board card to a PG owner and brief them on where it stands. Use when someone says they are taking, picking up or taking over a guide.
---

# /take-over

Assign a guide to a PG owner and brief them (PG-Rules 7.4, D-113).

1. **Who and which guide.** The person must be one of the PG owners in `standards/stakeholders/PG_Stakeholder_Register.json` (stream `PG owners`). If they are not, stop and say the owner adds them to the register first. Find the card on the [PG Builder Board](https://claude.ai/artifact/5GPzzPrEYyUSAn12EBgWLf) by code or title.
2. **Assigned to someone else?** Taking over an assigned guide is agreed beforehand. Say who has it now and ask the person to confirm it was agreed with them or with the owner. Go on only after they confirm, and record that in the log entry.
3. **Assign it.** With ArtifactData, update the card's `assignedTo` (pin the write to the version you read) and add a `log` entry with `by: "claude"`, for example *Taken over by Ken Lee from Daniel Moreira, as agreed*.
4. **Brief them** from the card, the guide's folder under `streams/` and its validation register:
   - the guide, its code, version, lane and ticket;
   - the BPO and approver;
   - open items in the register, how many are blocking;
   - the question round: its status and questions;
   - the files: Word guide, preview, register;
   - the next action, and the command for it (`/apply-answers`, `/final-check`, or review the draft and round).
5. **Nothing else changes.** Do not move the lane, edit the guide or mark a round. Those come with the next command.
