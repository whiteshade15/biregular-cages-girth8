# Bipartite biregular graphs of girth 8: lower bounds beyond the Moore bound

Cyrus White (whiteshade15), December 2026.
This note was written with the help of an AI system (Claude). The proofs were checked by separate AI review passes with independent programs. No human mathematician has verified them. Please treat them as claims to be checked.

## 1. Setting and statements

Let 3 ≤ m < n. An *(m,n;8)-graph* is a bipartite graph of girth 8 in which every vertex on one side has degree m and every vertex on the other side has degree n. B_c(m,n;8) is the smallest order of such a graph.

Put s = m−1 and t = n−1, so 2 ≤ s < t. Call the vertices of degree n **points** and those of degree m **lines**. We get a set of v points with a family of lines such that

- (R) every line has s+1 points and every point is on t+1 lines;
- (L) two lines share at most one point (no 4-cycle);
- (T) there is no triangle: three pairwise collinear points lie on one line (no 6-cycle).

Everything below uses only (R), (L) and (T), so the lower bounds hold for girth at least 8. Lemmas A, B and C and identity (\*) do not use s < t.

**Known bounds.** Always v ≥ P₀ := (s+1)(st+1), with equality exactly for generalized quadrangles of order (s,t). This is the Moore bound B(m,n;8) = (m+n)((m−1)(n−1)+1) [1, 2]. Write v = P₀ + e and call e the *excess in points*. The number of lines is v(t+1)/(s+1), so

- the order of the graph is B(m,n;8) + e(m+n)/m;
- e is a multiple of m/gcd(m,n).

Hence, if there is no generalized quadrangle of order (m−1,n−1), then B_c(m,n;8) ≥ B(m,n;8) + (m+n)/gcd(m,n) [2, Corollary 6], where it is credited to [4]. A 2026 survey [3, Corollary 2] still quotes this as the general bound. For total excess 3 and 4 (which forces e = 1, with n = 2m or n = 3m) there are also divisibility conditions [1, Lemmas 2.4 and 2.5].

**Theorem A.** If 1 ≤ e ≤ m−1, then e ≥ 2m(n−m+1)/(m+n).

**Corollary 1.** Suppose there is no generalized quadrangle of order (m−1,n−1). If n ≥ 3m−4, then e ≥ m, that is, B_c(m,n;8) ≥ B(m,n;8) + m + n.

If gcd(m,n) = 1, then e is a multiple of m, so Theorem A is empty and Corollary 1 is the known bound. They say something new only when gcd(m,n) > 1. For coprime pairs the improvements come from Theorem B, and from a separate argument for (3,7).

**Theorem B.** Suppose e = m and n ≥ 3m−1. Then the numbers

- a = s(st+2)(s²+st−1) / ((s+t−1)(s+t+1)),
- b = st(s+1)(t+1) / (2(s+t−1)),
- c = (s+1)(t+1)(st+2) / (2(s+t+1)),
- d = −st(st+2) / ((s+t−1)(s+t+1))

are integers and a+d is even. In particular m+n−1 divides (m−2)(m−1)m(m+1), so for each m only finitely many n are possible.

**Corollary 2 (m = 3).** For n ≥ 6, e ≥ 3. Moreover, if n ≥ 7 and n ≠ 10, then e ≥ 4, and even e ≥ 6 when 3 does not divide n. In particular

| (m,n) | Moore bound | previous bound | new bound |
|---|---|---|---|
| (3,6) | 99 | 102 | **108** |
| (3,7) | 130 | 140 | **150** |
| (3,8) | 165 | 176 | **187** |
| (3,9) | 204 | 208 | **220** |

## 2. Points far from a line

Two distinct points are *neighbours* if they are collinear. Every point has s(t+1) neighbours. A point z is **far** from a line L if z is not on L and has no neighbour on L. In that case we also say that L is far from z. Let Φ(z) be the set of lines far from z.

**Fact 1.** Every line has exactly e points far from it. Every point is far from exactly f := e(t+1)/(s+1) lines.

