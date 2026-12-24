<!-- {"key": "upload-ac71834070bf", "title": "Superpolynomial arithmetic lower bounds for subset sum polynomials", "authors": "Yilin Liu", "summary": "The paper claims that, for random integers $`a_1,\\dots,a_n`$ with $`\\log M\\gg\\log n`$, every layer $`\\sum_{a(S)=t,|S|=k}c_SX^S`$ with many terms has border circuit size $`2^{\\Omega(\\log n\\sqrt D)}`$ over every field; it also gives explicit integers with the same bound. The proof finds, inside any large layer, a \"design-like\" set-multilinear piece in which any $`r`$ coordinates nearly determine the word, and then feeds that piece to a lower-bound theorem for such supports imported from a cited preprint of Zhu and Ren; the remaining work is entropy counting of subset-sum solutions.", "paper_url": "", "date": "2026-12-24", "model": "claude-opus-5-5"} -->
# Superpolynomial arithmetic lower bounds for subset sum polynomials

Yilin Liu

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Fix positive integers $`a_1,\dots,a_n\le M`$. For $`S\subseteq[n]`$ write $`a(S)=\sum_{i\in S}a_i`$ and $`X^S=\prod_{i\in S}X_i`$. For a target $`t`$, a cardinality $`k`$, and arbitrary nonzero coefficients $`c_S`$ in a field $`\mathbb F`$, the paper studies (page 1)
```math
F_t=\sum_{a(S)=t}c_SX^S,\qquad F_{k,t}=\sum_{a(S)=t,\ |S|=k}c_SX^S .
```
With all $`c_S=1`$, $`F_t`$ is the coefficient of $`z^t`$ in $`\prod_i(1+X_iz^{a_i})`$. The number of monomials, written $`Z_t`$ or $`Z_{k,t}`$, is the number of subset-sum solutions. The integers $`a_i`$ are given for free, and only the cost of computing the polynomial in the variables $`X_i`$ is measured.

The model is the general one. Circuits use $`+,-,\times`$ and free affine inputs, with unrestricted reuse and no degree restrictions. The *border size* of $`f`$ is the least $`s`$ such that $`f`$ lies in the Zariski closure of the set of polynomials computed by size-$`s`$ circuits over $`\overline{\mathbb F}`$. Informally, $`f`$ is a limit of size-$`s`$ circuits. A border lower bound implies the ordinary lower bound. For the homogeneous layer $`F_{k,t}`$ the approximating circuits only need their degree-$`k`$ part to converge.

> **Theorem 1 (page 1).** Let the $`a_i`$ be independent and uniform in $`[M]`$, with $`\log n=o(\log M)`$. Fix $`\varepsilon>0`$. With high probability, simultaneously for all $`k,t`$, all fields and all nonzero coefficients: if $`Z_{k,t}\ge 2^{\varepsilon n}`$, then the border size of $`F_{k,t}`$ is at least
> ```math
> 2^{\Omega(\log n\sqrt D)},\qquad D=\min\Big\{\frac{\log M}{\log n},\ \frac{\log n}{\sqrt{\log\log n}}\Big\}.
> ```
> The same holds for $`F_t`$ and for the knapsack polynomial $`\sum_{a(S)\le t}c_SX^S`$ when $`Z_t\ge2^{\varepsilon n}`$. If $`\log M=\Omega(n)`$, the threshold $`2^{\varepsilon n}`$ can be lowered to $`2^{n^\delta}`$ for any fixed $`\delta\in(0,1)`$. More generally, in this range of $`M`$, a threshold $`2^{2^\lambda}`$ with $`(\log n)^{2/3}(\log\log n)^{1/6}=o(\lambda)`$ and $`\lambda\le\log n`$ gives $`2^{\Omega(\lambda^{3/2}/(\log\lambda)^{1/4})}`$.

When $`\log M=\Theta(n)`$ the bound is $`\exp(\Omega((\log n)^{3/2}/(\log\log n)^{1/4}))`$, which is superpolynomial. The layers that matter are not rare. For $`M=2^{\alpha n}`$ with $`0<\alpha<1`$, the balanced layer $`k=\lfloor n/2\rfloor`$, $`t\approx a([n])/2`$ has $`2^{(1-\alpha+o(1))n}`$ terms (Theorem 2).

> **Corollary 5 (page 4).** For all large even $`n`$ in the range of Theorem 1, one can construct in polynomial time distinct $`a_i\in[M]`$ with even total $`2t`$ and $`Z_{n/2,t}=2^{n-o(n)}`$, such that $`F_{n/2,t}`$ satisfies (1) over every field for all nonzero coefficients.

Some condition on $`M`$ is needed, at least for unit coefficients. If $`M`$ is polynomial and all $`c_S=1`$, one can multiply out $`\prod_i(1+X_iz^{a_i})`$ one factor at a time, keeping all powers of $`z`$ up to $`nM`$. That is a polynomial-size circuit (page 1). So hardness has to come from large integers.

