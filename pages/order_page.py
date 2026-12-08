
from selenium.webdriver.common.keys import Keys

import data
from pages.base_page import BasePage


class OrderPage(BasePage):

    def open(self):
        self.open_page(data.URL)

        cookie_buttons = self.find_elements(
            data.COOKIE_BUTTON
        )

        if cookie_buttons:
            self.click_element(data.COOKIE_BUTTON)

    def click_order_button(self, button_locator):
        self.click_element(button_locator)

    def fill_customer_info(
        self,
        name,
        surname,
        address,
        metro,
        phone
    ):
        self.enter_text(data.NAME_INPUT, name)
        self.enter_text(data.SURNAME_INPUT, surname)
        self.enter_text(data.ADDRESS_INPUT, address)

        metro_input = self.find_element(data.METRO_INPUT)
        metro_input.send_keys(metro)

        metro_locator = (
            data.METRO_OPTION[0],
            data.METRO_OPTION[1].format(metro)
        )
        self.click_element(metro_locator)

        self.enter_text(data.PHONE_INPUT, phone)
        self.click_element(data.NEXT_BUTTON)

    def fill_rental_info(
        self,
        date,
        rental_period,
        color,
        comment
    ):
        date_input = self.wait_until_clickable(
            data.DATE_INPUT
        )
        date_input.send_keys(date)
        date_input.send_keys(Keys.ESCAPE)

        self.wait_until_invisible(data.DATEPICKER)

        self.click_element(data.RENTAL_PERIOD)

        period_locator = (
            data.RENTAL_PERIOD_OPTION[0],
            data.RENTAL_PERIOD_OPTION[1].format(rental_period)
        )
        self.click_element(period_locator)

        if color == "чёрный":
            self.click_element(data.BLACK_COLOR)

        elif color == "серый":
            self.click_element(data.GREY_COLOR)

        self.enter_text(data.COMMENT_INPUT, comment)

        self.wait_until_clickable(data.CONFIRM_ORDER_BUTTON)
        self.click_element(data.CONFIRM_ORDER_BUTTON)

    def confirm_order(self):
        self.wait_until_visible(
            data.CONFIRM_BUTTON
        )
        self.click_element(data.CONFIRM_BUTTON)

    def get_success_message(self):
        return self.wait_until_visible(
            data.SUCCESS_MESSAGE
        ).text

    def is_name_input_visible(self):
        return self.wait_until_visible(
            data.NAME_INPUT
        ).is_displayed()

    def click_scooter_logo(self):
        self.click_element(data.SCOOTER_LOGO)

    def wait_for_home_page(self):
        return self.wait_until_url(data.URL)

    def click_yandex_logo(self):
        self.click_element(data.YANDEX_LOGO)

    def wait_for_new_window(self):
        self.wait_for_number_of_windows(2)

    def switch_to_new_window(self, original_window):
        windows = self.get_window_handles()

        new_window = [
            window for window in windows
            if window != original_window
        ][0]

        self.switch_to_window(new_window)

    def get_current_window(self):
        return self.get_current_window_handle()

    def wait_for_dzen(self):
        return self.wait_until_url_contains("dzen.ru")
