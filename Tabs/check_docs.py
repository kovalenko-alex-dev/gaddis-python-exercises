from pathlib import Path

# Подготовка тестового файла на диске
Path("report_q1.xlsx").touch()


# --- JUNIOR-РЕАЛИЗАЦИЯ ---
# Базовое решение на изученных методах
doc = Path("report_q1.xlsx")
out_dir = Path("archive")

# Безопасно создаём папку для архива
out_dir.mkdir(exist_ok=True)

# Проверяем, что файл есть на диске и это не папка
if doc.exists() and doc.is_file():
    print("Файл:", doc.name)
    print("Имя без формата:", doc.stem)
    print("Формат:", doc.suffix)
else:
    print("Файл не найден")


# --- SENIOR-ВАРИАНТ ---
# Продакшен-версия: обработка ошибок прав доступа и защита от неверных типов
def prepare_workspace(file_name: str, folder_name: str) -> None:
    target_doc = Path(file_name)
    target_dir = Path(folder_name)

    try:
        # parents=True создаст всю цепочку папок, если её нет
        target_dir.mkdir(parents=True, exist_ok=True)
    except PermissionError:
        print("Ошибка: нет прав на создание папки")
        return

    # Метод .resolve() превращает относительный путь в полный системный адрес
    if target_doc.is_file():
        print(f"Готово к работе: {target_doc.resolve()}")
    else:
        print(f"Документ {target_doc.name} отсутствует")


prepare_workspace("report_q1.xlsx", "archive")
