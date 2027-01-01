<!-- {"key": "upload-6996d2b9f058", "title": "A polynomial-time algorithm for treewidth of planar graphs", "authors": "Tom C. van der Zanden", "summary": "The paper claims a deterministic polynomial-time algorithm that computes the treewidth of a planar graph and an optimal tree decomposition. It reduces the question \"is $`\\mathrm{tw}(G)<K`$?\" to a closure computation over polynomially many descriptions (\"names\") of small cuts. The only hard subroutine left is deciding whether a cut can be improved by a sequence of bag-size-respecting moves, and this is solved by a dynamic program over canonically ordered sweeps whose table size is kept polynomial by planar counting arguments.", "paper_url": "", "date": "2027-01-01", "model": "claude-opus-5-5"} -->
# A polynomial-time algorithm for treewidth of planar graphs

Tom C. van der Zanden

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is claimed, and why it matters

Computing treewidth is NP-hard in general, even on cubic graphs. On planar graphs its complexity has long been open. The paper claims the following.

> **Theorem 1.1.** There is a deterministic algorithm that, given a planar graph $`G`$ on $`n`$ vertices, computes $`\mathrm{tw}(G)`$ and constructs a tree decomposition of minimum width in time $`n^{O(1)}`$.

The exponent is enormous. Section 3.1 enumerates up to 1750 radial "centres", and the boundary count in Section 8 is $`a^{10\,291}`$ for an alphabet of size $`a=O(n)`$. So this is a classification result, not a practical algorithm.

The paper is 79 pages of very compressed argument. The top-level reduction (Sections 2–4) can be followed and checked with moderate effort, and I explain it in full. The dynamic program in Sections 5–9 is where the difficulty lies. There I describe what each part establishes and why it is needed, but I could not verify it line by line, and I say so below.

## The objects the paper works with

**Sites, masks, and two measures of a cut.** After standard reductions (Section 2.1), $`G`$ is simple, triconnected and embedded on the sphere. Its edges are called *sites*, and $`\mathcal S=E(G)`$. The *medial graph* has vertex set $`\mathcal S`$, with two sites adjacent when they are consecutive around a vertex of $`G`$. It is 4-regular, and its faces correspond to the stars (edge sets around vertices) and the faces of $`G`$. A *mask* is any $`X\subseteq\mathcal S`$. Two quantities are attached to it (Section 2.3):
```math
f_1(X)=|\partial_G X|,\qquad \ell(X)=\tfrac12|\delta(X)|.
```
Here $`\partial_G X`$ is the set of vertices of $`G`$ incident with sites both in and out of $`X`$, and $`\delta(X)`$ is the set of medial edges leaving $`X`$. The quantity $`\ell`$ is called the *order*. Each boundary vertex contributes a positive even number of changes around its star, so $`f_1\le \ell`$. Both functions are symmetric and submodular.

**Steps and the bag-size identity.** The observation behind everything (Section 1.2) is this. If a tree node splits the edges into classes $`A,B,C`$, its bag is the set of vertices incident with at least two classes, and
```math
\text{bag}=\partial_G A\cup\partial_G(A\cup B).
```
So a node of a branch decomposition is the same thing as a *step* $`X\to Y`$ with $`X=A`$, $`Y=A\cup B`$. Colour the sites by $`X`$, $`Y-X`$, $`\mathcal S-Y`$. Let $`d_1`$ be the number of stars that receive two colours and $`d_m`$ the number of medial edges whose ends have different colours. Then (2.1)
```math
d_1=|\partial_G X\cup\partial_G Y|,\qquad 2d_1\le d_m=\ell(X)+\ell(Y-X)+\ell(\mathcal S-Y).
```
A step is *affordable* if $`d_1\le K`$ and $`d_m\le 2K+2`$. A *passage* is a chain $`X_0\subseteq X_1\subseteq\cdots`$, and its steps are the consecutive pairs.

