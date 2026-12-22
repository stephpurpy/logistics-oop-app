from datetime import datetime, timedelta
from models.package import Package
from models.stops import Stop
from models.truck import Truck
from models.distance_table import DistanceTable

class Route:
    def __init__(self, id, cities, departure_time):
        self.id = id
        self.cities = cities
        self.departure_time = departure_time
        self._stops = []
        self._truck = None
        self._packages = []
        self._build_stops()

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        if not isinstance(value, int):
            raise ValueError("ID must be an integer.")
        if value <= 0:
            raise ValueError("ID must be a positive integer.")
        self._id = value

    @property
    def stops(self):
        return tuple(self._stops)

    @property
    def truck(self):
        return self._truck

    @truck.setter
    def truck(self, value):
        if not isinstance(value, Truck):
            raise ValueError("Truck must be a Truck object.")
        self._truck = value

    @property
    def packages(self):
        return tuple(self._packages)

    @packages.setter
    def packages(self, value):
        if not isinstance(value, list):
            raise ValueError("Packages must be a list of Package objects.")
        for package in value:
            if not isinstance(package, Package):
                raise ValueError("All elements in packages must be Package objects.")
        self._packages = list(value)

    @property
    def total_weight(self):
        return sum(package.weight for package in self._packages)

    @property
    def free_capacity(self):
        if self._truck is None:
            return None
        return self._truck.capacity - self.total_weight

    @property
    def cities(self):
        return self._cities

    @cities.setter
    def cities(self, value):
        if not isinstance(value, list):
            raise ValueError("Cities must be a list of city names.")
        if len(value) < 2:
            raise ValueError("At least two cities are required for a route.")
        for city in value:
            if not isinstance(city, str):
                raise ValueError("Each city must be a string.")
            if city not in DistanceTable.available_cities:
                raise ValueError(f"City '{city}' is not available.")
        for i in range(len(value) - 1):
            if value[i] == value[i + 1]:
                raise ValueError("Consecutive cities in the route cannot be the same.")
            
        self._cities = list(value)

    @property
    def departure_time(self):
        return self._departure_time

    @departure_time.setter
    def departure_time(self, value):
        if not isinstance(value, datetime):
            raise ValueError("Departure time must be a datetime object.")
        self._departure_time = value

    @staticmethod
    def calculate_route_distance(cities):
        if not isinstance(cities, list):
            raise ValueError("Cities must be a list of city names.")
        if len(cities) < 2:
            raise ValueError("At least two cities are required to calculate distance.")
        total_distance = 0
        for i in range(len(cities) - 1):
            city_a = cities[i]
            city_b = cities[i + 1]
            distance = DistanceTable.get_distance(city_a, city_b)
            total_distance += distance
        return total_distance

    def covers(self, start, end):
        if start not in self._cities:
            return False

        position_start = self._cities.index(start)
        stops_after = self._cities[position_start + 1:]

        return end in stops_after
    
    def is_in_progress(self, now):
        if not isinstance(now, datetime):
            raise ValueError("Current time must be a datetime object.")
        return self._departure_time <= now < self._stops[-1].stop_time

    def current_stop(self, now):
        if not isinstance(now, datetime):
            raise ValueError("Current time must be a datetime object.")
        reached = [stop for stop in self._stops if stop.stop_time <= now]
        if not reached:
            return None
        return reached[-1]  
    
    def _build_stops(self):  
        current = self._departure_time
        self._stops.append(Stop(self._cities[0], current))

        for i in range(1, len(self._cities)):
            prev_city = self._cities[i - 1]
            curr_city = self.cities[i]
            distance_curr_prev = DistanceTable.get_distance(prev_city, curr_city)
            current = current + timedelta(hours=distance_curr_prev / 87)
            self._stops.append(Stop(curr_city, current))

    def assign_truck(self, truck):
        if not isinstance(truck, Truck):
            raise ValueError("Truck must be a Truck object.")
        if self._truck is not None:
            raise ValueError("This route already has a truck.")
        if not truck.is_available:
            raise ValueError("The truck is not available.")
        if self.calculate_route_distance(self._cities) > truck.max_range:
            raise ValueError("Route is longer than the truck's max range.")

        self._truck = truck
        truck.is_available = False

    def add_package(self, package):
        if not isinstance(package, Package):
            raise ValueError("Package must be Package object.")
        if self._truck is None:
            raise ValueError("There is no truck to assign the package to.")
        for existing in self._packages:
            if existing.id == package.id:
                raise ValueError("This package is already assigned to this route.")

        if package.start_location not in self._cities:
            raise ValueError("Package start location is not on this route.")

        if package.end_location not in self._cities:
            raise ValueError("Package end location is not on this route.")

        start = self._cities.index(package.start_location)
        stops = self._cities[start + 1:]

        if package.end_location not in stops:
            raise ValueError("Package can't be assigned to this route.")

        if self.total_weight + package.weight > self._truck.capacity:
            raise ValueError("The truck capacity is over the limit.")

        end_position = start + 1 + stops.index(package.end_location)
        package.expected_arrival_time = self._stops[end_position].stop_time

        self._packages.append(package)

        