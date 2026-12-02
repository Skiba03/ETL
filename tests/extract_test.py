import requests
from bs4 import BeautifulSoup
url = "https://khai.edu/kontakti"
response = requests.get(url, timeout=15)
print("Статус відповіді:", response.status_code)
soup = BeautifulSoup(response.text, "html.parser")
print("Заголовок сторінки:", soup.title.text)
print("\nТекст сторінки:")
print(soup.get_text(strip=True))
