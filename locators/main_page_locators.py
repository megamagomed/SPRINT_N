from selenium.webdriver.common.by import By


class MainPageLocators:
    INPUT_FROM = (By.ID, "from")
    INPUT_TO = (By.ID, "to")
    ROUTE_MARKERS = (By.XPATH, "//*[contains(@class,'placemark')]")
    ROUTE_BLOCK = (By.XPATH, "//*[contains(text(),'Оптимальный')]")
