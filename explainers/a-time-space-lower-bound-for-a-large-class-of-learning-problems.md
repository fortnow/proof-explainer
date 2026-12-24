<!-- {"key": "upload-17b46c9c3d8a", "title": "A Time-Space Lower Bound for a Large Class of Learning Problems", "authors": "Ran Raz", "summary": "If the ±1 matrix of a learning problem has small operator norm, then any learner needs either memory quadratic in n or exponentially many samples, where n is the log of the number of concepts. The proof fixes one memory state that knows a lot about the unknown concept and shows, by tracking a high power of an inner product, that the learner reaches that state with probability smaller than one over the number of states.", "paper_url": "", "date": "2026-12-24", "model": "claude-opus-5-6"} -->
# A Time-Space Lower Bound for a Large Class of Learning Problems

Ran Raz

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

There are two finite sets, $`X`$ (concepts) and $`A`$ (possible samples), and a matrix $`M : A\times X\to\{-1,1\}`$. An unknown $`x\in X`$ is chosen uniformly. A learner sees a stream $`(a_1,b_1),(a_2,b_2),\dots`$, where each $`a_t`$ is uniform in $`A`$ and $`b_t=M(a_t,x)`$, and it must output $`x`$. Write $`n=\log_2|X|`$.

In parity learning, for example, $`A=X=\{0,1\}^n`$ and $`M(a,x)=(-1)^{a\cdot x}`$. Storing about $`n`$ random linear equations takes about $`n^2`$ bits and determines $`x`$ by Gaussian elimination. The question is whether one can use much less memory without paying an enormous number of samples. The paper shows that one cannot, for parity and for every $`M`$ of small norm.

**Norms.** All norms and inner products on functions use averages, not sums:
```math
\|f\|_2=\Big(\mathbf{E}_{x\in X}[f(x)^2]\Big)^{1/2},\qquad \langle f,g\rangle=\mathbf{E}_{x\in X}[f(x)g(x)],
```
and similarly over $`A`$. The product $`(Mf)(a)=\sum_x M(a,x)f(x)`$ is an ordinary sum, and $`\|M\|_2=\sup_{f\ne 0}\|Mf\|_2/\|f\|_2`$. This equals $`\sqrt{|X|/|A|}\cdot\sigma_{\max}(M)`$ and is always at most $`2^n`$. For parity it is $`2^{n/2}`$.

With this normalization, the uniform distribution on $`X`$ has $`\ell_2`$ norm exactly $`2^{-n}`$. Read "$`2^{\delta n}\cdot 2^{-n}`$" as "$`2^{\delta n}`$ times the norm of uniform".

**The model.** A branching program of length $`m`$ and width $`d`$ (Definition 2.1) is a layered graph with layers $`0,\dots,m`$, at most $`d`$ vertices per layer, and one start vertex. Each non-leaf vertex has one outgoing edge for each possible sample $`(a,b)`$, leading to the next layer. Each leaf is labeled with an output in $`X`$. A vertex is a state of memory, so a learner with $`S`$ bits of memory is a program of width $`2^S`$. Nothing else about the learner is restricted.

> **Theorem 1.** Suppose $`\|M\|_2\le 2^{\gamma n}`$ with $`\gamma<1`$ (not necessarily constant). For any constant $`c'<\frac13`$ there is a constant $`\epsilon'>0`$ such that, with $`c=c'(1-\gamma)^2`$ and $`\epsilon=\epsilon'(1-\gamma)`$, every branching program of length at most $`2^{\epsilon n}`$ and width at most $`2^{cn^2}`$ for this learning problem succeeds with probability at most $`O(2^{-\epsilon n})`$.

So a learner needs either $`\Omega((1-\gamma)^2n^2)`$ bits of memory or $`2^{\Omega((1-\gamma)n)}`$ samples. For parity, $`\gamma=\frac12`$, which gives a new proof of the earlier bound of [R16].

**Notation.** I write $`\mathbb{P}_v`$ and $`\mathbb{P}_e`$ for the paper's $`\mathbb{P}_{x|v}`$ and $`\mathbb{P}_{x|e}`$. The introduction uses a second epsilon, equal to $`1-\gamma`$. I always write $`1-\gamma`$ for that and keep $`\epsilon`$ for the one in Theorem 1.

## The obvious approach and the idea that replaces it

