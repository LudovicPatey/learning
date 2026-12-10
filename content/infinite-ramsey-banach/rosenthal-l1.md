---
title: Rosenthal's ℓ₁ theorem
summary: Every bounded sequence in a Banach space has a weakly Cauchy subsequence or a subsequence equivalent to the unit vector basis of ℓ₁; the proof applies the Ramsey property of a closed set to a dichotomy for sequences of pairs of disjoint sets.
duration: 45
prerequisites: [galvin-prikry, spreading-models]
---

In a reflexive Banach space every bounded sequence has a weakly convergent subsequence. In $\ell_1$ this fails badly: the unit vectors $(e_n)$ have no weakly Cauchy subsequence, since the functional $\varphi = \sum_n (-1)^n e_n^* \in \ell_\infty = \ell_1^*$ takes alternating values on them, and the same holds for every subsequence with a suitable choice of signs. Rosenthal's theorem (1974) says that $\ell_1$ is the only obstruction: a bounded sequence with no weakly Cauchy subsequence has a subsequence that behaves exactly like the unit vectors of $\ell_1$. The theorem is a dichotomy between a "tame" behavior (convergence) and a "wild" one (a copy of $\ell_1$), with nothing in between, and such dichotomies are what infinite-dimensional Ramsey theory produces. We follow the proof of Farahat (1974), which derives Rosenthal's combinatorial lemma from the Ramsey property of a closed set.

The conventions of the lesson on spreading models apply: Banach spaces are real, and the norms of finite combinations of two equivalent sequences agree up to a constant.

## The statement and a reduction

