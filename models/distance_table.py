
class DistanceTable:
    table = {
        ("SYD", "MEL"): 877,
        ("SYD", "ADL"): 1376,
        ("SYD", "ASP"): 2762,
        ("SYD", "BRI"): 909,
        ("SYD", "DAR"): 3935,
        ("SYD", "PER"): 4016,
        ("MEL", "ADL"): 725,
        ("MEL", "ASP"): 2255,
        ("MEL", "BRI"): 1765,
        ("MEL", "DAR"): 3752,
        ("MEL", "PER"): 3509,
        ("ADL", "ASP"): 1530,
        ("ADL", "BRI"): 1927,
        ("ADL", "DAR"): 3027,
        ("ADL", "PER"): 2785,
        ("ASP", "BRI"): 2993,
        ("ASP", "DAR"): 1497,
        ("ASP", "PER"): 2481,
        ("BRI", "DAR"): 3426,
        ("BRI", "PER"): 4311,
        ("DAR", "PER"): 4025,
    }

    available_cities = set(["SYD", "MEL", "ADL", "ASP", "BRI", "DAR", "PER"])

    @classmethod
    def get_distance(cls, origin, destination):
        if origin not in cls.available_cities:
            raise ValueError(f"Origin city '{origin}' is not available.")
        if destination not in cls.available_cities:
            raise ValueError(f"Destination city '{destination}' is not available.")
        if origin == destination:
            raise ValueError("Origin and destination cannot be the same.")
        if (origin, destination) in cls.table:
            return cls.table[(origin, destination)]
        elif (destination, origin) in cls.table:
            return cls.table[(destination, origin)]
        else:
            raise ValueError(f"Distance between {origin} and {destination} not found.")