The stakes should be stated plainly, because the paper does not do so. In Corollary 5 the integers have $`O(d\log n)`$ bits, and the coefficients are $`1`$. Deciding whether a given $`S`$ satisfies $`a(S)=t`$ and $`|S|=n/2`$ takes polynomial time, so by Valiant's criterion the family $`F_{n/2,t}`$ is in VNP. A superpolynomial border lower bound for it over every field would therefore show $`\mathrm{VNP}\not\subseteq\overline{\mathrm{VP}}`$. That is the border version of Valiant's conjecture, which is far beyond anything established in the standard literature. For general circuits the best classical lower bound is Baur–Strassen's $`\Omega(n\log n)`$. All of this weight rests on one imported theorem (Lemma 4, via reference [10]), discussed below.

The paper also proves a counting result, Theorem 2, and an application to random constrained partitions, Corollary 7. I treat Theorem 2 as an ingredient and Corollary 7 only briefly.

## Why the standard tools do not obviously apply, and the idea

The standard lower-bound methods in algebraic complexity work by finding a *measure* that is small on every polynomial a small circuit computes and large on the target. Examples are ranks of partial-derivative matrices, shifted partials, and ranks across a cut of the variables. For a set-multilinear polynomial of degree $`d`$ on $`d`$ blocks of $`q`$ variables, a general size-$`s`$ circuit can be rewritten as a sum of terms $`g\cdot h`$. In each term, $`g`$ is set-multilinear on a block set $`A`$ with $`d/3<|A|\le2d/3`$ and $`h`$ on its complement. So each term has low rank across *its own* cut $`A\mid A^c`$. The difficulty is that different terms use different cuts, up to $`2^d`$ of them.

A rank measure for one fixed cut does not see this structure. A term that is rank one across $`A`$ can have huge rank across another cut. Raz's multilinear-formula lower bounds get around this with random partitions of the variables, but no analogue is known for general circuits. Lemma 4, imported from Zhu and Ren [10], replaces "rank across one cut" with a functional that charges all cuts at once through Euclidean geometry. That functional is large for tensors whose support looks like a Nisan–Wigderson design.

The second difficulty belongs to this paper. A subset-sum layer has no visible design structure. The paper shows that a random instance nevertheless contains one inside every large layer. Pick $`d`$ "visible" blocks of $`q`$ entries each. Restrict the rest of the subset to a group of about $`M/q^r`$ "hidden" subsets. Ask which choices of one entry per visible block can be completed to the target. Each such choice is a "word" $`x\in[q]^d`$, and its sum is a random-looking number in a range of size about $`M`$. There are about $`q^d\cdot M/q^r=Mq^r`$ configurations spread over about $`M`$ sums. So each sum receives about $`q^r`$ words, behaving like a random function to $`[q]^r`$. Projecting onto any $`r`$ blocks is then nearly injective, which is the design property.

A second-moment computation makes this rigorous for most sums. Random "pairs" of extra entries then shift things so that *every* target in a range is covered. Entropy counting shows that every layer with many solutions contains such a group.

A one-sentence version to repeat to a colleague: *inside any large random subset-sum layer one can carve out, by restriction and coefficient extraction, a set-multilinear polynomial whose support is an approximate Nisan–Wigderson design, and Zhu–Ren's Euclidean-price lower bound applies to such supports.*

## The engine: Lemma 4 (cited, with the paper's reduction)

Let $`d=2r`$ and $`C\subseteq[q]^d`$. For $`|I|=r`$, let $`P_I(C)`$ be the number of ordered pairs $`(x,y)\in C^2`$ with $`x_I=y_I`$. The "array" of a polynomial on $`d`$ blocks records the coefficients of monomials using exactly one variable per block. Other monomials may be present and are ignored.

> **Lemma 4 (page 3).** Suppose $`d\to\infty`$, $`w=\log q`$, $`L\ge1`$,
> ```math
> |C|\le Lq^r,\qquad \max_{|I|=r}P_I(C)\le L|C|^2/q^r,
> ```
> and $`(d+\log L)\sqrt{\log d}\le cw`$ for a small absolute $`c`$. Then any array supported exactly on $`C`$ that lies in the closure of size-$`s`$ circuit arrays satisfies $`\log s=\Omega(w\sqrt d)`$, over every field.

The hypotheses say that $`C`$ has about $`q^r`$ words and that the projection of a uniform word onto any $`r`$ blocks has collision probability within a factor $`L`$ of uniform. When $`L=1`$ this is exactly "any $`r`$ coordinates determine the word", which is the property of the Nisan–Wigderson design (low-degree polynomials over $`\mathbb F_q`$) and of Reed–Solomon codes.

**What is cited.** The proof (pages 3–4) invokes [10, Theorem 2.1, Lemmas 2.3 and 3.1, Proposition 2.4, Theorem 5.1, (11), (19)–(20), (27), Lemma A.1] and the notion of "Euclidean tensor price" from [6]. Both are recent preprints that I have not seen. The paper never defines the price. The following picture is my reconstruction from the computations in the proof, and should be read as such.

**My reading of the price.** Place the $`d`$ legs of a tensor at the standard basis vectors $`e_1,\dots,e_d\in\mathbb R^d`$. A tensor network realizing the tensor is charged, for each edge, its Euclidean length times the logarithm of the edge's dimension. The price is roughly the cheapest such network, made stable under tensor powers and sums. Two estimates are compared.

