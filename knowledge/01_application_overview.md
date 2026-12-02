
# ReconDesk - Application Overview

## 1. What is ReconDesk?

ReconDesk is a Banking Transaction Reconciliation application built using Python FastAPI, React, TypeScript, and SQLAlchemy.

The application helps financial teams compare bank statement transactions against their internal banking ledger.

It identifies matching transactions, mismatches, missing transactions, and duplicate records.

The application provides a centralized dashboard for importing transaction files, managing ledger transactions, running reconciliation processes, and generating exception reports.

## 2. Why Was This Application Created?

Financial institutions process large volumes of transactions every day.

Bank statement records and internal ledger records must be compared to ensure that transaction information is consistent.

Manual reconciliation can be time-consuming and can make it difficult to identify discrepancies.

ReconDesk was created to:

- Automate transaction reconciliation.
- Reduce manual comparison efforts.
- Identify transaction discrepancies.
- Detect duplicate records.
- Track missing transactions.
- Provide reconciliation summaries.
- Generate downloadable exception reports.
- Improve visibility into reconciliation operations.

## 3. Main Application Features

### Dashboard

The dashboard provides an overview of the reconciliation system.

Users can monitor:
- Total ledger transactions.
- Import activity.
- Reconciliation runs.
- Matched transactions.
- Mismatched transactions.
- Missing transactions.
- Reconciliation status.

### Transaction Management

Users can:
- View ledger transactions.
- Search using transaction references.
- Filter transaction records.
- Inspect transaction details.
- Create or update transactions according to their permissions.

### Daily Imports

Users can upload bank statement files.

Supported file formats:
- CSV
- XLSX

The import process performs row validation and identifies duplicate transaction references.

### Reconciliation

The reconciliation engine compares bank statement records with internal ledger transactions.

It identifies five categories:

1. MATCHED
2. MISMATCHED
3. MISSING_IN_DATABASE
4. MISSING_IN_FILE
5. DUPLICATE_IN_FILE

### Reports

Users can inspect reconciliation results and download exception reports in supported formats, including CSV and Excel.

## 4. Technology Stack

### Backend
- Python
- FastAPI
- Pydantic
- SQLAlchemy
- Alembic
- Pandas

### Frontend
- React
- TypeScript
- Vite
- React Router
- Recharts

### Database
- SQL Server
- SQLite for local development and testing

### Authentication
- JWT authentication
- Password hashing
- Role-based access control

### Deployment
- Docker
- Docker Compose
- Nginx

## 5. Application Workflow

The typical reconciliation workflow is:

1. User signs in.
2. User opens Daily Imports.
3. User uploads a bank statement CSV or Excel file.
4. The application validates imported records.
5. Valid statement records are stored in the database.
6. User starts a reconciliation run.
7. The reconciliation engine compares statement records against ledger transactions.
8. The application classifies reconciliation results.
9. User reviews exceptions.
10. User downloads reconciliation reports.

## 6. Reconciliation Categories

### MATCHED

The bank statement record and internal ledger transaction satisfy the configured reconciliation comparison rules.

### MISMATCHED

Both records exist, but one or more compared fields differ beyond the configured tolerances.

### MISSING_IN_DATABASE

A valid bank statement record has no corresponding transaction in the internal ledger.

### MISSING_IN_FILE

An internal ledger transaction has no corresponding record in the imported bank statement.

### DUPLICATE_IN_FILE

A transaction reference appears more than once in the imported statement file.

## 7. AI Assistant

ReconDesk is being extended with an AI-powered banking reconciliation assistant.

The AI assistant is intended to help users:

- Understand application functionality.
- Learn how to use dashboard features.
- Understand reconciliation rules.
- Investigate transaction mismatches.
- Retrieve reconciliation summaries.
- Understand exception categories.
- Find guidance for common application issues.

The AI assistant uses application documentation and controlled read-only database tools to answer questions.

The AI assistant must not invent transaction information or modify reconciliation records.

## 8. Important Data Protection Rules

- Development and demonstration use synthetic banking data.
- Real customer information and banking credentials must not be used in development.
- Authentication must use the existing application security system.
- AI database tools must use controlled read-only queries.
- Sensitive customer and account information must not be unnecessarily shared with external AI services.

## 9. Intended Users

The application supports banking reconciliation workflows for users with different access permissions.

The documented roles are:

- Viewer: Read-only access.
- Analyst: Transaction and reconciliation operations.
- Admin: Administrative operations and user management.

## 10. Important Note

ReconDesk is a reconciliation application. Its reconciliation engine is the source of truth for transaction matching results.

The AI assistant explains existing application rules and retrieved reconciliation information. It must not independently change reconciliation classifications or financial records.
