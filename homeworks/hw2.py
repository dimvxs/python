import requests
from datetime import datetime

def get_date_from_user():
    date_str = input("Введите дату в формате ГГГГ-ММ-ДД: ")
    try:
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print("Неверный формат даты.")
        return None
    if date_obj > datetime.now():
        print("Дата не может быть из будущего.")
        return None
    return date_str

def get_exchange_rates(date_str):
    url = f"https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?date={date_str.replace('-', '')}&json"
    response = requests.get(url)
    if response.status_code != 200:
        print("Ошибка запроса к API.")
        return []
    return response.json()

def main():
    date_str = get_date_from_user()
    if not date_str:
        return
    rates = get_exchange_rates(date_str)
    rates_sorted = sorted(rates, key=lambda x: x['cc'])
    for r in rates_sorted:
        print(f"{r['cc']}: {r['rate']}")

if __name__ == "__main__":
    main()
