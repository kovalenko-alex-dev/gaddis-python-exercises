import csv
import io
from pathlib import Path

# --- Часть 1: Junior-реализация (базовый разбор строки в памяти) ---
raw_junior = "client;price;status\nVega;1200;new\nOrbit;2400;paid\n"
reader_junior = csv.DictReader(io.StringIO(raw_junior), delimiter=";")
for row in reader_junior:
    print("Junior:", row["client"], row["status"])


# --- Часть 2: Senior-вариант (проверка пути, BOM-кодировка, типы и учёт ошибок) ---
def read_registry(source_path: Path | None = None, fallback_csv: str = "") -> list[dict[str, str | int]]:
    rows: list[dict[str, str | int]] = []
    try:
        if source_path is not None and source_path.exists():
            with source_path.open("r", encoding="utf-8-sig", newline="") as handle:
                stream = handle
                reader = csv.DictReader(stream, delimiter=";")
                return _normalize_rows(reader)
        stream = io.StringIO(fallback_csv)
        reader = csv.DictReader(stream, delimiter=";")
        return _normalize_rows(reader)
    except (csv.Error, OSError) as exc:
        print("Ошибка чтения реестра:", exc)
        return rows


def _normalize_rows(reader: csv.DictReader) -> list[dict[str, str | int]]:
    normalized: list[dict[str, str | int]] = []
    for item in reader:
        raw_price = (item.get("price") or "0").strip()
        price = int(raw_price) if raw_price.isdigit() else 0
        normalized.append({
            "client": (item.get("client") or "").strip(),
            "price": price,
            "status": (item.get("status") or "").strip(),
        })
    return normalized


result_senior = read_registry(Path("registry.csv"), fallback_csv=raw_junior)
print("Senior:", result_senior)
