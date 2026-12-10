---
title: The Galvin–Prikry theorem
summary: Open subsets of the space of infinite sets of natural numbers have the Ramsey property, by combinatorial forcing; the strength of this statement is that of ATR₀.
duration: 45
prerequisites: [ramsey-theorem/jockusch]
---

Ramsey's theorem colors the $n$-element subsets of $\nat$. Many applications in analysis need to color the **infinite** subsets: a subsequence of a sequence $(x_n)$ is given by an infinite set $M \subseteq \nat$, and a property of subsequences, such as "the subsequence converges" or "the subsequence is equivalent to a basis", is a set of infinite sets. This lesson proves that sets of infinite sets that are open, in a natural topology, have the Ramsey property: some infinite $L$ has all its infinite subsets inside the set, or all outside it. The proof introduces **combinatorial forcing**, the method of accepting and rejecting finite sets, which is the basic technique of infinite-dimensional Ramsey theory. The next lessons apply it to Banach spaces.

## The Ramsey property

We write $[M]^\omega$ for the set of infinite subsets of a set $M \subseteq \nat$, and $[M]^{<\omega}$ for the set of its finite subsets. An infinite set $M$ is identified with the increasing enumeration of its elements, $M = \{ m_0 < m_1 < \cdots \}$, so $[\nat]^\omega$ is a subset of the Baire space $\nat^\nat$, and we give it the induced topology. A finite set $s$ is an **initial segment** of a set $M$ if $s = \{ m \in M : m < n \}$ for some $n$; we write $s \sqsubseteq M$. The sets
$$
\langle s \rangle = \{ M \in [\nat]^\omega : s \sqsubseteq M \}, \qquad s \in [\nat]^{<\omega},
$$
form a basis of clopen sets of the topology: a set $\mathcal X \subseteq [\nat]^\omega$ is open if and only if every $M \in \mathcal X$ has an initial segment $s$ with $\langle s \rangle \subseteq \mathcal X$.

