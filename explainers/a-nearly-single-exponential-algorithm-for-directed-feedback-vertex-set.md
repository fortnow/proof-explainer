<!-- {"key": "upload-cdd16c4af807", "title": "A Nearly Single-Exponential Algorithm for Directed Feedback Vertex Set", "authors": "Jongseo Lee", "summary": "The paper gives a deterministic $`2^{k\\log^* k+O(k)}(n+m)`$-time algorithm for Directed Feedback Vertex Set, which removes the $`k!`$ factor present in earlier algorithms. Instead of guessing a topological order of the terminals in iterative compression, it groups the terminals into depth layers of an extremal solution, recovers each interval of layers by reachability from the interval's first layer, and organizes the guessing along a tower-shaped hierarchy of intervals that has $`\\log^* k`$ levels.", "paper_url": "", "date": "2026-12-25", "model": "claude-opus-5-5"} -->
# A Nearly Single-Exponential Algorithm for Directed Feedback Vertex Set

Jongseo Lee

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and why it is interesting

A *feedback vertex set* of a digraph $`D`$ is a vertex set $`X`$ such that $`D-X`$ has no directed cycle. Directed Feedback Vertex Set (DFVS) asks for such a set of size at most $`k`$. The paper proves:

> **Theorem 1.** DFVS can be solved deterministically in $`2^{O(k\log^* k)}(n+m)`$ time.

> **Theorem 2.** The same algorithm runs in $`2^{k\log^* k+O(k)}(n+m)`$ time.

Here $`\log^* x`$ is the least $`i`$ with $`x\le \tau_i`$, where $`\tau_0=1`$ and $`\tau_{i+1}=2^{\tau_i}`$. So $`\tau_1=2`$, $`\tau_2=4`$, $`\tau_3=16`$, $`\tau_4=65536`$, and $`\log^*k\le 5`$ for every $`k`$ one will ever meet.

All earlier FPT algorithms for DFVS paid a factor $`k!`$, which is $`2^{\Theta(k\log k)}`$, for ordering a set of terminal vertices. An open question (attributed to [LSX26]) was whether $`2^{o(k\log k)}n^{O(1)}`$ is possible. This paper answers yes. Under ETH no $`2^{o(k)}n^{O(1)}`$ algorithm exists, so the remaining gap is the $`\log^*k`$ factor in the exponent. The same bounds carry over to Directed Feedback Arc Set (Corollary 10) through a standard reduction from [LRS26].

## Background the reader needs

**Disjoint compression.** Iterative compression reduces DFVS to the following problem. We are given a digraph $`G`$, a set $`W`$ of $`h\le k+1`$ *terminals* such that $`G-W`$ is acyclic, and a budget $`b\le k`$. We must find $`X\subseteq V(G)\setminus W`$ with $`|X|\le b`$ and $`G-X`$ acyclic. Terminals are *protected*, meaning they cannot be deleted. Every cycle of $`G`$ passes through $`W`$. The main technical result is:

> **Proposition 9.** Disjoint compression can be solved deterministically in $`2^{3b\log^* h+O(h+b)}(n+m)`$ time.

Section 6 turns this into Theorem 1 using a cited black box. Theorem 3, quoted from [LRS26], converts a compression routine with running time $`O(\Psi(k)|W_0|(n+m))`$ into a DFVS algorithm with running time $`O(k\Psi(k)(n+m))`$.

**Important separators.** Let $`K`$ be a digraph with protected vertices that include $`x`$ and $`y`$. For an unprotected set $`Q`$, let $`R(Q)`$ be the set of vertices reachable from $`x`$ in $`K-Q`$. The set $`Q`$ is an *$`x`$–$`y`$ separator* if $`y\notin R(Q)`$. A separator $`Z`$ *dominates* $`Q`$ if $`|Z|\le|Q|`$ and $`R(Q)\subseteq R(Z)`$. Informally, $`Z`$ is no larger than $`Q`$ and pushes the cut at least as far from $`x`$. An *important* separator is an inclusion-minimal separator that no other separator dominates strictly. The paper uses the following cited fact (Proposition 4, from [Mar06, CHM13, CCHM15]): every separator is dominated by an important separator, and there are at most $`4^p`$ important separators of size at most $`p`$, which can be enumerated in $`2^{O(p)}(n+m)`$ time.

## The obvious approach and where it breaks

