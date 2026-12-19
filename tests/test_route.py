import unittest
from models.route import Route
from datetime import datetime

class TestRoute(unittest.TestCase):
    def test_init_setProperties(self):
        route = Route(id=1, cities=["SYD", "MEL"], departure_time=datetime(2024, 6, 1, 10, 0))
        self.assertEqual(route.id, 1)
        self.assertEqual(route.cities, ["SYD", "MEL"])
        self.assertEqual(route.departure_time, datetime(2024, 6, 1, 10, 0))
        self.assertIsNone(route.truck)
        self.assertEqual(route.packages, ())

    def test_invalid_id_zero(self):
        with self.assertRaises(ValueError):
            Route(id=0, cities=["SYD", "MEL"], departure_time=datetime(2024, 6, 1, 10, 0))

    def test_invalid_id_negative(self):
        with self.assertRaises(ValueError):
            Route(id=-1, cities=["SYD", "MEL"], departure_time=datetime(2024, 6, 1, 10, 0))
    def test_invalid_id_non_integer(self):
        with self.assertRaises(ValueError):
            Route(id="one", cities=["SYD", "MEL"], departure_time=datetime(2024, 6, 1, 10, 0))

    def test_invalid_cities_non_list(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities="SYD, MEL", departure_time=datetime(2024, 6, 1, 10, 0))

    def test_invalid_cities_non_string(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SYD", 123], departure_time=datetime(2024, 6, 1, 10, 0))
    def test_invalid_departure_time_non_string(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SYD", "MEL"], departure_time=12345)

    def test_invalid_departure_time_empty_string(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SYD", "MEL"], departure_time="")

    def test_invalid_departure_time_non_iso_format(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SYD", "MEL"], departure_time="01-06-2024 10:00:00")

    def test_invalid_departure_time_nonexistent_date(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SYD", "MEL"], departure_time=datetime(2024, 2, 30, 10, 0))

    def test_invalid_departure_time_nonexistent_time(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SYD", "MEL"], departure_time=datetime(2024, 6, 1, 25, 0))
    def test_init_acceptsRepeatedNonNeighbourCities(self):
        route = Route(id=1, cities=["SYD", "MEL", "SYD"], departure_time=datetime(2024, 6, 1, 10, 0))
        self.assertEqual(route.cities, ["SYD", "MEL", "SYD"])

    def test_invalid_cities_too_short(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SYD"], departure_time=datetime(2024, 6, 1, 25, 0))

    def test_invalid_unknown_city(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SSP", "MEL"], departure_time=datetime(2024, 6, 1, 25, 0))

    def test_invalid_same_cities(self):
        with self.assertRaises(ValueError):
                    Route(id=1, cities=["MEL", "MEL"], departure_time=datetime(2024, 6, 1, 25, 0))

    def test_buildAllStops(self):
        route = Route(id=1, cities=["SYD", "MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        self.assertEqual(len(route.stops), 3)
        self.assertEqual(route.stops[0].location, "SYD")
        self.assertEqual(route.stops[1].location, "MEL")
        self.assertEqual(route.stops[2].location, "ADL")

    def test_init_arrivalTimes(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        self.assertEqual(route.stops[1].stop_time, datetime(2026, 12, 20, 14, 20))
