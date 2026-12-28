<!-- {"key": "upload-9bc44c85f843", "title": "Lower Bounds in a Parallel Model Without Bit Operations", "authors": "Ketan Mulmuley", "summary": "If the optimum of a weighted optimization problem, viewed along a line of inputs, can have $`\\phi`$ linear pieces, then no PRAM lacking bit operations solves the problem in $`\\sqrt{\\log\\phi}/b`$ time with $`2^{\\sqrt{\\log\\phi}/b}`$ processors, for some constant $`b`$; this gives $`\\Omega(\\sqrt n)`$-type bounds for mincost-flow and max-flow. The idea is that a fast algorithm yields few low-degree surfaces separating yes-inputs from no-inputs, and integer points force a low-degree plane curve to follow a polygonal graph with too many corners.", "paper_url": "", "date": "2026-12-28", "model": "claude-opus-5-6"} -->
# Lower Bounds in a Parallel Model Without Bit Operations

Ketan Mulmuley

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

The machine is a PRAM whose processors can add, subtract, multiply, compare with zero, branch, and follow pointers. Every operation costs one step, however long the numbers are. There are no instructions for reading bits, shifting, or rounding, and pointers may not depend on the numeric part of the input (section 2.1). For a flow problem, the numeric part is the capacities and costs, and the graph is the nonnumeric part.

The hardness measure is *parametric complexity*. Let $`F(I)`$ be the optimum value on input $`I`$, and assume the problem is homogeneous: multiplying all numeric parameters by $`\alpha>0`$ multiplies $`F`$ by $`\alpha`$. Fix the nonnumeric part and let every numeric parameter be a linear function $`u\lambda+v`$ of one real parameter $`\lambda`$. Then $`F(\lambda)`$ is assumed piecewise linear, and convex or concave. Its graph is called $`G`$, and $`\rho`$ is the number of bounded segments of $`G`$. The *bitsize* $`\beta`$ bounds the bitlengths of the coefficients $`u,v`$ and of the coordinates of the vertices of $`G`$. The parametric complexity $`\phi(n,\beta(n))`$ is the largest $`\rho`$ over all such parameterizations with $`n`$ parameters and bitsize $`\beta(n)`$ (Definitions 3.1 and 3.2).

> **Theorem 3.3.** For a homogeneous optimization problem there is a constant $`b`$ such that the decision version ("is $`w\le F(I)`$?") cannot be solved in the PRAM model without bit operations in $`\sqrt{\log\phi(n,\beta(n))}/b`$ time using $`2^{\sqrt{\log\phi(n,\beta(n))}/b}`$ processors. This holds even if every numeric parameter is an integer of bitlength at most $`a\beta(n)`$, for a large enough constant $`a`$.

For mincost-flow and max-flow on $`n`$-node networks, $`\phi=2^{\Omega(n)}`$ with $`\beta=O(n)`$ and $`O(n^2)`$ respectively (Theorem 3.5). So neither problem can be solved in $`\sqrt n/b`$ time with $`2^{\sqrt n/b}`$ processors (Theorem 1.1). Both problems have sequential algorithms that never look at bits, so the model is a fair one for them, and both are P-complete. The theorem is therefore an unconditional version, in a restricted model, of what $`P\ne NC`$ would imply.

The bitlength restriction matters. The machine can extract all bits of an $`l`$-bit number in $`O(\sqrt l)`$ time with $`2^{\sqrt l}`$ processors, by guessing blocks of $`\sqrt l`$ bits (section 2.2). After that it is an ordinary PRAM.

## Why the obvious approach fails

The classical method for algebraic models runs as follows. After $`t`$ steps, each memory cell holds a polynomial of degree at most $`2^t`$ in the input. Hence the yes-set is cut out by few low-degree polynomials and has few connected components. One then exhibits a problem whose yes-set has many components.

Here that gives nothing. For fixed nonnumeric data and concave $`F`$, the set of pairs $`(\lambda,w)`$ with $`w\le F(\lambda)`$ is convex, so it is a single component. The difficulty lies in the many flat pieces of its boundary.

Over the reals one could still argue easily. Polynomials that are correct at every real point must vanish on each of the $`\rho`$ flat pieces, so their total degree is at least $`\rho`$. But the algorithm only has to be right on integers of $`O(\beta)`$ bits. Its surfaces need not contain the flat pieces, or even touch them. They only have to pass between the integer points on one side and those on the other.

