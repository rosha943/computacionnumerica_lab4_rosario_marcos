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


def main():
    rainfall = load_rainfall()
    nodes = [39.0, 42.0, 45.0, 51.0, 54.0]
    values = [rainfall[node] for node in nodes]
    table = divided_differences(nodes, values)
    estimated_p48 = evaluate_backward(nodes, table, 48.0)
    area = 232000000.0
    total_volume = rainfall[96.0] * 0.001 * area
    pools = total_volume / 2500
    rain_june_23 = rainfall[24.0] - rainfall[0.0]
    rain_june_24_estimated = estimated_p48 - rainfall[24.0]
    rain_june_24_real = 82.4 - rainfall[24.0]

    RESULTS.mkdir(exist_ok=True)
    with (RESULTS / "p5_volumenes.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["concepto", "valor", "unidad"])
        writer.writerow(["P(48) estimado", f"{estimated_p48:.10f}", "mm"])
        writer.writerow(["Lluvia 23 de junio", f"{rain_june_23:.10f}", "mm"])
        writer.writerow(["Lluvia 24 estimada", f"{rain_june_24_estimated:.10f}", "mm"])
        writer.writerow(["Lluvia 24 real", f"{rain_june_24_real:.10f}", "mm"])
        writer.writerow(["Volumen total", f"{total_volume:.10f}", "m3"])
        writer.writerow(["Piscinas olímpicas", f"{pools:.10f}", "piscinas"])
    with (RESULTS / "p5_resumen.txt").open("w", encoding="utf-8") as file:
        file.write(f"P(48) estimado: {estimated_p48:.10f} mm\n")
        file.write(f"Lluvia 23 de junio: {rain_june_23:.10f} mm\n")
        file.write(f"Lluvia 24 estimada: {rain_june_24_estimated:.10f} mm\n")
        file.write(f"Lluvia 24 real: {rain_june_24_real:.10f} mm\n")
        file.write(f"Volumen total: {total_volume:.10f} m3\n")
        file.write(f"Piscinas olímpicas: {pools:.10f}\n")

    print(f"P(48) estimado = {estimated_p48:.4f} mm")
    print(f"Lluvia 23 de junio = {rain_june_23:.4f} mm")
    print(f"Lluvia 24 estimada = {rain_june_24_estimated:.4f} mm")
    print(f"Lluvia 24 real = {rain_june_24_real:.4f} mm")
    print(f"Volumen total = {total_volume:.4f} m3")
    print(f"Piscinas olímpicas = {pools:.4f}")


if __name__ == "__main__":
    main()
