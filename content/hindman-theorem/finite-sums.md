---
title: Hindman's theorem
summary: Hindman's theorem, by the Galvin–Glazer proof from an idempotent ultrafilter, with apart sequences and the finite unions theorem.
duration: 35
prerequisites: [idempotents]
---

Ramsey's theorem colors pairs and finds a set on which all pairs agree. Hindman's theorem colors numbers and finds an infinite set on which all finite sums agree. The sums of different subsets are not independent of each other ($x + y$ and $y + z$ share $y$), and this makes the theorem much harder than Ramsey's: it was conjectured by Graham and Rothschild and proved by Hindman in 1974, by an intricate combinatorial argument. This lesson gives the proof of Galvin and Glazer (1975), which takes a few lines once idempotent ultrafilters are available. An idempotent $p$ satisfies "for $p$-almost all $x$, for $p$-almost all $y$, $x + y$ is in $A$" for every $A \in p$, and this is exactly what is needed to choose the elements of the infinite set one at a time.

## Statement

For a set $I \subseteq \nat$, let $\mathrm{FS}(I)$ be the set of sums $\sum_{x \in F} x$ over the non-empty finite sets $F \subseteq I$. For a sequence $(x_n)$, $\mathrm{FS}((x_n)_n)$ is the set of sums $\sum_{n \in F} x_n$ over non-empty finite sets $F$ of indices.

