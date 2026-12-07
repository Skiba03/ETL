import re

def validate_email(email):
    """
    Перевірка однієї або декількох електронних адрес.
    """
    if not email:
        return True

    emails = re.split(r"[,;]", email)

    for address in emails:
        address = address.strip()

        if not address:
            continue

        pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

        if not re.match(pattern, address):
            return False

    return True

def validate_phone(phone):
    """
    Перевірка одного або декількох телефонних номерів.
    """
    if not phone:
        return True

    phones = re.split(r"[,;]", phone)

    for number in phones:
        number = number.strip()

        if not number:
            continue

        digits = re.sub(r"\D", "", number)

        if not 5 <= len(digits) <= 15:
            return False

    return True

def validate_institution(institution):
    """
    Перевірка окремого запису навчального закладу.
    """
    errors = []

    if not institution.get("edbo_id"):
        errors.append("Відсутній код ЄДЕБО")

    if not institution.get("name"):
        errors.append("Відсутня назва закладу")

    if not institution.get("address"):
        errors.append("Відсутня адреса")

    if not validate_email(institution.get("email")):
        errors.append("Некоректна електронна пошта")

    if not validate_phone(institution.get("phone")):
        errors.append("Некоректний номер телефону")

    return errors

def validate_all(institutions):
    """
    Перевірка всіх записів та виявлення дублікатів.
    """
    valid_institutions = []
    invalid_institutions = []
    seen_ids = set()

    for institution in institutions:
        errors = validate_institution(institution)

        edbo_id = institution.get("edbo_id")

        if edbo_id in seen_ids:
            errors.append("Дублікат коду ЄДЕБО")
        elif edbo_id:
            seen_ids.add(edbo_id)

        if errors:
            invalid_institutions.append({
                "institution": institution,
                "errors": errors
            })
        else:
            valid_institutions.append(institution)

    return valid_institutions, invalid_institutions