For a vertex $`v`$, let $`\mathbb{P}_v`$ be the distribution of $`x`$ given that the computation reaches $`v`$. This is what the learner knows at $`v`$. To output $`x`$ reliably, the learner must reach a vertex whose $`\mathbb{P}_v`$ is far from uniform.

The natural plan is to show that knowledge grows slowly. That is false in general: each sample can halve the set of candidates, and a learner with unlimited memory knows $`x`$ after roughly $`n`$ samples in the parity case. The argument has to use the memory bound, and the only thing the memory bound says is that there are few vertices.

This suggests a union bound. Fix one vertex $`s`$ at which a lot is known, and show that $`\Pr[\text{reach } s]`$ is well below $`2^{-\epsilon n-cn^2}`$, roughly one over the maximum number of vertices. The task is now different, because the target is fixed in advance.

**The key idea.** A learner makes fast progress towards knowing *something*, but not towards knowing the particular thing that $`s`$ knows. Measure progress towards $`s`$ by $`\langle\mathbb{P}_v,\mathbb{P}_s\rangle`$. A sample $`(a,b)`$ deletes the $`x'`$ with $`M(a,x')\neq b`$, about half the mass of $`\mathbb{P}_v`$, and rescales the rest by about 2. For all but an exponentially small fraction of $`a`$, it also deletes about half the mass of the product $`\mathbb{P}_v\cdot\mathbb{P}_s`$, because $`M`$ has small norm. The two effects cancel and the inner product hardly moves. Only a rare $`a`$ can raise it, and by a factor of about 2 at most. Reaching $`s`$ requires raising it by $`2^{2\delta n}`$, so it requires about $`2\delta n`$ rare events, each of probability $`2^{-\Omega(n)}`$. That gives $`2^{-\Omega(n^2)}`$.

To make this rigorous, the paper tracks the expectation of $`\langle\mathbb{P}_v,\mathbb{P}_s\rangle^{\beta n}`$. The first moment alone would only yield $`\Pr(s)\lesssim 2^{-2\delta n}`$, which corresponds to linear memory. The power $`\beta n`$ turns this into $`2^{-2\delta\beta n^2}`$.

## The parity picture

Here is the cancellation in a special case. Suppose $`\mathbb{P}_v`$ is uniform on an affine subspace $`V`$ given by $`j`$ independent linear equations, and $`\mathbb{P}_s`$ is uniform on $`W`$ given by $`r`$ independent equations. Suppose $`V\cap W\neq\emptyset`$, and let $`k`$ be the dimension of the space of equations the two systems share. Then $`|V\cap W|=2^{n-j-r+k}`$, so
```math
\langle\mathbb{P}_v,\mathbb{P}_s\rangle=2^{-n}\cdot\frac{|V\cap W|}{|V|\,|W|}=2^{-2n}\cdot 2^{k}.
```

The inner product counts shared equations. Now a new equation with random left-hand side $`a`$ arrives.

- If $`a`$ is outside the span of the two systems, then $`k`$ does not change, although the learner has learned something new.
- If $`a`$ is in the combined span but not in the span of $`V`$'s equations, then $`k`$ rises by 1 (or the intersection becomes empty). This has probability at most $`2^{j+r-k-n}`$.

To arrive at $`s`$, the learner must raise $`k`$ from 0 to $`r`$, one rare event at a time. General vertices do not correspond to subspaces, and the proof below does not assume that they do.

## Parameters

Choose constants $`\delta',\beta'>0`$ with $`\beta'+6\delta'<2`$, and then $`\epsilon'>0`$ with $`10\epsilon'<2-\beta'-6\delta'`$. Set $`\delta=\delta'(1-\gamma)`$, $`\beta=\beta'(1-\gamma)`$, $`\epsilon=\epsilon'(1-\gamma)`$. Then
```math
10\epsilon<2(1-\gamma)-\beta-6\delta,\qquad\text{and hence}\qquad 5\epsilon<1-\gamma-3\delta .
```

Here $`\delta`$ sets how much knowledge counts as "a lot", $`\beta n`$ is the power, and $`\epsilon`$ is slack. Take $`m=2^{\epsilon n}`$ and $`d=2^{cn^2}`$.

"Large enough" below means that $`(1-\gamma)n`$ exceeds a constant depending only on $`\delta',\beta',\epsilon'`$ and $`c'`$. If $`(1-\gamma)n`$ is bounded, then $`2^{-\epsilon n}`$ is bounded below and the theorem holds trivially because of the $`O`$.