*Upper bound for circuit tensors, (3).* By [10] the array is a limit of sums, over at most $`2^d`$ balanced sets $`A`$, of matrices of rank at most $`s`$ across $`A\mid A^c`$. Realize one such term with two nodes, placed at the centroids of $`\{e_i\}_{i\in A}`$ and $`\{e_i\}_{i\notin A}`$.

- The distance from $`e_i`$ to the centroid of a group of size $`a`$ is $`\sqrt{(a-1)/a}`$. The $`a`$ external legs, each of dimension $`q`$, therefore cost $`w\sqrt{a(a-1)}\le w(a-\tfrac12)`$. Over both groups this totals at most $`(d-1)w`$.
- The internal edge of dimension $`s`$ joins the two centroids. Its length is $`\sqrt{1/a+1/(d-a)}\le3/\sqrt d`$ when $`d/3<a\le 2d/3`$, so it costs at most $`3\log s/\sqrt d`$.
- Summing at most $`2^d`$ terms adds $`dW`$, where $`W=\sqrt{2\pi}\,\mathbb E\,G_{(1)}=O(\sqrt{\log d})`$ is a Gaussian-width quantity for the sites. This comes from [10].

Per tensor-power copy the total is $`(d-1)w+3\log s/\sqrt d+dW`$. Without circuit structure, a single node at the centroid of all sites would cost about $`(d-\tfrac12)w`$. The circuit structure saves about $`w/2`$ and pays $`3\log s/\sqrt d`$ for it.

*Lower bound for design-like supports.* A "transfer lemma" from [10] turns the approximating family over an arbitrary field into a prime-field tensor supported on at least half of $`C^m`$ (the $`m`$-th power) and nowhere else. The "support entropy inequality" [10, (27)] bounds the price from below for any random variable $`X`$ on the support. Order the coordinates by a vector $`G`$ of independent standard Gaussians. The bound is $`\sqrt{2\pi}`$ times the expected sum of the entropy increments of $`X`$ in that order, each weighted by the corresponding $`G_{(i)}`$. This is $`\sqrt{2\pi}`$ times the expected Lovász extension of the entropy function at a Gaussian direction, an analogue of Strassen's support functionals.

Take $`X`$ uniform on the transferred support. Counting pairs gives collision probability at most $`4(L/q^r)^m`$ on any $`r`$ coordinates, hence
```math
H(X_I)\ge mrw-m\log L-2,\qquad H(X)\le mrw+m\log L .
```
Each increment lies in $`[0,mw]`$. The first $`r`$ increments sum to $`H(X_I)`$ for some $`r`$-set $`I`$, and the remaining ones sum to $`H(X)-H(X_I)`$. So the increment profile is within total variation $`3m\log L+4`$ of the ideal profile $`mw,\dots,mw,0,\dots,0`$. The price is therefore at least
```math
mw\sqrt{2\pi}\,\mathbb E\sum_{i\le r}G_{(i)}-O\big((m\log L+1)\sqrt{\log d}\big).
```
The Gaussian factor $`\sqrt{2\pi}\,\mathbb E\sum_{i\le r}G_{(i)}`$ is at least $`d-\pi/4`$, cited from [10].

As a sanity check, the top half of $`2r`$ Gaussians has expected sum about $`d\,\mathbb E[G\mathbf 1_{G>0}]=d/\sqrt{2\pi}`$. Expanding around a random sample median of variance about $`\pi/(2d)`$ gives the correction $`-\pi/4`$. I also checked $`d=2`$ and $`d=4`$ numerically.

*Conclusion.* Divide by $`m`$ and let $`m\to\infty`$ to get
```math
\frac{3\log s}{\sqrt d}\ \ge\ (1-\pi/4)w-dW-O(\log L\sqrt{\log d}).
```
The hypothesis $`(d+\log L)\sqrt{\log d}\le cw`$ makes the right side $`\Omega(w)`$. Hence $`\log s=\Omega(w\sqrt d)`$.

The $`\sqrt d`$ gain arises because the internal edge of a balanced cut is short, of length about $`1/\sqrt d`$. A design-like support gains nothing from any cut, since its entropy profile is flat at $`w`$ per coordinate up to $`r`$ coordinates.

**Projections and coefficient extraction (page 3).** These are the standard operations needed to get from $`F_{k,t}`$ to an array.

- Setting variables to $`0`$ or multiplying them by a marker $`z`$ is free.
- Extracting a fixed power of a polynomial-degree marker costs polynomially many evaluations plus interpolation.
- Keeping homogeneous parts up to degree $`k`$ costs a polynomial factor.

All of these are linear maps, so they preserve membership in the closure. They let one impose any include/exclude pattern on variables and select the monomials of a given "type".

## Warm-up: the explicit instances (Corollary 5)

This part is elementary apart from Lemma 4.

