from selenium.webdriver.common.by import By


class RouteBlockLocators:
    ELEMENT_PARENT = (By.XPATH, "./..")
    ROUTE_TYPE_TAB = (By.XPATH, "//div[contains(@class,'mode') and normalize-space(.)='{}']")
    ROUTE_MODE_OPTIMAL = (By.XPATH, "//div[contains(@class,'mode') and normalize-space(.)='Оптимальный']")
    ROUTE_MODE_FAST = (By.XPATH, "//div[contains(@class,'mode') and normalize-space(.)='Быстрый']")
    ROUTE_MODE_CUSTOM = (By.XPATH, "//div[contains(@class,'mode') and normalize-space(.)='Свой']")
    TRANSPORT_TYPES = [
        (By.CSS_SELECTOR, ".types-container .type:nth-child(1)"),
        (By.CSS_SELECTOR, ".types-container .type:nth-child(2)"),
        (By.CSS_SELECTOR, ".types-container .type:nth-child(3)"),
        (By.CSS_SELECTOR, ".types-container .type:nth-child(4)"),
        (By.CSS_SELECTOR, ".types-container .type:nth-child(5)"),
        (By.CSS_SELECTOR, ".types-container .type:nth-child(6)"),
    ]
    BUTTON_CALL_TAXI = (By.XPATH, "//button[contains(text(),'Вызвать такси')]")
    BUTTON_BOOK = (By.XPATH, "//button[contains(.,'Забронировать')]")
    ROUTE_PRICE = (
        By.XPATH,
        "//div[contains(@class,'results-text')]//div[contains(@class,'text')]"
    )
