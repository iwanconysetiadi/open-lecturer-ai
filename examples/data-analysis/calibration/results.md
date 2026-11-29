# Calibration Demo Results

**Data status:** Synthetic illustration only; not measured sensor data.

## Data and method

- Input: `sample-data.csv` (15 rows, 5 concentration levels, 3 replicates per level).
- Validation: required columns present; no missing values in used columns; concentration/replicate keys unique; all demo voltages nonnegative. Raw file was not modified.
- Fit: preselected weighted linear model `voltage = intercept + slope × concentration`, fitted to concentration-level means with inverse combined variance weights.
- Type A: standard deviation of repeated readings divided by square root of replicate count.
- Type B: configured rectangular interval width 0.001 V; `u_B = width/√12`. This shared Type B component is not divided by √n when replicates are averaged. Combined with Type A assuming independence. All values are illustrative, not instrument specifications.
- Expanded uncertainty uses illustrative k=2. This k is not a claim of a universally valid coverage probability.

## Fit output

- Intercept: 0.1007 V; standard uncertainty 0.0008 V.
- Slope: 0.1000 V per mg/L; standard uncertainty 0.0002 V per mg/L.
- R² (descriptive): 0.9999992.
- Reduced chi-square (diagnostic): 0.064 with 3 degrees of freedom.
- Residuals: see `figures/fig03-residual.png`; five levels are insufficient to establish general model validity.

## Interpretation boundary

These computations show that the script ran on the bundled synthetic example. They do not validate a physical sensor, its calibration, measurement uncertainty, or any scientific conclusion. The linear model was chosen in advance for the demo, not because it had the highest R². Human review is required before applying this workflow to real measurements.

## Reproduce

Run `python examples/data-analysis/calibration/analysis.py`. Configuration and package versions are recorded in `analysis/analysis-metadata.json`; tables and figures are regenerated without changing the CSV.
