"""Package locally compiled editions and Overleaf sources without third-party PDFs."""
import argparse
import hashlib
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "manuscript"
OUT = ROOT / "artifacts"


def bibliography_for(paths):
    bib = (SOURCE / "references.bib").read_text(encoding="utf-8")
    starts = list(re.finditer(r"(?m)^@\w+\s*\{\s*([^,\s]+)\s*,", bib))
    entries = {
        m[1]: bib[m.start():starts[i + 1].start() if i + 1 < len(starts) else len(bib)]
        for i, m in enumerate(starts)
    }
    text = "\n".join(p.read_text(encoding="utf-8") for p in paths)
    keys = {k.strip() for group in re.findall(r"\\cite\w*\s*\{([^}]+)\}", text)
            for k in group.split(",")}
    missing = keys - entries.keys()
    if missing:
        raise ValueError("Missing submission bibliography keys: " + ", ".join(sorted(missing)))
    return "\n".join(entries[k].strip() for k in sorted(keys)) + "\n"


def archive(target, files, note, bibliography=None):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.relative_to(SOURCE).as_posix())
        if bibliography is not None:
            z.writestr("references.bib", bibliography)
        z.writestr("README.md", note)
    with zipfile.ZipFile(target) as z:
        if z.testzip() is not None:
            raise ValueError("ZIP integrity check failed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--arr-pdf", required=True, type=Path)
    parser.add_argument("--long-pdf", required=True, type=Path)
    parser.add_argument("--submission-pdf", required=True, type=Path)
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    for src, name in [(args.arr_pdf, "Artwork_AI_ARR_Survey.pdf"),
                      (args.long_pdf, "Artwork_AI_Long_Survey.pdf"),
                      (args.submission_pdf, "Artwork_AI_ARR_Submission.pdf")]:
        if not src.is_file() or not src.read_bytes().startswith(b"%PDF-"):
            raise ValueError("Invalid PDF: " + str(src))
        shutil.copyfile(src, OUT / name)
    shared = [SOURCE / "acl.sty", SOURCE / "acl_natbib.bst"]
    main_files = shared + [SOURCE / n for n in ("main.tex", "long.tex", "body.tex", "references.bib")]
    main_files += sorted((SOURCE / "sections").glob("*.tex"))
    main_files += sorted((SOURCE / "figures").glob("*.pdf"))
    main_files += sorted((SOURCE / "submission_sections").glob("*.tex"))
    main_files += [SOURCE / "submission.tex"]
    archive(OUT / "Artwork_AI_Overleaf.zip", main_files,
            "# Artwork × AI Survey\n\nChoose pdfLaTeX in Overleaf. Use main.tex for the ACL-style long edition, "
            "long.tex for the single-column edition, or submission.tex for the concise draft. "
            "The long editions exceed ARR submission limits. For anonymous review use the separate "
            "submission archive after reviewing its contents.\n")
    short_sources = [SOURCE / "submission.tex", *sorted((SOURCE / "submission_sections").glob("*.tex"))]
    archive(OUT / "Artwork_AI_ARR_Submission_Overleaf.zip", shared + short_sources,
            "# Anonymous manuscript draft\n\nChoose pdfLaTeX and submission.tex in Overleaf. "
            "Check the venue requirements, source support, and anonymity before submission.\n",
            bibliography_for(short_sources))
    names = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "SHA256SUMS")
    (OUT / "SHA256SUMS").write_text("".join(
        hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.name + "\n" for p in names
    ), encoding="utf-8")


if __name__ == "__main__":
    main()
