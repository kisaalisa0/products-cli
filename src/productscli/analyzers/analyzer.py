"""Класс корзины товаров и функции для изменения её содержимого."""

from typing import Callable


ProductOperation = Callable[[list[dict]], list[dict]]


def create_discount_applier(percent: float) -> ProductOperation:
    """Создаёт функцию, применяющую скидку к товарам."""
    def apply_discount(products: list[dict]) -> list[dict]:
        for product in products:
            product["price"] *= 1 - percent / 100
        return products

    return apply_discount


def create_tax_calculator(rate: float) -> ProductOperation:
    """Создаёт функцию, добавляющую налог к стоимости товаров."""
    def calculate_tax(products: list[dict]) -> list[dict]:
        for product in products:
            product["price"] *= 1 + rate
        return products

    return calculate_tax


class ShoppingCart:
    """Корзина товаров с возможностью применять операции."""

    def __init__(self, items: list[dict]) -> None:
        """Инициализирует корзину и пустую историю операций."""
        self._items = items
        self._history: list[str] = []

    def __call__(self, operation: ProductOperation) -> list[dict]:
        """Применяет операцию к товарам и записывает её название."""
        self._items = operation(self._items)
        self._history.append(operation.__name__)
        return self._items

    def __len__(self) -> int:
        """Возвращает количество товаров в корзине."""
        return len(self._items)

    def __str__(self) -> str:
        """Возвращает текстовое представление первых трёх товаров."""
        return str(self._items[:3])

    def history(self) -> list[str]:
        """Возвращает историю выполненных операций."""
        return self._history.copy()