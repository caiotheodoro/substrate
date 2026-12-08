# Brand

Strata in a road cut: five beds of ground, one per unit, tilted and broken by one fault. The base bed is the harness, the unit the other four stand on.

## Palette

| Role | Light ground `#ffffff` | Dark ground `#0d1117` |
|---|---|---|
| Ink | `#111111` | `#fffff5` |
| Muted | `#666660` | `#9a9a90` |
| Earth brown (the base bed only) | `#8f5a2a` (5.73:1) | `#b98248` (5.72:1) |

Flat fills only. Brown marks the harness bed in the mark and the hero and appears nowhere else; the figure is ink and muted.

## Mark

`docs/assets/mark-light.svg`, `mark-dark.svg`, `viewBox="0 0 64 68.86"`. It carries no letters.

- Five parallel beds rise to the right at a slope of 0.24. Top to bottom they are 5, 9.5, 5, 12 and 16.5 thick, with 3.5 of ground between them.
- One fault leans the other way (0.26 across for every 1 down) and cuts a 3.6 gap through all five beds a little left of centre.
- The block right of the fault sits 8.5 lower, so no bed lines up across the cut.
- The four upper beds are ink. The base bed is brown. In one colour, fill all five with ink. Thickness is drawing, not data.

## Hero

`docs/assets/hero-light.svg`, `hero-dark.svg`, 900 wide. The same construction drawn as a wide cross-section: beds 34, 44, 34, 52 and 64 thick with 8 between them, slope 0.062, fault gap 11, right block 47 lower.

- Left of the fault the beds are ink and carry the unit names, lowercase Satoshi Medium outlined to paths at 26 px, knocked out in the ground colour and turned to the dip.
- From the top: simulation, efficiency, knowledge, trust, harness. That is build order with the oldest bed at the base (`INDEX.md`, "Build order").
- Right of the fault the four upper beds are muted and unlabelled. The brown bed stays brown on both sides, so the eye can follow the offset.

Mark and hero have no build step. They are static files; edit the paths to change them. The font is not in this repository.

## Figure

`docs/assets/fig-solvers-*.svg` is drawn from `docs/validation/benchmark-agentic-tooluse-deepseek.json`. Every number in it is the literal text of that file:

    python3 scripts/make_readme_figure.py            # write both themes
    python3 scripts/make_readme_figure.py --check    # fail if they are stale
