from models.distance_table import DistanceTable
from datetime import datetime

class Package:
    def __init__(self, id, start_location, end_location, weight, contact):
        self._start_location = None
        self._end_location = None
        self.id = id
        self.start_location = start_location
        self.end_location = end_location
        self.weight = weight
        self.contact = contact
        self._expected_arrival_time = None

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
    def start_location(self):
        return self._start_location

    @start_location.setter
    def start_location(self, value):
        if not isinstance(value, str):
            raise ValueError("Start location must be a string.")
        if not value:
            raise ValueError("Start location cannot be empty.")
        if value not in DistanceTable.available_cities:
            raise ValueError(f"Start location '{value}' is not available.")
        if value == self.end_location:
            raise ValueError("Start location cannot be the same as end location.")
        self._start_location = value

    @property
    def end_location(self):
        return self._end_location

    @end_location.setter
    def end_location(self, value):
        if not isinstance(value, str):
            raise ValueError("End location must be a string.")
        if not value:
            raise ValueError("End location cannot be empty.")
        if value not in DistanceTable.available_cities:
            raise ValueError(f"End location '{value}' is not available.")
        if value == self.start_location:
            raise ValueError("End location cannot be the same as start location.")
        self._end_location = value

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if not isinstance(value, int):
            raise ValueError("Weight must be an integer.")
        if isinstance(value, bool):
            raise ValueError("Weight must be a positive integer.")
        if value <= 0:
            raise ValueError("Weight must be a positive integer.")
        self._weight = value

    @property
    def contact(self):
        return self._contact

    @contact.setter
    def contact(self, value):
        if not isinstance(value, str):
            raise ValueError("Contact must be a string.")
        if not value:
            raise ValueError("Contact cannot be empty.")
        if len(value) < 5:
            raise ValueError("Contact must be at least 5 characters long.")
        if len(value) > 30:
            raise ValueError("Contact cannot be longer than 30 characters.")
        self._contact = value

    @property
    def expected_arrival_time(self):
        return self._expected_arrival_time

    @expected_arrival_time.setter
    def expected_arrival_time(self, value):
        if value is not None and not isinstance(value, datetime):
            raise ValueError("Expected arrival time must be a datetime or None.")
        self._expected_arrival_time = value
        