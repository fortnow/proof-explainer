<!-- {"key": "upload-0f261095c724", "title": "Sorting with lg(n!) + o(n) comparisons", "authors": "Dmytro Taranovsky", "summary": "The paper argues that n items can be sorted with lg(n!) + O(n^{1-ε}) comparisons on average and lg(n!) + n·2^{-Ω(√log n)} in the worst case. The main idea is to compare unsorted elements with each other so that each one's range of possible positions shrinks to nearly a power of 2, where binary search wastes almost nothing.", "paper_url": "", "date": "2026-12-26", "model": "claude-opus-5-6"} -->
# Sorting with lg(n!) + o(n) comparisons

Dmytro Taranovsky

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and what is only proposed

Any comparison sort needs at least $`\lg(n!)`$ comparisons on average, where $`\lg=\log_2`$, because each comparison yields at most one bit. Merge sort and Ford–Johnson sort use $`\lg(n!)+\Theta(n)`$. The paper asks whether the linear excess can be removed.

> **Average case (Section 4.4).** For some constant $`\varepsilon>0`$, sorting is possible with an average of $`\lg(n!)+O(n^{1-\varepsilon})`$ comparisons.

> **Worst case (Section 8.4).** Sorting is possible with $`\lg(n!)+n2^{-\Omega(\sqrt{\log n})}`$ comparisons in the worst case.

The paper contains many algorithms, and they do not all have the same status.

- **Claimed with proof, no unproved assumption:** average $`\lg(n!)+o(n)`$ and $`O(n/\log n)`$ excess (Section 3), average $`n2^{-\Omega(\sqrt{\log n})}`$ excess (Section 4.3), average $`O(n^{1-\varepsilon})`$ excess (Section 4.4), worst-case $`O(n/\log n)`$ excess (Section 8.2, budget version), and worst-case $`n2^{-\Omega(\sqrt{\log n})}`$ excess (Section 8.4).
- **Conditional or conjectural, and labelled so by the paper:** the $`O(n\log\log n/\log n)`$ remark in Section 3, Note 1; the simple algorithm of Section 4.1; the new bounds proposed in Sections 5–7, including $`\lg(n!)+O(\log n)`$; and the worst-case $`O(n^{1-\varepsilon})`$ algorithm of Section 8.5. For that last bound the paper cites later work, its reference [5].

"Claimed with proof" needs a qualification. The arguments in Sections 4.3, 4.4 and 8.4 are a few paragraphs each and leave much of the error tracking to the reader. Below I prove the $`o(n)`$ bound in full, then give the logic of Section 4.4 with several omitted arguments filled in, then summarize the worst case. The last section lists what I supplied and what I could not check.

## Counting wasted entropy

The input is a uniformly random order. If a comparison answers "yes" with probability $`p`$ given everything known so far, it yields $`H(p)`$ bits, where $`H`$ is binary entropy. The total yield is $`\lg(n!)`$, so

```math
\mathbb{E}[\#\text{comparisons}]=\lg(n!)+\mathbb{E}\sum_{\text{comparisons}}\bigl(1-H(p)\bigr).
```

The term $`1-H(p)`$ is the *waste*. For $`p=\tfrac12+\delta`$ it is $`\frac{2}{\ln 2}\delta^2+O(\delta^4)`$ (page 3). Slight imbalance is therefore very cheap, and the task is to keep total waste small.

## Where binary insertion loses, and the idea

Keep a sorted list $`S`$. For an unsorted element $`A`$, let $`I_A`$ be the interval of $`S`$ where $`A`$ is known to lie, and let $`|I_A|`$ be the number of insertion positions in it. If $`A`$ is uniform over these positions, binary search costs about $`\lg|I_A|`$, but only when $`|I_A|`$ is near a power of 2.

Take 6 positions. The best search tree has two leaves at depth 2 and four at depth 3, averaging $`16/6\approx2.667`$, while $`\lg 6\approx2.585`$. The waste is about $`0.08`$ comparisons. By contrast, if $`|I_A|=(1\pm\delta)2^k`$, the waste is $`O(\delta)`$.

