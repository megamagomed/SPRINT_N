from selenium.webdriver.common.by import By


class OrderCompletedLocators:
    ORDER_HEADER = (By.XPATH, "//*[contains(@class,'order-header-title') and contains(.,'приедет')]")
    BUTTON_CANCEL = (By.CSS_SELECTOR, ".order-buttons .order-btn-group:nth-child(2) button")

    BUTTON_DETAILS = (By.XPATH, "//*[contains(@class,'order-btn-group')]//*[normalize-space(.)='Детали']")
    DETAILS_BLOCK = (By.XPATH, "//*[contains(text(),'Еще про поездку')]")
    ORDER_COST = (By.XPATH, "//*[contains(@class,'o-d-sh') and contains(.,'Стоимость')]")
    BUTTON_CANCEL_ORDER = (By.CSS_SELECTOR, ".order-buttons .order-btn-group:nth-child(2) button")

    CAR_NUMBER = (By.CSS_SELECTOR, ".order-number .number")
    CAR_IMAGE = (By.CSS_SELECTOR, ".order-number img")
    DRIVER_PHOTO = (By.CSS_SELECTOR, ".order-buttons .order-btn-group:first-child img")
    DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")
    DRIVER_NAME = (
        By.XPATH,
        "//*[contains(@class,'order-buttons')]/div[contains(@class,'order-btn-group')][1]/div[2]",
    )
