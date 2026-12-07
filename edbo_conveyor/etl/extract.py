import requests

LYCEUMS_URL = (
    "https://registry.edbo.gov.ua/api/opendata/institutions/"
    "?ut=3&rg=63&exp=json"
)

COLLEGES_URL = (
    "https://registry.edbo.gov.ua/api/opendata/universities/"
    "?ut=9&rg=63&exp=json"
)

def fetch_data(url):
    """
    Отримання даних з відкритого API ЄДЕБО.
    """
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list):
        raise ValueError("API повернув дані у неочікуваному форматі.")

    return data


def extract_lyceums():
    """
    Отримання списку ліцеїв Харківської області.
    """
    institutions = fetch_data(LYCEUMS_URL)

    lyceums = [
        institution
        for institution in institutions
        if institution.get("Тип закладу", "").strip().lower() == "ліцей"
    ]

    return lyceums


def extract_colleges():
    """
    Отримання списку закладів фахової передвищої освіти
    Харківської області.
    """
    colleges = fetch_data(COLLEGES_URL)

    return colleges


def extract_all():
    """
    Отримання списків ліцеїв та коледжів.
    """
    lyceums = extract_lyceums()
    colleges = extract_colleges()

    return {
        "lyceums": lyceums,
        "colleges": colleges
    }

if __name__ == "__main__":
    data = extract_all()

    print("Результати отримання даних з ЄДЕБО:")
    print(f"Ліцеїв: {len(data['lyceums'])}")
    print(f"Коледжів: {len(data['colleges'])}")
    print(f"Усього закладів: {len(data['lyceums']) + len(data['colleges'])}")
