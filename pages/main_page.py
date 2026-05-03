import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step("Ввести адрес в поле «Откуда»: {address}")
    def input_address_from(self, address):
        input_from = self.wait_until_visible(MainPageLocators.INPUT_FROM)
        input_from.clear()
        input_from.send_keys(address)
        self.wait_until(
            lambda d: (input_from.get_attribute("value") or "").strip() == address
            or address in (input_from.get_attribute("value") or "")
        )

    @allure.step("Ввести адрес в поле «Куда»: {address}")
    def input_address_to(self, address):
        input_to = self.wait_until_visible(MainPageLocators.INPUT_TO)
        input_to.clear()
        input_to.send_keys(address)
        self.wait_until(
            lambda d: (input_to.get_attribute("value") or "").strip() == address
            or address in (input_to.get_attribute("value") or "")
        )

    @allure.step("Дождаться отображения блока выбора маршрута")
    def wait_route_block_visible(self):
        self.wait_until_visible(MainPageLocators.ROUTE_BLOCK)
        return self

    @allure.step("Получить количество точек маршрута на карте")
    def get_map_markers_count(self):
        self.wait_until_elements_count_at_least(
            MainPageLocators.ROUTE_MARKERS,
            2,
            timeout=10,
        )
        return len(self.find_elements(MainPageLocators.ROUTE_MARKERS))
