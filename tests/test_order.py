
import pytest
from selenium.webdriver.support import expected_conditions as EC

from pages.order_page import OrderPage


class TestOrder:

    # Проверка оформления заказа с двумя наборами данных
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
            order_page.ORDER_BUTTON_TOP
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

    # Проверка нижней кнопки «Заказать»
    def test_order_button_bottom(self, driver):
        order_page = OrderPage(driver)
        order_page.open()

        order_page.click_order_button(
            order_page.ORDER_BUTTON_BOTTOM
        )

        assert order_page.wait.until(
            EC.visibility_of_element_located(
                order_page.NAME_INPUT
            )
        ).is_displayed()

    # Проверка перехода на главную страницу Самоката
    def test_scooter_logo_redirects_to_home(self, driver):
        order_page = OrderPage(driver)
        order_page.open()

        order_page.wait.until(
            EC.element_to_be_clickable(
                order_page.SCOOTER_LOGO
            )
        ).click()

        assert order_page.wait.until(
            EC.url_to_be(order_page.URL)
        )

    # Проверка открытия Дзена по логотипу Яндекса
    def test_yandex_logo_opens_dzen(self, driver):
        order_page = OrderPage(driver)
        order_page.open()

        original_window = driver.current_window_handle

        order_page.wait.until(
            EC.element_to_be_clickable(
                order_page.YANDEX_LOGO
            )
        ).click()

        order_page.wait.until(
            EC.number_of_windows_to_be(2)
        )

        new_window = [
            window for window in driver.window_handles
            if window != original_window
        ][0]

        driver.switch_to.window(new_window)

        assert order_page.wait.until(
            lambda d: "dzen.ru" in d.current_url
        )
