import requests
from bs4 import BeautifulSoup


URL = "https://ct-college.net/contacts/"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

try:
    print("Перевірка доступу до сайту...")

    response = requests.get(
        URL,
        headers=headers,
        timeout=20
    )

    print("Статус відповіді:", response.status_code)
    print("Фактична адреса:", response.url)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print("\nНазва сторінки:")
    print(soup.title.get_text(strip=True) if soup.title else "Не знайдено")

    print("\n--- МЕТАДАНІ СТОРІНКИ ---")

    for tag in soup.find_all("meta"):
        if tag.get("name") in ["description", "keywords"]:
            print(tag.get("name"), ":", tag.get("content"))

    print("\n--- ПОСИЛАННЯ ТА КОНТАКТИ ---")

    for link in soup.find_all("a", href=True):
        href = link["href"]
        text = link.get_text(" ", strip=True)

        if (
            "mailto:" in href
            or "tel:" in href
            or "facebook" in href.lower()
        ):
            print("Текст:", text)
            print("Посилання:", href)
            print()

    print("\n--- ФРАГМЕНТ ТЕКСТУ СТОРІНКИ ---")

    page_text = soup.get_text(" ", strip=True)
    print(page_text[:5000])

except requests.exceptions.RequestException as error:
    print("Помилка отримання сторінки:", error)
