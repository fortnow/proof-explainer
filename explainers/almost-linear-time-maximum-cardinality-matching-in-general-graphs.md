<!-- {"key": "upload-3cce6ec72eca", "title": "Almost-Linear-Time Maximum-Cardinality Matching in General Graphs", "authors": "OpenAI", "summary": "The paper proves that a maximum-cardinality matching in a simple graph with n vertices and m edges can be found by one randomized algorithm in (n+m)^{1+o(1)} time on every computation path, with success probability at least 2/3. The main idea is to store the current matching as odd blocks assigned to outside vertices, so that progress and repairs become bipartite flow problems. A hierarchy of allocations with spare capacity keeps the repairs cheap, and randomness is confined to three verified or capped searches that can cause a wrong \"no\" but never extra time.", "paper_url": "", "date": "2026-12-28", "model": "claude-opus-5-6"} -->
# Almost-Linear-Time Maximum-Cardinality Matching in General Graphs

OpenAI

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

A matching is a set of edges with no shared endpoints, and $`\nu(G)`$ is the largest size of a matching in $`G`$.

> **Theorem 1.1.** There are one randomized word-RAM algorithm, a constant $`C\ge 1`$, and a nonincreasing function $`\eta(q)\to 0`$ such that, on every simple graph $`G`$ with $`n`$ vertices, $`m`$ edges and $`p=n+m`$, the algorithm halts within $`C p^{1+\eta(p)}`$ instructions on every computation path. With probability at least $`2/3`$ it outputs an explicit matching of size $`\nu(G)`$.

The time bound is not an expected bound and does not hold merely with high probability. It holds for every outcome of the coin flips. Randomness affects only whether the answer is right.

For comparison, the classical Micali–Vazirani bound is $`O(m\sqrt n)`$. Almost-linear time was already known for bipartite graphs, through almost-linear maximum flow (cited in Section 1.2). The paper also derives an algorithm for prescribed-degree subgraphs (Corollary 10.1), which this explainer does not cover.

## Where the obvious approach breaks, and the idea

Bipartite matching is a flow problem. In a general graph, flow-like relaxations fail on odd sets: a triangle admits value $`1/2`$ on every edge, although its largest matching has one edge. Edmonds' remedy is to contract odd blocks ("blossoms"). Blocks change as the matching grows, however, and rescanning them after each change is too slow.

The idea is as follows. Keep the matching as a family of disjoint odd blocks, called *bins*, together with some outside single vertices, called *rows*, each matched into its own bin. The relation between rows and bins is bipartite, so flow methods apply to it. Require more than a valid assignment of rows to bins: require *spare capacity* proportional to bin size, certified by a fractional allocation called a ledger. Spare capacity makes local random searches succeed quickly. Keep about $`a`$ such ledgers with slightly different requirements. A coarse ledger that has been allowed to deteriorate a little then pays for rebuilding a finer one locally.

## The rules for randomness

Coins are used in only three places:

1. a search that decides what to do with an edge joining two bins (Lemma 3.7);
2. the construction of padded covers of a graph (Lemma 7.2);
3. the construction of a sparse routing subgraph (Lemma 6.1).

Everything else, including the flow subroutine, is deterministic. Each use follows the same contract.

- **Outputs are certified.** A returned object is either checked before use or comes with a proof that it is valid. Bad luck shows up only as "no object found".
- **Attempts are capped.** When the retries run out, the current perfect-matching test answers "no". That answer may be wrong. This is a *detected failure*.
- **Work is bounded on every path**, including rejected attempts.
- **Fresh coins are used every time.** Failure bounds hold conditionally on all earlier history, so later inputs may depend on earlier random outputs, and conditional failure probabilities may be added.

A separate event, *suspension*, occurs when a deterministic size check fails. A suspended computation gives no answer at all, so it is never a wrong answer.

## Reduction to perfect matching in degree three

**Purpose:** replace the optimization problem by a yes/no search on a very restricted graph. (Lemmas 9.1–9.3)

To ask whether $`G`$ has a matching of size $`k`$, one could add $`n-2k`$ new vertices adjacent to everything and ask for a perfect matching. That may add quadratically many edges. The paper routes the $`n-2k`$ uncovered vertices to the new vertices through a permutation network of size $`O(n\log n)`$. Each network position is split into two vertices joined by an "idle" edge. Counting externally matched endpoints shows that exactly $`n-2k`$ original vertices enter the network, so the other $`2k`$ are matched by original edges.

