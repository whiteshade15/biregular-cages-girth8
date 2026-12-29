#!/usr/bin/env python3
"""Theorem B: for m = 3..12, the complete list of n >= 3m-1 for which excess e = m is not excluded.
Complete because s+t+1 must divide (s-1)s(s+1)(s+2), which bounds t."""
from fractions import Fraction as Fr

def survives(s, t):
    v = (s+1)*(s*t+2); k = s*(t+1); T = t+1; D = (s+t-1)*(s+t+1)
    a = Fr(s*(s*t+2)*(s*s+s*t-1), D); b = Fr(s*t*(s+1)*(t+1), 2*(s+t-1))
    c = Fr((s+1)*(t+1)*(s*t+2), 2*(s+t+1)); d = Fr(-s*t*(s*t+2), D)
    # the formulas solve the trace equations
    assert 1+a+b+c == v and k-T*a+(s-2)*b+s*c == 0 and k*k+T*T*a+(s-2)**2*b+s*s*c == v*k and 1+b-c+d == 0
    ok = all(x.denominator == 1 for x in (a, b, c, d)) and (a+d) % 2 == 0 and abs(d) <= a
    return ok, (a, b, c, d)

if __name__ == '__main__':
    for s in range(2, 12):
        N = (s-1)*s*(s+1)*(s+2)
        left = [t+1 for t in range(3*s+1, N) if N % (s+t+1) == 0 and survives(s, t)[0]]
        assert all(N % (s+t+1) == 0 for t in range(3*s+1, 400) if survives(s, t)[0])
        print('m=%d: n not excluded: %s' % (s+1, left))
    print('m=3, n=10: (a,b,c,d) =', tuple(map(str, survives(2, 9)[1])))
