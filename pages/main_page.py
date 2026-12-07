
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:

    URL = "https://qa-scooter.praktikum-services.ru/"

    # Кнопка согласия на использование cookies
    COOKIE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='да все привыкли']"
    )

    # Вопросы раздела «Вопросы о важном»
    QUESTION = (
        By.ID,
        "accordion__heading-{}"
    )

    # Ответы на вопросы
    ANSWER = (
        By.ID,
        "accordion__panel-{}"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

        # Закрываем окно cookies, если оно появилось
        cookie_buttons = self.driver.find_elements(
            *self.COOKIE_BUTTON
        )

        if cookie_buttons:
            self.wait.until(
                EC.element_to_be_clickable(self.COOKIE_BUTTON)
            ).click()

    def click_question(self, question_number):
        question = self.wait.until(
            EC.element_to_be_clickable(
                (
                    self.QUESTION[0],
                    self.QUESTION[1].format(question_number)
                )
            )
        )
        question.click()

    def get_answer(self, question_number):
        answer = self.wait.until(
            EC.visibility_of_element_located(
                (
                    self.ANSWER[0],
                    self.ANSWER[1].format(question_number)
                )
            )
        )
        return answer.text