A vertex of degree $`r`$ is then replaced by a path on $`2r-1`$ vertices, with its $`r`$ edges attached at the odd positions. The $`r-1`$ even positions must be matched inside the path, which leaves exactly one odd position for an outside edge. The result has maximum degree three and size $`O(m+n\log n)`$.

Binary search over $`k`$ finishes the reduction. Every "yes" comes with a checked matching, so the only possible error is a false "no".

From here on, the graph has maximum degree three and $`N\le S`$ vertices, where $`S=2^s`$. Fix an integer $`a\ge 1000`$ and a reliability parameter $`\sigma`$, and put $`C=a+1`$. The target is time $`S^{1+O(1/a)+o_a(1)}`$ (Theorem 4.7).

## The state: bins, rows and ledgers

**Purpose:** represent the matching so that changing it is a bipartite question. (Section 3.1)

A **bin** $`d`$ is an odd vertex set which, after any one of its vertices is removed, can be perfectly matched internally. Its weight is $`w_d=(|d|+1)/2`$. A **row** is a single vertex outside the bins. An injection assigns each row, along a graph edge, to a distinct bin. An assigned bin exposes the vertex its row is matched to; an unassigned ("free") bin has one unmatched vertex. All other vertices lie in a set $`U`$ of matched pairs, except for a few unmatched vertices set aside as **blockers**.

For a set $`X`$ of bins, let $`A(X)`$ be the rows all of whose neighbouring bins lie in $`X`$, and let $`h(X)=|X|-|A(X)|`$.

The algorithm works in phases. A phase that starts with deficit $`K=N/2-|M|`$ aims for $`g_*=\max\{1,\lfloor K/(100C)\rfloor\}`$ gains, and sets $`L=\lceil 10000CN/K\rceil`$. These choices give $`Lg_*=O_a(N)`$.

A **ledger** $`j\in\{0,\dots,a\}`$ lets every row distribute $`L`$ units among its adjacent bins. The residual of a bin is $`y_d=L-\text{load}_d`$. With a debt $`p_d\ge 0`$, the ledger must satisfy
```math
y_d+p_d\ \ge\ c_j w_d,\qquad c_j=C-j .
```
The top ledger $`j=0`$ has the strictest floor. The bottom ledger $`j=a`$ has floor $`c_a=1`$, and it has zero debt whenever the state is *settled*, meaning ready for the next main action.

> **Lemma 3.2.** In a settled state, $`L\,h(X)\ge w(X)>0`$ for every nonempty set $`X`$ of bins.

*Proof.* Rows in $`A(X)`$ put all $`L`$ units inside $`X`$, so the bottom residual satisfies $`y(X)\le L|X|-L|A(X)|=Lh(X)`$. Zero debt gives $`y(X)\ge w(X)`$. ∎

Thus $`h(X)\ge 1`$ always, and any *tight* set, one with $`h(X)=1`$, has weight at most $`L`$.

**Example.** Let $`i`$ be an unmatched vertex adjacent to $`v`$, and let $`v`$ be matched to $`u`$. Make $`v`$ a row and $`\{u\}`$ a bin; this operation is called *expansion*. Suppose there is also an edge $`iu`$. If $`v`$ touches only the bins $`\{i\},\{u\}`$, then $`h(\{i,u\})=2-1=1`$. The set is tight, and contracting $`i,u,v`$ gives the triangle blossom. If $`v`$ also touches a free bin $`\{k\}`$, reassign $`v`$ to $`k`$. Now $`i`$ and $`u`$ are both free and can be matched to each other, which gains one edge. This dichotomy holds in general.

## An edge between two bins: the first use of probability

**Purpose:** when a graph edge joins bins $`i,j`$, either increase the matching or contract, at a cost proportional to what is achieved.

> **Lemma 3.6.** In a settled state, either the row assignment can be rearranged to leave both $`i`$ and $`j`$ free, or there is a unique minimal tight set $`X\supseteq\{i,j\}`$, and $`X`$ together with its rows $`A(X)`$ forms a valid new bin.

*Why.* By Hall's theorem, an assignment avoiding $`i,j`$ exists exactly when $`h(Z)\ge|Z\cap\{i,j\}|`$ for all $`Z`$. Since $`h\ge1`$ on nonempty sets, this fails only if some tight set contains both. The function $`h`$ is submodular, so intersections of tight sets containing $`i,j`$ are tight, which gives a unique minimal one. Further applications of Hall's theorem inside $`X`$ show that any vertex can be left exposed.

