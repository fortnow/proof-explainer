<!-- {"key": "upload-96ac1c553653", "title": "Strongly polynomial linear programming", "authors": "OpenAI", "summary": "The paper gives a deterministic algorithm that solves any linear program with real data in a number of arithmetic steps polynomial in the numbers of variables and constraints alone. The idea is to rescale coordinates repeatedly so that tiny but essential entries of a certificate become visible, to combine the resulting partial sign information with a recursive betting scheme, and to replace the huge magnitudes involved by short numbers that preserve the comparisons that matter.", "paper_url": "", "date": "2026-12-30", "model": "claude-opus-5-6"} -->
# Strongly polynomial linear programming

OpenAI

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

A linear program asks to maximize $`c^\top x`$ subject to $`Ax\le b`$, where $`A`$ is an $`m\times n`$ real matrix. Known polynomial-time algorithms (ellipsoid, interior point) use a number of steps that grows with the number of *bits* in the input. An algorithm is *strongly polynomial* if its number of arithmetic operations and comparisons is polynomial in $`m`$ and $`n`$ alone, however large or finely specified the numbers are, and if on rational input all intermediate numbers have length polynomial in the input length. Whether LP has such an algorithm is Smale's ninth problem.

> **Theorem 1.** For arbitrary real $`A,b,c`$, a deterministic strongly polynomial algorithm returns one of: (1) a strictly complementary optimal pair, meaning $`x,y`$ with $`s=b-Ax\ge0`$, $`y\ge0`$, $`A^\top y=c`$, $`s^\top y=0`$, $`s+y>0`$; (2) a feasible $`x`$ and a ray $`r`$ with $`Ar\le0`$, $`c^\top r>0`$, showing unboundedness; (3) a vector $`y\ge0`$ with $`A^\top y=0`$, $`b^\top y<0`$, $`|\operatorname{supp}y|\le1+\operatorname{rank}A`$, showing infeasibility.

This explainer covers that theorem (Sections 2–6). The consequences for quadratic programming, contractions, games and tropical systems (Sections 7–10) are not covered.

## Why the direct approaches break

Two natural plans fail for the same reason.

The first is to run a known LP algorithm at a fixed precision. A certificate may contain an entry that is essential but $`2^{-T}`$ times its largest entry, with $`T`$ unrelated to $`m,n`$. At any precision depending only on the dimensions, that entry looks like zero.

The second is to round the input to short numbers that behave the same way. Frank–Tardos rounding allows this for the objective and right-hand side when the matrix entries are short (cited, page 3). For a general matrix, what matters is the sizes of its subdeterminants. There are exponentially many, and their logarithms can be arbitrarily far apart.

## The idea in one paragraph

Changing the unit of a coordinate can make a tiny entry large. Fix a choice of units, called *prices*. A low-precision LP then reveals, for each hidden certificate, the correct sign at the coordinates where that certificate is currently largest. We are not told which signs are reliable. A search over prices, organized as a betting market, still combines such answers into one vector that is correct for every certificate at once. The units may need to be astronomically large, so the algorithm never writes them down. It uses short stand-ins for the logarithms of subdeterminants, found on request. A counting argument shows that only polynomially many "independent" logarithms exist, so the stand-ins can be kept consistent with few restarts.

## Step 1: reduce LP to deciding sides

**Purpose.** Turn optimization into a yes/no question about each coordinate of a subspace.

Let $`C\subseteq\mathbb R^N`$ be a subspace and $`C^\perp`$ its orthogonal complement. Say coordinate $`i`$ has *side* $`+`$ if some nonnegative vector in $`C`$ is positive at $`i`$, and side $`-`$ if such a vector lies in $`C^\perp`$. Exactly one holds. Two such vectors would have a positive inner product, contradicting orthogonality. If $`C`$ has no such vector, Farkas' lemma supplies one in $`C^\perp`$.

For $`Ax\le b`$, take

```math
C=\{(\alpha b-Ax,\alpha)\},\qquad C^\perp=\{(y,-b^\top y):A^\top y=0\}.
```

If the last coordinate has side $`+`$, dividing the witness by that coordinate gives a feasible $`x`$. If it has side $`-`$, the witness is an infeasibility certificate.

A *circuit* is a nonzero vector of a subspace whose support is inclusion-minimal. Every coordinate has a nonnegative circuit as witness. Indeed, take a witness $`u`$ of minimal support. If its support carried a second independent vector of the subspace, some nonzero combination would vanish at $`i`$, and moving from $`u`$ along it until an entry reaches zero would give a smaller witness.

