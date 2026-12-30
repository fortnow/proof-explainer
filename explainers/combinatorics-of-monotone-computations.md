<!-- {"key": "upload-e896315adfa3", "title": "Combinatorics of Monotone Computations", "authors": "Stasys Jukna", "summary": "If a monotone function has a small monotone circuit with \"d-local\" Boolean or real gates, then either all its large negative inputs, or all its large positive inputs missing one small set, are covered by few small sets. The proof charges each input to the first gate that separates it from its opponents in a way no few bits of the input can explain, and shows by a branching argument on transversals that the inputs charged to one gate share few small subsets.", "paper_url": "", "date": "2026-12-30", "model": "claude-opus-5-6"} -->
# Combinatorics of Monotone Computations

Stasys Jukna

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

A lower bound proof for monotone circuits usually exploits special features of one function. This paper gives a general condition: a small monotone circuit forces a simple covering structure on the inputs of the function. To prove a lower bound, one shows by counting that the structure is absent.

Let $`f`$ be a monotone Boolean function on $`n`$ variables. Identify a vector with the set of its 1-coordinates.

- A **positive input** is a set $`S`$ of variables such that setting them to 1 forces $`f=1`$.
- A **negative input** is a set $`S`$ of variables such that setting them to 0 forces $`f=0`$.
- A **minterm** is a minimal positive input, and a **maxterm** is a minimal negative input.

A **d-local Boolean circuit** may use as a gate any monotone Boolean function, of any fanin, all of whose minterms have length at most $`d`$, or all of whose maxterms do. Unbounded And and Or gates qualify with $`d=1`$. A **d-local real circuit** may use any nondecreasing function $`\mathbb{R}^m\to\mathbb{R}`$ with $`m\le d`$. The size $`\ell`$ is the number of gates.

> **Theorem 2.1 (Criterion).** Suppose $`f`$ is computed by a d-local monotone circuit (Boolean or real) of size $`\ell`$. Then for all integers $`1\le s,r\le n`$ there are $`s`$-element sets $`S_0,S_1,\dots,S_K`$ with $`K\le \ell(dr)^s`$, and $`r`$-element sets $`R_1,\dots,R_L`$ with $`L\le \ell(ds)^r`$, such that at least one of the following holds.
> 1. Every negative input of size at least $`s`$ contains one of $`S_1,\dots,S_K`$.
> 2. Every positive input of size at least $`r`$ intersects $`S_0`$ or contains one of $`R_1,\dots,R_L`$.
>
> The same holds with the roles of positive and negative inputs exchanged.

To use it, find many negative inputs such that no $`s`$-element set lies in more than a small fraction of them. Then Item 1 needs a large $`K`$, so $`\ell`$ is large. Treat Item 2 similarly, after checking that many positive inputs avoid any fixed $`S_0`$.

Theorem 2.2 is the same statement with cardinality replaced by more general size measures. It comes last, because it reuses the whole argument. The applications in Section 3 of the paper are not covered here. Page numbers below are the journal's.

## Why counting separated pairs fails, and what to count instead

A circuit for $`f`$ must separate every negative input from every positive one. The obvious approach is to bound how many pairs one gate can separate. This fails at once: the single variable $`x_l`$ separates every pair $`(u,v)`$ with $`u_l=0`$ and $`v_l=1`$, which can be a constant fraction of all pairs.

Such a separation is cheap, because one bit explains it. The proof therefore charges a gate only for separations that few bits cannot explain.

Here is the idea in one paragraph. Go through the gates in order. For a negative input $`u`$, ask how many of its zeros are needed to tell it apart from all the positive inputs the current gate separates it from. At a variable, one is enough. At the first gate where more than $`s`$ are needed, charge $`u`$ to that gate and remove it from play. Treat positive inputs the same way with threshold $`r`$. An opponent $`v`$ still in play had an explanation of at most $`r`$ bits at every earlier gate, so combining at most $`d`$ of these explains $`v`$ at the current gate with at most $`dr`$ bits. The zeros of each charged $`u`$ must hit all these $`dr`$-bit explanations, yet no $`s`$ of its zeros do. A branching argument then produces at most $`(dr)^s`$ sets of size $`s`$, one of which lies inside each charged $`u`$. If some $`u`$ is never charged, then at the output gate at most $`s`$ of its zeros separate it from every uncharged positive input, and those zeros form $`S_0`$.

