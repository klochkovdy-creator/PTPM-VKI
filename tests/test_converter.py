import unittest
from src.converter import Converter


class TestConverterBoundaryValues(unittest.TestCase):
    
    def test_upper_boundary_plus_infinity(self):
        self.assertEqual(Converter.do(100.7), 1000)
        self.assertEqual(Converter.do(100.8), 1000)
        self.assertEqual(Converter.do(1000.0), 1000)
        self.assertEqual(Converter.do(999999.9), 1000)
    
    def test_upper_boundary_just_below(self):
        self.assertEqual(Converter.do(100.6), 100)
        self.assertEqual(Converter.do(100.5), 100)
    
    def test_positive_range_boundaries(self):
        self.assertEqual(Converter.do(0.1), 0)
        self.assertEqual(Converter.do(1.0), 1)
        self.assertEqual(Converter.do(99.9), 99)
        self.assertEqual(Converter.do(50.5), 50)
    
    def test_zero_raises_exception(self):
        with self.assertRaises(ValueError) as context:
            Converter.do(0.0)
        self.assertIn("не может быть равен 0.0", str(context.exception))
    
    def test_negative_range_upper_boundary(self):
        self.assertEqual(Converter.do(-30.4), int(-30.4) - 5)
        self.assertEqual(Converter.do(-30.3), int(-30.3) - 5)
    
    def test_negative_range_lower_boundary(self):
        self.assertEqual(Converter.do(-0.1), int(-0.1) - 5)
        self.assertEqual(Converter.do(-0.9), int(-0.9) - 5)
    
    def test_negative_range_transition(self):
        self.assertEqual(Converter.do(-30.5), -2000)
        self.assertEqual(Converter.do(-30.6), -2000)
    
    def test_lower_boundary_minus_infinity(self):
        self.assertEqual(Converter.do(-31.0), -2000)
        self.assertEqual(Converter.do(-100.0), -2000)
        self.assertEqual(Converter.do(-999999.9), -2000)


class TestConverterPositiveScenarios(unittest.TestCase):
    
    def test_large_positive_values(self):
        self.assertEqual(Converter.do(200.5), 1000)
        self.assertEqual(Converter.do(500.7), 1000)
        self.assertEqual(Converter.do(10000.1), 1000)
    
    def test_small_positive_values(self):
        self.assertEqual(Converter.do(1.5), 1)
        self.assertEqual(Converter.do(5.9), 5)
        self.assertEqual(Converter.do(10.1), 10)
    
    def test_mid_positive_values(self):
        self.assertEqual(Converter.do(25.3), 25)
        self.assertEqual(Converter.do(50.0), 50)
        self.assertEqual(Converter.do(75.8), 75)


class TestConverterNegativeScenarios(unittest.TestCase):
    
    def test_small_negative_values(self):
        self.assertEqual(Converter.do(-1.0), int(-1.0) - 5)
        self.assertEqual(Converter.do(-5.5), int(-5.5) - 5)
        self.assertEqual(Converter.do(-10.9), int(-10.9) - 5)
        self.assertEqual(Converter.do(-29.9), int(-29.9) - 5)
    
    def test_large_negative_values(self):
        self.assertEqual(Converter.do(-40.0), -2000)
        self.assertEqual(Converter.do(-100.5), -2000)
        self.assertEqual(Converter.do(-500.7), -2000)
        self.assertEqual(Converter.do(-10000.1), -2000)


class TestConverterEdgeCases(unittest.TestCase):
    
    def test_fractional_truncation_positive(self):
        self.assertEqual(Converter.do(10.1), 10)
        self.assertEqual(Converter.do(10.5), 10)
        self.assertEqual(Converter.do(10.9), 10)
        self.assertEqual(Converter.do(99.1), 99)
        self.assertEqual(Converter.do(99.9), 99)
    
    def test_fractional_truncation_negative(self):
        self.assertEqual(Converter.do(-1.1), int(-1.1) - 5)
        self.assertEqual(Converter.do(-1.5), int(-1.5) - 5)
        self.assertEqual(Converter.do(-1.9), int(-1.9) - 5)
        self.assertEqual(Converter.do(-29.1), int(-29.1) - 5)
        self.assertEqual(Converter.do(-29.9), int(-29.9) - 5)
    
    def test_exact_boundary_100_7(self):
        self.assertEqual(Converter.do(100.7), 1000)
    
    def test_exact_boundary_minus_30_4(self):
        self.assertEqual(Converter.do(-30.4), int(-30.4) - 5)
    
    def test_exact_boundary_minus_30_5(self):
        self.assertEqual(Converter.do(-30.5), -2000)


class TestConverterExceptionHandling(unittest.TestCase):
    
    def test_zero_exact(self):
        with self.assertRaises(ValueError):
            Converter.do(0.0)
    
    def test_zero_positive(self):
        with self.assertRaises(ValueError):
            Converter.do(+0.0)
    
    def test_zero_negative(self):
        with self.assertRaises(ValueError):
            Converter.do(-0.0)


if __name__ == '__main__':
    unittest.main()
