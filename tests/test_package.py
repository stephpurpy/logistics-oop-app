import unittest

from datetime import datetime
from models.package import Package


class TestPackage(unittest.TestCase):
    def setUp(self):
        self.package = Package(id=1, start_location="SYD", end_location="MEL", weight=10, contact="John Doe")

    def test_valid_package_creation(self):
        self.assertEqual(self.package.id, 1)
        self.assertEqual(self.package.start_location, "SYD")
        self.assertEqual(self.package.end_location, "MEL")
        self.assertEqual(self.package.weight, 10)
        self.assertEqual(self.package.contact, "John Doe")

    def test_valid_contact_length(self):
        self.package.contact = "A" * 5  
        self.assertEqual(self.package.contact, "A" * 5)
        self.package.contact = "A" * 30  
        self.assertEqual(self.package.contact, "A" * 30)

    def test_invalid_same_start_and_end_location(self):
        with self.assertRaises(ValueError):
            Package(id=2, start_location="SYD", end_location="SYD", weight=5, contact="Jane Doe")

    def test_invalid_id_type(self):
        with self.assertRaises(ValueError):
            self.package.id = "invalid"

    def test_invalid_id_value(self):
        with self.assertRaises(ValueError):
            self.package.id = -1

    def test_invalid_start_location_type(self):
        with self.assertRaises(ValueError):
            self.package.start_location = 123

    def test_invalid_start_location_empty(self):
        with self.assertRaises(ValueError):
            self.package.start_location = ""

    def test_invalid_start_location_same_as_end(self):
        with self.assertRaises(ValueError):
            self.package.start_location = "MEL"

    def test_invalid_start_location_not_available(self):
        with self.assertRaises(ValueError):
            self.package.start_location = "InvalidCity"

    def test_invalid_end_location_type(self):
        with self.assertRaises(ValueError):
            self.package.end_location = 123

    def test_invalid_end_location_empty(self):
        with self.assertRaises(ValueError):
            self.package.end_location = ""

    def test_invalid_end_location_same_as_start(self):
        with self.assertRaises(ValueError):
            self.package.end_location = "SYD"

    def test_invalid_end_location_not_available(self):
        with self.assertRaises(ValueError):
            self.package.end_location = "InvalidCity"

    def test_invalid_weight_type(self):
        with self.assertRaises(ValueError):
            self.package.weight = "invalid"

    def test_invalid_weight_type_float(self):
        with self.assertRaises(ValueError):
            self.package.weight = 12.5

    def test_invalid_weight_negative(self):
        with self.assertRaises(ValueError):
            self.package.weight = -5

    def test_invalid_weight_zero(self):
        with self.assertRaises(ValueError):
            self.package.weight = 0

    def test_invalid_weight_boolean(self):
        with self.assertRaises(ValueError):
            self.package.weight = True

    def test_invalid_contact_type(self):
        with self.assertRaises(ValueError):
            self.package.contact = 12345

    def test_invalid_contact_empty(self):
        with self.assertRaises(ValueError):
            self.package.contact = ""

    def test_invalid_contact_too_short(self):
        with self.assertRaises(ValueError):
            self.package.contact = "AAAA"

    def test_invalid_contact_too_long(self):
        with self.assertRaises(ValueError):
            self.package.contact = "A" * 31

    def test_invalid_contact_too_long(self):
        with self.assertRaises(ValueError):
            self.package.contact = "A" * 31

    def test_init_expectedArrivalTime_isNone(self):
        self.assertIsNone(self.package.expected_arrival_time)

    def test_expectedArrivalTime_validDatetime(self):
        self.package.expected_arrival_time = datetime(2026, 12, 20, 14, 20)
        self.assertEqual(self.package.expected_arrival_time, datetime(2026, 12, 20, 14, 20))

    def test_invalid_expectedArrivalTime_type(self):
        with self.assertRaises(ValueError):
            self.package.expected_arrival_time = "tomorrow"