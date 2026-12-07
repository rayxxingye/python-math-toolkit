import numpy as np
import sympy as sp


def eval_real(expr: sp.Expr, label: str) -> float:
    """Safely evaluate a SymPy expression to a real Python float."""
    val = sp.N(expr)
    if not val.is_real or not val.is_finite:
        raise ValueError(f"{label} produced a non-real or undefined value: {val}")
    return float(val)


def analyze_function(expr_str: str, x_val: float, a: float, b: float) -> None:
    x = sp.Symbol("x", real=True)

    # 1. Bind 'x' via locals so sympify uses the exact same symbol object
    f = sp.sympify(expr_str, locals={"x": x})

    # 2. Ensure no unexpected variables (e.g., 't' or 'y') were entered
    extra_vars = f.free_symbols - {x}
    if extra_vars:
        names = ", ".join(str(v) for v in extra_vars)
        raise ValueError(f"Only variable 'x' is supported (found: {names}).")

    # 3. Symbolic derivatives & indefinite integral
    f_prime = sp.diff(f, x)
    f_double_prime = sp.diff(f_prime, x)
    f_integral = sp.integrate(f, x)

    # 4. Evaluate function, slope, and tangent line at x_val
    y_val = eval_real(f.subs(x, x_val), f"f({x_val})")
    slope = eval_real(f_prime.subs(x, x_val), f"f'({x_val})")
    tangent_line = sp.simplify(slope * (x - x_val) + y_val)

    # 5. Find real critical points where f'(x) = 0 and classify via Second Derivative Test
    try:
        critical_points = sp.solve(f_prime, x)
    except NotImplementedError:
        critical_points = []

    extrema_summary = []
    for cp in critical_points:
        if cp.is_real:
            cp_val = float(sp.N(cp))
            cp_y = eval_real(f.subs(x, cp), f"f({cp_val})")
            concavity = eval_real(f_double_prime.subs(x, cp), f"f''({cp_val})")
            if concavity > 0:
                kind = "Local Minimum"
            elif concavity < 0:
                kind = "Local Maximum"
            else:
                kind = "Inflection / Flat Point"
            extrema_summary.append(f"({cp_val:.4f}, {cp_y:.4f}) -> {kind}")

    # 6. Exact definite integral (with numerical fallback for non-elementary integrals)
    exact_expr = sp.integrate(f, (x, a, b))
    exact_area = eval_real(exact_expr, f"Definite integral on [{a}, {b}]")

    # 7. Midpoint Riemann sum approximation
    n_steps = 10_000
    dx = (b - a) / n_steps
    midpoints = np.linspace(a + dx / 2, b - dx / 2, n_steps)
    f_num = sp.lambdify(x, f, "numpy")
    y_samples = np.broadcast_to(f_num(midpoints), midpoints.shape)
    approx_area = float(np.sum(y_samples) * dx)

    print("\n" + "=" * 54)
    print(f"Function f(x)            : {f}")
    print(f"First Derivative f'(x)   : {f_prime}")
    print(f"Second Derivative f''(x) : {f_double_prime}")
    print(f"Indefinite Integral      : {f_integral} + C")
    print(f"Tangent line at x={x_val:<6} : y = {tangent_line}")
    print("-" * 54)
    print("Critical Points (f'(x) = 0):")
    if extrema_summary:
        for item in extrema_summary:
            print(f"  * {item}")
    else:
        print("  * None found in real numbers")
    print("-" * 54)
    print(f"Exact area [{a}, {b}]      : {exact_area:.6f}")
    print(f"Riemann approx (10k)     : {approx_area:.6f}")
    print(f"Approximation error      : {abs(exact_area - approx_area):.2e}")
    print("=" * 54)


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
