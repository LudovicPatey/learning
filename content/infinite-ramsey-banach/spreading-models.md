---
title: Spreading models
summary: Every bounded sequence in a Banach space has a subsequence whose norms on far-out finite combinations converge, defining a spreading model (Brunel–Sucheston); the proof applies Ramsey's theorem for k-tuples for every k and diagonalizes.
duration: 45
prerequisites: [galvin-prikry]
---

An infinite-dimensional Banach space can be very far from the classical spaces $\ell_p$ and $c_0$, but its sequences have an asymptotic structure that is more regular than the space itself. Given a bounded sequence $(x_n)$, look at the norms $\|a_1 x_{n_1} + \cdots + a_k x_{n_k}\|$ for fixed coefficients and indices $n_1 < \cdots < n_k$ tending to infinity. These numbers need not converge, but Ramsey's theorem shows that they do along a subsequence, simultaneously for all $k$ and all coefficients. The limits define a norm on finite sequences that is invariant under spreading the support, the **spreading model** of the subsequence. This is the first application of Ramsey theory to Banach spaces, due to Brunel and Sucheston (1974), and the technique (color $k$-tuples by a discretized quantity, take homogeneous sets, diagonalize) is used repeatedly in the theory.

**Conventions.** Banach spaces are real. A sequence $(x_n)$ is **bounded** if $C = \sup_n \|x_n\| < \infty$, and **seminormalized** if moreover $\inf_n \|x_n\| > 0$. It is **weakly null** if $\varphi(x_n) \to 0$ for every $\varphi \in X^*$. Two sequences $(x_n)$ and $(y_n)$ are **$K$-equivalent**, for $K \geq 1$, if $K^{-1} \|\sum a_n y_n\| \leq \|\sum a_n x_n\| \leq K \|\sum a_n y_n\|$ for all finitely supported scalars $(a_n)$, and **equivalent** if they are $K$-equivalent for some $K$. A sequence is **basic** if it is a Schauder basis of its closed linear span. If $(x_n)$ is a basis, **block vectors** of it are non-zero finite combinations $u_1, u_2, \dots$ with successive supports, $\max \mathrm{supp}(u_i) < \min \mathrm{supp}(u_{i+1})$, written $u_1 < u_2 < \cdots$. We use one fact of functional analysis, a consequence of the Hahn–Banach theorem.

