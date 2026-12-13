"""Check the public AG(7,3) review export. Uses the Python standard library."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from fractions import Fraction
from itertools import combinations
from math import ceil
from pathlib import Path

HERE = Path(__file__).resolve().parent
FINAL = HERE / "final"
CAMPAIGN = "research_2026-12-11-exact-goal"
CHECKS = ("consistent61_review", "high_anchor61_review")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_checked(base, name, digest):
    path = (base / name).resolve()
    path.relative_to(base)
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == digest, f"SHA-256 mismatch in {name}")
    return data


def evidence(record):
    base = HERE.parent
    manifest = json.loads(read_checked(base, "EVIDENCE.json", record["evidence_manifest_sha256"]))
    workspace = (base / "workspace").resolve()
    for name, entry in manifest.items():
        read_checked(workspace, name, entry["sha256"])
    registry = json.loads(read_checked(workspace, CAMPAIGN + "/THIRTY_FIRST_REGISTRY.json",
                                      record["registry_sha256"]))
    claim, = [r for r in registry["registered"] if r["id"] == record["claim"]]
    require(claim["status"] == "internally verified" and registry["global_interval"] == [236, 268],
            "unexpected claim status or interval")
    entries = claim["evidence"]
    require(len(entries) == record["registered_inputs"] == 1422, "unexpected evidence count")
    normalized = 0
    for name, digest in entries.items():
        key = (workspace / CAMPAIGN / name).resolve().relative_to(workspace).as_posix()
        item = manifest[key]
        require(item["kind"] == "upper268" and item["source_sha256"] == digest, name)
        normalized += int(item["sha256"] != digest)
    require(sum(e["kind"] == "upper268" for e in manifest.values()) == len(entries),
            "unexpected registered files")
    for name, digest in record["source_documents"].items():
        require(entries[name] == digest, name)
    for name, digest in record["files"].items():
        if name.startswith("final/"):
            require(entries["next269/" + name[6:]] == digest, name)
    require(entries["../cap_n7_edel_236.json"] == record["files"]["cap_n7_edel_236.json"],
            "witness hash disagreement")
    print(f"Archive: {len(manifest)} files checked, {len(entries)} registered, "
          f"{normalized} registered files with normalized paths.")


def check_points():
    rows = json.loads((HERE / "cap_n7_edel_236.json").read_bytes())
    require(len(rows) == 236 and all(len(p) == 7 and all(type(x) is int and 0 <= x < 3
                                                        for x in p) for p in rows), "point format")
    points = set(map(tuple, rows))
    require(len(points) == 236, "duplicate point")
    for a, b in combinations(points, 2):
        require(tuple((-x-y) % 3 for x, y in zip(a, b)) not in points, "collinear triple")
    print("Witness: 236 distinct points, all 27,730 unordered pairs checked.")


def final_counts(lower, upper):
    require(lower.strip().endswith("PASS ordered 283310226 trials 323422875 extrema 54"),
            "lower scan missing coverage")
    pairs = re.findall(r"^maximum (\d+) ceiling (-?\d+/\d+) direct ", lower, re.M)
    require([k for k, _ in pairs] == ["0", "1"], "missing lower steps")
    floors = [ceil(-Fraction(value)) for _, value in pairs]
    require(floors == [21, 34], "unexpected lower bounds")
    require(upper.strip().endswith("FULL PASS 4"), "upper scan incomplete")
    counts = [tuple(map(int, row)) for row in
              re.findall(r"^tally (\d+) (\d+) (\d+) (\d+)$", upper, re.M)]
    require(len(counts) == 6 and counts[:3] == counts[3:] and
            [r[0] for r in counts[:3]] == [0, 1, 2] and
            sum(sum(r[1:]) for r in counts[:3]) == 9953808, "upper scan missing coverage")
    steps = [tuple(map(int, row)) for row in
             re.findall(r"^bound (\d+) (\d+) to \d+ raw (\d+) ", upper, re.M)]
    require(steps == [(0, 40, 34), (1, 35, 12), (0, 34, 29), (1, 12, 11)],
            "unexpected upper bounds or prerequisites")
    require(all(floors[-1] > r[-1] for r in steps[-2:]), "no final contradiction")
    print("Last case: L >= 34 and L <= 29 (vacant) or L <= 11 (occupied).")


def replay(stem):
    print("Replaying", stem, flush=True)
    run = subprocess.run([sys.executable, "-B", stem + ".py"], cwd=FINAL,
                         stdout=subprocess.PIPE, text=True, check=True)
    return run.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true", help="check the expanded release ZIP")
    parser.add_argument("--replay-final", action="store_true", help="run both final C++17 scans")
    args = parser.parse_args()
    record = json.loads((HERE / "RECORD.json").read_bytes())
    require(record["interval"] == [236, 268] and record["claim"] == "AG7-GLOBAL-UPPER268",
            "unexpected record")
    for name, digest in record["files"].items():
        read_checked(HERE, name, digest)
    if args.evidence:
        evidence(record)
    check_points()
    print("Reading recorded outputs.")
    final_counts(*[(FINAL / (name + "_run.log")).read_text() for name in CHECKS])
    if args.replay_final:
        require(__debug__ and not sys.flags.optimize, "run Python without -O")
        final_counts(*(replay(name) for name in CHECKS))
        print("Both final scans reproduced the recorded thresholds.")
    print("Upstream classifications and earlier case exclusions remain inputs to these checks.")


if __name__ == "__main__":
    main()
