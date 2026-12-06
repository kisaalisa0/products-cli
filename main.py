
"""CLI-запуск конвейера обработки товаров."""

import argparse
import json
import logging
import sys
from pathlib import Path

from productscli.logger import setup_logging

from productscli.pipeline import (
    CheckoutPipeline,
    create_discount_applier,
    create_category_filter,
    create_tax_calculator,
)

logger = logging.getLogger("productscli")

def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Обработка товаров с помощью конвейера."
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument(
        "-m",
        "--mode",
        required=True,
        choices=["discount", "filter", "checkout"],
    )
    parser.add_argument("--discount", type=float, default=10.0)
    parser.add_argument("--tax-rate", type=float, default=0.2)
    parser.add_argument("--category", default="Техника")
    parser.add_argument("-v", "--verbose", action="store_true")

    return parser.parse_args()


def load_data(input_path: Path) -> list[dict]:
    """Загружает товары из JSON-файла."""
    if not input_path.exists():
        raise FileNotFoundError(input_path)

    if not input_path.is_file():
        raise IsADirectoryError(input_path)

    content = input_path.read_text(encoding="utf-8")

    if not content.strip():
        logger.warning("Входной файл пуст.")
        return []

    data = json.loads(content)

    if not isinstance(data, list):
        raise ValueError("Ожидался список товаров.")

    return data


def process_data(
    items: list[dict],
    args: argparse.Namespace,
) -> list[dict]:
    """Создаёт и запускает конвейер обработки товаров."""
    operations = []

    if args.mode == "discount":
        operations.append(create_discount_applier(args.discount))

    elif args.mode == "filter":
        operations.append(create_category_filter(args.category))

    elif args.mode == "checkout":
        operations.extend([
            create_category_filter(args.category),
            create_discount_applier(args.discount),
            create_tax_calculator(args.tax_rate),
        ])

    pipeline = CheckoutPipeline(operations)

    logger.info("Количество операций: %s", len(pipeline))

    return pipeline.process(items)


def save_data(output_path: Path, items: list[dict]) -> None:
    """Сохраняет результат обработки."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(
        json.dumps(items, ensure_ascii=False, indent=4),
        encoding="utf-8",
    )


def main() -> int:
    """Запускает CLI-приложение."""
    args = parse_args()

    setup_logging(args.verbose)


    try:
        items = load_data(Path(args.input))
        result = process_data(items, args)
        save_data(Path(args.output), result)

    except (FileNotFoundError, IsADirectoryError, PermissionError) as error:
        logger.error("Ошибка входного файла: %s", error)
        return 1

    except (json.JSONDecodeError, ValueError, KeyError, TypeError) as error:
        logger.error("Ошибка обработки: %s", error)
        return 3

    except OSError as error:
        logger.error("Ошибка записи файла: %s", error)
        return 2

    logger.info("Обработка успешно завершена.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
