#!/usr/bin/env python3
"""Copy the constitution template into a project.

    python install.py [target] [--from-github]

Copies every file under template/ into the target folder (default: the
current folder). A file that already exists in the target is never
overwritten; the script reports whether it still matches the template.

The template is read from the template/ folder beside this script. With
--from-github, or when there is no such folder (the script was piped to
python from a URL), the latest pushed version is fetched with git instead.

Keep this file ASCII: Windows PowerShell 5.1 mangles anything else when the
script is piped to python.
"""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_URL = "https://github.com/mwaugh0328/mikeW-constitution.git"


def local_template():
    """The template/ folder beside this script, or None when run from a pipe."""
    script = globals().get("__file__")
    if not script or not os.path.isfile(script):
        return None
    folder = Path(script).resolve().parent / "template"
    return folder if folder.is_dir() else None


def fetch(repo_url, into):
    """Shallow-clone repo_url into the folder `into`; return its template/."""
    try:
        done = subprocess.run(
            ["git", "clone", "--depth", "1", "--quiet", repo_url, str(into)]
        )
    except FileNotFoundError:
        sys.exit("git is not installed or not on the PATH.")
    if done.returncode != 0:
        sys.exit("Could not fetch %s (git exited with %d)." % (repo_url, done.returncode))
    folder = Path(into) / "template"
    if not folder.is_dir():
        sys.exit("%s has no template/ folder." % repo_url)
    return folder


def same_text(a, b):
    """True when two files match, ignoring Windows versus Unix line endings."""
    return a.read_bytes().replace(b"\r\n", b"\n") == b.read_bytes().replace(b"\r\n", b"\n")


def install(template, target):
    """Copy template/ into target without overwriting; return the paths created."""
    created = []
    for src in sorted(p for p in template.rglob("*") if p.is_file()):
        rel = src.relative_to(template)
        dst = target / rel
        if dst.exists():
            note = "same as the template" if same_text(src, dst) else "DIFFERS from the template"
            print("  kept     %s  (already there, %s)" % (rel.as_posix(), note))
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(src.read_bytes())
        created.append(rel)
        print("  created  %s" % rel.as_posix())
    return created


def main():
    parser = argparse.ArgumentParser(
        description="Copy the constitution template into a project. "
        "Existing files are never overwritten."
    )
    parser.add_argument(
        "target", nargs="?", default=".",
        help="project folder (default: the current folder)",
    )
    parser.add_argument(
        "--from-github", action="store_true",
        help="fetch the latest pushed template instead of using the local copy",
    )
    parser.add_argument(
        "--repo", metavar="URL",
        help="git URL to fetch from (default: %s); implies --from-github" % REPO_URL,
    )
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.is_dir():
        sys.exit("Target folder does not exist: %s" % target)

    template = None if (args.from_github or args.repo) else local_template()
    if template is not None and target == template.parent:
        sys.exit(
            "The target is the template repository itself. Run this from the "
            "new project's folder, or pass that folder as the argument."
        )

    with tempfile.TemporaryDirectory() as tmp:
        if template is None:
            source = args.repo or REPO_URL
            template = fetch(source, Path(tmp) / "repo")
        else:
            source = str(template)
        print("From: %s" % source)
        print("Into: %s" % target)
        print()
        created = install(template, target)

    print()
    agents = target / "AGENTS.md"
    if Path("AGENTS.md") in created:
        todos = agents.read_text(encoding="utf-8").count("TODO:")
        print("Next: fill in the %d TODO items in AGENTS.md." % todos)
    elif not created:
        print("Nothing to do: every template file is already in the target.")


if __name__ == "__main__":
    main()
