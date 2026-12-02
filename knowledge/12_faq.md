# Frequently Asked Questions (FAQ)

## General Application Questions

### 1. What is ReconDesk?
ReconDesk is a banking transaction reconciliation application. It helps users import bank statement files, compare them with internal ledger transactions, identify discrepancies, and review reconciliation results.

### 2. Why was ReconDesk created?
The application was created to simplify and organize the reconciliation process, reduce manual comparison work, and help users identify missing or mismatched transactions.

### 3. Does the application use real banking data?
The development environment uses synthetic banking data. Do not assume that sample records represent real customers or bank transactions.

## Transaction Questions

### 4. What is a transaction reference?
A transaction reference is an identifier used to locate and compare a transaction between a bank statement and the internal ledger.

### 5. Why can't I find a transaction?
Check the transaction reference, search filters, and whether the transaction exists in the internal ledger. Also verify that you are logged in with an appropriate role.

### 6. What do transaction statuses mean?
- PENDING: The transaction is awaiting completion.
- COMPLETED: The transaction has completed.
- FAILED: The transaction failed.
- REVERSED: The transaction was reversed.

## Import Questions

### 7. Which file formats are supported?
The application supports CSV and Excel files (XLSX).

### 8. What happens when I upload a file?
The application processes the uploaded statement, validates its records, identifies invalid or duplicate rows, and stores the import batch and its records.

### 9. What is the maximum upload size?
The configured default maximum upload size is 10 MB. The actual limit depends on application configuration.

### 10. Why did some rows fail during import?
Possible reasons include missing required fields, invalid dates, invalid amounts, incorrect data formats, or duplicate records.

## Reconciliation Questions

### 11. What is reconciliation?
Reconciliation compares imported bank statement records against internal ledger transactions to identify matching records and discrepancies.

### 12. How are transactions matched?
The reconciliation process uses transaction references to locate corresponding records and evaluates configured comparison rules, including amount, date, status, currency, and account information.

### 13. What does MATCHED mean?
The transaction satisfies the reconciliation matching rules.

### 14. What does MISMATCHED mean?
A corresponding transaction was found, but one or more compared fields differ.

### 15. What does MISSING_IN_DATABASE mean?
A statement record does not have a corresponding transaction in the internal ledger.

### 16. What does MISSING_IN_FILE mean?
An internal ledger transaction does not have a corresponding record in the imported statement.

### 17. What does DUPLICATE_IN_FILE mean?
A duplicate transaction record was identified in the imported statement.

### 18. What is amount tolerance?
Amount tolerance is the allowed difference between statement and ledger amounts. The default configured value is 0.00.

### 19. What is date tolerance?
Date tolerance is the permitted difference between statement and ledger transaction dates. The default configured value is zero days.

### 20. Can I change reconciliation tolerances?
The reconciliation process supports amount and date tolerance settings. The available values depend on the application's configuration and API implementation.

## Reports and Dashboard Questions

### 21. What does the dashboard show?
The dashboard provides an overview of transaction activity, imports, reconciliation runs, and related statistics.

### 22. What is an exception?
An exception is a reconciliation result that requires investigation, such as a mismatch, missing record, or duplicate.

### 23. Why is my reconciliation match rate zero?
A zero match rate means no records were classified as matched in that reconciliation run. Review the run details and exception categories to understand why.

### 24. Can I export reconciliation results?
The application supports CSV and Excel report exports where those export options are available.

## Authentication and Security Questions

### 25. How do I log in?
Use your registered application username and password. The application authenticates users and issues a JWT access token.

### 26. What are the user roles?
The application defines Viewer, Analyst, and Admin roles. Each role has permissions appropriate to its responsibilities.

### 27. Is the AI assistant allowed to modify transactions?
No. The AI assistant's database tools are designed to be read-only. It must not create, update, delete, or reverse transactions.

## AI Assistant Questions

### 28. Can the AI assistant explain how to use the application?
Yes. It can use the application's knowledge documents to explain pages, workflows, reconciliation rules, and troubleshooting procedures.

### 29. Can the AI assistant check a transaction?
Yes. It can retrieve permitted transaction details using the transaction reference and explain the available information.

### 30. Can the AI assistant explain a reconciliation run?
Yes. It can retrieve a reconciliation summary using the run ID and explain the totals and exception categories.

### 31. Does the AI assistant have access to every customer detail?
The assistant should receive only the minimum information needed to answer a question. Sensitive customer and account information must not be exposed unnecessarily.

### 32. What happens when the AI does not know an answer?
It should clearly say that the information is unavailable rather than inventing an answer.

### 33. Can the AI assistant perform reconciliation?
The AI assistant can explain reconciliation results, but the existing reconciliation engine remains responsible for performing reconciliation.

## Troubleshooting

### 34. What should I do if the application is not responding?
Check that the backend and frontend services are running. Review application logs and verify database connectivity.

### 35. What should I do if an import fails?
Check the file format, file size, required columns, and data formats. Review the import error details before uploading again.

### 36. What should I do if reconciliation results look incorrect?
Review the imported records, ledger transactions, transaction references, configured tolerances, and individual reconciliation exceptions.

### 37. What should I do if the AI assistant is unavailable?
Check whether AI is enabled in the application configuration, whether the OpenAI API key is configured, and whether the backend logs report an API or configuration error.

---

## AI Response Guidelines

- Use these FAQs together with the detailed application knowledge documents.
- Prefer actual application records when answering questions about transactions and reconciliation runs.
- Never invent transaction references, amounts, statuses, run IDs, or application features.
- Clearly distinguish documented application behavior from information retrieved from live data.
- Do not expose passwords, API keys, JWT tokens, or sensitive customer information.
- If a question cannot be answered from available documentation or authorized database tools, explain the limitation clearly.