:::definition{#def-ramsey-property}
A set $\mathcal X \subseteq [\nat]^\omega$ has the **Ramsey property** if there is $L \in [\nat]^\omega$ such that $[L]^\omega \subseteq \mathcal X$ or $[L]^\omega \cap \mathcal X = \emptyset$. Such an $L$ is **homogeneous** for $\mathcal X$.
:::

The definition is symmetric: $\mathcal X$ has the Ramsey property if and only if its complement has it.

:::example{#ex-ramsey-property-examples}
1. *Ramsey's theorem.* Let $c : [\nat]^n \to 2$ and let $\mathcal X$ be the set of $M$ whose first $n$ elements have color $0$. Membership of $M$ in $\mathcal X$ depends only on the first $n$ elements of $M$, so $\mathcal X$ is clopen. An infinite set $L$ is homogeneous for $\mathcal X$ if and only if it is homogeneous for $c$: every $n$-element subset of $L$ is the set of the first $n$ elements of some infinite subset of $L$. So $\mathsf{RT}^n_2$ (:ref{#def-rt}) is the Ramsey property for a special kind of clopen set.
2. *Convergent subsequences.* Let $(a_n)$ be a bounded sequence of reals and $\mathcal X$ the set of $M$ such that $(a_n)_{n \in M}$ converges. By the Bolzano–Weierstrass theorem, some $L$ has $(a_n)_{n \in L}$ convergent, and then every subsequence converges: $[L]^\omega \subseteq \mathcal X$. Here $\mathcal X$ is not open, but it is Borel ($\Pi^0_3$).
3. *A set without the Ramsey property.* Call $M$ and $N$ equivalent if their symmetric difference is finite. Using the axiom of choice, pick a representative $r(M)$ in each equivalence class, and let $\mathcal X$ be the set of $M$ such that $|M \mathbin{\triangle} r(M)|$ is even. For every infinite $L$, the sets $L$ and $L \setminus \{ \min L \}$ are equivalent, have the same representative, and the parities of their distances to it differ. So one of them is in $\mathcal X$ and the other is not, and $L$ is not homogeneous.
:::

The third example shows that a restriction on $\mathcal X$ is needed. The theorem of this lesson is that open sets, hence also closed sets, have the Ramsey property.

## Combinatorial forcing

Fix $\mathcal X \subseteq [\nat]^\omega$. For a finite set $s$ and an infinite set $M$, let
$$
[s, M] = \{ s \cup N : N \in [M]^\omega,\ \max s < \min N \},
$$
the infinite sets that begin with $s$ and continue inside $M$ (with $\max \emptyset = -1$). Note that $[s, M]$ depends only on the elements of $M$ above $\max s$.

:::figure[The finite set $s$, an infinite set $M$, and a member $s \cup N$ of $[s, M]$: only the elements of $M$ above $\max s$ matter.]
<svg class="fig" viewBox="0 0 640 150" width="640" role="img" aria-label="Three copies of the natural numbers from 0 to 19. First row: the finite set s with elements 1, 4, 6. Second row: an infinite set M; its elements above max s, which is 6, are highlighted. Third row: a member of the interval [s, M], made of s followed by elements 8, 11, 14, 17 of M, continuing to infinity"><line x1="112" y1="34" x2="600" y2="34" class="muted-stroke" stroke-width="1"/><text x="608" y="38" class="label">⋯</text><text x="100" y="39" text-anchor="end" class="math">s</text><circle cx="120" cy="34" r="2" class="muted-fill"/><circle cx="144" cy="34" r="2" class="muted-fill"/><circle cx="168" cy="34" r="2" class="muted-fill"/><circle cx="192" cy="34" r="2" class="muted-fill"/><circle cx="216" cy="34" r="2" class="muted-fill"/><circle cx="240" cy="34" r="2" class="muted-fill"/><circle cx="264" cy="34" r="2" class="muted-fill"/><circle cx="288" cy="34" r="2" class="muted-fill"/><circle cx="312" cy="34" r="2" class="muted-fill"/><circle cx="336" cy="34" r="2" class="muted-fill"/><circle cx="360" cy="34" r="2" class="muted-fill"/><circle cx="384" cy="34" r="2" class="muted-fill"/><circle cx="408" cy="34" r="2" class="muted-fill"/><circle cx="432" cy="34" r="2" class="muted-fill"/><circle cx="456" cy="34" r="2" class="muted-fill"/><circle cx="480" cy="34" r="2" class="muted-fill"/><circle cx="504" cy="34" r="2" class="muted-fill"/><circle cx="528" cy="34" r="2" class="muted-fill"/><circle cx="552" cy="34" r="2" class="muted-fill"/><circle cx="576" cy="34" r="2" class="muted-fill"/><line x1="112" y1="74" x2="600" y2="74" class="muted-stroke" stroke-width="1"/><text x="608" y="78" class="label">⋯</text><text x="100" y="79" text-anchor="end" class="math">M</text><circle cx="120" cy="74" r="2" class="muted-fill"/><circle cx="144" cy="74" r="2" class="muted-fill"/><circle cx="168" cy="74" r="2" class="muted-fill"/><circle cx="192" cy="74" r="2" class="muted-fill"/><circle cx="216" cy="74" r="2" class="muted-fill"/><circle cx="240" cy="74" r="2" class="muted-fill"/><circle cx="264" cy="74" r="2" class="muted-fill"/><circle cx="288" cy="74" r="2" class="muted-fill"/><circle cx="312" cy="74" r="2" class="muted-fill"/><circle cx="336" cy="74" r="2" class="muted-fill"/><circle cx="360" cy="74" r="2" class="muted-fill"/><circle cx="384" cy="74" r="2" class="muted-fill"/><circle cx="408" cy="74" r="2" class="muted-fill"/><circle cx="432" cy="74" r="2" class="muted-fill"/><circle cx="456" cy="74" r="2" class="muted-fill"/><circle cx="480" cy="74" r="2" class="muted-fill"/><circle cx="504" cy="74" r="2" class="muted-fill"/><circle cx="528" cy="74" r="2" class="muted-fill"/><circle cx="552" cy="74" r="2" class="muted-fill"/><circle cx="576" cy="74" r="2" class="muted-fill"/><line x1="112" y1="114" x2="600" y2="114" class="muted-stroke" stroke-width="1"/><text x="608" y="118" class="label">⋯</text><text x="100" y="119" text-anchor="end" class="math">s ∪ N</text><circle cx="120" cy="114" r="2" class="muted-fill"/><circle cx="144" cy="114" r="2" class="muted-fill"/><circle cx="168" cy="114" r="2" class="muted-fill"/><circle cx="192" cy="114" r="2" class="muted-fill"/><circle cx="216" cy="114" r="2" class="muted-fill"/><circle cx="240" cy="114" r="2" class="muted-fill"/><circle cx="264" cy="114" r="2" class="muted-fill"/><circle cx="288" cy="114" r="2" class="muted-fill"/><circle cx="312" cy="114" r="2" class="muted-fill"/><circle cx="336" cy="114" r="2" class="muted-fill"/><circle cx="360" cy="114" r="2" class="muted-fill"/><circle cx="384" cy="114" r="2" class="muted-fill"/><circle cx="408" cy="114" r="2" class="muted-fill"/><circle cx="432" cy="114" r="2" class="muted-fill"/><circle cx="456" cy="114" r="2" class="muted-fill"/><circle cx="480" cy="114" r="2" class="muted-fill"/><circle cx="504" cy="114" r="2" class="muted-fill"/><circle cx="528" cy="114" r="2" class="muted-fill"/><circle cx="552" cy="114" r="2" class="muted-fill"/><circle cx="576" cy="114" r="2" class="muted-fill"/><line x1="276.0" y1="16" x2="276.0" y2="132" class="ink-stroke" stroke-width="1" stroke-dasharray="4 3"/><text x="280.0" y="12" class="label">max s</text><circle cx="144" cy="34" r="6" class="accent-fill"/><circle cx="216" cy="34" r="6" class="accent-fill"/><circle cx="264" cy="34" r="6" class="accent-fill"/><circle cx="120" cy="74" r="6" class="muted-fill"/><circle cx="168" cy="74" r="6" class="muted-fill"/><circle cx="192" cy="74" r="6" class="muted-fill"/><circle cx="240" cy="74" r="6" class="muted-fill"/><circle cx="288" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="312" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="360" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="384" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="432" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="456" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="504" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="528" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="576" cy="74" r="6" class="soft-fill ink-stroke"/><circle cx="144" cy="114" r="6" class="accent-fill"/><circle cx="216" cy="114" r="6" class="accent-fill"/><circle cx="264" cy="114" r="6" class="accent-fill"/><circle cx="312" cy="114" r="6" class="soft-fill ink-stroke"/><circle cx="384" cy="114" r="6" class="soft-fill ink-stroke"/><circle cx="456" cy="114" r="6" class="soft-fill ink-stroke"/><circle cx="528" cy="114" r="6" class="soft-fill ink-stroke"/><text x="120" y="146" text-anchor="middle" class="label">0</text><text x="144" y="146" text-anchor="middle" class="label">1</text><text x="168" y="146" text-anchor="middle" class="label">2</text><text x="192" y="146" text-anchor="middle" class="label">3</text><text x="216" y="146" text-anchor="middle" class="label">4</text><text x="240" y="146" text-anchor="middle" class="label">5</text><text x="264" y="146" text-anchor="middle" class="label">6</text><text x="288" y="146" text-anchor="middle" class="label">7</text><text x="312" y="146" text-anchor="middle" class="label">8</text><text x="336" y="146" text-anchor="middle" class="label">9</text><text x="360" y="146" text-anchor="middle" class="label">10</text><text x="384" y="146" text-anchor="middle" class="label">11</text><text x="408" y="146" text-anchor="middle" class="label">12</text><text x="432" y="146" text-anchor="middle" class="label">13</text><text x="456" y="146" text-anchor="middle" class="label">14</text><text x="480" y="146" text-anchor="middle" class="label">15</text><text x="504" y="146" text-anchor="middle" class="label">16</text><text x="528" y="146" text-anchor="middle" class="label">17</text><text x="552" y="146" text-anchor="middle" class="label">18</text><text x="576" y="146" text-anchor="middle" class="label">19</text></svg>
:::

:::definition[Galvin, Prikry]{#def-accept-reject}
Let $s$ be finite and $M$ infinite.
- $M$ **accepts** $s$ if $[s, M] \subseteq \mathcal X$.
- $M$ **rejects** $s$ if no infinite $N \subseteq M$ accepts $s$.
- $M$ **decides** $s$ if it accepts or rejects $s$.
:::

The pair $(s, M)$ is a forcing condition describing the sets $[s, M]$. Rejection is not the negation of acceptance: $M$ may do neither, if some infinite subset accepts $s$ but $M$ does not.

:::lemma{#lem-accept-basic}
1. If $M$ accepts (rejects) $s$ and $N \subseteq M$ is infinite, then $N$ accepts (rejects) $s$.
2. If $M \cap (\max s, \infty) = N \cap (\max s, \infty)$, then $M$ accepts (rejects) $s$ if and only if $N$ does.
3. For every $s$ and $M$, some infinite $N \subseteq M$ decides $s$.
:::

:::proof{of=lem-accept-basic}
1. $[s, N] \subseteq [s, M]$, and an infinite subset of $N$ is an infinite subset of $M$.
2. $[s, P]$ depends only on $P \cap (\max s, \infty)$.
3. If $M$ rejects $s$, take $N = M$. Otherwise, by definition of rejection, some infinite $N \subseteq M$ accepts $s$.
:::

The first step of the proof decides all finite sets at once, by a diagonal construction.

:::lemma{#lem-decide-all}
For every infinite $M$ there is an infinite $N \subseteq M$ that decides every finite subset of $N$.
:::

:::proof{of=lem-decide-all}
We build $n_0 < n_1 < \cdots$ and infinite sets $M \supseteq M_0 \supseteq M_1 \supseteq \cdots$ with $n_k = \min M_k$. Let $M_0 \subseteq M$ decide $\emptyset$, by :ref{#lem-accept-basic}(3). Given $M_k$ and $n_0, \dots, n_k$, list the $2^{k+1}$ subsets $s$ of $\{ n_0, \dots, n_k \}$ and apply :ref{#lem-accept-basic}(3) to each in turn, starting from $M_k \setminus \{ 0, \dots, n_k \}$; the result is an infinite set $M_{k+1}$ which decides each of them. Let $n_{k+1} = \min M_{k+1}$ and $N = \{ n_0, n_1, \dots \}$.

Let $s \subseteq N$ be finite. If $s = \emptyset$, then $M_0$ decides $s$ and $N \subseteq M_0$, so $N$ decides $s$ by :ref{#lem-accept-basic}(1). Otherwise $\max s = n_k$ for some $k$, and $s \subseteq \{ n_0, \dots, n_k \}$ is decided by $M_{k+1}$. The elements of $N$ above $n_k$ are $n_{k+1}, n_{k+2}, \dots$, all in $M_{k+1}$. By :ref{#lem-accept-basic}(1), the set $M_{k+1} \cap N$ decides $s$; by :ref{#lem-accept-basic}(2), so does $N$, which has the same elements above $\max s$.
:::

The second step propagates rejection.

:::lemma{#lem-reject-extend}
Let $N$ decide every finite subset of $N$, and let $s \subseteq N$ be finite and rejected by $N$. Then $N$ rejects $s \cup \{ n \}$ for all but finitely many $n \in N$.
:::

:::proof{of=lem-reject-extend}
Since $N$ decides each $s \cup \{ n \}$, it suffices to show that the set $P = \{ n \in N : n > \max s,\ N \text{ accepts } s \cup \{ n \} \}$ is finite. Suppose it is infinite. We show that $P$ accepts $s$, which contradicts the rejection of $s$ by $N$, since $P \subseteq N$. Let $s \cup Q \in [s, P]$, and $n = \min Q$. Then $n \in P$, so $N$ accepts $s \cup \{ n \}$, and $s \cup Q = (s \cup \{ n \}) \cup (Q \setminus \{ n \})$ belongs to $[s \cup \{ n \}, N]$, since $Q \setminus \{ n \} \subseteq N$ lies above $n$. So $s \cup Q \in \mathcal X$.
:::

:::theorem[Galvin, Prikry]{#thm-galvin-prikry-open}
Every open subset of $[\nat]^\omega$ has the Ramsey property. So does every closed subset.
:::

:::proof{of=thm-galvin-prikry-open}
Let $\mathcal X$ be open, and let $N$ be given by :ref{#lem-decide-all} for $M = \nat$.

*Case 1: $N$ accepts $\emptyset$.* Then $[N]^\omega = [\emptyset, N] \subseteq \mathcal X$, and $N$ is homogeneous.

*Case 2: $N$ rejects $\emptyset$.* We build $l_0 < l_1 < \cdots$ in $N$ such that, for every $k$, $N$ rejects every subset of $\{ l_0, \dots, l_{k-1} \}$. This holds for $k = 0$. Given $l_0, \dots, l_{k-1}$, each of the $2^k$ subsets $s$ of $\{ l_0, \dots, l_{k-1} \}$ is rejected by $N$, so by :ref{#lem-reject-extend} only finitely many $n \in N$ have $s \cup \{ n \}$ not rejected. Choose $l_k \in N$ above $l_{k-1}$ and outside these finitely many finite sets. Then every subset of $\{ l_0, \dots, l_k \}$ is either a subset of $\{ l_0, \dots, l_{k-1} \}$, or of the form $s \cup \{ l_k \}$ with $s$ as above, and is rejected by $N$.

Let $L = \{ l_0, l_1, \dots \}$. We show $[L]^\omega \cap \mathcal X = \emptyset$. Suppose $P \in [L]^\omega \cap \mathcal X$. Since $\mathcal X$ is open, some initial segment $s \sqsubseteq P$ has $\langle s \rangle \subseteq \mathcal X$. Every element of $[s, L]$ has $s$ as an initial segment, so $[s, L] \subseteq \mathcal X$: the set $L$ accepts $s$. But $s$ is a finite subset of $L$, so it is rejected by $N$, and $L \subseteq N$ cannot accept it. This is a contradiction.

For a closed set, apply the result to its complement, which is open.
:::

:::quiz[the proof of the Galvin–Prikry theorem]
Where is the hypothesis that $\mathcal X$ is open used?

- [x] Only at the end of Case 2: a member $P$ of $\mathcal X$ is in $\mathcal X$ "for a finite reason", an initial segment $s$ with $\langle s \rangle \subseteq \mathcal X$, which makes $L$ accept $s$.

  The construction of $N$ and $L$ works for any set $\mathcal X$; for the non-Ramsey set of :ref{#ex-ramsey-property-examples}, it produces an $L$ that rejects all its finite subsets, although $[L]^\omega$ meets $\mathcal X$.
- [ ] In :ref{#lem-decide-all}, to decide each finite set.

  Deciding is possible for any $\mathcal X$, by :ref{#lem-accept-basic}(3).
- [ ] In Case 1, to conclude $[N]^\omega \subseteq \mathcal X$.

  This is the definition of acceptance, for any $\mathcal X$.

---

In :ref{#lem-reject-extend}, why does the infinite set $P$ accept $s$?

- [x] Every element of $[s, P]$ is of the form $s \cup Q$ with $n = \min Q \in P$; since $N$ accepts $s \cup \{ n \}$ and $Q \setminus \{ n \} \subseteq N$ lies above $n$, the set $s \cup Q$ is in $[s \cup \{ n \}, N] \subseteq \mathcal X$.
- [ ] Because $P \subseteq N$ and $N$ accepts $s$.

  $N$ rejects $s$; this is the hypothesis that leads to the contradiction.
- [ ] Because every element of $P$ is accepted by $N$.

  Acceptance is a relation between an infinite set and a finite set; what $N$ accepts are the sets $s \cup \{ n \}$, $n \in P$.
:::

::::exercise{#ex-not-open-ramsey difficulty=2 objective="See that the forcing construction alone does not give homogeneity without the topological hypothesis."}
Let $\mathcal X$ be the set of :ref{#ex-ramsey-property-examples}(3). Show that no infinite $M$ accepts any finite $s$. Conclude that every infinite set rejects every finite set, and explain which step of the proof of :ref{#thm-galvin-prikry-open} fails.

:::solution
If $M$ accepts $s$, take $P = s \cup \{ m \in M : m > \max s \}$; both $P$ and $P \setminus \{ m \}$, for $m$ the least element of $P$ above $\max s$, belong to $[s, M]$, and they are equivalent with different parities of the distance to the common representative. So one is outside $\mathcal X$, a contradiction. Hence no infinite set accepts $s$, and every infinite set rejects $s$. The construction of Case 2 succeeds with $L = N = \nat$, but the final step fails: $[L]^\omega$ meets $\mathcal X$, and no initial segment of a member $P$ of $\mathcal X$ forces membership, because $\mathcal X$ is not open.
:::
::::

The theorem contains a statement about families of finite sets, often used directly in applications. A family $\mathcal F$ of finite sets is identified with the open set of infinite sets having an initial segment in $\mathcal F$.

:::corollary[Galvin's lemma]{#cor-galvin-lemma}
For every family $\mathcal F$ of finite subsets of $\nat$, there is an infinite $L$ such that either no finite subset of $L$ belongs to $\mathcal F$, or every infinite subset of $L$ has an initial segment in $\mathcal F$.
:::

:::proof{of=cor-galvin-lemma}
Let $\mathcal X = \{ M : s \sqsubseteq M \text{ for some } s \in \mathcal F \}$, an open set, and $L$ homogeneous for it. If $[L]^\omega \subseteq \mathcal X$, the second alternative holds. If $[L]^\omega \cap \mathcal X = \emptyset$ and $s \subseteq L$ is finite and in $\mathcal F$, then $s \cup \{ l \in L : l > \max s \}$ is an infinite subset of $L$ with initial segment $s$, hence in $\mathcal X$, a contradiction. So the first alternative holds.
:::

Ramsey's theorem for $n$-tuples follows by applying the corollary to one color class (:ref{#ex-nash-williams-partition}).


## Beyond open sets

The Galvin–Prikry theorem extends to much larger classes of sets.

:::theorem{#thm-borel-ramsey}
1. (Galvin, Prikry 1973) Every Borel subset of $[\nat]^\omega$ has the Ramsey property.
2. (Silver 1970) Every analytic subset of $[\nat]^\omega$ has the Ramsey property.
3. (Ellentuck 1974) A set $\mathcal X$ is **completely Ramsey**, that is, for every $[s, M]$ there is $N \subseteq M$ with $[s, N] \subseteq \mathcal X$ or $[s, N] \cap \mathcal X = \emptyset$, if and only if $\mathcal X$ has the Baire property in the topology generated by the sets $[s, M]$.
:::

We do not prove this theorem; see Todorcevic, Section 1.4 (Theorems 1.46 and 1.54, Corollary 1.56). The proofs refine the combinatorial forcing of this lesson. Mathias (1977) found the connection with set-theoretic forcing: the conditions $(s, M)$ form Mathias forcing, whose effective version appears in the lesson on Mathias forcing and cohesive sets (course on Ramsey's theorem).

## The strength of the theorem

The proof of :ref{#thm-galvin-prikry-open} is not effective. To decide whether $M$ rejects $s$, one must know whether some infinite $N \subseteq M$ accepts $s$, a $\Sigma^1_1$ question, and the construction of :ref{#lem-decide-all} answers infinitely many of them. Reverse mathematics confirms that this cost cannot be avoided. Over $\mathsf{RCA}_0$, sets of infinite sets are given by formulas: the **$\Sigma^0_1$ Ramsey theorem** asserts the Ramsey property for every set $\{ M : \varphi(M) \}$ with $\varphi$ a $\Sigma^0_1$ formula, which are the open sets, and similarly for other classes of formulas.

:::theorem{#thm-ramsey-strength}
Over $\mathsf{RCA}_0$:
1. (Friedman, McAloon, Simpson 1982) The $\Sigma^0_1$ (open) Ramsey theorem and the $\Delta^0_1$ (clopen) Ramsey theorem are each equivalent to $\mathsf{ATR}_0$.
2. The $\Delta^0_2$ Ramsey theorem is equivalent to $\Pi^1_1$ comprehension.
3. (Tanaka 1989) The $\Delta^1_1$ Ramsey theorem, the formal version of the Galvin–Prikry theorem for Borel sets, is equivalent to $\Pi^1_1$ transfinite recursion.
:::

These results are stated without proof; see Simpson, Theorems V.9.7, VI.6.4 and VI.7.3. The pattern is the same as for determinacy: open and clopen determinacy are equivalent to $\mathsf{ATR}_0$ (:ref{#thm-open-determinacy-atr}, :ref{#thm-clopen-determinacy-atr}). In particular, since $\mathrm{HYP}$ is an ω-model of $\mathsf{RCA}_0$ but not of $\mathsf{ATR}_0$ (:ref{#prop-hyp-not-atr0}), the open Ramsey theorem fails in it: some open set with a hyperarithmetic code has no hyperarithmetic homogeneous set. Ramsey's theorem for $n$-tuples, a special case of the clopen Ramsey theorem in which membership depends on a fixed number of elements, needs only $\mathsf{ACA}_0$ (:ref{#thm-rt3-aca}); the jump from $\mathsf{ACA}_0$ to $\mathsf{ATR}_0$ is the price of allowing membership to depend on a number of elements that varies with the set.

:::quiz[the strength of the Galvin–Prikry theorem]
Which step of the proof of :ref{#thm-galvin-prikry-open} is not arithmetic, even when $\mathcal X$ is clopen and computable?

- [x] Deciding a finite set $s$ in :ref{#lem-accept-basic}(3) and :ref{#lem-decide-all}: "$M$ rejects $s$" says that no infinite subset of $M$ accepts $s$, a $\Pi^1_1$ statement.
- [ ] The choice of $l_k$ in Case 2.

  Given $N$ and the rejected sets, choosing $l_k$ avoids finitely many finite exceptions; the difficulty lies in knowing which sets are rejected.
- [ ] Testing whether $[s, M] \subseteq \mathcal X$ for a single $s$.

  This is also not arithmetic in general, but it is only half of the question; the proof needs to know, for each $s$, which of acceptance and rejection holds, and rejection quantifies over all infinite subsets.
:::

## Notes and references

Nash-Williams (1965) proved the Ramsey property for clopen sets, in the form of families of finite sets (Todorcevic, Theorem 1.14); the proof introduced combinatorial forcing. Galvin and Prikry (1973) proved it for Borel sets, Silver (1970) for analytic sets by metamathematical methods, and Ellentuck (1974) gave the topological characterization. :ref{#cor-galvin-lemma} is Galvin's lemma (Todorcevic, Theorem 1.26); the proof given here follows the combinatorial forcing of Todorcevic, Section 1.3, adapted to open sets. Avigad (1998) gave a proof that open sets are Ramsey which can be carried out in $\mathsf{ATR}_0$; Simpson's proof of the forward direction of :ref{#thm-ramsey-strength}(1) follows it.

- C. St. J. A. Nash-Williams, *On well-quasi-ordering transfinite sequences*, Proceedings of the Cambridge Philosophical Society 61 (1965), 33–39.
- F. Galvin and K. Prikry, *Borel sets and Ramsey's theorem*, Journal of Symbolic Logic 38 (1973), 193–198.
- J. Silver, *Every analytic set is Ramsey*, Journal of Symbolic Logic 35 (1970), 60–64.
- E. Ellentuck, *A new proof that analytic sets are Ramsey*, Journal of Symbolic Logic 39 (1974), 163–165.
- A. R. D. Mathias, *Happy families*, Annals of Mathematical Logic 12 (1977), 59–111.
- S. Todorcevic, *Introduction to Ramsey Spaces*, Princeton University Press, 2010, Sections 1.3 and 1.4.
- S. G. Simpson, *Subsystems of Second Order Arithmetic*, second edition, Cambridge University Press, 2009, Sections V.9, VI.6 and VI.7.
- H. Friedman, K. McAloon and S. G. Simpson, *A finite combinatorial principle which is equivalent to the 1-consistency of predicative analysis*, in *Patras Logic Symposion*, North-Holland, 1982, 197–230.
- K. Tanaka, *The Galvin–Prikry theorem and set existence axioms*, Annals of Pure and Applied Logic 42 (1989), 81–104.
- J. Avigad, *An effective proof that open sets are Ramsey*, Archive for Mathematical Logic 37 (1998), 235–240.

:::::exercises
::::exercise{#ex-nash-williams-partition difficulty=2 objective="Derive Ramsey's theorem for n-tuples from Galvin's lemma."}
Let $c : [\nat]^n \to 2$. Apply :ref{#cor-galvin-lemma} to $\mathcal F_0 = c^{-1}(0)$ to find an infinite homogeneous set for $c$.

:::solution
By :ref{#cor-galvin-lemma}, there is $L_0$ such that either no $n$-element subset of $L_0$ has color $0$, and then $L_0$ is homogeneous of color $1$, or every infinite subset of $L_0$ has an initial segment in $\mathcal F_0$. In the second case, the initial segments of an infinite set that are $n$-element sets are its first $n$ elements, so every $n$-element subset of $L_0$, being the first $n$ elements of an infinite subset of $L_0$, has color $0$, and $L_0$ is homogeneous of color $0$.
:::
::::


::::exercise{#ex-ramsey-subspace difficulty=1 objective="Relativize the Ramsey property to an infinite subset."}
Show that if $\mathcal X$ is open and $M$ is infinite, there is an infinite $L \subseteq M$ with $[L]^\omega \subseteq \mathcal X$ or $[L]^\omega \cap \mathcal X = \emptyset$.

:::solution
Let $m_0 < m_1 < \cdots$ enumerate $M$ and $h : [\nat]^\omega \to [M]^\omega$, $h(P) = \{ m_p : p \in P \}$. It is a homeomorphism onto $[M]^\omega$, so $h^{-1}(\mathcal X)$ is open. A homogeneous set $L'$ for it gives $L = h(L')$, homogeneous for $\mathcal X$, since $[L]^\omega = h([L']^\omega)$. Alternatively, run the proof of :ref{#thm-galvin-prikry-open} starting from :ref{#lem-decide-all} applied to $M$.
:::
::::

::::exercise{#ex-borel-not-open difficulty=2 objective="Find a natural Ramsey set of higher complexity and its homogeneous sets."}
Let $(a_n)$ be a bounded sequence of reals. Show that the set $\mathcal X$ of :ref{#ex-ramsey-property-examples}(2) is $\Pi^0_3$, and that it is in general neither open nor closed. Show that every homogeneous set $L$ for $\mathcal X$ satisfies $[L]^\omega \subseteq \mathcal X$.

:::solution
$M = \{ m_0 < m_1 < \cdots \} \in \mathcal X$ if and only if $\forall k\, \exists i\, \forall j, j' > i\ |a_{m_j} - a_{m_{j'}}| \leq 2^{-k}$; the innermost condition depends on finitely many elements of $M$, so it is clopen, and the set is $\Pi^0_3$. For $a_n = (-1)^n$, the set $\mathcal X$ consists of the $M$ that are eventually even or eventually odd. It is not open: $2\nat \in \mathcal X$, and every neighborhood $\langle s \rangle$ of $2\nat$ contains $s \cup \{ \text{all numbers above } \max s \}$, not in $\mathcal X$. It is not closed: the sets $s \cup \{ \text{even numbers above } \max s \}$, for $s$ an initial segment of $\nat$, are in $\mathcal X$ and converge to $\nat \notin \mathcal X$. By the Bolzano–Weierstrass theorem, every infinite $L$ has an infinite subset in $\mathcal X$, so $[L]^\omega \cap \mathcal X \neq \emptyset$, and a homogeneous $L$ must satisfy $[L]^\omega \subseteq \mathcal X$.
:::
::::
::::exercise{#ex-closed-convergence difficulty=2 objective="Use the closed Ramsey theorem to find a subsequence along which a sequence of sets is eventually decided."}
Let $(A_n)$ be a sequence of subsets of a set $S$, and $x \in S$. Show directly, without the Galvin–Prikry theorem, that there is an infinite $L$ such that $x \in A_n$ for all $n \in L$ or $x \notin A_n$ for all $n \in L$. Then let $\mathcal X$ be the set of $M = \{ m_0 < m_1 < \cdots \}$ such that $A_{m_0} \cap A_{m_1} \cap \cdots \cap A_{m_j} \neq \emptyset$ for every $j$. Show that $\mathcal X$ is closed, and deduce that there is an infinite $L$ such that either all finite intersections of the sets $A_n$, $n \in L$, are non-empty, or every infinite subset of $L$ contains finitely many indices whose sets have empty intersection.

:::solution
The first statement is the infinite pigeonhole principle applied to the coloring $n \mapsto [x \in A_n]$.

$\mathcal X$ is closed: if $M \notin \mathcal X$, some $j$ has $A_{m_0} \cap \cdots \cap A_{m_j} = \emptyset$, and every $M'$ with the same first $j + 1$ elements is outside $\mathcal X$; so the complement is open. Let $L$ be homogeneous (:ref{#thm-galvin-prikry-open}). If $[L]^\omega \subseteq \mathcal X$, every finite $F \subseteq L$ is contained in an initial segment of some infinite $M \subseteq L$ (take $M = F \cup \{ l \in L : l > \max F \}$), so $\bigcap_{n \in F} A_n \supseteq A_{m_0} \cap \cdots \cap A_{m_j} \neq \emptyset$ for $j$ with $m_j = \max F$. If $[L]^\omega \cap \mathcal X = \emptyset$, every infinite $M \subseteq L$ has some $j$ with $A_{m_0} \cap \cdots \cap A_{m_j} = \emptyset$.
:::
::::
:::::
