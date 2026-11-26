"""Build the section-wise Overleaf project from the authoritative manuscript
source (Task: CREATE FINAL SECTION-WISE OVERLEAF PROJECT FOR ICAPS 2027).

Splits paper/icaps27_multisolver_final/manuscript.tex into section files,
pulls inline tables/algorithm/commands into their own files, and assembles a
self-contained project at paper/icaps27_overleaf_final/. No prose, equation,
citation key, label, or numerical macro is altered -- only relocated. The
single text edit already made to the authoritative source itself (trimming
two words in the Conclusion so the paragraph fits page 8 instead of spilling
one word onto page 9) is in manuscript.tex before this script runs, not done
here.

    .venv/bin/python scripts/overleaf/build_overleaf_project.py
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "paper/icaps27_multisolver_final"
OUT = ROOT / "paper/icaps27_overleaf_final"

manuscript = (SRC / "manuscript.tex").read_text()


def extract(text, start_marker, end_marker):
    i = text.index(start_marker)
    j = text.index(end_marker, i + len(start_marker))
    return text[i:j], text[:i], text[j:]


def between(text, a, b):
    return text[text.index(a): text.index(b)]


README = """# Incumbent Reuse, Repeated Restricted Reoptimization, and Solver Parallelism in Anytime Dynamic Job-Shop Scheduling

Self-contained, section-wise Overleaf project for the ICAPS 2027 submission. This
package is for manuscript editing; the full experimental reproducibility archive
(raw run records, solver adapters, analysis scripts) lives in the main research
repository, not here.

## Compiling

