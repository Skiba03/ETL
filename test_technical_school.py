import requests
from bs4 import BeautifulSoup

URL = "https://registry.edbo.gov.ua/university/1922"

response = requests.get(
    URL,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=20
)

print("Статус:", response.status_code)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

print("\nСтруктура HTML біля контактних полів:")

for row in soup.find_all("tr"):
    title = row.find("td", class_="institution-title-cell")
    value = row.find("td", class_="institution-cell")

    if title and value:
        print(
            title.get_text(" ", strip=True),
            "->",
            value.get_text(" ", strip=True)
        )
