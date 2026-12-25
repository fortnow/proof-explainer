<!-- {"key": "upload-4eeb5877d70e", "title": "An improved lower bound on the size of sorting networks", "authors": "No authors are listed in the document", "summary": "Every sorting network on $`n`$ wires has at least $`\\tfrac{569}{400}\\,n\\log_2 n - O(n)`$ comparators, and at least $`1.42260\\,n\\log_2 n - O(n(\\ln n)^{2/3})`$. The proof builds a random binary input whose bits are chosen late (\"deferred\"). Undecided wires that will later meet are planned to share random bits, so that their constraints overlap. A potential-function accounting, checked gate by gate by an exact computer calculation, then shows that about $`1.4226\\,n`$ gates compare unlike bits.", "paper_url": "", "date": "2026-12-25", "model": "claude-opus-5-5"} -->
# An improved lower bound on the size of sorting networks

No authors are listed in the document

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved and why

A sorting network on wires $`1,\dots,n`$ is a fixed list of comparators. A gate $`(i,j)`$ with $`i<j`$ puts the smaller of the two values on wire $`i`$ and the larger on wire $`j`$. The network sorts if every input comes out nondecreasing. By the 0–1 principle it is enough to sort all binary inputs. Let $`S(n)`$ be the minimum number of gates, with no restriction on depth. Counting permutations gives $`S(n)\ge \log_2 n! \approx n\log_2 n`$. The AKS network gives $`S(n)=O(n\log n)`$. The open question is the constant. The paper's table on page 1 lists the lower bounds 1.12 (Kahalé et al.), $`25/22`$ (Sergeev) and 1.4 (Totomanov, [4]).

> **Theorem 1.1.** There is an absolute constant $`C`$ with $`S(n)\ge \frac{569}{400}n\log_2 n - Cn`$ for all $`n\ge 1`$. Moreover $`S(n)\ge 1.42260\,n\log_2 n - O(n(\ln n)^{2/3})`$.

The working statement is about a single binary input. For a network $`N`$ and a word $`x\in\{0,1\}^n`$, let $`c(N,x)`$ be the number of gates whose two entering bits differ.

> **Theorem 1.2.** Let $`V=7113/5000=1.42260`$. For every sorter $`N`$ on $`n\ge 2`$ wires there is $`x\in\{0,1\}^n`$ with $`c(N,x)\ge Vn - O(n(\ln n)^{-1/3})`$, uniformly in $`N`$. The same holds if gates may put the minimum on either wire and fixed permutations are inserted between gates.

The generalization in the last sentence is what lets the theorem be applied recursively.

## Step 0: from one good input to $`n\log n`$

This step is what turns "$`Vn`$ unlike comparisons" into "$`Vn\log_2 n`$ gates" (page 2).

Give every key $`m=\lfloor\log_2 n\rfloor`$ bits and choose the bits from most to least significant.

Suppose the first $`j`$ bits of every key are fixed. When two keys with different $`j`$-prefixes meet, the routing is determined. When two keys with equal prefixes meet, the same prefix leaves on both wires. So every wire at every point of the network carries a known prefix. For a fixed prefix $`\pi`$, take the gates where both entering wires carry $`\pi`$, and treat the other gates as fixed permutations. This is a network on the keys of group $`\pi`$.

This group network sorts the $`(j{+}1)`$-st bit. The full network sorts every key assignment, for example the one with all later bits equal to 0. The keys of group $`\pi`$ end in a contiguous block of outputs, ordered by their next bit. The bit values in the group network are well defined even though the full routing at equal-bit gates depends on later bits, because swapping two equal bits changes nothing.

Apply Theorem 1.2 inside each group to choose bit $`j{+}1`$. A gate where the two keys have equal $`j`$-prefixes and different $`(j{+}1)`$-st bits is a gate where the keys first separate. Afterwards those two keys always carry different prefixes. So each gate of $`N`$ is counted at most once over all stages, and $`|N|`$ is at least the sum over stages and groups.

