---
title: The Ellis semigroup
summary: The Ellis semigroup of a dynamical system, the Auslander–Ellis theorem on proximal uniformly recurrent points, and Ellis' characterization of distal systems.
duration: 30
prerequisites: [flows-and-recurrence]
---

The iterates $T^0, T^1, T^2, \dots$ of a dynamical system are points of the compact space $X^X$ of all self-maps of $X$. Their closure, the **Ellis semigroup** or enveloping semigroup, contains every limit of iterates along an ultrafilter, and composition makes it a compact right topological semigroup. Ellis introduced it in 1960 to study the asymptotic behavior of all orbits at once. Its algebra describes the dynamics: idempotents in its minimal left ideals produce uniformly recurrent points, proximality is equality after applying an element of the semigroup, and distality, the absence of proximal pairs, is the property that the semigroup is a group. This lesson builds the Ellis semigroup, proves the theorems of Auslander and Ellis, and describes their strength in reverse mathematics.

## Definition and first properties

Let $(X, T)$ be a dynamical system. The space $X^X$ of all functions $X \to X$, with the product topology and composition, is a compact Hausdorff right topological semigroup (:ref{#ex-compact-semigroups}).

:::definition{#def-ellis-semigroup}
The **Ellis semigroup** (or **enveloping semigroup**) of $(X, T)$ is the closure $E(X)$ of $\{ T^n : n \in \nat \}$ in $X^X$.
:::

Convergence in $X^X$ is pointwise convergence. An element of $E(X)$ is a pointwise limit of iterates of $T$ along some ultrafilter; it need not be continuous.

:::theorem[Ellis]{#thm-ellis-semigroup}
Let $\Phi : \beta\nat \to X^X$ be defined by $\Phi(p)(x) = p \cdot x$. Then
1. $\Phi$ is continuous, $\Phi(n) = T^n$, and $\Phi(\beta\nat) = E(X)$;
2. $\Phi(p + q) = \Phi(p) \circ \Phi(q)$;
3. $E(X)$ is a compact right topological semigroup, whose topological center contains every $T^n$.
:::

:::proof{of=thm-ellis-semigroup}
1. A map into a product is continuous if and only if its coordinates are; the coordinate at $x$ is $p \mapsto p \cdot x$, which is continuous (:ref{#def-beta-action}). In fact $\Phi$ is the continuous extension of $n \mapsto T^n$ given by :ref{#thm-stone-cech-extension}. Its image is compact, contains the iterates and is contained in the closure of $\Phi(\nat)$, as in :ref{#prop-action-properties}(3); so it is $E(X)$.
2. For every $x$, $\Phi(p + q)(x) = (p + q) \cdot x = p \cdot (q \cdot x) = \Phi(p)(\Phi(q)(x))$, by :ref{#prop-action-properties}.
3. By (2), $E(X) = \Phi(\beta\nat)$ is closed under composition; it is closed in $X^X$, hence compact, and right translations are continuous in $X^X$. Since $T^n$ is continuous, $g \mapsto T^n \circ g$ is continuous on $X^X$.
:::

We write $g x$ for $g(x)$ when $g \in E(X)$. Then $E(X)\, x = \beta\nat \cdot x = \overline O(x)$ for every $x$. The homomorphism $\Phi$ transports the algebra of $\beta\nat$ to $E(X)$: images of idempotents, of minimal left ideals and of minimal idempotents are again of the same kind (:ref{#ex-image-minimal-ideal}).

:::example{#ex-ellis-semigroups}
1. *Rotations.* For $T x = x + \alpha$ with $\alpha$ irrational, $\Phi(p)$ is the rotation by $\beta_p = p\text{-}\lim_n n\alpha$ (:ref{#ex-rotation-orbit-closure}). Every $\beta \in \mathbb T$ is $\beta_p$ for some $p$, since $\{ n\alpha \}$ is dense. So $E(\mathbb T)$ is the group of all rotations, isomorphic to $\mathbb T$, and all its elements are continuous.
2. *The shift.* For $(\Sigma_2, \sigma)$, $\Phi$ is injective: if $p \neq q$, take $A \in p \setminus q$; then $(p \cdot \mathbf 1_A)(0) = 1$ and $(q \cdot \mathbf 1_A)(0) = 0$ (:ref{#ex-shift-action}). A continuous bijection from a compact space onto a Hausdorff space is a homeomorphism, so $E(\Sigma_2)$ is isomorphic to $\beta\nat$, as a semigroup and as a space. Its elements other than the $\sigma^n$ are not continuous (:ref{#ex-shift-discontinuous}).
3. *The map $x \mapsto x^2$ on $[0, 1]$.* Here $T^n x \to 0$ for $x < 1$, and $T^n 1 = 1$. Every nonprincipal $p$ gives the same limit $u$, with $u(x) = 0$ for $x < 1$ and $u(1) = 1$. So $E(X) = \{ T^n : n \in \nat \} \cup \{ u \}$; $u$ is an idempotent, not continuous, and $\{ u \}$ is the unique minimal left ideal.
:::

So $E(X)$ can be as small as a compact group or as large as $\beta\nat$. It is, in a precise sense, the largest quotient of $\beta\nat$ that the system sees.

## Proximality and the Auslander–Ellis theorem

:::definition{#def-proximal}
Two points $x, y$ are **proximal** if $g x = g y$ for some $g \in E(X)$, equivalently $p \cdot x = p \cdot y$ for some $p \in \beta\nat$. The system is **distal** if no two distinct points are proximal.
:::

For a metric space $X$, $x$ and $y$ are proximal if and only if $\inf_n d(T^n x, T^n y) = 0$ (:ref{#ex-proximal-metric}): their orbits come arbitrarily close at the same times. Rotations are distal, since they are isometries. In the shift, $\mathbf 1_A$ and $\mathbf 1_B$ are proximal if and only if $A$ and $B$ agree on arbitrarily long intervals $[n, n + m)$, by the same characterization.

:::theorem[Auslander–Ellis]{#thm-auslander-ellis}
For every point $x$ of a dynamical system, there is a uniformly recurrent point $y \in \overline O(x)$ proximal to $x$. In fact, for every minimal idempotent $u \in \beta\nat$, $y = u \cdot x$ works.
:::

:::proof{of=thm-auslander-ellis}
Minimal idempotents exist (:ref{#thm-minimal-left-ideals}, :ref{#thm-minimal-idempotents}). Let $u$ be one and $y = u \cdot x$. Then $y \in \beta\nat \cdot x = \overline O(x)$. Next, $u \cdot y = (u + u) \cdot x = u \cdot x = y$, so $y$ is uniformly recurrent by :ref{#thm-uniform-recurrence}. Finally $u \cdot x = y = u \cdot y$, so $x$ and $y$ are proximal.
:::

Before ultrafilters, the theorem required a careful argument with minimal sets of the product system $X \times X$; with the algebra of $\beta\nat$ in place, it is three lines. The proof also shows that the uniformly recurrent point can be chosen in every minimal subset of $\overline O(x)$: if $L$ is a minimal left ideal with $L \cdot x = M$, an idempotent of $L$ gives $y \in M$.

:::quiz[the proof of the Auslander–Ellis theorem]
Which property of $u$ makes $y = u \cdot x$ proximal to $x$?

- [x] Idempotence: $u \cdot y = u \cdot u \cdot x = u \cdot x$, so $u$ identifies $x$ and $y$.
- [ ] Minimality.

  Minimality of $u$ is what makes $y$ uniformly recurrent; proximality holds for every idempotent.
- [ ] Nonprincipality.

  A principal idempotent, the ultrafilter at $0$, would give $y = x$, which is proximal to $x$ but not uniformly recurrent in general.
:::

:::corollary{#cor-distal-uniform}
In a distal system every point is uniformly recurrent, and $X$ is the disjoint union of its minimal subsets.
:::

:::proof{of=cor-distal-uniform}
Each $x$ is proximal to a uniformly recurrent point $y$ (:ref{#thm-auslander-ellis}), so $x = y$. The orbit closures are then minimal (:ref{#thm-uniform-recurrence}). Two minimal sets are equal or disjoint, since their intersection is closed and invariant; every point lies in its orbit closure.
:::

## Ellis' theorem on distal systems

:::theorem[Ellis]{#thm-ellis-distal}
A dynamical system is distal if and only if its Ellis semigroup is a group.
:::

**Intuition.** In any system, an idempotent $u$ of $E(X)$ identifies $x$ with $u x$: they are proximal, since $u(ux) = ux$. In a distal system this forces $u x = x$, so the only idempotent is the identity. Ellis–Numakura then places the identity in every closed left ideal $E(X) g$, which is the statement that $g$ has a left inverse.

:::proof{of=thm-ellis-distal}
The identity $\mathrm{id} = T^0$ belongs to $E(X)$ and is its identity element.

Suppose $E(X)$ is a group. If $g x = g y$ for some $g \in E(X)$, let $h$ be the inverse of $g$; then $x = h g x = h g y = y$. So the system is distal.

Conversely, suppose the system is distal. Let $u \in E(X)$ be an idempotent and $x \in X$. Then $u(u x) = u x$, so $u x$ and $x$ are proximal, and $u x = x$. Hence $u = \mathrm{id}$: the identity is the only idempotent. Let $g \in E(X)$. The set $E(X) g = \rho_g(E(X))$ is a closed left ideal, so it contains a minimal left ideal, which contains an idempotent (:ref{#thm-minimal-left-ideals}), necessarily $\mathrm{id}$. So $h g = \mathrm{id}$ for some $h \in E(X)$: every element has a left inverse. In a monoid where every element has a left inverse, every element is invertible: if $h g = \mathrm{id}$ and $k h = \mathrm{id}$, then $k = k (h g) = (k h) g = g$, so $g h = k h = \mathrm{id}$.
:::

:::quiz[Ellis' theorem]
In the proof that distality implies that $E(X)$ is a group, why is $u x$ proximal to $x$ for an idempotent $u$?

- [x] The element $u$ of $E(X)$ sends both points to the same point: $u(ux) = (uu) x = u x$.
- [ ] Because $u x$ lies in the orbit closure of $x$.

  Points in the orbit closure need not be proximal to $x$; in a rotation, they are not.
- [ ] Because $u$ is continuous.

  Elements of $E(X)$ need not be continuous, and continuity plays no role here.

---

Why does $E(X) g$ contain an idempotent?

- [x] It is a closed left ideal of a compact right topological semigroup, so it contains a minimal left ideal, which contains an idempotent by Ellis–Numakura.
- [ ] Because $g$ is idempotent.

  $g$ is arbitrary.
- [ ] Because $E(X)$ is a group.

  This is what is being proved.
:::

Ellis' theorem is the starting point of the structure theory of distal systems (Furstenberg's structure theorem), and of the use of the Ellis semigroup in the classification of minimal systems; these are beyond this course.

## The strength of the Auslander–Ellis theorem

In second-order arithmetic, a dynamical system is coded by a compact metric space and a continuous map. The proof above uses a minimal idempotent of $\beta\nat$, an object of third order. The following is known (Dzhafarov and Mummert, Section 10.6).
- *Almost periodic points.* The principle $\mathsf{AP}$, "every dynamical system on a closed subset of Cantor space has a uniformly recurrent point", which is Birkhoff's theorem (:ref{#cor-birkhoff}), is provable in $\mathsf{ACA}_0$ and lies strictly between $\mathsf{WKL}_0$ and $\mathsf{ACA}_0$ (Day, 2016; Dzhafarov and Mummert, Corollary 10.6.8 and Theorem 10.6.10).
- *Auslander–Ellis.* The Auslander–Ellis theorem implies $\mathsf{ACA}_0$. Over $\mathsf{ACA}_0$ it is equivalent to the iterated Hindman theorem $\mathsf{IHT}$ of the lesson on the strength of Hindman's theorem (Blass, Hirst and Simpson, Theorem 5.11, for one direction; Dzhafarov and Mummert, Theorem 10.6.15, for the other), and so it is provable in $\mathsf{ACA}_0^+$. Its exact strength is open.
- *Minimal idempotents.* Kreuzer (preprint, 2013, revised 2015) showed that over $\mathsf{ACA}_0$ it is also equivalent to the existence of partial minimal idempotent ultrafilters on countable algebras of sets, a second-order form of the proof above.

So the three-line proof hides a statement whose strength in reverse mathematics is not known, between $\mathsf{ACA}_0$ and $\mathsf{ACA}_0^+$, exactly like Hindman's theorem.

## Notes and references

The enveloping semigroup is due to Ellis (1960); Ellis' theorem on distal systems is from his 1958 paper, and the Auslander–Ellis theorem from Auslander (1960) and Ellis (1960). We follow Hindman and Strauss, Section 19.2 (Theorem 19.11 for :ref{#thm-ellis-semigroup}, Theorem 19.24 for :ref{#thm-auslander-ellis}), and Furstenberg, Chapter 8 (Theorem 8.7 is the Auslander–Ellis theorem). The proof of Ellis' theorem given here is the standard one through idempotents.

- R. Ellis, *A semigroup associated with a transformation group*, Transactions of the AMS 94 (1960), 272–281.
- R. Ellis, *Distal transformation groups*, Pacific Journal of Mathematics 8 (1958), 401–405.
- N. Hindman and D. Strauss, *Algebra in the Stone–Čech Compactification*, second edition, de Gruyter, 2012, Section 19.2.
- H. Furstenberg, *Recurrence in Ergodic Theory and Combinatorial Number Theory*, Princeton University Press, 1981, Chapter 8.
- D. D. Dzhafarov and C. Mummert, *Reverse Mathematics: Problems, Reductions, and Proofs*, Springer, 2022, Section 10.6.
- A. R. Day, *On the strength of two recurrence theorems*, Journal of Symbolic Logic 81 (2016), 1357–1374.
- A. P. Kreuzer, *Minimal idempotent ultrafilters and the Auslander–Ellis theorem*, preprint, arXiv:1305.6530, 2015.

:::::exercises
::::exercise{#ex-proximal-metric difficulty=2 objective="Characterize proximality in metric systems by the distance of orbits."}
Let $(X, T)$ be a dynamical system on a compact metric space $(X, d)$. Show that $x$ and $y$ are proximal if and only if $\inf_n d(T^n x, T^n y) = 0$.

:::solution
If $p \cdot x = p \cdot y$, then by :ref{#prop-limit-continuous} applied to the continuous map $d : X \times X \to \RR$ and to the pairs $(T^n x, T^n y)$, $p\text{-}\lim_n d(T^n x, T^n y) = d(p \cdot x, p \cdot y) = 0$. So for every $\varepsilon > 0$ the set $\{ n : d(T^n x, T^n y) < \varepsilon \}$ is in $p$, hence non-empty, and the infimum is $0$. Conversely, suppose the infimum is $0$. The sets $D_m = \{ n : d(T^n x, T^n y) < 1/m \}$ are non-empty and decrease, so they have the finite intersection property and are contained in an ultrafilter $p$ (:ref{#thm-ultrafilter-lemma}). Then $p\text{-}\lim_n d(T^n x, T^n y) = 0$, so $d(p \cdot x, p \cdot y) = 0$.
:::
::::

::::exercise{#ex-image-minimal-ideal difficulty=2 objective="Transport idempotents and minimal left ideals along a surjective homomorphism." lessons="hindman-theorem/idempotents"}
Let $\Phi : S \to S'$ be a continuous surjective homomorphism between compact right topological semigroups. Show that if $L$ is a minimal left ideal of $S$, then $\Phi(L)$ is a minimal left ideal of $S'$, and that $\Phi$ maps minimal idempotents to minimal idempotents.

:::solution
$\Phi(L)$ is non-empty and $S' \Phi(L) = \Phi(S) \Phi(L) = \Phi(SL) \subseteq \Phi(L)$, so it is a left ideal. Let $L' \subseteq \Phi(L)$ be a left ideal of $S'$, and $M = L \cap \Phi^{-1}(L')$. It is non-empty, since $L' \subseteq \Phi(L)$. For $s \in S$ and $x \in M$, $sx \in L$ and $\Phi(sx) = \Phi(s)\Phi(x) \in S' L' \subseteq L'$, so $M$ is a left ideal contained in $L$, hence $M = L$. So $\Phi(L) \subseteq L'$, and $L' = \Phi(L)$. If $u$ is a minimal idempotent, it lies in a minimal left ideal $L$ (:ref{#thm-minimal-idempotents}), and $\Phi(u)$ is an idempotent in the minimal left ideal $\Phi(L)$, hence minimal.
:::
::::

::::exercise{#ex-shift-discontinuous difficulty=2 objective="See that the Ellis semigroup of the shift consists of discontinuous maps, apart from the iterates."}
Let $p \in \nat^*$ and $g = \Phi(p) \in E(\Sigma_2)$. Show that $g$ is not continuous. (Hint: compare $g(\mathbf 1_A)$ with $g$ applied to the points $\mathbf 1_{A \cap [0, m)}$, which converge to $\mathbf 1_A$.)

:::solution
Take $A = \nat$. For every $m$, the set $A \cap [0, m)$ is finite, and $(g\, \mathbf 1_{[0, m)})(n) = 1$ if and only if $[0, m) - n \in p$; this set is finite, so not in $p$, and $g\, \mathbf 1_{[0, m)} = \mathbf 1_\emptyset$. But $\mathbf 1_{[0, m)} \to \mathbf 1_\nat$ as $m \to \infty$, and $g\, \mathbf 1_\nat = \mathbf 1_\nat$, since $\nat - n = \nat \in p$. So $g$ is not continuous at $\mathbf 1_\nat$.
:::
::::

::::exercise{#ex-auslander-ellis-hindman difficulty=3 objective="Derive Hindman's theorem from the Auslander–Ellis theorem through the shift, as in Furstenberg's dynamical proof." lessons="hindman-theorem/finite-sums"}
Let $c : \nat \to k$ be a coloring, seen as a point $x \in \Sigma_k$. Let $u$ be a minimal idempotent and $y = u \cdot x$. Show that the color $i = y(0)$ satisfies $c^{-1}(i) \in u$, and deduce Hindman's theorem. Then explain which property of $y$ a purely dynamical proof would use instead of the ultrafilter $u$.

:::solution
Evaluation at $0$ is continuous, so $y(0) = u\text{-}\lim_n x(n) = u\text{-}\lim_n c(n)$; in the finite discrete space $k$, this means $\{ n : c(n) = i \} \in u$. By :ref{#thm-galvin-glazer}, $c^{-1}(i)$ contains an $\mathrm{FS}$-set. A purely dynamical proof uses only that $y$ is uniformly recurrent and proximal to $x$: proximality gives times $n$ at which $\sigma^n x$ and $\sigma^n y$ agree on long initial segments, and uniform recurrence lets one return close to $y$; alternating the two produces, by induction, a sequence $(p_j)$ such that the colors of all sums of distinct $p_j$ equal $y(0)$ (Furstenberg, Proposition 8.10; Dzhafarov and Mummert, proof of Theorem 10.6.15).
:::
::::
:::::
