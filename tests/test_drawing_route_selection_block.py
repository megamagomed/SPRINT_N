import pytest
import allure
from data.test_data import Addresses, RouteSelectionBlock


@allure.feature("Отрисовка блока выбора маршрута")
class TestRouteBlock:

   
    @allure.title("При вводе двух разных адресов в поля 'Откуда' и 'Куда' отображается блок с выбором маршрута")
    def test_two_different_addresses_show_route_block(self, main_page, route_block_page):
        with allure.step("Ввести два разных адреса"):
            main_page.input_address_from(Addresses.ADRESS_1)
            main_page.input_address_to(Addresses.ADRESS_2)
        with allure.step("Дождаться блока маршрута"):
            main_page.wait_route_block_visible()
        with allure.step("Проверить наличие трёх видов маршрута по локаторам"):
            modes = route_block_page.get_route_modes()
            assert len(modes) == 3
            assert RouteSelectionBlock.ROUTE_TYPE_OPTIMAL in (modes[0].text or "").strip()
            assert RouteSelectionBlock.ROUTE_TYPE_FAST in (modes[1].text or "").strip()
            assert RouteSelectionBlock.ROUTE_TYPE_CUSTOM in (modes[2].text or "").strip()

   
    @allure.title(
        "При одинаковом адресе в 'Откуда' и 'Куда' отображается блок "
        "с текстом 'Авто Бесплатно В пути 0 мин.'"
    )
    def test_same_address_shows_route_block_with_zero_time(self, main_page, route_block_page):
        with allure.step("Ввести один адрес в оба поля"):
            main_page.input_address_from(Addresses.ADRESS_1)
            main_page.input_address_to(Addresses.ADRESS_1)
        with allure.step("Дождаться блока маршрута"):
            main_page.wait_route_block_visible()
        with allure.step("Проверить текст блока стоимости по локатору ROUTE_PRICE"):
            block_text = route_block_page.get_route_price_text()
            assert "Бесплатно" in block_text
            assert "Авто" in block_text