*Proof.* A point outside L has at most one neighbour on L: two of them would give a triangle by (L) and (T). So the points of L together with their neighbours number (s+1) + (s+1)ts = P₀, and the other e points are far from L. Dually, the lines not far from z are the t+1 lines through z and the lines meeting one of these in a point other than z. A line not through z meets at most one line through z, so there are (t+1) + (t+1)st = (t+1)(st+1) lines not far from z. The total number of lines is v(t+1)/(s+1) = (t+1)(st+1) + e(t+1)/(s+1). ∎

For points p and q let F(p,q) be the number of lines through q that are far from p, and let μ(p,q) be the number of common neighbours of p and q.

**Fact 2.** If p ≠ q are not neighbours, then F(p,q) = t+1−μ(p,q); in particular F(p,q) = F(q,p). If p = q or p and q are neighbours, then F(p,q) = 0.

*Proof.* Let p ≠ q be non-neighbours. No line through q contains p. Each line through q contains at most one neighbour of p, and those that contain one correspond bijectively to the common neighbours. If p = q the claim is clear. If p and q are neighbours, every line through q contains q, which is a neighbour of p, or contains p. ∎

**Lemma A.** Let z be far from L, and let w be the number of neighbours of z among the points far from L. Then Σ_{a∈L} F(z,a) = t+1+w, and exactly t−s+w lines of Φ(z)∖{L} meet L.

*Proof.* None of the s(t+1) neighbours of z is on L. Each has one neighbour on L or none, and w of them have none. So Σ_{a∈L} μ(z,a) = s(t+1)−w. By Fact 2 the sum of F(z,a) over the s+1 points a of L is (s+1)(t+1) − s(t+1) + w = t+1+w. This sum counts each line of Φ(z)∖{L} that meets L once, and L itself s+1 times. ∎

**Lemma B.** Let L and L′ be two lines meeting in q. The number of points far from both is

e − Σ F(a,a′), summed over a ∈ L∖{q} and a′ ∈ L′∖{q}.

Consequently, if x and y are distinct non-neighbours with at least one common neighbour, then F(x,y) ≤ e.

*Proof.* Let N(L) be the set of points on L or with a neighbour on L, so |N(L)| = P₀. The points of N(L) ∩ N(L′) are of the following disjoint kinds:

- q itself;
- the 2s other points of L ∪ L′;
- the s(t−1) neighbours of q that are on neither L nor L′;
- the points x on neither L nor L′ that are not neighbours of q, but are neighbours of some a ∈ L∖{q} and of some a′ ∈ L′∖{q}.

For the last kind, a and a′ are determined by x. They are not neighbours of each other, since q, a, a′ would form a triangle. So x is a common neighbour of a and a′ other than q. Conversely, let x ≠ q be a common neighbour of a and a′. Then x is not on L, since a′ would have the two neighbours q and x on L; likewise x is not on L′. And x is not a neighbour of q, since x would have the two neighbours q and a on L. So the pair (a,a′) gives μ(a,a′) − 1 = t − F(a,a′) points. Therefore

|N(L) ∩ N(L′)| = 1 + 2s + s(t−1) + s²t − ΣF(a,a′) = P₀ − ΣF(a,a′),

so |N(L) ∪ N(L′)| = P₀ + ΣF(a,a′), and the complement has e − ΣF(a,a′) ≥ 0 points. For the last statement take a common neighbour q of x and y, L the line qx and L′ the line qy. These are different lines because x and y are not neighbours. ∎

**Lemma C.** Let L, L′ ∈ Φ(z) be two lines meeting in q. The lines of Φ(z), other than L and L′, that meet both L and L′ are exactly the other lines of Φ(z) through q. There are F(z,q) − 2 of them.

*Proof.* A line meeting L in x ≠ q and L′ in x′ ≠ q would give the triangle q, x, x′. ∎

**Counting step.** Assume t > s and Φ(z) ≠ ∅. By Lemma A every line of Φ(z) meets at least t−s ≥ 1 others. Let L, L′ ∈ Φ(z) meet in q. The set of lines of Φ(z)∖{L} meeting L and the set of lines of Φ(z)∖{L′} meeting L′ each have at least t−s elements, inside a set of size f. Hence at least 2(t−s) − f lines of Φ(z) meet both, and by Lemma C

2(t−s) − f ≤ F(z,q) − 2.  (1)

## 3. Proof of Theorem A and Corollary 1

