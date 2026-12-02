import requests
from bs4 import BeautifulSoup

url = "https://izmk.com.ua/"

try:
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=15
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    print("Статус відповіді:", response.status_code)
    print(
        "Назва сторінки:",
        soup.title.get_text(strip=True) if soup.title else "Не знайдено"
    )

    print("\n--- EMAIL-АДРЕСИ ---")

    email_links = soup.find_all("a", href=lambda href: href and "mailto:" in href)

    if email_links:
        for link in email_links:
            print("Email:", link.get("href"))
            print("Текст:", link.get_text(strip=True))
    else:
        print("Посилання на електронну пошту не знайдено.")

    print("\n--- КОНТАКТНИЙ БЛОК ---")

    contact_element = soup.find(
        string=lambda text: text and "Адреса коледжу" in text
    )

    if contact_element:
        parent = contact_element.parent

        for _ in range(3):
            if parent.parent:
                parent = parent.parent

        print(parent.prettify()[:10000])
    else:
        print("Контактний блок не знайдено.")

except requests.RequestException as error:
    print("Помилка завантаження сайту:", error)