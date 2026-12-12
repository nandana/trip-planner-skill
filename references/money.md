# Group expenses

Keep the planning budget separate from the settlement ledger. Include only actual payments in settlement. Keep estimated costs and unpaid balances in the planning budget. Identify each charge once. For each payment record ID, date, currency, payer alias, total, participants and shares. A private expense can have just one beneficiary. For couples use a single agreed account or explicit individual shares. Do not expose payment details.

Use integer minor units with the correct currency precision. Divide an equal split by participant count and allocate remaining minor units in an agreed deterministic order. Check custom shares sum exactly. Maintain one ledger per currency. Record exchange only with permission, rate, date and source. A reimbursement from A to B increases A’s balance and decreases B’s balance. It never increases trip spending.

Compute balance as payments minus allocated shares plus transfers sent minus transfers received. Positive receives, negative owes. Require zero sum per currency. Match debtors to creditors until cleared. Display proposed transfers for review only. Do not send money. For refunds reconcile against the original payment and preserve the audit trail. The optional script expects reconciled nonnegative charges and existing transfers.
