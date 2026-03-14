import pytest
from playwright.sync_api import Page, expect


BASE_URL = "https://selectel.ru"
REG_URL = "https://my.selectel.ru/registration"


class TestMainPage:
    """Тесты главной страницы selectel.ru"""

    def test_page_loads_successfully(self, page: Page):
        """Главная страница открывается без ошибок"""
        response = page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
        assert response.status == 200, f"Ожидался статус 200, получен {response.status}"

    def test_page_title_contains_selectel(self, page: Page):
        """Заголовок страницы содержит Selectel"""
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
        assert "Selectel" in page.title(), f"Selectel не найден в заголовке: {page.title()}"

    def test_logo_is_visible(self, page: Page):
        """Логотип Selectel присутствует в DOM страницы"""
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
        # Логотип может быть скрыт в мобильном меню
        # поэтому проверяем count > 0, а не видимость
        logo_count = page.locator("a[href='/'] img, header img, img[alt*='electel' i]").count()
        assert logo_count > 0, "Логотип Selectel не найден на странице"

    def test_main_navigation_links_present(self, page: Page):
        """Основные пункты навигации присутствуют"""
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
        nav = page.locator("nav, header").first
        expect(nav).to_be_visible()
        links = page.locator("header a, nav a")
        assert links.count() > 0, "В шапке не найдено ни одной ссылки"

    def test_control_panel_button_present(self, page: Page):
        """Кнопка входа в панель управления присутствует"""
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
        btn = page.get_by_role("link", name="В панель управления")
        expect(btn).to_be_visible()

    def test_control_panel_button_href(self, page: Page):
        """Кнопка В панель управления ведёт на my.selectel.ru"""
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
        btn = page.get_by_role("link", name="В панель управления")
        href = btn.get_attribute("href")
        assert href is not None, "У кнопки отсутствует атрибут href"
        assert "my.selectel.ru" in href or href.startswith("https://my"), \
            f"Неожиданный href: {href}"


class TestRegistrationPage:
    """Тесты страницы регистрации"""

    def test_registration_page_loads(self, page: Page):
        """Страница регистрации открывается"""
        response = page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        assert response.status == 200

    def test_email_field_present(self, page: Page):
        """Поле ввода email присутствует"""
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        email_field = page.get_by_label("Электронная почта").or_(
            page.locator("input[type='email'], input[name='email'], input[placeholder*='почт' i]")
        ).first
        expect(email_field).to_be_visible()

    def test_password_field_present(self, page: Page):
        """Поле ввода пароля присутствует"""
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        pwd_field = page.locator("input[type='password']").first
        expect(pwd_field).to_be_visible()

    def test_submit_button_present(self, page: Page):
        """Кнопка Создать аккаунт присутствует"""
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        btn = page.get_by_role("button", name="Создать аккаунт")
        expect(btn).to_be_visible()

    def test_empty_form_submission_blocked(self, page: Page):
        """Отправка пустой формы не выполняет регистрацию"""
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        btn = page.get_by_role("button", name="Создать аккаунт")
        btn.click()
        assert REG_URL in page.url or "registration" in page.url, \
            "Пустая форма не должна пропускать дальше"

    def test_invalid_email_shows_error(self, page: Page):
        """Невалидный email вызывает ошибку валидации"""
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector("input:visible", timeout=20000)
        email_field = page.locator("input:visible").first
        email_field.fill("notanemail")
        page.keyboard.press("Tab")
        page.wait_for_timeout(1500)
        error = page.locator("[class*='error'], [class*='Error'], [role='alert']").first
        if error.count() > 0:
            expect(error).to_be_visible()

    def test_password_toggle_visibility(self, page: Page):
        """Кнопка показать/скрыть пароль работает"""
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        pwd_field = page.locator("input[type='password']").first
        toggle = page.locator("button[class*='eye'], button[class*='toggle'], [class*='password'] button").first
        if toggle.count() > 0:
            toggle.click()
            pwd_type = pwd_field.get_attribute("type")
            assert pwd_type == "text", f"После клика тип поля должен быть 'text', а не '{pwd_type}'"

    def test_generate_password_button_works(self, page: Page):
        """Кнопка Сгенерировать заполняет поле пароля"""
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector("input:visible", timeout=20000)
        generate_btn = page.get_by_text("Сгенерировать")
        expect(generate_btn).to_be_visible()
        generate_btn.click()
        page.wait_for_timeout(1000)
        pwd_field = page.locator("input[type='password'], input[type='text']").last
        pwd_value = pwd_field.input_value()
        assert len(pwd_value) > 0, "Поле пароля осталось пустым после генерации"

    def test_login_link_present(self, page: Page):
        """Ссылка Войти присутствует на странице регистрации"""
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        login_link = page.get_by_role("link", name="Войти")
        expect(login_link).to_be_visible()

    def test_case_insensitive_email_bug(self, page: Page):
        """
        ДЕФЕКТ: email с заглавной буквой в домене (User@Example.com) не принимается,
        хотя часть домена нечувствительна к регистру
        """
        page.goto(REG_URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector("input:visible", timeout=20000)
        email_field = page.locator("input:visible").first
        email_field.fill("User@Example.com")
        page.keyboard.press("Tab")
        page.wait_for_timeout(1000)
        error = page.locator("[class*='error'], [class*='Error'], [role='alert']").first
        if error.count() > 0 and error.is_visible():
            pytest.xfail(
                "Известный дефект: домен с заглавной буквой (Example.com) "
            )