Suppose $`X`$ is a solution. Then $`G-X`$ is acyclic, so the terminals have a topological order in it. If we knew that order, the remaining separation problem could be solved in $`2^{O(k)}n^{O(1)}`$ time; this is the result of [CLL+08], which the paper elsewhere refers to as their skew-separator framework. Guessing the order costs $`h!`$, and that is where the $`k!`$ comes from. Xiong and Xiao [XX25] observed that you only need to know the *last* terminal at each step, but picking the last terminal repeatedly still produces a full ordering, so $`k!`$ remains.

The paper's idea has three parts.

1. **Use a coarse order instead of a total order.** Group the terminals into *depth layers*: a terminal's depth is the largest number of terminals on a path ending at it. Choose a solution that minimizes the total depth. Then the layers can still be cut off one layer at a time by important separators, and the minimality makes the layers rigid: any later solution that respects the layer order has exactly the same depths.
2. **Recover the layers by reachability rather than guessing them.** Take a contiguous block of layers $`[a,c]`$. After everything deeper than $`c`$ has been cut off, and after the block's own deletions are made, the terminals still active that are reachable from the first layer $`L_a`$ are exactly the terminals of the block. This holds even if we restrict attention to any subset $`P`$ of terminals. We do not know the deletions, but the reachable set comes from a small list of at most $`8^{d+s}`$ candidates, where $`d`$ is the number of deletions in the block and $`s`$ is the number of terminals we want. The list size does not depend on $`h`$.
3. **Recurse on nested intervals and recover only starting layers.** Recovering a block's terminals still leaves the problem of distributing them among the block's layers, and that costs factorially much if the layers are tiny. The way out is that recursing into a sub-block only requires the sub-block's *first* layer. So the algorithm builds a hierarchy of intervals whose lengths grow like a tower. At each level it recovers only the first layers of the child intervals, then recurses. There are $`\log^*h`$ levels. At each level the disjoint intervals share the deletion budget $`b`$, so the deletion-dependent cost is $`8^b`$ per level, which gives $`2^{3b\log^* h}`$ in total. The terminal-dependent costs form a convergent series and total $`2^{O(h)}`$.

## Step 1: depth layers of an extremal solution (Section 3.1, Lemma 5)

For a solution $`X`$, write $`u\prec_X v`$ if $`G-X`$ has a path of positive length from terminal $`u`$ to terminal $`v`$. Define $`\mathrm{dep}_X(v)`$ as the largest number of terminals on a path in $`G-X`$ ending at $`v`$. Fix a solution $`X_*`$ that minimizes $`\sum_{v\in W}\mathrm{dep}_X(v)`$ over all solutions. Set $`\rho(v)=\mathrm{dep}_{X_*}(v)`$ and $`L_i=\{v:\rho(v)=i\}`$ for $`1\le i\le H`$. The extremal solution exists only in the analysis; the algorithm never computes it.

A solution $`Y`$ is *compatible* if $`u\prec_Y v`$ implies $`\rho(u)<\rho(v)`$. In particular, two terminals in the same layer cannot reach each other in $`G-Y`$.

> **Lemma 5.** If $`Y`$ is a compatible solution, then $`\mathrm{dep}_Y(v)=\rho(v)`$ for all $`v\in W`$. Consequently, for $`i\le j`$, every terminal of $`L_j`$ is reachable in $`G-Y`$ from some terminal of $`L_i`$.

*Proof.* Take any chain $`v_1\prec_Y\cdots\prec_Y v_t=v`$. Its $`\rho`$-values strictly increase and are positive integers, so $`t\le\rho(v)`$. Hence $`\mathrm{dep}_Y\le\rho`$ pointwise. A strict inequality at any terminal would make the total depth of $`Y`$ smaller than that of $`X_*`$. Since $`Y`$ is a solution (in particular $`|Y|\le b`$), this contradicts the choice of $`X_*`$. So equality holds everywhere.

For the second claim, take $`v\in L_j`$ and a chain of length $`j`$ in $`G-Y`$ ending at $`v`$. Its $`\rho`$-values are $`j`$ strictly increasing positive integers ending at $`j`$, so they are $`1,2,\dots,j`$. The $`i`$-th element lies in $`L_i`$ and reaches $`v`$. $`\square`$

The point of extremality is that the algorithm will repeatedly swap parts of the solution for important separators. Those swaps preserve compatibility. Lemma 5 then says they also preserve the reachability structure of the layers, and that structure is what Step 3 uses.

The reachability is collective. A single terminal of $`L_i`$ need not reach every deeper terminal. In the running example (Figure 1, page 5), terminal $`2\in L_4`$ does not reach $`8`$, but terminal $`4\in L_4`$ does.

