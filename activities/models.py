import datetime

from django.conf import settings
from django.db import models

from .activity_calculator import CarbonCalculator, InvalidActivityInputException, month_key


class InvalidActivityInputExceptionWrapper(InvalidActivityInputException):
    """Kept for backwards compatibility; use InvalidActivityInputException from calculator."""


INVALID_ACTIVITY_INPUT = "Invalid activity input"


class Activity(models.Model):
    class ActivityTypes(models.TextChoices):
        Car = "Car", "Car"
        Bike = "Bike", "Bike"
        Bus = "Bus", "Bus"
        Train = "Train", "Train"
        Flight = "Flight", "Flight"
        Electricity = "Electricity", "Electricity"
        LPG = "LPG", "LPG"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="activities"
    )
    activity_type = models.CharField(max_length=20, choices=ActivityTypes.choices)

    # numeric distance or units entered by user
    distance_or_units = models.DecimalField(max_digits=12, decimal_places=3)
    date = models.DateField()

    # calculated automatically
    co2_kg = models.DecimalField(max_digits=12, decimal_places=3, editable=False, default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Calculate CO2 automatically (requirement #12)
        calculator = CarbonCalculator()
        self.co2_kg = calculator.calculate_co2_kg(self.activity_type, self.distance_or_units)
        return super().save(*args, **kwargs)

    @property
    def month_key(self) -> str:
        return month_key(self.date)

