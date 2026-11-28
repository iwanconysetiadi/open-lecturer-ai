# Example output: Sensor Calibration

**Data source:** `datasets/sensor-calibration.csv`, a small synthetic teaching dataset. Values are illustrative, not real instrument measurements. Temperature is in degrees Celsius and voltage in volts.

## Question and assumptions

Use the six supplied pairs to describe a first-order calibration over 20–70 °C. Treat temperature as the predictor and voltage as the response. This descriptive fit assumes a linear relation over the measured range; it does not establish instrument accuracy or performance outside that range.

## Baseline fit

Ordinary least squares gives:

`voltage_V = 0.01994 * temperature_C + 0.01487`

The slope is approximately `0.01994 V/°C`; the intercept is `0.01487 V`. The residual root-mean-square error, using residual degrees of freedom (`n - 2`), is approximately `0.00177 V`. The largest absolute residual is approximately `0.00273 V`. These describe fit to this small synthetic sample; they are not instrument uncertainty estimates.

## Checks before using the model

1. Plot voltage against temperature with the fitted line and label both axes with units.
2. Plot residuals against temperature; inspect curvature, changing spread, and influential points.
3. Repeat the fit from the CSV and preserve the calculation code and software version.
4. Do not claim repeatability, prediction uncertainty, or calibration traceability: there are no replicate measurements, reference-standard uncertainty, or real instrument context in this dataset.
5. Treat extrapolation beyond 20–70 °C as unsupported.

## Lecturer review

Run the calculation independently, verify rounding and residual convention, and replace the synthetic data with an appropriate approved dataset before presenting empirical conclusions.
