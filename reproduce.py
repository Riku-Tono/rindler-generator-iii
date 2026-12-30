#!/usr/bin/env python3
"""Build Generator III from the source files beside this script (Python 3.10+)."""

import argparse
from html import unescape
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
STEM = "Generator-III"


def find_tool(name, *candidates):
    """An explicit environment override wins over all system locations."""
    override = os.environ.get(name)
    for candidate in [override] if override else candidates:
        binary = shutil.which(os.fspath(candidate))
        if binary:
            return str(Path(binary).absolute())
    raise RuntimeError(f"Cannot find {name}. Set {name} to its executable path.")


def browser():
    names = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
             "chrome", "msedge", "microsoft-edge"]
    if os.name == "nt":
        for key in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
            if key in os.environ:
                base = Path(os.environ[key])
                names.extend([base / "Google/Chrome/Application/chrome.exe",
                              base / "Microsoft/Edge/Application/msedge.exe"])
    if sys.platform == "darwin":
        for base in [Path("/Applications"), Path.home() / "Applications"]:
            for app in ("Google Chrome", "Chromium", "Microsoft Edge"):
                names.append(base / f"{app}.app/Contents/MacOS/{app}")
    return find_tool("CHROME", *names)


def run(*args, cwd=ROOT, timeout=300):
    """Run without a shell or new console. Report diagnostics on failure."""
    result = subprocess.run(
        [str(arg) for arg in args], cwd=cwd, capture_output=True,
        text=True, encoding="utf-8", errors="replace", timeout=timeout,
        creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
    )
    if result.returncode:
        raise RuntimeError(f"{Path(args[0]).name} exited with {result.returncode}\n"
                           f"{result.stdout}\n{result.stderr}")
    return result.stdout.strip()


def dependencies(target):
    tools = {}
    if target in ("all", "en"):
        tools["tectonic"] = find_tool("TECTONIC", "tectonic")
    if target != "en":
        tools["pandoc"] = find_tool("PANDOC", "pandoc")
        tools["node"] = find_tool("NODE", "node")
    for exe in tools.values():
        print(run(exe, "--version", timeout=30).splitlines()[0])
    if "node" in tools:
        version = run(tools["node"], "-p", 'require("./katex/katex.min.js").version',
                      cwd=BUILD)
        print("KaTeX", version, "(bundled)")
        if version != "0.16.22":
            raise RuntimeError("Restore the original build/katex directory.")
    if target in ("ja", "all"):
        tools["chrome"] = browser()
        print("Browser:", tools["chrome"])
    return tools


def verify_pdf(pdf, pages):
    if not pdf.exists() or not pdf.read_bytes().startswith(b"%PDF-"):
        raise RuntimeError(f"Missing or invalid {pdf.name}")
    pdfinfo = shutil.which("pdfinfo")
    if pdfinfo:
        details = run(pdfinfo, pdf)
        count = re.search(r"(?m)^Pages:\s*(\d+)", details)
        if count and int(count[1]) != pages:
            raise RuntimeError(f"Unexpected page count for {pdf.name}: "
                               f"{count[1]}, expected {pages}. Check fonts and tool versions.")
        if count:
            print(f"Verified {pdf.name}: {pages} pages")


def english(work, tools, offline):
    print("Typesetting the English paper...", flush=True)
    flags = ["--only-cached"] if offline else []
    run(tools["tectonic"], *flags, "--keep-logs", "--outdir", work,
        ROOT / (STEM + ".tex"), cwd=work, timeout=600)
    log = (work / (STEM + ".log")).read_text(encoding="utf-8", errors="replace")
    problems = [line for line in log.splitlines()
                if "Missing character:" in line or "undefined references" in line
                or "undefined citations" in line or "Overfull " in line]
    if problems:
        raise RuntimeError("\n".join(problems))
    pdf = work / (STEM + ".pdf")
    verify_pdf(pdf, 10)
    return [pdf]


def japanese(work, tools):
    print("Rendering the Japanese paper...", flush=True)
    run(tools["pandoc"], ROOT / (STEM + "-ja.md"),
        "-f", "markdown+tex_math_dollars-smart+raw_html", "-t", "html5",
        "--mathjax", "--wrap=none", "-o", "source.html", cwd=work)
    print(run(tools["node"], BUILD / "layout.cjs", cwd=work), flush=True)
    html = work / (STEM + "-ja.html")
    if "chrome" not in tools:
        return [html]

    # The temporary profile never touches an existing browser session.
    pdf = work / (STEM + "-ja.pdf")
    run(tools["chrome"], "--headless=new", "--no-first-run", "--no-default-browser-check",
        "--user-data-dir=" + str(work / "profile"), "--disable-background-networking",
        "--disable-extensions", "--disable-gpu", "--no-pdf-header-footer",
        "--run-all-compositor-stages-before-draw", "--virtual-time-budget=3500",
        "--print-to-pdf=" + str(pdf), (work / "print.html").as_uri(), cwd=work)
    # Chromium prints the byline but omits the HTML author from PDF properties.
    try:
        import pymupdf
    except ImportError:
        print("Install PyMuPDF to include the Japanese PDF Author property.")
    else:
        meta = re.search(r'<meta name="author" content="([^"]+)">', html.read_text(encoding="utf-8"))
        if not meta:
            raise RuntimeError("Missing HTML author")
        with pymupdf.open(pdf) as doc:
            doc.set_metadata({**doc.metadata, "author": unescape(meta[1])})
            doc.saveIncr()
    verify_pdf(pdf, 16)
    return [html, pdf]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--target", choices=("all", "en", "ja", "html"), default="all",
                     help="all (default), English PDF, Japanese HTML and PDF, or HTML only")
    cli.add_argument("--check", action="store_true",
                     help="Locate the tools for this target without building.")
    cli.add_argument("--offline", action="store_true",
                     help="Tell Tectonic to use only its existing cache.")
    args = cli.parse_args()
    tools = dependencies(args.target)
    if args.check:
        return
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dist, prefix=".work-", ignore_cleanup_errors=True) as temp:
        work = Path(temp).resolve()
        if work.parent != dist.resolve() or not work.name.startswith(".work-"):
            raise RuntimeError("Unexpected build directory")
        products = []
        if args.target in ("all", "en"):
            products.extend(english(work, tools, args.offline))
        if args.target != "en":
            products.extend(japanese(work, tools))
        for source in products:
            target = dist / source.name
            source.replace(target)
            print("Wrote", target)


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10 or later is required.")
    try:
        main()
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as exc:
        sys.exit(f"Build failed: {exc}")
