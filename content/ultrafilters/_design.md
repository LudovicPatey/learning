# Design log: Ultrafilters and the Stone–Čech compactification

This file is the memory of the course (see "Designing tracks and courses" in
`AGENTS.md`). It is not rendered.

## 1. Objectives

After the course, a student can manipulate ultrafilters through the quantifier
$(\forall^p x)$, take limits along an ultrafilter, describe βS as a compact Hausdorff
space with the universal property of the Stone–Čech compactification, and compute with the
extension of a semigroup operation to βS, knowing which translations are continuous.

**Role in the track.** First course of the track Ramsey theory and analysis
(`content/tracks-design.md`). Every later course uses the quantifier calculus
(`prop-quantifier-rules`), limits (`def-ultrafilter-limit`), the product of ultrafilters
(`def-ultrafilter-product`) and the continuity of right translations
(`thm-beta-semigroup`).

## 2. Prerequisites

None beyond point-set topology (compact Hausdorff spaces, product topology) and Zorn's
lemma. The course has no prerequisite course, so that a reader from analysis can start the
track here.

## 3. Results and techniques, lesson by lesson

1. `ultrafilters-and-limits`: filters and ultrafilters, the ultrafilter lemma, the
   quantifier "for almost all" and its rules, limits along an ultrafilter, continuity of
   limits, Ramsey's theorem for pairs by an ultrafilter (technique: *iterated ultrafilter
   quantifiers*, used again in every idempotent argument).
2. `stone-cech`: the topology of βS, compactness, the extension property, the product of
   ultrafilters, βS as a compact right topological semigroup, the remainder as an ideal.

## 4. Choices

- **Convention.** Right topological (ρ_q continuous) with $A \in p + q$ iff
  $\{ m : A - m \in q \} \in p$, the convention of Hindman–Strauss and of Todorcevic. The
  product is introduced by the quantifier formula and justified by iterated limits, so that
  the reader sees both descriptions.
- **Ramsey's theorem by ultrafilters** is included because it is the simplest instance of
  the technique of choosing elements "for almost all" and because the reader of the
  reverse mathematics track knows the theorem.
- **Excluded:** the Rudin–Keisler order, P-points and selective ultrafilters (set theory,
  not needed by the track); the cardinality of βℕ is stated with a reference.

## 5. Sources

Hindman–Strauss (2012), Sections 3.1–3.5 and 4.1; Todorcevic (2010), Section 2.2; Comfort
(1977) for history.

## 6. History

- 2026-12-10: course written (two lessons), as the first course of the new track.
