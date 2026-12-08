# Brand

Strata in a road cut: five beds of ground, one per unit, tilted. The base bed is the harness, the unit the other four stand on. The mark breaks the beds with one fault; the hero does not. Mark and hero have no build step: they are static files, edit the paths to change them. The font is not in this repository.

## Palette

| Role | Light ground `#ffffff` | Dark ground `#0d1117` |
|---|---|---|
| Loud: labels, the mark's upper beds, the figure's real-model row | `#111111` | `#fffff5` |
| Mass: the hero's four upper beds, the figure's tracks | `#ecebe0` | `#212830` |
| Mass, second step: the hero's base bed | `#d9d8cb` | `#2f3742` |
| Mid: the figure's reference bars | `#b9b8ab` | `#4d5662` |
| Muted: secondary labels and notes | `#666660` | `#9a9a90` |
| Earth brown: the harness only | `#8f5a2a` (5.73:1) | `#b98248` (5.72:1) |

Flat fills only and no background rectangle. Brown is the base bed in the mark and one seam under the base bed in the hero. The figure carries no brown.

## Mark

`docs/assets/mark-light.svg`, `mark-dark.svg`, `viewBox="0 0 64 68.86"`. It carries no letters.

- Five parallel beds rise to the right at a slope of 0.24. Top to bottom they are 5, 9.5, 5, 12 and 16.5 thick, with 3.5 of ground between them.
- One fault leans the other way (0.26 across for every 1 down) and cuts a 3.6 gap through all five beds a little left of centre.
- The block right of the fault sits 8.5 lower, so no bed lines up across the cut.
- The four upper beds are ink. The base bed is brown. In one colour, fill all five with ink. Thickness is drawing, not data.

## Hero

`docs/assets/hero-light.svg`, `hero-dark.svg`, `viewBox="0 0 880 292"`. The same beds as an outcrop: five beds 42 thick with 5 of ground between them, slope 0.062, one left edge 20 in from the canvas.

- From the top: simulation, efficiency, knowledge, trust, harness. That is build order with the oldest bed at the base (`INDEX.md`, "Build order").
- One straight hillside cuts the four upper beds. The base bed alone runs the full width and ends on the mark's fault lean. Length is drawing, not data. The hero has no fault: nothing in the repository is offset, so the break stays in the mark as a signature.
- The upper beds are mass, the base bed is the second mass step, and one brown seam 5 thick lies under it. Unit names are lowercase Satoshi Medium outlined to paths at 28 px, loud, turned to the dip, all starting 24 in from the left edge. In the dark file the seam is 4.5 and the names are weight 460 against 500, because light strokes read heavier on dark.

## Figure

`docs/assets/fig-solvers-*.svg` is drawn from `docs/validation/benchmark-agentic-tooluse-deepseek.json`. Every number in it is the literal text of that file. The real-model row is loud; the reference solvers are mid and muted.

    python3 scripts/make_readme_figure.py            # write both themes
    python3 scripts/make_readme_figure.py --check    # fail if they are stale
