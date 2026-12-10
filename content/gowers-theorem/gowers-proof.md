---
title: Gowers' theorem
summary: A ladder of idempotent ultrafilters on FIN₁, …, FINₖ linked by the tetris operation, and the proof of Gowers' theorem from it.
duration: 30
prerequisites: [fin-k]
---

The Galvin–Glazer proof of Hindman's theorem uses one idempotent ultrafilter. Gowers' theorem mixes $k$ levels, $\mathrm{FIN}_1, \dots, \mathrm{FIN}_k$, linked by the tetris operation, so it needs one idempotent on each level, and the idempotents must be compatible in two ways. Algebraically, a lower level must be absorbed by a higher one: $\U_i + \U_j = \U_j + \U_i = \U_j$ for $i \leq j$, which in the order of idempotents says $\U_j \leq \U_i$. Dynamically, the tetris operation must send each to the one below: $T(\U_j) = \U_{j-1}$. This lesson constructs such a ladder, by induction on $k$ with the Ellis–Numakura lemma, and then proves the theorem by the same kind of induction as in the Galvin–Glazer proof.

We use the notation of the previous lesson: $\gamma\mathrm{FIN}_{\leq k}$ is the compact right topological semigroup of cofinite ultrafilters on $\mathrm{FIN}_{\leq k}$, and $\gamma\mathrm{FIN}_j$ the closed subsemigroup of those concentrated on $\mathrm{FIN}_j$.

## A ladder of idempotents

