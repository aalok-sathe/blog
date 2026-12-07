# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///

import marimo

__generated_with = "0.10.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    return mo, np, plt


@app.cell
def _(mo):
    m = mo.ui.slider(start=-5, stop=5, step=0.1, value=1, label="slope m", show_value=True)
    m
    return (m,)


@app.cell
def _(m, mo, np, plt):
    b = 1
    x = np.linspace(-5, 5, 200)
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.plot(x, m.value * x + b)
    ax.set_xlim(-5, 5)
    ax.set_ylim(-10, 10)
    ax.axhline(0, color="gray", lw=0.5)
    ax.axvline(0, color="gray", lw=0.5)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(f"y = {m.value:.1f}x + {b}")
    ax
    return ax, b, fig, x


if __name__ == "__main__":
    app.run()