Plain insertion sort thus wastes a constant per element whenever $`|S|`$ is far from a power of 2. Comparing $`A`$ only with elements of $`S`$ cannot help: balanced comparisons just halve the interval, and rebalancing them does not change the average unless a power of 2 is crossed (page 3).

The way out is this. **Compare two unsorted elements with each other first. That comparison is a fair coin, so it wastes nothing, but it makes the distribution of each element non-uniform. The next balanced comparison with $`S`$ then cuts the interval at a point other than the middle, so interval lengths change by factors other than 2. Steer each element until its length is nearly a power of 2, then insert it by binary search.**

## The basic operation: Compare

$`\mathrm{Compare}(A,B)`$ (page 4) compares $`A`$ with $`B`$, then compares $`A`$ and $`B`$ with elements of $`S`$, each chosen to make the answer as close to 50/50 as possible, until $`I_A`$ and $`I_B`$ are disjoint.

Disjointness matters because the fact "$`A<B`$" then follows from the intervals. All that is known about $`A`$ is again its interval, so by symmetry $`A`$ is again uniform over the available positions. This lets Compare be repeated.

**Example.** Let $`I_A=I_B`$, rescaled to $`[0,1]`$, and suppose $`A<B`$. Then $`P(A>x)=(1-x)^2`$, so the balanced cut for $`A`$ is at $`x=1-1/\sqrt2\approx0.293`$. If $`A`$ falls below $`x`$ and $`B`$ is then found above it, $`|I_A|`$ has shrunk by the factor $`1/(1-1/\sqrt2)=2+\sqrt2`$.

Compare uses $`O(1)`$ comparisons on average, with an exponentially small tail. A cut in an interval of length $`l`$ can be balanced to within $`O(1/l)`$, so it wastes $`O(l^{-2})`$.

## First proof: excess o(n)

**Algorithm (Section 3).** Take a batch of $`m`$ unsorted elements, with $`m\to\infty`$ and $`m=o(|S|)`$. While two batch elements have the same interval, run Compare on them, and set aside any element whose length is within relative error $`\delta`$ of a power of 2. At the end, insert everything by binary search.

**Step 1: almost every element takes part in many Compares.** This gives each element many chances. An element gets stuck only when no other element shares its interval. The interval is determined by the element's history of comparisons and choices, and there are only $`m^{O(c)}`$ histories of length at most $`c\log m`$. For small $`c`$, at most $`\sqrt m`$ elements get stuck that early. The rest make more than $`c\log m`$ comparisons and so, by the exponential tail, all but a vanishing fraction go through $`\Omega(\log m)`$ Compares. This uses $`m\to\infty`$.

**Step 2: a bounded run of lucky Compares reaches a power of 2.** Each Compare multiplies $`|I_A|`$ by about $`1/(2+\sqrt2)`$ with constant probability. The number $`\theta=\lg(2+\sqrt2)`$ is irrational. Indeed, if $`(2+\sqrt2)^q=2^p`$ with $`q>0`$, taking conjugates gives $`(2-\sqrt2)^q=2^p`$. Multiplying the two gives $`2^q=2^{2p}`$, so $`q=2p`$ and $`(2+\sqrt2)^2=2`$, which is false.

Hence the multiples of $`\theta`$ are dense modulo 1. By compactness there is a bound $`M=M(\delta)`$ such that, from any starting length, at most $`M`$ lucky steps bring the length within relative error $`\delta`$ of a power of 2.

**Step 3: count.** Any run of $`M`$ Compares succeeds with probability at least $`2^{-O(M)}`$, whatever happened before. With $`\Omega(\log m)`$ Compares available, the fraction of elements that never succeed tends to 0 for fixed $`\delta`$. These waste $`O(1)`$ each, which is $`o(m)`$ in total. The others waste $`O(\delta)`$ each at insertion. Other batch elements landing in $`I_A`$ lengthen it by a relative $`O(m/|S|)=o(1)`$ on average, which is where $`m=o(|S|)`$ is used. Letting $`\delta\to0`$ slowly gives waste $`o(m)`$ per batch, hence $`o(n)`$ overall.