**The idea.** Homogenize, so that the boundary becomes a cone over $`G`$ in three-dimensional space. On the ray over a rational point $`p`$ of $`G`$ there are integer points far from the origin. Such a point is a yes-instance, and the integer point one unit above it is a no-instance. Seen from the origin, the two are almost in the same direction. Because surfaces of low total degree meet the ray only a few times, there is a long stretch of the ray that they miss, and an integer point can be chosen there. To separate that point from its neighbour, the surfaces must have an "edge", as seen from the origin, passing extremely close to $`p`$. All these edges lie on one plane curve of low degree. So a low-degree curve must follow $`G`$ closely at many points of every segment. That means turning at $`\rho`$ corners, and a low-degree curve cannot turn that often.

## Step 1: a fast algorithm gives few low-degree surfaces

*Purpose: replace the machine by geometry in three dimensions.*

Take a parameterization with $`\rho`$ segments and write $`\lambda=z_2/z_1`$. Replace each $`u\lambda+v`$ by $`uz_2+vz_1`$, with integer $`u,v`$, and let $`z_3`$ be the threshold. Each integer triple $`(z_1,z_2,z_3)`$ with $`z_1>0`$ and $`z_2/z_1`$ in the interval on which the parameterization is defined is now a legal input. (Outside that interval a capacity could be negative. The integer points used in the proof below all project to points on or just above $`G`$, with the same $`x`$-coordinate as a point of $`G`$, so they satisfy this condition.) By homogeneity its answer is yes exactly when

```math
z_3\le z_1\,F(z_2/z_1).
```

This is where homogeneity is used.

Suppose a machine with $`P`$ processors runs for $`t`$ steps. (The paper writes $`p`$ for the number of processors; here $`p`$ is reserved for points.) Call two inputs $`s`$-equivalent if all processors follow the same branches up to time $`s`$. Within one class, every memory cell holds a fixed polynomial in $`z`$ of degree at most $`2^s`$, since one multiplication at most doubles the degree (Lemma 5.2). Pointers cause no trouble because they do not depend on $`z`$.

At the next step at most $`P`$ polynomials are compared with zero, and inputs with the same signs stay together. The Milnor–Thom theorem, which the paper cites, bounds the number of sign patterns that occur by $`(2+2\cdot 2^sP)^3`$. By induction there are at most $`(2+2\cdot 2^tP)^{3t}`$ classes at the end (Theorem 5.1). Collect every polynomial tested in every class. Two inputs with the same signs on all of them follow the same path and get the same answer.

> **Theorem 5.8 (with $`P=2^t`$).** There is a set $`S`$ of at most $`2^{20t^2}`$ polynomials in three variables, each of degree at most $`2^t`$, such that the answer on a permissible integer point depends only on the signs of the polynomials in $`S`$ there.

"Permissible" means that the coordinates have at most $`a\beta`$ bits. The total degree $`\delta`$ of $`S`$ satisfies $`\log\delta\le 21t^2`$. The square, and hence the square root in the theorem, arises because there are $`t`$ rounds and each multiplies the count by $`2^{O(t)}`$. Three dimensions matter too: the dimension multiplies the exponent, which is why the paper restricts to a constant number of parameters.

## Step 2: the geometric statement

*Purpose: isolate what remains to be shown.*

Following the paper, rename $`(z_1,z_2,z_3)`$ as $`(z,x,y)`$ and view $`G`$ as lying in the plane $`z=1`$. The *fan* of $`G`$ is the union of rays from the origin through $`G`$. A point is a yes-instance iff it lies on or below the fan in the $`y`$-direction.

Let $`\mu=2^\beta`$, so the vertices of $`G`$ have numerators and denominators at most $`\mu`$. Let $`\bar\mu`$ be much larger, and let $`B`$ be the part of space with $`\bar\mu\le z\le2\bar\mu`$ whose projection from the origin lies in the box $`|x|,|y|\le2\mu`$.

> **Theorem 5.9.** Let $`S`$ have total degree $`\delta`$. If $`\log\bar\mu`$ is a large enough multiple of $`\log\mu`$, and $`\log\rho`$ is a large enough multiple of $`\log\delta`$, then some integer point of $`B`$ on or below the fan and some integer point of $`B`$ strictly above it have the same signs on all of $`S`$.