*The design.* Take a prime $`q\in[n^{1/3},2n^{1/3}]`$, so $`w\approx\tfrac13\log n`$. Take $`d=2r`$ to be a small constant times $`D`$. Let $`H`$ be the first $`r`$ rows of a Vandermonde matrix on $`d`$ distinct points of $`\mathbb F_q`$, starting with the all-ones row. Every $`r`$ columns are independent. Hence $`C=\ker H`$ has $`q^r`$ words and every $`r`$ coordinates determine a word: it is an MDS, Reed–Solomon-type code. So $`P_I(C)=|C|=|C|^2/q^r`$, and $`L=1`$.

*Encoding words as subset sums.* Write integers in base $`n^3`$ with one private digit per block and $`r`$ check digits.

- In visible block $`i\le d`$, choice $`x\in\mathbb F_q`$ gives an integer with private digit $`1`$ in block $`i`$ and check digits $`H_ix\bmod q`$, as least nonnegative residues.
- Each check $`j`$ has its own block, with check vectors $`hq\,e_j`$ for $`0\le h\le d`$.
- The target is $`1`$ in every private digit and $`dq`$ in every check digit.

The digits are small enough that no carries occur. So a solution picks exactly one integer per block. In check digit $`j`$, the visible contributions sum to a number in $`[0,d(q-1)]`$, and the check block must supply $`dq`$ minus that, which must be a multiple of $`q`$. Solutions are therefore exactly the codewords, each with a unique completion.

A tiny example, in base $`10`$ for readability: $`d=2`$, $`r=1`$, $`q=3`$, $`H=(1\ 1)`$. Use digits (private$`_1`$, private$`_2`$, private$`_3`$, check). Block 1 contains $`1000+x`$ and block 2 contains $`100+x`$ for $`x\in\{0,1,2\}`$. The check block contains $`10+3h`$ for $`h\in\{0,1,2\}`$. With target $`1116`$ the condition is $`x_1+x_2+3h=6`$. The solutions are $`(x_1,x_2)\in\{(0,0),(1,2),(2,1)\}`$, which is precisely $`\ker H`$ over $`\mathbb F_3`$.

*Balancing to the half-sum layer.* This uses $`k_0=d+r`$ of $`N=dq+r(d+1)`$ integers $`w_i`$, with $`N=o(n)`$. Fix one solution $`S_0`$ and take two copies:

- the integers $`(N+1)w_i`$;
- the integers $`(N+1)w_i+(N-k_0)`$ for $`i\in S_0`$ and $`(N+1)w_i+k_0`$ otherwise.

Choose the complement of $`S_0`$ in the second copy. The shifts on the two sides both total $`k_0(N-k_0)`$. So a choice $`S`$ in the first copy gives exactly half the total, with exactly $`N`$ of the $`2N`$ entries, if and only if $`S`$ solves the original instance. The first copy is $`\equiv0`$ and the second is $`\not\equiv0`$ modulo $`N+1`$, so all entries are distinct.

*Padding.* Add two runs of $`h=n/2-N`$ consecutive larger integers. Choosing $`r\equiv n/2\pmod 2`$ makes $`N\equiv r\pmod 2`$, so $`h`$ is even; I checked this. If $`E,F`$ are $`h/2`$-subsets of the first run with equal sums, select $`E`$ together with the complement of the translate of $`F`$ in the second run. This takes half the elements and half the sum. Sums of $`h/2`$-subsets take at most $`h^2+1`$ values, so Cauchy–Schwarz gives at least $`\binom{h}{h/2}^2/(h^2+1)=2^{n-o(n)}`$ such choices.

*Extraction.* Fix the padding and the second copy by the inclusion/exclusion projection of Section 3. That is, set the excluded variables to $`0`$, multiply the included ones by a common marker, and extract the power equal to their number. Then set the check-block variables to $`1`$. The resulting array on the $`d`$ visible blocks has support exactly $`C`$, with coefficients $`c_S\ne0`$. Lemma 4 with $`w\asymp\log n`$ and $`d\asymp D`$ gives $`\log s=\Omega(\log n\sqrt D)`$. The integers have $`6d\log n+O(\log n)`$ bits, which fits in $`[M]`$ because $`d\lesssim\log M/\log n`$.

## Random instances: the plan

For Theorem 1 one must show that *every* large layer of a random instance contains a piece like the one above. The steps are as follows.

1. Define an entropy function $`H_a`$ and show $`\log(1+Z_{k,t})\le(H_a-\log M)_++O(\log n)`$ for all $`k,t`$ at once (Lemma 3).
2. Show the matching lower bound on the number of subsets of given size whose rounded sum is near the target (the exchange argument (4)).
3. Inside a group of such subsets, find a design-like word set for every target in a window (Lemma 6).
4. Extract the array and apply Lemma 4 (end of Section 4, and the proofs of Theorems 2 and 1).

## Step 1: entropy and the simultaneous upper bound

