# Exceptions and verification
- Duplicate lines may result from differing D365 and CargoWise transaction types; merge only after confirming total and settlement markings.
- Validate direct debit is distinct from Simulate posting. Use Exception list to diagnose mismatches.
- Same-day approval is important; use Workflow history rather than relying on chat acknowledgements.
- Compare generated bank file row count and sum to approved journal before transmission; partial file generation was reported.
- Critical defect at recording date: Create and Send Effective date may default to current date instead of journal payment date. Explicitly verify to avoid early debit.
- Bank transmission occurs in hourly batches.
- Treasury Automation Suite receipts normally use Cancel payment; manually posted journal receipts use Reverse transaction. Reconciled items may block reversal.
- A wrong-account receipt case remained unresolved after cancellation/reversal errors. A two-line transfer was demonstrated (debit wrong customer, credit correct customer, offset ledger not bank); exact clearing account must be verified.
- Verify current journal name, bank accounts, methods, customer group, payment specifications, approval matrix, holiday rules, defect status and reversal procedure before publishing.
