<!-- {"key": "arxiv-2402.00378", "title": "On the Minimum Depth of Circuits with Linear Number of Wires Encoding Good Codes", "authors": "Andrew Drucker, Yuan Li", "summary": "Circuits with a linear number of wires that encode asymptotically good codes need depth at least α(n) − 2, and depth α(n) suffices, where α is a version of the inverse Ackermann function. The lower bound tracks the constant in Pudlák's layer-removal argument and finds a loss of only 2^{-d/2}, which one further level of the inverse Ackermann hierarchy absorbs; the upper bound rearranges a recursive construction of Gál et al. so that its constant does not depend on depth.", "paper_url": "https://arxiv.org/abs/2402.00378v1", "date": "2027-01-01", "model": "claude-opus-5-6"} -->
# On the Minimum Depth of Circuits with Linear Number of Wires Encoding Good Codes

Andrew Drucker, Yuan Li

*An AI-written explainer of [the paper](https://arxiv.org/abs/2402.00378v1). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

A *good code* has constant rate and constant relative distance. The circuits here have unbounded fan-in, and size is the number of wires. The question is how much depth is needed to encode a good code with $`O(n)`$ wires.

The answer uses the inverse Ackermann hierarchy (Definition 2.1). For a function $`f`$, let $`f^{(i)}`$ be its $`i`$-fold composition, and let $`f^*(n)=\min\{i: f^{(i)}(n)\le 1\}`$. Put
```math
\lambda_1(n)=\lfloor\sqrt n\rfloor,\qquad \lambda_2(n)=\lceil\log n\rceil,\qquad \lambda_d(n)=\lambda_{d-2}^*(n).
```
So $`\lambda_3=\Theta(\log\log n)`$ and $`\lambda_4=\Theta(\log^* n)`$. Finally, $`\alpha(n)=\min\{\text{even } d:\lambda_d(n)\le 6\}`$ (Definition 2.2).

> **Theorem 1.2 (lower bound).** Fix $`\rho\in(0,1)`$, $`\delta\in(0,\tfrac12)`$, $`c>0`$. If circuits $`C_n:\{0,1\}^n\to\{0,1\}^{\lfloor n/\rho\rfloor}`$ with at most $`cn`$ wires and arbitrary Boolean gates encode codes of relative distance at least $`\delta`$, then for large $`n`$ the depth of $`C_n`$ is at least $`\alpha(n)-2`$.

> **Theorem 1.1 (upper bound).** If $`r<1-h(\delta)`$, then for large $`n`$ and every $`d\ge 3`$, not necessarily constant, some linear circuit of depth $`d`$ and size $`O_{r,\delta}(\lambda_d(n)\cdot n)`$ encodes a code $`\{0,1\}^n\to\{0,1\}^{\lfloor n/r\rfloor}`$ of relative distance at least $`\delta`$. At $`d=\alpha(n)`$ the size is $`O_{r,\delta}(n)`$.

Together these fix the minimum depth up to an additive 2. The authors credit Theorem 1.2 to Gál, Hansen, Koucký, Pudlák and Viola [Gal+13], because it follows from their method once a constant in a lemma of Pudlák [Pud94] is made explicit. They claim the depth-independent constant in Theorem 1.1 as their main technical contribution.

I prove the lower bound in full, since it is really a statement about superconcentrator-like graphs, and then give the key induction of the upper bound.

## The obvious approach, and the idea that fixes it

Gál et al. already showed that depth-$`d`$ circuits for good codes need $`\Omega_d(\lambda_d(n)\,n)`$ wires. The obvious plan is to set $`d`$ just below $`\alpha(n)`$ and read off a superlinear bound. This fails as stated, because the constant hidden in $`\Omega_d`$ depends on $`d`$, and now $`d`$ grows with $`n`$. If the constant shrank fast enough, the bound would say nothing.

The remedy has two parts.

1. **The loss is mild.** Pudlák's argument removes two layers at a time, and each removal halves one connectivity parameter. After $`d/2`$ removals the constant has dropped by only $`2^{-d/2}`$ (Theorem 4.3).
2. **A mild loss is invisible one level up.** A circuit with $`cn`$ wires therefore satisfies $`\lambda_d(n)\le O(d\,2^{d/2})`$. That looks weak, but $`\lambda_{d+2}=\lambda_d^*`$ counts how often $`\lambda_d`$ must be applied to reach 1. One application takes $`n`$ to $`O(d2^{d/2})`$, a second takes that below $`d`$, and at most 4 more finish. So $`\lambda_{d+2}(n)\le 6`$, which says $`d+2\ge\alpha(n)`$.

## The graph property

> **Definition 4.1 (Pudlák).** A directed acyclic graph with $`n`$ inputs and $`n`$ outputs is $`(\epsilon,\delta,\mu)`$-*densely regular* if for every integer $`k\in[\mu n,n]`$ there are distributions $`\mathcal X,\mathcal Y`$ on $`k`$-subsets of inputs and of outputs such that each fixed vertex is chosen with probability at most $`k/(\delta n)`$, and for independent $`X\in\mathcal X`$, $`Y\in\mathcal Y`$ the expected number of vertex-disjoint paths from $`X`$ to $`Y`$ is at least $`\epsilon k`$.

A superconcentrator joins *every* pair of equal-size sets $`X,Y`$ by $`|X|`$ disjoint paths. Taking $`X,Y`$ uniform shows that it is $`(1,1,\tfrac1n)`$-densely regular. Dense regularity is the robust version: it asks for a constant fraction of the paths, on average, for spread-out sets.

Let $`D(n,d,\epsilon,\delta,\mu)`$ be the minimum number of edges in a *layered* $`(\epsilon,\delta,\mu)`$-densely regular graph of depth $`d`$.

## Step 1: encoding a good code forces dense regularity

This step turns a statement about codes into one about graphs. The paper cites it.

> **Corollary 4.4 (Corollary 15 in [Gal+13]).** Let $`C`$ encode a code $`\{0,1\}^{\rho n}\to\{0,1\}^n`$ of relative distance at least $`\delta`$. After adding $`(1-\rho)n`$ dummy inputs, its graph is $`(\rho\delta,\rho,\tfrac1n)`$-densely regular.

The paper says only that the proof uses matroid theory (page 18). Here is an argument of that kind, which I supply.

Fix a set $`X`$ of $`k\le\rho n`$ real inputs, and let $`\mathrm{rk}(Y)`$ be the maximum number of vertex-disjoint paths from $`X`$ to an output set $`Y`$. It is a standard fact that $`\mathrm{rk}`$ is the rank function of a matroid on the outputs (a gammoid).

Suppose $`\mathrm{rk}(F)<k`$. By Menger's theorem, fewer than $`k`$ vertices separate $`X`$ from $`F`$. Fix all inputs outside $`X`$. The outputs in $`F`$ then depend on fewer than $`k`$ bits, so two of the $`2^k`$ settings of $`X`$ agree on all of $`F`$. Their codewords differ in at least $`\delta n`$ places, so $`|F|\le(1-\delta)n`$.

Now draw a uniform $`k`$-set $`Y`$ one element at a time. Before each draw the rank is below $`k`$, so the closure of the current set has at most $`(1-\delta)n`$ elements. The next element lies outside it, and raises the rank, with probability at least $`\delta`$. Hence $`\mathbb E[\mathrm{rk}(Y)]\ge\delta k`$.

For $`k\le\rho n`$, take $`X`$ uniform among real inputs. For larger $`k`$, take all real inputs plus dummies; the expected number of paths is then at least $`\delta\rho n\ge\rho\delta k`$. In both cases each vertex has probability at most $`k/(\rho n)`$.

## Step 2: depth one

This is the base of the induction (Lemma B.1, cited from [Pud94]). In a depth-1 graph, disjoint paths are disjoint edges. Each edge has both ends chosen with probability at most $`(k/\delta n)^2`$, so $`\epsilon k\le |E|\,(k/\delta n)^2`$. With $`k=n/r`$ this gives
```math
D(n,1,\epsilon,\delta,\tfrac1r)\ \ge\ \epsilon\delta^2\,n\,r .
```
If $`n/r`$ is not an integer, rounding up costs at most a factor of 2. This bound is far stronger than the $`n\lfloor\sqrt r\rfloor`$ that the induction starts from, and the slack is needed below.

## Step 3: removing two layers

This is the heart of the lower bound.

> **Lemma B.4 (Lemma 9 in [Pud94], explicit constant).** Let $`f(m)\le\lfloor\sqrt m\rfloor`$ for all $`m`$. If $`D(n,d,\tfrac\epsilon2,\delta,\tfrac1r)\ge\alpha n f(r)`$ for all $`r\le n`$, then $`D(n,d+2,\epsilon,\delta,\tfrac1r)\ge\beta n f^*(r)`$ for all $`r\le n`$, where $`\beta=\min\{\epsilon\delta/100,\alpha\}`$. For $`d=1`$, assume also that $`\alpha\le\epsilon\delta^2/4`$; the paper does not state this restriction, but the proof below needs it.

The paper has $`27`$ in place of $`100`$. I use a larger constant to cover some rounding and double counting (see the notes); nothing later depends on its value. Here $`\alpha`$ is a real number, not the function $`\alpha(n)`$.

**The idea.** Delete the first and last internal layers and reconnect through them. This is cheap if the deleted vertices have low degree. High-degree vertices are a problem, but there cannot be many of them without many edges. So sort the vertices by degree on the scale $`f(r),f^{(2)}(r),f^{(3)}(r),\dots`$ and examine each cutoff. At each one, either there are too many high-degree vertices, or the classes near the cutoff carry many edges, or the layers can be removed. If the middle alternative holds at every cutoff, the edges add up over about $`f^*(r)/2`$ cutoffs. That is where $`f^*`$ comes from.

**Two facts about $`f`$.** Write $`f_i=f^{(i)}(r)`$.

- (a) $`f_i/f_{i+1}\ge f_{i+1}`$, because $`f(m)\le\sqrt m`$ (Lemma B.2(ii)).
- (b) If $`i\le f^*(r)/2`$, then $`f_i\ge f^*(r)`$ (Lemma B.3). Reading the sequence backwards from its end, the last value above 1 is at least 2, and each earlier value is at least the square of the next. So $`f_{f^*-j}\ge 2^{2^{j-1}}`$. For $`j\ge f^*/2`$ this is at least $`f^*`$; the paper checks $`f^*=2,3`$ separately.

**Setup.** Let $`G`$ be layered and $`(\epsilon,\delta,\tfrac1r)`$-densely regular, with levels $`V_0,\dots,V_{d+2}`$. For vertices of $`V_1\cup V_{d+1}`$, let $`A_0`$ be those of degree above $`f_1`$, and let $`A_i`$ be those with degree in $`(f_{i+1},f_i]`$. For $`1\le i\le f^*(r)/2-3`$, split these vertices into

- high: $`H=A_0\cup\dots\cup A_{i-1}`$, with degree above $`f_i`$;
- middle: $`M=A_i\cup A_{i+1}\cup A_{i+2}`$;
- low: the rest, with degree at most $`f_{i+3}`$.

> **Claim B.5.** For each such $`i`$, at least one of these holds:
> (15) $`|H|\ge\frac\epsilon4\cdot\frac n{f_{i+1}}`$;
> (16) at least $`\frac{\epsilon\delta}4 n`$ edges touch $`M`$;
> (17) at least $`\alpha n\,\frac{f_{i+2}}{f_{i+3}}`$ edges avoid $`H\cup M`$.

*Proof.* Assume (15) and (16) fail. Take any $`k\in[n/f_{i+1},\,n]`$ and the distributions that dense regularity provides. On average there are at least $`\epsilon k`$ disjoint paths from $`X`$ to $`Y`$.

- Disjoint paths through $`H`$ use different vertices of $`H`$, so there are fewer than $`\frac\epsilon4\cdot\frac{n}{f_{i+1}}\le\frac\epsilon4k`$ of them.
- A path through $`M`$ starts at an input adjacent to $`M`$ or ends at an output adjacent to $`M`$. There are fewer than $`\frac{\epsilon\delta}4n`$ such inputs and outputs in total, and each is chosen with probability at most $`\frac{k}{\delta n}`$. So on average fewer than $`\frac\epsilon4k`$ paths are lost. This is where the spread condition on $`\mathcal X,\mathcal Y`$ is used.

At least $`\frac\epsilon2k`$ paths survive on average. This is the only place where $`\epsilon`$ is halved.

Now delete $`V_1`$ and $`V_{d+1}`$, and for each low vertex $`v`$ with edges $`(u,v),(v,w)`$ add the edge $`(u,w)`$. The result $`G'`$ has depth $`d`$. The surviving paths remain disjoint, so $`G'`$ is $`(\frac\epsilon2,\delta,\frac1{f_{i+1}})`$-densely regular. By hypothesis, $`|E(G')|\ge\alpha n f(f_{i+1})=\alpha n f_{i+2}`$.

Suppose $`d\ge2`$. Then every edge of $`G`$ touches at most one deleted vertex, and low vertices have degree at most $`f_{i+3}`$. So $`G'`$ has at most $`f_{i+3}`$ times as many edges as $`G`$ has avoiding $`H\cup M`$. Dividing gives (17).

Suppose $`d=1`$. Then $`V_1`$ and $`V_2`$ are adjacent and both are deleted, so one edge between them can create up to $`f_{i+3}^2`$ new edges. The hypothesis alone is too weak here, but Step 2 gives $`|E(G')|\ge\frac{\epsilon\delta^2}{4}n f_{i+1}`$, including rounding. By (a), $`f_{i+1}\ge f_{i+3}^4`$, so at least $`\frac{\epsilon\delta^2}4 n f_{i+3}^2`$ edges avoid $`H\cup M`$. This serves in place of (17), since the induction uses $`\alpha\le\epsilon\delta^2/4`$ at this stage. $`\square`$

The window $`M`$ is three classes wide so that there is slack on both sides. High vertices number about $`n/f_{i+1}`$ but have degree above $`f_i`$, which leaves a factor $`f_i/f_{i+1}\ge f_{i+1}`$. The reduced graph needs about $`nf_{i+2}`$ edges but was inflated only by $`f_{i+3}`$, which leaves $`f_{i+2}/f_{i+3}\ge f_{i+3}`$.

**Finishing the lemma.**

*Small $`f^*`$.* On average at most $`\frac k{\delta n}\cdot\#\{\text{non-isolated inputs}\}`$ paths can start, so at least $`\epsilon\delta n`$ inputs have an edge. The same holds for outputs, so $`|E(G)|\ge2\epsilon\delta n`$ (Claim B.6). This settles $`f^*(r)\le200`$. Assume $`f^*(r)>200`$.

*Case 1: (15) holds for some $`i`$.* The high vertices have degree above $`f_i`$, and an edge is counted at most twice. By (a) and (b),
```math
|E(G)|\ \ge\ \tfrac12\cdot\tfrac\epsilon4\cdot\tfrac{n}{f_{i+1}}\cdot f_i\ \ge\ \tfrac\epsilon8\,n f_{i+1}\ \ge\ \tfrac\epsilon8\,n f^*(r).
```

*Case 3: (17) holds for some $`i`$.* By (a) and (b), $`|E(G)|\ge\alpha n f_{i+3}\ge\alpha n f^*(r)`$. For $`d=1`$ the replacement bound gives the same conclusion.

*Case 2: otherwise (16) holds for every $`i`$.* There are at least $`f^*(r)/2-3.5`$ values of $`i`$. Each edge has at most two endpoints in the deleted layers, and each endpoint lies in at most three windows, so an edge is counted at most six times. Hence
```math
|E(G)|\ \ge\ \tfrac16\Big(\tfrac{f^*(r)}2-3.5\Big)\tfrac{\epsilon\delta}4n\ \ge\ \tfrac{\epsilon\delta}{100}\,n f^*(r). \qquad\square
```

## Step 4: iterating, with the constant visible

> **Theorem 4.3.** For every $`d\ge3`$ and $`r\le n`$, $`D(n,d,\epsilon,\delta,\frac1r)\ge\Omega\big(2^{-d/2}\epsilon\delta^2\lambda_d(r)\,n\big)`$, with an absolute constant in $`\Omega`$.

Odd depths come first. With $`\kappa=\min\{\frac1{100},\frac\delta2\}`$, the claim, which is (18) in the paper with $`\frac1{27}`$ changed to $`\frac1{100}`$, is
```math
D(n,2j+1,\epsilon,\delta,\tfrac1r)\ \ge\ \kappa\,2^{-j}\,\epsilon\delta\,n\,\lambda_{2j+1}(r).
```
For $`j=0`$ this follows from Step 2. For the induction step, apply the claim with $`\epsilon/2`$ in place of $`\epsilon`$. The hypothesis of Lemma B.4 then holds with $`f=\lambda_{2j+1}`$ and $`\alpha=\kappa2^{-(j+1)}\epsilon\delta`$. Since $`\alpha\le\epsilon\delta/100`$, the lemma returns $`\beta=\alpha`$, and $`f^*=\lambda_{2j+3}`$. The term $`\epsilon\delta/100`$ never becomes the minimum, so the only loss per round is the factor 2 from halving $`\epsilon`$.

The lemma needs $`\lambda_{2j+1}(m)\le\lfloor\sqrt m\rfloor`$. This is true for $`\lambda_1`$, and it persists because $`f^*\le f`$ for these functions. It is a reason to run the induction on odd depths: $`\lambda_2(8)=3>\lfloor\sqrt8\rfloor`$.

For even $`d=2j\ge4`$, add a new input layer matched to the non-isolated inputs. This adds at most $`|E|`$ edges and one level, so $`D(n,2j,\cdot)\ge\frac12D(n,2j+1,\cdot)`$. Since $`\lambda_{2j}\le2\lambda_{2j+1}`$ (Proposition A.1(ii), cited), the even case follows.

## Step 5: from a size bound to a depth bound

Let $`C_n`$ have depth $`d`$ and at most $`cn`$ wires. Put $`N=\lfloor n/\rho\rfloor`$ and $`\rho'=n/N\ge\rho`$.

By Step 1, its graph with dummy inputs is $`(\rho'\delta,\rho',\frac1N)`$-densely regular. Subdividing edges makes it layered with $`O(cdn)`$ edges and keeps disjoint paths disjoint. Theorem 4.3 gives at least $`\Omega(2^{-d/2}\delta\rho'^3\lambda_d(N)N)`$ edges. Comparing the two,
```math
\lambda_d(N)\ \le\ K\,d\,2^{d/2},\qquad K=K(\rho,\delta,c), \tag{11}
```
which is (11) in the paper.

**The depth cannot stay bounded.** For each fixed $`d`$, $`\lambda_d(N)\to\infty`$, so (11) fails for large $`n`$. (Depth below 3 can be padded to 3.) So we may assume $`d`$ exceeds any constant depending on $`K`$.

**Two facts about the hierarchy.**

- *For large $`d`$, $`\lambda_d(Kd2^{d/2})\le d`$* (Proposition A.4). For even $`d=2i`$, $`\lambda_{2i}(m)\le d`$ holds exactly when $`m\le A(i,d)`$, where $`A`$ is the Ackermann function (Proposition A.3(4)). And $`A(i,2i)\ge A(1,2i)=2^{2i}`$, which exceeds $`K\cdot2i\cdot2^i`$ for large $`i`$.
- *$`\lambda_d(d)\le4`$* (Proposition A.2(ii)). This is by induction from $`d`$ to $`d+2`$. Since $`\lambda_d(m)\le m-2`$ for $`m\ge4`$, one application takes $`d+2`$ to at most $`d`$. A second takes $`d`$ to at most 4, by induction. Then $`\lambda_d^*(4)\le2`$, for a total of at most 4.

**Even $`d`$.** Applying a function once lowers its star by one, so
```math
\begin{aligned}
\lambda_{d+2}(n)\ \le\ \lambda_d^*(N)\ &\le\ \lambda_d^*\big(Kd2^{d/2}\big)+1 && \text{by (11)}\\
&\le\ \lambda_d^*(d)+2 && \text{by Proposition A.4}\\
&\le\ 6 && \text{since } \lambda_d^*(d)\le\lambda_d(d)\le4 .
\end{aligned}
```
As $`d+2`$ is even, $`\alpha(n)\le d+2`$.

**Odd $`d`$.** The same chain bounds $`\lambda_{d+2}(n)`$, but $`d+2`$ is odd and $`\alpha`$ is defined through even indices. Use $`e=d-1`$ instead. By Proposition A.1(ii), $`\lambda_e(N)\le2\lambda_d(N)\le2Kd2^{d/2}`$, which is at most $`K'e2^{e/2}`$. The even chain applied to $`e`$ gives $`\lambda_{e+2}(n)\le6`$, so $`\alpha(n)\le d+1`$.

Either way $`d\ge\alpha(n)-2`$, which proves Theorem 1.2. $`\square`$

**Why the exponential loss is harmless.** The argument tolerates any loss that keeps the bound on $`\lambda_d(N)`$ below $`A(d/2,d)`$. The actual loss, $`d2^{d/2}`$, is already below $`A(1,d)=2^d`$.

## What this says about superconcentrators

A superconcentrator with $`n`$ inputs and $`n`$ outputs is $`(1,1,\frac1n)`$-densely regular. Theorem 4.3 and Step 5 therefore apply to it without Step 1: a superconcentrator with $`O(n)`$ edges has depth at least $`\alpha(n)-2`$ for large $`n`$. The paper does not state this corollary, but it follows from the proof above.

In the other direction, the paper remarks (page 6) that Proposition A.2(ii) improves the depth of the linear-size superconcentrators of Dolev et al. [Dol+83] from $`\alpha(n)+O(\log\alpha(n))`$ to $`\alpha(n)`$.

Section 5 links the two objects directly. Call $`C:\mathbb F^n\to\mathbb F^m`$ *superconcentrator-induced* if $`\mathrm{dist}(C(x),C(y))\ge m-\mathrm{dist}(x,y)+1`$ for all $`x\ne y`$.

- Any circuit encoding such a code is a superconcentrator (Lemma 5.3). If some $`S,T`$ had fewer than $`|S|`$ disjoint paths, the Menger and pigeonhole argument of Step 1 would give two inputs that differ only on $`S`$ and agree on $`T`$, violating the distance condition.
- Any superconcentrator with random edge coefficients over a large enough field encodes such a code with positive probability (Lemma 5.4). Disjoint paths make each square minor of the generator matrix a nonzero polynomial in the coefficients, and Schwartz–Zippel with a union bound does the rest.

## The matching upper bound

**What is built.** An $`(n,a,b)`$-*partial good code* (PGC) is a map $`\{0,1\}^n\to\{0,1\}^{32n}`$ that gives output weight at least $`4n`$ whenever the input weight is in $`[a,b]`$ (Definition 3.1). Let $`S_d(n,a,b)`$ be the minimum size of a depth-$`d`$ linear circuit for one. An $`(n,1,n)`$-PGC computed by a linear circuit encodes a good code, since for a linear map the minimum distance is the minimum nonzero output weight.

**Tools.** I summarize these; the proofs are short probabilistic arguments in Section 3 unless marked as cited.

- *Composition* (Lemma 3.5). PGCs for $`\ell`$ adjacent weight ranges combine into one for the union. Add corresponding outputs with random coefficients, then restore the distance with a sparse random layer. If all output gates have fan-in at most $`D`$, the last layers can be collapsed, so the depth does not grow and the extra cost is $`O(D\ell n)`$.
- *Reduction* (Lemma 3.9). For $`c_0\le r\le n`$, with $`c_0`$ the constant of Lemma 3.7, and $`1\le s\le t\le n/r^{1.5}`$, $`S_d(n,s,t)\le S_{d-2}(\lfloor n/r\rfloor,s,n/r)+O(n)`$, and the output fan-in is $`O(1)`$. A condenser cited from [Gal+13] (Lemma 3.7) shrinks the input while keeping its weight at least $`s`$, a smaller PGC acts on the result, and an amplifier expands the output. The output fan-in is that of the amplifier, whatever the inner circuit looks like.
- *A direct piece* (Lemma 3.12). $`S_4(n,\frac n{4r^2},\frac nr)=O(n)`$, with output fan-in $`O(1)`$.

**Where the earlier recursion loses.** According to the paper, Gál et al. compose $`2\lambda_{d+2}(n)+O_d(1)`$ pieces, and the $`O_d(1)`$ grows very quickly with $`d`$. The new construction picks weight ranges that match the Ackermann function exactly.

> **Theorem 3.13.** There are absolute constants $`c,D`$ such that, with $`c_0\ge6`$ the constant of Lemma 3.7:
> (9) for $`k\ge3`$ and $`c_0\le r\le n`$, $`S_{2k}\big(n,\frac n{A(k-1,r)},\frac nr\big)\le2cn`$, with output fan-in at most $`D`$;
> (10) for $`k\ge2`$ and $`2\le r\le n`$, $`S_{2k}\big(n,\frac nr,n\big)\le3c\,\lambda_{2k}(r)\,n`$.

The base case, (10) for $`k=2`$, is cited from [Gal+13] (Lemma 3.10 at depth 4).

*(10) for $`k-1`$ implies (9) for $`k`$.* Split the range at $`n/4r^2`$. For the lower part, reduce with parameter $`2r`$, which is allowed because $`2r\ge c_0`$ and $`4r^2\ge(2r)^{1.5}`$. The lemma also needs $`2r\le n`$, which the paper does not discuss. If $`4r^2>n`$, the lower part contains no nonzero weight and can be skipped; otherwise $`2r\le\sqrt n\le n`$. A lower endpoint below 1 can be raised to 1. This gives
```math
S_{2k}\Big(n,\tfrac n{A(k-1,r)},\tfrac n{4r^2}\Big)\ \le\ 3c\cdot\tfrac n{2r}\cdot\lambda_{2k-2}\big(A(k-1,r)\big)+O(n)\ =\ \tfrac{3c}2n+O(n),
```
because $`\lambda_{2k-2}(A(k-1,r))=r`$ (Proposition A.3(2)). The inner circuit costs a factor $`r`$ per input but has only $`n/2r`$ inputs, so the two cancel. Lemma 3.12 covers the upper part, and composing the two pieces adds $`O(n)`$. None of the $`O(n)`$ terms involves $`c`$, so for large $`c`$ the total is at most $`2cn`$. The output fan-in comes only from Lemmas 3.9, 3.12 and 3.5, so $`D`$ does not grow with $`k`$.

*(9) for $`k`$ implies (10) for $`k`$.* Write $`A_{k-1}(x)=A(k-1,x)`$. Cover $`[\frac nr,n]`$ by $`[\frac n{c_0},n]`$, which costs $`O(n)`$ by the cited Lemma 3.11 (that circuit has depth 2, and one extra layer gives it output fan-in 1, which fits within depth $`2k\ge6`$), together with the ranges
```math
\Big[\tfrac n{A_{k-1}^{(i)}(c_0)},\ \tfrac n{A_{k-1}^{(i-1)}(c_0)}\Big],\qquad i=1,\dots,h,
```
where $`h`$ is least with $`A_{k-1}^{(h)}(c_0)\ge r`$. Each costs at most $`2cn`$ by (9). Iterating $`A_{k-1}`$ is what $`A_k`$ does: $`A(k,j)=A_{k-1}^{(j)}(1)`$. Since $`c_0\ge6>4=A(k,2)`$, for $`h\ge1`$ we get $`A(k,h+1)\le A_{k-1}^{(h-1)}(c_0)<r`$, so $`h+2\le\lambda_{2k}(r)`$. So for $`h\ge1`$ there are fewer than $`\lambda_{2k}(r)`$ ranges in total. If $`h=0`$, that is $`r\le c_0`$, the single range $`[\frac n{c_0},n]`$ suffices and costs $`O(n)`$. Bounded output fan-in lets them be composed without extra depth, at cost $`O(n)`$ each. For large $`c`$ the total is at most $`3c\lambda_{2k}(r)n`$. $`\square`$

**Conclusion.** Taking $`r=n`$ gives $`O(\lambda_d(n)\,n)`$ wires for even $`d\ge4`$ with an absolute constant. At $`d=\alpha(n)`$, $`\lambda_d(n)\le6`$ by definition, so the size is $`O(n)`$ (Corollary 3.14). One more sparse random layer, collapsed into the last one, moves the rate and distance to any point with $`r<1-h(\delta)`$ (Lemma 3.4 on page 8, applied on page 16).

## Notes for careful readers

**Arguments supplied here that the paper leaves out**

- *Corollary 4.4 (page 17).* The paper cites it. The matroid argument in Step 1 is my reconstruction and may differ from the one in [Gal+13].
- *Lemma B.1 (page 26).* The paper cites it. The counting argument is mine; when $`n/r`$ is not an integer it loses a factor of at most 2, which does not affect the induction.
- *Claim B.5 when $`d=1`$ (pages 27–28).* The paper says $`G'`$ is at most $`f^{(i+3)}(r)`$ times larger than $`G`$. When a depth-3 graph is reduced to depth 1, both deleted layers are adjacent and the factor can be $`(f^{(i+3)}(r))^2`$. The induction for Theorem 4.3 starts with exactly this step. Hypothesis (13) alone does not cover it, but the stronger bound of Lemma B.1 does, as shown in Step 3.
- *Theorem 4.3, even depths (page 29).* The paper reduces to odd depths using only $`\lambda_{2i}=\Theta(\lambda_{2i+1})`$. One also needs to compare $`D`$ at depths $`2i`$ and $`2i+1`$; the padding in Step 4 does this.
- *Theorem 1.2, odd $`d`$ (page 18).* The paper concludes $`d+2\ge\alpha(n)`$ from $`\lambda_{d+2}(n)\le6`$. Since $`\alpha`$ is a minimum over even indices, this is immediate only for even $`d`$. The odd case in Step 5 is mine and gives $`d\ge\alpha(n)-1`$.
- *Theorem 1.2, large $`d`$ (page 18).* Proposition A.4 needs $`d`$ to be large. Step 5 adds the reason bounded $`d`$ is impossible.
- *Theorem 1.1, odd $`d`$.* Theorem 3.13 covers even $`d\ge4`$. Odd $`d\ge5`$ follows by using depth $`d-1`$ and $`\lambda_{d-1}\le2\lambda_d`$. For $`d=3`$ I see no argument in the paper, and the bound appears to rest on [Gal+13].
- *The superconcentrator depth corollary* is a deduction made here, not a statement in the paper.

**Apparent slips, with fixes**

- *Lemma B.4, constant 27 (page 28).* Case 2 uses $`f^*(r)/2-3`$ as the number of indices $`i`$. For odd $`f^*(r)`$ the count is half a unit smaller, and the stated inequality narrowly fails for $`f^*(r)=55,57,59,61`$. When $`d=1`$, edges between the two deleted layers can also be counted twice in Cases 1 and 2. A larger absolute constant, such as 100, repairs all of this.
- *Theorem 3.13, sum over ranges (page 14).* The sum starts at $`i=2`$, which omits $`[n/A_{k-1}(c_0),\,n/c_0]`$. It should start at $`i=1`$. The final bound survives because $`c_0\ge6`$ gives $`h+2\le\lambda_{2k}(r)`$.
- *Lemma 3.12 (page 13).* It is stated for all $`r\ge1`$, but the proof applies Lemma 3.9 with parameter $`\lfloor\sqrt r\rfloor`$, which must be at least $`c_0`$. For $`r<c_0^2`$ the input weight is a constant fraction of $`n`$, and a sparse random layer as in Lemma 3.8 should suffice.
- *Theorem 3.13, composition cost (page 15).* The term $`2c_1D_1n`$ should use $`\max(D_1,D_2)`$, and the condition on $`c`$ should change to match.
- *Lemma B.4 (pages 27–29).* $`G`$ should be $`(\epsilon,\delta,\frac1r)`$-densely regular, not $`(\frac\epsilon2,\delta,\frac1r)`$. The added edge should be $`(u,w)`$, not $`(v,w)`$. Inequality (17) and its later uses have an extra factor $`n`$, and one expression in Case 3 is missing one.
- *Smaller items.* The proof on page 16 headed "of Theorem 1.2" proves Theorem 1.1. On pages 14–15, $`(\log c_2)^2`$ should be $`(\log c_0)^2`$, and the $`c_1`$ row of Table 1 displays $`c_2`$. The labels (8) and (9) in Figure 3 should be (9) and (10).

**Not verified**

- I did not check the results cited from [Gal+13] (Lemmas 3.7, 3.10 and 3.11), from [RT00] (Theorem 3.3) or from [RS03] (Proposition A.1) against their sources.
- I did not check the paper's account of how the constant grows in the recursion of Gál et al.
