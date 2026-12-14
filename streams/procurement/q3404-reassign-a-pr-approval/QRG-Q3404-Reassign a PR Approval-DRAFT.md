# Reassign a PR Approval

QUICK REFERENCE GUIDE · Q3404 · PROCUREMENT

> Markdown preview of [`CLAUDE-Q3404-Reassign a PR Approval QRG v0.1.docx`](CLAUDE-Q3404-Reassign%20a%20PR%20Approval%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | P2P Shared Services and Procurement Operations. |
| **When** | A PR is In review and its approver is on leave, has left the business or is not the right person. |
| **Where** | Procurement and sourcing › Purchase requisitions › All purchase requisitions › Workflow › Workflow history |
| **Need help?** | Reassign not shown or unavailable? Raise a D365 support ticket or contact P2P Shared Services. Not sure who should approve? Confirm with the requester or cost center owner first. |
| **Watch out** | PR routed to the wrong approver because its Business Unit or Cost Centre is wrong? Do not reassign: recall the PR, correct it and resubmit it. Never reassign to the PR's preparer or requester, or to yourself. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 340 Procurement (Purchase Requisitions) |

**Description.** Move a pending **purchase requisition (PR) approval** to another approver, so the PR is not held up when the approver is unavailable. **Reassign** moves only the **work item** you select and does not change any approval limit.

## 01 Find the work item

1. *Check* the **Entity**: the legal entity the PR was raised in, for example **100A**. A PR is only visible in its own entity.
2. *Click* **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **All purchase requisitions**.
3. *Find* the PR by its number or name in the **Filter** box. Only a PR with the **Status** **In review** has work items to reassign.
4. *Select* the PR number to open it.
5. *Click* **Workflow** on the action pane.
6. *Click* **Workflow history**.

   ![The Workflow menu with the Workflow history button](screenshots/fig1-workflow-history.png)
7. *Check* under **General** that the **Status** is **Pending**, and whether it is **Escalated**.
8. In **Work items**, *select* the row of the approver whose work item needs to move.

   > **NOTE** A PR can have several pending work items at once. Check each one and reassign only the approver that needs to change.

   ![Work items: the selected row and Reassign above the grid](screenshots/fig2-work-items-reassign.png)

## 02 Reassign the work item

1. *Click* **Reassign**. The **Reassign work item** pane opens. <mark>[Live in Production to be confirmed: item Q3404-01]</mark>

   > **NEED HELP?** **Reassign** not shown or unavailable? Raise a D365 support ticket or contact P2P Shared Services. Not sure who should approve? Confirm with the requester or cost center owner first.
2. In **User**, *select* the new approver: start typing their name or user ID, then pick them from the lookup.

   > **NOTE** The new approver must hold the approval level for the PR amount: **L1** up to USD 25k, **L2** USD 25k to 100k, **L3** over USD 100k. Never the PR's preparer or requester, or yourself.
3. *Check* that **Name** shows the person you expect.
4. *Enter* in **Comment** why the work item is reassigned and who confirmed it.

   > **EXAMPLE** Approver on leave until 1/12, reassigned to delegate as confirmed by requester

   ![The Reassign work item pane](screenshots/fig3-reassign-pane.png)
5. *Click* **Reassign**. **Cancel** closes the pane without changing anything.

   ![The Reassign and Cancel buttons](screenshots/fig4-reassign-button.png)

## 03 Confirm and tell the new approver

1. *Refresh* the **Workflow history** page. <mark>[Result not yet seen in a recording: item Q3404-02]</mark>
2. *Check* that **Work items** shows the new approver against the work item, and **Tracking details** shows the reassignment.
3. *Tell* the new approver the PR is waiting for them.
4. *Keep* the confirmation of the correct approver with the request, for example in the P2P Shared Services mailbox.

## 04 Final check

| Check | Confirm |
|---|---|
| Work item | Only the approver who needed to change was reassigned. |
| Approval level | The new approver holds the level for the PR amount. |
| No self-approval | The new approver is not the preparer, the requester or you. |
| Comment | Says why, and who confirmed the new approver. |
| Result | **Work items** and **Tracking details** show the new approver. |
| Approver told | The new approver knows the PR is waiting. |

---

*Q3404 · V0.1 · 2 pages*
