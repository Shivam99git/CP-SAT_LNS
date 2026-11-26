"""Package paper/icaps27_overleaf_final/ into the Overleaf-uploadable ZIP
(Task 24) and, if present, a separate supplement-only ZIP.

Excludes build byproducts (.aux/.bbl/.blg/.log/.out and the compiled .pdf --
Overleaf regenerates these on upload) and anything matching the task's
exclusion list (.git, venvs, caches, raw datasets). Includes every source
file needed for an independent LaTeX compilation.

    .venv/bin/python scripts/overleaf/package_zip.py
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "paper/icaps27_overleaf_final"
# Only the COMPILED, regenerable build outputs are excluded (Overleaf rebuilds these on
# upload) -- never a figure asset. Matched by path, not by extension: a blanket ".pdf"
# exclusion would also strip every figure PDF, which is a required source file.
EXCLUDE_PATHS = {"main.aux", "main.bbl", "main.blg", "main.log", "main.out", "main.pdf",
                 "main.synctex.gz", "supplementary/supplement.aux", "supplementary/supplement.bbl",
                 "supplementary/supplement.blg", "supplementary/supplement.log",
                 "supplementary/supplement.out", "supplementary/supplement.pdf",
                 "supplementary/supplement.synctex.gz"}
EXCLUDE_NAMES = {"__pycache__", ".git", ".DS_Store"}


def should_include(p: Path) -> bool:
    if any(part in EXCLUDE_NAMES for part in p.parts):
        return False
    return p.relative_to(SRC).as_posix() not in EXCLUDE_PATHS


def write_zip(root: Path, files: list[Path], out: Path, arc_prefix: str = ""):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(files):
            z.write(f, arcname=arc_prefix + str(f.relative_to(root)))
    return out


def main():
    all_files = [p for p in SRC.rglob("*") if p.is_file() and should_include(p)]
    main_zip = write_zip(SRC, all_files, ROOT / "paper/ICAPS_2027_Overleaf_Final.zip")
    print(f"{main_zip.name}: {len(all_files)} files, {main_zip.stat().st_size / 1024:.0f} KiB")

    # Supplement as its OWN standalone Overleaf project: supplement.tex's
    # "\input{../macros/numbers.tex}" only resolves inside the full project, so
    # for the standalone zip a local copy of numbers.tex is included and the
    # path is rewritten to match (same macro values; nothing regenerated).
    supp_dir = SRC / "supplementary"
    supp_files = [p for p in supp_dir.rglob("*") if p.is_file() and should_include(p)
                  and p.name != "supplement.tex"]
    supp_tex = (supp_dir / "supplement.tex").read_text().replace(
        "\\input{../macros/numbers.tex}", "\\input{numbers.tex}")
    with zipfile.ZipFile(ROOT / "paper/ICAPS_2027_Overleaf_Supplement.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(supp_files):
            z.write(f, arcname=str(f.relative_to(supp_dir)))
        z.writestr("supplement.tex", supp_tex)
        z.write(SRC / "macros/numbers.tex", arcname="numbers.tex")
    supp_zip = ROOT / "paper/ICAPS_2027_Overleaf_Supplement.zip"
    print(f"{supp_zip.name}: {len(supp_files) + 2} files, {supp_zip.stat().st_size / 1024:.0f} KiB")


if __name__ == "__main__":
    main()
