# Recall a PR in Review for Another User

QUICK REFERENCE GUIDE · Q3405 · PROCUREMENT

> Markdown preview of [`CLAUDE-Q3405-Recall a PR in Review for Another User QRG v0.1.docx`](CLAUDE-Q3405-Recall%20a%20PR%20in%20Review%20for%20Another%20User%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | P2P Shared Services and Procurement Operations. |
| **When** | A PR another user created is In review and must come out of approval: wrong details, wrong approver, or its workflow stopped with an error. The preparer cannot recall it. |
| **Where** | Procurement and sourcing › Purchase requisitions › All purchase requisitions › Workflow › Workflow history |
| **Need help?** | Recall not shown or unavailable? Raise a D365 support ticket or contact P2P Shared Services. |
| **Watch out** | Recall permanently stops the workflow and cannot be undone. The PR must be submitted again, which starts a new workflow from the first approval step. Recall only when the preparer or requester has asked for it or agreed to it. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 340 Procurement (Purchase Requisitions) |

**Description.** Pull a **purchase requisition (PR)** that another user created out of approval, so it can be corrected and resubmitted. **Recall** cancels the PR's **approval workflow**; it does not delete the PR. A preparer recalls their own PR from **Workflow** › **Recall** on the PR: use this guide only when they cannot, or when the workflow has stopped with an error.

## 01 Open the workflow history and check it

1. *Check* the **Entity**: the legal entity the PR was raised in.
2. *Click* **Modules** › **Procurement and sourcing** › **Purchase requisitions** › **All purchase requisitions**.
3. *Find* the PR by its number or name in the **Filter** box.
4. *Check* that its **Status** is **In review** and its **Preparer** is another user.
5. *Select* the PR number to open it.
6. *Click* **Workflow** on the action pane.
7. *Click* **Workflow history**.

   ![The Workflow menu with the Workflow history button](screenshots/fig1-workflow-history.png)
8. *Read* the workflow status summary and the **Status** under **General**.

   > **NOTE** **Stopped (error)** means the workflow failed, for example because no approver was found for an approval step. Recalling clears it, but fix the cause before the PR is resubmitted, or it fails again: correct the **Business Unit** or **Cost Centre** on the PR, or ask for the approval hierarchy to be updated.

## 02 Recall the PR

1. *Click* **Recall** on the action pane. <mark>[Live in Production to be confirmed: item Q3405-01]</mark>

   ![Workflow history: Recall on the action pane, and the Status under General](screenshots/fig2-recall-status.png)

   > **NEED HELP?** **Recall** not shown or unavailable? Raise a D365 support ticket or contact P2P Shared Services.
2. In **Enter a comment**, *type* why the PR is recalled and who asked for it. The comment is optional, but recommended.

   > **EXAMPLE** Recalled at the request of the preparer to correct the cost centre

   ![The Cancel workflow pane](screenshots/fig3-cancel-workflow.png)
3. *Click* **OK**. **Cancel** closes the pane without changing anything.

## 03 Confirm and tell the preparer

1. Lower on the **Workflow history** page, *check* that **Tracking details list** ends with a **Cancellation** entry, **Cancelled by** you; that the last activity in **Tracking details** is **Workflow cancelled**; and that **Work items** is empty.

   ![The Cancellation entry and Workflow cancelled](screenshots/fig4-workflow-cancelled.png)
2. *Tell* the preparer and requester that the PR has been recalled and why. The preparer corrects it and submits it again, which starts a new approval workflow.
3. *Keep* the request for the recall, for example in the P2P Shared Services mailbox.

## 04 Final check

| Check | Confirm |
|---|---|
| Agreed | The preparer or requester asked for the recall or agreed to it. |
| Comment | Says why, and who asked for the recall. |
| Cancellation | **Tracking details** shows **Workflow cancelled**, and **Work items** is empty. |
| Cause fixed | For **Stopped (error)**: the cause is fixed before the PR is resubmitted. |
| Preparer told | The preparer and requester know the PR was recalled, and why. |

---

*Q3405 · V0.1 · 2 pages*
