<!-- {"key": "arxiv-2612.31314", "title": "An exact solution to the three-dimensional Ising model: the arithmetic construction", "authors": "Jinzheng Li, Yuqi Li, Yidi Qi, Hao-Yu Sun", "summary": "The paper proves that the free energy of the three-dimensional Ising ferromagnet, at every positive temperature and every real magnetic field, is the sum of an explicit series whose coefficients are integer polynomials, each computable from a finite lattice, with error at most $`1/\\sqrt N`$ after $`N`$ terms. The main idea is that the coefficients are moments of numbers in $`[0,1]`$ coming from the zeros of the partition function, and that the bound \"magnetization is at most one\", applied at a different field for each order, makes these moments decay fast enough to sum.", "paper_url": "https://arxiv.org/abs/2612.31314v1", "date": "2026-12-30", "model": "claude-opus-5-6"} -->
# An exact solution to the three-dimensional Ising model: the arithmetic construction

Jinzheng Li, Yuqi Li, Yidi Qi, Hao-Yu Sun

*An AI-written explainer of [the paper](https://arxiv.org/abs/2612.31314v1). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Put a spin $`\sigma_i=\pm1`$ on each site of a cubic grid that wraps around, with side $`L`$ and $`V=L^3`$ sites. Neighbouring spins prefer to agree, with strength $`K=J/(k_BT)`$, where $`J>0`$ is the coupling energy and $`T`$ the temperature. A magnetic field of reduced strength $`h`$ pushes all spins towards $`+1`$. The partition function is

```math
Z_V(K,h)=\sum_{\sigma}\exp\Big(K\sum_{\{i,j\}\ \text{adjacent}}\sigma_i\sigma_j+h\sum_i\sigma_i\Big).
```

The *pressure* is $`\psi_V=\frac1V\log Z_V`$, and its limit as $`L\to\infty`$ is $`\psi_{3D}`$. The free energy per spin is $`-k_BT\,\psi_{3D}`$. Its derivatives give magnetization, energy and specific heat, so $`\psi_{3D}`$ is the quantity one wants.

Write $`y=e^{-4K}`$, so $`0<y\le 1`$. Low temperature is $`y`$ near 0, and $`y=1`$ means no interaction. The claimed formula is

```math
\psi_{3D}(y,h)=\log(2\cosh h)+3K-\sum_{n\ge1}\frac{\mathrm{Pal}_n(y)}{n}\left(\frac{1-y}{4\cosh^2h}\right)^n .
```

> **Theorem 6.1 (with Theorems 4.4 and 5.3).** Each $`\mathrm{Pal}_n`$ is a polynomial in $`y`$ with integer coefficients and degree at most $`2n`$, determined by a finite computation on any periodic cube of side $`L>2n`$. The series converges absolutely and uniformly for all $`0<y\le1`$ and real $`h`$. If $`\psi^{[N]}`$ is the formula cut off after $`N`$ terms, then $`0\le\psi^{[N]}-\psi_{3D}\le \mathrm{sech}^{2N+2}(h)/\sqrt N`$.

The words "exact solution" have a specific meaning here (page 1): a convergent series in which every coefficient has a finite formula. It is not a closed form like Onsager's integral for the two-dimensional model. The theorem also makes no claim about how fast the coefficients can be computed.

## What it could be used for

The Ising model describes systems whose local state is a choice between two options: magnets with one preferred axis, alloys in which two kinds of atom compete for sites, and fluids near the liquid–gas critical point. (That is standard background, not a claim of the paper.) The paper discusses no particular material or device. Systems whose order is not a two-way choice, superconductors among them, need other models.

Within that scope, the theorem offers three things.

- **Certified values.** Simulation gives statistical error bars, while here the truncated formula is a proven upper bound on the pressure with a proven maximum error. This could serve as a benchmark for simulation codes and approximation algorithms.
- **Different couplings along different axes.** Appendix E proves the analogous series, with a $`1/\sqrt N`$ error bound, when the three lattice directions have different strengths (E.8). Real crystals are often anisotropic.
- **Bounds on the critical temperature.** Theorem 8.1 gives computable upper bounds on $`T_c`$ that converge to it.

The limits matter as much. The paper computes 34 polynomials. At zero field the guaranteed error is then $`1/\sqrt{34}\approx0.17`$, which is too coarse for practical use, and a guarantee of $`0.01`$ needs $`N=10^4`$. In a field the guarantee is far better: at $`h=1`$ and $`N=34`$ it is about $`10^{-14}`$. Below $`T_c`$ the slow zero-field rate is real and not an artefact of the proof, as explained near the end.

The headline number $`k_BT_c/J\approx4.51151873`$ (Table 2) does not come from the theorem. It comes from extrapolating the series with standard but unproved assumptions about critical behaviour (Section 8.3). It agrees with the Monte Carlo value $`4.51152326(10)`$ to one part in a million, and the Monte Carlo value is the one with a stated uncertainty.

## The obvious approach and where it breaks

Record a configuration by its set $`S`$ of minus spins. Let $`p(S)`$ be half the number of edges leaving $`S`$, and put $`t=e^{-2h}`$. Dividing by the weight of the all-plus configuration gives (2.19)–(2.21):

```math
Q_V(t,y)=\sum_{S}t^{|S|}y^{p(S)},\qquad \psi_V=3K+h+\tfrac1V\log Q_V(t,y).
```

In a strong field $`t`$ is small, so it is natural to expand $`\frac1V\log Q_V`$ in powers of $`t`$. Each coefficient settles to a fixed value once $`L`$ is large enough. The trouble is at zero field, where $`t=1`$. The complex zeros of $`Q_V`$ lie on the circle $`|t|=1`$, so $`t=1`$ is on the boundary of the disk where the series is controlled. Below $`T_c`$ the limiting pressure has a corner there. Term-by-term knowledge says nothing about the sum unless the high-order terms are bounded uniformly in $`L`$.

## The idea in one paragraph

Flipping all spins swaps $`t`$ and $`1/t`$, so re-expand in a variable that does not notice the swap, $`w=4t/(1+t)^2=\mathrm{sech}^2h`$. The coefficients then become averages of $`\lambda^n`$, where the $`\lambda`$'s are numbers in $`[0,1]`$ computed from the zeros of $`Q_V`$. All terms now have one sign, but knowing only $`\lambda\le1`$ bounds the series by $`\sum1/n`$, which diverges. The missing decay comes from physics: magnetization per spin is at most 1. At field $`h`$ this limits how many $`\lambda`$'s can crowd near 1. The $`\lambda`$'s do not depend on $`h`$, so for each $`n`$ we may pick the field that gives the best bound. The result is that the average of $`\lambda^n`$ is at most $`1/\sqrt{n+1}`$, and $`\sum n^{-3/2}`$ converges.

## Step 1: the zeros lie on the unit circle

This step turns the partition function into data on a circle. It is the Lee–Yang theorem, and the paper gives a short proof (Lemma 5.1).

Give each site its own variable $`t_i`$. With no interaction, $`Q=\prod_i(1+t_i)`$, which is nonzero whenever all $`|t_i|<1`$. Now switch on edges one at a time. Switching on edge $`\{i,j\}`$ multiplies by $`\kappa=\sqrt y`$ every term in which exactly one of $`i,j`$ is minus.

> **Lemma 5.1.** Suppose $`P=A+Ba+Cb+Dab`$ is nonzero whenever all variables lie in the open unit disk, where $`a=t_i`$, $`b=t_j`$ and $`A,B,C,D`$ depend on the other variables. Then for $`0<\kappa\le1`$, $`A+\kappa Ba+\kappa Cb+Dab`$ is also nonzero there.

*Proof.* The case $`\kappa=1`$ is trivial, so take $`\kappa<1`$. Fix the other variables. Setting $`a=b=0`$ shows $`A\ne0`$. For fixed $`|a|<1`$, $`P`$ is linear in $`b`$ with no root in $`|b|<1`$, so $`|C+Da|\le|A+Ba|`$. By continuity this holds for $`|a|\le1`$. Symmetrically $`|B+Db|\le|A+Cb|`$. In particular $`|B|\le|A|`$.

Let $`X=|A|^2-|D|^2`$ and $`Y=|B|^2-|C|^2`$. Squaring each inequality and averaging over the unit circle kills the cross terms and gives $`X+Y\ge0`$ and $`X-Y\ge0`$, so $`X\ge|Y|`$.

For $`|a|=1`$ let $`F_\kappa(a)=|A+\kappa Ba|^2-|\kappa C+Da|^2`$. Expanding shows

```math
F_\kappa(a)=\kappa F_1(a)+(1-\kappa)(X-\kappa Y)\ \ge 0 .
```

So $`|\kappa C+Da|\le|A+\kappa Ba|`$ on the circle. The denominator $`A+\kappa Ba`$ has no zero in the closed disk because $`\kappa|B|<|A|`$. By the maximum modulus principle the ratio $`(\kappa C+Da)/(A+\kappa Ba)`$ has modulus at most 1 inside as well. Multiplying it by $`b`$ with $`|b|<1`$ cannot give $`-1`$. ∎

This is where the ferromagnetic hypothesis $`J>0`$ is used: it is what makes $`\kappa\le1`$.

Hence $`Q_V(t,y)\ne0`$ for $`|t|<1`$. A set and its complement have the same boundary, so $`Q_V(t,y)=t^VQ_V(1/t,y)`$ (2.23), and there are no zeros with $`|t|>1`$ either. All $`V`$ zeros are $`r_j=e^{i\theta_j}`$, and the list of zeros is unchanged by $`r\mapsto1/r`$.

## Step 2: change to the symmetric variable

This step produces the numbers in $`[0,1]`$. Since $`Q_V`$ has constant term 1, $`Q_V=\prod_j(1-t/r_j)`$. Since the zeros are closed under inversion, also $`Q_V=\prod_j(1-tr_j)`$. Multiply the two:

```math
Q_V^2=\prod_j\big(1-t(r_j+r_j^{-1})+t^2\big)=\prod_j\big((1+t)^2-t(2+r_j+r_j^{-1})\big)=(1+t)^{2V}\prod_j(1-w\lambda_j),
```

where

```math
w=\frac{4t}{(1+t)^2}=\mathrm{sech}^2h,\qquad \lambda_j=\frac{2+r_j+r_j^{-1}}4=\cos^2\frac{\theta_j}{2}\in[0,1].
```

Let $`m_{V,n}=\frac1V\sum_j\lambda_j^n`$ be the $`n`$th moment. Take logarithms and use $`h+\log(1+t)=\log(2\cosh h)`$. For $`h\neq0`$, so that $`w<1`$, this gives (7.7):

```math
\psi_V=\log(2\cosh h)+3K-\frac12\sum_{n\ge1}\frac{m_{V,n}}{n}\,w^n .
```

Every term of the sum is nonnegative.

## Step 3: the bound that makes it converge

> **Lemma 5.2.** For every $`L\ge3`$, $`0<y\le1`$ and $`n\ge1`$, $`0\le m_{V,n}\le 1/\sqrt{n+1}`$.

*Proof.* Differentiate $`\psi_V=\log(2\cosh h)+3K+\frac1{2V}\sum_j\log(1-w\lambda_j)`$ in $`h`$, using $`dw/dh=-2w\tanh h`$. The result is the average magnetization:

```math
\partial_h\psi_V=\tanh h\cdot\frac1V\sum_j\frac1{1-w\lambda_j}.
```

An average of $`\pm1`$ spins is at most 1. For $`h>0`$ we have $`\tanh h=\sqrt{1-w}`$, so (5.15)

```math
\frac1V\sum_j\frac1{1-w\lambda_j}\le\frac1{\sqrt{1-w}}\qquad\text{for every }0<w<1 .
```

The $`\lambda_j`$ depend on temperature and volume but not on $`h`$, so we may choose $`w`$ freely for each $`n`$. Take $`w_n=n/(n+1)`$. The function $`\lambda^n(1-w_n\lambda)`$ has derivative $`n\lambda^{n-1}(1-\lambda)\ge0`$ on $`[0,1]`$, so its maximum is its value at $`\lambda=1`$, which is $`1/(n+1)`$. Therefore

```math
\lambda^n\le\frac{1}{(n+1)(1-w_n\lambda)} .
```

Averaging over the $`\lambda_j`$ and applying the previous bound gives $`m_{V,n}\le\frac{1}{n+1}\cdot\frac1{\sqrt{1-w_n}}=\frac{1}{\sqrt{n+1}}`$. ∎

The bound does not depend on temperature. That is why the critical point needs no separate treatment.

Two consequences follow. The series in Step 2 is dominated by $`\frac12\sum n^{-3/2}`$, so it converges uniformly up to $`w=1`$. By continuity in $`h`$ the formula then holds at zero field too. And the tail after $`N`$ terms satisfies

```math
0\le\frac12\sum_{n>N}\frac{m_{V,n}}nw^n\le\frac{w^{N+1}}2\sum_{n>N}n^{-3/2}\le\frac{w^{N+1}}2\int_N^\infty s^{-3/2}ds=\frac{w^{N+1}}{\sqrt N}.
```

## Step 4: each coefficient stops depending on the volume

This step lets $`L\to\infty`$. Expanding $`\lambda_j^n=4^{-n}r_j^{-n}(1+r_j)^{2n}`$ with the binomial theorem and averaging gives

```math
m_{V,n}=\frac1{4^n}\left[\binom{2n}{n}+2\sum_{m=1}^n\binom{2n}{n+m}G_m\right],\qquad G_m=\frac1V\sum_jr_j^m .
```

So it is enough to understand $`G_m`$. From $`Q_V=\prod_j(1-t/r_j)`$, it is minus the coefficient of $`t^m`$ in $`\frac1V\,tQ_V'/Q_V`$. That expression is the average fraction of minus spins, and by translation symmetry it is the probability that one fixed site $`o`$ is minus.

> **Lemma 3.3.** For $`L>2m`$, $`G_m(y)`$ does not depend on $`L`$.

*Proof.* Let $`R_v`$ be the total weight of configurations with $`v`$ minus divided by the total weight with $`v`$ plus. The probability at $`o`$ is $`R_o/(1+R_o)`$. A minus spin alone has weight $`\omega=ty^3`$, and each adjacent pair of minus spins gains a factor $`q=1/y`$.

Making $`v`$ minus therefore contributes $`\omega_v`$ and multiplies the weight of each neighbour by $`q`$. Delete $`v`$ and apply these changes one neighbour at a time. Multiplying the weight of $`w_i`$ by $`q`$ changes the partition function of the remaining graph by the factor $`(1+qR_{w_i})/(1+R_{w_i})`$. This gives the recursion (3.28):

```math
R_v=\omega_v\prod_{i}\frac{1+qR^{(i)}_{w_i}}{1+R^{(i)}_{w_i}} .
```

Here $`R^{(i)}_{w_i}`$ is computed on the graph without $`v`$, with the earlier neighbours already adjusted. Every weight carries a factor $`t`$, so each step away from $`v`$ costs one power of $`t`$. By induction, $`R_o`$ up to order $`t^m`$ depends only on sites within distance $`m-1`$ of $`o`$. When $`L>2m`$ that ball does not wrap around the torus, so it looks the same for every such $`L`$. ∎

**Example, $`m=2`$.** There are $`3V`$ adjacent pairs with weight $`y^5`$ and $`V(V-7)/2`$ non-adjacent pairs with weight $`y^6`$. The coefficient of $`t^2`$ in $`\log Q_V`$ is $`3Vy^5+\frac{V(V-7)}2y^6-\frac12(Vy^3)^2=V(3y^5-\frac72y^6)`$. The $`V^2`$ terms cancel, and $`G_2=7y^6-6y^5`$, matching (A.20).

The same formula shows that $`G_m`$ is an integer polynomial of degree at most $`3m`$ (Proposition 3.4). The probability at $`o`$ is a ratio of two polynomials with integer coefficients whose denominator has constant term 1, so its power series in $`t`$ has integer coefficients.

## Step 5: assemble the convergence proof

Let $`m_n`$ be the stable value of $`m_{V,n}`$ for $`L>2n`$, and let $`\psi^{[N]}`$ be the formula of Step 2 with $`m_n`$ in place of $`m_{V,n}`$, cut off after $`N`$ terms. For $`L>2N`$ the first $`N`$ terms for the finite cube are exactly those of $`\psi^{[N]}`$, so Step 3 gives

```math
0\le\psi^{[N]}(y,h)-\psi_V(y,h)\le\frac{w^{N+1}}{\sqrt N}\qquad\text{for every }L>2N .
```

Let $`L\to\infty`$ with $`N`$ fixed. The same bound holds for $`\psi_{3D}`$, and letting $`N\to\infty`$ gives the series. The order of limits is safe because the bound never mentions $`L`$.

## Step 6: why the coefficients are integer polynomials

It remains to show that $`m_n=2\left(\frac{1-y}4\right)^n\mathrm{Pal}_n(y)`$ with $`\mathrm{Pal}_n`$ an integer polynomial. By Step 4, $`\frac{4^n}2m_n`$ equals

```math
C_n(y)=\frac12\binom{2n}n+\sum_{m=1}^n\binom{2n}{n+m}G_m(y),
```

which is an integer polynomial of degree at most $`3n`$. What must be shown is that $`(1-y)^n`$ divides it (Theorem 4.4). The paper credits this divisibility, for lattices of even coordination number, to Bessis, Drouffe and Moussa, and gives its own proof.

At $`y=1`$ the spins are independent, each minus with probability $`p=t/(1+t)`$. Hence $`Q_V/(1+t)^V`$ is the expected value of $`y^{p(S)}`$ over independent spins. Its $`r`$th $`y`$-derivative at $`y=1`$ is the expectation of a degree-$`r`$ polynomial in $`p(S)`$. Since $`p(S)`$ is a sum of terms involving at most two spins each, that expectation is a polynomial in $`p`$ of degree at most $`2r`$. Spin flip symmetry says it is unchanged under $`p\mapsto1-p`$, so it is a polynomial of degree at most $`r`$ in $`s=p(1-p)=w/4`$.

So a factor $`(y-1)^r`$ comes with at most $`s^r`$, and taking the logarithm preserves this. The coefficient of $`s^n`$ in $`\log\big(Q_V/(1+t)^V\big)`$ therefore vanishes to order at least $`n`$ at $`y=1`$. For $`L>2n`$ that coefficient is $`-\frac Vn C_n(y)`$, so $`(1-y)^n`$ divides $`C_n`$. The leading coefficient of $`(1-y)^n`$ is $`\pm1`$, so the quotient has integer coefficients, and its degree is at most $`3n-n=2n`$. ∎

**Example.** $`C_1=1+G_1=1-y^3`$, so $`\mathrm{Pal}_1=1+y+y^2`$. Likewise $`C_2=3+4G_1+G_2=3-4y^3-6y^5+7y^6=(1-y)^2(3+6y+9y^2+8y^3+7y^4)`$.

## Where the Galois theory enters

The proof above does not need differential Galois theory. The paper uses that language to write each integer coefficient as a finite formula, and the mechanism is averaging over roots of unity:

- averaging over seven phases per site forces six independent edge labels to agree with the spin at that site, which rebuilds $`Q_V`$ from local factors (Theorem 3.1);
- multiplying $`Q_V`$ over the rotations of $`t`$ by $`m`$th roots of unity isolates $`G_m`$ (Theorem 3.2);
- averaging $`\mathrm{Pal}_n`$ over $`(2n+1)`$th roots of unity isolates one coefficient (Theorem 4.5), as in a discrete Fourier transform.

Finite does not mean cheap. Written out, the seven-phase formula (3.14) has $`7^V`$ terms with $`V>(2n)^3`$, more than the $`2^V`$ terms of the original sum. For actual calculation the paper combines small boxes with $`a+b+c\le N+2`$ (Theorem A.3).

## What else follows

I summarize these results rather than prove them.

**Uniqueness (Theorem 6.2).** Any correct formula for the pressure as a function of field and temperature yields the same polynomials, because at fixed $`0<y<1`$ they are Taylor coefficients at $`t=0`$ in a legitimate local coordinate.

**Magnetization (Corollary 7.2).** Let $`m_{sp}`$ be the spontaneous magnetization, meaning what survives as $`h`$ decreases to 0. Then $`\sqrt{\pi n}\,m_n\to m_{sp}`$, and the zero-field truncation error behaves like $`m_{sp}/\sqrt{\pi N}`$. This uses a cited Tauberian theorem. It shows that below $`T_c`$ the $`1/\sqrt N`$ rate cannot be improved for the plain truncation.

**Critical temperature (Theorem 8.1).** Let $`X_N=1+\sum_{n\le N}m_n`$. An argument in the style of Step 3 gives $`m_{sp}\le X_N/\sqrt{N+1}`$. A cited sharpness theorem gives $`m_{sp}\ge\sqrt{1-(K_c/K)^2}`$ for $`K>K_c`$. Let $`K_N`$ be the smallest $`K`$ at which $`X_N=(N+1)^{1/4}`$. Comparing the two bounds yields $`K_N\sqrt{1-(N+1)^{-1/2}}\le K_c`$, which is an upper bound on $`T_c`$. Convergence to $`T_c`$ also uses a cited analyticity result above $`T_c`$.

**No Onsager-style integral (Theorem 6.8).** At all but countably many temperatures, the pressure as a function of the field satisfies no algebraic differential equation. This rules out a broad class of logarithmic integral formulas. The zero-field case with equal couplings is left open.

## Notes for careful readers

**Arguments I supplied or rearranged**

- Steps 2 and 3 work directly with the zeros, as in Section 7.1 and (7.7). The paper's main line (Sections 5.2–5.3) obtains the same moments from a positivity argument and a limiting measure, and obtains the squared product identity through norms in a finite algebra (Theorem 4.2). The pairing computation in Step 2 is my shortcut for that identity.
- Step 6 phrases the proof of Theorem 4.4 as an expectation over independent spins. The paper uses the operators $`\theta_i=t_i\partial_{t_i}`$ in (4.36)–(4.39). The content is the same.

**What I did not verify**

- The formalization in Lean 4 (page 6) is reported by the authors. I did not inspect the repository, so nothing here relies on it.
- The numerical results (Section 8.3, Appendix D) depend on a computational archive and code (refs. [105], [107], [108]) that I have not seen. The paper says these estimates are outside the formalization.
- Results cited from the literature were taken as stated, notably the sharpness bound and the analyticity above $`T_c`$ used in Section 8.1. The main theorem as presented here does not use them.
- The layer equation, the density equation, the transcendence results and Appendices B–G are described or omitted, not checked here as complete proofs.

**Points where the wording could mislead**

- The abstract lists the specific-heat exponent among the "exact expressions" without qualification. The derivation (Section 8.2) assumes that the specific heat diverges as a power law (8.10). The introduction and conclusion state this condition. Adding it to the abstract would fix the mismatch.
- Table 2 gives no uncertainty for the order-34 estimate of $`T_c`$. Its distance from the Monte Carlo value is about $`4.5\times10^{-6}`$, roughly 45 times the Monte Carlo uncertainty quoted beside it. The two agree to one part per million but not within that error bar.

I found no error in the steps presented in full above. This is a reader's account, not a certification of the whole paper.
