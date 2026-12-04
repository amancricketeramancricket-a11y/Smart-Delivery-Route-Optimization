
import streamlit as st
import pandas as pd
import time
import plotly.graph_objects as go

from data import locations, location_coordinates, distance_matrix
from algorithms import (
    brute_force,
    greedy,
    dynamic_programming,
    divide_and_conquer
)

st.set_page_config(
    page_title="Smart Delivery Route Optimization",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Smart Delivery Route Optimization")
st.write("Compare algorithms to find efficient delivery routes.")

scenarios = {
    "Original Network": distance_matrix,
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
    ]
}

scenario = st.selectbox(
    "Select Delivery Network",
    list(scenarios.keys())
)

matrix = scenarios[scenario]

algorithm_functions = {
    "Brute Force": brute_force,
    "Greedy": greedy,
    "Dynamic Programming": dynamic_programming,
    "Divide and Conquer": divide_and_conquer
}

network_locations = (
    locations[:len(matrix)]
    if scenario == "Original Network"
    else ["Warehouse"] + [
        f"Customer {chr(64 + i)}"
        for i in range(1, len(matrix))
    ]
)

results = []
routes = {}

for name, function in algorithm_functions.items():
    start = time.perf_counter()
    route, distance = function(matrix)
    elapsed = time.perf_counter() - start

    routes[name] = route

    route_names = [network_locations[i] for i in route]
    route_names.append(network_locations[0])

    results.append({
        "Algorithm": name,
        "Distance (km)": distance,
        "Execution Time (seconds)": elapsed,
        "Route": " -> ".join(route_names)
    })

df = pd.DataFrame(results)
best = df.loc[df["Distance (km)"].idxmin()]

st.divider()

col1, col2, col3 = st.columns(3)

col1.metric("Total Locations", len(matrix))
col2.metric("Shortest Distance", f"{best['Distance (km)']} km")
col3.metric("Best Distance Result", best["Algorithm"])

st.divider()

st.subheader("📊 Algorithm Distance Comparison")
st.bar_chart(df.set_index("Algorithm")["Distance (km)"])

st.subheader("📋 Algorithm Results")
st.dataframe(
    df[["Algorithm", "Distance (km)", "Execution Time (seconds)"]],
    use_container_width=True,
    hide_index=True
)

st.divider()

st.subheader("🗺️ Delivery Route Visualization")

selected = st.selectbox(
    "Choose Algorithm",
    list(algorithm_functions.keys())
)

route = list(routes[selected]) + [0]
route_names = [network_locations[i] for i in route]

if scenario == "Original Network":
    coordinates = [
        location_coordinates[name]
        for name in route_names
    ]
else:
    coordinates = [
        (i, (i * 3) % 7)
        for i in route
    ]

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=[point[0] for point in coordinates],
    y=[point[1] for point in coordinates],
    mode="lines+markers+text",
    text=route_names,
    textposition="top center",
    marker=dict(size=13),
    line=dict(width=3),
    name="Delivery Route"
))

fig.update_layout(
    title=f"{selected} Route",
    xaxis_title="Illustrative X Coordinate",
    yaxis_title="Illustrative Y Coordinate",
    template="plotly_white",
    height=500
)

st.plotly_chart(fig, use_container_width=True)

st.success(
    f"Total Delivery Distance: {df[df['Algorithm'] == selected]['Distance (km)'].iloc[0]} km"
)

st.write("**Delivery Sequence:**")
st.write(df[df["Algorithm"] == selected]["Route"].iloc[0])

st.divider()

st.subheader("📚 Algorithm Complexity")

complexity = pd.DataFrame({
    "Algorithm": [
        "Brute Force",
        "Greedy",
        "Dynamic Programming",
        "Divide and Conquer Heuristic"
    ],
    "Time Complexity": [
        "O(n!)",
        "O(n²)",
        "O(n² × 2ⁿ)",
        "Factorial in group sizes"
    ],
    "Space Complexity": [
        "O(n)",
        "O(n)",
        "O(n × 2ⁿ)",
        "O(n)"
    ]
})

st.table(complexity)

st.divider()

st.subheader("About the Project")

st.write("""
This project solves a delivery route optimization problem
based on the Travelling Salesperson Problem.

The vehicle starts at a warehouse, visits every customer
exactly once, and returns to the warehouse.

Four algorithmic approaches are compared using sample
distance networks.

The Divide and Conquer implementation is a group-based
heuristic and does not guarantee the optimal TSP route.
""")

st.caption("DAA Academic Project | Smart Delivery Route Optimization")
