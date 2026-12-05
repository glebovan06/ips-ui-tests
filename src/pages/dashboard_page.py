from playwright.sync_api import Page
import allure


class DashboardPage:
    # Константы таймаутов
    DEFAULT_TIMEOUT_MS = 1000
    GLUCOSE_UPDATE_TIMEOUT_MS = 1500

    def __init__(self, page: Page):
        self.page = page

        self.pump_name_input = page.get_by_placeholder("например, student_ivanov")
        self.apply_button = page.get_by_role("button", name="Применить")

        self.devpanel_glucose_input = page.locator(".dev-panel-input")
        self.devpanel_submit_button = page.get_by_role("button", name="Отправить")

        self.glucose_value_text = page.locator(".glucose-value")
        self.glucose_label = page.locator(".glucose-level-label")
        self.alerts_badge = page.locator("a[href='/alerts'] #alarms")

    @allure.step("Открыть страницу дашборда")
    def navigate(self):
        self.page.goto("https://ips.alexgallax-edu.ru/dashboard")
        self.page.wait_for_load_state("networkidle")

    @allure.step("Установить pump_id: {pump_id}")
    def set_pump_id(self, pump_id: str):
        self.pump_name_input.fill(pump_id)
        self.apply_button.click()
        self.page.wait_for_timeout(self.DEFAULT_TIMEOUT_MS)

    @allure.step("Отправить глюкозу {value} через UI DevPanel")
    def send_glucose_via_ui(self, value: float):
        self.devpanel_glucose_input.fill(str(value))
        self.devpanel_submit_button.click()
        self.page.wait_for_timeout(self.GLUCOSE_UPDATE_TIMEOUT_MS)

    @allure.step("Перезагрузить страницу и дождаться обновления UI")
    def reload_and_wait(self):
        self.page.reload()
        self.page.wait_for_timeout(self.DEFAULT_TIMEOUT_MS)

    def get_displayed_glucose(self) -> str:
        return self.glucose_value_text.inner_text().strip()

    def get_level_label(self) -> str:
        return self.glucose_label.inner_text().strip()

    def get_alerts_count(self) -> int:
        self.page.wait_for_timeout(self.DEFAULT_TIMEOUT_MS)
        if self.alerts_badge.count() == 0:
            return 0
        text = self.alerts_badge.first.inner_text().strip()
        digits = "".join(filter(str.isdigit, text))
        return int(digits) if digits else 0