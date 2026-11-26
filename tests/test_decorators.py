
"""Тесты для декораторов."""

import unittest

from productscli.decorators import (
    log_calls,
    count_calls,
    retry,
)


class TestDecorators(unittest.TestCase):

    def test_log_calls(self):
        """Проверяет работу декоратора логирования."""
        @log_calls
        def add(a, b):
            return a + b

        result = add(2, 3)

        self.assertEqual(result, 5)

    def test_count_calls(self):
        """Проверяет подсчёт вызовов функции."""
        @count_calls
        def greet():
            return "Привет!"

        greet()
        greet()
        greet()

        self.assertEqual(greet.call_count, 3)

    def test_retry_success(self):
        """Проверяет повторный вызов функции."""
        attempts = {"count": 0}

        @retry(times=3)
        def unstable_function():
            attempts["count"] += 1

            if attempts["count"] < 2:
                raise ValueError("Временная ошибка")

            return "Успех"

        result = unstable_function()

        self.assertEqual(result, "Успех")
        self.assertEqual(attempts["count"], 2)


if __name__ == "__main__":
    unittest.main()