## Step 2: cutting off one whole layer at a time (Section 3.2, Lemma 6)

Here the layers are treated as known. The goal is to show that the layers can be cut off from deepest to shallowest, each by an important separator, without losing optimality. The process maintains a deleted set $`C`$ and an active set $`U=\bigcup_{j\le i}L_j`$. Just before processing $`L_i`$, with $`K=G-C`$, it maintains the invariant

```math
(\star)\qquad \text{for every } j>i,\ K \text{ has no positive-length walk from } L_j \text{ to } \textstyle\bigcup_{\ell\le j} L_\ell .
```

Because $`G-W`$ is acyclic, every cycle meets $`W`$. By $`(\star)`$, no cycle passes through an already processed terminal. Therefore every cycle of $`K`$ meets $`U`$.

**The auxiliary graph $`K_{L_i}`$.** Start from $`K-L_i`$. Add a source $`x`$ with an arc to every out-neighbor of $`L_i`$ outside $`L_i`$. Add a sink $`y`$ with an arc from every in-neighbor of $`L_i`$ outside $`L_i`$ and from every vertex of $`U\setminus L_i`$. The vertices $`x`$, $`y`$ and $`W\setminus L_i`$ are protected. Assume $`K`$ has no arc inside $`L_i`$; the algorithm checks this.

Then the $`x`$–$`y`$ separators of $`K_{L_i}`$ are exactly the vertex sets that hit every positive-length walk in $`K`$ from $`L_i`$ back into $`U`$. To see this, follow such a walk until its first return to $`U`$. If it returns to $`U\setminus L_i`$, the last vertex has an arc to $`y`$. If it returns to $`L_i`$, the predecessor of the returning vertex has an arc to $`y`$. Either way the walk yields an $`x`$–$`y`$ path. Consequently, adding a separator to $`C`$ and removing $`L_i`$ from $`U`$ preserves $`(\star)`$.

> **Lemma 6.** Just before processing $`L_i`$, suppose a compatible solution $`Y`$ contains $`C`$. Then some important $`x`$–$`y`$ separator $`Z`$ of $`K_{L_i}`$ and some compatible solution $`Y'`$ satisfy $`C\cup Z\subseteq Y'`$ and $`|Y'|\le|Y|`$.

*Proof (the standard pushing argument).* Acyclicity and compatibility of $`Y`$ together forbid positive-length walks from $`L_i`$ to $`U`$ in $`G-Y`$ (acyclicity is needed for a closed walk returning to its start), so $`S=Y\setminus C`$ is an $`x`$–$`y`$ separator. Let $`R`$ be the set of vertices reachable from $`x`$ in $`K_{L_i}-S`$. Let $`S_0`$ be the set of vertices outside $`R`$ that have an in-neighbor in $`R`$. Each such vertex must lie in $`S`$, otherwise it would be in $`R`$. Also $`y\notin S_0`$, since $`y\notin R`$ and $`y`$ is not deletable. So $`S_0\subseteq S`$ and $`R(S_0)=R`$. Let $`Z`$ be an important separator that dominates $`S_0`$ (Proposition 4), and set $`Y'=(Y\setminus S_0)\cup Z`$. Then $`|Y'|\le|Y|`$.

*Acyclicity of $`G-Y'`$.* The only vertices present in $`G-Y'`$ but not in $`G-Y`$ are the restored vertices $`u\in S_0\setminus Z`$. Each has an in-neighbor in $`R\subseteq R(Z)`$, so $`x`$ reaches $`u`$ in $`K_{L_i}-Z`$. Suppose $`u`$ could reach $`U`$ in $`K-Z`$. Following that path to its first vertex in $`U`$ gives an $`x`$–$`y`$ path in $`K_{L_i}-Z`$, by the same case analysis as above. That is impossible. So no walk in $`G-Y'`$ that ends in $`U`$ uses a restored vertex, and every such walk already exists in $`G-Y`$. Every cycle of $`K`$ meets $`U`$, so every cycle of $`G-Y'`$ would be such a walk. Hence $`G-Y'`$ is acyclic.

*Compatibility of $`Y'`$.* Suppose $`u\prec_{Y'}v`$. If $`v\in U`$, the witnessing path ends in $`U`$ and so exists in $`G-Y`$, which gives $`\rho(u)<\rho(v)`$. If $`v\notin U`$, then $`v\in L_j`$ for some $`j>i`$. If we had $`\rho(u)\ge j`$, the path would be a walk from $`L_{\rho(u)}`$ into a layer of index at most $`\rho(u)`$, which $`(\star)`$ forbids. $`\square`$

