<!-- {"key": "upload-79feaacb9b4c", "title": "Lower Bounds for Clique vs. Independent Set", "authors": "Mika Göös", "summary": "The paper proves a superlogarithmic lower bound on the conondeterministic communication complexity of Clique vs. Independent Set by lifting a query complexity separation to communication. This explainer covers the lifting step (Theorem 4): from any rectangle covering a noticeable fraction of the preimages of a 0-input z, one extracts a subrectangle whose image under the inner-product gadgets is exactly a subcube around z, and that subcube is a small certificate.", "paper_url": "", "date": "2026-12-28", "model": "claude-opus-5-6"} -->
# Lower Bounds for Clique vs. Independent Set

Mika Göös

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and what it is for

The paper's main result (Theorem 1) is a lower bound of $`\Omega(\log^{1.128} n)`$ on the conondeterministic communication complexity of the Clique vs. Independent Set problem. The argument has two halves. The first (Theorem 3, proved in Sections 4 and 5) constructs a boolean function $`f`$ for which certifying $`f=0`$ is polynomially harder than unambiguously certifying $`f=1`$, in the query model. The second (Theorem 4, proved in Appendix A) turns query lower bounds into communication lower bounds. This explainer is about the second half. The first half is only mentioned here, not explained.

Theorem 4 is useful because lower bounds against decision trees are usually much easier to prove than lower bounds against protocols. The theorem says that, for conondeterministic complexity, a query lower bound transfers automatically once each input bit is hidden behind a small two-party gadget. The result comes from [GLM+14], where it is part of a more general statement. The paper reproduces a proof of the special case it needs.

**The query side.** Let $`f\colon\{0,1\}^n\to\{0,1\}`$ and $`z\in f^{-1}(0)`$. A certificate for "$`f(z)=0`$" is a set $`I`$ of coordinates such that every input agreeing with $`z`$ on $`I`$ is also a 0-input. Equivalently, the subcube $`\{w : w_I=z_I\}`$ lies inside $`f^{-1}(0)`$. The size of the certificate is $`|I|`$. The quantity $`\mathrm{coNP}^{dt}(f)`$ is the least $`k`$ such that every 0-input has a certificate of size at most $`k`$.

**The communication side.** For a two-party function $`F(x,y)`$, $`\mathrm{coNP}^{cc}(F)`$ is the least $`c`$ such that the 0-entries of the matrix of $`F`$ can be covered by $`2^c`$ rectangles $`X\times Y`$, each containing only 0-entries. The rectangles may overlap.

**The composed function.** Let $`g\colon\{0,1\}^b\times\{0,1\}^b\to\{0,1\}`$ be a gadget. Alice holds $`x=(x_1,\dots,x_n)`$, Bob holds $`y=(y_1,\dots,y_n)`$, and each block has $`b`$ bits. Write $`G(x,y)=(g(x_1,y_1),\dots,g(x_n,y_n))`$. The composed function is $`f\circ G`$.

> **Theorem 4 ([GLM+14]).** There is a gadget $`g`$ on $`b=\Theta(\log n)`$ bits such that for all $`f\colon\{0,1\}^n\to\{0,1\}`$,
> ```math
> \mathrm{coNP}^{cc}(f\circ g^n)\ \ge\ \Omega(\mathrm{coNP}^{dt}(f)\cdot b).
> ```

The gadget is the inner product $`g(x,y)=\langle x,y\rangle \bmod 2`$ with $`b=100\log n`$. Assume $`n\ge 2`$, and round $`b`$ up if necessary.

## The obvious approach and where it breaks

Suppose $`2^c`$ rectangles cover the 0-entries of $`f\circ G`$. We want every 0-input $`z`$ of $`f`$ to have a certificate of size $`O(c/b)`$.

If $`R`$ is one of the rectangles, then $`G(R)\subseteq f^{-1}(0)`$, because $`R`$ contains only 0-entries. So if $`G(R)`$ were a subcube of codimension $`O(c/b)`$ containing $`z`$, we would be done. The naive hope is that every rectangle in the cover looks like this.

