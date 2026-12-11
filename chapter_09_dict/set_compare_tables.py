# set_compare_tables.py — сверка двух версий таблицы по ID (Excel/CSV)

old_raw = ['A1', 'a2 ', 'A3', 'A3']          # старая версия: пробелы, регистр, дубль
new_raw = ['A2', 'A3', ' a4', 'A5']          # новая версия

# ===== JUNIOR: то, что пройдено =====
old = set()
for item in old_raw:
    old.add(item.strip().upper())            # нормализация: иначе 'a2 ' != 'A2'
new = set()
for item in new_raw:
    new.add(item.strip().upper())            # дубль A3 пропал сам

common = old & new                           # есть в обоих
gone = old - new                             # было, пропало (порядок важен!)
added = new - old                            # появилось
changed = old ^ new                          # изменилось в любую сторону
# Ловушка: old & new_raw (со списком) даст TypeError, нужен set(new_raw)
# или old.intersection(new_raw)

print('Common:', sorted(common))
print('Gone:', sorted(gone))
print('Added:', sorted(added))
print('Changed:', len(changed))

# ===== SENIOR: из будущих глав (генератор множества, f-строки) =====
def clean(items):
    return {i.strip().upper() for i in items}    # цикл + add() в одну строку

old2, new2 = clean(old_raw), clean(new_raw)
report = {'Common': old2 & new2, 'Gone': old2 - new2, 'Added': new2 - old2}
for title, ids in report.items():                # перебор словаря (глава 9.1)
    print(f'{title}: {sorted(ids)}')

# Проверка: оба варианта дают одинаковый результат
print('Senior matches junior:', report == {'Common': common, 'Gone': gone, 'Added': added})
