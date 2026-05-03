from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_page(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)
    
    def wait_until(self, condition, timeout=None):
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(condition)
    
    def wait_until_visible(self, locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.visibility_of_element_located(locator))

    def wait_until_clickable(self, locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.element_to_be_clickable(locator))

    
    def find_child(self, parent_element, locator):
        return parent_element.find_element(*locator)

    def find_children(self, parent_element, locator):
        return parent_element.find_elements(*locator)

    def switch_to_frame(self, frame_reference):
        self.driver.switch_to.frame(frame_reference)

    def switch_to_default_content(self):
        self.driver.switch_to.default_content()

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    def hover(self, element):
        ActionChains(self.driver).move_to_element(element).perform()

    def wait_until_elements_count_at_least(self, locator, count, timeout=None):
        def at_least(driver):
            return len(driver.find_elements(*locator)) >= count
        self.wait_until(at_least, timeout=timeout)

    