:::lemma[Gowers]{#lem-ladder}
There are idempotents $\U_1, \dots, \U_k$ with $\U_j \in \gamma\mathrm{FIN}_j$ such that
1. $\U_i + \U_j = \U_j + \U_i = \U_j$ for $1 \leq i \leq j \leq k$;
2. $T(\U_j) = \U_{j-1}$ for $2 \leq j \leq k$.
:::

**Intuition.** Suppose $\U_1, \dots, \U_{k-1}$ are found. The ultrafilters $\V \in \gamma\mathrm{FIN}_k$ with $T(\V) = \U_{k-1}$ form a closed subsemigroup $S$, since $T$ is a continuous homomorphism. An idempotent of $S$ satisfies (2), but need not absorb $\U_{k-1}$. Multiplying on the right by $\U_{k-1}$ gives absorption on the right; it keeps us in $S$, and the right translation is continuous, so $S + \U_{k-1}$ is compact and has an idempotent $\W$. Multiplying then on the left by $\U_{k-1}$ gives absorption on both sides; left translations are not continuous, but at this point no compactness is needed, only algebra.

:::proof{of=lem-ladder}
By induction on $k$. For $k = 1$, take any idempotent $\U_1$ of $\gamma\mathrm{FIN}_1$ (:ref{#thm-ellis-numakura}, :ref{#prop-gamma-fin-semigroup}). Let $k \geq 2$, and suppose $\U_1, \dots, \U_{k-1}$ satisfy (1) and (2) up to $k - 1$. Write $\U = \U_{k-1}$.

*Step 1: the image of $\U$ is absorbed.* For $\V \in \gamma\mathrm{FIN}_k$ with $T(\V) = \U$, both $T(\V + \U)$ and $T(\U + \V)$ are equal to $\U$. If $k \geq 3$, by :ref{#lem-tetris-ultrafilters}(2), $T(\V + \U) = T(\V) + T(\U) = \U_{k-1} + \U_{k-2} = \U_{k-1}$ by (1) and (2) for $k - 1$, and in the same way $T(\U + \V) = \U_{k-2} + \U_{k-1} = \U_{k-1}$. If $k = 2$, then $\U \in \gamma\mathrm{FIN}_1$ and $T(\V + \U) = T(\U + \V) = T(\V) = \U$ by the case $i = 1$ of :ref{#lem-tetris-ultrafilters}(2).

*Step 2.* Let $S = \{ \V \in \gamma\mathrm{FIN}_k : T(\V) = \U \}$. It is non-empty, because $T$ maps $\gamma\mathrm{FIN}_k$ onto $\gamma\mathrm{FIN}_{k-1}$; closed, as the preimage of a point under a continuous map; and a subsemigroup, since $T(\V + \V') = T(\V) + T(\V') = \U + \U = \U$ (:ref{#lem-tetris-ultrafilters}(2), with $i = j = k \geq 2$). Let $S' = S + \U = \rho_\U(S)$. It is compact, as a continuous image of a compact set. By Step 1, $S' \subseteq S$, and also $\U + S \subseteq S$. It is a subsemigroup: for $\V, \V' \in S$,
$$
(\V + \U) + (\V' + \U) = \bigl(\V + (\U + \V')\bigr) + \U \in S + \U,
$$
since $\U + \V' \in S$ and $S$ is a subsemigroup. By :ref{#thm-ellis-numakura}, $S'$ contains an idempotent $\W$. Since $\W \in S + \U$ and $\U$ is idempotent, $\W + \U = \W$.

*Step 3.* Let $\U_k = \U + \W$. Then $\U_k \in \gamma\mathrm{FIN}_k$ (:ref{#prop-gamma-fin-semigroup}) and $T(\U_k) = \U$ by Step 1, since $\W \in S$. It is idempotent:
$$
\U_k + \U_k = \U + (\W + \U) + \W = \U + \W + \W = \U + \W = \U_k.
$$
It absorbs $\U$: $\U + \U_k = \U + \U + \W = \U_k$, and $\U_k + \U = \U + (\W + \U) = \U + \W = \U_k$. For $i < k - 1$, by (1) for $k - 1$, $\U_i + \U = \U + \U_i = \U$, hence
$$
\U_i + \U_k = (\U_i + \U) + \W = \U_k, \qquad \U_k + \U_i = \U_k + \U + \U_i = \U_k + \U = \U_k.
$$
So (1) and (2) hold up to $k$.
:::

:::quiz[the construction of the ladder]
Why does the proof take an idempotent of $S + \U$ rather than of $\U + S$?

- [x] $S + \U$ is the image of the compact set $S$ under the right translation $\rho_\U$, which is continuous, so it is compact; $\U + S$ is the image under a left translation, which need not be continuous, so $\U + S$ need not be closed.

  The left multiplication by $\U$ is done afterwards, by pure algebra, in Step 3.
- [ ] Because $\U + S$ is not contained in $S$.

  It is, by Step 1.
- [ ] Because $\U + S$ contains no idempotent.

  It may well contain idempotents; the point is that the Ellis–Numakura lemma cannot be applied to a set not known to be closed.

---

Where is the hypothesis $T(\U_j) = \U_{j-1}$ for lower levels used?

- [x] In Step 1, to compute $T(\V + \U_{k-1}) = \U_{k-1} + \U_{k-2} = \U_{k-1}$, which keeps $S + \U_{k-1}$ inside $S$.
- [ ] To show that $S$ is non-empty.

  Non-emptiness uses only that $T$ maps $\gamma\mathrm{FIN}_k$ onto $\gamma\mathrm{FIN}_{k-1}$.
- [ ] To show that $\U_k$ is idempotent.

  Idempotence of $\U_k$ uses $\W + \U = \W$ and the idempotence of $\W$ and $\U$.
:::

## The proof of Gowers' theorem

Fix the ladder $\U_1, \dots, \U_k$ of :ref{#lem-ladder}. Say that a set $B \subseteq \mathrm{FIN}_{\leq k}$ is **large** if $B \cap \mathrm{FIN}_j \in \U_j$ for every $j \leq k$. For $w \in \mathrm{FIN}_{\leq k}$, let $B - w = \{ z : w < z,\ w + z \in B \}$, and let
$$
B^\star = \{ w \in B : B - w \text{ is large} \}.
$$

:::lemma{#lem-large-star}
1. If $B$ is large, then $B^\star$ is large.
2. If $B$ is large and $w \in B^\star$, then $B^\star - w$ is large.
:::

:::proof{of=lem-large-star}
1. Let $1 \leq i, j \leq k$ and $l = \max(i, j)$. Since $B \cap \mathrm{FIN}_l \in \U_l = \U_i + \U_j$ (:ref{#lem-ladder}(1)), we have $(\forall^{\U_i} w)(\forall^{\U_j} z)\, w + z \in B \cap \mathrm{FIN}_l$, that is, $(\forall^{\U_i} w)\, (B - w) \cap \mathrm{FIN}_j \in \U_j$. Intersecting over the finitely many $j$, $(\forall^{\U_i} w)\, B - w$ is large. Together with $B \cap \mathrm{FIN}_i \in \U_i$, this gives $B^\star \cap \mathrm{FIN}_i \in \U_i$.
2. Let $w \in B^\star$. Then $B - w$ is large, so $(B - w)^\star$ is large by (1). We show $(B - w)^\star \subseteq B^\star - w$. Let $z \in (B - w)^\star$: then $w < z$, $w + z \in B$, and $(B - w) - z$ is large. For $v$ with $z < v$, the condition $w < z + v$ follows from $w < z$, so $(B - w) - z = \{ v : z < v,\ w + z + v \in B \} = B - (w + z)$. Hence $w + z \in B$ and $B - (w + z)$ is large, that is, $w + z \in B^\star$, and $z \in B^\star - w$. A superset of a large set is large.
:::

:::theorem[Gowers]{#thm-gowers}
For every finite coloring of $\mathrm{FIN}_k$, there is a block sequence $X$ in $\mathrm{FIN}_k$ such that $[X]$ is monochromatic. In fact, every $A \in \U_k$ contains $[X]$ for some block sequence $X$.
:::

**Intuition.** As in the Galvin–Glazer proof, the block sequence is chosen one element at a time, so that all combinations built so far remain in a set $C$ from which they can be continued. The new element $x$ is added to old combinations in all its forms $T^j(x)$, $j < k$, which live on different levels; the ladder makes this possible. Absorption guarantees that a combination at level $i$ can be continued at every level $j$, and the relation $T^j(\U_k) = \U_{k - j}$ guarantees that one $x$ chosen $\U_k$-almost everywhere has all its tetris images in the right sets.

:::proof{of=thm-gowers}
Let $A \in \U_k$, with $A \subseteq \mathrm{FIN}_k$; for a coloring, take for $A$ the color class that belongs to $\U_k$. The set $B = A \cup \mathrm{FIN}_1 \cup \cdots \cup \mathrm{FIN}_{k-1}$ is large. Let $C = B^\star$, which is large by :ref{#lem-large-star}(1).

We build a block sequence $x_0 < x_1 < \cdots$ in $\mathrm{FIN}_k$ such that, for every $n$, every element of the finite set
$$
\Sigma_n = \{ T^{j_0}(x_{n_0}) + \cdots + T^{j_m}(x_{n_m}) : n_0 < \cdots < n_m \leq n,\ j_0, \dots, j_m < k \}
$$
belongs to $C$. Here no $j_i$ is required to be $0$. Suppose $x_0, \dots, x_{n-1}$ are built with $\Sigma_{n-1} \subseteq C$ (for $n = 0$, $\Sigma_{-1} = \emptyset$). The set
$$
D = C \cap \bigcap_{y \in \Sigma_{n-1}} (C - y)
$$
is large, as a finite intersection of large sets, by :ref{#lem-large-star}(2). For each $j < k$, $T^j(\U_k) = \U_{k-j}$ by :ref{#lem-ladder}(2), and $D \cap \mathrm{FIN}_{k-j} \in \U_{k-j}$, so $(\forall^{\U_k} x)\, T^j(x) \in D$. Also $(\forall^{\U_k} x)\, x_{n-1} < x$, by cofiniteness. Intersecting these $k + 1$ conditions, choose $x_n \in \mathrm{FIN}_k$ with $x_{n-1} < x_n$ and $T^j(x_n) \in D$ for every $j < k$.

The new elements of $\Sigma_n$ are $T^j(x_n)$ and $y + T^j(x_n)$ for $y \in \Sigma_{n-1}$ and $j < k$. The first ones are in $D \subseteq C$. For the others, $T^j(x_n) \in C - y$, so $y + T^j(x_n) \in C$ (the condition $y < T^j(x_n)$ holds since the support of $T^j(x_n)$ is contained in that of $x_n$). So $\Sigma_n \subseteq C$.

Finally, $[X]$ is the union of the sets $\Sigma_n \cap \mathrm{FIN}_k$: an element of $[X]$ has some $j_i = 0$, so it takes the value $k$. Hence $[X] \subseteq C \cap \mathrm{FIN}_k \subseteq B \cap \mathrm{FIN}_k = A$.
:::

:::quiz[the proof of Gowers' theorem]
Why does the induction keep all combinations, at every level, in $C$, and not only those in $\mathrm{FIN}_k$?

- [x] A combination of a lower level, such as $T(x_0)$, can later be completed to an element of $[X]$, such as $T(x_0) + x_1$; to choose $x_1$ we need $C - T(x_0)$ to be large, which holds because $T(x_0) \in C$.
- [ ] Because $A$ contains elements of all levels.

  $A$ is contained in $\mathrm{FIN}_k$; the lower levels are added to $B$ precisely so that they impose no condition.
- [ ] Because $[X]$ contains elements of all levels.

  $[X]$ is contained in $\mathrm{FIN}_k$.

---

Which property of the ladder makes $B^\star \cap \mathrm{FIN}_i \in \U_i$ for every $i$?

- [x] Absorption, $\U_i + \U_j = \U_{\max(i, j)}$: the set $B \cap \mathrm{FIN}_{\max(i, j)}$ is then in $\U_i + \U_j$, which says that $\U_i$-almost every $w$ has $(B - w) \cap \mathrm{FIN}_j \in \U_j$.
- [ ] The relation $T(\U_j) = \U_{j-1}$.

  This is used to choose $x_n$ with all its tetris images in $D$, not for :ref{#lem-large-star}.
- [ ] Only the idempotence of each $\U_i$.

  Idempotence handles $i = j$; the other pairs need absorption.
:::

For $k = 1$, the proof is the variant of the Galvin–Glazer proof given in :ref{#ex-star-lemma}. Over $\mathsf{RCA}_0$, the case $k = 1$ is equivalent to Hindman's theorem (Dzhafarov and Mummert, Proposition 9.9.14), so Gowers' theorem implies $\mathsf{ACA}_0$ (:ref{#thm-hindman-aca}).

::::exercise{#ex-gowers-finite difficulty=2 objective="Derive the finite version of Gowers' theorem by compactness."}
For a finite block sequence $x_0 < \cdots < x_{m-1}$, define $[x_0, \dots, x_{m-1}]$ as in :ref{#def-combinatorial-subspace}. Show that for all $k, m, r$ there is $N$ such that for every $r$-coloring of the elements of $\mathrm{FIN}_k$ with support in $\{ 0, \dots, N - 1 \}$, there is a block sequence $x_0 < \cdots < x_{m-1}$ of such elements with $[x_0, \dots, x_{m-1}]$ monochromatic.

:::solution
Suppose not, and for each $N$ let $c_N$ be a bad coloring of the elements with support in $\{ 0, \dots, N - 1 \}$, extended by $0$ to all of $\mathrm{FIN}_k$. The set $r^{\mathrm{FIN}_k}$ is compact (a product of finite spaces over a countable set), so the sequence $(c_N)$ has a limit point $c$, for instance $c = p\text{-}\lim_N c_N$ for a nonprincipal ultrafilter $p$. By :ref{#thm-gowers}, there is a block sequence $X$ with $[X]$ monochromatic for $c$; in particular $[x_0, \dots, x_{m-1}]$ is monochromatic. This finite set is contained in the set $F$ of elements with support in $\{ 0, \dots, M - 1 \}$ for some $M$. Since $c$ is a limit point, some $c_N$ with $N \geq M$ agrees with $c$ on $F$, and then $[x_0, \dots, x_{m-1}]$ is monochromatic for $c_N$, a contradiction.
:::
::::

## Notes and references

The theorem and the ladder of idempotents are due to Gowers (1992). We follow Todorcevic, Section 2.3 (Lemmas 2.23 and 2.24, Theorem 2.22). Todorcevic's construction of the ladder takes $\U_k = \U_{k-1} + \V + \U_{k-1}$ where $\W = \V + \U_{k-1}$ is an idempotent of $S + \U_{k-1}$; since $\W + \U_{k-1} = \W$, this is the same ultrafilter $\U_{k-1} + \W$ as here. The formulation of the proof of the theorem through large sets and the operation $B \mapsto B^\star$ is written for this course; it follows the same pattern as the proof of Todorcevic.

There are many extensions. The approximate theorem for $\mathrm{FIN}_{\pm k}$ (functions with values in $\{ -k, \dots, k \}$) is stated in the next lesson. Kawach (2019) proved an infinite-dimensional version of the $\mathrm{FIN}_{\pm k}$ theorem. Gowers' theorem is also the starting point of Todorcevic's theory of Ramsey spaces of block sequences (Todorcevic, Chapter 5).

- W. T. Gowers, *Lipschitz functions on classical spaces*, European Journal of Combinatorics 13 (1992), 141–151.
- S. Todorcevic, *Introduction to Ramsey Spaces*, Princeton University Press, 2010, Section 2.3.
- J. Kawach, *An infinite-dimensional version of Gowers' $\mathrm{FIN}_{\pm k}$ theorem*, preprint, arXiv:1905.02160, 2019.

:::::exercises
::::exercise{#ex-ladder-order difficulty=1 objective="Read the conditions of the ladder in terms of the order of idempotents." lessons="hindman-theorem/idempotents"}
Show that condition (1) of :ref{#lem-ladder} says that $\U_k \leq \U_{k-1} \leq \cdots \leq \U_1$ in the order of idempotents of $\gamma\mathrm{FIN}_{\leq k}$. Can $\U_1$ and $\U_2$ be equal?

:::solution
By definition, $e \leq f$ means $e = e + f = f + e$. Condition (1) with $i < j$ reads $\U_j = \U_j + \U_i = \U_i + \U_j$, that is, $\U_j \leq \U_i$. They are distinct, since $\U_1 \in \gamma\mathrm{FIN}_1$ and $\U_2 \in \gamma\mathrm{FIN}_2$, and these sets are disjoint ($\mathrm{FIN}_1 \cap \mathrm{FIN}_2 = \emptyset$).
:::
::::

::::exercise{#ex-gowers-two-colorings difficulty=2 objective="Use a single ladder for countably many colorings, in the tail sense." lessons="hindman-theorem/finite-sums"}
Let $(c_l)_{l \in \nat}$ be finite colorings of $\mathrm{FIN}_k$. Show that there is a block sequence $X = (x_n)$ such that for every $l$, $[(x_n)_{n \geq l}]$ is monochromatic for $c_l$.

:::solution
Let $A_l$ be the color class of $c_l$ that belongs to $\U_k$, and $B_l = A_l \cup \mathrm{FIN}_{< k}$, where $\mathrm{FIN}_{< k} = \mathrm{FIN}_1 \cup \cdots \cup \mathrm{FIN}_{k-1}$. Run the proof of :ref{#thm-gowers} with a changing target. Let $C_0 = B_0^\star$, and at step $n$ require, instead of membership in $C$, that every element of $\Sigma_n$ whose first index $n_0$ satisfies $n_0 \geq l$ belongs to $C_l = (B_0 \cap \cdots \cap B_l)^\star$, for all $l \leq n$. At step $n$, the set $D = \bigcap_{l \leq n} \bigl( C_l \cap \bigcap \{ C_l - y : y \in \Sigma_{n-1},\ y \text{ has first index} \geq l \} \bigr)$ is large, by :ref{#lem-large-star}, and $x_n$ is chosen with $T^j(x_n) \in D$ for all $j < k$; the induction goes through as before for each $l$ separately. Then $[(x_n)_{n \geq l}] \subseteq C_l \cap \mathrm{FIN}_k \subseteq A_l$.
:::
::::
:::::
