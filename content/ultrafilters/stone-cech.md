---
title: The Stone–Čech compactification and its semigroup
summary: The space βS of ultrafilters on a discrete set S is its Stone–Čech compactification, and a semigroup operation on S extends to βS, which becomes a compact right topological semigroup.
duration: 45
prerequisites: [ultrafilters-and-limits]
---

The ultrafilters on a set form a compact space, in which the set itself sits as a dense set of isolated points. This space is the largest compactification of a discrete set: every map to a compact Hausdorff space extends to it. When the set carries an associative operation, such as addition on $\nat$, the operation extends as well, and the space of ultrafilters becomes a compact semigroup in which multiplication is continuous in one variable only. This lesson builds these objects. The next course finds idempotents in them, and with these idempotents proves Hindman's theorem.

## The space of ultrafilters

Let $S$ be a non-empty set, with the discrete topology. Write $\beta S$ for the set of ultrafilters on $S$, and for $A \subseteq S$,
$$
\widehat A = \{ p \in \beta S : A \in p \}.
$$

:::lemma{#lem-hat-algebra}
For $A, B \subseteq S$: $\widehat{A \cap B} = \widehat A \cap \widehat B$, $\widehat{A \cup B} = \widehat A \cup \widehat B$, $\widehat{S \setminus A} = \beta S \setminus \widehat A$, and $\widehat A = \emptyset$ if and only if $A = \emptyset$.
:::

:::proof{of=lem-hat-algebra}
The first equality is closure of ultrafilters under intersections and supersets, the second is :ref{#prop-ultrafilter-basic}(1), and the third is the definition of an ultrafilter. If $A \neq \emptyset$, the principal ultrafilter at a point of $A$ belongs to $\widehat A$.
:::

So the sets $\widehat A$ are closed under finite intersections, and they form the basis of a topology on $\beta S$. Each $\widehat A$ is **clopen** (closed and open), since its complement is $\widehat{S \setminus A}$. For $s \in S$, write $e(s)$ for the principal ultrafilter at $s$.

:::theorem{#thm-beta-compact}
1. $\beta S$ is a compact Hausdorff space.
2. The map $e$ is injective, each $e(s)$ is an isolated point, and $e(S)$ is dense in $\beta S$.
3. For $A \subseteq S$, the closure of $e(A)$ is $\widehat A$.
:::

:::proof{of=thm-beta-compact}
1. *Hausdorff.* If $p \neq q$, there is $A \in p \setminus q$; then $\widehat A$ and $\widehat{S \setminus A}$ are disjoint open sets containing $p$ and $q$. *Compact.* It suffices to show that every cover by basic open sets $\widehat{A_i}$, $i \in I$, has a finite subcover. If not, then for every finite $F \subseteq I$, $\bigcup_{i \in F} \widehat{A_i} \neq \beta S$, that is, $\widehat{\bigcap_{i \in F} (S \setminus A_i)} \neq \emptyset$, and $\bigcap_{i \in F} (S \setminus A_i) \neq \emptyset$ by :ref{#lem-hat-algebra}. So the family $\{ S \setminus A_i : i \in I \}$ has the finite intersection property and is contained in an ultrafilter $p$ (:ref{#thm-ultrafilter-lemma}). Then $p$ belongs to no $\widehat{A_i}$, and the sets $\widehat{A_i}$ do not cover $\beta S$.
2. $e(s) \neq e(t)$ for $s \neq t$, since $\{ s \}$ is in one and not in the other. The set $\widehat{\{ s \}} = \{ e(s) \}$ is open, so $e(s)$ is isolated. Every non-empty basic open set $\widehat A$ has $A \neq \emptyset$ and contains $e(s)$ for $s \in A$.
3. $\widehat A$ is closed and contains $e(A)$. Conversely, let $p \in \widehat A$ and let $\widehat B$ be a basic neighborhood of $p$. Then $A \cap B \in p$, so $A \cap B$ contains a point $s$, and $e(s) \in \widehat B \cap e(A)$. So $p$ is in the closure of $e(A)$.
:::

From now on we identify $s$ with $e(s)$, so that $S \subseteq \beta S$. Then $\widehat A$ is the closure of $A$ in $\beta S$, and we also write it $\overline{A}$. The set $S$ is open in $\beta S$, as a union of isolated points, so the **remainder** $S^* = \beta S \setminus S$, the set of nonprincipal ultrafilters, is closed, hence compact.

The space $\beta S$ is very large: when $S$ is infinite of cardinality $\kappa$, it has $2^{2^\kappa}$ points (Pospíšil; Hindman and Strauss, Theorem 3.58). In particular $\beta\nat$ is not metrizable: a compact metric space has at most $2^{\aleph_0}$ points. A sharper reason is that no sequence of distinct points of $\beta\nat$ converges (:ref{#ex-no-convergent-sequences}).

:::figure[The space $\beta\nat$. The natural numbers are isolated points; the remainder $\nat^*$ consists of the nonprincipal ultrafilters. For a set $A$, here the even numbers, the closure $\overline A$ is the clopen set of ultrafilters containing $A$; its trace on $\nat^*$ is the set of nonprincipal ultrafilters containing $A$.]
<svg class="fig" viewBox="0 0 600 200" width="600" role="img" aria-label="The space beta N: the natural numbers as isolated points on the left, accumulating on the remainder N star, drawn as a large region on the right. The even numbers and the clopen closure of the set of even numbers are shaded; the closure meets the remainder in the nonprincipal ultrafilters containing the evens"><ellipse cx="460" cy="100" rx="130" ry="72" class="soft-fill"/><path d="M330,100 A130,72 0 0 1 590,100 z" class="accent-fill" opacity="0.3"/><ellipse cx="460" cy="100" rx="130" ry="72" fill="none" class="ink-stroke" stroke-width="1.2"/><line x1="330" y1="100" x2="590" y2="100" class="muted-stroke" stroke-width="1" stroke-dasharray="4 3"/><text x="460" y="78" text-anchor="middle" class="label">contain the evens</text><text x="460" y="130" text-anchor="middle" class="label">contain the odds</text><text x="460" y="194" text-anchor="middle" class="math">ℕ<tspan dy="-6" font-size="11">∗</tspan></text><circle cx="30.0" cy="78" r="5.0" class="accent-fill"/><text x="30.0" y="66" text-anchor="middle" class="math">0</text><circle cx="76.0" cy="122" r="4.5" class="ink-fill"/><text x="76.0" y="142" text-anchor="middle" class="math">1</text><circle cx="112.8" cy="78" r="4.1" class="accent-fill"/><text x="112.8" y="66" text-anchor="middle" class="math">2</text><circle cx="142.2" cy="122" r="3.6" class="ink-fill"/><text x="142.2" y="142" text-anchor="middle" class="math">3</text><circle cx="165.8" cy="78" r="3.2" class="accent-fill"/><text x="165.8" y="66" text-anchor="middle" class="math">4</text><circle cx="184.6" cy="122" r="2.8" class="ink-fill"/><text x="184.6" y="142" text-anchor="middle" class="math">5</text><circle cx="199.7" cy="78" r="2.3" class="accent-fill"/><circle cx="211.8" cy="122" r="1.9" class="ink-fill"/><circle cx="221.4" cy="78" r="1.6" class="accent-fill"/><circle cx="229.1" cy="122" r="1.6" class="ink-fill"/><circle cx="235.3" cy="78" r="1.6" class="accent-fill"/><circle cx="240.2" cy="122" r="1.6" class="ink-fill"/><circle cx="244.2" cy="78" r="1.6" class="accent-fill"/><circle cx="247.4" cy="122" r="1.6" class="ink-fill"/><text x="40" y="180" class="label">isolated points of ℕ (evens shaded)</text><rect x="18" y="60" width="300" height="36" rx="18" fill="none" class="accent-stroke" stroke-width="1.2" stroke-dasharray="5 4"/><text x="20" y="40" class="label">closure of the evens: the evens and the shaded half of ℕ∗</text></svg>
:::

## The universal property

:::theorem[Stone–Čech extension]{#thm-stone-cech-extension}
Let $K$ be a compact Hausdorff space and $f : S \to K$ any function. There is a unique continuous function $\widetilde f : \beta S \to K$ extending $f$, namely
$$
\widetilde f(p) = p\text{-}\lim_s f(s).
$$
:::

:::proof{of=thm-stone-cech-extension}
The $p$-limit exists and is unique by :ref{#thm-ultrafilter-limit}. For $p = e(t)$ principal, $(\forall^p s)\, f(s) \in U$ means $f(t) \in U$, so $\widetilde f(e(t)) = f(t)$: the function extends $f$.

*Continuity.* Let $p \in \beta S$ and $U$ an open neighborhood of $\widetilde f(p)$. A compact Hausdorff space is regular, so there is an open set $V$ with $\widetilde f(p) \in V \subseteq \overline V \subseteq U$. The set $A = \{ s : f(s) \in V \}$ belongs to $p$, so $\widehat A$ is a neighborhood of $p$. Let $q \in \widehat A$. If $\widetilde f(q) \notin \overline V$, there is an open $W \ni \widetilde f(q)$ disjoint from $V$, and $\{ s : f(s) \in W \} \in q$; but this set is disjoint from $A \in q$, a contradiction. So $\widetilde f(\widehat A) \subseteq \overline V \subseteq U$.

*Uniqueness.* Two continuous functions into a Hausdorff space that agree on a dense set agree everywhere: the set where they agree is closed.
:::

This property characterizes $\beta S$ up to homeomorphism among compact Hausdorff spaces containing $S$ as a dense subset, by the usual argument with the extensions of the two inclusions. For this reason $\beta S$ is called the **Stone–Čech compactification** of the discrete space $S$. (Every completely regular space $X$ has a Stone–Čech compactification $\beta X$; for discrete $X$ it is the space of ultrafilters. We only need the discrete case.)

:::example{#ex-extensions}
1. The map $n \mapsto (-1)^n$ into $\{ -1, 1 \}$ extends to the continuous function that sends $p$ to $1$ if $2\nat \in p$, and to $-1$ otherwise.
2. For $m \geq 1$, reduction modulo $m$ is a map $\nat \to \ZZ / m\ZZ$ into a finite, hence compact, discrete space. Its extension sends $p$ to the unique residue $r$ with $m\nat + r \in p$.
3. A function $g : S \to T$ between sets extends to a continuous function $\beta S \to \beta T$, the map $p \mapsto g(p) = \{ B : g^{-1}(B) \in p \}$ of :ref{#ex-ultrafilter-image}.
:::

## Extending a semigroup operation

Let $(S, \cdot)$ be a semigroup, that is, a set with an associative operation. For $s \in S$ and $A \subseteq S$, let
$$
s^{-1}A = \{ t \in S : st \in A \}.
$$
For the semigroup $(\nat, +)$ this set is written $A - s = \{ t : s + t \in A \}$.

:::definition{#def-ultrafilter-product}
For $p, q \in \beta S$, let
$$
p \cdot q = \{ A \subseteq S : \{ s \in S : s^{-1}A \in q \} \in p \}.
$$
Equivalently, $A \in p \cdot q$ if and only if $(\forall^p s)(\forall^q t)\, st \in A$.
:::

The two forms agree because $s^{-1}A \in q$ means $(\forall^q t)\, st \in A$. The product first lets $t$ range over a $q$-large set, then $s$ over a $p$-large set. In $(\nat, +)$:
$$
A \in p + q \iff (\forall^p m)(\forall^q n)\ m + n \in A \iff \{ m : A - m \in q \} \in p.
$$

:::lemma{#lem-product-limits}
1. $p \cdot q$ is an ultrafilter on $S$, and for $s, t \in S$, $e(s) \cdot e(t) = e(st)$.
2. For $s \in S$, $s \cdot q = q\text{-}\lim_t\, st$, the value at $q$ of the extension of the map $\lambda_s : t \mapsto st$.
3. $p \cdot q = p\text{-}\lim_s\, (s \cdot q)$.
:::

:::proof{of=lem-product-limits}
1. The map $A \mapsto \{ s : s^{-1}A \in q \}$ commutes with intersections and complements, because $A \mapsto s^{-1}A$ does and $q$ is an ultrafilter; it sends $S$ to $S$. So the sets $A$ that it sends into $p$ form an ultrafilter. For principal ultrafilters, $A \in e(s) \cdot e(t)$ if and only if $s^{-1}A \ni t$, that is, $st \in A$.
2. By definition $A \in s \cdot q$ if and only if $s^{-1}A = \lambda_s^{-1}(A) \in q$, so $s \cdot q$ is the image $\lambda_s(q)$ of :ref{#ex-ultrafilter-image}, which equals $q\text{-}\lim_t\, st$ in $\beta S$ (:ref{#ex-ultrafilter-image}, with $y_u = u$).
3. Let $r = p\text{-}\lim_s\, (s \cdot q)$. Since $\widehat A$ is clopen, $r \in \widehat A$ if and only if $(\forall^p s)\, s \cdot q \in \widehat A$: if $r \in \widehat A$, apply the definition of the limit to the open set $\widehat A$; if $r \notin \widehat A$, apply it to its complement. So $A \in r$ if and only if $(\forall^p s)\, s^{-1}A \in q$, that is, $A \in p \cdot q$.
:::

:::theorem{#thm-beta-semigroup}
Let $(S, \cdot)$ be a semigroup.
1. $(\beta S, \cdot)$ is a semigroup, and $S$ is a subsemigroup.
2. For every $q \in \beta S$, the map $\rho_q : p \mapsto p \cdot q$ is continuous.
3. For every $s \in S$, the map $\lambda_s : q \mapsto s \cdot q$ is continuous.
:::

:::proof{of=thm-beta-semigroup}
1. By :ref{#lem-product-limits}, $p \cdot q \in \beta S$ and the product extends that of $S$. *Associativity.* For $s, u \in S$ and $A \subseteq S$, $(su)^{-1}A = u^{-1}(s^{-1}A)$, because $(su)t = s(ut)$. Hence, for $s \in S$,
$$
s^{-1}\{ u : u^{-1}A \in r \} = \{ u : (su)^{-1}A \in r \} = \{ u : u^{-1}(s^{-1}A) \in r \}.
$$
This set belongs to $q$ if and only if $s^{-1}A \in q \cdot r$. Therefore
$$
\begin{aligned}
A \in (p \cdot q) \cdot r &\iff \{ u : u^{-1}A \in r \} \in p \cdot q \\
&\iff \{ s : s^{-1}\{ u : u^{-1}A \in r \} \in q \} \in p \\
&\iff \{ s : s^{-1}A \in q \cdot r \} \in p \iff A \in p \cdot (q \cdot r).
\end{aligned}
$$
2. $\rho_q^{-1}(\widehat A) = \{ p : A \in p \cdot q \} = \widehat B$ for $B = \{ s : s^{-1}A \in q \}$, which is open.
3. $\lambda_s^{-1}(\widehat A) = \{ q : s^{-1}A \in q \} = \widehat{s^{-1}A}$, which is open.
:::

:::definition{#def-right-topological}
A **right topological semigroup** is a semigroup with a topology in which every right translation $\rho_q : x \mapsto xq$ is continuous. Its **topological center** is the set of $x$ such that the left translation $\lambda_x : y \mapsto xy$ is continuous as well.
:::

So $\beta S$ is a compact Hausdorff right topological semigroup whose topological center contains $S$. It is not a topological semigroup. For $(\nat, +)$, the center of $\beta\nat$, the set of elements that commute with all others, is $\nat$ (Hindman and Strauss, Theorem 6.10), and so is its topological center (their Remark 6.11): for every $p \in \nat^*$ there is $q$ with $p + q \neq q + p$, and $\lambda_p$ is not continuous. Exercise :ref{#ex-two-ultrafilter-quantifiers} shows why commutativity has no reason to hold: the two orders of the quantifiers $\forall^p$ and $\forall^q$ are different statements.

Hindman and Strauss, and Todorcevic, use this convention, in which right translations are continuous (Todorcevic calls such objects simply *compact semigroups*). Other authors, Bergelson for instance, use the mirror convention, in which left translations are continuous; the theory is the same up to reversing products. We keep the convention of Hindman and Strauss throughout the track.

:::quiz[the extension of the operation]
In the proof of associativity, which property of $S$ is used?

- [x] The associativity of $S$ itself, in the form $(su)^{-1}A = u^{-1}(s^{-1}A)$.
- [ ] The commutativity of $S$.

  Commutativity is never used; the proof applies to every semigroup, and $\beta S$ is not commutative in general even when $S$ is.
- [ ] The continuity of left translations.

  The proof is purely combinatorial; continuity plays no role in associativity.

---

Why is $\rho_q$ continuous while $\lambda_p$, for $p$ nonprincipal, need not be?

- [x] The condition $A \in p \cdot q$ is a condition on $p$ alone once $q$ is fixed, namely $B \in p$ for a set $B$ computed from $A$ and $q$; with $p$ fixed, it is not of the form "$C \in q$" for a single set $C$.

  For $s \in S$ the condition does take this form, with $C = s^{-1}A$, which is why $\lambda_s$ is continuous.
- [ ] Because $\beta S$ is not Hausdorff.

  It is Hausdorff.
- [ ] Because $\lambda_p$ is not defined on principal ultrafilters.

  It is defined everywhere.
:::

## The semigroup $\beta\nat$

From now on, $\beta\nat$ carries the extension of addition. For nonprincipal ultrafilters, sums can be computed with the quantifier rules.

:::proposition{#prop-remainder-ideal}
The remainder $\nat^*$ is a closed ideal of $\beta\nat$: if $p \in \beta\nat$ and $q \in \nat^*$, then $p + q$ and $q + p$ belong to $\nat^*$.
:::

:::proof{of=prop-remainder-ideal}
It is closed because $\nat$ is open. By :ref{#prop-ultrafilter-basic}, an ultrafilter is nonprincipal if and only if it contains no finite set. Let $F$ be finite and $q \in \nat^*$. For every $m$, $F - m$ is finite, so $F - m \notin q$; hence $\{ m : F - m \in q \} = \emptyset \notin p$ and $F \notin p + q$. For the other order, $F - m = \emptyset$ when $m > \max F$, so $\{ m : F - m \in p \}$ is contained in $\{ 0, \dots, \max F \}$, which is not in $q$; hence $F \notin q + p$.
:::

:::example{#ex-sums-ultrafilters}
1. Let $p \in \nat^*$ contain the set $2\nat$ of even numbers. Then $2\nat \in p + p$, since $2\nat - m = 2\nat$ for even $m$. If instead $p$ contains the odd numbers, $2\nat - m$ is the set of odd numbers for odd $m$, which belongs to $p$, so again $2\nat \in p + p$. In both cases, $p + p$ contains the even numbers.
2. More generally, the extension $\pi : \beta\nat \to \ZZ / m\ZZ$ of reduction modulo $m$ is a homomorphism (:ref{#ex-extension-homomorphism}): $\pi(p + q) = \pi(p) + \pi(q)$.
:::

::::exercise{#ex-extension-homomorphism difficulty=2 objective="Show that extensions of homomorphisms into compact topological semigroups are homomorphisms." lessons="hindman-theorem/finite-sums"}
Let $S$ be a semigroup, $K$ a compact Hausdorff semigroup in which multiplication $K \times K \to K$ is continuous, and $f : S \to K$ a homomorphism. Show that $\widetilde f(p \cdot q) = \widetilde f(p)\, \widetilde f(q)$ for all $p, q \in \beta S$. Deduce that every idempotent $p$ of $\beta\nat$ (that is, $p + p = p$) contains $m\nat$ for every $m \geq 1$.

:::solution
Fix $s \in S$. The maps $q \mapsto \widetilde f(s \cdot q)$ and $q \mapsto f(s)\, \widetilde f(q)$ are continuous on $\beta S$, the first by :ref{#thm-beta-semigroup}(3) and the second because multiplication in $K$ is continuous. On $t \in S$ they take the values $f(st)$ and $f(s) f(t)$, which are equal. By density of $S$ and :ref{#thm-stone-cech-extension} (uniqueness argument), they agree everywhere: $\widetilde f(s \cdot q) = f(s)\, \widetilde f(q)$. Now fix $q$. The maps $p \mapsto \widetilde f(p \cdot q)$ and $p \mapsto \widetilde f(p)\, \widetilde f(q)$ are continuous, by :ref{#thm-beta-semigroup}(2) and continuity of multiplication in $K$, and they agree on $S$ by the first step. So they agree everywhere.

Apply this to reduction modulo $m$, $f : \nat \to \ZZ / m\ZZ$, a homomorphism into a finite group with the discrete topology. If $p + p = p$, then $\widetilde f(p) + \widetilde f(p) = \widetilde f(p)$ in $\ZZ / m\ZZ$, so $\widetilde f(p) = 0$, which means $m\nat \in p$ (:ref{#ex-extensions}).
:::
::::

The continuity of multiplication in $K$ is necessary in this argument, in both variables; this is exactly what fails in $\beta S$ itself, and it is the reason why $\beta S$ is not a topological semigroup although $S$ is one.

## Notes and references

The space of ultrafilters is due to Stone (1937), in his representation theorem for Boolean algebras ($\beta S$ is the Stone space of the Boolean algebra $\mathcal P(S)$), and Čech (1937) constructed the compactification of a completely regular space. The extension of the operation of a semigroup to $\beta S$ was made explicit by Ellis (1969), and its systematic use in Ramsey theory starts with the Galvin–Glazer proof of Hindman's theorem (1975), presented in the next course. We follow Hindman and Strauss, Chapters 3 and 4, and their convention: right translations are continuous. The proofs here are written with the ultrafilter quantifier, as Todorcevic suggests (his Remark 2.14).

- N. Hindman and D. Strauss, *Algebra in the Stone–Čech Compactification*, second edition, de Gruyter, 2012: Sections 3.2 and 3.3 for the space $\beta D$ and the extension property (Theorem 3.27), Theorem 3.58 for the cardinality, Section 4.1 for the extension of the operation (Theorems 4.1 and 4.4), Corollary 4.33 for the remainder, Theorem 6.10 and Remark 6.11 for the center.
- S. Todorcevic, *Introduction to Ramsey Spaces*, Annals of Mathematics Studies 174, Princeton University Press, 2010, Section 2.2 (the same construction for partial semigroups).
- M. H. Stone, *Applications of the theory of Boolean rings to general topology*, Transactions of the AMS 41 (1937), 375–481.

:::::exercises
::::exercise{#ex-no-convergent-sequences difficulty=3 objective="Show that no sequence of distinct points of βℕ converges, by separating subsequences with disjoint sets."}
Let $(p_n)$ be a sequence of distinct points of $\beta\nat$ converging to $p$. Derive a contradiction. (Hint: build $n_0 < n_1 < \cdots$ and pairwise disjoint sets $A_k \in p_{n_k}$ with $A_k \notin p$, and consider the union of the $A_k$ with $k$ even.)

:::solution
Removing at most one term, we may assume $p_n \neq p$ for all $n$. For each $n$ choose $D_n \in p \setminus p_n$. We build $n_k$ and $A_k$ by induction, with the $A_k$ pairwise disjoint, $A_k \in p_{n_k}$ and $A_k \notin p$. Given $A_0, \dots, A_{k-1}$, the set $D = \nat \setminus (A_0 \cup \cdots \cup A_{k-1})$ belongs to $p$, since no $A_j$ does. The set $\widehat D$ is a neighborhood of $p$, so $D \in p_n$ for all large $n$; choose $n_k > n_{k-1}$ with $D \in p_{n_k}$, and let $A_k = D \setminus D_{n_k}$. It belongs to $p_{n_k}$, it is disjoint from $A_0, \dots, A_{k-1}$, and it is not in $p$ because it is disjoint from $D_{n_k} \in p$.

Let $X = \bigcup_{k \text{ even}} A_k$ and $Y = \bigcup_{k \text{ odd}} A_k$, which are disjoint. For even $k$, $p_{n_k} \in \widehat X$; the subsequence $(p_{n_{2j}})$ converges to $p$ and $\widehat X$ is closed, so $p \in \widehat X$. In the same way $p \in \widehat Y$. Then $X \cap Y \in p$, but $X \cap Y = \emptyset$.
:::
::::

::::exercise{#ex-remainder-no-isolated difficulty=1 objective="Check that the remainder has no isolated points."}
Show that $\nat^*$ has no isolated points: every non-empty open subset of $\nat^*$ contains at least two points.

:::solution
A non-empty open subset of $\nat^*$ contains a non-empty basic set $\widehat A \cap \nat^*$. It contains a nonprincipal ultrafilter containing $A$, so $A$ is infinite. Split $A$ into two disjoint infinite sets $A_0$ and $A_1$. Each $A_i$, together with the cofinite sets, has the finite intersection property, so it is contained in a nonprincipal ultrafilter $p_i$ (:ref{#thm-ultrafilter-lemma}). Then $p_0 \neq p_1$, and both are in $\widehat A \cap \nat^*$.
:::
::::

::::exercise{#ex-closure-subsemigroup difficulty=2 objective="Find closed subsemigroups of βℕ defined by divisibility and by tails."}
Show that the following sets are closed subsemigroups of $\beta\nat$: (1) $\overline{m\nat}$ for $m \geq 1$; (2) $\bigcap_{n} \overline{2^n\nat} \cap \nat^*$. Is $\overline{A}$ a subsemigroup whenever $A$ is a subsemigroup of $\nat$?

:::solution
We prove the general statement: if $A \subseteq \nat$ is closed under addition, then $\overline A$ is a subsemigroup. Let $p, q \in \overline A$. For $m \in A$, $A - m \supseteq A$, so $A - m \in q$. Hence $\{ m : A - m \in q \} \supseteq A \in p$, and $A \in p + q$. This answers the last question positively, and gives (1), since $m\nat$ is closed under addition and $\overline{m\nat}$ is closed. For (2), each $\overline{2^n\nat}$ is a closed subsemigroup, and so is $\nat^*$ (:ref{#prop-remainder-ideal}); an intersection of closed subsemigroups is a closed subsemigroup.
:::
::::
:::::
