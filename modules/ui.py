"""
UserInterfaceModule — all CLI input/output and menus.
Demonstrates: Control flow, while/for loops, user-friendly interface.
"""

import sys
from modules.processor import validate_name, validate_number


class UserInterfaceModule:
    """Handles all user interaction via the command line."""

    # ── helpers ───────────────────────────────────────────────────────────────
    def clear_line(self):
        print()

    def header(self, title: str):
        width = 50
        print("\n" + "=" * width)
        print(f"  {title}")
        print("=" * width)

    def prompt(self, message: str) -> str:
        return input(f"  >> {message}: ").strip()

    def info(self, message: str):
        print(f"  {message}")

    def error(self, message: str):
        print(f"  [ERROR] {message}")

    def success(self, message: str):
        print(f"  [OK] {message}")

    # ── input collectors (loops + validation) ─────────────────────────────────
    def get_name(self, label="Enter your name") -> str:
        """Loop until valid name entered — demonstrates while loop + regex validation."""
        while True:
            name = self.prompt(label)
            if validate_name(name):
                return name
            self.error("Name must be 2–30 letters only. Try again.")

    def get_float(self, label: str, low: float, high: float) -> float:
        """Loop until valid float in range — while loop + conditional + regex."""
        while True:
            raw = self.prompt(label)
            if validate_number(raw):
                value = float(raw)
                if low <= value <= high:
                    return value
                self.error(f"Enter a value between {low} and {high}.")
            else:
                self.error("Numbers only. Try again.")

    def get_int_choice(self, label: str, options: list) -> int:
        """Loop until valid menu choice — demonstrates for loop display + while."""
        while True:
            raw = self.prompt(label)
            if validate_number(raw) and int(raw) in options:
                return int(raw)
            self.error(f"Choose from: {options}")

    # ── menus ─────────────────────────────────────────────────────────────────
    def main_menu(self) -> int:
        self.header("BMI FITNESS TRACKER")
        menu_items = [
            (1, "Register new user"),
            (2, "Select existing user"),
            (3, "List all users"),
            (0, "Exit"),
        ]
        for num, label in menu_items:         # for loop
            print(f"    [{num}] {label}")
        return self.get_int_choice("Choose option", [0, 1, 2, 3])

    def user_menu(self, username: str) -> int:
        self.header(f"USER: {username.upper()}")
        menu_items = [
            (1, "Log weight"),
            (2, "View BMI history"),
            (3, "Show ASCII progress graph"),
            (4, "View statistics"),
            (5, "View ideal weight range"),
            (0, "Back to main menu"),
        ]
        for num, label in menu_items:
            print(f"    [{num}] {label}")
        return self.get_int_choice("Choose option", [0, 1, 2, 3, 4, 5])

    # ── display helpers ───────────────────────────────────────────────────────
    def show_entry_history(self, entries: list):
        """Display all entries using a for loop."""
        if not entries:
            self.info("No entries yet. Log your weight first!")
            return
        self.header("BMI History")
        for i, entry in enumerate(entries, start=1):   # for loop with enumerate
            print(f"  {i:>3}. [{entry['date']}]  "
                  f"Weight: {entry['weight_kg']} kg  |  "
                  f"BMI: {entry['bmi']}  ({entry['category']})")

    def show_stats(self, stats: dict):
        self.header("Statistics")
        if not stats:
            self.info("No data available.")
            return
        for key, value in stats.items():          # for loop over dict
            label = key.replace("_", " ").title()
            print(f"    {label:<20}: {value}")

    def show_ideal_weight(self, height_cm: float, weight_range: tuple):
        self.header("Ideal Weight Range")
        self.info(f"For height {height_cm} cm:")
        self.info(f"  Healthy BMI (18.5 – 24.9) = {weight_range[0]} kg – {weight_range[1]} kg")

    def collect_user_info(self) -> dict:
        """Collect all info needed to register a new user."""
        self.header("REGISTER NEW USER")
        name = self.get_name("Full name")
        age = int(self.get_float("Age", 5, 120))
        height = self.get_float("Height (cm)", 50, 250)
        print("  Gender options: male / female / other")
        while True:
            gender = self.prompt("Gender").lower()
            if gender in ("male", "female", "other"):
                break
            self.error("Enter: male, female, or other")
        return {"name": name, "age": age, "height_cm": height, "gender": gender}

    def collect_weight(self) -> float:
        return self.get_float("Current weight (kg)", 10, 300)

    def pick_user(self, users: dict) -> str:
        """Let user pick from existing profiles."""
        self.header("SELECT USER")
        names = list(users.keys())
        if not names:
            self.info("No users registered yet.")
            return None
        for i, name in enumerate(names, 1):
            print(f"    [{i}] {name}")
        choice = self.get_int_choice("Choose user number",
                                     list(range(1, len(names) + 1)))
        return names[choice - 1]

    def pause(self):
        input("\n  Press Enter to continue...")