For the coefficient $`v=569/400`$, note that $`V-v=10^{-4}`$. Choose $`n_0`$ so that groups of size at least $`n_0`$ give at least $`v`$ disagreements per key. At stage $`j`$ there are at most $`2^j`$ groups, so small groups contain at most $`n_02^j`$ keys. Hence
```math
|N|\ \ge\ v\bigl(mn-n_0(2^m-1)\bigr)\ \ge\ vn\log_2 n - v(1+n_0)n .
```
For the sharper form, put $`r=m-j`$. Groups of size below $`2^{r/2}`$ hold at most $`n2^{-r/2}`$ keys in total. Larger groups have $`\ln(\text{size})\gtrsim r`$, so their error is $`O(nr^{-1/3})`$. Summing over $`r\le m`$ gives the remainder $`O(n m^{2/3})=O(n(\ln n)^{2/3})`$.

Everything else in the paper proves Theorem 1.2.

## The baseline argument and its limit

The construction is randomized. All randomness comes from independent "coordinates" on finite ordered sets. A threshold $`T_b`$ on a coordinate is the indicator of an upper segment of nominal probability $`b`$. Thresholds on one coordinate are nested: $`T_b\le T_{b'}`$ when $`b\le b'`$.

Every settled bit, and every guard (defined below), is an increasing function of the coordinates. By the Harris–FKG inequality, two increasing bits with means $`p,q`$ have joint probability $`r`$ with
```math
pq\le r\le \min(p,q). \qquad (1)
```
The paper proves this by induction on coordinates (page 3).

A settled bit of mean $`p`$ carries credit $`h(p)`$. Here $`h`$ is a concave polygon on $`[0,1]`$, symmetric about $`1/2`$, zero at the endpoints, with slopes at most 64 in absolute value. It must satisfy, throughout the range (1),
```math
h(p)+h(q)\ \le\ p+q-2r + h(r)+h(p+q-r). \qquad (2)
```
When two settled bits meet, the expected number of disagreements is $`p+q-2r`$, and the outputs have means $`r`$ and $`p+q-r`$. So (2) says the gate pays for the credit it destroys.

If every input were a fair bit from the start, summing (2) over gates would give $`\mathbb E\,c\ge n\,h(1/2)-\sum_i h(p_i)`$, where $`p_i`$ is the mean of output $`i`$. (This is my framing of the "pool-only" special case.) Two things limit this argument:

- the constant is $`h(1/2)`$;
- one needs $`\sum_i h(p_i)`$ small, which requires the number of ones in the output to be concentrated.

The paper's polygon is generated by iterating $`h(p)=p(1-p)+\tfrac12\bigl(h(p^2)+h(2p-p^2)\bigr)`$, in exact integer arithmetic (page 12). This is the equality case of (2) for two independent bits of mean $`p`$, with a factor $`100000/100001`$ added to create slack. That observation is mine; the paper gives only the formula.

## The idea in one paragraph

Do not choose an input bit until a gate forces it, and when a choice is forced, choose it under a constraint rather than a value. Two untouched inputs that meet become an ordered pair $`(l,u)`$ whose values are picked later. A wire may become a promise: a bit $`z`$ still to be chosen, subject only to $`z\ge J`$ ("high") or $`z\le J`$ ("low"), where the guard $`J`$ is an already specified random bit. This deferred-output method is Totomanov's [4], and it gives 1.4.

The new point concerns two high promises that will later meet. Their smaller output must be at least the AND of the guards, and their larger output at least the OR. Overlapping guards keep the OR small, which keeps the promise that survives cheap. The paper therefore looks ahead in the fixed gate list. It decides in advance which promises will meet, and lets whole chains of them share one fair "base" bit. A second shared bit links pairs of degree-2 promises so that the union of their guards has probability exactly .75.

