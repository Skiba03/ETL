import re
import requests
from bs4 import BeautifulSoup


URL = "https://ct-college.net/contacts/"

NAME = (
    "Відокремлений структурний підрозділ "
    "«Харківський комп'ютерно-технологічний фаховий "
    "коледж НТУ «ХПІ»"
)

WEBSITE = "https://ct-college.net/"


def extract_computer_college():
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(
            URL,
            headers=headers,
            timeout=20
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        page_text = soup.get_text(" ", strip=True)

        # Отримання електронної пошти
        email = None

        for link in soup.find_all("a", href=True):
            if link["href"].lower() == "mailto:info@ct-college.net":
                email = "info@ct-college.net"
                break

        # Отримання номера телефону
        phone_match = re.search(
            r"\(095\)\s*447\s*-\s*47\s*-\s*36",
            page_text
        )

        phone = None

        if phone_match:
            digits = re.sub(r"\D", "", phone_match.group())
            phone = "+38" + digits

        # Адреса коледжу
        address = "м. Харків, вул. Манізера, 4"

        institution = {
            "name": NAME,
            "address": address,
            "phone": phone,
            "email": email,
            "website": WEBSITE,
            "source_url": URL
        }

        return institution

    except requests.exceptions.RequestException as error:
        print(
            "Помилка отримання даних комп'ютерно-технологічного коледжу:",
            error
        )
        return None


if __name__ == "__main__":
    data = extract_computer_college()

    if data:
        print("Дані успішно отримано:\n")

        for key, value in data.items():
            print(f"{key}: {value}")
    else:
        print("Не вдалося отримати дані.")
