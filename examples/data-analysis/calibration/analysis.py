"""Reproducible illustrative calibration analysis; input data is synthetic."""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    import scipy
    from scipy.optimize import curve_fit
except ImportError as exc:
    raise SystemExit(
        "Dependency belum tersedia: " + str(exc) + ". Demo CSV ini memerlukan "
        "numpy, scipy, pandas, dan matplotlib; tidak ada paket yang dipasang otomatis."
    ) from exc


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "sample-data.csv"
CONFIG_PATH = ROOT / "analysis" / "config.json"
RESULTS_DIR = ROOT / "results"
FIGURES_DIR = ROOT / "figures"
GRAPH_EXAMPLES_DIR = ROOT.parent.parent / "scientific-graphs"
GRAPH_FIGURES_DIR = GRAPH_EXAMPLES_DIR / "figures"


def linear_model(x: np.ndarray, intercept: float, slope: float) -> np.ndarray:
    return intercept + slope * x


def save_figure(fig: plt.Figure, output_dir: Path, stem: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / f"{stem}.png", dpi=180, bbox_inches="tight")
    fig.savefig(output_dir / f"{stem}.pdf", bbox_inches="tight")
    plt.close(fig)


def write_caption(output_dir: Path, filename: str, content: str) -> None:
    with (output_dir / f"{filename}-caption.md").open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(content.strip() + "\n")