Sharing creates dependence: an input to a gate may already depend on the bits inside a promise's guard. Finite "response" tables handle this (Section 4). Chains are cut every $`\approx\ln n`$ steps so that a shared bit is used at only $`O(\ln n)`$ gates. This bounds the cost of the final change of measure.

## Step 1: the accounting identity (Section 2.1, Lemma 2.1)

This step reduces the global count to a sum of per-gate quantities.

At any moment a wire is in one of four states:

- fresh ($`F`$);
- an endpoint $`P^-`$ or $`P^+`$ of an ordered pair $`(l,u)`$;
- a promise of degree $`d`$;
- settled (in the "pool").

Each state has an unbooked amount $`U`$:

| State | $`U`$ |
|---|---|
| fresh | $`0`$ |
| pair | $`u-l`$ (for the pair as a whole) |
| high promise | $`dz`$ |
| low promise | $`d(1-z)`$ |
| settled | $`0`$ |

Intuitively, $`U`$ is disagreement that has already happened but whose amount depends on choices not yet made. At a gate consuming bits $`a,b`$, record
```math
\mathcal B = |a-b| + \sum_{\text{old}}U - \sum_{\text{new}}U, \qquad (3)
```
including the partner of any pair touched. I write $`\mathcal B`$ for the booking; the paper uses a calligraphic B. The letter $`B`$ also denotes base bits and, in Section 5.2, the pool bit.

> **Lemma 2.1.** Suppose each rule can pull every legal assignment of the new boundary back to a legal assignment of the old boundary producing it, and that $`\mathcal B`$ does not depend on the choices still open (except at pair self-routing). Then for each seed and each legal assignment at any boundary there is one input realizing it whose disagreement count so far is at least the sum of the bookings plus the current $`\sum U`$.

The proof is a telescoping sum. Summing (3) over gates gives $`\sum|a-b|=\sum\mathcal B+\sum U_{\text{now}}-\sum U_{\text{start}}`$, and $`U_{\text{start}}=0`$. Backward extension, by induction over gates, produces a single input consistent with all choices. When a pair meets itself, the paper records 0 and discards a nonnegative disagreement, which only helps. The realizing input need not be monotone in the seeds; only the bits on the boundary must be increasing.

**Credits.** Each wire also carries a credit $`\pi`$:

- a fresh wire has credit $`V`$, and a pair has $`2V`$ in total;
- a settled bit of mean $`p`$ has $`h(p)`$;
- each promise type has its own price.

The single numerical requirement is the local inequality
```math
\mathbb E\mathcal B + \sum_{\text{new}}\pi \ \ge\ \sum_{\text{old}}\pi \qquad (4)
```
at every gate, under nominal laws on the gate's designated coordinates. Summed over all gates, it gives $`\mathbb E\sum\mathcal B \ge Vn - (\text{final credits})`$. Lemma 2.1 converts this into a lower bound on $`\mathbb E\,c`$.

**Worked case: fresh against pool** (page 8). A fresh input meets a settled bit $`Y`$ of mean $`p`$. The outputs become a low and a high promise of type $`A`$, with $`l\le Y\le u`$. For any later $`l,u`$, the input value $`l+u-Y`$ is a legal bit producing exactly these outputs:

- if $`Y=0`$, then $`l=0`$ and the input is $`u`$;
- if $`Y=1`$, then $`u=1`$ and the input is $`l`$.

The disagreement is $`u-l`$, so $`\mathcal B=(u-l)-u-(1-l)=-1`$. The type-$`A`$ price is chosen with $`G(p)+G(1-p)=1+V+h(p)`$ (page 4). Then (4) reads $`-1+1+V+h(p)\ge V+h(p)`$, which holds with equality.

## Step 2: the plan (Section 3)

This step decides, from the gate list alone, which deferred objects will meet, and which random bits they will share.

**Type table.** A pass over the list using only wire types follows the table on page 5. Some examples:

