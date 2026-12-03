import requests
from bs4 import BeautifulSoup

def parse_currency_rates():
    url = "https://www.cbr.ru/currency_base/daily/"
    
    try:
        # 1. Запрос к странице с таймаутом
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Выбросит исключение, если статус не 200
        
        # 2. Парсинг HTML
        soup = BeautifulSoup(response.text, "html.parser")
        
        # 3. Поиск таблицы с классом "data"
        table = soup.find("table", class_="data")
        
        if not table:
            print("[Ошибка] Не удалось найти таблицу с курсами валют.")
            return
        
        # 4. Извлечение строк, пропуская заголовок
        rows = table.find_all("tr")[1:]
        
        print(f"{'Валюта':<30} | {'Курс (руб.)':<15}")
        print("-" * 50)
        
        for row in rows:
            cols = row.find_all("td")
            # В таблице ЦБ РФ 5 столбцов: Цифр. код, Букв. код, Единиц, Валюта, Курс
            if len(cols) >= 5:
                currency_name = cols[3].get_text(strip=True)
                rate = cols[4].get_text(strip=True)
                print(f"{currency_name:<30} | {rate:<15}")
                
    except requests.exceptions.RequestException as e:
        print(f"[Ошибка сети] Не удалось загрузить страницу: {e}")
    except Exception as e:
        print(f"[Ошибка] {e}")

if __name__ == "__main__":
    parse_currency_rates()