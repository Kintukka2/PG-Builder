> Text extraction of *WiseTech SKSoft Direct Debit Configuration Document.docx* (v1.0, June 2026), received 17 December 2026. Screenshots are left out, and company and customer bank identifiers are masked as [redacted]. The original is on the Atlas SharePoint site (SKSoft Direct Debit BAU handover).

**SKSoft Direct Debit**

inside Microsoft Dynamics 365 Finance & Operations

**Configuration Document**

**Wisetech Global**

*Handover to BAU / BPO*

Version 1.0 - June 2026

# Document Control

This document forms part of the handover from the implementation team to the BAU and BPO teams responsible for ongoing operation of the SKSoft Treasury Automation Suite - Direct Debit module - inside Dynamics 365 Finance & Operations at Wisetech Global.

## Version history

| **Version** | **Date**  | **Author**           | **Change summary**       | **Approved by** |
|-------------|-----------|----------------------|--------------------------|-----------------|
| 1.0         | June 2026 | Preeti Radhakrishnan | Initial handover version |                 |
|             |           |                      |                          |                 |
|             |           |                      |                          |                 |

## Distribution

| **Name** | **Role**              | **Team** |
|----------|-----------------------|----------|
|          | BAU lead              |          |
|          | BPO lead              |          |
|          | Finance systems owner |          |
|          | AR operations         |          |
|          | Treasury operations   |          |

# 1. Introduction & Scope

## 1.1 Purpose

This document captures the as-built configuration of SKSoft Treasury Automation Suite (TAS) - specifically the Direct Debit module and the Bank Fabric storage / file integration option - inside Microsoft Dynamics 365 Finance & Operations (D365 F&O) for Wisetech Global.

It is intended as the authoritative reference for the BAU/BPO team responsible for day-to-day operation and ongoing maintenance of the solution.

It records every parameter, switch, default value, payment method, payment specification, journal name, workflow step, file format and Bank Fabric communication that has been configured during implementation, organized in the same order that a BAU user would walk through the setup forms in D365.

## 1.2 Audience

Primary audience is the functional BAU/BPO team - accounts receivable operators, treasury operators, the finance systems owner responsible for customer collections, and the Bank Fabric administrator.

A working familiarity with D365 F&O Accounts Receivable, electronic payment collections, ISO 20022 pain.008 / pain.002 messaging and the destination bank file requirements (HSBC AU/HK/SG/UK/US, Westpac AU and Westpac NZ) is assumed.

## 1.3 In scope

- All settings under Treasury Automation Suite parameters relevant to Direct Debit (Modules tab activation, Electronic Funds Transfer \> Direct debit setup subform, Communications).

- Direct Debit file formats and payment specifications inside the BankFabric Library - listed at a name / scope level. Detailed file format field positions are recorded in the companion File Formats & Payment Specifications Reference and are not re-documented here.

- Inbound file group(s) and inbound status / reason code mappings used to process return files.

- Bank Account TAS extensions - Direct debit subform (BankFabric file location, additional format-specific fields such as HSBC Connect ID / SIRET ID and Creditor Id, inbound and outbound communication IDs).

- D365 Method of Payment configuration for each Direct Debit MOP (DDHSBCHK, DDHSBCSG, DDHSBCUK, DDHSBCUS, DDWBCAU, plus DDREV for posted-payment reversal).

- Customer master Payment FastTab values and the Customer eBanking Details record (including Payment Specifications) needed for Direct Debit to validate and post.

- D365 Journal Name for Direct Debit customer payment (DD-CPJL), including the workflow association.

- Approval workflow design (standard D365 Customer payment journal workflow) and the user groups used for assignment.

- Bank Fabric configuration - both the D365 Setup Bank Integration form and the Bank Fabric portal-side configuration (communications, SFTP environments, file location folders). Portal-side screenshots will be provided separately by Treasury and added in page13 once received.

# 2. Solution Architecture

## 2.1 Overview

SKSoft Treasury Automation Suite (TAS) is an ISV product installed inside D365 F&O. It is an umbrella suite of modules; Wisetech has licensed and activated the Direct Debit module (alongside AP EFT+ and Electronic Bank Reconciliation).

Bank Fabric is SKSoft's hosted file integration / storage option, used as the transport layer between D365 and the destination banks.

Direct Debit collections flow as follows: AR receives or generates a customer payment journal in D365 → the journal is submitted to the Customer payment workflow for review and approval → on approval the journal is sent through TAS Create and Send Direct Debit Files, which generates the destination-bank-specific pain.008 (or country-specific equivalent) collection file → the file is written into the configured Bank Fabric file location → Bank Fabric transmits the file via SFTP to the receiving bank (with PGP signing and encryption).

The bank then returns a pain.002 status / acknowledgement file that is picked up by Bank Fabric and imported back into the TAS Direct Debit inbound file group, where it updates the payment line action.

## 2.2 Components and flow

| **Component**                  | **Role**                                                                                                                                                                                |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D365 F&O - Accounts Receivable | Source of customer payment journals (DD-CPJL). Posts the customer payment after the Direct Debit file has been sent and the bank acknowledgement has been received.                     |
| D365 F&O - TAS Direct Debit    | Generates and transmits outbound Direct Debit files; receives and processes inbound (return) files; manages customer eBanking details and per-format payment specifications.            |
| Bank Fabric (SKSoft hosted)    | Storage layer for outbound and inbound bank files; SFTP transmission and reception with each receiving bank; PGP signing/encryption on outbound and decryption/verification on inbound. |
| HSBC AU / HK / SG / UK / US    | Receiving banks for HSBC-side Direct Debit collections. Each branch uses its own pain.008 dialect or country-specific format from the BankFabric Library (see page6).                   |
| Westpac AU and Westpac NZ      | Receiving banks for Westpac-side Direct Debit collections (AU BECS DDR Direct Entry and NZ DDCO).                                                                                       |

## 

## 

## 2.3 Environment summary

| **Item**                          | **Value**                                                                                                                                                                              |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D365 F&O environment              | Wisetech Global - Production (the screenshots in this document are taken from the Production tenancy of legal entity 101A; the "PROD" banner is visible top-left of every screenshot). |
| TAS version                       | Treasury Automation Suite 12.3                                                                                                                                                         |
| Bank Fabric API URL               | https://api-rtc-use-02.bankfabric.com (shared with AP EFT+ - see AP EFT+ Configuration Document page13.2)                                                                              |
| Active TAS module                 | Direct Debit                                                                                                                                                                           |
| Direct debit e-mail notifications | Not active at Go Live (Modules tab toggle is Off - see page4.1). E-mail notifications are managed manually by AR until the customer e-mail content has been signed off.                |
| Receiving banks (DD)              | HSBC Bank Australia Limited; HSBC Hong Kong; HSBC Singapore; HSBC UK; HSBC Bank USA NA; Westpac Banking Corporation (AU); Westpac New Zealand.                                         |
| Outbound format source            | BankFabric Library (formats are stored and versioned in Bank Fabric, not in D365 - see page6).                                                                                         |
| Inbound format / file group       | See page6. Inbound file group(s) and pain.002 mappings are documented separately once the screenshots in the DD file formats folder are added.                                         |

## 2.4 Configuration entry point

Most TAS configuration is maintained via the Treasury Automation Suite parameters form:

- D365 F&O → Modules → Treasury Automation Suite → Setup → Treasury Automation Suite parameters

The TAS Parameters form has its own left-hand navigation grouping the setup areas (Modules, Electronic Funds Transfer \> Direct debit setup, etc.). The sections of this document follow the same order so a BAU operator can navigate the document and the system in parallel.

# 3. Module Prerequisites

Per the SKSoft Direct Debit Setup Overview (SKSoft Manual 12.3, page2.9.1), the following D365 modules must be configured before Direct Debit can be configured. These prerequisites are owned by the Finance / D365 platform team; this section is included as a checkpoint for BAU.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Cash and Bank</td>
<td>Configured</td>
<td>Bank accounts representing each company bank account that will receive Direct Debit funds must exist in Cash and Bank → Bank accounts. Account currencies, BSB/account numbers, SWIFT codes and IBAN (where used) must match what each receiving bank has on file. The same bank account record is then extended by TAS in Setup &gt; Bank Account → Direct debit (see page7).</td>
</tr>
<tr class="even">
<td>Accounts Receivable</td>
<td>Configured</td>
<td>Customer master records must exist with payment terms, customer group and (where applicable) tax registration. A customer bank account record must be attached to each customer whose invoices will be collected by Direct Debit (see page9.1 and page9.2).</td>
</tr>
<tr class="odd">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>This document does not re-document standard D365 Cash and Bank or Accounts Receivable setup. For the standard forms, refer to Microsoft Learn. This section exists so that the BAU team can verify the prerequisites before troubleshooting any Direct Debit behaviour.</p></td>
</tr>
</tbody>
</table>

# 4. TAS Parameters - Modules

The Modules tab of TAS Parameters controls which TAS modules are active in the legal entity. Only active modules are visible elsewhere in the TAS UI.


*TAS Parameters - Modules tab (legal entity 101A) - Direct debit Active highlighted*

## 4.1 Active modules - Direct Debit

The configuration shown enables Direct Debit alongside AP EFT+ in legal entity 101A.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Direct Debit - Active</td>
<td>Yes</td>
<td>Activates the Direct Debit module. Required for the rest of page5 onwards of this document to be visible in the UI.</td>
</tr>
<tr class="even">
<td>Direct debit e-mail notifications</td>
<td>No</td>
<td>Direct debit e-mail notifications are NOT active at Go Live. The fields under page5.3 (E-mail notification tab) and the corresponding fields on the Bank Account (page7.2 - Email FastTab) and Customer eBanking Details (page9.2 - Direct debit E-mail FastTab) therefore have no operational effect until this toggle is set to Yes.</td>
</tr>
<tr class="odd">
<td>AP EFT+ / AP EFT+ e-mail notifications</td>
<td>Yes / Yes</td>
<td>AP EFT+ is also active in 101A. Documented in the SKSoft AP EFT+ Configuration Document. Included here for context - the same Communications form, Bank Fabric environment and BankFabric file location tree serve both modules.</td>
</tr>
<tr class="even">
<td>AP EFT/DD multi-company file</td>
<td>Yes</td>
<td>Enables the multi-company file option. For Direct Debit this means a single outbound file can include collections from multiple legal entities when the destination bank requires it. Wisetech currently creates one outbound file per legal entity per bank - this toggle is enabled so that the option is available on a TAS-side fallback basis without further configuration changes.</td>
</tr>
<tr class="odd">
<td>FX automation / Customer reimbursements / Customer reimbursement emails / Bank to bank transfer</td>
<td>No</td>
<td>Not licensed / not in scope.</td>
</tr>
<tr class="even">
<td>AR eSettlement w/lockbox - Active</td>
<td>No</td>
<td>AR eSettlement / Lockbox is not in scope. The Settlement method field visible on the Customer eBanking Details record (see page9.1) is therefore informational only - Direct Debit settles its own customer payment journal lines on completion.</td>
</tr>
<tr class="odd">
<td>Electronic bank reconciliation - Active</td>
<td>Yes</td>
<td>Documented separately. Included here because Bank Rec uses the same Bank Fabric file relocation flow as Direct Debit (see Communications list in page5.5).</td>
</tr>
<tr class="even">
<td>Payment factory automation</td>
<td>Yes</td>
<td>Enabled to support payment factory features used by Treasury. Refer to SKSoft Manual page2.5 for behaviour.</td>
</tr>
<tr class="odd">
<td>Payment remittance automation</td>
<td>Yes</td>
<td>Enabled. Provides remittance-side automation that supports both AP EFT+ and Direct Debit when e-mail notifications are switched on.</td>
</tr>
<tr class="even">
<td>Positive pay / Credit card reconciliation / Credit card / ePay / PCard / Supply chain finance / In-house bank</td>
<td>(per screenshot)</td>
<td>Not in scope for this document. Verify the toggles match the screenshot above after any future module change.</td>
</tr>
<tr class="odd">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>Module activation must be reviewed in every legal entity that creates Direct Debit files. The screenshot above is for 101A; confirm the same toggles in every other Direct-Debit-enabled entity (see page7 for the list of bank accounts under management).</p></td>
</tr>
</tbody>
</table>

# 5. TAS Parameters - Direct Debit setup

The Direct debit setup subform of TAS Parameters holds system-level defaults for Direct Debit. Most values can be overridden on individual bank accounts (page7) and individual customer eBanking records (page9); however, the defaults documented here are what apply when no override exists.

Path: Modules → Treasury Automation Suite → Setup → Treasury Automation Suite parameters → Electronic Funds Transfer → Direct debit setup.

## 5.1 Default information from bank account (Electronic Funds Transfer tab)


*TAS Parameters → Electronic Funds Transfer → Default information from bank account*

The Default information from bank account sub-tab seeds the file-header / company-info block of any AP EFT+ OR Direct Debit file from a nominated bank account. The same defaults are inherited by both modules unless overridden on the bank account itself.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Immediate destination</td>
<td>342011</td>
<td>BSB / transit number of the bank receiving the file (HSBC AU). 8-digit + check digit, right justified. The same value is used as Originating DFI id below.</td>
</tr>
<tr class="even">
<td>Immediate destination name</td>
<td>HSBC Bank Australia Limited</td>
<td>Name of the bank receiving the file.</td>
</tr>
<tr class="odd">
<td>Immediate origin</td>
<td>PC000006525</td>
<td>Identifier used by the bank to identify the transmitting party. For HSBC AU this is the Wisetech company / collection ID issued by HSBC during onboarding.</td>
</tr>
<tr class="even">
<td>Immediate origin name</td>
<td>Wisetech Global (Australia) Pty Ltd</td>
<td>Name of the transmitting company.</td>
</tr>
<tr class="odd">
<td>Company ID</td>
<td>PC000006525</td>
<td>9-digit identifier provided by HSBC. Right justified. Used in the file batch / company block.</td>
</tr>
<tr class="even">
<td>Company name</td>
<td>Wisetech Global (Australia) Pty Ltd</td>
<td>Defaults from Basic &gt; Company Information.</td>
</tr>
<tr class="odd">
<td>Originating DFI id</td>
<td>342011</td>
<td>BSB / transit number of the company's bank.</td>
</tr>
<tr class="even">
<td>Originating DFI name</td>
<td>(blank)</td>
<td>Only used with IAT-style transactions. Left blank for standard pain.008 BECS / SEPA-style collections.</td>
</tr>
<tr class="odd">
<td>File ID modifier</td>
<td>Alphabetic (A-Z)</td>
<td>AU/NZ HSBC and Westpac require alphabetic A-Z (not numeric). Verify per receiving bank if a new bank is onboarded.</td>
</tr>
<tr class="even">
<td>Carriage return / Line feed</td>
<td>No</td>
<td>Off - the chosen pain.008 / DDCO formats do not require CR/LF record termination. Verify per format before changing.</td>
</tr>
<tr class="odd">
<td>Block fill file</td>
<td>No</td>
<td>Off. Block fill is generally only used with US-ACH. The HSBC US Direct Debit format used by DDHSBCUS handles its own block fill at the format level - see page6.</td>
</tr>
<tr class="even">
<td>BFL file compare</td>
<td>No</td>
<td>Off. Used during BankFabric Library version compare; not a runtime parameter.</td>
</tr>
<tr class="odd">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>These defaults are inherited by every bank account configured for Direct Debit unless overridden on the bank account itself (see page7). Re-confirm the values with each receiving bank and the Wisetech Treasury team annually.</p></td>
</tr>
</tbody>
</table>