The gate-by-gate charging is Haken's "bottleneck counting" ([13], and Haken–Cook [14]), and the "how many bits are needed" measure is Sipser's notion of a finite limit ([24, 25]). The proof below is self-contained.

## Witnesses and limits

For a vector $`u`$, let $`I(u)=\{i : u_i=f(u)\}`$. This is the set of zeros of a negative vector, or of ones of a positive vector. Let $`A`$ be a set of vectors on which $`f`$ takes the opposite value.

A **legal witness** of $`u`$ against $`A`$ is a set $`S\subseteq I(u)`$ such that every $`v\in A`$ differs from $`u`$ somewhere in $`S`$. The vector $`u`$ is a **k-limit** for $`A`$ if every legal witness of $`u`$ against $`A`$ has at least $`k+1`$ elements (Definition 4.1).

*Example.* Let $`f`$ be the majority of three bits and $`u=100`$, so $`f(u)=0`$ and $`I(u)=\{2,3\}`$. Against $`\{110\}`$ the set $`\{2\}`$ is a legal witness. Against $`\{110,101\}`$ both coordinates are needed, so $`u`$ is a 1-limit for that set.

Three facts are used repeatedly.

- If $`u`$ is a $`k`$-limit for $`A`$ and $`A\subseteq B`$, then $`u`$ is a $`k`$-limit for $`B`$, since a witness against $`B`$ is one against $`A`$.
- If $`u`$ has legal witnesses $`W_1,\dots,W_p`$ against $`A_1,\dots,A_p`$, then $`W_1\cup\dots\cup W_p`$ is a legal witness against $`A_1\cup\dots\cup A_p`$. With the first fact, this is Lemma 4.2.
- No vector is a $`k`$-limit for the empty set, because the empty set is then a legal witness.

## The branching lemma

This step turns "hits all these small sets, but not with few elements" into a short list of subsets.

Call $`T`$ an **a-critical transversal** of a sequence $`S_1,\dots,S_m`$ if there is an index $`i`$ such that $`T`$ intersects each of $`S_1,\dots,S_i`$, but no subset of $`T`$ with at most $`a`$ elements does. The index may depend on $`T`$.

> **Lemma 4.5.** Let $`|S_j|\le b`$ for all $`j`$, and let $`\mathcal T`$ be a family of a-critical transversals. For every $`1\le k\le a`$ there is a family $`\mathcal F_k`$ of at most $`b^k`$ sets of size $`k`$ such that every $`T\in\mathcal T`$ contains a member of $`\mathcal F_k`$.

*Proof.* Let $`\mathcal F_1`$ consist of the singletons $`\{x\}`$ with $`x\in S_1`$. Every $`T`$ intersects $`S_1`$, so this works.

Given $`\mathcal F_{k-1}`$, discard members contained in no $`T\in\mathcal T`$. For each remaining $`F`$, let $`S_j`$ be the first set that $`F`$ misses, and put all sets $`F\cup\{x\}`$ with $`x\in S_j`$ into $`\mathcal F_k`$. This gives at most $`b\cdot b^{k-1}`$ sets of size $`k`$.

It remains to check coverage. Let $`T\in\mathcal T`$ contain $`F`$, and let $`i`$ be the critical index of $`T`$. Since $`F\subseteq T`$ and $`|F|=k-1<a`$, the set $`F`$ cannot intersect all of $`S_1,\dots,S_i`$. So $`S_j`$ exists and $`j\le i`$. Hence $`T`$ intersects $`S_j`$ in some $`x`$, and $`F\cup\{x\}\subseteq T`$. ∎

*Example.* For $`\{1,2\},\{3,4\},\{5,6\}`$, every transversal is 2-critical. The lemma gives $`\mathcal F_2=\{13,14,23,24\}`$, which has $`2^2`$ members.

