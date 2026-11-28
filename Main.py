"""
Math 221 Final PIT
Current as a Function of Time of a Critically Damped Series RLC Circuit

Install:
    python -m pip install numpy matplotlib
Run:
    python main_colored.py

Illustrative default parameters:
    L=1 H, R=4 ohm, C=0.25 F, E0=10 V
    q(0)=0 C, i(0)=0 A
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import TextBox, Button

DEFAULTS = {
    "L": 1.0, "R": 4.0, "C": 0.25, "E0": 10.0,
    "q0": 0.0, "i0": 0.0, "t_end": 5.0
}
KEYS = ["L", "R", "C", "E0", "q0", "i0", "t_end"]
LABELS = ["L (H)", "R (ohm)", "C (F)", "E0 (V)", "q0 (C)", "i0 (A)", "End time (s)"]

# ------------------------------ COLOR THEME ------------------------------
BG = "#070816"          # overall window background
PANEL = "#11152b"       # graph background
INPUT_BG = "#1b2140"    # input boxes and legend background
GRID = "#34345f"
TEXT = "#f3f4ff"
MUTED = "#b4b8df"
TEAL = "#00f5ff"         # current curve
AMBER = "#ff38d1"        # moving animation marker
GREEN = "#a3ff12"        # apply button

def critical_check(L, R, C):
    delta = R**2 - 4.0 * L / C
    return delta, np.isclose(delta, 0.0, atol=1e-8, rtol=1e-8)

def current_critical_step(t, L, R, C, E0, q0=0.0, i0=0.0):
    """Analytical current for a critically damped RLC circuit with DC step input."""
    root = -R / (2.0 * L)
    q_particular = C * E0
    A = q0 - q_particular
    B = i0 - root * A
    return (B + root * (A + B * t)) * np.exp(root * t)

def main():
    plt.rcParams.update({
        "font.size": 10,
        "font.family": "DejaVu Sans",
        "text.color": TEXT,
        "axes.labelcolor": TEXT,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
    })

    fig = plt.figure(figsize=(12, 8), facecolor=BG)
    fig.suptitle("CRITICALLY DAMPED SERIES RLC CIRCUIT",
                 fontsize=16, fontweight="bold", color=TEXT, y=0.975)
    fig.text(0.5, 0.932, "Current response • analytical model",
             ha="center", color=MUTED, fontsize=10)

    ax = fig.add_axes([0.09, 0.35, 0.84, 0.52], facecolor=PANEL)
    ax.set_xlabel("Time, t (s)")
    ax.set_ylabel("Current, i(t) (A)")
    ax.set_title("Analytical transient current response",
                 color=TEXT, fontsize=12, pad=12)
    ax.grid(True, color=GRID, alpha=0.7, linewidth=0.8)
    for spine in ax.spines.values():
        spine.set_color(GRID)

    ax.set_xlim(0, DEFAULTS["t_end"])
    t = np.linspace(0, DEFAULTS["t_end"], 240)
    i = current_critical_step(t, DEFAULTS["L"], DEFAULTS["R"],
                              DEFAULTS["C"], DEFAULTS["E0"],
                              DEFAULTS["q0"], DEFAULTS["i0"])
    ax.plot(t, i, color=TEAL, lw=3, label="Analytical current")
    moving_point, = ax.plot([], [], "o", color=AMBER, ms=9,
                            markeredgecolor="#ffffff", markeredgewidth=1.0,
                            label="Animated time point")
    legend = ax.legend(loc="best", facecolor=INPUT_BG, edgecolor=GRID)
    for item in legend.get_texts():
        item.set_color(TEXT)

    info = fig.text(
        0.09, 0.265, "Enter all circuit values, then click APPLY INPUTS.",
        color=TEXT, family="monospace", fontsize=9,
        bbox=dict(boxstyle="round,pad=0.55", facecolor=PANEL,
                  edgecolor=GRID, alpha=0.98)
    )

    boxes = []
    x_positions = [0.09, 0.215, 0.34, 0.465, 0.59, 0.715, 0.84]
    for x, label, key in zip(x_positions, LABELS, KEYS):
        fig.text(x, 0.205, label, fontsize=8, color=MUTED)
        box_ax = fig.add_axes([x, 0.145, 0.105, 0.045], facecolor=INPUT_BG)
        box = TextBox(box_ax, "", initial="",
                      color=INPUT_BG, hovercolor="#343b70")
        box.text_disp.set_color(TEXT)
        box.cursor.set_color(AMBER)
        for spine in box_ax.spines.values():
            spine.set_color(GRID)
        boxes.append(box)

    button_ax = fig.add_axes([0.415, 0.055, 0.17, 0.06])
    apply_button = Button(button_ax, "APPLY INPUTS",
                          color=GREEN, hovercolor="#c4ff4d")
    apply_button.label.set_color("#ffffff")

    state = {"t": t, "i": i, "frame": 0}

    def refresh(_event=None):
        nonlocal moving_point
        try:
            if any(not box.text.strip() for box in boxes):
                raise ValueError("Please fill in all seven input fields.")
            values = [float(box.text) for box in boxes]
            p = dict(zip(KEYS, values))
            if p["L"] <= 0 or p["R"] <= 0 or p["C"] <= 0 or p["E0"] <= 0 or p["t_end"] <= 0:
                raise ValueError("L, R, C, E0, and end time must be positive.")

            delta, is_critical = critical_check(p["L"], p["R"], p["C"])
            if not is_critical:
                raise ValueError(
                    f"Not critically damped: Delta={delta:.6g}. "
                    "For critical damping, R^2 must equal 4L/C."
                )

            new_t = np.linspace(0, p["t_end"], 240)
            new_i = current_critical_step(new_t, p["L"], p["R"], p["C"],
                                          p["E0"], p["q0"], p["i0"])
            state.update({"t": new_t, "i": new_i, "frame": 0})

            ax.clear()
            ax.set_facecolor(PANEL)
            ax.set_xlabel("Time, t (s)")
            ax.set_ylabel("Current, i(t) (A)")
            ax.set_title("Analytical transient current response",
                         color=TEXT, fontsize=12, pad=12)
            ax.grid(True, color=GRID, alpha=0.7, linewidth=0.8)
            for spine in ax.spines.values():
                spine.set_color(GRID)
            ax.plot(new_t, new_i, color=TEAL, lw=3,
                    label="Analytical current")
            moving_point, = ax.plot([], [], "o", color=AMBER, ms=9,
                                    markeredgecolor="#ffffff",
                                    markeredgewidth=1.0,
                                    label="Animated time point")
            legend = ax.legend(loc="best", facecolor=INPUT_BG, edgecolor=GRID)
            for item in legend.get_texts():
                item.set_color(TEXT)
            ax.set_xlim(0, p["t_end"])
            ymin, ymax = float(np.min(new_i)), float(np.max(new_i))
            pad = max((ymax - ymin) * 0.15, 0.05)
            ax.set_ylim(ymin - pad, ymax + pad)

            info.set_color(TEXT)
            info.set_text(
                f"Δ = R² − 4L/C = {p['R']**2:.4f} − "
                f"{4*p['L']/p['C']:.4f} = {delta:.4f}  |  CRITICALLY DAMPED\n"
                f"At t=0: i(0) = {new_i[0]:.6f} A  |  "
                f"At t={p['t_end']:.2f}s: i(t) = {new_i[-1]:.6f} A"
            )
            fig.canvas.draw_idle()
        except Exception as exc:
            info.set_color("#ff8b8b")
            info.set_text("INPUT ERROR: " + str(exc))
            fig.canvas.draw_idle()

    apply_button.on_clicked(refresh)

    def animate(_frame):
        idx = state["frame"]
        moving_point.set_data([state["t"][idx]], [state["i"][idx]])
        state["frame"] = (idx + 1) % len(state["t"])
        return (moving_point,)

    animation = FuncAnimation(fig, animate, interval=50,
                              blit=True, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    main()
