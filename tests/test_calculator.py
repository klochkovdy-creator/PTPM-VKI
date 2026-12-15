import unittest
from selenium import webdriver
from pages.calculator_page import CalculatorPage


class TestCalculator(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(10)
        self.calculator = CalculatorPage(self.driver)
        self.calculator.open()
    
    def tearDown(self):
        self.driver.quit()
    
    def test_addition(self):
        result = self.calculator.calculate(5, "+", 3)
        self.assertEqual(result, "8")
    
    def test_subtraction(self):
        result = self.calculator.calculate(10, "-", 4)
        self.assertEqual(result, "6")
    
    def test_multiplication(self):
        result = self.calculator.calculate(7, "*", 6)
        self.assertEqual(result, "42")
    
    def test_division(self):
        result = self.calculator.calculate(20, "/", 4)
        self.assertEqual(result, "5")
    
    def test_modulo(self):
        result = self.calculator.calculate(10, "%", 3)
        self.assertEqual(result, "1")
    
    def test_addition_negative_numbers(self):
        result = self.calculator.calculate(-5, "+", -3)
        self.assertEqual(result, "-8")
    
    def test_multiplication_by_zero(self):
        result = self.calculator.calculate(10, "*", 0)
        self.assertEqual(result, "0")
    
    def test_division_by_zero(self):
        result = self.calculator.calculate(10, "/", 0)
        self.assertIn("Infinity", result)


if __name__ == '__main__':
    unittest.main()
