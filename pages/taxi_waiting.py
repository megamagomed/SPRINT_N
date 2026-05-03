import allure
from pages.base_page import BasePage
from locators.taxi_waiting_locators import TaxiWaitingLocators


class TaxiWaitingPage(BasePage):
    @allure.step("Ожидание окна ожидания")
    def wait_header_visible(self):
        self.wait_until_visible(TaxiWaitingLocators.HEADER)
        return self

    @allure.step("Получение заголовка окна ожидания")
    def get_header_text(self):
        return self.wait_until_visible(
            TaxiWaitingLocators.HEADER
        ).text

    @allure.step("Проверка таймера")
    def is_timer_visible(self):
        try:
            el = self.find_element(TaxiWaitingLocators.TIMER)
            return el.is_displayed()
        except Exception:
            return False

    @allure.step("Проверка кнопки Отменить")
    def is_cancel_button_visible(self):
        try:
            els = self.find_elements(TaxiWaitingLocators.BUTTON_CANCEL)
            return any(e.is_displayed() for e in els)
        except Exception:
            return False

    @allure.step("Проверка кнопки Детали")
    def is_details_button_visible(self):
        try:
            els = self.find_elements(TaxiWaitingLocators.BUTTON_DETAILS)
            return any(e.is_displayed() for e in els)
        except Exception:
            return False