## The truncated path

The analysis needs three things to be under control at every vertex, so the paper follows a path $`\mathcal{T}`$ that copies the computation path but stops when one of them fails (Section 4.1). Let $`E_v`$ be the event that $`\mathcal{T}`$ reaches $`v`$, let $`\Pr(v)=\Pr(E_v)`$, and from now on let $`\mathbb{P}_v`$ be the distribution of $`x`$ given $`E_v`$. The definition is by induction on layers. At a vertex $`v`$ in layer $`i`$, $`\mathcal{T}`$ stops if any of these holds:

1. $`v`$ is **significant**: $`\|\mathbb{P}_v\|_2>2^{\delta n}\cdot2^{-n}`$.
2. $`x\in\mathrm{Sig}(v)`$, where $`\mathrm{Sig}(v)=\{x':\mathbb{P}_v(x')>2^{2(\delta+\epsilon)n}\cdot2^{-n}\}`$.
3. $`a_{i+1}\in\mathrm{Bad}(v)`$, where $`\mathrm{Bad}(v)=\{\alpha:|(M\mathbb{P}_v)(\alpha)|\ge2^{(\delta+\gamma+\epsilon)n}\cdot2^{-n}\}`$.
4. $`v`$ is a leaf.

Rule 1 keeps the $`\ell_2`$ norm of the current knowledge small. Rule 2 caps it pointwise. Rule 3 ensures that the next bit $`b`$ is nearly unbiased, because $`(M\mathbb{P}_v)(a)=\Pr[M(a,x)=1\mid E_v]-\Pr[M(a,x)=-1\mid E_v]`$.

## Step 1: it suffices to bound the probability of reaching a significant vertex

> **Lemma 4.1.** $`\mathcal{T}`$ reaches a significant vertex with probability at most $`O(2^{-\epsilon n})`$.

This step derives Theorem 1 from the lemma (Section 4.2). If $`\mathcal{T}`$ reaches a leaf, it agrees with the computation path. So the program's success probability is at most the probability that $`\mathcal{T}`$ stops early, plus the probability that it reaches a leaf with the correct label.

**Rule 2 rarely fires (Claim 4.2).** If $`v`$ is not significant, then
```math
\mathbf{E}_{x'\sim\mathbb{P}_v}[\mathbb{P}_v(x')]=\sum_{x'}\mathbb{P}_v(x')^2=2^n\|\mathbb{P}_v\|_2^2\le2^{2\delta n}\cdot2^{-n}.
```
By Markov's inequality, $`\Pr[x\in\mathrm{Sig}(v)\mid E_v]\le2^{-2\epsilon n}`$.

**Rule 3 rarely fires (Claim 4.3).** This is the first use of the norm hypothesis. If $`v`$ is not significant, then
```math
\mathbf{E}_{\alpha\in A}\big[|(M\mathbb{P}_v)(\alpha)|^2\big]=\|M\mathbb{P}_v\|_2^2\le2^{2\gamma n}\cdot2^{2\delta n}\cdot2^{-2n},
```
and Markov gives $`\Pr[a_{i+1}\in\mathrm{Bad}(v)]\le2^{-2\epsilon n}`$. The event $`E_v`$ depends only on $`x,a_1,\dots,a_i`$, so $`a_{i+1}`$ is still uniform given $`E_v`$.

In each layer, averaging over the non-significant vertices shows that each rule fires with probability at most $`2^{-2\epsilon n}`$. Over $`2^{\epsilon n}`$ layers this totals at most $`2^{-\epsilon n}`$ per rule. Rule 1 is covered by Lemma 4.1.

**Non-significant leaves guess badly (Claim 4.4).** If $`v`$ is not significant, then $`\mathbb{P}_v(x')^2\le2^n\|\mathbb{P}_v\|_2^2\le2^{2\delta n-n}`$ for every $`x'`$. So any fixed output is correct with probability at most $`2^{-(1/2-\delta)n}<2^{-\epsilon n}`$. Significant leaves are again covered by Lemma 4.1.

It remains to prove Lemma 4.1. **Fix a significant vertex $`s`$** with $`\Pr(s)>0`$. The goal is an upper bound on $`\Pr(s)`$.

## Step 2: what one edge does to the distribution

