# Incumbent Reuse, Repeated Restricted Reoptimization, and Solver Parallelism in Anytime Dynamic Job-Shop Scheduling

Self-contained, section-wise Overleaf project for the ICAPS 2027 submission. This
package is for manuscript editing; the full experimental reproducibility archive
(raw run records, solver adapters, analysis scripts) lives in the main research
repository, not here.

## Compiling

- **Compiler:** pdfLaTeX (standard Overleaf default; no XeLaTeX/LuaLaTeX features used).
- **Main file:** `main.tex`.
- **Bibliography:** BibTeX, style `aaai2027.bst` (set by `\bibliographystyle` inside
  `aaai2027.sty`), database `references.bib`. Overleaf detects this automatically;
  from the command line:
  ```
  pdflatex -interaction=nonstopmode main.tex
  bibtex main
  pdflatex -interaction=nonstopmode main.tex
  pdflatex -interaction=nonstopmode main.tex
  ```
- **Supplement:** `supplementary/supplement.tex` is a separate document (no
  bibliography) that compiles independently with two pdfLaTeX passes. Upload it as
  its own Overleaf project, or set it as a second entry point in this one.

## Directory structure

```
main.tex                    entry point: preamble, title, \input of every section
aaai2027.sty, aaai2027.bst  official ICAPS/AAAI-27 style and bibliography style
references.bib              bibliography database (47 entries, 16 cited)
macros/
  commands.tex              notation macros (\base, \crit, \tw, ... and \newtheorem)
  numbers.tex                every numerical result, as a generated \newcommand
                             (make_numbers.py in the research repository; not
                             regenerated here -- the values are already final)
sections/00-10_*.tex         the manuscript body, one file per section, in order
tables/*.tex                 the four inline tables, pulled out of their sections
algorithms/unified_algorithm.tex   Algorithm 1, pulled out of sections/04_methodology.tex
figures/                     the 6 figures the main text references (+ the
                             Figure 1 pipeline diagram, a standalone TikZ source
                             compiled inline, not an image file)
supplementary/
  supplement.tex             supplementary material (its own preamble, no bibliography)
  tables/*.tex                10 generated result tables (S1-S6, some split by tier)
  figures/ms/*.pdf             the 6 figures the supplement references
```

## Section files

| File | Section |
|---|---|
| `sections/00_abstract.tex` | Abstract |
| `sections/01_introduction.tex` | Introduction |
| `sections/02_related_work.tex` | Related Work |
| `sections/03_problem_formulation.tex` | Problem Formulation (Eq. 1-2, `tables/notation.tex`) |
| `sections/04_methodology.tex` | Incumbent and Restricted-Reoptimization Framework (Fig. 1, `algorithms/unified_algorithm.tex`, `tables/algorithm_comparison.tex`, and its Neighbourhood-targeting / Correctness subsections) |
| `sections/05_experimental_setup.tex` | Experimental Methodology (`tables/experimental_setup.tex`) |
| `sections/06_cpsat_results.tex` | CP-SAT Main Results (`tables/main_results.tex`, Figure 2 forest plot, Figure 3 trajectories, Figure 4 robustness heatmap) |
| `sections/07_neighborhood_analysis.tex` | Matched-Round and Neighbourhood Analysis (Figure 5 mechanism) |
| `sections/08_multisolver_results.tex` | Cross-Solver Evaluation (Figure 6) |
| `sections/09_discussion_limitations.tex` | Discussion and Limitations |
| `sections/10_conclusion.tex` | Conclusion |

## Numerical macros

Every number in the manuscript is a `\newcommand` in `macros/numbers.tex` (3,398
defined; 137 used in the main text, 5 more in the supplement, all resolved --
0 undefined). They were generated, once, from the research repository's archived
and independently re-verified analysis files
(`paper/icaps27_multisolver_final/make_numbers.py`, `claims.json`, `claim_map.md`
there record each macro's source, setting, statistic and location). This Overleaf
project does not re-run that generator; it ships the already-verified output so
the project compiles with nothing but a LaTeX engine.

## Included assets

6 main-text figures (4 generated plots + the TikZ pipeline diagram + a second
multi-solver results figure), 4 extracted tables, 1 extracted algorithm, 16 bib
citations, 10 supplementary tables and 6 supplementary figures.

## Known nonblocking warnings

None: both the main manuscript and the supplement compile with 0 LaTeX errors, 0
undefined references/citations, and 0 duplicate labels (see
`../OVERLEAF_BUILD_REPORT.md` in the research repository for the full log).

## Anonymity

Author block reads "Anonymous submission"; no acknowledgments section; no
identifying file paths, comments, or PDF metadata (verified; see
`../OVERLEAF_CONTENT_VERIFICATION.md`).
