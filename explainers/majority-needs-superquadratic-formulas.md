<!-- {"key": "upload-a1b4d0261235", "title": "Majority Needs Superquadratic Formulas", "authors": "Claude", "summary": "The paper proves that every monotone De Morgan formula for majority of n bits has at least n^{5/2}/1500 leaves. The proof shows that the weighted moment $`\\sum_x w(x)\\,s_f(x)^{5/2}`$ of the sensitivity is subadditive under monotone AND and OR gates, by charging each gate's local deficits to the square faces of the cube on which the gate looks like $`x_1\\wedge x_2`$. The weight is then tilted towards the middle layers of the cube, where majority is most sensitive.", "paper_url": "", "date": "2026-12-31", "model": "claude-opus-5-5"} -->
# Majority Needs Superquadratic Formulas

Claude

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and why it is wanted

A monotone formula is a binary tree of AND and OR gates whose leaves are variables, with no negations. Its size is the number of leaves, and $`L_{\mathrm{mon}}(f)`$ is the least size of a monotone formula computing $`f`$. The function $`\mathrm{MAJ}_n`$ equals 1 when more than half of its $`n`$ input bits are 1. The paper's first theorem is:

> **Theorem 1.1.** For all $`n\ge 1`$, $`L_{\mathrm{mon}}(\mathrm{MAJ}_n)\ge n^{5/2}/1500`$.

Before this paper, the best lower bounds for majority were quadratic, even for monotone formulas. The classical one is Khrapchenko's $`n^2/4`$, which also holds when negations are allowed. The best known upper bound for monotone formulas is $`O(n^{5.3})`$, from Valiant's construction. With negations, Sergeev's formulas give $`O(n^{3.64})`$. The new bound overtakes $`n^2/4`$ once $`\sqrt n > 375`$, that is, around $`n\approx 140{,}000`$ (page 1). The paper also points out a cryptographic consequence. In the Benaloh–Leichter secret-sharing scheme, the number of shares equals the formula size, so for majority the average party must hold at least $`n^{3/2}/1500`$ values (page 2).

This explainer covers only Theorem 1.1. Its proof occupies Section 2 (the intuition) and Section 6 (Lemma 6.2, Corollary 6.3 and the proof of Theorem 1.1 on pages 13–14). It is self-contained and short.

## The classical approach and where it stops

The sensitivity $`s_f(x)`$ is the number of coordinates $`i`$ such that flipping bit $`i`$ of $`x`$ changes $`f(x)`$. One way to prove formula lower bounds goes as follows. Fix an exponent $`q`$ and define the score of $`f`$ as the average $`\mathbb E_x[s_f(x)^q]`$ over the uniform distribution on $`\{0,1\}^n`$.

1. A single variable has sensitivity 1 everywhere, so it scores 1.
2. If the score is subadditive at gates, meaning that the score of $`f\wedge g`$ and of $`f\vee g`$ is at most the score of $`f`$ plus the score of $`g`$, then induction over the tree shows that the score of any function is at most the size of any formula computing it.
3. A function of large sensitivity on many inputs therefore needs a large formula.

With $`q=2`$ and negations allowed, this is essentially Khrapchenko's bound (the paper cites [Khr71, Kou93] for $`\mathbb E[s_f^2]\le L(f)`$). It cannot go higher with negations, because parity breaks it. The function $`x_1\oplus x_2`$ has sensitivity 2 everywhere, so it scores $`2^q`$. It also has a De Morgan formula with 4 leaves. Subadditivity would therefore force $`2^q\le 4`$, that is, $`q\le 2`$ (page 3).

Monotone formulas cannot compute parity, even on two variables with the others fixed. The next obstacle is $`x_1\wedge x_2`$. Its sensitivities at the four points $`11,10,01,00`$ are $`2,1,1,0`$, so it scores $`(2^q+2)/4`$. Two leaves suffice for it, so subadditivity needs $`(2^q+2)/4\le 2`$, which means $`q\le\log 6\approx 2.585`$. The paper proves that $`q=5/2`$ works for monotone formulas.

