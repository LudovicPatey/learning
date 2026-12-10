# Design log: Gowers' FIN_k theorem

This file is the memory of the course (see "Designing tracks and courses" in
`AGENTS.md`). It is not rendered.

## 1. Objectives

After the course, a student can work with FIN_k, block sequences and the tetris
operation, extend the operations to cofinite ultrafilters, build a ladder of idempotents
and prove Gowers' theorem, and derive from it the oscillation stability of Lipschitz
functions on the positive sphere of c₀.

**Role in the track.** Last course; the target of the track.

## 2. Results and techniques, lesson by lesson

1. `fin-k`: FIN_k, the tetris operation, combinatorial subspaces, statement of Gowers'
   theorem; the semigroup γFIN_{≤k} of cofinite ultrafilters, the tetris operation as a
   continuous surjective homomorphism (with the exceptional case of level 1).
2. `gowers-proof`: the ladder lemma (technique: *idempotents in the fiber of a
   homomorphism, corrected by translation*), large sets and the operation B ↦ B*, the proof
   of Gowers' theorem, the finite version by compactness.
3. `oscillation-stability`: c₀, block subspaces, oscillation stability; the
   discretization by $x_p$, in which tetris is multiplication by $(1+\delta)^{-1}$ up to
   δ; the proof for the positive sphere; FIN_{±k} (exact version false, approximate version
   stated) and the whole sphere (stated); comparison with ℓ₁ and ℓ₂ (James;
   Odell–Schlumprecht).

## 3. Choices

- **Ladder.** The construction takes an idempotent W of $S + U_{k-1}$, where S is the
  fiber of T over $U_{k-1}$, and sets $U_k = U_{k-1} + W$; this is Todorcevic's
  $U_{k-1} + V + U_{k-1}$ written without the auxiliary V.
- **Proof of the theorem.** Written with "large" sets (one condition per level) and the
  operation B ↦ B*, generalizing the star lemma of the Galvin–Glazer proof
  (`hindman-theorem/finite-sums`, `ex-star-lemma`); Todorcevic keeps decreasing sequences
  of sets for each level. The induction keeps all combinations at all levels in B*.
- **c₀.** The positive sphere is proved in full, since it uses exactly the theorem proved
  in the course; the whole sphere needs FIN_{±k} and subsymmetric ultrafilters, which is a
  repetition with more bookkeeping, so it is stated with references (Todorcevic, Lemmas
  2.27–2.30, Theorem 2.31, Corollaries 2.33–2.34).
- Excluded: Gowers' dichotomy and Gowers games, the Ramsey space of block sequences
  (Todorcevic, Section 5.2), Kawach's infinite-dimensional FIN_{±k} theorem (cited).

## 4. Sources

Gowers (1992); Todorcevic (2010), Sections 2.3–2.4; Argyros–Todorcevic (2005), Part B;
James (1964); Odell–Schlumprecht (1994); Kawach (arXiv:1905.02160).

## 5. History

- 2026-12-10: course written (three lessons).