Let $`e`$ be an edge from $`v`$ labeled $`(a,b)`$ that $`\mathcal{T}`$ traverses with positive probability. Then $`v`$ is not significant and $`a\notin\mathrm{Bad}(v)`$. Given $`E_v`$, the path crosses $`e`$ exactly when $`a_{i+1}=a`$, $`x\notin\mathrm{Sig}(v)`$ and $`M(a,x)=b`$. Hence (Claim 4.5) $`\mathbb{P}_e(x')=\mathbb{P}_v(x')/c_e`$ if $`x'\notin\mathrm{Sig}(v)`$ and $`M(a,x')=b`$, and $`\mathbb{P}_e(x')=0`$ otherwise. The normalizer is
```math
c_e=\Pr[x\notin\mathrm{Sig}(v)\wedge M(a,x)=b\mid E_v]\ \ge\ \tfrac12-2^{(\delta+\gamma+\epsilon)n-n}-2^{-2\epsilon n}\ >\ \tfrac12-2\cdot2^{-2\epsilon n}.
```
The two losses come from rule 3 and Claim 4.2, and the last inequality uses $`3\epsilon<1-\gamma-\delta`$. So crossing an edge rescales the surviving mass by at most slightly more than 2.

**Consequence: $`s`$ is only barely significant.** For large enough $`n`$ we have $`c_e>\frac14`$, so $`\|\mathbb{P}_e\|_2\le4\|\mathbb{P}_v\|_2\le4\cdot2^{\delta n}\cdot2^{-n}`$ (Claim 4.6). The start vertex has the uniform distribution and is not significant, so $`s`$ has incoming edges, and $`\mathbb{P}_s`$ is a convex combination of the $`\mathbb{P}_e`$ over those edges. By convexity (Claim 4.7),
```math
\|\mathbb{P}_s\|_2\le4\cdot2^{\delta n}\cdot2^{-n}.
```
This is the second benefit of rule 1: because the path stops at the first significant vertex, a reachable significant vertex cannot be far over the threshold.

## Step 3: the progress measure

Let $`L_i`$ be the vertices of layer $`i`$ with $`\Pr(v)>0`$, and $`\Gamma_i`$ the edges from layer $`i-1`$ to layer $`i`$ with $`\Pr(e)>0`$. Define
```math
\mathcal{Z}_i=\sum_{v\in L_i}\Pr(v)\,\langle\mathbb{P}_v,\mathbb{P}_s\rangle^{\beta n},\qquad
\mathcal{Z}'_i=\sum_{e\in\Gamma_i}\Pr(e)\,\langle\mathbb{P}_e,\mathbb{P}_s\rangle^{\beta n}.
```

Two values anchor the scale. At the start vertex, $`\langle\mathcal{U}_X,\mathbb{P}_s\rangle=2^{-2n}`$ (Claim 4.9), so $`\mathcal{Z}_0=2^{-2\beta n^2}`$. At the target, $`\langle\mathbb{P}_s,\mathbb{P}_s\rangle=\|\mathbb{P}_s\|_2^2>2^{2\delta n}\cdot2^{-2n}`$ (Claim 4.8). If $`\mathcal{Z}_i`$ stays near $`\mathcal{Z}_0`$, then $`\Pr(s)`$ must be about $`2^{-2\delta\beta n^2}`$ or less.

## Step 4: one sample barely changes the measure

This is the main step.

> **Claim 4.10.** For every vertex $`v`$ with $`\Pr(v)>0`$, with $`\Gamma_{out}(v)`$ the outgoing edges of positive probability,
> ```math
> \sum_{e\in\Gamma_{out}(v)}\frac{\Pr(e)}{\Pr(v)}\langle\mathbb{P}_e,\mathbb{P}_s\rangle^{\beta n}\le\langle\mathbb{P}_v,\mathbb{P}_s\rangle^{\beta n}\big(1+2^{-1.9\epsilon n}\big)+\big(2^{-2n+2}\big)^{\beta n}.
> ```

If $`v`$ is significant or a leaf, the left side is an empty sum. Assume it is neither.