## 

## 

## 

## 

## 

## 

## 

## 

## 5.2 General tab


*TAS Parameters → Electronic Funds Transfer → Direct debit setup → General*

The General tab governs how Direct Debit files are created, when they can be sent, how files are retained, posted-payment reversal behaviour, customer eBanking auto-create behaviour and field-validation behaviour.

### 5.2.1 Legal ID FastTab

| **Field** | **Value**           | **Notes**                                                                                                                                    |
|-----------|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Legal ID  | Organisation number | Customer-field source for the government legal identifier. Wisetech uses the standard D365 Organisation number field on the customer master. |

### 5.2.2 Create and Send File Options FastTab

| **Field**                                | **Value**                              | **Notes**                                                                                                                                                                                                                                                                                                                                  |
|------------------------------------------|----------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Enable send now                          | No                                     | The "Change Direct debit state - send file now" menu option is NOT exposed in the AR Payment journal Functions group. AR creates the file via "send file later"; Treasury releases the file via the Create and Send Direct Debit Files screen. This disables ad-hoc immediate sending and forces the file through the controlled workflow. |
| Change state batch processing            | No                                     | Off because "Enable send now" is Off. Has no effect when send-now is disabled.                                                                                                                                                                                                                                                             |
| Send later - make Create and send record | Yes                                    | When AR clicks "Change Direct debit state - send file later", TAS creates a Direct Debit file record and adds the payment journal lines to it. Required to support the controlled Treasury-release model.                                                                                                                                  |
| Send later - Non-Consolidated processing | Yes                                    | When Yes, Create and Send does NOT consolidate further journal lines into an existing not-processed outbound file - each "send later" action creates a separate outbound file. This is the Wisetech operational preference (one journal = one file) for traceability with the bank.                                                        |
| Create and send later company            | 101a                                   | Default legal entity used when the multi-company file option is set and the operator does not specify a company. Set to 101a (the same value that scopes the screenshots in this document). Visible only when "AP EFT/DD multi-company file" is enabled in Modules (see page4.1).                                                          |
| Transfer errors to a new journal         | No                                     | When Off, lines with validation errors are NOT moved to a new journal during the change-state process. The journal is rejected as a whole and AR corrects the line in place. Aligns with the upstream workflow assumption that the journal has already been approved.                                                                      |
| Workflow create and send type            | Change direct debit state - send later | When workflow is used on payment journals (see page11 and page12), AP EFT+ / Direct Debit creates the file in "send later" mode upon workflow approval. The file is then released by Treasury via the Create and Send screen. The alternative "send now" option is not used because it bypasses Treasury's Create-and-Send review step.    |

### 5.2.3 Audit Report Options FastTab

| **Field**                                        | **Value**    | **Notes**                                                                                                                                                                                                                                                                                                                |
|--------------------------------------------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Print audit report                               | No           | Default off - the Direct Debit audit report is not auto-printed during Create and Send. The report can still be produced manually from the Direct Debit Audit Report form (TAS Manual page3.1.2.4.3). Wisetech relies on the D365 voucher audit trail and the Bank Fabric send log rather than the printed audit report. |
| Can change in create and send                    | No           | Operators cannot change the audit-report default on the Create and Send screen. Locks the default above.                                                                                                                                                                                                                 |
| Purge files                                      | Yes          | Enables retention purge. The actual files written to Bank Fabric are NOT affected by this setting - only the TAS record table entries are purged.                                                                                                                                                                        |
| Months to retain direct debit files              | 24           | Confirm with Internal Audit. Wisetech operational retention is set to 24 months for the in-D365 record list. The underlying files remain in Bank Fabric per the Bank Fabric archive policy.                                                                                                                              |
| Can change file name and path in create and send | No (default) | Locked. File name and Bank Fabric file location are taken from the per-bank-account configuration (see page7.2) - operators cannot override on a per-send basis.                                                                                                                                                         |

### 5.2.4 Internal contact FastTab

| **Field**                     | **Value** | **Notes**                                                                                                                                                                                                                                                                                                                                                                  |
|-------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Contact name / phone / e-mail | (blank)   | Default internal contact information is left blank at the parameter level. The corresponding fields on each Bank Account → Direct debit → Internal contact FastTab carry the operative values (see page7.2 - Internal Contact FastTab); the bank-account-level values override the parameter defaults when "Use TAS Parameters defaults" is unchecked on the bank account. |

### 5.2.5 Posted payment reversal FastTab

| **Field**                               | **Value** | **Notes**                                                                                                                                                                                                                                |
|-----------------------------------------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Allow one-click posted payment reversal | Yes       | Enables the one-click reversal feature on TAS-side. AR uses this when the bank returns a pain.002 RJCT after the customer payment has already been posted. The reversal entry is created automatically using the journal and MOP below.  |
| Reversal journal name                   | CPJL      | Standard D365 Customer payment journal (Journal type = Customer payment). Used as the reversal journal name when one-click reversal is triggered. NOTE: this is different from the Direct Debit submission journal DD-CPJL (see page11). |
| Reversal method of payment              | DDREV     | Reversal-only MOP - AP EFT+/Direct debit method of payment is Off, file formats are blank. No outbound file is produced; the reversal MOP exists solely so the reversal journal can post (see page8.6).                                  |
| Automatically post payment journal      | No        | The reversal journal is NOT auto-posted. AR reviews the reversal lines and posts them as a deliberate step, with Treasury sign-off on the underlying return file from the bank.                                                          |

### 5.2.6 Customer defaults FastTab

| **Field**                  | **Value** | **Notes**                                                                                                                                                                                                                                                                                                                                                  |
|----------------------------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Record summary             | Payment   | Each customer's invoices are netted into a single Direct Debit record per payment cycle. This is the operating default for HSBC pain.008 and Westpac DDR / DDCO formats used at Wisetech. Some BankFabric library formats (notably CCD+ Entry Class) require Invoice summary - those are set at the per-Payment-Specification level instead (see page9.3). |
| Allow customer bank credit | No        | AR Direct Debit collections are not allowed to net a credit against the customer bank account. Set to No to align with the pain.008 collection semantics used.                                                                                                                                                                                             |
| Use mandate limit amount   | No        | Mandate limit validation is not enabled. Wisetech is not running the SKSoft mandate scheme at Go Live (see page5.4); the toggle is therefore Off and has no runtime effect.                                                                                                                                                                                |

### 5.2.7 Auto create customer eBanking record FastTab

| **Field**                 | **Value** | **Notes**                                                                                                     |
|---------------------------|-----------|---------------------------------------------------------------------------------------------------------------|
| At customer create/update | Yes       | Customer eBanking records are auto-created at the moment a D365 customer master record is created or updated. |
| When missing at runtime   | No        |                                                                                                               |

### 5.2.8 Payment journal defaults FastTab

| **Field**                 | **Value**     | **Notes**                                                                                                                                                                                                                                                                       |
|---------------------------|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Description               | (blank)       | Default description for Direct Debit journal lines is left blank - AR populates it per customer / collection cycle. The journal name DD-CPJL (see page11) is the system identifier.                                                                                             |
| Mark lines as sent option | At completion | Payment journal lines move to "Sent" state when the Direct Debit file is marked Complete (after the bank has acknowledged receipt), NOT at file creation. Required for the inbound pain.002 processing to be matched against an outbound file that is still in "Created" state. |

### 5.2.9 Frequency to run field validation rules FastTab

| **Field**                           | **Value** | **Notes**                                                                                                                  |
|-------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------|
| Payment proposal \> Create payments | No        | Validation does not need to run at proposal-to-journal transfer.                                                           |
| Payment journal \> Change state     | Yes       | Validation runs every time the operator clicks Validate / Change state on a Direct Debit customer payment journal.         |
| Create and send files               | No        | Validation is not re-run inside the Create and Send Direct Debit Files screen. Validation has already run on Change state. |
| Multi-threaded                      | No        | Multi-threaded validation runs faster but increases blocking on the same journal - turned Off for stability.               |

## 5.3 Direct Debit File Info tab


*TAS Parameters → Direct debit setup → Direct debit file info tab*

The Direct debit file info tab holds the default file naming, file location and outbound communication parameters. With Bank Fabric selected as the bank integration option, the file path / archive path fields are replaced by a single BankFabric file location dropdown.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Outbound Communications ID</td>
<td>HSBC_AU_DDOUT</td>
<td>Default outbound communication used to transmit Direct Debit files to HSBC AU. See page5.5 for the full Communications list and page13.3 for the Bank Fabric environment behind this communication ID.</td>
</tr>
<tr class="even">
<td>BankFabric Direct Debit file location</td>
<td>HSBC-DIRECTDEBIT</td>
<td>Per-legal-entity default file location inside Bank Fabric. The selected location replaces the file path and archive path fields visible under FileHub. See page13 for the full file-location tree once the portal-side screenshots are added.</td>
</tr>
<tr class="odd">
<td>Archive</td>
<td>Yes</td>
<td>Files are archived as part of the Completion process. Bank Fabric handles the archive folder side internally.</td>
</tr>
<tr class="even">
<td>Delete file after sending</td>
<td>No</td>
<td>Files are NOT deleted from the Bank Fabric outbound folder after sending - Bank Fabric retains them for audit. The Bank Fabric retention policy is the controlling retention rule.</td>
</tr>
<tr class="odd">
<td>Include company offset (balanced file)</td>
<td>No</td>
<td>Not required for the HSBC pain.008 / Westpac DDR formats in use. Generally only applies to US-ACH balanced files. If DDHSBCUS is ever switched to a balanced format, set per the new format's requirement.</td>
</tr>
<tr class="even">
<td>Require prenotes</td>
<td>No</td>
<td>Pre-notification processing is not required for the destination banks in use. As with most fields in this screen, this is a default for Bank Accounts - turn off per-bank-account if a bank specifically requires pre-notes.</td>
</tr>
<tr class="odd">
<td>Header/Trailer ID</td>
<td>A</td>
<td>Default A. ID values A–Z are available; only override on a bank account if the BankFabric format has a specific Header/Trailer Maintenance record assigned.</td>
</tr>
<tr class="even">
<td>Bank holiday group id</td>
<td>(blank)</td>
<td>No default bank holiday group is set at the parameter level. The Bank Holiday Group is set per bank account (page7.2) where it is operationally meaningful.</td>
</tr>
<tr class="odd">
<td>Character replacement group id</td>
<td>(blank)</td>
<td>No default character replacement group is set at the parameter level. The replacement group is applied per bank account or per format if a bank requires the strip-character behaviour.</td>
</tr>
<tr class="even">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>The BankFabric file location dropdown is populated from the file location structure defined inside the Bank Fabric portal - it is NOT maintained from D365. To add a new location (e.g. for a new legal entity or a new bank product), the change must first be made in Bank Fabric (see page13.4). Once added in Bank Fabric, the new option appears in the dropdown after the next page refresh.</p></td>
</tr>
</tbody>
</table>

## 5.4 Mandates tab - not in operational use

The Mandates tab on TAS Parameters governs the SKSoft Direct Debit Mandate scheme (mandate e-mail templates, scheme/type-to-MOP mapping, reminder cadence).

At Go Live Wisetech is NOT operating the in-system mandate scheme - mandates are tracked outside D365 and the customer is added to the eBanking Details record only after the mandate is on file.

The fields on this tab therefore have no operational effect and have been left at the SKSoft installation defaults.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><p><strong>NOTE</strong></p>
<p>If the business decides to bring mandate tracking inside TAS in future, this section must be revisited and the Mandates tab fully populated (template IDs, reminder days, document types, mandate-scheme MOP mapping per SKSoft Manual page3.1.2.5.17.7.2 Mandates Tab). The Direct Debit Mandates form (Common → Direct Debit Mandates - SKSoft Manual page3.1.2.1.4) is the operational counterpart.</p></td>
</tr>
</tbody>
</table>

## 5.5 Communications setup


*Setup → Communications - Direct Debit and Direct Debit relocation entries*

Communications records define how TAS connects to the Bank Fabric transport for each direction (outbound, inbound, relocation). Each Communication ID is referenced from page5.3 (default outbound) and from page7 (per-bank-account outbound, inbound and relocation overrides).

Path: Modules → Treasury Automation Suite → Setup → Communications.

<table>
<colgroup>
<col style="width: 24%" />
<col style="width: 16%" />
<col style="width: 21%" />
<col style="width: 36%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Communication ID</strong></th>
<th><strong>Type</strong></th>
<th><strong>Module</strong></th>
<th><strong>Purpose</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>HSBC_AU_DDOUT</td>
<td>Outbound</td>
<td>Direct debit</td>
<td>Outbound Direct Debit transmission to HSBC AU. Default for the HSBC AU bank account (see page5.3 and page7.2).</td>
</tr>
<tr class="even">
<td>HSBC_AU_DDIN</td>
<td>Inbound</td>
<td>Direct debit</td>
<td>Inbound HSBC AU pain.002 return / status file pickup. Inbound processing options has a batch job ID HSBC_AU_DDINBOUND attached.</td>
</tr>
<tr class="odd">
<td>HSBC_AU_DDRELO</td>
<td>Inbound relocation</td>
<td>Electronic Funds file relocation</td>
<td>Relocation communication that moves AR Direct Debit returns from the shared HSBC inbox into the DD-specific inbound location. Used because HSBC drops both DD returns and Bank Rec statement files into the same bank-side inbox.</td>
</tr>
<tr class="even">
<td>WBC_AU_DDOUT</td>
<td>Outbound</td>
<td>Direct debit</td>
<td>Outbound Westpac AU Direct Debit (BECS DDR / Direct Entry).</td>
</tr>
<tr class="odd">
<td>WBC_AU_DDIN</td>
<td>Inbound</td>
<td>Direct debit</td>
<td>Inbound Westpac AU return / acknowledgement file.</td>
</tr>
<tr class="even">
<td>WBC_AU_DDRELO</td>
<td>Inbound relocation</td>
<td>Electronic Funds file relocation</td>
<td>Westpac AU relocation between shared inbox and DD inbound folder.</td>
</tr>
<tr class="odd">
<td>WBC_NZ_DDOUT</td>
<td>Outbound</td>
<td>Direct debit</td>
<td>Outbound Westpac NZ Direct Debit (NZ DDCO).</td>
</tr>
<tr class="even">
<td>WBC_NZ_DDIN</td>
<td>Inbound</td>
<td>Direct debit</td>
<td>Inbound Westpac NZ return / acknowledgement file.</td>
</tr>
<tr class="odd">
<td>WBC_NZ_DDRELO</td>
<td>Inbound relocation</td>
<td>Electronic Funds file relocation</td>
<td>Westpac NZ relocation between shared inbox and DD inbound folder.</td>
</tr>
<tr class="even">
<td colspan="4"><p><strong>NOTE</strong></p>
<p>Communication IDs visible in the screenshot are filtered to Direct Debit and Direct-Debit-related file relocation entries.</p></td>
</tr>
<tr class="odd">
<td colspan="4"><p><strong>WARNING</strong></p>
<p>Communication IDs and their associated Bank Fabric environments must remain in lock-step. If a Communication ID is renamed in TAS, the corresponding Bank Fabric environment lookup is broken until the dropdown is re-selected. Changes to either side must be jointly tested in UAT before being applied to Production.</p></td>
</tr>
</tbody>
</table>

