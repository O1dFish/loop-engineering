"""Rehearse a local install using a disposable home. No network or client calls."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

BASE = Path(__file__).resolve().parents[1]
TOOL = BASE / "tools" / "install_skill.py"


def run():
    with tempfile.TemporaryDirectory(prefix="loop-demo-") as tmp:
        home = Path(tmp).resolve()
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home),
                   CODEX_HOME=str(home / "client"), TEMP=str(home), TMP=str(home))
        root = home / "skills"
        for extra, expected in (([], "INSTALLED"), ([], "UNCHANGED"), (["--check"], "MATCH")):
            result = subprocess.run(
                [sys.executable, "-I", "-B", "-S", "-X", "utf8", str(TOOL),
                 "--root", str(root), *extra],
                env=env, cwd=home, capture_output=True, text=True, encoding="utf-8"
            )
            if result.returncode or not result.stdout.startswith(expected):
                raise SystemExit(result.stderr or result.stdout or "missing output")
            print(result.stdout.strip())
        print("Local files only. No client discovery, model dispatch or backend verified.")


if __name__ == "__main__":
    run()