Next, the lemma is translated into the language of limits. A set $`A\subseteq f^{-1}(\varepsilon)`$ is **(a,b)-closed** if there is a nonempty $`B\subseteq f^{-1}(\varepsilon\oplus1)`$ such that (i) every vector of $`A`$ is an $`a`$-limit for $`B`$, and (ii) no vector of $`B`$ is a $`b`$-limit for $`A`$ (Definition 4.3). In words, each member of $`A`$ needs many bits against $`B`$, while each member of $`B`$ needs few bits against $`A`$.

> **Lemma 4.4.** If $`A\subseteq f^{-1}(\varepsilon)`$ is (a,b)-closed, there are at most $`b^a`$ sets of size $`a`$ such that every $`u\in A`$ is constantly $`\varepsilon`$ on at least one of them.

*Proof.* By (ii), each $`v\in B`$ has a legal witness $`S_v`$ against $`A`$ with $`|S_v|\le b`$. On $`S_v`$ the vector $`v`$ is constantly $`\varepsilon\oplus1`$, and each $`u\in A`$ equals $`\varepsilon`$ somewhere in $`S_v`$. So $`I(u)`$ intersects every $`S_v`$.

Suppose $`T'\subseteq I(u)`$ also intersects every $`S_v`$. Then for each $`v\in B`$ there is a coordinate in $`T'\cap S_v`$ where $`u`$ is $`\varepsilon`$ and $`v`$ is $`\varepsilon\oplus1`$. Thus $`T'`$ is a legal witness of $`u`$ against $`B`$, and $`|T'|\ge a+1`$ by (i). So $`I(u)`$ is an $`a`$-critical transversal of the sets $`S_v`$, and Lemma 4.5 with $`k=a`$ gives the family. ∎

## Theorem 2.1 for Boolean gates

Let $`U^0`$ be the set of vectors of negative inputs of size at least $`s`$ (zeros exactly on the input), and $`U^1`$ the set of vectors of positive inputs of size at least $`r`$ (ones exactly on the input). For a gate $`f_i`$ let

```math
U_i^0=\{u\in U^0: f_i(u)=0\},\qquad U_i^1=\{v\in U^1: f_i(v)=1\}.
```

**Charging the inputs.** The paper says "hard for gate $`i`$" for what was called "charged" above. Let $`H_i^0`$ and $`H_i^1`$ be the negative and positive inputs hard for gate $`i`$, defined gate by gate. An input hard for an earlier gate is never considered again.

*If all minterms of the gate's operation have length at most $`d`$*, handle negatives first.

- A not-yet-hard $`u\in U_i^0`$ is hard for gate $`i`$ if it is an $`s`$-limit for $`E_i^1=U_i^1\setminus(H_1^1\cup\dots\cup H_{i-1}^1)`$.
- Then a not-yet-hard $`v\in U_i^1`$ is hard for gate $`i`$ if it is an $`r`$-limit for $`E_i^0=U_i^0\setminus(H_1^0\cup\dots\cup H_{i-1}^0\cup H_i^0)`$.

*Otherwise all maxterms have length at most $`d`$*, and positives go first. Now $`E_i^0`$ omits only $`H_1^0,\dots,H_{i-1}^0`$, while $`E_i^1`$ omits $`H_1^1,\dots,H_i^1`$. The thresholds remain $`s`$ for negatives and $`r`$ for positives.

Whichever side goes second is compared only with opponents that survived gate $`i`$ itself. This makes the second side easy to analyse. The side that goes first is the one for which short minterms or maxterms help.

> **Claim 4.7.** Each nonempty $`H_i^0`$ is $`(s,dr)`$-closed, and each nonempty $`H_i^1`$ is $`(r,ds)`$-closed.

*Proof for $`H_i^0`$.* Take $`B=E_i^1`$. Condition (i) is the definition of hardness, and it also makes $`B`$ nonempty, since nothing is a limit for the empty set. For (ii), we must give each $`v\in E_i^1`$ a legal witness of size at most $`dr`$ against $`H_i^0`$.

