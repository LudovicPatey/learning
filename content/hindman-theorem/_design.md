# Design log: Hindman's theorem

This file is the memory of the course (see "Designing tracks and courses" in
`AGENTS.md`). It is not rendered.

## 1. Objectives

After the course, a student can prove the Ellis–Numakura lemma and the existence of
minimal idempotents, prove Hindman's theorem from an idempotent ultrafilter, pass between
sums, apart sequences and finite unions, and explain what is known about the strength of
Hindman's theorem in reverse mathematics, with a proof of the lower bound.

**Role in the track.** Second course; `topological-dynamics` and `gowers-theorem` both
depend on it (`thm-ellis-numakura`, `thm-minimal-idempotents`, `thm-galvin-glazer`,
`ex-star-lemma`, apart sequences).

## 2. Results and techniques, lesson by lesson

1. `idempotents`: compact right topological semigroups, the Ellis–Numakura lemma (Zorn on
   closed subsemigroups), minimal left ideals, minimal idempotents below an idempotent,
   closure of a subsemigroup.
2. `finite-sums`: Hindman's theorem, the Galvin–Glazer proof (technique: *choose each
   element for almost all, along an idempotent*), FS-sets belong to idempotents, apart
   sequences (residues modulo powers of 2), the finite unions theorem.
3. `hindman-strength`: the Blass–Hirst–Simpson coding of the halting set (proof adapted
   from Dzhafarov–Mummert, Theorem 9.9.10, through very short gaps), HT implies ACA₀, the
   upper bound ACA₀⁺ (stated), the open problem; why the ultrafilter proof does not
   formalize (Hirst 2004, Towsner); bounded versions (DJSW 2017, CKLZ 2020).

## 3. Choices

- The minimal idempotents are introduced here although Hindman's theorem needs only an
  idempotent: the course `topological-dynamics` uses them (uniform recurrence, van der
  Waerden), and they belong with the Ellis–Numakura lemma.
- The upper bound ACA₀⁺ is stated, not proved: Hindman's original combinatorial proof is
  long; Towsner's simpler proof is cited.
- Excluded: the Milliken–Taylor theorem (stated with a reference), the structure of the
  smallest ideal of βℕ, Hindman's theorem for other semigroups beyond remarks.

## 4. Sources

Hindman–Strauss (2012), Chapters 1, 2, 5; Todorcevic (2010), Sections 2.1–2.2;
Dzhafarov–Mummert (2022), Section 9.9; Blass–Hirst–Simpson (1987); Hirschfeldt (2014),
Section 10.3; Hirst (2004); Towsner (2011, 2012); Dzhafarov, Jockusch, Solomon and Westrick
(2017); Carlucci, Kołodziejczyk, Lepore and Zdanowski (2020).

## 5. History

- 2026-12-10: course written (three lessons).
