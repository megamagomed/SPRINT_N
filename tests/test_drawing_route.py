import allure
from data.test_data import Addresses


@allure.feature("Отрисовка маршрута")
class TestRouteDrawing:

    @allure.title(
        "При вводе двух разных предустановленных адресов в поля 'Откуда' и 'Куда' на карте отображаются две точки начала и конца маршрута"
    )
    def test_drawing_route(self, main_page):
        with allure.step("Ввести адрес в поле Откуда"):
            main_page.input_address_from(Addresses.ADRESS_1)
        with allure.step("Ввести адрес в поле Куда"):
            main_page.input_address_to(Addresses.ADRESS_2)
        with allure.step("Дождаться отображения блока маршрута"):
            main_page.wait_route_block_visible()
        with allure.step("Проверить количество точек на карте"):
            markers_count = main_page.get_map_markers_count()
            assert markers_count >= 2
