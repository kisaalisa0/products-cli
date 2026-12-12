"""Тесты для класса ShoppingCart."""

import pytest

from productscli.analyzers import (
    ShoppingCart,
    create_discount_applier,
    create_tax_calculator,
)


@pytest.fixture
def products():
    """Создаёт список тестовых товаров."""
    return [
        {"name": "Телефон", "price": 50000, "category": "Техника"},
        {"name": "Футболка", "price": 1000, "category": "Одежда"},
    ]


@pytest.fixture
def cart(products):
    """Создаёт тестовую корзину."""
    return ShoppingCart(products)


def test_cart_length(cart):
    assert len(cart) == 2


@pytest.mark.parametrize(
    ("discount", "expected"),
    [(10, 45000), (20, 40000), (0, 50000)],
)
def test_apply_discount(products, cart, discount, expected):
    cart(create_discount_applier(discount))
    assert products[0]["price"] == expected


@pytest.mark.parametrize(
    ("rate", "expected"),
    [(0.2, 60000), (0.1, 55000), (0, 50000)],
)
def test_apply_tax(products, cart, rate, expected):
    cart(create_tax_calculator(rate))
    assert products[0]["price"] == pytest.approx(expected)


def test_history(cart):
    cart(create_discount_applier(10))
    cart(create_tax_calculator(0.2))
    assert cart.history() == ["apply_discount", "calculate_tax"]


def test_string_representation(cart):
    assert "Телефон" in str(cart)


def test_empty_cart():
    empty = ShoppingCart([])
    assert len(empty) == 0
    assert "[]" in str(empty)
