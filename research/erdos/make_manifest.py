#!/usr/bin/env python3
"""Write research/data/MANIFEST.json: provenance for every saved computation.

For each output file in research/data and research/review/data it records the
SHA-256 and size, the command that produces it, the generating script and that
script's SHA-256, and the runtime and environment the output itself reports
(where it reports them). It also records the git commit, whether the working
tree is dirty, the Python, SymPy and NumPy versions, and the machine
architecture of the run that writes the manifest.

None of the computations uses randomness, so no seeds are needed.

Run from the repository root: .venv/bin/python research/erdos/make_manifest.py
"""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# output file -> (generating script, exact command, run from the repository root)
COMMANDS = {
    "research/data/erdos_shift_criterion_1e8.json":
        ("research/erdos/erdos_shift_criterion.py",
         "python3 research/erdos/erdos_shift_criterion.py --limit 100000000 --smax 60"),
    "research/data/erdos_shift_theorems_check_1e8.json":
        ("research/erdos/erdos_shift_theorems_check.py",
         "python3 research/erdos/erdos_shift_theorems_check.py --limit 100000000"),
    "research/data/erdos_shift2_check_1e8.json":
        ("research/erdos/erdos_shift2_check.py",
         "python3 research/erdos/erdos_shift2_check.py --limit 100000000 --brute 1000000"),
    "research/data/erdos_density_counts_1e8.json":
        ("research/erdos/erdos_density_counts.py",
         "python3 research/erdos/erdos_density_counts.py --limit 100000000"),
    "research/data/erdos_safe_prime_check_3e7.json":
        ("research/erdos/erdos_safe_prime_check.py",
         "python3 research/erdos/erdos_safe_prime_check.py --limit 30000000 --smax 30"),
    "research/data/erdos_residual_form_check_1e7.json":
        ("research/erdos/erdos_residual_form_check.py",
         "python3 research/erdos/erdos_residual_form_check.py --limit 10000000"),
    "research/data/erdos_joint_failures_1e8.json":
        ("research/erdos/erdos_joint_failures.py",
         "python3 research/erdos/erdos_joint_failures.py --limit 100000000"),
    "research/data/erdos_pair_failures_1e8.json":
        ("research/erdos/erdos_joint_failures.py",
         "python3 research/erdos/erdos_joint_failures.py --limit 100000000 --shifts 1,2,3,4,5,6,7,8,9,10 --max-set-size 2"),
    "research/data/erdos_triple_failures_123_1e8.json":
        ("research/erdos/erdos_joint_failures.py",
         "python3 research/erdos/erdos_joint_failures.py --limit 100000000 --shifts 1,2,3 --max-set-size 3"),
    "research/data/erdos_shift_cover_search_1e8.json":
        ("research/erdos/erdos_shift_cover_search.py",
         "python3 research/erdos/erdos_shift_cover_search.py --limit 100000000 --max-shift 20 --max-set-size 4"),
    "research/data/erdos_singular_series_1e8.json":
        ("research/erdos/erdos_singular_series.py",
         "python3 research/erdos/erdos_singular_series.py --limit 100000000 --euler-cutoff 10000000 --out research/data/erdos_singular_series_1e8.json"),
    "research/data/erdos_shift_character_law_1e8.json":
        ("research/erdos/erdos_shift_character_law.py",
         "python3 research/erdos/erdos_shift_character_law.py --limit 100000000 --pair-data research/review/data/pair_obstructions_15_1e8.json --out research/data/erdos_shift_character_law_1e8.json"),
    "research/review/data/check_theorem6_independent_1e8.json":
        ("research/review/check_theorem6_independent.py",
         "python3 -B research/review/check_theorem6_independent.py --limit 100000000 --mech-limit 10000000 --ell-max 1000 --json research/review/data/check_theorem6_independent_1e8.json"),
    "research/review/data/check_sharpness_singular_series_independent_1e8.json":
        ("research/review/check_sharpness_singular_series_independent.py",
         "python3 -B research/review/check_sharpness_singular_series_independent.py --limit 100000000 --out research/review/data/check_sharpness_singular_series_independent_1e8.json"),
    "research/review/data/check_kneser_shift_1e6.json":
        ("research/review/check_kneser_shift.py",
         "python3 research/review/check_kneser_shift.py --limit 1000000 --smax 20"),
    "research/review/data/check_theorems_independent_1e8.json":
        ("research/review/check_theorems_independent.py",
         "see research/review/review_theorems_1_2.md"),
    "research/review/data/check_theorems_independent_5e8.json":
        ("research/review/check_theorems_independent.py",
         "see research/review/review_theorems_1_2.md"),
    "research/review/data/check_shift2_density_independent_1e8.json":
        ("research/review/check_shift2_density_independent.py",
         "see research/review/review_theorem3_lemma3_theorem4.md"),
    "research/review/data/check_theorem5_independent_3e7.json":
        ("research/review/check_theorem5_independent.py",
         "see research/review/review_theorem3_lemma3_theorem4.md"),
    "research/review/data/check_theorem5_independent_1e8.json":
        ("research/review/check_theorem5_independent.py",
         "see research/review/review_theorem3_lemma3_theorem4.md"),
    "research/review/data/ratio_quotient_failures_1e6.json":
        ("research/review/classify_ratio_quotient_failures.py",
         "python3 research/review/classify_ratio_quotient_failures.py --limit 1000000 --smax 20"),
    "research/review/data/pair_obstructions_15_1e6.json":
        ("research/review/classify_pair_obstructions_15.py",
         "python3 research/review/classify_pair_obstructions_15.py --limit 1000000"),
    "research/review/data/pair_obstructions_15_1e7.json":
        ("research/review/classify_pair_obstructions_15.py",
         "python3 research/review/classify_pair_obstructions_15.py --limit 10000000"),
    "research/review/data/pair_obstructions_15_1e8.json":
        ("research/review/classify_pair_obstructions_15.py",
         "python3 research/review/classify_pair_obstructions_15.py --limit 100000000"),
    "research/review/data/triple_obstructions_157_1e7.json":
        ("research/review/classify_triple_obstructions_157.py",
         "python3 research/review/classify_triple_obstructions_157.py --input research/review/data/pair_obstructions_15_1e7.json"),
    "research/review/data/triple_obstructions_157_1e8.json":
        ("research/review/classify_triple_obstructions_157.py",
         "python3 research/review/classify_triple_obstructions_157.py --input research/review/data/pair_obstructions_15_1e8.json"),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args: str) -> str:
    try:
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True,
                              text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unavailable"


