
# ReconDesk - Reconciliation User Guide

## 1. Overview

The Reconciliations section allows users to execute and review reconciliation runs.

The reconciliation engine compares imported bank statement records against internal ledger transactions.

Each reconciliation execution creates a reconciliation run containing summary statistics and individual reconciliation results.

## 2. Starting a Reconciliation

The typical workflow is:

1. Sign in to ReconDesk.
2. Open Daily Imports.
3. Verify that the required bank statement file has been imported.
4. Open Reconciliations.
5. Start a reconciliation using the appropriate import batch.
6. Configure amount and date tolerances if supported by the interface.
7. Submit the reconciliation request.
8. Wait for processing to complete.
9. Open the generated reconciliation run.

## 3. Reconciliation Run

Each reconciliation execution creates a record in the reconciliation_runs table.

A reconciliation run contains:

- Run ID.
- Import batch ID.
- User who executed the run.
- Creation timestamp.
- Amount tolerance.
- Date tolerance.
- Period start.
- Period end.
- Total file records.
- Matched count.
- Mismatched count.
- Missing in database count.
- Missing in file count.
- Duplicate count.

## 4. Reconciliation Results

The application classifies records into five categories.

### MATCHED

Records that satisfy the applicable reconciliation comparison rules.

### MISMATCHED

Records that exist in both sources but contain one or more comparison differences.

### MISSING_IN_DATABASE

Records available in the bank statement but absent from the internal ledger.

### MISSING_IN_FILE

Records available in the internal ledger but absent from the imported bank statement.

### DUPLICATE_IN_FILE

Duplicate transaction references identified in the imported statement file.

## 5. Reconciliation Run Details

Users can open a reconciliation run to review detailed information.

The run details page provides:

- Reconciliation summary.
- Exception counts.
- Exception category tabs.
- Transaction-level details.
- Report download options.

## 6. Investigating Mismatched Records

1. Open the reconciliation run.
2. Select the Mismatched category.
3. Locate the transaction reference.
4. Review bank statement values.
5. Review ledger values.
6. Inspect the recorded mismatched fields.
7. Verify the original source records.

## 7. Investigating Missing Records

### Missing in Database

Review statement records that have no corresponding ledger transaction.

### Missing in File

Review ledger transactions that have no corresponding statement record.

Users should verify the reporting period and original source records before taking corrective action.

## 8. Reconciliation Reports

The reconciliation run details page provides report download options.

Supported report formats include:

- CSV
- Excel

Reports can be used for exception investigation and operational review.

## 9. Reconciliation Tolerances

The application supports amount and date tolerances.

Default settings:

- Amount tolerance: 0.00
- Date tolerance: 0 days

The tolerances used for each reconciliation run are stored with that run.

The AI assistant should explain historical results using the tolerance values recorded for the relevant run.

## 10. AI Assistant Capabilities

The AI assistant should help users:

- Understand how reconciliation works.
- Explain the five reconciliation categories.
- Summarize reconciliation runs.
- Explain transaction mismatches.
- Investigate missing transactions.
- Understand reconciliation tolerances.
- Navigate to exception details.
- Understand report download options.

## 11. Important Business Rules

The existing reconciliation engine is the source of truth.

The AI assistant must not:

- Change reconciliation classifications.
- Modify reconciliation results.
- Invent transaction matches.
- Automatically update ledger transactions.
- Delete statement records.
- Claim that a reconciliation run succeeded without retrieving its actual result.