This proof needs no randomness assumption. Section 3 also sharpens it to $`O(n/\log n)`$ by choosing the order of comparisons deliberately and loosening the tolerance with depth. I do not reproduce that refinement.

## Why a better bound needs randomized lengths

Waiting for a lucky run is slow. It would be better if, at every round, a constant fraction of elements could reach a power of 2 with constant probability and very small error. The following fact makes this possible.

**Choosing a partner (Section 4.2, Note).** Let $`I_A`$ and $`I_B`$ have the same midpoint. Compare $`A`$ with $`B`$, then $`A`$ with $`S`$, and suppose both answers point the same way. As $`|I_B|`$ grows from $`|I_A|/2`$ to much more than $`|I_A|`$, the new length of $`I_A`$ grows continuously from $`|I_A|/4`$ to $`|I_A|/2`$.

To check the lower end, let $`I_A=[0,1]`$ and $`I_B=[\tfrac14,\tfrac34]`$. Given $`A<B`$, the density of $`A`$ is flat on $`[0,\tfrac14]`$ and falls linearly to 0 at $`\tfrac34`$. Each piece has half the mass, so the cut is at $`\tfrac14`$. At the other end, a very long $`I_B`$ says almost nothing about $`A`$, and the cut is near the middle.

The range from $`|I_A|/4`$ to $`|I_A|/2`$ always contains a power of 2. So a partner of the right length gives $`A`$ a constant chance of landing on it, with precision limited only by how finely the available partners' lengths are spread. We need a population whose interval lengths and positions are well spread.

**Creating the spread (Section 4.3).** Let $`I_A=I_B=[0,1]`$ and suppose $`A<B`$. Make $`\lg(1/\eta)+O(1)`$ comparisons of $`B`$ with $`S`$, which pins $`B`$ near a random point $`b`$ to precision about $`\eta`$. Now $`A`$ is nearly uniform on $`[0,b]`$, so one comparison with $`S`$ puts it in $`[0,b/2]`$ with probability $`\tfrac12`$. The right end of $`I_A`$ is now random at precision $`\eta`$.

**Why $`\sqrt{\log n}`$ appears.** Section 4.3 repeats this randomization before every removal round. A round with precision $`\eta=2^{-x}`$ splits each group of equal intervals into $`2^{O(x)}`$ groups, so a typical element is guaranteed only $`\Omega(\log m)/x`$ rounds before groups run out of members. Each round removes a constant fraction. The waste per element is therefore about $`2^{-\Omega(x)}+2^{-\Omega(\log m/x)}`$, which is best at $`x\approx\sqrt{\log m}`$.

To reach a polynomial saving, one must randomize once and then *maintain* the randomness at $`O(1)`$ comparisons per round. That is what Section 4.4 does.

## Main proof: excess $`O(n^{1-\varepsilon})`$

The batch has size $`m=n^{1-\Omega(1)}`$. Write $`\varphi_A=\lg|I_A|-\lfloor\lg|I_A|\rfloor`$, viewed as a point on a circle of length 1 (this symbol is mine). Halving an interval does not change $`\varphi_A`$, and $`\varphi_A=0`$ means the length is a power of 2. "Precision" always means polynomially small relative error, $`m^{-\Omega(1)}`$.

### Stage 1: random positions

*Purpose: make every location look the same, so that only lengths need to be tracked.*

For each $`A`$, shift the binary-search grid by a random amount between 0 and $`|S|/2^i`$, where $`i`$ is a small multiple of $`\log m`$, and make $`i`$ comparisons along the shifted grid. The interval now has length about $`|S|/2^i`$ and a uniformly random position.

The shift costs little. At level $`j`$, only the end cells are unbalanced. An element is in one with probability $`O(2^{-j})`$, the imbalance is $`O(2^{j-i})`$, and the waste is its square. Summing $`2^{-j}2^{2(j-i)}`$ over $`j\le i`$ gives $`O(2^{-i})`$ per element, matching the paper's $`O(m2^{-i})`$ total.

### Stage 2: random lengths