- $`F,F`$ gives a pair;
- $`F`$ against the pool gives two $`A`$'s;
- $`P^-`$ against $`F`$ gives a low $`C`$ and a high $`R`$ on the partner;
- $`P^-`$ against $`P^-`$ from distinct pairs gives a low $`C`$ and a high $`H`$ on each partner;
- $`D_1`$ against $`D_1`$ gives a high $`C`$, where $`D_1\in\{H,T,R\}`$;
- $`C`$ against $`C`$ gives a high $`K`$;
- $`A`$ against $`D_1`$ or $`P^+`$ gives a promoted promise $`W`$.

$`H,T,R`$ have degree 1, $`C`$ degree 2 and $`K`$ degree 3, with fixed prices (table, page 4). $`A`$, $`X`$ and $`W`$ have prices depending on a probability. A provisional promise born at $`P^-`$/pool is labeled $`X`$ if its next contact is the pool and $`T`$ otherwise; both labels behave identically until that contact.

**The graph.** There is one vertex per occurrence of $`H,T,R`$. Each occurrence is born when a pair is consumed, so there are at most $`n/2`$ vertices. Edges join:

1. two $`H`$'s born together;
2. a $`D_1`$ consumed with $`P^+`$ to the $`H`$ born there;
3. two $`D_1`$'s consumed together with the same polarity.

Each vertex has at most one birth edge and one consumption edge, so components are paths and cycles.

**Pieces and bases.** Contract the type-1 edges. Cut paths and cycles into pieces of at most $`L=\lceil 1+\ln n\rceil`$ contracted vertices, which gives $`O(n/L)`$ cuts. Give each piece one fair coordinate, its base. Because the base is a physical bit, used as itself or as its complement according to polarity, no parity condition arises around cycles. At a cut, an "exceptional gate" forces bits to 1 and creates zero-credit "marked" promises. Each cut causes at most three such events, each with bounded loss (page 6).

**Guards** (Section 3.2). The construction keeps the following:

- an $`H`$ guard has probability $`g=.467`$ and lies inside its base;
- $`T,R`$ and normal $`C`$ guards have probability $`s=.533`$ and contain their base.

The concrete gain shows already at a meeting of two $`H`$'s. Both guards lie inside the common base $`B`$, so their OR is at most $`B`$. The surviving $`C`$ can therefore use a guard of probability $`.533`$ containing $`B`$. The smaller output can be settled at $`B`$ itself, with mean .5. With independent guards the OR would have probability $`1-.533^2\approx .716`$.

**The second link** (6). Two normal $`C`$'s that will meet each other but sit on different pieces get
```math
J_1=B_1\vee(B_2\wedge E),\quad J_2=B_2\vee(B_1\wedge E),\quad \Pr(E=1)=.132 .
```
Each marginal is $`.5+.132/4=.533=s`$, while $`J_1\vee J_2=B_1\vee B_2`$ has probability exactly $`.75`$. Independent guards would have union $`1-.467^2\approx .782`$. The $`K`$ price in the table assumes a guard of probability .75, and this link is what makes that achievable. The formula uses only the two bases, so links cannot chain recursively.

## Step 3: handling dependence (Section 4)

When a promise is born, the guard it was assigned in advance may already influence another wire at the same gate, for example a pool bit that depends on the base. The rules need increasing responses that still have exactly the means the credit formulas use.

> **Lemma 4.1.** Let $`J`$ be a simple guard, or an AND or OR of boundedly many independent bits, and let $`Y`$ be any increasing bit. On $`\{J=0\}`$ there is an increasing $`a`$ with $`Y\le a\le 1`$ and $`\mathbb E[a\mid J=0]=\mathbb E[Y\mid J=1]`$. Dually, on $`\{J=1\}`$ there is an increasing $`a`$ with $`0\le a\le Y`$ and $`\mathbb E[a\mid J=1]=\mathbb E[Y\mid J=0]`$. Both identities hold at every fixed setting of the outside coordinates.

