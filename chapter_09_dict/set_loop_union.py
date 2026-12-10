# set_loop_union.py — сравнение и объединение списков клиентов (Excel/CSV)

# Данные как из двух столбцов Excel: лишние пробелы, разный регистр, дубли
jan_raw = ['Ann@mail.com', ' bob@mail.com', 'Cid@mail.com ', 'ann@mail.com']
feb_raw = ['BOB@mail.com', 'dan@mail.com', 'Eve@mail.com', 'dan@mail.com']

# Фишка 1: нормализация. Ловушка: 'Ann@..' и 'ann@..' для in и set — разные значения
jan = set()
for email in jan_raw:
    jan.add(email.strip().lower())   # add() меняет множество на месте, возвращает None
feb = set()
for email in feb_raw:
    feb.add(email.strip().lower())   # дубль dan пропадает сам

# Новички: in / not in. Результат — в НОВОЕ множество (менять feb внутри цикла нельзя)
new_clients = set()
for email in feb:
    if email not in jan:
        new_clients.add(email)

# Объединение: | создаёт новое множество, jan и feb не трогает
all_clients = jan | feb
# Ловушка: all_clients = jan.update(feb) даст None и изменит jan

# Фишка 2: порядок во множестве не гарантирован, для отчёта сортируем
print('New:', sorted(new_clients))
print('Total unique:', len(all_clients))
print('Report:', sorted(all_clients))

#Senior-вариант: блок 1
jan_raw = ['Ann@mail.com', ' bob@mail.com', 'Cid@mail.com ', 'ann@mail.com']
feb_raw = ['BOB@mail.com', 'dan@mail.com', 'Eve@mail.com', 'dan@mail.com']

def clean(emails):
    return {e.strip().lower() for e in emails}

jan, feb = clean(jan_raw), clean(feb_raw)
new_clients = feb - jan
all_clients = jan | feb
print('New:', sorted(new_clients))
print('Total unique:', len(all_clients))
