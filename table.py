#!/usr/bin/env python3
"""Lower bounds on the order of an (m,n;8)-graph, for m = 3..7, m < n <= 4m+2.
Only pairs for which a generalized quadrangle of order (m-1,n-1) is excluded by the Feit-Higman
divisibility condition or by Higman's inequality. Old = the best of Corollary 6 of arXiv:2310.12137 and
Lemmas 2.4 and 2.5 of Filipovski, Ramos-Rivera, Jajcay (2019). Only improved rows are printed."""
from math import gcd
from spectral import survives

def no_gq(s, t):
    return s*t*(s+1)*(t+1) % (s+t) != 0 or t > s*s

def frj_excluded(m, n):
    # Lemmas 2.4 and 2.5 (girth 8): total excess 3 (n = 2m) or 4 (n = 3m) needs 8 | (edges)*(8-cycles through an edge)
    j = n//m
    if n != j*m or j not in (2, 3): return False
    q = ((m-1)*(n-1))**2
    edges, rem = divmod(j*m*(q+j*m-j-2), j*m-j-1); assert rem == 0
    return edges*(q-j*(m-1)) % 8 != 0

def excluded(m, n, e):
    s, t = m-1, n-1
    if e < m: return e*(m+n) < 2*m*(n-m+1)                     # Theorem A
    if e == m and t > 3*s: return not survives(s, t)[0]        # Theorem B
    return (m, n, e) == (3, 7, 3)                              # Corollary 2, case n = 7

print(' m  n | Moore |  old | new   (new excess in points)')
for m in range(3, 8):
    for n in range(m+1, 4*m+3):
        if not no_gq(m-1, n-1): continue
        step = m//gcd(m, n); e = step
        while excluded(m, n, e): e += step
        order = lambda x: (m*((m-1)*(n-1)+1)+x)*(m+n)//m
        old = 2*step if frj_excluded(m, n) else step
        if e > old: print('%2d %2d | %5d | %4d | %4d  (%d)' % (m, n, order(0), order(old), order(e), e))
