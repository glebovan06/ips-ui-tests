import allure
import pytest

# Константы для шага отступления от границ
STEP = 0.1
LOW_BOUNDARY = 4.3
HIGH_BOUNDARY = 10.0

# Явные значения (глубоко внутри диапазонов)
DEEP_LOW = 3.0
DEEP_NORMAL = 7.0
DEEP_HIGH = 12.0

@allure.feature("Dashboard")
@allure.story("Отображение глюкозы")
class TestGlucoseDisplay:

    @pytest.mark.parametrize("glucose, expected_label", [
        # Явное значение ниже нормы
        (DEEP_LOW, "Низкий"),
        # Отступ ровно на 0.1 от нижней границы
        (LOW_BOUNDARY - STEP, "Низкий"),
        (LOW_BOUNDARY + STEP, "Норма"),
        # Середина нормы
        (DEEP_NORMAL, "Норма"),
        # Отступ ровно на 0.1 от верхней границы
        (HIGH_BOUNDARY - STEP, "Норма"),
        (HIGH_BOUNDARY + STEP, "Высокий"),
        # Явное значение выше нормы
        (DEEP_HIGH, "Высокий"),
    ])
    @allure.title("Значение {glucose} отображается с подписью {expected_label}")
    def test_glucose_value_and_label(self, dashboard_page, api_client, unique_pump_id, glucose, expected_label):
        with allure.step("Открыть дашборд и установить pump_id"):
            dashboard_page.navigate()
            dashboard_page.set_pump_id(unique_pump_id)

        with allure.step(f"Отправить глюкозу {glucose} через API"):
            response = api_client.send_glucose(unique_pump_id, glucose)
            assert response.status_code == 200, f"Ошибка API: {response.text}"

        with allure.step("Проверить отображение на странице"):
            dashboard_page.reload_and_wait()

            displayed = dashboard_page.get_displayed_glucose()
            assert str(glucose) in displayed, f"Ожидали {glucose}, увидели {displayed}"

            label = dashboard_page.get_level_label()
            assert label.lower() == expected_label.lower(), \
                f"Для {glucose} ожидали '{expected_label}', получили '{label}'"