def main() -> None:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    if config.get("fit_model") != "linear: voltage = intercept + slope * concentration":
        raise SystemExit("Model pada config tidak didukung oleh script demo ini.")
    if config.get("fit_target") != "concentration_level_means":
        raise SystemExit("fit_target tidak didukung; demo hanya mem-fit mean per level konsentrasi.")
    if config.get("weighting") != "inverse_combined_standard_uncertainty_squared":
        raise SystemExit("Aturan weighting pada config tidak didukung oleh script demo ini.")
    if config.get("type_b_distribution") != "rectangular":
        raise SystemExit("Demo hanya mendukung Type B rectangular.")
    if config.get("type_b_shared_across_replicates") is not True:
        raise SystemExit("Demo mengasumsikan Type B shared antar-replikasi; perbarui script sebelum mengubah asumsi.")
    df = pd.read_csv(DATA_PATH)
    required = {"concentration_mg_L", "replicate", "output_voltage_V"}
    missing_columns = required.difference(df.columns)
    if missing_columns:
        raise SystemExit(f"Kolom wajib tidak ditemukan: {sorted(missing_columns)}")
    if df[list(required)].isna().any().any():
        raise SystemExit("Ada nilai kosong. Demo berhenti; script tidak menghapus atau mengimputasi data.")
    if df.duplicated(["concentration_mg_L", "replicate"]).any():
        raise SystemExit("Kombinasi konsentrasi-replikasi duplikat. Periksa source; data tidak diubah.")
    if (df["output_voltage_V"] < 0).any():
        raise SystemExit("Ada voltage negatif di data contoh; validasi domain diperlukan sebelum analisis.")

    group = (
        df.groupby("concentration_mg_L", sort=True)["output_voltage_V"]
        .agg(mean="mean", sd="std", n="count")
        .reset_index()
    )
    if (group["n"] < 2).any():
        raise SystemExit("Setiap level perlu setidaknya dua replikasi untuk Type A demo.")

    type_b_width = float(config["type_b_rectangular_width_voltage_V"])
    coverage_factor = float(config["coverage_factor_k"])
    if type_b_width <= 0 or coverage_factor <= 0:
        raise SystemExit("Lebar interval Type B dan coverage factor harus positif.")
    group["type_a_standard_uncertainty_V"] = group["sd"] / np.sqrt(group["n"])
    group["type_b_standard_uncertainty_V"] = type_b_width / np.sqrt(12.0)
    group["combined_standard_uncertainty_V"] = np.sqrt(
        group["type_a_standard_uncertainty_V"] ** 2
        + group["type_b_standard_uncertainty_V"] ** 2
    )
    group["expanded_uncertainty_V"] = coverage_factor * group["combined_standard_uncertainty_V"]

    x = group["concentration_mg_L"].to_numpy(dtype=float)
    y = group["mean"].to_numpy(dtype=float)
    sigma = group["combined_standard_uncertainty_V"].to_numpy(dtype=float)
    parameters, covariance = curve_fit(
        linear_model, x, y, sigma=sigma, absolute_sigma=True, maxfev=10000
    )
    intercept, slope = (float(value) for value in parameters)
    parameter_se = np.sqrt(np.diag(covariance))
    fitted = linear_model(x, *parameters)
    residuals = y - fitted
    ss_res = float(np.sum(residuals**2))
    ss_total = float(np.sum((y - np.mean(y)) ** 2))
    r_squared = 1.0 - ss_res / ss_total if ss_total > 0 else float("nan")
    degrees_freedom = len(y) - len(parameters)
    chi_square = float(np.sum((residuals / sigma) ** 2))
    reduced_chi_square = chi_square / degrees_freedom if degrees_freedom > 0 else float("nan")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    output = group.rename(
        columns={
            "mean": "mean_output_voltage_V",
            "sd": "sd_replicates_V",
            "n": "replicate_count",
        }
    )
    output.to_csv(RESULTS_DIR / "summary.csv", index=False, float_format="%.6g", lineterminator="\n")
    pd.DataFrame(
        [
            {
                "parameter": "intercept",
                "estimate": intercept,
                "standard_uncertainty": float(parameter_se[0]),
                "expanded_uncertainty": coverage_factor * float(parameter_se[0]),
                "unit": "V",
            },
            {
                "parameter": "slope",
                "estimate": slope,
                "standard_uncertainty": float(parameter_se[1]),
                "expanded_uncertainty": coverage_factor * float(parameter_se[1]),
                "unit": "V per mg/L",
            },
        ]
    ).to_csv(RESULTS_DIR / "parameters.csv", index=False, float_format="%.6g", lineterminator="\n")

    metadata = {
        "input": "sample-data.csv",
        "input_status": config["data_status"],
        "input_rows": int(len(df)),
        "grouped_levels": int(len(group)),
        "method": "weighted least squares via scipy.optimize.curve_fit; preselected linear function",
        "fit_target": config["fit_target"],
        "weighting": config["weighting"],
        "type_b_assumption": "rectangular interval width is shared across replicates and is not divided by sqrt(n)",
        "units": {"x": config["x_unit"], "y": config["y_unit"]},
        "configuration": config,
        "software": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "pandas": pd.__version__,
            "scipy": scipy.__version__,
            "matplotlib": matplotlib.__version__,
        },
        "raw_data_modified": False,
        "random_seed": None,
    }
    with (ROOT / "analysis" / "analysis-metadata.json").open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(metadata, indent=2) + "\n")

    x_line = np.linspace(float(x.min()), float(x.max()), 200)
    model_line = linear_model(x_line, intercept, slope)
    plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": 0.25})

    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.scatter(
        df["concentration_mg_L"], df["output_voltage_V"],
        label="Synthetic replicates", alpha=0.75, s=4, zorder=3,
    )
    ax.plot(x_line, model_line, color="black", label="Preselected linear model")
    ax.set(xlabel="Concentration (mg/L)", ylabel="Output voltage (V)", title="Illustrative calibration: data and fit")
    ax.legend()
    save_figure(fig, FIGURES_DIR, "fig01-scatter-fit")
    write_caption(
        FIGURES_DIR,
        "fig01-scatter-fit",
        "**Figure 1.** Synthetic illustrative calibration points and preselected linear fit. Source: `sample-data.csv`; script: `analysis.py`; fit uses weighted level means, while points show all replicates. The relationship is not empirical sensor evidence and should not be extrapolated.",
    )

    fig, (ax, ax_u) = plt.subplots(
        2, 1, figsize=(6.4, 6.0), sharex=True,
        gridspec_kw={"height_ratios": [3, 1.4]},
    )
    ax.scatter(x, y, label="Level means", zorder=3)
    ax.plot(x_line, model_line, color="black", label="Preselected linear model")
    ax.set(ylabel="Mean output voltage (V)", title="Synthetic calibration and expanded uncertainty")
    ax.legend()
    ax_u.bar(x, group["expanded_uncertainty_V"], width=0.8, color="#3b6ea8")
    ax_u.set(
        xlabel="Concentration (mg/L)",
        ylabel="Expanded uncertainty U (V)",
        title=f"U at each level (illustrative k={coverage_factor:g})",
    )
    ax_u.set_ylim(bottom=0)
    save_figure(fig, FIGURES_DIR, "fig02-errorbar")
    write_caption(
        FIGURES_DIR,
        "fig02-errorbar",
        f"**Figure 2.** Upper panel: synthetic calibration-level means and the preselected linear fit. Lower panel: expanded uncertainty U for each level on a separate scale so its magnitude is visible. U = k·u_c with illustrative k={coverage_factor:g}; u_c combines Type A standard uncertainty of the mean and a shared rectangular Type B component. The configured rectangular interval width is {type_b_width:g} V, so u_B = width/√12; it is not divided by √n. These are synthetic assumptions, not instrument specifications.",
    )

    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    ax.axhline(0.0, color="black", linewidth=1)
    ax.scatter(fitted, residuals, color="#3b6ea8")
    ax.set(xlabel="Fitted mean voltage (V)", ylabel="Residual (V)", title="Residuals by calibration level")
    save_figure(fig, FIGURES_DIR, "fig03-residual")
    write_caption(
        FIGURES_DIR,
        "fig03-residual",
        "**Figure 3.** Residuals of five synthetic calibration-level means from the weighted linear fit. Small level count limits diagnostic power; inspect pattern rather than treating this plot as proof of model validity.",
    )

    time_path = GRAPH_EXAMPLES_DIR / "sample-timeseries.csv"
    if time_path.exists():
        time_df = pd.read_csv(time_path)
        if set(["time_s", "signal_V"]).issubset(time_df.columns) and not time_df.isna().any().any():
            if not time_df["time_s"].is_monotonic_increasing:
                raise SystemExit("Time-series tidak terurut; script berhenti tanpa mengurutkan raw data.")
            fig, ax = plt.subplots(figsize=(6.4, 4.2))
            ax.plot(time_df["time_s"], time_df["signal_V"], marker="o")
            ax.set(xlabel="Time (s)", ylabel="Illustrative signal (V)", title="Synthetic time-series example")
            save_figure(fig, GRAPH_FIGURES_DIR, "fig04-timeseries")
            write_caption(
                GRAPH_FIGURES_DIR,
                "fig04-timeseries",
                "**Figure 4.** Synthetic illustrative time-series created only to demonstrate axis labeling and chronological plotting. Source: `examples/scientific-graphs/sample-timeseries.csv`; no trend test or scientific interpretation is performed.",
            )

    min_replicates = int(group["n"].min())
    max_replicates = int(group["n"].max())
    replicate_summary = (
        f"{min_replicates} replicates per level"
        if min_replicates == max_replicates
        else f"{min_replicates}–{max_replicates} replicates per level"
    )

    results = f"""# Calibration Demo Results

**Data status:** Synthetic illustration only; not measured sensor data.

## Data and method

- Input: `sample-data.csv` ({len(df)} rows, {len(group)} concentration levels, {replicate_summary}).
- Validation: required columns present; no missing values in used columns; concentration/replicate keys unique; all demo voltages nonnegative. Raw file was not modified.
- Fit: preselected weighted linear model `voltage = intercept + slope × concentration`, fitted to concentration-level means with inverse combined variance weights.
- Type A: standard deviation of repeated readings divided by square root of replicate count.
- Type B: configured rectangular interval width {type_b_width:g} V; `u_B = width/√12`. This shared Type B component is not divided by √n when replicates are averaged. Combined with Type A assuming independence. All values are illustrative, not instrument specifications.
- Expanded uncertainty uses illustrative k={coverage_factor:g}. This k is not a claim of a universally valid coverage probability.

## Fit output

- Intercept: {intercept:.4f} V; standard uncertainty {parameter_se[0]:.2g} V.
- Slope: {slope:.4f} V per mg/L; standard uncertainty {parameter_se[1]:.2g} V per mg/L.
- R² (descriptive): {r_squared:.7f}.
- Reduced chi-square (diagnostic): {reduced_chi_square:.3g} with {degrees_freedom} degrees of freedom.
- Residuals: see `figures/fig03-residual.png`; five levels are insufficient to establish general model validity.

## Interpretation boundary

These computations show that the script ran on the bundled synthetic example. They do not validate a physical sensor, its calibration, measurement uncertainty, or any scientific conclusion. The linear model was chosen in advance for the demo, not because it had the highest R². Human review is required before applying this workflow to real measurements.

## Reproduce

Run `python examples/data-analysis/calibration/analysis.py`. Configuration and package versions are recorded in `analysis/analysis-metadata.json`; tables and figures are regenerated without changing the CSV.
"""
    with (ROOT / "results.md").open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(results)
    print("Demo selesai. Tabel ada di results/, grafik dan caption di figures/.")
    print("Source CSV tidak diubah; seluruh data contoh bersifat sintetis.")


if __name__ == "__main__":
    main()