Write $`x_i=a_i/M`$, $`v(x)=(1,x)`$ and $`f_\theta(x)=\log(1+2^{\theta\cdot v(x)})`$. For $`y=(\rho,\tau)`$ define (page 2)
```math
H_a(y)=\inf_{\theta\in\mathbb R^2}\Big(\sum_i f_\theta(x_i)-n\theta\cdot y\Big).
```
Let $`\mathcal H`$ be the population version, which is continuous and vanishes outside the region $`\mathcal R`$. For $`y`$ inside $`\mathcal R`$, $`\mathcal H(y)`$ equals the maximum of $`\int h(p)`$ over profiles $`p:[0,1]\to[0,1]`$ with $`\int p\,v=y`$. Under the tilted product measure in which bit $`i`$ equals $`1`$ with probability $`2^{\theta\cdot v(x_i)}/(1+2^{\theta\cdot v(x_i)})`$, a set $`S`$ has mass
```math
2^{\theta\cdot(|S|,\sum_{i\in S}x_i)-\sum_i f_\theta(x_i)}.
```
So $`2^{H_a}`$ is, up to lower-order factors, the number of $`k`$-sets with normalized sum near $`t/M`$. Heuristically, each such set hits the exact target $`t`$ with probability $`1/M`$, so one expects $`Z_{k,t}\approx 2^{H_a-\log M}`$. That is Theorem 2.

Two reductions come first (page 2).

- One may assume $`M\le4^n`$. Otherwise, with failure probability at most $`3^n/M`$, no nonzero $`\{-1,0,1\}`$-vector is orthogonal to $`a`$. Then all counts are at most $`1`$, since the difference of two solutions would be such a vector.
- Cut $`[M]`$ into $`n`$ bins of length $`m=\lfloor M/n\rfloor`$. Conditional on the bin labels, the entries are independent and uniform in their bins, and the midpoints $`z_i`$ satisfy $`\sum_i|z_i-x_i|\le1/2`$.

> **Lemma 3 (page 2).** For fixed $`A`$, except with probability $`O_A(n^{-4})`$, for every $`y=(k/n,t/(nM))`$,
> ```math
> \log(1+Z_{k,t})\le(H_{a,A}(y)-\log M)_++O_A(\log n),
> ```
> where $`H_{a,A}`$ restricts the infimum to $`\|\theta\|\le A`$.

*First moment.* Call a $`k`$-set a *candidate* if its midpoint sum is within $`1`$ of $`t/M`$. Every solution is a candidate. Under the tilted measure each candidate has mass $`2^{-H+O_A(1)}`$, so there are at most $`2^{H+O_A(1)}`$ candidates. Exposing all but one entry shows that a fixed candidate is a solution with probability at most $`1/m`$. So $`\mathbb E Z\le B:=2^{H+O(1)}/m`$.

*Why more is needed.* The bound must hold for all $`(n+1)(nM+1)`$ pairs $`(k,t)`$ at once, and $`M`$ can be as large as $`4^n`$. Markov's inequality on the first moment would therefore fail. The paper uses high moments of a special kind.

- Rows of solutions that are linearly independent over $`\mathbb Q`$ are all hit with probability at most $`m^{-j}`$, since one can expose all but $`j`$ pivot entries. So the expected number of ordered independent $`j`$-tuples of solutions is at most $`B^j`$.
- Dependent tuples are handled through *exceptional* ones. These are independent rows such that a combination using at least $`s_0`$ of them is a Boolean vector. A Littlewood–Offord/Sperner bound makes them exponentially rare. In each column outside the pivots, a fixed combination with at least $`s_0`$ nonzero coefficients lands in $`\{0,1\}`$ with probability $`O(s_0^{-1/2})`$. There are at least $`n/2`$ such columns, independent of one another, which gives a factor $`2^{-Cn}`$.
- Suppose $`Z>U=n^{s_0+5}\max(1,B)`$. Sample $`l=\lfloor n/2\rfloor`$ solutions with replacement. A span that is not exceptional contains at most $`\sum_{i<s_0}\binom li2^i\le n^{s_0}`$-ish Boolean rows. So a new sample falls into the current span with probability at most about $`n^{-5}`$. With probability at least $`1/2`$ one obtains $`l`$ independent rows or an exceptional prefix.
- Comparing with the expectations gives $`\Pr[Z>U]\le2(B/U)^l+2^{1-Cn}\sum_j(B/U)^j`$. This is small enough to survive the union bound.

I followed the logic of this argument but did not re-derive every factor in the final display.

## Step 2: the lower bound by an exchange argument (4)

This is the cleanest piece of the counting and is worth seeing in full (page 6). Let $`z_1,\dots,z_N\in[0,1]`$, $`\sigma(S)=\sum_{i\in S}z_i`$ and $`R=\max z_i-\min z_i`$. Suppose the extreme values of $`\sigma`$ over $`j`$-sets lie on either side of $`\tau`$ with margin $`cN`$. The claim is that for some $`\|\theta\|=O_c(1)`$,
```math
\log\#\{S:|S|=j,\ |\sigma(S)-\tau|\le R/2\}\ \ge\ \sum_i f_\theta(z_i)-\theta\cdot(j,\tau)-O_c(\log N).
```

*Tilt to the median.* Give each $`j`$-set weight proportional to $`2^{\beta(\sigma(S)-\tau)}`$. The quantity $`\Pr[\sigma(S)\ge\tau]`$ is continuous and monotone in $`\beta`$. Because of the margin, it is near $`0`$ and near $`1`$ at $`\beta=\mp2/c`$. So some $`|\beta|\le2/c`$ makes it exactly $`1/2`$.

