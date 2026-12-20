from pages.base_page import BasePage


class CreateUserPage(BasePage):

    @property
    def first_name_send_field(self):
        return self.find('input[id="first_name_send"]')

    @property
    def last_name_send_field(self):
        return self.find('input[id="last_name_send"]')

    @property
    def age_send_field(self):
        return self.find('input[id="age_send"]')


    def open(self):
        pass

    def check_open_page(self):
        pass
