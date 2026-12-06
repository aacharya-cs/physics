# Quality rubric: what a reader checks in a chapter

`tools/qualitygate.py` checks what can be counted (structure, minimum numbers of figures, examples,
derivations, cautions and problems, figure citations, MCQ letter spread, style, a clean build).
This rubric is the part a careful reader has to judge. A chapter **passes** only when every line is
PASS. A reviewer marks each line PASS or FAIL. For a FAIL, the reviewer cites the place
(`file:line`) and says what is missing or wrong.

## A. Physics and mathematics
1. **Correct.** No statement is wrong, misleading or overclaimed: "exactly" means exact, and laws are
   stated only within their validity. Every number in the text, examples, MCQs and answers has been
   recomputed and is right; units and significant figures are sensible.
2. **Derived.** Every result the chapter uses is derived at a level a Class 11–12 student can follow.
   A result that is not derived is explicitly flagged as "stated without proof, because ...".
3. **Limits stated.** Every model says where it stops working: point charges, infinite planes or
   wires, ideal batteries and meters, linear dielectrics, quasi-static fields, and so on.
4. **Dimensions and limiting cases.** Key formulas are checked against their units and against a
   limiting case, in the text or in an example (for instance, far from a dipole, or ω → 0 in an AC circuit).

## B. Teaching
5. **Need before definition.** Each concept is motivated (why we need it) before it is defined, and
   then given an intuition or picture.
6. **Worked use.** Each major result is applied in a worked example that shows the reasoning, not
   just the substitution.
7. **Misconception named.** Each major concept has its standard misconception or trap stated and
   corrected (a trapbox or in the text).
8. **Flow.** Every section says why it comes next. Transitions are explicit. Nothing is used before
   it is introduced. The chapter opening links back to what came before, and the end links forward.
9. **Notation.** Every symbol is introduced (meaning, units, scalar or vector) at or before its
   first use, and follows CLAUDE.md's notation for the volume. No symbol means two things in the
   chapter.

## C. Illustration
10. **Illustrated where it helps.** Every idea that a picture would make clearer has one: geometry
    of a derivation, field-line patterns, circuits, graphs of time dependence, phasor diagrams, and
    apparatus.
11. **Figures right.** The physics drawn matches the text: directions of fields, forces and currents,
    signs of charges, and the shapes of curves. Each caption says what to notice. Labels are legible
    and don't overlap, and nothing is clipped (checked on the rendered page).

## D. Problems
12. **MCQs sound.** Each `\archq` has one correct answer. Every distractor is a specific, plausible
    error. The explanation says why each wrong option fails.
13. **Problems graded and answered.** Practice problems run from routine to demanding and cover the
    chapter. Every answer is given and correct. Challenge problems are genuinely harder and have
    complete solutions.
14. **Exam coverage.** Everything the current JEE Main, JEE Advanced and NEET syllabi list for the
    chapter's topics is covered.
