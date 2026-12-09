import unittest
from src.converter import Converter


class TestConverterBoundaryValues(unittest.TestCase):
    """Тесты граничных значений для всех диапазонов."""
    
    def test_upper_boundary_plus_infinity(self):
        """x >= 100.7 -> 1000"""
        self.assertEqual(Converter.do(100.7), 1000)
        self.assertEqual(Converter.do(100.8), 1000)
        self.assertEqual(Converter.do(1000.0), 1000)
        self.assertEqual(Converter.do(999999.9), 1000)
    
    def test_upper_boundary_just_below(self):
        """x < 100.7 (граница с диапазоном (0; 100.7))"""
        self.assertEqual(Converter.do(100.6), 100)
        self.assertEqual(Converter.do(100.5), 100)
    
    def test_positive_range_boundaries(self):
        """0 < x < 100.7 -> int(x)"""
        self.assertEqual(Converter.do(0.1), 0)
        self.assertEqual(Converter.do(1.0), 1)
        self.assertEqual(Converter.do(99.9), 99)
        self.assertEqual(Converter.do(50.5), 50)
    
    def test_zero_raises_exception(self):
        """x == 0.0 -> ValueError"""
        with self.assertRaises(ValueError) as context:
            Converter.do(0.0)
        self.assertIn("не может быть равен 0.0", str(context.exception))
    
    def test_negative_range_upper_boundary(self):
        """x >= -30.4 (верхняя граница [-30.4; 0))"""
        self.assertEqual(Converter.do(-30.4), int(-30.4) - 5)
        self.assertEqual(Converter.do(-30.3), int(-30.3) - 5)
    
    def test_negative_range_lower_boundary(self):
        """x < 0 (нижняя граница диапазона [-30.4; 0))"""
        self.assertEqual(Converter.do(-0.1), int(-0.1) - 5)
        self.assertEqual(Converter.do(-0.9), int(-0.9) - 5)
    
    def test_negative_range_transition(self):
        """x <= -30.5 (граница с диапазоном (-∞; -30.5])"""
        self.assertEqual(Converter.do(-30.5), -2000)
        self.assertEqual(Converter.do(-30.6), -2000)
    
    def test_lower_boundary_minus_infinity(self):
        """x <= -30.5 -> -2000"""
        self.assertEqual(Converter.do(-31.0), -2000)
        self.assertEqual(Converter.do(-100.0), -2000)
        self.assertEqual(Converter.do(-999999.9), -2000)


class TestConverterPositiveScenarios(unittest.TestCase):
    """Положительные тестовые сценарии."""
    
    def test_large_positive_values(self):
        """Большие положительные значения"""
        self.assertEqual(Converter.do(200.5), 1000)
        self.assertEqual(Converter.do(500.7), 1000)
        self.assertEqual(Converter.do(10000.1), 1000)
    
    def test_small_positive_values(self):
        """Малые положительные значения"""
        self.assertEqual(Converter.do(1.5), 1)
        self.assertEqual(Converter.do(5.9), 5)
        self.assertEqual(Converter.do(10.1), 10)
    
    def test_mid_positive_values(self):
        """Средние положительные значения"""
        self.assertEqual(Converter.do(25.3), 25)
        self.assertEqual(Converter.do(50.0), 50)
        self.assertEqual(Converter.do(75.8), 75)


class TestConverterNegativeScenarios(unittest.TestCase):
    """Отрицательные тестовые сценарии."""
    
    def test_small_negative_values(self):
        """Малые отрицательные значения [-30.4; 0)"""
        self.assertEqual(Converter.do(-1.0), int(-1.0) - 5)
        self.assertEqual(Converter.do(-5.5), int(-5.5) - 5)
        self.assertEqual(Converter.do(-10.9), int(-10.9) - 5)
        self.assertEqual(Converter.do(-29.9), int(-29.9) - 5)
    
    def test_large_negative_values(self):
        """Большие отрицательные значения <= -30.5"""
        self.assertEqual(Converter.do(-40.0), -2000)
        self.assertEqual(Converter.do(-100.5), -2000)
        self.assertEqual(Converter.do(-500.7), -2000)
        self.assertEqual(Converter.do(-10000.1), -2000)


class TestConverterEdgeCases(unittest.TestCase):
    """Тесты крайних случаев и специальных значений."""
    
    def test_fractional_truncation_positive(self):
        """Проверка отбрасывания дробной части для положительных"""
        self.assertEqual(Converter.do(10.1), 10)
        self.assertEqual(Converter.do(10.5), 10)
        self.assertEqual(Converter.do(10.9), 10)
        self.assertEqual(Converter.do(99.1), 99)
        self.assertEqual(Converter.do(99.9), 99)
    
    def test_fractional_truncation_negative(self):
        """Проверка отбрасывания дробной части для отрицательных"""
        self.assertEqual(Converter.do(-1.1), int(-1.1) - 5)
        self.assertEqual(Converter.do(-1.5), int(-1.5) - 5)
        self.assertEqual(Converter.do(-1.9), int(-1.9) - 5)
        self.assertEqual(Converter.do(-29.1), int(-29.1) - 5)
        self.assertEqual(Converter.do(-29.9), int(-29.9) - 5)
    
    def test_exact_boundary_100_7(self):
        """Точная граница 100.7"""
        self.assertEqual(Converter.do(100.7), 1000)
    
    def test_exact_boundary_minus_30_4(self):
        """Точная граница -30.4"""
        self.assertEqual(Converter.do(-30.4), int(-30.4) - 5)
    
    def test_exact_boundary_minus_30_5(self):
        """Точная граница -30.5"""
        self.assertEqual(Converter.do(-30.5), -2000)


class TestConverterExceptionHandling(unittest.TestCase):
    """Тесты обработки исключений."""
    
    def test_zero_exact(self):
        """Точное значение 0.0"""
        with self.assertRaises(ValueError):
            Converter.do(0.0)
    
    def test_zero_positive(self):
        """Положительный ноль (если существует)"""
        with self.assertRaises(ValueError):
            Converter.do(+0.0)
    
    def test_zero_negative(self):
        """Отрицательный ноль (если существует)"""
        with self.assertRaises(ValueError):
            Converter.do(-0.0)


if __name__ == '__main__':
    unittest.main()
