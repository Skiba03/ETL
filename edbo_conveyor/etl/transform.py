def clean_value(value):
    """
    Очищення текстового значення.
    """
    if value is None:
        return None

    value = str(value).strip()

    return value if value else None


def build_address(*parts):
    """
    Формування адреси з окремих складових.
    """
    cleaned_parts = [
        clean_value(part)
        for part in parts
        if clean_value(part)
    ]

    return ", ".join(cleaned_parts) if cleaned_parts else None


def transform_institution(institution, institution_category):
    """
    Перетворення даних закладу до єдиної структури.
    """
    if institution_category == "lyceum":
        edbo_id = institution.get("Код в ЄДЕБО")
        name = institution.get("Назва закладу освіти")
        institution_type = institution.get("Тип закладу")
        ownership = institution.get("Форма власності")

        address = build_address(
            institution.get("Населений пункт (за КАТОТТГ)"),
            institution.get("Місцезнаходження (юридична адреса)")
        )

        phone = institution.get("Телефон")
        email = institution.get("Електронна пошта")
        website = institution.get("Веб-сайт")

        source_url = (
            f"https://registry.edbo.gov.ua/institution/{edbo_id}"
        )

    elif institution_category == "college":
        edbo_id = institution.get("Код")
        name = institution.get("Назва закладу освіти")
        institution_type = institution.get("Категорія закладу освіти")
        ownership = institution.get("Форма власності")

        address = build_address(
            institution.get("Регіон (фактична)"),
            institution.get("Населений пункт (фактична)"),
            institution.get("Адреса (фактична)")
        )

        phone = institution.get("Телефон / факс")
        email = institution.get("Електронна пошта")
        website = institution.get("Веб-сайт")

        source_url = (
            f"https://registry.edbo.gov.ua/university/{edbo_id}"
        )

    else:
        raise ValueError("Невідома категорія закладу.")

    return {
        "edbo_id": edbo_id,
        "name": clean_value(name),
        "institution_type": clean_value(institution_type),
        "ownership": clean_value(ownership),
        "address": address,
        "phone": clean_value(phone),
        "email": clean_value(email),
        "website": clean_value(website),
        "source_url": source_url,
        "raw_data": institution
    }


def transform_all(data):
    """
    Перетворення всіх отриманих даних.
    """
    transformed = []

    for institution in data["lyceums"]:
        transformed.append(
            transform_institution(institution, "lyceum")
        )

    for institution in data["colleges"]:
        transformed.append(
            transform_institution(institution, "college")
        )

    return transformed