*Interpolate by single exchanges.* Draw $`S,T`$ independently from this law. Order $`S\setminus T`$ and $`T\setminus S`$ randomly and concatenate. Slide a window of half the length across, always adjoining $`S\cap T`$. This gives a path of $`j`$-sets from $`S`$ to $`T`$ in which consecutive sets differ by one swap. By exchangeability, each set on the path has the same marginal law.

With probability $`1/2`$ exactly one endpoint has $`\sigma\ge\tau`$. Each swap changes $`\sigma`$ by at most $`R`$, so the path then visits a set within $`R/2`$ of $`\tau`$. A union bound over the at most $`N+1`$ positions gives
```math
\Pr[|\sigma(S)-\tau|\le R/2]\ge\frac{1}{2N+2}.
```

*Convert probability to count.* The weights inside the event are bounded. The normalizer is $`2^{-\beta\tau}e_j`$, where $`e_j`$ is the $`j`$-th elementary symmetric function of the numbers $`2^{\beta z_i}`$. The coefficients $`e_h`$ are log-concave by Newton's inequalities. Hence with $`u=e_{j-1}/e_j`$ the term $`e_ju^j`$ is the largest in
```math
\prod_i(1+u2^{\beta z_i})=2^{\sum_i f_\theta(z_i)},\qquad \theta=(\log u,\beta).
```
Therefore $`2^{-\beta\tau}e_j\ge2^{\sum_if_\theta(z_i)-\theta\cdot(j,\tau)}/(N+1)`$. The ratio $`e_j/e_{j-1}`$ is within a factor $`2^{|\beta|}`$ of $`(N-j+1)/j`$, so $`\theta`$ is bounded.

In the proof of Theorem 2 this is applied to the hidden entries, with $`j=k-P-d`$ and $`\tau=t/M-(P+d)/2`$. Removing the $`2P+dq`$ visible and pair entries and shifting the target change the objective at a bounded $`\theta`$ by $`O(P+dq)`$. The infimum $`H_a(y)`$ is at most the objective at that $`\theta`$. Together these give at least $`2^{H_a(y)-O(\log n+dq)}`$ hidden subsets of the right size, with sum near $`\tau`$. They lie in polynomially many "types" (size and sum of bin labels), so one type contains that many.

The margin condition holds uniformly on compact $`\mathcal K\subset\operatorname{int}\mathcal R`$: the extreme $`j`$-sums are sums of order statistics, which concentrate by Hoeffding's inequality.

## Step 3: a design inside a random group (Lemma 6)

**Parameters (page 4).** For circuit bounds take
```math
q=\lfloor2^{\lambda/2}\rfloor,\qquad d=2r\approx c_0\min\{\log M/\lambda,\ \lambda/\sqrt{\log\lambda}\},
```
with for example $`\lambda=\delta\log n`$. Then $`dq=o(n)`$ and $`n^{\omega(1)}\le q^r\le\sqrt M`$. Reserve $`d`$ visible blocks of $`q`$ entries and $`P=\lceil C_0\log n\rceil`$ pairs; the remaining $`N`$ entries are hidden. Condition only on the hidden bin labels. Split each type, in lexicographic order, into groups of $`B=\lceil M/q^r\rceil`$ hidden subsets. For pure counting, set $`d=r=0`$ and $`q=1`$.

> **Lemma 6 (page 5).** With failure probability $`O(n^{-4})`$, in every type at least half the full groups have the following property. For every integer $`t`$ with $`|t/M-u-(P+d)/2|\le1`$, one can fix one entry of each pair so that the set of visible words admitting a completion within the group to sum $`t`$ is nonempty and satisfies the hypotheses of Lemma 4 (when $`d>0`$).

*Second moment ("Two ranks").* A configuration is a visible word together with a hidden subset from the group. There are $`Q=q^dB\asymp Mq^r`$ configurations, with sums in a range of length $`O(dM)`$. Let $`N_s`$ count configurations with sum $`s`$. Let $`Y_s`$ be the average over $`r`$-sets $`I`$ of the number of ordered pairs of configurations with sum $`s`$ that agree on $`I`$.

There are $`QBq^r`$ pairs agreeing on $`I`$. Such a pair has equal sums with probability:

- at most $`1/M`$ if the visible words differ;
- at most $`1/m`$ if the words agree but the hidden subsets differ, which happens for a $`1/q^r`$ fraction of agreeing pairs;
- $`1`$ if the configurations are identical, a $`1/(Bq^r)`$ fraction.

So $`\mathbb E\sum_sY_s\lesssim Q(1+n/q^r)`$. The paper uses an $`\ell`$-th moment with $`\ell=\lceil\sqrt{\log n}\rceil`$, tracking ranks of difference vectors as in Lemma 3, and Markov's inequality. This gives $`\sum_sY_s\le TQ`$ with failure $`O(n^{-12})`$, where $`\log T=O(\sqrt{\log n})`$.

