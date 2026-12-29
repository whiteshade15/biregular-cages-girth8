# Lower bounds for bipartite biregular cages of girth 8

Cyrus White (whiteshade15), December 2026.

**AI disclosure.** This work was produced with an AI system (Claude). The proofs in `PROOF.md` were checked by separate AI review passes, with independent programs. No human mathematician has verified them. Please treat them as claims to be checked, and tell me if you find an error.

## Result

An (m,n;8)-graph is a bipartite graph of girth 8 in which one side has degree m and the other side degree n. Let 3 ≤ m < n, and let B_c(m,n;8) be the smallest order of such a graph. The Moore bound is B(m,n;8) = (m+n)((m−1)(n−1)+1), attained exactly by generalized quadrangles of order (m−1,n−1). When no such quadrangle exists, the general lower bound in the literature is B(m,n;8) + (m+n)/gcd(m,n) (Araujo-Pardo, Kiss, Szőnyi, arXiv:2310.12137, Corollary 6).

Write the order as B(m,n;8) + e(m+n)/m, where e is the excess counted on the side of degree n.

- **Theorem A.** If 1 ≤ e ≤ m−1, then e ≥ 2m(n−m+1)/(m+n).
- **Corollary 1.** If there is no generalized quadrangle of order (m−1,n−1) and n ≥ 3m−4, then B_c(m,n;8) ≥ B(m,n;8) + m + n.
- **Theorem B.** If e = m and n ≥ 3m−1, certain explicit numbers must be integers. For each m only finitely many n survive (for m = 3 only n = 10; for m = 4, 5, 6 none).

If gcd(m,n) = 1, then e is a multiple of m, so Theorem A is empty and Corollary 1 is the known bound. They say something new only when gcd(m,n) > 1. For coprime pairs the improvements come from Theorem B, and from a separate argument for (3,7).

Examples:

| (m,n) | Moore bound | previous bound | new bound |
|---|---|---|---|
| (3,6) | 99 | 102 | **108** |
| (3,7) | 130 | 140 | **150** |
| (3,8) | 165 | 176 | **187** |
| (3,9) | 204 | 208 | **220** |
| (4,8) | 264 | 267 | **276** |

`table.py` prints the improved pairs with m ≤ 7 and n ≤ 4m+2 for which the Feit–Higman divisibility condition or Higman's inequality excludes a generalized quadrangle. Other pairs are skipped.

## Idea of the proof

View the graph as points and lines. The excess e is exactly the number of points that are "far" from a given line, that is, not on it and not collinear with any of its points. Fix a point z and look at the lines far from z. Local counting shows that each of them meets many others. Because there are no triangles, a line that meets two intersecting lines must pass through their common point, so only few lines can meet both. Comparing the two counts gives Theorem A. When e = m and n is large, all lines far from z pass through one point, the "antipode" of z. This fixes the spectrum of the collinearity graph and gives Theorem B.

## Files

- `PROOF.md`: statements, full proofs, dependencies, weakest points, open cases.
- `check_lemmas.py`, `examples/`: exact check of the counting lemmas on ten explicit geometries.
- `spectral.py`: the list of cases that survive Theorem B.
- `table.py`: the table of old and new bounds.
- `run.sh`: runs everything in a few seconds; expected output in `expected-output.txt`.

Python 3 only, no dependencies, no randomness.

## Reservations

- **Novelty is not established.** I did not find these bounds in references [1], [2] and [3] of `PROOF.md`, in the arXiv version of [4], or by searching arXiv, OpenAlex and the web (28 and 29 December 2026). I could not read the published version of [4], nor Gyürki, Jajcay, Jánoš, Širáň, Wang, *Using bi-coset graphs to construct small regular and biregular graphs* (Discrete Math. 347 (2024) 113946). The finite geometry literature on partial linear spaces without triangles was searched only briefly. Counting excess vertices and using spectra for graphs of even girth is an older theme (Biggs and Ito, *Graphs with even girth and small excess*, 1980, cited in [1]; I have not read that paper).
- These are lower bounds only. No new graph is constructed and no exact value is obtained. For (3,6) the gap is still large: 108 against 135.
- The new cases are too large for the exhaustive search I tried, so they rest on the proof alone. The programs test the lemmas on other examples, not the theorems themselves.
- The rows of the table use the classical non-existence conditions for generalized quadrangles (Feit–Higman, Higman) without reproving them.
