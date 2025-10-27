from math import gcd

class Fraction:
    def __init__(self, numerator: int, denominator: int):
        if not isinstance(numerator, int) or not isinstance(denominator, int):
            raise TypeError("Числитель и знаменатель должны быть целыми числами")
        if denominator == 0:
            raise ValueError("Знаменатель не может быть нулем")
        self.numerator = numerator
        self.denominator = denominator
        self._reduce()

    def _reduce(self):
        common = gcd(self.numerator, self.denominator)
        self.numerator //= common
        self.denominator //= common
        if self.denominator < 0:
            self.numerator *= -1
            self.denominator *= -1

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __add__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError("Можно складывать только Fraction")
        new_num = self.numerator * other.denominator + other.numerator * self.denominator
        new_den = self.denominator * other.denominator
        return Fraction(new_num, new_den)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError("Можно вычитать только Fraction")
        new_num = self.numerator * other.denominator - other.numerator * self.denominator
        new_den = self.denominator * other.denominator
        return Fraction(new_num, new_den)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError("Можно умножать только Fraction")
        new_num = self.numerator * other.numerator
        new_den = self.denominator * other.denominator
        return Fraction(new_num, new_den)

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError("Можно делить только Fraction")
        if other.numerator == 0:
            raise ZeroDivisionError("Деление на ноль")
        new_num = self.numerator * other.denominator
        new_den = self.denominator * other.numerator
        return Fraction(new_num, new_den)

    def to_float(self):
        return self.numerator / self.denominator

    @classmethod
    def from_float(cls, value: float, tolerance=1e-10):
        if not isinstance(value, float):
            raise TypeError("Нужно передать float")
        from fractions import Fraction as PyFraction
        frac = PyFraction(value).limit_denominator()
        return cls(frac.numerator, frac.denominator)


a = Fraction(4, 6)
print(a)
b = Fraction(3, 4)
print(a + b)
print(a * b)
print((a / b).to_float())
c = Fraction.from_float(0.75)
print(c)
