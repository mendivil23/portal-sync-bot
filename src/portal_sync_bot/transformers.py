from __future__ import annotations

from portal_sync_bot.models import ShiftRecord


STATUS_MAP = {
    "approved": "Approved",
    "pending approval": "Pending",
    "open": "Open",
    "rejected": "Rejected",
}


def normalize_status(raw_status: str) -> str:
    normalized = raw_status.strip().lower()
    return STATUS_MAP.get(normalized, raw_status.strip().title())


def deduplicate_records(records: list[ShiftRecord]) -> list[ShiftRecord]:
    seen: set[tuple[str, str, str]] = set()
    deduplicated: list[ShiftRecord] = []

    for record in records:
        key = (record.employee_id, record.shift_date, record.location)
        if key in seen:
            continue
        seen.add(key)
        deduplicated.append(record)

    return deduplicated


def to_sheet_rows(records: list[ShiftRecord]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for record in records:
        rows.append(
            {
                "employee_id": record.employee_id,
                "employee_name": record.employee_name,
                "shift_date": record.shift_date,
                "status": normalize_status(record.status),
                "location": record.location,
            }
        )
    return rows