**This proves Theorem 3.3.** Take $`t=\sqrt{\log\rho}/a'`$, so that $`\log\delta\le 21\log\rho/a'^2`$. For a large constant $`a'`$, Theorem 5.9 contradicts Theorem 5.8. The coordinates of integer points in $`B`$ have $`O(\beta)`$ bits, so they are permissible once $`a`$ is large.

The rest of the proof assumes, for contradiction, that $`S`$ *separates*: no such pair of points exists. The skeleton below is the paper's. In Steps 4 to 6 I replace its cell decomposition and transversality arguments by more elementary ones; the paper's route is described afterwards.

## Step 3: sample points and their integer neighbours

*Purpose: turn separation into a constraint at points of $`G`$.*

On each segment of $`G`$ place $`m`$ equally spaced interior *sample points*, with $`m`$ polynomial in $`\delta`$ and fixed later. A sample point $`p=(x_p,y_p)`$ has a common denominator $`c\le(m+1)\mu^4`$. So $`(zx_p,zy_p,z)`$ is an integer point whenever $`z`$ is a multiple of $`c`$. Any open interval of heights longer than $`c`$ therefore contains an integer point $`\bar p`$ on the ray through $`p`$.

Its neighbour $`\hat p=\bar p+(0,1,0)`$, one unit up in $`y`$, is also an integer point. It projects to $`q=(x_p,\,y_p+1/z)`$, which is above $`p`$ by at most $`1/\bar\mu`$. Since $`G`$ is a function graph, $`\hat p`$ is strictly above the fan while $`\bar p`$ is on it. Their answers differ.

For example, let $`p=(1/3,2/5)`$. At height $`z=15k`$ the integer point is $`(x,y)=(5k,6k)`$. Its neighbour $`(5k,6k+1)`$ projects to $`(1/3,\;2/5+1/(15k))`$.

**A harmless perturbation.** Replace each $`f\in S`$ by $`f-\varepsilon`$ and $`f+\varepsilon`$ with $`\varepsilon`$ tiny. No integer point of $`B`$ then lies on a surface, and separation survives because $`B`$ has finitely many integer points. The total degree becomes $`\Delta\le2\delta`$. Now also perturb all coefficients by tiny generic amounts, which again preserves separation.

## Step 4: from surfaces in space to one curve in the plane

*Purpose: show that separation forces a low-degree plane curve to pass just above every sample point.*

Follow $`f\in S`$, of degree $`k`$, along the ray through $`(x,y,1)`$:

```math
h_f(x,y,z)=f(zx,zy,z)=\sum_{j=0}^{k}z^j c_j(x,y),\qquad \deg c_j\le j .
```

Cut the height range $`[\bar\mu,2\bar\mu]`$ into $`\Delta+1`$ equal slabs by heights $`\zeta_0<\dots<\zeta_{\Delta+1}`$. Define

```math
A(x,y)=\prod_{f\in S}\Bigl(\operatorname{Disc}_z h_f(x,y)\cdot\prod_{j}h_f(x,y,\zeta_j)\Bigr),
```

with the discriminant taken to be 1 when $`k=1`$. The curve $`A=0`$ contains every direction in which the ray is tangent to a surface, and every direction in which it meets a surface exactly at a dividing height. These are the only ways a crossing can appear in or vanish from a slab. The discriminant has degree at most $`2k-2`$ in the $`c_j`$, so $`D:=\deg A\le 3\Delta^2`$.

For a fixed $`p`$, the coefficients $`c_j(p)`$ can be made arbitrary by changing the coefficients of $`f`$. The generic perturbation therefore ensures $`A(p)\ne0`$ at all of the finitely many sample points.

> **Lemma A.** If $`S`$ separates, then for every sample point $`p`$ the curve $`A=0`$ meets the vertical segment from $`p`$ up to height $`1/\bar\mu`$ above it, at a point other than $`p`$.

*Proof.* The polynomials $`h_f(p,\cdot)`$ have at most $`\Delta`$ roots in total, and none is at a dividing height. So one of the $`\Delta+1`$ slabs, say $`[\zeta_j,\zeta_{j+1}]`$, contains no root. Its height $`\bar\mu/(\Delta+1)`$ exceeds the denominator $`c`$, so it contains an integer point $`\bar p`$ in its interior. Let $`q`$ be the projection of the neighbour $`\hat p`$.

