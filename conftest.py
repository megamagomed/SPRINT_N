import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


from urls import Url


PAGE_LOAD_TIMEOUT_SEC = 60


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(Url.BASE_URL)
    driver.maximize_window()

    yield driver
    driver.quit()


@pytest.fixture
def main_page(driver):
    from pages.main_page import MainPage
    page = MainPage(driver)
    page.open_page(Url.BASE_URL)
    return page


@pytest.fixture
def route_with_two_addresses(main_page):
    from data.test_data import Addresses
    main_page.input_address_from(Addresses.ADRESS_1)
    main_page.input_address_to(Addresses.ADRESS_2)
    main_page.wait_route_block_visible()
    return main_page


@pytest.fixture
def taxi_order_opened(driver, route_with_two_addresses):
    from pages.route_block import RouteBlockPage
    route_page = RouteBlockPage(driver)
    route_page.click_route_type("Быстрый")
    route_page.click_call_taxi()
    from pages.taxi_order import TaxiOrderPage
    order_page = TaxiOrderPage(driver)
    order_page.wait_form_visible()
    return order_page


@pytest.fixture
def route_block_page(driver):
    from pages.route_block import RouteBlockPage
    return RouteBlockPage(driver)


@pytest.fixture
def taxi_waiting_page(driver):
    from pages.taxi_waiting import TaxiWaitingPage
    return TaxiWaitingPage(driver)


@pytest.fixture
def order_completed_page(driver):
    from pages.order_completed import OrderCompletedPage
    return OrderCompletedPage(driver)