Start from $`Y=X_*`$, which is trivially compatible, and apply Lemma 6 for $`i=H,H-1,\dots,1`$. This produces pairwise disjoint important separators $`Z_H,\dots,Z_1`$. Their union $`C_*`$ satisfies $`|C_*|\le|X_*|\le b`$, and $`(\star)`$ then holds for all $`j\ge1`$. So $`C_*`$ is a compatible solution, and in particular Lemma 5 applies to it.

Figure 2 (page 7) shows a concrete swap. At $`i=7`$, the extremal solution deletes $`\alpha`$, so $`S_0=\{\alpha\}`$. The important separator $`\{\beta\}`$ dominates it and reaches strictly more, namely $`\{x,12,\alpha\}`$.

## Step 3: an interval is determined by its first layer and its own deletions (Lemma 7)

The algorithm does not know the layers. For an interval $`J=[a,c]`$, write $`W_J=\bigcup_{j\in J}L_j`$, $`Z_J=\bigcup_{j\in J}Z_j`$, $`C_{>c}=\bigcup_{j>c}Z_j`$ and $`U_c=\bigcup_{j\le c}L_j`$. At the moment the algorithm enters $`J`$, it has deleted $`C_{>c}`$ and the active set is $`U_c`$.

> **Lemma 7.** For every interval $`J=[a,c]`$ and every $`P\subseteq W`$,
> ```math
> \mathrm{Reach}_{G-(C_{>c}\cup Z_J)}(L_a)\cap U_c\cap P \;=\; W_J\cap P .
> ```

*Proof.* Note that $`C_{>c}\cup Z_J=C_{>a-1}`$. Apply Lemma 5 to the compatible solution $`C_*`$: $`L_a`$ reaches every terminal of every deeper layer in $`G-C_*`$, and therefore also in the larger graph $`G-C_{>a-1}`$. In the other direction, $`(\star)`$ holds right after $`L_a`$ is processed, so $`L_a`$ has no positive-length walk to any layer of index at most $`a`$. Hence the reachable terminals are exactly $`\bigcup_{j\ge a}L_j`$. Intersecting with $`U_c`$ leaves exactly $`W_J`$, and intersecting with $`P`$ finishes the proof. $`\square`$

The freedom to choose $`P`$ is what later lets the algorithm recover only a sparse subset of the interval's terminals, namely the starting layers of its children.

## Step 4: a short candidate list, independent of the number of terminals (Lemma 8)

The algorithm knows $`L_a`$, the current graph $`K=G-C_{>c}`$, and $`T=U_c\cap P`$, but not $`Z_J`$. It does know $`d=|Z_J|`$ and $`s=|W_J\cap P|`$, because these sizes are guessed up front.

> **Lemma 8.** Let $`S,T`$ be protected vertex sets in $`K`$. There is a family $`\mathcal L(K,S,T,s,d)`$ of at most $`8^{d+s}`$ $`s`$-subsets of $`T`$, computable in $`2^{O(d+s)}(n+m)`$ time, that contains every set $`\mathrm{Reach}_{K-Z}(S)\cap T`$ of size $`s`$ with $`Z`$ unprotected and $`|Z|\le d`$.

*Proof.* Add a source $`x`$ with arcs to $`S`$, a sink $`y`$, and for each $`t\in T`$ a private unprotected *gate* $`g_t`$ with arcs $`t\to g_t\to y`$. If $`B=\mathrm{Reach}_{K-Z}(S)\cap T`$ has size $`s`$, then $`Q=Z\cup\{g_t:t\in B\}`$ is an $`x`$–$`y`$ separator of size at most $`p=d+s`$: the only arcs into $`y`$ come from gates, and the only reachable gates are those of $`B`$. Let $`Q^*`$ be an important separator dominating $`Q`$. Domination gives $`B\subseteq R(Q)\subseteq R(Q^*)`$.

Every terminal $`t\in R(Q^*)`$ has its gate in $`Q^*`$, since otherwise $`t\to g_t\to y`$ would be an $`x`$–$`y`$ path. So $`R(Q^*)`$ contains at most $`p`$ terminals. Define the family as all $`s`$-subsets of $`R(Q^*)\cap T`$, over all important $`Q^*`$ of size at most $`p`$. Its size is at most $`4^p\binom{p}{s}\le 4^p2^p=8^{d+s}`$. $`\square`$