In the first case the exposed endpoints are matched along the edge, a **gain**. In the second, $`X`$ is **contracted**. It remains to find out quickly which case holds.

**Finding a small tight set.** Build a directed graph in which each bin is an arc $`d_{\text{in}}\to d_{\text{out}}`$ of capacity 1. All other arcs have capacity 2: from a source to $`i`$ and $`j`$, from a free bin to a sink, and from an assigned bin to all neighbours of its row. If $`X`$ is the minimal tight set, its $`|X|-1`$ captive rows are assigned to all bins of $`X`$ but one, say $`t`$. The source, all inputs of $`X`$, and all outputs except $`t`$'s form a set of at most $`2|X|`$ vertices with only one arc leaving it, of capacity 1.

A trial with budget $`v_0`$ explores from the source until it has seen $`v_0`$ vertices or the sink. It pushes one unit along the search path to the sink if found, and otherwise to a *uniformly random visited vertex*. It then explores the residual graph. Suppose $`v_0\ge4|X|`$. At most half of the visited vertices lie inside the small cut, so with probability at least $`1/2`$ the unit ends outside. It then saturates the only exit, and the residual search is trapped inside at most $`2|X|`$ vertices and exhausts.

The converse is deterministic: any exhausted residual search that misses the sink certifies a tight set (page 17). Budgets double. A witness found much later than its size warrants triggers an abort, which requires that every trial at the right budget failed. A contraction that goes through therefore costs $`O(|X|\,\mathrm{polylog}\,S)`$ on every path.

**Freeing two bins.** If no tight set is found, use a random walk on assigned bins. From a bin, look at its assigned row and move to a neighbouring bin with probability (bottom allocation)$`/L`$. Free bins absorb. Let $`P_m`$ be the transition matrix on assigned bins. Column $`d`$ of $`P_m`$ sums to at most $`\text{load}_d/L\le 1-w_d/L`$, by the bottom ledger. Hence the probability of surviving $`\ell`$ steps is at most
```math
N(1-1/L)^{\ell}\le N e^{-\ell/L},
```
which is tiny for $`\ell=16L(1+s)`$. This is where strict surplus pays off: spare capacity forces absorption.

A successful walk from $`i`$ to a free bin, with loops erased, is an alternating path. Shifting each row on it one bin forward frees $`i`$.

Now $`j`$ must be freed without using $`i`$ again. Explore from $`j`$, avoiding $`i`$. If a free bin appears, use it. If the exploration gets stuck on a set $`T`$, then $`T\cup\{i\}`$ has deficiency at most 1, so the pair was not freeable. Otherwise $`8L`$ distinct assigned bins are reached. Pick one uniformly and start a walk there. Let $`H_d`$ be the probability that a walk from $`d`$ ever hits $`i`$. Then $`H=P_mH+p_i`$, where $`p_i`$ is the vector of one-step probabilities into $`i`$, and the column bound gives
```math
\sum_d w_dH_d\ \le\ L\,\mathbf 1^{\mathsf T}(I-P_m)H\ =\ L\,\mathbf 1^{\mathsf T}p_i\ \le\ L .
```
Since $`w_d\ge1`$, the average of $`H_d`$ over $`8L`$ distinct bins is at most $`1/8`$. The walk therefore reaches another free bin with probability at least $`7/8`$ minus a tiny term. Averaging over the random start is essential, because an individual start may be bad.

Each step is repeated $`1000(\sigma+s+1)`$ times. This gives Lemma 3.7: the conditional probability of a premature "no" is at most $`2^{-\sigma}S^{-60}`$.

## Why progress is always possible

**Purpose:** show that if a perfect matching exists, the algorithm never gets stuck. This is the only place where the existence of a perfect matching is used.

If no edge joins two bins, the algorithm may expand along an edge from a bin to $`U`$, but only if the bin's top slack $`s_d=y^0_d+p^0_d-Cw_d`$ is about $`4C`$ or more. If no such expansion is available, it moves the top ledger to increase
```math
\Phi=\sum_e\log x_e+\sum_d\log s_d
```
over top allocations $`x_e`$ and slacks $`s_d`$. Moves preserve row sums and column equations, so they are circulations in an auxiliary graph. A subroutine, the *priced-step engine* (Lemma 5.1), either makes a step that raises $`\Phi`$ by $`\Omega(q^2)`$, where $`q\approx S^{-100/a}`$, or reports LOW. Unless it reports failure or suspends, it may not report LOW when some circulation direction $`d`$ has $`\sum_e d_e/f_e\ge\frac12\sum_e|d_e|/f_e`$, where $`f`$ lists all the $`x_e`$ and $`s_d`$.

