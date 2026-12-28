# Junior-реализация (на изученных приёмах Блока 1)
from pathlib import Path

inbox_dir = Path("incoming")
archive_dir = Path("archive/2026")

# Диагностика до создания папки
was_ready = archive_dir.exists()
archive_dir.mkdir(parents=True, exist_ok=True)
print("Папка существовала до запуска:", was_ready)

# Поиск файлов по маске и разбор свойств первого пути
files = list(inbox_dir.glob("*.xlsx"))
print("Найдено файлов:", len(files))

if files:
    sample = files[0]
    print("Имя:", sample.name)
    print("Без расширения:", sample.stem)
    print("Расширение:", sample.suffix)
    print("Папка:", sample.parent)

    # Сборка нового пути для переноса (сам rename вызываем, когда файл точно есть)
    target_file = archive_dir / sample.name
    print("Целевой путь:", target_file)


# Senior-вариант (проверки, обработка ошибок и лаконичная логика)
from pathlib import Path


def prepare_archive_paths(inbox: Path, archive: Path, pattern: str = "*.xlsx") -> list[Path]:
    """Готовит целевые пути для переноса файлов по маске без падения на ошибках."""
    try:
        archive.mkdir(parents=True, exist_ok=True)
        if not inbox.exists():
            return []
        # Сортируем для предсказуемого порядка обработки в отчётах
        found = sorted(inbox.glob(pattern))
        return [archive / file_path.name for file_path in found]
    except OSError as exc:
        print(f"Ошибка файловой системы: {exc}")
        return []


planned_moves = prepare_archive_paths(Path("incoming"), Path("archive/2026"))
print("Подготовлено путей:", len(planned_moves))