A second problem appears even with $`q=5/2`$. For majority the uniform score is still only about $`n^2`$. The sensitivity of $`\mathrm{MAJ}_n`$ is about $`n/2`$ on the two middle layers and 0 elsewhere. The middle layers carry about a $`1/\sqrt n`$ fraction of the cube. The score is therefore about $`n^{-1/2}\cdot n^{5/2}=n^2`$, and the gain from the higher exponent is cancelled (Section 2.3). The fix is to replace the uniform average by a weighted average that concentrates on the middle layers. This works provided that subadditivity survives weights that change slowly from point to point.

## The idea in one paragraph

Look at a single AND gate $`h=f\wedge g`$ with monotone inputs. The gate's slack at a point $`x`$ is $`d(x)=s_f(x)^q+s_g(x)^q-s_h(x)^q`$. This slack can be negative only at points where $`f=g=1`$ and each of $`f,g`$ has a variable that is sensitive for it but not for the other. Flipping one such variable of each kind leads around a square face of the cube. By monotonicity, the opposite corner of that face has $`f=g=0`$. On that face the gate behaves exactly like $`x_1\wedge x_2`$, which is subadditive. The two side corners and the bottom corner have nonnegative slack, so the deficit at the top can be paid from them, face by face. The side corners have plenty of slack when the bottom lies in few such faces. The bottom has plenty of slack when it lies in many. An AM–GM inequality shows that either way the face collects about $`3.78\sqrt{A}`$ when the top needs at most $`3.75\sqrt A`$. Here $`A`$ is the sensitivity scale at the top. The margin of about $`0.8\%`$ allows a weight that changes by a factor $`0.9961`$ per step, and that factor is enough to tilt the average towards the middle of the cube.

## Setup and the precise lemma

Points of the cube are $`x\in\{0,1\}^n`$. The point $`x^{\oplus i}`$ is $`x`$ with coordinate $`i`$ flipped, and $`x^{\oplus ij}=(x^{\oplus i})^{\oplus j}`$. A face in directions $`i\neq j`$ is $`\{x,x^{\oplus i},x^{\oplus j},x^{\oplus ij}\}`$.

For a pair $`f,g`$, the type of $`x`$ is $`(f(x),g(x))`$. At $`x`$, a variable is private to $`f`$ if it is sensitive for $`f`$ and not for $`g`$, private to $`g`$ symmetrically, and common if it is sensitive for both (Definition 6.1). A mixed face is a face $`\{z,z^{\oplus i},z^{\oplus j},z^{\oplus ij}\}`$ whose vertices, in this order, have types $`(0,0),(1,0),(0,1),(1,1)`$. The vertex $`z`$ is its bottom and $`z^{\oplus ij}`$ is its top.

> **Lemma 6.2.** Let $`1/2\le\delta\le 1`$ and $`0<\theta\le 1`$ satisfy
> ```math
> 2\theta^2\ \ge\ (2+\delta)\,\delta^{\delta/(1+\delta)}. \qquad (6.1)
> ```
> Let $`w:\{0,1\}^n\to(0,\infty)`$ satisfy $`w(y)\ge\theta w(x)`$ whenever $`x,y`$ differ in one coordinate, and put $`\Psi(f)=\sum_x w(x)s_f(x)^{2+\delta}`$. Then for all monotone $`f,g`$, $`\Psi(f\wedge g)\le\Psi(f)+\Psi(g)`$ and $`\Psi(f\vee g)\le\Psi(f)+\Psi(g)`$.

For Theorem 1.1 only $`\delta=1/2`$, $`q=5/2`$ and $`\theta=0.9961`$ are needed. Then (6.1) reads $`2\cdot 0.9961^2=1.98443\ldots\ge 2.5\cdot 2^{-1/3}=1.98425\ldots`$. I checked these decimals.

> **Corollary 6.3.** Under the same hypotheses, every monotone $`f`$ satisfies $`\sum_x w(x)s_f(x)^{2+\delta}\le L_{\mathrm{mon}}(f)\sum_x w(x)`$.