> **Lemma 4.5.** If the graph has a perfect matching, the phase has not reached $`g_*`$ gains, and neither a bin–bin edge nor an eligible expansion exists, then such a direction exists.

*Proof.* Let $`i_*<g_*`$ be the number of gains so far. Comparing the current matching with a perfect one gives $`K-i_*`$ vertex-disjoint augmenting paths. At most $`2C(g_*-1)`$ of them meet blockers (shown in the next section). Follow any other path from an unmatched endpoint. It starts in a free bin and leaves by a nonmatching edge. It cannot go directly to another bin, so it goes to $`U`$ or to a row. From a row it follows the matching edge into that row's bin, entering at the bin's exposed vertex. It cannot end there, so it leaves again by a nonmatching edge. Hence it eventually reaches $`U`$.

Each bin is entered at its unique exposed vertex, so all these path prefixes use distinct bins and rows. Reassign every row on a prefix to the preceding bin. This frees the last bin of each prefix. So one can simultaneously free
```math
r\ \ge\ K-i_*-2C(g_*-1)\ \ge\ K/2
```
bins, all in the set $`Z`$ of bins that touch $`U`$.

Turn this assignment into an allocation by putting $`L`$ units on each assigned edge. Clip each column to its top capacity $`L+p^0_d-Cw_d`$, which removes at most $`CN`$ in total, and reroute the removed mass; the current ledger shows that a full allocation exists. The new slacks satisfy $`s'(Z)\ge Lr-2CN\ge 4998\,CN`$, whereas now $`s_d\le5C`$ on $`Z`$ because no expansion is eligible.

Take the direction from the current point to the new one. Each logarithmic term contributes at least $`-1`$, since the new values are nonnegative. There are at most $`4N`$ terms, so the negative part is at most $`4N`$. The positive part is at least $`s'(Z)/(5C)-|Z|>12N`$. The ratio of net change to total absolute change therefore exceeds $`(3-1)/(3+1)=1/2`$. ∎

Since $`\Phi`$ has range $`O_a(S\log S)`$, and structural edits lower it by only $`O_a(S\log^2S)`$ in total, there are at most $`S^{1+O(1/a)+o_a(1)}`$ priced steps per phase.

## Repairs, and why debt pays for them

**Purpose:** after a gain, contraction or expansion, restore a debt-free bottom ledger without touching the whole graph.

To rebuild ledger $`j`$ with floor $`c=c_j`$, start from the allocation of ledger $`j-1`$ if $`j>1`$. For $`j=1`$, start instead by putting $`L`$ units on each currently assigned edge; the top ledger is not used. Bins with $`y_d<cw_d`$ have a deficit, and bins with $`y_d>cw_d`$ have a spare. Mass is moved between bins through shared rows, which is a maximum-flow problem.

> **Lemma 3.5.** Either all deficits can be filled, or the set $`R`$ of bins reachable in the residual graph satisfies $`Lh(R)<c_jw(R)`$, and removing $`R`$ leaves a debt-free ledger $`j`$. In the second case every coarser ledger loses at least $`w(R)`$ of debt.

*Proof sketch.* Suppose some deficit remains, and let $`x'`$ be the allocation after the flow. If a row puts positive mass into a reachable bin, the row is reachable, and then so are all its neighbours. So the rows allocating into $`R`$ are exactly $`A(R)`$, and $`y'(R)=Lh(R)`$. Spares in $`R`$ are used up and some deficit in $`R`$ is not filled, so $`y'(R)<c_jw(R)`$. Lemma 3.3 computes that deleting $`R`$ changes the debt of a ledger with floor $`c_\ell`$ by at most $`Lh(R)-c_\ell w(R)`$. For $`\ell<j`$ we have $`c_\ell\ge c_j+1`$, so this is less than $`-w(R)`$. ∎

Removing $`R`$ (a "peel") returns its vertices to $`U`$, apart from one new blocker per free bin, and there are at most $`h(R)<Cw(R)/L`$ of these. In the top ledger, each gain adds at most $`2L`$ debt, and expansions and contractions add none, apart from a negligible $`S^{-800}`$ from positivity repairs. The total peeled weight is therefore at most $`2L(g_*-1)`$ up to that term, and the number of blockers is at most $`2C(g_*-1)`$ (Lemma 4.4), as used above.

