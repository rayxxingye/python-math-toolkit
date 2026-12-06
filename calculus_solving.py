import sympy as sp
import numpy as np


def analyze_function(expr_str: str, x_val: float, a: float, b: float) -> None:
    x = sp.Symbol("x", real=True)
    f = sp.sympify(expr_str)

    # First and second derivatives + indefinite integral
    f_prime = sp.diff(f, x)
    f_double_prime = sp.diff(f_prime, x)
    f_integral = sp.integrate(f, x)

    # Evaluate function, slope, and tangent line at x_val
    y_val = float(f.subs(x, x_val))
    slope = float(f_prime.subs(x, x_val))
    tangent_line = sp.simplify(slope * (x - x_val) + y_val)

    # Find real critical points where f'(x) = 0 and classify via Second Derivative Test
    critical_points = sp.solve(f_prime, x)
    extrema_summary = []
    for cp in critical_points:
        if cp.is_real:
            cp_val = float(cp)
            cp_y = float(f.subs(x, cp))
            concavity = float(f_double_prime.subs(x, cp))
            if concavity > 0:
                kind = "Local Minimum"
            elif concavity < 0:
                kind = "Local Maximum"
            else:
                kind = "Inflection / Flat Point"
            extrema_summary.append(f"({cp_val:.4f}, {cp_y:.4f}) -> {kind}")

    # Exact definite integral vs. Midpoint Riemann sum approximation
    exact_area = float(sp.integrate(f, (x, a, b)))
    n_steps = 10_000
    dx = (b - a) / n_steps
    midpoints = np.linspace(a + dx / 2, b - dx / 2, n_steps)
    f_num = sp.lambdify(x, f, "numpy")
    approx_area = float(np.sum(f_num(midpoints)) * dx)

    print("\n" + "=" * 52)
    print(f"Function f(x)            : {f}")
    print(f"First Derivative f'(x)   : {f_prime}")
    print(f"Second Derivative f''(x) : {f_double_prime}")
    print(f"Indefinite Integral      : {f_integral} + C")
    print(f"Tangent line at x={x_val:<6} : y = {tangent_line}")
    print("-" * 52)
    print("Critical Points (f'(x) = 0):")
    if extrema_summary:
        for item in extrema_summary:
            print(f"  * {item}")
    else:
        print("  * None found in real numbers")
    print("-" * 52)
    print(f"Exact area [{a}, {b}]      : {exact_area:.6f}")
    print(f"Riemann approx (10k)     : {approx_area:.6f}")
    print(f"Approximation error      : {abs(exact_area - approx_area):.2e}")
    print("=" * 52)


def main() -> None:
    print("=== Symbolic & Numerical Calculus Explorer ===")
    print("Examples: x**3 - 3*x + 2 | sin(x) + x**2 | exp(-x**2)\n")

    expr_input = input("Enter f(x) [Press Enter for default 'x**3 - 3*x + 2']: ").strip()
    if not expr_input:
        expr_input = "x**3 - 3*x + 2"

    try:
        x_val = float(input("Point x for tangent line [default 2.0]: ") or 2.0)
        a = float(input("Lower integration bound a [default 0.0]: ") or 0.0)
        b = float(input("Upper integration bound b [default 3.0]: ") or 3.0)
        analyze_function(expr_input, x_val, a, b)
    except Exception as err:
        print(f"\nInvalid input or unsupported expression: {err}")


if __name__ == "__main__":
    main()