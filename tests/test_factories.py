
"""Тесты для фабрик функций."""

import unittest

from productscli.factories import (
    create_discount_applier,
    create_category_filter,
    create_tax_calculator,
    create_pipeline,
)


class TestFactories(unittest.TestCase):

    def setUp(self):
        """Подготавливает тестовые товары."""
        self.products = [
            {"name": "Телефон", "price": 50000, "category": "Техника"},
            {"name": "Ноутбук", "price": 100000, "category": "Техника"},
            {"name": "Футболка", "price": 1000, "category": "Одежда"},
        ]

    def test_discount(self):
        """Проверяет применение скидки 10%."""
        discount = create_discount_applier(10)
        result = discount(self.products)

        self.assertEqual(result[0]["price"], 45000)
        self.assertEqual(result[1]["price"], 90000)

    def test_category_filter(self):
        """Проверяет фильтрацию товаров по категории."""
        filter_tech = create_category_filter("Техника")
        result = filter_tech(self.products)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["name"], "Телефон")

    def test_tax(self):
        """Проверяет добавление налога 20%."""
        tax = create_tax_calculator(0.2)
        result = tax(self.products)

        self.assertEqual(result[0]["price"], 60000)
        self.assertEqual(result[2]["price"], 1200)

    def test_pipeline(self):
        """Проверяет последовательное выполнение операций."""
        operations = [
            create_discount_applier(10),
            create_tax_calculator(0.2),
        ]

        pipeline = create_pipeline(operations)
        result = pipeline(self.products)

        self.assertEqual(result[0]["price"], 54000)


if __name__ == "__main__":
    unittest.main()
