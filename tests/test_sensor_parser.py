import pytest

from src.sensor_parser import is_voltage_valid


def test_nominal_voltage_passes():
    assert is_voltage_valid(3300) is True


def test_out_of_range_voltage_fails():
    assert is_voltage_valid(2900) is False
    assert is_voltage_valid(3600) is False


def test_negative_voltage_raises():
    with pytest.raises(ValueError):
        is_voltage_valid(-50)