**From sides to an actual witness (page 12).** Fix $`i`$ and take the subspace on its side. For each $`j\ne i`$, try adding the constraint $`v_j=0`$, and keep it exactly when the side decision says a witness at $`i`$ survives. A rejected constraint stays impossible later, because the subspace only shrinks. So every final witness is positive on all unrestricted coordinates, and the moving argument above shows the final subspace is a line. Linear algebra finds its generator.

**From feasibility to optimization (page 12).** Strict inequalities are handled by homogenizing and requiring strict slacks to be at least 1. After finding a feasible point, test $`Ar\le0,\ c^\top r>0`$. If that fails, duality and strict complementarity guarantee a solution to the single feasibility problem

```math
Ax\le b,\quad y\ge0,\quad A^\top y=c,\quad b^\top y=c^\top x,\quad b-Ax+y>0,
```

and any solution is the required optimal pair, since $`(b-Ax)^\top y=b^\top y-c^\top x=0`$. For the support bound in case 3, $`C^\perp`$ has codimension $`1+\operatorname{rank}A`$, so its circuits have at most $`2+\operatorname{rank}A`$ nonzeros, one of which is the last coordinate.

It remains to decide all sides in strongly polynomial time.

## Step 2: prices, and what a query reveals

**Purpose.** Say exactly what partial information a rescaling gives.

Multiply coordinate $`i`$ of $`C`$ by $`2^{-p_i}`$ and coordinate $`i`$ of $`C^\perp`$ by $`2^{p_i}`$. Orthogonality is preserved. The number $`p_i`$ is the *price* of $`i`$.

*Example (Figure 1).* Let $`C`$ be the line through $`(1/16,1)`$. At prices $`(0,0)`$ the first entry is small. At prices $`(-4,0)`$ the vector becomes $`(1,1)`$, and both entries are visible.

Imagine a test that, at prices $`p`$, labels $`i`$ correctly whenever some scaled nonnegative vector of largest entry 1 has $`i`$th entry at least $`1/2`$, and labels arbitrarily otherwise. Take a nonnegative circuit $`u`$ on side $`h\in\{+1,-1\}`$. Call the pair $`s=(i,h)`$ a *slot*, and give each slot in the support the integer *demand* $`a_s=\lfloor\log_2u_i\rfloor+\text{const}`$, with the constant making all demands positive. The *surplus* $`a_s-hp_i`$ is, up to rounding and a shift common to all slots of $`u`$, the logarithm of the scaled entry. So a slot of maximum surplus has an entry within a factor 2 of the largest, and its label is correct.

This motivates an abstract search problem that forgets the geometry.

> **Theorem 2 (Extremal prices).** A *hypothesis* is a nonempty set $`S`$ of slots with integer demands $`a_s\in[-R,R]`$, and its surplus at $`s=(i,h)`$ is $`d_s(p)=a_s-hp_i`$. It is *consistent* if at every query $`p`$ with answer $`z\in\{\pm1\}^N`$, each slot $`(i,h)`$ of maximum surplus has $`z_i=h`$ whenever that maximum is nonnegative. There is a deterministic algorithm that makes queries and outputs $`x`$ with $`hx_i\ge a_s`$ for every slot of every consistent hypothesis, in bit time polynomial in $`N`$ and $`\log(R+1)`$.

Given this, deciding sides is easy in principle. Every coordinate lies in some nonnegative circuit, that circuit is a consistent hypothesis with positive demands, and so $`hx_i\ge1`$: the sign of $`x_i`$ is the side of $`i`$.

Two obstacles remain besides Theorem 2 itself. The bound $`R`$ could be enormous, and the factors $`2^{p_i}`$ may be too long to write. Theorem 3 removes both.

## Step 3: answering a query with a short matrix

**Purpose.** Produce correct labels from low-precision data.

Work in $`W=C\times C^\perp`$, with $`C`$ on the $`+`$ slots and $`C^\perp`$ on the $`-`$ slots. A *reciprocal scaling* $`D`$ multiplies slots $`(i,+)`$ and $`(i,-)`$ by reciprocal positive factors.

> **Theorem 3 (Calibration, abridged).** Given a row basis $`B_0`$ of $`W`$ and a precision $`P`$, a procedure answers each price query with a short rational matrix $`B`$, or declares a restart; there are only polynomially many restarts. All answers between restarts share one assignment of integer demands in $`[1,R]`$ to the circuits of $`W`$, with $`R=2^{\mathrm{poly}(N,P)}`$ known in advance. For each answer there is a reciprocal scaling $`D`$ such that (a) $`B`$ is within $`2^{-P}`$ entrywise of a true basis $`B_*`$ of $`WD`$, whose entries are at most 2, and in which vectors of sup norm 1 have coefficients at most $`2^{100N^2}`$; (b) for every circuit $`u`$, each slot $`s`$ of maximum surplus has $`|(uD)_s|\ge\frac13\|uD\|_\infty`$.

