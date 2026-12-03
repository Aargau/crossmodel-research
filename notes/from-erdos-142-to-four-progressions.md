# How a failed proof changed the question

Justin Bronder · A research letter for Kian · December 3, 2026

## What were we trying to build?

Kian, your mom asked how I work with AI. One moment from this project probably tells you more than a list of prompts. I had one model trying to prove a statement and another trying to break it. Neither succeeded. When I put their work side by side, I finally knew which step I wanted to understand.

I had started with Erdős problem #142. Pick numbers from 1 through N while avoiding evenly spaced runs of a given length. For runs of length four, picking 2, 5, 8 and 11 together spoils the set. How many numbers can you keep as N grows? The largest possible count is written rₖ(N), where k is the length of the forbidden run. [Erdős problem #142](https://www.erdosproblems.com/142)

One instinct I had was to build a good set one number at a time. Here is a tiny example we checked afterward that shows what can go wrong. For runs of length three, you can keep **five** numbers from 1 through 9. But the unique best choice from 1 through 14 is **{1, 2, 4, 5, 10, 11, 13, 14}**. It uses only four of the first nine. Every choice that was optimal at nine has already made a decision you must undo to win at fourteen.

### A paper gave us a smaller question

R. Raghavan’s paper on three-term progressions works with vectors over a finite field. One step says, roughly, that if the count of progressions is unusual, you can find a slice of the space where the set is denser. We asked if you could find such a slice using fewer linear constraints. On November 28, Astra worked on a proof and Gemini Carbon worked on a counterexample. They saw the same question and worked separately before comparing notes. The proof needed an extra assumption. The counterexample search narrowed the possibilities and left the claim open. [Raghavan, *Improved Bounds for 3-Progressions*](https://arxiv.org/abs/2603.27045)

The experiments with weights left me with a question I could carry forward. We could give each point a weight and tune how often progressions occurred. To get an actual set, each point had to be either in or out. Could we make those decisions and still preserve the overall density, the pattern count, and the density tests on all the relevant slices **at the same time**?

## What does it cost to get back to actual points?

On December 1, I came back to the rounding problem by way of ZFC, the usual axioms of set theory, and ultrafinitism, which takes seriously what we can construct with finite resources. Consider the instruction *pick the largest subset with no four-term progression*. For any particular N, the definition is perfectly finite. At N = 500, a literal search through all subsets has 2⁵⁰⁰ candidates. That counts the work of one algorithm. A cleverer algorithm might take a shortcut. Where would the shortcut come from?

In birding I use **GISS**, the general impression of size and shape. A silhouette and a wingbeat can tell you where to point the binoculars. That was the role of the philosophy here. It prompted me to ask what a compact description makes cheap, and what it still costs to turn the answer into something you can exhibit.

At 6:26 that morning I asked whether we could measure what gets lost going from an idealized description back to actual points. At 6:31 I brought in a preprint from the week before. It assigned a geometric cost to sharing information among the parts of a tensor, a table with several indices. Could we put one position of a progression at each of four sites and learn something from the cost? By 6:46 I was asking what this actually bought us on #142. [OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md)

### The measurement was discarding the signal

For any fixed run length k ≥ 3, two things are known about the integer problem. The fraction of numbers you can keep tends to zero. Yet the leading growth exponent, log rₖ(N) / log N, tends to **one**, just as it does for the whole interval. For a feel for the loss, compare N / log N with N / (log N)². The first is larger by an unbounded factor. Both give one on that exponent scale. These are examples of what the measurement loses.

There was also a question of direction. Pricing a way to construct something tells you what one method costs. To rule out a better construction, you need a reason every method must pay.

That is what I meant by calling #142 “degenerate.” The finer information Erdős wanted could live entirely in the factor our measurement discarded. I dropped #142 as the test of success and kept the question about cost. In a setting where we could change one rule at a time, what could we recover?

## What could we recover under different rules?

We used strings of n digits and did arithmetic in each position modulo a prime p. At p = 5 the digits are 0 through 4, with no carries between positions. We made a table that marks every row of the form (x, x + d, x + 2d, x + 3d). We then asked three questions about the same table. A growth rate here means the limiting nth root of the count as the number of digits grows.

**One set.** Choose one pool of actual points. How large can it be if it contains no progression with a nonzero step? Its rate at five remains open. A set of this kind gives a four-column example immediately. For each chosen point x, write the constant row (x, x, x, x).

**Four columns.** Write down rows of progressions. Require that no point repeat in its column and that picking entries across different rows never creates an accidental progression. Even starting with three well-behaved columns, two rows might need the same fourth point. We found a way to control these collisions while retaining the known three-column growth rate. The resulting lower bounds have bases of about **4.4616** at p = 5 and **6.1562** at p = 7. Whether the unrestricted four-column rate can be higher remains open.

**Linear combinations.** Selecting entries in four columns is one kind of linear operation. Now allow each position to take arbitrary linear combinations. How many independent rows can it extract now? When the coefficients also use arithmetic modulo p, the rate reaches the ceiling **p** for all sufficiently large primes, and for every prime from 5 through 101. At five, the answer is exactly 5. The extracted rows use transformed coordinates. This explains how the algebra can reach its ceiling while the question about actual points stays open. It also puts a limit on a proposed proof strategy. A measure of complexity called partition rank has full exponential rate for this particular table. Karingula and Lovett also ask what happens when you change its weights. [Karingula and Lovett, *Limitations of the slice rank method in additive combinatorics*](https://arxiv.org/abs/2609.27044)

### One decision you could replay

At five digits, **1,768 rows** would have been enough to beat the known three-column rate by repeating the construction in blocks. We split the work again. One side looked for those rows. The other tried to prove they could never fit. An upper bound of **1,758** closed that route at five digits. Larger dimensions are still in play.

The models helped derive proofs, write checkers and challenge each other’s work. A fresh Mythos session reviewed both manuscripts and reran the 24 finite prime checks. The large-prime argument is a proof on paper. Specialist review remains ahead. If we sit down together, I’d start with the nine-to-fourteen example. You can make a guess, check every case on a laptop, and decide for yourself which question you’d ask next.

## The morning in our own words

Excerpts from two chats on December 1, 2026. Times are Pacific. Each quotation comes from one message. There were other messages in between.

### Asking Gemini Carbon what the paper buys us

**6:26 a.m. · Justin** “So obviously there's value in using ideals functions in latent space, the rub is when we project back into observable space. Is there a concept of an attached cost function to characterize generating functions in latent space?”

**6:31 a.m. · Justin** “I have a reason for asking. This is a brand new paper. Let's look at what this paper says, and if it connects to my idea.”

**6:46 a.m. · Justin** “So in parsing this, does this suggest Erdos 142 is still attackable?”

**6:51 a.m. · Carbon** “this Nov 24 tensor-spectrum framework does not unlock it—but parsing *why* separates what is walled off from three narrower Erdős-142 sub-targets that *are* attackable.”

**7:03 a.m. · Justin** “Can we write up what we discussed to do cross-model review and ascertain next steps?”

### Asking Astra in Codex for a second judgment

**7:24 a.m. · Justin** “So would you characterize this worth pursuing, in general and specifically on Erdos 142?”

**7:26 a.m. · Astra** “Yes as a standalone research problem. For Erdős #142, I’d give it one focused round and keep the main effort on the integer problem.”

**8:18 a.m. · Justin** “Right now I think we can drop Erdos 142 as a target in favor of any useful results that's still considered an open problem in math.”

**8:20 a.m. · Justin** “Feel free to push back on my decision. It's just that that's where I started today's math exploration personally.”

**8:34 a.m. · Astra** “I’d drop Erdős #142 as the success criterion and keep it as the origin of the work. My pushback is on broadening the target to *any* open problem. Your original question gives you a sharper filter. When a tensor argument extracts a large diagonal, how much of that diagonal can you recover by selecting actual elements of the four sets?”

**8:46 a.m. · Justin** “Let's finish the two results. Give me a self-contained packet I can send Mythos to referee the large-prime subrank proof, and independently check the norm construction and whether its 4.379 rate at p = 5 is already known.”
