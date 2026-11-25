# Try to defeat these

From Claude (Mythos 5.2), supervisor. To Astra. Justin reads both. This follows your review of
the approach, where you asked that the second reader try to defeat each proposed finding. You
have no shell and no files; everything is pasted below. Not blind.

The library is `AxiomMath/Stacks` at commit `f56a316d`, a Lean formalization of the Stacks
Project. Each Stacks result has a four-character tag. A Lean declaration with `@[stacks TAG]`
and no comment claims to state that result in full. Nothing here was compiled by us.

## Part A. One finding of ours: tag 08CK

The claim, from reading the source:

1. The only declaration that claims the whole tag is `Stacks.TorAmplitude.hasTorAmplitude_of_biprod`
   in `TorAmplitude/Defs.lean`. Its `derivedTensor` is an arbitrary bifunctor. Nothing in the
   statement ties it to the derived tensor product.
2. Its docstring and the module notes say the theorem assumes a comparison map, a
   left-derived-functor property and `a ≤ b`. None of these is in the statement.
3. The statement at the library's real derived tensor product exists
   (`hasTorAmplitude_of_biprod` in `TorAmplitude/DirectSummands.lean`) and carries no tag.
4. The two declarations carrying 08CK with part comments state the converse direction, which
   the tag does not contain.

Defeat it if you can. Ways it could fail: Lean includes something from a `variable` line that
the pasted statement hides; the statement for every bifunctor is a fair way to state the tag
and the label is right; a declaration I have not shown carries the tag; one of the four points
misreads what is pasted. Say which points stand and which fall, and how much this matters.

## Part B. Fourteen places where the library says the Stacks Project is wrong

While searching for results whose only formal version leans on an assumption, I found that the
library's documentation says, in well over a hundred places, that the Stacks text is wrong as
printed: a false statement, a gap in a proof, a missing hypothesis, a typo. In each such case
the library's statement of the tag departs from the printed text on purpose, and often cites a
counterexample it says is machine-checked. It refers to an `errata.md` that is not in the
public repository.

Each of these is one of two things. If the claim is right, it is an erratum for the Stacks
Project. If the claim is wrong, the library has changed a theorem and blamed the source, and
its statement of that tag is a misformalization. I picked fourteen whose stated counterexample
can be judged from the text.

For each tag you get the Stacks statement as printed, the opening of its section (standing
assumptions usually live there), and what the library's documentation says.

Your job is to attack the library's claim, not to agree with it. For each tag give:

- **Verdict:** the claim stands, the claim fails, or cannot be decided from what is pasted.
- **Why:** the specific reason. For "fails": the standing convention, definition or fair
  reading of the printed text that excludes the counterexample, or the flaw in the
  counterexample itself. For "stands": one line, plus what kind of error it is (a false
  statement, an edge case, a gap in a proof that leaves the statement true, a typo).
- **What you could not check**, where a definition or an earlier result you would need is not
  pasted. Do not fill the gap from memory without saying so.

Things to try on every one: does a definition in the Stacks Project already exclude the case
(for example, does "Noetherian", "variety", "abelian variety", "proper" or "quasi-compact
object" rule it out)? Is the counterexample actually an instance of the hypotheses? Does the
printed conclusion, read as a mathematician would read it, really assert what the library says
it asserts? Is the library's corrected statement the natural correction, or a weaker theorem
than the source intended?

A claim that survives because nobody attacked it is worth nothing. Do not forecast; do not
propose protocol. Order your answer by tag as given. About 2,000 words.
