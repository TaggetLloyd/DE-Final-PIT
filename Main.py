"""
Math 221 Final PIT
Current as a Function of Time of a Critically Damped Series RLC Circuit

Install:
    python -m pip install numpy matplotlib

Run:
    python Main.py

Critical-damping requirement:
    R^2 = 4L/C

Illustrative test values:
    L=1 H, R=4 ohm, C=0.25 F, E0=10 V
    q(0)=0 C, i(0)=0 A
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import TextBox, Button


KEYS = ["L", "R", "C", "E0", "q0", "i0", "t_end"]
LABELS = [
    "L (H)", "R (ohm)", "C (F)", "E0 (V)",
    "q0 (C)", "i0 (A)", "End time (s)"
]

# ------------------------------ COLOR THEME ------------------------------
BG = "#070816"
PANEL = "#11152b"
INPUT_BG = "#1b2140"
GRID = "#34345f"
TEXT = "#f3f4ff"
MUTED = "#b4b8df"
TEAL = "#00f5ff"
AMBER = "#ff38d1"
GREEN = "#a3ff12"


def critical_check(L, R, C):
    """Check the critical-damping condition for a series RLC circuit."""
    delta = R**2 - 4.0 * L / C
    is_critical = np.isclose(delta, 0.0, atol=1e-8, rtol=1e-8)
    return delta, is_critical


def current_critical_step(t, L, R, C, E0, q0=0.0, i0=0.0):
    """
    Analytical current for a critically damped series RLC circuit
    driven by a DC step voltage.
    """
    root = -R / (2.0 * L)
    q_particular = C * E0
    A = q0 - q_particular
    B = i0 - root * A
    return (B + root * (A + B * t)) * np.exp(root * t)


def set_current_axis_limits(ax, current_values):
    """Scale the vertical axis to fit the calculated current."""
    ymin = float(np.min(current_values))
    ymax = float(np.max(current_values))
    span = ymax - ymin
    pad = max(span * 0.12, abs(ymax) * 0.05, 0.05)

   
    if ymin >= -1e-10:
        ax.set_ylim(0.0, max(ymax + pad, 0.1))
    else:
        ax.set_ylim(ymin - pad, ymax + pad)


def style_axes(ax, t_end):
    """Apply consistent graph labels and styling."""
    ax.set_facecolor(PANEL)
    ax.set_xlabel("Time, t (s)")
    ax.set_ylabel("Current, i(t) (A)")
    ax.set_title(
        "Analytical transient current response",
        color=TEXT,
        fontsize=12,
        pad=12,
    )
    ax.set_xlim(0.0, t_end)
    ax.grid(True, color=GRID, alpha=0.7, linewidth=0.8)

    for spine in ax.spines.values():
        spine.set_color(GRID)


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
    fig.suptitle(
        "CRITICALLY DAMPED SERIES RLC CIRCUIT",
        fontsize=16,
        fontweight="bold",
        color=TEXT,
        y=0.975,
    )
    fig.text(
        0.5, 0.932,
        "Current response • analytical model",
        ha="center",
        color=MUTED,
        fontsize=10,
    )

    ax = fig.add_axes([0.09, 0.35, 0.84, 0.52])
    style_axes(ax, 5.0)
    ax.set_ylim(0.0, 2.1)

    
    moving_point, = ax.plot(
        [], [],
        "o",
        color=AMBER,
        markersize=9,
        markeredgecolor="#ffffff",
        markeredgewidth=1.0,
        label="Animated time point",
    )

    info = fig.text(
        0.09,
        0.265,
        "Enter all seven circuit values, then click APPLY INPUTS.",
        color=TEXT,
        family="monospace",
        fontsize=9,
        bbox=dict(
            boxstyle="round,pad=0.55",
            facecolor=PANEL,
            edgecolor=GRID,
            alpha=0.98,
        ),
    )

    boxes = []
    x_positions = [0.09, 0.215, 0.34, 0.465, 0.59, 0.715, 0.84]

    for x, label in zip(x_positions, LABELS):
        fig.text(x, 0.205, label, fontsize=8, color=MUTED)
        box_ax = fig.add_axes(
            [x, 0.145, 0.105, 0.045],
            facecolor=INPUT_BG,
        )
        box = TextBox(
            box_ax,
            "",
            initial="",
            color=INPUT_BG,
            hovercolor="#343b70",
        )
        box.text_disp.set_color(TEXT)
        box.cursor.set_color(AMBER)

        for spine in box_ax.spines.values():
            spine.set_color(GRID)

        boxes.append(box)

    button_ax = fig.add_axes([0.415, 0.055, 0.17, 0.06])
    apply_button = Button(
        button_ax,
        "APPLY INPUTS",
        color=GREEN,
        hovercolor="#c4ff4d",
    )
    apply_button.label.set_color("#ffffff")

    
    state = {
        "t": np.array([]),
        "i": np.array([]),
        "frame": 0,
        "active": False,
    }

    def refresh(_event=None):
        nonlocal moving_point

        try:
          
            if any(not box.text.strip() for box in boxes):
                raise ValueError("Please fill in all seven input fields.")

          
            values = [float(box.text) for box in boxes]
            if not np.all(np.isfinite(values)):
                raise ValueError("All inputs must be finite numbers.")

            p = dict(zip(KEYS, values))

            
            if (
                p["L"] <= 0
                or p["R"] <= 0
                or p["C"] <= 0
                or p["E0"] <= 0
                or p["t_end"] <= 0
            ):
                raise ValueError(
                    "L, R, C, E0, and end time must be positive."
                )

            
            delta, is_critical = critical_check(
                p["L"], p["R"], p["C"]
            )

            if not is_critical:
                raise ValueError(
                    f"Not critically damped: Delta={delta:.6g}. "
                    "For critical damping, R^2 must equal 4L/C."
                )

            
            new_t = np.linspace(0.0, p["t_end"], 400)
            new_i = current_critical_step(
                new_t,
                p["L"],
                p["R"],
                p["C"],
                p["E0"],
                p["q0"],
                p["i0"],
            )

            if not np.all(np.isfinite(new_i)):
                raise ValueError(
                    "These values produced an invalid numerical result."
                )

           
            state.update({
                "t": new_t,
                "i": new_i,
                "frame": 0,
                "active": True,
            })

            
            ax.clear()
            style_axes(ax, p["t_end"])

            ax.plot(
                new_t,
                new_i,
                color=TEAL,
                linewidth=3,
                label="Analytical current",
            )

            moving_point, = ax.plot(
                [], [],
                "o",
                color=AMBER,
                markersize=9,
                markeredgecolor="#ffffff",
                markeredgewidth=1.0,
                label="Animated time point",
            )

            legend = ax.legend(
                loc="best",
                facecolor=INPUT_BG,
                edgecolor=GRID,
            )
            for item in legend.get_texts():
                item.set_color(TEXT)

            set_current_axis_limits(ax, new_i)

           
            info.set_color(TEXT)
            info.set_text(
                f"Delta = R^2 - 4L/C = {p['R']**2:.4f} - "
                f"{4*p['L']/p['C']:.4f} = {delta:.4f}  |  "
                "CRITICALLY DAMPED\n"
                f"At t=0: i(0) = {new_i[0]:.6f} A  |  "
                f"At t={p['t_end']:.2f}s: "
                f"i(t) = {new_i[-1]:.6f} A"
            )

            fig.canvas.draw_idle()

        except (ValueError, OverflowError, ZeroDivisionError) as exc:
            info.set_color("#ff8b8b")
            info.set_text("INPUT ERROR: " + str(exc))
            fig.canvas.draw_idle()

    apply_button.on_clicked(refresh)

    def animate(_frame):
        if not state["active"] or len(state["t"]) == 0:
            return (moving_point,)

        idx = state["frame"]
        moving_point.set_data(
            [state["t"][idx]],
            [state["i"][idx]],
        )
        state["frame"] = (idx + 1) % len(state["t"])
        return (moving_point,)

    animation = FuncAnimation(
        fig,
        animate,
        interval=50,
       
        blit=False,
        cache_frame_data=False,
    )

    plt.show()


if __name__ == "__main__":
    main()
