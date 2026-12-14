# set_columns_check.py — проверка столбцов в файлах перед обработкой (Excel/CSV)

required = {'id', 'name', 'date'}
files = {
    'jan.csv': ['id', 'name', 'date', 'note'],
    'feb.csv': ['id', 'name'],
    'mar.csv': ['id', 'name', 'date'],
}

# ===== JUNIOR: то, что пройдено =====
# Ловушка 1: пустой required проходит <= для любого файла, поэтому проверяем его заранее
if not required:
    print('No required columns set')
for fname in files:                  # перебор словаря даёт ключи (глава 9.1)
    cols = set(files[fname])         # Ловушка 2: со списком <= даст TypeError, нужен set()
    if required <= cols:             # <= допускает лишние столбцы
        print(fname, 'OK')
    else:
        print(fname, 'Missing:', sorted(required - cols))   # чего не хватает
    if required == cols:             # == требует точного совпадения
        print(fname, 'exact match')

# ===== SENIOR: из будущих глав (.items(), распаковка) =====
# {f for ...} это множество; {f: ... for ...} дало бы словарь (Ловушка 3)
bad = {f for f, c in files.items() if not required <= set(c)}
print('Bad files:', sorted(bad))
