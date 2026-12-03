def is_voltage_valid(voltage_mv: int, min_mv: int = 3100, max_mv: int = 3500) -> bool:
    """Validate that a sensor rail voltage is within allowed millivolt bounds."""
    if voltage_mv < 0:
        raise ValueError("Voltage reading cannot be negative")
    return min_mv <= voltage_mv <= max_mv