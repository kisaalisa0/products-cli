https://github.com/kisaalisa0/products-cli.git

# Products CLI

Консольное Python-приложение для обработки списка товаров в формате JSON.

## Возможности

- Применение скидок.
- Фильтрация товаров по категориям.
- Расчёт налога.
- Последовательная обработка товаров.
- Сохранение результата в JSON.
- Логирование событий приложения.

## Установка и запуск

Создание виртуального окружения:

```bash
python -m venv .venv
```

Установка зависимостей:

```bash
pip install -r requirements.txt
```

Запуск приложения:

```bash
python main.py -i data/input.json -o data/result.json --mode checkout
```

Посмотреть доступные аргументы:

```bash
python main.py --help
```

## Режимы работы

Приложение поддерживает три режима:

- `checkout` — последовательная обработка товаров.
- `discount` — применение скидки.
- `filter` — фильтрация товаров по категории.

## Logging

Для регистрации событий используется стандартный модуль Python `logging`.

Настройка логирования находится в файле:

`src/productscli/logger.py`

Логи выводятся одновременно:
- в консоль;
- в файл `data/app.log`.

Формат сообщений:

```text
[YYYY-MM-DD HH:MM:SS] [LEVEL] message
```

Поддерживаются уровни `DEBUG`, `INFO`, `WARNING` и `ERROR`.

Для подробного вывода используется параметр `--verbose`:

```bash
python main.py -i data/discount.json -o data/output.txt --mode discount --verbose
```

Без `--verbose` в консоль выводятся сообщения уровня INFO и выше. Файл журнала сохраняет сообщения уровня DEBUG и выше.

## Debugging

Для отладки использовалась среда PyCharm Debugger.

В ходе лабораторной работы исследована программа Closure_6 (Shopping Cart), обнаружены и исправлены 7 ошибок:

1. Неверный знак при расчёте скидки.
2. Использование неправильного ключа категории.
3. Неверная формула расчёта налога.
4. Повторное выполнение операций pipeline.
5. Изменяемый аргумент по умолчанию в истории корзины.
6. Некорректное строковое представление корзины.
7. Изменение порядка товаров при обработке.

Подробное описание ошибок, результатов отладки и исправлений находится в `REPORT_DEBUGGING`.

## Profiling

Для анализа производительности использовались инструменты `cProfile` и `timeit`.

Запуск профилировщика:

```bash
python -m cProfile -s cumulative closure_6_debug.py
```

Измерение времени отдельных операций выполнялось с помощью `timeit`.

Результаты измерений и рекомендации по оптимизации находятся в `REPORT_PROFILING`.

## Тестирование

Запуск автоматических тестов:

```bash
python -m pytest
Последняя проверка: **17 тестов пройдены успешно**.
```

## Структура проекта

```text
products-cli/
├── src/
│   └── productscli/
│       ├── analyzers/
│       ├── decorators/
│       ├── factories/
│       ├── pipeline/
│       └── logger.py
├── tests/
├── data/
├── examples/
├── closure_6_debug.py
├── REPORT_DEBUGGING
├── REPORT_PROFILING
├── main.py
├── pyproject.toml
└── README.md
```

## Обработка ошибок

Приложение использует коды завершения:

- `0` — успешное выполнение.
- `1` — ошибка чтения входного файла.
- `2` — ошибка записи результата.
- `3` — ошибка обработки JSON.


python main.py -i data/discount.json -o data/output.txt --mode discount --verbose

python main.py -i data/discount.json -o data/output.txt --mode discount

Get-Content data/app.log -Encoding UTF8 | Select-Object -Last 20

## Демонстрация логирования

**Обычный запуск (в консоли отображаются INFO и выше):**
python main.py -i data/discount.json -o data/output.txt --mode discount
```

**Подробный запуск с параметром `--verbose` (в консоли отображаются DEBUG и выше):**
python main.py -i data/discount.json -o data/output.txt --mode discount --verbose
```

**Просмотр последних записей файла логирования:**
Get-Content data/app.log -Encoding UTF8 | Select-Object -Last 20
```

## Установка и тестирование

Установите зависимости:

```powershell
python -m pip install -r requirements.txt
python -m pip install -e .


Запуск тестов:
python -m pytest tests/ -v


Проверка покрытия:
python -m coverage run --source=productscli -m pytest tests/
python -m coverage report -m


Текущее покрытие тестами: 89% (32 теста).