Let 1 ≤ e ≤ s. Then 0 < f = e(t+1)/(s+1) < t+1. Take a point z and lines L, L′ ∈ Φ(z) meeting in q. As F(z,q) ≤ f < t+1, we have μ(z,q) > 0, so F(z,q) ≤ e by Lemma B. (Here z and q are distinct non-neighbours, because F(z,q) ≥ 2 > 0.) Now (1) gives 2(t−s) − f ≤ e − 2, that is,

e + e(t+1)/(s+1) ≥ 2(t−s+1),

which is e(m+n)/m ≥ 2(n−m+1). ∎

*Corollary 1.* Without a generalized quadrangle, e ≥ 1. If e ≤ m−1, Theorem A gives (m−1)(m+n) ≥ 2m(n−m+1), that is, n(m+1) ≤ 3m(m−1). But n ≥ 3m−4 gives n(m+1) ≥ (3m−4)(m+1) = 3m²−m−4 > 3m²−3m, since m > 2. ∎

## 4. Proof of Theorem B

Let e = s+1, so f = t+1. Call z *of type I* if there is a point c(z) with F(z,c(z)) = t+1. Then all lines through c(z) are far from z. Since f = t+1, these are all the lines far from z, so c(z) is unique. By the symmetry of F, c(z) is also of type I and c(c(z)) = z. Clearly c(z) ≠ z.

**Lemma D.** If e = s+1 and t > 3s, every point is of type I.

*Proof.* Suppose z is not. Take L, L′ ∈ Φ(z) meeting in q. Then F(z,q) < t+1, so μ(z,q) > 0 and F(z,q) ≤ e = s+1 by Lemma B. By (1), 2(t−s) − (t+1) ≤ s−1, that is, t ≤ 3s. ∎

*Proof of Theorem B.* Since n ≥ 3m−1 means t > 3s, every point is of type I. Let A be the collinearity matrix (A_{pq} = 1 if p and q are neighbours), Π the permutation matrix of the involution z ↦ c(z), I the identity and J the all-ones matrix. The lines far from z are the t+1 lines through c(z), so F(z,q) = t+1 if q = c(z), 1 if q is a neighbour of c(z), and 0 otherwise. As matrices, F = (t+1)Π + ΠA. Since F, Π and A are symmetric, ΠA = AΠ.

Counting walks of length two, (A²)_{pq} is s(t+1) if p = q, s−1 if p and q are neighbours (by (T), their common neighbours are the other points of the line pq), and μ(p,q) = t+1−F(p,q) otherwise. Hence

F = (t+1)J + (s−1)(t+1)I − (t+2−s)A − A².  (\*)

A and Π commute and are symmetric, and both preserve the all-ones vector **1**. So the space **1**^⊥ has a basis of common eigenvectors. Let one of them have eigenvalue θ for A and ε = ±1 for Π. Comparing the two expressions of F gives

ε(θ+t+1) = −(θ+t+1)(θ−s+1),

so θ = −(t+1), or θ = s−1−ε, that is, θ = s−2 with ε = 1, or θ = s with ε = −1. Let a, b, c be the multiplicities of −(t+1), s−2, s on **1**^⊥, and k = s(t+1). With v = (s+1)(st+2),

- dimension: 1 + a + b + c = v;
- tr A = 0: k − (t+1)a + (s−2)b + sc = 0;
- tr A² = vk: k² + (t+1)²a + (s−2)²b + s²c = vk.

The three eigenvalues are distinct, so this linear system has a unique solution; it is the one in the statement (`spectral.py` checks it for all values used). On the eigenspace of −(t+1) in **1**^⊥ let d be the multiplicity of ε = 1 minus that of ε = −1. Since c(z) ≠ z for all z, tr Π = 0, so 1 + b − c + d = 0, which gives the stated d. The multiplicities a, b, c and (a±d)/2 are integers.

Finally t+1 ≡ −s and st+2 ≡ −(s−1)(s+2) modulo s+t+1. So 2c being an integer implies that s+t+1 divides (s−1)s(s+1)(s+2), which is positive for s ≥ 2. ∎

The values of n ≥ 3m−1 that survive Theorem B are:

| m | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| n | 10 | – | – | – | 24 | 35, 65 | 48 | 35, 63 | 80 | 99 |

