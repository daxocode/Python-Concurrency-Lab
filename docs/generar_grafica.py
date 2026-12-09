"""Genera docs/aceleracion.png. Actualiza DATOS con los tiempos medidos en tu equipo."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402

# (etiqueta, aceleración respecto a la versión secuencial)
DATOS = [
    ("Processes, list of 100k\n(Practice 6)", 0.06),
    ("Threads, CPU task\n(comparison)", 0.99),
    ("Processes, CPU task\n(comparison)", 1.96),
    ("Threads, waiting\n(Practice 2)", 3.00),
    ("asyncio, downloads\n(Practice 5)", 3.40),
    ("NumPy, 1M elements\n(Practice 4)", 32.2),
]

nombres = [d[0] for d in DATOS]
valores = [d[1] for d in DATOS]
colores = ["#b91c1c" if v < 0.9 else "#9ca3af" if v < 1.2 else "#0f766e" for v in valores]

fig, ax = plt.subplots(figsize=(9, 4.6), dpi=150)
barras = ax.barh(nombres, valores, color=colores, height=0.6)
ax.set_xscale("log")
ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}x"))
ax.axvline(1, color="#111827", lw=1, ls="--")
ax.text(1.04, len(DATOS) - 0.55, "same as sequential", fontsize=8, color="#374151")
for barra, v in zip(barras, valores):
    ax.text(v * 1.08, barra.get_y() + barra.get_height() / 2, f"{v:g}x", va="center", fontsize=9)
ax.set_xlabel("Speedup vs. sequential version (log scale)")
ax.set_title("When does concurrency pay off in Python?", loc="left", fontsize=12, fontweight="bold")
ax.invert_yaxis()
ax.set_xlim(0.03, 80)
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
ax.tick_params(axis="y", labelsize=8.5)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("aceleracion.png"))
