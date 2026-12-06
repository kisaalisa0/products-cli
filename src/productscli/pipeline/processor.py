"""Конвейер последовательной обработки товаров."""

from typing import Callable

import logging

logger = logging.getLogger("productscli")


ProductOperation = Callable[[list[dict]], list[dict]]


def create_discount_applier(percent: float) -> ProductOperation:
    """Создаёт функцию для применения скидки к товарам."""
    def apply_discount(items: list[dict]) -> list[dict]:
        for item in items:
            item["price"] = item["price"] * (1 - percent / 100)
        return items

    return apply_discount


def create_category_filter(category: str) -> ProductOperation:
    """Создаёт функцию фильтрации товаров по категории."""
    def filter_category(items: list[dict]) -> list[dict]:
        result = []
        for item in items:
            if item["category"] == category:
                result.append(item)
        return result

    return filter_category


def create_tax_calculator(rate: float) -> ProductOperation:
    """Создаёт функцию добавления налога к товарам."""
    def calculate_tax(items: list[dict]) -> list[dict]:
        for item in items:
            item["price"] = item["price"] * (1 + rate)
        return items

    return calculate_tax


class CheckoutPipeline:
    """Конвейер для последовательного оформления заказа."""

    def __init__(self, operations: list[ProductOperation]) -> None:
        """Сохраняет список операций обработки."""
        self._operations = list(operations)

    def process(self, items: list[dict]) -> list[dict]:
        """Последовательно применяет операции к товарам."""
        current = items

        for operation in self._operations:
            current = operation(current)
            logger.info("Операция: %s", operation.__name__)
            logger.debug("Результат: %s", current)

        return current

    def __len__(self) -> int:
        """Возвращает количество операций в конвейере."""
        return len(self._operations)

    def __iter__(self):
        """Возвращает итератор по операциям конвейера."""
        return iter(self._operations)