from database.load import load_institution


institution = {
    "name": "Національний аерокосмічний університет «ХАІ»",
    "address": None,
    "phone": "+380577884009",
    "email": "khai@khai.edu",
    "website": "https://khai.edu",
    "source_url": "https://khai.edu/kontakti",
    "is_verified": False
}

load_institution(institution)
