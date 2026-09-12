#!/usr/bin/env python3
"""Regenerate manuscript figures and representative construction outputs."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def run(command: list[str], log: Path | None = None) -> None:
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    env["PYTHONPATH"] = str(ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")
    result = subprocess.run(command, cwd=ROOT, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if log:
        log.write_text(result.stdout)
    if result.returncode:
        raise SystemExit(result.stdout)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path,
                        default=ROOT.parent / "mapper_evaluation_reproduced")
    parser.add_argument("--skip-construction-replay", action="store_true")
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)

    run([sys.executable, "-B", "code/figures/generate_manuscript_figures.py",
         "--output-dir", str(out / "figures")])
    run([sys.executable, "-B", "code/figures/generate_derived.py",
         "--output-dir", str(out)])

    if not args.skip_construction_replay:
        try:
            import sklearn  # noqa: F401
            run([sys.executable, "-B", "code/reproduction/replay_core_constructions.py",
                 "--output", str(out / "CORE_CONSTRUCTION_REPLAY.json")],
                out / "CORE_CONSTRUCTION_REPLAY.log")
        except ImportError:
            (out / "CORE_CONSTRUCTION_REPLAY.log").write_text(
                "SKIPPED: scikit-learn not installed in current environment. Core construction replay skipped.\n"
            )

    files = sorted(path for path in out.rglob("*") if path.is_file())
    report = {
        "scope": "manuscript-derived figures plus representative core construction replay",
        "files": {path.relative_to(out).as_posix(): sha256(path) for path in files},
    }
    (out / "REGENERATION_REPORT.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"regenerated {len(files)} outputs in {out}")


if __name__ == "__main__":
    main()