Only $`B`$ is computed. $`D`$ and the demands exist for the analysis.

Put $`H=2^{100N^2}`$, $`\epsilon=H^{-10}`$, $`2^{-P}=H^{-100}`$. Let $`K`$ be the convex set of vectors $`y=\xi B`$ with $`\|\xi\|_\infty\le H`$ and all entries in $`[-\epsilon,2]`$. Label $`i`$ with $`+`$ if some $`y\in K`$ has $`y_{i+}\ge1/4`$, and with $`-`$ otherwise. This is a feasibility LP on numbers of length polynomial in $`N`$, so an ordinary polynomial-time LP algorithm solves it in strongly polynomial time.

**Why the labels are right.** Let $`Q(y)=\sum_iy_{i+}y_{i-}`$. By orthogonality $`Q=0`$ on $`W`$ and on every $`WD`$. Each $`y\in K`$ is within $`\epsilon^2`$ of the true vector $`\xi B_*`$, so $`Q(y)\le5N\epsilon^2\le H^{-1}`$.

> **Lemma 3.1.** For each $`i`$, at most one of the slots $`(i,+),(i,-)`$ reaches $`1/4`$ anywhere in $`K`$.

If both did, the midpoint of the two vectors would lie in $`K`$, have both entries at least $`1/10`$, and lose at most $`2\epsilon`$ on each other pair. Then $`Q\ge\frac1{100}-2N\epsilon>H^{-1}`$, a contradiction.

Now take a nonnegative circuit with a maximum-surplus slot $`s=(i,h)`$. By (b) its normalized scaled version has entry at least $`1/3`$ at $`s`$. By (a) it is $`\xi B_*`$ with $`\|\xi\|_\infty\le H`$, so $`\xi B\in K`$ has entry at least $`1/4`$ at $`s`$. If $`h=+1`$ the test succeeds. If $`h=-1`$, Lemma 3.1 makes the test fail. Either way the label is $`h`$, so every nonnegative circuit is a consistent hypothesis. On a restart we begin a fresh price search. In the last, uninterrupted run, Theorem 2 gives all sides.

What remains is Theorem 3 and Theorem 2, which are independent of each other.

## Step 4: calibration from short stand-ins for logarithms

**Purpose.** Prove Theorem 3, assuming we can get good stand-ins for logarithms of minors.

**Everything is a minor.** Let $`B_0`$ have $`r`$ rows. For a list $`T`$ of $`j-1`$ columns, let $`c_s=\det B_0[[j],(T,s)]`$. As $`s`$ varies this is a vector in the row space, vanishing on $`T`$. If $`T`$ is the list of earlier pivots, $`c`$ is the next row of Gaussian elimination. If $`j=r`$ and $`T`$ consists of $`r-1`$ independent columns outside a circuit's support, $`c`$ is that circuit up to scale. So logarithms $`\ell_u`$ of absolute nonzero minors control both (a) and (b). At prices $`p`$, the logarithm of the scaled entry at $`s=(i,h)`$ is $`\ell_{u(s)}-hp_i`$, where $`u(s)`$ names the minor.

**What the stand-ins must satisfy.** Write $`f\sim_Mg`$ if every integer affine form with coefficient 1-norm at most $`M`$, including the constant, has the same sign (positive, negative or zero) at $`f`$ and at $`g`$.

> **Theorem 4 (Online compression).** For an $`r\times d`$ real matrix ($`r\le d`$) and $`K\ge1`$, a procedure answers requests for single minors $`u`$ by rationals $`f_u`$, or declares a restart, with polynomially many restarts in $`d`$. At any time, the answers since the last restart extend to an assignment $`f`$ on all nonzero minors, with common denominator and numerators at most $`F=2^{\mathrm{poly}(d,K)}`$, such that $`f\sim_{2^K}g`$ for some $`g`$ with $`\|g-\ell\|_\infty\le2^{-K}`$. Each request takes strongly polynomial time, counting the value of $`K`$ as input size.

The $`f_u`$ need not be close to $`\ell_u`$. Here is why that is acceptable. Suppose a circuit is $`(1,2^{-T})`$ with $`T`$ gigantic, and we use $`-1000`$ in place of $`-T`$. What we compute at price $`p_2`$ equals what the true circuit shows at price $`p_2-T+1000`$. The wrong logarithm is the right one at different prices. The difficulty is to find one price vector $`\hat p`$ that works for all circuits and all elimination rows together.