Some rectangles do. If $`R`$ fixes $`x_1`$ and $`y_1`$ and leaves everything else free, then $`G(R)`$ is the subcube with the first coordinate fixed. In general, though, a rectangle can carry partial information about many blocks in a complicated way, and $`G(R)`$ need not be a subcube.

Two observations point to a way out.

- We do not need $`G(R)`$ to be a subcube. We only need $`R`$ to contain a smaller rectangle $`R'`$ for which $`G(R')`$ is a subcube of small codimension containing $`z`$. Passing to a subrectangle can never introduce a 1-entry.
- Partial information about a block does not harm us as long as it is not too much. If $`R`$ reveals only the first bit of $`x_1`$, the inner product $`\langle x_1,y_1\rangle`$ can still be 0 or 1. If $`R`$ forces $`x_1=0^b`$, the inner product is stuck at 0. The first restriction costs about 1 bit of size, and the second costs about $`b`$ bits.

## The idea in one paragraph

Pick a rectangle $`R`$ that contains at least a $`2^{-c}`$ fraction of $`G^{-1}(z)`$, and look at a random point of $`G^{-1}(z)`$ inside $`R`$. It has lost at most $`c`$ bits of entropy. Find a largest set $`I`$ of blocks on which the entropy has dropped well below its maximum, and fix those blocks completely. The blocks in $`I`$ account for $`\Omega(b)`$ lost bits each on average, so there are only $`O(c/b)`$ of them. By maximality, every set of remaining blocks still has high entropy. High entropy in both players' inputs makes inner products behave like independent fair coins, so the remaining output bits take every possible pattern. The resulting subrectangle maps onto exactly the subcube $`\{w: w_I=z_I\}`$, and $`I`$ is the certificate.

One wrinkle remains. A random point of $`G^{-1}(z)`$ has correlated halves $`x`$ and $`y`$, while a rectangle is a product set. The proof handles this by resampling the two halves independently, and it sets the entropy thresholds so that this is affordable.

## Tools: min-entropy and density

Bold letters denote random variables. The min-entropy of $`\mathbf{x}`$ is

```math
H_\infty(\mathbf{x})=\min_x \log\frac{1}{\Pr[\mathbf{x}=x]},
```

so $`H_\infty(\mathbf{x})\ge h`$ means that no outcome has probability above $`2^{-h}`$. Three elementary facts are used.

- **(E1)** Conditioning on an event of probability $`p`$ lowers min-entropy by at most $`\log(1/p)`$, since each outcome's probability grows by a factor of at most $`1/p`$.
- **(E2)** If $`\mathbf{v}`$ takes at most $`2^s`$ values, then $`H_\infty(\mathbf{u})\ge H_\infty(\mathbf{u}\mathbf{v})-s`$, since $`\Pr[\mathbf{u}=u]`$ is a sum of at most $`2^s`$ joint probabilities.
- **(E3)** If $`\mathbf{u}`$ and $`\mathbf{v}`$ are independent, then $`H_\infty(\mathbf{u}\mathbf{v})=H_\infty(\mathbf{u})+H_\infty(\mathbf{v})`$.

For a set $`I`$ of blocks, $`\mathbf{x}_I`$ is the restriction of $`\mathbf{x}`$ to those blocks. The pair $`\mathbf{x}\mathbf{y}`$ is **$`\delta`$-dense** if $`H_\infty(\mathbf{x}_I\mathbf{y}_I)\ge\delta\cdot 2b|I|`$ for every $`I`$. Since $`\mathbf{x}_I\mathbf{y}_I`$ has $`2b|I|`$ bits, this says that every set of blocks retains at least a $`\delta`$ fraction of its maximum entropy.

## Step 1: dense independent inputs produce every output