Suppose $`A\ne0`$ on the whole segment $`[p,q]`$. Fix $`f`$, and let $`W`$ be the set of $`w\in[p,q]`$ for which $`h_f(w,\cdot)`$ has a root in the slab. $`W`$ is closed by compactness. It is also open: any such root is simple and not at an end of the slab, so it persists for nearby $`w`$. Since $`p\notin W`$ and the segment is connected, $`W`$ is empty.

Hence no $`h_f`$ vanishes on $`[p,q]\times[\zeta_j,\zeta_{j+1}]`$, which is connected and corresponds to a set containing both $`\bar p`$ and $`\hat p`$. They have the same signs on all of $`S`$, contradicting separation. $`\square`$

The slabs are what produce a long root-free stretch of every ray. This is where the low total degree of $`S`$ is used.

## Step 5: the case of planes

*Purpose: see the ending where nothing technical happens. This is the linear PRAM, where one factor of each multiplication is a constant.*

If every $`f`$ is linear, there are no discriminants, and $`A`$ is a product of $`\Delta(\Delta+2)`$ linear functions. So $`A=0`$ is a union of that many lines. Take $`m=\Delta(\Delta+2)+1`$ sample points per segment. By Lemma A and the pigeonhole principle, each segment $`e`$ of $`G`$ has two sample points that lie just below the same line $`\ell_e`$. The line is not vertical, because $`A(p)\neq0`$.

Two sample points on a segment differ in $`x`$ by at least $`w=1/(\mu^2(m+1))`$. So the slope of $`\ell_e`$ is within $`1/(\bar\mu w)`$ of the slope of $`e`$. Distinct segments of $`G`$ have distinct slopes, by convexity or concavity, and these slopes are rationals with denominators at most $`2\mu^4`$. They therefore differ by at least $`1/(4\mu^8)`$. Once $`\bar\mu`$ is a large enough polynomial in $`\mu`$ and $`\delta`$, one line cannot serve two segments. Hence

```math
\rho\le\Delta(\Delta+2)=O(\delta^2).
```

This proves the paper's Theorem 4.9, which assumes that $`\rho`$ exceeds a large multiple of $`\delta^4`$.

## Step 6: the general case

*Purpose: a curved branch can serve several segments, so bound how many.*

**Splitting the curve into graphs.** Discard repeated factors of $`A`$ and factors depending only on $`x`$. The latter do not vanish at sample points, so Lemma A still holds for the resulting polynomial $`E(x,y)`$, of degree at most $`D`$. Let the *break values* be the real zeros of the leading coefficient of $`E`$ in $`y`$ and of $`\operatorname{Disc}_yE`$. There are $`M\le3D^2`$ of them. Over each open interval between consecutive break values, the curve $`E=0`$ consists of at most $`D`$ disjoint graphs of analytic functions, called *branches*.

**One branch follows many segments.** Discard the segments of $`G`$ whose $`x`$-range contains a break value, at most $`2M`$ in all. Take $`m=2D+1`$. On each remaining segment, three sample points lie just below the same branch. There are at most $`(M+1)D`$ branches, so some branch $`g`$ serves

```math
R\ \ge\ \frac{\rho-2M}{(M+1)D}
```

segments $`e_1,\dots,e_R`$, ordered left to right with slopes $`a_1,\dots,a_R`$. At the three sample points of each, $`0<g-G\le1/\bar\mu`$.

**The second derivative oscillates.** Suppose $`G`$ is concave, so the slopes decrease; the convex case only changes signs.

- *Along one segment, $`g''`$ is tiny somewhere.* The second divided difference of $`g`$ at the three sample points equals $`g''(\xi)/2`$ for some $`\xi`$ between them. For the segment itself this quantity is zero, so $`|g''(\xi)|\le 2/(\bar\mu w^2)`$.
- *Between two consecutive segments, $`g''`$ is noticeably negative somewhere.* By the mean value theorem, $`g'`$ takes a value within $`1/(\bar\mu w)`$ of $`a_i`$ over $`e_i`$, and one within the same error of $`a_{i+1}`$ over $`e_{i+1}`$. The two places are at most $`2\mu`$ apart. Applying the mean value theorem to $`g'`$ gives a point with $`g''\le-1/(16\mu^9)`$, once $`\bar\mu`$ is large enough.

