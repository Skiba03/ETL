import requests
import re
from bs4 import BeautifulSoup


def extract_page(url):
    """
    Отримання HTML-сторінки.
    """
    try:
        response = requests.get(
            url,
            timeout=15,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                              "AppleWebKit/537.36 (KHTML, like Gecko) "
                              "Chrome/157.0.0.0 Safari/537.36"
            }
        )

        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        return soup

    except requests.exceptions.RequestException as error:
        print(f"Помилка отримання сторінки {url}: {error}")
        return None

def decode_cloudflare_email(encoded):
    """
    Розшифрування електронної пошти, захищеної Cloudflare.
    """
    try:
        data = bytes.fromhex(encoded)
        key = data[0]

        email = "".join(
            chr(byte ^ key) for byte in data[1:]
        )

        return email

    except (ValueError, IndexError):
        return None

def normalize_phone(phone):
    """
    Нормалізація українських телефонних номерів.
    """
    phone = re.sub(r"[^\d]", "", phone)

    if len(phone) == 10 and phone.startswith("0"):
        return "+38" + phone

    if len(phone) == 12 and phone.startswith("380"):
        return "+" + phone

    return None

def extract_main_contacts(soup):
    """
    Витягування та обробка контактної інформації
    з HTML-сторінки навчального закладу.
    """

    emails = set()
    phones = set()

    for link in soup.find_all("a", href=True):
        href = link["href"].strip()

        if href.lower().startswith("mailto:"):
            email = href[7:].split("?")[0].strip().lower()

            if email:
                emails.add(email)

        elif href.lower().startswith("tel:"):
            phone = href[4:].strip()
            normalized_phone = normalize_phone(phone)

            if normalized_phone:
                phones.add(normalized_phone)

    page_text = soup.get_text(" ", strip=True)

    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    found_emails = re.findall(email_pattern, page_text)

    for email in found_emails:
        emails.add(email.lower())

    protected_emails = soup.find_all(
        attrs={"data-cfemail": True}
    )

    for element in protected_emails:
        encoded_email = element.get("data-cfemail")
        email = decode_cloudflare_email(encoded_email)

        if email:
            emails.add(email.lower())

    return {
        "emails": sorted(emails),
        "phones": sorted(phones)
    }


if __name__ == "__main__":

    url = "https://khai.edu/kontakti"

    print("Початок збору контактної інформації ХАІ...")

    page = extract_page(url)

    if page:
        contacts = extract_main_contacts(page)

        print("\nОсновні контакти ХАІ")
        print("-" * 40)

        print("Електронна пошта:")

        if contacts["emails"]:
            for email in contacts["emails"]:
                print(email)
        else:
            print("Не знайдено")

        print("\nТелефони:")

        if contacts["phones"]:
            for phone in contacts["phones"]:
                print(phone)
        else:
            print("Не знайдено")

        print("\nЗбір контактної інформації завершено.")

def extract_address(soup):
    address_element = soup.select_one(".info-item-adress")

    if address_element:
        address = address_element.get_text(" ", strip=True)
        address = address.replace("Адреса:", "").strip()
        return address

    return None