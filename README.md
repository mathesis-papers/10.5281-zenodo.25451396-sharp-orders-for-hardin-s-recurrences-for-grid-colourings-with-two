# Sharp orders for Hardin's recurrences for grid colourings with two monochromatic edges

**Authors:** Haobo Ma, Wenlin Zhang

We prove the order-21 recurrence marked “Empirical” in Hardin’s OEIS A229604 (revision 8, Formula) for every n > 23 by extracting the two-mistake term of a row transfer matrix. The order is minimal and the recurrence fails at n = 23. The same calculation gives the least orders and sharp starting indices for all seven columns in A229606, extending Volkopat’s width-two result to a common description of the seven denominators.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25451397](https://doi.org/10.5281/zenodo.25451397)
- Concept DOI: [https://doi.org/10.5281/zenodo.25451396](https://doi.org/10.5281/zenodo.25451396)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin229604-two-monochromatic-edges](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin229604-two-monochromatic-edges?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp orders for Hardin's recurrences for grid colourings with two monochromatic edges. Mathesis, version 2. https://doi.org/10.5281/zenodo.25451397

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/60878940224c572f977cc995422210c0a431199d/D5/S3/StatisticalMechanics/Potts/SquareStripDefects/HardinA229604Strip.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/60878940224c572f977cc995422210c0a431199d/D5/S3/StatisticalMechanics/Potts/SquareStripDefects/HardinA229604Strip.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