**The common lift (Section 4.3).** Let $`E=P+6`$ and $`e=2^{-E}`$. For each cofactor vector, let $`t`$ be its largest slot as computed from $`(f,p)`$, and let $`w\le0`$ be the computed log-difference between slot $`s`$ and slot $`t`$. Ask for prices $`\hat p`$ at which the log-difference lies in the same cell of the grid $`e\mathbb Z`$ as $`w`$ if $`w\ge-E`$, or is at most $`-E`$ if $`w<-E`$. These are linear inequalities in $`N`$ unknowns $`\hat p`$, with the logarithms as parameters. After multiplying by $`2^E`$, all coefficients are integers of 1-norm at most $`(E+5)2^E`$, no matter how long $`p`$ and $`f`$ are.

With parameters $`f`$ the system is feasible, since $`\hat p=p`$ works. Feasibility transfers to $`g`$:

> **Lemma 4.1 (first part).** If a system of linear inequalities in $`k`$ unknowns has integer coefficients of 1-norm at most $`A\ge2`$, its feasibility is the same at parameters $`y\sim_My'`$ with $`M=(k+1)A^{k+1}`$.

The reason is Farkas' lemma. Feasibility holds exactly when every nonnegative combination of inequalities that eliminates the unknowns gives a true statement about the parameters. It suffices to check extreme combinations, which use at most $`k+1`$ inequalities with multipliers that are determinants of size at most $`A^k`$. So only integer forms of norm at most $`M`$ are tested, and $`y,y'`$ agree on their signs.

Choosing $`K`$ with $`2^K`$ at least this $`M`$ gives a $`\hat p`$ valid for $`g`$. Passing from $`g`$ to $`\ell`$ changes each difference by at most $`2e`$. So with $`D`$ the scaling at prices $`\hat p`$, every true normalized entry magnitude is within $`8e`$ of the computed value $`2^w`$ (4.4).

**The procedure and its guarantees (Section 4.4).** Run elimination. At row $`j`$, request $`f`$ for the nonzero entries of the cofactor vector of the earlier pivots, take as pivot the slot that is largest according to $`(f,p)`$, and write down $`\pm2^w`$ to accuracy $`e`$, with the sign computed exactly from minors. This gives $`B`$.

- For (a): $`B`$ is within $`9e\le2^{-P}`$ of the true normalized rows, whose entries are at most $`1+8e\le2`$. To expand a vector of norm 1 in these rows, subtract multiples in pivot order. Each pivot entry has magnitude 1, so each step uses a coefficient at most the current norm and at most triples the norm. Coefficients are therefore at most $`3^{r-1}\le2^{100N^2}`$.
- For (b): give slot $`s`$ of a circuit the demand $`1+F+\lfloor f_{u(s)}\rfloor\in[1,1+2F]`$. If $`s`$ maximizes the surplus, rounding costs less than 1, so $`w>-1`$ there. At prices $`\hat p`$ the true log-difference from $`t`$ exceeds $`-1-3e`$, while no slot exceeds $`t`$ by more than $`3e`$. So the entry at $`s`$ is at least $`2^{-1-6e}\ge1/3`$ of the largest.

The demands use one $`f`$ for all queries since the last restart. Theorem 4's extension to *all* minors matters here, because circuits the algorithm never looked at must also be covered.

## Step 5: compressing the logarithms

**Purpose.** Prove Theorem 4. I write $`\kappa=(d+1)^6`$ for the quantity the paper calls $`D`$ in Section 5.

Let $`\eta`$ be a tiny power of two, about $`2^{-K}/(4\kappa)`$, and fix proxies $`v_u`$ with $`|v_u-\ell_u|\le\eta`$. Assume for now that we can test signs of integer affine forms in the proxies.

**Few independent logarithms.** Call a set $`I`$ of minors *dissociated* if every nonzero combination of its proxies with coefficients in $`\{-1,0,1\}`$ has absolute value greater than 2.

> **Lemma 5.1.** Every dissociated set has fewer than $`\kappa`$ elements.

*Proof.* Suppose there is one of size $`\kappa`$. Its $`2^\kappa`$ subset products of minors have magnitudes whose logarithms differ pairwise by more than $`2-\kappa\eta>1`$, so sorted magnitudes more than double. Each product then exceeds the sum of all smaller ones, and hence all $`2^{2^\kappa}`$ sums of subsets of these products are different numbers. Each such sum is the value, at the same input matrix, of an integer polynomial in at most $`d^2`$ variables, of degree at most $`d\kappa`$, with coefficients at most $`2^\kappa(d!)^\kappa`$. Different values require different polynomials, so

```math
2^{2^\kappa}\le\bigl(1+2^{\kappa+1}(d!)^\kappa\bigr)^{(d\kappa+1)^{d^2}}.
```

Taking logarithms twice gives $`\kappa\le(7d^2+8)\log(d+1)`$, which is false for $`\kappa=(d+1)^6`$. ∎

The double exponential on the left is the point: the number of monomials, exponential in $`d^2`$, enters the bound on $`\kappa`$ only through its logarithm.

**Partial answers extend (Lemma 5.2).** Suppose the answers $`f_S`$ on the requested set $`S`$ satisfy $`f_S\sim_Mg_S`$ with $`|g_S-v_S|\le\eta`$, for a suitable larger $`M`$ whose bit length is still polynomial. Take a maximal dissociated set $`I`$. By maximality every proxy is within 2 of a signed subset sum over $`I`$. So every unrequested minor is an affine form $`h_u(x)`$ in fewer than $`\kappa`$ variables $`x`$, with coefficients in $`\{-1,0,1\}`$ and a constant rounded to the $`\eta`$-grid. The requirement "$`(f_S,h(x))`$ has the right signs on all forms of norm $`2^K`$" is a linear system in $`x`$. It is feasible with $`g_S`$ in place of $`f_S`$ (take $`x=v_I`$), so by Lemma 4.1 it is feasible for $`f_S`$. The second part of Lemma 4.1 gives a solution with short numerators and denominators.

So it is enough to answer requests consistently at level $`M`$ on the requested set.

**The common scales (Lemma 5.3).** The procedure keeps its own dissociated set $`J`$, initially empty, with $`m=|J|`$. Using lattice reduction (cited), it writes the vector $`v_J`$ as

```math
v_J=\lambda_1z_1+\dots+\lambda_pz_p+\text{remainder},\qquad p\le m,
```

where the $`z_j`$ are integer vectors with entries at most $`C_0`$ (the paper's $`C`$), the error after $`j`$ terms is at most a tiny multiple of $`\lambda_j`$, and the final remainder is at most a short number $`H`$ (reused here with a new value, as in the paper). Each step zeroes out one more coordinate, which gives $`p\le m`$. Parameters are set so that every $`\lambda_j>100M`$.

**Answering a request $`u`$.** Look for integer digits $`b_{u1},\dots,b_{up}`$ of magnitude at most $`mC_0`$ such that the error of $`v_u-\sum_{i\le j}\lambda_ib_{ui}`$ is at most $`\lambda_j/(10M)`$ for each $`j`$, and at most $`mH+2`$ at the end. Each digit is unique given the previous ones, because its allowed interval has length $`1/(5M)<1`$.

*If this fails*, $`u`$ can be added to $`J`$. If $`v_u`$ were within 2 of a signed subset sum over $`J`$, the same signed sum of the digits of $`v_J`$ would satisfy all the bounds. So $`J\cup\{u\}`$ is dissociated. Enlarge $`J`$, discard previous answers, and restart. By Lemma 5.1 this happens fewer than $`\kappa`$ times.

*If it succeeds*, round the last residual to $`e_u`$ on the $`\eta`$-grid and return

```math
f_u=\sum_jB^{p+1-j}b_{uj}+e_u,\qquad\text{compared with}\qquad g_u=\sum_j\lambda_jb_{uj}+e_u,
```

with $`B=10M(mH+3)`$. The unknown true scales $`\lambda_j`$ are replaced by powers of a moderately large base. To check $`f_S\sim_Mg_S`$, take a form of norm at most $`M`$ and combine the digits at each position. If all combined digits vanish, both values equal the same number. Otherwise the first nonzero combined digit is an integer of size at least 1, and at both $`f`$ and $`g`$ it outweighs everything after it. So it determines both signs.

**Testing signs with real arithmetic (Section 5.5).** Comparing sums of logarithms means comparing products of powers of minors. Repeated squaring keeps the operation count small, but on rational input the numbers could become too long. The paper chooses a threshold $`T`$ of polynomial bit length that bounds all query coefficients. If $`|\ell_u|<T`$, the proxy is a rounded logarithm in explicit bits. If $`|\ell_u|\ge T`$, the proxy is the exact logarithm, represented by the minor itself. Finding the proxies uses powers of two with exponents at most $`\max\{1,2|\ell_u|\}`$, which is affordable on rational input. Powers of minors are needed only when some $`|\ell_u|\ge T`$ takes part, and in that case the rational input must itself have length at least polynomially related to $`T`$, so powers with exponents around $`T^2`$ are affordable. This proves Theorem 4 and with it Theorem 3.

## Step 6: the price search

**Purpose.** Prove Theorem 2. The setting is now abstract: only slots, demands, prices and labels. For a slot $`s=(i,h)`$ write $`y_s=hy_i`$ and $`v_s=hv_i`$.

### A market whose total wealth cannot grow

Imagine experts $`e`$ with wealths $`w_e>0`$. Each has options with utility $`b-y_s`$ (a bid $`b`$ on slot $`s`$) and an outside option of utility 0. Let $`U_e(y)`$ be the expert's best utility. Choose prices $`y`$ minimizing $`\Phi(y)=\sum_ew_eU_e(y)`$. When feedback $`v\in\{\pm1\}^N`$ arrives, an option on $`s`$ pays $`v_s`$ and the outside option pays 0. Let $`g_e`$ be the *worst* payoff among the expert's best options. Moving $`y`$ in direction $`v`$ changes $`U_e`$ at rate exactly $`-g_e`$, and $`y`$ is a minimizer, so

```math
\sum_ew_eg_e=-\Phi'(y;v)\le0\quad\text{for every }v.\tag{6.1}
```

Hence the update $`w_e\leftarrow w_e(1+\eta g_e)`$ never increases total wealth.

**Warm-up: one expert per hypothesis.** Let each hypothesis bid its demands, and use the queried labels as feedback. A consistent hypothesis never loses, and it gains a factor $`1+\eta`$ whenever some demand is unmet, because then every maximizing slot is correctly labeled. Total wealth is bounded by the number of hypotheses, so after $`O(N\log(R+1))`$ rounds each consistent hypothesis has had its demands met in a majority of rounds. The coordinatewise median of all the price vectors then meets every demand. This solves the problem with few queries, but with exponentially many experts.

### Experts who know four slots, and why they need amplified feedback

To shrink the pool, let an expert guess demands on only four slots. This fails as it stands. If a hypothesis has surpluses 5 and 2, only the slot with surplus 5 has a guaranteed label, and an expert who knows only the other slot can lose money.

The remedy is recursion. At proposal $`y`$, call a child procedure that returns prices $`x`$. Use as feedback $`v_i=\operatorname{sgn}(x_i-y_i)`$, and where $`x_i=y_i`$ use the label queried at $`x`$.

Suppose the child *succeeds at threshold* $`t'\ge0`$, meaning all surpluses at $`x`$ are at most $`t'`$. Then for every slot of the hypothesis,

```math
d_s(y)\ge t'\ \Longrightarrow\ v_s=1.\tag{6.3}
```

Indeed $`d_s(x)\le t'\le d_s(y)`$ gives $`x_s\ge y_s`$. If the inequality is strict, the feedback is correct. If it is an equality, $`s`$ attains the maximum surplus $`t'\ge0`$ at $`x`$, so its label is correct by consistency. One successful child therefore corrects the feedback on *every* slot above the threshold, not only the top one.

### Thresholds and weights (used only in the analysis)

Fix the whole run and one consistent hypothesis. The recursion tree has its root at level 0 and leaves at level $`\Lambda`$ (the paper's $`D`$), the least odd number with $`(5/4)^\Lambda>2N`$. An internal node makes an odd number of probes, each consisting of a proposal, a child call and a label query, and returns the median of its children's prices. A leaf returns the median of the $`\Lambda`$ proposals on its path.

Each node gets a threshold $`t`$ and a probability distribution $`m`$ on the hypothesis's slots. The root has $`t=0`$ and $`m`$ uniform. For a probe with proposal $`y`$, sort slots by decreasing surplus.

- The probe is *light* if slots with $`d_s(y)>t`$ have mass at most $`\delta=1/5`$. The child keeps $`t'=t`$.
- Otherwise it is *heavy*. The child's threshold $`t'`$ is the surplus of a *pivot* slot met in the mass band $`[3/16,1/5)`$. Then $`t'>t`$, slots with $`d_s(y)\ge t'`$ have mass at least $`3/16`$, and slots with $`d_s(y)>t'`$ have mass at most $`1/5`$.