**Reduce to one function.** Let $`P`$ be $`\mathbb{P}_v`$ with the values on $`\mathrm{Sig}(v)`$ set to 0, let $`f=P\cdot\mathbb{P}_s`$ pointwise, and let $`F=\sum_{x'}f(x')`$. The function $`f`$ is the overlap between what $`v`$ knows and what $`s`$ knows, and
```math
2^{-n}F=\langle P,\mathbb{P}_s\rangle\le\langle\mathbb{P}_v,\mathbb{P}_s\rangle .
```
For an edge labeled $`(a,b)`$, Step 2 says that $`\langle\mathbb{P}_e,\mathbb{P}_s\rangle`$ is $`c_e^{-1}2^{-n}`$ times the sum of $`f`$ over $`\{x':M(a,x')=b\}`$. That sum is $`\frac12\big(F+b\,(Mf)(a)\big)`$. Using the bound on $`c_e`$,
```math
\langle\mathbb{P}_e,\mathbb{P}_s\rangle<2^{-n}\big(F+|(Mf)(a)|\big)\big(1+2^{-2\epsilon n+3}\big).
```
This is Equation (3), and it is the cancellation described earlier: the $`\frac12`$ from deleting mass meets the $`2`$ from rescaling. The error is governed by $`|(Mf)(a)|/F`$, the correlation of row $`a`$ with the overlap.

**Case I: $`F\le2^{-n}`$.** The overlap is no larger than its value at the start vertex. Since $`|(Mf)(a)|\le F`$, every edge has $`\langle\mathbb{P}_e,\mathbb{P}_s\rangle<4\cdot2^{-2n}`$. The probabilities $`\Pr(e)/\Pr(v)`$ sum to at most 1, so the left side is at most $`(2^{-2n+2})^{\beta n}`$, the additive term in the claim.

**Case II: $`F\ge2^{-n}`$.** Let $`t(a)=\big((Mf)(a)/F\big)^2\in[0,1]`$. For each $`a`$, the two edges labeled $`(a,1)`$ and $`(a,-1)`$ have total conditional probability at most $`1/|A|`$. Raising Equation (3) to the power $`\beta n`$ and summing gives (Equation (5))
```math
\sum_{e}\frac{\Pr(e)}{\Pr(v)}\langle\mathbb{P}_e,\mathbb{P}_s\rangle^{\beta n}<\langle\mathbb{P}_v,\mathbb{P}_s\rangle^{\beta n}\cdot\mathbf{E}_{a\in A}\Big[\big(1+\sqrt{t(a)}\big)^{\beta n}\Big]\cdot\big(1+2^{-2\epsilon n+3}\big)^{\beta n}.
```
It remains to show that the expectation is $`1`$ plus something exponentially small.

*The average of $`t`$ is tiny.* The function $`f`$ is not concentrated: rule 2 caps $`P`$ pointwise and Step 2 bounds $`\|\mathbb{P}_s\|_2`$, so
```math
\|f\|_2\le2^{2(\delta+\epsilon)n}2^{-n}\cdot\|\mathbb{P}_s\|_2\le2^{(3\delta+2\epsilon)n+2}\cdot2^{-2n}.
```
This is the reason for rule 2, since an $`\ell_2`$ bound on each factor would not bound the $`\ell_2`$ norm of the product. Now use the norm hypothesis a second time, together with $`F\ge2^{-n}`$:
```math
\mathbf{E}_a[t(a)]=\frac{\|Mf\|_2^2}{F^2}\le\frac{\|M\|_2^2\,\|f\|_2^2}{F^2}\le2^{-(2-2\gamma-6\delta-4\epsilon)n+4}.
```
Call the right side $`\tau`$. The $`6\delta`$ is twice $`3\delta`$: one $`\delta`$ from $`\|\mathbb{P}_s\|_2`$ and two from the pointwise cap.

*From the average of $`t`$ to the average of the power.* Let $`g(t)=(1+\sqrt t)^{\beta n}`$. It is increasing, and differentiating twice shows that $`g''(t)`$ has the sign of $`(\beta n-2)\sqrt t-1`$. So $`g`$ is concave on $`[0,\theta]`$ with $`\theta=1/(\beta n-2)^2`$. Split the values of $`a`$ at $`\theta`$.

- *Typical $`a`$, with $`t(a)\le\theta`$.* Replace $`t(a)`$ by 0 for all other $`a`$. This only adds nonnegative terms to the sum over typical $`a`$, and all values now lie in the concave range. By Jensen's inequality and monotonicity, the contribution is at most $`g(\tau)`$. Since $`\sqrt\tau=2^{-(1-\gamma-3\delta-2\epsilon)n+2}`$, for large enough $`n`$
```math
g(\tau)=(1+\sqrt\tau)^{\beta n}<1+2^{-(1-\gamma-3\delta-3\epsilon)n}<1+2^{-2\epsilon n},
```
where the last inequality uses $`5\epsilon<1-\gamma-3\delta`$.