There are two easy cases:

- If $`\{J=0\}`$ is a single atom, as for an OR, set $`a`$ to the conditional mean of $`Y`$ on $`\{J=1\}`$. This is at least the value of $`Y`$ at the bottom atom.
- If $`\{J=1\}`$ is a single atom, as for an AND, set $`a`$ to the value of $`Y`$ there.

The mixed three-bit guards from (6) are handled by a certificate file. It lists, for each of the 20 increasing Boolean functions on three bits, a response table, and an exact verifier checks bounds, monotonicity, comparison across tables and the mean identity. The comparison across tables gives monotonicity in the outside coordinates.

**Key consequence: the bit $`Z(J,Y)`$ in (9).** Set $`Z=1`$ on $`\{J\vee Y=1\}`$ and $`Z=T_{da}`$ on $`\{J=Y=0\}`$, where $`d=\mathbb EJ`$ and $`a`$ is the upward response. By (8),
```math
\mathbb E[\mathbf 1_{J=Y=0}\,a]=r/d-p ,
```
and so
```math
\Pr(Z=1)=d+(p-r)+d(r/d-p)=d+(1-d)p ,
```
whatever the correlation $`r`$ between $`J`$ and $`Y`$. Thus $`Z`$ dominates both $`J`$ and $`Y`$ but has the mean it would have if they were independent.

The paper's example is $`Y=J`$. Then $`J\vee Y=J`$ has mean $`d`$. Here $`a\equiv 1`$ on $`\{J=0\}`$, and the fresh threshold adds mass $`d(1-d)`$, giving $`2d-d^2`$. The point is that the price of a new $`W`$ depends only on the mean of its guard, and $`Z`$ makes that mean predictable.

## Step 4: the gate rules (Section 5)

For each contact, the paper specifies three things:

- a backward extension, as needed by Lemma 2.1;
- the output laws ($`w`$ and $`v`$ denote the means of the smaller and larger outputs);
- $`\mathbb E\mathcal B`$.

I checked the following derivations.

**Promise against the pool** (11). A high promise $`z`$ of degree $`d`$ meets a pool bit of mean $`q`$, and both outputs settle. Then $`\mathbb Ez=v+w-q`$, and
```math
\mathbb E\mathcal B=\mathbb E|z-B|+d\,\mathbb Ez=(d+1)v+(d-1)w-dq .
```
For a simple promise (13), set $`z=1`$ on $`\{J=1\}`$. On $`\{J=0\}`$, set $`z=T_\beta`$ where the pool bit is 1 and $`z=T_{\alpha a}`$ where it is 0, with $`a`$ the upward response. This is increasing since $`\alpha\le\beta`$, and (8) gives
```math
v=p+q-r+\alpha(r/p-q).
```
The parameters $`t,\alpha,\beta`$ are the last three columns of the type table. The conditional promise $`X`$ (12) uses a private coordinate. Its correlation term $`\delta=.13\,\mathrm{Cov}(Y,B)\in[0,.0325]`$ is controlled by (1) and the bound of $`1/4`$ on the covariance of two bits.

**Pair low against fresh** (page 8). Set the fresh input equal to the guard $`J`$ of the new $`R`$. The low $`l`$ is at most the low $`C`$'s physical bound, which is at most the base, which is at most $`J`$. Then
```math
\mathcal B=(J-l)+(u-l)-2(1-l)-u=J-2,
```
independent of the open choices $`l,u`$, as Lemma 2.1 requires.

**Transfers** (5.4). A degree-one high meets $`P^+`$. Then $`u`$ becomes the guard $`J`$ of the new $`C`$, the old high is set to that $`C`$'s eventual $`z\ge J`$, and $`\mathcal B=-1`$. The old guard is dominated because of the plan: $`T,R`$ use the future guard itself, and an $`H`$ guard lies inside the base.

