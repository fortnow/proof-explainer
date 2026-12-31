<!-- {"key": "arxiv-2404.10839", "title": "Constant-Depth Arithmetic Circuits for Linear Algebra Problems", "authors": "Robert Andrews, Avi Wigderson", "summary": "The greatest common divisor of two univariate polynomials, given by their coefficients, can be computed by arithmetic circuits of constant depth and polynomial size that may also test field elements for zero. The main idea is that constant-depth circuits can convert between coefficients of a polynomial and power sums of its roots, which allows roots to be filtered by where they vanish, and with what multiplicity, without ever being computed.", "paper_url": "https://arxiv.org/abs/2404.10839v2", "date": "2026-12-31", "model": "claude-opus-5-6"} -->
# Constant-Depth Arithmetic Circuits for Linear Algebra Problems

Robert Andrews, Avi Wigderson

*An AI-written explainer of [the paper](https://arxiv.org/abs/2404.10839v2). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

An arithmetic circuit computes with field elements using gates for $`+`$, $`\times`$ and $`\div`$. Here gates may have any number of inputs. A problem is in $`\mathsf{AC}^0_{\mathbb F}`$ if it has such circuits of polynomial size and constant depth. This is a model of parallel computation in constantly many rounds.

The GCD needs one more ingredient. Since $`\gcd(x-\alpha,x-\beta)`$ is $`x-\alpha`$ when $`\alpha=\beta`$ and $`1`$ otherwise, it is not a rational function of $`\alpha,\beta`$, so no circuit with only the gates above can compute it. The paper therefore adds a gate $`\mathsf{select}(y_1,\dots,y_m)`$, which outputs the first nonzero $`y_i`$, or $`0`$ if all are zero (Definition 2.3). Circuits with this gate compute a function "piecewise". No division by zero may occur on any input.

> **Theorem 8.1.** Let $`\mathbb F`$ be a field of characteristic zero or characteristic greater than $`2d`$. Given the coefficients of two monic polynomials $`f,g\in\mathbb F[x]`$ of degree at most $`d`$, the coefficients of $`\gcd(f,g)`$ can be computed piecewise in $`\mathsf{AC}^0_{\mathbb F}`$.

Previously, the best known arithmetic formulas for the GCD had super-polynomial size, whatever their depth (page 1). A constant-depth circuit of polynomial size unfolds into a polynomial-size formula, so the theorem improves this too.

This explainer proves Theorem 8.1. The paper's other results are summarized near the end.

## Why the obvious approaches fail

Euclid's algorithm is a chain of up to about $`d`$ remainder steps, each depending on the last, so parallelizing it directly gives large depth.

The classical parallel route turns the GCD into linear algebra and computes determinants. That gives depth $`O(\log^2 n)`$, and using a general determinant algorithm as a black box cannot give constant depth: by a theorem the paper cites ([LST21], extended to all fields by [For24]), the general determinant has no constant-depth circuits of polynomial size. This does not rule out constant depth for the structured determinants that arise here. The resultant, for example, is the determinant of the Sylvester matrix and turns out to be in $`\mathsf{AC}^0_{\mathbb F}`$ (see Step 2).

If we knew the roots of $`f`$ and $`g`$, the GCD would be easy, because we could compare the two lists. But we are given only coefficients, and the roots may not even lie in $`\mathbb F`$.

## The idea

The coefficients of $`f`$ are, up to sign, the elementary symmetric polynomials of its roots. Constant-depth circuits can convert these to power sums of the roots, and back. Power sums are flexible: from them we get $`\sum_i G(\alpha_i)`$ for any polynomial $`G`$, summed over the roots $`\alpha_i`$ of $`f`$. Converting back gives every elementary symmetric polynomial of the values $`G(\alpha_1),\dots,G(\alpha_n)`$.

Now take $`G(x)=(y-x)\,g(x)`$, with $`y`$ a new variable. The value at a root $`\alpha_i`$ is zero exactly when $`\alpha_i`$ is also a root of $`g`$. The product of the *nonzero* values is, up to a scalar, the part of $`f`$ whose roots are not shared with $`g`$. That product is the last nonzero elementary symmetric polynomial of the values, so a zero test finds it. Dividing it out of $`f`$ leaves the shared part. Multiplicities are handled by the same filter, applied to derivatives.

## Conventions and two basic tools

Roots live in the algebraic closure $`\overline{\mathbb F}`$ and appear only in the analysis. Write

```math
e_k(\lambda_1,\dots,\lambda_n)=\sum_{|S|=k}\prod_{i\in S}\lambda_i,\qquad p_k(\lambda_1,\dots,\lambda_n)=\sum_{i}\lambda_i^k ,
```

with $`e_0=1`$ and $`p_0=n`$. If $`f=\prod_{i=1}^n(x-\alpha_i)`$, the coefficient of $`x^{n-k}`$ in $`f`$ is $`(-1)^k e_k(\alpha)`$.

**Interpolation (Lemma 2.7).** If a circuit computes a polynomial in $`y`$ of degree at most $`D`$, its coefficients in $`y`$ are fixed linear combinations of its values at $`D+1`$ distinct points. We can evaluate at all points in parallel and add one layer of sums. For example, the coefficients of a product of many polynomials are obtained by multiplying their values pointwise and then interpolating. If $`\mathbb F`$ has too few elements, the constants come from an extension field.

**Case distinctions.** The quantity $`c/\mathsf{select}(c,1)`$ equals $`1`$ if $`c\neq0`$ and $`0`$ if $`c=0`$, and it never divides by zero. With such indicators, a constant-depth circuit can compute the answer for each of polynomially many cases in parallel, multiply each by the indicator of its case, and add. In a branch whose case does not hold, we replace any denominator $`c`$ by $`\mathsf{select}(c,1)`$.

We use this in two ways. We can pick the first nonzero *vector* from a list of vectors. We can also handle polynomials whose degree depends on the input, by branching on the degree. The paper leaves this bookkeeping implicit; see the notes.

## Step 1: between coefficients and power sums

*Purpose: this is the engine that everything else runs on.*

> **Lemma 3.4.** From the coefficients of a monic $`f`$ of degree $`n`$, the power sums $`p_0(\alpha),\dots,p_D(\alpha)`$ of its roots can be computed in $`\mathsf{AC}^0_{\mathbb F}`$, for any polynomially bounded $`D`$.

Newton's identities give $`p_k`$ from $`p_1,\dots,p_{k-1}`$, one after another, which is too deep. A generating function gives them all at once. Let $`\mathrm{rev}(f)(t)=t^nf(1/t)=\prod_i(1-\alpha_it)`$ be $`f`$ with its coefficients reversed. Substituting $`x=1/t`$ in $`f'(x)/f(x)=\sum_i 1/(x-\alpha_i)`$ and dividing by $`t`$ gives

```math
\frac{\mathrm{rev}(f')(t)}{\mathrm{rev}(f)(t)}=\sum_{i=1}^n\frac{1}{1-\alpha_i t}=\sum_{k\ge0}p_k(\alpha)\,t^k .
```

This is Lemma 3.3, which the paper cites from [BFSS06]. It uses that $`f'`$ has degree exactly $`n-1`$, which holds when the characteristic is zero or larger than $`n`$. The lemma as stated in the paper does not list this condition (see the notes); we assume it here, and it holds in every use below.

Since $`f`$ is monic, $`\mathrm{rev}(f)=1+H(t)`$ with $`H(0)=0`$, so $`1/\mathrm{rev}(f)=\sum_k(-H)^k`$. The terms with $`k>D`$ affect only powers of $`t`$ above $`D`$. So

```math
\mathrm{rev}(f')(t)\sum_{k=0}^{D}(-H(t))^k
```

has the right coefficients up to $`t^D`$. It is a constant-depth expression, and interpolation in $`t`$ extracts them. No division by an input-dependent quantity occurs.

> **Lemma 3.6.** If the characteristic is zero or greater than $`n`$, then $`e_1,\dots,e_n`$ of $`n`$ values can be computed in $`\mathsf{AC}^0_{\mathbb F}`$ from their power sums $`p_1,\dots,p_n`$.

Over the rationals, taking logarithms of $`\prod_i(1+\lambda_it)`$ gives

```math
\sum_{k=0}^n e_k(\lambda)t^k=\exp\Bigl(\sum_{k\ge1}\tfrac{(-1)^{k+1}}{k}p_k(\lambda)t^k\Bigr).
```

We need this only up to $`t^n`$. Let $`P(t)`$ be the inner sum cut off at $`k=n`$. Because $`P(0)=0`$, the powers $`P^k`$ with $`k>n`$ do not matter, so $`\sum_{k=0}^{n}P(t)^k/k!`$ agrees with the left side up to $`t^n`$. The only denominators are $`1,\dots,n`$ and their products, which are invertible under the hypothesis. Interpolation again extracts the coefficients.

## Step 2: symmetric functions of values at the roots

*Purpose: to replace the roots $`\alpha_i`$ by values $`G(\alpha_i)`$ that we design.*

> **Lemma 5.2 (with Remark 5.4).** Let $`f`$ be monic with roots $`\alpha_1,\dots,\alpha_n`$, listed with multiplicity, and let the characteristic be zero or greater than $`n`$. Let $`G`$ be a polynomial in $`x`$ and constantly many further variables, of polynomial degree, given by its coefficients. Then the coefficients of every $`e_k(G(\alpha_1),\dots,G(\alpha_n))`$ can be computed in $`\mathsf{AC}^0_{\mathbb F}`$.

First, sums are easy. If $`G=\sum_jG_jx^j`$, where the $`G_j`$ may involve the other variables, then

```math
\sum_{i=1}^nG(\alpha_i)=\sum_jG_j\sum_i\alpha_i^j=\sum_jG_j\,p_j(\alpha),
```

and Step 1 supplies the $`p_j(\alpha)`$. Applying this to $`G^k`$, whose coefficients come from interpolation, gives $`\sum_iG(\alpha_i)^k`$ for $`k=1,\dots,n`$. These are the power sums of the values, and Lemma 3.6 turns them into elementary symmetric polynomials. The extra variables are handled by evaluating on a grid and interpolating. This is safe because the computation so far divides only by nonzero constants.

As a side result, $`e_n(g(\alpha_1),\dots,g(\alpha_n))=\prod_ig(\alpha_i)`$ is the resultant of $`f`$ and $`g`$, so the resultant is in $`\mathsf{AC}^0_{\mathbb F}`$ (Theorem 6.1).

## Step 3: exact division and exact roots

*Purpose: to remove known factors, and later to strip exponents.*

If $`g`$ divides $`f`$, the power sums of the roots of $`f/g`$ are those of $`f`$ minus those of $`g`$. So we convert both to power sums, subtract, and convert back (Lemma 4.1). If $`f=u^r`$, the power sums of $`u`$ are those of $`f`$ divided by $`r`$, so $`u`$ can be recovered from $`f`$ (Lemma 4.2). For nonconstant $`f`$, $`r`$ is at most $`\deg f`$, so it is invertible.

## Step 4: filtering roots

*Purpose: to split $`f`$ into the part whose roots satisfy a condition and the part whose roots do not. This is the central step.*

> **Lemma 7.2.** Let $`f,g_1,\dots,g_m`$ have degree at most $`d`$, with characteristic zero or greater than $`d`$, and let $`V`$ be the set of common roots of $`g_1,\dots,g_m`$. Then the polynomials $`f_{\in V}`$ and $`f_{\notin V}`$, the products of the factors $`(x-\alpha)`$ of $`f`$ with $`\alpha\in V`$ and $`\alpha\notin V`$ respectively, keeping their multiplicities in $`f`$, can be computed piecewise in $`\mathsf{AC}^0_{\mathbb F}`$.

**One filter polynomial.** Take $`m=1`$ and $`g=g_1`$. List the roots of $`f`$ with multiplicity as $`\alpha_1,\dots,\alpha_n`$, and set

```math
\lambda_i=(y-\alpha_i)\,g(\alpha_i).
```

As a polynomial in $`y`$, $`\lambda_i`$ is zero exactly when $`g(\alpha_i)=0`$. Let $`K`$ be the number of nonzero $`\lambda_i`$. If $`k>K`$, every product of $`k`$ of the $`\lambda_i`$ includes a zero, so $`e_k(\lambda)=0`$. If $`k=K`$, exactly one product survives:

```math
e_K(\lambda)=\prod_{i:\,g(\alpha_i)\ne0}(y-\alpha_i)\,g(\alpha_i)=c\cdot f_{\notin V}(y),\qquad c=\prod_{i:\,g(\alpha_i)\neq0}g(\alpha_i)\neq0 .
```

So the circuit computes all the $`e_k(\lambda)`$ by Step 2, takes the largest $`k`$ for which $`e_k(\lambda)`$ is not the zero polynomial, and divides by its leading coefficient. The list must include $`e_0=1`$, which is the right answer when every root of $`f`$ lies in $`V`$. Exact division then gives $`f_{\in V}=f/f_{\notin V}`$.

**An example.** Let $`f=(x-1)(x-2)`$ and $`g=(x-1)(x-3)=x^2-4x+3`$. The power sums of the roots of $`f`$ are $`p_0=2`$, $`p_1=3`$, $`p_2=5`$, $`p_3=9`$. Without using the roots,

```math
\sum_i g(\alpha_i)=p_2-4p_1+3p_0=-1,\qquad \sum_i\alpha_i g(\alpha_i)=p_3-4p_2+3p_1=-2 ,
```

so $`e_1(\lambda)=-y+2`$. The values are $`\lambda_1=0`$ and $`\lambda_2=2-y`$, so $`e_2(\lambda)=0`$. The last nonzero one is $`2-y`$, which normalizes to $`y-2`$, the unshared part of $`f`$. Dividing it out of $`f`$ leaves $`y-1`$, which is the GCD here.

**Several filter polynomials.** We need one expression that vanishes at $`\alpha`$ exactly when all the $`g_j`$ do. With a new variable $`z`$, take

```math
g(x,z)=g_1(x)+z\,g_2(x)+\dots+z^{m-1}g_m(x).
```

As a polynomial in $`z`$, $`g(\alpha,z)`$ is zero if and only if $`g_1(\alpha)=\dots=g_m(\alpha)=0`$. Setting $`\lambda_i=(y-\alpha_i)g(\alpha_i,z)`$ and arguing as before, the last nonzero elementary symmetric polynomial is

```math
r(y,z)=f_{\notin V}(y)\cdot s(z),\qquad s(z)=\prod_{i:\,\alpha_i\notin V}g(\alpha_i,z)\neq0 .
```

Here $`s(z)`$ is the leading coefficient of $`r`$ in $`y`$. To remove it, choose an exponent $`j`$ for which the coefficient $`s_j`$ of $`z^j`$ in $`s`$ is nonzero. The coefficient of $`z^j`$ in $`r(y,z)`$ is $`s_j\,f_{\notin V}(y)`$, so dividing by $`s_j`$ gives $`f_{\notin V}`$.

## Step 5: filtering by multiplicity

*Purpose: the GCD depends on multiplicities, which Step 4 does not yet see.*

A point $`\alpha`$ is a root of $`g`$ of multiplicity at least $`r`$ exactly when

```math
g(\alpha)=g'(\alpha)=\dots=g^{(r-1)}(\alpha)=0 .
```

Indeed, the coefficient of $`(x-\alpha)^j`$ in the expansion of $`g`$ around $`\alpha`$ is $`g^{(j)}(\alpha)/j!`$, and $`j!`$ is invertible for $`j<r\le\deg g`$, by the hypothesis on the characteristic. (If $`r>\deg g`$, no root has that multiplicity.)

So "multiplicity at least $`r`$ in $`g`$" is a common-root condition, and Step 4 filters by it, using $`g,g',\dots,g^{(r-1)}`$ (Lemma 7.3). Conditions on several polynomials combine by putting all their derivatives in one list (Lemma 7.4). Derivatives are immediate from coefficients.

## Step 6: the squarefree part

*Purpose: to get each root exactly once, so that we can then assign it the multiplicity we want.*

Let $`u=\prod_i(x-\alpha_i)^{a_i}`$ with distinct $`\alpha_i`$, and let its degree $`D`$ be smaller than the characteristic if that is positive. For each $`r`$ from $`1`$ to $`D`$, in parallel:

1. Filter $`u`$ by its own multiplicities to get $`u_{\le r}`$, the product of the factors $`(x-\alpha_i)^{a_i}`$ with $`a_i\le r`$. Here $`u_{\le0}=1`$.
2. Divide to get $`u_{=r}=u_{\le r}/u_{\le r-1}`$, the factors with $`a_i=r`$.
3. Every root of $`u_{=r}`$ has multiplicity exactly $`r`$, so $`u_{=r}`$ is an exact $`r`$th power. Take its $`r`$th root to get $`u_r`$.

The $`u_r`$ form the squarefree decomposition of $`u`$ (Lemma 7.6), and their product is $`\prod_i(x-\alpha_i)`$, the squarefree part (Corollary 7.7).

## Step 7: assembling the GCD

Let $`\alpha_1,\dots,\alpha_n`$ now be the distinct roots of $`fg`$, with multiplicities $`a_i`$ in $`f`$ and $`b_i`$ in $`g`$, possibly zero. Then $`\gcd(f,g)=\prod_i(x-\alpha_i)^{\min(a_i,b_i)}`$.

First compute $`s=\prod_i(x-\alpha_i)`$, the squarefree part of $`fg`$, by Step 6. Since $`fg`$ can have degree $`2d`$, this is where the hypothesis "characteristic greater than $`2d`$" is used.

Next, for each $`r`$ from $`1`$ to $`\min(\deg f,\deg g)`$, in parallel, filter $`s`$ by the condition "multiplicity at least $`r`$ in both $`f`$ and $`g`$", using Step 5. This gives

```math
s_{\ge r}=\prod_{i:\,\min(a_i,b_i)\ge r}(x-\alpha_i).
```

Finally multiply them. The factor $`(x-\alpha_i)`$ appears in $`s_{\ge r}`$ exactly for $`r=1,\dots,\min(a_i,b_i)`$, so

```math
\prod_{r}s_{\ge r}=\prod_i(x-\alpha_i)^{\min(a_i,b_i)}=\gcd(f,g).
```

For example, if $`f=(x-1)^2(x-2)`$ and $`g=(x-1)^3(x-5)`$, then $`s=(x-1)(x-2)(x-5)`$, $`s_{\ge1}=s_{\ge2}=x-1`$ and $`s_{\ge3}=1`$. The product is $`(x-1)^2`$.

Every step has constant depth and polynomial size, and constantly many steps are composed in sequence. All loops over $`r`$, $`k`$ and interpolation points run in parallel. This proves Theorem 8.1.

## What else the paper does

I summarize these results and have not reproduced their proofs.

- **Many polynomials.** The same argument gives $`\gcd(f_1,\dots,f_m)`$, by filtering the squarefree part of $`f_1\cdots f_m`$ on all $`m`$ multiplicities at once (Theorem 8.4). Least common multiples follow by exact division (Corollaries 8.2 and 8.6).
- **Sylvester and Bézout matrices.** For coprime $`f,g`$, Section 6 computes the inverse of the Sylvester matrix, and with it the Bézout coefficients, by implementing Lagrange interpolation over unknown roots with Step 2. Divisions by discriminants are then removed with Strassen's theorem (Theorem 2.13). The inverse of the Bézout matrix is obtained from a Bézout coefficient (Proposition 2.25 and Theorem 6.10). For polynomials that are not coprime, the Bézout coefficients are computed piecewise by first dividing out the GCD (Corollary 8.3).
- **Arbitrary functions of multiplicities.** Section 9 replaces $`\min(a_i,b_i)`$ by any function $`P(a_i,b_i)`$, with circuit size also depending on the output degree.
- **Multivariate inputs.** Section 10 extends the GCD and squarefree decomposition to polynomials given by small circuits, using Gauss's Lemma and polynomial identity testing.

## Notes for careful readers

**Arguments supplied here**

- *Degrees that depend on the input (Lemmas 4.1, 7.1, 7.2 and 7.6).* The outputs of filtering have degrees that vary with the input, while Lemmas 3.4 and 4.1 are described for known degrees. I handled this by branching on the degree with the indicator $`c/\mathsf{select}(c,1)`$.
- *Selecting polynomials rather than numbers (Lemma 5.3 with Remark 5.4, pages 25–26).* Remark 5.4 says the proofs carry over unchanged when $`g`$ has extra variables. For Lemma 5.3, the selection must test whether $`e_k(\lambda)`$ is zero *as a polynomial* in those variables. Applying $`\mathsf{select}`$ separately at each evaluation point can go wrong. With $`f=x(x-1)`$ and $`g=1`$, the values are $`y`$ and $`y-1`$. At $`y=0`$ the gate skips $`e_2=0`$ and returns $`e_1=-1`$, but the correct product there is $`0`$. Computing the coefficients first and then selecting whole coefficient vectors fixes this.
- *Lemmas 3.3 and 3.5 (pages 21–22).* The paper states these without proof. I included short derivations.

**Apparent slips in the main proof**

- *Lemma 5.3, last line of the proof (page 26).* The output $`\mathsf{select}(e_n(\lambda),\dots,e_1(\lambda))`$ is $`0`$ when every $`g(\alpha_i)`$ is zero, but the empty product should be $`1`$. This case occurs in the GCD algorithm, for instance when $`f=g`$, and would lead to normalizing by zero. Appending $`e_0(\lambda)=1`$ to the list fixes it.
- *Lemma 7.2, division by $`s(z)`$ (page 38).* The paper cites Lemma 4.1 for $`r(y,z)/s(z)`$. That lemma concerns monic univariate polynomials and recovers a quotient from its roots. Here $`s`$ need not be monic, and as a polynomial in $`z`$ the quotient is a constant, so its roots carry no information. Comparing a single coefficient of $`z`$, as in Step 4, avoids the problem.
- *Lemmas 3.3 and 3.4 (pages 21–22).* No condition on the characteristic is stated. If the characteristic divides $`n`$, then $`f'`$ has degree below $`n-1`$ and the formula fails with $`\mathrm{rev}`$ as in Definition 3.2. For $`f=x^2+x`$ in characteristic 2 it gives $`1/(1+t)`$ instead of $`t/(1+t)`$. The uses in the GCD proof all have large enough characteristic.
- *Lemma 3.5 (page 22).* The series $`\exp`$ is not defined over a field of positive characteristic. Only the version truncated at $`t^n`$ is needed, and it holds when the characteristic exceeds $`n`$.
- *Multiplicity criterion (page 39).* The text says "multiplicity $`r`$ if and only if" the first $`r-1`$ derivatives vanish. It should say "multiplicity at least $`r`$", as on page 8.

**Apparent slips outside the main proof**

- *Lemmas 9.1 and 9.3 (pages 47–48).* The definitions $`f_0:=s/f`$ and $`f_{i,0}:=s/f_i`$ are not polynomials when the denominator has repeated roots. Dividing by the squarefree part of the denominator gives what the proofs need.
- *Theorem 6.7 (page 34).* "$`g'(\beta_1)=g'(\beta_2)`$" should read "$`g'(\beta_1)=g'(\beta_2)=0`$".

**An observation.** Every root of the GCD is a root of $`f`$, so Step 7 appears to work with $`s`$ taken as the squarefree part of $`f`$ alone. The hypothesis in Theorem 8.1 could then be weakened to characteristic greater than $`d`$.

With the repairs above, I found no step in the proof of Theorem 8.1 that I could not follow. I did not check the proofs in Sections 6, 9 and 10 with the same care, and this is not a verification of the paper.
