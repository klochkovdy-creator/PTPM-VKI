from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class CalculatorPage:
    
    _URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"
    
    _FIRST_NUMBER = (By.CSS_SELECTOR, "input[ng-model='first']")
    _SECOND_NUMBER = (By.CSS_SELECTOR, "input[ng-model='second']")
    _OPERATION_SELECT = (By.CSS_SELECTOR, "select[ng-model='operator']")
    _GO_BUTTON = (By.ID, "gobutton")
    _RESULT = (By.CSS_SELECTOR, "h2.ng-binding")
    
    def __init__(self, driver):
        self.driver = driver
    
    def open(self):
        self.driver.get(self._URL)
    
    def enter_first_number(self, number):
        element = self.driver.find_element(*self._FIRST_NUMBER)
        element.clear()
        element.send_keys(str(number))
    
    def enter_second_number(self, number):
        element = self.driver.find_element(*self._SECOND_NUMBER)
        element.clear()
        element.send_keys(str(number))
    
    def select_operation(self, operation):
        element = self.driver.find_element(*self._OPERATION_SELECT)
        select = Select(element)
        select.select_by_visible_text(operation)
    
    def click_go(self):
        self.driver.find_element(*self._GO_BUTTON).click()
    
    def get_result(self):
        return self.driver.find_element(*self._RESULT).text
    
    def calculate(self, first_num, operation, second_num):
        self.enter_first_number(first_num)
        self.select_operation(operation)
        self.enter_second_number(second_num)
        self.click_go()
        return self.get_result()
