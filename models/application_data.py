from models.truck import Truck
from models.package import Package
from models.route import Route

class ApplicationData:
    def __init__(self):
        self._trucks = []
        self._routes = []
        self._packages = []
        self._create_fleet()

    @property
    def trucks(self):
        return tuple(self._trucks)

    @property
    def routes(self):
        return tuple(self._routes)

    @property
    def packages(self):
        return tuple(self._packages)

    def _create_fleet(self):
        groups = [
            ("Scania", 1001, 10, 42000, 8000),
            ("Man", 1011, 15, 37000, 10000),
            ("Actros", 1026, 15, 26000, 13000),
        ]
        for row in groups:
            name = row[0]
            first_id = row[1]
            count = row[2]
            capacity = row[3]
            max_range = row[4]
            for number in range(first_id, first_id + count):
                truck = Truck(id=number, name=name, capacity=capacity, max_range=max_range, is_available=True)
                self._trucks.append(truck)


    def add_package(self, package):
        if not isinstance(package, Package):
            raise ValueError("Package must be Package object.")
        for existing in self._packages:
            if existing.id == package.id:
                raise ValueError("This package is already assigned.")

        self._packages.append(package)

    def add_route(self, route):
        if not isinstance(route, Route):
            raise ValueError("Route must be Route object.")
        for r in self._routes:
            if route.id == r.id:
                raise ValueError("A route with this id already exists.")
        self._routes.append(route)

    def find_package(self, package_id):
            
        for p in self._packages:
            if package_id == p.id:
                return p
            
        raise ValueError("There is no package with this id.")

    def find_route(self, route_id):

        for r in self._routes:
            if route_id == r.id:
                return r

        raise ValueError("There is no route with this id.")

    def find_free_truck(self, route, required_capacity=0):
        distance = Route.calculate_route_distance(route.cities)

        for truck in self._trucks:
            if truck.is_available and truck.max_range >= distance and truck.capacity >= required_capacity:
                return truck
        raise ValueError("There is no free truck.")

    def search_routes(self, start, end, weight=None):
        result = [
            route for route in self._routes
            if route.covers(start, end) and self._has_room_for(route, weight)
        ]
        return tuple(result)

    @staticmethod
    def _has_room_for(route, weight):
        if weight is None:
            return True
        return route.free_capacity is not None and route.free_capacity >= weight

    @property
    def unassigned_packages(self):
        assigned_ids = {package.id for route in self._routes for package in route.packages}
        return tuple(package for package in self._packages if package.id not in assigned_ids)

    def routes_in_progress(self, now):
        return tuple(route for route in self._routes if route.is_in_progress(now))

    def assign_package_to_route(self, package_id, route_id):
        package = self.find_package(package_id)
        route = self.find_route(route_id)
        if package not in self.unassigned_packages:
            raise ValueError("This package is already assigned to a route.")
        route.add_package(package)