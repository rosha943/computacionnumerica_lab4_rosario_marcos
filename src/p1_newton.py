import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lluvia_talca.csv"
RESULTS = ROOT / "results"


def load_rainfall():
    with DATA.open(newline="", encoding="utf-8") as file:
        return {
            float(row["t_h"]): float(row["P_mm"])
            for row in csv.DictReader(file)
            if row["P_mm"].strip()
        }


def divided_differences(x, y):
    n = len(x)
    table = [[None for _ in range(n)] for _ in range(n)]
    for i, value in enumerate(y):
        table[i][0] = value
    for order in range(1, n):
        for i in range(n - order):
            table[i][order] = (
                table[i + 1][order - 1] - table[i][order - 1]
            ) / (x[i + order] - x[i])
    return table


def evaluate_backward(x, table, value):
    result = table[-1][0]
    product = 1.0
    for index in range(len(x) - 2, -1, -1):
        product *= value - x[index + 1]
        result += table[index][len(x) - 1 - index] * product
    return result


def evaluate_forward(x, table, value):
    result = table[0][0]
    product = 1.0
    for order in range(1, len(x)):
        product *= value - x[order - 1]
        result += table[0][order] * product
    return result


def write_table(path, x, table):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["x_h"] + [
            "orden_0_mm" if order == 0 else f"orden_{order}"
            for order in range(len(x))
        ])
        for i, value in enumerate(x):
            writer.writerow(
                [value] + [
                    "" if table[i][order] is None else f"{table[i][order]:.10f}"
                    for order in range(len(x))
                ]
            )


def main():
    rainfall = load_rainfall()
    x = [39.0, 42.0, 45.0, 51.0, 54.0]
    y = [rainfall[value] for value in x]
    table = divided_differences(x, y)
    estimate = evaluate_backward(x, table, 48.0)
    forward_estimate = evaluate_forward(x, table, 48.0)

    x_extended = x + [57.0]
    y_extended = y + [rainfall[57.0]]
    extended_table = divided_differences(x_extended, y_extended)
    product = 1.0
    for node in x:
        product *= 48.0 - node
    error_estimate = extended_table[0][5] * product
    real_error = 82.4 - estimate

    RESULTS.mkdir(exist_ok=True)
    write_table(RESULTS / "p1_diferencias_orden4.csv", x, table)
    write_table(RESULTS / "p1_diferencias_orden5.csv", x_extended, extended_table)
    with (RESULTS / "p1_resumen.txt").open("w", encoding="utf-8") as file:
        file.write(f"P(48) regresivo: {estimate:.10f} mm\n")
        file.write(f"P(48) progresivo: {forward_estimate:.10f} mm\n")
        file.write(f"Diferencia dividida de orden 5: {extended_table[0][5]:.10f}\n")
        file.write(f"Error estimado: {error_estimate:.10f} mm\n")
        file.write(f"Error real firmado: {real_error:.10f} mm\n")
        file.write(f"Error absoluto: {abs(real_error):.10f} mm\n")
        file.write(f"Error relativo: {abs(real_error) / 82.4:.10f}\n")

    print("Tabla de diferencias divididas:")
    for row in table:
        print(" ".join("" if value is None else f"{value:.10f}" for value in row))
    print(f"P(48) regresivo = {estimate:.4f} mm")
    print(f"P(48) progresivo = {forward_estimate:.4f} mm")
    print(f"Error estimado = {error_estimate:.4f} mm")
    print(f"Error absoluto real = {abs(real_error):.4f} mm")
    print(f"Error relativo real = {abs(real_error) / 82.4:.4%}")


if __name__ == "__main__":
    main()
