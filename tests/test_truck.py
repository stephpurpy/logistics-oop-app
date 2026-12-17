import unittest
from models.truck import Truck

class TestTruck(unittest.TestCase):
    def test_properties(self):
        truck = Truck(1, "Truck A", 1000, 500, True)

        self.assertEqual(truck.id, 1)
        self.assertEqual(truck.name, "Truck A")
        self.assertEqual(truck.capacity, 1000)
        self.assertEqual(truck.max_range, 500)
        self.assertTrue(truck.is_available)

    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            Truck(-1, "Truck A", 1000, 500, True)

        with self.assertRaises(ValueError):
            Truck(0, "Truck A", 1000, 500, True)

        with self.assertRaises(ValueError):
            Truck("invalid_id", "Truck A", 1000, 500, True)

        with self.assertRaises(ValueError):
            Truck(True, "Truck A", 1000, 500, True)
    
    def test_invalid_name(self):
        with self.assertRaises(ValueError):
            Truck(1, "", 1000, 500, True)

        with self.assertRaises(ValueError):
            Truck(1, "A", 1000, 500, True)

        with self.assertRaises(ValueError):
            Truck(1, "AB", 1000, 500, True)

        with self.assertRaises(ValueError):
            Truck(1, "A" * 51, 1000, 500, True)

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            Truck(1, "Truck A", -1000, 500, True)

        with self.assertRaises(ValueError):
            Truck(1, "Truck A", 0, 500, True)

        with self.assertRaises(ValueError):
            Truck(1, "Truck A", "invalid_capacity", 500, True)

    def test_invalid_max_range(self):
        with self.assertRaises(ValueError):
            Truck(1, "Truck A", 1000, -500, True)

        with self.assertRaises(ValueError):
            Truck(1, "Truck A", 1000, 0, True)

        with self.assertRaises(ValueError):
            Truck(1, "Truck A", 1000, "invalid_max_range", True)
    
    def test_invalid_is_available(self):
        with self.assertRaises(ValueError):
            Truck(1, "Truck A", 1000, 500, "invalid_is_available")
        
        with self.assertRaises(ValueError):
            Truck(1, "Truck A", 1000, 500, None)

        with self.assertRaises(ValueError):
            Truck(1, "Truck A", 1000, 500, 123)