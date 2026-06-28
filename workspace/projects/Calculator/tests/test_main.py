import pytest
from calculator import Calculator

@pytest.fixture()
def calculator():
    return Calculator()

def test_add(calculator):
    assert calculator.add(2, 3) == 5

def test_subtract(calculator):
    assert calculator.subtract(5, 1) == 4

def test_multiply(calculator):
    assert calculator.multiply(4, 5) == 20

def test_divide(calculator):
    assert calculator.divide(10, 2) == 5

def test_invalid_operation(calculator):
    with pytest.raises(Exception):
        calculator.undefined_operation(2, 3)