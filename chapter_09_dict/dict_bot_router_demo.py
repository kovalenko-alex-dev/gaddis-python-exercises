# Демонстрация базовых операций со словарями (Глава 9)
# Применение в разработке ботов (роутинг и права доступа) и парсеров (кэш дублей)


def main():
    # 1. Создание словарей (Ключ: Значение)
    # База ролей пользователей по их Telegram ID
    user_roles = {
        10459: 'admin',
        88321: 'user',
        44102: 'moderator'
    }

    # Фишка для ботов: словарь-диспетчер вместо длинной конструкции if / elif / elif
    bot_commands = {
        '/start': 'Запуск бота и приветствие',
        '/help': 'Вывод списка доступных команд',
        '/ban': 'Блокировка нарушителя в чате'
    }

    # Фишка для парсеров: кэш уже пройденных ссылок (поиск по ключу работает мгновенно)
    parsed_urls_cache = {
        'https://example.com': 'OK',
        'https://example.com': 'OK'
    }

    # --- Имитация работы бота ---
    current_user_id = 10459
    incoming_command = '/ban'

    print('--- Проверка прав и роутинг команды ---')
    # 2. Безопасная проверка через 'in' (защита от ошибки KeyError)
    if current_user_id in user_roles:
        # 3. Получение значения по ключу
        role = user_roles[current_user_id]
        print(f'Пользователь {current_user_id} найден. Роль: {role}')

        if incoming_command in bot_commands:
            action = bot_commands[incoming_command]
            if incoming_command == '/ban' and role != 'admin':
                print('Ошибка доступа: команда /ban доступна только администратору.')
            else:
                print(f'Выполняю действие: {action}')
        else:
            print(f'Неизвестная команда: {incoming_command}')
    else:
        print(f'Пользователь {current_user_id} не зарегистрирован в базе.')

    # --- Имитация работы парсера ---
    print('\n--- Проверка дублей при парсинге ---')
    new_urls = [
        'https://example.com',  # Дубль (уже есть в словаре)
        'https://example.com'   # Новая ссылка
    ]

    for url in new_urls:
        # Применение оператора 'not in' для отсеивания дублей
        if url not in parsed_urls_cache:
            print(f'[ПАРСИНГ] Ссылка новая, забираем данные: {url}')
        else:
            status = parsed_urls_cache[url]
            print(f'[ПРОПУСК] Ссылка уже в кэше (статус {status}): {url}')


if __name__ == '__main__':
    main()
