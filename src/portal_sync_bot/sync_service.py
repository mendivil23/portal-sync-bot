from __future__ import annotations

from dataclasses import dataclass

from portal_sync_bot.models import ShiftRecord
from portal_sync_bot.sheets import InMemorySheetWriter, SheetWriter
from portal_sync_bot.transformers import deduplicate_records, to_sheet_rows


@dataclass(slots=True)
class SyncResult:
    rows_received: int
    rows_written: int


class PortalSyncService:
    def __init__(self, sheet_writer: SheetWriter, tab_name: str) -> None:
        self.sheet_writer = sheet_writer
        self.tab_name = tab_name

    def sync(self, records: list[ShiftRecord]) -> SyncResult:
        deduplicated = deduplicate_records(records)
        rows = to_sheet_rows(deduplicated)
        written = self.sheet_writer.upsert_rows(self.tab_name, rows)
        return SyncResult(rows_received=len(records), rows_written=written)


if __name__ == "__main__":
    sample_records = [
        ShiftRecord("emp-1", "Ana", "2026-04-29", "pending approval", "Phoenix"),
        ShiftRecord("emp-1", "Ana", "2026-04-29", "pending approval", "Phoenix"),
        ShiftRecord("emp-2", "Luis", "2026-04-30", "approved", "Remote"),
    ]
    service = PortalSyncService(InMemorySheetWriter(), "Shift Requests")
    result = service.sync(sample_records)
    print({"rows_received": result.rows_received, "rows_written": result.rows_written})
