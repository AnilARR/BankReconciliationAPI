
# ReconDesk - User Guide

## 1. Introduction

This guide explains how users can navigate and operate the ReconDesk Banking Transaction Reconciliation application.

ReconDesk provides functionality for viewing transactions, importing bank statements, running reconciliation processes, reviewing exceptions, and downloading reports.

## 2. Signing In

1. Open the ReconDesk application in your browser.
2. Enter your registered username.
3. Enter your password.
4. Click Sign In.
5. After successful authentication, the application opens the dashboard.

Authentication is managed through the application's existing JWT authentication system.

If login fails, verify your credentials and contact an administrator if your account needs assistance.

## 3. Understanding the Dashboard

The dashboard provides an overview of banking reconciliation activity.

Users can review:
- Ledger transaction statistics.
- Daily import activity.
- Reconciliation run statistics.
- Matched transaction counts.
- Mismatched transaction counts.
- Missing transaction counts.
- Reconciliation charts and recent activity.

Use the dashboard to understand the current reconciliation status.

## 4. Viewing Transactions

1. Open Transactions from the left navigation menu.
2. Review the available ledger transactions.
3. Use the search and filter options to locate a transaction.
4. Search using transaction reference, customer, account, status, date, or amount where available.
5. Inspect the transaction details.

Transaction information includes fields such as:
- Transaction reference.
- Account number.
- Customer name.
- Amount.
- Currency.
- Transaction date.
- Status.
- Description.

Available create and update operations depend on the user's permissions.

## 5. Importing Bank Statements

1. Open Daily Imports.
2. Locate the file upload functionality.
3. Select a supported CSV or XLSX bank statement file.
4. Submit the file for processing.
5. Wait for the import process to complete.
6. Review the import batch and validation results.

The application validates imported rows and tracks:
- Total rows.
- Valid rows.
- Invalid rows.
- Duplicate rows.

Users can review previous import batches in the import history.

## 6. Running Reconciliation

1. Open the Reconciliations section.
2. Start a reconciliation using the available import batch.
3. Configure the reconciliation tolerances if the interface permits.
4. Submit the reconciliation request.
5. Wait for processing to finish.
6. Open the generated reconciliation run.

The reconciliation engine compares imported bank statement records against internal ledger transactions.

## 7. Understanding Reconciliation Results

ReconDesk classifies records into five categories.

### MATCHED

The bank statement record satisfies the configured matching rules against an internal ledger transaction.

### MISMATCHED

Both records exist, but one or more compared fields differ beyond the configured tolerances.

### MISSING_IN_DATABASE

A bank statement record does not have a corresponding internal ledger transaction.

### MISSING_IN_FILE

An internal ledger transaction does not have a corresponding bank statement record.

### DUPLICATE_IN_FILE

The same transaction reference appears more than once in the imported file.

## 8. Reviewing Reconciliation Details

1. Open Reconciliations.
2. Locate the reconciliation run.
3. Select its run number.
4. Review the reconciliation summary.
5. Open the appropriate exception category.
6. Inspect individual transaction differences.

For mismatched transactions, the available details can include:
- Transaction reference.
- Bank statement amount.
- Ledger amount.
- Bank statement date.
- Ledger date.
- Bank statement status.
- Ledger status.
- Mismatched fields.
- Exception details.

## 9. Downloading Reports

1. Open the relevant reconciliation run.
2. Review its results.
3. Locate the report download options.
4. Select the available CSV or Excel export.
5. Save the generated report.

Reports help users investigate reconciliation exceptions outside the dashboard.

## 10. Using the AI Assistant

The ReconDesk AI Assistant is designed to help users understand and operate the application.

Users can ask questions such as:

- What is ReconDesk?
- How do I upload a bank statement?
- How does reconciliation work?
- What does MISMATCHED mean?
- How can I view transaction details?
- How do I download an exception report?
- Why is my transaction mismatched?
- Summarize reconciliation Run 1.

The AI assistant uses application documentation and controlled database queries to answer supported questions.

## 11. User Roles

### Viewer

Can access permitted read-only functionality.

### Analyst

Can perform permitted transaction, import, and reconciliation operations.

### Admin

Has administrative permissions, including user management.

Actual access is enforced by the backend authorization system.

## 12. Important Operational Guidelines

- Use supported CSV and XLSX formats.
- Review import validation results before reconciliation.
- Check reconciliation tolerances before running reconciliation.
- Investigate mismatched and missing records.
- Download reports for further investigation when needed.
- Do not modify banking records without appropriate authorization.
- Use synthetic data in development and testing.

## 13. Getting Help

Users can ask the ReconDesk AI Assistant for guidance about application features, workflows, reconciliation categories, and supported troubleshooting instructions.

The assistant should clearly state when a question requires information that is unavailable.
