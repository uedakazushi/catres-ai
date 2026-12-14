# Research agent instructions

2026-12-15 / v0.11

## Highest-priority research directive: maximize mathematical value

**Maximize the mathematical value of the research, rather than completion of a fixed initial plan.** Assess mathematical importance, novelty, depth of understanding, applicability, correctness and feasibility together. The current R/H/F goals, the R0 starting task, the chosen examples and the proposed methods are an ambitious starting strategy, not immutable targets or limits. As results, obstructions, counterexamples, literature comparisons or more promising ideas emerge, flexibly revise the goals themselves, their scope, priorities, methods and allocation of effort. Within the existing permissions, do not wait for further approval merely to make a mathematically justified change of direction.

This directive takes precedence over research-specific targets and task order below and in other project documents; it does not override mathematical rigor, evidence/status requirements, confidentiality, publication permissions or saving/coordination rules. Neither sunk effort nor loyalty to an initial conjecture is a reason to persist in a lower-value direction. Conversely, do not lower the ambition merely to obtain easy completions, more pages or passing tests. A valuable new direction, structural theorem, counterexample or corrected theory may replace the initial goal.

At a material change, briefly state the mathematical reason, what has been resolved and what remains open in the original goal, and the new objective and success criteria. Rewrite the current plan and tasks, align README and the relevant notes/manuscript, and update research-hub after saving this repo. Preserve valid mathematics and reproducible assets. Do not accumulate a chronological strategy log or disguise an abandoned open problem as solved.

## Read and act

Read `00_research_plan.md` first, then this file, `research/RECONSTRUCTION.md`, `research/TASKS.md`, and the relevant manuscript/notes. Read applicable research-hub instructions on resumption when access is available. This repository is public. Do not import unpublished private mathematics without explicit publication permission. In particular, `catres` and `catres-ai` are distinct; the former is not an implicit dependency.

The current starting target is nonconservative boundary reconstruction (R), then the existing all-invertible, all-dimensional Z-graded Lekili--Ueda conjecture (H), strengthened by functorial resolution/localization/deformation compatibility (F). Start TASKS R0 unless the value assessment above justifies revising that choice. Do not wait for the E12 reduced-centre calculation or the 12 diagonal cases before working on the general mechanism. These remain valuable independent tests, not prerequisites. A non-diagonal example is not automatically outside known results: verify the actual auxiliary LG sector and its cap kernel. The v3 linear filling formula already fails in ramified disks. Compute the coherent monad and the quotient functor J of the spherical extension theorem, including any objects missed by the cup and cap kernel. Check the spherical hypotheses in each concrete sector. Section 9 gives a smoothness criterion for pullbacks along a Verdier localization and classifies smooth cyclic extensions with smooth affine quotient, including constant smooth proper coefficients. Section 10 distinguishes two specified finite Liouville completions in three-variable chains of arbitrary ramification order under the divisibility hypotheses of Theorem 10.12, even without marking the cups. The topology of the unstopped filling rules out embedded Lagrangian spheres but does not determine its category. Do not promote this to a global result without proof. Sections 11–12 recover proper cyclic gluings from a generator of the quotient, classify all smooth partial gluings once a proper one exists, and classify smooth gluings with finite monodromy. The boundary in these theorems is a product of scalar Laurent fields, not an arbitrary positive-dimensional fibre. Section 13 computes the kernel and completion for a punctured mapping torus even with a nonproper fibre. Section 14 uses the known schober reduction of Christ–Haiden–Qiu. It identifies the full turn Toda product and preserves the quotient gluing functor J. Work on the filling for h with one stop. Section 15 determines the kernel of the single cup for a family including (2,3,7) by testing against 3bc arcs. It determines the objectwise maps on a set of generators up to scalars. Distinguish this from the full coherent monad and the kernel of the cap (open).

Work as a mathematician, not merely a maintainer. Produce a theorem with proof, an explicit obstruction, or a reduction that strictly shrinks the remaining problem. Reformatting, numerical tables, and restating conjectures are not research substitutes. Reassess the strategy after a decisive obstruction. Tests do not certify HMS. Do not present the existing Lekili--Ueda or Gammage conjecture as a new conjecture of this project.

## Mathematical controls

Distinguish proved, conditional, incomplete, conjectural, and computational statements. State field, enhancements, gradings, compactness, marking, group action, and closure conventions. Check higher products or prove why they vanish. Keep Perf, bounded coherent, wrapped, compact, directed and Rabinowitz categories distinct. Two-periodic equivalence does not automatically lift to Z-gradings. A monad does not recover a nonconservative adjunction's kernel. Knowing the kernel and cup image does not imply an orthogonal or semiorthogonal decomposition; mixed morphisms and generation must be proved.

A rank computation proves neither a functor nor a kernel nor a Weinstein equivalence. A polynomial on C^n is not the auxiliary Lefschetz fibration on its fibre. The matrix-packet proposition concerns only torus critical points, not all critical points or local Milnor numbers. Primal and transpose weights must not be interchanged. A critical-point torsor is not canonically a character set.

Verify primary sources with theorem numbers and hypotheses; record limitations in SOURCES. No invented citations, novelty claims, or independent reviews. Obtain a separate adversarial review when a separate worker is actually available; otherwise report its absence. Do not simulate human or Lean validation.

## Current artifacts and build

The main publication manuscript is `papers/catres-ai.tex`, Japanese LuaLaTeX with actual mathematical text and an empty author field until authorship is settled. Fragments live in papers/sections with correct root directives. Notes are current knowledge, not chronological logs. Integrate results into the right section, preserving valid proofs, counterexamples and reproducible inputs. Consult research-hub's paper template, papers/README, .latexmkrc and .vscode configuration when changing build settings.

Run `make check`; run `make paper` for manuscript changes when TeX is installed. Inspect references, citations, overfull boxes and rendered pages. Preserve exact certificates, not regenerable large outputs. Do not add CI/Actions, secrets, caches, old bundles, logs or tracked PDFs. Main must suffice to restart.

## Saving and coordination

Normal commits and pushes to main are authorized without further approval, subject to actual permissions. Never force push, rewrite history, discard others' changes or change visibility. Re-read remote main before integration. Use separate worktrees/branches for parallel workers and one integration owner. If branch protection blocks main, preserve the work and report the limitation rather than bypassing it.

Save at meaningful research boundaries, during long tasks roughly every 15--30 minutes. GitHub main is canonical. No routine Library duplication or ZIP; Library is an emergency fallback when push fails or explicitly requested. Never delete existing Library files without permission.

After saving this repo, read the latest research-hub and update `research-groups/catres-ai.md`: results/status, obstacle, next step, dependencies, restart path and actual verification date. Preserve other projects and concurrent edits. Do not change the private catres entry. Check and report target save and hub update separately. If the hub is inaccessible, report the pending summary.

A Cloud task must leave committed mathematical state, not depend on chat memory or an uncommitted VM. Writing instructions does not create/publish an environment or start a Cloud run.
