"""Главный модуль CLI-приложения для обработки товаров."""

import argparse
import json
import logging
import sys

from pathlib import Path

from productscli import (
    create_discount_applier,
    create_category_filter,
    create_tax_calculator,
    ShoppingCart,
    CheckoutPipeline,
    __version__,
)

def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Программа для обработки списка товаров."
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Путь к входному JSON-файлу."
    )

    parser.add_argument(
        "-o", "--output",
        required=True,
        help="Путь к выходному JSON-файлу."
    )

    parser.add_argument(
        "-m", "--mode",
        required=True,
        choices=["discount", "filter", "checkout"],
        help="Режим обработки товаров."
    )

    parser.add_argument(
        "--discount",
        type=float,
        default=10.0,
        help="Размер скидки в процентах."
    )

    parser.add_argument(
        "--tax-rate",
        type=float,
        default=0.2,
        help="Ставка налога (например, 0.2 означает 20%%)."
    )

    parser.add_argument(
        "--category",
        default="Техника",
        help="Категория товаров для фильтрации."
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробный вывод."
    )

    return parser.parse_args()

def load_data(input_path: Path) -> list[dict]:
    """Загружает список товаров из JSON-файла."""
    try:
        if not input_path.exists():
            raise FileNotFoundError

        if not input_path.is_file():
            raise IsADirectoryError

        content = input_path.read_text(encoding="utf-8")

        if not content.strip():
            logging.warning("Входной файл пуст.")
            return []

        data = json.loads(content)

        if not isinstance(data, list):
            raise json.JSONDecodeError(
                "Ожидался список товаров.",
                content,
                0
            )

        logging.info("Загружено товаров: %s", len(data))
        return data

    except (FileNotFoundError, IsADirectoryError, PermissionError) as error:
        logging.error("Ошибка доступа к входному файлу: %s", error)
        raise

    except json.JSONDecodeError as error:
        logging.error("Некорректный JSON: %s", error)
        raise


def setup_logging(verbose: bool = False) -> None:
    """Настраивает запись сообщений в файл журнала."""
    log_path = Path(__file__).parent / "data" / "app.log"

    log_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.FileHandler(
                log_path,
                mode="a",
                encoding="utf-8"
            )
        ],
        force=True
    )

def process_data(
    items: list[dict],
    args: argparse.Namespace
) -> list[dict]:
    """Обрабатывает товары в соответствии с выбранным режимом."""

    if args.mode == "discount":
        operations = [
            create_discount_applier(args.discount)
        ]

    elif args.mode == "filter":
        operations = [
            create_category_filter(args.category)
        ]

    elif args.mode == "checkout":
        operations = [
            create_category_filter(args.category),
            create_discount_applier(args.discount),
            create_tax_calculator(args.tax_rate),
        ]

    else:
        raise ValueError(f"Неизвестный режим: {args.mode}")

    pipeline = CheckoutPipeline(operations)

    logging.info("Выбран режим: %s", args.mode)
    logging.info("Товаров до обработки: %s", len(items))

    result = pipeline.process(items)

    logging.info("Товаров после обработки: %s", len(result))

    return result

def save_data(output_path: Path, items: list[dict]) -> None:
    """Сохраняет обработанные товары в JSON-файл."""
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)

        output_path.write_text(
            json.dumps(
                items,
                ensure_ascii=False,
                indent=4
            ),
            encoding="utf-8"
        )

        logging.info("Результат сохранён: %s", output_path)

    except OSError as error:
        logging.error("Не удалось записать файл: %s", error)
        raise

def main() -> int:
    """Запускает CLI-приложение."""
    args = parse_args()

    setup_logging(args.verbose)

    logging.info("Запуск приложения products-cli версии %s", __version__)
    logging.info("Аргументы командной строки: %s", args)

    input_path = Path(args.input)
    output_path = Path(args.output)

    try:
        logging.info("Начинаем загрузку данных.")
        items = load_data(input_path)

    except (FileNotFoundError, IsADirectoryError, PermissionError):
        return 1

    except json.JSONDecodeError:
        return 3

    try:
        result = process_data(items, args)
        save_data(output_path, result)

    except OSError:
        return 2

    except (ValueError, KeyError, TypeError) as error:
        logging.error("Ошибка обработки данных: %s", error)
        return 3

    logging.info("Работа приложения успешно завершена.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