## 5. Proof of Corollary 2

Let m = 3, so s = 2 and t = n−1. For n ≥ 6 there is no generalized quadrangle of order (2,t): Higman's inequality gives t ≤ s² = 4. So e ≥ 1.

*e ≥ 3 for n ≥ 6.* If e ≤ 2, Theorem A gives 2 ≥ 6(n−2)/(n+3), so n ≤ 4.

*e ≠ 3 for n = 8, 9 and n ≥ 11.* Here t > 6 = 3s, so Theorem B applies and n+2 divides 24. As n ≥ 8, n is 10 or 22. For n = 22, a = 2·44·45/(22·24) = 15/2 is not an integer.

*e ≠ 3 for n = 7.* Now t = 6 and f = 7. Suppose z is not of type I. By Lemma A every line of Φ(z) meets at least 4 others. If L, L′ ∈ Φ(z) meet in q, then F(z,q) ≤ 3 as in Lemma D, so by Lemma C at most one line of Φ(z) meets both. By inclusion–exclusion at least 4+4−7 = 1 does. So exactly one line meets both, and L and L′ meet exactly 4 others each. Hence the graph on the 7 lines of Φ(z), with intersecting lines adjacent, is 4-regular with 14 edges, and every edge is in exactly one triangle. That gives 14/3 triangles, a contradiction. So every point is of type I, and the proof of Theorem B applies. But then c = 3·7·14/(2·9) = 49/3, a contradiction.

So e ≥ 4 for n ≥ 7, n ≠ 10. If 3 does not divide n, then e is a multiple of 3, so e ≥ 6. The orders are (3(2n−1)+e)(n+3)/3. ∎

## 6. What the argument depends on

- **Cited, not proved here:** the Moore bound and its equality case; the divisibility condition of Feit and Higman and Higman's inequality for generalized quadrangles (used to know that e ≥ 1).
- **If Lemma B were wrong,** the proofs of Theorems A and B and of both corollaries would fail.
- **Least tested step:** no example with s ≥ 2, t > 3s and e = s+1 is known to me, so Lemma D and Theorem B are not illustrated by an actual graph. The same holds for Theorem A in the range 1 ≤ e ≤ s < t. The lemmas and identity (\*) are checked on explicit examples outside these ranges by `check_lemmas.py`, which does not test inequality (1). In the two 24-point examples (m = 3, n = 4, e = 3) every point is of type I, so they illustrate the spectral part of Theorem B, but there t = 3 is not larger than 3s.
- **What would refute the result:** a (3,6;8)-graph with 102 or 105 vertices, or any structure satisfying (R), (L), (T) that violates Lemma A, B or C.

## 7. Open cases

- m = 3, n = 6, e = 3: 36 points, order 108.
- m = 3, n = 10, e = 3: 60 points, order 260. All points would be of type I and A would have spectrum 20¹, 2²⁵, 0²⁷, (−10)⁷.
- No new graph is constructed here, and no new exact value of B_c is obtained. For (3,6), the best upper bound I know is 135, from Theorem 12 of [2] applied to a generalized quadrangle of order (3,5).

## References

1. S. Filipovski, A. Ramos-Rivera, R. Jajcay, *On biregular bipartite graphs of small excess*, Discrete Math. 342 (2019) 2066–2076.
2. G. Araujo-Pardo, G. Kiss, T. Szőnyi, *A little more about bipartite biregular cages, block designs and generalized polygons*, arXiv:2310.12137; published as *New results on bipartite biregular cages, block designs, and generalized polygons*, Bol. Soc. Mat. Mex. 31 (2025), article 20.
3. G. Araujo-Pardo, *The cage and diameter problems for bipartite biregular graphs*, in: Women in Mathematics in Latin America, Trends in Mathematics, Springer (2026), 13–27.
4. G. Araujo-Pardo, R. Jajcay, A. Ramos-Rivera, T. Szőnyi, *On a relation between bipartite biregular cages, block designs and generalized polygons*, J. Combin. Des. 30 (2022) 479–496. An earlier version, by the first three authors, under the title *Bipartite Biregular Cages and Block Designs* and without the bound quoted above, is arXiv:1907.11568.
