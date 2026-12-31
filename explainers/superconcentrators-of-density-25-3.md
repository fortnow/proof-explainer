<!-- {"key": "arxiv-1405.7828", "title": "Superconcentrators of Density 25.3", "authors": "Vladimir Kolmogorov, Michal Rolínek", "summary": "The paper claims that N-superconcentrators with 25.3N + o(N) edges exist, by showing that the Alon–Capalbo recursive construction still works with a weaker expander if that expander also spreads small sets over many pairs of right vertices. The combinatorial reduction holds up, but the probabilistic estimate for pair expansion (Lemma 15) appears to use a wrong binomial coefficient, and with the corrected one the argument does not reach the stated constants.", "paper_url": "https://arxiv.org/abs/1405.7828v2", "date": "2026-12-31", "model": "claude-opus-5-6"} -->
# Superconcentrators of Density 25.3

Vladimir Kolmogorov, Michal Rolínek

*An AI-written explainer of [the paper](https://arxiv.org/abs/1405.7828v2). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is claimed, and what holds up

An $`N`$-superconcentrator is a directed acyclic graph with $`N`$ inputs and $`N`$ outputs such that, for every set $`S`$ of inputs and every set $`T`$ of outputs with $`|S|=|T|`$, there are $`|S|`$ node-disjoint paths from $`S`$ to $`T`$, in some order. Its density is the number of edges divided by $`N`$. Superconcentrators are used in resolution lower bounds and in building graphs that are hard to pebble, and in both uses the density enters the final constants. The paper cites 28 (Schöning) and 27.4136 (Yuan and Kan) as the previous best asymptotic densities.

> **Main claim.** There are $`N`$-superconcentrators of density $`25.3+o(1)`$.

The proof has two halves. Theorem 5 is deterministic: if a bipartite graph $`E_N`$ has certain expansion properties, a recursive construction using it gives a superconcentrator. Theorem 6 is probabilistic: a random graph of average degree $`5.325`$ has those properties.

I could follow Theorem 5 completely, and its proof is given in full below. In Theorem 6, the ordinary expansion part has a sound structure. The pair-expansion part rests on Lemma 15, which appears to contain an error that matters for the constants. So the proof as written does not, as far as I can see, establish 25.3. The details are in the section on pair expansion.

## The construction

This is the construction of Alon and Capalbo (Section 2). Let $`E_N`$ be a bipartite graph with $`N`$ left vertices, $`N`$ right vertices and average degree $`d`$. Build $`\Gamma_N`$ as follows.

- The inputs are $`X`$ and the outputs are $`Y`$. There are two middle layers, $`X'=\{x'_1,\dots,x'_N\}`$ and $`Y'=\{y'_1,\dots,y'_N\}`$.
- A copy of $`E_N`$ goes from $`X`$ to $`X'`$, and a reversed copy goes from $`Y'`$ to $`Y`$.
- For each $`i\le N/2`$, add the four edges $`(x'_{i+N/2},y'_i)`$, $`(x'_i,y'_{i+N/2})`$, $`(x'_{i+N/2},x'_i)`$ and $`(y'_i,y'_{i+N/2})`$.
- A copy of $`\Gamma_{N/2}`$ connects the top half of $`X'`$ (indices $`i\le N/2`$) to the top half of $`Y'`$.

The edge count satisfies $`f(N)=(2d+2)N+f(N/2)`$, so $`f(N)=4(d+1)N+\text{const}`$. Degree $`6`$ gives density $`28`$, and degree $`5.325`$ gives $`25.3`$. Everything depends on how small $`d`$ can be.

Call $`\{i,i+N/2\}`$ a pair of indices. Pairs matter because only the top vertex of each pair is an input of $`\Gamma_{N/2}`$.

## The obvious approach and where it stops

Alon and Capalbo ask that every left set of size $`\alpha N`$ have at least $`e(\alpha)N`$ neighbours, where $`e`$ is piecewise linear through $`(0,0),(\tfrac14,\tfrac12),(\tfrac12,\tfrac34),(1,1)`$ (Theorem 4). The natural plan is to take a random graph of the smallest degree with this property. A union bound shows that $`d`$ random permutations suffice at $`\alpha`$ when
```math
d>\frac{H(\alpha)+H(e(\alpha))}{H(\alpha)-e(\alpha)\,H\!\left(\alpha/e(\alpha)\right)},
```
where $`H`$ is the entropy function with natural logarithms. At both corners, $`(\tfrac14,\tfrac12)`$ and $`(\tfrac12,\tfrac34)`$, the right side is about $`5.82`$. So the method needs degree nearly 6, and the corners are the bottleneck.

The requirement $`e(\alpha)=2\alpha`$ for small $`\alpha`$ has a specific purpose. At one point the proof merges the two vertices of each pair, which can halve a neighbourhood, and it still needs $`\alpha N`$ neighbours afterwards. Doubling guarantees this, but it is more than is needed.

## The idea

Ask directly for what the merging step uses: every small left set $`U`$ should touch at least $`|U|`$ different *pairs*. This is pair expansion. It is weaker than doubling and cheaper for a random graph. At $`\alpha=\tfrac14`$ the corresponding union bound needs only $`d>4.21`$ or so. Once small sets are handled this way, the ordinary expansion curve $`e`$ can be lowered at its corners. For larger sets, the lost expansion is made up by the *overlap* between the index sets reached from $`S`$ and from $`T`$, since pairs containing an overlap index never need to be merged.

> **Theorem 5.** Let $`C_1,\dots,C_6\in(0,1)`$ satisfy
> $`C_1<C_3<C_5`$ (2.1), $`C_2+C_4\ge 1`$ (2.2), $`C_1+C_2+C_3\le 1`$ (2.3), and
> ```math
> \frac{C_2}{C_1}>\frac{C_4-C_2}{C_3-C_1}>\frac{C_6-C_4}{C_5-C_3}=1>\frac{1-C_6}{1-C_5}. \tag{2.4}
> ```
> Let $`e`$ be piecewise linear through $`(0,0),(C_1,C_2),(C_3,C_4),(C_5,C_6),(1,1)`$. Suppose that
> (a) every left set of size $`\alpha N`$ in $`E_N`$ has at least $`e(\alpha)N`$ neighbours, for all $`\alpha\in[0,1]`$; and
> (b) every left set of size $`k\le C_3N`$ is adjacent to at least $`k`$ pairs $`\{y_i,y_{i+N/2}\}`$.
> Then $`\Gamma_N`$ is an $`N`$-superconcentrator.

Condition (2.4) says that $`e`$ is concave, with slope above 1 before $`C_3`$, exactly 1 on $`[C_3,C_5]`$, and below 1 after $`C_5`$.

## Step 1: reduce to choosing two matchings

**Purpose.** Replace "find disjoint paths" by a local condition on each pair. This is Lemma 8, which the paper cites from Alon and Capalbo; the argument here is supplied.

> **Lemma 8.** Suppose that for all $`S,T`$ with $`|S|=|T|`$ there are matchings $`M^*_S`$ from $`X`$ to $`X'`$ and $`M^*_T`$ from $`Y'`$ to $`Y`$, each with $`|S|`$ edges, saturating $`S`$ and $`T`$ respectively, such that whenever one matching covers both middle vertices of a pair, the other covers at least one middle vertex of the same pair. Then $`\Gamma_N`$ is a superconcentrator.

Use induction, assuming $`\Gamma_{N/2}`$ is a superconcentrator. Fix a pair $`i`$. Let $`a`$ be the number of its $`X'`$-vertices covered by $`M^*_S`$, and $`b`$ the number of its $`Y'`$-vertices covered by $`M^*_T`$.

- If $`a\le1`$ and $`b\le1`$, a covered $`X'`$-vertex enters $`\Gamma_{N/2}`$ at $`x'_i`$, first using $`(x'_{i+N/2},x'_i)`$ if it is the bottom one. A covered $`Y'`$-vertex is reached from the output $`y'_i`$, using $`(y'_i,y'_{i+N/2})`$ if needed.
- If $`a=b=2`$, use the two crossing edges.
- If $`a=2`$ and $`b=1`$, let $`x'_i`$ enter $`\Gamma_{N/2}`$. Send $`x'_{i+N/2}`$ to $`y'_i`$, and on to $`y'_{i+N/2}`$ if that is the covered vertex. The case $`a=1`$, $`b=2`$ is symmetric.

The only impossible cases are $`(2,0)`$ and $`(0,2)`$, which the hypothesis excludes. Each path that avoids $`\Gamma_{N/2}`$ uses one element of $`S`$ and one of $`T`$, so equally many inputs and outputs of $`\Gamma_{N/2}`$ are requested, and induction connects them.

It remains to build the matchings for fixed $`S,T`$ with $`|S|=|T|=\alpha N`$.

## Step 2: find a large overlap

**Purpose.** Find many indices $`i`$ such that $`x'_i`$ can be matched into $`S`$ and $`y'_i`$ into $`T`$ simultaneously. Pairs containing such an index are safe for Lemma 8.

Define $`o`$ on $`[C_3,1]`$ as piecewise linear through $`(C_3,C_3-C_1),(C_5,C_5-C_1),(1,1)`$.

> **Lemma 10.** There are an index set $`I`$, a matching $`M^1_S`$ between a subset of $`S`$ and $`X'_I=\{x'_i:i\in I\}`$, and a matching $`M^1_T`$ between a subset of $`T`$ and $`Y'_I`$, each covering its middle set exactly. If $`\alpha\ge C_3`$, then $`|I|\ge o(\alpha)N`$.

If $`\alpha<C_3`$, take $`I=\emptyset`$ and empty matchings.

Let $`\alpha\ge C_3`$. Replace everything between $`X'`$ and $`Y'`$ by the edges $`(x'_i,y'_i)`$. Disjoint $`S`$–$`T`$ paths in this graph are exactly choices of $`I`$ with the two matchings. By Menger's theorem it suffices to show that every vertex set $`K`$ separating $`S`$ from $`T`$ has at least $`o(\alpha)N`$ vertices. (The paper calls the cut $`C`$; I rename it to avoid a clash with the constants.)

Let $`K`$ contain $`aN,bN,cN,dN`$ vertices of $`S,X',Y',T`$ respectively. If $`a+d>o(\alpha)`$ we are done. Otherwise, by hypothesis (a), $`S\setminus K`$ reaches at least $`e(\alpha-a)N`$ indices and $`T\setminus K`$ at least $`e(\alpha-d)N`$. At least $`(e(\alpha-a)+e(\alpha-d)-1)N`$ indices are reached from both sides, and each needs a cut vertex in $`X'`$ or $`Y'`$. Hence
```math
a+b+c+d\;\ge\; g(a)+g(d)-1,\qquad g(t)=e(\alpha-t)+t. \tag{3.1}
```

*Minimizing the right side.* Since $`e`$ is concave, so is $`g`$. A sum of concave functions on the triangle $`a,d\ge0`$, $`a+d\le o(\alpha)`$ is minimized at a corner. The corner values are $`2g(0)-1`$ and $`g(0)+g(o(\alpha))-1`$, so we compare $`g(o(\alpha))`$ with $`g(0)`$. The claim is $`g(o(\alpha))\le g(0)`$, that is,
```math
e(\alpha)-\alpha\;\ge\; e(\beta)-\beta,\qquad \beta=\alpha-o(\alpha).
```
For $`\alpha\le C_5`$ this holds because $`e`$ has slope at least 1 up to $`C_5`$. On $`[C_5,1]`$, $`\beta`$ runs linearly from $`C_1`$ to $`0`$, so both sides are linear in $`\alpha`$. The inequality holds at $`C_5`$ by the previous case, and at $`1`$ both sides are $`0`$.

*Finishing.* The minimum is therefore $`e(\alpha)+e(\alpha-o(\alpha))+o(\alpha)-1`$, and we need $`e(\alpha)+e(\alpha-o(\alpha))\ge1`$.

- On $`[C_3,C_5]`$ we have $`\alpha-o(\alpha)=C_1`$, so the sum is at least $`e(C_3)+e(C_1)=C_4+C_2\ge1`$. This is the use of (2.2).
- On $`[C_5,1]`$ the sum is linear in $`\alpha`$. It is at least 1 at $`C_5`$ by the previous case, and equals $`1+0`$ at $`\alpha=1`$.

## Step 3: match all of $`S`$ while avoiding unsafe pairs

**Purpose.** Saturate $`S`$ without using both vertices of any pair that has no overlap index.

Merge $`x'_i`$ with $`x'_{i+N/2}`$ whenever neither $`i`$ nor $`i+N/2`$ lies in $`I`$, and do the same in $`Y'`$.

> **Lemma 11.** In the merged graph there is a matching $`M^2_S`$ saturating $`S`$, and likewise $`M^2_T`$ saturating $`T`$.

By Hall's theorem, it suffices that every $`S_0\subseteq S`$ with $`|S_0|=\sigma N`$ has at least $`\sigma N`$ neighbours after merging. (The paper writes $`\gamma`$ for $`\sigma`$.)

**Small sets, $`\sigma\le C_3`$.** By hypothesis (b), $`S_0`$ touches at least $`|S_0|`$ pairs. Different pairs stay different after merging, so Hall's condition holds. This is the only use of pair expansion.

**The whole set, $`\sigma=\alpha\ge C_3`$.** The neighbourhood of $`S`$ has at least $`e(\alpha)N`$ vertices and contains the unmerged set $`X'_I`$. The remaining neighbours shrink by at most a factor of 2. So at least $`\tfrac12(e(\alpha)+o(\alpha))N`$ neighbours survive, and we need
```math
e(\alpha)+o(\alpha)\ge 2\alpha .
```
Both sides are linear between breakpoints, so check three points. At $`C_3`$ the condition is $`C_4\ge C_1+C_3`$, which follows from $`C_4\ge1-C_2\ge C_1+C_3`$ by (2.2) and (2.3). At $`C_5`$ it is $`C_6-C_5\ge C_1`$, which is the same inequality because $`C_6-C_5=C_4-C_3`$ by the slope-1 condition. At $`1`$ it is an equality.

**Intermediate sets, $`C_3\le\sigma<\alpha`$.** At most $`(\alpha-\sigma)N`$ vertices of $`S`$ lie outside $`S_0`$, so $`M^1_S`$ still matches at least $`(o(\alpha)-\alpha+\sigma)N`$ vertices of $`S_0`$ into $`X'_I`$. The same count gives at least $`\tfrac12\bigl(e(\sigma)+o(\alpha)-\alpha+\sigma\bigr)N`$ neighbours after merging. This is at least $`\sigma N`$ exactly when $`e(\sigma)-\sigma\ge\alpha-o(\alpha)`$. Since $`e`$ has slope at most 1 beyond $`C_3`$, we have $`e(\sigma)-\sigma\ge e(\alpha)-\alpha`$, and $`e(\alpha)-\alpha\ge\alpha-o(\alpha)`$ is the inequality just proved.

This shows why the middle slope is exactly 1. Step 2 uses slope at least 1 up to $`C_5`$, and Step 3 uses slope at most 1 from $`C_3`$ on.

## Step 4: combine the matchings

**Purpose.** Get one matching that saturates $`S`$ *and* covers $`X'_I`$. The paper cites Alon and Capalbo for this; here is an argument.

In the merged graph, consider $`M^1_S\cup M^2_S`$. Its components are alternating paths and cycles. In each component keep the $`M^2_S`$ edges, unless the component contains a vertex of $`X'_I`$ missed by $`M^2_S`$; in that case keep the $`M^1_S`$ edges. In the exceptional case the missed vertex is an end of a path starting with an $`M^1_S`$ edge. Every vertex of $`S`$ has an $`M^2_S`$ edge, so the path cannot stop in $`S`$. It ends at a middle vertex not covered by $`M^1_S`$, hence outside $`X'_I`$. Keeping the $`M^1_S`$ edges therefore covers every $`S`$-vertex and every $`X'_I`$-vertex of that path.

The result $`M^*_S`$ saturates $`S`$ and $`X'_I`$; build $`M^*_T`$ the same way. If $`M^*_S`$ covers both vertices of a pair, that pair was not merged, so one of its indices is in $`I`$, and $`M^*_T`$ covers the corresponding $`Y'`$-vertex. The same holds with the roles swapped. This is the hypothesis of Lemma 8, and Theorem 5 is proved.

## The random graph

> **Theorem 6 (as claimed).** For large $`N`$ there is a graph $`E_N`$ of average degree $`5.325`$ satisfying the hypotheses of Theorem 5 with $`C_1=0.2301`$, $`C_3=0.3322`$, $`C_2=C_5=0.4377`$, $`C_4=0.5623`$, $`C_6=0.6678`$.

These constants satisfy (2.1)–(2.4), with equality in (2.2) and (2.3). The graph $`G(N,d,\delta)`$ is the union of $`d=5`$ random permutations and the edges $`(l_i,r_i)`$ for $`i\le\delta N`$, with $`\delta=0.325`$.

### Ordinary expansion

If a left set $`U`$ of size $`k`$ has fewer than $`m`$ neighbours, they all lie in some right set $`V`$ of size $`m-1`$. One permutation sends $`U`$ into $`V`$ with probability $`\binom{m-1}{k}/\binom Nk`$. The extra edges are fixed, but summing over all $`V`$ is the same as averaging over a random $`V`$. If $`U`$ contains $`i`$ of the vertices $`l_1,\dots,l_{\lfloor\delta N\rfloor}`$, the $`i`$ extra endpoints lie in a random $`V`$ with probability $`\binom{m-1}{i}/\binom Ni`$. The union bound (Lemma 18) gives failure probability at most
```math
\binom{N}{m-1}\left(\frac{\binom{m-1}{k}}{\binom Nk}\right)^{\!d}\,\sum_i \binom{\lfloor\delta N\rfloor}{i}\binom{N-\lfloor\delta N\rfloor}{k-i}\frac{\binom{m-1}{i}}{\binom Ni}.
```

The sum is awkward, so the paper measures the extra edges in units of a permutation. It finds a number $`c_\alpha`$ such that the sum is exponentially smaller than $`\binom Nk\bigl(\binom{m-1}{k}/\binom Nk\bigr)^{c_\alpha}`$. In entropy form this is inequality (6.3), required for every $`y=i/N`$. The extra edges are then worth $`c_\alpha`$ of a permutation, and the failure probability is exponentially small if
```math
d+c_\alpha>\frac{H(\alpha)+H(e(\alpha))}{H(\alpha)-e(\alpha)H(\alpha/e(\alpha))}. \tag{6.2}
```
Both inequalities are strict on compact ranges, so Stirling errors are absorbed uniformly (Proposition 19).

The paper takes $`c_\alpha=0.18`$ on $`[0.21,0.48]`$ and $`0`$ elsewhere. By hand, I get right sides of about $`5.177`$ at $`C_1`$ and $`5.175`$ at $`C_3`$ and $`C_5`$, all just below $`5.18`$, and about $`4.995`$ and $`4.94`$ at the ends $`0.21`$ and $`0.48`$, below $`5`$. Inequality (6.3) for these constants is Lemma 26, a computer check on a fine grid that replaces $`H`$ by chords and tangents.

Near $`\alpha=0`$ and $`\alpha=1`$ Stirling estimates are not enough. Propositions 20 and 22 use elementary binomial bounds there, requiring $`d>2+e'(0)\approx3.90`$ and $`d>1+2/e'(1)\approx4.39`$. I summarize these rather than reproduce them.

### Pair expansion, and the problem

The same plan is applied to pairs. If $`U`$ touches fewer than $`m`$ pairs, its neighbours lie in a union $`V`$ of $`m-1`$ of the $`N/2`$ pairs. One permutation sends $`U`$ into $`V`$ with probability $`\binom{2m-2}{k}/\binom Nk`$. For $`\alpha\le0.3`$ the five permutations suffice (Proposition 16): the relevant function is convex, so only the endpoint matters, and there the requirement is about $`4.86<5`$.

For $`\alpha`$ between $`0.3`$ and $`C_3=0.3322`$ the extra edges are needed. Since $`\delta<\tfrac12`$, the $`i`$ extra edges leaving $`U`$ go to $`i`$ *different* pairs. Lemma 15 gives the probability that a random $`V`$ contains them all as $`\binom{m-1}{i}/\binom{N}{i}`$. But $`V`$ consists of $`m-1`$ pairs chosen from $`N/2`$, so the probability is
```math
\binom{m-1}{i}\Big/\binom{N/2}{i}.
```
For one extra edge this is $`(m-1)/(N/2)`$, whereas the paper's formula gives half of that. The paper's quantity is too small, so it is not an upper bound.

In entropy form, the term $`H(y)`$ on the left of (4.5) and (5.3) should be $`\tfrac12H(2y)`$, which is smaller. This changes the outcome. Take $`\alpha=0.3322`$, $`y=0.1`$ and the paper's $`p_\alpha=0.45`$ (the analogue of $`c_\alpha`$). The right side of (4.5) is about $`0.838`$. The left side is about $`0.882`$ as printed, but about $`0.807`$ after the correction, so the corrected inequality fails.

Changing $`p_\alpha`$ does not help. The term $`i=0.1N`$ of the corrected union bound at $`\alpha=0.3322`$ has exponent
```math
\tfrac12H(2\alpha)+\delta H\!\left(\tfrac y\delta\right)+(1-\delta)H\!\left(\tfrac{\alpha-y}{1-\delta}\right)+\alpha H\!\left(\tfrac y\alpha\right)-\tfrac12H(2y)-5\bigl(H(\alpha)-2\alpha\ln2\bigr)\approx+0.031 .
```
The bound is exponentially large there, so it says nothing about sets of size close to $`C_3N`$. Lemma 25, the computer check, verifies the printed inequality and not the corrected one.

This does not show that the random graph lacks pair expansion, nor that density 25.3 is unattainable. It shows that this argument does not prove hypothesis (b) of Theorem 5 up to $`C_3=0.3322`$ at degree $`5.325`$. Theorem 5 is unaffected, so other constants or a larger $`\delta`$ could be tried with the corrected formula. I have not determined what density that would give.

## Notes for careful readers

**Main issue**

- **Lemma 15 (pages 15–16), and through it (4.5), (5.3), Proposition 17, Lemma 25 and part (b) of Theorem 6.** The denominator $`\binom Ni`$ should be $`\binom{N/2}{i}`$, and correspondingly $`H(y)`$ should be $`\tfrac12H(2y)`$. With this correction the union bound fails near $`\alpha=0.3322`$ for $`d=5`$, $`\delta=0.325`$. The numbers above are hand calculations. I see no fix that keeps the stated constants.

**Arguments supplied here**

- **Lemma 8 (page 8) and the combination of matchings (page 11).** The paper cites both from Alon and Capalbo. The proofs above are mine and may differ from theirs.
- **Minimum of (3.1) (pages 9–10).** The paper says the location of the minimum follows from the decreasing slopes. For $`\alpha>C_5`$ this needs the extra comparison given in Step 2.
- **Which $`N`$ are covered.** Theorem 5 assumes a suitable $`E_N`$ for every $`N`$, while Theorem 6 gives one only for large $`N`$, and the halving needs even sizes. The recursion should stop at a large constant size with any fixed superconcentrator whose inputs are sources and outputs are sinks. Other values of $`N`$ can be handled by rounding up slightly and ignoring surplus inputs and outputs.

**Not verified**

- **Lemmas 25 and 26 (Appendix B).** I did not run or inspect the program.
- **Inequality (4.6) (page 14).** The paper says it can be checked directly. I evaluated it only at the points listed above and at one interior point of each of $`[C_1,C_3]`$ and $`[C_3,C_5]`$, not over the whole range.

**Apparent slips**

- **Appendix B, extreme points (pages 34 and 36).** When $`y^j_{min}<x^i_{min}<y^j_{max}`$, the region $`y\le x`$ also has the vertex $`(x^i_{min},x^i_{min})`$, which is not in the list of checked points. It should be added. The printed inequalities have large slack at the two such points I tried ($`x=y=0.3`$ in Lemma 25 and $`x=y=0.21`$ in Lemma 26), so I expect no harm.
- **(4.4) in Proposition 13 (page 13).** $`\beta`$ is undefined, and with $`\beta=2\gamma`$ a factor $`\tfrac12`$ is missing. The condition should be (5.2). Also, "$`c_\alpha=0`$" after (4.5) should be "$`p_\alpha=0`$".
- **Proof of Theorem 6 (page 14).** Part (b) should refer to Proposition 13, not Proposition 16.
- **Lemma 8(b) (page 8).** The vertices $`y_i,y_{i+N/2},x_i,x_{i+N/2}`$ in the conclusions should be primed.
- **Lemma 18 (page 20).** "Neighboring pairs" should be "neighbours".
- **Proposition 19 (pages 22–24).** In the bound on $`c_1`$, the bracket multiplied by $`d`$ has the wrong sign. The sum defining $`R`$ should run to $`k`$. The "strengthened (6.2)" should be (6.3). The last display omits the factor $`\binom{N}{\lceil e(\alpha)N\rceil-1}`$. The final sentence should say that $`d+c_\alpha`$ plays the role of $`d`$.
- **Proposition 22 (page 27).** The first equality drops the factor $`N`$. The step raising an exponent from $`ck'+1`$ to $`ck'+k'`$ while absorbing $`N`$ needs $`k'\ge2`$. For $`k'=1`$ the term in (6.7) is exactly $`N^{2-d}`$, which is small enough.
- **Lemma 26 (page 35).** The inequality sign in (B.4) is reversed. The interval $`I_2`$ uses $`e(x^i_{min})`$ where $`e(x^i_{max})`$ is meant; this only enlarges the interval, so it is harmless.
- **Appendix A (page 30), not used in the main proof.** The formula for $`p_k`$ should be $`\bigl(\binom k\ell/\binom n\ell\bigr)^d`$, and the sum in (A.2) should run to $`r`$.
