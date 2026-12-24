#!/usr/bin/env python3
"""Verify 70 <= g(12) <= 80 for Erdos #1086, given the published g(11)=60.

Upper bound is a counting argument (checked arithmetically here; proof in
README). Lower bound: exact count on the 4x3 integer grid.
Standard library only. Exit 0 and PASS iff every check holds.
"""
from collections import Counter
from itertools import combinations

def area2_counts(points):
    """Counter of doubled areas |det| > 0 over all triples (exact integers)."""
    c = Counter()
    for (x1, y1), (x2, y2), (x3, y3) in combinations(points, 3):
        d = abs((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1))
        if d > 0:
            c[d] += 1
    return c

def main():
    ok = True
    # --- Upper bound arithmetic: 9*T <= 12*g(11) = 720  =>  T <= 80 ---
    g11 = 60  # published 2026-12-24 (Lean, verified by the site); input, not reproved
    assert 9 * 80 == 12 * g11 == 720
    assert 9 * 81 > 12 * g11
    print("upper: 9*T <= 12*60 = 720, so T <= 80 (T=81 would give 729 > 720)")

    # --- Lower bound: 4x3 grid, doubled area 2 (area 1) ---
    grid = [(x, y) for y in range(3) for x in range(4)]
    assert len(grid) == 12 and len(set(grid)) == 12
    counts = area2_counts(grid)
    print("grid doubled-area counts:", dict(sorted(counts.items())))
    assert counts[2] == 70, counts[2]
    assert max(counts.values()) == 70
    print("lower: 70 triangles of area 1 on the 4x3 grid, so g(12) >= 70")

    # --- Consistency: every 11-subset has <= 60 of area 1, and the
    #     double count 9*70 = sum over 11-subsets holds exactly ---
    subset_counts = []
    for omit in range(12):
        sub = grid[:omit] + grid[omit + 1:]
        subset_counts.append(area2_counts(sub)[2])
    print("11-subset area-1 counts:", subset_counts)
    assert all(s <= g11 for s in subset_counts)
    assert sum(subset_counts) == 9 * 70
    print("double count: sum of 11-subset counts =", sum(subset_counts), "= 9*70")

    # --- Positive control: unit square has exactly 4 triangles of area 1/2 ---
    square = [(0, 0), (1, 0), (0, 1), (1, 1)]
    assert area2_counts(square) == Counter({1: 4})
    # --- Sensitivity: moving one grid point destroys the count 70 ---
    moved = grid[:-1] + [(10, 10)]
    assert area2_counts(moved)[2] != 70
    print("controls: unit square = 4; perturbed grid != 70")

    print("PASS: 70 <= g(12) <= 80 (upper bound conditional on published g(11)=60)")

if __name__ == "__main__":
    main()
