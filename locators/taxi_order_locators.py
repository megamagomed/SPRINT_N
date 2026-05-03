from selenium.webdriver.common.by import By


class TaxiOrderLocators:
    TARIFF_ITEM = (By.XPATH, "//*[contains(@class,'tcard') and contains(.,'{}')]")
    TARIFF_INFO_ICON_BY_NAME = (
        By.XPATH,
        "//*[contains(@class,'tcard') and contains(.,'{}')]//button[contains(@class,'tcard-i')]",
    )

    TOOLTIP = (By.CSS_SELECTOR, ".tcard.active .i-dPrefix")
    FIELD_LABEL = (By.XPATH, "//*[contains(.,'{}') and .//input]")
    BUTTON_ORDER = (By.XPATH, "//button[contains(.,'заказать')]")
    REQS_ARROW = (By.CSS_SELECTOR, ".reqs-arrow")
    SWITCH_CHECKBOX = (By.CSS_SELECTOR, ".r-sw .switch-input")
    CHECKBOX_LAPTOP_LABEL = (By.XPATH, "//*[contains(text(),'Столик для ноутбука')]")
    CHECKBOX_LAPTOP_CONTAINER = (
        By.XPATH,
        "./ancestor::*[.//input[@type='checkbox']][1]",
    )
    CHECKBOX_INPUT = (By.CSS_SELECTOR, "input[type='checkbox']")
    CHECKBOX_ANY = (By.XPATH, "//input[@type='checkbox']")
    ACTIVE_TARIFF_CARD = (
        By.XPATH,
        "//*[contains(@class,'tcard') and contains(@class,'active')]",
    )
    ACTIVE_TARIFF_PRICE = (By.XPATH, ".//*[contains(@class,'price')]")
    TARIFF_ACTIVE_ANCESTOR = (By.XPATH, "./ancestor::*[contains(@class,'tcard')][1]")
    ELEMENT_PARENT = (By.XPATH, "./..")
    TARIFF_CARDS_CONTAINER = (By.CSS_SELECTOR, ".tariff-cards")
    TARIFF_CARDS_ITEMS = (By.CSS_SELECTOR, ".tariff-cards .tcard")
