import allure
import pytest
from data.test_data import TaxiOrder


@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:

    @allure.title(
        "Открывается форма заказа со всеми 6 тарифами по ТЗ, один из них активный"
    )
    def test_order_form_has_six_tariffs_one_active(self, taxi_order_opened):
        with allure.step("Проверить количество тарифов"):
            count = taxi_order_opened.get_visible_tariffs_count()
            assert count == 6
        with allure.step("Проверить наличие активного тарифа"):
            active = taxi_order_opened.get_active_tariff_name()
            assert active is not None
            assert active in TaxiOrder.TARIFFS

   
    @allure.title(
        "При наведении на иконку i у тарифа отображается всплывающее описание по ТЗ"
    )
    @pytest.mark.xfail(reason="Баг: текст тултипа тарифа отличается от ТЗ")
    def test_tariff_info_tooltip_matches_spec(self, taxi_order_opened):
        for tariff_name, expected_description in TaxiOrder.TARIFF_DESCRIPTIONS.items():
            with allure.step(f"Выбрать тариф {tariff_name}"):
                taxi_order_opened.click_tariff(tariff_name)

            with allure.step(f"Навести на иконку i тарифа {tariff_name}"):
                taxi_order_opened.hover_tariff_info_icon(tariff_name)
            with allure.step("Проверить текст подсказки"):
                tooltip_text = taxi_order_opened.get_tooltip_text()
                assert (
                    expected_description in tooltip_text
                    or tooltip_text.strip() == expected_description
                )

 
    @allure.title(
        "Под тарифами отображается блок с полями Телефон, Способ оплаты, "
        "Комментарий водителю и Требования к заказу"
    )
    def test_order_form_has_required_fields(self, taxi_order_opened):
        with allure.step("Проверить наличие всех полей по ТЗ"):
            for field_label in TaxiOrder.ORDER_FIELDS:
                assert taxi_order_opened.is_field_present(field_label)
