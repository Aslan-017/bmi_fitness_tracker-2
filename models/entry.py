"""
Entry models - WeightEntry and BMIEntry.
Demonstrates: Inheritance (BMIEntry extends WeightEntry), encapsulation.
"""

from datetime import date


class WeightEntry:
    """Stores a single weight log entry."""

    def __init__(self, weight_kg: float, entry_date: str = None):
        self._weight_kg = weight_kg
        self._date = entry_date or str(date.today())

    @property
    def weight_kg(self):
        return self._weight_kg

    @property
    def entry_date(self):
        return self._date

    def to_dict(self):
        return {"weight_kg": self._weight_kg, "date": self._date}

    def get_summary(self):
        """Polymorphic method."""
        return f"[{self._date}] Weight: {self._weight_kg:.1f} kg"

    def __str__(self):
        return self.get_summary()


class BMIEntry(WeightEntry):
    """
    Extends WeightEntry to also store BMI value.
    Demonstrates: Inheritance (BMIEntry → WeightEntry).
    """

    # BMI category thresholds
    CATEGORIES = [
        (18.5, "Underweight"),
        (25.0, "Normal weight"),
        (30.0, "Overweight"),
        (float("inf"), "Obese"),
    ]

    def __init__(self, weight_kg: float, height_cm: float, entry_date: str = None):
        super().__init__(weight_kg, entry_date)
        self.__height_cm = height_cm
        self.__bmi = self.__calculate_bmi()

    def __calculate_bmi(self) -> float:
        """Private method — encapsulation."""
        height_m = self.__height_cm / 100
        return round(self._weight_kg / (height_m ** 2), 2)

    @property
    def bmi(self):
        return self.__bmi

    @property
    def category(self):
        for threshold, label in self.CATEGORIES:
            if self.__bmi < threshold:
                return label
        return "Obese"

    def get_summary(self):
        """Overrides WeightEntry.get_summary() — Polymorphism."""
        return (f"[{self._date}] Weight: {self._weight_kg:.1f} kg | "
                f"BMI: {self.__bmi:.2f} ({self.category})")

    def to_dict(self):
        data = super().to_dict()
        data.update({"bmi": self.__bmi, "category": self.category,
                     "height_cm": self.__height_cm})
        return data