**Creating $`W`$.** Put $`M=\max\{2V+1-\pi_H,\pi_H\}`$. Since $`x=s+gp`$, (5) gives $`Q(x)=G(p)+M-h(s)`$. The two creation inequalities therefore reduce to
```math
M\ \ge\ 2V+1-\pi_H \qquad\text{and}\qquad M\ \ge\ \max\{\pi_H,\pi_T,\pi_R\}.
```
The second needs $`\pi_H\ge\pi_T,\pi_R`$. This holds by the table: $`1.92271`$ against $`1.92255`$ and $`1.89200`$. Numerically $`2V+1-\pi_H=1.92249<\pi_H`$, so $`M=\pi_H`$. The first inequality then has slack $`0.00022`$, and the second holds with equality. That is why the "A, H leaving W" slack in the table on page 13 is exactly 0.

**Two highs** (5.5, 5.6). Ordered outputs $`a\le b`$ are realizable exactly when the AND of the guards is at most $`a`$ and the OR is at most $`b`$. Where the guards are $`00, 10, 01, 11`$, the general table puts out $`(T_b,T_a)`$, $`(T_l,1)`$, $`(T_m,1)`$, $`(1,1)`$. The term $`(j-d)\{\cdot\}`$ in (15) records which input receives the larger output when one input is forced to 1. I verified (15) from this description.

The rules are claimed to cover every contact the plan can produce ("This exhausts the planned contacts", page 11).

## Step 5: the finite verification (Lemma 6.1)

This step checks (2) and every instance of (4) exactly. The verification is done by the program `verify/check.py`, not in the text. The paper gives the reductions that make the checks finite:

- At fixed $`p,q`$, the slack in (2) is concave in $`r`$, so only $`r=pq`$ and $`r=\min(p,q)`$ matter. At $`r=\min(p,q)`$ the slack is $`|q-p|\ge 0`$.
- On each rectangle between knots, the slack is concave in each variable separately, so knot pairs suffice.
- Similar arguments handle the variable prices $`G`$, $`D`$, $`Q`$ and the one-variable and two-variable families (items 1–3, page 12).
- All arithmetic is in integers with stated denominators.

Some minimum slacks are tabulated on page 13. I did not run the program. I did check that the displayed sample inequalities are consistent with one another; for example, the $`H,H`$ contact and the two-pair birth both require $`h(.467)\approx h(.5)\ge 1.262`$.

## Step 6: concentration (Lemma 7.1)

This step makes the output count $`Z`$ concentrated, so that $`\sum h(p_i)`$ is small. The paper reproves Totomanov's argument for completeness.

> **Lemma 7.1.** Let $`f:\prod\Omega_i\to[0,1]`$ be increasing, with every atom of mass at least $`\gamma`$. For large $`n`$ there is a product law obtained by moving a common mass $`t\le\varepsilon=(\ln n)^{-1/3}`$ from the first to the last atom of each coordinate and pinning at most $`\sqrt n`$ coordinates to their top atoms, under which $`\mathrm{Var}\,f=O_\gamma(\varepsilon^2)`$.

The proof has four parts.