# 6. Direct Debit File Formats & Inbound File Group

File formats define the structure of the outbound Direct Debit collection file and the structure of the inbound (return / status) file the bank sends back. Wisetech has configured one outbound format per receiving bank and one inbound file group that maps the pain.002 (or local-equivalent) status codes to TAS payment line actions.

Path: Modules → Treasury Automation Suite → Setup → File formats → Direct Debit → File formats.

## 6.1 Outbound Direct Debit formats

All Direct Debit outbound formats in this implementation are sourced from the BankFabric Library (Format group source code = BankFabric library). BAU does NOT edit field positions or lengths in D365 - any required format change is requested from SKsoft and delivered as an updated Bank Fabric library version. After SKsoft publishes an update, BAU runs 'BFL file compare' (button on the format) to identify changes between the D365 cached version and the new BFL version.

Path: Modules → Treasury Automation Suite → Setup → File formats → Direct Debit → File formats.

Six BFL formats are selected (Select = Yes) and available for use on a Direct Debit MOP and on the Bank Account Direct debit subform:

<table style="width:100%;">
<colgroup>
<col style="width: 25%" />
<col style="width: 28%" />
<col style="width: 28%" />
<col style="width: 16%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Format ID</strong></th>
<th><strong>Description</strong></th>
<th><strong>Used for</strong></th>
<th><strong>Linked MOP</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>AU-WESTPACBANK-120</td>
<td>AU - WESTPAC BANK - 120</td>
<td>Westpac AU - 120-byte BECS DDR / Direct Entry format</td>
<td>DDWBCAU</td>
</tr>
<tr class="even">
<td>AU-WESTPACBANK-160-AR</td>
<td>WestPac Bank fixed length 160</td>
<td>Westpac NZ - 160-byte fixed-length DDCO format (despite the "AU" prefix in the BFL library naming, this is the format used for Westpac NZ collections)</td>
<td>DDWBCNZ</td>
</tr>
<tr class="odd">
<td>UK-HSBC-XML-HK-AR</td>
<td>UK-HSBC-HK-ISO20022 Cust Direct Debit</td>
<td>HSBC Hong Kong - ISO 20022 pain.008-style XML, Asia Pacific format group</td>
<td>DDHSBCHK</td>
</tr>
<tr class="even">
<td>UK-HSBC-XML-SG-AR</td>
<td>UK-HSBC-SG-ISO20022 Cust Direct Debit</td>
<td>HSBC Singapore - same Asia Pacific format group as HK</td>
<td>DDHSBCSG</td>
</tr>
<tr class="odd">
<td>UK-HSBC-XML-UK-AR</td>
<td>UK-HSBC-UK-ISO20022 Cust Direct Debit</td>
<td>HSBC United Kingdom - UK-specific ISO 20022 group, used for BACS payment specification</td>
<td>DDHSBCUK</td>
</tr>
<tr class="even">
<td>UK-HSBC-XML-US-AR</td>
<td>UK - HSBC - United States - AR - ISO…</td>
<td>HSBC USA - US-specific ISO 20022 group, used for ACH-CCD payment specification</td>
<td>DDHSBCUS</td>
</tr>
<tr class="odd">
<td colspan="4"><p><strong>NOTE</strong></p>
<p>The "UK-" prefix on the HSBC formats reflects the BFL library naming convention - HSBC's pain.008 format library is published as a single global product (UK-HSBC-XML) with country-specific variants (HK, SG, UK, US) and a per-region format group. The "AR" suffix denotes the Accounts Receivable / Direct Debit variant (versus an AP-side variant).</p></td>
</tr>
</tbody>
</table>

### 6.1.1 AU-WESTPACBANK-120 - Westpac AU


*Direct debit file formats - AU-WESTPACBANK-120*

Westpac AU 120-byte BECS DDR / Direct Entry format. Linked to MOP DDWBCAU.

| **Field**                                               | **Value**                                                                                                                     | **Notes**                                                                                                                                          |
|---------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| Select                                                  | Yes                                                                                                                           | Format is "Select"-ed, making it available in Bank Accounts and Customer eBanking Details.                                                         |
| Format Id                                               | AU-WESTPACBANK-120                                                                                                            | BFL identifier.                                                                                                                                    |
| Description                                             | AU - WESTPAC BANK - 120                                                                                                       | 120-byte fixed-length BECS DDR format used by Westpac AU.                                                                                          |
| Record length                                           | 0                                                                                                                             | Record length 0 because Trim record is Yes - the format is not strictly fixed-length record-wise (the BFL handles BECS record framing internally). |
| TAS version / Data contracts supported                  | 12.3.5.00 / 2.0, 1.2, 1.1, 1.0                                                                                                | Supported across TAS 12.3.5.00 and all data contract versions back to 1.0.                                                                         |
| Format group                                            | AU-WESTPACBANK-120                                                                                                            | Same as the Format Id - single-format group.                                                                                                       |
| File format group version                               | 2026.05.07                                                                                                                    | Date-stamped BFL release version (May 2026). After SKsoft publishes a newer version, BAU runs "BFL file compare" before re-pointing the format.    |
| Format group code source                                | BankFabric library                                                                                                            | Sourced from the BFL - not stored in D365.                                                                                                         |
| Format group data contract version                      | 1.0                                                                                                                           | BFL data-contract version this format aligns to.                                                                                                   |
| File ID / Sequence number                               | 11 / 11                                                                                                                       | Current outbound file ID and sequence counter values for this format.                                                                              |
| Next id/seq daily reset                                 | No                                                                                                                            | File ID and sequence number are NOT reset daily - they continue incrementing across days.                                                          |
| Trim record                                             | Yes                                                                                                                           | Record length is variable (BECS DDR has variable-length lines).                                                                                    |
| Prenote / Prenote days                                  | No / 0                                                                                                                        | Pre-notification not required for Westpac AU BECS DDR.                                                                                             |
| CR/LF end records                                       | Yes                                                                                                                           | Each record terminated with carriage-return / line-feed.                                                                                           |
| Include company offset / Block fill                     | No / No                                                                                                                       | Balanced-file and US-ACH block-fill behaviour are not used.                                                                                        |
| Supports multi-company file                             | Yes                                                                                                                           | Format supports the multi-company file option enabled in Modules (see page4.1). Wisetech does not currently combine LEs in one file.               |
| Supports addenda                                        | No                                                                                                                            | No addenda records used for BECS DDR.                                                                                                              |
| EFFECTIVE DATE OPTIONS - Posting date is effective date | No                                                                                                                            | Effective date is computed from the Bank Holiday Group and Payment Calendar - see page5.3 and page10.                                              |
| Code lookup bank                                        | Includes BSBNumber and CompanyName (visible in screenshot), and additional rows below (Fixed value / Header Record placement) | Code lookup grid is owned by the BFL - values are fixed by Westpac's file format spec and should not be edited in D365.                            |

### 

### 

### 

### 6.1.2 AU-WESTPACBANK-160-AR - Westpac NZ (fixed length 160)


*Direct debit file formats - AU-WESTPACBANK-160-AR (used for Westpac NZ DDCO)*

Despite the "AU-" prefix in the BFL library naming, this 160-byte fixed-length format is the one used for Westpac NZ Direct Debit Corporate Online (DDCO) collections at Wisetech. Linked to MOP DDWBCNZ.

| **Field**                                        | **Value**                                                                                                         | **Notes**                                                                                                                                                                                                                                            |
|--------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Select                                           | Yes                                                                                                               | Available to Bank Accounts.                                                                                                                                                                                                                          |
| Format Id                                        | AU-WESTPACBANK-160-AR                                                                                             | BFL identifier - 160-byte fixed-length variant, AR (Accounts Receivable) flavour.                                                                                                                                                                    |
| Description                                      | WestPac Bank fixed length 160 …                                                                                   | Westpac fixed-length 160-byte direct-debit format.                                                                                                                                                                                                   |
| TAS version / Data contracts supported           | 12.3.5.00 / 2.0, 1.2, 1.1, 1.0                                                                                    | Same support matrix as the 120-byte format.                                                                                                                                                                                                          |
| Format group / Version                           | AU-WESTPACBANK-160-AR / 2024.11.11                                                                                | November 2024 BFL release.                                                                                                                                                                                                                           |
| Format group code source / Data contract version | BankFabric library / 1.2                                                                                          | Aligned to BFL data contract 1.2.                                                                                                                                                                                                                    |
| File ID / Sequence number                        | 5 / 5                                                                                                             | Independent of the 120-byte format - each format keeps its own counters.                                                                                                                                                                             |
| Next id/seq daily reset                          | No                                                                                                                | Counters do not reset daily.                                                                                                                                                                                                                         |
| Trim record                                      | No                                                                                                                | Fixed-length 160 bytes - records are NOT trimmed.                                                                                                                                                                                                    |
| Prenote / Prenote days                           | Yes / 0                                                                                                           | Pre-notification is enabled at the format level for the 160-byte variant. Note: the parameter-level Require prenotes is No (page5.3), so the operational effect depends on whether a specific bank account / payment spec needs the prenote feature. |
| CR/LF end records                                | Yes                                                                                                               | Carriage-return / line-feed terminated.                                                                                                                                                                                                              |
| Include company offset / Block fill              | No / No                                                                                                           | Not used.                                                                                                                                                                                                                                            |
| Supports multi-company file                      | Yes                                                                                                               | Multi-company supported by the format.                                                                                                                                                                                                               |
| Supports addenda                                 | No                                                                                                                | No addenda records.                                                                                                                                                                                                                                  |
| Posting date is effective date                   | No                                                                                                                | Effective date driven by Payment Calendar.                                                                                                                                                                                                           |
| Code lookup bank                                 | BatchNumber (default 0601, mask XXXX), CUSTOMERNAME (WESTPAC BANKING CORPORATI…), DirectEntryUserId, ORIGINBRANCH | Format-fixed default values supplied by the BFL. Debit Detail \> BatchNumber, File Header \> CUSTOMER NAME / DIRECT ENTRY US… / ORIGIN BRANCH. Do not edit in D365 - request format change from SKsoft if any of these need to change.               |

### 6.1.3 UK-HSBC-XML-HK-AR - HSBC Hong Kong


*Direct debit file formats - UK-HSBC-XML-HK-AR (HSBC HK)*

HSBC Hong Kong ISO 20022 pain.008-style XML format. Belongs to the UK-HSBC-XML-AP-AR (Asia Pacific) format group - the same group as HSBC SG. Linked to MOP DDHSBCHK.

| **Field**                                         | **Value**                                                       | **Notes**                                                                                                                    |
|---------------------------------------------------|-----------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| Select / Format Id / Description                  | Yes / UK-HSBC-XML-HK-AR / UK-HSBC-HK-ISO20022 Cust Direct Debit | BFL identifiers.                                                                                                             |
| TAS version / Data contracts supported            | 12.3.5.00 / 2.0, 1.2, 1.1, 1.0                                  |                                                                                                                              |
| Format group                                      | UK-HSBC-XML-AP-AR                                               | Asia Pacific HSBC format group - SHARED with HSBC SG (page6.1.4). A single BFL group update affects both HK and SG variants. |
| File format group version / Data contract version | 2025.10.09 / 1.2                                                | October 2025 BFL release.                                                                                                    |
| Format group code source                          | BankFabric library                                              |                                                                                                                              |
| File ID / Sequence number                         | 4 / 4                                                           |                                                                                                                              |
| Next id/seq daily reset                           | No                                                              |                                                                                                                              |
| Trim record                                       | No                                                              | Fixed-format XML - records are not trimmed (XML structure governs sizing).                                                   |
| Prenote / Prenote days                            | No / 0                                                          | Prenotes not required by HSBC HK for pain.008 collections.                                                                   |
| CR/LF end records                                 | Yes                                                             |                                                                                                                              |
| Include company offset / Block fill               | No / No                                                         | Not applicable to XML pain.008.                                                                                              |
| Supports multi-company file / Supports addenda    | No / No                                                         | Single-company file model; no addenda records.                                                                               |
| Posting date is effective date                    | No                                                              |                                                                                                                              |

### 

### 

### 

### 

### 

### 6.1.4 UK-HSBC-XML-SG-AR - HSBC Singapore


*Direct debit file formats - UK-HSBC-XML-SG-AR (HSBC SG)*

HSBC Singapore variant in the same UK-HSBC-XML-AP-AR (Asia Pacific) format group as HSBC HK. Linked to MOP DDHSBCSG.

| **Field**                                         | **Value**                                                       | **Notes**                                     |
|---------------------------------------------------|-----------------------------------------------------------------|-----------------------------------------------|
| Select / Format Id / Description                  | Yes / UK-HSBC-XML-SG-AR / UK-HSBC-SG-ISO20022 Cust Direct Debit | BFL identifiers.                              |
| TAS version / Data contracts supported            | 12.3.5.00 / 2.0, 1.2, 1.1, 1.0                                  |                                               |
| Format group                                      | UK-HSBC-XML-AP-AR                                               | Same Asia Pacific group as HSBC HK.           |
| File format group version / Data contract version | 2025.10.09 / 1.2                                                | Same group version as HSBC HK (shared group). |
| File ID / Sequence number                         | 5 / 5                                                           |                                               |
| Trim record / Prenote / CR/LF                     | No / No / Yes                                                   | Same as HSBC HK.                              |
| Supports multi-company file / Supports addenda    | No / No                                                         |                                               |
| Posting date is effective date                    | No                                                              |                                               |

### 

### 

### 6.1.5 UK-HSBC-XML-UK-AR - HSBC United Kingdom


*Direct debit file formats - UK-HSBC-XML-UK-AR (HSBC UK)*

HSBC UK variant. Belongs to its own UK-HSBC-XML-UK-AR group (separate from the AP group used by HK/SG). Linked to MOP DDHSBCUK.

