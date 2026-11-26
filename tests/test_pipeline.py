
"""Тесты для класса CheckoutPipeline."""

import unittest

from productscli.pipeline import (
    CheckoutPipeline,
    create_discount_applier,
    create_category_filter,
    create_tax_calculator,
)


class TestCheckoutPipeline(unittest.TestCase):

    def setUp(self):
        """Подготавливает товары и операции."""
        self.products = [
            {"name": "Телефон", "price": 50000, "category": "Техника"},
            {"name": "Ноутбук", "price": 100000, "category": "Техника"},
            {"name": "Футболка", "price": 1000, "category": "Одежда"},
        ]

        self.operations = [
            create_category_filter("Техника"),
            create_discount_applier(10),
            create_tax_calculator(0.2),
        ]

        self.checkout = CheckoutPipeline(self.operations)

    def test_pipeline_length(self):
        """Проверяет количество операций."""
        self.assertEqual(len(self.checkout), 3)

    def test_pipeline_process(self):
        """Проверяет последовательную обработку товаров."""
        result = self.checkout.process(self.products)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["price"], 54000)
        self.assertEqual(result[1]["price"], 108000)

    def test_pipeline_iteration(self):
        """Проверяет возможность перебора операций."""
        operations = list(self.checkout)

        self.assertEqual(len(operations), 3)
        self.assertEqual(
            operations[0].__name__,
            "filter_category"
        )


if __name__ == "__main__":
    unittest.main()
