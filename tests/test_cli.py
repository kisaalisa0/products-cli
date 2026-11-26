"""Тесты для функций CLI-приложения."""

import json
import tempfile
import unittest

from pathlib import Path

from main import load_data


class TestLoadData(unittest.TestCase):
    """Проверяет загрузку товаров из JSON."""

    def test_load_valid_json(self):
        """Проверяет чтение корректного JSON."""
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "input.json"

            path.write_text(
                json.dumps(
                    [{"name": "Телефон", "price": 50000}],
                    ensure_ascii=False
                ),
                encoding="utf-8"
            )

            result = load_data(path)

            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["name"], "Телефон")

    def test_load_empty_file(self):
        """Проверяет обработку пустого файла."""
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "empty.json"
            path.write_text("", encoding="utf-8")

            result = load_data(path)

            self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()