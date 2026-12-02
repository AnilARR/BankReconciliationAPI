
# ReconDesk - Transaction Management Guide

## 1. Overview

The Transactions section allows authorized users to view and manage internal banking ledger transactions.

These transactions are stored in the `transactions` database table and are used as the internal ledger side of the reconciliation process.

## 2. Transaction Information

A transaction can contain the following fields:

- Transaction ID
- Transaction reference
- Account number
- Customer name
- Amount
- Currency
- Transaction date
- Transaction status
- Description
- Created timestamp
- Updated timestamp

## 3. Transaction Search

Users can search for transactions using the available search filters.

The interface supports searching and filtering by fields such as:

- Transaction reference
- Customer
- Account number
- Status
- Date
- Amount

The available search behavior depends on the current frontend and backend implementation.

## 4. Transaction Statuses

ReconDesk supports these transaction statuses:

### PENDING

The transaction is awaiting completion or further processing.

### COMPLETED

The transaction has been marked as completed.

### FAILED

The transaction has failed processing.

### REVERSED

The transaction has been reversed.

Transaction statuses are separate from reconciliation categories.

For example, a transaction can have status PENDING and still be classified as MISMATCHED during reconciliation.

## 5. Creating and Updating Transactions

Authorized users may create or update ledger transactions through supported application functionality.

Access is controlled by the existing backend role-based authorization system.

The AI assistant must not create or update transactions directly.

## 6. Transaction Lookup

Users can locate a transaction using its unique reference.

The application also provides transaction lookup through the backend API.

A transaction reference can be used to investigate reconciliation exceptions.

## 7. Transaction Investigation

To investigate a transaction:

1. Open Transactions.
2. Search using the transaction reference.
3. Open or inspect the relevant record.
4. Review amount, currency, date and status.
5. Compare the ledger record with the related reconciliation item.

## 8. AI Assistant Capabilities

The AI assistant can help users:

- Understand transaction fields.
- Explain transaction statuses.
- Retrieve permitted transaction details.
- Explain the difference between transaction status and reconciliation status.
- Guide users through transaction search.
- Explain recorded reconciliation differences.

The AI assistant must use controlled read-only database tools when retrieving live transaction details.

## 9. Data Protection

Transaction records may contain sensitive customer and account information.

The AI assistant should retrieve only the fields required to answer a question.

Customer names and account numbers must not be unnecessarily transmitted to external AI services.
