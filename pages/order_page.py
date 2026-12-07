
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OrderPage:

    URL = "https://qa-scooter.praktikum-services.ru/"

    # Кнопка принятия cookies
    COOKIE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='да все привыкли']"
    )

    # Кнопки заказа
    ORDER_BUTTON_TOP = (
        By.XPATH,
        "(//button[contains(text(), 'Заказать')])[1]"
    )

    ORDER_BUTTON_BOTTOM = (
        By.XPATH,
        "(//button[contains(text(), 'Заказать')])[2]"
    )

    # Первая форма заказа
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Адрес: куда привезти заказ']"
    )
    METRO_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Станция метро']"
    )
    PHONE_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Телефон: на него позвонит курьер']"
    )
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # Выпадающий список станций метро
    METRO_OPTION = (
        By.XPATH,
        "//button[contains(@class, 'Order_SelectOption') "
        "and normalize-space()='{}']"
    )

    # Вторая форма заказа
    DATE_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Когда привезти самокат']"
    )

    RENTAL_PERIOD = (
        By.XPATH,
        "//div[contains(@class, 'Dropdown-control')]"
    )

    RENTAL_PERIOD_OPTION = (
        By.XPATH,
        "//div[contains(@class, 'Dropdown-option') "
        "and normalize-space()='{}']"
    )

    BLACK_COLOR = (By.ID, "black")
    GREY_COLOR = (By.ID, "grey")

    COMMENT_INPUT = (
        By.XPATH,
        "//input[@placeholder='Комментарий для курьера']"
    )

    # Кнопка заказа во второй форме
    CONFIRM_ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]"
        "//button[normalize-space()='Заказать']"
    )

    # Подтверждение заказа
    CONFIRM_BUTTON = (
        By.XPATH,
        "//button[contains(@class, 'Button_Button') "
        "and normalize-space()='Да']"
    )

    SUCCESS_MESSAGE = (
        By.XPATH,
        "//*[contains(text(), 'Заказ оформлен')]"
    )

    # Логотипы
    SCOOTER_LOGO = (
        By.XPATH,
        "//a[contains(@class, 'Header_LogoScooter')]"
    )

    YANDEX_LOGO = (
        By.XPATH,
        "//a[contains(@class, 'Header_LogoYandex')]"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

        cookie_buttons = self.driver.find_elements(
            *self.COOKIE_BUTTON
        )

        if cookie_buttons:
            self.wait.until(
                EC.element_to_be_clickable(self.COOKIE_BUTTON)
            ).click()

    def click_order_button(self, button_locator):
        self.wait.until(
            EC.element_to_be_clickable(button_locator)
        ).click()

    def fill_customer_info(
        self,
        name,
        surname,
        address,
        metro,
        phone
    ):
        self.wait.until(
            EC.visibility_of_element_located(self.NAME_INPUT)
        ).send_keys(name)

        self.driver.find_element(
            *self.SURNAME_INPUT
        ).send_keys(surname)

        self.driver.find_element(
            *self.ADDRESS_INPUT
        ).send_keys(address)

        metro_input = self.driver.find_element(
            *self.METRO_INPUT
        )
        metro_input.send_keys(metro)

        self.wait.until(
            EC.element_to_be_clickable(
                (
                    self.METRO_OPTION[0],
                    self.METRO_OPTION[1].format(metro)
                )
            )
        ).click()

        self.driver.find_element(
            *self.PHONE_INPUT
        ).send_keys(phone)

        self.driver.find_element(
            *self.NEXT_BUTTON
        ).click()

    def fill_rental_info(
        self,
        date,
        rental_period,
        color,
        comment
    ):
        date_input = self.wait.until(
            EC.element_to_be_clickable(self.DATE_INPUT)
        )
        date_input.send_keys(date)
        date_input.send_keys(Keys.ESCAPE)

        self.wait.until(
            EC.invisibility_of_element_located(
                (By.CLASS_NAME, "react-datepicker")
            )
        )

        self.driver.find_element(
            *self.RENTAL_PERIOD
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(
                (
                    self.RENTAL_PERIOD_OPTION[0],
                    self.RENTAL_PERIOD_OPTION[1].format(rental_period)
                )
            )
        ).click()

        if color == "чёрный":
            self.driver.find_element(
                *self.BLACK_COLOR
            ).click()

        elif color == "серый":
            self.driver.find_element(
                *self.GREY_COLOR
            ).click()

        self.driver.find_element(
            *self.COMMENT_INPUT
        ).send_keys(comment)

        self.wait.until(
            EC.element_to_be_clickable(self.CONFIRM_ORDER_BUTTON)
        ).click()

    def confirm_order(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONFIRM_BUTTON)
        ).click()

    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
        ).text