**The schedule.** Count one tick per expansion or contraction and $`L`$ ticks per gain; a phase has $`O_a(N)`$ ticks. Let $`B\approx S^{1/a}`$. Ledger $`j`$ is rebuilt every $`B^{a-j}`$ ticks. For $`j>1`$, when it is rebuilt, its parent has debt $`P\le (C+2)B^{a-j+1}`$. Lemma 4.1 shows that the rebuild costs $`(P+B)S^{O(1/a)+o_a(1)}`$. Per tick this is $`S^{O(1/a)+o_a(1)}`$ at every level, so all repairs in a phase cost $`S^{1+O(1/a)+o_a(1)}`$. Level 1 is rebuilt globally, but only about $`O_a(B)`$ times.

**Why a rebuild is local** (Lemmas 4.1–4.3, summarized). Exploration starts at bins with $`p_d\ge w_d/2`$, whose total weight is at most $`2P`$. Any other bin has spare more than $`w_d/2`$, because the parent's floor is one unit higher. Such a bin is explored only after flow proportional to its weight has arrived, and that flow is locked in. The total flow is at most $`P`$, so the explored weight is $`O(P)`$. The flow value is found by binary search using the same priced-step engine, and an exact deterministic flow computation checks each answer.

**Collecting the phase bound** (Theorem 4.7). Each phase removes a constant fraction, depending on $`a`$, of a large deficit, so there are $`O_a(\log S)`$ phases. The algorithm makes fewer than $`S^{50}`$ randomized calls (pair queries and engine instances), each failing with conditional probability at most $`2^{-\sigma}S^{-60}`$. A union bound gives false-"no" probability at most $`2^{-\sigma}S^{-10}`$, below the claimed $`2^{-\sigma}S^{-5}`$.

## The engine

**Purpose:** find a good circulation direction in about $`S^{O(1/a)}`$ amortized time. (Section 5, summarized)

Give each edge a length $`\ell_e`$ (roughly $`1/f_e`$) and a gradient $`\gamma_e`$. The engine needs a circulation whose ratio of gradient to length is within $`M^{-10/a}`$ of the best, where $`M`$ is the size of its graph. Because $`q`$ is much smaller than $`M^{-10/a}`$, this loss is affordable. If the returned ratio is at least $`2q`$, step along it; otherwise report LOW. Directions are given as a few paths in a maintained forest, and values are stored implicitly in link-cut trees. A coordinate is repriced only after it has moved noticeably, and the length of each step pays for that.

The data structure that finds the circulation is recursive (Sections 7 and 8). At each level it freezes the graph for a while, builds a structure on the frozen copy, and reduces the problem to a smaller graph. Each level loses a factor $`b^2`$ in quality, where $`b=M^{1/a^2}`$. With $`2a-4`$ levels the total loss is below $`M^{10/a}`$. The frozen structure is where the other two random constructions enter.

## Second use of probability: padded covers

> **Lemma 7.2.** For a radius $`R`$, one can build $`K_h`$ partitions of the frozen graph into cells of radius at most $`\Gamma R`$ such that every vertex has its whole $`R`$-ball inside a single cell in at least one partition. Here $`\Gamma=K_h=\Lambda^2`$, with $`\Lambda=2^{1000a^2}(1+\log_2M)`$.

*Proof.* For each partition, give every vertex $`c`$ an independent geometric delay $`X_c`$ with $`\Pr[X_c\ge t]=2^{-t}`$. Vertex $`v`$ joins the center maximizing $`R X_c-\mathrm{dist}(c,v)`$. If all delays are at most $`\Gamma`$, cells have radius at most $`\Gamma R`$, because $`v`$ itself is a candidate with nonnegative score.

Suppose the winner at $`v`$ beats the runner-up by more than $`2R`$. Moving a distance $`\rho`$ changes a score difference by at most $`2\rho`$, so the whole $`R`$-ball has the same winner. To bound the chance of such a margin, fix all delays except that of $`c`$. Then $`c`$ wins exactly when $`X_c`$ reaches some integer threshold. Given that it does, memorylessness says it exceeds the threshold by at least 3 with probability $`1/8`$, and then the margin is at least $`3R`$. Summing over the possible winners, which are disjoint events, $`v`$ is padded with probability at least $`1/8`$.

