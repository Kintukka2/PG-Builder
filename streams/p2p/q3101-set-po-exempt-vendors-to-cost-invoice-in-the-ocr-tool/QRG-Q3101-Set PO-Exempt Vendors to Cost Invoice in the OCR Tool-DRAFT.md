# Set PO-Exempt Vendors to Cost Invoice in the OCR Tool

QUICK REFERENCE GUIDE · Q3101 · P2P

> Markdown preview of [`CLAUDE-Q3101-Set PO-Exempt Vendors to Cost Invoice in the OCR Tool QRG v0.1.docx`](CLAUDE-Q3101-Set%20PO-Exempt%20Vendors%20to%20Cost%20Invoice%20in%20the%20OCR%20Tool%20QRG%20v0.1.docx). The Word file is the source.

| Sidebar | |
|---|---|
| **Who** | Procurement Operations and P2P Shared Services, who maintain vendor configuration in the OCR tool. |
| **When** | A vendor is added to or removed from the approved PO exemption list, or you are checking that exempted vendors are set up correctly. |
| **Where** | D365_PR-PA-PO_TransExempt workbook (Procurement SharePoint site); then Invoice capture configuration group assignments › Setup system › Vendors |
| **Need help?** | Not sure whether a vendor is exempt? Check the current ApprovedExemptionList tab: Procurement Operations maintains it. Cannot open or edit the vendor record? Raise a D365 support ticket. |
| **Watch out** | Only vendors on the current ApprovedExemptionList get Cost invoice. Every other vendor keeps a blank Configuration group, so its invoices still need a PO. |
| **Links** | Procedure Guides · Raise a D365 support ticket · 310 Vendor Invoices |

**Description.** Assign the **Cost invoice** configuration group to each vendor on the approved **PO exemption list** in the OCR tool (**Invoice capture configuration group assignments**), so their invoices are captured as **cost invoices** without a purchase order.

## 01 Get the vendor account from the exemption list

1. *Open* the **D365_PR-PA-PO_TransExempt** workbook on the Procurement SharePoint site. `[Link to the workbook to be added: item Q3101-01]`
2. *Open* the latest **ApprovedExemptionList** tab, for example **ApprovedExemptionList_20261123**.
3. *Find* the vendor and *copy* its full vendor account from the **Vendor #** column, including the legal entity prefix.

   ![The Vendor # column and the dated ApprovedExemptionList tabs](screenshots/fig1-exemption-list.png)

   > **EXAMPLE** 100A-VEN000000513, in legal entity 100A.

   > **NOTE** Vendor accounts are set up per legal entity (the prefix, for example 100A or 112A). A vendor exempt in more than one entity has an account for each: update every account the list shows.

## 02 Set the vendor to Cost invoice

1. *Open* the **Invoice capture configuration group assignments** app in Dynamics 365. `[How to open the app to be confirmed: item Q3101-02]`
2. Under **Setup system**, *click* **Vendors**. The **Active Vendors** view lists each vendor with its **Legal entity**, **Vendor account**, **Vendor name** and **Configuration group**.
3. *Click* the arrow on the **Vendor account** column heading, and *click* **Filter by**.
4. *Paste* the vendor account into the box, leaving the condition as **Equals**, and *click* **Apply**.

   ![The Filter by pane](screenshots/fig2-filter-by.png)
5. *Check* that the **Legal entity** and **Vendor name** on the one row left are correct, then *click* the vendor account link.

   ![Active Vendors filtered to one vendor](screenshots/fig3-filtered-vendor.png)
6. On the **General** tab, *type* **cost** in the **Configuration group** field.
7. *Select* **Cost invoice** from the **Configuration Groups** list. The record shows **Unsaved**.

   ![Cost invoice offered in the Configuration group field](screenshots/fig4-cost-invoice.png)
8. *Check* the **Vendor name** and **Legal entity** on the record, so the group is not applied to the wrong vendor.
9. *Click* **Save** on the command bar. The record shows **Saved** and the **Configuration group** shows **Cost invoice**.

## 03 Confirm and clear the filter

1. *Click* the back arrow to return to **Active Vendors**.
2. *Check* that the **Configuration group** column shows **Cost invoice** for the vendor.

   ![Active Vendors showing Cost invoice](screenshots/fig5-active-vendors.png)
3. *Clear* the **Vendor account** filter before you set up the next vendor.

## 04 Remove a vendor that leaves the exemption list

1. *Open* the vendor record, as in section 02, steps 1 to 5.
2. *Click* the **X** next to **Cost invoice** to clear the **Configuration group**.
3. *Click* **Save**.

## 05 Final check

| Check | Confirm |
|---|---|
| On the list | Every vendor set to **Cost invoice** is on the current **ApprovedExemptionList** tab; a vendor removed from it has a blank **Configuration group**. |
| Every entity | Each vendor account the list shows for the vendor is updated. |
| Right vendor | **Vendor name** and **Legal entity** are correct. |
| Saved | The record shows **Saved**, and **Active Vendors** shows **Cost invoice** in the **Configuration group** column. |
| Filter | Cleared before the next vendor. |

> **NEED HELP?** Not sure whether a vendor is exempt? Check the current **ApprovedExemptionList** tab: **Procurement Operations** maintains it. Cannot open or edit the vendor record? Raise a D365 support ticket.

---

*Q3101 · V0.1 · 3 pages*
