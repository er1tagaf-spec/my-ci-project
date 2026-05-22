

import pytest
from mymodule.calculator import add, subtract, multiply, divide


class TestCalculator:

    def test_add(self):
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        assert add(2.5, 3.5) == 6.0

    def test_subtract(self):
        assert subtract(5, 3) == 2
        assert subtract(0, 5) == -5
        assert subtract(-2, -3) == 1

    def test_multiply(self):
        assert multiply(4, 3) == 12
        assert multiply(-2, 5) == -10
        assert multiply(0, 100) == 0
        assert multiply(2.5, 4) == 10.0

    def test_divide(self):
        assert divide(10, 2) == 5
        assert divide(9, 3) == 3
        assert divide(7, 2) == 3.5

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Деление на ноль невозможно"):
            divide(10, 0)

    @pytest.mark.parametrize("a,b,expected", [
        (1, 2, 3),
        (10, 20, 30),
        (100, 200, 300)
    ])
    def test_add_parametrized(self, a, b, expected):
        assert add(a, b) == expected
