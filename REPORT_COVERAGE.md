# Отчёт о покрытии тестами

## Результаты тестирования

- Всего тестов: 26
- Успешно пройдено: 26
- Покрытие кода: 89%
- Минимальное требование: 70%
- Инструменты: pytest, coverage

## Установка инструментов

```powershell
.\.venv\Scripts\python.exe -m pip install pytest coverage


Установка проекта
.\.venv\Scripts\python.exe -m pip install -e .


Запуск всех тестов
.\.venv\Scripts\python.exe -m pytest tests/ -v


Запуск отдельных наборов тестов
.\.venv\Scripts\python.exe -m pytest tests/test_analyzers.py -v
.\.venv\Scripts\python.exe -m pytest tests/test_decorators.py -v
.\.venv\Scripts\python.exe -m pytest tests/test_factories.py -v
.\.venv\Scripts\python.exe -m pytest tests/test_pipeline.py -v
.\.venv\Scripts\python.exe -m pytest tests/test_cli.py -v


Проверка покрытия
Запуск тестов с измерением покрытия:
.\.venv\Scripts\python.exe -m coverage run --source=productscli -m pytest tests/


Просмотр отчёта:
.\.venv\Scripts\python.exe -m coverage report -m


Повторный запуск измерения покрытия:
.\.venv\Scripts\python.exe -m coverage erase
.\.venv\Scripts\python.exe -m coverage run --source=productscli -m pytest tests/
.\.venv\Scripts\python.exe -m coverage report -m


Вывод
Все 26 тестов успешно пройдены.
Покрытие кода составляет 89%, что превышает установленное
минимальное требование в 70%.
'@ | Set-Content -Encoding UTF8 REPORT_COVERAGE.md