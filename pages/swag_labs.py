from pages.base_page import BasePage
from selenium.common.exceptions import NoSuchElementException




class SwagLabs(BasePage):

    def exist_icon(self):
        try:
            self.find_element('div.login_logo')

        except NoSuchElementException:
            return False
        return True

    def exist_username_field(self):
        try:
            self.find_element('input#user-name')
        except NoSuchElementException:
            return False
        return True

    def exist_password_field(self):
        try:
            self.find_element('input#password')
        except NoSuchElementException:
            return False
        return True