Let $`\tau=1/(32\mu^9)`$, and take $`\bar\mu`$ large enough that $`2/(\bar\mu w^2)<\tau`$. Group the segments in threes. In each group use the first segment for a point where $`|g''|<\tau`$, and the next two for a point where $`g''<-\tau`$. By continuity $`g''=-\tau`$ somewhere in between. Different groups give different solutions, so $`g''(x)=-\tau`$ has at least $`\lfloor R/3\rfloor`$ solutions.

**A low-degree curve cannot do this.** The branch $`g`$ lies on a single irreducible factor $`E_0`$ of $`E`$, with $`\partial E_0/\partial y\ne0`$ along it. Implicit differentiation shows that $`g''=-\tau`$ at $`x`$ exactly when $`H(x,g(x))=0`$, where, with subscripts denoting partial derivatives of $`E_0`$,

```math
H=E_{xx}E_y^2-2E_{xy}E_xE_y+E_{yy}E_x^2-\tau E_y^3,\qquad \deg H\le3D .
```

If $`E_0`$ divided $`H`$, then $`g''`$ would be constantly $`-\tau`$, which it is not. So $`E_0`$ and $`H`$ have no common factor, and Bezout's theorem gives at most $`3D^2`$ common zeros. Therefore $`\lfloor R/3\rfloor\le3D^2`$, and so

```math
\rho=O(D^5)=O(\delta^{10}).
```

This contradicts the assumption that $`\log\rho`$ is a large multiple of $`\log\delta`$, and proves Theorem 5.9. All requirements on $`\bar\mu`$ were lower bounds polynomial in $`\mu`$ and $`\delta`$. Since $`\delta\le\rho\le4\mu^2`$, a large multiple of $`\log\mu`$ suffices for $`\log\bar\mu`$. $`\square`$

## How the paper's own route differs

The paper perturbs the surfaces into general position and appeals to transversality theorems. It adds $`6\delta`$ dividing planes and builds a full cylindrical decomposition of $`B`$ in the style of Collins, using silhouettes and all pairwise intersections of surfaces. The pigeonhole principle then gives one "flat" cell, with floor and roof on dividing planes, containing integer points over many segments (Lemma 5.10). The upper boundary of that cell's projection plays the role of $`g`$.

Pairwise intersections turn out not to be needed. Lemma A compares only $`\bar p`$ and $`\hat p`$, and only inside a slab that all surfaces miss.

The paper then counts *extrema* of $`g''`$ (Lemma 5.11), which brings in the third derivative and a separate argument that the extrema are finite in number. Counting solutions of $`g''=-\tau`$ avoids both.

**A tempting shortcut.** If the curve $`A=0`$ passed *exactly* through more than $`D`$ points of a segment, Bezout's theorem would force it to contain the whole line. Then $`\rho\le D`$ at once. This is the right intuition, and it is essentially the proof when bitlengths are unbounded. With approximate incidences, though, the direct estimate loses a factor of about $`\mu^{D}`$, the possible size of a degree-$`D`$ polynomial on the box. That would require integers of about $`D\beta`$ bits instead of $`O(\beta)`$. The second-derivative argument uses the degree only to count solutions, never to bound sizes, which is why short integers suffice.

## Where many segments come from, and extensions

**Parametric complexity.** For mincost-flow the exponential bound is cited from Zadeh. For max-flow it is due to Carstensen, and section 3.2 gives a simpler construction. In that graph, vertices $`1,\dots,n`$ have rapidly decreasing weight scales $`w_1\gg w_2\gg\cdots`$. The side of the minimum cut on which vertex $`i`$ falls is decided by comparing $`\lambda`$ with the midpoint of an interval fixed by the earlier vertices. The cut thus carries out a binary search on $`\lambda`$ (Lemma 3.7). The $`2^n`$ outcomes give cuts whose weights have distinct slopes $`-\sum_i\sigma(i)w_i`$, hence at least $`2^n-1`$ breakpoints.

**Approximation.** Integer inputs have integer optima, so an additive error below $`1/8`$ still decides the threshold question (Corollary 3.4).

