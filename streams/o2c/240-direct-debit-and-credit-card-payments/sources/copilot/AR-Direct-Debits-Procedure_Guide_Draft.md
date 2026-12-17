# AR Direct Debits | PG development source
Source: AR Direct Debits meeting, 12 November 2026. Draft from meeting transcript, verify against live D365 before publication.

## Business context
D365 replaces highly manual reporting and direct debit payment platform work. AU/NZ runs include core and Smart Freight customer groups. Credit cards were outside D365 at recording date. DDA/CCA authorises automatic payment. Collection officers maintain direct debit master data and exclusions for disputes. Normal runs centred on 14th and 1st; Smart Freight example 15th. Prepare around 12th and 26th; never debit early, move weekend dates to next business day. Ad hoc request cutoff 12:00, use shared ANZ inbox and DD approval chat.

## Detailed procedure draft
1. Confirm legal entity, cohort, contractual debit date and next business day.
2. Open D365 Customer payment journals.
3. Select New.
4. Choose direct debit journal name (verify exact code).
5. Enter description with entity, run type and settlement date.
6. Open Lines.
7. Select Payment proposal.
8. Select Create payment proposal.
9. Select Due date.
10. Enter To date.
11. Leave From date blank.
12. Expand Records to include.
13. Open Filter.
14. Set Method of payment for relevant cohort.
15. Set Currency for AU/NZ as appropriate.
16. Add customer Exclude from credit management filter.
17. Set customer exclusion to No.
18. Add customer transactions Exclude from credit management filter.
19. Set transaction exclusion to No.
20. Add Customer account field and leave blank for routine run.
21. Add Customer group filter.
22. Select core group 1001 or relevant Smart Freight group (verify).
23. Confirm filters.
24. Expand Advanced parameters.
25. Enable Check customer balances (label to verify) to consolidate transactions.
26. Select OK.
27. Select all proposal rows.
28. Select Multi-change.
29. Set Payment date.
30. Set Method of payment.
31. Set Payment specification.
32. Set Bank account (AU example 45, NZ example 46; verify).
33. Leave Payment field blank.
34. Select OK.
35. Select Create payments.
36. Review credit values for negatives.
37. Check zero balances.
38. Remove ineligible negative and zero lines after investigation.
39. Verify bank account on all lines.
40. Verify method of payment on all lines.
41. Sort customer account A-Z.
42. Check duplicate customer lines.
43. Select duplicate lines and calculate sum.
44. Update one line to combined amount.
45. Delete redundant line.
46. Open Settle transactions for affected customer.
47. Review marked transactions, especially D365 versus CargoWise type differences.
48. Unmark incorrect settlement items as appropriate.
49. Confirm total has not changed.
50. Select Validate direct debit, not Simulate posting.
51. Open Exception list if errors arise.
52. Correct exceptions and revalidate until zero errors.
53. Return to journal header and highlight correct journal.
54. Select Workflow.
55. Select Submit.
56. Add comment if resubmission or unusual issue.
57. Open DD approval Teams chat.
58. Request approval with entity, bank account, settlement date and journal reference.
59. Open Workflow > View history.
60. Check outstanding approvers and follow up same day.
61. Confirm workflow approved and journal posted.
62. Open Create and Send.
63. Refresh until approved journal appears.
64. Highlight intended record.
65. Select View payments.
66. Confirm entity and batch.
67. Select View payment details.
68. Show footer and Sum if needed.
69. Compare customer row count to journal.
70. Compare total amount in transaction currency to journal.
71. Check bank/offset account, currency, method and payment date.
72. Return to Create and Send list.
73. Set Effective date to actual permissible bank debit date.
74. Recheck Effective date immediately before transmission.
75. Select intended payment record.
76. Select Begin processing.
77. Check processing status and retain reference.
78. Repeat separately for remaining batches.
79. For ad hoc requests, enter customer and invoice manually rather than bulk proposal.
80. Validate, obtain workflow approval and check Effective date before send.
81. Monitor Import bank statements for reversals not visible in Process customer settlements.
82. Escalate missing reversals or reconciliation errors.