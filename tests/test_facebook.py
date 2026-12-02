import requests
from bs4 import BeautifulSoup

url = "https://www.facebook.com/KharkivCollege"

try:
    response = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/157.0.0.0 Safari/537.36"
        },
        timeout=20
    )

    print("Статус відповіді:", response.status_code)
    print("Фактична адреса:", response.url)

    soup = BeautifulSoup(response.text, "html.parser")

    print(
        "Назва сторінки:",
        soup.title.get_text(strip=True) if soup.title else "Не знайдено"
    )

    print("\n--- МЕТАДАНІ СТОРІНКИ ---")

    for tag in soup.find_all("meta"):
        property_name = tag.get("property", "")
        content = tag.get("content", "")

        if property_name.startswith("og:") and content:
            print(f"{property_name}: {content}")

    print("\n--- ФРАГМЕНТ ТЕКСТУ СТОРІНКИ ---")
    page_text = soup.get_text(" ", strip=True)
    print(page_text[:3000] if page_text else "Текст сторінки не знайдено.")

except requests.RequestException as error:
    print("Помилка отримання сторінки:", error)