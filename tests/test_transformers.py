from __future__ import annotations

import unittest

from portal_sync_bot.models import ShiftRecord
from portal_sync_bot.sync_service import PortalSyncService
from portal_sync_bot.sheets import InMemorySheetWriter
from portal_sync_bot.transformers import deduplicate_records, normalize_status, to_sheet_rows


class TransformerTests(unittest.TestCase):
    def test_normalize_status_maps_known_values(self) -> None:
        self.assertEqual(normalize_status("pending approval"), "Pending")
        self.assertEqual(normalize_status("approved"), "Approved")

    def test_deduplicate_records_removes_duplicates(self) -> None:
        records = [
            ShiftRecord("emp-1", "Ana", "2026-04-29", "approved", "Phoenix"),
            ShiftRecord("emp-1", "Ana", "2026-04-29", "approved", "Phoenix"),
            ShiftRecord("emp-1", "Ana", "2026-04-29", "approved", "Remote"),
        ]

        deduplicated = deduplicate_records(records)

        self.assertEqual(len(deduplicated), 2)

    def test_sync_service_writes_normalized_rows(self) -> None:
        writer = InMemorySheetWriter()
        service = PortalSyncService(writer, "Shift Requests")

        result = service.sync(
            [
                ShiftRecord("emp-1", "Ana", "2026-04-29", "pending approval", "Phoenix"),
            ]
        )

        self.assertEqual(result.rows_written, 1)
        self.assertEqual(writer.tabs["Shift Requests"][0]["status"], "Pending")
        self.assertEqual(to_sheet_rows([]), [])


if __name__ == "__main__":
    unittest.main()