Over $`K_h`$ independent partitions, $`v`$ is never padded with probability at most $`(7/8)^{K_h}`$. A union bound over vertices and delays leaves failure probability below $`1/2`$ per attempt. Padding is *checked*, and failed attempts are redrawn up to $`2(\sigma+1000\log_2S+10)`$ times. ∎

The check matters. Once accepted, the cover has a deterministic property of the frozen graph. Later updates may depend on it in any way, and nothing more needs to be random.

## Probability used only in the proof

**Purpose:** show that the smaller graph still contains a good circulation. No coins are flipped here; the distributions exist only on paper. (Lemmas 7.4, 7.5 and 7.8)

At layer $`j`$ use radius $`R_j=b^j`$. For each vertex $`v`$, define a random route upward through the layers. At layer $`j`$, choose a cell with probability proportional to how deep $`v`$ lies inside it, then go to that cell's center. For an edge $`e=vw`$, the cell weights change by at most $`\ell_e`$ each, and the normalizer is at least $`R_j/2`$ by padding. The two choice distributions therefore differ by at most $`4K_h\ell_e/R_j`$ in total variation. Couple the two routes so that they disagree at layer $`j`$ with only that probability. Routes merge one layer after their last disagreement, and a layer costs about $`\Gamma R_j`$. The expected length of the closed walk "$`e`$, up from $`w`$, down to $`v`$" is thus
```math
O(\Gamma b)+\sum_{j\ge2}O(\Gamma R_j)\cdot\frac{O(K_h\ell_e)}{R_{j-1}}\ \le\ A_*\ell_e,\qquad A_*=b\cdot\mathrm{polylog}\,M .
```

Now take any circulation $`\Delta`$ and write each surviving frozen edge as its expected closed walk minus the two routes. Expectation is linear, so this is an exact identity between vectors. The law of the route from $`v`$ *does not depend on which edge at $`v`$ is considered*. Hence the route terms cancel wherever the surviving part of $`\Delta`$ is conserved, and only routes from endpoints of newly inserted edges remain. The closed walks decompose into fundamental cycles from a fixed finite family of forests. There is a difficulty here: a frozen edge on such a cycle may have been deleted since the freeze, and then the cycle is broken and is not a circulation in the current graph. The paper restricts the identity to surviving edges, which keeps it exact (Lemma 7.5). It then replaces each affected cycle by a genuine current circulation, closed up by a short detour through selected edges (Section 7.4). These detours come from the routing construction of the next section. The differences, together with the remaining route terms and the new edges, compress into the smaller graph. Comparing lengths gives Lemma 7.8: the best ratio is at most $`b^2`$ times the better of a local cycle and the smaller graph's optimum. This holds simultaneously for all circulations and all later states.

## Third use of probability: a sparse routing subgraph

**Purpose:** the reduction must replace many edges by a few representatives, so that every edge has a short detour and no resource is overused.

> **Lemma 6.1 (shortened).** Given a multigraph $`F`$ on $`v_+`$ non-isolated vertices with degrees and resource loads at most $`C_0`$, one finds $`F'\subseteq F`$ with $`|F'|\le P_*v_+`$, and for each edge of $`F`$ a walk in $`F'`$ of at most $`P_*`$ steps, with total resource loads at most $`P_*C_0`$. The output is verified, and the failure probability is at most $`2^{-\sigma}S^{-800}`$.

Here $`P_*=\Lambda^{400a^2}`$ is polylogarithmic for fixed $`a`$. The construction proceeds in stages, each routing at least half of the remaining edges. One attempt at a stage has four parts.

**1. Sample edges.** Keep edge $`ij`$ with probability about $`K_s(1/d_i+1/d_j)`$, rounded up to a power of two, and give a kept edge weight $`1/p_e`$. Write the degree-normalized Laplacian as a sum of independent matrices. Each centred summand has norm at most $`1/K_s`$, and the total variance is at most $`2/K_s`$. The matrix Bernstein inequality (cited from Tropp) shows that all cuts are preserved at once, up to an error of $`\min\{\mathrm{vol}(X),\mathrm{vol}(\bar X)\}/(4\chi)`$, except with probability $`4s'\exp(-K_s/(100\chi^2))`$, where $`s'`$ is the number of edges in the piece and $`\chi`$ is the factor by which flow capacities are scaled. The parameters make $`K_s/\chi^2=\Lambda^{10a^2}`$, so this is negligible. A scalar Bernstein bound does the same for each resource (Lemma 6.2).

