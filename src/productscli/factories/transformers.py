
"""Фабрики функций для преобразования списка товаров."""

from typing import Callable


# Тип функции, которая принимает список товаров и возвращает список товаров.
ProductOperation = Callable[[list[dict]], list[dict]]


def create_discount_applier(percent: float) -> ProductOperation:
    """Создаёт функцию, применяющую скидку в процентах к товарам."""

    def apply_discount(products: list[dict]) -> list[dict]:
        result = []

        for product in products:
            new_product = product.copy()
            new_product["price"] *= 1 - percent / 100
            result.append(new_product)

        return result

    return apply_discount


def create_category_filter(category: str) -> ProductOperation:
    """Создаёт функцию, оставляющую товары выбранной категории."""

    def filter_category(products: list[dict]) -> list[dict]:
        return [
            product.copy()
            for product in products
            if product["category"] == category
        ]

    return filter_category


def create_tax_calculator(rate: float) -> ProductOperation:
    """Создаёт функцию, добавляющую налог к цене каждого товара."""

    def calculate_tax(products: list[dict]) -> list[dict]:
        result = []

        for product in products:
            new_product = product.copy()
            new_product["price"] *= 1 + rate
            result.append(new_product)

        return result

    return calculate_tax


def create_pipeline(operations: list[ProductOperation]) -> ProductOperation:
    """Создаёт функцию, последовательно выполняющую список операций."""

    def process(products: list[dict]) -> list[dict]:
        result = products

        for operation in operations:
            result = operation(result)

        return result

    return process
