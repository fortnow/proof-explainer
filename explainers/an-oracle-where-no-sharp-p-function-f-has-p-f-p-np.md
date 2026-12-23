<!-- {"key": "upload-0f4a5c807a41", "title": "An Oracle Where No $`\\#\\mathrm{P}`$ Function $`f`$ Has $`\\mathrm{P}^f = \\mathrm{P}^{\\mathrm{NP}}`$", "authors": "Lance Fortnow", "summary": "There is an oracle relative to which no $`\\#\\mathrm{P}`$ function, and no $`\\mathrm{GapP}`$ function, is exactly as powerful as $`\\mathrm{NP}`$. The key is that a function that is both a low-degree polynomial and a shallow decision tree of narrow DNFs can be computed by querying only a few bits.", "paper_url": "https://github.com/fortnow/AI-Papers/blob/main/sharpp-pnp-oracle.pdf", "date": "2026-12-23", "model": "claude-opus-5-6"} -->
# An Oracle Where No $`\#\mathrm{P}`$ Function $`f`$ Has $`\mathrm{P}^f = \mathrm{P}^{\mathrm{NP}}`$

Lance Fortnow

*An AI-written explainer of [the paper](https://github.com/fortnow/AI-Papers/blob/main/sharpp-pnp-oracle.pdf). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Toda's theorem says that a polynomial-time machine that can call a $`\#\mathrm{P}`$ function decides everything in the polynomial-time hierarchy. So $`\#\mathrm{P}`$ functions can be very powerful. The paper asks whether one can have a precise, lower power: is there some $`f\in\#\mathrm{P}`$ that is *exactly* as useful as an $`\mathrm{NP}`$ oracle, so that $`\mathrm{P}^f=\mathrm{P}^{\mathrm{NP}}`$? The answer is unknown. The paper shows that relativizing techniques cannot answer yes.

> **Theorem 8.** There is a computable oracle $`A`$ such that $`\mathrm{P}^{f}\neq\mathrm{P}^{\mathrm{NP}^A}`$ for every $`f\in\mathrm{GapP}^A`$. In particular no $`f\in\#\mathrm{P}^A`$ satisfies $`\mathrm{P}^f=\mathrm{P}^{\mathrm{NP}^A}`$.

A $`\mathrm{GapP}`$ function counts the accepting paths of a nondeterministic polynomial-time machine minus its rejecting paths. Every $`\#\mathrm{P}`$ function is one, so it is enough to rule out $`\mathrm{GapP}`$.

## Why such a function would be strange

Suppose $`\mathrm{P}^f=\mathrm{P}^{\mathrm{NP}^A}`$ for some $`f\in\mathrm{GapP}^A`$. Two things follow (Proposition 2).

First, $`f`$ is *not too hard*: each bit of $`f(z)`$ can be decided in $`\mathrm{P}^f=\mathrm{P}^{\mathrm{NP}^A}`$, so $`f`$ itself can be computed in polynomial time with an $`\mathrm{NP}^A`$ oracle. Second, $`f`$ is *hard enough*: with $`f`$ in hand, a polynomial-time machine decides every $`\mathrm{NP}^A`$ language, including

```math
L^A=\{1^n : A \text{ contains some string of length } n\}.
```

The plan is to show that these conflict. If $`f`$ is computable both by counting paths and with an $`\mathrm{NP}`$ oracle, then each value $`f(z)`$ depends on so few bits of $`A`$ that calling $`f`$ is hardly better than reading $`A`$ directly. Reading $`A`$ directly does not decide $`L^A`$, by the argument of Baker, Gill and Solovay: a machine that looks at fewer than $`2^n`$ strings can miss the one that matters.

The obvious worry is that neither fact about $`f`$ is enough alone. Counting paths can compute the sum of exponentially many oracle bits. An $`\mathrm{NP}`$ oracle can compute the OR of exponentially many bits. Each of these depends on every bit. The proof has to use both facts at once.

## Two pictures of one function

Fix an input $`z`$, and think of the relevant part of the oracle as a string of bits $`a\in\{0,1\}^V`$, with one bit $`a_v`$ for each string $`v`$ in a finite set $`V`$. Then $`f(z)`$ is a function $`g(a)`$, and each fact about $`f`$ gives a description of $`g`$.

**As a polynomial (Lemma 3).** A single computation path of the counting machine, running in time $`d`$, sees at most $`d`$ oracle answers. The condition that the oracle gives those answers is a product of at most $`d`$ factors, each $`a_v`$ or $`1-a_v`$. Adding these products over accepting paths and subtracting them over rejecting paths gives $`g`$. So $`g`$ is a multilinear polynomial of degree at most $`d`$.

**As a tree of DNFs (Lemma 4).** Now compute $`f(z)`$ with a machine that runs in time $`q`$ and asks $`\mathrm{NP}^A`$ questions. Each question has the form "is there an accepting path?" One path is an AND of at most $`q`$ oracle bits or their negations, so the question is an OR of such ANDs: a DNF whose terms have width at most $`q`$. The machine asks at most $`q`$ questions, each depending on earlier answers. So $`g`$ is computed by a decision tree of height $`q`$ whose nodes ask DNFs of width $`q`$.

The sum of all the bits fits the first description, with degree 1, and not the second. Their OR fits the second, with a single DNF, and not the first, since its degree is $`|V|`$. What functions satisfy both?

## The heart of the proof

> **Theorem 7.** If $`g`$ has degree at most $`d`$ and is computed by a height-$`q`$ tree of width-$`w`$ DNFs, then $`g`$ has an ordinary decision tree that reads at most $`dqw`$ bits on every path.

The proof repeats one move $`d`$ times. Each round reads $`qw`$ bits and lowers the degree by one. When the degree reaches zero the function is constant, and there is nothing left to read. The move has two halves, one from each picture.

**The tree says which bits to read (Lemma 5, freezing).** We look for a small set of bits that *could* settle the value of $`g`$, if they came out right. Walk down the tree from the root, keeping a partial assignment $`\rho`$ that starts empty. At a node with DNF $`\Phi`$, see whether some term of $`\Phi`$ is still consistent with $`\rho`$.

- If one is, extend $`\rho`$ to make that term true. This fixes at most $`w`$ more bits and forces $`\Phi`$ to be true, so go to the 1-child.
- If none is, then $`\rho`$ already contradicts every term, so $`\Phi`$ is forced to be false. Go to the 0-child and fix nothing.

After at most $`q`$ nodes we are at a leaf, at most $`qw`$ bits are fixed, and every input that agrees with $`\rho`$ lands on that same leaf. So $`g`$ is constant once $`\rho`$ is imposed.

The real input probably does not agree with $`\rho`$. That is where the polynomial comes in.

**The polynomial says that reading them helps whatever they are (Lemma 6, degree drop).** Let $`S`$ be the set of bits fixed by $`\rho`$. The claim is that setting the bits of $`S`$ to *any* values $`\alpha`$, not just those in $`\rho`$, lowers the degree of $`g`$ by at least one.

Suppose $`g`$ has degree $`d\ge1`$, and look at a monomial of full degree $`d`$ that uses no variable in $`S`$. Its coefficient cannot change when we set the bits of $`S`$. The only way setting them could add to it is through a monomial containing this one together with some variables of $`S`$, and that would have degree more than $`d`$. But when we set $`S`$ according to $`\rho`$, the function becomes constant, and a constant has only one multilinear representation, so the coefficient is $`0`$ there. Since it is the same for every setting, it is $`0`$ always.

So every monomial of degree $`d`$ in $`g`$ uses at least one variable from $`S`$. Fix those variables in any way, and no monomial of degree $`d`$ survives.

**A small case.** Take $`g=a_1a_2+a_3(1-a_1)`$, which has degree 2: it returns $`a_2`$ if $`a_1=1`$ and $`a_3`$ if $`a_1=0`$. Setting $`\rho=\{a_1=1,a_2=1\}`$ makes $`g`$ constant, so $`S=\{a_1,a_2\}`$. Both monomials of degree 2, $`a_1a_2`$ and $`-a_1a_3`$, do contain a variable of $`S`$. If the real bits are instead $`a_1=0,a_2=0`$, then $`g`$ becomes $`a_3`$, which is not constant but has degree 1, as promised.

**Putting the halves together.** Read the real values of the bits in $`S`$, which costs at most $`qw`$ reads. The restricted function has degree at most $`d-1`$. It still has a tree of DNFs of the same height and width, since fixing variables only deletes terms or shortens them. Repeat. After $`d`$ rounds the function is constant, and at most $`dqw`$ bits have been read.

## Building the oracle

The rest is a stage construction. List all triples $`(N,Q,M)`$, where $`N`$ is a counting machine with running time $`p`$, $`Q`$ is a polynomial-time machine with an $`\mathrm{NP}^A`$ oracle and running time $`q`$, and $`M`$ is a polynomial-time machine with access to $`A`$ and to a function $`f`$ and running time $`r`$. A counterexample to the theorem would give a triple in which $`N`$ and $`Q`$ compute the same function $`f`$ and $`M`$, using it, decides $`L^A`$. Each stage spoils one triple, using oracle strings longer than any fixed before.

At the stage for $`(N,Q,M)`$, pick $`n`$ beyond everything already fixed and large enough that

```math
r(n)\cdot p(r(n))\cdot q(r(n))^2<2^n .
```

This is possible because the left side is polynomial in $`n`$. Let $`V`$ be the set of strings whose membership in $`A`$ this stage will decide. On input $`1^n`$ the machine $`M`$ can only ask about $`f(z)`$ with $`|z|\le r(n)`$.

**Case 1: $`N`$ and $`Q`$ can be made to disagree.** If some setting of the bits in $`V`$ makes the values of $`N`$ and $`Q`$ differ on some $`z`$ with $`|z|\le r(n)`$, use that setting. The two machines no longer compute the same function, and the triple is dead.

**Case 2: they agree under every setting.** Then for each such $`z`$, one function $`g_z`$ on $`\{0,1\}^V`$ has both descriptions, with degree at most $`p(r(n))`$ and with height and width at most $`q(r(n))`$. This is where "for every setting" matters: Theorem 7 is a statement about a function on all inputs, not about one oracle. So each $`g_z`$ has a decision tree that reads at most $`p(r(n))\,q(r(n))^2`$ bits.

Now run $`M`$ on $`1^n`$, and answer everything as if every string in $`V`$ were missing from $`A`$. A direct question to $`A`$ is answered 0. A question $`f(z)`$ is answered by following the decision tree for $`g_z`$, taking each bit to be 0. Let $`R`$ be the set of strings consulted. There are at most $`r(n)`$ questions, so

```math
|R|\le r(n)\cdot p(r(n))\cdot q(r(n))^2<2^n ,
```

and some string $`y`$ of length $`n`$ is not in $`R`$.

If $`M`$ accepts, leave all of $`V`$ out of $`A`$. Then $`A`$ has no string of length $`n`$, and $`M`$ is wrong. If $`M`$ rejects, put $`y`$ into $`A`$ and nothing else from $`V`$. Since $`M`$'s run consulted only strings in $`R`$, and those are still missing, the run is unchanged. But now $`A`$ has a string of length $`n`$, and $`M`$ is wrong again.

Every triple is spoiled, so no $`f\in\mathrm{GapP}^A`$ has $`\mathrm{P}^f=\mathrm{P}^{\mathrm{NP}^A}`$. Each stage is a finite search, so $`A`$ is computable.

## What else the paper shows

I summarize this part instead of proving it. The proof of Theorem 7 is an algorithm, and Section 6 uses that. Let $`G`$ be 1-generic and $`A=\mathrm{TQBF}\oplus G`$. Then every $`f\in\mathrm{GapP}^A`$ that can be computed with an $`\mathrm{NP}^A`$ oracle can already be computed in polynomial time with $`A`$ alone (Theorem 10). Genericity replaces Case 1: if a disagreement between $`N`$ and $`Q`$ could always be forced, a generic oracle would contain one. From some point on they therefore agree under every setting, and the algorithm carries out the $`d`$ rounds itself, using $`\mathrm{TQBF}`$ to find each $`\rho`$. If $`\mathrm{P}=\mathrm{NP}`$, then $`\mathrm{TQBF}`$ is not needed (Corollary 11).

## Notes for careful readers

- **A length that should be included (proof of Theorem 8, choice of $`\ell_{s+1}`$).** The paper fixes the oracle at this stage up to length $`\ell_{s+1}=\max(n,p(r(n)),q(r(n)))`$. The machine $`M`$ can also ask $`A`$ directly about strings of length up to $`r(n)`$. The paper assumes $`r(m)\ge m`$ but states no such lower bound for $`p`$ and $`q`$, so $`r(n)`$ might exceed $`\ell_{s+1}`$, and a later stage could then change an answer that $`M`$ received. Assuming $`p(m)\ge m`$, or adding $`r(n)`$ to the maximum, repairs this and changes nothing else.
- **A step in different words (Lemma 6).** The paper proves the degree drop with the polynomials $`p_T`$. The argument above, that a coefficient of full degree cannot depend on $`S`$, is the same one in words.
- **What was not examined.** The proofs of Theorem 10 and Corollary 11 are only summarized above. This explainer is a reading of the proof and not a verification of it.
