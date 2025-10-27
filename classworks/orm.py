import requests


class NbuRate:
    def __init__(self, j:dict):
        '''ожидаются данные в формате json
        {'r030': 12, 'txt': 'Алжирський динар', 'rate': 0.32011, 'cc': 'DZD', 'exchangedate': '22.10.2025'}
        '''
        # self.r030 = j["r030"]
        # self.name = j["txt"]
        # self.rate = j["rate"]
        # self.cc = j["cc"]
        # self.exchangedate = j["exchangedate"]
        self.exchange_date: None
        self.rates = []
        

    def __str__(self):
        return "%s (%s) %f" % (self.name, self.cc, self.rate)
    
class NbuRatesData:
    url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"

    def __init__(self):
       request = requests.get(NbuRatesData.url)
       response = request.json()
       '''курсы валют по данным нбу'''
       self.exchange_date = response[0]["exchangedate"]
       self.rates = [NbuRate(item) for item in response]
    

    


def main():
  
    # nbu_rates = [NbuRate(j) for j in response]

    # rates_data = NbuRatesData()
    # print(rates_data.exchange_date, *rates_data.rates, sep="\n")

    # print(*nbu_rates, sep="\n")

    rates_data:NbuRate = NbuRatesData()  # создаём объект с курсами
    print(f"Курсы валют по данным НБУ на {rates_data.exchange_date}\n")

    currency = input("Введите код валюты (например, USD, EUR, PLN): ").strip().upper()
   
    print(next(rate for rate in rates_data.rates if rate.cc == currency, None))

    

if __name__ == "__main__":
    main()
