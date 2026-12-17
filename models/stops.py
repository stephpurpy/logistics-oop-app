from datetime import datetime
from models.distance_table import DistanceTable

class Stop:
    def __init__(self, location, stop_time):
        self.location = location
        self.stop_time = stop_time

    @property
    def location(self):
        return self._location

    @location.setter
    def location(self, value):
        if not isinstance(value, str):
            raise ValueError("Stop location must be a string.")
        if not value:
            raise ValueError("Stop location cannot be empty.")
        if value not in DistanceTable.available_cities:
            raise ValueError(f"Stop location '{value}' is not available.")
        self._location = value

    @property
    def stop_time(self):
        return self._stop_time

    @stop_time.setter
    def stop_time(self, value):
        if not isinstance(value, datetime):
            raise ValueError("Stop time must be a datetime object.")
        self._stop_time = value