**2. Build an expander by random projections** (Lemma 6.3). Create one "stub" per edge endpoint. In each of $`r_m=\Lambda^3`$ rounds, split the stubs into two halves and use a flow in the sample to match one half to the other by walks. If the flow falls well short, it exhibits a sparse cut; split there and recurse, postponing the few cut edges.

The split is chosen as follows. Track an averaging process in which stub $`i`$ holds a probability vector $`p_i`$, and matched stubs average their vectors. Let $`\Psi=\sum_i\|p_i-\bar p\|^2`$, where $`\bar p`$ is the uniform vector. Draw a random sign vector $`\zeta`$ and split at the median of $`\langle p_i,\zeta\rangle`$. Write $`z_i`$ for the centred projections and $`Z=\sum z_i^2`$. Then:

- $`\mathbb E Z=\Psi`$ and $`\mathbb E Z^2\le3\Psi^2`$, so $`Z\ge\Psi/2`$ with probability at least $`1/12`$.
- With overwhelming probability no projected difference is too large: $`\langle p_i-p_j,\zeta\rangle^2\le\Lambda\|p_i-p_j\|^2`$ for all pairs.
- For $`i,j`$ on opposite sides of the median $`m`$, $`(z_i-z_j)^2\ge(z_i-m)^2+(z_j-m)^2`$. Summing over *any* matching across the split gives at least $`\sum_i(z_i-m)^2\ge Z`$.

Averaging lowers $`\Psi`$ by $`\tfrac12\sum\|p_i-p_j\|^2`$, which is at least $`\Psi/(4\Lambda)`$ with probability at least $`1/20`$. So $`\mathbb E\Psi`$ shrinks by a factor $`1-1/(80\Lambda)`$ per round and is minuscule after $`\Lambda^3`$ rounds. Markov's inequality then says all vectors are nearly uniform, which forces the union of the matchings to have conductance at least $`1/(4r_m)`$. The bound holds for every matching, so it does not matter that the flow picks the matching after seeing $`\zeta`$.

**3. Route by conditioned random walks** (Lemma 6.5). On an expander, a walk of $`t=\Lambda^{10}`$ steps is within a factor 2 of stationary at every vertex. Divide the stubs into $`b`$ groups. Each demand takes a $`2t`$-step walk *conditioned to end in its target's group*, implemented by rejection sampling. Every vertex also launches $`\Lambda^3`$ walks conditioned to end in its own group. These become the edges of a new random graph inside the group, which is again an expander by Chernoff bounds and a union bound over cuts. Recursion reaches single vertices after at most $`2a^2`$ levels.

The delicate point is congestion. Ending in one particular group is an event of probability about $`1/b`$, and conditioning on it could inflate loads by a factor of $`b`$. The proof splits each walk in half. In the first half, enough steps remain to mix again, so conditioning changes probabilities by at most a factor 4. In the second half, the chance that a walk seeking group $`A`$ crosses a given edge $`x\to y`$ with $`j`$ steps left is at most $`2P^j(y,A)/(W\pi(A))`$, where $`W`$ is the total degree. At most $`(\Lambda^3+1)|A|`$ walks seek $`A`$, and $`W\pi(A)=\mathrm{vol}(A)\ge d_{\min}|A|`$. Summing over groups gives
```math
\sum_A\frac{2(\Lambda^3+1)|A|}{\mathrm{vol}(A)}P^j(y,A)\ \le\ \frac{2(\Lambda^3+1)}{d_{\min}}\sum_AP^j(y,A)=\frac{2(\Lambda^3+1)}{d_{\min}} .
```
The rare-event factor cancels because the groups partition the vertices. Different walks are independent, so Chernoff bounds the load on each edge at each step.

**4. Filter and verify.** Discard routes that use an unmatched ("fake") pair or an overly long detour. By the congestion bound, fewer than half of the demands are lost. Check all required bounds directly.

An attempt succeeds with probability at least $`1/2`$, and $`2(\sigma+1000\log_2S+10)`$ fresh attempts bring the failure probability to the stated level.

## Adding up the failures

An engine instance makes at most $`S^{500}`$ calls to these two constructions, enforced by a counter. Each fails with conditional probability at most $`2^{-\sigma}S^{-800}`$, so the whole instance fails with probability at most $`2^{-\sigma}S^{-60}`$ (Lemma 8.9). This is the figure used in the perfect-matching bound above. The polynomial margins are deliberately large, so crude operation counts suffice.

