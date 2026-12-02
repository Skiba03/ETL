import re
import requests
from bs4 import BeautifulSoup

SOURCE_URL = "https://registry.edbo.gov.ua/institution/138828"

def normalize_phone(phone):
    if not phone:
        return None

    digits = re.sub(r"\D", "", phone)

    if len(digits) == 10 and digits.startswith("0"):
        return "+38" + digits

    if len(digits) == 12 and digits.startswith("380"):
        return "+" + digits

    return None

def extract_school(url=SOURCE_URL):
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
            title_cell = row.find("td", class_="institution-title-cell")
            value_cell = row.find("td", class_="institution-cell")

            if not title_cell or not value_cell:
                continue

            label = title_cell.get_text(" ", strip=True)
            value = value_cell.get_text(" ", strip=True)

            if label == "Повне найменування":
                fields["name"] = value

            elif label.startswith("Місцезнаходження"):
                fields["address"] = value

            elif label == "Телефон":
                fields["phone"] = normalize_phone(value)

            elif label == "Електронна пошта":
                fields["email"] = value

            elif label == "Веб-сайт":
                link = value_cell.find("a", href=True)
                fields["website"] = (
                    link["href"] if link else value
                )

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
    school = extract_school()

    if school:
        print("\nОтримана інформація про навчальний заклад:")
        for key, value in school.items():
            print(f"{key}: {value}")

from etl.validate import validate_institution

if __name__ == "__main__":
    school = extract_school()

    if school:
        print("\nПеревірка контактної інформації:")
        is_valid = validate_institution(school)
        school["is_verified"] = is_valid

        print("\nРезультат перевірки:", "Успішно" if is_valid else "Помилка")