The gates convert "which terminals are reachable" into "which separator was used". Since $`Q^*`$ contains a gate for every reachable terminal, an important separator of size $`p`$ can never reach more than $`p`$ terminals. That is why the bound does not depend on $`|T|`$.

Figure 4 (page 9) works this out with $`S=L_6=\{5\}`$, $`T=\{4,5,9,10,12\}`$ and $`d=2`$. The true $`B=\{5,9,10,12\}`$ appears among the five 4-subsets generated by one important separator of size 5.

## Step 5: the nested-interval recursion (Section 5, Proposition 9)

### Outer guesses
The algorithm first guesses the layer widths $`w_1,\dots,w_H`$. These form a composition of $`h`$, so there are $`2^{h-1}`$ choices, and the guess also fixes $`H`$. It then guesses the separator sizes $`z_j=|Z_j|`$, which have sum at most $`b`$; there are at most $`2^{h+b}`$ choices. Together these determine $`d_J=\sum_{j\in J}z_j`$ for every interval $`J`$. The case $`H=1`$ is handled directly with one important-separator guess. Assume $`H\ge2`$ from now on.

### The hierarchy
Set $`t_i=\tau_i^2`$, so $`t_0=1`$, $`t_1=4`$, $`t_2=16`$, $`t_3=256`$, and so on. Let $`\mu`$ be the least $`i\ge1`$ with $`t_i\ge H`$. Since $`t_i\ge\tau_i`$ and $`H\ge2`$, we get $`\mu\le\log^*H\le\log^*h`$.

Fix an offset $`r<t_{\mu-1}`$. The level-$`\mu`$ interval is $`[1,H]`$. For $`i<\mu`$, the level-$`i`$ intervals start at $`1`$ and at every $`j\equiv r\pmod{t_i}`$. All $`t_i`$ are powers of two, so $`t_i\mid t_{i+1}`$. Hence every level-$`(i+1)`$ boundary is also a level-$`i`$ boundary, and the intervals nest. Level 0 consists of singletons.

Example (Figure 5, page 11): $`H=18`$, $`r=3`$, $`\mu=3`$. Level 2 is $`[1,2],[3,18]`$. Level 1 is $`[1,2],[3,6],[7,10],[11,14],[15,18]`$.

Let $`A_i=\bigcup\{L_j: j\equiv r \pmod{t_i}\}`$ be the union of the level-$`i`$ starting layers, apart from $`L_1`$ when $`1\not\equiv r`$. Let $`a_i=|A_i|`$. These sets are nested: $`W=A_0\supseteq A_1\supseteq\cdots`$.

### Why $`t_i=\tau_i^2`$, and how the offset is chosen
A level-$`(i+1)`$ interval contains at most $`t_{i+1}/t_i\le\tau_{i+1}^2=2^{2\tau_i}`$ level-$`i`$ starting indices. So assigning one recovered vertex of $`A_i`$ to its starting layer costs $`2\tau_i`$ bits, and level $`i`$ costs $`2\tau_ia_i`$ bits in total.

To make $`\sum_i\tau_ia_i`$ small, average over $`r`$. If $`r`$ is uniform in $`\{0,\dots,t_{\mu-1}-1\}`$, then $`r\bmod t_i`$ is uniform because $`t_i\mid t_{\mu-1}`$, so $`\mathbb E[a_i]=h/t_i`$. Taking the minimizing $`r`$, which is computed deterministically from the widths, gives

```math
\sum_{i<\mu}\tau_i a_i\;\le\; h\sum_{i<\mu}\frac{\tau_i}{t_i}\;=\;h\sum_{i<\mu}\frac1{\tau_i}\;\le\;2h. \qquad (1)
```

With $`t_i=\tau_i`$ instead, every term would be about $`h`$, and the total would be $`h\log^*H`$. Squaring makes the series converge, while still keeping the number of levels at $`\log^*`$ and the per-vertex labelling cost at $`O(\tau_i)`$.

The algorithm also guesses the nested sets $`A_1\supseteq\cdots\supseteq A_{\mu-1}`$ as plain sets, without assigning them to layers. This costs $`\prod_i\binom{a_{i-1}}{a_i}\le 2^{\sum a_i}\le 2^{2h}`$ by (1), as computed in (2).

### The procedure (Algorithm 1, page 12)
A call $`\mathrm{Solve}(i+1,a,c,S_{\rm in})`$ handles the level-$`(i+1)`$ interval $`J=[a,c]`$, where $`S_{\rm in}`$ is the guessed $`L_a`$. It does the following.

