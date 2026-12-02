import requests
from bs4 import BeautifulSoup

URL = "https://registry.edbo.gov.ua/institution/138828"

try:
    response = requests.get(
        URL,
        headers={
            "User-Agent": "Mozilla/5.0"
        },
        timeout=20
    )

    print("Статус відповіді:", response.status_code)
    print("URL:", response.url)
    print("Кодування:", response.encoding)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print("\nЗаголовок сторінки:")
    print(soup.title.get_text(strip=True) if soup.title else "Не знайдено")

    print("\nТекст сторінки:")
    print(soup.get_text(" ", strip=True)[:5000])

except requests.exceptions.RequestException as error:
    print("Помилка отримання сторінки:", error)
print("\nСтруктура HTML біля потрібних полів:")

for label in [
    "Повне найменування",
    "Місцезнаходження",
    "Телефон",
    "Електронна пошта",
    "Веб-сайт"
]:
    element = soup.find(string=lambda text: text and label in text)

    print(f"\n--- {label} ---")

    if element:
        print(element.parent.parent.prettify()[:1500])
    else:
        print("Елемент не знайдено")