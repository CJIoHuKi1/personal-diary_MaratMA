from database import (
    init_db, add_entry, get_all_entries, get_entry, 
    update_entry, delete_entry
)

def main():
    print("=" * 50)
    print("ТЕСТИРОВАНИЕ БАЗЫ ДАННЫХ")
    print("=" * 50)

    # 1. Инициализация
    print("\n1. Инициализация базы данных...")
    init_db()
    print("✓ База данных создана")

    # 2. Добавление записей
    print("\n2. Добавление 3 записей...")
    add_entry("Первый день", "Сегодня я начал вести дневник.")
    add_entry("Вторая запись", "Узнал много нового о Flask и SQLite.")
    add_entry("Третья запись", "Сегодня был дождь, но я был продуктивен.")
    print("✓ 3 записи добавлены")

    # 3. Вывод всех записей
    print("\n3. Все записи:")
    entries = get_all_entries()
    for entry in entries:
        print(f"  {entry['id']}. {entry['title']} ({entry['created_at']})")

    # 4. Вывод одной записи
    print("\n4. Вывод записи с id=2:")
    entry = get_entry(2)
    if entry:
        print(f"  Заголовок: {entry['title']}")
        print(f"  Содержание: {entry['content']}")

    # 5. Обновление записи
    print("\n5. Обновление записи с id=2...")
    update_entry(2, "Обновленная запись", "Я обновил эту запись.")
    print("✓ Запись обновлена")

    # 6. Проверка обновления
    print("\n6. Проверка обновленной записи:")
    entry = get_entry(2)
    if entry:
        print(f"  Заголовок: {entry['title']}")

    # 7. Удаление записи
    print("\n7. Удаление записи с id=3...")
    delete_entry(3)
    print("✓ Запись удалена")

    # 8. Вывод оставшихся записей
    print("\n8. Оставшиеся записи:")
    entries = get_all_entries()
    for entry in entries:
        print(f"  {entry['id']}. {entry['title']}")

    print("\n" + "=" * 50)
    print("Тестирование завершено успешно! 🎉")

if __name__ == '__main__':
    main()