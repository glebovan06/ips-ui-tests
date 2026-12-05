import allure

# Выносим значения в константы
LOW_GLUCOSE_VALUE = 2.0
HIGH_GLUCOSE_VALUE = 12.0

@allure.feature("Dashboard")
@allure.story("Счётчик тревог")
class TestAlertsCounter:

    @allure.title("Низкая глюкоза увеличивает счетчик на 1")
    def test_low_glucose_increments_alerts(self, dashboard_page, api_client, unique_pump_id):
        dashboard_page.navigate()
        dashboard_page.set_pump_id(unique_pump_id)
        initial_count = dashboard_page.get_alerts_count()

        api_client.send_glucose(unique_pump_id, LOW_GLUCOSE_VALUE)
        
        # Используем метод из Page Object
        dashboard_page.reload_and_wait()

        new_count = dashboard_page.get_alerts_count()
        assert new_count == initial_count + 1, \
            f"Ожидали счетчик {initial_count + 1}, но получили {new_count}"

    @allure.title("Высокая глюкоза увеличивает счетчик на 1")
    def test_high_glucose_increments_alerts(self, dashboard_page, api_client, unique_pump_id):
        dashboard_page.navigate()
        dashboard_page.set_pump_id(unique_pump_id)
        initial_count = dashboard_page.get_alerts_count()

        api_client.send_glucose(unique_pump_id, HIGH_GLUCOSE_VALUE)
        
        dashboard_page.reload_and_wait()

        new_count = dashboard_page.get_alerts_count()
        assert new_count == initial_count + 1, \
            f"Ожидали счетчик {initial_count + 1}, но получили {new_count}"