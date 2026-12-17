import unittest
from models.distance_table import DistanceTable

class TestDistanceTable(unittest.TestCase):
    def test_get_distance_valid(self):
        self.assertEqual(DistanceTable.get_distance("SYD", "MEL"), 877)
        self.assertEqual(DistanceTable.get_distance("MEL", "SYD"), 877)
        self.assertEqual(DistanceTable.get_distance("ADL", "BRI"), 1927)
        self.assertEqual(DistanceTable.get_distance("BRI", "ADL"), 1927)

    def test_get_distance_valid_reversed_pair(self):
        self.assertEqual(DistanceTable.get_distance("MEL", "ADL"), 725)
        self.assertEqual(DistanceTable.get_distance("ADL", "MEL"), 725)

    def test_get_distance_valid_all_pairs_exist(self):
        pairs = [
            ("SYD", "MEL"),
            ("SYD", "ADL"),
            ("SYD", "ASP"),
            ("SYD", "BRI"),
            ("SYD", "DAR"),
            ("SYD", "PER"),
            ("MEL", "ADL"),
            ("MEL", "ASP"),
            ("MEL", "BRI"),
            ("MEL", "DAR"),
            ("MEL", "PER"),
            ("ADL", "ASP"),
            ("ADL", "BRI"),
            ("ADL", "DAR"),
            ("ADL", "PER"),
            ("ASP", "BRI"),
            ("ASP", "DAR"),
            ("ASP", "PER"),
            ("BRI", "DAR"),
            ("BRI", "PER"),
            ("DAR", "PER")
        ]
        for origin, destination in pairs:
            distance = DistanceTable.get_distance(origin, destination)
            self.assertIsInstance(distance, int)
        

    def test_get_distance_invalid_same_location(self):
        with self.assertRaises(ValueError):
            DistanceTable.get_distance("SYD", "SYD")

    def test_get_distance_invalid_not_found(self):
        with self.assertRaises(ValueError):
            DistanceTable.get_distance("SYD", "XYZ")

