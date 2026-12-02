import re
import requests
from bs4 import BeautifulSoup


SOURCE_URL = "https://registry.edbo.gov.ua/university/1922"


def normalize_phone(phone):
    if not phone:
        return None

    digits = re.sub(r"\D", "", phone)

    if len(digits) == 10 and digits.startswith("0"):
        return "+38" + digits

    if len(digits) == 12 and digits.startswith("380"):
        return "+" + digits

    return None


def normalize_address(address):
    if not address:
        return None

    # Видаляємо поштовий індекс на початку адреси
    address = re.sub(r"^\s*\d{5}\s*,?\s*", "", address)

    return address.strip()


def extract_center(url=SOURCE_URL):
    try:
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=20
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        fields = {}

        for row in soup.find_all("tr"):
            title_cell = row.find(
                "td",
                class_="institution-title-cell"
            )
            value_cell = row.find(
                "td",
                class_="institution-cell"
            )

            if not title_cell or not value_cell:
                continue

            label = title_cell.get_text(" ", strip=True)
            value = value_cell.get_text(" ", strip=True)

            if label == "Повне найменування":
                fields["name"] = value

            elif label.startswith("Місцезнаходження"):
                fields["address"] = normalize_address(value)

            elif label in ("Телефон", "Телефон / факс"):
                fields["phone"] = normalize_phone(value)

            elif label == "Електронна пошта":
                fields["email"] = value

            elif label == "Веб-сайт":
                website = value_cell.find("a", href=True)
                website = website["href"] if website else value

                if website and not website.startswith(("http://", "https://")):
                    website = "https://" + website

                fields["website"] = website

        institution = {
            "name": fields.get("name"),
            "address": fields.get("address"),
            "phone": fields.get("phone"),
            "email": fields.get("email"),
            "website": fields.get("website"),
            "source_url": url,
            "is_verified": False
        }

        if not all([
            institution["name"],
            institution["address"],
            institution["phone"],
            institution["email"],
            institution["website"]
        ]):
            print("Не вдалося отримати всі необхідні дані.")
            return None

        return institution

    except requests.exceptions.RequestException as error:
        print(f"Помилка отримання сторінки ЄДЕБО: {error}")
        return None


if __name__ == "__main__":
    center = extract_center()

    if center:
        print("\nОтримана інформація про навчальний заклад:")

        for key, value in center.items():
            print(f"{key}: {value}")
