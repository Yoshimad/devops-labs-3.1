import requests
from requests.exceptions import RequestException

def check_links(input_file="link.txt", output_file="report.txt"):
    try:
        # Читаем список ссылок из файла
        with open(input_file, "r", encoding="utf-8") as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"[Ошибка] Файл {input_file} не найден. Создайте его в папке со скриптом.")
        return

    print(f"Запуск проверки {len(urls)} адресов...\n")

    # Открываем файл для записи результатов
    with open(output_file, "w", encoding="utf-8") as out:
        for url in urls:
            # Если в ссылке нет протокола (http/https), добавляем http по умолчанию
            if not url.startswith("http"):
                url = "http://" + url
            
            try:
                # Делаем GET-запрос с таймаутом в 5 секунд
                response = requests.get(url, timeout=5)
                
                # Если статус 200-299, значит сайт доступен
                if 200 <= response.status_code < 300:
                    status = f"Ok ({response.status_code})"
                else:
                    status = f"Error ({response.status_code})"
            
            # Обрабатываем ошибки соединения (сайт не существует, нет интернета, таймаут)
            except RequestException:
                status = "Error (Connection Failed)"
            
            # Формируем строку отчета
            result_line = f"{url} -> {status}"
            
            # Пишем в файл и выводим в консоль
            out.write(result_line + "\n")
            print(result_line)

    print(f"\nПроверка завершена. Результаты сохранены в {output_file}")

if __name__ == "__main__":
    check_links()