*Case 1: minterms of length at most $`d`$.* Since $`f_i(v)=1`$, there is a set $`M`$ of at most $`d`$ wires into the gate, forming a minterm, that all carry 1 on $`v`$. Every $`u\in H_i^0`$ has $`f_i(u)=0`$, so some wire in $`M`$ carries 0 on $`u`$. Hence $`H_i^0`$ is the union over $`h\in M`$ of the sets

```math
A_h=\{u\in H_i^0 : h(u)=0\}.
```

We find a legal witness of $`v`$ against each $`A_h`$ with at most $`r`$ elements.

- *The wire is a variable $`x_l`$.* Then $`v_l=1`$ and $`u_l=0`$ for all $`u\in A_h`$, so $`\{l\}`$ works, as $`r\ge1`$.
- *The wire is an earlier gate $`f_j`$, $`j<i`$.* Then $`v\in U_j^1`$. Since $`v\in E_i^1`$, it was not hard for any gate before $`i`$. In particular it was examined at gate $`j`$ and not found hard, so it has a legal witness of size at most $`r`$ against $`E_j^0`$. Now $`A_h\subseteq U_j^0`$, and members of $`H_i^0`$ were not hard for any of the gates $`1,\dots,j`$. So $`A_h\subseteq E_j^0`$, whichever order was used at gate $`j`$, and the same witness works against $`A_h`$.

The union of these at most $`d`$ witnesses is a legal witness against $`H_i^0`$ of size at most $`dr`$.

*Case 2: maxterms of length at most $`d`$.* Here negatives went second. Let $`v\in E_i^1`$, so $`v`$ was not hard for gate $`i`$ or any earlier gate. Hence $`v`$ is not an $`r`$-limit for $`E_i^0=U_i^0\setminus(H_1^0\cup\dots\cup H_{i-1}^0)`$. This set contains $`H_i^0`$, so $`v`$ has a legal witness of size at most $`r\le dr`$ against $`H_i^0`$.

The argument for $`H_i^1`$ is dual: exchange 0 with 1, minterms with maxterms, and $`s`$ with $`r`$. ∎

Case 1 is where d-locality is used. It says that a gate's value on $`v`$ is certified by at most $`d`$ wires, so explanations grow by a factor of at most $`d`$. Monotonicity enters in the same place: the certifying wires carry 1 on $`v`$ and 0 on $`u`$, which is the kind of separation tracked at earlier gates. A negated variable would separate $`u`$ from $`v`$ at a coordinate where $`v`$ is 0, and that witness would not be legal.

**The inputs that are never hard.** Let $`E^0\subseteq U^0`$ and $`E^1\subseteq U^1`$ be the inputs hard for no gate.

> **Claim 4.6.** Either $`E^0=\emptyset`$, or there is an $`s`$-element set $`S_0`$ such that every $`v\in E^1`$ has a 1 in $`S_0`$.

*Proof.* Let $`u\in E^0`$. The last gate computes $`f`$, so $`U_\ell^0=U^0`$ and $`U_\ell^1=U^1`$. Since $`u`$ was not hard for the last gate, it has a legal witness of size at most $`s`$ against $`E_\ell^1`$. This set contains $`E^1`$, because it is $`U^1`$ with only hard inputs removed. Legality means $`u`$ is 0 on the witness, so every $`v\in E^1`$ has a 1 there. Enlarge the witness to exactly $`s`$ elements, which is possible since $`s\le n`$. ∎

This is the only place where the circuit's correctness is used.

**Conclusion.** Apply Lemma 4.4 to each $`H_i^0`$ and each $`H_i^1`$, using the empty family for empty sets. In total this gives at most $`\ell(dr)^s`$ sets $`S_1,\dots,S_K`$ and at most $`\ell(ds)^r`$ sets $`R_1,\dots,R_L`$.

- If $`E^0=\emptyset`$, every $`u\in U^0`$ lies in some $`H_i^0`$, so it is 0 on some $`S_j`$. This is Item 1.
- If $`E^0\neq\emptyset`$, take $`S_0`$ from Claim 4.6. Each $`v\in U^1`$ is either in $`E^1`$, and intersects $`S_0`$, or in some $`H_i^1`$, and contains some $`R_j`$. This is Item 2.

