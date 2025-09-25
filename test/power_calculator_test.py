from src.power_calculator import Calculator

import pytest


scenario_power_of_zero = [
    (0, 0, 1),
    (1, 0, 1),
    (3, 0, 1),
    (45, 0, 1),
    (123, 0, 1) 
]
@pytest.mark.parametrize("base, exponent, expected", scenario_power_of_zero)
def test_power_of_zero(base, exponent, expected):
    """Test of bases elevated to zero"""
    assert Calculator.calculate(base, exponent) == expected

scenario_power_of_one = [
    (0, 1, 0),
    (5, 1, 5),
    (1, 1, 1),
    (39, 1, 39),
    (122, 1, 122)
]
@pytest.mark.parametrize("base, exponent, expected", scenario_power_of_one)
def test_power_of_one(base, exponent, expected):
    """Test of bases elevated to one"""
    assert Calculator.calculate(base, exponent) == expected

scenario_arbitrary = [
    (12, 2, 144),
    (2, 2, 4),
    (14, 5, 537824),
    (123, 2, 15129),
    (55, 6, 27680640625)
]
@pytest.mark.parametrize("base, exponent, expected", scenario_arbitrary)
def test_arbitrary(base, exponent, expected):
    """Test of arbitrary power calculations"""
    assert Calculator.calculate(base, exponent) == expected
