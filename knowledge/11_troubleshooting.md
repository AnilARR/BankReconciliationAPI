
# ReconDesk - Troubleshooting Guide

## 1. Purpose

This document helps users understand common application issues and recommended investigation steps.

The AI assistant should use this guide to provide practical troubleshooting instructions.

## 2. Login Problems

### Symptoms
- Login fails.
- Invalid credentials message.
- User cannot access protected pages.

### Investigation
1. Verify the username and password.
2. Check whether the account is active.
3. Verify backend availability.
4. Check the API response.
5. Contact an administrator if the issue continues.

Never share passwords or access tokens with the AI assistant.

## 3. File Upload Problems

### Symptoms
- Upload fails.
- File is rejected.
- Import validation errors appear.

### Investigation
1. Verify that the file is CSV or XLSX.
2. Check the configured upload size limit.
3. Verify the required columns.
4. Inspect date and amount formats.
5. Review import validation results.
6. Correct the source file and retry.

## 4. Duplicate Transaction Records

### Symptoms
- Duplicate records appear in an import.
- Duplicate transaction references are detected.

### Investigation
1. Open Daily Imports.
2. Select the relevant import batch.
3. Inspect duplicate records.
4. Compare transaction references.
5. Verify the original source file.

Do not delete records automatically.

## 5. Reconciliation Mismatches

### Symptoms
- Transactions appear under MISMATCHED.

### Investigation
1. Open Reconciliations.
2. Select the relevant run.
3. Open Mismatched.
4. Locate the transaction reference.
5. Inspect amount, date, status, currency and account differences where applicable.
6. Review the stored mismatch details.
7. Verify the original source records.

## 6. Missing in Database

### Symptoms
- Statement records appear under MISSING_IN_DATABASE.

### Investigation
1. Locate the transaction reference.
2. Search the Transactions page.
3. Verify whether the ledger record exists.
4. Check the original source records.
5. Escalate unresolved differences.

## 7. Missing in File

### Symptoms
- Ledger records appear under MISSING_IN_FILE.

### Investigation
1. Locate the transaction reference.
2. Verify the imported statement file.
3. Check the statement reporting period.
4. Compare the original bank statement and ledger record.
5. Escalate unresolved differences.

## 8. Report Download Problems

### Symptoms
- CSV or Excel report does not download.
- Report generation fails.

### Investigation
1. Open the relevant reconciliation run.
2. Retry the available report download.
3. Check the browser download behavior.
4. Verify that the backend is available.
5. Contact support if the problem continues.

## 9. AI Assistant Problems

### Symptoms
- AI cannot answer a question.
- AI reports unavailable information.
- AI response does not match current records.

### Investigation
1. Verify the question identifies the correct transaction or reconciliation run.
2. Check whether the relevant record exists.
3. Verify that the AI tool can retrieve the record.
4. Check the application documentation.
5. Report incorrect answers for investigation.

The AI must clearly state when required data is unavailable.

## 10. General Troubleshooting Rules

The AI assistant should:

- Ask for a transaction reference or run ID when necessary.
- Use actual application data where available.
- Distinguish confirmed facts from possible causes.
- Avoid inventing errors.
- Never request passwords, API keys or JWT tokens.
- Never modify financial records.
- Recommend administrator support when appropriate.
