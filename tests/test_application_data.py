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

    def make_route(self, id=1, cities=None, departure=None):
        if cities is None:
            cities = ["MEL", "ADL"]
        if departure is None:
            departure = datetime(2026, 12, 20, 6, 0)
        return Route(id=id, cities=cities, departure_time=departure)

    def make_route_with_truck(self, id=1, cities=None):
        route = self.make_route(id=id, cities=cities)
        route.assign_truck(self.app.find_free_truck(route))
        return route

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

    # ---- find_free_truck with a required capacity ----
    def test_findFreeTruck_requiredCapacity_skipsSmallTrucks(self):
        # Scanias (the first ten) are busy; Man trucks carry 37000, enough for 30000
        for truck in self.app.trucks[:10]:
            truck.is_available = False
        route = self.make_route(cities=["SYD", "MEL"])
        self.assertEqual(self.app.find_free_truck(route, required_capacity=30000).id, 1011)

    def test_findFreeTruck_requiredCapacityFitsScania(self):
        route = self.make_route(cities=["SYD", "MEL"])
        self.assertEqual(self.app.find_free_truck(route, required_capacity=40000).id, 1001)

    def test_findFreeTruck_requiredCapacityTooBig_raisesError(self):
        route = self.make_route(cities=["SYD", "MEL"])
        with self.assertRaises(ValueError):
            self.app.find_free_truck(route, required_capacity=50000)

    # ---- search_routes with weight ----
    def test_searchRoutes_weightFits_routeFound(self):
        route = self.make_route_with_truck(id=1)
        self.app.add_route(route)
        self.assertEqual(self.app.search_routes("MEL", "ADL", weight=1000), (route,))

    def test_searchRoutes_weightTooHeavy_routeNotFound(self):
        route = self.make_route_with_truck(id=1)
        package = self.make_package(id=2, weight=40000)
        self.app.add_package(package)
        route.add_package(package)
        self.app.add_route(route)
        self.assertEqual(self.app.search_routes("MEL", "ADL", weight=5000), ())

    def test_searchRoutes_weightGiven_routeWithoutTruckNotFound(self):
        self.app.add_route(self.make_route(id=1))
        self.assertEqual(self.app.search_routes("MEL", "ADL", weight=10), ())

    # ---- unassigned packages ----
    def test_unassignedPackages_allUnassigned(self):
        first = self.make_package(id=2)
        second = self.make_package(id=3)
        self.app.add_package(first)
        self.app.add_package(second)
        self.assertEqual(self.app.unassigned_packages, (first, second))

    def test_unassignedPackages_excludesPackagesOnARoute(self):
        route = self.make_route_with_truck(id=1)
        on_route = self.make_package(id=2)
        loose = self.make_package(id=3)
        self.app.add_package(on_route)
        self.app.add_package(loose)
        self.app.add_route(route)
        route.add_package(on_route)
        self.assertEqual(self.app.unassigned_packages, (loose,))

    # ---- routes in progress ----
    def test_routesInProgress_returnsOnlyRoutesOnTheRoad(self):
        on_road = self.make_route(id=1, departure=datetime(2026, 12, 20, 6, 0))
        later = self.make_route(id=2, departure=datetime(2026, 12, 25, 6, 0))
        self.app.add_route(on_road)
        self.app.add_route(later)
        self.assertEqual(self.app.routes_in_progress(datetime(2026, 12, 20, 10, 0)), (on_road,))

    def test_routesInProgress_nothingOnTheRoad_returnsEmptyTuple(self):
        self.app.add_route(self.make_route(id=1, departure=datetime(2026, 12, 25, 6, 0)))
        self.assertEqual(self.app.routes_in_progress(datetime(2026, 12, 20, 10, 0)), ())

    # ---- assign_package_to_route ----
    def test_assignPackageToRoute_addsPackageToRoute(self):
        route = self.make_route_with_truck(id=1)
        package = self.make_package(id=2)
        self.app.add_route(route)
        self.app.add_package(package)
        self.app.assign_package_to_route(2, 1)
        self.assertEqual(route.packages, (package,))

    def test_assignPackageToRoute_packageAlreadyOnARoute_raisesError(self):
        first_route = self.make_route_with_truck(id=1)
        second_route = self.make_route_with_truck(id=2)
        self.app.add_route(first_route)
        self.app.add_route(second_route)
        self.app.add_package(self.make_package(id=2))
        self.app.assign_package_to_route(2, 1)
        with self.assertRaises(ValueError):
            self.app.assign_package_to_route(2, 2)

    def test_assignPackageToRoute_unknownRoute_raisesError(self):
        self.app.add_package(self.make_package(id=2))
        with self.assertRaises(ValueError):
            self.app.assign_package_to_route(2, 999)

