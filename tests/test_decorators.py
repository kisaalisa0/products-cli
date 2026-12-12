"""Тесты для декораторов."""

import pytest

from productscli.decorators import log_calls, count_calls, retry


def test_log_calls():
    @log_calls
    def add(a, b):
        return a + b

    assert add(2, 3) == 5


def test_count_calls():
    @count_calls
    def greet():
        return "Привет!"

    greet()
    greet()
    greet()

    assert greet.call_count == 3


def test_retry_success():
    attempts = {"count": 0}

    @retry(times=3)
    def unstable_function():
        attempts["count"] += 1
        if attempts["count"] < 2:
            raise ValueError("Временная ошибка")
        return "Успех"

    assert unstable_function() == "Успех"
    assert attempts["count"] == 2


def test_retry_failure():
    attempts = {"count": 0}

    @retry(times=2)
    def failing_function():
        attempts["count"] += 1
        raise ValueError("Ошибка")

    with pytest.raises(ValueError, match="Ошибка"):
        failing_function()

    assert attempts["count"] == 2


@pytest.mark.parametrize("times", [1, 2, 3])
def test_retry_attempt_count(times):
    attempts = {"count": 0}

    @retry(times=times)
    def failing_function():
        attempts["count"] += 1
        raise ValueError("Ошибка")

    with pytest.raises(ValueError):
        failing_function()

    assert attempts["count"] == times

