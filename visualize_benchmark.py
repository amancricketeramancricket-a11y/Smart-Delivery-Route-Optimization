import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("benchmark_results.csv")

pivot = df.pivot(
    index="Scenario",
    columns="Algorithm",
    values="Distance (km)"
)

pivot.plot(kind="bar", figsize=(10, 6))
plt.title("Delivery Distance Comparison")
plt.xlabel("Delivery Network")
plt.ylabel("Distance (km)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("distance_comparison.png")
plt.show()

time_pivot = df.pivot(
    index="Scenario",
    columns="Algorithm",
    values="Execution Time (seconds)"
)

time_pivot.plot(kind="bar", figsize=(10, 6))
plt.title("Algorithm Execution Time Comparison")
plt.xlabel("Delivery Network")
plt.ylabel("Execution Time (seconds)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("execution_time_comparison.png")
plt.show()

print("Both graphs generated successfully.")