*Purpose: give a constant fraction of elements a random $`\varphi`$.*

Pair elements with nearly equal intervals and apply the pinning trick above, with a small multiple of $`\log m`$ comparisons for $`B`$. On the lucky path, $`|I_A|`$ is proportional to $`b/2`$, where $`b`$ has density $`2b`$ on $`[0,1]`$. Summing over all scales, $`\varphi_A`$ has density $`\frac{2\ln2}{3}4^x`$ on $`[0,1)`$, up to a rotation of the circle fixed by the starting length. This is at least $`0.46`$ everywhere, so the law of $`\varphi_A`$ contains a uniform part of weight at least $`0.46`$.

Because positions were already uniform, position and length are now approximately independent. Further halvings bring most lengths to a common scale without changing $`\varphi`$.

### Stage 3: alternate removal and repair

*Purpose: run $`\Theta(\log m)`$ rounds, each removing a constant fraction of the elements at $`O(1)`$ comparisons per element.*

**Removal.** Set aside a constant fraction of the random elements as a reserve. Among the rest, match elements $`A`$ with partners $`B`$ that have nearly the same midpoint and the length that can send $`|I_A|`$ to a power of 2. Since positions and $`\varphi`$ are spread with density bounded below, a constant fraction can be matched with polynomial precision. Each match succeeds with constant probability, and a successful $`A`$ is marked for insertion with polynomially small waste. Elements used unsuccessfully may now have a non-random $`\varphi`$.

**Repair.** Let $`B`$ have a non-random $`\varphi_B`$. First make $`\varphi_B`$ roughly uniform, at a small *constant* resolution $`\varepsilon`$, using $`O(1)`$ comparisons (see the notes for one way). Then pick a reserve element $`A`$ with random $`\varphi_A`$, nearly the same midpoint, and $`4<|I_A|/|I_B|<8`$. Make the comparisons $`A`$–$`B`$, $`B`$–$`S`$, $`A`$–$`S`$, $`A`$–$`S`$.

*The pair separates with probability about $`3/4`$.* Let $`a=|I_A|/|I_B|`$ and suppose $`A<B`$. Scale $`I_B`$ to length 1. The $`B`$–$`S`$ comparison shortens $`I_B`$ to its lower or upper part, of length $`\tfrac12+t`$ or $`\tfrac12-t`$, with $`t\le0.062`$ computed below. Given the answers so far, $`A`$ lies above the left end of this shortened $`I_B`$ with probability $`\frac2a(\tfrac12\pm t)^2`$, which is at most about $`0.16<\tfrac14`$. The two balanced $`A`$–$`S`$ comparisons place $`A`$ in one of four equally likely quarters, and only the top quarter can still overlap $`I_B`$. This is where the ratio being at least 4 is used.

*After separation, both $`\varphi`$ values are nearly uniform.* The paper asserts this; here is a reason. The range $`(4,8)`$ spans exactly one factor of 2, so the ratio is determined by $`u=\varphi_A-\varphi_B`$ modulo 1. Since $`\varphi_A`$ is uniform and independent of $`\varphi_B`$, so is $`u`$. All comparisons are balanced, so the answers do not favour any value of $`u`$. For each pattern of answers, the lengths change by factors that depend only on $`u`$:

```math
\varphi_B\mapsto\varphi_B+\chi(u),\qquad \varphi_A\mapsto\varphi_B+u+\psi(u)\pmod 1.
```

Each new value is $`\varphi_B`$ plus an independent random shift. The shift is spread out. For $`\chi`$, the balanced cut of $`I_B=[-\tfrac12,\tfrac12]`$ is at the point $`t`$ with $`at+t^2=\tfrac14`$, so the new length is $`\tfrac12\pm t`$. As $`a`$ goes from 4 to 8, $`t`$ falls from about $`0.062`$ to $`0.031`$, and $`\chi`$ sweeps an arc of length roughly $`0.08`$ to $`0.1`$. Adding a shift smeared over a fixed arc to a value already uniform at resolution $`\varepsilon`$ gives a law within $`O(\varepsilon)`$ of uniform. The fine-scale smoothness is inherited from $`\varphi_A`$.

