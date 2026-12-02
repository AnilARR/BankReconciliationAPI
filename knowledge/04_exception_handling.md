
# ReconDesk - Exception Handling Guide

## 1. Purpose

This document explains reconciliation exceptions and how users should investigate them.

The AI assistant uses this guide to help users understand reconciliation problems and identify appropriate investigation steps.

## 2. Mismatched Transactions

### Meaning

A transaction is classified as MISMATCHED when both the bank statement record and internal ledger transaction exist, but one or more applicable comparison fields differ.

### Possible causes

- Different transaction amounts.
- Different transaction dates.
- Different transaction statuses.
- Different currencies.
- Different account numbers when both values are present.

### Investigation steps

1. Open Reconciliations.
2. Select the relevant reconciliation run.
3. Open the Mismatched category.
4. Search for the transaction reference.
5. Review the bank statement values.
6. Review the ledger values.
7. Inspect the mismatched fields and exception details.
8. Verify the original source records before taking corrective action.

The AI assistant should explain the differences using actual reconciliation item details.

## 3. Missing in Database

### Meaning

A bank statement record has no corresponding transaction in the internal ledger.

### Possible causes

- The ledger transaction has not been imported or created.
- The transaction reference does not correspond to a ledger record.
- The transaction was omitted from the internal ledger.

### Investigation steps

1. Open the reconciliation run.
2. Select Missing in Database.
3. Locate the transaction reference.
4. Search the Transactions page.
5. Verify the source statement and internal ledger records.
6. Contact the responsible team if the transaction requires investigation.

The AI assistant must not assume that a missing transaction should automatically be inserted.

## 4. Missing in File

### Meaning

An internal ledger transaction has no corresponding transaction in the imported bank statement file.

### Possible causes

- The transaction is absent from the statement.
- The wrong statement file was imported.
- The statement covers a different reporting period.
- The transaction is not included in the supplied bank file.

### Investigation steps

1. Open the relevant reconciliation run.
2. Select Missing in File.
3. Locate the transaction reference.
4. Verify the imported file and its reporting period.
5. Compare the original bank statement with the ledger record.
6. Escalate unresolved discrepancies to the responsible team.

## 5. Duplicate Transactions

### Meaning

A transaction reference appears more than once in an imported bank statement file.

### Possible causes

- Duplicate rows in the source file.
- Repeated transaction references.
- Duplicate records supplied by the source system.

### Investigation steps

1. Open Daily Imports.
2. Locate the relevant import batch.
3. Review duplicate records.
4. Compare duplicate rows.
5. Verify the original source file.
6. Follow the organization's duplicate handling process.

The AI assistant must not delete duplicate records automatically.

## 6. Import Validation Errors

### Meaning

An imported file can contain rows that fail validation.

### Possible causes

- Missing required fields.
- Invalid date formats.
- Invalid numeric amounts.
- Unsupported or incorrectly formatted data.
- Invalid transaction references.

### Investigation steps

1. Open Daily Imports.
2. Locate the import batch.
3. Review its validation statistics.
4. Inspect the available import error details.
5. Correct the source file if necessary.
6. Import the corrected file according to the application's normal workflow.

The AI assistant must not claim that a specific row has an error unless that error is available in the application data.

## 7. Reconciliation Investigation Principles

Before recommending any correction:

1. Identify the reconciliation run.
2. Identify the affected transaction reference.
3. Retrieve the stored reconciliation item.
4. Review the actual mismatched fields.
5. Compare the available source values.
6. Check the configured tolerances.
7. Explain the possible cause.
8. Recommend verification before any manual correction.

## 8. AI Safety Rules

The AI assistant must:

- Explain exceptions using available evidence.
- Avoid inventing missing transaction information.
- Never automatically update ledger transactions.
- Never delete statement records.
- Never rerun reconciliation without an explicit authorized workflow.
- Clearly distinguish confirmed facts from possible causes.
- Recommend investigation when the available evidence is insufficient.
