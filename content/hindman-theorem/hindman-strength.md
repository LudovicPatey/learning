---
title: The strength of Hindman's theorem
summary: Hindman's theorem implies ACA₀ and is provable in ACA₀⁺; its exact strength is open.
duration: 35
prerequisites: [finite-sums, big-five/aca0, ramsey-theorem/triples]
---

How much does Hindman's theorem need? The ultrafilter proof of the previous lesson uses an idempotent ultrafilter, a set of sets of integers obtained by two applications of Zorn's lemma, and gives no information. This lesson measures the theorem with the tools of computability theory and reverse mathematics, as the course `ramsey-theorem` does for Ramsey's theorem. The lower bound is a computable coloring all of whose solutions compute the halting set $\emptyset'$, so that Hindman's theorem implies $\mathsf{ACA}_0$. The best known upper bound is much higher: solutions computable in the $\omega$-th jump, or rather in any degree PA over it. Whether the theorem is provable in $\mathsf{ACA}_0$ is one of the main open questions of reverse mathematics.

A **solution** to a coloring $c : \nat \to k$ is an infinite set $I$ such that $c$ is constant on $\mathrm{FS}(I)$. We use the notation $b(x)$, $\lambda(x)$, $\mu(x)$ of the previous lesson for the binary support of $x \geq 1$, its least and its largest element, and apart sequences (:ref{#def-apart}).

## Solutions compute the halting set

:::theorem[Blass, Hirst, Simpson]{#thm-hindman-jump}
There is a computable coloring $c : \nat \to 2$ such that every solution to $c$ computes $\emptyset'$.
:::

**Intuition.** Fix a computable enumeration of $\emptyset'$. The binary expansion of a number $x$ is a sequence of $1$s separated by gaps. A gap between positions $u < v$ is *short* if some $n < u$ enters $\emptyset'$ after stage $v$: the interval $[u, v]$ is too short to have seen all of $\emptyset' \cap u$. In an apart solution, a sum $x + y$ with $x$ before $y$ creates exactly one new gap, from $\mu(x)$ to $\lambda(y)$. If $c$ counts short gaps modulo $2$, monochromaticity forbids this new gap from being short. Then $\lambda(y)$ is a stage by which all of $\emptyset' \cap \mu(x)$ has appeared, and the solution computes such stages. The parity of short gaps is not computable, since shortness asks whether a number will ever enter $\emptyset'$; the proof uses a computable approximation, *very short* gaps, measured up to the last digit of $x$.

:::figure[The gaps of a number, read on its binary digits (least significant on the left). For an apart pair $x < y$, the gaps of $x + y$ are those of $x$, those of $y$, and one new gap between $\mu(x)$ and $\lambda(y)$. The coloring counts the very short gaps, which compare the gap with the enumeration of $\emptyset'$ up to stage $\mu(x + y)$.]
<svg class="fig" viewBox="0 0 600 220" width="600" role="img" aria-label="Binary digits of x with support 0, 2, 3, of y with support 7, 9, and of x + y. The gaps of x + y are the gap of x from 0 to 2, the gap of y from 7 to 9, and a new gap from mu of x = 3 to lambda of y = 7, which is highlighted"><text x="125.0" y="22" text-anchor="middle" class="label">0</text><text x="155.0" y="22" text-anchor="middle" class="label">1</text><text x="185.0" y="22" text-anchor="middle" class="label">2</text><text x="215.0" y="22" text-anchor="middle" class="label">3</text><text x="245.0" y="22" text-anchor="middle" class="label">4</text><text x="275.0" y="22" text-anchor="middle" class="label">5</text><text x="305.0" y="22" text-anchor="middle" class="label">6</text><text x="335.0" y="22" text-anchor="middle" class="label">7</text><text x="365.0" y="22" text-anchor="middle" class="label">8</text><text x="395.0" y="22" text-anchor="middle" class="label">9</text><text x="425.0" y="22" text-anchor="middle" class="label">10</text><text x="98" y="52" text-anchor="end" class="math">x</text><rect x="110" y="32" width="30" height="30" class="cell soft-fill"/><text x="125.0" y="52" text-anchor="middle" class="mrm">1</text><rect x="140" y="32" width="30" height="30" class="cell"/><text x="155.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="170" y="32" width="30" height="30" class="cell soft-fill"/><text x="185.0" y="52" text-anchor="middle" class="mrm">1</text><rect x="200" y="32" width="30" height="30" class="cell soft-fill"/><text x="215.0" y="52" text-anchor="middle" class="mrm">1</text><rect x="230" y="32" width="30" height="30" class="cell"/><text x="245.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="260" y="32" width="30" height="30" class="cell"/><text x="275.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="290" y="32" width="30" height="30" class="cell"/><text x="305.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="320" y="32" width="30" height="30" class="cell"/><text x="335.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="350" y="32" width="30" height="30" class="cell"/><text x="365.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="380" y="32" width="30" height="30" class="cell"/><text x="395.0" y="52" text-anchor="middle" class="mrm">0</text><rect x="410" y="32" width="30" height="30" class="cell"/><text x="425.0" y="52" text-anchor="middle" class="mrm">0</text><text x="98" y="98" text-anchor="end" class="math">y</text><rect x="110" y="78" width="30" height="30" class="cell"/><text x="125.0" y="98" text-anchor="middle" class="mrm">0</text><rect x="140" y="78" width="30" height="30" class="cell"/><text x="155.0" y="98" text-anchor="middle" class="mrm">0</text><rect x="170" y="78" width="30" height="30" class="cell"/><text x="185.0" y="98" text-anchor="middle" class="mrm">0</text><rect x="200" y="78" width="30" height="30" class="cell"/><text x="215.0" y="98" text-anchor="middle" class="mrm">0</text><rect x="230" y="78" width="30" height="30" class="cell"/><text x="245.0" y="98" text-anchor="middle" class="mrm">0</text><rect x="260" y="78" width="30" height="30" class="cell"/><text x="275.0" y="98" text-anchor="middle" class="mrm">0</text><rect x="290" y="78" width="30" height="30" class="cell"/><text x="305.0" y="98" text-anchor="middle" class="mrm">0</text><rect x="320" y="78" width="30" height="30" class="cell soft-fill"/><text x="335.0" y="98" text-anchor="middle" class="mrm">1</text><rect x="350" y="78" width="30" height="30" class="cell"/><text x="365.0" y="98" text-anchor="middle" class="mrm">0</text><rect x="380" y="78" width="30" height="30" class="cell soft-fill"/><text x="395.0" y="98" text-anchor="middle" class="mrm">1</text><rect x="410" y="78" width="30" height="30" class="cell"/><text x="425.0" y="98" text-anchor="middle" class="mrm">0</text><text x="98" y="156" text-anchor="end" class="math">x + y</text><rect x="110" y="136" width="30" height="30" class="cell soft-fill"/><text x="125.0" y="156" text-anchor="middle" class="mrm">1</text><rect x="140" y="136" width="30" height="30" class="cell"/><text x="155.0" y="156" text-anchor="middle" class="mrm">0</text><rect x="170" y="136" width="30" height="30" class="cell soft-fill"/><text x="185.0" y="156" text-anchor="middle" class="mrm">1</text><rect x="200" y="136" width="30" height="30" class="cell soft-fill"/><text x="215.0" y="156" text-anchor="middle" class="mrm">1</text><rect x="230" y="136" width="30" height="30" class="cell"/><text x="245.0" y="156" text-anchor="middle" class="mrm">0</text><rect x="260" y="136" width="30" height="30" class="cell"/><text x="275.0" y="156" text-anchor="middle" class="mrm">0</text><rect x="290" y="136" width="30" height="30" class="cell"/><text x="305.0" y="156" text-anchor="middle" class="mrm">0</text><rect x="320" y="136" width="30" height="30" class="cell soft-fill"/><text x="335.0" y="156" text-anchor="middle" class="mrm">1</text><rect x="350" y="136" width="30" height="30" class="cell"/><text x="365.0" y="156" text-anchor="middle" class="mrm">0</text><rect x="380" y="136" width="30" height="30" class="cell soft-fill"/><text x="395.0" y="156" text-anchor="middle" class="mrm">1</text><rect x="410" y="136" width="30" height="30" class="cell"/><text x="425.0" y="156" text-anchor="middle" class="mrm">0</text><line x1="110" y1="124" x2="440" y2="124" class="muted-stroke" stroke-width="1"/><path d="M125.0,168 Q155.0,202 185.0,168" fill="none" class="muted-stroke" stroke-width="1.6"/><path d="M335.0,168 Q365.0,202 395.0,168" fill="none" class="muted-stroke" stroke-width="1.6"/><path d="M215.0,168 Q275.0,202 335.0,168" fill="none" class="accent-stroke" stroke-width="1.6"/><text x="275.0" y="212" text-anchor="middle" class="label">new gap from μ(x) to λ(y)</text></svg>
:::

:::proof{of=thm-hindman-jump}
Fix a computable injective function $f$ whose range is $\emptyset'$, and write $f[s] = \{ f(t) : t < s \}$. For $x \geq 1$, a **gap** of $x$ is a pair $u < v$ of consecutive elements of $b(x)$.
- The gap is **short** if there is $n < u$ with $n \in \emptyset' \setminus f[v]$.
- The gap is **very short** if there is $n < u$ with $n \in f[\mu(x)] \setminus f[v]$.

Let $\mathrm{SG}(x)$ and $\mathrm{VSG}(x)$ be the numbers of short and of very short gaps of $x$. Being very short is decidable, so $c(x) = \mathrm{VSG}(x) \bmod 2$ (and $c(0) = 0$) is a computable coloring.

Let $I$ be a solution. By :ref{#lem-apart} there is an apart sequence $(y_n)$, computable in $I$, with $\mathrm{FS}((y_n)_n) \subseteq \mathrm{FS}(I)$, so $c$ is constant on $\mathrm{FS}((y_n)_n)$. It suffices to show that $(y_n)$ computes $\emptyset'$. Write $J = \mathrm{FS}((y_n)_n)$. For $x \in J$ with $x = \sum_{n \in F} y_n$, and $m > \max F$, the number $x + y_m$ is in $J$, and by apartness the gaps of $x + y_m$ are the gaps of $x$, the gaps of $y_m$, and the pair $\mu(x) < \lambda(y_m)$.

*Step 1: $\mathrm{SG}(x)$ is even for every $x \in J$.* Let $x = \sum_{n \in F} y_n \in J$. The finite set $\emptyset' \cap \{ 0, \dots, \mu(x) - 1 \}$ is contained in $f[s_0]$ for some $s_0$. Since $\lambda(y_m) \to \infty$, choose $m > \max F$ with $\lambda(y_m) \geq s_0$, and let $z = x + y_m$, so that $\mu(z) = \mu(y_m) \geq \lambda(y_m) \geq s_0$. We count the very short gaps of $z$.
- A gap of $y_m$ is very short in $z$ if and only if it is very short in $y_m$, since $\mu(z) = \mu(y_m)$.
- A gap $u < v$ of $x$ is very short in $z$ if and only if it is short in $x$: the numbers $n < u \leq \mu(x)$ that are in $\emptyset'$ are exactly those in $f[\mu(z)]$, because $\mu(z) \geq s_0$.
- The new gap $\mu(x) < \lambda(y_m)$ is not very short, nor even short: every $n < \mu(x)$ in $\emptyset'$ is in $f[s_0] \subseteq f[\lambda(y_m)]$.

So $\mathrm{VSG}(z) = \mathrm{SG}(x) + \mathrm{VSG}(y_m)$. Since $c(z) = c(y_m)$, $\mathrm{VSG}(z)$ and $\mathrm{VSG}(y_m)$ have the same parity, and $\mathrm{SG}(x)$ is even.

*Step 2: for $n < n'$, the gap $\mu(y_n) < \lambda(y_{n'})$ is not short.* Shortness of a gap $u < v$ depends only on $u$ and $v$. So $\mathrm{SG}(y_n + y_{n'}) = \mathrm{SG}(y_n) + \mathrm{SG}(y_{n'}) + \varepsilon$, where $\varepsilon = 1$ if the new gap is short and $0$ otherwise. The three numbers $y_n$, $y_{n'}$, $y_n + y_{n'}$ are in $J$, so their $\mathrm{SG}$ are even by Step 1, and $\varepsilon = 0$.

*Step 3: decoding.* Given $n$, compute from $(y_j)$ an index $j$ with $\mu(y_j) > n$, and let $v = \lambda(y_{j+1})$. By Step 2 the gap $\mu(y_j) < v$ is not short, so every element of $\emptyset'$ below $\mu(y_j)$, in particular $n$ if $n \in \emptyset'$, belongs to $f[v]$. Hence $n \in \emptyset'$ if and only if $n \in f[v]$, which is decidable from $v$.
:::

:::quiz[the coding of the halting set]
Why does the coloring count very short gaps rather than short gaps?

- [x] Whether a gap is short depends on whether some number will eventually enter $\emptyset'$, which is not decidable; very shortness only looks at the enumeration up to stage $\mu(x)$, so the coloring is computable.
- [ ] Because short gaps are never present in a solution.

  Step 1 only shows that their number is even; the new gap of Step 2 is the one that is excluded.
- [ ] Because very short gaps are more numerous.

  A very short gap is short, so there are at most as many very short gaps as short ones.

---

In Step 1, why is $y_m$ chosen with $\lambda(y_m) \geq s_0$?

- [x] So that the enumeration up to $\mu(z)$ contains all of $\emptyset'$ below $\mu(x)$: then the very short gaps of $z$ coming from $x$ are exactly the short gaps of $x$, and the new gap is not very short.
- [ ] So that $x + y_m$ belongs to $\mathrm{FS}(I)$.

  This holds for every $m > \max F$, by apartness.
- [ ] To make $c(z)$ equal to $c(x)$.

  Monochromaticity gives this for every element of $J$; the choice of $m$ serves the counting.
:::

The proof relativizes: for every set $X$ there is an $X$-computable coloring whose solutions compute $X'$. In reverse mathematics, the same argument, with care about induction, shows:

:::theorem[Blass, Hirst, Simpson]{#thm-hindman-aca}
$\mathsf{RCA}_0 \vdash \mathsf{HT} \rightarrow \mathsf{ACA}_0$, where $\mathsf{HT}$ is Hindman's theorem for all finite colorings.
:::

The formal proof needs the existence of apart solutions, which in $\mathsf{RCA}_0$ uses $\mathsf{B}\Sigma^0_2$, itself a consequence of $\mathsf{HT}$ through $\mathsf{RT}^1$ (Dzhafarov and Mummert, Lemma 9.9.6, Theorem 9.9.9 and Theorem 9.9.10). We do not reproduce it.

## Upper bounds

Hindman's original proof is combinatorial. Blass, Hirst and Simpson analyzed it and showed that it can be carried out in $\mathsf{ACA}_0^+$, the extension of $\mathsf{RCA}_0$ by the axiom "for every $X$, the $\omega$-th jump $X^{(\omega)} = \bigoplus_n X^{(n)}$ exists". Towsner (2012) gave a simpler combinatorial proof with the same bound, which in computability-theoretic form reads as follows.

:::theorem[Blass, Hirst, Simpson; Towsner]{#thm-hindman-upper}
1. $\mathsf{ACA}_0^+ \vdash \mathsf{HT}$.
2. For every set $A$ and every $X$ of PA degree relative to $A^{(\omega)}$, every $A$-computable coloring has an $X$-computable solution. In particular, every computable coloring has a solution computable in $\emptyset^{(\omega + 1)}$.
:::

We admit this theorem; Dzhafarov and Mummert, Section 9.9.2 (Theorem 9.9.15 and Theorem 9.9.20), present Towsner's proof. So the strength of Hindman's theorem, in terms of the ω-models it requires, lies between closure under the jump and closure under the $\omega$-jump.

:::question{#q-hindman-aca}
Is Hindman's theorem provable in $\mathsf{ACA}_0$? Does it imply $\mathsf{ACA}_0^+$ over $\mathsf{RCA}_0$? Is there a computable coloring all of whose solutions compute $\emptyset''$?
:::

These questions are open (Dzhafarov and Mummert, Questions 9.9.16–9.9.18; Hirschfeldt, Open Question 10.24). The arithmetic sets form an ω-model of $\mathsf{ACA}_0$, so a positive answer to the first would give every computable coloring an arithmetic solution; Dzhafarov and Mummert (Theorem 5.6.7 and the discussion after Question 9.9.18) note that it would even give solutions at a fixed level $\Delta^0_n$. Liao Yuke announced in 2022 a computable coloring with no $\Delta^0_3$ solution, that is, no solution computable in $\emptyset''$ (Dzhafarov and Mummert, Theorem 9.9.19); so such a level would be at least the fourth.

### Why the ultrafilter proof does not formalize directly

An ultrafilter on $\nat$ is a set of subsets of $\nat$, an object of third order, which second-order arithmetic cannot even quantify over. The proof of :ref{#thm-galvin-glazer}, however, uses only countably many sets: the color class $A$, the sets $P_n$, and the sets $P_n - x$. What it needs is a countable family of sets, closed under the operations used, with an "ultrafilter" on it that is idempotent in the relevant sense. Hirst (2004) isolated such a principle, the existence of almost downward translation invariant ultrafilters on countable algebras of sets, and showed it equivalent over $\mathsf{RCA}_0$ to an **iterated Hindman theorem** $\mathsf{IHT}$: for every sequence of colorings $c_j : \nat \to 2$ there is an increasing sequence $(x_n)$ such that, for every $j$, $c_j$ is constant on $\mathrm{FS}((x_n)_{n > j})$ (compare :ref{#ex-hindman-two-colorings}). Blass, Hirst and Simpson proved $\mathsf{IHT}$ in $\mathsf{ACA}_0^+$. Towsner (2011) carried out the ultrafilter argument itself, with countable approximations, in a stronger system. The exact strength of $\mathsf{IHT}$ is open as well; the course `topological-dynamics` shows that it is equivalent over $\mathsf{ACA}_0$ to the Auslander–Ellis theorem of topological dynamics (Dzhafarov and Mummert, Theorem 10.6.15).

## Bounded sums

Hindman, Leader and Strauss observed that the theorem restricted to sums of at most two elements seems as hard to prove as the full theorem. For $n \geq 1$, let $\mathsf{HT}^{\leq n}_k$ ($\mathsf{HT}^{= n}_k$) state that every $c : \nat \to k$ has an infinite $I$ on which $c$ is constant on the sums of at most $n$ (exactly $n$) distinct elements of $I$.
- $\mathsf{HT}^{= n}_k$ follows from Ramsey's theorem $\mathsf{RT}^n_k$, by coloring $\{ x_1, \dots, x_n \}$ with $c(x_1 + \cdots + x_n)$ (:ref{#ex-exact-sums-ramsey}); so it is provable in $\mathsf{ACA}_0$.
- $\mathsf{HT}^{\leq 3}_3$ implies $\mathsf{ACA}_0$, and $\mathsf{HT}^{\leq 2}_2$ implies $\mathsf{SRT}^2_2$, over $\mathsf{RCA}_0$ (Dzhafarov, Jockusch, Solomon, Westrick, 2017).
- $\mathsf{HT}^{\leq 2}_4$ implies $\mathsf{ACA}_0$ over $\mathsf{RCA}_0$ (Carlucci, Kołodziejczyk, Lepore, Zdanowski, 2020).
- It is open whether $\mathsf{HT}^{\leq 2}_2$ is provable in $\mathsf{ACA}_0$, and whether it implies $\mathsf{HT}$ (Dzhafarov and Mummert, Questions 9.9.29 and 9.9.30).

So already sums of two elements code the jump, while no known proof of $\mathsf{HT}^{\leq 2}_2$ is simpler than a proof of the full theorem.

::::exercise{#ex-exact-sums-ramsey difficulty=1 objective="Reduce Hindman's theorem for sums of exactly n elements to Ramsey's theorem for n-tuples." lessons="ramsey-theorem/triples"}
Show that every coloring $c : \nat \to k$ has an infinite set $I$ on which $c$ is constant on the sums of exactly $n$ distinct elements of $I$, computable in any homogeneous set of a coloring of $[\nat]^n$ computable in $c$. Why does the same argument not give $\mathsf{HT}^{\leq 2}_2$ from $\mathsf{RT}^2_2$?

:::solution
Define $d : [\nat]^n \to k$ by $d(\{ x_1, \dots, x_n \}) = c(x_1 + \cdots + x_n)$; it is computable in $c$. If $H$ is infinite and homogeneous for $d$ with color $i$, then every sum of $n$ distinct elements of $H$ has color $i$; take $I = H$. For sums of at most two elements, $\mathsf{RT}^2_k$ applied to $d$ makes the sums of two elements monochromatic, and $\mathsf{RT}^1_k$ makes the elements monochromatic, but the two colors may differ: for $c(x) = 0$ if $x$ is odd and $1$ otherwise, the set of odd numbers is homogeneous for $d$ with color $1$, while its elements have color $0$. A second application to a subset cannot fix this, since the colors of sums are already determined. One would need a set on which both colors agree, which is the actual content of $\mathsf{HT}^{\leq 2}$.
:::
::::

## Notes and references

The lower bound and the upper bound are due to Blass, Hirst and Simpson (1987); we follow the presentation of Dzhafarov and Mummert, Section 9.9.1 (Definition 9.9.11, Theorem 9.9.10), adapted to a computability-theoretic statement. The same paper of Blass, Hirst and Simpson analyzes theorems of topological dynamics, including the Auslander–Ellis theorem, studied in the course `topological-dynamics`. The state of the open questions was checked in Dzhafarov and Mummert (2022) and in Hirschfeldt (2014); no resolution was found in the literature up to December 2026.

- A. R. Blass, J. L. Hirst and S. G. Simpson, *Logical analysis of some theorems of combinatorics and topological dynamics*, in *Logic and Combinatorics*, Contemporary Mathematics 65, AMS, 1987, 125–156.
- D. D. Dzhafarov and C. Mummert, *Reverse Mathematics: Problems, Reductions, and Proofs*, Springer, 2022, Section 9.9 and Section 10.6.2.
- D. R. Hirschfeldt, *Slicing the Truth*, World Scientific, 2014, Section 10.3.5.
- J. L. Hirst, *Hindman's theorem, ultrafilters, and reverse mathematics*, Journal of Symbolic Logic 69 (2004), 65–72.
- H. Towsner, *A simple proof and some difficult examples for Hindman's theorem*, Notre Dame Journal of Formal Logic 53 (2012), 53–65.
- H. Towsner, *Hindman's theorem: an ultrafilter argument in second order arithmetic*, Journal of Symbolic Logic 76 (2011), 353–360.
- D. D. Dzhafarov, C. G. Jockusch, R. Solomon and L. B. Westrick, *Effectiveness of Hindman's theorem for bounded sums*, in *Computability and Complexity*, Lecture Notes in Computer Science 10010, Springer, 2017, 134–142.
- L. Carlucci, L. A. Kołodziejczyk, F. Lepore and K. Zdanowski, *New bounds on the strength of some restrictions of Hindman's theorem*, Computability 9 (2020), 139–153.

:::::exercises
::::exercise{#ex-hindman-jump-relativized difficulty=2 objective="Relativize the coding of the jump and deduce closure of ω-models under the jump." lessons="big-five/aca0"}
Show that for every set $X$ there is an $X$-computable coloring $c_X : \nat \to 2$ all of whose solutions compute $X'$. Deduce that every ω-model of $\mathsf{RCA}_0 + \mathsf{HT}$ is closed under the jump, hence is a model of $\mathsf{ACA}_0$.

:::solution
Relativize the proof of :ref{#thm-hindman-jump}: replace $f$ by an $X$-computable injective function with range $X'$; the definition of very short gaps is then decidable in $X$, so $c_X$ is $X$-computable, and Steps 1–3 go through verbatim with $\emptyset'$ replaced by $X'$, decoding $X'$ from any solution (with the help of $X$, which computes $f$; Step 3 uses $f$). A solution $I$ thus satisfies $X' \leq_T I \oplus X$. If $\mathcal M$ is an ω-model of $\mathsf{RCA}_0 + \mathsf{HT}$ and $X \in \mathcal M$, then $c_X \in \mathcal M$, so $\mathcal M$ contains a solution $I$, hence $I \oplus X$ and $X'$. An ω-model closed under Turing reducibility, joins and the jump is a model of $\mathsf{ACA}_0$ (:ref{#cor-aca-jump-ideal}).
:::
::::

::::exercise{#ex-hindman-no-computable difficulty=1 objective="Draw the computability-theoretic consequences of the coding theorem."}
Show that the coloring of :ref{#thm-hindman-jump} has no computable solution and no solution of low degree. Can it have a solution computable in $\emptyset'$?

:::solution
A solution $I$ computes $\emptyset'$. A computable set does not compute $\emptyset'$. If $I$ were low, $\emptyset' \leq_T I$ would give $\emptyset'' \leq_T I' \equiv_T \emptyset'$, a contradiction. The theorem does not exclude solutions computable in $\emptyset'$; the question whether every computable coloring has a solution computable in a fixed jump is open, and by Liao's result (2022) the second jump does not suffice in general. For this particular coloring, nothing more is claimed.
:::
::::

::::exercise{#ex-apartness-necessary difficulty=2 objective="See where apartness enters the coding argument."}
In the proof of :ref{#thm-hindman-jump}, where would the argument fail if the solution $I$ were used directly instead of an apart sequence? Give two positive numbers $x < y$ for which the gaps of $x + y$ are not the gaps of $x$, those of $y$, and one new gap.

:::solution
The counting identities of Steps 1 and 2 assume that $b(x + y) = b(x) \cup b(y)$ with $\mu(x) < \lambda(y)$, so that $x + y$ has exactly one new gap. Without apartness, carries change the binary expansion: for $x = 3$ and $y = 5$, $b(3) = \{ 0, 1 \}$, $b(5) = \{ 0, 2 \}$, and $b(8) = \{ 3 \}$, which has no gap at all, while $3$ and $5$ have one gap each. Even without carries, overlapping supports ($x = 1$, $y = 6$, $b(7) = \{ 0, 1, 2 \}$) interleave the gaps. The parity argument then says nothing about a specific gap $\mu(x) < \lambda(y)$, and Step 3, which reads a stage from $\lambda(y_{j+1})$, has no justification.
:::
::::
:::::
