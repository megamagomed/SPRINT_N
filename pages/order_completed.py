import allure
from pages.base_page import BasePage
from locators.order_completed_locators import OrderCompletedLocators


class OrderCompletedPage(BasePage):
    @allure.step("Ожидание окна совершенного заказа")
    def wait_header_visible(self, timeout=60):
        self.wait_until_visible(OrderCompletedLocators.ORDER_HEADER, timeout=timeout)
        return self

    @allure.step("Получить заголовок окна совершенного заказа")
    def get_header_text(self):
        return self.wait_until_visible(OrderCompletedLocators.ORDER_HEADER).text

    @allure.step("Проверить отображение кнопки Отменить")
    def is_cancel_button_visible(self):
        try:
            return self.find_element(OrderCompletedLocators.BUTTON_CANCEL).is_displayed()
        except Exception:
            return False

    @allure.step("Проверить отображение кнопки Детали")
    def is_details_button_visible(self):
        try:
            return self.find_element(OrderCompletedLocators.BUTTON_DETAILS).is_displayed()
        except Exception:
            return False

    @allure.step("Проверить отображение номера автомобиля")
    def is_car_number_visible(self):
        try:
            return self.find_element(OrderCompletedLocators.CAR_NUMBER).is_displayed()
        except Exception:
            return False

    @allure.step("Проверить отображение картинки тарифа")
    def is_car_image_visible(self):
        try:
            return self.find_element(OrderCompletedLocators.CAR_IMAGE).is_displayed()
        except Exception:
            return False

    @allure.step("Проверить отображение имени водителя")
    def is_driver_name_visible(self):
        try:
            return self.find_element(OrderCompletedLocators.DRIVER_NAME).is_displayed()
        except Exception:
            return False

    @allure.step("Проверить отображение фото водителя")
    def is_driver_photo_visible(self):
        try:
            return self.find_element(OrderCompletedLocators.DRIVER_PHOTO).is_displayed()
        except Exception:
            return False

    @allure.step("Проверить отображение рейтинга водителя")
    def is_driver_rating_visible(self):
        try:
            return self.find_element(OrderCompletedLocators.DRIVER_RATING).is_displayed()
        except Exception:
            return False

    @allure.step("Нажать кнопку Детали")
    def click_details(self):
        self.wait_until_clickable(OrderCompletedLocators.BUTTON_DETAILS).click()

    @allure.step("Получить стоимость поездки в деталях")
    def get_details_cost_text(self):
        element = self.find_element(OrderCompletedLocators.ORDER_COST)
        cost_text = (element.get_attribute("textContent") or "").strip()
        cost_value = "".join(filter(str.isdigit, cost_text))
        return f"{cost_value} ₽"
    
    @allure.step("Отменить заказ")
    def click_cancel_order(self):
        self.wait_until_clickable(
            OrderCompletedLocators.BUTTON_CANCEL_ORDER
        ).click()

    @allure.step("Проверка закрытия окна деталей")
    def is_details_modal_closed(self):
        try:
            return not self.find_element(OrderCompletedLocators.DETAILS_BLOCK).is_displayed()
        except Exception:
            return True
