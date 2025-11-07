from calculator import add, sub, mul, div, power
import pytest # type: ignore

def test_add():
    assert add(2, 2) == 4
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_sub():
    assert sub(5, 3) == 2
    assert sub(10, 10) == 0

def test_mul():
    assert mul(3, 4) == 12
    assert mul(0, 5) == 0

def test_div():
    assert div(10, 2) == 5
    assert div(1, 1) == 1

def test_div_zero():
    with pytest.raises(ValueError):
        div(1, 0)

def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1