1. **Choosing $`t`$ and the pinned set.** Let $`F(t)=\max_A\{\mathbb E_t f_A-|A|/\sqrt n\}`$, where $`f_A`$ is $`f`$ with the coordinates in $`A`$ pinned. $`F`$ is nondecreasing and piecewise polynomial, with values in $`[0,1]`$. So some interior $`t\le\varepsilon`$ has $`F'(t)\le 1/\varepsilon`$. Take an active $`A`$, so $`|A|\le\sqrt n`$, and put $`g=f_A`$.
2. **Two influence bounds.** Let $`I_i`$ be the expected range of $`g`$ in coordinate $`i`$. The derivative of $`F`$ gives $`\sum_i I_i=F'(t)\le\varepsilon^{-1}`$. Maximality of $`A`$ gives $`I_i\le 2/(\gamma\sqrt n)`$: pinning $`i`$ would gain at least $`\gamma I_i/2`$ and costs $`1/\sqrt n`$.
3. **Hypercontractivity.** Let $`T=\prod_i(E_i+\rho D_i)`$ with $`\rho=1/(4L_0)`$ and $`L_0=\sqrt{2/\gamma}`$. Then $`\|Tu\|_4\le\|u\|_2`$. This comes from an explicit fourth-moment bound in one coordinate followed by a Minkowski tensorization. By duality, $`\|Tu\|_2\le\|u\|_{4/3}`$.
4. **Splitting the variance by degree.** In the orthogonal (Efron–Stein) decomposition, the low-degree part is controlled through $`\|TD_ig\|_2^2\le I_i^{3/2}`$, and the high-degree part through $`\sum_i\|D_ig\|^2\le\sum_i I_i`$. Choosing $`d\asymp\ln n`$ gives
```math
\mathrm{Var}\,g\le(\rho^{-2d}\sqrt{\max_iI_i}+d^{-1})\varepsilon^{-1}=O(n^{-1/8}+1/\ln n)\,\varepsilon^{-1}=O(\varepsilon^2).
```

I checked the one-coordinate inequality and the degree-splitting step.

## Step 7: assembling Theorem 1.2 (Section 8)

**Termination.** At the end, every promise is set at its guard, every pair at $`(0,1)`$, and every untouched wire at 0. At most two terminal wires were unresolved. A high promise or upper pair member is reached from an input by a path that uses only maximum exits. A single 1 at that input must travel along this path to the last output, and dually for lows. So these wires sit at the extreme outputs, and their terminal credit costs $`O(1)`$.

**Finite alphabets.** All thresholds have parameters from a finite list independent of $`N`$. This holds for the bases and links, the augmentations computed from nominal means of simple guards, and the response values. Refining each coordinate into atoms therefore gives a uniform $`\gamma>0`$, as Lemma 7.1 needs. Apply the lemma to $`Z/n`$ to get a law $`\nu`$ with $`\mathrm{Var}_\nu Z=O(n^2(\ln n)^{-2/3})`$.

**Paying for the change of law.** The bit functions are unchanged; only the measure changes. Pool, $`A`$, $`X`$ and $`W`$ prices are computed under $`\nu`$. The local inequalities were checked with designated coordinates at their nominal laws. So at each gate the paper restores those coordinates to nominal and couples with $`\nu`$:

- an unpinned coordinate mismatches with probability at most $`t`$;
- a pinned coordinate is charged 1.

Bookings are bounded and prices are Lipschitz, so the loss is proportional to the mismatch. Pool comparisons need no restoration, because (2) holds under any product law. The losses add up as follows:

- there are $`O(n)`$ non-pool events, since each touches a fresh wire, consumes a pair, or reduces the number of promises;
- a base is restored at $`O(L)`$ events, because its piece has at most $`2L`$ vertices;
- other designated bits are restored boundedly often.

The total, including exceptional gates at cuts, is $`O(nt+L\sqrt n+n/L)`$. With $`L=\lceil 1+\ln n\rceil`$ the last two terms are $`O(\sqrt n\ln n)`$ and $`O(n/\ln n)`$. They are not balanced against each other, which would need $`L\approx n^{1/4}`$. Both are simply dominated by $`nt\le n(\ln n)^{-1/3}`$. Any $`L`$ between roughly $`(\ln n)^{1/3}`$ and $`n^{1/2}(\ln n)^{-1/3}`$ would give the same remainder. The paper does not explain its specific choice.

