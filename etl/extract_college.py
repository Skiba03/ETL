import re
import requests

from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs, unquote

URL = "https://izmk.com.ua/"

def normalize_phone(phone):
    """Нормалізація номера телефону."""

    if not phone:
        return None

    digits = re.sub(r"\D", "", phone)

    if len(digits) == 10 and digits.startswith("0"):
        return "+38" + digits

    return None

def normalize_address(address):
    """Видалення поштового індексу з адреси."""

    if not address:
        return None

    address = re.sub(r"^\s*\d{5}\s*,?\s*", "", address)

    return address.strip()


def extract_college():
    """Отримання контактної інформації Ізюмського медичного фахового коледжу."""

    try:
        response = requests.get(
            URL,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=15
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        contact_block = soup.find("div", id="text-3")

        if not contact_block:
            print("Контактний блок не знайдено.")
            return None

        address = None

        for paragraph in contact_block.find_all("p"):
            text = paragraph.get_text(" ", strip=True)

            if "Адреса коледжу:" in text:
                address = text.replace("Адреса коледжу:", "").strip()
                break

        phone = None

        for paragraph in contact_block.find_all("p"):
            text = paragraph.get_text(" ", strip=True)

            if "0502760228" in text:
                phone = normalize_phone("0502760228")
                break

        email = None

        for link in contact_block.find_all("a", href=True):
            href = link["href"]

            if "send_to=" in href:
                parsed_url = urlparse(href)
                email_parameter = parse_qs(parsed_url.query).get("send_to")

                if email_parameter:
                    email = unquote(email_parameter[0])
                    break

        institution = {
            "name": "КЗОЗ «Ізюмський медичний фаховий коледж»",
            "address": normalize_address(address),
            "phone": phone,
            "email": email,
            "website": URL,
            "source_url": URL
        }

        return institution

    except requests.RequestException as error:
        print(f"Помилка отримання даних коледжу: {error}")
        return None


if __name__ == "__main__":
    institution = extract_college()

    if institution:
        print("\nОтримана інформація:")
        for key, value in institution.items():
            print(f"{key}: {value}")