- It recovers $`S=A_i\cap W_J`$, the union of the starting layers of $`J`$'s children. If $`a>1`$, it branches over the family $`\mathcal L(G-C,S_{\rm in},U\cap A_i,s_J,d_J)`$, where $`s_J=\sum_{j\in J,\,j\equiv r}w_j`$ (line 7). If $`a=1`$, the active set on a correct branch is exactly $`W_{[1,c]}`$, so it takes $`S=A_i\cap U`$ directly (line 5).
- It guesses how $`S`$ splits into the layers $`L_j`$, for the indices $`j\in J`$ with $`j\equiv r\pmod{t_i}`$, with the prescribed widths. It aborts if the guess is inconsistent with $`S_{\rm in}`$ (line 9).
- It visits the children from deepest to shallowest. A child is either a recursive call that receives its starting layer, or, at level $`0`$, a singleton layer, for which the algorithm branches over important separators of size $`z_{a'}`$ in $`(G-C)_{L_{a'}}`$ (lines 12–14).

At the end, line 2 checks that $`C`$ is a solution. This makes the algorithm sound regardless of which guesses were made.

### Completeness
Fix the true layers and separators from Steps 1–2, and the outer branch with the true widths, sizes, offset and sets $`A_i`$. The claim is proved by induction on the level. If $`\mathrm{Solve}(i+1,a,c,S_{\rm in})`$ is entered with $`(C,U)=(C_{>c},U_c)`$ and $`S_{\rm in}=L_a`$ when $`a>1`$, then some branch leaves with $`(C,U)=(C_{>a-1},U_{a-1})`$.

For $`a>1`$, apply Lemma 7 with $`P=A_i`$. It shows that $`A_i\cap W_J=\mathrm{Reach}_{K-Z_J}(L_a)\cap(U_c\cap A_i)`$ with $`K=G-C_{>c}`$ and $`|Z_J|=d_J`$. Lemma 8 therefore puts this set in the family. One branch of line 9 assigns its vertices to their true layers. The children are then entered in decreasing order with the correct state and the correct starting layer. At level 0, Lemma 6 guarantees that the true $`Z_{a'}`$ is among the important separators enumerated. Applying the claim at the root yields $`C_*`$.

### Counting
All step bounds depend only on the outer guesses, so the number of leaves of the branching tree is at most the product of the per-step bounds. The factors are:

- Layer assignment in line 9: $`\prod_{i<\mu}2^{2\tau_ia_i}\le 2^{4h}`$, using $`\sum_J s_J=a_i`$ at each level and (1).
- Singleton separators: $`\prod_j4^{z_j}\le 4^b`$.
- Candidate families. At level $`i+1`$ the intervals are disjoint, so $`\sum_Jd_J\le b`$ and $`\sum_Js_J\le a_i`$. The level therefore contributes at most $`8^{b+a_i}`$. Over all levels this gives
```math
\prod_{i<\mu}8^{\,b+a_i}\;\le\;2^{3b\mu+3\sum_i a_i}\;\le\;2^{3b\log^*h+6h}.
```

There are $`O(\mu H)=O(h^2)`$ steps per branch, each taking $`2^{O(h+b)}(n+m)`$ time. Including the outer guesses, the total is $`2^{3b\log^*h+O(h+b)}(n+m)`$, which proves Proposition 9.

The structure of this bound is the core of the paper. The deletion budget is paid once per level and never multiplies across levels, because sibling intervals have disjoint deletion sets. Everything that depends on the terminals is summed using (1).

## Step 6: from compression to DFVS (Section 6)

Self-loop vertices are forced into the solution and removed first. Given a feedback vertex set $`W_0`$ of size at most $`k+1`$, the algorithm tries all $`2^{k+1}`$ intersections $`I`$ and runs Proposition 9 on each, with $`h\le k+1`$ and $`b\le k`$. Since $`\log^*(k+1)\le\log^*k+1`$, one compression costs $`2^{3k\log^*k+O(k)}(n+m)`$.

For linear dependence on $`n+m`$, the paper feeds this into the cited Theorem 3 ([LRS26]). For each budget $`k'=0,1,\dots,k`$ in turn, it inserts the vertices of $`W_0`$ one at a time and compresses whenever the current solution reaches size $`k'+1`$. The first budget that succeeds yields a minimum solution.