The exchanged version follows by asking whether $`E^1`$ is empty instead. ∎

The conditions "size at least $`s`$" and "size at least $`r`$" are never used in this argument. It works for any choice of $`U^0\subseteq f^{-1}(0)`$ and $`U^1\subseteq f^{-1}(1)`$.

## Theorem 2.1 for real gates

A real gate has no single threshold between "0" and "1". It separates $`u`$ from $`v`$ when $`f_i(u)<f_i(v)`$, so different negatives are separated from different sets of positives. There is no longer one set $`B`$ that serves every hard input. The remedy is that these sets are nested.

For $`u\in U^0`$ let $`G_i(u)=\{v\in U^1: f_i(u)<f_i(v)\}`$, and for $`v\in U^1`$ let $`G_i(v)=\{u\in U^0: f_i(u)<f_i(v)\}`$. Let $`G_i^*(\cdot)`$ be the same set with all opponents hard for gates $`1,\dots,i-1`$ removed. A not-yet-hard $`u\in U^0`$ is hard for gate $`i`$ if it is an $`s`$-limit for $`G_i^*(u)`$. A not-yet-hard $`v\in U^1`$ is hard if it is an $`r`$-limit for $`G_i^*(v)`$. Neither side goes first.

**A weaker closure is enough.** Call $`A=\{u_1,\dots,u_m\}\subseteq f^{-1}(\varepsilon)`$ **weakly (a,b)-closed** if there are nonempty sets $`B_1\subseteq\dots\subseteq B_m\subseteq f^{-1}(\varepsilon\oplus1)`$ such that for every $`k`$, (i) $`u_k`$ is an $`a`$-limit for $`B_k`$, and (ii) no vector of $`B_k`$ is a $`b`$-limit for $`A_k=\{u_k,\dots,u_m\}`$ (Definition 4.8).

> **Lemma 4.9.** The conclusion of Lemma 4.4 holds for weakly (a,b)-closed sets.

*Proof.* By (ii), each $`v\in B_k`$ has a legal witness $`S_{k,v}`$ of size at most $`b`$ against $`A_k`$. Form one long sequence: first the block of all $`S_{1,v}`$ with $`v\in B_1`$, then the block of all $`S_{2,v}`$ with $`v\in B_2`$, and so on.

Consider $`u_j`$. It belongs to $`A_1,\dots,A_j`$, so $`I(u_j)`$ intersects every set in blocks $`1,\dots,j`$. If $`T'\subseteq I(u_j)`$ also intersects all of these, then it intersects every set of block $`j`$. As in Lemma 4.4, $`T'`$ is then a legal witness of $`u_j`$ against $`B_j`$, so $`|T'|\ge a+1`$. Hence $`I(u_j)`$ is $`a`$-critical, with critical index at the end of block $`j`$. Lemma 4.5 applies to the whole sequence. ∎

This is why critical transversals were defined with an index depending on $`T`$.

> **Claim 4.10.** Each nonempty $`H_i^0`$ is weakly $`(s,dr)`$-closed, and each nonempty $`H_i^1`$ is weakly $`(r,ds)`$-closed.

*Proof for $`H_i^0`$.* Order $`H_i^0=\{u_1,\dots,u_m\}`$ so that $`f_i(u_1)\ge\dots\ge f_i(u_m)`$. A smaller gate value means more neighbours, so the sets $`B_k=G_i^*(u_k)`$ satisfy $`B_1\subseteq\dots\subseteq B_m`$ (Property 4.12). Condition (i) is the definition of hardness, and it makes each $`B_k`$ nonempty.

For (ii), let $`v\in B_k`$. By nesting, $`v\in B_{k'}`$ for all $`k'\ge k`$, so $`f_i(u)<f_i(v)`$ for every $`u\in A_k`$. The gate is nondecreasing, so for each such $`u`$ at least one of its at most $`d`$ wires $`h`$ has $`h(u)<h(v)`$ (Property 4.11). Thus $`A_k`$ is the union of the sets $`A_h=\{u\in A_k: h(u)<h(v)\}`$.

