
import time

from data import locations
from algorithms import (
    brute_force,
    greedy,
    dynamic_programming,
    divide_and_conquer
)


def display_result(name, algorithm):
    start_time = time.perf_counter()

    route, distance = algorithm()

    end_time = time.perf_counter()

    route_names = [locations[i] for i in route]
    route_names.append(locations[0])

    print("\nAlgorithm:", name)
    print("Delivery Route:", " -> ".join(route_names))
    print("Total Distance:", distance, "km")
    print("Execution Time:", round(end_time - start_time, 6), "seconds")


print("=" * 55)
print("       SMART DELIVERY ROUTE OPTIMIZATION")
print("=" * 55)

display_result("Brute Force", brute_force)
display_result("Greedy", greedy)
display_result("Dynamic Programming", dynamic_programming)
display_result("Divide and Conquer", divide_and_conquer)

print("\n" + "=" * 55)
print("PROJECT EXECUTION COMPLETED")
print("=" * 55)