With $`\Psi(k)=2^{3k\log^*k+ck}`$, the conditions $`\Psi(k)\ge k`$ and $`\Psi(k)\ge2\Psi(k-1)`$ hold because $`\log^*`$ is nondecreasing and $`c\ge1`$. These conditions make the sum over budgets geometric. Theorem 3 then gives $`O(k\Psi(k)(n+m))`$, which proves Theorem 1.

## The sharper count: Theorem 11 and Theorem 2 (Appendix A)

The factor $`3b`$ comes from $`8^{d+s}=4^p\cdot2^p`$. Appendix A shows that the same family is much smaller.

> **Theorem 11.** For $`s\ge1`$ and $`p=d+s`$, $`|\mathcal L(K,S,T,s,d)|\le 2^{p+1}\binom{2p}{s}`$, so $`|\mathcal L|\le 2^{d+O(s\log(2p/s))}`$.

The algorithm does not change. Only the analysis of its branching factor improves.

### What the proof uses about a member $`B\in\mathcal L`$
Build the vertex-split unit-capacity network: $`v_{\rm in}\to v_{\rm out}`$ for each vertex, arcs $`u_{\rm out}\to v_{\rm in}`$, arcs $`x\to u_{\rm in}`$ for $`u\in S`$, and a *marked* arc $`t_{\rm out}\to y`$ labelled $`t`$ for each $`t\in T`$. Let $`c_0(Y)`$ be the number of arcs leaving $`Y`$.

The separator $`Q^*`$ that generated $`B`$ corresponds to deleting at most $`p`$ arcs. Let $`R`$ be the set of vertices still reachable from $`x`$ after these deletions. Then:

- (R1) $`R`$ is reachable from $`x`$ inside $`R`$, and $`y\notin R`$.
- (R2) $`c_0(R)\le p`$.
- (R3) $`t_{\rm out}\in R`$ for all $`t\in B`$.

Only this witness $`R`$ is used. The importance of $`Q^*`$ plays no role beyond $`|Q^*|\le p`$.

### A single random process, independent of $`B`$
Let $`c(Y)`$ count the surviving arcs leaving $`Y`$. The function $`c`$ is submodular, so among the sets containing a given set and avoiding $`y`$, there is a unique *largest* minimizer of $`c`$.

Start with $`A`$ equal to the largest minimizer of $`c`$ containing $`x`$, and set $`\lambda_0=c(A)`$. Repeat while some surviving arc $`e=(u,v)`$ leaves $`A`$, taking the first such arc in a fixed order:

- If $`e`$ is marked, record its label in $`M`$ and erase $`e`$.
- Otherwise, let $`A'`$ be the largest minimizer containing $`A\cup\{v\}`$, and let $`\Delta=c(A')-c(A)`$. Erase $`e`$ with probability $`\Delta/(1+\Delta)`$; otherwise set $`A\leftarrow A'`$.

The process maintains the invariant (†): every strict superset of $`A`$ that avoids $`y`$ has a strictly larger cut. Erasing a boundary arc lowers $`c(A)`$ by exactly one and every other cut by at most one. Moving to a largest minimizer restores (†). Consequently $`\Delta\ge1`$. An unmarked step changes $`\lambda=c(A)`$ by $`-1`$ or $`+\Delta`$, with expected change $`0`$. The process ends with $`\lambda=0`$.

### The guided process for a fixed $`B`$
Modify the process so that it always expands, rather than erases, when both endpoints of $`e`$ lie in $`R`$. Then no arc inside $`R`$ is ever erased. By (R1) the final $`A`$ contains $`R`$, and by (R3) every marked arc of $`B`$ was erased, which means it was recorded. So $`B\subseteq M`$ on every run of the guided process.

Let $`D_F`$ be the total $`\Delta`$ over forced expansions. The key estimate is $`D_F\le p-\lambda_0`$, proved with the potential $`\Phi(A)=c_0(R\cap A)`$.

First, erased arcs affect $`c_0`$ and $`c`$ of $`R\cap A`$ and of $`R\cap A'`$ identically. Their tails lie in $`A`$, and their heads are outside $`R`$ whenever their tails are inside $`R`$. Hence $`\Phi(A')-\Phi(A)=c(R\cap A')-c(R\cap A)`$. By submodularity this is at least $`c(A\cup(R\cap A'))-c(A)`$, which is nonnegative by (†). At a forced expansion, $`v\in R\cap A'`$, so minimality of $`A'`$ improves the lower bound to $`\Delta`$.

