<!-- {"key": "arxiv-1512.03547", "title": "Graph Isomorphism in Quasipolynomial Time", "authors": "László Babai", "summary": "The paper shows that String Isomorphism under a permutation group, and with it Graph Isomorphism, can be solved in time $`\\exp((\\log n)^{O(1)})`$. It refines Luks's group-theoretic recursion. The one configuration Luks's method cannot handle, a large alternating or symmetric group acting on $`t`$-subsets, is attacked with \"local certificates\" on logarithmic-size subsets of the domain, and the certificates rest on a new group-theoretic fact, the Unaffected Stabilizer Theorem. When local certificates do not finish the job, a combinatorial partitioning procedure takes over, and the paper shows that this procedure can fail only on Johnson schemes.", "paper_url": "https://arxiv.org/abs/1512.03547v2", "date": "2026-12-27", "model": "claude-opus-5-5"} -->
# Graph Isomorphism in Quasipolynomial Time

László Babai

*An AI-written explainer of [the paper](https://arxiv.org/abs/1512.03547v2). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and why it is the right statement

The paper works with **String Isomorphism (SI)**. The input is a permutation group $`G\le S(\Omega)`$, given by generators, together with two strings $`x,y:\Omega\to\Sigma`$. Permutations act on strings by $`x^\sigma(u^\sigma)=x(u)`$. The task is to compute
```math
\mathrm{Iso}_G(x,y)=\{\sigma\in G:\ x^\sigma=y\}.
```
This set is either empty or a right coset of the group $`\mathrm{Aut}_G(x)=\mathrm{Iso}_G(x,x)`$, so it can be output as a generating set plus one coset representative (Def. 3.1.2). The paper writes the strings in Fraktur; I write them as $`x,y`$.

> **Theorem 1.1.1 / 1.1.3.** SI can be solved in time polynomial in $`n=|\Omega|`$ and quasipolynomial in the length of the largest orbit of $`G`$.

Graph Isomorphism is the special case where $`G=S_n`$ acts on the $`\binom n2`$ unordered pairs and the strings are the adjacency vectors. Corollary 1.1.2 therefore follows. The previous record, $`\exp(\tilde O(\sqrt n))`$, had stood since 1983.

SI is the right generalization because it lets the group shrink during the recursion. Every reduction step replaces $`G`$ by a subgroup or a coset, and the strings by shifted copies. Graphs, by contrast, would have to be rebuilt at every step.

## Luks's framework and where it stops

Three identities drive the whole algorithm. Each is an exact equality of sets.

1. **Union over cosets** (Prop. 3.1.6). If $`G=\bigcup_\sigma H\sigma`$, then $`\mathrm{Iso}_G(x,y)=\bigcup_\sigma \mathrm{Iso}_H(x,y^{\sigma^{-1}})\sigma`$. Passing to a subgroup of index $`s`$ costs a factor $`s`$.
2. **Chain Rule** (Prop. 3.1.7). With windows $`\Delta\subseteq\Omega`$ (Def. 3.1.3), first solve the problem on one $`G`$-invariant window. The answer is a coset $`G_1\sigma`$. Then continue on the next window inside $`G_1\sigma`$.
3. **Strong Luks reduction** (Thm. 3.1.8). Suppose $`G`$ is transitive with block system $`\{B_1,\dots,B_m\}`$, the induced action on blocks is $`\bar G`$, and $`N`$ is its kernel. Then the problem reduces to $`m|\bar G|`$ instances on the blocks, each of size $`n/m`$.

Taking a minimal block system makes $`\bar G`$ primitive. The recursion is cheap as long as $`|\bar G|`$ is at most $`m^{O(\log m)}`$. Using CFSG, Cameron (Thm. 3.2.3) showed that larger primitive groups are essentially Johnson groups: $`A_m^{(t)}`$ or $`S_m^{(t)}`$, the alternating or symmetric group acting on the $`\binom mt`$ $`t`$-subsets of an $`m`$-set. Theorem 3.2.1 and Procedure Reduce-to-Johnson (Sec. 3.3) handle the rest at a factor of at most $`n`$.

So the hard case, which the paper calls the **Johnson case** (Def. 3.4.1), looks like this. $`G`$ is transitive and has a **giant representation** $`\varphi:G\to S(\Gamma)`$, meaning $`G^\varphi\ge A(\Gamma)`$, with $`|\Gamma|=m`$ at least polylogarithmic (Master Algorithm, line 2, uses $`m>(\log n)^3`$). The obvious step is to enumerate $`\bar G`$, but that costs $`m!`$, which can be $`\exp(n^{\Omega(1)})`$.

## The cost model

The analysis rests on one observation (Sec. 1.1.2). If $`f(n)\le q(n)f(9n/10)`$ with $`q`$ quasipolynomial, then $`f(n)\le q(n)^{O(\log n)}`$, which is again quasipolynomial. A step may therefore branch $`q`$ ways, its **multiplicative cost**, provided it shrinks the problem by a constant factor.

In the Johnson case, "shrink" can mean either of two things. The algorithm may shrink $`n`$, or it may shrink the Johnson parameter $`m=|\Gamma|`$ without increasing $`n`$. This gives recurrence (v) of Sec. 3.4:
```math
T_{\mathrm{Jh}}(x,y)\le q_1(x)\bigl(T(4x/5)+T_{\mathrm{Jh}}(x,0.9y)\bigr),
```
and the solution is $`T(n)=q_1(n)^{O(\log^2 n)}`$, which is Eq. (22).

What turns a structure into shrinkage? Suppose the algorithm finds, canonically, one of the following on $`\Gamma`$: a coloring with no class above $`4m/5`$, an equipartition, or a Johnson scheme $`J(m',t')`$ on most of $`\Gamma`$. Procedure Align (Sec. 11.1) then computes an isomorphism between the structures for $`x`$ and for $`y`$, which is easy for these structure types. It shifts $`y`$ by that isomorphism and replaces $`G`$ by $`\varphi^{-1}(\mathrm{Aut}(\mathcal X(x)))`$.

A coloring of $`\Gamma`$ colors the $`t`$-subsets and hence the standard blocks of $`\Omega`$. By the binomial inequality (Prop. 5.2.3, Lemma 5.2.1), either every resulting class of $`\Omega`$ has size at most $`2n/3`$, or one dominant class corresponds to a part $`\Delta`$ with $`|\Delta|>2m/3`$. On that window, the group acts as a giant on a smaller set:
- $`\Delta`$ itself if only a coloring was found;
- the set of blocks, of size at most $`m/2`$, for an equipartition;
- $`\Gamma'`$ with $`|\Gamma'|<1+\sqrt{2m}`$ for a Johnson scheme $`J(\Gamma',t')`$ (Sec. 11.2).

That is the whole bookkeeping. Everything else exists to produce such a structure at quasipolynomial multiplicative cost.

## The idea in one paragraph

Fix a test set $`A\subseteq\Gamma`$ of size $`k=\Theta(\log n)`$. Call $`A`$ **full** if the automorphisms of $`x`$ induce at least $`A(A)`$ on $`A`$ (Def. 10.1.2). Deciding fullness looks global, since it concerns automorphisms of the entire string. The paper shows it can be decided by recursive calls on pieces of size $`n/k`$, and that a positive answer comes with genuine global automorphisms.

Aggregate over all $`\binom mk`$ test sets. The certified automorphisms generate a group $`F`$. If $`F`$ acts as a giant on most of $`\Gamma`$, then the symmetry is verified directly (Sec. 9). If $`F`$ has a useful orbit structure, that structure partitions $`\Gamma`$. If $`F`$ fixes most of $`\Gamma`$, then the non-fullness certificates assemble into a canonical $`k`$-ary relational structure on $`\Gamma`$ with little symmetry.

A purely combinatorial engine, the Design Lemma followed by Split-or-Johnson, turns any such structure into a coloring, an equipartition, or a Johnson scheme, at quasipolynomial cost. Every outcome shrinks $`\Gamma`$ or $`n`$.

## Why correctness is easy and running time is hard

This point matters most when asking whether the proof can be simplified, so it comes before the proofs.

The output of the algorithm is correct as long as every step is one of four kinds:

- an exact union over cosets (Prop. 3.1.6 and Thm. 3.1.8);
- an exact union over individualization choices (Eq. (9), Prop. 4.0.5);
- a **canonical** construction, meaning one compatible with all isomorphisms in the category at hand (Sec. 4), so that $`\mathrm{Iso}(\mathcal X,\mathcal Y)=\mathrm{Iso}(\mathcal X',\mathcal Y')`$ (Eq. (8), Eq. (10));
- a rejection made because some canonical invariant differs between $`x`$ and $`y`$.

"Canonical relative to a choice" with multiplicative cost $`s`$ (Def. 4.0.4) means the following. Fix one choice $`X'`$ on the $`x`$ side. Range over all $`s`$ choices $`Y'`$ on the $`y`$ side. The union of the resulting isomorphism sets is exactly $`\mathrm{Iso}(X,Y)`$ (Prop. 4.0.5).

Where the paper invokes a deep theorem to assert a property of a computed object, that property can almost always be checked in polynomial time:
- that $`K(A)^A\ge A(A)`$ in Claim 10.1.6;
- that $`F^C`$ is a giant in Sec. 10.2, step 2b1;
- that a Johnson group was found.

An implementation could test each such claim and halt with an error if it failed. The theorems then guarantee that the error never happens and that the recursion is short.

On this reading, correctness reduces to canonicity bookkeeping. The Unaffected Stabilizer Theorem, Cameron's classification, the Design Lemma and Split-or-Johnson enter only the running-time proof. This is the main sense in which the correctness argument can be simplified substantially.

The running-time argument does not simplify in the same way. Its genuinely necessary pieces are:
- the Unaffected Stabilizer Theorem and the Affected Orbit Lemma (Sec. 8);
- the Design Lemma (Sec. 6);
- Split-or-Johnson (Sec. 7).

Cameron's theorem is avoidable (Sec. 13.1), and some smaller steps can be bypassed. I return to this at the end.

## The group-theoretic core: affected points (Section 8)

Let $`\varphi:G\to S_k`$ be a giant representation. A point $`x\in\Omega`$ is **affected** if $`G_x^\varphi\not\ge A_k`$ (Def. 8.3.4). Write $`n_0`$ for the length of the largest orbit of $`G`$.

A small example shows the dichotomy. Let $`G=S_k\times H`$ act on $`\Omega_1\sqcup\Omega_2`$, with $`S_k`$ acting naturally on $`\Omega_1=[k]`$ and $`H`$ acting on $`\Omega_2`$. Let $`\varphi`$ be the projection onto $`S_k`$.
- A point $`i\in\Omega_1`$ has stabilizer image $`S_{k-1}`$, so it is affected.
- A point of $`\Omega_2`$ has stabilizer image all of $`S_k`$, so it is unaffected.
- The pointwise stabilizer of $`\Omega_2`$ contains $`S_k\times 1`$, which still maps onto $`S_k`$.

The theorem says this always happens once $`k`$ exceeds $`\log_2 n_0`$ by a little.

> **Theorem 8.3.5 (Unaffected Stabilizer Theorem).** If $`k>\max\{8,2+\log_2 n_0\}`$ and $`D`$ is the set of unaffected points, then $`G_{(D)}^\varphi\ge A_k`$.

The intuition is as follows. (Note that $`A_k`$ does act faithfully on $`k`$ points, so "too large to act faithfully" is not the point.) Suppose the stabilizers in some subgroup mapping onto $`A_k`$ had trivial $`\varphi`$-image. Then an orbit of that subgroup would have at least $`|A_k|=k!/2>2^{k-2}>n`$ points, which is impossible. This is the count used in the proof of Lemma 8.3.1. An unaffected point therefore "does not see" the $`A_k`$ part, and fixing it costs nothing at the level of $`A_k`$.

**Proof structure.** There are three lemmas, then the theorem.

*Lemma 8.2.4.* If $`G`$ is primitive and maps onto $`A_k`$ with $`k>\max\{8,2+\log_2 n\}`$, then $`G\cong A_k`$.

The proof goes through the socle $`N`$ and the O'Nan–Scott framework.
- If $`N`$ is abelian, then $`n=p^s`$ and $`A_k`$ is involved in $`GL(s,p)`$. A Feit–Tits type bound, cited from [BaPS], forces $`k\le s+2`$, which contradicts $`k>2+\log n`$.
- If $`N\cong R^s`$ is nonabelian, then $`n\ge5^s`$, so $`s<k`$. Hence $`G/\mathrm{Pker}(G)\le S_s`$ cannot involve $`A_k`$, and neither can the solvable group $`\mathrm{Pker}(G)/N`$. This is Schreier's Hypothesis, a consequence of CFSG. So $`N\not\le\ker\varphi`$.
- If there are two minimal normal subgroups, both are regular. A size count gives $`n\ge|A_k|>n`$, a contradiction.
- Otherwise $`N`$ is the unique minimal normal subgroup and $`\ker\varphi=1`$.

*Lemma 8.3.1 (transitive case).* If $`G`$ is transitive, then $`G_x^\varphi\ne A_k`$.

This is the heart of the matter, so here is the argument in full. Induct on $`|G|`$ and suppose $`NG_x=G`$, where $`N=\ker\varphi`$. Take a maximal block $`B\ni x`$, let $`G`$ act primitively on the block system $`\Omega'`$, and let $`K`$ be the kernel of that action. Since $`N`$ is maximal normal, either $`K\le N`$ or $`KN=G`$.

- If $`K\le N`$, Lemma 8.2.4 applied to the primitive group $`G/K`$ forces $`K=N`$. Then $`G=NG_x\le KG_B=G_B`$, so $`B=\Omega`$, a contradiction.
- If $`KN=G`$, then $`K^\varphi=A_k`$. The orbits $`\Omega_i`$ of $`K`$ form a $`G`$-invariant system, and there are at least two because $`K`$ fixes every block. Lemma 8.1.1 says a simple quotient of a subdirect product factors through some coordinate, and by conjugacy through every coordinate. So $`\varphi`$ factors through the restriction $`K_i`$. By induction $`(K_i)_x`$ does not map onto $`A_k`$.
- But $`K_x^\varphi`$ is normal in $`G_x^\varphi=A_k`$, because $`K_x=K\cap G_x\trianglelefteq G_x`$. Being proper, it is trivial.
- Then $`|x^K|\ge|K^\varphi|=k!/2>2^{k-2}>n`$, a contradiction.

*Lemma 8.3.3 (general case).* Lemma 8.1.1 again lets $`\varphi`$ factor through the restriction to one orbit. Lemma 8.3.1 applied there gives an affected point.

*Theorem 8.3.5.* Restrict $`G`$ to $`D`$ and call the image $`P`$. If $`G_{(D)}^\varphi`$ is a proper normal subgroup of $`A_k`$, it is trivial. Then $`\varphi`$ factors through $`P`$, and Lemma 8.3.3 produces a point of $`D`$ whose stabilizer in $`P`$, equivalently in $`G`$, misses $`A_k`$. That contradicts the definition of $`D`$. The $`S_k`$ case passes to $`\varphi^{-1}(A_k)`$.

Remark 8.2.5 shows the threshold is sharp. The group $`\mathbb Z_2^{k-2}\rtimes A_k`$ acting on $`2^{k-2}`$ points has no affected points.

> **Corollary 8.3.7 (Affected Orbit Lemma).** For $`k\ge5`$, on an affected orbit $`\Delta`$ every orbit of $`\ker\varphi`$ has length at most $`|\Delta|/k`$.

This is elementary. Prop. 8.3.6 gives $`\ker\varphi`$-orbit length $`|\Delta|/|G^\varphi:G_x^\varphi|`$. A subgroup of $`S_k`$ not containing $`A_k`$ has index at least $`k`$.

The Main Structure Theorem (Thm. 8.5.1) adds a picture. By Jordan–Liebeck (Thm. 8.4.2), each $`G_x^\varphi`$ lies between $`(A_k)_{(T(x))}`$ and $`(S_k)_{T(x)}`$ for a unique small set $`T(x)`$. Points with equal $`T(x)`$ form "standard blocks" on which $`G`$ acts as a Johnson group. Affected means $`T(x)\neq\emptyset`$.

## Local certificates (Section 10.1)

Fix a test set $`A\subseteq\Gamma`$ with $`|A|=k`$, where $`\max\{8,2+\log_2 n\}<k\le m/10`$. Let $`G_A`$ be its setwise stabilizer and $`\psi_A:G_A\to S(A)`$ the induced map. Since $`G^\varphi\ge A(\Gamma)`$, this map is onto. For a window $`W\subseteq\Omega`$ put $`H(W)=\mathrm{Aut}^W_{G_A}(x)`$, the elements of $`G_A`$ that respect the letters of $`x`$ on $`W`$.

**Procedure LocalCertificates ("growing the beard").** Start with $`W=\emptyset`$, so $`H(W)=G_A`$. Repeat $`W\leftarrow\mathrm{Aff}(H(W),\psi_A)`$. Stop when either:
- $`\psi_A(H(W))\not\ge A(A)`$. Then declare $`A`$ not full and output $`M(A)=\psi_A(H(W))`$.
- The beard stops growing, $`\mathrm{Aff}(H(W),\psi_A)=W`$. Then declare $`A`$ full and output $`K(A)=H(W)_{(\Omega\setminus W)}`$.

*Why $`W`$ grows monotonically.* $`H`$ is antitone in $`W`$ and $`\mathrm{Aff}`$ is antitone in $`H`$ (Obs. 10.1.5). An induction therefore gives $`W_{i+1}\supseteq W_i`$. There are at most $`n`$ rounds.

*Why the non-full verdict is sound* (Claim 10.1.7). For every $`W`$ we have $`\mathrm{Aut}_{G_A}(x)\le H(W)`$. The true automorphisms therefore induce a subgroup of $`M(A)`$, which does not contain $`A(A)`$. The obstruction is local: it depends only on $`x|_W`$.

*Why the full verdict is sound* (Claim 10.1.6). At termination $`\psi_A`$ restricted to $`H(W)`$ is giant, and every point of $`\Omega\setminus W`$ is unaffected. Theorem 8.3.5, applied to $`H(W)`$ and $`\psi_A`$ with the hypothesis $`k>2+\log_2 n`$, gives $`\psi_A(K(A))\ge A(A)`$.

Moreover $`K(A)\le\mathrm{Aut}_G(x)`$. On $`W`$ it respects $`x`$ by definition. Off $`W`$ it fixes every point, so the letters there are automatically respected. This is the "local to global" step: a group built from part of the string consists of automorphisms of the whole string. The author records it as the turning point of the project (footnote 9).

*Why it is cheap.* To recompute $`H(W_{\text{new}})`$, write $`H(W_{\text{old}})`$ as at most $`k!`$ cosets of $`N=H(W_{\text{old}})^A_{(A)}`$. This is the kernel of $`\psi_A`$ restricted to $`H(W_{\text{old}})`$, not the kernel of $`\psi_A`$ on all of $`G_A`$. Each coset is a strong-Luks problem over the orbits of $`N`$ on $`W_{\text{new}}`$.

The key fact is that $`W_{\text{new}}`$ is exactly the affected set of $`H(W_{\text{old}})`$. By Cor. 8.3.7, applied to $`H(W_{\text{old}})`$ and the restriction of $`\psi_A`$, every $`N`$-orbit there has length at most $`n/k`$. For the larger group $`\ker\psi_A\le G_A`$ this need not hold, since points affected by $`H(W_{\text{old}})`$ need not be affected by $`G_A`$. The total is therefore at most $`n^2k!`$ recursive calls on windows of size at most $`n/k`$ (Thm. 10.1.3). The paper uses the affected/unaffected split twice: affected points are where the kernel is small, so recursion pays off there, and unaffected points are where fixing costs nothing.

The assignment $`A\mapsto(W(A),K(A)\text{ or }M(A))`$ is canonical, since the procedure makes no choices. Prop. 10.1.11 runs the procedure in lockstep on $`(x,A)`$ and $`(x',A')`$ to compute isomorphisms between local certificates.

## Aggregating certificates (Section 10.2)

Let $`F`$ be generated by all $`K(A)`$ with $`A`$ full. It is a canonical subgroup of $`\mathrm{Aut}_G(x)`$. Let $`\widetilde W(A)`$ be the set of points of $`\Gamma`$ affected by $`K(A)^\Gamma`$ (Notation 10.1.12). Theorem 10.2.1 treats the following cases.

- **Step 1: some full $`A`$ has $`|\widetilde W(A)|\ge m/5`$.** Individualize $`A`$, at cost $`m^{O(k)}`$. Relative to $`A`$, the set $`\widetilde W(A)`$ and the orbits of the kernel of $`K(A)\to S(A)`$ are canonical. By Cor. 8.3.7, those orbits inside $`\widetilde W(A)`$ have length at most $`m/k`$. Together they give a colored $`4/5`$-partition of $`\Gamma`$. The paper phrases this as reduction to "$`N`$-isomorphism"; see the notes.
- **Step 2a: the nontrivial orbits of $`F^\Gamma`$ cover at least $`m/5`$ points and none exceeds $`4m/5`$.** This is a canonical colored $`4/5`$-partition.
- **Step 2b: $`F`$ has an orbit $`C`$ with $`|C|>4m/5`$.**
  - If $`F^C`$ is not doubly transitive, its orbital configuration is a nontrivial coherent configuration. Individualizing one nondiagonal orbital, at cost below $`m`$, gives a digraph of relative symmetry defect at least $`1/2`$ (Cor. 2.4.13).
  - If $`F^C`$ is doubly transitive, the paper argues it is a giant. Bochert's theorem (Thm. 2.2.3) says a non-giant doubly transitive group has minimal degree at least $`|C|/4`$, provided $`|C|\ge217`$; the paper assumes $`m\ge272`$ for this. whereas Prop. 10.1.13 supplies elements of support less than $`m/5`$. The giant case is then finished by Cor. 9.0.13.
- **Step 2c: $`F`$ fixes a set $`D`$ with $`|D|\ge 4m/5`$.** No test set inside $`D`$ is full. The non-fullness certificates are combined through **local guides** (Prop. 6.2.3).

  Form all ordered $`k`$-tuples from $`D`$, for both inputs. Call two tuples equivalent if some local isomorphism, as computed by Prop. 10.1.11, carries one to the other. The equivalence classes are $`k`$-ary relations, canonical because global isomorphisms restrict to local ones (Def. 6.2.1).

  If a $`k`$-set $`L`$ were strongly symmetric in the resulting structure, every ordering of $`L`$ would be equivalent to every other. Then $`L`$ would be full, a contradiction. So the strong symmetry defect is at least $`|D|-k+1`$.

In every case the output is a canonical colored $`4/5`$-partition, a giant action to verify, or a canonical $`k`$-ary structure with large symmetry defect. The last kind goes to the combinatorial engine.

**Verifying the top action (Section 9).** If $`\mathrm{Aut}_G(x)`$ maps onto a giant, lifting the generators of $`A(\Gamma)`$, plus the identity, reduces everything to three $`\ker\varphi`$-isomorphism problems (Props. 9.0.5, 9.0.9, Cor. 9.0.10). Because $`G`$ is transitive, every point is affected (Lemma 8.3.1). So $`\ker\varphi`$ has orbits of length at most $`n/m`$ (Cor. 8.3.7), and the Chain Rule makes this cheap.

## The combinatorial engine, part 1: the Design Lemma (Section 6.1)

> **Theorem 6.1.1 (Design Lemma).** Let $`\mathfrak X`$ be a $`k`$-ary relational structure on $`n`$ vertices, $`2\le k\le n/2`$, whose largest strongly symmetric set has size at most $`\alpha n`$, with $`\alpha\ge1/2`$. In time $`n^{O(k)}`$ one finds at most $`k-1`$ vertices $`S`$ such that, after individualizing them, one gets either a canonical colored $`\alpha`$-partition or a canonical uniprimitive coherent configuration (UPCC) on at least $`\alpha n`$ vertices.

The procedure, Split-or-UPCC, tries each $`S`$ with $`|S|\le k-1`$ in turn. It individualizes $`S`$, runs $`k`$-dimensional WL, and looks at the dominant color class $`C(S)`$ with the 2-skeleton restricted to it. If that configuration is imprimitive, its blocks give a partition. If it is uniprimitive, the procedure returns it. If it is a clique, the procedure moves to the next $`S`$.

Correctness of whatever the procedure returns is immediate. The lemma's real content is that some $`S`$ does not give a clique.

*Why some $`S`$ does not give a clique.* Suppose the case $`S=\emptyset`$ gives a clique on $`C=C(\emptyset)`$. No transposition inside $`C`$ is an automorphism, since otherwise $`S(C)`$ would be and $`C`$ would be too symmetric. A transposition $`(x,y)`$ fails to be an automorphism because of a witnessing $`k`$-tuple. Individualizing the other at most $`k-1`$ entries of that tuple separates $`x`$ from $`y`$ (Claim 6.1.7). So some small $`S`$ has $`C(S)\neq C\setminus S`$.

Take $`S`$ minimal with this property, pick $`x\in S`$, and put $`Q=S\setminus\{x\}`$. Assume, for contradiction, that the configuration at $`Q`$ is a clique on $`C\setminus Q`$ (Claim 6.1.8).

- If $`x\notin C`$, let $`B`$ be the WL color class of $`x`$, so $`|B|<n/2`$. For each $`y\in B`$, the complement $`\overline M(y)`$ of the dominant class after individualizing $`y`$ is a block. The clique assumption makes these blocks a 2-design on more than $`n/2`$ points. Fisher's inequality says a 2-design has at least as many blocks as points, which is impossible with fewer than $`n/2`$ blocks.
- If $`x\in C`$, the sets $`\overline M(y)`$ define a nontrivial regular digraph on $`C\setminus Q`$. That contradicts the configuration being a clique.

The intuition is that $`k`$-ary irregularity must already show up as binary irregularity after at most $`k-1`$ individualizations. If all pairs looked alike, individualizing one more point would produce a design with too few blocks.

## The combinatorial engine, part 2: Split-or-Johnson (Section 7)

> **Theorem 7.3.1 (UPCC Split-or-Johnson).** Given a UPCC on $`n`$ vertices and $`2/3\le\beta<1`$, at quasipolynomial multiplicative cost one finds a canonical colored $`\beta`$-partition or a canonically embedded nontrivial Johnson scheme on at least $`\beta n`$ vertices.

Johnson schemes cannot be avoided. Breaking $`J(m,t)`$ into pieces of relative size at most $`1-\epsilon`$ costs at least $`(t/\epsilon)^{\epsilon m/t}`$ (Prop. 7.1.1, proved via Jordan–Liebeck in Lemma 7.1.2). That is exponential in $`m>n^{1/t}`$. The theorem says they are the only obstruction.

The proof works with uneven bipartite graphs $`X=(V_1,V_2;E)`$, $`|V_2|<\alpha|V_1|`$, having large symmetry defect on $`V_1`$ (Thm. 7.3.2). The goal is to partition $`V_1`$ or to find a Johnson scheme in it, while recursing on the small side $`V_2`$.

Lemma 7.4.1 reduces a UPCC to this form. Individualize a vertex. The only way to fail to get a $`\beta`$-partition is a dominant out-neighborhood $`C_2`$. A bipartite constituent between $`C_2`$ and a smaller neighborhood $`C_i`$ is then semiregular and nontrivial, so its defect is at least $`1/2`$ (Prop. 7.2.6).

The bipartite procedure (Sec. 7.5) first applies WL refinement and restricts to dominant color classes. Twin classes in $`V_1`$, if any, are returned as an equipartition (step 6). Reduce-Part2-by-Color (Lemma 7.4.2) then makes $`V_2`$ homogeneous without losing the defect. It then branches on the structure of the coherent configuration $`\mathfrak X_2`$ on $`V_2`$.

- **$`\mathfrak X_2`$ imprimitive** (Sec. 7.7). Either replace $`V_2`$ by one block, or contract every block to a point (Lemma 7.7.2). Both at least halve $`n_2`$.
- **$`\mathfrak X_2`$ a clique ("block design case")** (Sec. 7.8). The neighborhoods form a uniform hypergraph $`\mathcal H`$ on $`V_2`$.
  - If $`\mathcal H`$ is complete, $`V_1=\binom{V_2}{d_1}`$ is literally a Johnson scheme.
  - Otherwise apply the Design Lemma to $`\mathcal H`$. If $`d_1`$ is large, apply it instead to a $`t`$-skeleton with $`t\approx\frac74\log n_1`$, whose defect is at least $`1/4`$ by the Skeleton Defect Lemma 2.6.8. Either output upgrades $`\mathfrak X_2`$ or shrinks $`n_2`$.
- **$`\mathfrak X_2`$ a UPCC** (Sec. 7.9). Recurse through Lemma 7.4.1 on a strictly smaller instance.
- **$`\mathfrak X_2`$ a Johnson scheme $`J(\Gamma,t)`$** (Sec. 7.11). This is the subtle case. It mirrors the group-theoretic local certificates, with test sets $`L\in\binom\Gamma\ell`$ for polylogarithmic $`\ell`$.
  - If the local pictures $`X[L]`$ are not all isomorphic, the isomorphism types form a canonical $`\ell`$-ary structure on $`\Gamma`$, which goes to the Design Lemma.
  - If they are all isomorphic and not full, local guides (Prop. 6.2.3) give a canonical structure.
  - If they are full, every neighborhood hypergraph $`\mathcal H(v)`$ is locally nearly symmetric. The combinatorial local-to-global lemma (Lemma 7.10.4, proved by an exchange argument, Lemma 7.10.2) upgrades this to global near-symmetry: $`\mathrm{Aut}(\mathcal H(v))\ge S(\Gamma\setminus S(v))`$ with $`|S(v)|`$ small.
  - The new bipartite graph $`V_1`$ versus $`\Gamma`$, with $`v\sim g`$ iff $`g\in S(v)`$, has $`|\Gamma|<1+\sqrt{2n_2}`$. Each $`v`$ is determined by its trace on $`S(v)`$ (Obs. 7.11.2), which handles the case where many $`v`$ share the same $`S(v)`$.

The subroutines for canonical colorings, equipartitions and embedded Johnson schemes on $`\Gamma`$ (Cases 1–5 of Sec. 7.11.1) turn each of these into progress, using Prop. 5.2.3 and Cor. 5.2.5.

Progress is measured as in Sec. 7.6:
- $`n_2`$ drops by a constant factor; or
- $`\mathfrak X_2`$ moves up the ladder clique $`\to`$ UPCC $`\to`$ Johnson scheme without $`n_2`$ growing.

I have summarized Section 7 rather than reproduced every case. Its correctness again reduces to canonicity. The nontrivial claims concern cost.

Combining the Design Lemma with Theorem 7.3.1 gives the **Extended Design Lemma** (Thm. 7.3.3). A $`k`$-ary structure with relative defect above $`1-\alpha`$ yields, at cost $`q(n)n^{O(k)}`$, a canonical colored $`\alpha`$-partition or a large embedded Johnson scheme.

## The Master Algorithm (Section 12)

After Reduce-to-Johnson there are three cases.

- **Small Johnson parameter**, $`m\le(\log n)^3`$. Use brute force at cost $`m!`$.
- **$`G`$ primitive.** The strings are colored $`t`$-uniform hypergraphs on $`\Gamma`$.
  - If the hypergraph is highly symmetric, verify the giant action on its large symmetric part (Cor. 9.0.13).
  - Otherwise apply the Extended Design Lemma, then Align.
- **$`G`$ imprimitive.** Run AggregateCertificates with a test-set size $`k`$ satisfying $`\max\{8,2+\log_2 n\}<k<m/10`$. The paper intends $`k=O(\log n)`$ but does not fix a constant. Either Align a partition, or feed the $`k`$-ary structure to the Extended Design Lemma and then Align.

Section 11.2 checks that each branch fits recurrence (v).

## Can the correctness proof be simplified?

Correctness of the output needs only canonicity and the exact union identities. It can be decoupled entirely from the hard theorems by making every claimed property a runtime check. That is a real simplification for anyone who wants to trust the answer rather than the time bound.

For the time bound, the paper's own remarks and the structure of the argument point to several simplifications.

- **Cameron's classification can be removed** (Sec. 13.1). Use the orbital configuration of $`\bar G`$ together with Split-or-Johnson in the uniprimitive case. Use Wielandt's bound $`t<3\ln k`$ on the degree of transitivity (Thm. 13.1.1) in the doubly transitive case. CFSG then remains only through Schreier's Hypothesis in Lemma 8.2.4.
- **Step 2b1 can avoid Bochert's theorem.** Test directly whether $`F^C\ge A(C)`$. If $`F^C`$ is doubly transitive but not a giant, individualize a set $`S`$ of fewer than $`3\ln m`$ points (Wielandt). Then $`F_{(S)}`$ is transitive but not doubly transitive on $`C\setminus S`$, and the argument of case 2b2 applies there. The cost is $`m^{O(\log m)}`$. This also sidesteps a gap noted below.
- **The "WL is aware" claims** in Sec. 6.1 can be replaced by explicitly adding the needed relations, as footnote 6 suggests. That makes the Design Lemma's proof self-contained.

What does not obviously simplify is the core:
- the Unaffected Stabilizer Theorem;
- the Affected Orbit Lemma;
- Fisher's inequality inside the Design Lemma;
- the long case analysis of Split-or-Johnson, where the cost accounting is the least explicit part of the paper.

## Notes for careful readers

1. **Lemma 7.7.2, Subclaim (pp. 50–51).** The proof says that since the vertices of $`C_i`$ are twins in $`Z_i`$, each $`C_i\times\{x\}`$ is monochromatic. Twins in $`Z_i`$ only means equal $`R_j`$-neighborhoods. Here is a fix. For $`x\in B_i`$, either $`C_i\times\{x\}\subseteq R_j`$ or it misses $`R_j`$. In the second case, $`x`$ has more than $`n_1/2`$ neighbors via $`R_j^-`$ (since $`d_j>n_1/2`$), and all of them lie outside $`C_i`$, which also has more than $`n_1/2`$ vertices. That is impossible. Hence $`C_i\times B_i\subseteq R_j`$, and the rest of the proof goes through.

2. **Design Lemma, "WL awareness" (Sec. 6.1, Claim 6.1.6, both cases of Claim 6.1.8, footnote 6).**
   - The proof asserts that $`k`$-dimensional WL with $`Q`$ individualized automatically "knows" what happens when one more vertex $`y`$ is individualized. Uniformity and regularity of $`\mathcal H`$, the design property, and $`\mathfrak X^*(Q)`$ refining $`X(Q)`$ all depend on this. I do not see why this holds. The analogous statement fails for classical color refinement: in $`C_6\sqcup2C_3`$ all vertices share a stable color, yet individualizing a vertex of $`C_6`$ and of a $`C_3`$ yields different partitions.
   - Claim 6.1.6 cites Cor. 2.5.16, which concerns twins of the coherent configuration, not automorphisms of $`\mathfrak X`$.
   - Footnote 6's alternative seems to work. Refine the initial pair colors by whether $`(u,v)\in\mathrm{Aut}(\mathfrak X)`$, which is polynomial-time testable. On line 05, refine the configuration at $`Q`$ by the relations obtained from individualizing each further vertex. Both are canonical relative to $`Q`$.
   - Smaller slips: "the vertex set of $`\mathfrak X^*(Q)`$ is $`C\setminus Q=C\setminus S`$" holds only in Case 1, and "Case 2. $`S\subset C`$" should read $`x\in C`$.
   - I supplied one step. Fisher's inequality needs nondegenerate blocks. Singleton blocks are handled by regularity of $`\mathcal H`$, which forces $`|B|\ge|C\setminus Q|`$ anyway.

3. **Section 10.2, step 2b1.** The bound "minimal degree of $`F^C\le`$ minimal degree of $`K(A)^\Gamma`$" requires the small-support element of $`L(A)`$ to act nontrivially on $`C`$. This holds if some full $`A`$ meets $`C`$: choose that $`A`$, and $`L(A)`$ moves points of $`A\cap C`$. The paper does not show that such an $`A`$ exists, and I could not settle it. The runtime-check plus Wielandt route described above avoids the issue. Also, "$`F^\Gamma`$ is transitive but not doubly transitive" in 2b2 should read $`F^C`$.

4. **Section 10.2, step 1.** The group $`N`$ and "$`N`$-orbits on $`\Omega`$ of size $`\le4n/5`$" are not defined precisely. My reading in the explainer is that, relative to the individualized $`A`$, $`\widetilde W(A)`$ and the kernel orbits inside it give a colored $`4/5`$-partition of $`\Gamma`$, which is then processed by Align. That reading is sound, but I could not verify the $`\Omega`$-level statement as written.

5. **Section 7.11, the parameter $`\ell`$.**
   - $`\ell`$ is defined as $`\max\{(\log_2 n_1)^2,(\log_2 n_2)^3/\log_2\log_2 n_2\}`$. Case 5 and the parenthetical in Case B2 use $`\log n`$ instead.
   - Case B2 needs $`\ell\ge(t+2)(t+3)s`$, with $`s\approx\log n_1/\log\log n_1`$ and $`t\lesssim\log n_2/\log m`$. By my estimate, with $`\ell`$ as defined this can fail asymptotically. For example, take $`\log n_2\approx(\log n_1)^{3/4}`$ and $`m`$ a small multiple of $`\ell`$. Then $`(t+2)(t+3)s`$ grows like $`(\log n_1)^{5/2}/(\log\log n_1)^3`$, while $`\ell`$ grows like $`(\log n_1)^{9/4}/\log\log n_1`$.
   - Setting $`\ell=(\log_2 n_1)^3`$ (recall $`n_2<n_1`$) fixes this and keeps all costs quasipolynomial.
   - In the same case, "$`\mathrm{Aut}(\mathcal H(v))\ge A(L\setminus S)`$" should be $`\mathcal H(v,L)`$.

6. **Cost accounting of Section 7.** The mutual recursion between Theorems 7.3.1 and 7.3.2, with multiplicative costs compounding across levels, is not written out as an explicit recurrence. This is external to the PDF, and I am relying on memory: in January 2017 Babai posted a correction, prompted by H. Helfgott, to the timing analysis of the Split-or-Johnson procedure. That correction postdates this version, and the quasipolynomial claim was restored by modifying the procedure. Readers should treat the Section 7 timing argument in this version accordingly.

7. **Prop. 10.1.11 (comparing local certificates).** This is only sketched ("analysis analogous"). In particular, it does not spell out how the simultaneously grown windows $`W,W'`$ are kept in correspondence, or when the pair is rejected. Line 04f2 should read $`R(\bar\sigma)`$.

8. **Arguments I supplied.**
   - Lemma 8.2.4, Case 2a: the conclusion $`R\cong A_k`$ follows because $`N\not\le\ker\varphi`$ makes $`A_k`$ a quotient of $`R^s`$.
   - Lemma 7.10.2: the transposition $`(x,u)`$ must be handled for every $`x\in A`$. Together with $`S(A)`$, these transpositions generate $`S(A\cup\{u\})`$.

9. **Minor slips.**
   - Proof of Lemma 2.5.15: "items (c) and (c)" should be (c) and (b).
   - Obs. 2.4.3: the auxiliary points are named $`u,w`$ and then $`u,v`$.
   - Sec. 1.1.2: $`q_1(x)^{\log^2 n}`$ mixes variables.
   - Sec. 3.4, sentence preceding (ii′): $`m^{2+\log_2 n}`$ should be $`m^{2+\log_2 m}`$.
   - Sec. 10.1: "$`\varphi:G\to A(\Gamma)`$" should be $`S(\Gamma)`$.
   - Bipartite Split-or-Johnson, step 7: the comment "$`\ge1/3`$" overstates Lemma 7.4.2, which gives $`\ge1-\alpha`$; that suffices. The procedure's threshold $`3/4`$ also differs from the theorem's $`2/3`$.
   - Thm. 10.2.1 in case 2c: the $`k`$-ary structure lives on $`D`$, with $`\Gamma\setminus D`$ colored separately.
   - The Master Algorithm omits the branch of AggregateCertificates that ends in Cor. 9.0.13.

These notes are not a verification of the proof. Beyond the items listed, I checked the arguments of Sections 5, 8, 9 and 10.1 in detail and summarized Sections 6.2, 7.4–7.11 and 11.
