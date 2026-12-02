from selenium import webdriver
from selenium.webdriver.chrome.options import Options
options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)
try:
    driver.get("https://khai.edu/kontakti")
    print("Заголовок сторінки:", driver.title)
    print("Адрес сторінки:", driver.current_url)
finally:
    driver.quit()