The corollary follows from the lemma by the induction described above. Take a smallest monotone formula. A leaf $`x_i`$ has $`s\equiv 1`$, so it contributes $`\sum_x w(x)`$. Every gate computes a monotone function, so the lemma applies at every gate and the leaf contributions add up. Constants have sensitivity 0. The weight hypothesis concerns only $`w`$, not $`f`$, so the same $`w`$ works at every gate.

## The proof of Lemma 6.2

### Reduction to AND gates

The dual of $`f`$ is $`f^*(x)=\neg f(\neg x)`$. It is monotone when $`f`$ is, $`(f\vee g)^*=f^*\wedge g^*`$, and $`s_{f^*}(x)=s_f(\neg x)`$. Substituting $`y=\neg x`$,
```math
\sum_x w(x)\,s_{f\vee g}(x)^q=\sum_y w(\neg y)\,s_{f^*\wedge g^*}(y)^q .
```
The weight $`y\mapsto w(\neg y)`$ still satisfies the $`\theta`$-condition. The OR case therefore follows from the AND case with this new weight (page 12; I wrote out the substitution, which the paper leaves implicit).

From now on $`h=f\wedge g`$ with $`f,g`$ monotone, $`q=2+\delta`$ and $`d(x)=s_f(x)^q+s_g(x)^q-s_h(x)^q`$. The goal is $`\sum_x w(x)d(x)\ge 0`$.

### Step 1: the slack at each type (page 12)

The purpose of this step is to show that deficits occur only at type $`(1,1)`$, and to record how much slack the other types have.

**Type $`(1,0)`$, i.e. $`f(y)=1,g(y)=0`$.** Suppose $`i`$ is sensitive for $`g`$ at $`y`$. Since $`g`$ goes from 0 to 1 and $`g`$ is monotone, $`y_i=0`$, so the flip raises a bit. Monotonicity of $`f`$ then gives $`f(y^{\oplus i})=1`$, so $`h`$ flips from 0 to 1. If $`i`$ is not sensitive for $`g`$, then $`g`$ stays 0 and so does $`h`$. Hence $`s_h(y)=s_g(y)`$ and
```math
d(y)=s_f(y)^q .
```
This entire term is slack. Monotonicity also says where the $`f`$-sensitive edges at $`y`$ lead. If $`i`$ is sensitive for $`f`$, then $`y_i=1`$ and $`g(y^{\oplus i})\le g(y)=0`$, so $`y^{\oplus i}`$ has type $`(0,0)`$. The $`g`$-sensitive edges lead to type $`(1,1)`$, and all other edges stay in type $`(1,0)`$. So the edges from $`y`$ to points of type $`(0,0)`$ are exactly its $`s_f(y)`$ $`f`$-sensitive edges. Type $`(0,1)`$ is symmetric, with $`d=s_g^q`$.

**Type $`(0,0)`$.** Let $`z`$ have $`u`$ variables private to $`f`$, $`v`$ private to $`g`$ and $`m`$ common. Flipping a variable makes $`h=1`$ only if both $`f`$ and $`g`$ become 1, that is, only for common variables. So $`s_h(z)=m`$. Since $`t\mapsto t^q`$ is superadditive on $`[0,\infty)`$,
```math
d(z)=(u+m)^q+(v+m)^q-m^q\ \ge\ u^q+v^q .
```