:::theorem[Hindman]{#thm-hindman}
For every $k \geq 1$ and every coloring $c : \nat \to k$, there is an infinite set $I \subseteq \nat$ such that $c$ is constant on $\mathrm{FS}(I)$.
:::

:::example{#ex-hindman-colorings}
1. Color $x \geq 1$ by the parity of the number of $1$s in its binary expansion, and $0$ arbitrarily. The set $I = \{ 3 \cdot 4^n : n \in \nat \}$ works: the binary expansions $11, 1100, 110000, \dots$ of its elements have disjoint supports, so a sum of $m$ of them has $2m$ ones, and $\mathrm{FS}(I)$ is monochromatic of color "even".
2. Color $x \geq 1$ by the parity of the position $\lambda(x)$ of its lowest binary digit $1$. The set $I = \{ 4^n : n \in \nat \}$ works: a sum of distinct powers of $4$ has its lowest digit at position $2n$, where $4^n$ is the smallest term, so all of $\mathrm{FS}(I)$ has color "even". With infinitely many colors the theorem fails: for $c(x) = \lambda(x)$, no two positive numbers $x \neq y$ satisfy $c(x) = c(y) = c(x + y)$ (:ref{#ex-hindman-infinite-colors}).
:::

The theorem for one coloring gives at once a set that works for finitely many colorings $c_0, \dots, c_{m-1}$: apply it to the product coloring $x \mapsto (c_0(x), \dots, c_{m-1}(x))$ with $k_0 \cdots k_{m-1}$ colors.

## The Galvin–Glazer proof

By :ref{#cor-idempotent-ultrafilters}, there is an idempotent $p \in \nat^*$. For such a $p$ and $A \subseteq \nat$,
$$
A \in p \iff A \in p + p \iff (\forall^p x)(\forall^p y)\ x + y \in A.
$$

:::theorem[Galvin–Glazer]{#thm-galvin-glazer}
Let $p \in \nat^*$ be idempotent and $A \in p$. There is a strictly increasing sequence $(x_n)$ with $\mathrm{FS}((x_n)_n) \subseteq A$.
:::

**Intuition.** Choose $x_0 \in A$ such that $A - x_0$ is still in $p$; this is possible for $p$-almost all $x_0$. Then shrink $A$ to $A_1 = A \cap (A - x_0)$: future elements chosen in $A_1$ lie in $A$, and adding $x_0$ to them stays in $A$. The new set $A_1$ is again in $p$, and idempotence lets us start again with $A_1$. The sums of later elements must then stay in $A_1$, which is what the induction maintains.

:::proof{of=thm-galvin-glazer}
We build $x_0 < x_1 < \cdots$ and sets $A = P_0 \supseteq P_1 \supseteq \cdots$ in $p$ such that $x_n \in P_n$ and
$$
P_{n+1} = \{ y \in P_n : x_n + y \in P_n \} = P_n \cap (P_n - x_n).
$$
Suppose $P_n \in p$ is given. Since $p = p + p$, we have $(\forall^p x)(\forall^p y)\, x + y \in P_n$, that is, $(\forall^p x)\, P_n - x \in p$. Together with $(\forall^p x)\, x \in P_n$ and $(\forall^p x)\, x > x_{n-1}$ (a cofinite condition), the set of $x$ satisfying all three is in $p$, hence non-empty. Let $x_n$ be such an $x$. Then $P_{n+1} = P_n \cap (P_n - x_n) \in p$.

*Claim:* for $n_0 < n_1 < \cdots < n_m$, $x_{n_0} + \cdots + x_{n_m} \in P_{n_0}$. By induction on $m$. For $m = 0$, $x_{n_0} \in P_{n_0}$. For $m > 0$, let $y = x_{n_1} + \cdots + x_{n_m}$. By the induction hypothesis $y \in P_{n_1}$, and $P_{n_1} \subseteq P_{n_0 + 1}$ since $n_1 \geq n_0 + 1$ and the sets decrease. By definition of $P_{n_0 + 1}$, $x_{n_0} + y \in P_{n_0}$.

Every element of $\mathrm{FS}((x_n)_n)$ is such a sum, so it lies in some $P_{n_0} \subseteq P_0 = A$.
:::

:::proof{of=thm-hindman}
Let $p \in \nat^*$ be idempotent. The color classes $c^{-1}(i)$, $i < k$, cover $\nat$, so one of them belongs to $p$ (:ref{#prop-ultrafilter-basic}). Apply :ref{#thm-galvin-glazer} to it, and let $I = \{ x_n : n \in \nat \}$; the $x_n$ are distinct, so $\mathrm{FS}(I) = \mathrm{FS}((x_n)_n)$.
:::

:::quiz[the Galvin–Glazer construction]
Where is the idempotence of $p$ used?

- [x] To find $x_n \in P_n$ with $P_n - x_n \in p$: the set of such $x$ belongs to $p$ because $P_n \in p + p$.

  For a non-idempotent $p$, the set $\{ x : P_n - x \in p \}$ is in $p$ only if $P_n \in p + p$, which may fail.
- [ ] To show that $P_{n+1} \subseteq P_n$.

  This is immediate from the definition.
- [ ] To make the $x_n$ distinct.

  Distinctness comes from the nonprincipality of $p$ (members of $p$ are infinite).

---

In the claim, why is it important that the sets $P_n$ decrease?

- [x] The sum $y$ of the later elements lies in $P_{n_1}$, and the definition of $P_{n_0 + 1}$ only speaks of elements of $P_{n_0 + 1}$; the inclusion $P_{n_1} \subseteq P_{n_0 + 1}$ connects the two.
- [ ] To make the sets $P_n$ belong to $p$.

  Membership in $p$ comes from idempotence and closure under intersections.
- [ ] To make the sequence $(x_n)$ increasing.

  This is ensured separately by the cofinite condition $x > x_{n-1}$.
:::

A converse holds: the sets containing an $\mathrm{FS}$-set are exactly the members of idempotents.

:::theorem{#thm-fs-idempotent}
Let $(x_n)$ be a strictly increasing sequence of positive integers. There is an idempotent $p \in \nat^*$ with $\mathrm{FS}((x_n)_{n \geq m}) \in p$ for every $m$. Consequently, a set $A \subseteq \nat$ contains $\mathrm{FS}((x_n)_n)$ for some strictly increasing sequence if and only if $A$ belongs to some idempotent of $\nat^*$.
:::

:::proof{of=thm-fs-idempotent}
Let $B_m = \mathrm{FS}((x_n)_{n \geq m})$ and $T = \bigcap_m \overline{B_m}$, a closed subset of $\beta\nat$. It is non-empty, since the closed sets $\overline{B_m}$ decrease and $\beta\nat$ is compact. Each $p \in T$ is nonprincipal, because $B_m \in p$ and every element of $B_m$ is at least $x_m$, which tends to infinity.

*$T$ is a subsemigroup.* Let $p, q \in T$ and $m \in \nat$. Let $x \in B_m$, say $x = \sum_{n \in F} x_n$ with $F \subseteq [m, \infty)$ finite, and let $l = \max F + 1$. For $y \in B_l$, say $y = \sum_{n \in G} x_n$ with $G \subseteq [l, \infty)$, the sets $F$ and $G$ are disjoint, so $x + y = \sum_{n \in F \cup G} x_n \in B_m$. Hence $B_l \subseteq B_m - x$, and $B_m - x \in q$. This holds for every $x \in B_m$, and $B_m \in p$, so $B_m \in p + q$. As $m$ is arbitrary, $p + q \in T$.

By :ref{#thm-ellis-numakura}, $T$ contains an idempotent. The equivalence follows with :ref{#thm-galvin-glazer}: if $A \supseteq \mathrm{FS}((x_n)_n) = B_0$, then $A$ belongs to the idempotent just found.
:::

::::exercise{#ex-fs-partition-regular difficulty=2 objective="Use the characterization by idempotents to show that FS-sets are partition regular."}
Let $(x_n)$ be strictly increasing and positive, and let $\mathrm{FS}((x_n)_n) = C_0 \cup \cdots \cup C_{k-1}$. Show that some $C_i$ contains $\mathrm{FS}((y_n)_n)$ for a strictly increasing sequence $(y_n)$ with $\mathrm{FS}((y_n)_n) \subseteq \mathrm{FS}((x_n)_n)$. Why does Hindman's theorem applied to the coloring $x \mapsto i$ for $x \in C_i$ not give this directly?

:::solution
By :ref{#thm-fs-idempotent}, there is an idempotent $p \in \nat^*$ with $\mathrm{FS}((x_n)_n) \in p$. One of the $C_i$ belongs to $p$, and :ref{#thm-galvin-glazer} gives a sequence with $\mathrm{FS}((y_n)_n) \subseteq C_i \subseteq \mathrm{FS}((x_n)_n)$. Hindman's theorem applies to colorings of all of $\nat$; extending the coloring by an extra color on $\nat \setminus \mathrm{FS}((x_n)_n)$ could produce a monochromatic $\mathrm{FS}$-set in the extra color, outside $\mathrm{FS}((x_n)_n)$. The ultrafilter proof localizes the theorem to any member of an idempotent.
:::
::::

## Apart sequences and finite unions

The sums of a sequence can carry: $3 + 5 = 8$ shares no binary digit with $3$ or $5$. Solutions of Hindman's theorem can always be thinned to sequences in which no carries occur. For $x \geq 1$, let $b(x)$ be the set of positions of the digits $1$ in the binary expansion of $x$, so that $x = \sum_{i \in b(x)} 2^i$, and let $\lambda(x) = \min b(x)$ and $\mu(x) = \max b(x)$.

:::definition{#def-apart}
A sequence $(y_n)$ of positive integers is **apart** if $\mu(y_n) < \lambda(y_{n+1})$ for every $n$.
:::

For an apart sequence, the binary supports are consecutive blocks, and $b(\sum_{n \in F} y_n) = \bigcup_{n \in F} b(y_n)$: sums are unions of blocks.

:::figure[The apart sequence $3, 12, 96$, shown by binary digits, least significant on the left. The binary supports are consecutive blocks, and the sum $3 + 96 = 99$ has no carry: its support is the union of the supports of $3$ and $96$.]
<svg class="fig" viewBox="0 0 600 230" width="600" role="img" aria-label="Binary digits, least significant on the left, of an apart sequence 3, 12, 96 and of the sum 3 + 96 = 99: the supports of 3, 12 and 96 are consecutive blocks, and the support of 99 is the union of those of 3 and 96"><text x="155.0" y="22" text-anchor="middle" class="label">0</text><text x="185.0" y="22" text-anchor="middle" class="label">1</text><text x="215.0" y="22" text-anchor="middle" class="label">2</text><text x="245.0" y="22" text-anchor="middle" class="label">3</text><text x="275.0" y="22" text-anchor="middle" class="label">4</text><text x="305.0" y="22" text-anchor="middle" class="label">5</text><text x="335.0" y="22" text-anchor="middle" class="label">6</text><text x="365.0" y="22" text-anchor="middle" class="label">7</text><text x="128" y="52" text-anchor="end" class="math">y<tspan class="mrm" font-size="11" dy="4">0</tspan><tspan dy="-4" class="mrm"> = 3</tspan></text><rect x="140" y="32" width="30" height="30" class="cell soft-fill"/><text x="155.0" y="52" text-anchor="middle" class="mrm">1</text><rect x="170" y="32" width="30" height="30" class="cell soft-fill"/><text x="185.0" y="52" text-anchor="middle" class="mrm">1</text><rect x="200" y="32" width="30" height="30" class="cell"/><text x="215.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="230" y="32" width="30" height="30" class="cell"/><text x="245.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="260" y="32" width="30" height="30" class="cell"/><text x="275.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="290" y="32" width="30" height="30" class="cell"/><text x="305.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="320" y="32" width="30" height="30" class="cell"/><text x="335.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="350" y="32" width="30" height="30" class="cell"/><text x="365.0" y="52" text-anchor="middle" class="mrm">0</text><text x="128" y="94" text-anchor="end" class="math">y<tspan class="mrm" font-size="11" dy="4">1</tspan><tspan dy="-4" class="mrm"> = 12</tspan></text><rect x="140" y="74" width="30" height="30" class="cell"/><text x="155.0" y="94" text-anchor="middle" class="mrm">0</text><rect x="170" y="74" width="30" height="30" class="cell"/><text x="185.0" y="94" text-anchor="middle" class="mrm">0</text><rect x="200" y="74" width="30" height="30" class="cell soft-fill"/><text x="215.0" y="94" text-anchor="middle" class="mrm">1</text><rect x="230" y="74" width="30" height="30" class="cell soft-fill"/><text x="245.0" y="94" text-anchor="middle" class="mrm">1</text><rect x="260" y="74" width="30" height="30" class="cell"/><text x="275.0" y="94" text-anchor="middle" class="mrm">0</text><rect x="290" y="74" width="30" height="30" class="cell"/><text x="305.0" y="94" text-anchor="middle" class="mrm">0</text><rect x="320" y="74" width="30" height="30" class="cell"/><text x="335.0" y="94" text-anchor="middle" class="mrm">0</text><rect x="350" y="74" width="30" height="30" class="cell"/><text x="365.0" y="94" text-anchor="middle" class="mrm">0</text><text x="128" y="136" text-anchor="end" class="math">y<tspan class="mrm" font-size="11" dy="4">2</tspan><tspan dy="-4" class="mrm"> = 96</tspan></text><rect x="140" y="116" width="30" height="30" class="cell"/><text x="155.0" y="136" text-anchor="middle" class="mrm">0</text><rect x="170" y="116" width="30" height="30" class="cell"/><text x="185.0" y="136" text-anchor="middle" class="mrm">0</text><rect x="200" y="116" width="30" height="30" class="cell"/><text x="215.0" y="136" text-anchor="middle" class="mrm">0</text><rect x="230" y="116" width="30" height="30" class="cell"/><text x="245.0" y="136" text-anchor="middle" class="mrm">0</text><rect x="260" y="116" width="30" height="30" class="cell"/><text x="275.0" y="136" text-anchor="middle" class="mrm">0</text><rect x="290" y="116" width="30" height="30" class="cell soft-fill"/><text x="305.0" y="136" text-anchor="middle" class="mrm">1</text><rect x="320" y="116" width="30" height="30" class="cell soft-fill"/><text x="335.0" y="136" text-anchor="middle" class="mrm">1</text><rect x="350" y="116" width="30" height="30" class="cell"/><text x="365.0" y="136" text-anchor="middle" class="mrm">0</text><line x1="140" y1="164" x2="380" y2="164" class="muted-stroke" stroke-width="1"/><text x="128" y="192" text-anchor="end" class="math">y<tspan class="mrm" font-size="11" dy="4">0</tspan><tspan dy="-4" class="mrm"> + </tspan>y<tspan class="mrm" font-size="11" dy="4">2</tspan><tspan dy="-4" class="mrm"> = 99</tspan></text><rect x="140" y="172" width="30" height="30" class="cell soft-fill"/><text x="155.0" y="192" text-anchor="middle" class="mrm">1</text><rect x="170" y="172" width="30" height="30" class="cell soft-fill"/><text x="185.0" y="192" text-anchor="middle" class="mrm">1</text><rect x="200" y="172" width="30" height="30" class="cell"/><text x="215.0" y="192" text-anchor="middle" class="mrm">0</text><rect x="230" y="172" width="30" height="30" class="cell"/><text x="245.0" y="192" text-anchor="middle" class="mrm">0</text><rect x="260" y="172" width="30" height="30" class="cell"/><text x="275.0" y="192" text-anchor="middle" class="mrm">0</text><rect x="290" y="172" width="30" height="30" class="cell soft-fill"/><text x="305.0" y="192" text-anchor="middle" class="mrm">1</text><rect x="320" y="172" width="30" height="30" class="cell soft-fill"/><text x="335.0" y="192" text-anchor="middle" class="mrm">1</text><rect x="350" y="172" width="30" height="30" class="cell"/><text x="365.0" y="192" text-anchor="middle" class="mrm">0</text><text x="394" y="192" class="label">no carry: union of blocks</text></svg>
:::

:::lemma{#lem-apart}
Let $I$ be an infinite set of positive integers. There are finite non-empty sets $F_0 < F_1 < \cdots$ contained in $I$ (every element of $F_n$ is smaller than every element of $F_{n+1}$) such that the sequence $y_n = \sum_{x \in F_n} x$ is apart. The sets $F_n$ can be found computably in $I$. Then $\mathrm{FS}((y_n)_n) \subseteq \mathrm{FS}(I)$.
:::

:::proof{of=lem-apart}
*Claim:* for every $m$ and every infinite set $J$ of positive integers, there is a non-empty finite $F \subseteq J$ with $\lambda(\sum F) \geq m$. Indeed, by the pigeonhole principle, $2^m$ elements of $J$ have the same residue $r$ modulo $2^m$; their sum is positive and congruent to $2^m r \equiv 0$ modulo $2^m$, so its lowest binary digit is at position at least $m$.

Let $F_0 = \{ \min I \}$. Given $F_n$, apply the claim to $J = \{ x \in I : x > \max F_n \}$ and $m = \mu(y_n) + 1$, and let $F_{n+1}$ be the first suitable set found in a fixed computable enumeration of the finite sets. Then $F_n < F_{n+1}$ and $\lambda(y_{n+1}) > \mu(y_n)$. A finite union of the $F_n$ is a finite subset of $I$, and the sets $F_n$ are disjoint, so $\sum_{n \in G} y_n = \sum_{x \in \bigcup_{n \in G} F_n} x \in \mathrm{FS}(I)$.
:::

Let $\mathrm{FIN}$ be the set of non-empty finite subsets of $\nat$, and write $s < t$ for $s, t \in \mathrm{FIN}$ if $\max s < \min t$. A **block sequence** is a sequence $s_0 < s_1 < \cdots$ in $\mathrm{FIN}$, and $\mathrm{FU}((s_n)_n)$ is the set of unions $\bigcup_{n \in G} s_n$ over non-empty finite sets $G$.

:::corollary[Finite unions theorem]{#cor-finite-unions}
For every coloring $c : \mathrm{FIN} \to k$, there is a block sequence $(s_n)$ such that $c$ is constant on $\mathrm{FU}((s_n)_n)$.
:::

:::proof{of=cor-finite-unions}
Define $d : \nat \to k$ by $d(x) = c(b(x))$ for $x \geq 1$, and $d(0) = 0$. By :ref{#thm-hindman}, there is an infinite $I$ with $d$ constant on $\mathrm{FS}(I)$; removing $0$, we may assume $I$ consists of positive integers. By :ref{#lem-apart}, there is an apart sequence $(y_n)$ with $\mathrm{FS}((y_n)_n) \subseteq \mathrm{FS}(I)$. Let $s_n = b(y_n)$. Apartness says $s_n < s_{n+1}$, and $\bigcup_{n \in G} s_n = b(\sum_{n \in G} y_n)$, so $c(\bigcup_{n \in G} s_n) = d(\sum_{n \in G} y_n)$, which is constant.
:::

The finite unions theorem is the case $k = 1$ of Gowers' theorem, proved in the course `gowers-theorem` directly from idempotent ultrafilters on $\mathrm{FIN}$: identify a finite set with its characteristic function, a function $\nat \to \{ 0, 1 \}$ with finite support, and unions of blocks with sums. Conversely, Hindman's theorem follows from the finite unions theorem by the binary expansion (:ref{#ex-fu-implies-hindman}). Hindman's theorem is also the case of dimension one of the Milliken–Taylor theorem, which colors pairs $s < t$ of finite sets and finds a block sequence on which the color of $(\bigcup_{n \in G} s_n, \bigcup_{n \in H} s_n)$, $G < H$, is constant; its proof combines the arguments of :ref{#thm-galvin-glazer} and :ref{#thm-ramsey-ultrafilter} (Hindman and Strauss, Section 18.1, Theorem 18.7).

## Notes and references

Hindman proved the theorem in 1974, answering a conjecture of Graham and Rothschild; Baumgartner gave a shorter combinatorial proof the same year. The ultrafilter proof was found by Galvin and Glazer in 1975 and never published by them; it first appeared in Comfort's survey (1977). Hindman and Strauss, Section 5.6, tell the story: Galvin had asked around 1970 whether an "almost translation invariant" ultrafilter exists, knowing that it would prove the conjecture, and Glazer observed in 1975 that an idempotent in $\nat^*$ is one. Apart sequences and the derivation of the finite unions theorem follow Dzhafarov and Mummert, Section 9.9.1.

- N. Hindman, *Finite sums from sequences within cells of a partition of $\mathbb N$*, Journal of Combinatorial Theory, Series A 17 (1974), 1–11.
- J. E. Baumgartner, *A short proof of Hindman's theorem*, Journal of Combinatorial Theory, Series A 17 (1974), 384–386.
- W. W. Comfort, *Ultrafilters: some old and some new results*, Bulletin of the AMS 83 (1977), 417–455.
- N. Hindman and D. Strauss, *Algebra in the Stone–Čech Compactification*, second edition, de Gruyter, 2012, Section 5.2 (Theorem 5.8, Corollaries 5.9 and 5.10, Theorem 5.12) and Lemma 4.14.
- S. Todorcevic, *Introduction to Ramsey Spaces*, Princeton University Press, 2010, Section 2.2 (Theorem 2.20, Corollary 2.21).
- D. D. Dzhafarov and C. Mummert, *Reverse Mathematics: Problems, Reductions, and Proofs*, Springer, 2022, Section 9.9.1 (Corollary 9.9.8, Proposition 9.9.14).

:::::exercises
::::exercise{#ex-hindman-infinite-colors difficulty=1 objective="See that Hindman's theorem fails for infinitely many colors."}
Let $c(x) = \lambda(x)$ for $x \geq 1$ and $c(0) = 0$. Show that there are no $x \neq y$, both positive, with $c(x) = c(y) = c(x + y)$. Conclude that Hindman's theorem fails for colorings with infinitely many colors.

:::solution
If $\lambda(x) = \lambda(y) = l$, then $x = 2^l(2a + 1)$ and $y = 2^l(2b + 1)$, so $x + y = 2^{l+1}(a + b + 1)$ and $\lambda(x + y) \geq l + 1$. So $c(x) = c(y)$ forces $c(x + y) \neq c(x)$. An infinite set $I$ with $c$ constant on $\mathrm{FS}(I)$ would contain two distinct positive elements $x, y$ with $x + y \in \mathrm{FS}(I)$, which is impossible.
:::
::::

::::exercise{#ex-star-lemma difficulty=2 objective="Prove the lemma behind the usual presentation of the Galvin–Glazer proof."}
Let $p$ be an idempotent of $\beta\nat$ and $A \in p$. Let $A^\star = \{ x \in A : A - x \in p \}$. Show that $A^\star \in p$ and that $A^\star - x \in p$ for every $x \in A^\star$. Use this to give a variant of the proof of :ref{#thm-galvin-glazer} in which every $x_n$ is chosen in $A^\star$.

:::solution
$A \in p = p + p$ means $\{ x : A - x \in p \} \in p$, so $A^\star = A \cap \{ x : A - x \in p \} \in p$. Let $x \in A^\star$ and $B = A - x \in p$. Then $B^\star \in p$. If $y \in B^\star$, then $y \in B$, so $x + y \in A$, and $B - y \in p$, where $B - y = \{ z : x + y + z \in A \} = A - (x + y)$; so $x + y \in A^\star$, that is, $y \in A^\star - x$. Hence $B^\star \subseteq A^\star - x$, and $A^\star - x \in p$.

For the variant, choose $x_0 \in A^\star$, and $x_{n+1} \in A^\star \cap \bigcap_{y \in \mathrm{FS}(x_0, \dots, x_n)} (A^\star - y)$ with $x_{n+1} > x_n$; this set is in $p$ by the first part, as a finite intersection. By induction on $n$, $\mathrm{FS}(x_0, \dots, x_n) \subseteq A^\star$: the new sums are $x_{n+1}$ and $y + x_{n+1}$ for $y \in \mathrm{FS}(x_0, \dots, x_n)$, both in $A^\star$ by the choice of $x_{n+1}$. So $\mathrm{FS}((x_n)_n) \subseteq A^\star \subseteq A$.
:::
::::

::::exercise{#ex-fu-implies-hindman difficulty=2 objective="Derive Hindman's theorem from the finite unions theorem through binary expansions."}
Deduce :ref{#thm-hindman} from :ref{#cor-finite-unions}.

:::solution
Let $c : \nat \to k$. Define $d : \mathrm{FIN} \to k$ by $d(s) = c(\sum_{i \in s} 2^i)$. Let $(s_n)$ be a block sequence on whose finite unions $d$ is constant, and $y_n = \sum_{i \in s_n} 2^i$. For a finite non-empty $G$, the sets $s_n$, $n \in G$, are disjoint, so $\sum_{n \in G} y_n = \sum_{i \in \bigcup_{n \in G} s_n} 2^i$, and $c(\sum_{n \in G} y_n) = d(\bigcup_{n \in G} s_n)$ is constant. The $y_n$ are strictly increasing, since $s_n < s_{n+1}$; take $I = \{ y_n : n \in \nat \}$.
:::
::::

::::exercise{#ex-hindman-two-colorings difficulty=2 objective="Strengthen the conclusion of Hindman's theorem with ultrafilters: one sequence for countably many colorings, in a tail sense."}
Let $(c_j)_{j \in \nat}$ be a sequence of colorings $c_j : \nat \to 2$. Show that there is a strictly increasing sequence $(x_n)$ such that for every $j$, $c_j$ is constant on $\mathrm{FS}((x_n)_{n \geq j})$.

:::solution
Let $p \in \nat^*$ be idempotent, and for each $j$ let $C_j$ be the color class of $c_j$ that belongs to $p$. Run the construction of :ref{#thm-galvin-glazer} with $P_0 = C_0$, but at step $n$ intersect with the next color class: let $x_n \in P_n$ with $P_n - x_n \in p$ and $x_n > x_{n-1}$, and $P_{n+1} = P_n \cap (P_n - x_n) \cap C_{n+1}$, which is in $p$. The sets still decrease, and the claim of the proof shows that a sum $x_{n_0} + \cdots + x_{n_m}$ lies in $P_{n_0}$. For $n_0 \geq j$, $P_{n_0} \subseteq P_j \subseteq C_j$ (since $P_j \subseteq C_j$ for $j \geq 1$ by construction, and $P_0 = C_0$). So $\mathrm{FS}((x_n)_{n \geq j}) \subseteq C_j$. This statement is the iterated Hindman theorem of the next lesson, whose strength in reverse mathematics is open.
:::
::::
:::::