- If $`h`$ is a variable $`x_l`$, then $`\{l\}`$ is a legal witness of $`v`$ against $`A_h`$.
- If $`h`$ is an earlier gate $`f_j`$, then $`v`$ was not hard for any gate before $`i`$, so it has a legal witness of size at most $`r`$ against $`G_j^*(v)`$. The set $`A_h`$ lies in $`G_j(v)`$ and contains no input hard for an earlier gate, so $`A_h\subseteq G_j^*(v)`$.

The union of these witnesses has size at most $`dr`$ and is legal against $`A_k`$. The proof for $`H_i^1`$ is dual, ordering by increasing gate value. ∎

Claim 4.6 also carries over. At the last gate $`f_\ell=f`$, so $`G_\ell(u)=U^1`$ for every $`u\in U^0`$. A never-hard $`u`$ therefore has a legal witness of size at most $`s`$ against a set containing $`E^1`$. The conclusion is then word for word the Boolean one, with Lemma 4.9 in place of Lemma 4.4. ∎

## Theorem 2.2: general size measures

For graph functions, cardinality can be a poor measure. A set of edges may be better measured by the number of vertices it touches. Theorem 2.2 allows this.

A **norm** is a map $`\mu`$ from sets of bits to nonnegative integers with $`\mu(S\cup T)\le\mu(S)+\mu(T)`$. Its **defect** is $`c=\max_i\mu(\{i\})`$, and its **deviation** is $`D(t)=\max\{|S|:\mu(S)\le t\}`$. A set $`T`$ **respects** $`\mu`$ if $`\mu(S\cup\{i\})\ge\mu(S)+1`$ for all $`S\subseteq T`$ and $`i\notin T`$. I also assume $`\mu(\emptyset)=0`$ and that $`\mu`$ is monotone under inclusion. The paper does not state these assumptions; see the notes.

*Example.* Let bits be edges and $`\mu(S)`$ the number of vertices touched by $`S`$. Then $`c=2`$ and $`D(t)=\binom t2`$. Cliques respect $`\mu`$: an edge outside a clique touches a vertex outside it.

Fix norms $`\mu_0`$ for negative and $`\mu_1`$ for positive inputs, with defects $`c_0,c_1`$ and deviations $`D_0,D_1`$. A negative (positive) **indicator** is a subset of some negative (positive) input. "Size" now means $`\mu_0`$ or $`\mu_1`$, and only inputs respecting their norm are considered.

> **Theorem 2.2 (Criterion Unabridged).** Let $`X`$ be the set of variables, and suppose $`f`$ is computed by a d-local monotone circuit of size $`\ell`$. For all integers $`1\le s\le\mu_0(X)`$ and $`1\le r\le\mu_1(X)`$ there are a negative indicator $`S_0`$ of size at most $`s`$, at most $`\ell\cdot D_1(drc_1)^s`$ negative indicators $`S_1,\dots,S_K`$ of size at least $`s`$, and at most $`\ell\cdot D_0(dsc_0)^r`$ positive indicators $`R_1,\dots,R_L`$ of size at least $`r`$, such that Item 1 or Item 2 of Theorem 2.1 holds. The same holds with positive and negative exchanged.

The argument below, which follows the paper's sketch, gives $`S_0`$ of size at most $`s\,c_0`$, not $`s`$. The two agree when $`c_0=1`$.

**What changes in the limits.** Call $`u`$ a $`k`$-limit for $`A`$ under $`\mu`$ if every legal witness $`S`$ of $`u`$ against $`A`$ has $`\mu(S)>k\,c`$ (Definition 4.13). Use $`\mu_0`$ for negatives and $`\mu_1`$ for positives. The factor $`c`$ ensures that a one-bit witness never counts as large. Sub-additivity ensures that a union of at most $`d`$ witnesses of $`\mu_1`$-size at most $`rc_1`$ has $`\mu_1`$-size at most $`drc_1`$. These are the only properties of size used in Claims 4.7 and 4.10, so both survive.

