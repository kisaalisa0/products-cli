"""Пакет для обработки товаров и оформления заказов."""

from .factories import (
    create_discount_applier,
    create_category_filter,
    create_tax_calculator,
    create_pipeline,
)

from .decorators import (
    log_calls,
    count_calls,
    retry,
)

from .analyzers import ShoppingCart
from .pipeline import CheckoutPipeline

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "create_discount_applier",
    "create_category_filter",
    "create_tax_calculator",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "retry",
    "ShoppingCart",
    "CheckoutPipeline",
]