- **Compiler:** pdfLaTeX (standard Overleaf default; no XeLaTeX/LuaLaTeX features used).
- **Main file:** `main.tex`.
- **Bibliography:** BibTeX, style `aaai2027.bst` (set by `\\bibliographystyle` inside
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
main.tex                    entry point: preamble, title, \\input of every section
aaai2027.sty, aaai2027.bst  official ICAPS/AAAI-27 style and bibliography style
references.bib              bibliography database (47 entries, 16 cited)
macros/
  commands.tex              notation macros (\\base, \\crit, \\tw, ... and \\newtheorem)
  numbers.tex                every numerical result, as a generated \\newcommand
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

Every number in the manuscript is a `\\newcommand` in `macros/numbers.tex` (3,398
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
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    for d in ("sections", "figures/ms", "tables", "algorithms", "macros",
              "supplementary/figures/ms", "supplementary/tables"):
        (OUT / d).mkdir(parents=True, exist_ok=True)

    # ---- 1. Preamble: split DO-NOT-CHANGE style lines, custom commands, numbers ----
    preamble_end = manuscript.index("\\title{")
    preamble = manuscript[:preamble_end]
    assert "\\input{numbers.tex}" in preamble
    # custom commands (\newtheorem, \newcommand, \setcounter) live between the
    # \input{numbers.tex} line and the AUTHOR-REVIEW comment block
    cmds_start = preamble.index("\\newtheorem{proposition}")
    cmds_end = preamble.index("%% AUTHOR-REVIEW")
    commands_block = preamble[cmds_start:cmds_end].strip() + "\n"
    (OUT / "macros/commands.tex").write_text(
        "% Custom notation macros used throughout the manuscript (unchanged from\n"
        "% the authoritative source's preamble).\n" + commands_block)

    style_preamble = preamble[:cmds_start].replace("\\input{numbers.tex}\n", "").rstrip() + "\n"
    author_review_comment = preamble[cmds_end:].strip("\n")

    title_block, _, rest = extract(manuscript, "\\title{", "\\begin{document}")
    title_block = "\\title{" + title_block.split("\\title{", 1)[1]
    abstract_block, _, body_after_abstract = extract(rest, "\\begin{abstract}", "\\end{abstract}")
    abstract_block = abstract_block + "\\end{abstract}\n"
    body = body_after_abstract[body_after_abstract.index("\n", 0) + 1:]
    body = body[body.index("\\section{Introduction}"):]
    body = body[:body.index("\\bibliography{references}")]

    # ---- 2. Locate every top-level \section{...} span ----
    sec_starts = [m.start() for m in re.finditer(r"^\\section\{", body, re.M)]
    sec_starts.append(len(body))
    sections = []
    for k in range(len(sec_starts) - 1):
        chunk = body[sec_starts[k]: sec_starts[k + 1]]
        title = re.match(r"\\section\{([^}]*)\}", chunk).group(1)
        sections.append((title, chunk))
    titles = [t for t, _ in sections]
    expected = ["Introduction", "Related Work", "Problem Formulation",
                "Incumbent and Restricted-Reoptimization Framework",
                "Experimental Methodology", "CP-SAT Main Results",
                "Matched-Round and Neighbourhood Analysis", "Cross-Solver Evaluation",
                "Discussion and Limitations", "Conclusion"]
    assert titles == expected, f"section set changed: {titles}"
    by_title = dict(sections)

    # ---- 3. Pull the four inline tables and the one algorithm out of their sections ----
    def pull_simple(section_text, start, end, dest_path, label):
        full_block = section_text[section_text.index(start): section_text.index(end) + len(end)]
        (OUT / dest_path).write_text(f"% {label} (extracted verbatim from manuscript.tex).\n" + full_block + "\n")
        before = section_text[:section_text.index(start)]
        after = section_text[section_text.index(end) + len(end):]
        rel = dest_path[:-4]  # dest_path is already project-root-relative, e.g. "tables/notation.tex"
        return before + f"\\input{{{rel}}}\n" + after

    # Problem Formulation: notation table
    pf = by_title["Problem Formulation"]
    pf = pull_simple(pf, "\\begin{table}[t]\n\\centering\\small\n\\setlength{\\tabcolsep}{4pt}",
                      "\\label{tab:notation}\n\\end{table}", "tables/notation.tex", "Table 1: notation")
    by_title["Problem Formulation"] = pf

    # Incumbent framework: algorithm box, then the method-configuration table (inside the
    # Neighbourhood-targeting subsection)
    mf = by_title["Incumbent and Restricted-Reoptimization Framework"]
    mf = pull_simple(mf, "\\begin{algorithm}[t]", "\\end{algorithm}",
                      "algorithms/unified_algorithm.tex", "Algorithm 1")
    mf = pull_simple(mf, "\\begin{table}[t]\n\\centering\\footnotesize\n\\setlength{\\tabcolsep}{2.3pt}",
                      "\\label{tab:methods}\n\\end{table}", "tables/algorithm_comparison.tex",
                      "Table 2: method configuration")
    by_title["Incumbent and Restricted-Reoptimization Framework"] = mf

    # Experimental Methodology: experimental-configuration table
    em = by_title["Experimental Methodology"]
    em = pull_simple(em, "\\begin{table}[t]\n\\centering\\small\n\\setlength{\\tabcolsep}{3pt}",
                      "\\label{tab:exp}\n\\end{table}", "tables/experimental_setup.tex",
                      "Table 3: experimental configuration")
    by_title["Experimental Methodology"] = em

    # CP-SAT Main Results: the U1 main-results table
    cr = by_title["CP-SAT Main Results"]
    cr = pull_simple(cr, "\\begin{table}[t]\n\\centering\\small\n\\setlength{\\tabcolsep}{3pt}\n\\begin{tabular}{lrr}",
                      "\\label{tab:main}\n\\end{table}", "tables/main_results.tex",
                      "Table 4: U1 main results")
    by_title["CP-SAT Main Results"] = cr

    # ---- 4. Write one file per section, numbered as in the proposed structure ----
    numbered = [
        ("01_introduction", "Introduction"),
        ("02_related_work", "Related Work"),
        ("03_problem_formulation", "Problem Formulation"),
        ("04_methodology", "Incumbent and Restricted-Reoptimization Framework"),
        ("05_experimental_setup", "Experimental Methodology"),
        ("06_cpsat_results", "CP-SAT Main Results"),
        ("07_neighborhood_analysis", "Matched-Round and Neighbourhood Analysis"),
        ("08_multisolver_results", "Cross-Solver Evaluation"),
        ("09_discussion_limitations", "Discussion and Limitations"),
        ("10_conclusion", "Conclusion"),
    ]
    for fname, title in numbered:
        (OUT / f"sections/{fname}.tex").write_text(by_title[title].strip() + "\n")
    (OUT / "sections/00_abstract.tex").write_text(abstract_block)

    # ---- 5. main.tex ----
    input_lines = "\n".join(f"\\input{{sections/{f}}}" for f, _ in numbered)
    main_tex = f"""{style_preamble}\\input{{macros/commands.tex}}
\\input{{macros/numbers.tex}}

{author_review_comment}

{title_block.rstrip()}

\\begin{{document}}

\\maketitle

\\input{{sections/00_abstract}}

{input_lines}

\\bibliography{{references}}

\\end{{document}}
"""
    (OUT / "main.tex").write_text(main_tex)

    # ---- 6. Static assets: style files, bibliography, numbers.tex, figures ----
    shutil.copy(SRC / "aaai2027.sty", OUT / "aaai2027.sty")
    shutil.copy(SRC / "aaai2027.bst", OUT / "aaai2027.bst")
    shutil.copy(SRC / "references.bib", OUT / "references.bib")
    shutil.copy(SRC / "numbers.tex", OUT / "macros/numbers.tex")
    shutil.copy(SRC / "figures/figure1_framework.tex", OUT / "figures/figure1_framework.tex")
    main_figs = ["forest_u1.pdf", "mechanism_u2_u1.pdf", "robustness_heatmap.pdf", "trajectories.pdf"]
    for f in main_figs:
        shutil.copy(SRC / "figures" / f, OUT / "figures" / f)
    ms_figs_main = ["s34_within_solver.pdf", "s4b_stage_attribution.pdf"]
    for f in ms_figs_main:
        shutil.copy(SRC / "figures/ms" / f, OUT / "figures/ms" / f)

    # ---- 7. Supplement (compiles independently; mirrors the ms/ layout it already uses) ----
    supplement_src = (SRC / "supplement.tex").read_text()
    supplement_src = supplement_src.replace("\\input{numbers.tex}", "\\input{../macros/numbers.tex}")
    (OUT / "supplementary/supplement.tex").write_text(supplement_src)
    ms_figs_all = ["s1_engines_cold.pdf", "s2_trajectories.pdf", "s34_within_solver.pdf",
                   "s4b_stage_attribution.pdf", "s5_scalability.pdf", "s6_model_overhead.pdf"]
    (OUT / "supplementary/figures/ms").mkdir(parents=True, exist_ok=True)
    for f in ms_figs_all:
        shutil.copy(SRC / "figures/ms" / f, OUT / "supplementary/figures/ms" / f)
    (OUT / "supplementary/tables").mkdir(parents=True, exist_ok=True)
    for f in (SRC / "figures/ms/tables").glob("*.tex"):
        shutil.copy(f, OUT / "supplementary/tables" / f.name)
    # the supplement's \input paths are figures/ms/tables/tab_*.tex -- rewrite to tables/tab_*.tex
    supp = (OUT / "supplementary/supplement.tex").read_text()
    supp = supp.replace("figures/ms/tables/", "tables/")
    (OUT / "supplementary/supplement.tex").write_text(supp)

    # ---- 8. README (kept in sync here so a rebuild never drops it) ----
    (OUT / "README.md").write_text(README)

    print("Overleaf project built at", OUT)


if __name__ == "__main__":
    main()
