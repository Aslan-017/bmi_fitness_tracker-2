"""
DatabaseModule — handles all file I/O (save/load).
Uses: json, csv, os modules.
Demonstrates: Data Persistence requirement.
"""

import json
import csv
import os

from models.user import User
from models.entry import BMIEntry


# ── decorator ─────────────────────────────────────────────────────────────────
def log_action(func):
    """Custom decorator that logs database operations. (@log_action)"""
    def wrapper(*args, **kwargs):
        print(f"  [DB] Running: {func.__name__}...")
        result = func(*args, **kwargs)
        print(f"  [DB] Done: {func.__name__}")
        return result
    return wrapper


class DatabaseModule:
    """
    Manages saving and loading user data to/from disk.
    Uses JSON for user profiles and CSV for entry history.
    """

    DATA_DIR = "data"
    USERS_FILE = os.path.join(DATA_DIR, "users.json")
    ENTRIES_FILE = os.path.join(DATA_DIR, "entries.csv")

    def __init__(self):
        os.makedirs(self.DATA_DIR, exist_ok=True)   # os module usage

    # ── JSON: user profiles ───────────────────────────────────────────────────
    @log_action
    def save_users(self, users: dict):
        """Save all users to JSON file."""
        serialized = {name: user.to_dict() for name, user in users.items()}
        with open(self.USERS_FILE, "w") as f:
            json.dump(serialized, f, indent=4)

    @log_action
    def load_users(self) -> dict:
        """Load users from JSON. Returns empty dict if file missing."""
        if not os.path.exists(self.USERS_FILE):
            return {}
        with open(self.USERS_FILE, "r") as f:
            data = json.load(f)
        return {name: User.from_dict(info) for name, info in data.items()}

    # ── CSV: BMI entries ──────────────────────────────────────────────────────
    @log_action
    def save_entry(self, username: str, entry: BMIEntry):
        """Append a single BMI entry to CSV log."""
        file_exists = os.path.exists(self.ENTRIES_FILE)
        with open(self.ENTRIES_FILE, "a", newline="") as f:
            writer = csv.DictWriter(
                f, fieldnames=["username", "date", "weight_kg", "bmi", "category"])
            if not file_exists:
                writer.writeheader()
            row = {"username": username, **entry.to_dict()}
            # Only write relevant CSV fields
            writer.writerow({k: row.get(k, "") for k in
                             ["username", "date", "weight_kg", "bmi", "category"]})

    def load_entries(self, username: str) -> list:
        """Load all entries for a specific user from CSV."""
        entries = []
        if not os.path.exists(self.ENTRIES_FILE):
            return entries
        with open(self.ENTRIES_FILE, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["username"] == username:
                    entries.append(row)
        return entries
