import unittest
from datetime import datetime

from models.application_data import ApplicationData
from models.package import Package
from models.route import Route


class TestApplicationData(unittest.TestCase):
    def setUp(self):
        self.app = ApplicationData()

    def make_package(self, id=2, start="MEL", end="ADL", weight=10):
        return Package(id=id, start_location=start, end_location=end, weight=weight, contact="John Doe")

    def make_route(self, id=1, cities=None):
        if cities is None:
            cities = ["MEL", "ADL"]
        return Route(id=id, cities=cities, departure_time=datetime(2026, 12, 20, 6, 0))

    def test_init_creates40Trucks(self):
        self.assertEqual(len(self.app.trucks), 40)

    def test_init_firstTruckIsScania1001(self):
        self.assertEqual(self.app.trucks[0].id, 1001)
        self.assertEqual(self.app.trucks[0].name, "Scania")

    def test_init_lastTruckIsActros1040(self):
        self.assertEqual(self.app.trucks[-1].id, 1040)
        self.assertEqual(self.app.trucks[-1].name, "Actros")

    def test_init_man1011HasCorrectSpecs(self):
        self.assertEqual(self.app.trucks[10].id, 1011)
        self.assertEqual(self.app.trucks[10].name, "Man")
        self.assertEqual(self.app.trucks[10].capacity, 37000)
        self.assertEqual(self.app.trucks[10].max_range, 10000)

    def test_init_allTrucksAvailable(self):
        for truck in self.app.trucks:
            self.assertTrue(truck.is_available)

    def test_addPackage_thenFindPackage(self):
        package = self.make_package(id=2)
        self.app.add_package(package)
        self.assertEqual(self.app.find_package(2), package)

    def test_addPackage_duplicateId_raisesError(self):
        self.app.add_package(self.make_package(id=2))
        with self.assertRaises(ValueError):
            self.app.add_package(self.make_package(id=2, weight=20))

    def test_addPackage_notAPackage_raisesError(self):
        with self.assertRaises(ValueError):
            self.app.add_package("not a package")

    def test_findPackage_unknownId_raisesError(self):
        with self.assertRaises(ValueError):
            self.app.find_package(999)

    def test_addRoute_thenFindRoute(self):
        route = self.make_route(id=1)
        self.app.add_route(route)
        self.assertEqual(self.app.find_route(1), route)

    def test_addRoute_duplicateId_raisesError(self):
        self.app.add_route(self.make_route(id=1))
        with self.assertRaises(ValueError):
            self.app.add_route(self.make_route(id=1, cities=["SYD", "MEL"]))

    def test_addRoute_notARoute_raisesError(self):
        with self.assertRaises(ValueError):
            self.app.add_route("not a route")

    def test_findRoute_unknownId_raisesError(self):
        with self.assertRaises(ValueError):
            self.app.find_route(999)

    def test_findFreeTruck_returnsFirstTruck(self):
        route = self.make_route(cities=["SYD", "MEL"])
        truck = self.app.find_free_truck(route)
        self.assertEqual(truck.id, 1001)

    def test_findFreeTruck_skipsUnavailableTrucks(self):
        route = self.make_route(cities=["SYD", "MEL"])
        self.app.trucks[0].is_available = False
        truck = self.app.find_free_truck(route)
        self.assertEqual(truck.id, 1002)

    def test_findFreeTruck_longRoute_skipsShortRangeTrucks(self):
        route = self.make_route(cities=["SYD", "PER", "SYD"])
        truck = self.app.find_free_truck(route)
        self.assertEqual(truck.id, 1011)

    def test_findFreeTruck_noTruckCoversRoute_raisesError(self):
        route = self.make_route(cities=["SYD", "PER", "SYD", "PER", "SYD"])
        with self.assertRaises(ValueError):
            self.app.find_free_truck(route)

    def test_searchRoutes_findsMatchingRoutesOnly(self):
        matching = self.make_route(id=1, cities=["SYD", "MEL", "ADL"])
        other = self.make_route(id=2, cities=["PER", "DAR"])
        self.app.add_route(matching)
        self.app.add_route(other)
        self.assertEqual(self.app.search_routes("MEL", "ADL"), (matching,))

    def test_searchRoutes_noMatch_returnsEmptyTuple(self):
        self.app.add_route(self.make_route(id=1, cities=["SYD", "MEL", "ADL"]))
        self.assertEqual(self.app.search_routes("ADL", "MEL"), ())