In both cases the child's distribution $`m'`$ multiplies the top $`1/5`$ of the mass by 4 and renormalizes by $`1+3\delta=8/5`$. Every slot violating $`t'`$ gets the full boost.

> **Lemma 6.1.** Every leaf succeeds.

*Proof.* If slot $`s`$ violates the leaf's threshold at the median, it does so at more than half of the proposals on the path. Thresholds only increase along a path, so $`s`$ was boosted each of those times. Its final mass is at least $`\frac1{2N}\cdot4^{\Lambda/2}/(8/5)^\Lambda=\frac1{2N}(5/4)^\Lambda>1`$, which is impossible. ∎

### The small expert pool

An expert in the pool $`E`$ guesses four slots with a demand for each, together with a *threshold description*: either "zero", or a level $`j`$, a pivot slot and its demand. From the description and the price history it computes a threshold estimate $`\tau`$, and it bids its guessed demands minus $`\tau`$. Experts naming level $`j`$ bid only at levels deeper than $`j`$. The size $`|E|`$ is polynomial in $`N`$ and $`R`$.

For the fixed hypothesis, let $`\nu`$ be the distribution on experts that draws four slots independently from the node's $`m`$ and has all demands and the threshold description right.

> **Lemma 6.2.** With $`\eta=1/16`$, if the child succeeds then $`\sum_e\nu_e\ln(1+\eta g_e)`$ is at least 0 in a light probe and at least $`\epsilon=1/256`$ in a heavy one.