**Randomization (section 6.1), summarized.** Yao's principle reduces the problem to deterministic machines that err on a small fraction of a chosen distribution. The distribution is uniform on the points $`\bar p`$ and $`\hat p`$, one pair per slab per sample point. Here the paper's larger number of slabs is useful: even after discarding slabs where the machine errs or runs much longer than its expected time, some remain that no surface meets.

**Parity and one-bit shifts (section 6.2), summarized.** Restrict to inputs divisible by $`2^t`$. Along a fixed computation path every halving then has a known remainder, so cells still hold polynomials. The neighbour of $`\bar p`$ moves to distance $`2^t`$, which is negligible against $`\bar\mu`$.

## Notes for careful readers

**Arguments supplied here that are not in the paper**

- Steps 4 to 6 (for section 5.3, pages 1493–1498). The polynomial $`A`$, Lemma A, the count of solutions of $`g''=-\tau`$, and the bound $`\rho=O(\delta^{10})`$ replace the paper's transversality, Collins decomposition and jet-transversality arguments. I did not check those cited results in the form the paper uses them.
- Step 5 (for Theorem 4.9, page 1489). The paper ends its proof with "this is impossible (as the reader can verify)". The argument given here is different and yields $`\rho=O(\delta^2)`$, where the paper assumes $`\rho\gg\delta^4`$ and remarks that $`\delta^3`$ is possible.

**Points that need an extra condition**

- Section 4.2, page 1484: denominators are cleared by multiplying all parameters by one integer. With $`n`$ unrelated denominators of $`\beta`$ bits, that integer could have about $`n\beta`$ bits, which would break the $`a\beta(n)`$ bitlength bound. It is enough that the coefficients are integers or share a denominator of $`O(\beta)`$ bits. The construction in section 3.2 has integer coefficients.
- Section 3.1, page 1474, applied to mincost-flow: scaling costs *and* capacities by $`\alpha`$ scales the optimum by $`\alpha^2`$, so the problem is not homogeneous as defined. Holding one group fixed (either the costs, or the capacities and flow value) restores homogeneity, provided the hard family varies only the other group. I did not check this against Zadeh's construction.
- Sections 4.2 and 4.3, pages 1484–1486: the paper requires a permissible $`z_1`$ to be positive but does not say that $`z_2/z_1`$ must lie in the interval of definition $`[p,q]`$ of Definition 3.1. Without that, the input can violate constraints such as nonnegative capacities. The proof is unaffected, because it only uses integer points on rays through sample points of $`G`$ and their neighbours, which have the same $`z_2/z_1`$.

**Apparent slips, none affecting the result**

- Proposition 2.1, page 1471: the final contradiction needs two integers in one interval with *different* lowest bits, not "the same". Two consecutive integers will do.
- Definition 3.1, page 1474: the optimum is called convex for maximization problems. Max-flow with linearly varying capacities is a minimum of linear cut weights, hence concave, as Figure 4.1 shows. The proof needs only that slopes are distinct and monotone.
- Theorem 5.3, page 1490: the set $`\bigcup_i\{g_i^2>0\}`$ should be the intersection, where all $`g_i`$ are nonzero.
- Page 1493, after Theorem 5.9: "$`t=\log\rho/a'`$" should be $`t=\sqrt{\log\rho}/a'`$.
- Pages 1488 and 1495: the gap between sample points is given as at least $`1/(\mu\delta^c)`$. Two distinct rationals with denominators at most $`\mu`$ are only guaranteed to differ by $`1/\mu^2`$, so the bound should be of order $`1/(\mu^2\delta^c)`$.
- Page 1497: the gap between slopes is given as about $`1/\mu^2`$. The stated hypotheses give only a bound such as $`1/(4\mu^8)`$. Any fixed power of $`\mu`$ works.
- Page 1498, second claim: the upper side of $`T`$ may also come from a surface of $`S`$ meeting a dividing plane, so "two surfaces in $`S`$" should read "in $`Q`$".
- Section 6.2, page 1500: for odd $`u`$, $`\lfloor u/2\rfloor`$ equals $`(u-1)/2`$, not $`u/2-1`$.

**Summarized or cited, not proved here:** the Milnor–Thom bound, Yao's principle, the parametric lower bounds of Theorem 3.5, and the extensions of section 6. Section 7, on P versus NC, is not covered.
