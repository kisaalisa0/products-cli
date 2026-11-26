"""Инструменты для последовательной обработки товаров."""

from .processor import (
    CheckoutPipeline,
    create_discount_applier,
    create_category_filter,
    create_tax_calculator,
)

__all__ = [
    "CheckoutPipeline",
    "create_discount_applier",
    "create_category_filter",
    "create_tax_calculator",
]