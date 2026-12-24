# Erdős #1086 — 70 ≤ g(12) ≤ 80

`g(n)` is the maximum, over sets of `n` points in the plane and areas
`a > 0`, of the number of triangles of area `a` spanned by the set.

## Claim

**70 ≤ g(12) ≤ 80**, improving the previously published upper bound
g(12) ≤ 85 (submission ggcd2g, 23 Dec 2026, derived from g(11) ≤ 64).

## Proof

*Upper bound.* This uses as input the value **g(11) = 60**, published
24 Dec 2026 on erdosproblemaday.com/problem/1086 (Lean proof by Iban
Ameztoy, built and checked by the site; example by Max Marquardt). We do
not reprove g(11) = 60 here.

Let `P` be any 12 points and `T` the number of triangles of some fixed
area `a > 0` spanned by `P`. Count pairs `(Δ, S)` where `Δ` is one of
these `T` triangles and `S` is an 11-subset of `P` containing `Δ`. Each
triangle lies in exactly 9 of the twelve 11-subsets (delete any one of
the 9 points outside the triangle), so the count is `9T`. Each
11-subset spans at most `g(11) = 60` triangles of area `a`, so the count
is at most `12 · 60 = 720`. Hence `9T ≤ 720` and `T ≤ 80`. Since `P`
and `a` were arbitrary, `g(12) ≤ 80`. ∎

*Lower bound.* The 4×3 integer grid `{(x, y) : 0 ≤ x ≤ 3, 0 ≤ y ≤ 2}`
spans exactly 70 triangles of area 1 (doubled area 2), counted exactly
by `verify_g12.py`. Hence `g(12) ≥ 70`. ∎

## Verification

```
python3 verify_g12.py
```

Standard library only, exact integer arithmetic, runs in well under a
second. It checks the upper-bound arithmetic, counts all doubled areas
on the grid (70 at doubled area 2, the maximum), verifies the double
count `Σ 11-subset counts = 9 · 70` with each 11-subset ≤ 60, and runs a
positive control (unit square) and a sensitivity check.

## Scope

This is one small value range for `g`; it says nothing about the growth
of `g(n)`, and the upper bound is conditional on the published
g(11) = 60. No claim of absolute bibliographic novelty: the bound 80 was
not located in the attempts on erdosproblemaday.com/problem/1086 or in
web search on 24 Dec 2026; the best previously published bound found
there was g(12) ≤ 85 (ggcd2g).
