# Math 221 Final PIT — Critically Damped Series RLC

## Assigned topic
**Current as a Function of Time of a Critically Damped Circuit (RLC, Critically Damped).**

## Important parameter note
This package uses an illustrative set of values:
- Inductance: L = 1 H
- Capacitance: C = 0.25 F
- Resistance: R = 4 ohm
- DC step source: E(t) = 10 V for t >= 0
- Initial charge: q(0) = 0 C
- Initial current: i(0) = 0 A

The instructor says each group's parameter values must be its own. Confirm these values are not identical to another group's before using them. You may change L and C, then set R = 2*sqrt(L/C) for critical damping.

## Install and run
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. In the terminal run:
   `python -m pip install -r requirements.txt`
4. Run:
   `python main.py`

## What the program does
- Accepts L, R, C, source voltage, initial charge/current, and end time.
- Checks the critical-damping condition Δ = R² - 4L/C = 0.
- Calculates the analytical charge and current.
- Animates a marker moving along the current-versus-time graph.
- Displays the initial and final current values.

## Mathematical model
For a series RLC circuit, KVL gives:
L q'' + R q' + q/C = E(t), where i(t) = q'(t).

With a DC step source E(t)=E0, the critically damped characteristic equation has
a repeated root r = -R/(2L). The charge solution is:
q(t) = CE0 + (A + Bt)e^(rt),
where A = q0 - CE0 and B = i0 - rA.

Differentiating:
i(t) = [B + r(A + Bt)]e^(rt).

For the illustrative values in this package:
- Characteristic equation: r² + 4r + 4 = 0
- Repeated root: r = -2
- Charge: q(t) = 2.5 - (2.5 + 5t)e^(-2t) C
- Current: i(t) = 10t e^(-2t) A

## Expected behavior
The current starts at 0 A, rises to a single positive peak, then decays toward 0 A.
The steady-state current is zero for a DC source because the capacitor eventually
charges and blocks steady DC current. The response is non-oscillatory, consistent
with critical damping.

## Files
- `main.py`: interactive Python simulation and animation.
- `requirements.txt`: required Python packages.
- `report_draft.md`: starter write-up following the instructor's paper structure.
- `verification_points.csv`: sample hand/program comparison values for the illustrative case.

This is a starter project. Replace group details, confirm unique parameters, run the code,
capture your own screenshots/recording, and check all calculations before submission.
