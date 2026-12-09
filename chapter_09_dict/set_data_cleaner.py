# Глава 9.2: Множества (set) — базовые методы и очистка табличных данных

# 1. Создание: литерал vs функция set()
single_tag = {'python'}          # Целое слово (1 элемент)
broken_tag = set('python')       # Разбор по буквам (6 элементов)
empty_bucket = set()             # Пустое множество (скобки {} создают dict!)

print('Литерал:', single_tag, '| Длина:', len(single_tag))
print('Функция set():', broken_tag, '| Длина:', len(broken_tag))
print('-' * 40)

# 2. Разница add() и update()
tools = set(['excel', 'csv'])
tools.add('json')                # Добавляет строку целиком -> {'excel', 'csv', 'json'}
tools.update(['sql', 'excel'])   # Добавляет элементы из списка, игнорируя дубль 'excel'
print('Инструменты после добавления:', tools)
print('-' * 40)

# 3. Практика для таблиц: очистка сырого столбца от дублей и мусора
raw_column = ['client_a', 'client_b', 'client_a', 'null', 'client_c', 'test_user', 'client_b']

# Шаг 1: мгновенно убираем все дубликаты в одну строку
unique_clients = set(raw_column)

# Шаг 2: безопасно удаляем мусорные значения через discard() (не упадёт, если значения нет)
# Важно: не пишем unique_clients = unique_clients.discard(...), так как метод возвращает None!
unique_clients.discard('null')
unique_clients.discard('test_user')
unique_clients.discard('unknown_id')  # Элемента нет в списке, но скрипт работает без KeyError

# Фишка для таблиц: set хранит данные вразнобой, поэтому перед записью в отчёт сортируем в список
clean_sorted_report = sorted(unique_clients)

print('Сырых строк в таблице:', len(raw_column))
print('Чистых уникальных клиентов:', len(clean_sorted_report))
print('Итоговый список для Excel:', clean_sorted_report)