*Why this is a net gain.* Before the step, the pair has one non-random member. Afterwards it has two with probability about $`\tfrac14`$, and otherwise none up to $`O(\varepsilon)`$. The expected number is about $`\tfrac12+O(\varepsilon)<1`$. So $`O(1)`$ repetitions bring the random fraction back to the level the next round needs. This is the sense in which the paper calls the random distribution an "attractor" (page 9). A success probability of $`\tfrac12`$ or less would not have been enough.

### Adding up

Each round worsens the precision, shortens the intervals and thins the population by constant factors. Over $`c\log m`$ rounds these losses amount to $`m^{O(c)}`$. For small $`c`$, precision therefore stays polynomial and suitable partners remain plentiful.

The fraction of elements never removed is $`2^{-\Omega(c\log m)}=m^{-\Omega(1)}`$, and each wastes $`O(1)`$. Removed elements waste $`m^{-\Omega(1)}`$ each. Inserting the batch lengthens any interval by at most $`m`$, a polynomially small relative change because $`m=n^{1-\Omega(1)}`$ and the intervals have length $`n\,m^{-O(c)}`$. The batch therefore wastes $`m^{1-\Omega(1)}`$.

For the whole list, take batches of size $`s^{1-\delta}`$ when $`|S|=s`$. Doubling $`S`$ takes about $`s^{\delta}`$ batches, each wasting $`s^{(1-\delta)(1-\varepsilon')}`$, for a total of $`s^{1-(1-\delta)\varepsilon'}`$. Summing over doublings gives $`O(n^{1-\varepsilon})`$.

## The worst case

An adversary now chooses the answers, so nothing is random. The remedy (Section 8) is to make bad luck pay. If a comparison is set up so that an outcome has probability $`p`$ under the uniform model, that outcome yields $`-\lg p`$ bits for one comparison, a net saving of $`-\lg p-1`$. Tilt each comparison so that the structurally *good* answer has probability $`\tfrac12+\beta`$. A good answer then costs about $`\frac{2}{\ln2}\beta`$, and a bad one earns about the same.

**Excess $`O(n/\log n)`$ (Section 8.2).** In the worst case, a length even slightly above a power of 2 can cost a full extra comparison. The target is therefore a length between $`(1-\varepsilon)2^k`$ and $`2^k-m_{\mathrm{orig}}`$ for some $`k`$, where $`\varepsilon`$ is the tolerance and $`m_{\mathrm{orig}}`$ is the original batch size, so that later insertions cannot push it over. On the path steering $`|I_A|`$ to such a length, the $`i`$-th tilt is $`(2^i-1.5^i)c`$, where $`c`$ is a small scale parameter. If the adversary first deviates at step $`i`$, the net saving is proportional to

```math
(2^i-1.5^i)-\sum_{j<i}(2^j-1.5^j)=1.5^i-1>0,
```

so every failure pays, and longer paths pay more. Success after $`\lg(1/\varepsilon)+O(1)`$ steps costs $`O(c/\varepsilon)`$.

Give each element a waste budget $`b=\Theta(1/\log m)`$ with a large enough constant (this is what makes a *small* multiple of $`\log m`$ comparisons suffice below), and set $`\varepsilon=0.1b`$ and $`c=b^2/10^4`$. A success fits inside the budget and passes the surplus to the partner. A failure raises both budgets by $`\Omega(b^2)`$. Then $`1/b`$ falls by at least a constant per comparison, so a small multiple of $`\log m`$ comparisons brings $`b`$ up to a constant, enough for ordinary insertion. So few comparisons produce only $`m^{1-\Omega(1)}`$ groups, hence that many unpaired elements, at $`O(1)`$ each.

**Excess $`n2^{-\Omega(\sqrt{\log n})}`$ (Section 8.4), summarized.** The same budgeting is applied to the algorithm of Section 4.3. Each round inserts zero or more elements and, whether or not it inserts any, is claimed to raise the budget per remaining element by a constant factor. Starting from $`b=2^{-\Theta(\sqrt{\log m})}`$, this takes $`O(\sqrt{\log m})`$ rounds.

