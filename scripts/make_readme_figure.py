#!/usr/bin/env python3
"""Draw the README figure from the committed real-model Foundry run. Standard library only.

    python3 scripts/make_readme_figure.py           write both SVGs
    python3 scripts/make_readme_figure.py --check   exit 1 if the committed SVGs are stale

One bar per solver on a zero-to-one track: the RHAE total stored under
`scores.<solver>.total` in `docs/validation/benchmark-agentic-tooluse-deepseek.json`.
Every number in the figure is the literal text of that file, parsed only to
place the bars. Nothing is typed by hand and nothing is rounded again. The
real-model row is drawn loud and the reference solvers are held back.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / "docs" / "validation" / "benchmark-agentic-tooluse-deepseek.json"
OUT = ROOT / "docs" / "assets"
THEMES = {
    "light": {"loud": "#111111", "mass": "#ecebe0", "mid": "#b9b8ab", "muted": "#666660"},
    "dark": {"loud": "#fffff5", "mass": "#212830", "mid": "#4d5662", "muted": "#9a9a90"},
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
W = 880
LABEL, NOTE = 26, 23         # the note is about 10 px when the README shows the figure 390 px wide
LEFT, RIGHT = 20, 860        # solver names start at LEFT, values end at RIGHT
PLOT_L, PLOT_R = 220, 744    # the score track, zero to one
ROW_Y, ROW_STEP, BAR_H = 36, 44, 14
NOTE_GAP, NOTE_STEP = 58, 30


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

    def text(px, py, s, fill, size, anchor="start"):
        return (f'<text x="{px}" y="{py}" fill="{fill}" font-size="{size}" '
                f'text-anchor="{anchor}">{s}</text>')

    def bar(y, length, fill):
        return f'<path fill="{fill}" d="M{PLOT_L} {y - BAR_H // 2}h{length:g}v{BAR_H}h-{length:g}z"/>'

    notes = [f"{data['n_tasks']} calibrated tasks of {data['n_generated']} generated, "
             f"seed {data['seed']}"]
    if data["same_as_solve_rate"]:
        notes.append("RHAE total equals solve rate for every solver in this run")
    rows = data["rows"]
    last = ROW_Y + ROW_STEP * (len(rows) - 1)
    height = last + NOTE_GAP + NOTE_STEP * (len(notes) - 1) + 20
    out = [
        (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" role="img" '
         f'font-family="{FONT}">'),
        "<title>RHAE total by solver. " + ". ".join(notes) + ": "
        + "; ".join(f"{r['solver']} {r['total']}" for r in rows) + "</title>",
    ]
    # the real-model row is loud; the reference solvers sit back in mid and muted
    for i, r in enumerate(rows):
        y = ROW_Y + ROW_STEP * i
        tone = c["loud"] if r["real_model"] else c["muted"]
        length = round(float(r["total"]) * (PLOT_R - PLOT_L), 1)
        out.append(text(LEFT, y + 9, r["solver"], tone, LABEL))
        out.append(bar(y, PLOT_R - PLOT_L, c["mass"]))
        if length > 0:
            out.append(bar(y, length, c["loud"] if r["real_model"] else c["mid"]))
        out.append(text(RIGHT, y + 9, r["total"], tone, LABEL, "end"))
    for i, note in enumerate(notes):
        out.append(text(LEFT, last + NOTE_GAP + NOTE_STEP * i, note, c["muted"], NOTE))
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