For the running time, accepted objects satisfy verified bounds and rejected attempts have capped work. The accounting therefore never assumes good luck. That is how the bound holds on every path.

## One program for all exponents

**Purpose:** for each fixed $`a`$, the time is $`p^{1+O(1/a)+o_a(1)}`$, but only once $`p`$ is large enough in terms of $`a`$. The theorem needs a single algorithm. (Section 9)

Run infinitely many branches in parallel. Branch $`t\ge1`$ uses $`a=1000+t`$ and $`\sigma=t+20`$. Branch 0 is Edmonds' exact polynomial-time algorithm, which guarantees halting. In round $`j`$, branch $`t`$ receives $`2^{j-t}`$ steps. Output the first answer to appear.

*Time.* If branch $`t`$ needs $`T`$ steps, the schedule stops within $`O(2^t(T+1))`$ steps plus lower-order overhead. For any $`\xi>0`$, a fixed large $`t`$ gives time at most $`p^{1+\xi}`$ for all large $`p`$. The program never needs to know which $`t`$ that is.

*Correctness.* The first branch to finish is a random and possibly biased choice, so one should not condition on it. Instead, give each branch its own independent coin stream and consider its complete run. The output is wrong only if some branch, run on its own stream, would complete with a wrong matching. Branch $`t`$ makes at most $`n+1\le S`$ tests, each with false-"no" probability at most $`2^{-\sigma}S^{-5}`$, so
```math
\Pr[\text{wrong output}]\ \le\ \sum_{t\ge1}2^{-(t+20)}\ <\ \tfrac13 .
```
This proves Theorem 1.1. ∎

## What is summarized and what is cited

I gave the main arguments for the state, the pair search, the progress lemma, the debt accounting, the covers, the routing construction and the final schedule. I only summarized the following: the positivity repairs of the top ledger (Lemma 3.4), materializing a matching from nested bins (Lemma 3.8), the local flow test (Lemmas 4.1–4.3), the engine's implementation (Section 5), the repair of cycles broken by deletions (Section 7.4), and the maintenance of the recursive structure (Section 8).

The paper cites rather than proves the deterministic almost-linear minimum-cost flow algorithm of van den Brand et al. (used through Lemma 2.1), the matrix Bernstein inequality, Hall's theorem, the cut criterion for circulations, and Edmonds' algorithm.

## Notes for careful readers

**Arguments I supplied or expanded**

- Lemma 7.2 (page 54): the paper says the geometric tail gives probability at least $`1/8`$ for the overshoot. I named the reason, memorylessness of the geometric distribution.
- Lemma 7.4 (page 56): I read the total-variation bound (7.9) as follows. Replacing one normalizer by the other costs at most the same $`\ell_1`$ change again, and the factor $`1/2`$ in total variation absorbs it.
- Lemma 4.5 (page 27): I filled in the arithmetic. The bounds $`r\ge K/2`$ and $`L\ge10000CN/K`$ give $`Lr\ge5000CN`$, so the positive part is at least about $`998N`$, well above the required $`12N`$.
- Equation (9.5) (page 80): the sum equals $`2^{-20}`$, so the argument gives a much smaller error than the stated $`1/3`$.

**Steps I did not verify**

- Section 8 (Lemmas 8.1–8.8): I followed the structure and checked the inductive inequalities around (8.7)–(8.8) and the recurrences (8.14)–(8.15). I did not independently verify the update accounting. In particular, I did not confirm the claim in Lemma 8.7 that every connector change at an unaffected label is covered by an explicit child log record.
- Lemma 5.3 (page 37): I did not check the link-cut-tree amortization in detail.
- Lemma 2.1 (page 7): the deterministic flow algorithm, its finite-precision model and its rounding are taken from the cited paper. I did not check that the cited statements give exactly this interface.

**A consequence worth knowing**

- The check $`P_*\le b`$ in (6.1), with $`a\ge1001`$, forces $`\log_2M\ge4\cdot10^5a^6>4\cdot10^{23}`$ (my calculation). Below that size, any branch that needs the cycle data structure suspends, and the fallback branch supplies the answer. This does not affect the theorem, which is asymptotic.

I found nothing that looks like an error in the parts I checked. This is an explanation, not a verification of the whole proof.
