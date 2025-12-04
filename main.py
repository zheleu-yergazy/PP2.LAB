import psycopg2

connection = psycopg2.connect(
    host="127.0.0.1",
    user="postgres",
    password="madina2000000",
    dbname="postgres"
)
cursor = connection.cursor()


def search_pattern():
    p = input("Введите шаблон: ")
    cursor.execute("SELECT * FROM find_by_pattern(%s)", (p,))
    for row in cursor.fetchall():
        print(row)


def add_or_update():
    name = input("Имя: ")
    phone = input("Телефон: ")
    cursor.execute("CALL add_or_update_user(%s, %s)", (name, phone))
    connection.commit()
    print("Готово!\n")


def add_list():
    names = ["Aruzhan", "Samat", "John"]
    phones = ["12345", "abc123", "777777"]
    
    cursor.execute("CALL add_users_list(%s, %s, NULL)", (names, phones))
    connection.commit()
    
    print("Процедура выполнена")



def show_page():
    limit = int(input("Лимит: "))
    offset = int(input("Смещение: "))
    cursor.execute("SELECT * FROM get_paginated(%s, %s)", (limit, offset))
    for row in cursor.fetchall():
        print(row)

def delete_user():
    val = input("Введите имя или номер: ")
    cursor.execute("CALL delete_user(%s)", (val,))
    connection.commit()
    print("Удалено.\n")


while True:
    print("""
1 — Поиск по шаблону
2 — Добавить/обновить пользователя
3 — Добавить список пользователей
4 — Пагинация
5 — Удалить
0 — Выход
""")

    choice = input("Выберите: ")

    if choice == "1":
        search_pattern()
    elif choice == "2":
        add_or_update()
    elif choice == "3":
        add_list()
    elif choice == "4":
        show_page()
    elif choice == "5":
        delete_user()
    elif choice == "0":
        break

cursor.close()
connection.close()