def version(module: str) -> str:
    try:
        return __import__(module).__version__
    except ImportError:
        return "not installed"


def reported(data: dict) -> dict:
    keys = ("runtime_seconds", "python", "sympy", "platform", "limit", "command")
    found = {k: data[k] for k in keys if isinstance(data, dict) and k in data}
    for k, v in (data.items() if isinstance(data, dict) else []):
        if isinstance(v, dict):
            for kk in keys:
                if kk in v and kk not in found:
                    found[kk] = v[kk]
    return found


def main() -> None:
    outputs = sorted(p for d in ("research/data", "research/review/data")
                     for p in (ROOT / d).glob("*.json") if p.name != "MANIFEST.json")
    entries = []
    for out in outputs:
        rel = out.relative_to(ROOT).as_posix()
        script, command = COMMANDS.get(rel, (None, "unknown: not listed in make_manifest.py"))
        entry = {"output": rel, "sha256": sha256(out), "bytes": out.stat().st_size,
                 "command": command}
        if script and (ROOT / script).exists():
            entry["script"] = script
            entry["script_sha256"] = sha256(ROOT / script)
        try:
            entry["reported_by_output"] = reported(json.loads(out.read_text()))
        except json.JSONDecodeError:
            entry["reported_by_output"] = "not JSON"
        entries.append(entry)
    dirty = git("status", "--porcelain")
    manifest = {
        "note": ("Hashes identify the exact files. 'reported_by_output' is what the output "
                 "itself recorded when it was produced; the environment block below is the "
                 "machine that wrote this manifest. Outputs written before 2026-12-13 do not "
                 "all record their environment; rerun the command to regenerate them."),
        "git_commit": git("rev-parse", "HEAD"),
        "git_working_tree_dirty": bool(dirty) if dirty != "unavailable" else "unavailable",
        "environment": {
            "python": sys.version.split()[0],
            "sympy": version("sympy"),
            "numpy": version("numpy"),
            "mpmath": version("mpmath"),
            "machine": platform.machine(),
            "platform": platform.platform(),
            "requirements_txt": [ln.split("#")[0].strip() for ln in (ROOT / "requirements.txt").read_text().splitlines() if ln.split("#")[0].strip()],
        },
        "randomness": "none; no computation uses random numbers",
        "outputs": entries,
    }
    target = ROOT / "research/data/MANIFEST.json"
    target.write_text(json.dumps(manifest, indent=1) + "\n")
    print(f"wrote {target.relative_to(ROOT)} with {len(entries)} outputs")


if __name__ == "__main__":
    main()
