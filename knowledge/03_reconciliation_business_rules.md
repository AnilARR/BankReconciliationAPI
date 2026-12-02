
# ReconDesk - Reconciliation Business Rules

## 1. Purpose

This document explains the business rules used by the ReconDesk reconciliation engine.

The reconciliation engine is the authoritative component responsible for comparing bank statement records against internal ledger transactions.

The AI assistant must explain these existing rules and must not independently change reconciliation results.

## 2. Source Records

The reconciliation process compares two data sources:

### Bank Statement Records

These records are imported from CSV or Excel files.

They are stored in the `statement_records` database table.

Important fields include:
- reference
- account_number
- customer_name
- amount
- currency
- transaction_date
- status
- description
- is_duplicate

### Internal Ledger Transactions

These records represent transactions stored in the banking application's ledger.

They are stored in the `transactions` database table.

Important fields include:
- reference
- account_number
- customer_name
- amount
- currency
- transaction_date
- status
- description

## 3. Transaction Reference Matching

The transaction reference is used to associate bank statement records with internal ledger transactions.

The reconciliation engine identifies records using transaction references.

Duplicate references in the imported file are handled separately as duplicate records.

## 4. Amount Comparison

The engine compares the bank statement amount with the internal ledger amount.

The amount difference is evaluated against the configured amount tolerance.

The default application amount tolerance is:

0.00

A nonzero amount difference greater than the configured tolerance results in an amount mismatch.

## 5. Date Comparison

The engine compares the bank statement transaction date with the ledger transaction date.

The allowed date difference is controlled by the configured date tolerance in days.

The default application date tolerance is:

0 days

A date difference greater than the configured tolerance results in a date mismatch.

## 6. Status Comparison

The engine compares transaction statuses between the bank statement and the internal ledger.

A status difference is identified as a mismatch.

Known transaction statuses include:
- PENDING
- COMPLETED
- FAILED
- REVERSED

## 7. Currency Comparison

The engine compares the currency values of the two records.

A currency difference results in a mismatch.

## 8. Account Number Comparison

The engine compares account numbers when both records contain account numbers.

If both account numbers are present and different, the comparison identifies an account mismatch.

If either account number is missing, this comparison is skipped according to the existing engine implementation.

## 9. Reconciliation Categories

### MATCHED

A bank statement record and its corresponding ledger transaction satisfy all applicable comparison rules.

### MISMATCHED

Both records exist, but one or more applicable comparison rules identify differences.

Examples:
- Amount mismatch.
- Date mismatch.
- Status mismatch.
- Currency mismatch.
- Account number mismatch.

### MISSING_IN_DATABASE

A valid bank statement record has no corresponding ledger transaction.

### MISSING_IN_FILE

A ledger transaction has no corresponding bank statement record.

### DUPLICATE_IN_FILE

A transaction reference appears more than once in the imported bank statement file.

## 10. Reconciliation Tolerances

The application supports configurable reconciliation tolerances.

Default values:
- Amount tolerance: 0.00
- Date tolerance: 0 days

Tolerances are stored with the reconciliation run.

The AI assistant must use the tolerance values associated with the relevant run when explaining its results.

## 11. Reconciliation Result Storage

Reconciliation run summaries are stored in the `reconciliation_runs` table.

Individual reconciliation results are stored in the `reconciliation_items` table.

The reconciliation run contains:
- file_records
- matched
- mismatched
- missing_in_database
- missing_in_file
- duplicates_in_file

Individual items can contain:
- category
- reference
- file_amount
- db_amount
- file_date
- db_date
- file_status
- db_status
- mismatched_fields
- details

These stored results are the source of truth for historical reconciliation explanations.

## 12. AI Assistant Rules

The AI assistant must:

1. Use stored reconciliation results when answering questions about completed runs.
2. Explain actual mismatched fields using available reconciliation item details.
3. Use the tolerance values from the selected run.
4. Distinguish missing records from mismatched records.
5. Distinguish duplicate file records from ordinary mismatches.
6. Never invent a matching result.
7. Never change reconciliation classifications.
8. Never modify financial records.
9. Clearly state when information is unavailable.

## 13. Example

Suppose a bank statement contains a transaction with an amount of 1617.16 USD and the internal ledger contains the same reference with an amount of 1250.75 USD.

The amount difference is:

366.41 USD

If the configured amount tolerance is 0.00, the amount comparison identifies a mismatch.

If other applicable fields also differ, the reconciliation item may contain multiple mismatch details.

The AI assistant should explain only the differences actually recorded by the reconciliation engine.
