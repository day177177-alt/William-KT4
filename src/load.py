"""Чтение журнала команд William."""
import csv

from src.dialog import handle_text


def load(path):
    events = []
    seen = set()
    skipped = 0
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if not {"id", "command", "ms"} <= set(rows.fieldnames or []):
            raise ValueError("Нужны столбцы id, command и ms")
        for row in rows:
            command = (row["command"] or "").strip()
            try:
                number = int(row["id"])
                ms = int(row["ms"])
            except (TypeError, ValueError):
                skipped += 1
                continue
            if number <= 0 or number in seen or not command or ms < 0:
                skipped += 1
                continue
            seen.add(number)
            events.append((handle_text(command)["intent"], ms))
    if not events:
        raise ValueError("Нет корректных записей")
    return events, skipped