:::fact[Mazur's lemma]{#fact-mazur}
If $(x_n)$ is weakly null, then for every $\varepsilon > 0$ and every $N$ there is a convex combination $\sum_{n \in F} \lambda_n x_n$, with $F$ finite and $\min F \geq N$, of norm less than $\varepsilon$.
:::

Indeed, $0$ is in the weak closure of $\{ x_n : n \geq N \}$, hence in the weak closure of its convex hull, which equals its norm closure since convex sets have the same closure in the norm and in the weak topology.

## Spreading models

Let $c_{00}$ be the space of finitely supported real sequences, with unit vectors $(e_i)_{i \geq 1}$.

:::definition{#def-spreading-model}
A bounded sequence $(y_n)$ in a Banach space $X$ **generates a spreading model** if for every $k \geq 1$ and $a = (a_1, \dots, a_k) \in \RR^k$, the limit
$$
\Bigl\| \sum_{i = 1}^k a_i e_i \Bigr\|_S = \lim_{\substack{n_1 < \cdots < n_k \\ n_1 \to \infty}} \Bigl\| \sum_{i = 1}^k a_i y_{n_i} \Bigr\|
$$
exists, in the sense that for every $\varepsilon > 0$ there is $N$ such that the norm on the right is within $\varepsilon$ of the limit whenever $N \leq n_1 < \cdots < n_k$. The function $\| \cdot \|_S$ on $c_{00}$ is the **spreading model** of $(y_n)$.
:::

The limit does not depend on how many trailing zeros are written: a vector $\sum_{i \leq k} a_i e_i$ with $a_k = 0$ gives the same limit with $k$ or with $k - 1$ terms.

:::proposition{#prop-spreading-seminorm}
Let $(y_n)$ generate a spreading model $\| \cdot \|_S$, with $C = \sup_n \|y_n\|$.
1. $\| \cdot \|_S$ is a seminorm on $c_{00}$, and $\| \sum_i a_i e_i \|_S \leq C \sum_i |a_i|$.
2. It is **spreading**: $\| \sum_{i \leq k} a_i e_{p_i} \|_S = \| \sum_{i \leq k} a_i e_i \|_S$ for all $p_1 < \cdots < p_k$.
3. Every subsequence of $(y_n)$ generates the same spreading model.
:::

:::proof{of=prop-spreading-seminorm}
1. For fixed indices $n_1 < \cdots < n_k$, the map $a \mapsto \|\sum a_i y_{n_i}\|$ is a seminorm bounded by $C \sum |a_i|$; these properties are preserved by limits.
2. The vector $\sum_{i \leq k} a_i e_{p_i}$ has length $p_k$, with zero coefficients outside $\{ p_1, \dots, p_k \}$. For indices $m_1 < \cdots < m_{p_k}$, the norm $\| \sum_{i \leq k} a_i y_{m_{p_i}} \|$ is the norm of a $k$-term combination with indices $m_{p_1} < \cdots < m_{p_k}$, and $m_{p_1} \geq m_1$. So the two limits are limits of the same quantities.
3. The indices of a subsequence tend to infinity together with their positions.
:::

:::example{#ex-spreading-models}
1. In $\ell_p$, $1 \leq p < \infty$, the unit vectors satisfy $\| \sum a_i e_{n_i} \| = (\sum |a_i|^p)^{1/p}$ for all $n_1 < \cdots < n_k$, so their spreading model is the $\ell_p$ norm. In $c_0$, the spreading model of the unit vectors is the $c_0$ norm.
2. A constant sequence $y_n = x \neq 0$ generates the spreading model $\|\sum a_i e_i\|_S = |\sum a_i| \cdot \|x\|$, which vanishes on $e_1 - e_2$: a spreading model need not be a norm.
3. In $c_0$, let $s_n = e_1 + \cdots + e_n$ (the **summing basis**). For $n_1 < \cdots < n_k$, the coordinate $m$ of $\sum_i a_i s_{n_i}$ is $\sum \{ a_i : n_i \geq m \}$, which takes the values $\sum_{i \geq j} a_i$, $1 \leq j \leq k$, and $0$. So
$$
\Bigl\| \sum_{i = 1}^k a_i e_i \Bigr\|_S = \max_{1 \leq j \leq k} \Bigl| \sum_{i = j}^k a_i \Bigr|,
$$
already exactly, for every choice of indices. This norm is not unconditional: $\|e_1 - e_2\|_S = 1$ but $\|e_1 + e_2\|_S = 2$, and for larger $k$, $\|\sum_{i \leq 2k} (-1)^i e_i\|_S = 1$ while $\|\sum_{i \leq 2k} e_i\|_S = 2k$.
:::

## The theorem of Brunel and Sucheston

:::theorem[Brunel, Sucheston]{#thm-brunel-sucheston}
Every bounded sequence in a Banach space has a subsequence that generates a spreading model.
:::

**Intuition.** For one $k$, one coefficient vector $a$ and one precision $2^{-j}$, color each $k$-element set of indices by the interval of length $2^{-j}$ that contains $\|\sum a_i x_{n_i}\|$. There are finitely many colors, since the norms are bounded, and Ramsey's theorem gives an infinite set on which the norms all lie in one interval. There are countably many triples $(k, a, j)$ if $a$ ranges over rational vectors; we treat them one after the other, each time inside the previous homogeneous set, and a diagonal sequence is eventually inside all of them. Rational coefficients suffice, because the norm depends continuously on the coefficients, uniformly in the indices.

:::proof{of=thm-brunel-sucheston}
Let $(x_n)$ be bounded, $C = \sup_n \|x_n\|$. Let $t_0, t_1, \dots$ enumerate the triples $t = (k, a, j)$ with $k, j \geq 1$ and $a \in \mathbb Q^k \cap [-1, 1]^k$. For such a triple, define a coloring of the $k$-element subsets of $\nat$ by
$$
c_t(\{ n_1 < \cdots < n_k \}) = \Bigl\lfloor 2^j \Bigl\| \sum_{i = 1}^k a_i x_{n_i} \Bigr\| \Bigr\rfloor,
$$
which takes values in $\{ 0, 1, \dots, \lfloor 2^j k C \rfloor \}$, a finite set.

*Homogeneous sets.* Let $M_0 = \nat$. Given an infinite set $M_s$, apply Ramsey's theorem for $k$-tuples (:ref{#def-rt}), with finitely many colors, to the restriction of $c_{t_s}$ to the $k$-element subsets of $M_s$, where $k$ is the first component of $t_s$: there is an infinite $M_{s+1} \subseteq M_s$ on whose $k$-element subsets $c_{t_s}$ is constant.

*Diagonal.* Choose $m_0 < m_1 < \cdots$ with $m_s \in M_s$; this is possible since each $M_s$ is infinite. For every $s$, the elements $m_{s'}$ with $s' \geq s$ lie in $M_{s'} \subseteq M_s$. Let $y_i = x_{m_i}$.

*Rational coefficients.* Let $t_s = (k, a, j)$. If $s < i_1 < \cdots < i_k$, the indices $m_{i_1} < \cdots < m_{i_k}$ belong to $M_{s+1}$, so $\| \sum a_l y_{i_l} \|$ lies in one interval $[c 2^{-j}, (c + 1) 2^{-j})$ independent of the indices. Hence for fixed $k$ and $a$, any two values of $\|\sum a_l y_{i_l}\|$ with $i_1$ large enough differ by less than $2^{-j}$, for every $j$: the values form a Cauchy net, and the limit of :ref{#def-spreading-model} exists.

*All coefficients.* For indices $i_1 < \cdots < i_k$ and $a, b \in \RR^k$,
$$
\Bigl| \Bigl\| \sum a_l y_{i_l} \Bigr\| - \Bigl\| \sum b_l y_{i_l} \Bigr\| \Bigr| \leq C \sum_l |a_l - b_l|.
$$
Let $b \in [-1, 1]^k$ and $\varepsilon > 0$. Choose $a \in \mathbb Q^k \cap [-1, 1]^k$ with $C \sum |a_l - b_l| < \varepsilon / 3$, and $N$ such that the values for $a$ differ by less than $\varepsilon / 3$ for $i_1 \geq N$. Then the values for $b$ differ by less than $\varepsilon$ for $i_1 \geq N$. So the limit exists for every $b \in [-1, 1]^k$, and by homogeneity of the norm for every $b \in \RR^k$.
:::

:::quiz[the proof of the theorem of Brunel and Sucheston]
Why is the coloring $c_t$ defined with a precision $2^{-j}$, rather than by the exact value of the norm?

- [x] Ramsey's theorem needs finitely many colors; rounding to a grid of mesh $2^{-j}$ of the bounded range of the norms gives finitely many, and letting $j$ grow recovers convergence.

  With the exact values as colors there are infinitely many colors, and no infinite homogeneous set need exist (:ref{#ex-rt-colorings}(2)).
- [ ] Because the norms are irrational.

  Irrationality plays no role; the issue is the number of colors.
- [ ] To make the coloring computable.

  The coloring by intervals is not computable either in general: deciding which interval contains a computable real is not computable at the endpoints.

---

Why does the diagonal sequence take $m_s \in M_s$, rather than letting $M = \bigcap_s M_s$?

- [x] The intersection of a decreasing sequence of infinite sets may be finite or empty; the diagonal sequence is almost contained in each $M_s$, which is all the proof needs, since only indices beyond $s$ matter for the triple $t_s$.
- [ ] Because the intersection is not a subsequence.

  A subset of $\nat$ defines a subsequence as long as it is infinite; the problem is that the intersection may not be infinite.
- [ ] Because Ramsey's theorem must be applied to the diagonal sequence.

  Ramsey's theorem is applied to the sets $M_s$; the diagonal sequence inherits homogeneity from them.
:::

The proof uses Ramsey's theorem for $k$-tuples for every $k$, once for each triple. It is a typical instance of a **Ramsey and diagonalization** argument: a property involving finitely many elements at a time is stabilized by Ramsey's theorem, and a diagonal sequence stabilizes all of them.

## Weakly null sequences

For sequences that tend to zero weakly, the spreading model is a norm with an unconditionality property.

:::definition{#def-suppression-unconditional}
A seminorm $\| \cdot \|_S$ on $c_{00}$ is **$1$-suppression unconditional** if $\| \sum_{i \in F} a_i e_i \|_S \leq \| \sum_i a_i e_i \|_S$ for all coefficients and every set $F$ of indices.
:::

:::proposition{#prop-weakly-null-spreading}
Let $(y_n)$ be a seminormalized weakly null sequence generating a spreading model $\| \cdot \|_S$. Then $\| \cdot \|_S$ is $1$-suppression unconditional, and it is a norm: $\| \sum_i a_i e_i \|_S \geq c \max_i |a_i|$ with $c = \lim_n \|y_n\| > 0$.
:::

:::proof{of=prop-weakly-null-spreading}
By induction on the number of suppressed coefficients, it suffices to remove one index $j \leq k$. Fix $a \in \RR^k$ and $\varepsilon > 0$, and let $N$ be such that the norms of combinations with $k$ and with $k - 1$ terms are within $\varepsilon$ of their limits when the first index is at least $N$. Choose indices $N \leq n_1 < \cdots < n_{j-1}$. By Mazur's lemma (:ref{#fact-mazur}), there is a convex combination $z = \sum_{m \in F} \lambda_m y_m$ with $\min F > n_{j-1}$ and $\|z\| < \varepsilon$. Then choose $\max F < n_{j+1} < \cdots < n_k$. Let $u = \sum_{i \neq j} a_i y_{n_i}$. For each $m \in F$, the vector $u + a_j y_m$ is a $k$-term combination with indices in increasing order, all at least $N$, so $\|u + a_j y_m\| \leq \|\sum_i a_i e_i\|_S + \varepsilon$. Hence
$$
\|u\| \leq \|u + a_j z\| + |a_j| \varepsilon \leq \sum_{m \in F} \lambda_m \|u + a_j y_m\| + |a_j| \varepsilon \leq \Bigl\| \sum_i a_i e_i \Bigr\|_S + \varepsilon + |a_j| \varepsilon.
$$
Since $u$ is a $(k-1)$-term combination with indices at least $N$, $\|u\|$ is within $\varepsilon$ of $\|\sum_{i \neq j} a_i e_i\|_S$. Letting $\varepsilon \to 0$ gives $\|\sum_{i \neq j} a_i e_i\|_S \leq \|\sum_i a_i e_i\|_S$.

For the norm: the limit $c = \lim \|y_n\|$ exists (the case $k = 1$) and is at least $\inf_n \|y_n\| > 0$. Suppressing all indices but one gives $\|\sum a_i e_i\|_S \geq \|a_j e_j\|_S = c |a_j|$.
:::

:::quiz[the unconditionality of spreading models of weakly null sequences]
Why must the indices $n_{j+1}, \dots, n_k$ be chosen after the convex combination $z$?

- [x] Each vector $u + a_j y_m$, $m \in F$, must be a combination with increasing indices, so that its norm is close to the spreading model; this requires all of $F$ to lie between $n_{j-1}$ and $n_{j+1}$, and $F$ is only known once $z$ is chosen.
- [ ] Because Mazur's lemma requires the later indices to be fixed.

  Mazur's lemma applies to any tail of the sequence; the order of choices comes from the spreading model, which only controls increasing indices.
- [ ] Because $u$ must have norm less than $\varepsilon$.

  It is $z$ that has small norm; $u$ is the combination whose norm is estimated.
:::

The summing basis of :ref{#ex-spreading-models}(3) shows that weak nullity is needed: it is seminormalized, it is not weakly null, and its spreading model is not $1$-suppression unconditional, since $\|e_1 + e_3\|_S = 2 > 1 = \|e_1 - e_2 + e_3\|_S$.

::::exercise{#ex-spreading-perturbed difficulty=1 objective="Compute a spreading model that is not the norm of a classical space."}
In $\ell_2$, let $y_n = e_0 + e_n$ for $n \geq 1$. Compute the spreading model of $(y_n)$. Is $(y_n)$ weakly null? Is its spreading model $1$-suppression unconditional?

:::solution
For $n_1 < \cdots < n_k$, $\sum a_i y_{n_i} = (\sum a_i) e_0 + \sum a_i e_{n_i}$, of norm $\bigl( (\sum a_i)^2 + \sum a_i^2 \bigr)^{1/2}$, independent of the indices. So $\|\sum a_i e_i\|_S = \bigl( (\sum a_i)^2 + \sum a_i^2 \bigr)^{1/2}$. The sequence is not weakly null: the functional $x \mapsto x(0)$ takes the value $1$ on every $y_n$; in fact $y_n \to e_0$ weakly. The spreading model is not $1$-suppression unconditional: $\|e_1 - e_2 + e_3\|_S = (1 + 3)^{1/2} = 2$, while $\|e_1 + e_3\|_S = (4 + 2)^{1/2} = \sqrt 6$, so suppressing $e_2$ increases the norm.
:::
::::

## Spreading models and the structure of a space

A spreading model describes the asymptotic behavior of one sequence, not a subspace: it need not be isomorphic to any subspace of $X$. The standard example is Tsirelson's space, in the version of Figiel and Johnson (1974). It is a reflexive space $T$ with an unconditional basis, containing no subspace isomorphic to $c_0$ or to any $\ell_p$, whose norm satisfies $\|\sum_{i \leq k} x_i\| \geq \frac12 \sum_{i \leq k} \|x_i\|$ whenever $x_1 < \cdots < x_k$ are block vectors with $k \leq \min \mathrm{supp}(x_1)$. Consequently every normalized block sequence of $T$ has a spreading model $2$-equivalent to the unit vector basis of $\ell_1$, although $T$, being reflexive, contains no copy of $\ell_1$. Tsirelson's space is also the starting point of the theory of distortion, which concerns the oscillation of norms on subspaces.

Spreading models are also a tool in the proof of a theorem of Krivine (1976): for every basic sequence $(x_n)$ in a Banach space, there is $p \in [1, \infty]$ such that for every $n$ and $\varepsilon > 0$, some block vectors $u_1 < \cdots < u_n$ of $(x_n)$ are $(1 + \varepsilon)$-equivalent to the unit vector basis of $\ell_p^n$ (with $c_0^n$ for $p = \infty$). Lemberg (1981) gave a proof that starts by passing to a spreading model. We do not prove these results.

:::question{#q-brunel-sucheston-strength}
What is the strength of :ref{#thm-brunel-sucheston} in reverse mathematics, for sequences in separable Banach spaces coded as in Simpson, Section II.10? The proof above applies $\mathsf{RT}^k$ for every $k$, together with a diagonalization over infinitely many homogeneous sets, which suggests a statement beyond $\mathsf{ACA}_0$ (where $\mathsf{RT}^k$ is provable for each standard $k$, :ref{#thm-rt3-aca}). Conversely, a spreading model of a well-chosen computable sequence might code Ramsey-theoretic information. We know of no study of this question.
:::

## Notes and references

Spreading models were introduced by Brunel and Sucheston (1974) in the study of B-convexity and ergodic properties of Banach spaces. The presentation follows the standard proof through Ramsey's theorem. Figiel and Johnson (1974) gave the analytic description of the dual of Tsirelson's original space, now called Tsirelson's space $T$.

- A. Brunel and L. Sucheston, *On B-convex Banach spaces*, Mathematical Systems Theory 7 (1974), 294–299.
- T. Figiel and W. B. Johnson, *A uniformly convex Banach space which contains no $\ell_p$*, Compositio Mathematica 29 (1974), 179–190.
- J.-L. Krivine, *Sous-espaces de dimension finie des espaces de Banach réticulés*, Annals of Mathematics 104 (1976), 1–29.
- H. Lemberg, *Nouvelle démonstration d'un théorème de J.-L. Krivine sur la finie représentation de $\ell_p$ dans un espace de Banach*, Israel Journal of Mathematics 39 (1981), 341–348.
- S. A. Argyros and S. Todorcevic, *Ramsey Methods in Analysis*, Birkhäuser, 2005, Part A (Tsirelson and mixed Tsirelson spaces).

:::::exercises
::::exercise{#ex-spreading-ell1 difficulty=1 objective="Check that the ℓ₁ estimate of a spreading model is inherited by the sequence on far-out indices."}
Suppose $(y_n)$ generates a spreading model with $\|\sum_{i \leq k} a_i e_i\|_S \geq c \sum_i |a_i|$ for all $k$ and $a$. Show that for every $k$ and every $\delta < c$ there is $N$ such that $\|\sum_{i \leq k} a_i y_{n_i}\| \geq \delta \sum_i |a_i|$ for all $N \leq n_1 < \cdots < n_k$ and all $a \in \RR^k$.

:::solution
By homogeneity, it suffices to treat $a$ in the compact set $B = \{ a \in \RR^k : \sum |a_i| = 1 \}$. Let $\eta = (c - \delta)/2$. Cover $B$ by finitely many balls (in the $\ell_1$ norm) of radius $\eta / C$ centered at points $b^1, \dots, b^r$ of $B$, where $C = \sup \|y_n\|$. For each $b^l$, choose $N_l$ with $\|\sum b^l_i y_{n_i}\| \geq c - \eta$ for $N_l \leq n_1 < \cdots < n_k$, and let $N = \max_l N_l$. For $a \in B$, with $\sum |a_i - b^l_i| < \eta / C$, we get $\|\sum a_i y_{n_i}\| \geq c - \eta - \eta = \delta$.
:::
::::

::::exercise{#ex-spreading-unconditional-summing difficulty=1 objective="See that the spreading model of a weakly null sequence cannot be that of the summing basis."}
Show that no seminormalized weakly null sequence has a spreading model equal to that of the summing basis (:ref{#ex-spreading-models}(3)), even up to a constant factor.

:::solution
By :ref{#prop-weakly-null-spreading}, the spreading model of a seminormalized weakly null sequence is $1$-suppression unconditional, and so is every positive multiple of it. The summing norm is not: $\|e_1 + e_3\|_S = 2 > 1 = \|e_1 - e_2 + e_3\|_S$, so suppressing $e_2$ increases the norm.
:::
::::

::::exercise{#ex-spreading-subsequence-determined difficulty=2 objective="Relate spreading models of different subsequences of one sequence."}
Give a bounded sequence $(x_n)$ in $\ell_2$ with two subsequences generating different spreading models. Conclude that the spreading model is attached to a subsequence and not to the sequence.

:::solution
Let $x_{2n} = e_{2n}$ and $x_{2n+1} = e_0 + e_{2n+1}$ (for $n \geq 1$). The even terms generate the $\ell_2$ norm (:ref{#ex-spreading-models}(1)), and the odd terms the norm $((\sum a_i)^2 + \sum a_i^2)^{1/2}$ of :ref{#ex-spreading-perturbed}. These differ at $e_1 + e_2$: $\sqrt 2$ against $\sqrt 6$. The whole sequence does not generate a spreading model, since the norms $\|x_{n_1} + x_{n_2}\|$ take both values for arbitrarily large indices.
:::
::::

::::exercise{#ex-spreading-degenerate difficulty=2 objective="Determine when a spreading model fails to be a norm on two-term vectors."}
Let $(y_n)$ be a bounded sequence generating a spreading model $\| \cdot \|_S$.
1. Show that $\|e_1 - e_2\|_S = 0$ if and only if $(y_n)$ is norm-Cauchy.
2. Show that if $\|a e_1 + b e_2\|_S = 0$ for some $(a, b) \neq (0, 0)$, then $(y_n)$ is norm-Cauchy or $\|y_n\| \to 0$.

:::solution
1. By definition, $\|e_1 - e_2\|_S = \lim_{n < m,\ n \to \infty} \|y_n - y_m\|$, which is $0$ exactly when for every $\varepsilon$ there is $N$ with $\|y_n - y_m\| < \varepsilon$ for $N \leq n < m$.
2. By the spreading property (:ref{#prop-spreading-seminorm}), $\|a e_1 + b e_3\|_S = \|a e_2 + b e_3\|_S = 0$. By the triangle inequality, $\|a (e_1 - e_2)\|_S = 0$. If $a \neq 0$, then $\|e_1 - e_2\|_S = 0$ and the sequence is Cauchy by (1). If $a = 0$, then $b \neq 0$ and $\|e_2\|_S = 0$, hence $\|e_1\|_S = \lim_n \|y_n\| = 0$.
:::
::::
:::::
