"""
ProcessorModule — all business logic: BMI calculation, stats, graph.
Demonstrates: Functions, lambda/map/filter, iterator/generator, regex.
"""

import re
import math
from models.entry import BMIEntry


# ── input validation with regex ───────────────────────────────────────────────
NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z\s]{1,29}$")
NUMBER_PATTERN = re.compile(r"^\d+(\.\d+)?$")


def validate_name(name: str) -> bool:
    """Use regex to validate that name contains only letters/spaces."""
    return bool(NAME_PATTERN.match(name))


def validate_number(value: str) -> bool:
    """Use regex to validate numeric input."""
    return bool(NUMBER_PATTERN.match(value))


# ── custom iterator / generator ───────────────────────────────────────────────
class EntryIterator:
    """
    Custom iterator over a list of entry dicts.
    Demonstrates: Iterator protocol (__iter__, __next__).
    """

    def __init__(self, entries: list):
        self._entries = entries
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._entries):
            raise StopIteration
        entry = self._entries[self._index]
        self._index += 1
        return entry


def bmi_history_generator(entries: list):
    """
    Generator that yields BMI values one at a time.
    Demonstrates: generator (yield keyword).
    """
    for entry in entries:
        yield float(entry["bmi"])


# ── main processor class ──────────────────────────────────────────────────────
class ProcessorModule:
    """Handles all BMI calculations and data analysis."""

    def create_bmi_entry(self, weight_kg: float, height_cm: float,
                         entry_date: str = None) -> BMIEntry:
        """Create a new BMIEntry object."""
        return BMIEntry(weight_kg=weight_kg, height_cm=height_cm,
                        entry_date=entry_date)

    def calculate_stats(self, entries: list) -> dict:
        """
        Calculate min, max, average BMI from entry list.
        Uses lambda + map + filter — functional programming.
        """
        if not entries:
            return {}

        # map: extract bmi float values
        bmi_values = list(map(lambda e: float(e["bmi"]), entries))

        # filter: only normal-weight entries
        normal = list(filter(lambda b: 18.5 <= b < 25.0, bmi_values))

        avg_bmi = sum(bmi_values) / len(bmi_values)

        return {
            "count": len(bmi_values),
            "min_bmi": min(bmi_values),
            "max_bmi": max(bmi_values),
            "avg_bmi": round(avg_bmi, 2),
            "normal_count": len(normal),
            "latest_bmi": bmi_values[-1],
        }

    def get_ideal_weight_range(self, height_cm: float) -> tuple:
        """
        Returns (min_kg, max_kg) for healthy BMI 18.5–24.9.
        Uses math module.
        """
        h = height_cm / 100
        min_w = round(18.5 * (h ** 2), 1)
        max_w = round(24.9 * (h ** 2), 1)
        return (min_w, max_w)

    def ascii_graph(self, entries: list, width: int = 40) -> str:
        """
        Draw ASCII bar chart of BMI history.
        Uses the EntryIterator and bmi_history_generator.
        """
        if not entries:
            return "  No data to display."

        bmi_vals = list(bmi_history_generator(entries))
        max_bmi = max(bmi_vals) if bmi_vals else 30
        max_bmi = max(max_bmi, 30)   # keep scale at least to 30

        lines = []
        lines.append(f"\n  {'BMI Progress Chart':^{width}}")
        lines.append("  " + "─" * width)

        for entry in EntryIterator(entries):   # use custom iterator
            bmi = float(entry["bmi"])
            date = entry["date"]
            bar_len = int((bmi / max_bmi) * (width - 10))
            bar = "█" * bar_len

            # color zones: U=underweight, N=normal, O=overweight
            if bmi < 18.5:
                zone = "U"
            elif bmi < 25:
                zone = "N"
            elif bmi < 30:
                zone = "O"
            else:
                zone = "!"

            lines.append(f"  {date} |{bar:<{width-10}} {bmi:.1f} [{zone}]")

        lines.append("  " + "─" * width)
        lines.append("  [U]=Underweight [N]=Normal [O]=Overweight [!]=Obese")
        return "\n".join(lines)

    def sort_entries_by_bmi(self, entries: list) -> list:
        """Sort entries by BMI using lambda key — functional style."""
        return sorted(entries, key=lambda e: float(e["bmi"]))
