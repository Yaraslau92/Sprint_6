
import pytest

import data
from pages.order_page import OrderPage


class TestOrder:

    @pytest.mark.parametrize(
        "name, surname, address, metro, phone, date, rental_period, color, comment",
        [
            (
                "Иван",
                "Иванов",
                "Москва, улица Тверская, 10",
                "Черкизовская",
                "89991234567",
                "31.12.2026",
                "сутки",
                "чёрный",
                "Позвонить перед доставкой"
            ),
            (
                "Петр",
                "Петров",
                "Москва, улица Ленина, 15",
                "Сокольники",
                "89997654321",
                "31.12.2026",
                "двое суток",
                "серый",
                "Оставить у двери"
            )
        ]
    )
    def test_create_order(
        self,
        driver,
        name,
        surname,
        address,
        metro,
        phone,
        date,
        rental_period,
        color,
        comment
    ):
        order_page = OrderPage(driver)
        order_page.open()

        order_page.click_order_button(
            data.ORDER_BUTTON_TOP
        )

        order_page.fill_customer_info(
            name,
            surname,
            address,
            metro,
            phone
        )

        order_page.fill_rental_info(
            date,
            rental_period,
            color,
            comment
        )

        order_page.confirm_order()

        success_message = order_page.get_success_message()

        assert "Заказ оформлен" in success_message

    def test_order_button_bottom(self, driver):
        order_page = OrderPage(driver)
        order_page.open()

        order_page.click_order_button(
            data.ORDER_BUTTON_BOTTOM
        )

        assert order_page.is_name_input_visible()

    def test_scooter_logo_redirects_to_home(self, driver):
        order_page = OrderPage(driver)
        order_page.open()

        order_page.click_scooter_logo()

        assert order_page.wait_for_home_page()

    def test_yandex_logo_opens_dzen(self, driver):
        order_page = OrderPage(driver)
        order_page.open()

        original_window = order_page.get_current_window()

        order_page.click_yandex_logo()
        order_page.wait_for_new_window()
        order_page.switch_to_new_window(original_window)

        assert order_page.wait_for_dzen()
