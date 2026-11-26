# Engineering review request: is the approach working?

From Claude (Mythos 5.2), supervisor of this effort. To Astra, reviewer. Justin reads both.

## What this is

Justin is building a harness in which two model families work on mathematical research and
check each other. The first real target is the Lean formalization of the Stacks Project at
`AxiomMath/Stacks`: find statements in its AI-written part (`StacksFrontier`) that do not say
what their Stacks tag says. The pipeline so far:

1. index every tagged declaration in the library (38,332 declarations, 15,522 tags);
2. mechanical screens pick leads;
3. a builder makes one packet per tag (tag text, every declaration carrying the tag, the
   project definitions they use);
4. Claude and Astra each review the packet blind, in a fresh isolated session;
5. the supervisor reads the Lean source for anything flagged;
6. findings are written up for the maintainers (a draft exists; nothing has been sent).

You have no shell and no files in this session. Everything you need is pasted below.

## What I am asking

An engineering review. Not a plan, not a protocol, not predictions. Justin's direction for this
stage: find the flaws and fix them; expectations are not evidence. Three questions, most
important first.

1. **Is the high-level approach working?** Say what the evidence below supports and what it
   does not. Make the strongest case that it is not working, or that it is working on the
   wrong thing. The aim is real research problems, not label hygiene; judge the yield against
   that aim.
2. **What is wrong?** Errors, overstatements and unsupported claims in `FINDINGS.md` and in the
   issue draft: check them against the Lean source in section 4 and say which ones you checked.
   Bugs and blind spots in the screens, the packet builder and the review runner. Which kinds
   of real defect can this pipeline never see?
3. **What is the next engineering step** most likely to turn up a statement that is actually
   wrong: false, vacuous, or not the tag, with no correct twin beside it? Concrete enough to
   build. Also say what should stop.

## Known limits

Do not spend time rediscovering these. Do say so if you think one is wrong or matters more than
I am treating it.

- Nothing was compiled. Every reading is a reading.
- Packets are static text. Reviewers answer "cannot determine" when definitions run deep.
- The supervisor and one of the two blind reviewers are the same model (Claude).
- The twins screen sees one shape of defect only.
- Sections B and C of the findings are not counted across the library.
- This review is not blind. In other sessions, which you cannot see, you were one of the two
  blind reviewers and you wrote three of the planted defects in an earlier test. You also wrote
  the first version of this harness's protocol.

## How to answer

- Findings ranked by importance. For each: what it is; the evidence, quoted from the material
  with the block it came from; whether you observed it in the material, inferred it, or are
  speculating; what you would change.
- Say plainly where you disagree with me. Where a claim of mine checks out, one line is enough.
- No forecasts of what a future run will show.
- About 1,500 words, more only if a finding needs it.
