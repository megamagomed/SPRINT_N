from selenium.webdriver.common.by import By


class TaxiWaitingLocators:
    HEADER = (By.XPATH, "//*[contains(text(),'Поиск машины')]")
    TIMER = (By.CSS_SELECTOR, ".order-header-time")
    BUTTON_CANCEL = (By.XPATH, "//*[contains(@class,'order-btn-group')]//*[normalize-space(.)='Отменить']")
    BUTTON_DETAILS = (By.XPATH, "//*[contains(@class,'order-btn-group')]//*[normalize-space(.)='Детали']")
