#!/usr/bin/env python3
"""Verify the release, check selected identities, and optionally compare a rebuild."""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import re
from statistics import median
import sys

ROOT = Path(__file__).resolve().parent


def require(test, message):
    if not test:
        raise ValueError(message)


def verify_files():
    records = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    seen = set()
    for record in records:
        digest, name = record.split("  ", 1)
        path = (ROOT / name).resolve()
        require(ROOT in path.parents and name not in seen, f"Invalid entry: {name}")
        require(sha256(path.read_bytes()).hexdigest() == digest, f"Changed file: {name}")
        seen.add(name)
    require({"Generator-III.tex", "Generator-III-ja.md", "reproduce.py",
             "paper/Generator-III.pdf", "paper/Generator-III-ja.pdf",
             "paper/Generator-III-ja.html"} <= seen, "Missing manifest entries")
    print(f"SHA-256 verified for {len(seen)} files.")


def check_sources():
    tex, refs, bib, ja = [(ROOT / f).read_text(encoding="utf-8") for f in (
        "Generator-III.tex", "Generator-III-references.tex",
        "Generator-III.bib", "Generator-III-ja.md")]
    author = "Riku Tono"
    html = (ROOT / "paper" / "Generator-III-ja.html").read_text(encoding="utf-8")
    require(r"\newcommand{\paperauthor}{" + author + "}" in tex
            and f'<p class="author">{author}</p>' in ja
            and f'<meta name="author" content="{author}">' in html,
            "Author mismatch between the manuscripts and HTML")
    keys = set(re.findall(r"\\cite(?:\[[^\]]+\])?\{([^}]+)\}", tex))
    require(len(keys) == 13 and
            keys == set(re.findall(r"\\bibitem\[[^\]]+\]\{([^}]+)\}", refs)) ==
            set(re.findall(r"^@\w+\{([^,]+),", bib, re.M)) ==
            set(re.findall(r"\*\*\[(\w+)\]\*\*", ja)), "Bibliography mismatch")
    require(re.findall(r"\\tag\{(\d+)\}", ja) == [str(i) for i in range(1, 15)]
            and tex.count(r"\begin{equation}") == 14, "Equation numbering changed")
    require(set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", tex)) <=
            set(re.findall(r"\\label\{([^}]+)\}", tex)), "Unresolved reference")
    print("Both sources have 14 numbered equations and 13 matching reference keys.")


def check_examples():
    # These finite scalar checks do not establish the operator-theoretic theorem.
    def dilate(center, factor, x):
        return center + factor * (x - center)

    for lam in (Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
        for delta in (0, 1, Fraction(7, 5)):
            for x in (0, 1, Fraction(9, 4)):
                # The two changes of center in (3).
                w_center = -lam * delta / (1 - lam)
                require(dilate(w_center, 1 / lam, lam * x) == x + delta, "W failed")
                y = x - delta
                l_center = -delta / (1 - lam)
                require(lam * dilate(l_center, 1 / lam, y) == y + delta, "L failed")
                # The exact shift by V in (8), before taking the strong limit.
                for n in (0, 1, 4, 12):
                    scale = lam ** n
                    require(dilate(delta, scale, (x + scale * delta) / scale)
                            == x + delta, "V failed")
                # The product in (13) with C = A - f.
                a = -2
                b = a + x
                image = dilate(a, lam, dilate(a - delta, 1 / lam, b))
                require(image == b + (1 - lam) * delta, "Relative product failed")
    b, g = (1, 1, 0), (0, 1, 0)
    actual = dilate(-median(g), Fraction(1, 2), median(b))
    prescribed = median(Fraction(x - y, 2) for x, y in zip(b, g))
    require(actual == Fraction(1, 2) and prescribed == 0, "Median example failed")
    print("Scalar transport identities passed. Median example: actual 1/2, prescribed 0.")


def compare():
    try:
        import pymupdf
    except ImportError:
        raise ValueError("The optional --compare check needs PyMuPDF.") from None
    for filename, count in (("Generator-III.pdf", 10), ("Generator-III-ja.pdf", 16)):
        with pymupdf.open(ROOT / "paper" / filename) as expected, \
                pymupdf.open(ROOT / "dist" / filename) as actual:
            require(len(actual) == len(expected) == count, f"Page count: {filename}")
            for doc in (actual, expected):
                require(doc[0].search_for("Riku Tono"), f"Missing byline: {filename}")
            require(expected.metadata["author"] == "Riku Tono",
                    f"Missing author in published PDF properties: {filename}")
            for i, (p, q) in enumerate(zip(expected, actual), 1):
                require(p.rect == q.rect and
                        p.get_pixmap(dpi=144).samples == q.get_pixmap(dpi=144).samples,
                        f"Rendering changed: {filename}, page {i}. Check font and tool versions.")
            print(f"{filename}: {count} pages match at 144 dpi.")
    html = "Generator-III-ja.html"
    require((ROOT / "dist" / html).read_bytes() == (ROOT / "paper" / html).read_bytes(),
            "The offline HTML differs. Check the Pandoc version.")
    print("Offline HTML matches byte for byte.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true",
                        help="Compare dist/ with paper/ using PyMuPDF after a full build")
    args = parser.parse_args()
    try:
        verify_files()
        check_sources()
        check_examples()
        if args.compare:
            compare()
    except (ValueError, OSError) as error:
        sys.exit(f"Verification failed: {error}")
