
class Truck:
    def __init__(self, id, name, capacity, max_range, is_available):
        self.id = id
        self.name = name
        self.capacity = capacity
        self.max_range = max_range
        self.is_available = is_available

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, value):
        if not isinstance(value, int):
            raise ValueError("ID must be an integer.")
        if isinstance(value, bool):
            raise ValueError("ID must be a positive integer.")
        if value <= 0:
            raise ValueError("ID must be a positive integer.")
        self._id = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if value is None or not isinstance(value, str) or value.strip() == "":
            raise ValueError("Name must be a non-empty string.")
        if len(value) < 3 or len(value) > 50:
            raise ValueError("Name must be between 3 and 50 characters long.")
        self._name = value

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        if not isinstance(value, int):
            raise ValueError("Capacity must be an integer.")
        if isinstance(value, bool):
            raise ValueError("Capacity must be a positive integer.")
        if value <= 0:
            raise ValueError("Capacity must be a positive integer.")
        self._capacity = value

    @property
    def max_range(self):
        return self._max_range
    
    @max_range.setter
    def max_range(self, value):
        if not isinstance(value, int):
            raise ValueError("Max range must be an integer.")
        if isinstance(value, bool):
            raise ValueError("Max range must be a positive integer.")
        if value <= 0:
            raise ValueError("Max range must be a positive integer.")
        self._max_range = value

    @property
    def is_available(self):
        return self._is_available

    @is_available.setter
    def is_available(self, value):
        if not isinstance(value, bool):
            raise ValueError("is_available must be a boolean.")
        self._is_available = value