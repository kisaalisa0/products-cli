
"""Тесты для класса ShoppingCart."""

import unittest

from productscli.analyzers import (
    ShoppingCart,
    create_discount_applier,
    create_tax_calculator,
)


class TestShoppingCart(unittest.TestCase):

    def setUp(self):
        """Создаёт тестовую корзину."""
        self.products = [
            {"name": "Телефон", "price": 50000, "category": "Техника"},
            {"name": "Футболка", "price": 1000, "category": "Одежда"},
        ]

        self.cart = ShoppingCart(self.products)

    def test_cart_length(self):
        """Проверяет количество товаров в корзине."""
        self.assertEqual(len(self.cart), 2)

    def test_apply_discount(self):
        """Проверяет применение скидки через корзину."""
        discount = create_discount_applier(10)

        self.cart(discount)

        self.assertEqual(self.products[0]["price"], 45000)

    def test_apply_tax(self):
        """Проверяет применение налога через корзину."""
        tax = create_tax_calculator(0.2)

        self.cart(tax)

        self.assertEqual(self.products[0]["price"], 60000)

    def test_history(self):
        """Проверяет запись операций в историю."""
        discount = create_discount_applier(10)
        tax = create_tax_calculator(0.2)

        self.cart(discount)
        self.cart(tax)

        self.assertEqual(
            self.cart.history(),
            ["apply_discount", "calculate_tax"]
        )

    def test_string_representation(self):
        """Проверяет текстовое представление корзины."""
        self.assertIn("Телефон", str(self.cart))


if __name__ == "__main__":
    unittest.main()
