
from pages.base_page import BasePage
import data


class MainPage(BasePage):

    def open(self):
        self.open_page(data.URL)

        cookie_buttons = self.find_elements(
            data.COOKIE_BUTTON
        )

        if cookie_buttons:
            self.click_element(data.COOKIE_BUTTON)

    def click_question(self, question_number):
        question_locator = (
            data.QUESTION[0],
            data.QUESTION[1].format(question_number)
        )
        self.click_element(question_locator)

    def get_answer(self, question_number):
        answer_locator = (
            data.ANSWER[0],
            data.ANSWER[1].format(question_number)
        )
        return self.wait_until_visible(answer_locator).text
