
from itertools import permutations

def calculate_route_distance(route, matrix):
    return sum(
        matrix[route[i]][route[i + 1]]
        for i in range(len(route) - 1)
    ) + matrix[route[-1]][route[0]]


def brute_force_test(matrix):
    customers = range(1, len(matrix))
    best_distance = float("inf")

    for order in permutations(customers):
        route = (0,) + order
        distance = calculate_route_distance(route, matrix)
        best_distance = min(best_distance, distance)

    return best_distance


scenarios = {
    "Small Network": [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ],

    "Medium Network": [
        [0, 12, 18, 22, 15],
        [12, 0, 25, 30, 20],
        [18, 25, 0, 14, 28],
        [22, 30, 14, 0, 16],
        [15, 20, 28, 16, 0]
    ],

    "Original Network": [
        [0, 10, 15, 20, 12, 18],
        [10, 0, 35, 25, 17, 22],
        [15, 35, 0, 30, 20, 28],
        [20, 25, 30, 0, 16, 14],
        [12, 17, 20, 16, 0, 24],
        [18, 22, 28, 14, 24, 0]
    ]
}


print("SMART DELIVERY - TEST SCENARIOS")
print("=" * 40)

for name, matrix in scenarios.items():
    result = brute_force_test(matrix)
    print(name, ":", result, "km")
