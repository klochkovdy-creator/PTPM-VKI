from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time


class CalculatorPage:
    
    _URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"
    
    _FIRST_NUMBER = (By.CSS_SELECTOR, "input[ng-model='first']")
    _SECOND_NUMBER = (By.CSS_SELECTOR, "input[ng-model='second']")
    _OPERATION_SELECT = (By.CSS_SELECTOR, "select[ng-model='operator']")
    _RESULT = (By.TAG_NAME, "h2")
    
    def __init__(self, driver):
        self.driver = driver
    
    def open(self):
        self.driver.get(self._URL)
        time.sleep(1)
    
    def enter_first_number(self, number):
        element = self.driver.find_element(*self._FIRST_NUMBER)
        element.clear()
        element.send_keys(str(number))
        time.sleep(0.3)
    
    def enter_second_number(self, number):
        element = self.driver.find_element(*self._SECOND_NUMBER)
        element.clear()
        element.send_keys(str(number))
        time.sleep(0.3)
    
    def select_operation(self, operation):
        element = self.driver.find_element(*self._OPERATION_SELECT)
        select = Select(element)
        select.select_by_visible_text(operation)
        time.sleep(0.5)
    
    def get_result(self):
        result_text = self.driver.find_element(*self._RESULT).text
        return result_text.split('=')[-1].strip()
    
    def calculate(self, first_num, operation, second_num):
        self.enter_first_number(first_num)
        self.select_operation(operation)
        self.enter_second_number(second_num)
        time.sleep(0.5)
        return self.get_result()
