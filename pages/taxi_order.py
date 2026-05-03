import allure
from selenium.webdriver.common.by import By
from selenium.common.exceptions import ElementClickInterceptedException
from data.test_data import TaxiOrder as TaxiOrderData
from pages.base_page import BasePage
from locators.taxi_order_locators import TaxiOrderLocators


class TaxiOrderPage(BasePage):
    @allure.step("Ожидание формы заказа такси")
    def wait_form_visible(self):
        order_btn = (By.XPATH, TaxiOrderLocators.BUTTON_ORDER[1])
        tariff_loc = (By.XPATH, TaxiOrderLocators.TARIFF_ITEM[1].format(TaxiOrderData.TARIFFS[0]))
        try:
            self.wait_until_visible(order_btn, timeout=20)
        except Exception:
            self.wait_until_visible(tariff_loc, timeout=20)
        return self

    @allure.step("Получение количества тарифов")
    def get_visible_tariffs_count(self):
        try:
            container = self.find_element(TaxiOrderLocators.TARIFF_CARDS_CONTAINER)
            self.execute_script("arguments[0].scrollIntoView({block: 'center'});", container)
            self.wait_until_elements_count_at_least(TaxiOrderLocators.TARIFF_CARDS_ITEMS, 6)
        except Exception:
            pass
        count = 0
        for name in TaxiOrderData.TARIFFS:
            locator = (By.XPATH, TaxiOrderLocators.TARIFF_ITEM[1].format(name))
            elements = self.find_elements(locator)
            if elements and any(e.is_displayed() for e in elements):
                count += 1
        return count

    @allure.step("Получение активного тарифа")
    def get_active_tariff_name(self):
        first_visible = None
        for name in TaxiOrderData.TARIFFS:
            locator = (By.XPATH, TaxiOrderLocators.TARIFF_ITEM[1].format(name))
            elements = self.find_elements(locator)
            for element in elements:
                if not element.is_displayed():
                    continue
                if first_visible is None:
                    first_visible = name
                try:
                    parent = self.find_child(element, TaxiOrderLocators.TARIFF_ACTIVE_ANCESTOR)
                    if "active" in (parent.get_attribute("class") or "").lower():
                        return name
                except Exception:
                    if "active" in (element.get_attribute("class") or "").lower():
                        return name
                    try:
                        parent = self.find_child(element, TaxiOrderLocators.ELEMENT_PARENT)
                        if "active" in (parent.get_attribute("class") or "").lower():
                            return name
                    except Exception:
                        pass
        return first_visible

    @allure.step("Наведение на иконку информации тарифа")
    def hover_tariff_info_icon(self, tariff_name):
        locator = (
            By.XPATH,
            TaxiOrderLocators.TARIFF_INFO_ICON_BY_NAME[1].format(tariff_name),
        )
        element = self.wait_until_visible(locator)
        self.hover(self.find_element(TaxiOrderLocators.BUTTON_ORDER))
        self.hover(element)

    @allure.step("Получение текста подсказки")
    def get_tooltip_text(self):
        element = self.wait_until_visible(TaxiOrderLocators.TOOLTIP)
        return (element.get_attribute("textContent") or "").strip()
    @allure.step("Проверка наличия поля формы")
    def is_field_present(self, field_label):
        xpath = TaxiOrderLocators.FIELD_LABEL[1].replace("{}", field_label)
        locator = (By.XPATH, xpath)
        elements = self.find_elements(locator)
        return any(e.is_displayed() for e in elements)

    @allure.step("Выбор тарифа")
    def click_tariff(self, tariff_name):
        locator = (By.XPATH, TaxiOrderLocators.TARIFF_ITEM[1].format(tariff_name))
        self.wait_until_clickable(locator).click()

    @allure.step("Открыть список требований")
    def open_requirements_list(self):
        try:
            self.wait_until_clickable(TaxiOrderLocators.REQS_ARROW).click()
        except Exception:
            pass

    @allure.step("Установка чекбокса")
    def set_checkbox_laptop_table(self, checked):
        self.open_requirements_list()
        try:
            input_el = self.find_element(TaxiOrderLocators.SWITCH_CHECKBOX)
        except Exception:
            try:
                label_el = self.find_element(TaxiOrderLocators.CHECKBOX_LAPTOP_LABEL)
                container = self.find_child(label_el, TaxiOrderLocators.CHECKBOX_LAPTOP_CONTAINER)
                input_el = self.find_child(container, TaxiOrderLocators.CHECKBOX_INPUT)
            except Exception:
                input_el = self.find_element(TaxiOrderLocators.CHECKBOX_ANY)
                label_el = None

        if bool(input_el.is_selected()) != bool(checked):
            try:
                input_el.click()
            except Exception:
                self.execute_script("arguments[0].click();", input_el)

    @allure.step("Нажатие кнопки оформления заказа")
    def click_order_button(self):
        btn = self.wait_until_clickable(TaxiOrderLocators.BUTTON_ORDER)
        try:
            btn.click()
        except ElementClickInterceptedException:
            self.execute_script("arguments[0].click();", btn)

    @allure.step("Получение стоимости выбранного тарифа")
    def get_selected_tariff_cost_text(self):
        active_card = self.find_element(TaxiOrderLocators.ACTIVE_TARIFF_CARD)
        price_elements = self.find_children(active_card, TaxiOrderLocators.ACTIVE_TARIFF_PRICE)
        return price_elements[0].text if price_elements else ""


    @allure.step("Оформление заказа с тарифом Рабочий и столиком для ноутбука")
    def order_work_tariff_with_laptop_table(self):
        self.click_tariff(TaxiOrderData.TARIFFS[0])
        self.set_checkbox_laptop_table(True)
        self.click_order_button()
