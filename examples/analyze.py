#!/usr/bin/env python3
"""Minimal zero-dependency summary of the Will It Stop? simulation dataset.

Source: https://willitstop.com/data/
Notice: Simulated by the Will It Stop? physics engine; no round was fired; not a test, a rating or advice.
"""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MATRIX_CSV = ROOT / "data" / "will-it-stop-matrix.csv"
SPEEDS_CSV = ROOT / "data" / "will-it-stop-speeds.csv"


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    matrix = load_csv(MATRIX_CSV)
    speeds = load_csv(SPEEDS_CSV)

    commit = matrix[0]["engine_commit"]
    print(f"Will It Stop? dataset summary (engine: {commit})")
    print(f"Barrier rows: {len(matrix)} | Factory velocity rows: {len(speeds)}\n")

    print("1. Water bottle paradox (1.5 L bottles needed to stop 9 in 10 takes, simulated):")
    water_rows = [r for r in matrix if r["object"] == "bottle_15"]
    water_rows.sort(key=lambda r: int(r["muzzle_velocity_fps"]), reverse=True)
    for r in water_rows:
        print(
            f"   {r['round_name']:22s} | muzzle {int(r['muzzle_velocity_fps']):>4d} ft/s "
            f"| 9/10 stop: {r['objects_to_stop_9_in_10']:>2s} bottles (mode: {r['most_often_stops_in_object']})"
        )

    print("\n2. Single-object stops against 9mm pistol (124 gr FMJ, 1,000 simulated takes):")
    nine_rows = [r for r in matrix if r["round"] == "9x19_fmj"]
    nine_rows.sort(key=lambda r: float(r["one_object_stops_share"]), reverse=True)
    for r in nine_rows:
        pct = float(r["one_object_stops_share"]) * 100
        n90 = r["objects_to_stop_9_in_10"] or f"[{r['count_note']}]"
        print(f"   {r['object_name']:26s} | 1 stops: {pct:5.1f}% | 9/10 count: {n90}")

    print("\n3. Top 5 fastest factory loads (sourced from manufacturer tables):")
    fastest = [r for r in speeds if r["group"] == "fastest"][:5]
    for r in fastest:
        print(
            f"   {r['cartridge']:20s} | {r['muzzle_fps']:>4s} ft/s ({r['muzzle_mph']} mph, Mach {r['mach_59f']}) "
            f"| {r['load']}"
        )


if __name__ == "__main__":
    main()
