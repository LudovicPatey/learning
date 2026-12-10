---
title: Idempotents in compact semigroups
summary: Every compact Hausdorff right topological semigroup has an idempotent (Ellis–Numakura), and below every idempotent there is a minimal one.
duration: 35
prerequisites: [ultrafilters/stone-cech]
---

An idempotent ultrafilter, an ultrafilter $p$ with $p + p = p$, is the object behind Hindman's theorem: each member of $p$ will be shown to contain all finite sums of some infinite sequence. No idempotent can be written down, but their existence follows from a general fact about compact semigroups, the lemma of Ellis and Numakura. This lesson proves it, and develops the part of the structure theory of compact right topological semigroups that the track uses: minimal left ideals and minimal idempotents. The arguments are short and use only compactness, Zorn's lemma, and the continuity of right translations.

Throughout, $S$ is a **compact right topological semigroup**: a semigroup with a compact Hausdorff topology in which every right translation $\rho_s : x \mapsto xs$ is continuous (:ref{#def-right-topological}).

:::example{#ex-compact-semigroups}
1. $\beta S$ for a discrete semigroup $S$, and its closed subsemigroups such as $\nat^*$ (:ref{#thm-beta-semigroup}, :ref{#prop-remainder-ideal}).
2. Let $X$ be a compact Hausdorff space and $X^X$ the set of all functions $X \to X$, with the product topology (pointwise convergence) and composition $fg = f \circ g$. It is compact by Tychonoff's theorem. The right translation $f \mapsto f \circ g$ is continuous, since $(f \circ g)(x) = f(g(x))$ is a coordinate of $f$. The left translation $g \mapsto f \circ g$ is continuous when $f$ is, and not in general. This semigroup contains the enveloping semigroups of the course `topological-dynamics`.
3. A finite semigroup with the discrete topology, and a compact topological group.
:::

## The Ellis–Numakura lemma

An **idempotent** of $S$ is an element $e$ with $ee = e$; we write $E(S)$ for the set of idempotents.

:::theorem[Ellis–Numakura lemma]{#thm-ellis-numakura}
Every compact Hausdorff right topological semigroup has an idempotent.
:::

**Intuition.** Take a closed subsemigroup $A$ that is as small as possible, and $e \in A$. Smaller closed subsemigroups can be produced from $e$: the set $Ae$, and the set of $a \in A$ with $ae = e$. By minimality both are equal to $A$; the second equality says that $ee = e$.

:::proof{of=thm-ellis-numakura}
Let $\mathcal A$ be the family of non-empty closed subsets $A \subseteq S$ with $AA \subseteq A$, ordered by reverse inclusion. It contains $S$. If $\mathcal C \subseteq \mathcal A$ is a chain, its members are closed and any finitely many of them have a non-empty intersection (the smallest of them), so $\bigcap \mathcal C \neq \emptyset$ by compactness; it is closed and closed under products. By Zorn's lemma, there is a minimal $A \in \mathcal A$. Let $e \in A$.

The set $Ae = \rho_e(A)$ is compact, as the continuous image of a compact set, hence closed since $S$ is Hausdorff. It is a subsemigroup: $(ae)(be) = (aeb)e \in Ae$, since $aeb \in A$. And $Ae \subseteq A$. By minimality, $Ae = A$.

Let $B = \{ a \in A : ae = e \} = A \cap \rho_e^{-1}(\{ e \})$. It is closed, because $\{ e \}$ is closed and $\rho_e$ is continuous. It is non-empty, because $e \in A = Ae$. It is a subsemigroup: if $ae = e$ and $be = e$, then $abe = ae = e$. By minimality, $B = A$. In particular $e \in B$, that is, $ee = e$.
:::

:::quiz[the proof of the Ellis–Numakura lemma]
Where is the continuity of right translations used?

- [x] To see that $Ae$ is compact, and that $\{ a : ae = e \}$ is closed; both are statements about the map $\rho_e$.
- [ ] To see that intersections of chains of closed subsemigroups are non-empty.

  This uses only compactness.
- [ ] Nowhere; the argument is purely algebraic.

  Without topology the conclusion fails: $(\nat, +)$ without $0$ has no idempotent.

---

Why must $B = \{ a \in A : ae = e \}$ be non-empty?

- [x] Because $A = Ae$, so $e = ae$ for some $a \in A$.
- [ ] Because $e \in B$ by definition.

  This would assume $ee = e$, which is what we want to prove.
- [ ] Because $A$ is closed.

  Closedness does not produce elements.
:::

:::corollary{#cor-idempotent-ultrafilters}
There are idempotents in $\nat^*$: nonprincipal ultrafilters $p$ on $\nat$ with $p + p = p$.
:::

:::proof{of=cor-idempotent-ultrafilters}
$\nat^*$ is a closed subsemigroup of $\beta\nat$ (:ref{#prop-remainder-ideal}), hence a compact right topological semigroup.
:::

Since $0 + 0 = 0$, the principal ultrafilter at $0$ is idempotent in $\beta\nat$; the point of the corollary is that there are nonprincipal ones. In the semigroup $(\nat \setminus \{ 0 \}, +)$, no principal ultrafilter is idempotent. Note also that the proof gives no idempotent "explicitly", even relative to a nonprincipal ultrafilter: it uses Zorn's lemma a second time.

## Minimal left ideals

A **left ideal** of $S$ is a non-empty set $L \subseteq S$ with $SL \subseteq L$; a **right ideal** satisfies $LS \subseteq L$, and a **two-sided ideal** (or **ideal**) is both. A left ideal is **minimal** if it contains no other left ideal. For every $x \in S$, the set $Sx = \rho_x(S)$ is a left ideal, and it is compact.

:::theorem{#thm-minimal-left-ideals}
1. Every left ideal of $S$ contains a minimal left ideal.
2. If $L$ is a minimal left ideal and $x \in L$, then $L = Sx$. In particular, minimal left ideals are closed, and each contains an idempotent.
3. Every two-sided ideal of $S$ contains every minimal left ideal.
:::

:::proof{of=thm-minimal-left-ideals}
1. Let $L$ be a left ideal and $x \in L$. The closed left ideals contained in $Sx \subseteq L$, ordered by reverse inclusion, form a non-empty family in which every chain has a non-empty intersection (by compactness), which is again a closed left ideal. By Zorn's lemma there is a minimal closed left ideal $M \subseteq L$. It is minimal among all left ideals: if $L' \subseteq M$ is a left ideal and $y \in L'$, then $Sy$ is a closed left ideal with $Sy \subseteq L' \subseteq M$, so $Sy = M$ and $L' = M$.
2. $Sx$ is a left ideal contained in $L$, so $Sx = L$ by minimality. Then $L$ is compact, and a compact subsemigroup (it is closed under products since $LL \subseteq SL \subseteq L$). By :ref{#thm-ellis-numakura}, it contains an idempotent.
3. Let $I$ be an ideal and $L$ a minimal left ideal. For $x \in I$ and $y \in L$, $xy \in I$ (as $I$ is a right ideal) and $xy \in L$ (as $L$ is a left ideal). So $I \cap L$ is non-empty; it is a left ideal, as an intersection of left ideals, and it is contained in $L$. So $I \cap L = L$, that is, $L \subseteq I$.
:::

By (3), the union $K(S)$ of all minimal left ideals is contained in every ideal; it is itself an ideal (if $L$ is a minimal left ideal and $s \in S$, then $Ls$ is again a minimal left ideal), so $K(S)$ is the **smallest ideal** of $S$. We will not need this fact, which is proved in Hindman and Strauss, Theorem 2.8.

## Minimal idempotents

Idempotents are ordered by
$$
e \leq f \iff e = ef = fe.
$$
This relation is reflexive on idempotents, antisymmetric ($e = ef = fe$ and $f = fe = ef$ give $e = f$) and transitive (if $e = ef = fe$ and $f = fg = gf$, then $eg = efg = ef = e$ and $ge = gfe = fe = e$). An idempotent is **minimal** if it is minimal for this order.

:::theorem{#thm-minimal-idempotents}
1. An idempotent that belongs to a minimal left ideal is minimal.
2. For every idempotent $e$ there is an idempotent $f \leq e$ that belongs to a minimal left ideal. In particular, $f$ is minimal.
3. An idempotent is minimal if and only if it belongs to a minimal left ideal.
:::

**Intuition.** Minimality of a left ideal is a strong property: every element $y$ of a minimal left ideal $L$ generates it, $L = Sy$. If $g \leq f$ with $f \in L$, then $g = gf \in L$, so $g$ also generates $L$, and $f$ can be written $f = xg$; this forces $f = g$. To go below a given idempotent $e$, one works inside the left ideal $Se$, whose elements $x$ satisfy $xe = x$.

:::proof{of=thm-minimal-idempotents}
1. Let $f$ be an idempotent in a minimal left ideal $L$, and $g \leq f$ an idempotent. Then $g = gf \in L$, so $L = Sg$ (:ref{#thm-minimal-left-ideals}), and $f = xg$ for some $x \in S$. Hence $fg = xgg = xg = f$. But $fg = g$ since $g \leq f$. So $f = g$.
2. The set $Se$ is a left ideal; it contains a minimal left ideal $L$, which contains an idempotent $u$ (:ref{#thm-minimal-left-ideals}). Since $u \in Se$, write $u = ye$; then $ue = yee = ye = u$. Let $f = eu$. Then $f \in L$, since $L$ is a left ideal, and
$$
ff = eueu = e(ue)u = euu = eu = f, \quad ef = eeu = eu = f, \quad fe = eue = eu = f.
$$
So $f$ is an idempotent with $f \leq e$, and it is minimal by (1).
3. One direction is (1). If $e$ is minimal, (2) gives an idempotent $f \leq e$ in a minimal left ideal, and $f = e$ by minimality of $e$.
:::

:::quiz[the existence of minimal idempotents below a given one]
In part (2), why is $u$ replaced by $f = eu$ instead of being used directly?

- [x] $u$ lies in a minimal left ideal, but there is no reason for $u \leq e$; multiplying by $e$ on the left produces an element below $e$, and left multiplication keeps it in $L$.

  The identity $ue = u$, which holds because $u \in Se$, is what makes $f$ idempotent and below $e$ on the right as well.
- [ ] Because $u$ might not be idempotent.

  $u$ is an idempotent by choice.
- [ ] Because $eu$ is minimal for any idempotent $u$.

  Minimality of $f$ comes from $f \in L$, not from the form $eu$.
:::

The relation $\leq$ will be used in two ways. In the course `topological-dynamics`, minimal idempotents of $\beta\nat$ give the uniformly recurrent points and the van der Waerden theorem. In the course `gowers-theorem`, the order relates idempotents on different levels: $U \leq V$ will mean that $U$ absorbs $V$ on both sides.

## Closures of subsemigroups

The **topological center** $\Lambda(S)$ is the set of $x$ such that $\lambda_x : y \mapsto xy$ is continuous. In $\beta T$, it contains $T$ (:ref{#thm-beta-semigroup}). Closures of algebraic objects contained in the topological center keep their algebraic properties.

:::proposition{#prop-closure-subsemigroup}
Let $T \subseteq \Lambda(S)$ be a subsemigroup of $S$ and $J \subseteq T$ an ideal of $T$. Then $\overline T$ is a subsemigroup of $S$, and $\overline J$ is an ideal of $\overline T$.
:::

:::proof{of=prop-closure-subsemigroup}
For $t \in T$, $\lambda_t$ is continuous, so $t \overline T = \lambda_t(\overline T) \subseteq \overline{tT} \subseteq \overline T$. So $T y \subseteq \overline T$ for every $y \in \overline T$, and $\overline T y = \rho_y(\overline T) \subseteq \overline{Ty} \subseteq \overline T$. Hence $\overline T$ is a subsemigroup.

For the ideal: if $t \in T$ and $j \in J$, then $tj, jt \in J$. As above, $t \overline J \subseteq \overline{tJ} \subseteq \overline J$ and $j \overline T \subseteq \overline{jT} \subseteq \overline J$, using the continuity of $\lambda_t$ and $\lambda_j$. Let $x \in \overline J$ and $y \in \overline T$. Then $J y \subseteq \overline J$ by the second inclusion, so $xy \in \rho_y(\overline J) \subseteq \overline{Jy} \subseteq \overline J$. And $T x \subseteq \overline J$ by the first inclusion, so $yx \in \rho_x(\overline T) \subseteq \overline{Tx} \subseteq \overline J$.
:::

The hypothesis $T \subseteq \Lambda(S)$ is used only for the first step, $t \overline T \subseteq \overline T$; the second step uses right translations, which are always continuous.

::::exercise{#ex-idempotent-product-group difficulty=2 objective="Compute minimal left ideals and minimal idempotents in a finite semigroup and in a function semigroup."}
1. Let $S$ be a finite set, with the discrete topology and the operation $xy = y$ (each product is its right factor). Show that it is a semigroup, determine its left ideals, its idempotents and the order $\leq$.
2. Let $X$ be a compact Hausdorff space. Show that an element of $X^X$ is idempotent if and only if it is a retraction (it is the identity on its range), and that the minimal idempotents of $X^X$ are the constant maps.

:::solution
1. $(xy)z = z = x(yz)$. Every element is idempotent ($xx = x$). A non-empty set $L$ is a left ideal if $SL \subseteq L$, and $sy = y$, so every non-empty subset is a left ideal, and the minimal left ideals are the singletons. For idempotents $e$, $f$, $e \leq f$ means $e = ef = fe$; but $ef = f$, so $e \leq f$ if and only if $e = f$: all idempotents are minimal, in accordance with :ref{#thm-minimal-idempotents}, since each $\{ e \}$ is a minimal left ideal.
2. $f \circ f = f$ means $f(f(x)) = f(x)$ for every $x$, that is, $f$ is the identity on its range. If $g \leq f$, then $g = f \circ g$, so the range of $g$ is contained in the range of $f$, where $f$ is the identity. A constant map $c_a$ is idempotent, and if $g \leq c_a$ then the range of $g$ is $\{ a \}$, so $g = c_a$: constant maps are minimal. Conversely, if $f$ is an idempotent and $a$ is in its range, then $c_a \circ f = c_a$ and $f \circ c_a = c_{f(a)} = c_a$, so $c_a \leq f$; if $f$ is minimal, $f = c_a$.
:::
::::

## Notes and references

The lemma is due to Numakura (1952) and Wallace for compact topological semigroups, and to Ellis (1958, Lemma 1) for semigroups in which translations on one side are continuous (Hindman and Strauss, Notes to Chapter 2). We follow Todorcevic, Section 2.1 (Lemma 2.1, Lemmas 2.2–2.3, Corollaries 2.4–2.5), whose proof of the existence of minimal idempotents below a given one is the one given here, and Hindman and Strauss, Section 2.2 (Theorem 2.5, Corollary 2.6) and Section 1.7 (Theorems 1.38 and 1.60).

- S. Todorcevic, *Introduction to Ramsey Spaces*, Princeton University Press, 2010, Section 2.1.
- N. Hindman and D. Strauss, *Algebra in the Stone–Čech Compactification*, second edition, de Gruyter, 2012, Sections 1.4–1.7, 2.2 and 2.3.
- R. Ellis, *Distal transformation groups*, Pacific Journal of Mathematics 8 (1958), 401–405.
- K. Numakura, *On bicompact semigroups*, Mathematical Journal of Okayama University 1 (1952), 99–108.

:::::exercises
::::exercise{#ex-idempotent-without-compactness difficulty=1 objective="See why compactness and the Hausdorff property are needed in the Ellis–Numakura lemma."}
Give a semigroup with no idempotent, and explain which step of the proof of :ref{#thm-ellis-numakura} fails when it is given the discrete topology.

:::solution
$(\nat \setminus \{ 0 \}, +)$ has no idempotent, since $n + n \neq n$ for $n \geq 1$. With the discrete topology it is right topological and Hausdorff, but not compact, and the first step fails: the closed subsemigroups $\{ n : n \geq m \}$ form a chain whose intersection is empty, so there is no minimal closed subsemigroup.
:::
::::

::::exercise{#ex-idempotent-subsemigroup-ideals difficulty=2 objective="Find idempotents in prescribed closed subsemigroups of βℕ." lessons="ultrafilters/stone-cech"}
Show that for every $m \geq 1$ there is an idempotent of $\nat^*$ containing $m\nat$, and that there is an idempotent $p \in \nat^*$ containing all the sets $2^n\nat$, $n \in \nat$.

:::solution
By :ref{#ex-closure-subsemigroup}, $\overline{m\nat} \cap \nat^*$ and $\bigcap_n \overline{2^n\nat} \cap \nat^*$ are closed subsemigroups of $\beta\nat$. They are non-empty: the families $\{ m\nat \} \cup \{\text{cofinite sets}\}$ and $\{ 2^n\nat : n \in \nat \} \cup \{\text{cofinite sets}\}$ have the finite intersection property, so they are contained in ultrafilters (:ref{#thm-ultrafilter-lemma}), which are nonprincipal. By :ref{#thm-ellis-numakura}, each contains an idempotent. (By :ref{#ex-extension-homomorphism}, every idempotent of $\beta\nat$ contains every $m\nat$ anyway.)
:::
::::

::::exercise{#ex-minimal-idempotent-nonprincipal difficulty=2 objective="Locate the minimal idempotents of βℕ in the remainder." lessons="ultrafilters/stone-cech"}
Show that every minimal left ideal of $\beta\nat$ is contained in $\nat^*$. Deduce that every minimal idempotent of $\beta\nat$ is nonprincipal, and that the principal ultrafilter at $0$ is an idempotent that is not minimal.

:::solution
$\nat^*$ is an ideal of $\beta\nat$ (:ref{#prop-remainder-ideal}), so it contains every minimal left ideal by :ref{#thm-minimal-left-ideals}. A minimal idempotent belongs to a minimal left ideal (:ref{#thm-minimal-idempotents}), hence to $\nat^*$. The principal ultrafilter at $0$ is the identity of $\beta\nat$, so it is idempotent; it is not minimal, since minimal idempotents are nonprincipal (and every idempotent $f$ satisfies $f \leq 0$).
:::
::::

::::exercise{#ex-left-ideal-translate difficulty=2 objective="Show that right translates of minimal left ideals are minimal left ideals."}
Let $L$ be a minimal left ideal of $S$ and $s \in S$. Show that $Ls$ is a minimal left ideal. Deduce that the union of all minimal left ideals is a two-sided ideal.

:::solution
$Ls$ is non-empty, and $S(Ls) = (SL)s \subseteq Ls$, so it is a left ideal. Let $L' \subseteq Ls$ be a left ideal. Let $M = \{ x \in L : xs \in L' \}$. It is non-empty, since $L' \neq \emptyset$ and $L' \subseteq Ls$. It is a left ideal: if $x \in M$ and $t \in S$, then $tx \in L$ and $(tx)s = t(xs) \in L'$. Since $M \subseteq L$, minimality gives $M = L$, so $Ls \subseteq L'$, and $L' = Ls$. The union $K$ of the minimal left ideals is a left ideal (a union of left ideals) and, by what we have shown, $Ks \subseteq K$ for every $s$; so it is a two-sided ideal.
:::
::::
:::::
