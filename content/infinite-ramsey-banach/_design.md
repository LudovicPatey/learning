# Design log: Infinite-dimensional Ramsey theory and Banach spaces

## Objectives

The course shows Ramsey theory at work in analysis, in its most direct form: properties of
subsequences of a sequence in a Banach space are sets of infinite subsets of ℕ, and Ramsey
theorems for such sets produce subsequences with a regular behavior. After the course a
student can:

- prove the Ramsey property of open (and closed) sets of infinite sets by combinatorial
  forcing, and state the Borel, analytic and Ellentuck extensions;
- state the strength of the open, clopen, Δ⁰₂ and Δ¹₁ Ramsey theorems over RCA₀, and relate it
  to open determinacy;
- build spreading models with Ramsey's theorem and a diagonal argument, and prove the
  unconditionality of the spreading models of weakly null sequences;
- prove Rosenthal's ℓ₁ theorem from a dichotomy for sequences of pairs of sets.

It is course 3 of the track "Ramsey methods in analysis" (see `tracks-design.md`), and the
first course written of the revision of 2026-12-10. It does not depend on the ultrafilter
courses of the track. Prerequisites: `ramsey-theorem` (Ramsey's theorem for k-tuples and its
strength) and `transfinite-recursion` (ATR₀ and open determinacy, for the strength section),
and basic functional analysis (Hahn–Banach, weak topology, Mazur's lemma), which is assumed.

## Techniques

- **Combinatorial forcing** (accept, reject, decide), with a diagonal construction deciding all
  finite sets at once (lesson 1). It is the basic technique of the theory, used later for
  Gowers' block Ramsey theorem.
- **Ramsey and diagonalization**: a countable family of colorings of k-tuples, each stabilized
  inside the previous homogeneous set, and a diagonal sequence (lesson 2, and Step 1 of
  lesson 3).
- **Discretization**: a real-valued quantity colored by intervals of length 2⁻ʲ (lesson 2).
- **Encoding a property of subsequences as a closed set** and reading off a dichotomy from
  homogeneity, with fillers to realize sign patterns (lesson 3).

## Lessons

1. `galvin-prikry`: the Ramsey property, examples (RTⁿ as a clopen case, Bolzano–Weierstrass,
   a non-Ramsey set built with the axiom of choice), acceptance and rejection, the open case,
   Galvin's lemma, the Borel, analytic and Ellentuck theorems stated, and the strength:
   Simpson V.9.7 (ATR₀), VI.6.4 (Π¹₁-CA₀), VI.7.3 (Tanaka, Π¹₁-TR₀).
2. `spreading-models`: the definition, the seminorm and spreading properties, examples
   (ℓ_p, c₀, constant sequence, summing basis), the Brunel–Sucheston theorem, the
   1-suppression unconditionality for weakly null sequences through Mazur's lemma, Tsirelson's
   space and Krivine's theorem stated, and an open question on the strength.
3. `rosenthal-l1`: the reduction to bounded functions on a set, Rosenthal's dichotomy for
   pairs of disjoint sets (convergent or Boolean independent), the proof of the ℓ₁ theorem,
   the corollary on spaces without ℓ₁, and Dor, Odell–Rosenthal and Rosenthal's c₀ theorem
   stated.

## Choices

- **The proof of the Galvin–Prikry theorem.** We prove the open case directly, by acceptance
  and rejection relative to the open set, rather than the Nash-Williams theorem for families of
  finite sets (Todorcevic, Theorem 1.14) followed by a translation. The open form is the one
  used in lesson 3, and it is the form whose strength is ATR₀. Galvin's lemma (Todorcevic,
  Theorem 1.26) is derived as a corollary.
- **Borel, analytic and Ellentuck** are stated without proof: the proofs need the analysis of
  acceptance under countable unions, or the Baire property in the Ellentuck topology, which is
  a course of its own (a possible specialized course on topological Ramsey spaces).
- **Strength.** The equivalences of Simpson V.9.7, VI.6.4 and VI.7.3 are stated without proof,
  with references; the course on transfinite recursion proves the parallel results for
  determinacy. The quiz on the strength asks where the Π¹₁ quantifier enters.
- **Rosenthal's lemma.** Farahat's proof (checked against the exposé on Numdam: Theorem 2,
  pages XXVI.1–3) is used instead of Rosenthal's original combinatorial proof: it is shorter and
  is an application of lesson 1. Farahat cites Silver's theorem and remarks that the
  Nash-Williams theorem for open sets suffices. The indices of the filler construction are
  rewritten with an explicit parity induction, and a figure shows it.
- **Exclusivity.** The two alternatives of Rosenthal's dichotomy for functions on an arbitrary
  set are not exclusive; an exercise (`ex-independent-convergent`) gives the example and
  explains why they are exclusive in the Banach setting.

## Excluded, for now

- Elton's theorem (near-unconditionality of weakly null sequences) and the Maurey–Rosenthal
  example: deferred until a source for the proof has been checked.
- Solovay's effective analysis (hyperarithmetically encodable sets) and Avigad's effective proof:
  only cited.
- Rosenthal's c₀ theorem and the Odell–Rosenthal theorem: stated.
- Gowers' block Ramsey theorem and the dichotomy: proposed specialized course `gowers-dichotomy`.

## Comparison with the literature

Todorcevic, *Introduction to Ramsey Spaces*, Chapter 1, develops combinatorial forcing for
fronts and barriers and goes on to Ellentuck; we keep only the open case. Argyros–Todorcevic,
*Ramsey Methods in Analysis*, treats spreading models and Tsirelson-type spaces at length.
Albiac–Kalton and other textbooks prove Rosenthal's theorem with a direct combinatorial argument;
the Ramsey proof of Farahat is chosen to show the method. The reverse mathematics follows
Simpson, Sections V.9, VI.6 and VI.7.

## Open questions recorded in the lessons

- `q-brunel-sucheston-strength`: the strength of the Brunel–Sucheston theorem. A search on
  2026-12-10 found no study in reverse mathematics.

## Sources

Todorcevic 2010 (Sections 1.3 and 1.4); Simpson 2009 (V.9, VI.6, VI.7); Farahat 1974 (checked);
Rosenthal 1974; Brunel–Sucheston 1974; Galvin–Prikry 1973; Argyros–Todorcevic 2005;
Figiel–Johnson 1974 and Lemberg 1981 (bibliographic data checked on Numdam and Springer).

## History

- 2026-12-10: course created with three lessons, at the author's request ("Banach spaces first").
