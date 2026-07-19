import datetime
import math


# Emission factors are stored in a Python dictionary (requirement #6).
# Units:
# - Car/Bike/Bus/Train: kg CO2 per km (or km equivalent)
# - Flight: kg CO2 per passenger-km (simplified)
# - Electricity: kg CO2 per kWh
# - LPG: kg CO2 per kg
EMISSION_FACTORS_KG = {
    "Car": 0.192,         # simplified
    "Bike": 0.0,          # operational emissions ~ 0 for calculator
    "Bus": 0.105,         # simplified per km
    "Train": 0.041,      # simplified per km
    "Flight": 0.254,     # simplified per passenger-km
    "Electricity": 0.233,  # kg CO2 per kWh (grid)
    "LPG": 3.0,           # simplified kg CO2 per kg LPG
}


class InvalidActivityInputException(Exception):
    pass


class CarbonCalculator:
    """Computes CO2 emissions for activities."""

    def __init__(self, emission_factors=None):
        self.emission_factors = emission_factors or dict(EMISSION_FACTORS_KG)

    def calculate_co2_kg(self, activity_type: str, distance_or_units: float) -> float:
        if activity_type not in self.emission_factors:
            raise InvalidActivityInputException(f"Invalid activity type: {activity_type}")

        try:
            value = float(distance_or_units)
        except (TypeError, ValueError):
            raise InvalidActivityInputException("distance_or_units must be numeric")

        if value <= 0:
            raise InvalidActivityInputException("distance_or_units must be > 0")

        factor = self.emission_factors[activity_type]

        # Use math module for calculations (requirement #9).
        co2 = value * factor
        return math.floor(co2 * 100) / 100  # round down to 2 decimals deterministically


def month_key(d: datetime.date) -> str:
    """Monthly grouping key using datetime module (requirement #10)."""
    return f"{d.year:04d}-{d.month:02d}"

