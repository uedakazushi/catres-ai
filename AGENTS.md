# Research agent instructions

2026-12-14 / v0.1

## Read and act

Read `00_research_plan.md` first, then this file, `research/NOTES.md`, `research/TASKS.md`, and the relevant part of `papers/catres-ai.tex`. Read the applicable instructions in `uedakazushi/research-hub` on resumption when access is available. This repository is public. Do not read/import unpublished private-repository mathematics as input without explicit permission to publish it. In particular, `catres` and `catres-ai` are distinct; the former is not an implicit dependency.

Work as a mathematician, not merely as a repository maintainer. Attack the highest-value open gate in TASKS. Produce a theorem with proof, an explicit counterexample/obstruction, or a precise reduction with a strictly smaller remaining problem. Reformatting, adding numerical cases, and restating a conjecture are not substitutes for research. Reassess the strategy when a decisive obstruction is found. Do not claim success because a test suite passes.

## Mathematical controls

Distinguish proved, conditional, incomplete, conjectural, and computational statements. State the base field, enhancements, gradings, compactness, marking, group action, and closure convention. Check all higher products or prove why they vanish. Keep `Perf`, bounded coherent, wrapped, compact, directed, and Rabinowitz categories distinct. A rank computation does not prove a functor, a kernel description, or Weinstein equivalence. A polynomial on C^3 is not the Lefschetz fibration on its complex-surface fibre. A critical-point G-torsor is not canonically the character set of G.

Verify primary literature with theorem numbers and hypotheses; record limitations in SOURCES. No invented citations. Existing theorems and elementary recalculations are not new results. For a major result, obtain a separate adversarial proof review when the environment offers a separate worker; otherwise report that independent review was unavailable. Do not simulate another reviewer or claim a human/Lean check.

## Current artifacts and build

The main publication manuscript MUST be `papers/catres-ai.tex`, in Japanese LuaLaTeX, with actual mathematical text and an empty author field until authorship is settled. Notes are current knowledge, not chronological logs. Update the existing text, not endless appendices. Preserve useful valid proofs, counterexamples, and reproducible input when reorganizing. Consult research-hub's paper template, papers/README, .latexmkrc and .vscode configuration when changing the build.

Run `make check`; run `make paper` for manuscript changes if TeX is installed. Inspect references, citations, overfull boxes and rendered PDF pages. Keep exact certificates, not regenerable large outputs. Do not add CI or GitHub Actions, secrets, dependency caches, old bundles, logs, or tracked PDFs. Keep the project self-contained from main.

## Saving and coordination

Normal commits and pushes to main are authorized without further approval, subject to actual branch permissions. Never force push, rewrite history, discard another worker's changes, or change repository visibility. Re-read remote main before integration. Use separate worktrees/branches for concurrent workers and integrate only reviewed, nonconflicting changes; there is one integration owner per task. If branch protection prevents main updates, preserve the branch/commit and report the exact limitation rather than bypassing it.

Save at meaningful research boundaries (during long work roughly every 15–30 minutes), not just at task termination. GitHub main is canonical. Do not routinely duplicate to Library or make ZIPs. Library is only an authorized emergency fallback when push fails or separately requested; never delete existing Library files without an explicit request.

After saving this repo, read the latest research-hub and update its catres-ai overview/entry: result status, core obstacle, next step, dependencies, canonical restart path and actual verification date. Do not change the private catres entry or other projects. Preserve parallel hub changes and use normal commits on main. Target-repo save and hub update must be checked and reported separately. If the hub is inaccessible, record the pending summary in the final response; do not claim it was updated.

A Cloud task must leave committed mathematical state, not rely on chat memory or an uncommitted VM. Never claim a Cloud run or environment deployment merely from writing this file.