Consequently each opponent $`v`$ of a hard $`u`$ has a legal witness $`S_v`$ with $`\mu_1(S_v)\le drc_1`$, and therefore $`|S_v|\le D_1(drc_1)`$. This is the new branching factor $`b`$. On the other side, $`T=I(u)`$ respects $`\mu_0`$ and intersects the relevant witnesses, but no $`T'\subseteq T`$ with $`\mu_0(T')\le s\,c_0`$ does. Call such a $`T`$ **a-critical under $`\mu`$**, here with $`a=s`$ and $`\mu=\mu_0`$.

**What changes in the branching.** We now need $`a`$ rounds of branching, each raising $`\mu`$ by at least 1. The difficulty is that adding an element may not raise $`\mu`$ at all. The condition that $`T`$ respects $`\mu`$ handles this.

> **Lemma 4.14.** Let $`|S_j|\le b`$ for all $`j`$, and let $`\mathcal T`$ be a family of transversals that are a-critical under $`\mu`$. For every $`1\le k\le a`$ there is a family $`\mathcal F_k`$ of at most $`b^k`$ sets with $`k\le\mu(F)\le kc`$ for each $`F\in\mathcal F_k`$, such that every $`T\in\mathcal T`$ contains a member of $`\mathcal F_k`$.

*Proof.* Start from $`\mathcal F_0=\{\emptyset\}`$. Given $`\mathcal F_{k-1}`$, take a member $`F`$ contained in at least one $`T\in\mathcal T`$, and discard the others. Let $`S_j`$ be the first set that $`F`$ misses. Since $`\mu(F)\le(k-1)c\le ac`$, criticality gives, exactly as in Lemma 4.5, that $`S_j`$ exists and every $`T\in\mathcal T`$ containing $`F`$ intersects $`S_j`$.

*Free step.* Suppose some $`x\in S_j`$ has $`\mu(F\cup\{x\})=\mu(F)`$. Every $`T\in\mathcal T`$ containing $`F`$ respects $`\mu`$, so it must contain $`x`$; otherwise adding $`x`$ to $`F`$ would raise $`\mu`$. Replace $`F`$ by $`F\cup\{x\}`$. No transversal is lost, $`\mu`$ is unchanged, and the number of sets does not grow. Repeat with the new $`F`$. This stops, because $`F`$ grows each time within a finite set.

*Branching step.* Otherwise, by monotonicity, $`\mu(F\cup\{x\})\ge\mu(F)+1`$ for every $`x\in S_j`$. Put all these sets $`F\cup\{x\}`$, at most $`b`$ of them, into $`\mathcal F_k`$. Each $`T`$ containing $`F`$ contains one of them. Their norms are at least $`(k-1)+1=k`$ and at most $`(k-1)c+c=kc`$. ∎

*Example of a free step.* With the vertex-counting norm and $`\mathcal T`$ a family of cliques, let $`F`$ consist of the edges 12 and 23. Adding the edge 13 leaves the norm at 3, and every clique containing $`F`$ already contains 13.

**Conclusion.** Lemma 4.14 with $`k=s`$ gives, for each $`H_i^0`$, at most $`D_1(drc_1)^s`$ sets of $`\mu_0`$-size at least $`s`$. Dually, each $`H_i^1`$ gives at most $`D_0(dsc_0)^r`$ sets of $`\mu_1`$-size at least $`r`$. After discarding unused sets, each lies inside an actual input, so it is an indicator. For real gates, use the block sequence of Lemma 4.9 in the same way. If some $`u\in E^0`$ exists, it is not an $`s`$-limit under $`\mu_0`$ at the last gate, so it has a legal witness $`S_0\subseteq I(u)`$ with $`\mu_0(S_0)\le s\,c_0`$ that intersects every positive input in $`E^1`$. The final case distinction is the same as before. ∎

## Notes for careful readers

**Arguments supplied here**

