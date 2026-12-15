# Lab 6: UI-тестирование Simple Calculator с Page Object Model

## Описание
Автоматизированное UI-тестирование веб-калькулятора с использованием Selenium WebDriver и паттерна Page Object Model.

## Структура проекта
```
Lab_6/
├── pages/
│   ├── __init__.py
│   └── calculator_page.py    # Page Object для калькулятора
└── tests/
    ├── __init__.py
    └── test_calculator.py     # UI-тесты (8 тестов)
```

## Установка

### 1. Установить зависимости
```bash
pip install -r requirements.txt
```

### 2. Установить ChromeDriver
**Windows:**
```bash
# Скачать с https://chromedriver.chromium.org/
# Добавить в PATH или положить в папку проекта
```

**Или установить через webdriver-manager:**
```bash
pip install webdriver-manager
```

И изменить в `test_calculator.py`:
```python
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
```

## Запуск тестов
```bash
python -m unittest discover -s tests -v
```

## Page Object Model
`CalculatorPage` инкапсулирует:
- Локаторы элементов (приватные переменные)
- Методы взаимодействия с UI
- Бизнес-логику калькулятора

## Тесты
- `test_addition` - сложение (5 + 3 = 8)
- `test_subtraction` - вычитание (10 - 4 = 6)
- `test_multiplication` - умножение (7 * 6 = 42)
- `test_division` - деление (20 / 4 = 5)
- `test_modulo` - остаток от деления (10 % 3 = 1)
- `test_addition_negative_numbers` - отрицательные числа
- `test_multiplication_by_zero` - умножение на 0
- `test_division_by_zero` - деление на 0

## URL
https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/
