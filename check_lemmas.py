#!/usr/bin/env python3
"""Exact check of Facts 1-2, Lemmas A, B, C and identity (*) of PROOF.md on explicit examples.
Usage: python3 check_lemmas.py examples/*.txt   (one line of the geometry per row, points = integers)
Expected: one 'OK' row per file."""
import sys, itertools
from fractions import Fraction

def check(fn):
    lines = [tuple(sorted(map(int, l.split()))) for l in open(fn) if l.strip()]
    pts = sorted({p for L in lines for p in L}); v = len(pts); m = len(lines[0])
    assert all(len(set(L)) == m == len(L) for L in lines)
    thru = {p: [i for i, L in enumerate(lines) if p in L] for p in pts}
    n = len(thru[pts[0]]); assert all(len(thru[p]) == n for p in pts)       # (R)
    s, t = m-1, n-1
    adj = {p: set() for p in pts}
    for L in lines:
        for p, q in itertools.combinations(L, 2):
            assert q not in adj[p]                                          # (L)
            adj[p].add(q); adj[q].add(p)
    for p in pts:
        for q in adj[p]:
            for r in adj[p] & adj[q]:
                assert any(q in lines[i] and r in lines[i] for i in thru[p])  # (T)
    e = v-(s+1)*(s*t+1); f = Fraction(e*(t+1), s+1)
    far = [{p for p in pts if p not in L and not adj[p] & set(L)} for L in lines]
    phi = {p: [i for i in range(len(lines)) if p in far[i]] for p in pts}
    assert all(len(x) == e for x in far) and all(len(phi[p]) == f for p in pts)   # Fact 1
    F = {(p, q): sum(1 for i in phi[p] if q in lines[i]) for p in pts for q in pts}
    for p in pts:
        for q in pts:
            mu = len(adj[p] & adj[q])
            if p != q and q not in adj[p]:
                assert F[p, q] == F[q, p] == t+1-mu                         # Fact 2
                assert mu == 0 or F[p, q] <= e                              # Lemma B, consequence
            else:
                assert F[p, q] == 0
            a2 = mu if p != q else len(adj[p])
            assert F[p, q] == (t+1)+((s-1)*(t+1) if p == q else 0)-(t+2-s)*(q in adj[p])-a2   # (*)
    nC = 0
    for i, L in enumerate(lines):
        for z in far[i]:
            w = len(adj[z] & far[i])
            assert sum(F[z, a] for a in L) == t+1+w                         # Lemma A
            assert sum(1 for j in phi[z] if j != i and set(lines[j]) & set(L)) == t-s+w
    for q in pts:
        for i, j in itertools.combinations(thru[q], 2):
            S = sum(F[a, b] for a in lines[i] if a != q for b in lines[j] if b != q)
            assert len(far[i] & far[j]) == e-S                              # Lemma B
            for z in far[i] & far[j]:
                both = [h for h in phi[z] if h not in (i, j) and set(lines[h]) & set(lines[i]) and set(lines[h]) & set(lines[j])]
                assert all(q in lines[h] for h in both) and len(both) == F[z, q]-2   # Lemma C
                nC += 1
    print('OK %s: m=%d n=%d v=%d e=%d f=%s, Lemma C instances: %d' % (fn, m, n, v, e, f, nC))

for fn in sys.argv[1:]:
    check(fn)
