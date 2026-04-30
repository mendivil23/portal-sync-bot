from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ShiftRecord:
    employee_id: str
    employee_name: str
    shift_date: str
    status: str
    location: str