- *Rare $`a`$, with $`t(a)>\theta`$.* By Markov, their fraction is at most $`\tau(\beta n-2)^2<2^{-(2-2\gamma-6\delta-5\epsilon)n}`$. Each contributes at most $`2^{\beta n}`$, because $`t(a)\le1`$. The total is below $`2^{-(2-2\gamma-\beta-6\delta-5\epsilon)n}<2^{-5\epsilon n}`$, using $`10\epsilon<2-2\gamma-\beta-6\delta`$.

The second item is what limits the power. A rare sample can double the inner product, which costs $`2^{\beta n}`$ after taking the power, and this must be paid for by the rarity $`2^{-(2-2\gamma-6\delta)n}`$.

Altogether the expectation is at most $`1+2^{-2\epsilon n}+2^{-5\epsilon n}<1+2^{-2\epsilon n+3}`$. The full multiplicative factor is then at most $`(1+2^{-2\epsilon n+3})^{\beta n+1}<1+2^{-1.9\epsilon n}`$ for large enough $`n`$. This proves Claim 4.10.

## Step 5: add up over all layers

**From vertices to edges (Claim 4.11).** Multiply Claim 4.10 by $`\Pr(v)`$ and sum over $`v\in L_{i-1}`$:
```math
\mathcal{Z}'_i\le\mathcal{Z}_{i-1}\big(1+2^{-1.9\epsilon n}\big)+\big(2^{-2n+2}\big)^{\beta n}.
```

