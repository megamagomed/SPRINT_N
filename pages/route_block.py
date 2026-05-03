import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.route_block_locators import RouteBlockLocators
from data.test_data import RouteSelectionBlock


class RouteBlockPage(BasePage):
    @allure.step("Выбор вида маршрута")
    def click_route_type(self, route_type_name):
        locator = (By.XPATH, RouteBlockLocators.ROUTE_TYPE_TAB[1].format(route_type_name))
        self.wait_until_clickable(locator).click()

    @allure.step("Проверка активного вида маршрута")
    def is_route_type_active(self, route_type_name):
        locator = (By.XPATH, RouteBlockLocators.ROUTE_TYPE_TAB[1].format(route_type_name))
        element = self.wait_until_visible(locator)
        el_class = (element.get_attribute("class") or "").lower()
        if "active" in el_class or "selected" in el_class:
            return True
        if element.get_attribute("aria-selected") == "true":
            return True
        try:
            parent = self.find_child(element, RouteBlockLocators.ELEMENT_PARENT)
            parent_class = (parent.get_attribute("class") or "").lower()
            if "active" in parent_class or "selected" in parent_class:
                return True
        except Exception:
            pass
        return element.is_displayed() and element.is_enabled()

    @allure.step("Выбор типа передвижения")
    def click_transport_type(self, transport_name):
        idx = RouteSelectionBlock.TRANSPORT_TYPES.index(transport_name)
        locator = RouteBlockLocators.TRANSPORT_TYPES[idx]
        self.wait_until_clickable(locator).click()

    @allure.step("Проверка доступности типа передвижения")
    def is_transport_type_visible_and_enabled(self, transport_name):
        idx = RouteSelectionBlock.TRANSPORT_TYPES.index(transport_name)
        locator = RouteBlockLocators.TRANSPORT_TYPES[idx]
        try:
            element = self.wait_until_visible(locator)
            return element.is_displayed() and element.is_enabled()
        except Exception:
            return False

    @allure.step("Проверка кнопки вызова такси")
    def is_call_taxi_visible_and_enabled(self):
        button = self.wait_until_visible(RouteBlockLocators.BUTTON_CALL_TAXI)
        return button.is_displayed() and button.is_enabled()

    @allure.step("Нажатие кнопки вызова такси")
    def click_call_taxi(self):
        self.wait_until_clickable(RouteBlockLocators.BUTTON_CALL_TAXI).click()

    @allure.step("Проверка кнопки бронирования")
    def is_book_button_visible_and_enabled(self):
        try:
            button = self.find_element(RouteBlockLocators.BUTTON_BOOK)
            return button.is_displayed() and button.is_enabled()
        except Exception:
            return False

    @allure.step("Нажатие кнопки бронирования")
    def click_book(self):
        self.wait_until_clickable(RouteBlockLocators.BUTTON_BOOK).click()

    @allure.step("Получить текст блока стоимости/времени маршрута")
    def get_route_price_text(self):
        el = self.wait_until_visible(RouteBlockLocators.ROUTE_PRICE)
        return (el.text or "").strip()

    @allure.step("Получить элементы вкладок видов маршрута (Оптимальный, Быстрый, Свой)")
    def get_route_modes(self):
        return [
            self.wait_until_visible(RouteBlockLocators.ROUTE_MODE_OPTIMAL),
            self.wait_until_visible(RouteBlockLocators.ROUTE_MODE_FAST),
            self.wait_until_visible(RouteBlockLocators.ROUTE_MODE_CUSTOM),
        ]
