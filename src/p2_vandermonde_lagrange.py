import csv
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "caudal_maule.csv"
RESULTS = ROOT / "results"


def load_flow():
    with DATA.open(newline="", encoding="utf-8") as file:
        return {
            int(row["t_dias"]): float(row["Q_m3_s"])
            for row in csv.DictReader(file)
        }


def solve_linear_system(matrix, values):
    a = [row[:] + [value] for row, value in zip(matrix, values)]
    n = len(a)
    for column in range(n):
        pivot = max(range(column, n), key=lambda row: abs(a[row][column]))
        a[column], a[pivot] = a[pivot], a[column]
        divisor = a[column][column]
        for j in range(column, n + 1):
            a[column][j] /= divisor
        for row in range(n):
            if row == column:
                continue
            factor = a[row][column]
            for j in range(column, n + 1):
                a[row][j] -= factor * a[column][j]
    return [a[row][n] for row in range(n)]


def evaluate(coefficients, value):
    result = 0.0
    for coefficient in coefficients:
        result = result * value + coefficient
    return result


def lagrange_value(nodes, values, value):
    result = 0.0
    for i, node in enumerate(nodes):
        basis = 1.0
        for j, other in enumerate(nodes):
            if i != j:
                basis *= (value - other) / (node - other)
        result += values[i] * basis
    return result


def main():
    flow = load_flow()
    nodes = [0.0, 1.0, 2.0, 3.0]
    values = [flow[int(node)] for node in nodes]
    matrix = [[node ** 3, node ** 2, node, 1.0] for node in nodes]
    cubic = solve_linear_system(matrix, values)
    lagrange_at_25 = lagrange_value(nodes, values, 2.5)
    cubic_at_25 = evaluate(cubic, 2.5)

    a3, a2, a1, _ = cubic
    discriminant = (2 * a2) ** 2 - 4 * (3 * a3) * a1
    roots = [
        (-(2 * a2) + math.sqrt(discriminant)) / (2 * 3 * a3),
        (-(2 * a2) - math.sqrt(discriminant)) / (2 * 3 * a3),
    ]
    physical_root = next(root for root in roots if 0.0 <= root <= 3.0)
    cubic_peak = evaluate(cubic, physical_root)

    quadratic_nodes = [1.0, 2.0, 3.0]
    quadratic_values = [flow[int(node)] for node in quadratic_nodes]
    quadratic_matrix = [[node ** 2, node, 1.0] for node in quadratic_nodes]
    quadratic = solve_linear_system(quadratic_matrix, quadratic_values)
    qa2, qa1, _ = quadratic
    quadratic_root = -qa1 / (2 * qa2)
    quadratic_peak = evaluate(quadratic, quadratic_root)

    RESULTS.mkdir(exist_ok=True)
    with (RESULTS / "p2_resumen.txt").open("w", encoding="utf-8") as file:
        file.write("Matriz de Vandermonde:\n")
        for row in matrix:
            file.write(" ".join(f"{value:.0f}" for value in row) + "\n")
        file.write("\nCoeficientes cúbicos [a3,a2,a1,a0]:\n")
        file.write(" ".join(f"{value:.10f}" for value in cubic) + "\n")
        file.write(f"\nP3(2.5) Vandermonde: {cubic_at_25:.10f} m3/s\n")
        file.write(f"P3(2.5) Lagrange: {lagrange_at_25:.10f} m3/s\n")
        file.write(f"Raíces de P3': {roots[0]:.10f}, {roots[1]:.10f}\n")
        file.write(f"Peak cúbico: t={physical_root:.10f} días, Q={cubic_peak:.10f} m3/s\n")
        file.write("\nCoeficientes cuadráticos [a2,a1,a0]:\n")
        file.write(" ".join(f"{value:.10f}" for value in quadratic) + "\n")
        file.write(f"Peak cuadrático: t={quadratic_root:.10f} días, Q={quadratic_peak:.10f} m3/s\n")

    print("Coeficientes cúbicos:", " ".join(f"{value:.4f}" for value in cubic))
    print(f"P3(2.5) Vandermonde = {cubic_at_25:.4f} m3/s")
    print(f"P3(2.5) Lagrange = {lagrange_at_25:.4f} m3/s")
    print(f"Peak cúbico: t = {physical_root:.4f} días, Q = {cubic_peak:.4f} m3/s")
    print(f"Peak cuadrático: t = {quadratic_root:.4f} días, Q = {quadratic_peak:.4f} m3/s")


if __name__ == "__main__":
    main()