**Final count.** Summing (4) under $`\nu`$ cancels all intermediate credits. By Lemma 2.1,
```math
\mathbb E_\nu c(N,x(\omega))\ \ge\ Vn-O(nt+L\sqrt n+n/L+1)-\sum_i h(p_i).
```
Since $`h(p)\le 64\min(p,1-p)\le128p(1-p)`$, and two independent sorted outputs with weights $`Z,Z'`$ disagree in exactly $`|Z-Z'|`$ positions,
```math
\sum_ih(p_i)\le 64\,\mathbb E_\nu|Z-Z'|\le 64\sqrt{2\mathrm{Var}_\nu Z}=O(n(\ln n)^{-1/3}).
```
Some input attains at least the mean, which proves Theorem 1.2.

## What is cited, and what is formally checked

**Taken from or adapted from Totomanov [4–6].** The accounting framework, the basic potential, the concentration argument and the polygon construction come from there; the paper reproduces the arguments.

**New in this paper.** The paper explicitly presents as new the following:
- the shared bases along paths with cuts;
- the second link (6);
- rules letting "a promise with an arbitrary guard ... survive a second comparison", which is the promoted type $`W`$.

It also says it includes arguments because "the new rules use the same coordinate at several, possibly widely separated, gates". The paper does not say which of the other types ($`A`$, $`X`$, $`T`$, etc.) or which parts of Lemma 4.1 already appear in [4].

**Lean formalization (Section 9.2).** It is claimed to prove only the coefficient $`569/400`$, with linear remainder, plus the large-$`n`$ statement $`569n\le400\,c(N,x)`$. It uses different parameters: groups of capacity $`10^{11}`$, a uniform alphabet, and its own polygon. The paper states that the $`1.42260`$ refinement is outside the formal statements.

## Notes for careful readers

1. **Authors.** The document lists no authors. I attribute nothing beyond what it says.

2. **Arguments I supplied.**
   - The "pool-only baseline" and the reading of the polygon iteration (page 12) as the equality case of (2) for independent equal bits are my framing.
   - In the proof of Theorem 1.1 (page 2), the paper asserts without detail that the group sub-network sorts the next bit. My justification is the contiguous-block argument above, together with the fact that swapping equal bits does not change bit values.
   - In Section 6, item 3, the bound $`v\le .58+.520\cdot .58\cdot .42<.71`$ needs $`v`$ to be increasing in $`x`$. It is, since $`dv/dx=1+.52(1-2x)>0`$, but the paper does not say so.

3. **Not verified by me.**
   - Lemma 6.1 and the certificate in Lemma 4.1 rest entirely on `verify/check.py` and `cert/responses.txt`, which I did not run.
   - The claim that Sections 5.1–5.6 cover every contact produced by the plan (page 11) is asserted. I matched the main contact types against the rules but did not enumerate every reflected and marked case.
   - The legality of the exceptional-gate prescriptions (page 6) is asserted, not shown.
   - The multiplicity claims in "Counting the losses" (page 15) are stated briefly. These include that boundedly many $`C`$'s per endpoint use a base, that a base is restored at $`O(L)`$ events, and that other bits have bounded multiplicity.
   - The bound $`O(nt)`$ for unpinned restorations implicitly uses that the total number of restoration events is $`O(n)`$. This follows from those multiplicity claims but is not spelled out.

4. **Scope of the formal proof.** The Lean result covers $`569/400`$ with a separately parameterized argument (Section 9.2), not the argument in the text with $`V=1.42260`$. Readers who rely on the sharper constant are relying on the paper's text and the Python check.

5. **Minor points.**
   - On page 11 the knots are said to have denominator $`D_0=2^{23}`$. By my reading of the spacing rule, the finest spacing is $`2^{-21}`$ (at $`k=16`$), so $`2^{23}`$ is a valid but not minimal common denominator. My count of the knots agrees with the stated 1,987, which supports this reading. The point is harmless.
   - On page 13 the phrase "$`N_0Y_0\,10^7`$" appears to mean that the credit denominator is $`N_0Y_0\cdot10^7`$; the typesetting is garbled.

No other slips were found. This list is not a verification of the proof.