| **Field**                                         | **Value**                                                       | **Notes**                                                                    |
|---------------------------------------------------|-----------------------------------------------------------------|------------------------------------------------------------------------------|
| Select / Format Id / Description                  | Yes / UK-HSBC-XML-UK-AR / UK-HSBC-UK-ISO20022 Cust Direct Debit | BFL identifiers.                                                             |
| TAS version / Data contracts supported            | 12.3.5.00 / 2.0, 1.2, 1.1, 1.0                                  |                                                                              |
| Format group                                      | UK-HSBC-XML-UK-AR                                               | UK-specific format group - not shared with any other HSBC variant.           |
| File format group version / Data contract version | 2025.01.29 / 1.1                                                | January 2025 BFL release, data contract 1.1 (older than the AP group's 1.2). |
| File ID / Sequence number                         | 4 / 4                                                           |                                                                              |
| Trim record / Prenote / CR/LF                     | No / No / Yes                                                   |                                                                              |
| Supports multi-company file / Supports addenda    | No / No                                                         |                                                                              |
| Posting date is effective date                    | No                                                              |                                                                              |

### 

### 6.1.6 UK-HSBC-XML-US-AR - HSBC United States


*Direct debit file formats - UK-HSBC-XML-US-AR (HSBC US)*

HSBC US variant. Own format group UK-HSBC-XML-US-AR. Linked to MOP DDHSBCUS - the MOP that the HSBC US bank account 100039BANK shown in page7 uses.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Select / Format Id / Description</td>
<td>Yes / UK-HSBC-XML-US-AR / UK - HSBC - United States - AR - ISO…</td>
<td>BFL identifiers.</td>
</tr>
<tr class="even">
<td>TAS version / Data contracts supported</td>
<td>12.3.5.00 / 2.0, 1.2, 1.1, 1.0</td>
<td></td>
</tr>
<tr class="odd">
<td>Format group</td>
<td>UK-HSBC-XML-US-AR</td>
<td>US-specific format group.</td>
</tr>
<tr class="even">
<td>File format group version / Data contract version</td>
<td>2022.08.08 / 1.0</td>
<td>August 2022 BFL release - the oldest in the set. Data contract 1.0. Reassess after the next HSBC US release.</td>
</tr>
<tr class="odd">
<td>File ID / Sequence number</td>
<td>8 / 8</td>
<td></td>
</tr>
<tr class="even">
<td>Trim record / Prenote / CR/LF</td>
<td>No / No / Yes</td>
<td></td>
</tr>
<tr class="odd">
<td>Include company offset / Block fill</td>
<td>No / No</td>
<td>Note: the AP EFT+ US format uses Include company offset = Yes for balanced US-ACH files; the Direct Debit US format does NOT - it is unbalanced. The ACH-CCD payment specification (page6.2.6) governs the entry class.</td>
</tr>
<tr class="even">
<td>Supports multi-company file / Supports addenda</td>
<td>No / No</td>
<td></td>
</tr>
<tr class="odd">
<td>Posting date is effective date</td>
<td>No</td>
<td></td>
</tr>
<tr class="even">
<td colspan="3"><p><strong>WARNING</strong></p>
<p>The HSBC US format is on a 2022 BFL release with data contract 1.0. This is the oldest active format in the set. As part of the annual format review with SKsoft, request a refresh assessment for UK-HSBC-XML-US-AR - newer HSBC US ACH compliance requirements may have driven a BFL update that has not yet been pulled into the Wisetech tenancy.</p></td>
</tr>
</tbody>
</table>

## 6.2 Payment Specifications

Payment specifications subdivide a format into business variants (e.g. URGENT vs NON-URGENT for HSBC Asia Pacific; PPD vs CCD vs CCD+ for US-ACH).

The Method of Payment on the AR customer payment journal line references a TAS file format, and the customer's Payment Specification field on the Customer eBanking Payment Specification record (page9.3) determines which specification each collection uses.

The Payment Specifications form is opened via the Payment specifications button on the Direct Debit File Formats screen. Each specification has its own Options FastTab, Banking entry required fields, Code lookup fields and Field validation rules grid - those values are owned by the BFL format definition and are not edited in D365.

Wisetech has one selected (Select = Yes) payment specification per format. The selected specifications are:

| **Parent format**     | **Payment specification** | **Description**                           | **Transaction code** |
|-----------------------|---------------------------|-------------------------------------------|----------------------|
| AU-WESTPACBANK-120    | DE                        | Direct Entry Of Payment Instructions      | DE                   |
| AU-WESTPACBANK-160-AR | DDCO                      | Direct Debit Corporate Online             | DDCO                 |
| UK-HSBC-XML-HK-AR     | HK-NURG                   | Hong Kong Non Urgent Payment              | HK-NURG              |
| UK-HSBC-XML-SG-AR     | SG-NURG                   | Singapore Non Urgent Payment              | SG-NURG              |
| UK-HSBC-XML-UK-AR     | UK-BACS                   | United Kingdom - BACS payment             | UK-BACS              |
| UK-HSBC-XML-US-AR     | ACH-CCD                   | ACH - Cash Concentration and Disbursement | ACH-CCD              |

### 

### 

### 

### 

### 6.2.1 DE - Westpac AU Direct Entry


*Payment specifications - AU-WESTPACBANK-120 → DE (Direct Entry Of Payment Instructions)*

Direct Entry payment specification for Westpac AU BECS DDR. This is the spec visible on the Customer eBanking Payment Specifications record in page9.3 (DDWBCAU / DE / [customer code]).

| **Field**                               | **Value**                             | **Notes**                                                                                                                                                                                                    |
|-----------------------------------------|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Select                                  | Yes                                   | Available for selection on customer eBanking records.                                                                                                                                                        |
| Payment specification / Description     | DE / Direct Entry Of Payment Instruc… | Spec ID and description.                                                                                                                                                                                     |
| Direct debit description                | (blank)                               | No free-text label on this spec. Compare with the HSBC specs (DIRECT DEBIT) and Westpac NZ DDCO (DIRECT PAY).                                                                                                |
| Select by payment date                  | No                                    | Journal lines are NOT separated by payment-document date during Change EFT+ state.                                                                                                                           |
| Require same payment date               | No                                    | Mixed payment dates can be selected together in Create and Send.                                                                                                                                             |
| Prenote                                 | No                                    | No pre-notification.                                                                                                                                                                                         |
| Uses company id/name                    | No                                    | Westpac AU BECS DDR does NOT use the Company ID/Name from the bank account batch block (it uses the originating-DFI block instead). Compare with the HSBC and Westpac NZ specs which DO use Company id/name. |
| NACHA payment spec                      | No                                    | Not a US-NACHA spec - BECS is the AU equivalent.                                                                                                                                                             |
| Use bank check number                   | No                                    | No cheque-number reference produced.                                                                                                                                                                         |
| Filter into separate file               | No                                    | Lines using this spec are not separated into a dedicated file.                                                                                                                                               |
| Transaction code                        | DE                                    | Transaction code written into the EFT+ output file.                                                                                                                                                          |
| Record summary                          | Payment                               | Per-customer netting (inherits from page5.2.6).                                                                                                                                                              |
| E-mail notation / E-mail off            | (blank) / No                          | No e-mail notation; the spec doesn't override the eBanking default.                                                                                                                                          |
| Full EDI 820 support                    | No                                    | EDI 820 not in use.                                                                                                                                                                                          |
| Default trading partner                 | (blank)                               | EDI 820 not in use.                                                                                                                                                                                          |
| Addenda specification / Addenda id code | No / (blank)                          | No addenda for BECS DDR.                                                                                                                                                                                     |

### 

### 6.2.2 DDCO - Westpac NZ Direct Debit Corporate Online


*Payment specifications - AU-WESTPACBANK-160-AR → DDCO (Direct Debit Corporate Online)*

Westpac NZ Direct Debit Corporate Online payment specification. Linked to MOP DDWBCNZ via the AU-WESTPACBANK-160-AR format.

| **Field**                                          | **Value**                            | **Notes**                                                                                                                                                                                                                                                               |
|----------------------------------------------------|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Select                                             | Yes                                  |                                                                                                                                                                                                                                                                         |
| Payment specification / Description                | DDCO / Direct Debit Corporate Online |                                                                                                                                                                                                                                                                         |
| Direct debit description                           | DIRECT PAY                           | Free-text label written into the output file.                                                                                                                                                                                                                           |
| Select by payment date / Require same payment date | No / No                              |                                                                                                                                                                                                                                                                         |
| Prenote                                            | Yes                                  | Pre-notification is enabled on this specification - Westpac NZ DDCO requires a 6-banking-day pre-note prior to the first live collection from a new customer bank account. The Bank Account record's Bank Holiday Group (page7.2.7) drives the prenote day calculation. |
| Uses company id/name                               | Yes                                  | DDCO uses the Company ID/Name from the bank-account batch block.                                                                                                                                                                                                        |
| NACHA payment spec                                 | Yes                                  | Marked as a NACHA-aligned spec (despite being NZ - the flag means TAS treats the spec with NACHA-style batch/record framing).                                                                                                                                           |
| Use bank check number / Filter into separate file  | No / No                              |                                                                                                                                                                                                                                                                         |
| Transaction code                                   | DDCO                                 |                                                                                                                                                                                                                                                                         |
| Record summary                                     | Payment                              |                                                                                                                                                                                                                                                                         |
| E-mail notation / E-mail off                       | (blank) / No                         |                                                                                                                                                                                                                                                                         |
| Full EDI 820 support / Default trading partner     | No / (blank)                         |                                                                                                                                                                                                                                                                         |
| Addenda specification / Addenda id code            | No / (blank)                         |                                                                                                                                                                                                                                                                         |

### 

### 

### 

### 

### 6.2.3 HK-NURG - HSBC Hong Kong Non Urgent Payment


*Payment specifications - UK-HSBC-XML-HK-AR → HK-NURG (Hong Kong Non Urgent Payment)*

HSBC HK Non Urgent payment specification - used for routine, non-RTGS collections.

Linked to MOP DDHSBCHK.

| **Field**                                          | **Value**                              | **Notes**                                                                                                                                         |
|----------------------------------------------------|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| Select                                             | Yes                                    |                                                                                                                                                   |
| Payment specification / Description                | HK-NURG / Hong Kong Non Urgent Payment |                                                                                                                                                   |
| Direct debit description                           | DIRECT DEBIT                           | Free-text label written into the file.                                                                                                            |
| Select by payment date / Require same payment date | No / No                                |                                                                                                                                                   |
| Prenote                                            | No                                     | No pre-notification on HSBC HK DD.                                                                                                                |
| Uses company id/name                               | Yes                                    | HK-NURG uses the company-id/name block - the HSBC Connect ID / SIRET ID and Creditor Id values from page7.2.4 feed into this block.               |
| NACHA payment spec                                 | Yes                                    | TAS-side NACHA framing flag - does NOT mean US-NACHA; for HSBC AP it indicates the spec uses NACHA-style batch envelopes inside the pain.008 XML. |
| Use bank check number / Filter into separate file  | No / No                                |                                                                                                                                                   |
| Transaction code                                   | HK-NURG                                |                                                                                                                                                   |
| Record summary                                     | Payment                                |                                                                                                                                                   |
| E-mail notation / E-mail off                       | (blank) / No                           |                                                                                                                                                   |
| Full EDI 820 support / Default trading partner     | No / (blank)                           |                                                                                                                                                   |
| Addenda specification / Addenda id code            | No / (blank)                           |                                                                                                                                                   |

### 6.2.4 SG-NURG - HSBC Singapore Non Urgent Payment


*Payment specifications - UK-HSBC-XML-SG-AR → SG-NURG (Singapore Non Urgent Payment)*

HSBC SG Non Urgent payment specification. Same structure as HK-NURG (shared format group).

Linked to MOP DDHSBCSG.

| **Field**                                                                   | **Value**                              | **Notes** |
|-----------------------------------------------------------------------------|----------------------------------------|-----------|
| Select                                                                      | Yes                                    |           |
| Payment specification / Description                                         | SG-NURG / Singapore Non Urgent Payment |           |
| Direct debit description                                                    | DIRECT DEBIT                           |           |
| Select by payment date / Require same payment date / Prenote                | No / No / No                           |           |
| Uses company id/name                                                        | Yes                                    |           |
| NACHA payment spec                                                          | Yes                                    |           |
| Use bank check number / Filter into separate file                           | No / No                                |           |
| Transaction code                                                            | SG-NURG                                |           |
| Record summary                                                              | Payment                                |           |
| E-mail notation / E-mail off / Full EDI 820 support / Addenda specification | (blank) / No / No / No                 |           |

### 6.2.5 UK-BACS - HSBC United Kingdom BACS payment


*Payment specifications - UK-HSBC-XML-UK-AR → UK-BACS (United Kingdom - BACS payment)*

HSBC UK BACS Direct Debit payment specification.

Linked to MOP DDHSBCUK.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Select</td>
<td>Yes</td>
<td></td>
</tr>
<tr class="even">
<td>Payment specification / Description</td>
<td>UK-BACS / United Kingdom - BACS payment</td>
<td></td>
</tr>
<tr class="odd">
<td>Direct debit description</td>
<td>DIRECT PAY</td>
<td></td>
</tr>
<tr class="even">
<td>Select by payment date / Require same payment date / Prenote</td>
<td>No / No / No</td>
<td></td>
</tr>
<tr class="odd">
<td>Uses company id/name</td>
<td>Yes</td>
<td>Service User Number / company-id block used by BACS.</td>
</tr>
<tr class="even">
<td>NACHA payment spec</td>
<td>Yes</td>
<td>TAS NACHA framing flag - see notes on HK-NURG.</td>
</tr>
<tr class="odd">
<td>Use bank check number / Filter into separate file</td>
<td>No / No</td>
<td></td>
</tr>
<tr class="even">
<td>Transaction code</td>
<td>UK-BACS</td>
<td></td>
</tr>
<tr class="odd">
<td>Record summary</td>
<td>Payment</td>
<td></td>
</tr>
<tr class="even">
<td>E-mail notation / E-mail off / Full EDI 820 support / Addenda specification</td>
<td>(blank) / No / No / No</td>
<td></td>
</tr>
<tr class="odd">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>UK BACS Direct Debit operates on a 3-day cycle (Day 1 submission, Day 2 processing, Day 3 settlement) and requires Service User Number registration with the bank.</p></td>
</tr>
</tbody>
</table>

### 

### 

### 

### 

### 

### 

### 

### 

### 6.2.6 ACH-CCD - HSBC USA ACH Cash Concentration and Disbursement


*Payment specifications - UK-HSBC-XML-US-AR → ACH-CCD (ACH - Cash Concentration and Disbursement)*

HSBC US ACH-CCD payment specification - the US-ACH Cash Concentration / Disbursement entry class, used for business-to-business collections.

Linked to MOP DDHSBCUS.

| **Field**                                                                   | **Value**                                             | **Notes**                                                                                                                                                                                      |
|-----------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Select                                                                      | Yes                                                   |                                                                                                                                                                                                |
| Payment specification / Description                                         | ACH-CCD / ACH - Cash Concentration and Disbursement … |                                                                                                                                                                                                |
| Direct debit description                                                    | DIRECT PAY                                            |                                                                                                                                                                                                |
| Select by payment date / Require same payment date / Prenote                | No / No / No                                          |                                                                                                                                                                                                |
| Uses company id/name                                                        | Yes                                                   | PPD/CCD entry-class company-id/name block applies. The Bank Account → File/Header FastTab (page7.2.6) carries the Immediate Destination / Origin values that flow into the US-ACH file header. |
| NACHA payment spec                                                          | Yes                                                   | CCD is a US-NACHA entry class - this flag is genuinely a US-NACHA marker on this spec (in contrast with the HK/SG/UK specs where the flag is the TAS-side framing flag).                       |
| Use bank check number / Filter into separate file                           | No / No                                               |                                                                                                                                                                                                |
| Transaction code                                                            | ACH-CCD                                               |                                                                                                                                                                                                |
| Record summary                                                              | Payment                                               |                                                                                                                                                                                                |
| E-mail notation / E-mail off / Full EDI 820 support / Addenda specification | (blank) / No / No / No                                |                                                                                                                                                                                                |

## 6.3 Inbound file group - placeholder

The inbound file group binds the pain.002 (or per-bank-equivalent) status report to the outbound format and to the TAS payment line action mapping (ACCP / ACWC → Transferred; RJCT → Rejected). At least one Direct Debit inbound group must exist before Direct Debit can complete the cycle.

Path: Modules → Treasury Automation Suite → Setup → File formats → Payment setup → Inbound file groups AP EFT+ and Direct Debit.

# 7. Bank Account - Direct Debit Setup

Each company bank account that will SEND Direct Debit collection files must be extended by TAS via Setup \> Bank Account.

The header form (Bank Account) holds the standard D365 fields plus the per-module navigation buttons (AP EFT+, Direct debit, eSettlement/lockbox processing, Customer reimbursement, Bank to bank transfer, In-house bank statement, Interest rate with mark-up).

Direct debit is the relevant module here.

## 7.1 Bank account header


*Setup \> Bank account - 100039BANK (HSBC Bank USA NA) - header form*

Path: Modules → Treasury Automation Suite → Setup → Bank account.

The screenshot shows bank account 100039BANK (HSBC Bank USA NA) in legal entity 101A. The per-module entry buttons are visible across the top of the form; clicking Direct debit opens the Direct debit subform documented in page7.2.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Bank Account</td>
<td>100039BANK</td>
<td>Wisetech bank account ID (joins to D365 Cash and Bank). HSBC US is shown in the screenshot; one such Bank Account record exists for each Direct-Debit-enabled HSBC branch and each Westpac branch in scope.</td>
</tr>
<tr class="even">
<td>Bank Name</td>
<td>HSBC Bank USA NA</td>
<td>Display name. For HSBC AU the corresponding Bank Account record is 100098ANK (same record extended by AP EFT+ - see the AP EFT+ Configuration Document page7.1).</td>
</tr>
<tr class="odd">
<td>Bank ID</td>
<td>(blank in screenshot)</td>
<td>TAS-side grouping identifier (not required for Direct Debit). Set per local convention.</td>
</tr>
<tr class="even">
<td>Credit card reconciliation</td>
<td>No</td>
<td>Out of scope for this bank account.</td>
</tr>
<tr class="odd">
<td>Positive pay</td>
<td>Not configured</td>
<td>Wisetech does not run Positive Pay; the Positive Pay FastTab is empty.</td>
</tr>
<tr class="even">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>The right-hand button bar on this form (Direct debit, AP EFT+, eSettlement/lockbox processing, etc.) is how each TAS module's per-bank-account subform is reached. The Direct debit button is the entry point to page7.2 below.</p></td>
</tr>
</tbody>
</table>

## 

## 

## 

## 

## 

## 

## 

## 

## 7.2 Direct debit subform


*Bank account → Direct debit - bank account 100039BANK / MOP DDHSBCUS*

The Direct debit subform binds the bank account to one or more Methods of Payment, attaches the file format (via the MOP), and carries the per-bank-account overrides for Bank Fabric file location, communications IDs and additional format-specific fields (HSBC Connect ID / SIRET ID, Creditor Id).

Path: Setup → Bank account → Direct debit button.

### 7.2.1 Header / Method of payment

| **Field**         | **Value** | **Notes**                                                                                                                                                  |
|-------------------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Method of Payment | DDHSBCUS  | The Direct Debit MOP used by this bank account (see page8). One Method of Payment row exists per file format / business variant the bank account supports. |

### 7.2.2 Posted Payment Reversal FastTab

| **Field**                                         | **Value**         | **Notes**                                                                                                                                                                                                                                            |
|---------------------------------------------------|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Use Treasury Automation Suite Parameters Defaults | Yes               | When Yes (as shown), the fields below are disabled and the values from page5.2.5 are used. When unchecked, the fields below can be overridden per bank account / MOP. Set to Yes here so that all bank accounts inherit the same reversal behaviour. |
| Allow one-click posted payment reversal           | Yes (inherited)   | From page5.2.5.                                                                                                                                                                                                                                      |
| Reversal journal name                             | CPJL (inherited)  | From page5.2.5.                                                                                                                                                                                                                                      |
| Reversal method of payment                        | DDREV (inherited) | From page5.2.5.                                                                                                                                                                                                                                      |
| Automatically post payment journal                | No (inherited)    | From page5.2.5.                                                                                                                                                                                                                                      |

### 7.2.3 Account/Format Info FastTab (read-only)

| **Field**           | **Value**        | **Notes**                                                                 |
|---------------------|------------------|---------------------------------------------------------------------------|
| Bank account        | 100039BANK       | Read-only from the D365 Cash and Bank record.                             |
| Currency            | USD              | Read-only. HSBC USA collection account is USD-denominated.                |
| Name                | HSBC Bank USA NA | Read-only.                                                                |
| BSB number          | [redacted]        | Routing number - HSBC USA ABA. Read-only from D365 Cash and Bank.         |
| SWIFT code          | [redacted]         | HSBC USA SWIFT BIC. Read-only.                                            |
| IBAN                | (blank)          | IBAN not used for HSBC USA.                                               |
| Bank account number | [redacted]        | Read-only from D365 Cash and Bank.                                        |
| Bank account type   | Current account  | Read-only. Maps to the SKSoft "Checking" type per Manual page3.1.2.5.2.2. |

### 7.2.4 Additional fields FastTab (format-specific)

The Additional fields grid is populated by the BFL format and surfaces the format-specific values that the destination bank requires on every collection file. The grid below is for the DDHSBCUS (HSBC US) MOP/format combination and is the format-specific overlay on top of the Company Info / File Header FastTabs.

<table>
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 23%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Description</strong></th>
<th><strong>Fixed value</strong></th>
<th><strong>Code display value</strong></th>
<th><strong>Required</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>HSBC Connect ID / SIRET ID</td>
<td>[redacted]</td>
<td></td>
<td>Yes</td>
</tr>
<tr class="even">
<td>Creditor Id</td>
<td>[redacted]</td>
<td></td>
<td>Yes</td>
</tr>
<tr class="odd">
<td colspan="4"><p><strong>NOTE</strong></p>
<p>The HSBC Connect ID / SIRET ID and Creditor Id are HSBC-issued identifiers per collection account. They are issued during the HSBC onboarding process per country and per account. Verify with HSBC before changing - an incorrect value will cause HSBC to reject the entire file.</p></td>
</tr>
</tbody>
</table>

### 

### 

### 7.2.5 Company info FastTab

| **Field**                                         | **Value**                           | **Notes**                                                                                                                                                                                   |
|---------------------------------------------------|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Use Treasury Automation Suite parameters defaults | Yes                                 | When Yes, the Company Name / Originating DFI id / Originating DFI name are inherited from page5.1.                                                                                          |
| Company Name                                      | Wisetech Global (Australia) Pty Ltd | Inherited from page5.1.                                                                                                                                                                     |
| Originating DFI id                                | 342011                              | Inherited from page5.1.                                                                                                                                                                     |
| Originating DFI name                              | (blank)                             | Inherited from page5.1.                                                                                                                                                                     |
| Company ids are unique by payment specification   | No                                  | Off. Wisetech uses the same Company ID across PPD / CCD / CCD+ where applicable. Override only if a bank explicitly requires per-entry-class Company IDs (rare for HSBC outside of US ACH). |
| PPD / CCD Company ID/Name                         | (blank)                             | Not used because the unique-by-spec toggle is Off.                                                                                                                                          |

### 7.2.6 File/Header FastTab

| **Field**                                         | **Value**                    | **Notes**                                                                                                    |
|---------------------------------------------------|------------------------------|--------------------------------------------------------------------------------------------------------------|
| Use Treasury Automation Suite parameters defaults | Yes                          | When Yes, Immediate Destination / Origin / File ID Modifier / CR/LF / Block fill are inherited from page5.1. |
| Immediate destination                             | 342011 (inherited)           | From page5.1.                                                                                                |
| Immediate origin                                  | PC000006525 (inherited)      | From page5.1.                                                                                                |
| File ID Modifier                                  | Alphabetic (A-Z) (inherited) | From page5.1.                                                                                                |
| Carriage return / Line feed                       | No (inherited)               | From page5.1.                                                                                                |

### 7.2.7 File info FastTab

| **Field**                                         | **Value**                     | **Notes**                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------------------------------------------------|-------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Use Treasury Automation Suite parameters defaults | Yes                           | When Yes, BankFabric Direct Debit file location, Archive, Header/trailer id, Delete file after sending and Bank holiday group id are inherited from page5.3. The Outbound / Inbound communications IDs below are still explicit overrides per bank account.                                                                                                                                                               |
| BankFabric Direct Debit file location             | HSBC-DIRECTDEBIT (inherited)  | From page5.3. The Bank Fabric folder Direct Debit files are written into for this legal entity.                                                                                                                                                                                                                                                                                                                           |
| Archive                                           | Yes (inherited)               | From page5.3.                                                                                                                                                                                                                                                                                                                                                                                                             |
| Header/trailer id                                 | A (inherited)                 | From page5.3.                                                                                                                                                                                                                                                                                                                                                                                                             |
| Delete file after sending                         | No (inherited)                | From page5.3.                                                                                                                                                                                                                                                                                                                                                                                                             |
| Bank holiday group id                             | (blank, inherited)            | From page5.3.                                                                                                                                                                                                                                                                                                                                                                                                             |
| Character replacement group id                    | (blank)                       | No replacement group attached to this bank account. Set explicitly if the format begins to fail HSBC character validation.                                                                                                                                                                                                                                                                                                |
| Outbound Communications ID                        | HSBC_AU_DDOUT (in screenshot) | Outbound communication ID for this bank account. Note: the screenshot is on the 101A / 100039BANK row but Outbound Comms ID shows HSBC_AU_DDOUT - this is set per the Bank-Account configuration; verify that the HSBC US bank account is using the correct HSBC US outbound communication once that record is finalised by Treasury (it may need to be a separate HSBC_US_DDOUT communication ID configured in page5.5). |
| Inbound communication id                          | HSBC_AU_DDIN                  | Inbound communication used to pick up HSBC return / pain.002 files for this bank account (see page5.5 and page13.3.3).                                                                                                                                                                                                                                                                                                    |
| BankFabric inbound file location                  | HSBC-DD-INBOUND               | Bank Fabric folder into which inbound return files are dropped (see page13.4.2).                                                                                                                                                                                                                                                                                                                                          |
| Control file format id / Control File Name        | (blank)                       | Control files are not used for the HSBC pain.008 format. Populate only if the BFL format selected has a control file member configured.                                                                                                                                                                                                                                                                                   |

### 7.2.8 Email FastTab

| **Field**                                         | **Value** | **Notes**                                                                                                                                                                                                                                                                                                                                         |
|---------------------------------------------------|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Use Treasury Automation Suite Parameters Defaults | Yes       | When Yes, the bank-account-level email template / reply-to / company-name / attachment defaults are inherited from page5.2 (TAS Parameters → AP EFT+/Direct Debit \> E-mail notification tab). At Go Live these values are inherited but have no operational effect because the Direct Debit e-mail notifications module toggle is Off (page4.1). |

### 7.2.9 Internal Contact FastTab

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Use TAS Parameters Defaults</td>
<td>Yes (inherited)</td>
<td>When Yes, the Contact name / phone / e-mail are inherited from page5.2.4 (all blank at parameter level). When mandate processing is brought online, populate per bank account here so that mandate e-mails carry the correct return contact.</td>
</tr>
<tr class="even">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>Repeat this subform configuration for every Direct-Debit-enabled bank account at Wisetech - HSBC AU, HSBC HK, HSBC SG, HSBC UK, HSBC US, Westpac AU and Westpac NZ. The per-bank-account BankFabric file location, Communication IDs and Additional fields (HSBC Connect ID / SIRET ID, Creditor Id) differ between banks and between legal entities. Use the bank-account list as the authoritative starting point when reviewing the configuration in a new environment.</p></td>
</tr>
</tbody>
</table>

# 8. D365 Methods of Payment - Customers

Methods of Payment (MOPs) for Direct Debit collections are standard D365 Customer methods of payment (Accounts receivable → Payments setup → Methods of payment). The TAS additions to this form are visible on the File formats FastTab - the "Direct debit method of payment" / "AP EFT+/Direct debit method of payment" toggle and the "Format ID" / "Payment specification" references to TAS file format records.

Reference (standard D365 form): Microsoft Learn - Methods of payment (Accounts receivable). https://learn.microsoft.com/dynamics365/finance/accounts-receivable/methods-of-payment-customers

## 8.1 DDHSBCHK - HSBC Hong Kong


*Methods of payment - DDHSBCHK (Direct Debit Hong Kong)*

DDHSBCHK is the principal Direct Debit MOP used to collect from HSBC Hong Kong customer accounts. It is linked to the TAS file format UK-HSBC-XML-HK-AR via the File formats FastTab.

| **Field**                                                                    | **Value**              | **Notes**                                                                                                                                                                                                                                                                                             |
|------------------------------------------------------------------------------|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Method of payment                                                            | DDHSBCHK               | Wisetech identifier for the HSBC HK Direct Debit MOP.                                                                                                                                                                                                                                                 |
| Description                                                                  | Direct Debit Hong Kong |                                                                                                                                                                                                                                                                                                       |
| Period                                                                       | Tax Invoice            | Period at which transactions are summarised. Tax Invoice is required by AR for HK tax-document tracking.                                                                                                                                                                                              |
| Grace period                                                                 | 0                      | No grace period.                                                                                                                                                                                                                                                                                      |
| Payment status                                                               | Sent                   | D365 payment status set when the journal line moves into the Direct Debit file (per the "Mark lines as sent option = At completion" setting in page5.2.8, the status changes once the file is marked Complete).                                                                                       |
| Payment type                                                                 | Electronic payment     | Standard D365 classification.                                                                                                                                                                                                                                                                         |
| Direct debit method of payment                                               | Yes                    | TAS field - required for TAS to generate a Direct Debit file from a journal that uses this MOP.                                                                                                                                                                                                       |
| Customer reimbursement MoP                                                   | No                     | This MOP is a Direct Debit collection MOP, not a customer reimbursement MOP.                                                                                                                                                                                                                          |
| File formats - TAS FORMATS - Direct Debit Format                             | UK-HSBC-XML-HK-AR      | Links the MOP to the BFL Direct Debit format (see page6.1). Cannot be added manually here - the format must first exist in the BFL library and be imported via TAS Parameters \> Modules.                                                                                                             |
| File formats - Run export script                                             | No                     | Standard D365 - no scripted export used.                                                                                                                                                                                                                                                              |
| File formats - TAX INVOICE UPDATE - Create and post draw journal automati... | No                     | Draw-down journal automation not used.                                                                                                                                                                                                                                                                |
| Posting - Account type                                                       | Bank                   | Posting type Bank - the offset is the bank account directly (Cash and Bank).                                                                                                                                                                                                                          |
| Posting - Bridging posting                                                   | No                     | Direct posting to the customer / bank account; no bridging account is used.                                                                                                                                                                                                                           |
| Bridging account by bank account / Bridging account                          | No / (blank)           | Aligns with Bridging posting = No.                                                                                                                                                                                                                                                                    |
| SEPA - Require mandate                                                       | No                     | HK does not use SEPA mandates.                                                                                                                                                                                                                                                                        |
| Bill of Exchange - Type of draft                                             | No draft               | BoE not applicable to this MOP.                                                                                                                                                                                                                                                                       |
| Payment control                                                              | (standard D365)        | See Payment control FastTab on the form - Bank transaction type is m..., Offset account has the typ..., Cheque number is mandat..., Payment specification is m..., Payment ID is mandatory, Payment notes is mandatory, Payment reference is m... - defaults from the format / accepted as displayed. |
| Payment attributes                                                           | (standard D365)        | See Payment attributes FastTab - Payment account, Third party bank, Payment ID, Belgian structured paymen... - controlled by the format.                                                                                                                                                              |

## 8.2 DDHSBCSG - HSBC Singapore

| **Field**                          | **Value**              | **Notes**                                                                           |
|------------------------------------|------------------------|-------------------------------------------------------------------------------------|
| Method of payment                  | DDHSBCSG               | Wisetech identifier - HSBC Singapore Direct Debit MOP.                              |
| Description                        | Direct Debit Singapore | Same pattern as DDHSBCHK; visible in the MOP list filter in the HSBC HK screenshot. |
| Direct debit method of payment     | Yes                    | TAS toggle On.                                                                      |
| File formats - Direct Debit Format | (per BFL - HSBC SG)    | Detailed format ID held in the File Formats & Payment Specifications Reference.     |

## 8.3 DDHSBCUK - HSBC United Kingdom

| **Field**                          | **Value**           | **Notes**                                                                                                     |
|------------------------------------|---------------------|---------------------------------------------------------------------------------------------------------------|
| Method of payment                  | DDHSBCUK            | Wisetech identifier - HSBC UK Direct Debit MOP (BACS variant also configured per the DD file formats folder). |
| Description                        | Direct Debit UK     | Visible in the MOP list filter in the HSBC HK screenshot.                                                     |
| Direct debit method of payment     | Yes                 | TAS toggle On.                                                                                                |
| File formats - Direct Debit Format | (per BFL - HSBC UK) | Detailed format ID held in the File Formats & Payment Specifications Reference.                               |

## 8.4 DDHSBCUS - HSBC USA

| **Field**                          | **Value**                           | **Notes**                                                                                                                                                                                       |
|------------------------------------|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Method of payment                  | DDHSBCUS                            | Wisetech identifier - HSBC US Direct Debit MOP. Linked from the Bank Account documented in page7.                                                                                               |
| Description                        | Direct Debit USA                    | Visible in the MOP list filter in the HSBC HK screenshot.                                                                                                                                       |
| Direct debit method of payment     | Yes                                 | TAS toggle On.                                                                                                                                                                                  |
| File formats - Direct Debit Format | (per BFL - HSBC US ACH-CCD variant) | Detailed format ID held in the File Formats & Payment Specifications Reference. US ACH-CCD-style formats use Company offset and balanced-file options on the bank account - verify per page5.3. |

## 

## 8.5 DDWBCAU / DDWBCNZ - Westpac AU and NZ

| **Field**                          | **Value**                      | **Notes**                                                                                                                                                   |
|------------------------------------|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Method of payment                  | DDWBCAU                        | Wisetech identifier - Westpac AU Direct Debit MOP. Used on the Customer eBanking Payment Specifications record shown in page9.3 (DDWBCAU / DE / [customer code]). |
| Description                        | Direct Debit Westpac AU        |                                                                                                                                                             |
| Direct debit method of payment     | Yes                            | TAS toggle On.                                                                                                                                              |
| File formats - Direct Debit Format | WBC AU / WBC AU DE (per BFL)   | BECS Direct Entry style format. The DE payment specification is the operative variant.                                                                      |
| Method of payment                  | DDWBCNZ                        | Wisetech identifier - Westpac NZ Direct Debit MOP.                                                                                                          |
| Description                        | Direct Debit Westpac NZ        |                                                                                                                                                             |
| File formats - Direct Debit Format | WBC NZ / WBC NZ DDCO (per BFL) | NZ DDCO format. The DDCO payment specification is the operative variant.                                                                                    |

## 8.6 DDREV - Direct Debit Reversal

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Method of payment</td>
<td>DDREV</td>
<td>Wisetech identifier - used on the one-click posted payment reversal journal (page5.2.5 and page7.2.2). Visible in the MOP list filter in the HSBC HK screenshot.</td>
</tr>
<tr class="even">
<td>Description</td>
<td>Direct Debit Reversal</td>
<td></td>
</tr>
<tr class="odd">
<td>Period</td>
<td>Total</td>
<td>Standard D365 - sum reversal per customer.</td>
</tr>
<tr class="even">
<td>Payment type</td>
<td>Electronic payment</td>
<td>Standard D365.</td>
</tr>
<tr class="odd">
<td>Direct debit method of payment</td>
<td>No</td>
<td>When Off, no TAS file is generated by this MOP. DDREV is therefore a posting-only MOP - it exists to record the reversal entry, not to enqueue a new file.</td>
</tr>
<tr class="even">
<td>File formats - Format ID</td>
<td>(blank)</td>
<td>Not used.</td>
</tr>
<tr class="odd">
<td>File formats - Payment specification</td>
<td>(blank)</td>
<td>Not used.</td>
</tr>
<tr class="even">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>Posting on MOP DDREV creates the journal reversal entry but does NOT enqueue a file to Bank Fabric. Use only when AR and the receiving bank have agreed the reversal will be handled outside the Direct Debit flow.</p></td>
</tr>
</tbody>
</table>

# 9. Customer Master & eBanking Details

To collect from a customer via Direct Debit, three records must exist and align:

\(a\) the customer master record in D365 with the customer bank account on the Payment FastTab;

\(b\) a customer bank account record on the customer with bank/account numbers, SWIFT and IBAN where required; and

\(c\) a Customer eBanking Details record in TAS, with one or more Payment Specifications.

The "At customer create/update" auto-create switch in page 5.2.7 reduces manual maintenance - but the values still must be validated.

## 9.1 Customer eBanking Details - header


*Customer eBanking details - header (customer 101A-[customer code], [customer])*

Path: Modules → Treasury Automation Suite → Common → Customer eBanking details.

The eBanking record holds the per-customer TAS settings.

| **Field**                                                                  | **Value**                | **Notes**                                                                                                                                                                                                                                                                                        |
|----------------------------------------------------------------------------|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Customer company                                                           | 101A                     | Customer eBanking records are per-legal-entity.                                                                                                                                                                                                                                                  |
| Invoice account                                                            | [customer code]                | Joins to the D365 customer master ([customer]).                                                                                                                                                                                                                                    |
| Customer name                                                              | [customer] | Display-only from the customer master.                                                                                                                                                                                                                                                           |
| Alternate customer name                                                    | [customer code]                | Optional override used when bank-side returns may come back under a different name. Set to the customer account by default.                                                                                                                                                                      |
| eSettlement/lockbox - Settlement method                                    | Oldest due date          | Informational only - eSettlement is NOT in scope for this implementation (see page4.1). This field is shown because the eBanking record is shared with eSettlement; it has no runtime effect for Direct Debit because Direct Debit settles its own customer payment journal lines on completion. |
| eSettlement - Use Treasury Automation Suite parameters defaults            | Yes                      | Inherits eSettlement defaults - irrelevant at Go Live.                                                                                                                                                                                                                                           |
| Direct debit settings - Direct debit active                                | Yes                      | Required for this customer to be paid via Direct Debit. Default is Yes when the eBanking record is auto-created (see page5.2.7).                                                                                                                                                                 |
| Direct debit settings - Inactive date                                      | (blank)                  | Set only when deactivating the customer from Direct Debit without disabling the customer master.                                                                                                                                                                                                 |
| Direct debit settings - Enable method of payment / payment spec in journal | Yes                      | Allows AR to select the MOP and Payment Specification on individual journal lines (rather than always using the customer default). Required when a single customer is collected against multiple payment specifications.                                                                         |
| Direct debit e-mail / Customer reimbursement e-mail                        | No                       | E-mail FastTabs inherit from the bank account (which inherits from page5.2 E-mail notification tab). Operationally inactive at Go Live because the Direct debit e-mail notifications toggle is Off (page4.1).                                                                                    |

## 

## 

## 

## 

## 

## 

## 9.2 Customer bank accounts


*Customer bank accounts - [customer code] / [customer] ([redacted], BSB [redacted], AUD)*

The customer bank account record holds the bank-side identification that goes into the Direct Debit collection record - BSB, bank account number, SWIFT, IBAN where used, currency and bank account type.

This record is standard D365 Accounts Receivable (Customer \> Bank accounts); TAS reads it via the Customer eBanking Payment Specification (page9.3).

| **Field**                                                                                   | **Value**                | **Notes**                                                                                                                                                         |
|---------------------------------------------------------------------------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bank account                                                                                | [customer code]                | Customer bank account ID - by convention, matches the customer account.                                                                                           |
| Name                                                                                        | [customer] | Display name.                                                                                                                                                     |
| Bank account number                                                                         | [redacted]                   | Customer bank account number - the account from which the Direct Debit collection will be drawn.                                                                  |
| Customer account                                                                            | [customer code]                | Joins to the D365 customer master.                                                                                                                                |
| Customer name                                                                               | [customer] | Display.                                                                                                                                                          |
| BSB number type                                                                             | None                     | No specific BSB type (the BSB number below carries the routing). For NZ DDCO this would be set per Westpac NZ's onboarding instructions.                          |
| BSB number                                                                                  | [redacted]                  | Australian BSB - Westpac branch. Combined with bank account number [redacted], this is the AUD account against which the Westpac AU Direct Debit collection is drawn. |
| SWIFT code / IBAN / CIN                                                                     | (blank)                  | Not used for a domestic AUD BECS collection.                                                                                                                      |
| Currency                                                                                    | AUD                      | Customer collection currency.                                                                                                                                     |
| Bank account type                                                                           | Current account          | Standard D365 - the SKSoft equivalent (Checking) is set via the BFL format mapping.                                                                               |
| Country/region / ESR                                                                        | (blank)                  | Not used for this customer.                                                                                                                                       |
| Payment FastTab - Text code / Message to bank / Exchange reference / Cross rate             | (blank)                  | Optional free-text bank-routing hints - left blank for a standard BECS Direct Debit collection.                                                                   |
| Prenotes / Address / Contact information / Customer reimbursement Intermediary/Credit party | (blank / collapsed)      | Not required for BECS DDR. The Address FastTab is empty - Westpac AU does not require a beneficiary address in the customer block of the file.                    |

## 9.3 Customer eBanking Details - Payment Specifications


*Customer eBanking payment spec details - DDWBCAU / DE / [customer code]*

Each Customer eBanking record holds one or more Payment Specification records, uniquely identified by the combination of Method of Payment + Payment Specification + Customer Bank Account.

The grid shown is the DDWBCAU / DE / [customer code] record for customer [customer] in legal entity 101A.

Path: Customer eBanking details → Payment specifications button.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Method of payment</td>
<td>DDWBCAU</td>
<td>Identifies the MOP from page8.5.</td>
</tr>
<tr class="even">
<td>Payment specification</td>
<td>DE</td>
<td>Identifies the payment specification - Direct Entry (BECS DDR) for Westpac AU.</td>
</tr>
<tr class="odd">
<td>Customer bank account</td>
<td>[customer code]</td>
<td>The customer bank account record from page9.2 from which funds will be drawn.</td>
</tr>
<tr class="even">
<td>Settings - Payment bank account</td>
<td>100045BANK</td>
<td>Wisetech's bank account that this customer will be collected INTO (the receiving Westpac AU collection account). Linked to a TAS Bank Account record per page7. Distinct from the customer bank account above.</td>
</tr>
<tr class="odd">
<td>Settings - Record summary</td>
<td>Payment (inherited)</td>
<td>Inherits from page5.2.6 by default. Each customer's invoices are netted to one Direct Debit record per cycle.</td>
</tr>
<tr class="even">
<td>Settings - Allow customer bank credit</td>
<td>No (inherited)</td>
<td>Inherits from page5.2.6.</td>
</tr>
<tr class="odd">
<td>Account info - BSB number / Bank account number</td>
<td>[redacted] / [redacted] (read-only)</td>
<td>Read-only from the customer bank account record (page9.2).</td>
</tr>
<tr class="even">
<td>Account info - BSB number type</td>
<td>None (read-only)</td>
<td>Read-only.</td>
</tr>
<tr class="odd">
<td>Account info - Direct debit prenote required</td>
<td>Not enabled</td>
<td>Reflects the TAS Parameter setting in page5.3 (Require prenotes = No).</td>
</tr>
<tr class="even">
<td>Additional fields - Transaction Code</td>
<td>Code display value: Externally initiated debit items (Required)</td>
<td>ISO 20022 / BECS transaction code. "Externally initiated debit items" is the BECS DDR code for a creditor-initiated collection. Required field - defaulted from the BFL DE payment specification (see page6.2).</td>
</tr>
<tr class="odd">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>For customers that need to be collected via more than one payment specification (e.g. a customer that pays some invoices via DE and others via a different specification), create one Payment Specification row per combination.</p>
<p>The unique key is MOP + Specification + Customer bank account, so the same customer can carry multiple rows.</p>
<p>The customer default (green tick column on the list, set via the Update Customer Defaults button) drives the value that defaults onto a journal line for that customer.</p></td>
</tr>
</tbody>
</table>

# 10. AR Payment Journal Setup (DD-CPJL)

Wisetech operates one customer payment journal name dedicated to Direct Debit collections: DD-CPJL. Workflow is enabled on this journal and routes through the standard D365 Customer payment workflow (see page12).

The journal name is a standard D365 record created via General ledger → Journal setup → Journal names.

Reference (standard D365 form): Microsoft Learn - Journal names: https://learn.microsoft.com/dynamics365/finance/general-ledger/general-journal-processing

## 10.1 DD-CPJL - Direct Debit Customer Payment Journal


*Journal names - DD-CPJL (Direct debit Customer Payment Journal)*

Path: General ledger → Journal setup → Journal names → DD-CPJL.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Name</td>
<td>DD-CPJL</td>
<td>Journal name ID.</td>
</tr>
<tr class="even">
<td>Description</td>
<td>Direct debit Customer Payment Journal</td>
<td>Customer-facing name on the journal lookup.</td>
</tr>
<tr class="odd">
<td>Journal type</td>
<td>Customer payment</td>
<td>Standard D365 journal type - required for the journal to enrol in the standard Customer payment workflow.</td>
</tr>
<tr class="even">
<td>Bank transfer journal</td>
<td>No</td>
<td>Not used.</td>
</tr>
<tr class="odd">
<td>Customer reimbursement journal</td>
<td>No</td>
<td>Not used.</td>
</tr>
<tr class="even">
<td>TAS JOURNAL OPTIONS - Payment request journal</td>
<td>No</td>
<td>Wisetech does not use payment requests on DD-CPJL.</td>
</tr>
<tr class="odd">
<td>Approval - Active</td>
<td>No</td>
<td>Field-level approval (the older D365 "Approve" flow) is Off. Workflow approval (next row) is the active mechanism.</td>
</tr>
<tr class="even">
<td>Approval workflow</td>
<td>Yes</td>
<td>Workflow approval is enabled - see page12 for the workflow design.</td>
</tr>
<tr class="odd">
<td>Workflow</td>
<td>000214</td>
<td>The workflow ID associated with this journal. References the Customer payment workflow shown in page12 (Active version 1.0.2.0).</td>
</tr>
<tr class="even">
<td>Automatically submit ledger journal to ...</td>
<td>No</td>
<td>Off - the journal is submitted manually by AR after the lines have been entered. Avoids accidental submissions during draft preparation.</td>
</tr>
<tr class="odd">
<td>BLOCKING - Private for user group</td>
<td>(blank)</td>
<td>No user-group restriction on who can edit the journal.</td>
</tr>
<tr class="even">
<td>VOUCHER NUMBER - New voucher</td>
<td>In connection with balance</td>
<td>Standard D365 - new voucher per balanced set of lines.</td>
</tr>
<tr class="odd">
<td>VOUCHER NUMBER - Voucher series</td>
<td>101A-DD</td>
<td>Per-legal-entity voucher series for Direct Debit. Each Direct-Debit-enabled legal entity needs its own [LE]-DD voucher series.</td>
</tr>
<tr class="even">
<td>VOUCHER NUMBER - Document</td>
<td>(blank)</td>
<td>No specific document attached to the voucher.</td>
</tr>
<tr class="odd">
<td>Number allocation at posting</td>
<td>No</td>
<td>Standard D365 - number allocated at journal-line entry.</td>
</tr>
<tr class="even">
<td>OFFSET ACCOUNT PROPOSAL - Fixed offset account</td>
<td>No</td>
<td>No fixed offset - the offset is taken from the MOP / customer bank account on each line.</td>
</tr>
<tr class="odd">
<td>OFFSET ACCOUNT PROPOSAL - Account type / Offset account</td>
<td>Ledger / (blank)</td>
<td>Account type Ledger is recorded but the offset account is blank, which means the offset is sourced from the per-line MOP rather than from a fixed offset on the journal name.</td>
</tr>
<tr class="even">
<td>POSTING - Detail level</td>
<td>Details</td>
<td>Each journal line posts as a separate voucher detail - required for downstream reconciliation against the per-line acknowledgement from the bank.</td>
</tr>
<tr class="odd">
<td>POSTING - Posting layer</td>
<td>Current</td>
<td>Standard D365 - posts to the Current ledger layer only.</td>
</tr>
<tr class="even">
<td>POSTING - Fees posting</td>
<td>Keep fees in journal</td>
<td>Standard D365 - bank fees recorded on the journal line.</td>
</tr>
<tr class="odd">
<td>CURRENCY - Fixed rate / Currency</td>
<td>No / (blank)</td>
<td>No fixed-rate override.</td>
</tr>
<tr class="even">
<td>GST - Amounts include GST</td>
<td>No</td>
<td>Standard D365.</td>
</tr>
<tr class="odd">
<td>GST - Hide GST fields in journal entry forms</td>
<td>No</td>
<td>Standard D365.</td>
</tr>
<tr class="even">
<td>eftsure Gov Id/GST validation</td>
<td>No</td>
<td>Off on Direct Debit collections - eftsure is a vendor-payment verification (covered in the eftsure inside D365FO Configuration Document); customer DD collections are not in eftsure's scope.</td>
</tr>
<tr class="odd">
<td>BANK - Summarise amounts in bank account</td>
<td>No</td>
<td>Off - each line posts to the bank account individually (matching Detail level = Details above).</td>
</tr>
<tr class="even">
<td>BANK - Summarisation criteria</td>
<td>Do not summarise</td>
<td>Aligns with Summarise = No.</td>
</tr>
<tr class="odd">
<td>Financial dimensions</td>
<td>Default - (No default per dimension)</td>
<td>No defaulted financial dimension; financial dimensions are sourced from the customer / project / department per AR line.</td>
</tr>
<tr class="even">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>New legal entities adding Direct Debit must create an equivalent DD-CPJL journal name with the same Journal type, Approval workflow, Voucher series naming convention ([LE]-DD), and the same Posting / GST / Bank options as documented above.</p>
<p>Update the workflow association on the new journal to point at the same workflow template once the workflow is propagated to that legal entity.</p></td>
</tr>
</tbody>
</table>

# 11. Approval Workflow - Customer payment workflow

The Customer payment journal workflow controls who approves a Direct Debit customer payment journal before TAS can transmit the file. It is a standard D365 workflow of type CustPaymentTemplate (Accounts receivable workflows category).

Reference (standard D365 forms):

Microsoft Learn - Workflow system overview: https://learn.microsoft.com/dynamics365/fin-ops-core/fin-ops/organization-administration/overview-workflow-system;

User groups: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/tasks/create-user-group

## 11.1 Workflow templates list


*Accounts receivable \> Setup \> Accounts receivable workflows - workflow 000214*

Path: Accounts receivable → Setup → Accounts receivable workflows.

The list shows the active workflow registered in legal entity 101A.

The Customer payment workflow (Type: CustPaymentTemplate, Association: 101A, Active version 1.0.2.0) is the one in scope for this document and is the workflow referenced by Journal Name DD-CPJL (page11).

| **Field**      | **Value**                 | **Notes**                                                                 |
|----------------|---------------------------|---------------------------------------------------------------------------|
| Status         | Active                    | Workflow is Active in legal entity 101A.                                  |
| Default        | Yes (✓)                   | Marked as the default Customer payment workflow.                          |
| ID             | 000214                    | Workflow ID - matches the value visible on DD-CPJL → Workflow (page11.1). |
| Name           | Customer payment workflow | Free-text name on the workflow template record.                           |
| Association    | 101A                      | Legal entity association.                                                 |
| Type           | CustPaymentTemplate       | Standard D365 workflow template type for Customer payment journals.       |
| Instances      | 0                         | Number of in-progress workflow instances at the time of the screenshot.   |
| Active version | 1.0.2.0                   | Currently active version. Increment when republishing the workflow.       |

## 11.2 Workflow design


*Customer payment workflow - top-level workflow canvas (workflow editor)*

The top-level workflow has a single Approval element (Approve customer payment) between Start and End.

The approval element contains one approval step (Direct debit journal approval), documented in page12.3 below.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><p><strong>NOTE</strong></p>
<p>Because there is only one approval step, the workflow is linear - Start → Direct debit journal approval → End. There is no escalation, conditional branching or parallel activity.</p>
<p>If approval thresholds need to differ by collection size or by destination bank in future, a Conditional decision or Manual decision element from the toolbox can be added between Start and the approval - that is a workflow-version change and requires republishing (Active version on the workflow list increments).</p></td>
</tr>
</tbody>
</table>

## 12.3 Approval step - Direct debit journal approval


*Direct debit journal approval - Assignment \> Role based*

The single approval step inside the Approve customer payment element is named Direct debit journal approval.

It is role-based and routes to the Receipting Approvers user group (RECEIPTING - see page12.4).

| **Field**                             | **Value**                                                                                                              | **Notes**                                                                                                                                                                                                                                                                                           |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Step name                             | Direct debit journal approval                                                                                          | Visible at the top of the workflow Properties dialog. This is the user-facing label that appears in the assigned approver's D365 work-item list.                                                                                                                                                    |
| Subject (notification)                | Please approve: Direct debit journal %Ledger journal table.JournalNum% - %Ledger journal table.Name% …                 | Email / work-item subject line. Uses standard D365 placeholders - %Ledger journal table.JournalNum% expands to the journal voucher number; %Ledger journal table.Name% expands to the journal name (e.g. DD-CPJL).                                                                                  |
| Instructions                          | Direct debit journal %Ledger journal table.JournalNum% - %Ledger journal table.Name% has be… (truncated in screenshot) | Body of the work-item description that the approver sees. Uses the same %Ledger journal table.\*% placeholders as the subject.                                                                                                                                                                      |
| Assignment type                       | Role based                                                                                                             | Assigned to a D365 user group rather than to a specific named user or to a position hierarchy. Available tabs on the Assignment node are Assignment type, Role based, Time limit and Completion policy.                                                                                             |
| Role based - Type of participant      | User group participants                                                                                                | Routes the work item to every user that is a member of the Participant user group below.                                                                                                                                                                                                            |
| Role based - Participant              | Receipting Approvers                                                                                                   | User-group name - corresponds to the D365 user group ID RECEIPTING (see page12.4). Membership is documented in page12.4.2.                                                                                                                                                                          |
| Time limit                            | (not used - default settings)                                                                                          | No time limit / escalation has been configured on this step. If a journal is not actioned within an SLA in future, configure a Time limit and use the Escalation node (visible in the left pane of the Properties dialog) to route the work item to a fallback approver group.                      |
| Condition                             | (not used)                                                                                                             | No conditional clause is applied - every Direct debit journal submitted on DD-CPJL routes through this step regardless of amount, currency or destination bank. If amount-based or bank-based routing is needed in future, add a Conditional decision element upstream of this step (see page12.2). |
| Escalation                            | (not used)                                                                                                             | No escalation path is configured. Reassess as part of operational review after the first month of live running.                                                                                                                                                                                     |
| Basic Settings - Outcome on approval  | Workflow Complete (implied - single-step workflow)                                                                     | When the approver completes this step, the workflow completes. The journal becomes approved and can be posted; Create and Send Direct Debit Files becomes available against the journal (per the "Workflow create and send type = Change direct debit state - send later" parameter in page5.2.2).  |
| Basic Settings - Outcome on rejection | Return to originator (D365 default for single-step approval)                                                           | When the approver rejects the step, the journal returns to the AR creator for correction or cancellation.                                                                                                                                                                                           |


*Direct debit journal approval - Completion policy*

The Completion policy tab on the approval step controls how many members of the Receipting Approvers user group must approve before the step is complete.

Available options are Single approver, Majority of approvers, Percentage of approvers (with an editable %), and All approvers.

Wisetech has set the policy to Percentage of approvers = 33%.

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Completion policy</td>
<td>Percentage of approvers</td>
<td>The policy selected (radio button) on the screenshot. Wisetech does not use Single approver (too permissive for AR collections), Majority (operationally heavy), or All approvers (would stall if any approver is on leave).</td>
</tr>
<tr class="even">
<td>Percentage value</td>
<td>33%</td>
<td>At least 33% (rounded up) of the Receipting Approvers user-group members must approve before the workflow completes. With 4 members in the group at the time of the screenshot (see page12.4.2), 33% rounds up to at least 2 approvers per Direct Debit journal.</td>
</tr>
<tr class="odd">
<td colspan="3"><p><strong>NOTE</strong></p>
<p>Workflow rounds the percentage threshold UP.</p>
<p>With 4 RECEIPTING members, 33% × 4 = 1.32, which rounds up to 2 - so two AR approvers must complete this step.</p>
<p>If the group grows to 7 members, the threshold becomes 33% × 7 = 2.31 → 3 approvers. Any change to RECEIPTING membership should be re-tested against the rounding behaviour in UAT before applying to Production.</p></td>
</tr>
</tbody>
</table>

## 11.4 User group - RECEIPTING (Receipting Approvers)

The approval step depends on one D365 user group, maintained via System administration → Users → User groups.

### 11.4.1 User groups list


*User groups - RECEIPTING (Receipting Approvers) highlighted*

| **Field**       | **Value**            | **Notes**                                                                                                          |
|-----------------|----------------------|--------------------------------------------------------------------------------------------------------------------|
| Group ID        | RECEIPTING           | D365 user group identifier - referenced from the Direct debit journal approval step (page12.3, Participant field). |
| User group name | Receipting Approvers | Free-text display name on the workflow Properties dialog.                                                          |

### 11.4.2 RECEIPTING members


*User group RECEIPTING - Users tab - selected users*

Members visible at the time of the screenshot (Selected users column):

- Arash Najafi

- Christopher Clarke

- Maria Pabalan

- Zi Chen

Four members. With the Percentage of approvers = 33% completion policy from page12.3, at least 2 of the 4 must approve any DD-CPJL journal before the workflow completes.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr class="odd">
<td><p><strong>WARNING</strong></p>
<p>User group membership controls who can approve Direct Debit collections.</p>
<p>Changes to RECEIPTING membership MUST go through Wisetech's user-access review and be signed off by the Finance Systems owner.</p></td>
</tr>
</tbody>
</table>

# 13. Bank Fabric Configuration

## 13.1 Overview

Bank Fabric is SKSoft's hosted file integration and storage option for TAS.

At Wisetech, Bank Fabric is the chosen transport / file storage layer for all TAS modules - Direct Debit files flow D365 → Bank Fabric → receiving bank SFTP, and inbound pain.002 / acknowledgement files flow receiving bank SFTP → Bank Fabric → D365.

Selecting Bank Fabric concentrates the bank-side SFTP configuration, PGP key management and file routing into the Bank Fabric portal, and replaces the file path / archive path fields on every TAS form with a single "BankFabric file location" dropdown that points to a folder configured inside Bank Fabric.

Bank Fabric configuration consists of two halves:

- D365 side - the Setup Bank Integration form (page13.2), where the BankFabric API URL and PIN are exchanged once. This is shared with AP EFT+ - the same Bank Fabric tenancy carries both modules.

- Bank Fabric portal side - Communications and file locations (page13.3 and page13.4), where the bank-specific SFTP configuration, PGP keys and folder structure live.

## 13.2 D365 - Setup Bank Integration

Path: Modules → Treasury Automation Suite → Setup → Treasury Automation Suite parameters → Modules → Setup and configure (button) → Setup options for bank integration.

The form is shared by every TAS module in the tenancy - Direct Debit uses the same Bank Fabric tenancy as AP EFT+ and Bank Rec.

The full field-level reference (Bank integration options, BankFabric API URL, PIN exchange, Status / Reason, Test connection and the per-module Module configuration block) is documented in the SKSoft AP EFT+ Configuration Document page13.2 - the values are identical (the PIN exchange is per-tenancy, not per-module).

The DIRECT-DEBIT-specific row in that form is:

<table>
<colgroup>
<col style="width: 23%" />
<col style="width: 25%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Field</strong></th>
<th><strong>Value</strong></th>
<th><strong>Notes</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Module configuration - Electronic Funds Transfer</td>
<td>BankFabric</td>
<td><p>Drives the Direct Debit subform behaviour - when set to BankFabric, the file path fields on page5.3 and page7.2 are replaced by the BankFabric file location dropdown.</p>
<p>Confirm this row is BankFabric (not FileHub/Local) when troubleshooting any path-related Direct Debit error.</p></td>
</tr>
<tr class="even">
<td colspan="3"><p><strong>WARNING</strong></p>
<p>The PIN field is a SINGLE-USE code. If a PIN exchange has already completed (Status = PINExchangeComplete), do not click 'PIN exchange' again unless explicitly instructed by SKsoft Support - doing so will require a new PIN to be issued and may interrupt active file transfers. Use 'Test connection' for routine connectivity checks.</p></td>
</tr>
</tbody>
</table>

## 

## 13.3 Bank Fabric portal - Communications

The Bank Fabric portal hosts the bank-specific SFTP, PGP and routing configuration.

Each Communication entry inside Bank Fabric corresponds to a Communication ID in TAS (page5.5) and defines one direction of one bank's flow (outbound, inbound or relocation).

<table>
<colgroup>
<col style="width: 24%" />
<col style="width: 13%" />
<col style="width: 28%" />
<col style="width: 33%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Communication ID (TAS)</strong></th>
<th><strong>Direction</strong></th>
<th><strong>Purpose</strong></th>
<th><strong>Expected portal-side environment / settings</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>HSBC_AU_DDOUT</td>
<td>Outbound</td>
<td>Outbound HSBC AU Direct Debit transmission.</td>
<td><p>Environment WTG-PRD; Transmission HSBCPRD (HSBC AU Production SFTP);</p>
<p>Remote directory per HSBC's onboarding instructions;</p>
<p>PGP Sign / Encrypt with Wisetech's private signing key and HSBC's public encryption key (both held in Bank Fabric).</p></td>
</tr>
<tr class="even">
<td>HSBC_AU_DDIN</td>
<td>Inbound</td>
<td>HSBC AU pain.002 return / status file pickup.</td>
<td><p>Environment WTG-PRD; same HSBC AU Production SFTP endpoint as outbound; Remote directory the inbound bucket;</p>
<p>Filter that selects DD return files; PGP Decrypt / Verify.</p></td>
</tr>
<tr class="odd">
<td>HSBC_AU_DDRELO</td>
<td>Relocation</td>
<td>Move DD returns from shared HSBC inbox into DD inbound folder.</td>
<td><p>Environment WTG-PRD; Source directory shared HSBC inbox;</p>
<p>Filter that selects DD return files (and excludes Bank Rec CAMT53 statements); Destination the AP EFT+ / DD inbound folder per legal entity (page13.4.2).</p></td>
</tr>
<tr class="even">
<td>WBC_AU_DDOUT / WBC_AU_DDIN / WBC_AU_DDRELO</td>
<td>Out / In / Relocation</td>
<td>Westpac AU set - BECS DDR outbound, return pickup, and relocation between shared Westpac inbox and DD inbound folder.</td>
<td><p>Environment WTG-PRD; Transmission Westpac AU Production SFTP;</p>
<p>Remote directory and filter per Westpac onboarding.</p></td>
</tr>
<tr class="odd">
<td>WBC_NZ_DDOUT / WBC_NZ_DDIN / WBC_NZ_DDRELO</td>
<td>Out / In / Relocation</td>
<td>Westpac NZ set - NZ DDCO outbound, return pickup, and relocation.</td>
<td>Environment WTG-PRD; Transmission Westpac NZ Production SFTP; Remote directory and filter per Westpac NZ onboarding.</td>
</tr>
</tbody>
</table>

## 13.4 Bank Fabric portal - Bank file locations

Bank Fabric organises files into a Category → Location → Folder tree per environment.

Each leaf folder is what appears as a "BankFabric file location" value in the D365 dropdowns (page5.3 and page7.2).

Wisetech's WTG-PRD tree groups locations into Electronic Funds (per-bank-account outbound and inbound) and Electronic Funds file relocation (for the relocation flow).

### 13.4.1 Electronic Funds file relocation folders - Direct Debit

Relocation staging folders used by the HSBC_AU_DDRELO / WBC_AU_DDRELO / WBC_NZ_DDRELO communications.

Files arrive here from the shared bank inbox and are then forwarded into the per-entity DD inbound folder.


### 13.4.2 Direct Debit Inbound folders

The Direct Debit Inbound branch holds one folder per receiving-bank Direct Debit account / legal entity.

Each folder corresponds to a value in the BankFabric inbound file location field set on the Bank Account → Direct debit subform (page7.2 - "BankFabric inbound file location").

| **Folder**                           | **Maps to**                                                                                                    |
|--------------------------------------|----------------------------------------------------------------------------------------------------------------|
| HSBC-DD-INBOUND                      | HSBC AU Direct Debit inbound (returns from HSBC) - value referenced on the bank account screenshot in page7.2. |
| HSBC-DD-INBOUND-101A (or equivalent) | Per-LE HSBC AU inbound - to be confirmed against the portal once screenshots are added.                        |
| WBC-AU-DD-INBOUND                    | Westpac AU Direct Debit inbound (BECS DDR returns).                                                            |
| WBC-NZ-DD-INBOUND                    | Westpac NZ Direct Debit inbound (DDCO returns).                                                                |
| (HSBC HK/SG/UK/US DD-INBOUND)        | Per non-AU HSBC branch inbound - populate as each branch goes live.                                            |


### 13.4.3 Direct Debit Outbound folders

The Direct Debit Outbound branch holds one folder per bank account / legal entity.

Each folder corresponds to a value in the BankFabric Direct Debit file location dropdown configured in page5.3 (default) and page7.2 (per-bank-account override).

| **Folder**                                          | **Maps to**                                                                                  |
|-----------------------------------------------------|----------------------------------------------------------------------------------------------|
| HSBC-DIRECTDEBIT                                    | HSBC outbound - also the value visible in page5.3 and page7.2.7 (legal entity 101A default). |
| (WBC-AU-DD / WBC-NZ-DD)                             | Westpac AU and NZ outbound - to be confirmed against the portal once screenshots are added.  |
| (HSBC-HK-DD / HSBC-SG-DD / HSBC-UK-DD / HSBC-US-DD) | Per non-AU HSBC branch outbound - populate as each branch goes live.                         |


# Appendix A - Configuration checklist (post-deployment)

Use this checklist after any environment refresh, TAS upgrade or major configuration change to confirm the Direct Debit configuration still matches the values documented above.

<table>
<colgroup>
<col style="width: 6%" />
<col style="width: 71%" />
<col style="width: 21%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>#</strong></th>
<th><strong>Check</strong></th>
<th><strong>Reference</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>1</td>
<td><p>TAS Parameters - Modules:</p>
<p>Direct Debit Active = Yes;</p>
<p>AP EFT/DD multi-company file = Yes;</p>
<p>Direct debit e-mail notifications = No (at Go Live);</p>
<p>all other unrelated DD modules per screenshot.</p></td>
<td>Section 4.1</td>
</tr>
<tr class="even">
<td>2</td>
<td><p>TAS Parameters - Direct debit setup - General tab:</p>
<p>Workflow create-and-send type = Change direct debit state - send later;</p>
<p>Send later - make Create and send record = Yes;</p>
<p>Send later - Non-Consolidated processing = Yes;</p>
<p>Mark lines as sent option = At completion;</p>
<p>Auto create customer eBanking record - When missing at runtime = Yes;</p>
<p>Frequency to run field validation rules - Payment journal &gt; Change state = Yes.</p></td>
<td>Section 5.2</td>
</tr>
<tr class="odd">
<td>3</td>
<td><p>TAS Parameters - Direct debit setup - Posted payment reversal: Allow one-click = Yes;</p>
<p>Reversal journal name = CPJL;</p>
<p>Reversal method of payment = DDREV;</p>
<p>Automatically post payment journal = No.</p></td>
<td>Section 5.2.5</td>
</tr>
<tr class="even">
<td>4</td>
<td><p>TAS Parameters - Direct debit setup - Direct debit file info: Outbound Communications ID = HSBC_AU_DDOUT;</p>
<p>BankFabric Direct Debit file location = HSBC-DIRECTDEBIT; Archive = Yes;</p>
<p>Header/Trailer ID = A.</p></td>
<td>Section 5.3</td>
</tr>
<tr class="odd">
<td>5</td>
<td><p>TAS Parameters - Electronic Funds Transfer - Default information from bank account:</p>
<p>Immediate destination = 342011;</p>
<p>Immediate destination name = HSBC Bank Australia Limited; Immediate origin = PC000006525;</p>
<p>Company ID = PC000006525;</p>
<p>Originating DFI id = 342011;</p>
<p>File id modifier = Alphabetic (A-Z); CR/LF = No;</p>
<p>Block fill = No.</p></td>
<td>Section 5.1</td>
</tr>
<tr class="even">
<td>6</td>
<td><p>Communications:</p>
<p>HSBC_AU_DDOUT,</p>
<p>HSBC_AU_DDIN,</p>
<p>HSBC_AU_DDRELO,</p>
<p>WBC_AU_DDOUT,</p>
<p>WBC_AU_DDIN,</p>
<p>WBC_AU_DDRELO,</p>
<p>WBC_NZ_DDOUT,</p>
<p>WBC_NZ_DDIN,</p>
<p>WBC_NZ_DDRELO</p>
<p>records all exist and reference valid Bank Fabric environments.</p></td>
<td>Sections 5.5 / 13.3</td>
</tr>
<tr class="odd">
<td>7</td>
<td><p>DD File Formats - BFL formats exist for each receiving bank (HSBC HK/SG/UK/US,</p>
<p>Westpac AU, Westpac NZ);</p>
<p>each format is "Selected" so it is available in Bank Accounts.</p></td>
<td>Section 6.1</td>
</tr>
<tr class="even">
<td>8</td>
<td>DD inbound file group exists with the agreed pain.002 file format member and ACCP / ACWC / RJCT status actions mapped.</td>
<td>Section 6.3</td>
</tr>
<tr class="odd">
<td>9</td>
<td><p>Each Direct-Debit-enabled bank account has the DD subform configured with the correct MOP,</p>
<p>BankFabric file location,</p>
<p>Inbound and Outbound Communications IDs,</p>
<p>BankFabric inbound file location,</p>
<p>Additional fields (HSBC Connect ID / SIRET ID, Creditor Id) populated.</p></td>
<td>Section 7.2</td>
</tr>
<tr class="even">
<td>10</td>
<td><p>Methods of payment DDHSBCHK / DDHSBCSG / DDHSBCUK / DDHSBCUS / DDWBCAU / DDWBCNZ:</p>
<p>Direct debit method of payment = Yes;</p>
<p>File formats - Direct Debit Format references the correct BFL format ID.</p></td>
<td>Section 8.1–8.5</td>
</tr>
<tr class="odd">
<td>11</td>
<td><p>Method of payment DDREV:</p>
<p>Direct debit method of payment = No;</p>
<p>File formats blank (posting-only).</p></td>
<td>Section 8.6</td>
</tr>
<tr class="even">
<td>12</td>
<td><p>For a sample DD customer:</p>
<p>Customer master Payment FastTab MOP / Payment specification / Customer bank account populated;</p>
<p>Customer eBanking record exists with Direct debit active = Yes and at least one Payment Specification record (e.g. DDWBCAU / DE / customer bank account).</p></td>
<td>Section 9</td>
</tr>
<tr class="odd">
<td>13</td>
<td><p>Journal name DD-CPJL exists with Journal type = Customer payment,</p>
<p>Approval workflow = Yes,</p>
<p>Workflow = 000214 and Voucher series = 101A-DD (or per-LE equivalent).</p></td>
<td>Section 11</td>
</tr>
<tr class="even">
<td>14</td>
<td><p>Accounts receivable workflows:</p>
<p>workflow 000214 (CustPaymentTemplate) is Active in legal entity 101A and is marked Default.</p></td>
<td>Section 12</td>
</tr>
<tr class="odd">
<td>15</td>
<td><p>Bank Fabric - Setup Bank Integration:</p>
<p>Bank integration option = BankFabric;</p>
<p>Status = PINExchangeComplete;</p>
<p>Module configuration - Electronic Funds Transfer = BankFabric; Test connection succeeds.</p></td>
<td>Section 13.2</td>
</tr>
<tr class="even">
<td>16</td>
<td><p>Bank Fabric portal - Communications:</p>
<p>HSBC_AU_DDOUT,</p>
<p>HSBC_AU_DDIN,</p>
<p>HSBC_AU_DDRELO (and the equivalent Westpac AU and NZ rows)</p>
<p>all present and active in WTG-PRD; SFTP transmission profiles reachable;</p>
<p>PGP keys valid.</p></td>
<td>Section 13.3</td>
</tr>
<tr class="odd">
<td>17</td>
<td><p>Bank Fabric portal - file location folders:</p>
<p>outbound and inbound folders for every active Direct-Debit-enabled bank account exist on both Direct Debit Outbound and Direct Debit Inbound branches.</p></td>
<td>Section 13.4</td>
</tr>
</tbody>
</table>

# Appendix B - Glossary

| **Term**                               | **Meaning in this document**                                                                                                                                                                                   |
|----------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BAU                                    | Business as usual - the team operating Direct Debit and Bank Fabric day-to-day after Go Live.                                                                                                                  |
| BPO                                    | Business Process Outsource - third-party operator of the AR collection function.                                                                                                                               |
| TAS                                    | SKsoft Treasury Automation Suite - the umbrella ISV product within which Direct Debit is one module.                                                                                                           |
| Direct Debit (DD)                      | TAS module that generates and transmits outbound Direct Debit collection files and processes inbound pain.002 (or country-specific equivalent) status / return files.                                          |
| Bank Fabric (BankFabric)               | SKsoft's hosted file integration and storage option. Acts as the transport layer between D365 and each receiving bank's SFTP service.                                                                          |
| BankFabric Library (BFL)               | SKsoft-hosted format library that holds the bank-specific file format definitions used by Direct Debit. Formats are versioned in the library and consumed by TAS.                                              |
| FileHub                                | Alternative to Bank Fabric (also known as Bank Communication Hub). Not used at Wisetech.                                                                                                                       |
| MOP                                    | Method of Payment - D365 record on the customer payment journal line.                                                                                                                                          |
| DDHSBCHK / SG / UK / US                | Wisetech Direct Debit MOPs - one per HSBC branch.                                                                                                                                                              |
| DDWBCAU / DDWBCNZ                      | Wisetech Direct Debit MOPs - Westpac AU (BECS DDR) and Westpac NZ (DDCO).                                                                                                                                      |
| DDREV                                  | Wisetech MOP used to record manual Direct Debit reversals. AP EFT+/Direct debit method of payment is OFF - no TAS file is produced.                                                                            |
| DD-CPJL                                | Wisetech Customer payment journal name used for Direct Debit collection journals (Journal type = Customer payment).                                                                                            |
| CPJL                                   | Standard D365 Customer payment journal name used as the reversal journal for one-click posted-payment reversal (set on page5.2.5).                                                                             |
| pain.008                               | ISO 20022 Customer Direct Debit Initiation message - the principal outbound message family used by the HSBC and Westpac DD formats.                                                                            |
| pain.002                               | ISO 20022 Customer Payment Status Report message - the principal inbound (return / status) message family. For ACH/BECS/BACS variants, the local equivalent applies (e.g. BECS DDR rejection codes).           |
| BECS DDR                               | Bulk Electronic Clearing System Direct Debit Request - the AU domestic Direct Debit scheme used by the Westpac AU Direct Entry payment specification (DE).                                                     |
| DDCO                                   | NZ Direct Debit collection format used by Westpac NZ.                                                                                                                                                          |
| Customer eBanking Details              | TAS record holding per-customer Direct Debit settings, e-mail notification settings and Payment Specifications. Counterpart of Vendor eBanking Details on the AP EFT+ side.                                    |
| Payment Specification                  | Per-format business variant - combination of MOP + Payment specification + Customer bank account uniquely identifies a customer eBanking Payment Specification record.                                         |
| Mandate scheme                         | Optional SKSoft scheme for in-system Direct Debit mandate tracking. Not in operational use at Wisetech at Go Live.                                                                                             |
| CustPaymentTemplate                    | Standard D365 workflow template type for Customer payment journals. The workflow visible in page12 (Customer payment workflow, ID 000214) is of this type.                                                     |
| APPROVERS (or per-team approver group) | Standard D365 user group used by the Customer payment workflow to determine who can approve a Direct Debit journal - group membership detail to be added once the workflow screenshots are inserted in page12. |
| WTG-PRD                                | Wisetech Production environment in the Bank Fabric portal.                                                                                                                                                     |
| HSBCPRD                                | Bank Fabric transmission profile pointing to HSBC's Production SFTP endpoint.                                                                                                                                  |
| PGP                                    | Pretty Good Privacy - public-key encryption and signing used between Bank Fabric and each receiving bank.                                                                                                      |
| SFTP                                   | Secure File Transfer Protocol - the file transmission protocol between Bank Fabric and each receiving bank.                                                                                                    |
| ISO 20022                              | International standard for financial messages - Wisetech's HSBC Direct Debit collections use pain.008 (outbound) and pain.002 (inbound).                                                                       |
