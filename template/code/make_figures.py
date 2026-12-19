"""从 results/tables 重画全部图件。

规则：每张图都必须能由 `make figures` 重画。
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT / "results" / "tables" / "example.csv"
OUT = ROOT / "results" / "figures"


def main() -> None:
    with TABLE.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    x = [float(r["depth_m"]) for r in rows]
    y = [float(r["Li_ppm"]) for r in rows]

    OUT.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(5, 3.2))
    ax.plot(x, y, "o-")
    ax.set_xlabel("depth (m)")
    ax.set_ylabel("Li (ppm)")
    fig.tight_layout()
    fig.savefig(OUT / "example.png", dpi=180)
    print("wrote", OUT / "example.png")


if __name__ == "__main__":
    main()