The new difficulty is that the adversary could spoil the spread of the pinned points $`b`$. To prevent this, the algorithm handles all $`k`$ comparisons for the same approximate interval in sequence, and after each answer tilts the next comparison slightly toward the opposite answer. With tilt step $`s`$, if the surplus of one answer over the other ends at $`D`$, the net saving is about $`\frac{2}{\ln 2}\cdot\frac{s(D^2-k)}{2}`$. The loss is at most $`O(sk)=O(\log^{-2}(1/b))`$ per interval, while a large imbalance earns a large saving. The adversary must either allow the spread or pay for preventing it.

## Notes for careful readers

**Overall status.** I found no hidden conjecture in the arguments of Sections 3 (the $`o(n)`$ bound), 4.3, 4.4, 8.2 (budget version) or 8.4. I also found no step that I could show to be false. Sections 4.4 and 8.4 are nevertheless proof outlines, not fully quantified proofs, and this explainer does not verify them in full.

**Arguments I supplied**

- Section 3, Note 2: the paper uses the ratio $`1/(1-1/\sqrt2)`$ without showing that it is not a rational power of 2. The conjugation argument is mine. So is the history count behind "almost all elements" in Step 1.
- Section 4.4, stage 1: the sum giving $`O(m2^{-i})`$.
- Section 4.4, stage 2: the density of $`\varphi_A`$ and its uniform part of weight $`0.46`$.
- Section 4.4, stage 3: the $`3/4`$ calculation, the reason both $`\varphi`$ values become nearly uniform, and the count showing a net gain. The paper states the conclusions only.
- Section 4.4, stage 3, rough randomization of $`\varphi_B`$: the paper says only that it is possible with $`O(1)`$ expected comparisons. One way is to pair non-random elements with nearly equal intervals and, over a constant number of rounds, randomly choose between a halving and a Compare. This makes $`\varphi_B`$ perform a random walk on the circle whose steps include $`0`$ and an irrational shift, so it becomes uniform at any fixed resolution.
- Section 4.4: the passage from one batch to the whole list.
- Section 8.2: the identity giving $`1.5^i-1`$. Section 8.4: the estimate $`s(D^2-k)/2`$.

**Steps I could not fully verify**

- Section 4.4, stage 3 (page 9): the paper does not track jointly, over $`\Theta(\log m)`$ rounds, the errors in position, length and independence between elements, the tail of unusually short intervals, and the elements near the ends of $`S`$. Constant-factor loss per round is plausible for each, but no explicit invariant is stated.
- Section 4.4, stage 3: matching needs the actual numbers of elements in each cell to be close to their expectations. The cells are polynomially large, so concentration is expected, but the paper gives no argument and the elements are only approximately independent.
- Section 4.4, "Combination with the worst case" (page 9): the tail bound that holds for all $`\varepsilon'`$ simultaneously is only sketched. I did not check it, and the average-case theorem does not depend on it.
- Section 3, the $`O(n/\log n)`$ refinement (pages 5–6): the claim that the effective increase is a factor $`2-\Theta(1)`$ each time half the elements are removed is stated without derivation. I did not verify it. The stronger bound of Section 4.4 does not use it.
- Section 8.4 (page 26): I could not confirm from the text that savings from the two randomization steps, Compare and disentanglement always combine to raise *every* remaining element's budget by a constant factor. In particular, how savings are shared between elements in different intervals is not spelled out.

**Apparent slips**

- Section 3, Note 2 (page 5): "each application of step (3) to $`A`$" should refer to step (2), the call to Compare. Step (3) only removes elements.
- Section 8.4 (page 26, first line): "Compare with $`O(1)`$ success chance" should read $`\Omega(1)`$, since the argument needs a lower bound.
- Section 2 (page 4): the $`O(l^{-2})`$ waste of Compare must be read with $`l`$ as the shortest length actually reached. In expectation over a run started at length $`d`$, the waste is larger; Section 7.4 gives $`\Theta(d^{-1}\log d)`$. This is still small enough for the proofs above.
