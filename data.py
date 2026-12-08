
from selenium.webdriver.common.by import By

URL = "https://qa-scooter.praktikum-services.ru/"

COOKIE_BUTTON = (By.XPATH, "//button[normalize-space()='да все привыкли']")

QUESTION = (By.ID, "accordion__heading-{}")
ANSWER = (By.ID, "accordion__panel-{}")

ORDER_BUTTON_TOP = (By.XPATH, "(//button[contains(text(), 'Заказать')])[1]")
ORDER_BUTTON_BOTTOM = (By.XPATH, "(//button[contains(text(), 'Заказать')])[2]")

NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")

NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

METRO_OPTION = (
    By.XPATH,
    "//button[contains(@class, 'Order_SelectOption') "
    "and normalize-space()='{}']"
)

DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
DATEPICKER = (By.CLASS_NAME, "react-datepicker")

RENTAL_PERIOD = (By.XPATH, "//div[contains(@class, 'Dropdown-control')]")

RENTAL_PERIOD_OPTION = (
    By.XPATH,
    "//div[contains(@class, 'Dropdown-option') "
    "and normalize-space()='{}']"
)

BLACK_COLOR = (By.ID, "black")
GREY_COLOR = (By.ID, "grey")

COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")

CONFIRM_ORDER_BUTTON = (
    By.XPATH,
    "//button[contains(@class, 'Button_Button') "
    "and contains(@class, 'Button_Middle') "
    "and normalize-space()='Заказать']"
)

CONFIRM_BUTTON = (
    By.XPATH,
    "//button[contains(@class, 'Button_Button') "
    "and normalize-space()='Да']"
)

SUCCESS_MESSAGE = (By.XPATH, "//*[contains(text(), 'Заказ оформлен')]")

SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")
