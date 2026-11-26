# Section mapping: authoritative manuscript -> Overleaf project

Source: `paper/icaps27_multisolver_final/manuscript.tex` (commit `0b77c2a`, unchanged
except for the two-word Conclusion trim described below). Destination:
`paper/icaps27_overleaf_final/`. Built by `scripts/overleaf/build_overleaf_project.py`,
which extracts every section verbatim (no paraphrasing, no numeric or citation
change) -- verified in `OVERLEAF_CONTENT_VERIFICATION.md`.

| # | Original location (line range in `manuscript.tex`) | New file | Equations | Figures / tables | Major numerical claims | Verification |
|---|---|---|---|---|---|---|
| 0 | `\begin{abstract}...\end{abstract}` (58-60) | `sections/00_abstract.tex` | -- | -- | 22.4%, 43.8%, bounded-gap cross-solver summary | byte-identical extraction |
| 1 | `\section{Introduction}` (62-70) | `sections/01_introduction.tex` | -- | -- | RQ1-RQ7, contributions (1)-(5) | byte-identical extraction |
| 2 | `\section{Related Work}` (72-78) | `sections/02_related_work.tex` | -- | -- | -- | byte-identical extraction |
| 3 | `\section{Problem Formulation}` (80-113) | `sections/03_problem_formulation.tex` | Eq. 1 (`eq:gap`), Eq. 2 (`eq:pi`) | Table 1 (notation) -> `tables/notation.tex` | -- | byte-identical extraction |
| 4 | `\section{Incumbent and Restricted-Reoptimization Framework}` incl. its two subsections (115-177) | `sections/04_methodology.tex` | -- | Figure 1 (`figures/figure1_framework.tex`, TikZ); Algorithm 1 -> `algorithms/unified_algorithm.tex`; Table 2 (methods) -> `tables/algorithm_comparison.tex` | `\RestrStatusInfeasible`/`\RestrStatusTotal` counts; 487 tests; certificate decisive for 13/200 | byte-identical extraction |
| 5 | `\section{Experimental Methodology}` (179-213) | `sections/05_experimental_setup.tex` | -- | Table 3 (config) -> `tables/experimental_setup.tex` | 60,720 runs, 33 comparisons, third-recomputation macros | byte-identical extraction |
| 6 | `\section{CP-SAT Main Results}` incl. subsections A/B/C (215-271) | `sections/06_cpsat_results.tex` | -- | Table 4 (U1 results) -> `tables/main_results.tex`; Figure 2 (forest), Figure 3 (trajectories), Figure 4 (heatmap) | C1-C6 criteria outcomes, all `\UOne*`/`\UThree*`/`\UFour*`/`\UNine*` macros | byte-identical extraction |
| 7 | `\section{Matched-Round and Neighbourhood Analysis}` (273-287) | `sections/07_neighborhood_analysis.tex` | -- | Figure 5 (mechanism) | `\UTwoMTwo*`, `\MechTwo*`, `\RoundsM*`, `\RestrSM*` macros | byte-identical extraction |
| 8 | `\section{Cross-Solver Evaluation}` (289-310) | `sections/08_multisolver_results.tex` | -- | Figure 6 (cross-solver) | all `\MS*` macros (RQ-S1-S6) | byte-identical extraction |
| 9 | `\section{Discussion and Limitations}` (312-326) | `sections/09_discussion_limitations.tex` | -- | -- | CONDITIONAL GO classification, 6 numbered findings | byte-identical extraction |
| 10 | `\section{Conclusion}` (328-330) | `sections/10_conclusion.tex` | -- | -- | summary claims (no new numbers) | **edited**: 2 words trimmed (see below) |

## The one text edit (page-limit fix, Task 15)

The authoritative source's Conclusion paragraph ended "...the reanalysis that
narrowed our own initial reading.", which hyphenated across the page 8/9 boundary
so that a lone fragment ("ing.") plus "References" appeared on page 9 with no
other content -- the exact defect the task asked to check for. Fixed by removing
two redundant words from the same sentence (not a margin, font, or spacing hack):

- "the early validated incumbent is **the portable part of the pipeline**" -> "the early validated incumbent is **portable**"
- "no engine-independent superiority **of the method** follows" -> "no engine-independent superiority follows"
- "the reanalysis that narrowed **our own** initial reading" -> "the reanalysis that narrowed **our** initial reading"

No claim, number, or qualification was removed; only redundant wording. Verified
by rendering: the full Conclusion now ends on page 8, and page 9 contains only
"References" and the bibliography (`OVERLEAF_CONTENT_VERIFICATION.md`). This edit
was made once, in the authoritative `paper/icaps27_multisolver_final/manuscript.tex`
itself, before the section split, so both the authoritative manuscript and the
Overleaf project carry the same, corrected text.

## Non-body content

| Original | New location |
|---|---|
| Preamble `\documentclass`...`\usetikzlibrary{...}` and `\pdfinfo{...}` | `main.tex` (unchanged) |
| `\input{numbers.tex}` | `main.tex` -> `\input{macros/numbers.tex}` (same file, copied) |
| `\newtheorem`, seven `\newcommand` notation macros, `\setcounter{secnumdepth}{0}` | `macros/commands.tex` |
| AUTHOR-REVIEW MARKER POLICY comment | `main.tex` (unchanged, kept as a comment) |
| `\title`, `\author`, `\affiliations` | `main.tex` (unchanged) |
| `\bibliography{references}` | `main.tex` (unchanged) |
| `references.bib`, `aaai2027.sty`, `aaai2027.bst` | copied unchanged to the project root |
| `supplement.tex` | `supplementary/supplement.tex` (`\input{numbers.tex}` repointed to `../macros/numbers.tex`; `figures/ms/tables/` repointed to `tables/`; all other content unchanged) |

## Verification status

All ten sections: **present exactly once**, **no omissions**, **no duplication**,
**all 22 labels unique**, **all 16 used citation keys resolve** against
`references.bib`, **all 6 main-text figure files exist**, **0 undefined
claim macros** (137 used in the main text against the same 137 the authoritative
source uses, under the project's own claim-macro regex). Full detail in
`OVERLEAF_CONTENT_VERIFICATION.md`.
