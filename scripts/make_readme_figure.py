#!/usr/bin/env python3
"""Draw the README figure from the committed real-model Foundry run. Standard library only.

    python3 scripts/make_readme_figure.py           write both SVGs
    python3 scripts/make_readme_figure.py --check   exit 1 if the committed SVGs are stale

One bar per solver: the RHAE total stored under `scores.<solver>.total` in
`docs/validation/benchmark-agentic-tooluse-deepseek.json`. Every number in the
figure is the literal text of that file, parsed only to place the bars. Nothing
is typed by hand and nothing is rounded again.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "docs" / "validation" / "benchmark-agentic-tooluse-deepseek.json"
OUT = ROOT / "docs" / "assets"
THEMES = {
    "light": {"ink": "#111111", "muted": "#666660"},
    "dark": {"ink": "#fffff5", "muted": "#9a9a90"},
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
W, H = 880, 292
SIZE = 23                    # about 10 px when the README shows the figure 390 px wide
PLOT_L, PLOT_R = 190, 750    # the score axis, zero to one
ROW_Y, ROW_STEP, BAR_H = 122, 48, 22


def load() -> dict:
    # parse_float=str keeps each number exactly as the run wrote it
    run = json.loads(RUN.read_text(), parse_float=str)
    rows = []
    for solver, score in run["scores"].items():
        rows.append({
            "solver": solver,
            "total": score["total"],
            "solve_rate": run["solvers"][solver]["solve_rate"],
            "real_model": solver.startswith("llm"),
        })
    rows.sort(key=lambda r: float(r["total"]))
    if not any(r["real_model"] for r in rows):
        raise SystemExit(f"{RUN.name}: no llm-* solver in this run")
    return {
        "rows": rows,
        "n_tasks": run["n_tasks"],
        "n_generated": run["metadata"]["n_generated"],
        "seed": run["seed"],
        "same_as_solve_rate": all(r["total"] == r["solve_rate"] for r in rows),
    }


def render(data: dict, theme: str) -> str:
    c = THEMES[theme]

    def text(px, py, s, fill, anchor="start"):
        return (f'<text x="{px}" y="{py}" fill="{fill}" font-size="{SIZE}" '
                f'text-anchor="{anchor}">{s}</text>')

    title = "RHAE total by solver"
    if data["same_as_solve_rate"]:
        title += " (equal to solve rate in this run)"
    sub = (f"{data['n_tasks']} calibrated tasks of {data['n_generated']} generated, "
           f"seed {data['seed']}")
    out = [
        (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
         f'font-family="{FONT}">'),
        f"<title>{title}, {sub}: "
        + "; ".join(f"{r['solver']} {r['total']}" for r in data["rows"]) + "</title>",
        text(8, 34, title, c["ink"]),
        text(8, 66, sub, c["muted"]),
    ]
    last = ROW_Y + ROW_STEP * (len(data["rows"]) - 1)
    out.append(f'<path fill="{c["ink"]}" d="M{PLOT_L - 2} {ROW_Y - 22}h2v{last - ROW_Y + 44}h-2z"/>')
    for i, r in enumerate(data["rows"]):
        y = ROW_Y + ROW_STEP * i
        fill = c["ink"] if r["real_model"] else c["muted"]
        length = round(float(r["total"]) * (PLOT_R - PLOT_L), 1)
        out.append(text(8, y + 8, r["solver"], c["ink"]))
        if length > 0:
            out.append(f'<path fill="{fill}" d="M{PLOT_L} {y - BAR_H // 2}h{length:g}v{BAR_H}h-{length:g}z"/>')
        out.append(text(W - 8, y + 8, r["total"], c["ink"], "end"))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main() -> int:
    data = load()
    stale = []
    for theme in THEMES:
        path = OUT / f"fig-solvers-{theme}.svg"
        svg = render(data, theme)
        if "--check" in sys.argv:
            if not path.exists() or path.read_text() != svg:
                stale.append(path.name)
        else:
            OUT.mkdir(parents=True, exist_ok=True)
            path.write_text(svg)
            print(f"wrote {path.relative_to(ROOT)}")
    if stale:
        print("stale: " + ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
