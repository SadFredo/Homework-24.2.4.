import pytest

from app.calculator import Calculator

class TestCalculator:

    def setup_method(self):
        self.calc = Calculator()

    def test_adding_positive(self):
        result = self.calc.adding(10, 5)
        assert result == 15

    def test_subtraction_positive(self):
        result = self.calc.subtraction(10, 3)
        assert result == 7

    def test_multiplication_positive(self):
        result = self.calc.multiplication(4, 5)
        assert result == 20

    def test_division_positive(self):
        result = self.calc.division(15, 3)
        assert result == 5

    def teardown_method(self):
        print("Тест завершен")