**From edges back to vertices (Claim 4.12).** Merging edges into a vertex is where the learner forgets. For $`v\in L_i`$, the distribution $`\mathbb{P}_v`$ is the average of $`\mathbb{P}_e`$ over incoming edges, weighted by $`\Pr(e)/\Pr(v)`$, so $`\langle\mathbb{P}_v,\mathbb{P}_s\rangle`$ is the same average of $`\langle\mathbb{P}_e,\mathbb{P}_s\rangle`$. Since $`y\mapsto y^{\beta n}`$ is convex, Jensen's inequality gives $`\mathcal{Z}_i\le\mathcal{Z}'_i`$. Forgetting never helps, however the program chooses to merge.

**Unrolling (Claim 4.13).** Each layer multiplies $`\mathcal{Z}`$ by at most $`1+2^{-1.9\epsilon n}`$ and adds at most $`q=(2^{-2n+2})^{\beta n}`$, and $`\mathcal{Z}_0\le q`$. There are at most $`m=2^{\epsilon n}`$ layers, so the multiplicative factors compound to $`1+o(1)`$, and
```math
\mathcal{Z}_i\le q\,(m+1)\big(1+2^{-1.9\epsilon n}\big)^m\le2^{2(\beta+\epsilon)n}\cdot2^{-2\beta n^2}.
```
This is where the bound on the number of samples is used in the main argument. Up to a factor $`2^{O(n)}`$, the measure never rises above its starting value $`2^{-2\beta n^2}`$. (It may fall, for example when paths stop; only the upper bound is needed.)

## Step 6: the union bound and the constant

If $`s`$ is in layer $`i`$, its own term in $`\mathcal{Z}_i`$ gives
```math
\Pr(s)\cdot2^{2\delta\beta n^2}\cdot2^{-2\beta n^2}<\mathcal{Z}_i\le2^{2(\beta+\epsilon)n}\cdot2^{-2\beta n^2},
```
so $`\Pr(s)\le2^{2(\beta+\epsilon)n}\cdot2^{-2\delta\beta n^2}`$, where $`2\delta\beta=2\delta'\beta'(1-\gamma)^2`$.

To make $`2\delta'\beta'`$ as large as possible subject to $`\beta'+6\delta'<2`$, take $`\beta'`$ just below $`1`$ and $`\delta'`$ just below $`\frac16`$. Then $`2\delta'\beta'`$ can be any constant below $`\frac13`$. Given $`c'<\frac13`$, choose $`\tilde c`$ with $`c'<\tilde c<2\delta'\beta'<\frac13`$. For large enough $`n`$, $`\Pr(s)\le2^{-\tilde c(1-\gamma)^2n^2}`$.

There are at most $`2^{\epsilon n}\cdot2^{c'(1-\gamma)^2n^2}`$ significant vertices. The union bound gives total probability at most
```math
2^{\epsilon n-(\tilde c-c')(1-\gamma)^2n^2}\le2^{-\epsilon n}
```
for large enough $`n`$. This proves Lemma 4.1, and with Step 1 it proves Theorem 1. The width of the program enters only in this union bound, as the paper remarks on page 9.

## Where each hypothesis is used

- **$`\|M\|_2\le2^{\gamma n}`$** is used twice: to show that few samples $`a`$ have a predictable answer $`b`$ (Claim 4.3), and to show that few samples correlate with the overlap $`f`$ (Claim 4.10, Case II).
- **Length at most $`2^{\epsilon n}`$** is used to add up the stopping probabilities in Step 1, to keep the compounded growth bounded in Step 5, and to count vertices in Step 6.
- **Width at most $`2^{cn^2}`$** is used only in Step 6.
- **Uniform, independent samples** are used whenever $`a_{i+1}`$ is treated as uniform given $`E_v`$.

All steps of the proof are covered above. The comparisons that hold "for large enough $`n`$" are stated without writing out the elementary estimates.

## Notes for careful readers

**Arguments supplied here**

- *Equation (9), page 15.* The paper bounds the sum over $`t(a)\le1/(\beta n-2)^2`$ by concavity and monotonicity of $`g`$. That sum is normalized by $`|A|`$, not by the number of terms, so Jensen's inequality does not apply directly. Setting the other $`t(a)`$ to 0 first, as in Step 4, fixes this.
- *Claim 4.7, page 11.* The proof needs $`s`$ to have incoming edges, that is, not to be the start vertex. This holds because the start vertex has the uniform distribution, whose norm $`2^{-n}`$ is below the significance threshold.
- *"$`n`$ sufficiently large", page 6.* The theorem allows $`\gamma`$ to depend on $`n`$, and then large $`n`$ alone is not enough. For instance, $`c_e>\frac14`$ needs $`\epsilon n=\epsilon'(1-\gamma)n`$ to be large. I read the assumption as "$`(1-\gamma)n`$ is sufficiently large". This suffices for every such comparison I checked, and the remaining case is trivial because of the $`O`$.
- *Claims 4.2 and 4.3 in the union bound, page 9.* The paper phrases this as "assuming that $`\mathcal{T}`$ doesn't reach any significant vertex". I replaced the conditioning with a sum over the non-significant vertices of each layer.
- *Claim 4.13, page 16.* The paper's intermediate bound has a factor $`m`$, where Step 5 has $`m+1`$. The paper's bound is correct, but for $`i=m`$ it needs more than $`\mathcal{Z}_0\le q`$. It holds for large enough $`n`$ because $`\mathcal{Z}_0=2^{-2\beta n}q`$ is smaller than the slack gained by bounding every factor $`(1+2^{-1.9\epsilon n})^j`$ with $`j<m`$ by $`(1+2^{-1.9\epsilon n})^m`$. Step 5 uses $`m+1`$ to avoid this point, and the final bound is the same.

**Apparent slips, none affecting the result**

- *Proof of Lemma 4.1, page 17.* The text says "as $`c<c'\cdot(1-\gamma)^2`$", but Theorem 1 defines $`c=c'(1-\gamma)^2`$. What is needed is $`\tilde c>c'`$, which can be arranged because both are only required to be below $`\frac13`$.
- *Same paragraph.* The bound $`2^{-\Omega(n^2)}`$ should read $`2^{-\Omega((1-\gamma)^2n^2)}`$ when $`\gamma`$ is not constant. The conclusion still holds when $`(1-\gamma)n`$ is large.
- *Claim 4.7, page 11.* "Summing over $`x'`$" should be "averaging over $`x'`$" to match the paper's norm. The factor $`2^{-n}`$ is the same on both sides.

**A point of terminology**

- The overview (pages 5 and 6) uses "bad" for two different things. The edges avoided by $`\mathrm{Bad}(v)`$ are those where $`b`$ is predictable from $`\mathbb{P}_v`$, and avoiding them controls $`c_e`$. The rare edges in Claim 4.10 are those where $`t(a)`$ is large. The path may cross them, and the proof bounds their contribution.

I found no step that I could not follow. This is a reading of the proof and not a formal verification.
