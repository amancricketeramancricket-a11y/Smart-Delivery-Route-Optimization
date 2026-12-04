
# Smart Delivery Route Optimization

## 1. Project Overview

Smart Delivery Route Optimization is a DAA project based on the Travelling Salesperson Problem (TSP).

The objective is to find an efficient delivery route where a vehicle starts from a warehouse, visits every customer exactly once, and returns to the warehouse with minimum total distance.

## 2. Problem Statement

Delivery companies need efficient routes to reduce travel distance and improve delivery planning.

This project compares different algorithmic approaches to solve the delivery route optimization problem.

## 3. Algorithms Used

1. Brute Force
2. Greedy Algorithm
3. Dynamic Programming
4. Divide and Conquer Grouping Heuristic

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- Plotly

## 5. Project Features

- Compares four algorithmic approaches.
- Supports three sample delivery networks.
- Displays total delivery distance.
- Measures execution time.
- Visualizes delivery routes.
- Displays algorithm complexity.
- Includes automated tests.

## 6. Sample Results

| Algorithm | Distance |
|---|---:|
| Brute Force | 97 km |
| Greedy | 100 km |
| Dynamic Programming | 97 km |
| Divide and Conquer Heuristic | 127 km |

## 7. Test Scenarios

| Network | Optimal Distance |
|---|---:|
| Small Network | 80 km |
| Medium Network | 80 km |
| Original Network | 97 km |

## 8. How to Run

Install dependencies:

```bash
python -m pip install streamlit pandas plotly
```

Run the application:

```bash
python -m streamlit run app.py
```

## 9. Testing

Run automated tests:

```bash
python -m unittest test_algorithms.py -v
```

Run scenario tests:

```bash
python test_scenarios.py
```

## 10. Conclusion

The project demonstrates how different algorithmic approaches can solve a delivery route optimization problem.

Brute Force and Dynamic Programming find the optimal solution for the original sample network. Greedy and the grouping heuristic provide alternative approaches with different results.

The project helps compare algorithm performance, route distances, and computational complexity.
