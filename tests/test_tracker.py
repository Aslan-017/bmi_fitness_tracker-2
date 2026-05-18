"""
tests/test_tracker.py — Unit tests for BMI Fitness Tracker.
Uses unittest module. Demonstrates: asserting values, assertTrue/False.
Run with: python -m pytest tests/ -v  OR  python -m unittest tests/test_tracker.py -v
"""

import unittest
import sys
import os

# Make project root importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models.user import User, BaseProfile
from models.entry import WeightEntry, BMIEntry
from modules.processor import (ProcessorModule, validate_name, validate_number,
                                EntryIterator, bmi_history_generator)


class TestBMIEntry(unittest.TestCase):
    """Tests for BMIEntry model."""

    def setUp(self):
        """Shared test data — runs before each test."""
        self.entry = BMIEntry(weight_kg=70, height_cm=175)

    def test_bmi_calculated_correctly(self):
        """BMI = weight / height^2 → 70 / 1.75^2 = 22.86."""
        self.assertAlmostEqual(self.entry.bmi, 22.86, places=1)

    def test_bmi_category_normal(self):
        """70 kg / 175 cm → Normal weight."""
        self.assertEqual(self.entry.category, "Normal weight")

    def test_bmi_category_underweight(self):
        entry = BMIEntry(weight_kg=45, height_cm=175)
        self.assertEqual(entry.category, "Underweight")

    def test_bmi_category_overweight(self):
        entry = BMIEntry(weight_kg=90, height_cm=175)
        self.assertEqual(entry.category, "Overweight")

    def test_bmi_category_obese(self):
        entry = BMIEntry(weight_kg=130, height_cm=175)
        self.assertEqual(entry.category, "Obese")

    def test_to_dict_contains_bmi(self):
        d = self.entry.to_dict()
        self.assertIn("bmi", d)
        self.assertIn("category", d)

    def test_get_summary_is_string(self):
        self.assertIsInstance(self.entry.get_summary(), str)


class TestWeightEntry(unittest.TestCase):
    """Tests for base WeightEntry."""

    def test_weight_stored(self):
        e = WeightEntry(68.5)
        self.assertEqual(e.weight_kg, 68.5)

    def test_default_date_set(self):
        e = WeightEntry(70)
        self.assertIsNotNone(e.entry_date)
        self.assertTrue(len(e.entry_date) == 10)   # YYYY-MM-DD


class TestUser(unittest.TestCase):
    """Tests for User model (OOP, encapsulation, inheritance)."""

    def setUp(self):
        self.user = User(name="Alice", age=25, height_cm=165, gender="female")

    def test_user_name(self):
        self.assertEqual(self.user.name, "Alice")

    def test_user_inherits_base_profile(self):
        self.assertIsInstance(self.user, BaseProfile)

    def test_add_entry(self):
        entry = BMIEntry(60, 165)
        self.user.add_entry(entry)
        self.assertEqual(len(self.user.entries), 1)

    def test_to_dict_roundtrip(self):
        d = self.user.to_dict()
        restored = User.from_dict(d)
        self.assertEqual(restored.name, self.user.name)
        self.assertEqual(restored.height_cm, self.user.height_cm)

    def test_get_info_overrides_parent(self):
        """Polymorphism: User.get_info() overrides BaseProfile.get_info()."""
        info = self.user.get_info()
        self.assertIn("Alice", info)
        self.assertIn("165", info)


class TestProcessorModule(unittest.TestCase):
    """Tests for ProcessorModule logic."""

    def setUp(self):
        self.processor = ProcessorModule()
        self.sample_entries = [
            {"bmi": "22.5", "weight_kg": "68", "date": "2025-01-01", "category": "Normal weight"},
            {"bmi": "24.0", "weight_kg": "72", "date": "2025-02-01", "category": "Normal weight"},
            {"bmi": "26.5", "weight_kg": "80", "date": "2025-03-01", "category": "Overweight"},
        ]

    def test_calculate_stats_count(self):
        stats = self.processor.calculate_stats(self.sample_entries)
        self.assertEqual(stats["count"], 3)

    def test_calculate_stats_avg(self):
        stats = self.processor.calculate_stats(self.sample_entries)
        expected_avg = round((22.5 + 24.0 + 26.5) / 3, 2)
        self.assertAlmostEqual(stats["avg_bmi"], expected_avg, places=1)

    def test_calculate_stats_min_max(self):
        stats = self.processor.calculate_stats(self.sample_entries)
        self.assertEqual(stats["min_bmi"], 22.5)
        self.assertEqual(stats["max_bmi"], 26.5)

    def test_empty_stats(self):
        stats = self.processor.calculate_stats([])
        self.assertEqual(stats, {})

    def test_ideal_weight_range(self):
        low, high = self.processor.get_ideal_weight_range(170)
        self.assertLess(low, high)
        self.assertAlmostEqual(low, 53.5, delta=1)

    def test_ascii_graph_returns_string(self):
        graph = self.processor.ascii_graph(self.sample_entries)
        self.assertIsInstance(graph, str)
        self.assertIn("BMI", graph)

    def test_sort_entries_by_bmi(self):
        sorted_entries = self.processor.sort_entries_by_bmi(self.sample_entries)
        bmis = [float(e["bmi"]) for e in sorted_entries]
        self.assertEqual(bmis, sorted(bmis))


class TestValidation(unittest.TestCase):
    """Tests for regex-based input validation."""

    def test_valid_name(self):
        self.assertTrue(validate_name("Alice"))
        self.assertTrue(validate_name("John Doe"))

    def test_invalid_name_numbers(self):
        self.assertFalse(validate_name("Alice123"))

    def test_invalid_name_short(self):
        self.assertFalse(validate_name("A"))

    def test_valid_number(self):
        self.assertTrue(validate_number("70"))
        self.assertTrue(validate_number("70.5"))

    def test_invalid_number(self):
        self.assertFalse(validate_number("abc"))
        self.assertFalse(validate_number("70.5.5"))


class TestIterator(unittest.TestCase):
    """Tests for custom EntryIterator and generator."""

    def setUp(self):
        self.entries = [
            {"bmi": "22.0"}, {"bmi": "23.5"}, {"bmi": "25.1"}
        ]

    def test_entry_iterator_yields_all(self):
        it = EntryIterator(self.entries)
        result = list(it)
        self.assertEqual(len(result), 3)

    def test_bmi_generator_yields_floats(self):
        gen = bmi_history_generator(self.entries)
        values = list(gen)
        self.assertEqual(values, [22.0, 23.5, 25.1])

    def test_iterator_stops(self):
        it = EntryIterator([])
        with self.assertRaises(StopIteration):
            next(it)


if __name__ == "__main__":
    unittest.main(verbosity=2)