This step justifies the claim that the remaining output bits take every pattern. I state it for $`N\le n`$ blocks, because it will be applied after some blocks have been removed. The block length stays $`b=100\log n`$.

> **Lemma 9.** Let $`\mathbf{x}`$ and $`\mathbf{y}`$ be independent, each consisting of $`N\le n`$ blocks of $`b`$ bits. If $`\mathbf{x}\mathbf{y}`$ is 0.6-dense, then $`\mathbf{z}=G(\mathbf{x},\mathbf{y})`$ takes every value in $`\{0,1\}^N`$ with positive probability.

The proof shows that every parity of output bits is nearly unbiased, and then that this forces $`\mathbf{z}`$ to be nearly uniform.

**Parities are nearly unbiased.** Fix a nonempty $`I`$ and let $`m=b|I|`$. The parity of the bits $`\mathbf{z}_I`$ is $`\sum_{i\in I}\langle \mathbf{x}_i,\mathbf{y}_i\rangle=\langle\mathbf{x}_I,\mathbf{y}_I\rangle \bmod 2`$. This is one long inner product, which is why the inner-product gadget is convenient. The paper now cites a theorem of Chor and Goldreich [CG88, Theorem 9]. Here is a short direct argument.

Let $`p`$ and $`q`$ be the probability vectors of $`\mathbf{x}_I`$ and $`\mathbf{y}_I`$, and let $`M`$ be the $`2^m\times 2^m`$ matrix with entries $`M_{uv}=(-1)^{\langle u,v\rangle}`$. Its rows are orthogonal with squared length $`2^m`$, so its operator norm is $`2^{m/2}`$. Also $`\|p\|_2^2\le\max_u p(u)=2^{-H_\infty(\mathbf{x}_I)}`$, and similarly for $`q`$. By independence,

```math
\left|\mathbf{E}\,(-1)^{\langle\mathbf{x}_I,\mathbf{y}_I\rangle}\right| = |p^{T}Mq| \le 2^{\left(m-H_\infty(\mathbf{x}_I)-H_\infty(\mathbf{y}_I)\right)/2}.
```

By (E3) and 0.6-density, $`H_\infty(\mathbf{x}_I)+H_\infty(\mathbf{y}_I)=H_\infty(\mathbf{x}_I\mathbf{y}_I)\ge 1.2\,b|I|=1.2\,m`$. So the right side is at most $`2^{-0.1\,b|I|}=n^{-10|I|}`$.

**Why 0.6.** The bound is useful only if the two entropies sum to more than $`m`$, that is, if the density exceeds $`1/2`$. This is a real barrier. If $`x`$ is zero on its first half and $`y`$ is zero on its second half, the joint entropy rate is exactly $`1/2`$ and the inner product is always 0.

**From parities to the distribution.** Let $`\chi_I(z)=(-1)^{\sum_{i\in I}z_i}`$. Fourier inversion on $`\{0,1\}^N`$ gives

```math
2^N\Pr[\mathbf{z}=z]=\sum_{I\subseteq[N]}\chi_I(z)\,\mathbf{E}[\chi_I(\mathbf{z})].
```

The term $`I=\emptyset`$ contributes 1. The other terms are bounded by the previous step, so

```math
\left|2^N\Pr[\mathbf{z}=z]-1\right|\le\sum_{k=1}^{N}\binom{N}{k}n^{-10k}\le\sum_{k\ge1}n^{-9k}<1.
```

Hence $`\Pr[\mathbf{z}=z]>0`$ for every $`z`$. This is where $`b=\Theta(\log n)`$ is needed: the bias of a $`k`$-bit parity must be small enough to beat the $`\binom{N}{k}`$ parities of that size. The paper records the quantitative form, that $`\mathbf{z}`$ is $`\epsilon`$-uniform for $`\epsilon=2^{-b/20}`$. Only full support is used later.

## Step 2: choose a rectangle that sees much of the preimage of z

