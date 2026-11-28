from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "datasets" / "sensor-calibration.csv"


def load(path):
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    xs = [float(row["temperature_C"]) for row in rows]
    ys = [float(row["voltage_V"]) for row in rows]
    return xs, ys


def fit_linear(xs, ys):
    n = len(xs)
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n
    sxx = sum((x - mean_x) ** 2 for x in xs)
    sxy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    slope = sxy / sxx
    intercept = mean_y - slope * mean_x
    return slope, intercept


def r_squared(xs, ys, slope, intercept):
    mean_y = sum(ys) / len(ys)
    ss_tot = sum((y - mean_y) ** 2 for y in ys)
    ss_res = sum((y - (slope * x + intercept)) ** 2 for x, y in zip(xs, ys))
    return 1 - ss_res / ss_tot


def main():
    xs, ys = load(DATA)
    slope, intercept = fit_linear(xs, ys)
    r2 = r_squared(xs, ys, slope, intercept)

    print(f"n = {len(xs)}")
    print(f"model: V = {slope:.6f} * T + {intercept:.6f}")
    print(f"sensitivity: {slope * 1000:.3f} mV per degC")
    print(f"R^2 = {r2:.6f}")
    print("residuals (V):")
    for x, y in zip(xs, ys):
        predicted = slope * x + intercept
        residual = y - predicted
        print(f"  T={x:>5.1f} C  measured={y:.3f}  predicted={predicted:.3f}  residual={residual:+.3f}")


if __name__ == "__main__":
    main()
