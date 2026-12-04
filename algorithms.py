
from itertools import permutations
from functools import lru_cache
from data import locations, distance_matrix


def calculate_distance(route, matrix=None):
    if matrix is None:
        matrix = distance_matrix

    total = 0

    for i in range(len(route) - 1):
        total += matrix[route[i]][route[i + 1]]

    total += matrix[route[-1]][route[0]]

    return total


def brute_force(matrix=None):
    if matrix is None:
        matrix = distance_matrix

    n = len(matrix)
    customers = range(1, n)

    best_route = None
    best_distance = float("inf")

    for order in permutations(customers):
        route = (0,) + order
        distance = calculate_distance(route, matrix)

        if distance < best_distance:
            best_distance = distance
            best_route = route

    return best_route, best_distance


def greedy(matrix=None):
    if matrix is None:
        matrix = distance_matrix

    n = len(matrix)
    unvisited = set(range(1, n))
    route = [0]
    current = 0

    while unvisited:
        next_location = min(
            unvisited,
            key=lambda city: matrix[current][city]
        )

        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    return route, calculate_distance(route, matrix)


def dynamic_programming(matrix=None):
    if matrix is None:
        matrix = distance_matrix

    n = len(matrix)

    @lru_cache(None)
    def solve(current, visited):
        if visited == (1 << n) - 1:
            return matrix[current][0], ()

        best_cost = float("inf")
        best_path = ()

        for city in range(1, n):
            if not visited & (1 << city):
                cost, path = solve(
                    city,
                    visited | (1 << city)
                )

                total = matrix[current][city] + cost

                if total < best_cost:
                    best_cost = total
                    best_path = (city,) + path

        return best_cost, best_path

    cost, path = solve(0, 1)
    route = (0,) + path

    return route, cost


def divide_and_conquer(matrix=None):
    if matrix is None:
        matrix = distance_matrix

    n = len(matrix)

    if n <= 2:
        return brute_force(matrix)

    middle = n // 2

    first_group = list(range(1, middle + 1))
    second_group = list(range(middle + 1, n))

    first_route = min(
        permutations(first_group),
        key=lambda p: calculate_distance((0,) + p, matrix)
    )

    second_route = min(
        permutations(second_group),
        key=lambda p: calculate_distance((0,) + p, matrix)
    )

    candidates = [
        (0,) + first_route + second_route,
        (0,) + second_route + first_route
    ]

    best_route = min(
        candidates,
        key=lambda route: calculate_distance(route, matrix)
    )

    return best_route, calculate_distance(best_route, matrix)
