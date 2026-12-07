from etl.extract import extract_all
from etl.transform import transform_all
from etl.validate import validate_all
from etl.logger import setup_logger
from database.load import load_institutions

def main():
    logger = setup_logger()

    print("=" * 50)
    print("ЗАПУСК ETL-КОНВЕЄРА")
    print("=" * 50)

    logger.info("Запуск ETL-конвеєра")

    try:
        print("\n[1/4] Отримання даних з ЄДЕБО...")
        logger.info("Початок етапу Extract")

        data = extract_all()

        print(f"Ліцеїв отримано: {len(data['lyceums'])}")
        print(f"Коледжів отримано: {len(data['colleges'])}")

        logger.info(
            "Extract завершено: отримано %s ліцеїв та %s коледжів",
            len(data["lyceums"]),
            len(data["colleges"])
        )

        print("\n[2/4] Трансформація даних...")
        logger.info("Початок етапу Transform")

        institutions = transform_all(data)

        print(f"Оброблено записів: {len(institutions)}")
        logger.info(
            "Transform завершено: оброблено %s записів",
            len(institutions)
        )

        print("\n[3/4] Верифікація даних...")
        logger.info("Початок етапу Validate")

        valid, invalid = validate_all(institutions)

        print(f"Коректних записів: {len(valid)}")
        print(f"Записів з помилками: {len(invalid)}")

        logger.info(
            "Validate завершено: коректних %s, з помилками %s",
            len(valid),
            len(invalid)
        )

        print("\n[4/4] Завантаження до PostgreSQL...")
        logger.info("Початок етапу Load")

        if valid:
            loaded = load_institutions(valid)
            print(f"Завантажено записів: {loaded}")

            logger.info(
                "Load завершено: завантажено %s записів",
                loaded
            )
        else:
            loaded = 0
            print("Немає записів для завантаження.")
            logger.warning("Немає коректних записів для завантаження")

        print("\n" + "=" * 50)
        print("ETL-КОНВЕЄР УСПІШНО ЗАВЕРШЕНО")
        print("=" * 50)

        print(f"Усього отримано: {len(institutions)}")
        print(f"Успішно перевірено: {len(valid)}")
        print(f"Завантажено до бази даних: {loaded}")

        logger.info("ETL-конвеєр успішно завершено")

    except Exception:
        logger.exception("Помилка під час виконання ETL-конвеєра")
        print("\nПОМИЛКА ПІД ЧАС ВИКОНАННЯ ETL-КОНВЕЄРА")
        raise


if __name__ == "__main__":
    main()
