import re

from django import forms

from .models import Activity, INVALID_ACTIVITY_INPUT


NUMERIC_REGEX = re.compile(r"^(?:\d+(?:\.\d+)?|\d+\.\d+)$")


class ActivityForm(forms.ModelForm):
    """Form for adding/editing activities.

    distance_or_units validation rules (per requirements):
    - Accept positive integers and decimal numbers (e.g. 5, 12.5, 100.75)
    - Reject negative numbers
    - Reject zero
    - Reject non-numeric values
    """

    # Override model field with regex-backed validation.
    distance_or_units = forms.CharField(
        label="Distance / Units",
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. 12.5"}),
    )

    class Meta:
        model = Activity
        fields = ["activity_type", "distance_or_units", "date"]
        widgets = {
            "activity_type": forms.Select(attrs={"class": "form-select"}),
            "date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }

    def clean_distance_or_units(self):
        raw = (self.cleaned_data.get("distance_or_units") or "").strip()

        if not NUMERIC_REGEX.match(raw):
            raise forms.ValidationError(
                "Enter a positive number (decimals allowed), e.g. 12.5."
            )

        try:
            value = float(raw)
        except (TypeError, ValueError):
            raise forms.ValidationError("Invalid numeric value.")

        if value <= 0:
            raise forms.ValidationError("Value must be greater than 0.")

        # We keep it as string->float for calculator/model save.
        return raw

    def save(self, commit=True, user=None):
        instance = super().save(commit=False)
        if user is not None:
            instance.user = user

        # Convert to float for co2 calculation and storage.
        instance.distance_or_units = float(self.cleaned_data["distance_or_units"])

        # co2_kg is computed in model save().
        if commit:
            instance.save()
        return instance

