
import unittest

from data import locations
from algorithms import (
    calculate_distance,
    brute_force,
    greedy,
    dynamic_programming,
    divide_and_conquer
)


class TestDeliveryAlgorithms(unittest.TestCase):

    def check_valid_route(self, route):
        customers = list(range(1, len(locations)))

        self.assertEqual(route[0], 0)
        self.assertEqual(set(route[1:]), set(customers))
        self.assertEqual(len(route), len(locations))

    def test_brute_force(self):
        route, distance = brute_force()
        self.check_valid_route(route)
        self.assertEqual(distance, 97)

    def test_greedy(self):
        route, distance = greedy()
        self.check_valid_route(route)
        self.assertEqual(distance, calculate_distance(route))

    def test_dynamic_programming(self):
        route, distance = dynamic_programming()
        self.check_valid_route(route)
        self.assertEqual(distance, 97)

    def test_divide_and_conquer(self):
        route, distance = divide_and_conquer()
        self.check_valid_route(route)
        self.assertEqual(distance, calculate_distance(route))

    def test_optimal_algorithms_agree(self):
        brute_route, brute_distance = brute_force()
        dp_route, dp_distance = dynamic_programming()

        self.assertEqual(brute_distance, dp_distance)


if __name__ == "__main__":
    unittest.main()