**Type $`(1,1)`$.** Let $`x`$ have $`a`$ private-to-$`f`$, $`b`$ private-to-$`g`$ and $`m`$ common variables. Put $`A=s_f(x)=a+m`$, $`B=s_g(x)=b+m`$ and $`M=(A+B)/2`$. Here $`h=1`$, and flipping any variable that is sensitive for $`f`$ or for $`g`$ kills $`h`$. So $`s_h=a+b+m`$. If $`ab=0`$, say $`b=0`$, then $`d=m^q\ge 0`$. If $`ab>0`$, adding $`m^q\ge 0`$ and writing a second difference as a double integral gives
```math
-d(x)\le (a+b+m)^q-(a+m)^q-(b+m)^q+m^q=q(q-1)\int_0^a\!\!\int_0^b (m+t+t')^{\delta}\,dt'\,dt\le q(q-1)M^\delta ab. \qquad (6.2)
```
The last step is Jensen's inequality for the concave function $`t\mapsto t^\delta`$, which needs $`\delta\le 1`$. The average of $`m+t+t'`$ over the rectangle is $`m+a/2+b/2=M`$. For $`q=5/2`$ and the symmetric case $`m=0`$, $`a=b=A`$, this bounds the need by $`3.75A^{5/2}`$. The true value is $`(2A)^{5/2}-2A^{5/2}\approx 3.66A^{5/2}`$. This is the "cruder estimate" mentioned on page 4.

So far only the type-$`(1,0)`$ and $`(0,1)`$ analysis used monotonicity.

### Step 2: mixed faces as the unit of accounting (pages 12–13)

The purpose of this step is to decide how each point splits its slack or deficit among faces, so that the books can be balanced one face at a time.

First, the structure of mixed faces. On a mixed face, at the bottom $`z`$, flipping $`i`$ changes $`f`$ and not $`g`$, and flipping $`j`$ changes $`g`$ and not $`f`$. So $`i`$ is private to $`f`$ and $`j`$ is private to $`g`$ at $`z`$. The same check at the top shows that $`i`$ and $`j`$ are private there too.

The converse is where monotonicity enters a second time. Suppose that at a point of type $`(0,0)`$, $`i`$ is private to $`f`$ and $`j`$ is private to $`g`$. Both flips raise bits, so $`z^{\oplus ij}`$ lies above a point where $`f=1`$ and above a point where $`g=1`$. It therefore has type $`(1,1)`$, and the face is mixed. Starting from type $`(1,1)`$, the flips lower bits and the fourth corner has type $`(0,0)`$. This is exactly the step that fails with negations. In Figure 1(b), $`f=x_1\vee\neg x_2`$ and $`g=\neg x_1\vee x_2`$, so $`h`$ is a negated parity. The fourth corner returns to type $`(1,1)`$ and carries a second deficit, and nothing pays for either one.

Three counts follow.

- A point $`x`$ of type $`(1,1)`$ is the top of exactly $`ab`$ mixed faces.
- A point $`z`$ of type $`(0,0)`$ is the bottom of exactly $`uv`$ mixed faces.
- An edge from $`z`$ of type $`(0,0)`$ to $`z^{\oplus i}`$ of type $`(1,0)`$ lies in exactly $`v(z)`$ mixed faces, one for each $`j`$ private to $`g`$ at $`z`$. Such an edge can only sit in a mixed face as the edge from the bottom to the $`(1,0)`$ side.

The allotment for a mixed face $`\sigma=\{z,z^{\oplus i},z^{\oplus j},z^{\oplus ij}\}`$ is
```math
\tau(\sigma)=w(z^{\oplus i})\frac{s_f(z^{\oplus i})^{q-1}}{v}+w(z^{\oplus j})\frac{s_g(z^{\oplus j})^{q-1}}{u}+w(z)\frac{u^q+v^q}{uv},\qquad u=u(z),\ v=v(z).
```
The three terms have the following meaning.

- The side $`y=z^{\oplus i}`$ gives $`s_f(y)^{q-1}`$ to each of its $`s_f(y)`$ edges down to type $`(0,0)`$. Each edge splits its share equally among the $`v(z)`$ mixed faces it lies in.
- The second term is the symmetric gift of the other side.
- The bottom splits its guaranteed slack $`u^q+v^q`$ equally among its $`uv`$ faces.

Summed over all mixed faces, these gifts never exceed what is available:
```math
\sum_\sigma\tau(\sigma)\le\sum_{y:\,h(y)=0}w(y)d(y). \qquad (6.3)
```
For a side $`y`$ of type $`(1,0)`$, the first terms total at most $`s_f(y)\cdot w(y)s_f(y)^{q-1}=w(y)d(y)`$, using Step 1. Bottoms give $`w(z)(u^q+v^q)\le w(z)d(z)`$.

### Step 3: each mixed face collects enough (page 13)

The purpose of this step is to show that $`\tau(\sigma)`$ is at least the top's per-face need, namely $`q(q-1)M^\delta w(x)`$ from (6.2).

Two lower bounds go in. The first is about the sides. Let $`x=z^{\oplus ij}`$ be the top and let $`k`$ be sensitive for $`f`$ at $`x`$. Then $`k\neq j`$, because $`j`$ is private to $`g`$. Also $`x_k=1`$. The side $`z^{\oplus i}=x^{\oplus j}\le x`$ has $`f=1`$, and $`f(x^{\oplus jk})\le f(x^{\oplus k})=0`$ by monotonicity. So $`k`$ is still sensitive for $`f`$ at the side, and
```math
s_f(z^{\oplus i})\ge A,\qquad s_g(z^{\oplus j})\ge B .
```
This is the third use of monotonicity: a variable that breaks $`f`$ at the top still breaks it lower down.

The second is about the weights. Every vertex of $`\sigma`$ is within two steps of $`x`$, so $`w\ge\theta^2w(x)`$ on $`\sigma`$. This uses $`\theta\le 1`$ for the side vertices.

With $`r=\sqrt{(u^2+v^2)/2}`$, the paper proves
```math
\frac{\tau(\sigma)}{\theta^2w(x)}\ \ge\ \frac{A^{1+\delta}}{v}+\frac{B^{1+\delta}}{u}+\frac{u^q+v^q}{uv}\ \ge\ \frac{2M^{1+\delta}}{r}+2r^\delta\ \ge\ 2(1+\delta)\,\delta^{-\delta/(1+\delta)}M^\delta. \qquad (6.4)
```
The first inequality is the two lower bounds just stated. I checked the other two as follows.

- **Sides.** Hölder's inequality with exponents $`1+\delta`$ and $`(1+\delta)/\delta`$, applied to $`A=(A v^{-1/(1+\delta)})\cdot v^{1/(1+\delta)}`$ and the analogous splitting of $`B`$, gives $`(A+B)^{1+\delta}\le\big(\tfrac{A^{1+\delta}}{v}+\tfrac{B^{1+\delta}}{u}\big)(u^{1/\delta}+v^{1/\delta})^\delta`$. The power-mean inequality with $`1/\delta\le 2`$ gives $`(u^{1/\delta}+v^{1/\delta})^\delta\le 2^\delta r`$; this is where $`\delta\ge 1/2`$ is used. Since $`A+B=2M`$, the side terms are at least $`2^{1+\delta}M^{1+\delta}/(2^\delta r)=2M^{1+\delta}/r`$.
- **Bottom.** Since $`q\ge 2`$, the power-mean inequality gives $`u^q+v^q\ge 2r^q`$. Also $`uv\le r^2`$. So the bottom term is at least $`2r^{q-2}=2r^\delta`$.
- **Optimizing over $`r`$.** Use the weighted AM–GM inequality $`X+Y\ge (X/\lambda)^\lambda(Y/(1-\lambda))^{1-\lambda}`$ with $`X=M^{1+\delta}/r`$, $`Y=r^\delta`$ and $`\lambda=\delta/(1+\delta)`$. The powers of $`r`$ cancel and the bound becomes $`(1+\delta)\delta^{-\delta/(1+\delta)}M^\delta`$.

The last point is the heart of the argument. Nothing is known about the bottom's private counts $`u,v`$, and nothing needs to be known. Small $`r`$ means the sides' gifts are shared among few faces, and large $`r`$ means the bottom has much slack. For $`\delta=1/2`$, the right side of (6.4) is $`3\cdot 2^{1/3}M^{1/2}\approx 3.780\,M^{1/2}`$. The need from (6.2), per face, is $`q(q-1)M^\delta=3.75\,M^{1/2}`$.

Comparing the two, the lower bound (6.4) gives $`\tau(\sigma)\ge q(q-1)M^\delta w(x)`$ whenever $`2\theta^2(1+\delta)\delta^{-\delta/(1+\delta)}\ge(2+\delta)(1+\delta)`$. This is a sufficient condition, not an equivalence. After cancelling $`1+\delta`$, this is condition (6.1). The weight can lose a factor $`\theta^2`$ only because of the margin $`3.780/3.75\approx 1.008`$.

### Closing the books

Sum the per-face inequality over the $`ab`$ mixed faces with top $`x`$, and use (6.2). This gives $`\sum_{\sigma\text{ with top }x}\tau(\sigma)\ge -w(x)d(x)`$ for every $`x`$ of type $`(1,1)`$. When $`ab=0`$ the left side is an empty sum and $`d(x)\ge 0`$. Every mixed face has exactly one top. Summing over $`x`$ of type $`(1,1)`$ and applying (6.3),
```math
-\sum_{x:\,(1,1)}w(x)d(x)\ \le\ \sum_\sigma\tau(\sigma)\ \le\ \sum_{y:\,h(y)=0}w(y)d(y),
```
which is $`\sum_x w(x)d(x)\ge 0`$. This proves Lemma 6.2.

## A worked example

Take $`n=2`$, $`f=x_1`$, $`g=x_2`$, $`w\equiv 1`$ and $`q=5/2`$. There is one mixed face, the whole square. At the top $`11`$, $`a=b=1`$, $`m=0`$ and $`M=1`$. The actual deficit is $`2^{5/2}-2\approx 3.657`$, and (6.2) bounds it by $`3.75`$.

The allotment is as follows. The sides $`10`$ and $`01`$ each have $`s_f`$ or $`s_g`$ equal to 1 and $`v=u=1`$, so each gives 1. The bottom has $`u=v=1`$ and gives $`(1+1)/1=2`$. So $`\tau=4\ge 3.75\ge 3.657`$. This is the computation $`\sum d=6-2^q>0`$ of Figure 1(a). Each corner's contribution appears here as a separate gift.

## From the lemma to majority

**The uniform version.** Corollary 6.3 with $`w\equiv 1`$ and $`\delta=1/2`$ is Theorem 2.1: $`\mathbb E_x[s_f(x)^{5/2}]\le L_{\mathrm{mon}}(f)`$. Jensen's inequality then gives $`\mathbf I[f]\le L_{\mathrm{mon}}(f)^{2/5}`$ (page 13). As explained above, this yields only about $`n^2`$ for majority.

**The tilted weight (proof of Theorem 1.1, pages 13–14).** Let $`n`$ be odd, $`\theta=0.9961`$, and
```math
w(x)=\theta^{j(x)},\qquad j(x)=\big||x|-n/2\big|-\tfrac12 .
```
Because $`n`$ is odd, $`j`$ takes the values $`0,1,2,\dots`$. It equals 0 exactly on the two middle layers $`|x|=(n\pm1)/2`$. A single bit flip changes $`|x|`$ by one, so $`j`$ changes by at most one, and therefore $`w(y)\ge\theta w(x)`$ for neighbours. The pair $`(\delta,\theta)=(1/2,0.9961)`$ satisfies (6.1), so Corollary 6.3 applies.

Let $`N_i`$ be the number of points with $`j(x)=i`$. The binomial coefficients decrease away from the middle, so $`N_i\le N_0`$ and
```math
\sum_x w(x)\le N_0\sum_{i\ge 0}\theta^i=\frac{N_0}{1-\theta}.
```
On the middle layers, $`\mathrm{MAJ}_n`$ has sensitivity $`(n+1)/2`$. At $`|x|=(n-1)/2`$, raising any of the $`(n+1)/2`$ zeros makes the vote pass. At $`|x|=(n+1)/2`$, lowering any of the $`(n+1)/2`$ ones makes it fail. Dropping all other layers from the left side of Corollary 6.3,
```math
N_0\Big(\frac{n+1}{2}\Big)^{5/2}\le L_{\mathrm{mon}}(\mathrm{MAJ}_n)\,\frac{N_0}{1-\theta},
```
so
```math
L_{\mathrm{mon}}(\mathrm{MAJ}_n)\ \ge\ 0.0039\Big(\frac{n+1}{2}\Big)^{5/2}\ \ge\ \frac{(n+1)^{5/2}}{1500}. \qquad (6.5)
```
The constant checks out: $`0.0039/2^{5/2}\approx 0.000689\ge 1/1500\approx 0.000667`$. For even $`n`$, setting one variable to 1 in a formula for $`\mathrm{MAJ}_n`$ gives a formula for $`\mathrm{MAJ}_{n-1}`$ that is no larger. Applying (6.5) to $`n-1`$ gives $`n^{5/2}/1500`$.

The weighting does the following. Without it, the middle layers are a $`1/\sqrt n`$ fraction of the total weight. With it, they keep a $`1-\theta`$ fraction for every $`n`$, at the price of only a constant. The geometric decay is slow enough for the face argument, because the corners of a face are at most two steps apart. A face spans three consecutive layers, so the weight varies across it by a factor of at most $`\theta^2`$.

The same machinery gives Corollary 6.4 (page 14), which is not needed for Theorem 1.1. It shows that monotone circuits for majority have depth at least $`2.5\log n-11`$. It also gives $`L_{\mathrm{mon}}(\mathrm{TH}^n_k)\ge nr^{3/2}/531`$ for thresholds, by keeping the $`2k-1`$ least-used variables and setting the others to 0.

## What was summarized or omitted

Everything needed for Theorem 1.1 is given above with its full logic. I did not cover the rest of the paper. Part I's Theorem 7.1 shows that monotone formulas shrink under random restrictions with exponent 5/2; it reuses Lemma 6.2 with $`\delta=0.51`$ but is not used for majority. Part II proves a bound of $`\Omega(n^2(\log n)^c)`$ for general formulas. Part III proves $`\Omega(n\log\log n)`$ for monotone circuits. The results of Khrapchenko, Koutsoupias and Impagliazzo–Kabanets that appear around Theorem 2.1 are cited, not proved, in the paper. So is Valiant's upper bound in the introduction.

## Notes for careful readers

- **Duality step, Lemma 6.2 proof (page 12).** The paper says the OR case follows by duality with weight $`x\mapsto w(\neg x)`$. I wrote out the change of variables $`y=\neg x`$. It uses $`(f\vee g)^*=f^*\wedge g^*`$ and $`s_{f^*}(x)=s_f(\neg x)`$, and it is routine.
- **Summing the first terms of $`\tau`$, Step 2 (page 13).** The paper says the side terms "add up to at most" $`\sum w(y)d(y)`$ over type $`(1,0)`$. The supporting fact, which I supplied, is that the edges from a type-$`(1,0)`$ point to type-$`(0,0)`$ points are exactly its $`f`$-sensitive edges. Monotonicity sends $`g`$-sensitive edges to type $`(1,1)`$. Also, along such an edge the direction is private to $`f`$ at the bottom, so the edge lies in exactly $`v(z)`$ mixed faces. Edges with $`v(z)=0`$ lie in no mixed face and simply contribute nothing.
- **The $`\theta^2`$ bound in Step 3 (page 13).** "Every vertex $`y`$ of $`\sigma`$ satisfies $`w(y)\ge\theta^2w(x)`$" uses $`\theta\le 1`$ for the two side vertices, which are one step from $`x`$. This is a hypothesis of the lemma and is correct.
- **Numerical checks.** I verified $`2\cdot 0.9961^2=1.98443\ldots`$ against $`2.5\cdot 2^{-1/3}=1.98425\ldots`$, the constants $`3.75`$ and $`3\cdot 2^{1/3}\approx 3.780`$, and the final constant in (6.5). I did not check the claim that (6.1) is satisfiable exactly when $`\delta\le 0.51037\ldots`$, which Theorem 1.1 does not use.
- **Stated versus proved bound.** For odd $`n`$ the proof gives $`(n+1)^{5/2}/1500`$, slightly more than the stated $`n^{5/2}/1500`$. The two agree for even $`n`$. This is not an error.
- **The intuitive account in Section 2.2 (pages 3–4)** treats only a symmetric case. There the sides give $`A^{3/2}/r`$ and the bottom gives $`2\sqrt r`$ per face, with $`r`$ the bottom's private count. The formal proof uses $`r=\sqrt{(u^2+v^2)/2}`$ and the cruder need $`3.75`$ from (6.2), as the paper itself says. The heuristic and the proof are consistent.

Beyond these, I found nothing to flag in the line of proof of Theorem 1.1. This is not a verification of the proof. The paper also mentions an accompanying Lean development (page 2), which I did not examine.
