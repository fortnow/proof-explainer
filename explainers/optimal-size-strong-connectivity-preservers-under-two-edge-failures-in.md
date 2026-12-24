<!-- {"key": "arxiv-2611.16313", "title": "Optimal-Size Strong Connectivity Preservers under Two Edge Failures in Subcubic Time", "authors": "Wanhee Lee, Chenglin Fan", "summary": "The paper proves that some N-vertex directed graphs need Ω(N log N) edges in any subgraph that preserves strongly connected components under two edge failures, and it gives a randomized subcubic algorithm that builds such a subgraph with O(N log N) edges. The lower bound uses a path with \"clear one bit\" back edges, each isolated by two path failures. The algorithm recurses on a balanced terminal set chosen so that every two-failure set leaves all but two terminals in one component.", "paper_url": "https://arxiv.org/abs/2611.16313v1", "date": "2026-12-24", "model": "claude-opus-5-6"} -->
# Optimal-Size Strong Connectivity Preservers under Two Edge Failures in Subcubic Time

Wanhee Lee, Chenglin Fan

*An AI-written explainer of [the paper](https://arxiv.org/abs/2611.16313v1). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Let $`G=(V,E)`$ be a simple directed graph on $`N`$ vertices. A strongly connected component (SCC) is a maximal set of vertices that can all reach one another, and $`\mathrm{SCC}(X)`$ denotes the partition of the vertices of $`X`$ into SCCs. A *$`k`$-edge-failure SCC preserver* of $`G`$ is a subgraph $`H`$ on all the vertices such that

```math
\mathrm{SCC}(H-F)=\mathrm{SCC}(G-F)\quad\text{for every } F\subseteq E,\ |F|\le k.
```

So $`H`$ is one sparse graph that gives the right components after any allowed failure. For $`k=1`$, linear size suffices (Georgiadis, Italiano and Parotsidis, cited as GIP). For fixed $`k\ge 2`$, Hoppenworth, Saranurak and Wang (HSW) proved an $`O(N\log N)`$ upper bound, while the best lower bound was linear in $`N`$. The paper closes this gap and gives a fast construction for $`k=2`$.

> **Theorem 1.2 (Necessary edges).** For every $`d\ge 1`$ there is a simple strongly connected graph on $`N=2^d`$ vertices with $`N-1+\frac N2\log_2 N`$ edges that has no proper two-edge-failure SCC preserver. The same graph has a one-edge-failure SCC preserver with at most $`3(N-1)`$ edges. For every sufficiently large $`N`$, some $`N`$-vertex strongly connected graph requires $`\Omega(N\log N)`$ edges.

> **Theorem 1.1 (Construction).** Fix $`c,\varepsilon>0`$ and a finite field, and let $`\omega`$ be the matrix multiplication exponent over that field. There is a randomized algorithm that always terminates and returns either Fail or a spanning subgraph. With probability at least $`1-N^{-c}`$ it returns a two-edge-failure SCC preserver with $`O(N\log N)`$ edges, in $`\tilde O(N^{(\omega+3)/2+\varepsilon})`$ time and $`\tilde O(N^2)`$ space.

The two proofs are independent. I give the lower bound in full. For the construction I give the combinatorial argument in full, then the main ideas of the algebraic implementation, and I summarize the data structures and the probability accounting.

## The lower bound

**The graph** (Section 3.1). Let $`n=2^d`$ and take vertices $`0,\dots,n-1`$. Include every forward path edge $`i\to i+1`$. For every vertex $`x`$ and every bit $`j`$ that is one in $`x`$, include the back edge $`x\to x-2^j`$, which clears that bit. Each bit is set in exactly $`n/2`$ vertices, so there are $`\frac n2\log_2 n`$ back edges. The graph $`G_d`$ is strongly connected: clear bits to reach $`0`$, then walk forward to anywhere.

**Forward edges are necessary** (Lemma 3.2). The prefix $`\{0,\dots,i\}`$ has only one outgoing edge, $`i\to i+1`$, because back edges decrease labels. Dropping it destroys strong connectivity even with no failures.

**Back edges are necessary** (Lemma 3.1). The purpose of this step is to find, for each back edge $`e=(b,a)`$, two failures that leave $`e`$ as the only way from $`b`$ to $`a`$.

Take $`e=(5,1)`$ in $`G_3`$. Without failures there are detours such as $`5\to4\to0\to1`$ and $`5\to6\to7\to3\to1`$. The first enters $`1`$ from below along the path, and the second first climbs above $`5`$. Failing $`0\to1`$ and $`5\to6`$ blocks both kinds, and the claim is that this always suffices.

In general let $`b=a+2^j`$, and let $`F_e`$ contain the path edges $`(a-1,a)`$ and $`(b,b+1)`$, when they exist. The cycle $`a\to a+1\to\cdots\to b\to a`$ survives, so $`a`$ and $`b`$ share an SCC of $`G_d-F_e`$. Bit $`j`$ of $`a`$ is zero, so we can write

```math
a=z2^{j+1}+r,\qquad c=z2^{j+1}+2^j,\qquad b=c+r,\qquad 0\le r<2^j.
```

Define $`W=\{0,\dots,a-1\}\cup\{c,\dots,b\}`$. This set contains $`b`$ and not $`a`$. The edges leaving $`W`$ are exactly $`F_e\cup\{e\}`$:

- The forward edges leaving $`W`$ are $`(a-1,a)`$ and $`(b,b+1)`$.
- Back edges from below $`a`$ stay below $`a`$.
- Consider a back edge from $`y\in\{c,\dots,b\}`$ that clears bit $`h`$. If $`h<j`$, only the offset within the block $`\{c,\dots,b\}`$ shrinks, so the edge stays in that block. If $`h=j`$, it lands at $`y-2^j\le a`$, with equality only for $`y=b`$, which is $`e`$ itself. If $`h>j`$, it lands at most at $`b-2^{j+1}<a`$.

In the example, $`W=\{0,4,5\}`$, and its outgoing edges are $`0\to1`$, $`5\to6`$ and $`5\to1`$.

So once $`F_e`$ and $`e`$ are gone, nothing leaves $`W`$, and $`b`$ cannot reach $`a`$. Any subgraph omitting $`e`$ therefore has the wrong SCCs after the failure set $`F_e`$. Every edge of $`G_d`$ is necessary.

**Other vertex counts** (Section 3.3). Take the largest power of two $`q\le N`$ and attach a two-way path of $`N-q`$ new vertices at vertex $`q-1`$. The same sets $`W`$ work, because a new edge can leave $`W`$ only when $`b=q-1`$, and then it is the failed edge $`(b,b+1)`$.

**One failure is cheap on the same graph** (Lemma 3.3). Keep the forward path, the edges that clear the lowest set bit, and the edges $`(x+2^j,x)`$ where $`j`$ is the lowest zero bit of $`x`$. The first family of back edges makes every prefix strongly connected and the second makes every suffix strongly connected. This handles a failed path edge, which splits the graph into a prefix and a suffix. For a failed back edge with $`d\ge2`$, there are two edge-disjoint routes from $`n-1`$ to $`0`$, one clearing bits from the bottom and one from the top. For $`d=1`$ the subgraph is all of $`G_d`$. So the logarithm really comes from the second failure.

Every $`k`$-failure preserver with $`k\ge2`$ is also a two-failure preserver. Combined with HSW's cited upper bound, this gives the optimal worst-case size $`\Theta_k(N\log N)`$ for every fixed $`k\ge2`$ (Corollary 1.3).

## The construction: what is hard and what the idea is

A *rooted preserver* for $`u`$ keeps, after every failure set of size at most two, everything reachable from $`u`$. Baswana, Choudhary and Roditty (BCR) showed that $`O(n)`$ edges suffice. A forward and a reverse rooted preserver for $`u`$ together preserve every failure SCC containing $`u`$, since all of its vertices are connected through $`u`$. (A *failure SCC* is an SCC of $`G-F`$ with $`|F|\le2`$.)

The obvious approach is to do this for enough roots to hit every failure SCC. That may need linearly many roots, and then this argument only gives an $`O(n^2)`$ bound on the number of edges.

The way around this is as follows. Choose a set $`U`$ of *terminals* with two properties. After any two failures, a single SCC contains all but at most two terminals. Also, deleting $`U`$ breaks the graph into SCCs of at most half the size. Failure SCCs then come in three kinds. Those with at least three terminals must be the one dominant SCC, so three fixed roots catch them all. Those with one or two terminals are caught by giving each vertex $`v`$ a constant-size list of terminals that could share such an SCC with it, and preserving reachability to $`v`$ only from its list. Those with no terminals live inside a single SCC of $`G-U`$ and are handled by recursion. Each level of the recursion costs $`O(N)`$ edges, and there are $`O(\log N)`$ levels.

The recursive terminal framework and the candidate lists come from HSW. The concentration bound of two exceptions, the constant list size and the subcubic implementation are this paper's contributions (Table 2).

From here $`G`$ is a strongly connected graph at one recursion node, with $`n`$ vertices. An arbitrary input is first split into its SCCs, since edges between SCCs never matter. The requirements on $`U\ne\emptyset`$ are (Section 4.1):

- **Terminal concentration (G$`_2`$).** For every $`|F|\le2`$, some SCC of $`G-F`$ contains at least $`|U|-2`$ terminals.
- **Balance (B).** Every SCC of $`G-U`$ has at most $`n/2`$ vertices.

## Step 1: keeping six incoming edges

This step is the basic sparsification tool: for a source $`s`$ and a target $`t`$, throw away all but six edges entering $`t`$ without losing $`s`$–$`t`$ reachability under two failures.

> **Lemma 4.2.** For a graph $`X`$ and $`s\ne t`$, the procedure LocalSix selects at most six edges of $`X`$ entering $`t`$. Deleting all other edges into $`t`$ preserves $`s`$–$`t`$ reachability after every set of at most two edge failures.

If there are three edge-disjoint $`s`$–$`t`$ paths, keep three incoming edges that still support a flow of three. Two failures cannot hit all three paths.

If the maximum flow $`\lambda`$ is 1 or 2, use the *farthest* minimum cut: the largest vertex set $`C`$ with $`s\in C`$, $`t\notin C`$ and exactly $`\lambda`$ outgoing edges. It exists because the union of minimum-cut sides is again one, by submodularity. Its key property (Lemma 4.1) is that adding a new edge $`s\to h`$ with $`h\notin C`$, $`h\ne t`$ raises the flow to $`\lambda+1`$, because no minimum cut survives.

So for each edge $`(u,h)`$ leaving $`C`$, keep it if $`h=t`$. Otherwise add a temporary shortcut $`s\to h`$, recurse, and collect the edges the recursive call returns. A call with flow 1 spawns at most one call with flow 2, which spawns at most two calls with flow 3, each returning three edges. The total is at most six edges and four invocations.

*Correctness* (Appendix D.1). Shortcuts are never considered failed. The claim, proved by induction, is that each call preserves reachability in its own graph with shortcuts. In a low-flow call, take a simple surviving path $`P`$ from $`s`$ to $`t`$, and let $`(u,h)`$ be its first edge leaving $`C`$. If $`h=t`$, that edge was kept and $`P`$ survives. Otherwise the child call contains the path "shortcut $`s\to h`$, then the rest of $`P`$", so by induction the child's kept edges still allow some $`s`$–$`t`$ path. If that path uses the new shortcut, replace the shortcut by the initial segment of $`P`$ up to $`h`$. This segment survives the failures and never enters $`t`$, so deleting edges into $`t`$ did not touch it.

**From one target to all targets** (Corollary 4.3, BCR's locality principle). Process the targets one after another, each time calling LocalSix in the *current* graph and then deleting the unselected edges into that target. Suppose a simple surviving path from $`s`$ to $`w`$ enters the target $`t`$ being processed. Replace its part up to $`t`$ by the preserved $`s`$–$`t`$ path. The part after $`t`$ never re-enters $`t`$, so it is intact. Hence all reachability from $`s`$ survives each step. Edges into $`s`$ itself can also be deleted, because a simple path starting at $`s`$ never uses them. At most six edges remain at each other vertex, so the result is a rooted preserver with at most $`6n`$ edges.

## Step 2: preserving every failure SCC that meets $`U`$

Assume $`U`$ satisfies terminal concentration. For each vertex $`v`$ define the sources it must care about (equation (6)):

```math
T_v=\{u\in U\setminus\{v\}: \text{for some } |F|\le2,\ u \text{ and } v \text{ share an SCC of } G-F \text{ containing at most two terminals}\}.
```

Suppose we have lists with $`T_v\subseteq L_v\subseteq U\setminus\{v\}`$ and $`|L_v|\le40`$. Step 3 builds them.

**The construction** (Section 4.3). Pick three terminals, or all of them if there are fewer, and let $`J`$ be the union of their forward and reverse rooted preservers, so $`|E(J)|\le36n`$. Then run a *forward list pass*. Start from $`G`$ and process each target $`v`$ once. Call LocalSix from every $`u\in L_v`$ in the same current graph, and keep the union of the selected edges together with the edges of $`J`$ entering $`v`$. Run the same pass independently on the reversed graph, and output the union of the two results. This has at most $`36n+12\cdot40n=516n`$ edges (Lemma 4.5).

**Why it works** (Lemma 4.4). Fix $`F`$ with $`|F|\le2`$ and an SCC $`C`$ of $`G-F`$ that meets $`U`$.

*Case $`|C\cap U|\ge3`$.* By concentration some SCC misses at most two terminals. It must be $`C`$, because otherwise the terminals of $`C`$ would be three missed ones. So at most two terminals lie outside $`C`$, and one of the three roots lies in $`C`$. Its two rooted preservers, which are contained in $`J`$, keep $`C`$ strongly connected.

*Case $`1\le|C\cap U|\le2`$.* Pick $`u\in C\cap U`$. We maintain the invariant that, throughout the forward pass, $`u`$ reaches every $`w\in C`$ after deleting $`F`$. Consider the step at target $`v`$ and a simple surviving $`u`$–$`w`$ path $`P`$. Every vertex of $`P`$ lies in $`C`$, since it is reachable from $`u`$ and can return to $`u`$ through $`w`$ in $`G-F`$. If $`P`$ does not enter $`v`$, nothing changes. If it does, then $`v\in C\setminus\{u\}`$, and $`C`$ itself witnesses $`u\in T_v\subseteq L_v`$. So LocalSix was called for the pair $`(u,v)`$, and the prefix-replacement argument of Step 1 applies. The reverse pass gives paths from all of $`C`$ back to $`u`$.

The invariant explains the definition of $`T_v`$. The path to $`w`$ can be damaged at any intermediate vertex $`v`$, so every such $`v`$ must have $`u`$ on its list, and all such $`v`$ lie in the same small-terminal SCC.

## Step 3: lists of constant size

This step shows that $`T_v`$ fits in a list of 40 terminals that can be found without enumerating failure sets (Section 4.4). If $`|U|\le4`$, take $`L_v=U\setminus\{v\}`$. Otherwise fix five terminals, called *anchors*.

**Every required source sits behind a small cut.** Let $`u\in T_v`$, witnessed by $`F`$ and an SCC $`C`$. Concentration gives an SCC $`K_F`$ with at least $`|U|-2\ge3`$ terminals, so $`K_F\ne C`$. Then $`v`$ cannot both reach and be reached from $`K_F`$. Choose the orientation of the graph in which $`v`$ cannot reach $`K_F`$, and let $`W`$ be the set reachable from $`v`$ after the failures. Then $`u\in W`$, every vertex of $`W`$ is reachable from $`v`$ inside $`W`$, and at most two edges leave $`W`$, all of them failed. Since $`W`$ misses $`K_F`$, it has at most two terminals, so some three anchors $`Y`$ lie outside $`W`$.

**One set captures all such $`W`$.** For fixed $`v`$, $`Y`$ and orientation, there may be many such $`W`$. Lemma 4.6 computes a single *container* $`S`$ that includes all of them, avoids $`Y`$, and has at most two outgoing edges. Add a sink $`z`$ with three parallel edges from each anchor, so that any cut of value at most two separating $`v`$ from $`z`$ keeps all anchors on the sink side. Now look at the maximum flow from $`v`$ to $`z`$.

- If it is at least 3, no such $`W`$ exists, because $`W`$ would be a cut of value at most two.
- If it is 2, every such $`W`$ is a minimum cut, so it is contained in the farthest one. Return that as $`S`$.
- If it is 1, let $`S_0`$ be the farthest minimum cut and $`(a_0,h)`$ its only outgoing edge. Add a shortcut $`v\to h`$. The flow becomes 2, and we return the new farthest cut $`S`$. To see that $`W\subseteq S`$, consider two possibilities. If $`W\subseteq S_0`$, note that $`S_0`$ now has value two, so it is a minimum cut and lies in $`S`$. If $`W\not\subseteq S_0`$, a path inside $`W`$ from $`v`$ out of $`S_0`$ must use $`(a_0,h)`$, so $`h\in W`$. The shortcut is then internal to $`W`$, which still has cut value at most two, so $`W`$ is a minimum cut and lies in $`S`$.

The flow is never 0, because $`G`$ is strongly connected.

**Containers hold at most two terminals.** Apply concentration a second time, now to the failure set $`\delta^+(S)`$ consisting of the at most two original edges leaving $`S`$. After deleting them no SCC crosses the boundary of $`S`$. The dominant SCC cannot lie inside $`S`$, since the three anchors in $`Y`$ would all be missed. So it lies outside $`S`$, and $`|S\cap U|\le2`$.

Let $`L_v`$ collect the terminals other than $`v`$ from the containers over all $`\binom53=10`$ triples (skipping those containing $`v`$) and both orientations. Then $`|L_v|\le20\cdot2=40`$ and $`T_v\subseteq L_v`$ (Proposition 4.7).

## Step 4: a terminal set with both properties exists

This step supplies $`U`$ (Section 5.1). Call an SCC *vertex-large* if it has more than $`n/2`$ vertices. For a failure set $`F`$, let $`L_F`$ be the set of heads of its edges. Deleting the vertices $`L_F`$ deletes every edge of $`F`$, so every SCC of $`G-L_F`$ lies inside an SCC of $`G-F`$.

*If some $`F`$ leaves no vertex-large SCC*, take $`U=L_F`$. Concentration is trivial because $`|U|\le2`$, and balance holds by the previous sentence. Since $`G`$ is strongly connected, $`F\ne\emptyset`$ and $`U\ne\emptyset`$.

*Otherwise* every $`F`$ leaves exactly one vertex-large SCC. Start with $`U=V(G)`$, which is trivially balanced. While some vertex-large SCC $`C`$ of some $`G-F`$ has at least three terminals outside it, perform the exchange

```math
U'=(U\cap C)\cup L_F.
```

> **Lemma 5.1.** Each exchange preserves balance and nonemptiness. Over the whole sequence there are at most $`3n`$ removals and $`2n`$ insertions of terminals.

*Balance.* Let $`D`$ be an SCC of $`G-U'`$. Since $`L_F\subseteq U'`$, $`D`$ lies inside one SCC of $`G-F`$. If that is not $`C`$, then $`|D|<n/2`$, because fewer than $`n/2`$ vertices lie outside $`C`$. If it is $`C`$, then $`D`$ avoids $`U\cap C`$ and lies in $`C`$, so it avoids all of $`U`$. It is therefore contained in an SCC of $`G-U`$, which has at most $`n/2`$ vertices.

*Counting.* An exchange removes $`r_0\ge3`$ terminals and inserts at most two, so $`|U|`$ drops by at least $`r_0-2\ge r_0/3`$. The total drop is at most $`n`$, which gives both bounds.

*Nonemptiness.* An exchange needs $`F\ne\emptyset`$, since $`G`$ itself is one SCC, so $`L_F\ne\emptyset`$.

When no exchange applies, the vertex-large SCC of every $`G-F`$ misses at most two terminals. That is terminal concentration.

## Step 5: recursion, correctness and size

The algorithm (Algorithm 1) builds $`U`$, the lists, $`J`$ and the two list passes, then recurses on $`G[D]`$ for each SCC $`D`$ of $`G-U`$ and returns the union of all edges found.

*Correctness* (Lemma 4.9), by induction on $`n`$. Let $`C`$ be an SCC of $`G-F`$. If $`C`$ meets $`U`$, Step 2 preserves it. If not, the paths connecting $`C`$ stay in $`C`$ and avoid $`U`$, so $`C`$ lies in one SCC $`D`$ of $`G-U`$ and is an SCC of $`G[D]`$ after the failures inside it. The recursive call preserves it. Since the output is a subgraph of $`G`$, it cannot merge distinct SCCs.

*Size* (Corollary 4.10). The node graphs at one recursion depth are vertex-disjoint, so they contribute at most $`516N`$ edges. Balance halves the sizes, so there are $`O(\log N)`$ depths, and the total is $`O(N\log N)`$.

## Step 6: making it subcubic

What remains is running time. There are two bottlenecks: answering the small flow and cut queries inside LocalSix while the graph changes, and finding the exchanges of Step 4. Fix an achievable exponent $`\omega'`$ with $`\omega<\omega'<3`$, and note $`\omega'>2`$.

**Flow questions as determinants** (Lemmas 6.1 and 6.2). Following Choudhary, Kumar and Saggi, give each vertex $`K`$ rows and $`K`$ columns, with $`K`$ constant. Give each edge $`e=(u,v)`$ a random rank-one $`K\times K`$ block $`x_e\alpha_e\beta_e^{\mathsf T}`$ at position $`(u,v)`$. By the Cauchy–Binet formula, the determinant is a nonzero polynomial exactly when some set of edges has in-degree and out-degree $`K`$ at every vertex. Distinct edge sets give distinct monomials in the $`x_e`$, so nothing cancels.

To ask whether the $`s`$–$`t`$ flow is at least $`\mu\le K`$, add $`K`$ loops at every vertex and two extra vertices $`a,b`$. Then replace $`\mu`$ of the loops at $`a`$ and at $`b`$ by $`\mu`$ copies each of $`a\to s`$, $`t\to b`$ and $`b\to a`$. The degree constraints force all of these new edges to be used, which pushes $`\mu`$ units from $`s`$ to $`t`$. The loops absorb unused degree elsewhere. Without the replacement, the loops alone form a valid set, so the matrix we store always has a nonzero determinant polynomial.

**Recovering cuts and edges** (Sections 6.2 and 6.3). Membership of $`w`$ in the farthest cut is tested by adding $`s\to w`$ and asking whether the flow rises. To identify the at most two edges crossing the cut, the paper reweights edges by the bits of their identifiers, and by products of two bits, so that the cut value reveals the sums of those bits. The products are needed because the pairs $`\{00,11\}`$ and $`\{01,10\}`$ have the same single-bit sums. When the flow is at least three, the three edges to keep are found by a binary search that tentatively deletes groups of edges into $`t`$. Each query changes the matrix in few rows or columns. That alone would not make it cheap: a dense row change combined with a dense column change could cost $`\Theta(n^2)`$ per test. The queries are designed so that this never happens. Cut-value queries change only a few rows, and group-deletion queries change one column block plus constantly many other entries. Each query therefore needs only a few full inverse rows or columns and $`O(n)`$ further work. In total, one LocalSix call uses polylogarithmically many inverse rows or columns and $`\tilde O(n)`$ further work (Proposition 6.4).

**Maintaining the inverse through a pass** (Lemma 6.5). Processing target $`v`$ can delete $`\Theta(n)`$ edges, but all of them lie in the constant-width column block of $`v`$. Let $`Z=M_0^{-1}`$ be the inverse at the last rebuild, $`E_v`$ the identity columns of that block, and $`Q_v`$ its new contents. The update needs $`Z`$ times the change in the block, and

```math
Z(Q_v-M_0E_v)=ZQ_v-E_v.
```

The deleted edges have disappeared from the right-hand side. The cost depends only on the number $`d_v`$ of *kept* edges, and $`\sum_v d_v=O(n)`$ by Steps 1 and 2. This identity uses the fact that each target is restricted only once, so its columns still equal those of $`M_0`$.

With a rebuild every $`b`$ targets, the rebuilds cost $`\tilde O(n^{\omega'+1}/b)`$. The $`\tilde O(n)`$ row and column requests cost $`O(nb)`$ each through the Woodbury identity. Choosing $`b\approx n^{(\omega'-1)/2}`$ balances the two terms and gives $`\tilde O(n^a)`$ per pass, where $`a=(\omega'+3)/2<3`$.

**Finding exchanges** (Sections 5.2–5.5 and Appendix C, summarized). There are too many failure sets to check directly.

1. Let $`K`$ be GIP's $`O(n)`$-edge one-failure preserver. If $`F\not\subseteq E(K)`$, put $`A=F\cap E(K)`$, so $`|A|\le1`$ and $`K-A\subseteq G-F\subseteq G-A`$. The outer two graphs have the same SCCs, hence so does the middle one. Only the $`O(n^2)`$ failure sets inside $`E(K)`$ matter (Lemma 5.2).
2. A vertex-large SCC contains a random vertex with probability above $`1/2`$. So $`O(\log N)`$ random *probes* hit all the relevant ones with high probability (Lemma 5.3). For each probe $`r`$, a forward and a reverse rooted preserver give an $`O(n)`$-edge graph with the correct SCC of $`r`$ after any two failures.
3. Fix the probe and the first failure. The vertices that a second failure cuts off from $`r`$, or prevents from returning to $`r`$, form a subtree in each of two dominator trees (Lemma 5.4, from GIP). Each component is thus stored as two subtree roots.
4. For each of the $`\tilde O(n)`$ pairs of a probe and a first failure, inserting or deleting one terminal changes the counts of outside terminals by $`O(\log^2 n)`$ rectangle updates on that pair's records, or by one shared offset. A square-root decomposition does this in $`\tilde O(n^{3/2})`$ total time per change (Lemma 5.5).

By Lemma 5.1 there are $`O(n)`$ changes, for $`\tilde O(n^{5/2})`$ in all. This is below $`n^a`$ because $`\omega'>2`$.

**Total.** Each node costs $`\tilde O(n^a)`$. Balance gives $`\sum_i n_i^a\le(n/2)^{a-1}\sum_i n_i\le n^a/2^{a-1}`$ over the children, so the costs decrease geometrically with depth and sum to $`\tilde O(N^a)`$ (Section 6.5). Choosing $`\omega'<\omega+2\varepsilon`$ gives Theorem 1.1.

**Errors** (Section 6.6 and Appendix B, summarized). Beyond the probes, the main error is a nonzero polynomial that happens to evaluate to zero, which can go unnoticed. The Schwartz–Zippel lemma and a union bound over polynomially many tests control this over a field of polynomial size. Queries depend on earlier answers, so the proof compares the run with an ideal one that has exact answers. The queries of the ideal run do not depend on the random field values, and the two runs agree until the first error, which would have to be a vanishing polynomial from the ideal run.

## What is cited and what is proved here

The lower bound is self-contained. For $`k=2`$, Steps 1–5 also give a self-contained combinatorial proof that $`O(N\log N)`$ edges suffice. The paper cites HSW for the upper bound at general fixed $`k`$, GIP for the one-failure certificate and the dominator description, and standard results for fast matrix inversion and finite-field arithmetic. The concrete running time $`\tilde O(N^{21/8+\varepsilon})`$ on page 2 also depends on a cited bound $`\omega\le9/4`$. Theorem 1.1 itself does not.

## Notes for careful readers

**Arguments supplied or expanded here**

- **Lemma 5.1, page 21.** The paper says that inside $`C`$ "all previous terminals remain deleted". I spelled out why this suffices: a new SCC contained in $`C`$ avoids $`U\cap C`$, hence avoids all of $`U`$.
- **Lemma 4.4, page 17.** I expanded the reason that an SCC with at least three terminals must be the one supplied by concentration.
- **Proposition 6.4, page 29.** It is stated without a separate proof. I read its proof as the combination of the procedures in Sections 6.2 and 6.3 with the count of four invocations from Lemma 4.2, and I found that combination consistent.

**Wording**

- **Theorem 1.2, page 2, last sentence.** "An $`N`$-vertex strongly connected graph requires $`\Omega(N\log N)`$ edges" should be read as "some $`N`$-vertex graph". A directed cycle, for instance, needs only $`N`$ edges. Section 3.3 proves the existential statement, and I restated it that way.

**Not checked**

- I relied on the cited theorems as the paper states them and did not check them against their sources. These include HSW Theorem 4.2, GIP Theorems 3.7 and 9.1, and the bounds on $`\omega`$ in [Ope26] and [ABZ26].
- I followed the structure of the probability argument in Section 6.6 and Appendix B, but did not recheck every explicit numerical constant in Appendix B.

I found no mathematical error in the steps presented above. This is a reading of the proof, not a certification of it.