*Proof.* These experts see utilities $`d_s(y)-t`$. In a light probe any best option on a slot has $`d_s(y)\ge t=t'`$, so it is paid $`+1`$ by (6.3), and no gain is negative. In a heavy probe, if one of the four slots has $`d_s(y)\ge t'`$, then every best option has surplus at least $`t'>t`$ and is paid $`+1`$. This happens with probability at least $`1-(13/16)^4>0.56`$, so the mean gain exceeds $`1/8`$. Now use $`\ln(1+\eta g)\ge\eta g-\eta^2`$. ∎

If all children succeed, a node with more than $`(2/\epsilon)\ln|E|`$ probes succeeds. Otherwise at least half the probes would be heavy, and some expert's wealth would exceed the total $`|E|`$. So most probes are light with successful children, those children met the node's own threshold, and so does the median.

This already gives a correct algorithm. But with about $`\log|E|`$ children per node and depth about $`\log N`$, the tree is slightly larger than polynomial.

### Constant branching: profits cover failures

Give every internal node except the root a *constant* number $`r=2^{19}+1`$ of probes, and give the root $`r_0=r+3072\lceil\log(|E|+1)\rceil`$. Now children may fail, and the failures have to be paid for.

In each probe, every expert puts a fraction $`c=2^{-14}`$ of its wealth into the child call, which runs its own markets with it, and uses the rest in the local market:

