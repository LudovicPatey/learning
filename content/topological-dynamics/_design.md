# Design log: Topological dynamics and the Ellis semigroup

This file is the memory of the course (see "Designing tracks and courses" in
`AGENTS.md`). It is not rendered.

## 1. Objectives

After the course, a student can let βℕ act on a compact dynamical system and read
recurrence properties of points from idempotents, define the Ellis enveloping semigroup,
prove the Auslander–Ellis theorem, and prove van der Waerden's theorem and multiple
recurrence from a minimal idempotent.

**Role in the track.** Third course. It is not needed by `gowers-theorem`; it shows the
other main application of idempotents, and the enveloping semigroup requested for the
track.

## 2. Results and techniques, lesson by lesson

1. `flows-and-recurrence`: dynamical systems, minimal subsystems, the action of βℕ
   (technique: *iterated limits*), recurrent points and idempotents, uniformly recurrent
   points and minimal left ideals, Birkhoff's theorem.
2. `enveloping-semigroup`: the Ellis semigroup as a compact right topological semigroup and
   a quotient of βℕ, proximality, the Auslander–Ellis theorem, distal systems (Ellis); the
   strength of these statements (BHS; Day 2016; Dzhafarov–Mummert, Section 10.6).
3. `van-der-waerden`: van der Waerden's theorem through minimal idempotents in a product
   (technique: *idempotents in the diagonal semigroup of $(\beta\nat)^\ell$*), central sets,
   topological multiple recurrence.

## 3. Choices

- Systems are compact Hausdorff, not necessarily metric: the action of βℕ makes the
  arguments uniform and the enveloping semigroup is not metrizable in general.
- The proof of van der Waerden's theorem follows Bergelson–Hindman (1990), Hindman–Strauss
  Chapter 14; the original combinatorial proof and the Furstenberg–Weiss metric proof are
  mentioned.
- Excluded: measure-preserving systems and Szemerédi's theorem; the central sets theorem
  is stated only; the structure theory of minimal distal flows (Furstenberg's structure
  theorem).

## 4. Sources

Furstenberg (1981), Chapters 1, 2, 8; Hindman–Strauss (2012), Chapters 14 and 19;
Bergelson–Hindman (1990); Ellis (1958, 1960); Auslander (1960); Blass–Hirst–Simpson (1987);
Dzhafarov–Mummert (2022), Section 10.6; Day (2016).

## 5. History

- 2026-12-10: course written (three lessons).
