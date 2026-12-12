"""Граничные случаи для проверки обработки товаров и декораторов."""

import pytest

from productscli.analyzers import ShoppingCart
from productscli.decorators import retry
from productscli.factories import (
    create_discount_applier,
    create_category_filter,
    create_pipeline,
)
from productscli.pipeline import CheckoutPipeline


def test_empty_cart_history():
    cart = ShoppingCart([])
    assert len(cart) == 0
    assert cart.history() == []


def test_zero_discount():
    products = [{"name": "Телефон", "price": 1000, "category": "Техника"}]
    result = create_discount_applier(0)(products)
    assert result[0]["price"] == 1000


def test_category_filter_without_matches():
    products = [{"name": "Телефон", "price": 1000, "category": "Техника"}]
    result = create_category_filter("Одежда")(products)
    assert result == []


def test_empty_factory_pipeline():
    products = [{"name": "Телефон", "price": 1000, "category": "Техника"}]
    result = create_pipeline([])(products)
    assert result == products


def test_empty_checkout_pipeline():
    pipeline = CheckoutPipeline([])
    products = [{"name": "Телефон", "price": 1000, "category": "Техника"}]

    assert len(pipeline) == 0
    assert pipeline.process(products) == products


def test_retry_zero_attempts():
    calls = {"count": 0}

    @retry(times=0)
    def operation():
        calls["count"] += 1

    with pytest.raises(ValueError, match="Количество попыток"):
        operation()

    assert calls["count"] == 0