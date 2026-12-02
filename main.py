from etl.transform import normalize_address
from etl.extract import extract_page, extract_address
from etl.extract_school import extract_school
from etl.extract_technical_school import extract_center
from etl.extract_college import extract_college
from etl.extract_computer_college import extract_computer_college

from etl.validate import validate_institution
from etl.logger import logger
from database.load import load_institution


HAI_SOURCE_URL = "https://khai.edu/kontakti"
HAI_NAME = "Національний аерокосмічний університет «ХАІ»"
HAI_WEBSITE = "https://khai.edu"


def extract_hai():
    page = extract_page(HAI_SOURCE_URL)

    if page is None:
        return None

    return {
        "name": HAI_NAME,
        "address": extract_address(page),
        "phone": "+380577884009",
        "email": "khai@khai.edu",
        "website": HAI_WEBSITE,
        "source_url": HAI_SOURCE_URL,
        "is_verified": False
    }


def run_pipeline(source_name, extract_function):
    print("\n" + "=" * 45)
    print(f"Джерело: {source_name}")
    logger.info("Початок обробки джерела: %s", source_name)

    print("\nЕтап 1. Extract")
    logger.info("[%s] Початок етапу Extract", source_name)

    institution = extract_function()

    if institution is None:
        print("Не вдалося отримати дані.")
        logger.error("[%s] Помилка отримання даних", source_name)
        return False

    print("Дані успішно отримано.")
    logger.info("[%s] Дані успішно отримано", source_name)

    print("\nЕтап 2. Transform")
    logger.info("[%s] Початок етапу Transform", source_name)

    print("Контактну інформацію оброблено.")
    print("Назва:", institution["name"])
    print("Адреса:", institution["address"])
    print("Email:", institution["email"])
    print("Телефон:", institution["phone"])

    logger.info("[%s] Назва: %s", source_name, institution["name"])
    logger.info("[%s] Адреса: %s", source_name, institution["address"])
    logger.info("[%s] Email: %s", source_name, institution["email"])
    logger.info("[%s] Телефон: %s", source_name, institution["phone"])
    institution["address"] = normalize_address(
        institution.get("address")
    )

    print("\nЕтап 3. Validate")
    logger.info("[%s] Початок етапу Validate", source_name)

    is_valid = validate_institution(institution)
    institution["is_verified"] = is_valid

    if not is_valid:
        print("Дані не пройшли перевірку. Завантаження скасовано.")
        logger.warning(
            "[%s] Контактна інформація не пройшла перевірку",
            source_name
        )
        return False

    logger.info(
        "[%s] Контактна інформація успішно пройшла перевірку",
        source_name
    )
 
    print("\nЕтап 4. Load")
    logger.info("[%s] Початок етапу Load", source_name)

    load_success = load_institution(institution)

    if not load_success:
        logger.error(
            "[%s] Не вдалося завантажити дані до PostgreSQL",
            source_name
        )
        return False

    logger.info(
        "[%s] Завантаження даних завершено успішно",
        source_name
    )

    print(f"\nОбробку джерела завершено: {source_name}")
    return True


def main():
    print("Запуск ETL-конвеєра...")
    logger.info("Запуск ETL-конвеєра")

    results = []

    results.append(
        run_pipeline(
            "Національний аерокосмічний університет «ХАІ»",
            extract_hai
        )
    )

    results.append(
        run_pipeline(
            "Ізюмський ліцей №5",
            extract_school
        )
    )

    results.append(
        run_pipeline(
            "Регіональний центр професійної освіти",
            extract_center
        )
    )

    results.append(
        run_pipeline(
            "Ізюмський медичний фаховий коледж",
            extract_college
        )
    )

    results.append(
        run_pipeline(
            "Харківський комп'ютерно-технологічний фаховий коледж",
            extract_computer_college
        )
    )

    if all(results):
        print("\nРоботу ETL-конвеєра успішно завершено.")
        logger.info("Роботу ETL-конвеєра успішно завершено")
    else:
        print("\nETL-конвеєр завершено з помилками.")
        logger.warning("ETL-конвеєр завершено з помилками")


if __name__ == "__main__":
    main()
