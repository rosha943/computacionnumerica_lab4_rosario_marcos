import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAIN_DATA = ROOT / "data" / "lluvia_talca.csv"
FLOW_DATA = ROOT / "data" / "caudal_maule.csv"
RESULTS = ROOT / "results"


def load_rainfall():
    with RAIN_DATA.open(newline="", encoding="utf-8") as file:
        return {
            float(row["t_h"]): float(row["P_mm"])
            for row in csv.DictReader(file)
            if row["P_mm"].strip()
        }


def load_flow():
    with FLOW_DATA.open(newline="", encoding="utf-8") as file:
        return {
            int(row["t_dias"]): float(row["Q_m3_s"])
            for row in csv.DictReader(file)
        }


def central(values, point, step):
    return (values[point + step] - values[point - step]) / (2 * step)


def main():
    rainfall = load_rainfall()
    flow = load_flow()
    rain_points = [6, 18, 30, 54, 78]
    flow_points = list(range(1, 8))
    rain_derivatives = {point: central(rainfall, point, 3) for point in rain_points}
    rain_78_h1 = central(rainfall, 78, 1)
    flow_derivatives = {point: central(flow, point, 1) for point in flow_points}
    max_intensity = max(rain_derivatives.values())
    water_per_hour = max_intensity * 0.001 * 232000000

    RESULTS.mkdir(exist_ok=True)
    with (RESULTS / "p3_derivadas.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["serie", "t", "h", "derivada", "unidad"])
        for point, value in rain_derivatives.items():
            writer.writerow(["lluvia", point, 3, f"{value:.10f}", "mm/h"])
        writer.writerow(["lluvia", 78, 1, f"{rain_78_h1:.10f}", "mm/h"])
        for point, value in flow_derivatives.items():
            writer.writerow(["caudal", point, 1, f"{value:.10f}", "(m3/s)/dia"])
    with (RESULTS / "p3_resumen.txt").open("w", encoding="utf-8") as file:
        file.write(f"Mayor intensidad con h=3: {max_intensity:.10f} mm/h\n")
        file.write(f"Agua sobre Talca: {water_per_hour:.10f} m3/h\n")
        file.write(f"P'(78) con h=1: {rain_78_h1:.10f} mm/h\n")
        file.write(f"P'(78) con h=3: {rain_derivatives[78]:.10f} mm/h\n")
        for point, value in flow_derivatives.items():
            file.write(f"Q'({point}) = {value:.10f} (m3/s)/dia\n")

    print("Derivadas de lluvia:")
    for point, value in rain_derivatives.items():
        print(f"P'({point}) = {value:.4f} mm/h")
    print(f"P'(78) con h=1 = {rain_78_h1:.4f} mm/h")
    print(f"Agua sobre Talca = {water_per_hour:.4f} m3/h")
    print("Derivadas de caudal:")
    for point, value in flow_derivatives.items():
        print(f"Q'({point}) = {value:.4f} (m3/s)/dia")


if __name__ == "__main__":
    main()
