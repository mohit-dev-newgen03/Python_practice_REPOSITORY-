from discount_calculator import calculate_discount
import pytest

def test_normal_discount():
    assert calculate_discount(100, 20) == 80.0
    assert calculate_discount(1200, 30) == 840.0

def test_boundary_conditions():
    assert calculate_discount(2000, 100) == 0.0
    assert calculate_discount(350, 0) == 350.0

def test_invalid_price():
    with pytest.raises(ValueError, match="Price cannot be zero or negative"):
        calculate_discount(0, 10)
    with pytest.raises(ValueError, match="Price cannot be zero or negative"):
        calculate_discount(-1, 10)    
    with pytest.raises(ValueError, match="could not convert string to float: 'str'"):
        calculate_discount("str", 10)        

def test_invalid_discount():
    with pytest.raises(ValueError, match="Discount must below to '100'"):
        calculate_discount(100, -10)
    with pytest.raises(ValueError, match="Discount must below to '100'"):
        calculate_discount(100, 200)
    with pytest.raises(ValueError, match="could not convert string to float: 'str'"):
        calculate_discount(100, "str")        