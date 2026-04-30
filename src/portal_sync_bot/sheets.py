from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


class SheetWriter(Protocol):
    def upsert_rows(self, tab_name: str, rows: list[dict[str, str]]) -> int:
        """Write rows into the target sheet tab."""


@dataclass(slots=True)
class InMemorySheetWriter:
    tabs: dict[str, list[dict[str, str]]] = field(default_factory=dict)

    def upsert_rows(self, tab_name: str, rows: list[dict[str, str]]) -> int:
        self.tabs[tab_name] = rows
        return len(rows)