*Good sums.* Discard sums with $`Y_s>4TN_s`$ or $`N_s<q^r/T`$; this loses at most a third or so of the configurations. Let $`C_s`$ be the set of visible words with a completion to sum $`s`$. For the remaining sums, Cauchy–Schwarz twice gives
```math
\frac{N_s}{4T}\le|C_s|\le4Tq^r,\qquad P_I(C_s)\le2^dY_s .
```
These combine to the Lemma 4 hypotheses with $`L=O(2^dT^4)`$, so $`\log L=d+O(\sqrt{\log n})`$. This is what the parameter choice was arranged to accommodate. The set $`G`$ of good sums has size $`\Omega(M/T)`$.

*Filling an interval.* A good sum is not yet a good target, since $`G`$ is only a positive-density set. Each pair $`\{b,b'\}`$ lets one add either $`0`$ or a random shift $`\pm A`$, with $`A=|b-b'|`$ spread over $`[0,M/2]`$ with density between $`1/M`$ and $`2/M`$. The process has several phases.

1. Replace $`G`$ by $`G\cup(G+A)`$ repeatedly. Until $`G`$ has density $`c`$ in some interval of length $`M/4`$, each step grows $`G`$ by a factor $`3/2`$ with probability at least $`1/2`$. Since $`T`$ is polynomial, $`O(\log n)`$ steps suffice.
2. More pairs leave a hole fraction $`\le p^4`$, with $`p=n^{-12}`$, in an interval $`J`$.
3. Squaring rounds use one positive and one negative shift and reduce the hole fraction $`\beta`$ to $`\beta^2/p^2`$. A hole survives only if its predecessor is also a hole. Because $`M\le4^n`$, about $`\log n`$ rounds remove all holes.
4. A constant number of shifts extends $`J`$ to $`M`$ consecutive integers. The remaining pairs, switched one at a time from their minima to their maxima, slide this window over the whole target range.

This is related to the covering argument for random subset sum [5]. I checked the logic of each phase but not every constant.

**Extracting the array (page 6).** Fix a good group, a target and its pair choices; this fixes the total cardinality $`k`$.

- Restrict $`F_{k,t}`$ to the pair choices by setting variables.
- A lex interval of the Boolean cube within a type is a disjoint union of at most $`2N+1`$ subcubes, given by prefixes. Enforce each prefix by fixing bits and add up the results.
- Substitute $`\xi_izw^{b_i}`$ on hidden variable $`i`$, where $`b_i`$ is its label, and extract the powers of $`z`$ and $`w`$ fixing the type. Both marker degrees are polynomial.
- The coefficient of a visible word is $`\sum c_S\prod\xi_i`$ over its completions. Distinct completions give distinct monomials in the $`\xi_i`$, so for generic $`\xi\in\overline{\mathbb F}`$ every word in $`C_s`$ gets a nonzero coefficient.

The array therefore has support exactly $`C_s`$, and Lemma 4 gives $`\log(s+n)=\Omega(\lambda\sqrt d)`$.

## Step 4: assembling Theorems 2 and 1

**Theorem 2** (pages 2, 7). On compact $`\mathcal K\subset\operatorname{int}\mathcal R`$, with probability $`1-O(n^{-4})`$,
```math
\log(1+Z_{k,t})=(H_a(y)-\log M)_++O_{\mathcal K}(\log n).
```
The upper bound is Lemma 3. The cap $`A`$ is harmless on $`\mathcal K`$, by a convexity argument on page 2.

For the lower bound, the chosen type has at least $`2^{H_a-O(\log n+dq)}`$ members, hence many full groups. At least half the groups are good by Lemma 6. With $`d=0`$, each good group yields a distinct solution, which gives the lower bound once $`H_a-\log M\ge C(\log n+dq)`$. Below that cutoff the bound is trivial.

Global convergence uses $`\mathcal K=\{\mathcal H\ge\gamma\}`$ together with Lemma 3 outside it. This set is a compact subset of the interior because $`\mathcal H`$ is continuous and vanishes on $`\partial\mathcal R`$. That is where the continuity argument of Section 2 is used.

**Theorem 1** (page 7). These are the steps.

- If $`Z_{k,t}\ge2^{\varepsilon n}`$, global convergence puts $`y`$ in $`\{\mathcal H\ge\varepsilon/2\}`$.
- On that set, (2) gives $`H_a-\log M\ge\varepsilon n-O(\log n)`$, far above the cutoff $`C(\log n+dq)`$.
- Lemma 6 and the extraction then give the array, and Lemma 4 applies with $`d=\Theta(D)`$.

For the $`2^{n^\delta}`$ and $`2^{2^\lambda}`$ thresholds when $`\log M\ge cn`$, first observe that outside $`\{\mathcal H\ge c/2\}`$ Lemma 3 bounds every count by a polynomial. So any layer above the threshold lies in this compact set, and the argument goes through with general $`\lambda`$. It needs $`\log n+dq=o(2^\lambda)`$, so that the layer clears the cutoff. It also needs $`\lambda\sqrt d\asymp\lambda^{3/2}/(\log\lambda)^{1/4}\gg\log n`$, so that the bound on $`\log(s+n)`$ says something about $`s`$. This second requirement is exactly the odd-looking condition $`(\log n)^{2/3}(\log\log n)^{1/6}=o(\lambda)`$.