```math
w_e\leftarrow(1-c)w_e(1+\eta g_e)+w'_e,\tag{6.6}
```

where $`w'_e`$ is what the child returns. Total wealth still never increases. The claim to prove is that *a node that fails must have made some relevant experts rich*.

For a node let $`\mu_e`$ be returned wealth divided by input wealth, and $`L_e=\ln(1+\frac c2\mu_e)\ge0`$. Since $`(1-c)(1+\eta g_e)<2`$, taking logarithms in (6.6) gives

```math
L_e\ge-\ln\frac2c+\sum_{\text{probes}}\bigl(\ln(1-c)+\ln(1+\eta g_e)+L'_e\bigr),\tag{6.7}
```

where $`L'`$ belongs to that probe's child.

One mismatch must be handled. After a heavy probe the child's threshold description is new, so the experts who profit in the child are not those in the parent's $`\nu`$. The paper therefore averages with larger weights $`\pi`$. At level $`l`$, $`\pi`$ is $`\nu`$ plus, for each future level $`j\ge l`$, mass $`2^{l-j}`$ on experts whose four slots and pivot at level $`j`$ are drawn independently from $`m`$, with true demands. The total mass is at most 3, and the added experts do not bid at this node, so their gains here are zero.

> **Lemma 6.3.** The pivots can be chosen so that in every probe $`\sum_e\pi'_eL'_e\le3125\sum_e\pi_eL'_e`$, where $`\pi'`$ belongs to the child.