**The disk tree** (Lemma 2.2, taken from the author's earlier preprint [35]; a proof is sketched in the paper). If $`\mathrm{tw}(G)<K`$, there is a branch decomposition on the sites with three properties. Both sides of every tree edge are *disks*, that is, sides of simple cycles in the radial graph. Every tree edge has $`f_1=\ell\le K`$. At every internal node (a *fork*) the interface is three internally disjoint radial paths between two common endpoints, containing at most $`K`$ vertices of $`G`$. Counting spokes gives $`d_m=2d_1+j\le 2K+2`$, where $`j\le2`$ is the number of path endpoints that are original vertices. So **every fork, with its three classes ordered in any way, is an affordable step.**

Figure 2 shows why orders alone do not control bags. All three orders are 4, yet the bag has 5 vertices.

## Why the obvious approach fails, and the idea

For branchwidth, Seymour and Thomas's ratcatcher works because the relevant quantity sits on tree edges: one decides the carving width of the medial graph, whose obstruction (an "antipodality") orients cuts consistently. For treewidth the constraint sits on tree *nodes*. It involves three cuts at once and is not determined by their orders. The inequality $`\mathrm{bw}\le\mathrm{tw}+1\le\tfrac32\mathrm{bw}`$ only gives an approximation.

The treewidth obstruction is a bramble (Theorem 2.4). A bramble of order $`>K`$ orients every mask $`X`$ with $`f_1(X)\le K`$: it says which side "wins". One would like to compute these orientations like the ratcatcher does. There are two obstacles. First, there are exponentially many such masks. Second, a short description of a mask only controls it up to some slack, and the slack fails for cuts whose order is close to $`K`$.

The idea is to split cuts into two kinds at the threshold $`\Lambda=\lfloor(4K+3)/5\rfloor\approx 4K/5`$.

* **Low cuts** ($`\ell\le\Lambda`$) get polynomially many explicit *names*. A name fixes the mask on a bounded number of connected "pins" and leaves the rest free. All low masks fitting a name have the same bramble bit. The algorithm derives, by closure rules, which names must lose.
* **High cuts** never need names. In the disk tree, high edges form vertex-disjoint paths, because three high orders at one fork would exceed $`2K+2`$. A whole high path can be traversed as one passage of affordable steps, adding the low side branches one at a time (Figure 3).

So the algorithm must recognise when a passage of affordable steps, starting from known-losing pieces, reaches a low cut that is not yet known to lose. Section 4 reduces this to one primitive: from a given cut, find a passage of affordable steps ending at a strictly cheaper cut (a *gain*). The rest of the paper (Sections 5–9) is a dynamic program for gains. It stores canonical optimal move orders without their starting sets, and it uses planarity to keep the table polynomial in every round.

## Part I: from treewidth to a reachability question (Sections 2–3)

### Candidates and bramble bits

First run the Seymour–Thomas carving algorithm (Theorem 2.3, cited) on the medial graph with $`h=2K+1`$. If it fails, then $`\mathrm{tw}\ge K`$, since a disk tree would be a carving of width $`\le 2K`$. Otherwise the carving gives a tree decomposition whose bags have size $`\le 3K/2`$, because each bag vertex is counted at least twice among three boundaries of size $`\le K`$ (Section 2.5).

By the easy half of the bramble duality (Section 2.6), any bramble of order $`>K`$ is met by some bag, and that bag must have more than $`K`$ vertices. The bags of size $`>K`$ are the *candidates* $`W`$. Fix a bramble $`\mathcal H`$ of order $`>K`$ met by $`W`$. For a mask with $`f_1(X)\le K`$, some member avoids $`\partial_G X`$, so all its incident edges lie on one side. Set $`y_X=1`$ if that side is $`X`$. These bits are well defined, complementary ($`y_{\mathcal S-X}=1-y_X`$), and monotone under inclusion.

Each vertex of $`W`$ picks an incident site as its *representative*. The *mass* $`\mu(X)`$ counts representatives in $`X`$. If $`X`$ wins, then $`\partial_G X`$ together with the represented vertices of $`W`$ inside $`X`$ meets every member, so
```math
f_1(X)+\mu(X)\le K\implies y_X=0. \tag{2.5}
```

Section 2.7 replaces candidates, keeping at most four per bag, so that small cuts are "well linked":
```math
\ell(X)\le\lambda \implies \min\{\mu(X),\mu(\mathcal S-X)\}\le\ell(X), \qquad \lambda=\lceil\Lambda/2\rceil . \tag{2.6}
```
The search for a violating cycle uses signed crossing counts modulo $`\mu(\mathcal S)`$.

From here on everything is conditional on the *bramble assumption*: the fixed candidate meets some bramble of order $`>K`$.

### Names

> **Lemma 3.1 (Connected pins).** One can list in polynomial time partitions $`\mathcal S=T_0+P^1+\dots+P^q`$ with each $`P^i`$ nonempty and connected, and $`q\le q_{\max}=3500`$, such that: (1) every low disk, and $`\varnothing,\mathcal S`$, is constant on the pins of some listed partition; (2) under the bramble assumption, $`\ell(X),\ell(Y)\le\Lambda`$ and $`X-Y\subseteq T_0`$ imply $`y_X\le y_Y`$; (3) if $`\ell(P),\ell(M)\le\Lambda`$, $`P\subseteq M`$, $`M-P\subseteq T_0`$, and removing any subset of $`T_0`$ from $`M`$ cannot decrease its order, then there is an affordable increasing passage from $`P`$ to $`M`$ whose movements each lie in a mask $`D\subseteq M\cap T_0`$ with $`\ell(D)\le K/4`$ and $`\mu(D)\le 3K/4`$.

For (1), sample centres at spacing about $`K/900`$ along the cycle bounding a low disk, and take the radial graph $`H`$ within distance $`b`$ of them. The faces of $`H`$ are the classes. At most $`2s<3500`$ of the classes are selected as pins, chosen through centroid arguments in a dual tree, and the rest form $`T_0`$. Its pieces ("packets") each have order $`\le a\approx K/900`$ and mass $`\le 3K/4`$.

Item (2) is the point of the construction. It is proved through (3). One moves between $`X`$ and a minimum-order mask $`M`$ with the same pin values, adding packet-sized pieces in a carefully ordered recursion (a second tree $`L`$ on the packets with bound (3.3)). Every step is affordable, with $`d_m\le 2\Lambda+K/18+0.339K<2K`$ (I checked the arithmetic). Every movement lies in a cover of order $`\le K/4`$ and mass $`\le 3K/4`$, which loses by (2.5). Moving losing pieces cannot change a bit, so $`y_X=y_M=y_Y`$. The reason for stopping at $`\Lambda\approx0.8K`$ rather than $`K`$ is visible here: the packet moves need about $`0.4K`$ of slack in $`d_m`$.

A *name* $`\mathcal N`$ is a listed partition together with a 0/1 assignment to its pins, such that the interval $`[P_{\mathcal N},U_{\mathcal N}]`$ contains a low mask. Here $`P_{\mathcal N}`$ is the union of the 1-pins and $`U_{\mathcal N}=P_{\mathcal N}+T_0`$. By (3.1) all low members share one bit $`y_{\mathcal N}`$, and the complementary name has the opposite bit.

### Marks, rules and conflicts

A *mark* on $`\mathcal N`$ asserts $`y_{\mathcal N}=0`$. Marks are created in three ways (Section 3.2).

* **Initialisation.** If some $`Z\supseteq P_{\mathcal N}`$ has $`5\ell(Z)+4\mu(Z)<4(K+1)`$, mark $`\mathcal N`$. This is a minimum cut, and it is sound by (2.5).
* **Cover rule.** If the 0-pins of a marked name can be covered by masks inside upper sets of marked names (or of $`\overline{\mathcal N}`$, assumed losing), with total order $`\le\Lambda`$, then $`\overline{\mathcal N}`$ wins and $`\mathcal N`$ is marked. The justification is that losing sets whose union is everything, with a union of boundaries of size $`\le K`$, would need a common member avoiding all the boundaries, which is impossible.
* **Fork rule.** This searches, by BFS over radial walks with parity constraints, for a theta-shaped interface of total length $`\le 2K+1`$ that splits $`\mathcal S`$ into two known losers and a third part. A single bramble member can then be used to read all three parts, so the third support loses too. This soundness argument is given in the text of Section 3.2. Lemma 3.2 states the converse: the rule does find every such fork with suitable parts.

A *conflict* is a marked name whose complement is also marked. Marks are sound, so a candidate that meets a bramble never reaches a conflict.

A mask is *direct* if it is low and contained in $`U_{\mathcal L}`$ for a marked $`\mathcal L`$. Lemma 3.3 says a connected low mask with $`\ell\le\lambda`$ and $`\mu\le\mu(\mathcal S)/2`$ is direct; the proof uses (2.6) to get $`5\ell+4\mu\le 9\lambda<4(K+1)`$ and then the initialisation rule. Lemma 3.3 also says direct exterior components can be filled in. Lemma 3.4 says two adjacent direct sets whose union is low and forms a cheap fork have a direct union.

### Progress

> **Definition 3.5 (Progress).** Find an affordable passage $`\varnothing=X_0\subsetneq\cdots\subsetneq X_s=Z\subsetneq\mathcal S`$ with $`X_i-X_{i-1}\subseteq D_i\subseteq Z`$ for direct $`D_i`$, where $`Z`$ is low and has a component that is not direct; or report that none exists.

> **Theorem 3.6.** If the problem of Definition 3.5 can be solved in polynomial time, then so can Planar Treewidth.

*Proof.* There are two halves, and each uses different hypotheses.

*A progress passage yields a new sound mark.* Each movement lies in a direct, hence losing, set, and its boundary lies in the boundary of an affordable step, so the movement has a bit. Along the passage the bit is preserved, so $`Z`$ loses. Take a non-direct component $`C`$ of $`Z`$ and fill its direct exterior components to get $`C'`$. One common bramble member reads all these masks, so $`C'`$ loses. $`C'`$ is not direct, because then its low subset $`C`$ would be direct. Mark a name of $`C'`$. This is a genuinely new mark. Since there are polynomially many names, there are polynomially many rounds of "query, mark, close the rules".

*If a candidate has neither conflict nor progress, then $`\mathrm{tw}\ge K`$.* Suppose instead that $`\mathrm{tw}<K`$, and take the disk tree. Root it at a mass centroid. Since $`\mu(\mathcal S)>K`$ and each leaf has mass $`\le 2`$, the root is a fork, and every outward disk has mass $`\le\mu(\mathcal S)/2`$. Consequently every outward disk of order $`\le\lambda`$ is direct by Lemma 3.3. Two facts about high edges ($`\ell>\Lambda`$) come from $`d_m\le 2K+2`$ at a fork. First, no fork has three high edges. Second, a fork with two high edges has third edge of order $`\le 2(K-\Lambda)\le\lambda`$ by (2.3). Hence high edges form vertex-disjoint paths.

We show by induction from the leaves that every low outward disk is direct. Leaves have order 2. At a fork $`F`$ whose outward edge is low there are three cases.

1. If both children are high, then $`F`$'s own disk has order $`\le\lambda`$ and is direct.
2. If both children are low, they are direct by induction. Move one of them: this is a binary step with $`d_m=2\ell\le 2K`$. Then move the other: this step is exactly the fork at $`F`$, which is affordable.
3. If exactly one child is high, follow the high path down to its last fork. There both children are low and direct. Move them, then move the side disks in order back up the path (each has order $`\le\lambda`$ and is direct), and finally the low sibling at $`F`$. Each step after the first has as its three classes the accumulated past, the moving disk, and the rest, which is exactly a fork of the disk tree, so it is affordable.

In cases 2 and 3 every movement is a direct disk inside the final disk, which is connected, proper and low. If the final disk were not direct, this passage would be progress. Hence it is direct.

At the root do the same thing with the three outward disks, or along the maximal high path through the root. Just before the last group $`B_f`$, the state $`\mathcal S-B_f`$ is low and certified, hence direct. But $`B_f`$ is also direct, and two complementary direct masks produce a conflict through the cover rule (Section 3.3). This contradiction shows $`\mathrm{tw}\ge K`$.

Putting the halves together gives the algorithm. If some candidate ends without conflict and without progress, then $`\mathrm{tw}\ge K`$. If the carving succeeds and every candidate reaches a conflict, no bramble of order $`>K`$ exists, so $`\mathrm{tw}<K`$ by Theorem 2.4. $`\square`$

Only the *existence* of the disk tree is used here; the algorithm never sees it.

## Part II: from progress to gains (Section 4)

A progress query involves two unknowns: the endpoint $`Z`$, and a passage to it.

**Choosing $`Z`$.** Theorem 4.10 shows that, if progress exists, the endpoint of minimum price is a disk and is the unique minimiser of the price on an interval $`[P_{\mathcal N},U_{\mathcal N}-\{t_0\}]`$ for some unmarked name $`\mathcal N`$ and some site $`t_0`$. So polynomially many minimum cuts list a set of candidates that includes this endpoint, though not every possible endpoint. The price is $`c(X)=2\omega\ell(X)+f_1(X)`$, with $`\omega`$ large so that order dominates. Minimum cuts for these hypergraph-like prices are computed by Lawler's reduction.

**Projections.** The central tool is uncrossing.

> **Lemma 4.1 (Projections).** Intersecting every state of a passage with a fixed $`Z`$, or uniting every state with $`Z`$, keeps movements permitted, and the step prices satisfy $`d_s(X\cap Z,Y\cap Z)\le d_s(X,Y)+w(Z)-w(Y\cup Z)`$ and $`d_s(X\cup Z,Y\cup Z)\le d_s(X,Y)+w(Z)-w(X\cap Z)`$.

If $`M`$ is the minimum of the price on $`[S,W]`$, the subtracted terms are nonnegative, so projecting a passage onto $`M`$ never raises any step. The paper's example (Figure 4) shows this concretely. Take the path $`s\!-\!a\!-\!c\!-\!b\!-\!t`$ with edge weights $`5,4,1,6`$, $`s`$ fixed old and $`t`$ fixed future. The minimum cut is $`M=\{a,c\}`$, of price 1. Moving $`b,a,c`$ in that order costs $`12,16,11`$; for instance the middle step has $`s,b`$ old, $`a`$ moving and $`c,t`$ future, so all four edges are mixed. Intersecting with $`M`$ and then uniting with $`M`$ gives the order $`a,c,b`$, with costs $`9,5,7`$. The peak drops from 16 to 9.

**Why gains suffice.** Lemma 4.2 consequences: if a gain from $`S`$ reaches some $`W`$, one may jump to the interval minimum $`P'`$ on $`[S,W]`$, and any affordable completion from $`S`$ can be united with $`P'`$ without raising its peak. So the verification loop (Section 4.6) works as follows. Start from the complement $`P=\mathcal S-Z`$. Repeatedly ask for *any* gain under the affordability cap. Advance to the minimum it certifies. Stop when $`P=\mathcal S`$, or when no gain exists, in which case this $`Z`$ is rejected. Each success adds a site, so there are at most $`|\mathcal S|`$ calls per candidate $`Z`$ (Corollary 4.11). What remains is:

> **Definition 4.4 (Marked gain search).** From a connected immutable set $`P_0`$, find a passage to a strictly cheaper state whose steps are all affordable and whose movements each lie in some direct set $`D\subseteq A_0\cap U_{\mathcal N}`$ with $`c(D)\le C_\Lambda`$, or certify that none exists.

**Canonical optimal sweeps.** To do dynamic programming one needs canonical choices. Section 4.1 refines prices lexicographically. Each medial edge gets its own coordinate, and a site code $`\nu(X)=\sum_{v\in X}3^{\mathrm{index}(v)}`$ is appended, so that different comparable states and different steps have different keys. A passage is compared with another by sorting its step keys in decreasing order and comparing the lists lexicographically. The minimiser is the *sorted optimum*.

> **Lemma 4.3 (Canonical gains).** The sorted optimum passes through the interval minimum between any two of its gaps (visited states). From any gap $`S`$, the passage to the first strictly cheaper gap $`R`$ is the *unique* least gain from $`S`$, $`R`$ minimises on $`[S,R]`$, and a sequence of successive least gains is itself the sorted optimum.

This is the structural fact the dynamic program relies on. It makes the "first improvement" from a position independent of where the position came from.

## Part III: the dynamic program for gains (Sections 5–9), summarised

I describe the logic and the role of each piece. I did not verify these sections in detail.

**What the table stores.** Inside a reference sweep, a *crossing* is a contiguous stretch whose two end gaps are cheaper than every interior gap, oriented toward the cheaper end. Write it $`U\rightsquigarrow U+I\to U+I+B_f`$, with $`T`$ the remaining sites. The table stores only the ordered *proper prefix*, the movements on $`I`$, without $`U`$.

Lemma 5.1 splits a crossing at its cheapest interior gap $`M`$ into two smaller crossings. Their prefixes combine as (7.1):
```math
C_1,\ \mathrm{rev}(\pi_L),\ \pi_R ,
```
where $`C_1`$ is the first group of the original crossing.

Here is the paper's example (Figure 6) checked directly. On a path with cut weights $`1002,1006,1003,1009,1008,1001`$ at gaps $`0,\dots,5`$, moving site $`i+1`$ from gap $`i`$ costs the sum of the two adjacent cut weights. The first saving from gap 0 is gap 5, with $`I=\{1,2,3,4\}`$ and $`B_f=\{5\}`$. The cheapest interior gap is 2 (weight 1003). The left crossing runs $`2\rightsquigarrow 0`$, moving 2 then 1, so $`\pi_L=(2)`$ and its omitted last group is $`C_1=\{1\}`$. The right crossing runs $`2\rightsquigarrow5`$, moving $`3,4,5`$, so $`\pi_R=(3,4)`$. Formula (7.1) gives $`1,2,3,4`$, which is correct.

To recombine, one must recover $`C_1`$ and, when reading an entry, the omitted last group. This is done by guessing its ordinary contacts with neighbouring parts from a polynomial list, deleting those edges, and taking the connected component of a guessed seed site.

**Why the table size is the crux.** Rounds are indexed by a rank $`r(m,b)=\lfloor(m-2)^2/4\rfloor+b`$, where $`m`$ is the free size of the reference and $`b`$ the number of sites in the crossing. Binary splits decrease $`b`$. The auxiliary references discussed below have at most $`m-b`$ free sites. So about $`|A_0|^2/4`$ rounds suffice (Section 5.5, Theorem 9.3). With quadratically many rounds, a bound on the new table that is merely polynomial in the old one would compound exponentially. The paper therefore proves that each round's output is bounded by a fixed polynomial in the input alone (Theorem 9.3, "Running time"). Nearly all the machinery serves this claim.

**The ingredients, in order of use.**

* *Extending the order beyond the crossing (Sections 5.3–5.4, 7.2–7.5).* Comparing two candidate orders for the same crossing needs a context-free criterion. The paper therefore extends each order outward with "auxiliary references": the opposite shore is relabelled and time is reversed, using anchors $`X_S`$ found at the nearest step as expensive as the peak (5.3). Lemma 5.2 and the exterior-pressure lemmas (5.3–5.5, Corollary 5.6) show that these extensions can be read from table entries without knowing the free domain. The key claim is Lemma 7.2: the true next departure is the unique least gain even in an enlarged, computable interval $`[J,\widehat N]`$, so extraneous false entries cannot displace it. Lemma 7.5 then shows the whole extended order is the unique least gain from $`P`$ in a modified price $`g`$ (7.9)–(7.10).
* *Uniform component bounds (Section 6, Theorem 6.6).* Every shore of every gap has at most 194 components, and $`I`$ at most 189. The proof must not compound across nested references. It combines erasure arguments (Lemma 4.7), the fact that at most three components of a small shore are disallowed (Lemma 4.8), and Euler-formula counts of label changes around trees (Lemma 6.1). These are organised through two "readings" of the exterior (Section 6.3) and a bound of 81 selected components of the preceding centre (Lemma 6.5).
* *Recovering long contacts (Section 6.5).* Component bounds fix only the branch points of a contact. The rest is recovered as the unique minimiser of an L-convex labelling objective $`\Phi(v+z)`$, by steepest descent with minimum cuts (reproved from Murota). The optimal-group property confines the minimiser to the true group (Lemma 6.7), and the minimiser is determined by boundedly many guessed integers (Lemma 6.8).
* *Bounding boundaries (Section 8).* For each candidate boundary $`\Omega`$ (7.6), a "slit" test (8.1) searches for a gain using the pooled sources. The true boundary passes the test (Lemma 8.1). Any boundary that passes has at most 4750 "violations" against the true one (Theorem 8.2): maximal common segments where the rival extends the old side at both ends. A tree-of-prefixes count (Lemma 8.6) turns this into at most $`a^{10\,291}`$ surviving boundaries, independent of the pool.
* *Selecting orders (Section 9).* Offers are grouped into classes by data with polynomially many values. Within a class, a computable local price is minimised. Lemma 9.2 shows the true offer is among the minimisers, and all minimisers share one order, so each class contributes $`O(n_s^2)`$ entries.

**Correctness of a round** (Theorem 9.3) is then an induction on rank: after round $`i`$ the table contains the true prefix of every requested crossing of rank $`\le i`$. At the end, every entry is tried directly from $`P_0`$, and any passage found is checked for permission, affordability and strict saving. So false entries can never produce a wrong "yes".

## Part IV: from decision to decomposition (Section 10, Appendix)

Binary search on $`K`$ gives $`\mathrm{tw}`$. To construct a decomposition while staying planar, the paper uses the self-reduction of [35], written out in full (Section 10.2). Vertices of current degree $`\le k`$ are eliminated one at a time, keeping the treewidth $`\le k`$. One always succeeds: in a minimum-size optimal decomposition, a vertex exclusive to a leaf bag can be eliminated.

Each trial's filled graph is non-planar, so it is simulated by contracting each eliminated component and replacing it with an $`m`$-column, $`(k+2)`$-row grid attached to its $`m\le k`$ neighbours. In any decomposition of width $`\le k`$, two columns' subtrees must intersect, since otherwise some bag meets all $`k+2`$ disjoint rows. So contracting columns into their attached neighbours recovers the neighbourhood clique. Conversely, a decomposition of the filled graph extends by sweeping rows. I checked this argument; it is correct as written.

The Appendix reproves the bramble duality following Mazoit. The easy direction is the subtree-Helly argument of Section 2.6.

## What is proved here versus cited

Cited and used as black boxes: the Seymour–Thomas carving algorithm (Theorem 2.3); the Arnborg–Corneil–Proskurowski dynamic program for $`K<10\,000`$ (recalled in Section 2.2); Hopcroft–Tarjan triconnectivity and planarity; Lawler's cut reduction. Lemma 2.2 (disk trees) and the self-reduction come from the author's preprint [35], with proofs sketched or given here. The duality theorem is cited and reproved in the Appendix. Much of what follows Lemma 3.1 is new. The paper does, however, attribute several ingredients to earlier work:
- the checkpoint idea behind Lemma 3.1 to [34, 35];
- the sweep inequalities of Lemma 4.1 to [35, Corollary 3.2];
- the parity description in the fork rule to [35];
- the planar self-reduction of Section 10 to [35].

## Notes for careful readers

* **The verification claim (page 1).** The paper says the proof was verified in Lean 4. The document contains no formal artifact and no statement of what was formalised, so this claim cannot be assessed from the paper.
* **Arithmetic I checked and found consistent:**
  * (2.3) and (2.4);
  * $`9\lambda<4(K+1)`$ in Lemma 3.3;
  * $`s<1750`$ and (3.4) in Lemma 3.1;
  * the bound $`d_m\le 1.601K+K/18+0.339K<2K`$ (page 14);
  * the weight total $`K/8+2\Lambda<16K/9`$;
  * Lemma 4.8;
  * the counts 81, 189, 194 (Lemmas 6.5, Theorem 6.6);
  * the final bounds $`4741`$ and $`3937`$, both below 4750 (page 65);
  * $`r(m,b)\le\lfloor m^2/4\rfloor+1`$;
  * the Figure 4 and Figure 6 examples.
* **Steps I filled in (Theorem 3.6, pages 18–19).**
  * The first move from $`\varnothing`$ is affordable because it is a binary step with $`d_m=2\ell\le 2K`$ and $`d_1=f_1\le K`$.
  * Side disks along a high path are direct because Lemma 3.3 needs both $`\ell\le\lambda`$ (from the fork bound) and mass $`\le\mu(\mathcal S)/2`$ (from the centroid rooting).
  * In the case with one high child, the high path must continue downward, because $`F`$'s own edge is low.
* **Not verified: Sections 5–9.** Nearly every lemma here is proved in a few sentences that assert conclusions of multi-case uncrossing arguments. The points on which correctness and polynomiality depend are:
  * that the component bound of Theorem 6.6 does not compound across nested auxiliary references; the text asserts this but it rests on Lemma 6.3 and Lemma 6.5, which I could not fully follow;
  * Lemma 7.2, that extraneous table records cannot beat or tie the true departure in the enlarged interval;
  * Theorem 8.2 and Lemma 8.6, giving a boundary count independent of the pool;
  * Lemma 9.2, retention of the true offer under the computable local price, including the seed-index argument for site codes on distinguished steps.

  The final direct check in Theorem 9.3 guarantees that any reported gain is genuine. So no flaw here can produce a wrongly accepted passage or a wrong answer $`\mathrm{tw}<K`$. The remaining failure modes differ by lemma:
- A flaw in the correctness lemmas would show up as a missed gain, which would make the algorithm wrongly answer $`\mathrm{tw}\ge K`$. These are Lemma 7.2, Lemma 9.2, and the component bounds, whose failure causes trials to be omitted.
- A flaw in the counting results would instead break the polynomial running time. These are Theorem 8.2, Lemma 8.6, and the pool-independent table bound.
* **Lemma 4.3 (page 23).** The proof relies on strict price drops of replayed steps and the cancellation of common keys. I followed the outline but not every case, in particular the claim that "no gap through the predecessor of $`R`$ contains $`M`$".
* **Section 10.1 versus Theorem 3.6.** The summary algorithm marks $`\mathcal N`$ directly after a successful verification, instead of marking a name of the filled component $`C'`$ as in the proof of Theorem 3.6. The paper notes that both are sound. I agree: $`Z`$ is a low member of $`\mathcal N`$ and has been shown to lose.
* I found no outright slips.
