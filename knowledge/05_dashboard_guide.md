
# ReconDesk - Dashboard User Guide

## 1. Dashboard Overview

The ReconDesk dashboard provides a centralized overview of banking transaction reconciliation activities.

It helps users monitor transaction volumes, import activity, reconciliation runs, and exception statistics.

The dashboard is the main landing page after successful login.

## 2. Dashboard Statistics

The dashboard displays summary information about the application.

### Total Transactions

Represents the ledger transaction volume displayed by the dashboard.

### Total Imports

Shows the number of imported bank statement batches.

### Reconciliation Runs

Shows the number of reconciliation runs recorded in the application.

### Matched Transactions

Shows the number of records classified as MATCHED.

### Mismatched Transactions

Shows the number of records classified as MISMATCHED.

### Missing Transactions

Provides visibility into records classified as missing during reconciliation.

Users should inspect the relevant reconciliation run to distinguish missing-in-database records from missing-in-file records.

## 3. Match Rate

The match rate represents the proportion of matched records relative to the total file records processed.

The general calculation is:

Match Rate = (Matched Records / Total File Records) * 100

If no file records have been processed, the match rate should not be interpreted as a meaningful percentage.

## 4. Reconciliation Charts

The dashboard includes visual representations of reconciliation activity.

Charts help users understand:
- Matched transaction volumes.
- Mismatched transaction volumes.
- Missing transaction volumes.
- Reconciliation trends and distributions where available.

Users can use these charts to identify areas requiring further investigation.

## 5. Recent Import Activity

The dashboard provides visibility into recent import activity.

Users can review recent import batches and navigate to Daily Imports for detailed information.

## 6. Ledger Status

The dashboard provides visibility into ledger transaction status.

Known transaction statuses include:
- PENDING
- COMPLETED
- FAILED
- REVERSED

These statuses describe transaction processing state and are distinct from reconciliation categories.

## 7. Navigation

The main application navigation includes:

### Dashboard

Opens the reconciliation overview.

### Transactions

Opens the internal ledger transaction list.

### Daily Imports

Opens the bank statement import history and import functionality.

### Reconciliations

Opens the reconciliation run history and reconciliation results.

## 8. Understanding Dashboard Results

Dashboard statistics provide a high-level summary.

For detailed investigation:

1. Identify the relevant reconciliation run.
2. Open Reconciliations.
3. Select the run.
4. Review the summary.
5. Open the relevant exception category.
6. Inspect individual records.

The detailed reconciliation run is the appropriate place to investigate individual exceptions.

## 9. AI Assistant Guidance

The AI assistant should:

- Explain each dashboard statistic.
- Explain the difference between transaction statuses and reconciliation categories.
- Explain match rate calculations.
- Guide users to the appropriate dashboard section.
- Use live database information when answering questions about current counts.
- Avoid presenting old example statistics as current application data.

## 10. Important Note

Dashboard statistics may change as users import new files and execute reconciliation runs.

For accurate current results, the AI assistant should retrieve live application data rather than rely on static documentation.