For $`F_t`$, pick a homogeneous component with at least $`Z_t/(n+1)`$ terms. For the knapsack polynomial, substitute $`z^{-a_i}X_i`$ and multiply by $`z^t`$. The result is a polynomial in $`z`$ whose value at $`z=0`$ is $`F_t`$, and each fixed nonzero $`z`$ is a free rescaling of the inputs. So $`F_t`$ is in the closure at a cost of one extra gate.

**Divisions (page 1).** For exact rational circuits the paper sketches a reduction. Translate to a point where all denominators are invertible, expand each gate through degree $`n`$, and invert denominators by power series. I did not check this beyond the sketch.

## The partition application, briefly (Section 6)

Corollary 7 applies Theorem 2 to the constrained partition problem of Borgs, Chayes, Mertens and Pittel. A $`k`$-subset with $`k=(1+b_n)n/2`$ is sought with discrepancy $`|2a(S)-T|\le1`$. With $`W=H_a(k/n,T/(2nM))`$ and $`D_*=\log M-W`$, it claims
```math
\log(1+Z_*)=(-D_*)_++O(\log n),\qquad \log(1+\Delta)=(D_*)_++O(\log n).
```
Consequences claimed:

- a sharp threshold at $`\alpha=\kappa(b)`$;
- uniqueness of the optimum up to complementation above the threshold, via one- and two-pivot anticoncentration;
- a Gaussian window for $`b>0`$, from a central limit theorem for $`W`$.

A coupling across ranges $`m\le M`$ gives the bound on $`\Delta`$ from above. A final paragraph treats vertices of the linear-programming relaxation. I have summarized this section only.

## Notes for careful readers

- **Lemma 4 is imported, and its strength is unusual (pages 3–4).** Every circuit lower bound in the paper reduces to Lemma 4. Its proof consists of citations to [10] (Zhu–Ren) for the transfer lemma, the price upper bound for sums of balanced low-rank terms, the support-entropy inequality and the Gaussian constant. The notion of Euclidean tensor price itself is attributed to [6], in Section 1. I could not examine these sources. Combined with Corollary 5 and Valiant's criterion, the claim would place an explicit VNP family outside $`\overline{\mathrm{VP}}`$ over every field, though the paper does not say so. Readers should treat the circuit results as conditional on [10].
- **The price model is my reconstruction (page 4).** The paper never defines the Euclidean price. The picture of legs at $`e_i`$, edge cost equal to length times log-dimension, and centroid placement is inferred from the arithmetic of the proof. The arithmetic itself checks out: the centroid distances, $`\sqrt{a(a-1)}\le a-\tfrac12`$, and $`\sqrt{1/a+1/(d-a)}\le3/\sqrt d`$ for $`d/3<a\le2d/3`$.
- **Rank $`s`$ versus $`\mathrm{poly}(s)`$ (page 3).** The decomposition is stated with rank at most $`s`$ per cut and at most $`2^d`$ summands. Standard balanced decompositions of size-$`s`$ circuits give rank $`\mathrm{poly}(s)`$. That would change only the constant in $`\log s=\Omega(w\sqrt d)`$, so it is harmless either way.
- **The constant $`d-\pi/4`$ (page 4).** This is cited. I supplied a heuristic derivation from the fluctuation of the sample median and checked $`d=2`$ and $`d=4`$ numerically; I did not prove it.
- **The array ignores other monomials (pages 3, 6).** I read "circuit coefficient arrays" as the one-variable-per-block coefficients of an arbitrary circuit output, which is how the paper defines the array. Under this reading no per-block markers are needed. Imposing $`d`$ per-block markers by interpolation would cost a factor $`2^d`$, which is still acceptable here.
- **Supplied arguments in Lemma 3 (page 3).** The facts that a non-exceptional span of $`i`$ rows contains at most $`2^i`$ Boolean vectors per subset of rows, and that $`Z>U`$ makes repeated samples unlikely, are my expansions. I did not re-derive the final probability display $`2(B/U)^l+2^{1-Cn}\sum_j(B/U)^j`$ factor by factor.
- **Interval filling in Lemma 6 (page 6).** The phases are plausible and the hole-squaring recursion $`\beta\mapsto\beta^2/p^2`$ from $`p^4`$ does reach below $`1/M`$ when $`M\le4^n`$. I did not verify that the final bracketing by $`2MH/5`$ and $`3MH/5`$ covers exactly the window $`|t/M-u-(P+d)/2|\le1`$ with the stated constant $`H\ge5(P_0+d)+20`$.
- **A conservative count in Theorem 2's proof (page 7).** The number of full groups is about $`2^{H_a-O(\cdot)}q^r/M`$, which exceeds the stated $`2^{H_a-\log M-O(\cdot)}`$ by a factor $`q^r`$. This is harmless.
- **Checked in Corollary 5.** I verified the parity claim ($`N\equiv r\pmod 2`$, so $`h`$ is even), that the shifts of the two copies balance, distinctness modulo $`N+1`$, and the MDS property giving $`L=1`$. I found no slip there.
- **Section 6 was not checked in detail.** In particular, the Hessian lower bound and central limit step for $`W`$, and the linear-programming vertex count on page 9, are summarized only.
