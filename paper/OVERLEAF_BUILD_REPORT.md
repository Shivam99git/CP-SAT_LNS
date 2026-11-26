# Overleaf build report

Branch `research/icaps2027-final-multisolver`. Authoritative source:
`paper/icaps27_multisolver_final/manuscript.tex` and `supplement.tex`
(unchanged since commit `0b77c2a`, confirmed by `git diff 0b77c2a HEAD --
manuscript.tex` returning no output, before this task's one Conclusion edit).
Built by `scripts/overleaf/build_overleaf_project.py`, packaged by
`scripts/overleaf/package_zip.py`, metadata-stripped by
`scripts/overleaf/strip_pdf_metadata.py`, manifested by
`scripts/overleaf/make_overleaf_manifest.py`.

## 1. ZIP validation (Task 25)

| Check | `ICAPS_2027_Overleaf_Final.zip` | `ICAPS_2027_Overleaf_Supplement.zip` |
|---|---|---|
| Single clean project root, no nested archive | yes | yes |
| File count | 47 | 18 |
| Size | 481 KiB | 261 KiB |
| Extracted into a fresh directory | yes | yes |
| Compiled there (pdfLaTeX x3 + BibTeX / pdfLaTeX x2) | 0 errors | 0 errors |
| Undefined references/citations after the final pass | 0 | n/a (no citations) |
| Page count | 9 | 11 |
| Rendered text vs. authoritative PDF | identical (0 diff lines) | identical (0 diff lines) |

**One real bug found and fixed during validation:** the first version of
`package_zip.py` excluded every `.pdf` file to drop the compiled
`main.pdf`/`supplement.pdf` build outputs, which also deleted all 10 figure
*source* assets from the ZIP. The first extract-and-compile test failed with
`File 'figures/forest_u1.pdf' not found` -- exactly the defect Task 25's
extract-and-recompile step exists to catch. Fixed by excluding build outputs
by exact path instead of by extension; re-validated clean (table above).

## 2. Source file count

**47** files in `paper/icaps27_overleaf_final/` (excluding build byproducts
`main.{aux,bbl,blg,log,out,pdf}` and `supplementary/supplement.{aux,bbl,blg,log,out,pdf}`):
31 `.tex` sources, 12 figure PDFs, `aaai2027.sty`, `aaai2027.bst`,
`references.bib`, `README.md` (exact list in `paper/OVERLEAF_FILE_MANIFEST.md`).
This is exactly the file count packaged into `ICAPS_2027_Overleaf_Final.zip`
(47). The standalone `ICAPS_2027_Overleaf_Supplement.zip` (18 files) is not a
strict subset: it duplicates `numbers.tex` locally and rewrites one `\input`
path so the supplement compiles without the rest of the project (section 7 of
`OVERLEAF_CONTENT_VERIFICATION.md`).

## 3. Figure count

- Main text: 6 (`figure1_framework.tex` TikZ diagram + `forest_u1.pdf` +
  `trajectories.pdf` + `robustness_heatmap.pdf` + `mechanism_u2_u1.pdf` +
  2-panel `s34_within_solver.pdf`/`s4b_stage_attribution.pdf` composing
  Figure 6).
- Supplement: 6 (`s1_engines_cold`, `s2_trajectories`, `s34_within_solver`,
  `s4b_stage_attribution`, `s5_scalability`, `s6_model_overhead`).
- 12 figure PDF files on disk in total (`s34_within_solver.pdf` and
  `s4b_stage_attribution.pdf` are each copied to both `figures/ms/` and
  `supplementary/figures/ms/`, since each document must compile
  independently; 10 distinct figure contents).

## 4. Table count

- Main text: 4 (`notation`, `algorithm_comparison`, `experimental_setup`,
  `main_results`), each extracted into its own file in `tables/`.
- Supplement: 10 (`tab_s1_availability` through `tab_s6_attribution`, three of
  S2/S3 split by tier), each in `supplementary/tables/`.

## 5. Section count

11 files in `sections/` (00 abstract + 10 numbered body sections), matching
the authoritative manuscript's 10 `\section{}` commands plus its abstract
exactly (`SECTION_MAPPING.md`).

## 6. Citation count

16 distinct keys cited in the main text (0 undefined against `references.bib`,
47 entries total). The supplement cites nothing.

## 7. Numerical macro count

3,398 macros defined in `macros/numbers.tex` (copied verbatim, unregenerated,
from the already-verified `paper/icaps27_multisolver_final/numbers.tex`); 137
used in the main text and 5 more in the supplement, **0 undefined** in either
document (checked against the authoritative `claims.json` registry with the
project's own claim-macro regex; `OVERLEAF_CONTENT_VERIFICATION.md` section 8).

## 8. Main PDF page count and page-limit status

**9 pages** (8 pages of main content + references), identical to the
authoritative `manuscript_candidate.pdf`. The page-limit defect named in the
task (a Conclusion fragment spilling onto page 9 above the references) was
present in a stale rebuild of the authoritative source and is fixed by a
two-word, non-scientific trim documented in `SECTION_MAPPING.md`; rendering
confirms page 8 ends with the full Conclusion text and page 9 begins directly
with "References". No margin, font, or style-file change was made.

## 9. Clean compilation result

Both the main manuscript and the supplement compile with **0 LaTeX errors**,
**0 undefined references or citations**, and **0 duplicate labels**, both
in-place, from an independent clean directory outside the project (Task 21),
and from a fresh extraction of the final ZIP (Task 25) -- three independent
compilations per document, all agreeing. `grep -i overfull` on every build log
returns no matches; no table or figure overflows its column.

## 10. Anonymity audit

- Title block: "Anonymous submission"; no acknowledgments.
- `ICAPS_2027_Overleaf_Compiled.pdf` (18 `/PTEX.FileName` keys removed) and
  `ICAPS_2027_Overleaf_Supplement_Compiled.pdf` (12 removed): both scanned for
  the build machine's username, hostname, home directory path, and git
  `user.name`/`user.email`, in both extracted text and raw PDF bytes --
  **0 identifying strings** in either file.
- No repository URL, absolute path, or author name in any packaged `.tex`
  source (`docs/git_sync/ATTRIBUTION_AUDIT.md`'s existing repository-wide scan
  for AI-tool-as-author mentions was re-run over `paper/icaps27_overleaf_final/`
  and `scripts/overleaf/`: 0 matches).

## 11. Remaining author actions

Unchanged from `docs/final_icaps/FINAL_MULTISOLVER_RESEARCH_REPORT.md` section
15 and `docs/git_sync/FINAL_PUSH_AND_REPRODUCTION_REPORT.md` sections 17-19:
human review and approval of the abstract, contribution (5), the Cross-Solver
Evaluation prose, the Discussion, and the title; a citation check for the two
inaccessible 2026 references; and the (unrelated, pre-existing) historical
git-commit-trailer decision. No new author action is introduced by this
packaging task.

## 12. Deliverables

| File | Location |
|---|---|
| `ICAPS_2027_Overleaf_Final.zip` | `paper/` |
| `ICAPS_2027_Overleaf_Compiled.pdf` | `paper/` |
| `ICAPS_2027_Overleaf_Supplement.zip` | `paper/` |
| `ICAPS_2027_Overleaf_Supplement_Compiled.pdf` | `paper/` |
| `SECTION_MAPPING.md` | `paper/` |
| `OVERLEAF_CONTENT_VERIFICATION.md` | `paper/` |
| `OVERLEAF_BUILD_REPORT.md` (this file) | `paper/` |
| `OVERLEAF_FILE_MANIFEST.md` | `paper/` |
| `README.md` | `paper/icaps27_overleaf_final/` (ships inside the ZIP) |
