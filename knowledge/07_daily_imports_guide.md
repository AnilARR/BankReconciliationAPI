
# ReconDesk - Daily Imports Guide

## 1. Overview

The Daily Imports section allows users to upload bank statement files into ReconDesk.

The imported records are validated and stored as statement records for subsequent reconciliation.

## 2. Supported File Formats

The application supports:

- CSV files
- XLSX Excel files

The maximum upload size is configurable. The default application setting is 10 MB.

## 3. Import Workflow

1. Sign in to ReconDesk.
2. Open Daily Imports.
3. Select the bank statement file.
4. Upload the CSV or XLSX file.
5. Wait for the application to process the file.
6. Review the import result.
7. Open the import batch to inspect its records and validation results.

## 4. Import Validation

The application validates imported records before storing valid statement records.

Import statistics include:

- Total rows.
- Valid rows.
- Invalid rows.
- Duplicate rows.

The application uses pandas for file processing.

## 5. Duplicate Detection

The application detects duplicate transaction references within an imported file.

Duplicate records are tracked separately from ordinary valid records.

Users should inspect duplicate rows and verify the original source file.

## 6. Import Batch History

Each successful import is associated with an import batch.

Import batch information includes:

- Batch ID.
- Filename.
- File type.
- Uploaded by.
- Created timestamp.
- Total rows.
- Valid rows.
- Invalid rows.
- Duplicate rows.

Users can review previous imports from the Daily Imports section.

## 7. Inspecting Imported Records

Users can open an import batch and review its statement records.

Statement record information can include:

- Transaction reference.
- Account number.
- Customer name.
- Amount.
- Currency.
- Transaction date.
- Status.
- Description.
- Duplicate indicator.
- Source row number.

## 8. Import Troubleshooting

If an import does not complete successfully, users should:

1. Verify that the file is CSV or XLSX.
2. Check that the file is within the configured upload size limit.
3. Verify that the required columns are present.
4. Check date and amount formats.
5. Review validation errors if available.
6. Correct the source file and retry through the normal application workflow.

The AI assistant must not invent specific import errors when the application has not provided them.

## 9. Import and Reconciliation Relationship

Imported bank statement records are stored in the statement_records table.

These records are used by the reconciliation engine to compare bank statement transactions against internal ledger transactions.

A user generally imports a bank statement before starting reconciliation for that batch.

## 10. AI Assistant Capabilities

The AI assistant should help users:

- Understand the Daily Imports page.
- Learn how to upload CSV and Excel files.
- Understand import batch statistics.
- Explain valid, invalid and duplicate rows.
- Guide users to inspect import history.
- Explain how imported records are used in reconciliation.
- Troubleshoot supported import issues.

## 11. Security and Data Protection

Imported banking data can contain sensitive information.

Development and testing should use synthetic banking data.

The AI assistant should avoid sending unnecessary customer names, account numbers or full imported records to external AI services.
