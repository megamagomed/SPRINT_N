import allure
import pytest
from data.test_data import Addresses, RouteSelectionBlock


@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:

    @allure.story("Переключение видов маршрута")
    @allure.title(
        "При переключении Оптимальный/Быстрый меняется активный таб "
        "и пересчитываются время и стоимость"
    )
    def test_switch_optimal_fast_changes_tab_and_recalculates(
        self, main_page, route_block_page
    ):
        with allure.step("Ввести адреса и дождаться блока маршрута"):
            main_page.input_address_from(Addresses.ADRESS_1)
            main_page.input_address_to(Addresses.ADRESS_2)
            main_page.wait_route_block_visible()
        with allure.step("Выбрать Оптимальный по локатору и проверить блок стоимости"):
            route_block_page.click_route_type(RouteSelectionBlock.ROUTE_TYPE_OPTIMAL)
            assert route_block_page.is_route_type_active(RouteSelectionBlock.ROUTE_TYPE_OPTIMAL)
        with allure.step("Переключить на Быстрый по локатору и проверить активный таб"):
            route_block_page.click_route_type(RouteSelectionBlock.ROUTE_TYPE_FAST)
            assert route_block_page.is_route_type_active(RouteSelectionBlock.ROUTE_TYPE_FAST)
        with allure.step("Вернуть Оптимальный по локатору и проверить активный таб"):
            route_block_page.click_route_type(RouteSelectionBlock.ROUTE_TYPE_OPTIMAL)
            assert route_block_page.is_route_type_active(RouteSelectionBlock.ROUTE_TYPE_OPTIMAL)

    @allure.title(
        "При переключении на Свой активны типы передвижения: "
        "Машина, Пешком, Такси, Велосипед, Самокат, Драйв"
    )
    def test_route_type_custom_activates_transport_types(
        self, main_page, route_block_page
    ):
        with allure.step("Ввести адреса и дождаться блока маршрута"):
            main_page.input_address_from(Addresses.ADRESS_1)
            main_page.input_address_to(Addresses.ADRESS_2)
            main_page.wait_route_block_visible()
        with allure.step("Выбрать вид маршрута Свой"):
            route_block_page.click_route_type(RouteSelectionBlock.ROUTE_TYPE_CUSTOM)
            assert route_block_page.is_route_type_active(RouteSelectionBlock.ROUTE_TYPE_CUSTOM)
        with allure.step("Проверить доступность всех типов передвижения"):
            for transport in RouteSelectionBlock.TRANSPORT_TYPES:
                assert route_block_page.is_transport_type_visible_and_enabled(transport)

    @allure.title(
        "При выборе вида маршрута Быстрый активна кнопка Вызвать такси"
    )
    def test_fast_route_has_call_taxi_button_active(
        self, main_page, route_block_page
    ):
        with allure.step("Ввести адреса и дождаться блока маршрута"):
            main_page.input_address_from(Addresses.ADRESS_1)
            main_page.input_address_to(Addresses.ADRESS_2)
            main_page.wait_route_block_visible()
        with allure.step("Выбрать Быстрый и проверить кнопку Вызвать такси"):
            route_block_page.click_route_type(RouteSelectionBlock.ROUTE_TYPE_FAST)
            assert route_block_page.is_call_taxi_visible_and_enabled()

    @allure.title(
        "При виде Свой и типе передвижения Драйв активна кнопка Забронировать"
    )
    def test_custom_and_drive_has_book_button_active(
        self, main_page, route_block_page
    ):
        with allure.step("Ввести адреса и дождаться блока маршрута"):
            main_page.input_address_from(Addresses.ADRESS_1)
            main_page.input_address_to(Addresses.ADRESS_2)
            main_page.wait_route_block_visible()
        with allure.step("Выбрать Свой и тип Драйв"):
            route_block_page.click_route_type(RouteSelectionBlock.ROUTE_TYPE_CUSTOM)
            route_block_page.click_transport_type("Драйв")
        with allure.step("Проверить кнопку Забронировать"):
            assert route_block_page.is_book_button_visible_and_enabled()
