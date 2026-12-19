#!/usr/bin/env python3
import re
import subprocess
import sys
import tempfile
from pathlib import Path

SPAN = re.compile(r"`([^`\s]+)`")
EXT = re.compile(r"\.[a-z0-9]{1,6}$")


def listed_paths(text):
    out = set()
    for raw in SPAN.findall(text):
        if "://" in raw or raw[0] in "-@$<~":
            continue
        token = re.sub(r":\d+(-\d+)?$", "", raw)
        if "/" in token or EXT.search(token):
            out.add(token)
    return sorted(out)


def top_level_dirs(root):
    try:
        out = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
        names = {p.split("/", 1)[0] for p in out.split("\0") if "/" in p}
    except (OSError, subprocess.CalledProcessError):
        names = {p.name for p in root.iterdir() if p.is_dir()}
    return sorted(n for n in names if not n.startswith(".") and (root / n).exists())


def exists(root, token):
    token = token.rstrip("/")
    return any(True for _ in root.glob(token)) if "*" in token else (root / token).exists()


def check_codemap(root):
    root = Path(root).resolve()
    codemap = root / "CODEMAP.md"
    if not codemap.is_file():
        return ["CODEMAP.md missing"]
    text = codemap.read_text(encoding="utf-8")
    problems = [f"listed path does not exist: {p}" for p in listed_paths(text) if not exists(root, p)]
    problems += [f"top-level dir not in CODEMAP.md: {d}/" for d in top_level_dirs(root) if f"`{d}/`" not in text]
    return problems


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "src").mkdir()
        (root / "docs").mkdir()
        (root / "src" / "a.py").write_text("")
        (root / "docs" / "x.md").write_text("")
        (root / "CODEMAP.md").write_text("`src/` `src/a.py:3` `npm test` `https://x.y/z` `src/*.py` `window.piApp`\n")
        assert check_codemap(root) == ["top-level dir not in CODEMAP.md: docs/"], check_codemap(root)
        (root / "CODEMAP.md").write_text("`src/` `docs/` `src/gone.py` `docs/*.txt`\n")
        assert check_codemap(root) == ["listed path does not exist: docs/*.txt", "listed path does not exist: src/gone.py"], check_codemap(root)
    print("check_codemap self-test: ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        sys.exit(0)
    here = Path(__file__).resolve().parent
    default = subprocess.run(["git", "-C", str(here), "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() or here.parent
    found = check_codemap(sys.argv[1] if len(sys.argv) > 1 else default)
    for p in found:
        print(f"CODEMAP: {p}")
    print(f"CODEMAP check: {'FAIL' if found else 'ok'} ({len(found)} problem(s))")
    sys.exit(1 if found else 0)
