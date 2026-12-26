<!-- {"key": "arxiv-2612.41261", "title": "Improved Worst-Case Comparison Bounds for Deterministic Median Selection", "authors": "Chaoyang Qin, Xiaoming Sun", "summary": "The paper claims that finding the median of n keys deterministically takes at least 2.32n and at most 2.87520n + O(1) comparisons in the worst case, up to lower-order terms. The lower bound is an adversary that maintains a maximum-entropy, positively correlated random cut of the keys, with imbalance penalized. The upper bound assumes no cheap algorithm exists, extracts an additive price for every partial order, and contradicts it with a finite list of inequalities; both proofs end in computer-checked case analyses.", "paper_url": "https://arxiv.org/abs/2612.41261v1", "date": "2026-12-26", "model": "claude-opus-5-6"} -->
# Improved Worst-Case Comparison Bounds for Deterministic Median Selection

Chaoyang Qin, Xiaoming Sun

*An AI-written explainer of [the paper](https://arxiv.org/abs/2612.41261v1). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

An algorithm receives $`n`$ distinct keys and may only compare pairs of them. Let $`V_k(n)`$ be the minimum, over deterministic algorithms, of the worst-case number of comparisons needed to return the $`k`$th smallest key. For odd $`n`$ let $`M(n)=V_{(n+1)/2}(n)`$ be the cost of the median. For even $`n`$ let $`D_n`$ be the cost of returning the set of the $`n/2`$ smallest keys.

> **Theorem 1.1.** For odd $`n`$, $`\frac{\ln 1.74327}{-\ln 0.78698}\,n-O(\sqrt n\ln^2(2n))\le M(n)\le 2.87520\,n+O(1)`$. For even $`n`$ the same bounds hold for $`D_n`$.

The lower coefficient is about $`2.320004`$. The upper bound follows from a statement about all ranks.

> **Theorem 1.2.** Uniformly for $`1\le k\le n`$, $`V_k(n)\le 2.90130(k-1)+2.84910(n-k)+O(1)`$.

Linear-time selection dates from 1973, but the exact constant for the median is still unknown. The previous bounds, cited from Dor and Zwick, were $`(2+\varepsilon)n`$ for a small fixed $`\varepsilon`$ and a proved upper bound below $`2.95n`$, with about $`2.942n`$ reported for a more elaborate construction (Table 1).

The two bounds have independent proofs. Each has an analytic part, argued in the text, and a finite part, delegated to exact-arithmetic scripts. I explain the analytic parts in detail and say what the finite parts check. I did not have the scripts.

Two facts from Section 1.4 are used throughout. The algorithm's knowledge is a partial order $`P`$, and either answer to a comparison of incomparable keys is consistent. When the algorithm stops, the output median must be comparable to every other key, so the graph of comparisons made is connected.

## Lower bound: the natural attempt and why it fails

Think of a cut as a labeling $`X\in\{0,1\}^P`$ with $`X_i\le X_j`$ whenever $`i<_P j`$; label 1 means "in the upper part". Call these labelings legal. Initially there are $`2^n`$ legal labelings, and each answer kills some.

Take the uniform law on legal labelings. Labelings are closed under coordinatewise minimum and maximum, so the FKG inequality says any two bits $`X_i,X_j`$ are nonnegatively correlated. If their means are $`p,q`$, the answer $`i<j`$ kills a fraction $`\Pr(X_i=1,X_j=0)\le p(1-q)`$, and the other answer kills at most $`q(1-p)`$. The product of these bounds is at most $`1/16`$, so some answer kills at most a quarter. The log-count drops by at most $`\ln(4/3)`$ per comparison, and $`\ln 2/\ln(4/3)\approx 2.41`$. (This calculation is mine, for motivation.)

The trouble is the end of the game. When the median is known, there can still be about $`2^{n/2}`$ legal labelings, because keys above the median may be labeled freely when the median has label 0. Half the entropy is never spent, and the bound falls to about $`1.2n`$.

One could count only balanced cuts, with equally many zeros and ones, since almost none survive at the end. But balanced cuts are not closed under minimum and maximum, so the correlation inequality is lost.

**The idea.** Allow all legal cuts, but charge for imbalance, and require the random cut to be positively correlated by definition. The adversary keeps the law that maximizes entropy minus a small quadratic imbalance penalty, among laws for which FKG holds. The penalty is mild enough to be nearly invisible in any single comparison, and strong enough to make the final entropy $`O(\sqrt n\ln^2 n)`$. The price is that the constrained maximizer has no explicit formula, so its local behavior must be extracted from optimality conditions.

## The potential

A law $`\mu`$ is *log-supermodular* if $`\mu(x\wedge y)\mu(x\vee y)\ge\mu(x)\mu(y)`$. This is the hypothesis of FKG.

Fix $`R=1.74327`$, $`\rho=0.78698`$, $`b=-\ln\rho`$, $`A_0=1.00559`$, $`\eta=0.0069`$. Let $`L_0`$ be a large constant, $`\epsilon=L_0^{-2}`$, and $`\gamma=\sqrt n\,L_0^{-3}`$. The potential (Section 2.1) has three parts.

**Pending trees.** Keys start as *pending* singletons. Three kinds of comparison have isomorphic outcomes: two singletons, the minima of two pairs, and two particular matches between four-key trees. Their results stay pending, giving eight tree types of sizes 1, 2, 4, 8 (Figure 1). A pending tree of size $`s`$ is worth $`s\ln R-(s-1)b`$. Any other comparison *activates* the pending trees it touches.

**Active keys.** With $`p_i=\mathbb E X_i`$ and $`Y=\sum_i(X_i-\tfrac12)`$ over active keys, they contribute

```math
\max_{\mu,w,\mathcal M}\Big\{H(\mu)+\mathbb E\ln W-\epsilon\sum_i h(p_i)-\frac{\gamma}{n}\mathbb E Y^2+\sum_{i\in\mathcal M}J_i\Big\}.\tag{1}
```

Here $`\mu`$ ranges over log-supermodular laws on legal labelings, $`H`$ is entropy and $`h`$ is binary entropy. $`W=\prod_i w_i(X_i)`$ is a product of per-key weights, each chosen from six pairs with entries at most 1 (Table 4). Two of the pairs are "special" and reserved for keys with exactly one recorded edge.

The set $`\mathcal M`$ consists of *marked* keys, no two adjacent, each carrying the weight pair $`(0.8625,0.8505)`$ or its reverse, and each with at most one recorded lower neighbor $`l`$ and one upper neighbor $`u`$. A marked key is free to be 0 or 1 only when $`X_l=0`$ and $`X_u=1`$. Its bonus $`J_i`$ is $`\eta`$ times the average variance it then has.

**Components.** Each active component $`D`$ gets a small credit $`(\ln A_0)(1-|D|/L_0)_+`$.

Deferring the labeling of small trees matters because a pending tree is worth more than the labelings it admits. A pending pair is worth $`\ln(R^2\rho)\approx\ln 2.392`$. Labeling the pair $`0<1`$ at once with weights $`(1,r)`$ and $`(r,1)`$, $`r=0.667`$, gives total mass $`1+2r=2.334`$.

> **Proposition 2.1 (one-step bound).** For $`L_0`$ large and then $`n`$ large, every comparison has a legal answer that decreases the total potential by at most $`b=-\ln\rho`$.

## Why the one-step bound suffices

Initially the potential is $`n\ln R`$. We need it to be small at a leaf.

At a leaf the comparison graph is connected, so for large $`n`$ there are no pending trees and no component credit. Only (1) remains. Weights are at most 1, and for a marked key the bonus is outweighed by its weight, since $`\ln 0.8625+\eta/4<0`$. So the potential is at most $`H(\mu)-\frac{\gamma}{n}\mathbb E Y^2`$.

Let $`n=2m+1`$. If the median has label 0, all smaller keys have label 0. If $`j`$ of the larger keys also have label 0, then $`Y=-j-\tfrac12`$. The other case is symmetric. So $`j\le|Y|`$, and at most $`2\binom{m}{j}`$ labelings have $`j`$ exceptions. For any $`v>0`$, completing the square gives $`\gamma Y^2/n\ge vj-nv^2/(4\gamma)`$. By the Gibbs inequality $`H(\mu)+\mathbb E\ln f\le\ln\sum f`$, the terminal potential is at most

```math
\ln\Big(2\sum_j\binom{m}{j}e^{-vj}\Big)+\frac{nv^2}{4\gamma}\le \ln2+n\ln(1+e^{-v})+\frac{nv^2}{4\gamma}.
```

With $`v=\ln n`$ this is $`O(\sqrt n\ln^2 n)`$; this is where the size of $`\gamma`$ is used. Each comparison lowers the potential by at most $`b`$, so at least $`(n\ln R-O(\sqrt n\ln^2(2n)))/b`$ comparisons are made. Equal partition is handled the same way.

The rest of the lower bound proves Proposition 2.1.

## Structure of the maximizer

**Purpose: reduce any comparison to a few keys.**

> **Lemma 2.2(iii).** If $`\mu`$ maximizes (1) and a chain $`U`$ separates the recorded graph into two parts, the parts are conditionally independent given the bits of $`U`$.

*Proof.* Let $`\tilde\mu`$ have the same marginals on $`(A_1,U)`$ and $`(A_2,U)`$ but make $`A_1,A_2`$ conditionally independent given $`U`$. Any two legal words on a chain are comparable, so their minimum and maximum are the two words themselves. Hence the denominator $`\mu_U`$ cancels in the lattice inequality, and $`\tilde\mu`$ is log-supermodular. It has the same single-key marginals. The weights, the $`\epsilon`$ term and the bonuses $`J_i`$ depend only on those, so they are unchanged. Given $`U`$, the two halves of $`Y`$ were nonnegatively correlated and are now uncorrelated, so $`\mathbb E Y^2`$ does not increase. Entropy strictly increases unless conditional independence already held. $`\square`$

Consequently distinct components are independent, and a marked key or a leaf depends on the rest only through its neighbors. Its conditional probability of being 1 when free is a constant, which may be changed without destroying legality or log-supermodularity.

**Purpose: quantify how far $`\mu`$ is from a product-form law.** Define the residual

```math
\mathcal R=\ln\mu-\ln W-\epsilon\sum_i X_i\,\mathrm{logit}\,p_i+\frac{\gamma}{n}Y^2-\sum_{i\in\mathcal M}G_i-\text{const},\qquad \mathcal T(f)=\mathbb E[\mathcal R f],
```

where $`G_i`$ is an affine function with $`\mathbb E G_i=J_i`$ that is tangent to $`J_i`$, and the constant makes $`\mathbb E\mathcal R=0`$. If log-supermodularity were not imposed, optimality would give $`\mathcal R=0`$. With the constraint, we may only perturb in directions that stay log-supermodular. Tilting $`\mu`$ by $`e^{sf}`$ with $`f`$ affine is such a direction for both signs of $`s`$.

The first derivative of the objective is $`-\mathcal T(f)`$, so $`\mathcal T(f)=0`$ for every affine $`f`$. The second derivative must be nonpositive, which gives

```math
\epsilon\sum_{0<p_j<1}\frac{\mathrm{Cov}(f,X_j)^2}{p_j(1-p_j)}\le \mathrm{Var}f+\mathcal T(f^2)+O\Big(\sum_{i\in\mathcal M} c_i^2\Big),\qquad f=\sum_i c_iX_i .
```

The left side comes from the $`-\epsilon h(p_i)`$ term, which is in the potential for this purpose. Take $`f=X_i`$. Then $`f^2=X_i`$ is affine, so the right side is $`O(1)`$. Cauchy–Schwarz gives $`I_i:=\mathrm{Cov}(X_i,Y)=O(\sqrt{n/\epsilon})`$, so $`\gamma I_i/n=O(L_0^{-2})`$. In words, the imbalance penalty has a negligible effect on any one key beyond a common tilt. Taking $`f=X_i\pm X_j`$ gives $`|\mathcal T(X_iX_j)|=O(1)`$. These are the estimates (3).

The last quantity is bounded but not small, and its sign is unknown. That is the main obstacle in the next step. Lemmas 2.3 and 2.4 use (3) to show that marked keys and leaves can be averaged out with error $`O(L_0^{-2})`$, and that a special leaf's conditional probability is nearly determined.

## The trial inequality

**Purpose: turn "there is a good answer" into a finite inequality.** A *trial* is an answer, new weights and marks, and a nonnegative factor $`\Lambda(X,v)`$ on old bits $`X`$ and newly activated bits $`v`$. The new law is $`\mu\Lambda/Z`$, and it must be legal and log-supermodular. For a comparison of two active keys there are no new bits; write $`L`$ for the factor, $`Z=\mathbb E L`$, and $`\omega=W'/W`$ for the weight ratio. Lemma 2.5 then says that the change $`\Delta`$ in (1) satisfies, for every $`z>0`$,

```math
Z(\Delta-\ln z)\ \ge\ \mathbb E\big[L(1+\ln(\omega/L))\big]-z-\mathcal T(L)-(\text{mark losses})+(\text{new marks}).
```

The proof evaluates the objective at $`\mu\Lambda/Z`$, bounds the $`\epsilon`$ term by concavity of $`h`$, collects every term linear in $`L-Z`$ into $`-\mathcal T(L)`$, and uses $`Z\ln(Z/z)\ge Z-z`$. With new bits there are further terms of size $`O(L_0^{-2})`$, and $`\omega`$ also contains powers of the tilt $`u=\exp(-\gamma\,\mathbb E Y/n)`$.

If a convex combination of right-hand sides over several trials is positive, some trial has $`\Delta>\ln z`$. With $`z=\rho`$, that trial drops the potential by less than $`b`$.

## Checking every comparison

**Two active keys, no credit lost.** If one key has a label with probability at least $`0.79`$, condition on that label and answer accordingly. Then $`L`$ is an indicator, hence affine, and $`\mathcal T(L)=0`$. The score is at least $`0.79-\eta/4>\rho`$. (With special leaves present the cutoff is $`0.812`$.)

Otherwise, let the bits be $`X,Y'`$ with means $`p,q`$. For a table $`H`$ on two bits put $`\partial H=H_{00}+H_{11}-H_{10}-H_{01}`$. Then

```math
\mathbb E H=\mathcal B_{p,q}(H)+\partial H\cdot\mathrm{Cov}(X,Y'),\qquad \mathcal T(H)=\partial H\cdot\mathcal T(XY'),
```

where $`\mathcal B_{p,q}`$ is the expectation under independence. The strategy has two parts. Choose trials whose mixed density has $`\partial L=0`$, so the uncontrolled term $`\mathcal T(L)`$ vanishes. Also arrange that the score table has $`\partial\ge0`$, so its covariance term is nonnegative and can be dropped. This is where log-supermodularity is needed.

*A small case (mine).* Let $`p=q=\tfrac12`$, with no weight changes and no marks, and answer $`X\le Y'`$. Simply forbidding the word 10 gives score $`\tfrac34`$, but $`\partial L=1`$, so $`\mathcal T(XY')`$ enters. Instead take $`L_{00}=L_{11}=a`$, $`L_{01}=2a`$, $`L_{10}=0`$, so $`\partial L=0`$. The score under independence is $`a(1-\ln a-\tfrac12\ln 2)`$, maximized at $`a=1/\sqrt2`$ with value $`1/\sqrt2`$. The score table has $`\partial=2a\ln2>0`$, as required. The drop is $`\tfrac12\ln2`$ against $`\ln 2`$ per key, a ratio of exactly 2. Weight changes, mixtures and marks are what move the ratio beyond 2 to 2.32.

Appendices A.1–A.3 carry this out on subdivisions of the possible $`(p,q)`$: 80 cells for ordinary keys, 598 boxes when one special leaf brings in its neighbor, and 48 boxes for two special leaves. I summarize rather than reproduce these.

**Merging two active components.** The credit may drop by $`\ln A_0`$, so the threshold rises to $`A_0\rho`$. In exchange, when credit is lost one component has fewer than $`L_0`$ keys. By independence $`\mathcal T(X_iX_j)=2\gamma I_iI_j/n=O(L_0^{-1})`$, so no cancellation is needed. Appendix A.4 checks 272 cases.

**Activating pending trees.** Take $`\Lambda=\omega`$ on legal extensions. Then $`\mathcal T(L)=0`$, because $`L`$ depends on at most one old key or one leaf–neighbor chain, and every function on a chain is affine. The requirement becomes a comparison of total mass with $`K=(R\rho)^s`$, where $`s`$ is the number of new keys. For two pending trees it is $`A_0\rho Z>K`$, up to mark bonuses.

*A small case (mine), at tilt $`u=1`$.* Compare a singleton with the smaller key of a pair. Here $`s=3`$ and $`K\approx2.582`$. Answer that the pair's smaller key $`x`$ is below the singleton, so $`x`$ has two leaves above it. Give $`x`$ weights $`(1,0.667)`$ and each leaf the special weights $`(0.68724,1)`$. The mass is $`(1.68724)^2+0.667\approx3.514`$, and $`A_0\rho\cdot3.514\approx2.781>2.582`$.

There are 1,293 such cases, each checked for all tilts in $`[\tfrac12,2]`$; outside that range all new bits are set to one value (Section 3.2).

**Conclusion of Proposition 2.1.** A pending merge costs exactly $`b`$, and an implied comparison costs 0. Every other case holds with a fixed positive margin, and all errors are $`O(L_0^{-1})`$. Choosing $`L_0`$ large absorbs them.

## Upper bound: the obstacle and the idea

Earlier algorithms build many copies of a small partial order around centers. If $`L<z<U`$ and we learn that $`z`$ is above the target rank, we discard $`z`$ and $`U`$ and reuse whatever order is known inside $`L`$. The other case is symmetric. The difficulty is that the value of the order inside $`L`$ or $`U`$ depends on which side survives, and what it is worth later depends on the whole future algorithm. The paper avoids constructing and globally balancing such an algorithm explicitly.

**The idea.** Do not design the algorithm. Define the optimal amortized cost $`\mathcal W(G)`$ of processing many copies of each finite partial order $`G`$. Suppose a single key costs at least $`2.87520`$. Then there is a consistent additive system of prices for all partial orders, much like a dual solution of a linear program. Every algorithmic trick becomes an inequality these prices must satisfy, and finitely many tricks together are contradictory. The resulting algorithm exists but is not exhibited, as the authors state (page 2).

## The stage value and its implementation

A *stage* on $`G`$ makes comparisons and then splits the keys into clusters $`L<z<U`$. For a continuation cost $`w`$, a cluster of size $`b`$ is charged

```math
\lambda(b)+\max\{-\delta(1+|L|)+w(U),\ \delta(1+|U|)+w(L)\},\qquad\delta=0.0261,\quad \lambda(b)=C_0\ln(2b).\tag{6}
```

The maximum covers both possible releases, and $`\delta`$ lets the two sides have different rates. Let $`(Tw)(G)`$ be the best cost per copy over many copies of $`G`$. Iterating $`T`$ from $`w_0(G)=K|G|`$, with $`K=\lambda(1)+\delta`$, decreases to a fixed point $`\mathcal W=T\mathcal W`$.

> **Lemma 4.1.** If $`\mathcal W(S)<u`$ for a single key $`S`$, then $`V_k(n)\le un-\delta(n+1-2k)+O(1)`$ uniformly in $`k`$.

*Proof idea.* Some finite iterate already costs less than $`u`$, so a fixed finite schedule of stages suffices. Run it on the $`n`$ keys. The point to check is that some center can always be released. Let $`N`$ keys be live, $`r=O(1)`$ of them outside clusters, $`i`$ the target rank, and $`t`$ the number of centers. Let $`N_0`$ count centers and lower-arm keys, and $`N_1`$ centers and upper-arm keys. Centers are counted twice, so

```math
(N_0-i)+(N_1-(N-i+1))=t-r-1 .
```

If $`t>2(r+1)`$, one bracket exceeds $`t/4`$. Say it is the first. Choose a center $`z^*`$ such that the centers above it, with their arms, hold at most $`t/8`$ keys. Then more than $`i`$ keys are at most $`z^*`$, so $`z^*`$ and its upper arm may be deleted. Finding $`z^*`$ is done with approximately sorted buckets, whose cost $`\lambda(b)`$ pays for (page 17). Finally, upper releases delete $`n-k+O(1)`$ keys and lower ones $`k-1+O(1)`$, which gives the $`\delta`$ term. $`\square`$

With $`u=2.87520`$ this is Theorem 1.2, since $`u\pm\delta`$ are the two rates. So it remains to prove $`\mathcal W(S)<2.87520`$.

## Additive prices

> **Lemma 4.2.** For any finite order $`G`$ there is a function $`f\le\mathcal W`$ on finite orders, additive on disjoint unions, with $`f(G)=\mathcal W(G)`$. It does not increase when relations are added, is at most the charge (6) of any cluster, and satisfies $`f(P)\le1+\max\{f(P+x<y),f(P+y<x)\}`$.

*Proof idea.* Let $`C(z)`$ be the one-stage cost of an input with $`z_i`$ copies of $`G_i`$. Maximize $`C(z)-Q(z)`$, where $`Q`$ is a carefully chosen, very flat convex quadratic. At a maximizer every $`z_i`$ tends to infinity as $`Q`$ flattens, so any fixed exchange of copies is allowed. Maximality says the exchange changes $`C`$ by at most the change in $`Q`$, which is nearly linear with slopes $`a_i`$. Each algorithmic step is an exchange, so the slopes satisfy the listed inequalities in the limit. $`\square`$

Now fix a table of 29 *target savings* $`\tau(G)`$ (Table 7), for example $`\tau(S)=0.0448`$ for a key, $`1.0825`$ for a pair $`P`$, and $`2.584`$ for a three-chain $`I`$.

> **Lemma 4.3.** If $`\mathcal W(S)\ge2.87520`$, there are $`c_*\ge2.920`$ and an additive $`s(Z)=c_*|Z|-f(Z)`$, nondecreasing under added relations, with $`s(G)\ge\min\{s(G+x<y),s(G+y<x)\}-1`$, such that $`s(G)\ge c_*|G|-\mathcal W(G)\ge\tau(G)`$ for every table entry, with equality throughout for at least one.

*Proof.* Let $`c_*=\max_G(\mathcal W(G)+\tau(G))/|G|`$ over the table, and apply Lemma 4.2 at a maximizing $`G`$. The entry $`S`$ gives $`c_*\ge2.87520+0.0448`$. $`\square`$

So the theorem follows once we show $`s(G)>\tau(G)`$ for every entry. All targets may be assumed while attacking any one of them.

With $`r(Z)=c_*|Z|-\mathcal W(Z)`$, $`A=2.9461`$ and $`D=2.8939`$, the cluster charge becomes

```math
s(L<z<U)\ \ge\ \min\{A|L|+r(U),\ D|U|+r(L)\}-\lambda(b).\tag{9}
```

In words, a deleted key saves nearly $`2.9`$, while a returned arm saves only what its order is worth.

## Replacing the minimum by a fixed weight

**Purpose: get rid of the "min over releases" in (9).** Suppose we attach keys to one center by repeated procedures. Each procedure has a gain under a lower release and a gain under an upper release. (The paper has three rows per release, because pairs and triples on an arm can be grouped in three ways, (10). I suppress this.)

Suppose that for every probability $`p`$ of a lower release some procedure had positive $`p`$-weighted gain. A standard balancing argument (Lemma 5.1) always plays against the current deficits, and after $`m`$ rounds achieves gain $`\Omega(m)`$ under both releases. Following worst-case answers from a single key plus the inputs, (9) would give $`s(S)\ge\Omega(m)-O(\sqrt m)-O(\log m)`$, which is false for large $`m`$. Hence some weight is *hard*: no procedure has positive weighted gain there.

At a hard weight $`p`$, the two-sided minimum becomes one number. A lower arm of $`k`$ keys with return saving $`\beta`$ is worth $`pkA+(1-p)\beta`$, and an upper arm is worth $`(1-p)kD+p\beta`$. Let $`v`$ be the smallest hard $`p\ge\tfrac12`$, and $`w`$ the analogue after reversing the order; either is set to 1 if there is no hard weight in its half. Every weight strictly between $`1-w`$ and $`v`$ is not hard. Lower bounds on $`v`$ and $`w`$ are valuable, since they say deletion can be counted on with high weight.

## The representative rule

**Purpose: a way to use many copies of an order at once.** Given many copies of an order, each with a chosen key $`z`$, build a tournament on the $`z`$'s and let its winner be a fresh center. For a copy whose $`z`$ falls below the center, attach the $`l`$ keys at or below $`z`$ and continue with the rest, worth $`V_l`$. For a copy above, attach the $`u`$ keys at or above $`z`$, leaving $`V_u`$. With $`r_l,r_u`$ the return savings per copy, put

```math
X=vAl+(1-v)r_l+V_l,\qquad Y=wDu+(1-w)r_u+V_u .
```

> **Proposition 5.2 (representative case).** Each copy has saving at least $`F(X,Y)=\min(X,Y)-1-\max_{j\ge0}\frac{3+j-|X-Y|}{2^j+1}`$.

The full proposition says that a plan combining allocations, comparisons and representative choices never has computed value above $`s(G)`$.

*Proof.* The tournament is Dor and Zwick's binary product. At each level two equal subproducts are joined by comparing their distinguished keys, keeping the maximum or the minimum according to a fixed word. After removing chosen representatives we refill the holes, and the cost is the number of severed links to reusable subproducts.

For a lower representative, each minimum level severs one link per current block, and each maximum level doubles the block. So the cost per lower representative is $`\sum 2^{-\#\{\text{earlier max levels}\}}`$ over minimum levels, and symmetrically for upper ones. Write $`t\in[1,2]`$ with $`t-1=\sum_k d_k2^{-k}`$ in binary. Use "min, max" for the $`k`$th block of the word if $`d_k=1`$ and "max, min" if $`d_k=0`$. Block $`k`$ costs the lower side $`2^{-(k-1)}`$ or $`2^{-k}`$, that is $`(1+d_k)2^{-k}`$, and the upper side $`(2-d_k)2^{-k}`$. The totals are $`t`$ and $`3-t`$. Putting $`j`$ maximum levels first changes them to

```math
a=2^{-j}t,\qquad d=3+j-t .
```

Now let $`\beta<F(X,Y)`$ and assume $`X\le Y`$. Unwinding the formula for $`F`$, one can choose $`j,t`$ so that $`X-\beta-1-a>0`$ and $`Y-\beta-1-d>0`$. The 1 is the comparison that replaces each used representative.

Consider any weight $`p'`$ at the new center. If $`p'\ge v`$, attaching a lower copy has weighted gain at least $`X-\beta-1-a>0`$, because deletion beats return ($`Al>r_l`$) and more weight on deletion only helps. If $`p'\le1-w`$, attaching an upper copy works in the same way. If $`1-w<p'<v`$, the weight is not hard, so some auxiliary procedure has positive gain. Every weight is covered. Lemma 5.1 balances the gains, and (9) shows that a batch realizes more than $`\beta`$ per copy used. Since $`\beta<F(X,Y)`$ was arbitrary, the claim follows. If there is a parent center, its weight is held fixed at a hard value, so $`V_l`$ and $`V_u`$ are single numbers and the induction goes through. $`\square`$

For $`X=Y`$ the maximum is at $`j=0`$ and $`F(X,X)=X-2.5`$.

**Forests (Section 5.4).** Comparing a few representatives with each other before choosing a center gives a better operator $`\mathcal F\ge F`$, defined by a recursion on small trees. The paper computes certified lower bounds for it, for example $`\mathcal F(X,X)\ge X-2.4972369`$, and uses them as *charge pairs* $`(a,b)`$ meaning $`\mathcal F(X,Y)\ge\min(X-a,Y-b)`$.

## Finishing: the single key

I show the end of the argument for the entry $`S`$. Suppose $`s(S)=\sigma=0.0448`$. Comparing two keys gives a pair, so $`x:=s(P)\le1+2\sigma=1.0896`$.

**Step 1: raise $`v`$ and $`w`$.** At a hard weight, no test may beat the price of its input. For example, test the smaller key of a pair against the center. If it is above, both keys go above, for a value $`2(1-p)D+1.0825p-1`$. This exceeds $`x`$ for $`p<(2D-1-x)/(2D-1.0825)\approx0.786`$. The low answers are handled by pooling copies (15), but this only works once $`p`$ is large enough. The paper first excludes weights from $`\tfrac12`$ up to $`0.605`$ by a different test, the quartet opening of Section 6.1, and uses (15) from there on. Together these exclude every hard weight from $`\tfrac12`$ up to about $`0.786`$. Representative plans called A and B (Table 8) push further, reaching

```math
v\ge0.80868,\qquad w\ge0.81546 .
```

Several bounds may be advanced together along a path. At the first moment the path touched the true $`(v,w)`$, the current bounds would still be valid, and the test would beat a hard weight (Section 6.4).

**Step 2: a cascade of caps.** Let $`l\approx2.5416`$ and $`h\approx2.5140`$ be the values of one lower and one upper key at a fresh center, and $`l_j,h_j`$ those of a $`j`$-chain. Compare the minima of two pairs to get $`a<b`$, $`a<c<d`$. Its saving is at most $`1+2x`$. Choose $`b`$ as representative: below, attach $`a,b`$ and leave a pair; above, attach $`b`$ and leave the chain $`a<c<d`$. Hence $`\mathcal F(2l+x,\ h+s(I))\le1+2x`$. Since $`\mathcal F(2l+x,h+2.67126)>1+2x`$, this forces $`s(I)<2.67126`$.

In the same way, comparing the middles of two three-chains caps a five-key order $`M_5`$ by $`5.31523`$, and comparing two copies of $`M_5`$ caps a nine-key order $`X_9`$ by $`10.58458`$ (16).

**Step 3: contradiction.** Compare a designated key of $`X_9`$ with a new single key, and use the single key as representative.

- If it is larger, attach either a four-chain below, leaving $`2I`$, or the key alone, leaving $`X_9`$.
- If it is smaller, attach either the key alone, leaving $`X_9`$, or a four-chain above, leaving $`M_5+S`$.

The caps alone are not enough, because the residues $`2I`$ and $`M_5+S`$ are worth less if $`s(I)`$ or $`s(M_5)`$ lies below its cap. But the shortfalls at least double along the cascade: by monotonicity and translation invariance of $`\mathcal F`$, (16) gives $`5.31523-s(M_5)>2(2.67126-s(I))`$ and $`10.58458-s(X_9)>2(5.31523-s(M_5))`$. So $`2s(I)-s(X_9)`$ and $`s(M_5)-s(X_9)`$ are at least their values at the caps, and both outcomes are worth strictly more than $`s(X_9)+\sigma+1`$ (17). This contradicts the comparison inequality of Lemma 4.3. So $`s(S)>0.0448`$, and the entry $`S`$ is not tight.

The other 28 entries are excluded by the same tools in Appendix B: forks, the double arm $`E_*`$, quartets, pairs, $`P+S`$ and the entries built from three-chains and pairs by explicit schedules, and the remaining rooted orders (the four-chain $`J`$, the five-key order $`L`$ and the larger tournaments) by a search that closes 18,286 boxes in $`(x-1,v,w)`$. With no tight entry, Lemma 4.3 gives $`\mathcal W(S)<2.87520`$, and Lemma 4.1 gives Theorem 1.2.

## What rests on computation

I proved or sketched most of the general lemmas and summarized the finite checks. Lemmas 2.3 and 2.4 are only described above, without proof, and the segment test (Lemma 5.3), which reduces tests of $`\mathcal F`$ on boxes to finitely many segments, is not covered. For the lower bound these are the cells of Appendix A. For the upper bound they are the values of $`\mathcal F`$, the plan inequalities along the paths, and Appendix B. Table 9 lists which script covers what. The paper also states that its arguments and certificates were developed with substantial AI assistance, that the authors examined the overall structure, definitions, main theorems and high-level strategy, and that a Lean formalization is not complete (page 32).

## Notes for careful readers

**Arguments and examples I supplied**

- The motivating count giving 2.41 and 1.2, the $`1/\sqrt2`$ example, and the singleton-versus-pair activation at $`u=1`$ are mine, not the paper's.
- Section 5.3, page 22: the paper states that the binary word gives costs $`t`$ and $`3-t`$. I added the block-by-block sum.
- Section 5.2: the argument that unbounded gain at one center contradicts (9) is the paper's own (page 20); I only rephrased it with a single weight $`p`$ in place of the six rows.
- Lemma 2.3, page 10: the cancellation of all but the cross term needs $`\sum_i G_i`$ to split across the separator. This is not discussed when $`i`$ is a leaf whose neighbor is marked. It holds, because each $`G_i`$ is affine with fixed coefficients.

**Steps I could not verify**

- All script-certified claims: the cells and boxes of Appendix A, the 1,293 activations, the 6,001 values $`H_j`$ and 36,470 charge pairs of Section 5.4, and the schedules and boxes of Appendix B. I had only the PDF.
- Section 6.4 and (16)–(17): I recomputed these tests by hand at the printed parameters. The second test in (17) passes with the basic operator $`F`$. The first test in (17) and all three caps in (16) miss with $`F`$, by roughly $`10^{-4}`$ to $`10^{-3}`$. They therefore depend on the improved operator $`\mathcal F`$ at values the paper does not print. For example, the first cap needs a loss below about $`2.00607`$ at $`|X-Y|\approx0.98754`$, where $`F`$ loses about $`2.00623`$.
- Section 5.4, page 23: the recursion for $`g_T`$ asserts that the tournament levels inside a forest "concatenate directly" with those of the outer product, and that leftover components can be processed "on the actual counts left over". I find this plausible, but the text does not give enough detail for me to confirm the return prices and refill costs in the nested case.
- Appendices A.1–A.3 and B.1–B.4: I read the reductions to finite tests but did not check them line by line.

**Slips and notation**

- Page 5: "both possible both possible orderings" repeats words. Page 4: "in a way that directly paralleling" should probably read "in a way that directly parallels". The abstract describes the lower-bound method twice.
- $`H_0`$ denotes the batch size in the proof of Proposition 5.2 and the constant $`2.4972369`$ in Section 5.4. The letter $`u`$ is a tilt or an upper neighbor in the lower bound, and a cost, a count or an endpoint bound in the upper bound. In the representative rule I wrote $`\beta`$ for the paper's $`b`$.

This list is not a verification of the proof.
