import allure
import pytest
from data.test_data import WaitingWindow, TaxiOrder


@allure.feature("Заказ тарифа Такси")
class TestTaxiOrderFlow:

    @allure.title("Проверка окна ожидания машины")
    def test_waiting_window_elements(self, taxi_order_opened, taxi_waiting_page):
        taxi_order_opened.order_work_tariff_with_laptop_table()
        with allure.step("Дождаться окна ожидания машины"):
            taxi_waiting_page.wait_header_visible()
        with allure.step("Проверить заголовок, таймер и кнопки"):
            assert WaitingWindow.HEADER_CAR_SEARCH in taxi_waiting_page.get_header_text()
            assert taxi_waiting_page.is_timer_visible()
            assert taxi_waiting_page.is_cancel_button_visible()
            assert taxi_waiting_page.is_details_button_visible()

    @allure.title("После окончания поиска отображается окно совершенного заказа")
    def test_completed_order_window_is_displayed(
        self, taxi_order_opened, taxi_waiting_page, order_completed_page
    ):
        taxi_order_opened.order_work_tariff_with_laptop_table()
        with allure.step("Дождаться окна ожидания машины"):
            taxi_waiting_page.wait_header_visible()
        with allure.step("Дождаться окна совершенного заказа"):
            order_completed_page.wait_header_visible()
        with allure.step("Проверить заголовок и кнопки окна совершенного заказа"):
            assert "приедет" in order_completed_page.get_header_text()
            assert order_completed_page.is_car_number_visible()
            assert order_completed_page.is_car_image_visible()
            assert order_completed_page.is_driver_name_visible()
            assert order_completed_page.is_driver_photo_visible()
            assert order_completed_page.is_driver_rating_visible()
            assert order_completed_page.is_cancel_button_visible()
            assert order_completed_page.is_details_button_visible()

    @allure.title("В деталях поездки указана стоимость выбранного тарифа")
    def test_completed_order_details_cost(
        self, taxi_order_opened, taxi_waiting_page, order_completed_page
    ):
        with allure.step("Выбрать тариф Рабочий и запомнить стоимость"):
            taxi_order_opened.click_tariff(TaxiOrder.TARIFFS[0])
            cost_at_tariff = taxi_order_opened.get_selected_tariff_cost_text()
            taxi_order_opened.set_checkbox_laptop_table(True)
            taxi_order_opened.click_order_button()
        with allure.step("Дождаться окна ожидания машины и окна совершенного заказа"):
            taxi_waiting_page.wait_header_visible()
            order_completed_page.wait_header_visible()
        with allure.step("Открыть детали и проверить стоимость"):
            order_completed_page.click_details()
            details_cost = order_completed_page.get_details_cost_text()
            assert cost_at_tariff.strip() in details_cost

    @allure.title("Кнопка Отмена закрывает окно заказа")
    def test_completed_order_cancel_closes_details(
        self, taxi_order_opened, taxi_waiting_page, order_completed_page
    ):
        taxi_order_opened.order_work_tariff_with_laptop_table()
        with allure.step("Дождаться окна ожидания машины и окна совершенного заказа"):
            taxi_waiting_page.wait_header_visible()
            order_completed_page.wait_header_visible()
        with allure.step("Открыть детали"):
            order_completed_page.click_details()
        with allure.step("Нажать Отмена и проверить закрытие окна закака"):
            order_completed_page.click_cancel_order()
            assert order_completed_page.is_details_modal_closed()