Let $`\Pi`$ be a cover of the 0-entries of $`f\circ G`$ by $`2^c`$ rectangles, and fix $`z\in f^{-1}(0)`$. The target is a certificate for $`z`$ of size $`O(c/b)`$.

Let $`\mathbf{x}\mathbf{y}`$ be uniform on $`G^{-1}(z)`$. Every point of $`G^{-1}(z)`$ is a 0-entry of $`f\circ G`$, so $`\Pi`$ covers all of them. By averaging, some $`R=X\times Y`$ in $`\Pi`$ satisfies $`\Pr[\mathbf{x}\mathbf{y}\in R]\ge 2^{-c}`$.

Starting from $`G^{-1}(z)`$, rather than from all inputs, is what will guarantee that the final certificate accepts this particular $`z`$.

## Step 3: fix the blocks that lost too much entropy

Condition on $`\mathbf{x}\mathbf{y}\in R`$. Let $`I\subseteq[n]`$ be a maximum-size set of blocks violating 0.8-density, meaning that some outcome $`\alpha`$ has

```math
\Pr[\mathbf{x}_I\mathbf{y}_I=\alpha\mid\mathbf{x}\mathbf{y}\in R]>2^{-1.6\,b|I|}.
```

If no set violates 0.8-density, take $`I=\emptyset`$. Now condition also on $`\mathbf{x}_I\mathbf{y}_I=\alpha`$, and call the result $`\mathbf{x}'\mathbf{y}'`$. Write $`\bar I=[n]\setminus I`$.

> **Claim 10.** $`\mathbf{x}'_{\bar I}\mathbf{y}'_{\bar I}`$ is 0.8-dense.

This is where maximality is used. Suppose a nonempty $`J\subseteq\bar I`$ violates density, so some $`\beta`$ has $`\Pr[\mathbf{x}'_J\mathbf{y}'_J=\beta]>2^{-1.6\,b|J|}`$. Multiplying by the probability of $`\alpha`$ gives

```math
\Pr[\mathbf{x}_I\mathbf{y}_I=\alpha,\ \mathbf{x}_J\mathbf{y}_J=\beta\mid\mathbf{x}\mathbf{y}\in R]>2^{-1.6\,b|I|}\cdot2^{-1.6\,b|J|}=2^{-1.6\,b|I\cup J|}.
```

So the strictly larger set $`I\cup J`$ also violates density, contradicting the choice of $`I`$.

> **Claim 11.** $`|I|\le O(c/b)`$.

This compares the entropy before and after conditioning on $`R`$. Before conditioning, $`\mathbf{x}\mathbf{y}`$ is uniform on $`G^{-1}(z)=\prod_i g^{-1}(z_i)`$, so the blocks are independent and block $`i`$ is uniform on $`g^{-1}(z_i)`$. The inner product is nearly balanced: both $`|g^{-1}(0)|`$ and $`|g^{-1}(1)|`$ are at least $`2^{2b}/4`$. Hence $`H_\infty(\mathbf{x}_I\mathbf{y}_I)\ge 2(b-1)|I|`$.

Conditioning on $`R`$ has probability at least $`2^{-c}`$, so by (E1) the min-entropy is still at least $`2(b-1)|I|-c`$. If $`I`$ is nonempty, it violates 0.8-density, so the min-entropy is also below $`1.6\,b|I|`$. Combining the two bounds,

```math
(0.4\,b-2)\,|I|<c.
```

Since $`b\ge100`$, this gives $`|I|<c/(0.38\,b)`$.

This is the exchange rate in the theorem: on average, each fixed block costs the rectangle at least about $`0.4b`$ bits, and the whole budget is $`c`$ bits. It is also why the threshold must be a constant below 1. With a threshold too close to 1, $`I`$ could be a set that had lost almost nothing per block on average, and its size would not be bounded by $`O(c/b)`$.

