
import functools
from typing import Callable, List, Dict, Any

Item = Dict[str, Any]
Operation = Callable[[List[Item]], List[Item]]


def create_discount_applier(percent: float) -> Operation:
    def discount_applier(items: List[Item]) -> List[Item]:
        result = []
        for item in items:
            new_item = dict(item)
            new_item['price'] = item['price'] * (1 - percent / 100)
            result.append(new_item)
        return result

    discount_applier.__name__ = f"discount_applier({percent}%)"
    return discount_applier


def create_category_filter(category: str) -> Operation:
    def category_filter(items: List[Item]) -> List[Item]:
        return [item for item in items if item.get('category', '') == category]

    category_filter.__name__ = f"category_filter('{category}')"
    return category_filter


def create_tax_calculator(rate: float) -> Operation:
    def tax_calculator(items: List[Item]) -> List[Item]:
        result = []
        for item in items:
            new_item = dict(item)
            new_item['price'] = item['price'] * (1 + rate)
            result.append(new_item)
        return result

    tax_calculator.__name__ = f"tax_calculator(rate={rate})"
    return tax_calculator


def create_pipeline(operations: List[Operation]) -> Operation:
    def pipeline(items: List[Item]) -> List[Item]:
        result = items
        for op in operations:
            result = op(result)
        return result

    pipeline.__name__ = "pipeline"
    return pipeline


def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__}(args={args}, kwargs={kwargs}) -> {result}")
        return result
    return wrapper


def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"[RETRY] Попытка {attempt + 1}/{times} не удалась: {e}")
            raise last_exception
        return wrapper
    return decorator


class ShoppingCart:
    def __init__(self, items: List[Item], history: List[str] = None):
        self._items = list(items)
        self._history = history if history is not None else []

    def __call__(self, operation):
        self._items = operation(self._items)
        name = getattr(operation, '__name__', str(operation))
        self._history.append(name)

    def __len__(self):
        return len(self._items)

    def __str__(self):
        return ", ".join(
            item.get("name", "Без названия")
            for item in self._items[:3]
        )

    def history(self):
        return list(self._history)

    @property
    def items(self):
        return list(self._items)


class CheckoutPipeline:
    def __init__(self, operations: List[Operation]):
        self._operations = list(operations)

    def process(self, items: List[Item]) -> List[Item]:
        current = list(items)
        for op in self._operations:
            name = getattr(op, '__name__', str(op))
            current = op(current)
            print(f"[{name}] товаров: {len(current)}")
        print(f"[FINAL] Итоговый результат: {len(current)} товаров")
        return current


ITEMS = [
    {"name": "Ноутбук", "category": "электроника", "price": 1000.0},
    {"name": "Мышка", "category": "электроника", "price": 50.0},
    {"name": "Книга", "category": "канцелярия", "price": 20.0},
    {"name": "Ручка", "category": "канцелярия", "price": 5.0},
    {"name": "Монитор", "category": "электроника", "price": 300.0},
]

if __name__ == "__main__":
    discount = create_discount_applier(20)
    test_items = [{"name": "Тестовый товар", "price": 100.0}]
    result = discount(test_items)
    print(result)

    category_filter = create_category_filter("электроника")
    filtered_items = category_filter(ITEMS)
    print(filtered_items)

    tax_calculator = create_tax_calculator(0.20)
    test_items = [{"name": "Тестовый товар", "price": 100.0}]
    taxed_items = tax_calculator(test_items)
    print("Результат расчёта налога:", taxed_items)

    test_pipeline = create_pipeline([
        create_discount_applier(10),
        create_tax_calculator(0.20)
    ])

    test_items = [{"name": "Тестовый товар", "price": 100.0}]
    pipeline_result = test_pipeline(test_items)
    print("Результат конвейера:", pipeline_result)

    cart1 = ShoppingCart(ITEMS)
    cart2 = ShoppingCart(ITEMS)

    cart1(lambda items: items)

    print("История первой корзины:", cart1.history())
    print("История второй корзины:", cart2.history())

    cart = ShoppingCart(ITEMS)
    print("Содержимое корзины:", str(cart))

    checkout = CheckoutPipeline([])
    checkout_result = checkout.process(ITEMS)
    print(
        "Порядок товаров:",
        [item["name"] for item in checkout_result]
    )