- Lemma 4.5 (page 77): the paper does not spell out why every transversal containing $`F`$ contains one of the new sets $`F\cup\{x\}`$. The reason is that the first missed index is at most the critical index of each such transversal.
- Lemma 4.4 (page 77): the paper derives only $`|I(u)|\ge a+1`$ and then calls $`I(u)`$ $`a`$-critical. Criticality also requires that no small subset of $`I(u)`$ intersects all the witnesses. The same reasoning, applied to subsets, gives this.
- Claims 4.7 and 4.10 (pages 79 and 81): the paper treats a gate that is itself a variable, but its circuit definition (page 68) lets variables feed directly into other gates. The one-bit witness for such wires is added here. The nonemptiness of $`B`$ and of the $`B_k`$ is also made explicit.
- Claim 4.7, Case 1 (page 79): the paper writes $`E_j^0`$ only in the form used when gate $`j`$ has short minterms. The needed inclusion also holds in the other form.
- Claim 4.6 (page 78): the witness has at most $`s`$ elements and must be enlarged to exactly $`s`$. The claim's extension to real gates is asserted on page 81 and checked here.
- Theorem 2.2 (pages 82–83): the paper gives a sketch and says the rest is "the same". The transfer of the claims is filled in here, and the induction in Lemma 4.14 is started from the empty set.

**A step I could not verify**

- Theorem 2.2 (page 69) states that $`S_0`$ has size at most $`s`$. With Definition 4.13, an input that is not an $`s`$-limit has a legal witness of size at most $`s\,c_0`$, and I do not see how to get $`s`$ from the sketch when $`c_0>1`$. Replacing the bound by $`s\,c_0`$ (and by $`r\,c_1`$ in the exchanged version) matches the argument. The paper's use of the theorem, in Theorem 3.4, has $`c_0=1`$ and is unaffected by this.

**Apparent slips**

- Theorem 2.1 (page 69) is printed with "a system of $`K\le\ell(dr)^s+1`$" sets $`S_0,S_1,\dots,S_K`$. The $`+1`$ appears to count $`S_0`$, although the indexing then does not match. In the statement above, $`K`$ counts only $`S_1,\dots,S_K`$, so the bound is $`\ell(dr)^s`$. This is what the proof gives, and it is the form used in the proof of Theorem 3.1 (page 71).
- Norms (page 69) are required only to be sub-additive. The branching step of Lemma 4.14 (page 83) uses $`\mu(F\cup\{x\})\ge\mu(F)+1`$ whenever equality fails, which needs $`\mu`$ not to decrease when an element is added. Adding monotonicity to the definition fixes this. Both norms used in Theorem 3.4 are monotone. The assumption $`\mu(\emptyset)=0`$ is made here only for convenience.
- Lemma 4.14 (page 82) calls $`\mathcal F_k`$ "$`k`$-uniform". Free steps can make its members larger than $`k`$, so the word should be dropped. The norm bounds in (ii) are what is needed.
- Claim 4.6 (page 78): the witness is said to be against $`f^{-1}(1)\setminus(H_1^1\cup\dots\cup H_{\ell-1}^1)`$. The definition of hardness gives it only against $`E_\ell^1`$, a subset of $`U^1`$ from which $`H_\ell^1`$ may also have been removed. This suffices, since $`E_\ell^1\supseteq E^1`$.
- Pages 78 and 80: in the definition of $`H_j^\varepsilon`$, $`U_i^\varepsilon`$ should be $`U_j^\varepsilon`$. In the real case these sets are not defined, and $`U^\varepsilon`$ is meant.
- Page 79, Case 2: $`E_i^0=U_i^1\setminus(\cdots)`$ should read $`U_i^0\setminus(\cdots)`$.
- Page 80, proof of Lemma 4.9: "$`v\in B_i`$" in the definition of $`\mathcal S_k`$ should be "$`v\in B_k`$".
- Page 81: the parameter $`k`$ in the definition of hardness for real gates is not specified. It should be $`s`$ for negative and $`r`$ for positive inputs.
- Page 81, Claim 4.10 and Property 4.12: the range $`i=1,\dots,t`$ should be $`i=1,\dots,\ell`$. On page 82, "completes the proof of Claim 4.7" should refer to Claim 4.10.
- Page 68: the maxterms of the threshold function $`T_k^m`$ have length $`m-k+1`$, so its degree is $`\min\{k,m-k+1\}`$, not $`\min\{k,m-k\}`$. The proof does not use this example.

Section 3 of the paper was not checked for this explainer.