**Two small cases.** Suppose $`z_1=0`$ and $`R`$ is the rectangle $`\{x_1=0^b\}`$. Conditioned on $`R`$, block 1 has $`x_1`$ fixed and $`y_1`$ uniform, so its entropy is $`b<1.6b`$. Block 1 violates density. It is not all of $`I`$, however, because $`I`$ has maximum size: for any other block $`j`$, the set $`\{1,j\}`$ has entropy about $`3b<3.2b`$ and also violates density, while block 1 with two other blocks has entropy about $`5b>4.8b`$ and does not. Sets avoiding block 1 do not violate density either. So $`I`$ consists of block 1 and one arbitrary other block. The certificate reads the first bit of $`z`$, as it must, plus one bit it does not need, which the $`O(c/b)`$ bound allows. Suppose instead that $`R`$ says only that the first bit of $`x_1`$ is 0. Block 1 loses about one bit of entropy, no set violates density, and $`I`$ is empty.

## Step 4: decouple the two players

Lemma 9 requires independent $`\mathbf{x}`$ and $`\mathbf{y}`$, but $`\mathbf{x}'`$ and $`\mathbf{y}'`$ are strongly correlated: they always satisfy $`G(\mathbf{x}',\mathbf{y}')=z`$. So let $`\mathbf{x}''`$ be distributed as $`\mathbf{x}'`$ alone, let $`\mathbf{y}''`$ be distributed as $`\mathbf{y}'`$ alone, and draw them independently.

> **Claim 12.** $`\mathbf{x}''_{\bar I}\mathbf{y}''_{\bar I}`$ is 0.6-dense.

Let $`J\subseteq\bar I`$. Since $`\mathbf{y}'_J`$ has $`b|J|`$ bits, (E2) and Claim 10 give

```math
H_\infty(\mathbf{x}'_J)\ge H_\infty(\mathbf{x}'_J\mathbf{y}'_J)-b|J|\ge1.6\,b|J|-b|J|=0.6\,b|J|.
```

The same bound holds for $`\mathbf{y}'_J`$. By independence and (E3), $`H_\infty(\mathbf{x}''_J\mathbf{y}''_J)\ge1.2\,b|J|`$, which is 0.6-density.

This explains the choice of 0.8. Decoupling turns joint density $`\delta`$ into density $`2\delta-1`$, and Lemma 9 needs the result to exceed $`1/2`$. So $`\delta`$ must exceed $`3/4`$, and it must stay below 1 for Claim 11.

## Step 5: read off the certificate

Let $`R'`$ be the support of $`\mathbf{x}''\mathbf{y}''`$. By independence it is a product set, the support of $`\mathbf{x}'`$ times the support of $`\mathbf{y}'`$. It has the following properties.

- **$`R'\subseteq R`$.** The pair $`\mathbf{x}'\mathbf{y}'`$ lives in $`R=X\times Y`$, so $`\mathbf{x}'`$ is always in $`X`$ and $`\mathbf{y}'`$ is always in $`Y`$. Every combination of the two is therefore in $`X\times Y`$. This is where it matters that the cover consists of rectangles. Most points of $`R'`$ may lie outside $`G^{-1}(z)`$, but they all lie in $`R`$.
- **$`G(R')`$ is fixed to $`z_I`$ on $`I`$.** On the blocks in $`I`$, both $`\mathbf{x}'`$ and $`\mathbf{y}'`$ are constants given by $`\alpha`$. Resampling does not change constants, and those blocks produce $`z_I`$ because $`G(\mathbf{x}',\mathbf{y}')=z`$.
- **$`G(R')`$ takes every pattern on $`\bar I`$.** This is Lemma 9 applied to the $`N=|\bar I|`$ remaining blocks, using Claim 12.

Therefore $`G(R')=\{w\in\{0,1\}^n: w_I=z_I\}`$, which contains $`z`$. Since $`R'\subseteq R`$ and $`R`$ contains only 0-entries of $`f\circ G`$, every $`w`$ in this subcube satisfies $`f(w)=0`$. So $`I`$ is a certificate for "$`f(z)=0`$", and by Claim 11 its size is $`O(c/b)`$.

