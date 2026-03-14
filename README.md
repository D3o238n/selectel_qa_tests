# Автотесты для selectel.ru

Автоматизированные тесты для сайта [selectel.ru](https://selectel.ru) и страницы регистрации [my.selectel.ru/registration](https://my.selectel.ru/registration).

## Что проверяется

### Главная страница (selectel.ru)
| # | Тест | Описание |
|---|------|----------|
| 1 | `test_page_loads_successfully` | Страница возвращает HTTP 200 |
| 2 | `test_page_title_contains_selectel` | Заголовок вкладки содержит «Selectel» |
| 3 | `test_logo_is_visible` | Логотип отображается |
| 4 | `test_main_navigation_links_present` | В шапке есть навигационные ссылки |
| 5 | `test_control_panel_button_present` | Кнопка «В панель управления» видима |
| 6 | `test_control_panel_button_href` | Кнопка ведёт на my.selectel.ru |

### Страница регистрации (my.selectel.ru/registration)
| # | Тест | Описание |
|---|------|----------|
| 7 | `test_registration_page_loads` | Страница регистрации открывается (HTTP 200) |
| 8 | `test_email_field_present` | Поле email присутствует и видимо |
| 9 | `test_password_field_present` | Поле пароля присутствует и видимо |
| 10 | `test_submit_button_present` | Кнопка «Создать аккаунт» видима |
| 11 | `test_empty_form_submission_blocked` | Пустая форма не проходит дальше |
| 12 | `test_invalid_email_shows_error` | Невалидный email вызывает ошибку валидации |
| 13 | `test_password_toggle_visibility` | Кнопка показать/скрыть пароль работает |
| 14 | `test_generate_password_button_works` | Кнопка «Сгенерировать» заполняет поле пароля |
| 15 | `test_login_link_present` | Ссылка «Войти» присутствует |
| 16 | `test_case_insensitive_email_bug` | Документирует дефект с регистром домена в email |

## Инструменты

- **Python 3.8+**
- **pytest** — фреймворк для запуска тестов
- **playwright** — библиотека для управления браузером
- **pytest-playwright** — интеграция Playwright с pytest

## Установка и запуск

### 1. Установи зависимости

```bash
pip install pytest playwright pytest-playwright
playwright install chromium
```

### 2. Запусти все тесты

```bash
pytest tests/ -v
```

### 3. Запустить только тесты главной страницы

```bash
pytest tests/ -v -k "TestMainPage"
```

### 4. Запустить только тесты регистрации

```bash
pytest tests/ -v -k "TestRegistrationPage"
```

### 5. Запустить с видимым браузером (не headless)

```bash
pytest tests/ -v --headed
```

### 6. Замедлить выполнение (удобно для просмотра)

```bash
pytest tests/ -v --headed --slowmo=500
```

## Структура проекта

```
selectel_tests/
├── tests/
│   ├── conftest.py        # конфигурация pytest (см. ниже)
│   └── test_selectel.py   # тест-файл
└── README.md
```

## Зачем нужен conftest.py

`conftest.py` — специальный файл pytest, который служит точкой входа для общих настроек и **fixtures** (переиспользуемых заготовок для тестов). pytest автоматически находит и загружает его перед запуском тестов.

В данном проекте файл существует, но пустой — потому что `pytest-playwright` уже предоставляет встроенную fixture `page`, которая автоматически создаёт браузер и страницу для каждого теста. Если бы мы захотели, например, чтобы браузер открывался один раз на все тесты (а не пересоздавался каждый раз) — это настраивалось бы именно в `conftest.py`.

## Найденные дефекты (задокументированы в тестах)

- **`test_case_insensitive_email_bug`** — email вида `user@Example.com` (заглавная в домене) отклоняется системой, хотя по стандарту RFC 5321 доменная часть нечувствительна к регистру. Тест помечен `xfail` — ожидаемый сбой.
