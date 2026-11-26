
"""Декораторы для логирования, подсчёта и повторения вызовов функций."""

from functools import wraps
from typing import Any, Callable


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Выводит имя функции, её аргументы и результат вызова."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Вызов функции: {func.__name__}")
        print(f"Аргументы: args={args}, kwargs={kwargs}")

        result = func(*args, **kwargs)

        print(f"Результат: {result}")

        return result

    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Подсчитывает количество вызовов декорированной функции."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0

    return wrapper


def retry(times: int = 3) -> Callable:
    """Создаёт декоратор, повторяющий вызов функции при исключении."""

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_error = None

            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    last_error = error

            if last_error is not None:
                raise last_error

            raise ValueError("Количество попыток должно быть больше нуля")

        return wrapper

    return decorator
