# What this project found, in plain language

Written 25 November 2026 for readers who are not mathematicians. The technical list is
`frontier/ERRATA-LIST.md`.

There is a free online math reference called the Stacks Project. It covers one branch of
geometry, runs to thousands of pages, and is the book researchers in that field cite.
Mathematicians at Columbia and elsewhere have been writing it for many years.

A company called Axiom is having AI translate the whole book into a language called Lean, in
which a computer checks every step of every proof. A side effect: when a statement in the book
is not quite right, the computer will not accept it. Axiom's system has flagged more than 150
places where it says the book is wrong as printed.

I wanted to know whether those flags are real. So I set up three AI models from three rival
companies (Anthropic, OpenAI and Google), kept them from seeing each other's work, and had
each one try to show that the flag was wrong and the book was right.

So far we have been through 61 of the flags.

- 59 held up. The book really is off.
- 2 did not. The book was right and the flag was wrong.

Of the 59:

- 44 are results that are false as printed or are missing a condition. A typical case: a
  result stated for every whole number d that fails for exactly d = 1.
- 6 are true results whose printed proof has a hole in it.
- 6 are misprints.
- 3 are wrong, but the models put them in different bins.

What this is not. I did not find these errors. Axiom's system did. My part is the independent
check. No human mathematician has reviewed any of it yet. Four were worked through line by
line, and most of the rest stand on two AI models agreeing. None of it means the mathematics
is broken. Small errors are expected in a book this size, and nearly all of these have an easy
fix.

What surprised me. The models catch each other. On one result two of them disagreed. Shown
the book's own proof, the one that had been wrong changed its answer in under two minutes.
The third model, given only the statement and the note saying it was wrong, built its own
counterexample from scratch. They also caught mistakes in one another's write-ups.
