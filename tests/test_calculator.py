import pytest
from calculator import evaluate_expression

def test_addition():
    assert evaluate_expression("1+2") == 3

def test_subtraction():
    assert evaluate_expression("5-2") == 3

def test_multiplication():
    assert evaluate_expression("3*4") == 12

def test_division():
    assert evaluate_expression("10/2") == 5

def test_mixed_operations():
    assert evaluate_expression("2+3*4") == 14

def test_whitespace():
    assert evaluate_expression(" 1 + 2 ") == 3

def test_division_by_zero():
    with pytest.raises(ValueError):
        evaluate_expression("10/0")

def test_invalid_expression():
    with pytest.raises(ValueError):
        evaluate_expression("1+*2")

def test_unsupported_characters():
    with pytest.raises(ValueError):
        evaluate_expression("a+b")
