<!-- {"key": "arxiv-2507.16105", "title": "Monotone Circuit Complexity of Matching", "authors": "Bruno Cavalar, Mika Göös, Artur Riazanov, Anastasia Sofronova, Dmitry Sokolov", "summary": "Bipartite perfect matching requires monotone circuits of size $`2^{n^{1/3-o(1)}}`$, improving Razborov's $`n^{\\Omega(\\log n)}`$ bound from 1985. The proof runs the standard approximation method with a new sunflower lemma for matchings, obtained by sorting vertices into blocks and applying the known robust sunflower lemma to the matchings' endpoint sets.", "paper_url": "https://arxiv.org/abs/2507.16105v2", "date": "2026-12-28", "model": "claude-opus-5-6"} -->
# Monotone Circuit Complexity of Matching

Bruno Cavalar, Mika Göös, Artur Riazanov, Anastasia Sofronova, Dmitry Sokolov

*An AI-written explainer of [the paper](https://arxiv.org/abs/2507.16105v2). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

A monotone circuit uses only $`\wedge`$ and $`\vee`$ gates, with no negations. The function $`\mathrm{Match}\colon\{0,1\}^{n\times n}\to\{0,1\}`$ takes the adjacency matrix of a bipartite graph with $`n`$ vertices on each side and outputs 1 iff the graph has a perfect matching. It has polynomial-size circuits when negations are allowed.

> **Theorem 1.** $`\mathrm{Match}`$ requires monotone circuits of size at least $`2^{n^{1/3-o(1)}}`$.

So negations can save an exponential factor even for a problem as simple as matching. An exponential gap was already known for other functions, such as Tardos's function and $`\mathbb{Z}_2`$-satisfiability (Table 1). For matching, the best previous bound was Razborov's $`n^{\Omega(\log n)}`$.

The new ingredient is a combinatorial statement about families of matchings. An *$`\ell`$-matching* is a matching with $`\ell`$ edges in the complete bipartite graph $`K_{n,n}`$. Two definitions are needed.

**The odd cut distribution $`\mathcal{D}_0`$** (Definition 1). Pick a uniformly random colouring $`c\in\{0,1\}^{2n}`$ of the vertices of $`K_{n,n}`$, subject to the number of 1s being odd. The graph $`x`$ contains exactly the edges whose endpoints have the same colour. Both colour classes have odd size, so $`x`$ has no perfect matching.

**Matching sunflowers** (page 3). A family $`\mathcal{M}`$ of $`\ell`$-matchings with $`|\mathcal{M}|\ge 2`$ and core $`K=\bigcap\mathcal{M}`$ is an *$`\varepsilon`$-matching sunflower* if
```math
\Pr[\exists M\in\mathcal{M}\ \forall e\in M\setminus K:\ e \text{ is monochromatic under } c]\ \ge\ 1-\varepsilon .
```
In words, if the core lies in the random graph $`x`$, then except with probability $`\varepsilon`$ some whole matching of the family does too.

> **Lemma 2 (Matching Sunflower Lemma).** There is a universal constant $`c>0`$ such that every family $`\mathcal{M}`$ of $`\ell`$-matchings with $`|\mathcal{M}|\ge (c\,\ell\log^2(\ell/\varepsilon))^{\ell}`$ contains an $`\varepsilon`$-matching sunflower.

According to the paper, Razborov's argument implicitly needs $`|\mathcal{M}|\ge 4^{\ell^2}(c\ell\log(1/\varepsilon))^{2\ell}`$. Replacing $`4^{\ell^2}`$ by roughly $`\ell^\ell`$ is what turns a quasi-polynomial lower bound into an exponential one.

## Why a lower bound needs this lemma

The approximation method converts a small monotone circuit, gate by gate, into a small monotone DNF that agrees with the circuit on most inputs from a hard distribution. It then shows that no small DNF can do that.

Each term of the DNF is $`t_M=\bigwedge_{e\in M}x_e`$ for a matching $`M`$. Combining gates multiplies the number of terms, so the number must be cut back. The tool is *plucking*: replace many terms $`t_M`$, $`M\in\mathcal{M}'`$, by the single term $`t_K`$ of their core. Since $`K\subseteq M`$, the DNF can only accept more inputs than before. The matching sunflower property says that on $`\mathcal{D}_0`$ this happens with probability at most $`\varepsilon`$.

The smaller the family that guarantees a sunflower, the smaller the DNF can be kept, and the stronger the lower bound.

## The obvious approaches and where they break

There is a strong sunflower lemma for sets under the *uniform* distribution. A family $`\mathcal{S}`$ of sets with $`|\mathcal{S}|\ge 2`$ and core $`K=\bigcap\mathcal{S}`$ is an *$`\varepsilon`$-robust sunflower* if, for uniformly random $`x`$, with probability at least $`1-\varepsilon`$ some $`S\in\mathcal{S}`$ has $`x_i=1`$ for all $`i\in S\setminus K`$.

> **Lemma 1 (Robust Sunflower Lemma, cited from [BCW21]).** There is a universal constant $`c>0`$ such that every family of $`\ell`$-sets of size at least $`(c\log(\ell/\varepsilon))^{\ell}`$ contains an $`\varepsilon`$-robust sunflower.

**Attempt 1: treat a matching as a set of edges.** Lemma 1 needs independent coordinates, but under $`\mathcal{D}_0`$ the edges are correlated. If three edges of a 4-cycle are monochromatic, so is the fourth.

This is a real obstacle, as the following example shows (it is not in the paper). Take $`\ell<n`$ and let $`\mathcal{M}`$ be all $`\ell!`$ perfect matchings of a fixed $`K_{\ell,\ell}`$ inside $`K_{n,n}`$. In any subfamily of at least two matchings, the core leaves $`m\ge 2`$ vertices uncovered on each side. If some matching is monochromatic outside the core, those $`m`$ left vertices and $`m`$ right vertices contain equally many 1s. The colours of these $`2m`$ vertices are uniform, so this has probability $`\binom{2m}{m}/4^m\le 3/8`$. Hence there is no $`\varepsilon`$-matching sunflower for any $`\varepsilon<5/8`$, although the family has $`\ell!`$ members. A bound of the form $`(\log(\ell/\varepsilon))^{O(\ell)}`$, as in Lemma 1, is therefore false for matchings, and some factor like $`\ell^\ell`$ must be paid.

**Attempt 2: treat a matching as its set of $`2\ell`$ endpoints.** Vertex colours are independent under a uniform colouring, so this is more promising. Two things go wrong.

- Different matchings can have the same endpoint set. In the example above, all $`\ell!`$ matchings do.
- The robust sunflower property says nothing about the colours of core vertices. It makes the *non-core* endpoints of some $`M`$ all have colour 1. If a non-core vertex $`u`$ is matched to a core vertex $`v`$ of colour 0, the edge $`uv`$ is bichromatic.

## The idea

Sort the vertices into $`\ell`$ blocks at random and keep only the matchings that have exactly one edge inside each block. This costs a factor of about $`\ell^\ell`$ in the size of the family, and it repairs both problems. An endpoint set now determines its matching, because the two endpoints in each block must be joined. The colours of core vertices also stop mattering, because flipping all colours in a block does not change which edges inside that block are monochromatic. Whenever a core vertex has colour 0, flip its whole block. The core vertex now has colour 1, the other colours are still uniform, and the robust sunflower lemma applies as if every relevant core vertex had colour 1.

## Proof of Lemma 2

Let $`\mathcal{M}`$ satisfy the size hypothesis. Let $`c'`$ be the constant of Lemma 1, and let $`c`$ be large compared with $`c'`$.

### Step 1: make the family blocky

*Purpose: ensure every matching has exactly one edge per block. This is where the factor $`\ell^\ell`$ in the hypothesis is spent.*

Give each of the $`2n`$ vertices an independent uniform label in $`[\ell]`$; the vertices with a given label form a block. Call $`M`$ *consistent* with the labelling $`b`$ if both endpoints of each edge have the same label and different edges have different labels. There are $`\ell`$ edges and $`\ell`$ labels, so a consistent matching has exactly one edge in each block.

For a fixed $`M`$, its $`2\ell`$ endpoints can be labelled in $`\ell^{2\ell}`$ ways, and $`\ell!`$ of these are consistent. So
```math
\Pr[M\text{ is consistent with } b]=\frac{\ell!}{\ell^{2\ell}}\ \ge\ (e\ell)^{-\ell}.
```
By averaging, some fixed labelling $`b`$ is consistent with at least $`|\mathcal{M}|(e\ell)^{-\ell}`$ members of $`\mathcal{M}`$. Fix it, and discard the other matchings. The remaining family, still called $`\mathcal{M}`$, has size at least
```math
\Big(\tfrac{c}{e}\log^2(\ell/\varepsilon)\Big)^{\ell}=\Big(\sqrt{c/e}\,\log(\ell/\varepsilon)\Big)^{2\ell}\ \ge\ \big(c'\log(4\ell/\varepsilon)\big)^{2\ell}.
```
With logarithms to base 2, $`c=9e\,c'^2`$ suffices whenever $`\ell/\varepsilon\ge 2`$, because then $`\log(4\ell/\varepsilon)=2+\log(\ell/\varepsilon)\le 3\log(\ell/\varepsilon)`$.

The square on the logarithm in Lemma 2 comes from here. The next step uses sets of size $`2\ell`$, so the logarithm is needed to the power $`2\ell`$.

### Step 2: find a sunflower among the endpoint sets

*Purpose: move to independent coordinates, where Lemma 1 applies.*

For a matching $`M`$, let $`V(M)`$ be its set of $`2\ell`$ endpoints, and let $`\mathcal{V}=\{V(M):M\in\mathcal{M}\}`$. Each $`V(M)`$ has exactly two vertices in each block, and $`M`$ is recovered by joining them. So $`M\mapsto V(M)`$ is injective and $`|\mathcal{V}|=|\mathcal{M}|`$.

Apply Lemma 1 to $`\mathcal{V}`$, with set size $`2\ell`$ and error $`\varepsilon/2`$. The required size is $`(c'\log(2\ell/(\varepsilon/2)))^{2\ell}=(c'\log(4\ell/\varepsilon))^{2\ell}`$, which Step 1 provides. We obtain an $`\varepsilon/2`$-robust sunflower $`\mathcal{V}'\subseteq\mathcal{V}`$ with core $`K=\bigcap\mathcal{V}'`$, a set of *vertices*. Let $`\mathcal{M}'`$ be the corresponding matchings, so $`|\mathcal{M}'|=|\mathcal{V}'|\ge 2`$.

Every block contains 0, 1 or 2 vertices of $`K`$. Let $`K_1`$ be the core vertices that are alone in their block, and $`K_2`$ the remaining ones, which come in pairs sharing a block.

### Step 3: identify the core of $`\mathcal{M}'`$

*Purpose: the vertex core $`K`$ and the edge core $`\bigcap\mathcal{M}'`$ are different objects, and we need the second.*

Let $`D`$ be the matching that joins the two vertices of $`K_2`$ in each block that has two. Then $`D=\bigcap\mathcal{M}'`$:

- If $`uv\in D`$ and $`M\in\mathcal{M}'`$, then $`u`$ and $`v`$ are the two vertices of $`V(M)`$ in their block, so $`uv\in M`$.
- If $`uv`$ lies in every $`M\in\mathcal{M}'`$, then $`u,v`$ lie in every set of $`\mathcal{V}'`$, so $`u,v\in K`$. They share a block, so $`uv\in D`$.

It follows that if $`M\in\mathcal{M}'`$ and $`uv\in M\setminus D`$, then at most one endpoint of $`uv`$ is in $`K`$. If one is, it is the only core vertex in its block, because $`K\subseteq V(M)`$ and $`u,v`$ are the only vertices of $`V(M)`$ there. So that endpoint is in $`K_1`$.

**A small example.** Let $`\ell=1`$, so there is one block, and let $`\mathcal{M}'`$ consist of the edges $`vu_1,\dots,vu_m`$ with $`m\ge 2`$. The edge core is empty, but the vertex core is $`K=K_1=\{v\}`$. The robust sunflower property says that some $`u_i`$ has colour 1, which has probability $`1-2^{-m}`$. What we need is that some $`u_i`$ has the *same colour as $`v`$*. If $`v`$ has colour 1, these are the same event. If $`v`$ has colour 0, we need some $`u_i`$ of colour 0, which is the same event after flipping all colours. It too has probability $`1-2^{-m}`$. The next step does this in every block at once.

### Step 4: from all-ones to monochromatic, by flipping blocks

*Purpose: prove the sunflower inequality for a uniform colouring $`x\in\{0,1\}^{2n}`$, ignoring the parity condition for now:*
```math
\Pr[\exists M\in\mathcal{M}'\ \forall uv\in M\setminus D:\ x_u=x_v]\ \ge\ 1-\varepsilon/2. \tag{3}
```

It is enough to prove this conditioned on $`x_{K_1}=\alpha`$, for each $`\alpha\in\{0,1\}^{K_1}`$, since these events partition the probability space. Fix $`\alpha`$.

Let $`x^\alpha`$ be the fixed colouring that is 1 on every block containing some $`v\in K_1`$ with $`\alpha_v=0`$, and 0 on all other blocks. Put $`y=x\oplus x^\alpha`$. This flips exactly the blocks whose lone core vertex has colour 0. Three facts hold under the conditioning.

1. **$`y_v=1`$ for every $`v\in K_1`$.** The block of $`v`$ contains no other core vertex, so it is flipped exactly when $`\alpha_v=0`$.
2. **$`y`$ is uniform outside $`K`$.** The conditioning only fixes coordinates in $`K_1\subseteq K`$, and XOR with a fixed string preserves uniformity.
3. **For $`u,v`$ in the same block, $`x_u=x_v`$ iff $`y_u=y_v`$.** Both colours are flipped or neither is.

The robust sunflower event depends only on coordinates outside $`K`$. By fact 2 it holds for $`y`$ with probability at least $`1-\varepsilon/2`$: there is $`M\in\mathcal{M}'`$ with $`y_u=1`$ for all $`u\in V(M)\setminus K`$. Take any edge $`uv\in M\setminus D`$. By Step 3, each endpoint is either outside $`K`$, where $`y=1`$ by the sunflower event, or in $`K_1`$, where $`y=1`$ by fact 1. So $`y_u=y_v=1`$. The edge lies inside a block, so fact 3 gives $`x_u=x_v`$. This proves (3).

### Step 5: restore the parity condition

*Purpose: pass from a uniform colouring to the colouring $`c`$ of $`\mathcal{D}_0`$.*

The colouring $`c`$ is $`x`$ conditioned on having an odd number of 1s, an event of probability $`1/2`$. Conditioning on such an event at most doubles the probability of failure, so it is at most $`2\cdot\varepsilon/2=\varepsilon`$. This is why Step 2 used error $`\varepsilon/2`$. Thus $`\mathcal{M}'`$ is an $`\varepsilon`$-matching sunflower with core $`D`$, and Lemma 2 is proved.

## From Lemma 2 to Theorem 1

Let $`\mathcal{D}_1`$ be a uniformly random perfect matching of $`K_{n,n}`$, and let $`\mathcal{D}=(\mathcal{D}_0+\mathcal{D}_1)/2`$. Then $`\mathrm{Match}`$ is 0 on $`\mathcal{D}_0`$ and 1 on $`\mathcal{D}_1`$.

For a family $`\mathcal{M}`$ of matchings, write $`F_{\mathcal{M}}=\bigvee_{M\in\mathcal{M}}t_M`$. Call it *$`r`$-small* if $`\mathcal{M}`$ has at most $`r^\ell`$ matchings of size $`\ell`$, for every $`\ell`$. It is a *$`(k,r)`$-DNF* if in addition every matching has at most $`k`$ edges. From here on, $`K`$ again denotes a core that is a set of edges.

### Small DNFs fail on $`\mathcal{D}`$ (Lemma 4)

> **Lemma 4.** If $`F`$ is $`o(n)`$-small, then $`\Pr_{x\sim\mathcal{D}}[F(x)=\mathrm{Match}(x)]\le 1/2+o(1)`$.

A fixed $`\ell`$-matching is contained in a random perfect matching with probability $`(n-\ell)!/n!\le(e/n)^\ell`$ (Claim 2, by a short induction). If $`F`$ contains the empty term, then $`F\equiv1`$ and it is right with probability exactly $`1/2`$. Otherwise a union bound gives
```math
\Pr_{\mathcal{D}_1}[F(x)=1]\le\sum_{\ell\ge1}o(n)^\ell(e/n)^\ell=\sum_{\ell\ge 1}o(1)^\ell=o(1),
```
so $`F`$ is wrong on almost all of $`\mathcal{D}_1`$.

### Small circuits become small DNFs (Lemma 3)

> **Lemma 3.** If a monotone circuit of size $`2^w`$ computes $`\mathrm{Match}`$, then some $`O(w^3\log^2 n)`$-small monotone DNF $`F`$ has $`\Pr_{x\sim\mathcal{D}}[F(x)=\mathrm{Match}(x)]\ge1-o(1)`$.

**Parameters.** Set $`\varepsilon=n^{-3w}`$. Let $`r`$ be such that, for every $`\ell\le 2w`$, any $`r^\ell`$ matchings of size $`\ell`$ contain an $`\varepsilon`$-matching sunflower. Lemma 2 allows
```math
r=O(w\log^2(w/\varepsilon))=O(w^3\log^2 n).
```
One factor $`w`$ comes from the blocks. The other two come from $`\log^2(1/\varepsilon)`$, since $`\log(1/\varepsilon)=3w\log n`$. We may assume $`r=o(n)`$; otherwise the DNF listing all perfect matchings already meets the bound.

**Plucking** (Algorithm 1, Claim 3). While some $`\ell\le 2w`$ has more than $`r^\ell`$ matchings of size $`\ell`$, find a sunflower $`\mathcal{M}'`$ among them and replace it by its core. Each round removes at least two matchings and adds at most one, so the process stops with an $`r`$-small family. The DNF only grows as a function. A round creates a new error on $`x\sim\mathcal{D}_0`$ only if $`t_K(x)=1`$ while $`t_M(x)=0`$ for all $`M\in\mathcal{M}'`$. Then no $`M\setminus K`$ is monochromatic, which has probability at most $`\varepsilon`$.

The number of rounds is at most the initial number of matchings. In the uses below, this is at most $`\big(\sum_{\ell\le w}r^\ell\big)^2\le 4r^{2w}\le n^{2w}`$ for large $`n`$. The total error on $`\mathcal{D}_0`$ is therefore at most $`n^{2w}\cdot n^{-3w}=n^{-w}`$.

**Gate by gate.** Input variables are single-edge terms. Suppose the two inputs of a gate have $`(w,r)`$-DNFs $`F_{\mathcal{A}}`$ and $`F_{\mathcal{B}}`$. (The paper calls these families $`\mathcal{M}`$ and $`\mathcal{M}'`$.)

- **$`\vee`$ gate.** Pluck $`\mathcal{A}\cup\mathcal{B}`$. The error on $`\mathcal{D}_0`$ is at most $`n^{-w}`$. There is none on $`\mathcal{D}_1`$, because plucking only makes the DNF accept more.
- **$`\wedge`$ gate.** Take all unions $`A\cup B`$ that are matchings, pluck, and then delete all matchings with more than $`w`$ edges. Dropping unions that are not matchings costs nothing on $`\mathcal{D}_1`$, since an input that is itself a perfect matching contains only matchings. On $`\mathcal{D}_0`$, dropping terms can only remove wrong acceptances. Deleting wide terms is harmless on $`\mathcal{D}_0`$ for the same reason. On $`\mathcal{D}_1`$, smallness and Claim 2 bound the loss by
```math
\sum_{\ell>w}r^\ell(e/n)^\ell\le\sum_{\ell>w}o(1)^\ell\le2^{-\omega(w)}.
```
Plucking must come before deletion, because this bound uses $`r`$-smallness of the wide terms.

**Total error.** Each gate adds error at most $`2^{-\omega(w)}`$ on each of $`\mathcal{D}_0`$ and $`\mathcal{D}_1`$. If no gate errs on an input $`x\sim\mathcal{D}_1`$, then by induction every gate's DNF is at least the true gate value at $`x`$, because $`\wedge`$ and $`\vee`$ are monotone. The mirror statement holds for $`\mathcal{D}_0`$. A union bound over $`2^w`$ gates gives total error $`2^w\cdot2^{-\omega(w)}=o(1)`$.

### Conclusion

Let a monotone circuit of size $`S=2^w`$ compute $`\mathrm{Match}`$. If $`w^3\log^2n=o(n)`$, Lemma 3 gives an $`o(n)`$-small DNF that is correct with probability $`1-o(1)`$, contradicting Lemma 4. So $`\log^3S\cdot\log^2n=\Omega(n)`$, which gives $`S\ge2^{n^{1/3-o(1)}}`$.

## Two further consequences

**Theorem 2** gives an exponential monotone lower bound for *odd factor*, the function that is 1 iff every connected component has even size, which is computable in logarithmic space. The proof above only uses the circuit's correctness on the support of $`\mathcal{D}`$, where odd factor and $`\mathrm{Match}`$ agree.

**Theorem 3** gives, for every $`k`$, a monotone function in $`\mathsf{AC}^0`$ with monotone complexity $`n^{\Omega(\log^kn)}`$. It pads odd factor on $`n`$-vertex graphs to input length $`N=2^{n^\varepsilon}`$ with $`\varepsilon=1/(4(k+1))`$. A cited result [AHM+08, Lemma 8.1] puts the padded function in $`\mathsf{AC}^0`$. The lower bound survives because $`\log^{k+1}N=n^{1/4}`$ is below $`n^{1/3-o(1)}`$.

I have summarized these two proofs (Section 3.3), and the induction for Claim 2, rather than giving them in full. The paper proves Lemmas 2, 3 and 4. It cites Lemma 1 and the $`\mathsf{AC}^0`$ simulation.

## Notes for careful readers

**Arguments supplied here that the paper leaves out**

- Section 2, "Reduction to blocky families" (page 4): the explicit choice $`c=9e\,c'^2`$ for $`\ell/\varepsilon\ge2`$. The paper says "for large enough $`c`$".
- Claim 1 (page 5): the paper treats $`\alpha=1_{K_1}`$ first and then general $`\alpha`$, with a case split on $`uv\cap K`$. I merged these using $`y=x\oplus x^\alpha`$. I also spelled out why the core endpoint of an edge in $`M\setminus D`$ lies in $`K_1`$.
- The example of all perfect matchings of $`K_{\ell,\ell}`$, showing that a factor of about $`\ell^\ell`$ is unavoidable, is mine, as is the one-block star example.
- Section 3.2, final display (page 8): the monotonicity induction showing that errors at individual gates add up by a union bound.
- Section 3.2, "Notation" (page 6): the paper calls the case $`w^3\log^2n\ne o(n)`$ trivial. The reason given here, the DNF of all perfect matchings, is mine.

**Apparent slips, with fixes**

- Claim 3 (page 7) bounds the number of iterations by $`|\mathcal{M}|\le n^{2w}`$ for any family of width $`2w`$. This is false in general: $`K_{n,n}`$ has $`\binom{n}{\ell}^2\ell!`$ matchings of size $`\ell`$, which for $`\ell=2`$ (that is, $`w=1`$) is about $`n^4/2`$. The bound does hold for the families to which plucking is applied, by the count $`4r^{2w}\le n^{2w}`$ used above. Alternatively, take $`\varepsilon=n^{-6w}`$, which changes only constants. Theorem 1 is unaffected.
- Section 4 (page 8) states Razborov's bound as $`r(\ell,\varepsilon)\le(2^\ell\ell\log(1/\varepsilon))^{2\ell}`$. Since $`r(\ell,\varepsilon)`$ is defined so that $`r(\ell,\varepsilon)^\ell`$ is the family size, comparison with page 3 suggests the exponent should be 2. With exponent 2 the formula on that page gives $`n^{\Omega(\log n)}`$ as claimed; with $`2\ell`$ it appears to give less.
- Lemma 2 (page 3), and Lemma 1 as quoted, fail in a degenerate range. For $`\ell=1`$ and $`\varepsilon`$ close to 1 the size threshold drops below 2, while a sunflower needs two members. Assuming $`\varepsilon\le1/2`$ avoids this, and the application uses $`\varepsilon=n^{-3w}`$.
- Section 3.2 (page 8): the sum bounding the deleted terms starts at $`\ell=w`$, but only matchings of size larger than $`w`$ are deleted. This is harmless, since it only enlarges the upper bound.

**Not checked**

- Lemma 1 and [AHM+08, Lemma 8.1] are used as cited. I did not check them against their sources, nor the attribution of the $`4^{\ell^2}`$ bound to Razborov's proof.

I found no gap in the proof of Lemma 2 beyond the degenerate range above. These notes record a careful reading, not a formal verification.
