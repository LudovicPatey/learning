---
title: Oscillation stability of c₀
summary: Gowers' theorem implies that every Lipschitz function on the positive sphere of c₀ is almost constant on the positive sphere of a block subspace.
duration: 40
prerequisites: [gowers-proof]
---

Gowers proved his theorem to answer a question of Banach space geometry: is every Lipschitz function on the unit sphere of $c_0$ almost constant on the sphere of some infinite-dimensional subspace? This lesson explains the translation. A point of the positive part of the sphere is approximated by a vector whose coordinates take one of $k$ values $(1 + \delta)^{-j}$, $j < k$, and $1$ is attained; the exponents form an element of $\mathrm{FIN}_k$. Under this dictionary, disjoint sums of vectors correspond to sums in $\mathrm{FIN}_k$, and multiplying a vector by $(1 + \delta)^{-1}$ corresponds, up to a small error, to the tetris operation. The combinatorial subspaces of :ref{#thm-gowers} become the spheres of block subspaces.

## Oscillation stability

Let $c_0$ be the space of real sequences $x = (x(n))_{n \in \nat}$ that tend to $0$, with the norm $\|x\| = \sup_n |x(n)|$. Its unit sphere is $S(c_0) = \{ x : \|x\| = 1 \}$, and its **positive sphere** is
$$
PS(c_0) = \{ x \in S(c_0) : x(n) \geq 0 \text{ for every } n \}.
$$
The **support** of $x$ is $\mathrm{supp}(x) = \{ n : x(n) \neq 0 \}$, and $x < y$ means $\max \mathrm{supp}(x) < \min \mathrm{supp}(y)$, for finitely supported non-zero vectors.

:::definition{#def-block-subspace}
A **block sequence** in $c_0$ is a sequence $y_0 < y_1 < \cdots$ of finitely supported vectors of norm $1$. The **block subspace** it generates is the closed linear span $Y$ of $\{ y_n : n \in \nat \}$; we write $S_Y = Y \cap S(c_0)$ and $PS_Y = Y \cap PS(c_0)$.
:::

Since the supports are disjoint, the norm is computed blockwise: $\bigl\| \sum_n a_n y_n \bigr\| = \sup_n |a_n|$ for every sequence $a_n \to 0$. So $Y$ is isometric to $c_0$, through $\sum a_n y_n \mapsto (a_n)$, and every block subspace of $c_0$ looks like $c_0$ itself. If every $y_n$ is non-negative, then
$$
PS_Y = \Bigl\{ \sum_n a_n y_n : a_n \geq 0,\ a_n \to 0,\ \max_n a_n = 1 \Bigr\},
$$
because the coefficient $a_n$ is the value of $\sum a_m y_m$ at a coordinate where $y_n$ takes the value $1$.

:::definition{#def-oscillation}
The **oscillation** of a function $f$ on a set $E$ is $\mathrm{osc}(f, E) = \sup \{ |f(x) - f(x')| : x, x' \in E \}$. A function $f : S(c_0) \to \RR$ is **oscillation stable** if for every $\varepsilon > 0$ there is a block subspace $Y$ with $\mathrm{osc}(f, S_Y) \leq \varepsilon$; the same definition applies to $PS(c_0)$ and $PS_Y$.
:::

:::example{#ex-oscillation-examples}
1. The function $f(x) = x(0)$ on $PS(c_0)$ is $1$-Lipschitz. It is constant, equal to $0$, on $PS_Y$ for every block subspace with $1 < y_0$. More generally, every function that depends on finitely many coordinates is oscillation stable for a trivial reason.
2. Let $f(x) = \sup_n |x(n) - x(n+1)|$. Since $|f(x) - f(x')| \leq \sup_n |(x - x')(n) - (x - x')(n+1)| \leq 2 \|x - x'\|$, this $f$ is $2$-Lipschitz. On $PS_Y$ it is constant if the supports of the $y_n$ are separated by gaps, and it oscillates by $1$ if they cover $\nat$ without gaps (:ref{#ex-oscillation-hand}). So whether $f$ is almost constant depends on the choice of $Y$.
:::

:::theorem[Gowers]{#thm-oscillation-positive}
Every Lipschitz function $f : PS(c_0) \to \RR$ is oscillation stable: for every $\varepsilon > 0$ there is a block sequence of non-negative vectors generating a block subspace $Y$ with $\mathrm{osc}(f, PS_Y) \leq \varepsilon$.
:::

## The discretization

Fix $\delta \in (0, 1)$ and an integer $k \geq 1$ with $(1 + \delta)^{-k} \leq \delta$. For $p \in \mathrm{FIN}_k$, define $x_p \in PS(c_0)$ by
$$
x_p(n) = \begin{cases} (1 + \delta)^{p(n) - k} & \text{if } p(n) \geq 1, \\ 0 & \text{if } p(n) = 0. \end{cases}
$$
The vector $x_p$ is finitely supported, non-negative, takes its values in $\{ (1 + \delta)^{1 - k}, \dots, (1 + \delta)^{-1}, 1 \}$, and takes the value $1$ exactly where $p$ takes the value $k$; so $\|x_p\| = 1$. The map $p \mapsto x_p$ is a bijection from $\mathrm{FIN}_k$ onto the set of such vectors, and $\mathrm{supp}(x_p) = \mathrm{supp}(p)$.

:::figure[The discretization of the positive sphere of $c_0$, for $k = 3$. An element $p$ of $\mathrm{FIN}_3$ and the vector $x_p$: a value $k - j$ of $p$ becomes the coordinate $\lambda^j$, where $\lambda = (1 + \delta)^{-1}$, and the value $0$ stays $0$. The tetris operation lowers every column by one, which multiplies the non-zero coordinates of $x_p$ by $\lambda$, except those equal to $\lambda^{k-1}$, which become $0$.]
<svg class="fig" viewBox="0 0 600 170" width="600" role="img" aria-label="Left: p in FIN 3 with values 3, 1, 2, 0, 3 drawn as columns. Right: the vector x p, with values 1, lambda squared, lambda, 0, 1 where lambda = 1 over 1 plus delta, drawn as bars against horizontal lines at the levels lambda squared, lambda and 1"><rect x="60" y="114" width="16" height="16" class="cell soft-fill"/><rect x="60" y="98" width="16" height="16" class="cell soft-fill"/><rect x="60" y="82" width="16" height="16" class="cell soft-fill"/><rect x="76" y="114" width="16" height="16" class="cell soft-fill"/><rect x="92" y="114" width="16" height="16" class="cell soft-fill"/><rect x="92" y="98" width="16" height="16" class="cell soft-fill"/><rect x="124" y="114" width="16" height="16" class="cell soft-fill"/><rect x="124" y="98" width="16" height="16" class="cell soft-fill"/><rect x="124" y="82" width="16" height="16" class="cell soft-fill"/><line x1="57" y1="130" x2="143" y2="130" class="ink-stroke" stroke-width="1"/><text x="100.0" y="150" text-anchor="middle" class="math">p ∈ FIN₃</text><line x1="315" y1="130" x2="490" y2="130" class="ink-stroke" stroke-width="1"/><line x1="315" y1="30.0" x2="490" y2="30.0" class="muted-stroke" stroke-width="0.8" stroke-dasharray="3 3"/><text x="498" y="34.0" class="math">1</text><line x1="315" y1="63.3" x2="490" y2="63.3" class="muted-stroke" stroke-width="0.8" stroke-dasharray="3 3"/><text x="498" y="67.3" class="math">λ</text><line x1="315" y1="85.6" x2="490" y2="85.6" class="muted-stroke" stroke-width="0.8" stroke-dasharray="3 3"/><text x="498" y="89.6" class="math">λ²</text><rect x="324" y="30.0" width="22" height="100.0" class="soft-fill ink-stroke" stroke-width="0.8"/><rect x="358" y="85.6" width="22" height="44.4" class="soft-fill ink-stroke" stroke-width="0.8"/><rect x="392" y="63.3" width="22" height="66.7" class="soft-fill ink-stroke" stroke-width="0.8"/><rect x="460" y="30.0" width="22" height="100.0" class="soft-fill ink-stroke" stroke-width="0.8"/><text x="405" y="152" text-anchor="middle" class="math">x<tspan class="mrm" font-size="11" dy="4">p</tspan></text><text x="300" y="20" text-anchor="middle" class="label">value p(n) = k − j  ↦  coordinate λʲ, with λ = (1 + δ)⁻¹</text></svg>
:::

:::lemma{#lem-dictionary}
1. If $p < q$ in $\mathrm{FIN}_{\leq k}$, then $x_{p + q} = x_p + x_q$, where $x_p$ is defined by the same formula for $p \in \mathrm{FIN}_j$, $j < k$.
2. For $p \in \mathrm{FIN}_k$ and $j < k$, $\bigl\| x_{T^j(p)} - (1 + \delta)^{-j} x_p \bigr\| \leq (1 + \delta)^{-k} \leq \delta$.
:::

:::proof{of=lem-dictionary}
1. The supports of $p$ and $q$ are disjoint, and $x_p(n)$ depends only on $p(n)$, with $x_p(n) = 0$ when $p(n) = 0$.
2. Let $n \in \nat$. If $p(n) > j$, then $T^j(p)(n) = p(n) - j \geq 1$ and $x_{T^j(p)}(n) = (1 + \delta)^{p(n) - j - k} = (1 + \delta)^{-j} x_p(n)$. If $1 \leq p(n) \leq j$, then $x_{T^j(p)}(n) = 0$ and $(1 + \delta)^{-j} x_p(n) = (1 + \delta)^{p(n) - j - k} \leq (1 + \delta)^{-k}$. If $p(n) = 0$, both are $0$.
:::

The second part says that the tetris operation is multiplication by $(1 + \delta)^{-1}$, up to an error of at most $\delta$: the coordinates where the two differ are those where the scaled vector is already below $(1 + \delta)^{-k}$, and the tetris operation rounds them to $0$.

:::lemma{#lem-net}
Let $P = (p_n)$ be a block sequence in $\mathrm{FIN}_k$, let $y_n = x_{p_n}$, and let $Y$ be the block subspace generated by $(y_n)$. For every $z \in PS_Y$ there is $q \in [P]$ with $\|z - x_q\| \leq 2\delta$.
:::

:::proof{of=lem-net}
Write $z = \sum_n a_n y_n$ with $a_n \geq 0$, $a_n \to 0$ and $\max_n a_n = 1$. Let $N = \{ n : a_n > (1 + \delta)^{-k} \}$; it is finite, and non-empty since it contains an $n$ with $a_n = 1$. For $n \in N$, let $j_n < k$ be the integer with
$$
(1 + \delta)^{-j_n - 1} < a_n \leq (1 + \delta)^{-j_n}.
$$
Let $q = \sum_{n \in N} T^{j_n}(p_n)$. Since $j_n = 0$ when $a_n = 1$, $q$ belongs to $[P]$ (:ref{#def-combinatorial-subspace}). By :ref{#lem-dictionary}(1), $x_q = \sum_{n \in N} x_{T^{j_n}(p_n)}$. The vectors $a_n y_n$ and $x_{T^{j_n}(p_n)}$ are supported in $\mathrm{supp}(p_n)$, so $\|z - x_q\|$ is the supremum over $n$ of the norms of the blocks:
- for $n \notin N$, the block is $a_n y_n$, of norm $a_n \leq (1 + \delta)^{-k} \leq \delta$;
- for $n \in N$, by :ref{#lem-dictionary}(2),
$$
\begin{aligned}
\bigl\| a_n y_n - x_{T^{j_n}(p_n)} \bigr\| &\leq \bigl( (1 + \delta)^{-j_n} - a_n \bigr) + \bigl\| (1 + \delta)^{-j_n} x_{p_n} - x_{T^{j_n}(p_n)} \bigr\| \\
&\leq \bigl( (1 + \delta)^{-j_n} - (1 + \delta)^{-j_n - 1} \bigr) + \delta \leq \delta (1 + \delta)^{-j_n - 1} + \delta \leq 2 \delta.
\end{aligned}
$$
:::

:::proof{of=thm-oscillation-positive}
Let $L$ be a Lipschitz constant of $f$ and $\varepsilon > 0$. Choose $\delta \in (0, 1)$ with $4 L \delta \leq \varepsilon / 2$, and $k$ with $(1 + \delta)^{-k} \leq \delta$. Since $\|x - x'\| \leq 1$ for $x, x' \in PS(c_0)$, the range of $f$ is contained in an interval of length $L$; cover it by finitely many intervals $I_1, \dots, I_r$ of length $\varepsilon / 2$. Color $p \in \mathrm{FIN}_k$ by the least $i$ with $f(x_p) \in I_i$. By :ref{#thm-gowers}, there is a block sequence $P = (p_n)$ in $\mathrm{FIN}_k$ with $[P]$ monochromatic, of color $i$. Let $Y$ be generated by $y_n = x_{p_n}$, a block sequence of non-negative vectors. For $z, z' \in PS_Y$, :ref{#lem-net} gives $q, q' \in [P]$ with $\|z - x_q\| \leq 2\delta$ and $\|z' - x_{q'}\| \leq 2\delta$, so
$$
|f(z) - f(z')| \leq |f(z) - f(x_q)| + |f(x_q) - f(x_{q'})| + |f(x_{q'}) - f(z')| \leq 2L\delta + \frac{\varepsilon}{2} + 2L\delta \leq \varepsilon.
$$
:::

:::quiz[the oscillation stability of the positive sphere]
Why are all $k$ levels of $\mathrm{FIN}_k$ needed, rather than only $\mathrm{FIN}_1$ and Hindman's theorem?

- [x] An element of $PS_Y$ has coefficients $a_n$ of many sizes; a vector $x_q$ with $q$ in a combinatorial subspace can approximate it only if $q$ can contain the blocks $p_n$ scaled down by $j_n$ levels, that is $T^{j_n}(p_n)$.

  With $k = 1$, the vectors $x_q$, $q \in \mathrm{FU}(P)$, have all non-zero coefficients equal to $1$, and they are not close to $y_0 + \frac12 y_1$.
- [ ] Because $\mathrm{FIN}_1$ is not a semigroup.

  It is; Hindman's theorem is the case $k = 1$ of Gowers' theorem.
- [ ] Because $f$ is Lipschitz.

  The Lipschitz condition transfers the approximation of :ref{#lem-net} to the values of $f$; it does not determine the number of levels.

---

Where is the condition $(1 + \delta)^{-k} \leq \delta$ used?

- [x] In :ref{#lem-dictionary}(2) and in the blocks $n \notin N$ of :ref{#lem-net}: coordinates and coefficients below $(1 + \delta)^{-k}$ are rounded to $0$, and the error must be at most $\delta$.
- [ ] To make $x_p$ a vector of norm $1$.

  $\|x_p\| = 1$ for every $k$, since $x_p$ takes the value $1$ where $p$ takes the value $k$.
- [ ] To make $N$ finite.

  $N$ is finite because $a_n \to 0$, for any threshold.
:::

::::exercise{#ex-uniformly-continuous difficulty=1 objective="Extend the oscillation stability theorem from Lipschitz to uniformly continuous functions."}
Show that every uniformly continuous function $f : PS(c_0) \to \RR$ is oscillation stable.

:::solution
The proof of :ref{#thm-oscillation-positive} uses the Lipschitz condition only through the inequality $|f(z) - f(x_q)| \leq \varepsilon / 4$ when $\|z - x_q\| \leq 2\delta$, and the boundedness of $f$. Given $\varepsilon$, uniform continuity gives $\eta > 0$ with $|f(x) - f(x')| \leq \varepsilon / 4$ whenever $\|x - x'\| \leq \eta$; take $\delta \leq \eta / 2$. The function $f$ is bounded. Let $x, x' \in PS(c_0)$ and $v_t = (1 - t) x + t x'$ for $t \in [0, 1]$. At a coordinate where $x$ takes the value $1$, $v_t \geq 1 - t$, and at one where $x'$ takes the value $1$, $v_t \geq t$, so $\|v_t\| \geq 1/2$. The map $v \mapsto v / \|v\|$ is $4$-Lipschitz on vectors of norm at least $1/2$, since $\|v/\|v\| - w/\|w\|\| \leq 2\|v - w\| / \|v\|$. Hence $\gamma(t) = v_t / \|v_t\|$ is a $4$-Lipschitz path in $PS(c_0)$ from $x$ to $x'$. Cutting $[0, 1]$ into $m = \lceil 4/\eta \rceil$ intervals of equal length gives $|f(x) - f(x')| \leq m \varepsilon / 4$. The rest of the proof is unchanged, with intervals of length $\varepsilon / 2$.
:::
::::

## The whole sphere

To treat $S(c_0)$, signs must be allowed. Let $\mathrm{FIN}_{\pm k}$ be the set of finitely supported functions $p : \nat \to \{ 0, \pm 1, \dots, \pm k \}$ that take at least one of the values $\pm k$. The tetris operation moves every value one step towards $0$: $T(p)(n) = p(n) - 1$ if $p(n) > 0$, $T(p)(n) = p(n) + 1$ if $p(n) < 0$, and $T(p)(n) = 0$ otherwise. For a block sequence $B = (b_n)$ in $\mathrm{FIN}_{\pm k}$, let $\langle B \rangle$ be the set of elements
$$
\epsilon_0 T^{j_0}(b_{n_0}) + \cdots + \epsilon_m T^{j_m}(b_{n_m}), \qquad n_0 < \cdots < n_m,\ \epsilon_i = \pm 1,\ j_i < k,\ \text{some } j_i = 0.
$$

The exact analogue of Gowers' theorem fails.

::::exercise{#ex-signs-fail difficulty=1 objective="See why the exact theorem fails for FIN_{±k}."}
Find a $2$-coloring of $\mathrm{FIN}_{\pm k}$ such that no set $\langle B \rangle$ is monochromatic.

:::solution
Color $p$ by the sign of $p(\min \mathrm{supp}(p))$. For any block sequence $B$, both $b_0$ and $-b_0$ belong to $\langle B \rangle$ (take $m = 0$, $j_0 = 0$ and $\epsilon_0 = \pm 1$), and their first non-zero values have opposite signs.
:::
::::

The obstruction disappears if one allows an error of $1$ in each coordinate. For $P \subseteq \mathrm{FIN}_{\pm k}$, let $(P)_1 = \{ q \in \mathrm{FIN}_{\pm k} : \|q - p\|_\infty \leq 1 \text{ for some } p \in P \}$.

:::theorem[Gowers]{#thm-gowers-signed}
For every finite coloring of $\mathrm{FIN}_{\pm k}$, there are a color class $P$ and a block sequence $B$ in $\mathrm{FIN}_{\pm k}$ with $\langle B \rangle \subseteq (P)_1$.
:::

We do not prove this theorem. The proof follows the same plan as that of :ref{#thm-gowers}. The ultrafilters used are the cofinite ultrafilters $\U$ on $\mathrm{FIN}_{\pm k}$ that are **subsymmetric**: $-(A)_1 \in \U$ for every $A \in \U$. They form a closed subsemigroup, which is non-empty and stable under the tetris operation, and a ladder of idempotents is built in them as in :ref{#lem-ladder} (Todorcevic, Lemmas 2.27–2.30 and Theorem 2.31). The discretization of the previous section, with signs, then gives the theorem that motivated the work.

:::theorem[Gowers]{#thm-oscillation-c0}
Every Lipschitz function $f : S(c_0) \to \RR$ is oscillation stable.
:::

This is admitted; see Todorcevic, Corollaries 2.33 and 2.34. As in :ref{#ex-uniformly-continuous}, the result extends to uniformly continuous functions.

### Comparison with other spaces

In the language of Banach space theory, a space $X$ is **distortable** if there are an equivalent norm $|\cdot|$ on $X$ and $\lambda > 1$ such that, for every infinite-dimensional subspace $Y$, $\sup \{ |y| / |y'| : y, y' \in Y,\ \|y\| = \|y'\| = 1 \} > \lambda$. An equivalent norm is a Lipschitz function on the sphere, so :ref{#thm-oscillation-c0} implies that $c_0$ is not distortable. This weaker statement was proved earlier by James (1964), for $c_0$ and for $\ell_1$, by an elementary argument. Odell and Schlumprecht (1994) proved that $\ell_2$, and more generally $\ell_p$ for $1 < p < \infty$, is distortable. Their paper also shows that every uniformly continuous function on the sphere of $\ell_1$ is oscillation stable if and only if $\ell_2$ is not distortable; hence the sphere of $\ell_1$ carries uniformly continuous functions that are not oscillation stable, although $\ell_1$ is not distortable. Among the classical sequence spaces, $c_0$ is thus the one whose sphere is oscillation stable.

The proof of :ref{#thm-oscillation-positive} is an instance of a general pattern: a statement about uniformly continuous functions on a metric space is reduced, through a finite net and a coloring of it, to an exact Ramsey statement on a discrete structure. The same pattern underlies the study of oscillation stability for other metric spaces, such as the Urysohn sphere (Nguyen Van Thé and Sauer, 2009).

## References

- W. T. Gowers, *Lipschitz functions on classical spaces*, European Journal of Combinatorics 13 (1992), 141–151.
- S. Todorcevic, *Introduction to Ramsey Spaces*, Princeton University Press, 2010, Sections 2.3 and 2.4 (Corollary 2.26, Lemmas 2.27–2.30, Theorem 2.31, Corollaries 2.33–2.34).
- R. C. James, *Uniformly non-square Banach spaces*, Annals of Mathematics 80 (1964), 542–550.
- E. Odell and T. Schlumprecht, *The distortion problem*, Acta Mathematica 173 (1994), 259–281.
- S. A. Argyros and S. Todorcevic, *Ramsey Methods in Analysis*, Birkhäuser, 2005, Part B.
- L. Nguyen Van Thé and N. W. Sauer, *The Urysohn sphere is oscillation stable*, Geometric and Functional Analysis 19 (2009), 536–557.

:::::exercises
::::exercise{#ex-oscillation-hand difficulty=2 objective="Compute the oscillation of a concrete function on block subspaces."}
Let $f(x) = \sup_n |x(n) - x(n+1)|$ on $PS(c_0)$. Find a block subspace $Y$ generated by non-negative vectors with $\mathrm{osc}(f, PS_Y) = 0$, and another with $\mathrm{osc}(f, PS_Y) = 1$.

:::solution
*Oscillation $0$.* Let $y_n = e_{2n}$, the unit vector at coordinate $2n$. An element $z = \sum a_n e_{2n}$ of $PS_Y$ has $z(2n+1) = 0$ and $\max a_n = 1$, so $f(z) = \max_n a_n = 1$. Hence $f$ is constant, equal to $1$, on $PS_Y$.

*Oscillation $1$.* The values of $f$ on $PS(c_0)$ lie in $[0, 1]$, so the oscillation is at most $1$. Let $y_n = e_{2n} + e_{2n+1}$, so that the supports cover $\nat$ without gaps. Then $f(y_0) = 1$, since $y_0(1) = 1$ and $y_0(2) = 0$. Let $z = \sum_{n < m} (1 - n/m) y_n$ for a large $m$: its coordinates decrease from $1$ to $0$ in steps of $1/m$, so $f(z) = 1/m$. Hence $\mathrm{osc}(f, PS_Y) \geq 1 - 1/m$ for every $m$, and the oscillation is $1$.
:::
::::

::::exercise{#ex-dictionary-scalar difficulty=1 objective="Check the dictionary between tetris and scalar multiplication on an example."}
Let $k = 3$, $p = (3, 1, 2, 0, 3)$ (followed by zeros) and $\delta$ with $(1 + \delta)^{-3} \leq \delta$. Compute $x_p$, $x_{T(p)}$ and $x_{T^2(p)}$, and compare them with $(1 + \delta)^{-1} x_p$ and $(1 + \delta)^{-2} x_p$. Write $\lambda = (1 + \delta)^{-1}$.

:::solution
$x_p = (1, \lambda^2, \lambda, 0, 1)$. $T(p) = (2, 0, 1, 0, 2)$, so $x_{T(p)} = (\lambda, 0, \lambda^2, 0, \lambda)$, while $\lambda x_p = (\lambda, \lambda^3, \lambda^2, 0, \lambda)$: they differ only at coordinate $1$, by $\lambda^3 \leq \delta$. $T^2(p) = (1, 0, 0, 0, 1)$, so $x_{T^2(p)} = (\lambda^2, 0, 0, 0, \lambda^2)$, while $\lambda^2 x_p = (\lambda^2, \lambda^4, \lambda^3, 0, \lambda^2)$: the difference is at most $\lambda^3 \leq \delta$.
:::
::::

::::exercise{#ex-net-converse difficulty=2 objective="See that the vectors x_q, q ∈ [P], are close to the positive sphere of the block subspace."}
With the notation of :ref{#lem-net}, show that for every $q \in [P]$ there is $z \in PS_Y$ with $\|z - x_q\| \leq \delta$. Deduce that if $f$ is $L$-Lipschitz, then $\mathrm{osc}(f, \{ x_q : q \in [P] \}) \leq \mathrm{osc}(f, PS_Y) + 2L\delta$.

:::solution
Write $q = \sum_{i \leq m} T^{j_i}(p_{n_i})$ with some $j_i = 0$, and let $z = \sum_{i \leq m} (1 + \delta)^{-j_i} y_{n_i}$. Its coefficients are non-negative and their maximum is $1$, so $z \in PS_Y$. Blockwise, by :ref{#lem-dictionary}, $\|z - x_q\| = \max_i \|(1 + \delta)^{-j_i} x_{p_{n_i}} - x_{T^{j_i}(p_{n_i})}\| \leq \delta$. For $q, q' \in [P]$, choose such $z, z'$; then $|f(x_q) - f(x_{q'})| \leq |f(x_q) - f(z)| + |f(z) - f(z')| + |f(z') - f(x_{q'})| \leq \mathrm{osc}(f, PS_Y) + 2L\delta$. Together with :ref{#thm-oscillation-positive}, this shows that the oscillation of $f$ on $PS_Y$ and the oscillation of $f$ on the net $\{ x_q : q \in [P] \}$ differ by at most a multiple of $L\delta$.
:::
::::
:::::