Finally, $`\Phi`$ starts at least $`\lambda_0`$, because $`R\cap A_{\rm init}`$ is a set separating $`x`$ from $`y`$. It ends at $`c_0(R)\le p`$. This gives $`D_F\le p-\lambda_0`$.

Summing the expected changes of $`\lambda`$ gives $`\mathbb E[|M|]=\lambda_0+\mathbb E[D_F]\le p`$. By Markov's inequality, the guided process has $`|M|\le2p`$ with probability at least $`1/2`$.

### Transferring back to the unguided process
The original process differs from the guided one only at forced steps, where it expands with probability $`1/(1+\Delta)\ge2^{-\Delta}`$. So each guided execution has probability under the original process at least $`2^{-D_F}\ge2^{-p}`$ times its guided probability. Hence $`\Pr(B\subseteq M,\ |M|\le2p)\ge2^{-p-1}`$.

The original process does not depend on $`B`$. Summing over $`B\in\mathcal L`$,

```math
2^{-p-1}|\mathcal L|\;\le\;\mathbb E\Big[\mathbf 1_{|M|\le 2p}\,\#\{B\in\mathcal L: B\subseteq M\}\Big]\;\le\;\binom{2p}{s}.
```

### Plugging into Algorithm 1
Write $`\log N_J\le d_J+O(s_J+s_J\log(1+d_J/s_J))`$ for the size of the family at interval $`J`$. The elementary inequality $`1+x\le\tau_ie^{x/\tau_i}`$ gives $`\log N_J\le d_J+O(\tau_is_J+d_J/\tau_i)`$. Summing over the disjoint intervals at a level and then over the levels gives

```math
b\mu+O\Big(\sum_i\tau_ia_i+b\sum_i 1/\tau_i\Big)\;\le\; b\log^*h+O(h+b),
```

using (1). Repeating Section 6 with $`\Psi(k)=2^{k\log^*k+ck}`$ proves Theorem 2.

A small instance is drawn in Figure 6 (page 18). There $`\lambda_0=1`$, one forced expansion has $`\Delta=1`$, and $`\mathbb E|M|=2=\lambda_0+D_F`$.

## Notes for careful readers

- **Section 3.2, page 6, separators versus walks.** I supplied two cases that the paper leaves implicit. If $`L_i`$ has an out-neighbor in $`U\setminus L_i`$, then $`x\to v\to y`$ passes through a protected vertex and no separator exists. This is consistent, because no compatible solution can exist in that situation. The check "no arc inside $`L_i`$" is what rules out a walk that returns to $`L_i`$ in one step.
- **Lemma 6 proof, page 6.** The facts $`S_0\subseteq S`$ and $`y\notin S_0`$, and the case $`v\notin U`$ of the compatibility argument, are stated briefly in the paper. I expanded them as above and found them correct.
- **Lemma 7, page 7.** The proof applies Lemma 5 to $`C_*`$, which requires $`C_*`$ to be a compatible solution of size at most $`b`$. This is established at the end of Section 3.2. It is a dependency, not a gap.
- **Algorithm 1, line 7, page 12.** The protected set passed to Lemma 8 is not specified. Taking $`W\cap V(G-C)`$ works: it contains $`S\cup T`$, and the true $`Z_J\subseteq V\setminus W`$ is unprotected, which is what completeness needs. Similarly, the completeness induction implicitly also tracks that the guessed $`L_j`$ on the good branch equal the true layers.
- **Theorem 11 proof, page 17.** I wrote out why erased arcs contribute equally to $`c_0`$ and $`c`$ of $`R\cap A`$ and of $`R\cap A'`$; the paper compresses this into one sentence. As noted, the proof uses only the existence of a witness $`R`$ with $`c_0(R)\le p`$, and not the importance of $`Q^*`$.
- **Cited results not checked here.** The $`4^p`$ bound and the $`2^{O(p)}(n+m)`$ enumeration of directed important separators with protected vertices (Proposition 4); the exact hypotheses of the recursive compression theorem (Theorem 3, [LRS26]); the DFAS-to-DFVS reduction (Corollary 10); and [BCR18, Theorem 2], used in the Remark on $`s=1`$. That Remark is not used by Theorems 1 or 2.
- **Small point.** The bound $`\mu\le\log^*H`$ needs $`H\ge2`$, since $`\mu\ge1`$ by definition. The paper handles $`H=1`$ separately, so nothing breaks.

Apart from these, I found nothing that looks like an error. I checked each step listed above, but this is a reading of the proof, not a formal verification.
