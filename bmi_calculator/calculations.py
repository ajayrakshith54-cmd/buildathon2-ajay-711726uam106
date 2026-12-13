"""BMI calculations and adult category labels."""

import math


def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    """Return BMI from weight in kilograms and height in centimeters."""
    if not math.isfinite(weight_kg) or not math.isfinite(height_cm):
        raise ValueError("Weight and height must be finite numbers.")
    if weight_kg <= 0 or height_cm <= 0:
        raise ValueError("Weight and height must be greater than zero.")

    height_m = height_cm / 100
    return weight_kg / (height_m * height_m)


def bmi_category(bmi: float) -> str:
    """Return the standard adult BMI category for a positive BMI value."""
    if not math.isfinite(bmi) or bmi <= 0:
        raise ValueError("BMI must be a finite number greater than zero.")
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Healthy range"
    if bmi < 30:
        return "Overweight"
    return "Obesity"


def healthy_weight_range(height_cm: float) -> tuple[float, float]:
    """Return the weight range in kilograms for adult BMI 18.5–24.9."""
    if not math.isfinite(height_cm) or height_cm <= 0:
        raise ValueError("Height must be a finite number greater than zero.")

    height_m = height_cm / 100
    height_squared = height_m * height_m
    return 18.5 * height_squared, 24.9 * height_squared