:::definition{#def-weakly-cauchy}
A sequence $(x_n)$ in a Banach space $X$ is **weakly Cauchy** if $(\varphi(x_n))$ converges for every $\varphi \in X^*$. A sequence $(x_n)$ is **equivalent to the unit vector basis of $\ell_1$**, or an **$\ell_1$-sequence**, if there are $0 < \delta \leq C$ such that
$$
\delta \sum_{i = 1}^k |a_i| \leq \Bigl\| \sum_{i = 1}^k a_i x_i \Bigr\| \leq C \sum_{i = 1}^k |a_i|
$$
for all $k$ and all $a_1, \dots, a_k \in \RR$.
:::

The upper estimate holds for every bounded sequence, with $C = \sup_n \|x_n\|$, by the triangle inequality. An $\ell_1$-sequence spans a closed subspace isomorphic to $\ell_1$, through the map $\sum a_i e_i \mapsto \sum a_i x_i$.

:::theorem[Rosenthal]{#thm-rosenthal-l1}
Every bounded sequence in a real Banach space has a subsequence that is weakly Cauchy or equivalent to the unit vector basis of $\ell_1$.
:::

The two alternatives exclude each other: if $(x_n)$ is an $\ell_1$-sequence with constant $\delta$, the functional defined on its span by $\sum a_i x_i \mapsto \sum (-1)^i a_i$ has norm at most $1/\delta$, extends to $X$ by the Hahn–Banach theorem, and takes alternating values $\pm 1$ on $(x_n)$, so no subsequence is weakly Cauchy.

The weak topology plays no further role. Let $K$ be the closed unit ball of $X^*$, and for $\varphi \in K$ let $f_n(\varphi) = \varphi(x_n)$. Then $|f_n| \leq C$ on $K$, the sequence $(x_n)$ is weakly Cauchy if and only if $(f_n)$ converges pointwise on $K$ (a functional of $X^*$ is a multiple of an element of $K$), and for all coefficients,
$$
\Bigl\| \sum_i a_i x_i \Bigr\| \geq \sup_{\varphi \in K} \Bigl| \sum_i a_i f_i(\varphi) \Bigr|.
$$
(Equality holds by the Hahn–Banach theorem, but we only need this inequality, which is the definition of the norm of a functional.) So :ref{#thm-rosenthal-l1} follows from a statement about bounded functions on an arbitrary set, with the supremum norm.

:::theorem[Rosenthal]{#thm-rosenthal-functions}
Let $S$ be a set and $(f_n)$ a sequence of functions $S \to [-C, C]$. Then $(f_n)$ has a subsequence that converges pointwise on $S$, or a subsequence $(f_{l_i})$ and $\delta > 0$ such that $\sup_{x \in S} |\sum_{i \leq k} a_i f_{l_i}(x)| \geq \delta \sum_{i \leq k} |a_i|$ for all $k$ and all $a_1, \dots, a_k \in \RR$.
:::

## Convergent and independent sequences of pairs

The heart of the proof is a statement about sets. For a function $f$ and reals $r < s$, the sets $\{ f < r \}$ and $\{ f > s \}$ are disjoint; a sequence of functions with no convergent subsequence produces sequences of such pairs that are badly mixed.

:::definition[Rosenthal]{#def-pairs}
Let $(A_n, B_n)_{n \in \nat}$ be a sequence of pairs of disjoint subsets of a set $S$.
- It **converges** if no point of $S$ belongs to infinitely many sets $A_n$ and to infinitely many sets $B_n$.
- It is **Boolean independent** if for all disjoint finite sets $P, Q \subseteq \nat$,
$$
\bigcap_{n \in P} A_n \cap \bigcap_{n \in Q} B_n \neq \emptyset.
$$
:::

Subsequences are taken along infinite sets $M \subseteq \nat$, and written $(A_n, B_n)_{n \in M}$. Both properties pass to subsequences. They are not exclusive in general: a sequence can be Boolean independent and convergent (:ref{#ex-independent-convergent}). Independence asks for points realizing each finite pattern, convergence forbids a single point realizing an infinite one.

:::example{#ex-pairs}
1. Let $S = \{ 0, 1 \}^\nat$, $A_n = \{ x : x(n) = 1 \}$ and $B_n = \{ x : x(n) = 0 \}$. The sequence is Boolean independent: for disjoint finite $P, Q$, the sequence equal to $1$ on $P$ and $0$ elsewhere is in the intersection. No subsequence converges: for $M$ infinite, a point $x$ that is $1$ on every other element of $M$ and $0$ on the others is in infinitely many $A_n$ and $B_n$, $n \in M$.
2. Let $S = \nat$, $A_n = \{ n \}$ and $B_n = \emptyset$. The sequence converges, and it is not Boolean independent, since $A_0 \cap A_1 = \emptyset$.
:::

:::theorem[Rosenthal]{#thm-rosenthal-pairs}
Every sequence of pairs of disjoint subsets of a set has a subsequence that converges or is Boolean independent.
:::

**Intuition.** Call a set $M = \{ m_1 < m_2 < \cdots \}$ *alternating* if all the intersections $B_{m_1} \cap A_{m_2} \cap B_{m_3} \cap \cdots$ of its first $p$ terms are non-empty. Alternating sets form a closed set, so some infinite $M_0$ has all its infinite subsets alternating or none. If none are, the sequence converges along $M_0$: a point in infinitely many $A_n$ and $B_n$ would produce an alternating subsequence. If all are, we get independence: to realize a pattern of signs on chosen elements of $M_0$, insert unused elements of $M_0$ between them, so that each chosen element falls at a position of the right parity in an alternating set. Taking every other element of $M_0$ leaves room for these fillers.

:::figure[The fillers in the proof of :ref{#thm-rosenthal-pairs}, for the signs $(+, +, -)$ on $n_2, n_4, n_6$. The element $n_1$ is kept because the first sign is $+$, $n_3$ because the signs of $n_2$ and $n_4$ agree, and $n_5$ is dropped because those of $n_4$ and $n_6$ differ. In the kept set, odd positions carry $B$ and even positions carry $A$, so $n_2$ and $n_4$ fall on $A$ and $n_6$ on $B$.]
<svg class="fig" viewBox="0 0 488 150" width="488" role="img" aria-label="Elements n1 to n10 of M0. The targets n2, n4, n6 carry the signs plus, plus, minus. The kept elements are n1, n2, n3, n4, n6 and all elements after n6; n5 is dropped. Below each kept element is the letter of its position in the alternating pattern, B at odd positions and A at even positions: n2 and n4 receive A, and n6 receives B, as the signs require"><text x="34" y="40" text-anchor="end" class="label">signs</text><text x="34" y="80" text-anchor="end" class="label">M′</text><text x="34" y="122" text-anchor="end" class="label">set</text><rect x="41" y="64" width="34" height="30" rx="4" class="soft-fill ink-stroke"/><text x="58" y="122" text-anchor="middle" font-size="17" class="math">B</text><text x="58" y="140" text-anchor="middle" class="label">1</text><text x="58" y="85" text-anchor="middle" font-size="16" class="math">n₁</text><text x="100" y="40" text-anchor="middle" font-size="18" class="math">+</text><rect x="83" y="64" width="34" height="30" rx="4" class="accent-fill"/><text x="100" y="122" text-anchor="middle" font-size="17" class="math">A</text><text x="100" y="140" text-anchor="middle" class="label">2</text><text x="100" y="85" text-anchor="middle" font-size="16" class="math">n₂</text><rect x="125" y="64" width="34" height="30" rx="4" class="soft-fill ink-stroke"/><text x="142" y="122" text-anchor="middle" font-size="17" class="math">B</text><text x="142" y="140" text-anchor="middle" class="label">3</text><text x="142" y="85" text-anchor="middle" font-size="16" class="math">n₃</text><text x="184" y="40" text-anchor="middle" font-size="18" class="math">+</text><rect x="167" y="64" width="34" height="30" rx="4" class="accent-fill"/><text x="184" y="122" text-anchor="middle" font-size="17" class="math">A</text><text x="184" y="140" text-anchor="middle" class="label">4</text><text x="184" y="85" text-anchor="middle" font-size="16" class="math">n₄</text><rect x="209" y="64" width="34" height="30" rx="4" class="muted-stroke" fill="none" stroke-dasharray="3 3"/><text x="226" y="85" text-anchor="middle" font-size="16" class="math">n₅</text><text x="268" y="40" text-anchor="middle" font-size="18" class="math">−</text><rect x="251" y="64" width="34" height="30" rx="4" class="accent-fill"/><text x="268" y="122" text-anchor="middle" font-size="17" class="math">B</text><text x="268" y="140" text-anchor="middle" class="label">5</text><text x="268" y="85" text-anchor="middle" font-size="16" class="math">n₆</text><rect x="293" y="64" width="34" height="30" rx="4" class="soft-fill ink-stroke"/><text x="310" y="122" text-anchor="middle" font-size="17" class="math">A</text><text x="310" y="140" text-anchor="middle" class="label">6</text><text x="310" y="85" text-anchor="middle" font-size="16" class="math">n₇</text><rect x="335" y="64" width="34" height="30" rx="4" class="soft-fill ink-stroke"/><text x="352" y="122" text-anchor="middle" font-size="17" class="math">B</text><text x="352" y="140" text-anchor="middle" class="label">7</text><text x="352" y="85" text-anchor="middle" font-size="16" class="math">n₈</text><rect x="377" y="64" width="34" height="30" rx="4" class="soft-fill ink-stroke"/><text x="394" y="122" text-anchor="middle" font-size="17" class="math">A</text><text x="394" y="140" text-anchor="middle" class="label">8</text><text x="394" y="85" text-anchor="middle" font-size="16" class="math">n₉</text><rect x="419" y="64" width="34" height="30" rx="4" class="soft-fill ink-stroke"/><text x="436" y="122" text-anchor="middle" font-size="17" class="math">B</text><text x="436" y="140" text-anchor="middle" class="label">9</text><text x="436" y="85" text-anchor="middle" font-size="16" class="math">n₁₀</text><text x="460" y="84" class="label">⋯</text></svg>
:::

:::proof{of=thm-rosenthal-pairs}
For a sign $\varepsilon \in \{ +1, -1 \}$, write $\varepsilon A_n = A_n$ if $\varepsilon = +1$ and $\varepsilon A_n = B_n$ if $\varepsilon = -1$. For an infinite set $M = \{ m_1 < m_2 < \cdots \}$, say that $M$ is **alternating** if
$$
\bigcap_{j = 1}^p (-1)^j A_{m_j} = B_{m_1} \cap A_{m_2} \cap B_{m_3} \cap \cdots \cap (-1)^p A_{m_p} \neq \emptyset \quad \text{for every } p \geq 1.
$$
Let $\mathcal X$ be the set of alternating sets. It is closed in $[\nat]^\omega$: if $M \notin \mathcal X$, some $p$ makes the intersection empty, and every set with the same first $p$ elements as $M$ is outside $\mathcal X$. By :ref{#thm-galvin-prikry-open}, there is an infinite $M_0$ with $[M_0]^\omega \cap \mathcal X = \emptyset$ or $[M_0]^\omega \subseteq \mathcal X$.

*Case 1: $[M_0]^\omega \cap \mathcal X = \emptyset$.* Then $(A_n, B_n)_{n \in M_0}$ converges. Otherwise some point $x$ is in $A_n$ for infinitely many $n \in M_0$ and in $B_n$ for infinitely many $n \in M_0$. Choose $m_1 < m_2 < \cdots$ in $M_0$ with $x \in B_{m_j}$ for $j$ odd and $x \in A_{m_j}$ for $j$ even. Then $x$ is in every intersection defining alternation, so $\{ m_1, m_2, \dots \} \in [M_0]^\omega \cap \mathcal X$, a contradiction.

*Case 2: $[M_0]^\omega \subseteq \mathcal X$.* Enumerate $M_0 = \{ n_1 < n_2 < \cdots \}$ and let $M_1 = \{ n_2, n_4, n_6, \dots \}$. We show that $(A_n, B_n)_{n \in M_1}$ is Boolean independent. It suffices to show that for every $p$ and all signs $\varepsilon_1, \dots, \varepsilon_p$,
$$
\bigcap_{i = 1}^p \varepsilon_i A_{n_{2i}} \neq \emptyset,
$$
since an intersection over disjoint finite sets $P, Q$ of elements of $M_1$ contains such an intersection, after assigning $+1$ to the elements of $P$, $-1$ to those of $Q$, and arbitrary signs to the other $n_{2i}$ with $2i \leq \max (P \cup Q)$. Let $M'$ consist of:
- $n_1$, if $\varepsilon_1 = +1$;
- $n_{2i}$, for $1 \leq i \leq p$;
- $n_{2i+1}$, for $1 \leq i < p$, if $\varepsilon_i = \varepsilon_{i+1}$;
- $n_j$, for all $j > 2p$.

Let $q_i$ be the position of $n_{2i}$ in the increasing enumeration of $M'$. Then $q_1$ is $2$ if $\varepsilon_1 = +1$ and $1$ otherwise, so $(-1)^{q_1} = \varepsilon_1$. Between $n_{2i}$ and $n_{2i+2}$ the set $M'$ contains one element if $\varepsilon_i = \varepsilon_{i+1}$ and none otherwise, so $q_{i+1} - q_i$ is $2$ or $1$ respectively, and $(-1)^{q_{i+1}} = (-1)^{q_i}\, \varepsilon_i \varepsilon_{i+1}$. By induction, $(-1)^{q_i} = \varepsilon_i$ for every $i \leq p$. Since $M' \in [M_0]^\omega \subseteq \mathcal X$, writing $M' = \{ m_1 < m_2 < \cdots \}$ we get
$$
\emptyset \neq \bigcap_{j = 1}^{q_p} (-1)^j A_{m_j} \subseteq \bigcap_{i = 1}^p (-1)^{q_i} A_{m_{q_i}} = \bigcap_{i = 1}^p \varepsilon_i A_{n_{2i}}.
$$
:::

:::quiz[the proof of the dichotomy for pairs]
Why does the proof pass from $M_0$ to $M_1 = \{ n_2, n_4, \dots \}$ in Case 2?

- [x] To realize a sign pattern, two consecutive chosen elements with equal signs must be separated by an element of $M_0$ that is not chosen, so that they fall at positions of the same parity; the odd-indexed elements of $M_0$ are reserved as these fillers.

  The infinite set $M'$ must be a subset of $M_0$, which forces the fillers to be elements of $M_0$.
- [ ] Because $M_0$ itself is not alternating.

  In Case 2 every infinite subset of $M_0$ is alternating, $M_0$ included.
- [ ] To make the sets $A_n$, $n \in M_1$, pairwise disjoint.

  The sets $A_n$ are arbitrary; only $A_n$ and $B_n$ are disjoint, for each $n$.

---

Where is the closedness of $\mathcal X$ used?

- [x] To apply the Galvin–Prikry theorem (:ref{#thm-galvin-prikry-open}), which gives a homogeneous $M_0$; the rest of the proof uses only that $M_0$ is homogeneous.
- [ ] In Case 1, to show that the subsequence built from $x$ is alternating.

  This is direct: $x$ belongs to every intersection.
- [ ] In Case 2, to show that $M'$ is alternating.

  $M'$ is alternating because it is an infinite subset of $M_0$ and $[M_0]^\omega \subseteq \mathcal X$.
:::

## The proof of Rosenthal's theorem

:::proof{of=thm-rosenthal-functions}
Suppose that $(f_n)$ has no pointwise convergent subsequence. For rationals $r < s$, let
$$
A^{r,s}_n = \{ x \in S : f_n(x) < r \}, \qquad B^{r,s}_n = \{ x \in S : f_n(x) > s \},
$$
disjoint sets.

*Step 1: there are rationals $r < s$ and an infinite $M$ such that no subsequence of $(A^{r,s}_n, B^{r,s}_n)_{n \in M}$ converges.* Suppose not, and let $(r_k, s_k)_{k \geq 1}$ enumerate the pairs of rationals with $r_k < s_k$. Starting from $M_0 = \nat$, choose infinite sets $M_0 \supseteq M_1 \supseteq M_2 \supseteq \cdots$ such that $(A^{r_k,s_k}_n, B^{r_k,s_k}_n)_{n \in M_k}$ converges; this is possible since, by assumption, the sequence indexed by $M_{k-1}$ has a convergent subsequence. Choose $l_1 < l_2 < \cdots$ with $l_k \in M_k$, and $L = \{ l_1, l_2, \dots \}$. For each $k$, all but finitely many elements of $L$ lie in $M_k$, and convergence is not affected by finitely many terms, so $(A^{r_k,s_k}_n, B^{r_k,s_k}_n)_{n \in L}$ converges. We claim that $(f_n)_{n \in L}$ converges pointwise, a contradiction. Let $x \in S$. If $(f_n(x))_{n \in L}$ does not converge, its lower limit is strictly less than its upper limit (it is bounded), and there are rationals $r_k < s_k$ strictly between them. Then $f_n(x) < r_k$ for infinitely many $n \in L$ and $f_n(x) > s_k$ for infinitely many $n \in L$: the point $x$ is in infinitely many sets $A^{r_k,s_k}_n$ and $B^{r_k,s_k}_n$, $n \in L$, against convergence.

*Step 2: an independent subsequence.* With $r, s, M$ from Step 1, apply :ref{#thm-rosenthal-pairs} to $(A^{r,s}_n, B^{r,s}_n)_{n \in M}$. Its subsequences do not converge, so there is an infinite $L = \{ l_1 < l_2 < \cdots \} \subseteq M$ along which it is Boolean independent.

*Step 3: the $\ell_1$ estimate.* Let $a_1, \dots, a_k \in \RR$, $P = \{ i \leq k : a_i \geq 0 \}$ and $Q = \{ i \leq k : a_i < 0 \}$. By independence, there are points
$$
x \in \bigcap_{i \in P} A^{r,s}_{l_i} \cap \bigcap_{i \in Q} B^{r,s}_{l_i}, \qquad y \in \bigcap_{i \in P} B^{r,s}_{l_i} \cap \bigcap_{i \in Q} A^{r,s}_{l_i}.
$$
For $i \in P$, $f_{l_i}(y) - f_{l_i}(x) > s - r$ and $a_i \geq 0$; for $i \in Q$, $f_{l_i}(y) - f_{l_i}(x) < r - s$ and $a_i < 0$. In both cases $a_i (f_{l_i}(y) - f_{l_i}(x)) \geq (s - r) |a_i|$. Summing,
$$
\sum_{i \leq k} a_i f_{l_i}(y) - \sum_{i \leq k} a_i f_{l_i}(x) \geq (s - r) \sum_{i \leq k} |a_i|,
$$
so one of the two sums has absolute value at least $\frac{s - r}{2} \sum_i |a_i|$. This is the conclusion, with $\delta = (s - r)/2$.
:::

Through the reduction of the first section, this proves :ref{#thm-rosenthal-l1}: if $(x_n)$ has no weakly Cauchy subsequence, then $(f_n)$ has no pointwise convergent subsequence on the unit ball of $X^*$, and the subsequence $(x_{l_i})$ given by Step 3 satisfies $\| \sum a_i x_{l_i} \| \geq \frac{s - r}{2} \sum |a_i|$.

:::quiz[the proof of Rosenthal's theorem]
In Step 1, why are the pairs $(r, s)$ taken rational?

- [x] So that there are countably many of them, which the diagonal construction treats one after the other; every pair of reals $\liminf < \limsup$ has a rational pair strictly between them, so nothing is lost.
- [ ] Because the sets $\{ f_n < r \}$ must be computable.

  No computability is involved; the functions $f_n$ are arbitrary.
- [ ] Because the estimate of Step 3 requires $s - r$ rational.

  Step 3 works for any reals $r < s$; the constant $\delta = (s - r)/2$ need not be rational.

---

Why do the points $x$ and $y$ of Step 3 exist?

- [x] They are in finite intersections of sets $A_{l_i}$ and $B_{l_i}$ over disjoint sets of indices ($P$ and $Q$, in the two possible roles), which are non-empty by Boolean independence of the subsequence along $L$.
- [ ] Because the sequence has no convergent subsequence.

  Non-convergence gives a point in infinitely many $A_n$ and $B_n$, but not with a prescribed pattern; independence does.
- [ ] Because $S$ is compact.

  $S$ is an arbitrary set; no topology on $S$ is used.
:::

::::exercise{#ex-rosenthal-c0 difficulty=1 objective="Identify the alternative of Rosenthal's theorem that occurs in classical spaces."}
Which alternative of :ref{#thm-rosenthal-l1} holds for the following bounded sequences, and why: the unit vectors of $c_0$; the unit vectors of $\ell_1$; the summing basis $s_n = e_1 + \cdots + e_n$ of $c_0$?

:::solution
The unit vectors of $c_0$ are weakly null: a functional on $c_0$ is given by $b \in \ell_1$, and $b(e_n) = b_n \to 0$. The unit vectors of $\ell_1$ form an $\ell_1$-sequence with $\delta = C = 1$, and no subsequence is weakly Cauchy (introduction). The summing basis is weakly Cauchy: for $b \in \ell_1$, $b(s_n) = b_1 + \cdots + b_n$ converges to $\sum_i b_i$. It is not weakly convergent, since the only candidate limit would be the sequence $(1, 1, \dots)$, which is not in $c_0$.
:::
::::

## Consequences and further results

:::corollary{#cor-no-l1}
A Banach space contains no subspace isomorphic to $\ell_1$ if and only if every bounded sequence in it has a weakly Cauchy subsequence.
:::

:::proof{of=cor-no-l1}
If $X$ contains a copy of $\ell_1$, the image of the unit vectors is a bounded sequence equivalent to the unit vector basis of $\ell_1$, and as shown after :ref{#thm-rosenthal-l1}, it has no weakly Cauchy subsequence. Conversely, if some bounded sequence has no weakly Cauchy subsequence, :ref{#thm-rosenthal-l1} gives an $\ell_1$-sequence, which spans a copy of $\ell_1$.
:::

The following results continue the theory; we state them without proof.
- (Dor 1975) The theorem holds for complex Banach spaces.
- (Odell, Rosenthal 1975) A separable Banach space $X$ contains no copy of $\ell_1$ if and only if every element of $X^{**}$ is the weak-star limit of a sequence of elements of $X$.
- (Rosenthal 1994) A characterization of Banach spaces containing $c_0$, in terms of sequences that are weakly Cauchy but not weakly convergent, in the same spirit; its proof is considerably harder.

The proof of :ref{#thm-rosenthal-pairs} uses the Ramsey property of a single closed set, defined from the pairs $(A_n, B_n)$. For the reverse mathematics of the clopen and open cases, see :ref{#thm-ramsey-strength}; we do not discuss the strength of Rosenthal's theorem itself.

## Notes and references

Rosenthal (1974) proved the theorem for real spaces, with a direct combinatorial proof of :ref{#thm-rosenthal-pairs}. Farahat (1974) observed that the lemma follows from the Ramsey property of a closed set (he cites Silver's theorem, and notes that the Nash-Williams theorem for open sets suffices); the proof of :ref{#thm-rosenthal-pairs} given here is his, with indices adapted. The diagonal argument of Step 1 also appears in Farahat's exposé. Argyros and Todorcevic present the theorem among the Ramsey methods of analysis.

- H. P. Rosenthal, *A characterization of Banach spaces containing $\ell_1$*, Proceedings of the National Academy of Sciences of the USA 71 (1974), 2411–2413.
- J. Farahat, *Espaces de Banach contenant $\ell^1$, d'après H. P. Rosenthal*, Séminaire Maurey–Schwartz 1973–1974, exposé 26, École Polytechnique.
- L. E. Dor, *On sequences spanning a complex $\ell_1$ space*, Proceedings of the American Mathematical Society 47 (1975), 515–516.
- E. Odell and H. P. Rosenthal, *A double-dual characterization of separable Banach spaces containing $\ell^1$*, Israel Journal of Mathematics 20 (1975), 375–384.
- H. P. Rosenthal, *A characterization of Banach spaces containing $c_0$*, Journal of the American Mathematical Society 7 (1994), 707–748.
- S. A. Argyros and S. Todorcevic, *Ramsey Methods in Analysis*, Birkhäuser, 2005.

:::::exercises
::::exercise{#ex-independent-convergent difficulty=2 objective="See that the alternatives of Rosenthal's dichotomy exclude each other only for functions coming from a Banach space."}
Let $S$ be the set of finite sequences of signs $t \in \{ -1, +1 \}^{<\omega}$, and $A_n = \{ t : n < |t|,\ t(n) = +1 \}$, $B_n = \{ t : n < |t|,\ t(n) = -1 \}$.
1. Show that $(A_n, B_n)$ is Boolean independent and convergent.
2. Let $f_n = \mathbf 1_{A_n} - \mathbf 1_{B_n}$. Show that $(f_n)$ converges pointwise to $0$ on $S$ and that $\sup_{t \in S} |\sum_{i \leq k} a_i f_i(t)| = \sum_{i \leq k} |a_i|$ for all coefficients.
3. Explain why this does not contradict the fact, shown after :ref{#thm-rosenthal-l1}, that an $\ell_1$-sequence in a Banach space has no weakly Cauchy subsequence.

:::solution
1. For disjoint finite $P, Q$, a sequence $t$ of length greater than $\max (P \cup Q)$ with $t(n) = +1$ for $n \in P$ and $t(n) = -1$ for $n \in Q$ belongs to $\bigcap_P A_n \cap \bigcap_Q B_n$. A point $t$ belongs to $A_n$ or $B_n$ only for $n < |t|$, finitely many $n$, so the sequence converges.
2. $f_n(t) = 0$ as soon as $n \geq |t|$. The sum $\sum_{i \leq k} a_i f_i(t)$ is at most $\sum |a_i|$ in absolute value, and equals it for $t$ of length $k + 1$ with $t(i)$ the sign of $a_i$ (say $+1$ when $a_i = 0$), so the supremum is $\sum |a_i|$.
3. In the Banach space setting, the functions $f_n(\varphi) = \varphi(x_n)$ are defined on the unit ball $K$ of $X^*$, and the functional built from an $\ell_1$-sequence by the Hahn–Banach theorem is a point of $K$ at which the values alternate forever. The set $S$ has no such point: it contains a point realizing each finite sign pattern, but none realizing an infinite one.
:::
::::

::::exercise{#ex-rosenthal-reflexive difficulty=1 objective="Apply the corollary of Rosenthal's theorem to classical spaces."}
Use :ref{#cor-no-l1} to show that $c_0$ and $\ell_p$, $1 < p < \infty$, contain no subspace isomorphic to $\ell_1$. For $c_0$, use that $c_0^* = \ell_1$ and a diagonal argument; for $\ell_p$, use reflexivity.

:::solution
Let $(x_n)$ be bounded in $c_0$, say by $C$. By a diagonal argument, there is a subsequence $(x_n)_{n \in L}$ such that each coordinate sequence $(x_n(i))_{n \in L}$ converges. For $b \in \ell_1$ and $\varepsilon > 0$, choose $N$ with $\sum_{i > N} |b_i| < \varepsilon / (4C)$; then $b(x_n) = \sum_i b_i x_n(i)$ differs by less than $\varepsilon / 4$ from $\sum_{i \leq N} b_i x_n(i)$, which converges along $L$. So $(b(x_n))_{n \in L}$ is Cauchy, and the subsequence is weakly Cauchy. In a reflexive space, bounded sequences have weakly convergent subsequences (Eberlein–Šmulian), which are weakly Cauchy. In both cases :ref{#cor-no-l1} applies.
:::
::::
:::::
