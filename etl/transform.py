import re

def normalize_address(address):
    """
    Приводить адресу навчальних закладів
    Харківської області до єдиного формату.
    """

    if not address:
        return None

    # Очищення зайвих пробілів і символів
    address = re.sub(r"\s+", " ", address).strip()
    address = address.rstrip(" .")

    # Розділення адреси на складові
    parts = [
        part.strip()
        for part in address.split(",")
        if part.strip()
    ]

    region = "Харківська область"
    city = None
    street = None
    building = None

    for part in parts:
        lower_part = part.lower()

        # Область
        if "харківська обл" in lower_part or "харківська область" in lower_part:
            continue

        # Місто
        if lower_part.startswith("м."):
            city_name = re.sub(r"^м\.\s*", "", part, flags=re.IGNORECASE)
            city = "м. " + city_name.strip()

        # Вулиця або проспект
        elif lower_part.startswith("вулиця "):
            street = "вул. " + part[7:].strip()

        elif lower_part.startswith("вул."):
            street = re.sub(
                r"^вул\.\s*",
                "вул. ",
                part,
                flags=re.IGNORECASE
            )

        elif lower_part.startswith("проспект "):
            street = "просп. " + part[9:].strip()

        elif lower_part.startswith("просп."):
            street = re.sub(
                r"^просп\.\s*",
                "просп. ",
                part,
                flags=re.IGNORECASE
            )

        # Номер будинку
        elif re.fullmatch(r"\d+[А-Яа-яA-Za-z]?", part):
            building = part

    # Формування адреси в єдиному порядку
    result = [region]

    if city:
        result.append(city)

    if street:
        result.append(street)

    if building:
        result.append(building)

    return ", ".join(result)
