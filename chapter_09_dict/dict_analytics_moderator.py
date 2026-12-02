# Сырые данные: лог сообщений от пользователей в Telegram-боте
chat_logs = [
    'alex', 'bot_spam', 'kate', 'alex',
    'bot_spam', 'alex', 'mike', 'kate'
]

# Статусы пользователей в базе бота
user_statuses = {
    'alex': 'active',
    'bot_spam': 'banned',
    'kate': 'active',
    'mike': 'active'
}

# 1. ПОДСЧЁТ АКТИВНОСТИ (защита от KeyError при использовании +=)
activity_stats = {}

for user in chat_logs:
    if user in activity_stats:
        activity_stats[user] += 1  # Ключ уже есть — увеличиваем счётчик
    else:
        activity_stats[user] = 1   # Встретили впервые — создаём ключ с 1

# 2. МОДЕРАЦИЯ: безопасная очистка словаря (защита от RuntimeError)
# Вместо удаления элементов внутри цикла создаём новый чистый словарь
clean_stats = {}

for user, msg_count in activity_stats.items():  # Фишка 1: .items() отдаёт сразу ключ и значение
    if user_statuses.get(user) != 'banned':     # Фишка 2: .get() не уронит код, если юзера нет в базе
        clean_stats[user] = msg_count

# 3. АНАЛИТИКА: поиск самого активного юзера (частая задача в парсерах и ботах)
top_user = max(clean_stats, key=clean_stats.get)  # Фишка 3: max() ищет максимум по значению, а не по алфавиту

# Вывод результатов
print('--- Чистая статистика чата ---')
for user, count in clean_stats.items():
    print(f'Пользователь {user}: {count} сообщ.')

print(f'\nЛидер чата: {top_user} ({clean_stats[top_user]} сообщ.)')
