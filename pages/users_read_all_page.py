import re
import allure
from pages.base_page import BasePage


class ReadAllPage(BasePage):


    @allure.step(f'Получение данных из колонки')
    def sort_cells(self, cells_number):
        return self.find(f'tbody tr td:nth-child({cells_number})')


    @allure.step(f'Клик по кнопке сортировки')
    def sort_btn(self, btn_number):
        self.find(f'.btn-group button:nth-child({btn_number})').click()
        return self


    @allure.step(f'Сортировка')
    def sorting(self, cells_number):
        if cells_number in (1, 4):
            attribute_list = [int(x) for x in self.sort_cells(cells_number).all_inner_texts()]
        elif cells_number == 6:
            attribute_list = [float(x) for x in self.sort_cells(cells_number).all_inner_texts()]
        else:
            attribute_list = [x for x in self.sort_cells(cells_number).all_inner_texts()]
            attribute_list = [name.strip() for name in attribute_list]
            attribute_list = [name for name in attribute_list if re.fullmatch(r"^[а-яА-ЯёЁa-zA-Z]+$", name)]
        return attribute_list


    @allure.step(f'Ожидание стрелки ↑ на кнопке сортировки')
    def wait_arrow_asc(self, btn_number):
        self.check_contain_text("↑", self.find(f'.btn-group button:nth-child({btn_number})'))
        return self


    @allure.step(f'Ожидание стрелки ↓ на кнопке сортировки')
    def wait_arrow_desc(self, btn_number):
        self.check_contain_text("↓", self.find(f'.btn-group button:nth-child({btn_number})'))
        return self

