import csv
from pathlib import Path


def run_junior(input_path: str = "reports.csv", output_path: str = "clean_reports.csv") -> None:
    """Часть 1 (Junior): чтение, фильтрация и запись строго на пройденных приёмах."""
    clean_rows = []  # список словарей для итогового файла

    # Читаем входной реестр (каждая строка становится словарём)
    with open(input_path, "r", encoding="utf-8-sig", newline="") as source_file:
        reader = csv.DictReader(source_file, delimiter=";")
        for row in reader:
            status = row["status"]
            if status != "draft":
                # Оставляем только нужные ключи (лишние поля в файл не пойдут)
                clean_row = {
                    "doc": row["doc"],
                    "status": status,
                }
                clean_rows.append(clean_row)

    # Записываем отфильтрованные данные в новый CSV для Excel
    with open(output_path, "w", encoding="utf-8-sig", newline="") as target_file:
        writer = csv.DictWriter(target_file, fieldnames=["doc", "status"], delimiter=";")
        writer.writeheader()
        writer.writerows(clean_rows)

    print("Готово (Junior): сохранено строк:", len(clean_rows))


def run_senior(input_path: str = "reports.csv", output_path: str = "clean_reports_pro.csv") -> None:
    """Часть 2 (Senior): проверки пути, защита от ошибок и отсечение лишних ключей."""
    source = Path(input_path)
    target = Path(output_path)

    # Проверяем наличие входного файла до открытия потока
    if not source.exists():
        print("Ошибка: входной файл не найден:", source)
        return

    target.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["doc", "status"]
    written_count = 0

    try:
        # Потоковая обработка без лишнего дублирования всего списка в памяти
        with (
            source.open("r", encoding="utf-8-sig", newline="") as source_file,
            target.open("w", encoding="utf-8-sig", newline="") as target_file,
        ):
            reader = csv.DictReader(source_file, delimiter=";")
            writer = csv.DictWriter(
                target_file,
                fieldnames=fieldnames,
                delimiter=";",
                extrasaction="ignore",  # игнорируем ключи, которых нет в fieldnames
            )
            writer.writeheader()

            for row in reader:
                # Безопасно берём status через .get() и нормализуем пробелы/регистр
                status = (row.get("status") or "").strip().lower()
                if status and status != "draft":
                    writer.writerow(row)
                    written_count += 1
    except (OSError, csv.Error) as err:
        print("Ошибка при обработке CSV:", err)
        return

    print("Готово (Senior): записано строк:", written_count)


if __name__ == "__main__":
    # Пример запуска (раскомментируйте при наличии reports.csv):
    # run_junior()
    # run_senior()
    pass
