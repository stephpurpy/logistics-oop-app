import unittest
from models.route import Route
from models.truck import Truck
from models.package import Package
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

    def test_init_acceptsRepeatedNonNeighbourCities(self):
        route = Route(id=1, cities=["SYD", "MEL", "SYD"], departure_time=datetime(2024, 6, 1, 10, 0))
        self.assertEqual(route.cities, ["SYD", "MEL", "SYD"])

    def test_invalid_cities_too_short(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SYD"], departure_time=datetime(2024, 6, 1, 10, 0))

    def test_invalid_unknown_city(self):
        with self.assertRaises(ValueError):
            Route(id=1, cities=["SSP", "MEL"], departure_time=datetime(2024, 6, 1, 10, 0))

    def test_invalid_same_cities(self):
        with self.assertRaises(ValueError):
                    Route(id=1, cities=["MEL", "MEL"], departure_time=datetime(2024, 6, 1, 10, 0))

    def test_buildAllStops(self):
        route = Route(id=1, cities=["SYD", "MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        self.assertEqual(len(route.stops), 3)
        self.assertEqual(route.stops[0].location, "SYD")
        self.assertEqual(route.stops[1].location, "MEL")
        self.assertEqual(route.stops[2].location, "ADL")

    def test_init_arrivalTimes(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        self.assertEqual(route.stops[1].stop_time, datetime(2026, 12, 20, 14, 20))

    def test_assignTruck(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=8000, is_available=True)
        route.assign_truck(truck)
        self.assertEqual(route.truck, truck)
        self.assertFalse(truck.is_available)

    def test_invalid_truck(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        with self.assertRaises(ValueError):
            route.assign_truck("Test")

    def test_invalid_already_has_a_truck(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=8000, is_available=True)
        truck_two = Truck(id=1002, name="Scania", capacity=42000, max_range=8000, is_available=True)
        route.assign_truck(truck)

        with self.assertRaises(ValueError):
            route.assign_truck(truck_two)

    def test_the_truck_not_available(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=8000, is_available=False)

        with self.assertRaises(ValueError):
            route.assign_truck(truck)

    def test_invalid_route_too_long(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=700, is_available=True)

        with self.assertRaises(ValueError):
            route.assign_truck(truck)

    def test_assignTruck_rangeExactlyEqualsRoute_accepted(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)

        route.assign_truck(truck)
        self.assertEqual(route.truck, truck)

    def test_invalid_package(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)
        route.assign_truck(truck)

        with self.assertRaises(ValueError):
            route.add_package("sfa")

    def test_invalid_package_with_no_truck(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        package = Package(id=2, start_location="MEL", end_location="ADL", weight=10, contact="John Doe")

        with self.assertRaises(ValueError):
            route.add_package(package)

    def test_add_package_success(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)
        package = Package(id=2, start_location="MEL", end_location="ADL", weight=10, contact="John Doe")
        route.assign_truck(truck)
        route.add_package(package)

        self.assertEqual(route.packages, (package,))

    def test_invalid_package_duplicate(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)
        package = Package(id=2, start_location="MEL", end_location="ADL", weight=10, contact="John Doe")
        route.assign_truck(truck)
        route.add_package(package)
        package_two = Package(id=2, start_location="MEL", end_location="ADL", weight=20, contact="John Toe")

        with self.assertRaises(ValueError):
            route.add_package(package_two)

    def test_invalid_start_not_on_route(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)
        package = Package(id=2, start_location="SYD", end_location="ADL", weight=10, contact="John Doe")
        route.assign_truck(truck)

        with self.assertRaises(ValueError):
            route.add_package(package)

    def test_invalid_end_not_on_route(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)
        package = Package(id=2, start_location="MEL", end_location="PER", weight=10, contact="John Doe")
        route.assign_truck(truck)

        with self.assertRaises(ValueError):
            route.add_package(package)

    def test_invalid_wrong_order(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)
        package = Package(id=2, start_location="ADL", end_location="MEL", weight=10, contact="John Doe")
        route.assign_truck(truck)

        with self.assertRaises(ValueError):
            route.add_package(package)

    def test_invalid_package_too_heavy(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)
        package = Package(id=2, start_location="MEL", end_location="ADL", weight=50000, contact="John Doe")
        route.assign_truck(truck)

        with self.assertRaises(ValueError):
            route.add_package(package)

    def test_addPackage_setsExpectedArrivalTime(self):
        route = Route(id=1, cities=["MEL", "ADL"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=725, is_available=True)
        package = Package(id=2, start_location="MEL", end_location="ADL", weight=10, contact="John Doe")
        route.assign_truck(truck)
        route.add_package(package)

        self.assertEqual(package.expected_arrival_time, datetime(2026, 12, 20, 14, 20))

    def test_addPackage_repeatedCity_usesStopAfterStart(self):
        route = Route(id=1, cities=["SYD", "MEL", "SYD"], departure_time=datetime(2026, 12, 20, 6, 0))
        truck = Truck(id=1001, name="Scania", capacity=42000, max_range=8000, is_available=True)
        package = Package(id=2, start_location="MEL", end_location="SYD", weight=10, contact="John Doe")
        route.assign_truck(truck)
        route.add_package(package)

        self.assertEqual(package.expected_arrival_time, route.stops[2].stop_time)
        self.assertNotEqual(package.expected_arrival_time, route.stops[0].stop_time)

