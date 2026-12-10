---
title: Ultrafilters and limits
summary: 'Ultrafilters, the quantifier "for almost all" and limits along an ultrafilter, with a proof of Ramsey''s theorem from a nonprincipal ultrafilter.'
duration: 40
prerequisites: []
---

An ultrafilter on $\nat$ decides, for every set of natural numbers, whether it is "large" or "small", in a way that is closed under finite intersections and that makes exactly one of a set and its complement large. Nonprincipal ultrafilters cannot be described explicitly, but they are convenient: they turn statements about "many" elements into statements about one object, and they give every bounded sequence of reals, and every sequence in a compact space, a limit. This lesson introduces ultrafilters, the quantifier they define, and limits along ultrafilters. It ends with a proof of Ramsey's theorem for pairs from one nonprincipal ultrafilter, the model of the arguments of the whole track.

Throughout, $\nat = \{ 0, 1, 2, \dots \}$, and topological spaces are not assumed metrizable.

## Filters and ultrafilters

:::definition{#def-filter}
Let $S$ be a non-empty set. A **filter** on $S$ is a family $\F$ of subsets of $S$ such that
1. $S \in \F$ and $\emptyset \notin \F$;
2. if $A, B \in \F$, then $A \cap B \in \F$;
3. if $A \in \F$ and $A \subseteq B \subseteq S$, then $B \in \F$.

An **ultrafilter** is a filter $p$ such that for every $A \subseteq S$, either $A \in p$ or $S \setminus A \in p$.
:::

Not both: $A \cap (S \setminus A) = \emptyset$. The members of a filter are thought of as large sets, and an ultrafilter is a filter that has an opinion on every set.

:::example{#ex-filters}
1. For $s \in S$, the family $\{ A \subseteq S : s \in A \}$ is an ultrafilter, the **principal ultrafilter** at $s$. An ultrafilter is **nonprincipal** if it is not of this form.
2. The cofinite subsets of $\nat$ form a filter, the **Fréchet filter**. It is not an ultrafilter: neither the even numbers nor the odd numbers are cofinite.
:::

The next proposition collects the properties of ultrafilters used constantly in what follows.

:::proposition{#prop-ultrafilter-basic}
Let $p$ be an ultrafilter on $S$.
1. If $A \cup B \in p$, then $A \in p$ or $B \in p$. More generally, if $S = A_0 \cup \cdots \cup A_{k-1}$, then some $A_i$ belongs to $p$.
2. $p$ is a maximal filter: no filter strictly contains it. Conversely, a maximal filter is an ultrafilter.
3. If $p$ contains a finite set $F$, then $p$ is principal, at a point of $F$. So a nonprincipal ultrafilter on $\nat$ contains every cofinite set.
:::

:::proof{of=prop-ultrafilter-basic}
1. If neither $A$ nor $B$ is in $p$, then $S \setminus A$ and $S \setminus B$ are, and so is their intersection $S \setminus (A \cup B)$; then $A \cup B \notin p$. The general case follows by induction on $k$, from $S \in p$.
2. Let $\F \supseteq p$ be a filter and $A \in \F$. If $A \notin p$, then $S \setminus A \in p \subseteq \F$, and $\emptyset = A \cap (S \setminus A) \in \F$, a contradiction. So $\F = p$. Conversely, let $\F$ be a maximal filter and $A \subseteq S$. If $A$ meets every member of $\F$, the family $\{ B : B \supseteq A \cap C \text{ for some } C \in \F \}$ is a filter containing $\F$ and $A$, so $A \in \F$ by maximality. Otherwise some $C \in \F$ is disjoint from $A$, so $C \subseteq S \setminus A$ and $S \setminus A \in \F$.
3. Write $F = \{ s_0, \dots, s_{k-1} \}$. By (1) applied to $S = \{ s_0 \} \cup \cdots \cup \{ s_{k-1} \} \cup (S \setminus F)$, and since $S \setminus F \notin p$, some $\{ s_i \}$ belongs to $p$, and then $p$ is the principal ultrafilter at $s_i$. For the last statement, a nonprincipal ultrafilter contains no finite set, hence contains the complement of every finite set.
:::

A family of sets has the **finite intersection property** if every finite subfamily has non-empty intersection.

:::theorem[Ultrafilter lemma]{#thm-ultrafilter-lemma}
Every family of subsets of $S$ with the finite intersection property is contained in an ultrafilter on $S$. In particular, there are nonprincipal ultrafilters on $\nat$.
:::

:::proof{of=thm-ultrafilter-lemma}
Let $\mathcal G$ have the finite intersection property. The sets containing a finite intersection of members of $\mathcal G$ form a filter $\F_0$. The filters containing $\F_0$, ordered by inclusion, form a non-empty partial order in which every chain has an upper bound, its union (a union of a chain of filters is a filter, because the conditions of :ref{#def-filter} involve finitely many sets at a time). By Zorn's lemma, there is a maximal filter $p \supseteq \F_0$, and it is an ultrafilter by :ref{#prop-ultrafilter-basic}. For the second statement, apply this to the Fréchet filter; by :ref{#prop-ultrafilter-basic}, an ultrafilter that contains every cofinite set contains no finite set, so it is nonprincipal.
:::

The axiom of choice cannot be avoided: it is consistent with $\mathsf{ZF}$ that every ultrafilter on $\nat$ is principal (Feferman, 1965). No nonprincipal ultrafilter will ever be exhibited, and the proofs below use ultrafilters only through the properties above.

## The ultrafilter quantifier

:::notation{#not-ultrafilter-quantifier}
For an ultrafilter $p$ on $S$ and a property $\varphi(s)$, write $(\forall^p s)\, \varphi(s)$, read "for $p$-almost all $s$, $\varphi(s)$", when $\{ s \in S : \varphi(s) \} \in p$.
:::

This quantifier behaves like an ordinary quantifier in some respects and not in others.

:::proposition{#prop-quantifier-rules}
Let $p$ be an ultrafilter on $S$, and $\varphi$, $\psi$ properties.
1. $(\forall^p s)(\varphi(s) \wedge \psi(s))$ if and only if $(\forall^p s)\varphi(s)$ and $(\forall^p s)\psi(s)$.
2. $(\forall^p s)(\varphi(s) \vee \psi(s))$ if and only if $(\forall^p s)\varphi(s)$ or $(\forall^p s)\psi(s)$.
3. $(\forall^p s)\, \neg \varphi(s)$ if and only if $\neg (\forall^p s) \varphi(s)$.
4. If $\theta$ does not depend on $s$, then $(\forall^p s)\, \theta$ if and only if $\theta$.
:::

:::proof{of=prop-quantifier-rules}
(1) is closure under intersections and supersets; (2) is :ref{#prop-ultrafilter-basic}(1) together with closure under supersets; (3) is the definition of an ultrafilter; for (4), the set of $s$ satisfying $\theta$ is $S$ or $\emptyset$.
:::

So $\forall^p$ is at the same time a universal quantifier, by (1), and an existential one, by (2): it commutes with all the Boolean connectives. It does not commute with ordinary quantifiers over infinite sets: if $p$ is nonprincipal, then $(\forall n)(\forall^p m)\, m \neq n$, but not $(\forall^p m)(\forall n)\, m \neq n$. It does not commute with another ultrafilter quantifier either: for nonprincipal $p$, $(\forall^p m)(\forall^p n)\, m < n$ holds, since $\{ n : n > m \}$ is cofinite, while $(\forall^p n)(\forall^p m)\, m < n$ fails. This failure of commutativity will become the non-commutativity of the semigroup $\beta\nat$ in the next lesson.

## Limits along an ultrafilter

:::definition{#def-ultrafilter-limit}
Let $X$ be a topological space, $(x_s)_{s \in S}$ a family of points of $X$, and $p$ an ultrafilter on $S$. A point $y \in X$ is a **$p$-limit** of $(x_s)$ if for every open set $U \ni y$, $(\forall^p s)\, x_s \in U$. We write $y = p\text{-}\lim_s x_s$.
:::

:::theorem{#thm-ultrafilter-limit}
If $X$ is compact and Hausdorff, every family $(x_s)_{s \in S}$ has exactly one $p$-limit, for every ultrafilter $p$ on $S$.
:::

:::proof{of=thm-ultrafilter-limit}
*Existence.* Suppose no point is a $p$-limit. Then every $y \in X$ has an open neighborhood $U_y$ with $\{ s : x_s \in U_y \} \notin p$. By compactness, $X = U_{y_0} \cup \cdots \cup U_{y_{k-1}}$ for some $y_0, \dots, y_{k-1}$. Then $S$ is the union of the $k$ sets $\{ s : x_s \in U_{y_i} \}$, and one of them is in $p$ by :ref{#prop-ultrafilter-basic}, a contradiction.

*Uniqueness.* If $y \neq z$ were both $p$-limits, take disjoint open sets $U \ni y$ and $V \ni z$. Then $\{ s : x_s \in U \}$ and $\{ s : x_s \in V \}$ would both be in $p$, but they are disjoint.
:::

Compactness gives existence and the Hausdorff property gives uniqueness. Without compactness, the sequence $x_n = n$ in $\RR$ has no $p$-limit for nonprincipal $p$; without the Hausdorff property, limits need not be unique.

:::example{#ex-ultrafilter-limits}
Let $p$ be a nonprincipal ultrafilter on $\nat$.
1. If $x_n \to y$ in the usual sense, then $p\text{-}\lim_n x_n = y$: every neighborhood of $y$ contains $x_n$ for a cofinite set of $n$, which is in $p$.
2. In $[-1, 1]$, $p\text{-}\lim_n (-1)^n$ is $1$ if the set of even numbers belongs to $p$, and $-1$ otherwise. So the limit depends on $p$.
3. For $A \subseteq \nat$, in the space $\{ 0, 1 \}$, $p\text{-}\lim_n \mathbf 1_A(n) = 1$ if and only if $A \in p$. An ultrafilter is thus recovered from the limits it assigns.
4. For a bounded sequence of reals and nonprincipal $p$, $p\text{-}\lim_n x_n$ is a limit point of the sequence, and every limit point is obtained for some nonprincipal $p$ (:ref{#ex-limit-points}).
:::

:::proposition{#prop-limit-continuous}
Let $X$, $Y$ be compact Hausdorff spaces and $g : X \to Y$ continuous. Then $g(p\text{-}\lim_s x_s) = p\text{-}\lim_s g(x_s)$. In particular, in $\RR$, $p$-limits are linear and multiplicative on bounded sequences.
:::

:::proof{of=prop-limit-continuous}
Let $y = p\text{-}\lim_s x_s$ and $V$ an open neighborhood of $g(y)$. Then $g^{-1}(V)$ is an open neighborhood of $y$, so $(\forall^p s)\, x_s \in g^{-1}(V)$, that is, $(\forall^p s)\, g(x_s) \in V$. For the second statement, apply this to addition and multiplication on $[-M, M]^2$, whose images are compact intervals, and to the family of pairs $(x_s, y_s)$, whose $p$-limit in $[-M, M]^2$ is the pair of $p$-limits, since a basic neighborhood of a pair is a product of neighborhoods.
:::

## Ramsey's theorem from an ultrafilter

The ultrafilter quantifier makes the proof of Ramsey's theorem a short induction. For a coloring $c : [\nat]^2 \to k$, write $c(x, y)$ for $c(\{ x, y \})$ when $x < y$.

:::theorem[Ramsey]{#thm-ramsey-ultrafilter}
For every coloring $c : [\nat]^2 \to k$, there is an infinite set $H$ such that $c$ is constant on $[H]^2$.
:::

**Intuition.** Fix a nonprincipal ultrafilter $p$. For each $x$, almost all $y$ (in the sense of $p$) give the pair $\{ x, y \}$ the same color, which we call the color of $x$. Almost all $x$ have the same color $i$. We then choose $x_0 < x_1 < \cdots$ one at a time, each of color $i$ and giving color $i$ to its pairs with all the previous ones; at each step this excludes a set outside $p$, so the choice is possible.

:::proof{of=thm-ramsey-ultrafilter}
Let $p$ be a nonprincipal ultrafilter on $\nat$. For each $x$, the sets $\{ y > x : c(x, y) = j \}$, $j < k$, together with the finite set $\{ y : y \leq x \}$, cover $\nat$. The finite set is not in $p$, so exactly one of the others is, by :ref{#prop-ultrafilter-basic}; let $i_x$ be its color $j$. In the same way, there is $i < k$ with $A = \{ x : i_x = i \} \in p$. For $x \in A$, let $B_x = \{ y > x : c(x, y) = i \}$, which belongs to $p$.

Define $x_0 < x_1 < \cdots$ by induction: $x_n$ is the least element of
$$
A \cap B_{x_0} \cap \cdots \cap B_{x_{n-1}}.
$$
This set is in $p$, as a finite intersection of members of $p$, so it is not empty. For $m < n$, $x_n \in B_{x_m}$, so $x_n > x_m$ and $c(x_m, x_n) = i$. The set $H = \{ x_n : n \in \nat \}$ is infinite, and $c$ has the constant value $i$ on $[H]^2$.
:::

:::quiz[the ultrafilter proof of Ramsey's theorem]
Where is it used that $p$ is nonprincipal?

- [x] To guarantee that $\{ y : y \leq x \} \notin p$, so that for $p$-almost all $y$ the pair $\{ x, y \}$ has $y > x$ and a well-defined color.

  It also makes the sets $B_x$ infinite, so that $x_n > x_{n-1}$ can always be found.
- [ ] To make the set $A$ infinite.

  This is a consequence of the same fact, not a separate use: every member of a nonprincipal ultrafilter is infinite.
- [ ] Nowhere: a principal ultrafilter would also work.

  For the principal ultrafilter at $a$, every member contains $a$, and the induction would have to choose $x_n = a$ for every $n$; the set $\{ y : y \leq a \}$ belongs to it.

---

Why does the proof choose the color $i_x$ of each $x$ first, and then one color $i$ for $p$-almost all $x$?

- [x] Because a homogeneous set needs the same color for the pairs $\{ x_m, x_n \}$ with different first elements $x_m$; the second application of the ultrafilter makes the color independent of $x_m$.
- [ ] Because $c$ might not be defined on all pairs.

  The coloring is total on $[\nat]^2$.
- [ ] To make the construction computable.

  Nothing about the construction is effective; the ultrafilter is not computable in any sense.
:::

The proof gives no information on the complexity of $H$: the ultrafilter is a non-constructive object. The course `ramsey-theorem` of the reverse mathematics track measures what Ramsey's theorem needs, through effective arguments that replace the ultrafilter by a sequence of finitely many decisions (:ref{#prop-erdos-rado-tree}). The same contrast will appear for Hindman's theorem.

::::exercise{#ex-ramsey-triples-ultrafilter difficulty=2 objective="Extend the ultrafilter proof of Ramsey's theorem to colorings of triples by an induction on the exponent."}
Let $p$ be a nonprincipal ultrafilter on $\nat$. Show by induction on $n \geq 1$ that for every coloring $c : [\nat]^n \to k$ there is an infinite homogeneous set, using the following idea: for $x_1 < \cdots < x_{n-1}$, let $c'(x_1, \dots, x_{n-1})$ be the color $j$ such that $(\forall^p y)\, c(x_1, \dots, x_{n-1}, y) = j$.

:::solution
For $n = 1$, one of the $k$ color classes is in $p$, and it is infinite. Suppose the statement holds for $n - 1 \geq 1$, and let $c : [\nat]^n \to k$. The coloring $c'$ of $[\nat]^{n-1}$ is well defined, as in the proof of :ref{#thm-ramsey-ultrafilter}. We build $x_0 < x_1 < \cdots$ such that, for every $m$ and every $(n-1)$-element set $F \subseteq \{ x_0, \dots, x_{m-1} \}$, $c(F \cup \{ x_m \}) = c'(F)$. Given $x_0, \dots, x_{m-1}$, the set of $y > x_{m-1}$ with $c(F \cup \{ y \}) = c'(F)$ for all such $F$ is a finite intersection of members of $p$, hence non-empty; let $x_m$ be its least element. Let $X = \{ x_m : m \in \nat \}$. Apply the induction hypothesis to $c'$ restricted to $[X]^{n-1}$ (transported to $[\nat]^{n-1}$ along the increasing enumeration of $X$): there is an infinite $H \subseteq X$ on which $c'$ is constant, of color $i$. For $F \cup \{ y \} \in [H]^n$ with $F < y$, we have $y = x_m$ with $F \subseteq \{ x_0, \dots, x_{m-1} \}$, so $c(F \cup \{ y \}) = c'(F) = i$. So $H$ is homogeneous for $c$.
:::
::::

## Notes and references

Filters were introduced by Cartan (1937) for convergence in general topology; the ultrafilter lemma is due to Tarski (1930). The consistency of "every ultrafilter on $\nat$ is principal" with $\mathsf{ZF}$ is due to Feferman (1965). Ultrafilters and the finite intersection property are in Hindman and Strauss, Section 3.1 (Theorem 3.8 for the ultrafilter lemma), and limits along ultrafilters in their Section 3.5 (Definition 3.44, Theorem 3.48). Todorcevic writes his proofs with the ultrafilter quantifier, which he introduces in Section 2.2. The ultrafilter proof of Ramsey's theorem is folklore.

- N. Hindman and D. Strauss, *Algebra in the Stone–Čech Compactification*, second edition, de Gruyter, 2012, Sections 3.1 and 3.5.
- S. Todorcevic, *Introduction to Ramsey Spaces*, Annals of Mathematics Studies 174, Princeton University Press, 2010, Section 2.2.
- W. W. Comfort, *Ultrafilters: some old and some new results*, Bulletin of the AMS 83 (1977), 417–455.
- S. Feferman, *Some applications of the notions of forcing and generic sets*, Fundamenta Mathematicae 56 (1965), 325–345.

:::::exercises
::::exercise{#ex-limit-points difficulty=2 objective="Relate limits along ultrafilters to the limit points of a sequence."}
Let $(x_n)$ be a bounded sequence of reals. Show that a real $y$ is $p\text{-}\lim_n x_n$ for some nonprincipal ultrafilter $p$ if and only if $y$ is a limit point of the sequence, that is, every neighborhood of $y$ contains $x_n$ for infinitely many $n$.

:::solution
If $y = p\text{-}\lim_n x_n$ with $p$ nonprincipal, then for every neighborhood $U$ of $y$, $\{ n : x_n \in U \} \in p$, and members of a nonprincipal ultrafilter are infinite (:ref{#prop-ultrafilter-basic}). Conversely, if $y$ is a limit point, the family consisting of the cofinite sets and of the sets $\{ n : |x_n - y| < 1/m \}$, $m \geq 1$, has the finite intersection property: a finite subfamily contains finitely many cofinite sets and is dominated by one set $\{ n : |x_n - y| < 1/m \}$, which is infinite, so its intersection with a cofinite set is non-empty. By :ref{#thm-ultrafilter-lemma}, it is contained in an ultrafilter $p$, which is nonprincipal because it contains the cofinite sets, and $p\text{-}\lim_n x_n = y$ because every neighborhood of $y$ contains an interval of radius $1/m$.
:::
::::

::::exercise{#ex-ultrafilter-measure difficulty=1 objective="See an ultrafilter as a finitely additive two-valued measure."}
Show that ultrafilters on $S$ correspond exactly to the functions $\mu : \mathcal P(S) \to \{ 0, 1 \}$ such that $\mu(S) = 1$ and $\mu(A \cup B) = \mu(A) + \mu(B)$ for disjoint $A$, $B$. Which ultrafilters give a countably additive $\mu$ when $S = \nat$?

:::solution
Given $p$, let $\mu(A) = 1$ if $A \in p$ and $0$ otherwise. Then $\mu(S) = 1$, and for disjoint $A$ and $B$, at most one of them is in $p$, and $A \cup B \in p$ if and only if one of them is (:ref{#prop-ultrafilter-basic}); so $\mu(A \cup B) = \mu(A) + \mu(B)$. Conversely, given $\mu$, let $p = \{ A : \mu(A) = 1 \}$. Additivity gives monotonicity ($B = A \cup (B \setminus A)$), so $p$ is closed under supersets; $\mu(\emptyset) = 0$ since $\mu(S) = \mu(S) + \mu(\emptyset)$; for $A \subseteq S$, $\mu(A) + \mu(S \setminus A) = 1$, so exactly one of $A$ and its complement is in $p$; and if $A, B \in p$ but $A \cap B \notin p$, then $S \setminus (A \cap B) = (S \setminus A) \cup (A \setminus B)$ has measure $1$ while $\mu(S \setminus A) = 0$ and $\mu(A \setminus B) \leq \mu(S \setminus B) = 0$, a contradiction. The two constructions are inverse to each other. If $\mu$ is countably additive on $\nat$, then $1 = \mu(\nat) = \sum_n \mu(\{ n \})$, so some $\{ n \}$ has measure $1$ and $p$ is principal; principal ultrafilters give countably additive measures (Dirac measures). So exactly the principal ones.
:::
::::

::::exercise{#ex-two-ultrafilter-quantifiers difficulty=2 objective="Check that two ultrafilter quantifiers do not commute in general, and when they do."}
Let $p$ and $q$ be ultrafilters on $\nat$. Show that $(\forall^p m)(\forall^q n)\, \varphi(m, n)$ and $(\forall^q n)(\forall^p m)\, \varphi(m, n)$ are equivalent for every $\varphi$ if $p$ or $q$ is principal. Show that they are not equivalent when $p = q$ is nonprincipal.

:::solution
If $p$ is principal at $a$, then $(\forall^p m)\psi(m)$ is equivalent to $\psi(a)$ for every $\psi$. So the first statement is $(\forall^q n)\varphi(a, n)$, and the second is $(\forall^q n)\varphi(a, n)$ as well. The case where $q$ is principal is symmetric. If $p = q$ is nonprincipal, take $\varphi(m, n)$ to be $m < n$. For every $m$, $\{ n : n > m \}$ is cofinite, hence in $p$; so $(\forall^p m)(\forall^p n)\, m < n$ holds. The second statement is $(\forall^p n)(\forall^p m)\, m < n$; for every $n$, $\{ m : m < n \}$ is finite, hence not in $p$, so $(\forall^p m)\, m < n$ fails for every $n$, and the statement is false.
:::
::::

::::exercise{#ex-ultrafilter-image difficulty=1 objective="Push ultrafilters forward along functions and compute limits of images."}
Let $f : S \to T$ and let $p$ be an ultrafilter on $S$. Show that $f(p) = \{ B \subseteq T : f^{-1}(B) \in p \}$ is an ultrafilter on $T$, and that for every family $(y_t)_{t \in T}$ in a compact Hausdorff space, $f(p)\text{-}\lim_t y_t = p\text{-}\lim_s y_{f(s)}$. When is $f(p)$ principal?

:::solution
Preimages commute with intersections and complements, and $f^{-1}(T) = S$, $f^{-1}(\emptyset) = \emptyset$; so $f(p)$ is an ultrafilter. Let $y = p\text{-}\lim_s y_{f(s)}$ and $U$ an open neighborhood of $y$. Then $\{ s : y_{f(s)} \in U \} = f^{-1}(\{ t : y_t \in U \})$ is in $p$, so $\{ t : y_t \in U \} \in f(p)$; hence $y$ is the $f(p)$-limit. Finally $f(p)$ is principal at $t$ if and only if $f^{-1}(\{ t \}) \in p$. For instance, if $p$ is principal at $s$, then $f(p)$ is principal at $f(s)$; if $p$ is nonprincipal and $f$ is finite-to-one, then $f(p)$ is nonprincipal, since every $f^{-1}(\{ t \})$ is finite.
:::
::::
:::::
