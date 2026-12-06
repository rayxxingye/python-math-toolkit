# Python Math & Simulation Toolkit

A collection of command-line Python projects exploring **Calculus**, **2D Coordinate Geometry**, and **Monte Carlo Probability Simulations**. Built to demonstrate mathematical problem-solving, symbolic computation, and numerical approximation in Python.

---

## Projects Included

### 1. `calculus_explorer.py` — Symbolic & Numerical Calculus Explorer
An interactive tool that analyzes single-variable functions using symbolic algebra (`SymPy`) and numerical methods (`NumPy`).
* **Features:**
  * Computes exact first derivatives f'(x), second derivatives f''(x), and indefinite integrals \(\int f(x)\,dx\).
  * Finds tangent line equations y = mx + b at any chosen point x.
  * Detects real critical points (f'(x) = 0) and classifies local maxima and minima using the Second Derivative Test.
  * Compares exact definite integrals against a 10,000-slice Midpoint Riemann Sum approximation.

#### Sample Output
```text
====================================================
Function f(x)            : x**3 - 3*x + 2
First Derivative f'(x)   : 3*x**2 - 3
Second Derivative f''(x) : 6*x
Indefinite Integral      : x**4/4 - 3*x**2/2 + 2*x + C
Tangent line at x=2.0    : y = 9.0*x - 14.0
----------------------------------------------------
Critical Points (f'(x) = 0):
  * (-1.0000, 4.0000) -> Local Maximum
  * (1.0000, 0.0000) -> Local Minimum
----------------------------------------------------
Exact area [0.0, 3.0]      : 12.750000
Riemann approx (10k)     : 12.750000
Approximation error      : 1.01e-07
====================================================
```

---

### 2. `geometry_analyzer.py` — 2D Coordinate Geometry & Polygon Analyzer
A pure-Python geometric engine (zero external dependencies) for analyzing arbitrary 2D polygons.
* **Features:**
  * Calculates polygon perimeter using Euclidean distance.
  * Computes exact polygon area using the **Shoelace Theorem**:
    $$A = \frac{1}{2} \left| \sum_{i=1}^{n} (x_i y_{i+1} - x_{i+1} y_i) \right|$$
  * Tests whether any 2D coordinate lies inside or outside a polygon using the **Ray-Casting Algorithm**.

---

### 3. `probability_simulator.py` — Monte Carlo Probability Simulator
Uses repeated random sampling to verify classic probability theorems and geometric approximations.
* **Features:**
  * **Birthday Paradox Simulator:** Runs 20,000 randomized trials to estimate shared birthday probabilities and compares results against exact combinatorial math.
  * **Monte Carlo $\pi$ Estimator:** Estimates $\pi$ by simulating random points inside a unit square and measuring the ratio falling inside an inscribed circle ($x^2 + y^2 \le 1$).

---

## Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd python-math-toolkit
   ```

2. **Install dependencies** (only required for `calculus_explorer.py`):
   ```bash
   pip install sympy numpy
   ```

3. **Run any script:**
   ```bash
   python calculus_explorer.py
   python geometry_analyzer.py
   python probability_simulator.py
   ```

---

## Future Improvements
* Add Newton-Raphson root-finding visualization in `calculus_explorer.py`.
* Add 2D matrix transformations (rotation, scaling, reflection) to `geometry_analyzer.py`.
* Add Monty Hall and Gambler's Ruin simulations to `probability_simulator.py`.
