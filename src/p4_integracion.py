import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "caudal_maule.csv"
RESULTS = ROOT / "results"
SECONDS_PER_DAY = 86400


def load_flow():
    with DATA.open(newline="", encoding="utf-8") as file:
        return {
            int(row["t_dias"]): float(row["Q_m3_s"])
            for row in csv.DictReader(file)
        }


def trapezoid(values, h):
    return h * ((values[0] + values[-1]) / 2 + sum(values[1:-1]))


def simpson_one_third_blocks(values, h):
    return sum(
        h / 3 * (values[i] + 4 * values[i + 1] + values[i + 2])
        for i in range(0, len(values) - 2, 2)
    )


def simpson_three_eighths_blocks(values, h):
    return sum(
        3 * h / 8 * (
            values[i] + 3 * values[i + 1] + 3 * values[i + 2] + values[i + 3]
        )
        for i in range(0, len(values) - 3, 3)
    )


def newton_cotes_four_blocks(values, h):
    return sum(
        4 * h / 90 * (
            7 * values[i]
            + 32 * values[i + 1]
            + 12 * values[i + 2]
            + 32 * values[i + 3]
            + 7 * values[i + 4]
        )
        for i in range(0, len(values) - 4, 4)
    )


def main():
    flow = load_flow()
    values = [flow[day] for day in range(13)]
    methods = {
        "Trapecio": trapezoid(values, 1.0),
        "Simpson 1/3": simpson_one_third_blocks(values, 1.0),
        "Simpson 3/8": simpson_three_eighths_blocks(values, 1.0),
        "Newton-Cotes n=4": newton_cotes_four_blocks(values, 1.0),
    }
    volumes = {
        name: integral * SECONDS_PER_DAY
        for name, integral in methods.items()
    }
    baseline = 268.15 * 12 * SECONDS_PER_DAY
    excess = volumes["Simpson 1/3"] - baseline
    excess_mm3 = excess / 1e6
    capacity_percentage = excess_mm3 / 1544 * 100

    RESULTS.mkdir(exist_ok=True)
    with (RESULTS / "p4_volumenes.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["metodo", "integral_m3_s_dia", "volumen_m3", "volumen_Mm3"])
        for name, integral in methods.items():
            writer.writerow([
                name,
                f"{integral:.10f}",
                f"{volumes[name]:.10f}",
                f"{volumes[name] / 1e6:.10f}",
            ])
    with (RESULTS / "p4_resumen.txt").open("w", encoding="utf-8") as file:
        for name, volume in volumes.items():
            file.write(f"{name}: {volume / 1e6:.10f} Mm3\n")
        file.write(f"Volumen base: {baseline / 1e6:.10f} Mm3\n")
        file.write(f"Exceso Simpson 1/3: {excess_mm3:.10f} Mm3\n")
        file.write(f"Porcentaje de capacidad Colbun: {capacity_percentage:.10f}%\n")

    for name, volume in volumes.items():
        print(f"{name}: {volume / 1e6:.4f} Mm3")
    print(f"Volumen base: {baseline / 1e6:.4f} Mm3")
    print(f"Exceso: {excess_mm3:.4f} Mm3")
    print(f"Porcentaje de capacidad Colbun: {capacity_percentage:.4f}%")


if __name__ == "__main__":
    main()
