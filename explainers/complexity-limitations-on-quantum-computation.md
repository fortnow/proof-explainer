<!-- {"key": "arxiv-cs-9811023", "title": "Complexity Limitations on Quantum Computation", "authors": "Lance Fortnow, John Rogers", "summary": "The paper proves that BQP is contained in the counting class AWPP, and hence that BQP is low for PP: a PP machine gains nothing from a BQP oracle. The main idea is that the acceptance probability of a quantum machine is an integer-valued GapP function divided by a fixed power of 5, so a PP computation can absorb the oracle's answers as signed path counts with a common scale and tiny error.", "paper_url": "https://arxiv.org/abs/cs/9811023v1", "date": "2026-12-23", "model": "claude-opus-5-6"} -->
# Complexity Limitations on Quantum Computation

Lance Fortnow, John Rogers

*An AI-written explainer of [the paper](https://arxiv.org/abs/cs/9811023v1). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

The paper has several results. I take the central one to be the first in its abstract, proved in Section 3. A second, separate argument (Theorem 4.2, about one-way functions) is explained more briefly near the end.

> **Theorem 3.1.** $`\mathbf{BQP} \subseteq \mathbf{AWPP}`$.

> **Corollary 3.4.** BQP is low for PP, that is, $`\mathbf{PP}^{\mathbf{BQP}} = \mathbf{PP}`$.

BQP is the class of languages decided by polynomial-time quantum Turing machines with error at most $`1/3`$. PP is probabilistic polynomial time with unbounded error: the machine only has to be on the correct side of $`1/2`$, possibly by an exponentially small margin. "Low" means useless as an oracle.

This is an upper bound on quantum power. It strengthens the earlier containment $`\mathbf{BQP} \subseteq \mathbf{PP}`$ of Adleman, DeMarrais and Huang (Corollary 3.5). The containment in AWPP also lets known oracle results about AWPP carry over to BQP.

The paper proves Theorem 3.1. Lowness of AWPP for PP (Theorem 3.3) is due to Li, and the paper only sketches its proof. I give that proof in full, because the sketch does not work as literally written. The repair is small and is explained below.

## Definitions

A **GapP function** is an integer-valued function $`f`$ for which some nondeterministic polynomial-time machine $`N`$ satisfies

```math
f(x) = (\text{accepting paths of } N(x)) - (\text{rejecting paths of } N(x)).
```

Unlike a path count, a gap can be negative, and contributions can cancel. The tool used throughout is a closure property, cited from Fenner, Fortnow and Kurtz.

> **Theorem 2.2 (cited).** GapP is closed under negation, under sums over all strings $`y`$ of polynomial length, and under products of polynomially many terms.

Every polynomial-time computable integer function is also in GapP.

**PP** (Definition 2.3): $`L \in \mathbf{PP}`$ if some GapP function is positive on $`L`$ and negative off $`L`$.

**AWPP** (Definition 2.5): $`L \in \mathbf{AWPP}`$ if for every polynomial $`q`$ there are a GapP function $`f`$ and a polynomial-time computable $`g`$ such that, for all $`x`$ and all $`m \ge |x|`$, the value $`f(x,1^m)`$ lies between $`0`$ and $`g(1^m)`$, and

- if $`x \in L`$, then $`f(x,1^m) \ge (1-2^{-q(m)})\,g(1^m)`$;
- if $`x \notin L`$, then $`f(x,1^m) \le 2^{-q(m)}\,g(1^m)`$.

So $`f/g`$ behaves like an acceptance probability with tiny error. The important detail is that $`g`$ depends on $`m`$ only, not on $`x`$.

## The obvious approach and where it breaks

Suppose we already know $`\mathbf{BQP} \subseteq \mathbf{PP}`$. Then $`\mathbf{PP}^{\mathbf{BQP}} \subseteq \mathbf{PP}^{\mathbf{PP}}`$, but $`\mathbf{PP}^{\mathbf{PP}}`$ is not known to equal PP. The containment throws away too much. A PP-type gap tells you the answer only through its sign, and its size can vary wildly from one query to the next. If a PP machine tries to simulate its oracle this way, different paths are weighted by unrelated amounts, and the final sign means nothing.

The idea that gets around this is to keep the size of the gap as well as its sign. A quantum amplitude is a sum, over computation paths, of products of transition amplitudes. If every transition amplitude is an integer over 5, then after $`t`$ steps every amplitude is an integer over $`5^t`$, and that integer is a GapP function. Squaring gives the acceptance probability as a GapP function over $`5^{2t}`$. For a BQP machine with reduced error, that GapP value is therefore almost $`0`$ or almost $`5^{2t}`$, and $`5^{2t}`$ is the same for every query of a given size. A PP machine can replace each query by a branch of weight $`f`$ for "yes" and weight $`g-f`$ for "no". Correct answer sequences all get nearly the same weight, wrong ones get nearly none, and the sign of the total survives.

## Step 1: acceptance probabilities are scaled GapP functions

> **Lemma 3.2.** For any quantum Turing machine $`M`$ running in time bounded by a polynomial $`t(n)`$, there is a GapP function $`f`$ such that for all $`x`$, $`\Pr(M(x)\text{ accepts}) = f(x)/5^{2t(|x|)}`$.

**What is assumed about the machine.** Two normalizations are cited (Section 2.3). Transition amplitudes can be taken from $`\{0,\pm\frac35,\pm\frac45,\pm1\}`$, and there is a single accepting configuration. The first gives the common denominator 5. The second makes the acceptance probability one squared amplitude.

**Proof.** Let $`U`$ be the transition matrix on configurations, where $`U_{ij}`$ is the amplitude of moving from $`C_j`$ to $`C_i`$ in one step. There are exponentially many configurations, but each has a polynomial-length description, and any single entry $`U_{ij}`$ can be computed in polynomial time by checking whether $`C_i`$ follows from $`C_j`$ in one step. Put $`V = 5U`$, which has integer entries.

The amplitude of the accepting configuration $`C_a`$ after $`t`$ steps from $`C_0`$ is $`(U^t)_{a0} = (V^t)_{a0}/5^t`$. Here $`U^t`$ is a power, not a transpose. Expanding the matrix power,

```math
\beta_a = (V^t)_{a0} = \sum_{c_1,\dots,c_{t-1}} V_{a c_{t-1}} \cdots V_{c_2 c_1} V_{c_1 0}.
```

This is a sum over polynomial-length strings (the sequences of intermediate configurations) of a product of $`t`$ polynomial-time computable integers. By Theorem 2.2, $`\beta_a`$ is a GapP function of $`x`$. So is $`f(x) = \beta_a^2`$, as a product of two GapP functions. The acceptance probability is $`(\beta_a/5^t)^2 = f(x)/5^{2t}`$. ∎

**A small case.** Take two configurations and

```math
U = \frac15\begin{pmatrix} 3 & 4 \\ -4 & 3\end{pmatrix}, \qquad V = \begin{pmatrix} 3 & 4 \\ -4 & 3\end{pmatrix}, \qquad t = 2.
```

Start in $`C_0`$ and accept in $`C_1`$. The two paths $`0\to0\to1`$ and $`0\to1\to1`$ contribute $`3\cdot(-4)`$ and $`(-4)\cdot 3`$, so $`\beta_1 = -24`$ and the acceptance probability is $`576/625`$. For $`C_0`$, the paths contribute $`3 \cdot 3 = 9`$ and $`(-4)\cdot 4 = -16`$, which partly cancel to $`-7`$, giving probability $`49/625`$. The two probabilities add to 1. The cancellation between $`9`$ and $`-16`$ is quantum interference, and it is exactly what a gap can express and a plain path count cannot.

## Step 2: BQP is in AWPP

This step matches Lemma 3.2 to the definition of AWPP (Theorem 3.1, page 6).

Fix $`L \in \mathbf{BQP}`$ and a polynomial $`q`$. By error reduction for BQP (cited from Bernstein and Vazirani), there is a quantum machine $`M`$ that on input $`(x,1^m)`$ with $`m \ge |x|`$ runs in time polynomial in $`m`$ and errs with probability at most $`2^{-q(m)}`$. This is where bounded error is used: without it there would be no gap between "yes" and "no" to amplify.

Lemma 3.2 gives a GapP function $`f`$ with acceptance probability $`f(x,1^m)/5^{2t(m)}`$. Set $`g(1^m) = 5^{2t(m)}`$. The error bounds become the two AWPP conditions, and $`0 \le f \le g`$ because $`f/g`$ is a probability.

The denominator must not depend on $`x`$. If the lemma is applied with a time bound $`t'`$ that varies with $`|x|`$, choose $`t(m) \ge t'`$ and multiply $`f`$ by $`5^{2(t(m)-t')}`$. The ratio is unchanged and the denominator becomes $`5^{2t(m)}`$. ∎

## Step 3: AWPP is low for PP

> **Theorem 3.3 (Li).** $`\mathbf{PP}^{\mathbf{AWPP}} = \mathbf{PP}`$.

One inclusion is trivial. For the other, let $`L \in \mathbf{PP}^A`$ with $`A \in \mathbf{AWPP}`$. There is a nondeterministic oracle machine $`M`$ whose gap $`h(x)`$, computed with oracle $`A`$, satisfies $`h(x)\ge 1`$ for $`x \in L`$ and $`h(x) \le -1`$ otherwise. We want a GapP function with no oracle that has the same sign as $`h`$.

**Setup.** Let $`p(n)`$ be a polynomial bounding the running time of $`M`$, with at most binary branching per step. By adding dummy queries, assume that every path on input $`x`$ makes exactly $`k`$ queries whatever the answers are, with $`1 \le k \le p(n)`$.

Consider the tree of all computations of $`M(x)`$ in which each query also branches, once for "yes" and once for "no". A leaf $`\ell`$ records the nondeterministic choices and a guessed answer sequence $`b_1,\dots,b_k`$. It determines the queries $`y_1,\dots,y_k`$ and a sign $`s(\ell) = +1`$ (accept) or $`-1`$ (reject). The tree has at most $`2^{p(n)}`$ leaves. Call a leaf *correct* if every guessed answer agrees with $`A`$. The correct leaves are exactly the paths of $`M^A(x)`$, so

```math
h(x) = \sum_{\ell \text{ correct}} s(\ell).
```

**The weights.** Let $`m = p(n)`$, which is at least the length of any query. Take $`f`$ and $`g`$ for $`A`$ from the AWPP definition, with $`q`$ chosen so that $`2^{-q(m)} \le 2^{-2p(n)-2}`$. Write $`\delta = 2^{-q(m)}`$ and $`g = g(1^m)`$. Give each leaf the weight

```math
w(\ell) = \prod_{j=1}^{k} \begin{cases} f(y_j,1^m) & \text{if } b_j = \text{yes},\\ g - f(y_j,1^m) & \text{if } b_j = \text{no},\end{cases}
\qquad\text{and set}\qquad H(x) = \sum_{\ell} s(\ell)\,w(\ell).
```

By Theorem 2.2, $`H`$ is a GapP function: it is an exponential sum of polynomial products of GapP functions.

**Why the sign is right.** Divide by $`g^k`$. This is a single number for all leaves, which uses both the equal number of queries per path and the fact that $`g`$ depends only on $`m`$. Each factor of $`w(\ell)/g^k`$ is now $`f/g`$ or $`1 - f/g`$, which lies in $`[0,1]`$. It is at least $`1-\delta`$ if the guessed answer is correct and at most $`\delta`$ if it is wrong. Hence

- a correct leaf has normalized weight between $`(1-\delta)^k \ge 1 - k\delta`$ and $`1`$;
- an incorrect leaf has at least one wrong answer, so its normalized weight is between $`0`$ and $`\delta`$.

Each leaf therefore contributes an error of at most $`k\delta`$ compared with the ideal sum $`h(x)`$, and

```math
\left|\frac{H(x)}{g^k} - h(x)\right| \le 2^{p(n)}\, k\,\delta \le 2^{p(n)}\, p(n)\, 2^{-2p(n)-2} \le \frac14 .
```

Since $`|h(x)| \ge 1`$, $`H(x)`$ is nonzero and has the same sign as $`h(x)`$. So $`H`$ witnesses $`L \in \mathbf{PP}`$. ∎

**Why the "no" branch needs weight $`g-f`$.** The paper's sketch (page 7) runs a machine $`N`$ with gap $`f`$, continuing with "yes" when $`N`$ accepts and "no" when $`N`$ rejects. Test this on the simplest case: $`M`$ makes one query $`y`$ and accepts exactly when $`y \in A`$. The sketched machine then has gap (accepting paths of $`N`$) minus (rejecting paths of $`N`$), which is $`f(y,1^m)`$. Definition 2.5 makes that positive even when $`y \notin A`$, so the simulation always accepts. With the weights above, the gap is $`f - (g-f) = 2f - g`$, which is positive when $`f`$ is near $`g`$ and negative when $`f`$ is near $`0`$, as required.

**Conclusion.** Combining Steps 2 and 3, $`\mathbf{PP}^{\mathbf{BQP}} \subseteq \mathbf{PP}^{\mathbf{AWPP}} = \mathbf{PP}`$, which is Corollary 3.4.

## What follows from the containment

The proof of Theorem 3.1 relativizes. The paper combines this with a cited theorem (Theorem 3.6): if $`\mathbf{P}=\mathbf{PSPACE}`$, then $`\mathbf{P}^G = \mathbf{AWPP}^G`$ for generic $`G`$. Joining a generic oracle to one that makes $`\mathbf{P}=\mathbf{PSPACE}`$, and using the fact that the polynomial hierarchy is infinite relative to generic oracles, gives a world where $`\mathbf{P}=\mathbf{BQP}`$ and the hierarchy is infinite (Corollary 3.7). I am summarizing here. Theorem 3.6 is cited, not proved, in the paper, and the fact about the hierarchy is stated there without proof or reference. The argument also needs Theorem 3.6 to hold relative to the first oracle. The paper says explicitly that Theorem 3.1 relativizes, but does not say this about Theorem 3.6, and I have not checked it.

## The second argument: one-way functions with P = BQP

> **Theorem 4.2.** There is an oracle $`C`$ relative to which $`\mathbf{P}^C = \mathbf{BPP}^C = \mathbf{BQP}^C \ne \mathbf{UP}^C \cap \mathbf{coUP}^C`$.

UP is NP restricted to machines with at most one accepting path. One-way functions, in the worst-case sense, exist exactly when $`\mathbf{P}\neq\mathbf{UP}`$ (cited from Grollmann and Selman), so relative to $`C`$ they exist while quantum computers are no stronger than deterministic ones.

**The oracle.** Let $`C = H \oplus G`$, where $`H`$ is PSPACE-complete. The set $`G`$ contains exactly one string at each "acceptable" length and nothing else. Acceptable lengths are values of a tower function, so each is exponential in the previous one. Subject to this, $`G`$ is generic: any property that can always be forced by extending a finite piece of such an oracle does hold for $`G`$, provided the set of finite pieces that force it is definable (the paper requires $`\Pi^1_1`$).

**P differs from UP ∩ coUP.** Let $`L^G`$ be the set of $`0^n`$ such that the string of length $`n`$ in $`G`$ exists and ends in 0. The unique string of length $`n`$ is the unique witness for either answer, so $`L^G \in \mathbf{UP}^C\cap\mathbf{coUP}^C`$. Now take a deterministic machine and a finite piece of $`G`$. Choose a large acceptable $`n`$ not yet fixed, and run the machine on $`0^n`$, answering "no" to every query of length $`n`$. It asks fewer than $`2^{n-1}`$ such queries, so there remain unqueried strings of length $`n`$ ending in 0 and others ending in 1. Put into $`G`$ whichever kind makes the machine wrong. Genericity ensures that every machine is defeated in this way.

**P equals BQP.** The one quantum ingredient is cited.

> **Theorem 4.3 (Bennett, Bernstein, Brassard, Vazirani).** For a quantum machine running in time $`p(n)`$, an oracle $`O`$ and an input $`x`$, there is a set $`S`$ with $`|S| \le 4p^2(n)/\epsilon^2`$ such that changing $`O`$ on a single string outside $`S`$ changes the acceptance probability by at most $`\epsilon`$.

Let $`M`$ be a BQP machine relative to $`C`$. By genericity we may assume that some finite piece of $`G`$ already guarantees that $`M`$ has bounded error for every permitted oracle extending it. On input $`x`$, only lengths up to $`p(n)`$ matter. By the tower spacing, every acceptable length in that range except the largest, $`\ell`$, is at most $`\log p(n)`$, so the strings of $`G`$ at those lengths can be found by exhaustive search. The only unknown is the string $`y`$ of length $`\ell`$.

Let $`P_0`$ be the acceptance probability when length $`\ell`$ is left empty, and let $`P_z`$ be the probability when $`z`$ is the string of length $`\ell`$. Fix $`\epsilon < 1/6`$, and suppose $`P_0 \ge 1/2`$ (the other case is symmetric). For $`z \notin S`$, $`P_z \ge 1/2 - \epsilon > 1/3`$, and bounded error then forces $`P_z \ge 2/3`$. So the set $`S'`$ of strings $`z`$ for which $`M`$ rejects is contained in $`S`$ and has polynomial size.

Given the short strings of $`G`$, membership in $`S'`$ is a PSPACE question that does not involve $`G`$, so $`H`$ lets us list $`S'`$ in polynomial time. Query $`G`$ on each listed string. If $`y`$ is found, all relevant oracle strings are known, and $`H`$ can be used to compute the answer. If not, $`M`$ accepts. This gives $`\mathbf{BQP}^C = \mathbf{P}^C`$, and $`\mathbf{BPP}^C`$ lies between them. ∎

## Notes for careful readers

**Slips and gaps, with fixes**

- **Proof sketch of Theorem 3.3, page 7 (construction of $`M'`$).** As written, "if $`N`$ accepts, assume $`y \in A`$; if $`N`$ rejects, assume $`y \notin A`$" does not give the right gap. The one-query example above is a counterexample. The fix is to give the "no" branch gap $`g-f`$ and to multiply signs along each path. The theorem is unaffected.
- **Same place, the simulation of $`N(y,1^{|x|})`$.** A query $`y`$ can be longer than $`x`$, while Definition 2.5 requires $`m \ge |y|`$. Using $`1^{p(|x|)}`$, with $`p`$ the running time of $`M`$, fixes this.
- **Definition 2.5 against the proof of Theorem 3.1.** The definition asks for $`0 < f < g`$, but an acceptance probability of exactly 0 or 1 gives $`f = 0`$ or $`f = g`$. Weak inequalities suffice for the lowness proof. To keep the strict ones, start with error $`2^{-q(m)-1}`$ and use $`f+1`$ and $`g+2`$, with $`t(m)`$ large enough that $`5^{2t(m)} \ge 2^{q(m)+1}`$.
- **Last line of the proof of Lemma 3.2, page 6.** The expression $`f(x,m)/5^{t(|x|)^2}`$ should be $`f(x)/5^{2t(|x|)}`$, as in the statement of the lemma.
- **Proof of Theorem 4.2, pages 9–10.** The simulation leaves length $`\ell`$ empty, but such an oracle is not a permitted $`\mathbf{UP}\cap\mathbf{coUP}`$ oracle. The bounded-error assumption obtained from genericity therefore need not hold there, and "$`M(x)`$ accepts" may be undefined. Comparing $`P_0`$ with $`1/2`$, as above, repairs this. The phrase "for any oracle $`A`$" on page 9 should likewise be restricted to permitted oracles extending a suitable finite condition.
- **Page 9, "$`L^C \notin \mathbf{P}^C`$".** This should read $`L^G \notin \mathbf{P}^C`$. The set $`L^C`$ would also depend on $`H`$.
- **Theorem 3.12, page 8 (cited, not used above).** The formula $`\Pr = f(x)/2^{p(|x|)}`$ cannot hold when $`f(x)`$ is negative. I believe $`f(x)^2`$ is intended, and Corollary 3.13 still follows with that reading.
- **Section 2.4, page 4.** "A GapP function's domain is the integers" should say range.

**Arguments I supplied**

- The full error calculation in Theorem 3.3. The paper says only that the mistakes are too small to change the sign. I also chose $`q`$ by counting leaves over all guessed answers, not only the paths of $`M^A(x)`$.
- The rescaling in Step 2 that makes the denominator depend only on $`m`$.
- The diagonalization for $`L^G \notin \mathbf{P}^C`$, which the paper calls simple and omits, and the explicit bound showing that shorter acceptable lengths can be searched.
- Lemma 3.2 assumes at most $`2^t`$ configurations. The number is really exponential in a polynomial, possibly with a larger exponent. The proof needs only polynomial-length descriptions, so I used that.

**Not checked**

- I relied on the cited results without verifying them: the restriction on amplitudes, the single accepting configuration, error reduction for BQP, Theorems 2.2, 3.6 and 4.3, and the genericity argument that allows $`M`$ to be assumed categorically bounded-error.
- I did not examine Theorem 3.8, the decision-tree results in Section 3.1, or Section 4.1 in detail.
