
import time
import pandas as pd

from algorithms import (
    brute_force,
    greedy,
    dynamic_programming,
    divide_and_conquer
)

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

algorithms = {
    "Brute Force": brute_force,
    "Greedy": greedy,
    "Dynamic Programming": dynamic_programming,
    "Divide and Conquer": divide_and_conquer
}

results = []

for scenario, matrix in scenarios.items():
    for name, algorithm in algorithms.items():
        start = time.perf_counter()
        route, distance = algorithm(matrix)
        elapsed = time.perf_counter() - start

        results.append({
            "Scenario": scenario,
            "Algorithm": name,
            "Distance (km)": distance,
            "Execution Time (seconds)": round(elapsed, 8)
        })

df = pd.DataFrame(results)

print("\nSMART DELIVERY - PERFORMANCE BENCHMARK")
print("=" * 65)
print(df.to_string(index=False))

df.to_csv("benchmark_results.csv", index=False)

print("\nBenchmark completed.")
print("Results saved to benchmark_results.csv")
