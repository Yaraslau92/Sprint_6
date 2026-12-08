
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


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

    def wait_until_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def wait_until_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_until_invisible(self, locator):
        return self.wait.until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_until_url(self, url):
        return self.wait.until(
            EC.url_to_be(url)
        )

    def wait_until_url_contains(self, text):
        return self.wait.until(
            EC.url_contains(text)
        )

    def wait_for_number_of_windows(self, number):
        return self.wait.until(
            EC.number_of_windows_to_be(number)
        )

    def get_current_window_handle(self):
        return self.driver.current_window_handle

    def get_window_handles(self):
        return self.driver.window_handles

    def switch_to_window(self, window):
        self.driver.switch_to.window(window)

    def click_element(self, locator):
        self.wait_until_clickable(locator).click()

    def enter_text(self, locator, text):
        self.wait_until_visible(locator).send_keys(text)
