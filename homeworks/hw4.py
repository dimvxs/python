import mysql.connector
from datetime import datetime

def validate_date(input_date):
    """Проверка корректности даты в формате ГГГГ-ММ-ДД"""
    try:
        dt = datetime.strptime(input_date, "%Y-%m-%d").date()
        return dt
    except ValueError:
        return None

def main():
    user_input = input("Введите дату (YYYY-MM-DD): ")
    dt = validate_date(user_input)
    
    if not dt:
        print("Неверный формат даты. Используйте YYYY-MM-DD")
        return

    # Подключение к базе
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="testdb"
    )
    cursor = conn.cursor()

    # SQL-запрос для вычисления разницы в днях
    query = "SELECT DATEDIFF(%s, CURDATE())"
    cursor.execute(query, (dt,))
    result = cursor.fetchone()
    delta = result[0]

    if delta < 0:
        print(f"Дата в прошлом за {-delta} дней от текущей даты")
    elif delta > 0:
        print(f"Дата в будущем через {delta} дней от текущей даты")
    else:
        print("Дата является текущей")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    main()
