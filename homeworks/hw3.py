import mysql.connector
from tabulate import tabulate

def show_uuid_table():
    # Настройки подключения к базе данных
    conn = mysql.connector.connect(
        host="localhost",      # адрес сервера
        user="root",           # имя пользователя
        password="root",   # пароль
        database="testdb"      # имя базы данных
    )
    
    cursor = conn.cursor()
    
    # SQL-запрос
    query = """
    select uuid(), uuid()
    union all
    select uuid(), uuid()
    union all
    select uuid(), uuid()
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    
    # Выводим результат в виде таблицы
    print(tabulate(results, headers=["UUID1", "UUID2"], tablefmt="grid"))
    
    # Закрываем соединение
    cursor.close()
    conn.close()

# Вызов функции
show_uuid_table()
