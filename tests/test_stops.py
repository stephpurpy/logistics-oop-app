import unittest
from datetime import datetime
from models.stops import Stop



class TestStop(unittest.TestCase):
    def setUp(self):
        self.stop = Stop(location="SYD", stop_time=datetime(2024, 1, 1, 12, 0))

    def test_valid_stop_creation(self):
        self.assertEqual(self.stop.location, "SYD")
        self.assertEqual(self.stop.stop_time, datetime(2024, 1, 1, 12, 0))

    def test_valid_location(self):
        self.stop.location = "MEL"
        self.assertEqual(self.stop.location, "MEL")

    def test_valid_stop_time(self):
        new_time = datetime(2024, 1, 2, 15, 30)
        self.stop.stop_time = new_time
        self.assertEqual(self.stop.stop_time, new_time)
        
    def test_invalid_location_type(self):
        with self.assertRaises(ValueError):
            self.stop.location = 123

    def test_invalid_location_empty(self):
        with self.assertRaises(ValueError):
            self.stop.location = ""

    def test_invalid_location_not_available(self):
        with self.assertRaises(ValueError):
            self.stop.location = "InvalidCity"

    def test_invalid_stop_time_type(self):
        with self.assertRaises(ValueError):
            self.stop.stop_time = "2024-01-01 12:00"

    def test_invalid_stop_time_None(self):
        with self.assertRaises(ValueError):
            self.stop.stop_time = None

    def test_invalid_values(self):
        with self.assertRaises(ValueError):
            Stop(location="InvalidCity", stop_time="2024-01-01 12:00")