The 0-input $`z`$ was arbitrary, so $`\mathrm{coNP}^{dt}(f)\le O(c/b)`$. Taking $`c=\mathrm{coNP}^{cc}(f\circ G)`$ and rearranging gives Theorem 4. Nothing about $`f`$ was used, which is why the theorem holds for all $`f`$ with a single gadget.

## How the theorem is used in the paper

Theorem 3 supplies an $`f`$ with $`\mathrm{coNP}^{dt}(f)\ge\mathrm{UP}^{dt}(f)^{\alpha}`$ for a constant $`\alpha>1.128`$, where $`\mathrm{UP}^{dt}`$ is the unambiguous version of certificate complexity for 1-inputs. Theorem 4 gives the lower bound on $`\mathrm{coNP}^{cc}(f\circ g^n)`$. The matching upper bound, $`\mathrm{UP}^{cc}(f\circ g^n)\le O(\mathrm{UP}^{dt}(f)\cdot b)`$, is the easy direction (inequality (2), page 3): a protocol simulates each query by guessing the relevant gadget inputs. For $`F=f\circ g^n`$, together these give $`\mathrm{coNP}^{cc}(F)\ge\Omega(\mathrm{UP}^{cc}(F)^{\alpha}\cdot\log^{1-\alpha}n)`$. The paper also uses that its particular $`F`$ satisfies $`\mathrm{UP}^{cc}(F)\ge n^{\Omega(1)}`$, so the logarithmic factor lowers the exponent only by $`o(1)`$. This separates the two communication measures, and a reduction due to Yannakakis (Figure 1) transfers the separation to Clique vs. Independent Set.

## Notes for careful readers

**Arguments supplied here that the paper leaves out**

- **Inequality (4), page 10.** The paper cites [CG88, Theorem 9] for the near-unbiasedness of the inner product. I gave a direct matrix-norm proof instead, and did not check the cited theorem's statement.
- **End of the proof of Lemma 9, page 10.** The paper passes through the indicator function of a point and its Fourier transform. I applied Fourier inversion directly, which gives the same bound.
- **Final paragraph of A.2, page 11.** The paper says that $`R'\subseteq R`$, that $`G(R')`$ is fixed on $`I`$, and that $`z\in G(R')`$, with little or no argument. The reasons in Step 5 are mine.
- **Claim 11, page 11.** The explicit inequality $`(0.4b-2)|I|<c`$ is my expansion of "these two bounds imply the claim".

**Small gaps and apparent slips**

- **Application of Lemma 9, page 11.** The lemma is stated for $`n`$ blocks but applied to the $`|\bar I|\le n`$ blocks outside $`I`$, while $`b`$ remains $`100\log n`$. The proof goes through unchanged, and I restated the lemma for $`N\le n`$ blocks to cover this.
- **Choice of $`I`$, page 11.** The text takes a maximum-size set violating 0.8-density without saying what happens if there is none. Taking $`I=\emptyset`$ with no further conditioning works, and Claims 10 and 11 then hold immediately.
- **Proof of Lemma 9, page 10.** "$`\Pr[\mathbf{z}=z]=(1\pm\epsilon)\cdot2^n`$" should read $`(1\pm\epsilon)\cdot2^{-n}`$. The later calculation uses the correct form.
- **Proof of Claim 11, page 11.** "$`g^{-1}(1),g^{-1}(0)\ge2^{2b}/4`$" refers to the sizes of these sets, so absolute value bars are missing.
- **Definition of the gadget, page 10.** The choice $`b=100\log n`$ implicitly assumes rounding to an integer and $`n\ge2`$.

**Scope.** I found no step in the proof of Theorem 4 that I could not follow. Sections 3 to 5, including the proof of Theorem 3, are only mentioned here, and nothing above should be read as a check of them.
