class Calculator:

    def adding(self, a, b):
        """Сложение двух чисел"""
        return a + b

    def subtraction(self, a, b):
        """Вычитание двух чисел"""
        return a - b

    def multiplication(self, a, b):
        """Умножение двух чисел"""
        return a * b

    def division(self, a, b):
        """Деление двух чисел"""
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b
