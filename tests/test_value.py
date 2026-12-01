from microgpt_tr.value import Value
import pytest


def test_add_gradients():
    x= Value(2.0)
    y= Value(3.0)

    result = x+y
    result.backward()

    assert x.grad == 1.0
    assert y.grad == 1.0

def test_multiply_gradients():
    x = Value(2.0)
    y = Value(3.0)

    result = x * y
    result.backward()

    assert x.grad == 3.0
    assert y.grad == 2.0


def test_power_gradient():
    x = Value(2.0)

    result = x ** 3
    result.backward()

    assert x.grad == 12.0

def test_log_gradient():
    x = Value(2.0)
    result = x.log()

    result.backward()

    assert x.grad == 0.5


def test_exp_gradient():
    x = Value(1.0)
    result = x.exp()

    result.backward()

    assert abs(x.grad - 2.718281828459045) < 1e-12

def test_relu_gradient():
    x = Value(2.0)
    result = x.relu()

    result.backward()

    assert x.grad == 1.0

def test_relu_gradient_for_negative_input():
    x = Value(-2.0)
    result = x.relu()

    result.backward()

    assert x.grad == 0.0

def test_backward_matches_numeric_gradient():
    x_value = 1.5
    h = 1e-5

    x = Value(x_value)
    result = x**3 + 2 * x**2 - x
    result.backward()

    def calculate(value):
        return value**3 + 2 * value**2 - value

    numeric_gradient = (
        calculate(x_value + h) - calculate(x_value - h)
    ) / (2 * h)

    assert x.grad == pytest.approx(numeric_gradient, abs=1e-6)