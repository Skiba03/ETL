import re

def validate_email(email):
    if not email:
        return False

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return bool(re.match(pattern, email))

def validate_phone(phone):
    if not phone:
        return False

    pattern = r"^\+380\d{9}$"

    return bool(re.match(pattern, phone))

def validate_address(address):
    return bool(address and address.strip())

def validate_institution(institution):
    email_valid = validate_email(institution.get("email"))
    phone_valid = validate_phone(institution.get("phone"))
    address_valid = validate_address(institution.get("address"))

    print("Перевірка контактної інформації:")
    print("Email:", "OK" if email_valid else "Помилка")
    print("Телефон:", "OK" if phone_valid else "Помилка")
    print("Адреса:", "OK" if address_valid else "Помилка")

    return email_valid and phone_valid and address_valid