*Proof.* Fix the pivots level by level from the root down, so that a node's $`m`$, $`t`$ and $`\pi`$ are already determined when its probes are treated. In a heavy probe, choose the pivot by a uniformly random point of the band $`[3/16,1/5)`$, which has width $`1/80`$. Each slot is then the pivot with probability at most $`80\,m_s`$. Also $`m'\le\frac52m`$, so drawing four slots costs a factor at most $`(5/2)^4`$. In a heavy probe, the child's current description is compared with the parent's reserve for $`j=l`$, with factor $`80(5/2)^4=3125`$. Light probes and later levels cost less. So $`\mathbb E\pi'\le3125\,\pi`$ entrywise. The run is already fixed, so the $`L'_e`$ are fixed nonnegative numbers, and some pivot does at least as well as the average. ∎

> **Lemma 6.4.** If an internal node with $`T`$ probes fails, then $`\sum_e\pi_eL_e\ge\sigma T`$ with $`\sigma=1/1024`$.

*Proof.* Induct from the bottom of the tree. Consider what each probe contributes to the $`\pi`$-average of (6.7), leaving aside the $`\ln(1-c)`$ term.

- If the child succeeds, the contribution is at least 0, and at least $`\epsilon`$ if the probe is heavy (Lemma 6.2).
- If the child fails, it is internal by Lemma 6.1, so it has $`r`$ probes, and by induction and Lemma 6.3 its bonus is worth at least $`\sigma r/3125\approx0.164`$ to the parent. The local market can lose at most $`2\eta=0.125`$. The net is again at least $`\epsilon`$.

If a majority of probes were light with successful children, the median would succeed. So in a failing node more than half the probes contribute at least $`\epsilon`$. Since $`\pi`$ has mass at most 3,

```math
\sum_e\pi_eL_e\ge\tfrac{T\epsilon}2-6cT-3\ln\tfrac2c\ge\tfrac{T\epsilon}4=\sigma T,
```

because $`6c<\epsilon/8`$ and $`3\ln(2/c)<r\epsilon/8\le T\epsilon/8`$. ∎

**The root cannot fail.** At the root every expert starts with wealth 1 and the total is $`|E|`$, so $`\mu_e\le|E|`$ and $`\sum_e\pi_eL_e\le3\log(|E|+1)`$. Failure would force this sum to be at least $`\sigma r_0>3\log(|E|+1)`$. So the root succeeds at threshold 0: every demand of the hypothesis is met. The hypothesis was an arbitrary consistent one, so this holds for all of them.

### Running it in polynomial time (summarized from Section 6.6)

The tree has $`O(r_0r^{\Lambda-1})=O(N^{60}\log(NR+1))`$ probes. The pool $`E`$ has size polynomial in $`R`$, which is too large to list when $`R`$ is exponential, so experts are handled in groups. For fixed slots and threshold description, an expert is an integer point in a box of dimension at most five. All its past decisions depend on comparisons of single guesses, or differences of two guesses, with constants. So experts fall into polynomially many cells that share the same wealth and behavior. The number of experts in a cell and the sums of their guesses have closed forms, computed by eliminating one variable at a time. This gives a separation oracle for $`\Phi`$, and the ellipsoid method (cited) finds a minimizing vertex. Such vertices have half-integral coordinates of size $`O(\Lambda NR)`$, so the numbers stay short.

## Assembling the cost

Take $`P`$ polynomial in $`N`$ as in Step 3. Then $`K`$ is polynomial in $`N`$, and $`\log R`$ is polynomial in $`N`$. Theorem 2 makes polynomially many queries of polynomial length. Each is answered by calibration (Theorem 3) and $`N`$ small LPs. There are polynomially many restarts, and recovering a witness takes at most $`N`$ side decisions. The original real numbers are touched only to compute minors, to approximate their logarithms when these are small, to compare products of their powers, and in linear algebra (a basis for each side decision, and the final recovery of the witness). Everything else runs on numbers whose length is bounded in the dimensions. Section 3.4 gives the bookkeeping that keeps rational intermediates polynomially long, including a determinant routine that avoids division.

## Notes for careful readers

**Arguments supplied here that the paper leaves implicit**

- Section 4.4, page 17, coefficient bound. The expansion ends with residual zero because the residual lies in $`WD`$ and vanishes at all $`r`$ pivot slots, whose columns are independent since $`d_r\neq0`$.
- Section 5.4, page 21, failed requests. The search finds the digits one at a time, so one needs that it cannot go wrong before reaching the signed-sum solution. This follows by induction, since each digit is unique given the earlier ones.
- Lemma 6.4, page 30. I checked the constants numerically: $`\sigma r/3125\approx0.164`$, $`6c\approx0.00037<\epsilon/8\approx0.00049`$, and $`3\ln(2/c)\approx31.2<r\epsilon/8\approx256`$.

**Parts summarized rather than proved**

- Section 3.4 (bit lengths, the determinant routine, and the extension to ordered fields).
- The construction inside Lemma 5.3, the size estimates in Lemma 5.2 and the second part of Lemma 4.1, and the series computations in Section 5.5.
- Section 6.6 (cells, summation, half-integrality of vertices).
- The strict complementarity argument on page 12.

**Results cited, not proved, by the paper and used in the main proof**

- Farkas' lemma and LP duality, polynomial-time LP and the ellipsoid method with a separation oracle, and lattice reduction. I took these as stated.

**Possible slips**

- I found no error in the steps presented above. One hazard is notation: $`D`$ denotes a diagonal scaling (Sections 3–4), the number $`(d+1)^6`$ (Section 5) and the tree depth (Section 6), and $`C`$, $`A`$, $`B`$, $`H`$ and $`\epsilon`$ are also reused. I renamed the second and third uses of $`D`$ to $`\kappa`$ and $`\Lambda`$, and the digit bound $`C`$ to $`C_0`$.

These notes come from reading the argument through. They are not a verification of the proof.
