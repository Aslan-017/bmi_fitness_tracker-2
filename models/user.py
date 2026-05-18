"""
User model - represents a fitness tracker user.
Demonstrates: Core OOP, encapsulation, inheritance base
"""


class BaseProfile:
    """Base class for all user profiles. Demonstrates inheritance."""

    def __init__(self, name: str, age: int):
        self._name = name        # encapsulation: protected attribute
        self._age = age

    @property
    def name(self):
        return self._name

    @property
    def age(self):
        return self._age

    def get_info(self):
        """Polymorphic method - overridden in child classes."""
        return f"Name: {self._name}, Age: {self._age}"


class User(BaseProfile):
    """
    Represents a registered fitness tracker user.
    Inherits from BaseProfile (demonstrates Inheritance).
    """

    def __init__(self, name: str, age: int, height_cm: float, gender: str):
        super().__init__(name, age)          # call parent __init__
        self.__height_cm = height_cm         # private attribute (encapsulation)
        self.__gender = gender
        self.__entries = []                  # association: User HAS entries

    # ── getters (encapsulation) ───────────────────────────────────────────────
    @property
    def height_cm(self):
        return self.__height_cm

    @property
    def gender(self):
        return self.__gender

    @property
    def entries(self):
        return list(self.__entries)          # return copy, not reference

    # ── methods ──────────────────────────────────────────────────────────────
    def add_entry(self, entry):
        """Association: User manages WeightEntry objects."""
        self.__entries.append(entry)

    def get_info(self):
        """Overrides BaseProfile.get_info() — Polymorphism."""
        return (f"Name: {self._name} | Age: {self._age} | "
                f"Height: {self.__height_cm} cm | Gender: {self.__gender}")

    def to_dict(self):
        """Serialize user to dictionary for JSON storage."""
        return {
            "name": self._name,
            "age": self._age,
            "height_cm": self.__height_cm,
            "gender": self.__gender
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Deserialize user from dictionary (factory method)."""
        return cls(
            name=data["name"],
            age=data["age"],
            height_cm=data["height_cm"],
            gender=data["gender"]
        )

    def __str__(self):
        return self.get_info()

    def __repr__(self):
        return f"User(name={self._name!r}, age={self._age})"
