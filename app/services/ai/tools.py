
"""Read-only database tools for the banking AI assistant."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import ReconciliationRun, Transaction


def get_transaction_details(
    db: Session,
    reference: str,
) -> dict | None:
    """
    Retrieve transaction details using its reference.

    This function only reads data. It never modifies the database.
    Sensitive customer and account details are not returned to the AI.
    """
    reference = reference.strip()

    if not reference or len(reference) > 64:
        return None

    statement = select(Transaction).where(
        Transaction.reference == reference
    )

    transaction = db.scalar(statement)

    if transaction is None:
        return None

    return {
        "reference": transaction.reference,
        "amount": str(transaction.amount),
        "currency": transaction.currency,
        "transaction_date": transaction.transaction_date.isoformat(),
        "status": transaction.status,
    }

def get_reconciliation_summary(
    db: Session,
    run_id: int,
) -> dict | None:
    """Retrieve a read-only summary of a reconciliation run."""

    if run_id <= 0:
        return None

    statement = select(ReconciliationRun).where(
        ReconciliationRun.id == run_id
    )

    run = db.scalar(statement)

    if run is None:
        return None

    total_exceptions = (
        run.mismatched
        + run.missing_in_database
        + run.missing_in_file
        + run.duplicates_in_file
    )

    return {
        "run_id": run.id,
        "batch_id": run.batch_id,
        "created_at": run.created_at.isoformat(),
        "file_records": run.file_records,
        "matched": run.matched,
        "mismatched": run.mismatched,
        "missing_in_database": run.missing_in_database,
        "missing_in_file": run.missing_in_file,
        "duplicates_in_file": run.duplicates_in_file,
        "total_exceptions": total_exceptions,
        "amount_tolerance": str(run.amount_tolerance),
        "date_tolerance_days": run.date_tolerance_days,
    }


def get_latest_reconciliation_summary(db: Session) -> dict | None:
    """Retrieve the most recently created reconciliation run."""

    latest_run = db.scalar(
        select(ReconciliationRun)
        .order_by(
            ReconciliationRun.created_at.desc(),
            ReconciliationRun.id.desc(),
        )
        .limit(1)
    )

    if latest_run is None:
        return None

    return get_reconciliation_summary(db, latest_run.id)
