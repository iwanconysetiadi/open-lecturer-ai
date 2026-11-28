# Example Output: First-Order RC Transient Response

## Learning objectives
- Derive the capacitor voltage for a series RC circuit after a step input.
- Interpret the time constant and its effect on the response.
- Relate the model to an oscilloscope measurement.

## Model
For a series resistor R and capacitor C driven by a step voltage Vs, Kirchhoff's voltage law gives:

Vs = R C dVc/dt + Vc

With Vc(0) = 0, the solution is Vc(t) = Vs (1 - exp(-t / tau)), where tau = R C.

## Time-constant interpretation
- At t = tau, Vc reaches about 63% of Vs.
- At t = 3 tau, Vc reaches about 95% of Vs.
- The current starts at Vs / R and decays exponentially.

## Numerical example
R = 10 kOhm, C = 100 uF, Vs = 5 V.

- tau = R C = 10,000 x 0.0001 = 1.0 s.
- At t = 1.0 s, Vc = 5 x (1 - exp(-1)) = 3.16 V.
- At t = 3.0 s, Vc = 5 x (1 - exp(-3)) = 4.75 V.

## Measurement note
Use an oscilloscope with a 10x probe. Account for probe capacitance and the source resistance when comparing the measured time constant with R C.

## Exercises
1. Compute tau for R = 4.7 kOhm and C = 47 uF.
2. Find the time to reach 90% of Vs in terms of tau.
3. Explain how doubling R changes the initial current and the time constant.

## Validation findings
- Units: ohm x farad = second.
- Limiting cases: Vc(0) = 0 and Vc approaches Vs as t grows.
- Assumptions: ideal components, constant source, no loading by the measurement.
