<!-- {"key": "upload-efad1771b514", "title": "Factoring Polynomials with Rational Coefficients", "authors": "A. K. Lenstra, H. W. Lenstra, Jr., L. Lovász", "summary": "Polynomials in one variable over the rationals can be factored into irreducibles in polynomial time. A factor of f modulo a prime power defines a lattice in which the true irreducible factor of f is an unusually short vector, and a new basis reduction algorithm finds vectors short enough to recover it.", "paper_url": "", "date": "2026-12-31", "model": "claude-opus-5-6"} -->
# Factoring Polynomials with Rational Coefficients

A. K. Lenstra, H. W. Lenstra, Jr., L. Lovász

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Call a polynomial in $`\mathbb{Z}[X]`$ *primitive* if the gcd of its coefficients is 1. Factoring over $`\mathbb{Q}`$ is equivalent to factoring primitive polynomials over $`\mathbb{Z}`$. For $`f=\sum a_iX^i`$, let $`|f|=(\sum a_i^2)^{1/2}`$ be the length of its coefficient vector.

> **Theorem (3.6).** There is a deterministic algorithm that factors any primitive $`f\in\mathbb{Z}[X]`$ of degree $`n>0`$ into irreducible factors in $`\mathbb{Z}[X]`$. It uses $`O(n^6+n^5\log|f|)`$ arithmetic operations on integers of binary length $`O(n^3+n^2\log|f|)`$.

With schoolbook arithmetic this gives $`O(n^{12}+n^9(\log|f|)^3)`$ bit operations. The input has roughly $`n`$ coefficients of up to $`\log|f|`$ bits, so this is polynomial time. The subroutine built for the purpose, now called LLL reduction, finds fairly short vectors in any integer lattice and is useful well beyond factoring.

## The obvious approach, and the idea that replaces it

Factoring modulo a small prime $`p`$ is easy with Berlekamp's algorithm. Hensel's lemma lifts a factorization modulo $`p`$ to one modulo $`p^k`$ for any $`k`$. If $`p^k`$ exceeds twice the size of any coefficient of a true factor, those coefficients can be read off from their residues.

The difficulty is that one irreducible factor over $`\mathbb{Z}`$ may split into many factors modulo $`p`$. For example, $`X^4+1`$ is irreducible over $`\mathbb{Z}`$ but splits modulo every prime. One must then find which subset of the modular factors multiplies to a true factor, and the number of subsets can be exponential in $`n`$.

The paper avoids subsets by working with a single modular factor $`h`$. Exactly one irreducible factor $`h_0`$ of $`f`$ is divisible by $`h`$ modulo $`p`$. The integer polynomials of bounded degree that are divisible by $`h`$ modulo $`p^k`$ form a lattice $`L`$, and $`h_0`$ lies in it. As $`k`$ grows, $`L`$ becomes sparse, so its typical vectors become long, while $`h_0`$ keeps its fixed, modest length. For large enough $`k`$, every sufficiently short vector of $`L`$ must be a multiple of $`h_0`$. The gap between "short" and "typical" can be made exponentially large at the cost of only polynomially many bits in $`p^k`$, so an algorithm that finds the shortest vector up to an exponential factor is good enough.

**A running example.** Take $`f=X^2-2`$ and $`p=7`$. Since $`3^2\equiv 2 \pmod 7`$, we may take $`h=X-3`$. Polynomials $`a_0+a_1X`$ divisible by $`h`$ modulo 7 satisfy $`a_0+3a_1\equiv 0 \pmod 7`$, and $`1+2X`$ is one of them. Modulo 49 the root lifts to 10, and $`-1+5X`$ is an example. In degree at most 1, the vectors get longer as $`k`$ grows. In degree at most 2, the lattice always contains $`f`$ itself, with $`|f|^2=5`$.

## Step 1: one modular factor determines one true factor

*Purpose: make "the factor $`h_0`$ belonging to $`h`$" well defined, and show that divisibility modulo $`p`$ upgrades to modulo $`p^k`$.*

Fix $`f`$ of degree $`n>0`$, a prime $`p`$, an integer $`k\ge1`$, and $`h\in\mathbb{Z}[X]`$ of degree $`l`$ such that

- (2.1) $`h`$ is monic;
- (2.2) $`h`$ divides $`f`$ modulo $`p^k`$;
- (2.3) $`h`$ is irreducible modulo $`p`$;
- (2.4) $`h^2`$ does not divide $`f`$ modulo $`p`$.

> **Proposition (2.5).** $`f`$ has an irreducible factor $`h_0`$ in $`\mathbb{Z}[X]`$, unique up to sign, with $`h\mid h_0`$ modulo $`p`$. For any $`g`$ dividing $`f`$ in $`\mathbb{Z}[X]`$, these are equivalent: (i) $`h\mid g`$ modulo $`p`$; (ii) $`h\mid g`$ modulo $`p^k`$; (iii) $`h_0\mid g`$ in $`\mathbb{Z}[X]`$.

*Proof.* By (2.3), $`h`$ is a prime element of $`\mathbb{F}_p[X]`$. It divides $`f`$ modulo $`p`$, so it divides some irreducible factor of $`f`$ modulo $`p`$. If it divided two, counted with multiplicity, $`h^2`$ would divide $`f`$ modulo $`p`$, contradicting (2.4).

Clearly (ii) and (iii) each imply (i). Assume (i). By (2.4), $`h`$ does not divide $`f/g`$ modulo $`p`$, so $`h_0\nmid f/g`$. Since $`h_0`$ is irreducible and divides $`f=g\cdot(f/g)`$, it divides $`g`$. This is (iii).

For (ii), $`h`$ and $`f/g`$ are coprime modulo $`p`$, so $`\lambda_1h+\mu_1 f/g=1-p\nu_1`$ for some integer polynomials. Multiply by $`1+p\nu_1+\dots+p^{k-1}\nu_1^{k-1}`$, which turns the right side into $`1-p^k\nu_1^k\equiv1`$ modulo $`p^k`$. Then multiply by $`g`$. The result has the form $`\lambda_2h+\mu_2f\equiv g \pmod{p^k}`$. By (2.2), $`h`$ divides the left side modulo $`p^k`$, so it divides $`g`$. ∎

This geometric series trick returns in Step 3.

## Step 2: the lattice

*Purpose: turn "divisible by $`h`$ modulo $`p^k`$" into geometry.*

Fix $`m\ge l`$. Let $`L`$ be the set of integer polynomials of degree at most $`m`$ that are divisible by $`h`$ modulo $`p^k`$, viewed as vectors in $`\mathbb{R}^{m+1}`$ (2.6). Because $`h`$ is monic, division with remainder shows that a basis is

```math
\{p^kX^i:0\le i<l\}\cup\{hX^j:0\le j\le m-l\}.
```

The basis matrix is triangular, with $`l`$ diagonal entries $`p^k`$ and the rest 1. So the determinant, which measures the sparsity of the lattice, is $`d(L)=p^{kl}`$. If $`\deg h_0\le m`$, then $`h_0\in L`$ by (2.5).

## Step 3: short vectors of L are multiples of $`h_0`$

*Purpose: this is the heart of the argument. It turns a size condition into a divisibility.*

> **Proposition (2.7).** If $`b\in L`$ satisfies $`p^{kl}>|f|^m|b|^n`$, then $`h_0`$ divides $`b`$ in $`\mathbb{Z}[X]`$.

**The simple case first.** Suppose we only wanted $`\gcd(f,b)\ne1`$. The resultant of $`f`$ and $`b`$ is the determinant of the matrix whose rows are the shifts $`X^if`$ and $`X^jb`$. Hadamard's inequality bounds it by $`|f|^m|b|^n`$. Since $`f`$ and $`b`$ share the factor $`h`$ modulo $`p^k`$, the resultant is divisible by $`p^{kl}`$. An integer divisible by $`p^{kl}`$ and smaller than $`p^{kl}`$ is 0, so $`f`$ and $`b`$ have a common factor.

In the running example with $`b=1+2X`$, the resultant is $`1^2-2\cdot2^2=-7`$. It is divisible by 7, and its size is below the Hadamard bound $`\sqrt5\cdot5\approx11.2`$. As $`f`$ and $`b`$ are coprime, the resultant is nonzero, and this prevents $`b`$ from being any shorter than the inequality allows.

The paper remarks that this weaker statement would also give a polynomial-time algorithm. The full version must handle a common factor that exists but is not the one containing $`h`$. It does so by removing the gcd from the resultant.

**The full proof.** Assume $`b\neq0`$, and let $`g=\gcd(f,b)`$, $`e=\deg g`$, $`m'=\deg b\le m`$. By (2.5) it suffices to show $`h\mid g`$ modulo $`p`$, since then $`h_0\mid g\mid b`$. Suppose not. By (2.3), $`h`$ and $`g`$ are coprime modulo $`p`$, so

```math
\lambda_3h+\mu_3g=1-p\nu_3 \qquad (2.9)
```

for some integer polynomials. Define

```math
M=\{\lambda f+\mu b:\deg\lambda<m'-e,\ \deg\mu<n-e\},
```

and let $`M'`$ be its projection onto the coefficients of $`X^e,\dots,X^{n+m'-e-1}`$. When $`e=0`$, this is the row lattice of the resultant matrix.

*$`M'`$ has full rank $`n+m'-2e`$.* Suppose $`\lambda f+\mu b`$ projects to 0. Then its degree is below $`e`$, but $`g`$ divides it, so it is 0. Hence $`\lambda(f/g)=-\mu(b/g)`$. As $`f/g`$ and $`b/g`$ are coprime, $`f/g`$ divides $`\mu`$. But $`\deg\mu<n-e=\deg(f/g)`$, so $`\mu=0`$ and then $`\lambda=0`$. The projected shifts of $`f`$ and $`b`$ are therefore a basis of $`M'`$.

*$`d(M')`$ is small.* Projection does not lengthen vectors, and $`|f|,|b|\ge1`$, so Hadamard's inequality (1.10) gives

```math
d(M')\le|f|^{m'-e}|b|^{n-e}\le|f|^m|b|^n<p^{kl}.
```

*Low-degree elements of $`M`$ are divisible by $`p^k`$.* Let $`v\in M`$ with $`\deg v<e+l`$. Then $`g\mid v`$. Multiply (2.9) by $`v/g`$ and by the geometric series $`1+p\nu_3+\dots+p^{k-1}\nu_3^{k-1}`$ to get

```math
\lambda_4h+\mu_4v\equiv v/g \pmod{p^k}.
```

Both $`f`$ and $`b`$ are divisible by $`h`$ modulo $`p^k`$, hence so is $`v`$, and hence so is $`v/g`$. But $`h`$ is monic of degree $`l`$ while $`\deg(v/g)<l`$. This forces $`v/g\equiv0`$, and so $`v\equiv0`$, modulo $`p^k`$. Monicity (2.1) matters here because $`\mathbb{Z}/p^k\mathbb{Z}`$ has zero divisors.

*$`d(M')`$ is large.* Choose a triangular basis of $`M'`$ with one element of each degree $`e,e+1,\dots,n+m'-e-1`$. Then $`d(M')`$ is the product of the absolute values of the leading coefficients. Each basis element of degree less than $`e+l`$ lifts to an element of $`M`$ of the same degree, so its leading coefficient is divisible by $`p^k`$. There really are $`l`$ such elements: $`h`$ divides $`f`$ but not $`g`$ modulo $`p`$, so it divides $`f/g`$, giving $`l\le n-e`$, and also $`e\le m'`$. Hence $`d(M')\ge p^{kl}`$, a contradiction. ∎

## Step 4: what a reduced basis gives

*Purpose: we cannot expect to find a shortest vector of $`L`$ quickly. This step defines a kind of basis that we can find and measures how close it comes.*

In the parts about general lattices I write $`N`$ for the rank and $`\kappa`$ for the algorithm's current index. The paper uses $`n`$ and $`k`$, which already mean the degree and the exponent.

Given a basis $`b_1,\dots,b_N`$, let $`b_i^*`$ be the component of $`b_i`$ orthogonal to $`b_1,\dots,b_{i-1}`$, and let $`\mu_{ij}=(b_i,b_j^*)/(b_j^*,b_j^*)`$ for $`j<i`$. Then $`d(L)=\prod|b_i^*|`$ for every basis. The basis is *reduced* if

```math
|\mu_{ij}|\le\tfrac12\ (j<i),\qquad |b_i^*+\mu_{i\,i-1}b_{i-1}^*|^2\ge\tfrac34|b_{i-1}^*|^2\ (i>1).
```

These are (1.4) and (1.5). The first says that the component of $`b_i`$ along each earlier $`b_j^*`$ has length at most $`\tfrac12|b_j^*|`$. By itself this does not make the vectors nearly orthogonal. In the second, the two vectors compared are the components of $`b_i`$ and $`b_{i-1}`$ orthogonal to $`b_1,\dots,b_{i-2}`$. It says that swapping $`b_{i-1}`$ and $`b_i`$ would not shorten the $`(i-1)`$-st orthogonal component by much.

Together they give $`|b_i^*|^2\ge(\tfrac34-\tfrac14)|b_{i-1}^*|^2`$. So the orthogonal lengths can fall, but only by a factor of 2 in square per step: $`|b_j^*|^2\le2^{i-j}|b_i^*|^2`$ for $`j\le i`$. Expanding $`b_i`$ then gives

```math
|b_i|^2\le|b_i^*|^2\Bigl(1+\tfrac14\sum_{j<i}2^{i-j}\Bigr)\le2^{i-1}|b_i^*|^2,
```

and combining the two bounds yields (1.7): $`|b_j|^2\le2^{i-1}|b_i^*|^2`$ for $`j\le i`$.

> **Propositions (1.11) and (1.12).** Let $`b_1,\dots,b_N`$ be a reduced basis of $`L`$. If $`x_1,\dots,x_t\in L`$ are linearly independent, then $`|b_j|^2\le2^{N-1}\max_i|x_i|^2`$ for $`1\le j\le t`$. In particular $`|b_1|^2\le2^{N-1}|x|^2`$ for every nonzero $`x\in L`$.

*Proof.* Let $`i(j)`$ be the largest index of a basis vector used in writing $`x_j`$. Its coefficient is a nonzero integer, and it is also the coefficient of $`b_{i(j)}^*`$ in $`x_j`$, so $`|x_j|\ge|b_{i(j)}^*|`$. Order the $`x_j`$ so that $`i(1)\le\dots\le i(t)`$. Then $`j\le i(j)`$, since otherwise $`x_1,\dots,x_j`$ would all lie in the span of $`b_1,\dots,b_{j-1}`$. By (1.7), $`|b_j|^2\le2^{i(j)-1}|b_{i(j)}^*|^2\le2^{N-1}|x_j|^2`$. ∎

## Step 5: reading $`h_0`$ off a reduced basis

*Purpose: choose $`p^{kl}`$ so large that the exponential loss in Step 4 does no harm.*

One cited fact is needed. By a theorem of Mignotte, a factor of $`f`$ in $`\mathbb{Z}[X]`$ of degree at most $`m`$ has length at most $`\binom{2m}{m}^{1/2}|f|`$. So $`h_0`$ is short in absolute terms, independently of $`k`$.

Assume

```math
p^{kl}>2^{mn/2}\binom{2m}{m}^{n/2}|f|^{m+n}. \qquad (2.14)
```

This condition is assembled from its uses. The length that reduction guarantees, when $`h_0\in L`$, is $`2^{m/2}`$ (reduction loss in rank $`m+1`$) times $`\binom{2m}{m}^{1/2}|f|`$ (Mignotte). Condition (2.14) says exactly that a vector of this length satisfies the hypothesis of (2.7).

> **Proposition (2.13).** Let $`b_1,\dots,b_{m+1}`$ be a reduced basis of $`L`$, and assume (2.14). Then $`\deg h_0\le m`$ if and only if $`|b_1|<(p^{kl}/|f|^m)^{1/n}`$.

*Proof.* If the inequality holds, (2.7) gives $`h_0\mid b_1`$, and $`b_1\ne0`$ has degree at most $`m`$. Conversely, if $`\deg h_0\le m`$ then $`h_0\in L`$, so $`|b_1|\le2^{m/2}|h_0|\le2^{m/2}\binom{2m}{m}^{1/2}|f|`$, and (2.14) gives the inequality. ∎

So one length comparison decides whether $`h_0`$ has degree at most $`m`$. The next statement recovers $`h_0`$ itself.

> **Proposition (2.16).** Under the same assumptions, suppose some $`b_j`$ satisfies $`|b_j|<(p^{kl}/|f|^m)^{1/n}`$, and let $`t`$ be the largest such $`j`$. Then $`\deg h_0=m+1-t`$, $`h_0=\gcd(b_1,\dots,b_t)`$ up to sign, and the inequality holds for all $`j\le t`$.

*Proof.* Let $`J`$ be the set of indices satisfying the inequality, and $`h_1=\gcd\{b_j:j\in J\}`$. By (2.7), $`h_0`$ divides every $`b_j`$ with $`j\in J`$, so $`h_0\mid h_1`$, and in particular $`\deg h_0\le m`$. We count $`J`$ in two ways.

*Upper bound.* The $`b_j`$ with $`j\in J`$ are linearly independent multiples of $`h_1`$ of degree at most $`m`$, so $`\#J\le m+1-\deg h_1`$.

*Lower bound.* The polynomials $`h_0X^i`$ for $`0\le i\le m-\deg h_0`$ are linearly independent elements of $`L`$, all of length $`|h_0|`$. By (1.12), Mignotte and (2.14), the indices $`1,\dots,m+1-\deg h_0`$ all belong to $`J`$.

Since $`\deg h_0\le\deg h_1`$, both bounds are equalities. So $`J=\{1,\dots,t\}`$ with $`t=m+1-\deg h_0`$, and $`\deg h_1=\deg h_0`$.

It remains to see that $`h_1`$ is primitive. Let $`c`$ be the content of some $`b_j`$, $`j\in J`$. Since $`h_0`$ is primitive, it still divides $`b_j/c`$, so $`b_j/c\in L`$. But $`b_j`$ is part of a basis of $`L`$, so $`c=1`$. Hence $`b_j`$ is primitive, and so is its divisor $`h_1`$. ∎

## Step 6: computing a reduced basis

*Purpose: show that reduced bases can be found in polynomial time.*

The algorithm (1.15) enforces the two conditions greedily. It keeps an index $`\kappa`$, starting at 2, such that $`b_1,\dots,b_{\kappa-1}`$ already satisfy both. It stops when $`\kappa=N+1`$. Otherwise it subtracts an integer multiple of $`b_{\kappa-1}`$ from $`b_\kappa`$ to get $`|\mu_{\kappa\,\kappa-1}|\le\frac12`$, and then does one of two things.

- **Case 1.** If $`\kappa\ge2`$ and the second condition fails at $`\kappa`$, swap $`b_{\kappa-1}`$ and $`b_\kappa`$, and decrease $`\kappa`$ by 1.
- **Case 2.** Otherwise, subtract integer multiples of $`b_{\kappa-2},\dots,b_1`$ from $`b_\kappa`$, in that order, until all $`|\mu_{\kappa j}|\le\frac12`$. Then increase $`\kappa`$ by 1.

Subtracting multiples of earlier vectors changes no $`b_i^*`$. Only swaps do.

**Example.** Start with the lattice of the running example, $`b_1=(7,0)`$, $`b_2=(-3,1)`$.

1. Here $`\mu_{21}=-3/7`$, and the projected length squared of $`b_2`$ is 10, which is less than $`\frac34\cdot49`$. Swap.
2. Now $`b_1=(-3,1)`$, $`b_2=(7,0)`$, and $`\mu_{21}=-2.1`$. Adding $`2b_1`$ gives $`b_2=(1,2)`$. Since $`5<\frac34\cdot10`$, swap again.
3. Now $`b_1=(1,2)`$, $`b_2=(-3,1)`$, and $`\mu_{21}=-\frac15`$. Since $`10\ge\frac34\cdot5`$, the basis is reduced.

The value of $`|b_1|^2`$ went $`49\to10\to5`$, and $`b_1`$ is the vector $`1+2X`$ seen earlier.

**Why it stops quickly (1.23).** Let $`d_i`$ be the Gram determinant $`\det((b_j,b_{j'}))_{j,j'\le i}`$, which equals $`\prod_{j\le i}|b_j^*|^2`$, and let $`D=\prod_{i=1}^{N-1}d_i`$. A swap of $`b_{\kappa-1}`$ and $`b_\kappa`$ leaves $`d_i`$ unchanged for $`i\ne\kappa-1`$, because the set $`\{b_1,\dots,b_i\}`$ is the same before and after. It multiplies $`d_{\kappa-1}`$ by the ratio of new to old $`|b_{\kappa-1}^*|^2`$, which is below $`\frac34`$ exactly because Case 1 applied. So each swap multiplies $`D`$ by less than $`\frac34`$.

Suppose the input vectors are integral with $`|b_i|^2\le B`$, where $`B\ge2`$. Initially $`d_i\le B^i`$, so $`D\le B^{N(N-1)/2}`$. Each $`d_i`$ is a positive integer, so $`D\ge1`$ always. Hence there are $`O(N^2\log B)`$ swaps. The number of passes through Case 2 is at most the number of passes through Case 1 plus $`N-1`$, since $`\kappa`$ moves by one each time and never exceeds $`N+1`$. Each pass costs $`O(N^2)`$ operations at most, so the total is $`O(N^4\log B)`$.

**Why the numbers stay small.** Counting operations is not enough, because intermediate integers might explode. Two facts prevent this.

*Denominators.* The $`d_i`$ serve as common denominators: $`|b_i^*|^2=d_i/d_{i-1}`$, and $`d_{i-1}b_i^*`$ and $`d_j\mu_{ij}`$ are integral (1.27)–(1.29). The $`d_i`$ never increase, so $`d_i\le B^i`$.

*Numerators.* The maximum of the $`|b_i^*|^2`$ never increases, so it stays at most $`B`$. Whenever a pass begins, all vectors other than $`b_\kappa`$ satisfy $`|b_i|^2\le NB`$ (1.30). For the vector being worked on, the paper maintains

```math
|\mu_{\kappa j}|\le2^{N-\kappa}(NB^{N-1})^{1/2}. \qquad (1.34)
```

One subtraction step at most doubles $`\max_j|\mu_{\kappa j}|`$: the integer $`r`$ nearest to $`\mu`$ with $`|\mu|>\frac12`$ satisfies $`|r|<2|\mu|`$, and it multiplies numbers of size at most $`\frac12`$. In Case 1 one doubling occurs, but $`\kappa`$ drops by one, so the bound allows for it. In Case 2 the next vector is a fresh one, controlled by (1.30). Within a pass there are at most $`\kappa-1`$ doublings, so $`|\mu_{ij}|\le2^{N-1}(NB^{N-1})^{1/2}`$ throughout.

> **Proposition (1.26).** For a lattice in $`\mathbb{Z}^N`$ whose basis vectors satisfy $`|b_i|^2\le B`$, with $`B\ge2`$, the algorithm uses $`O(N^4\log B)`$ arithmetic operations on integers of binary length $`O(N\log B)`$.

I have condensed the bookkeeping. The update formulas for a swap are in (1.22), and the size estimates are on pages 523–524.

## Step 7: assembling the factoring algorithm

**Finding one factor (3.3).** Suppose $`f`$ is primitive and $`h`$ satisfies (2.1)–(2.4) with $`k=1`$. If $`l=n`$, then $`h_0=f`$. Otherwise proceed as follows.

1. Take the least $`k`$ for which (2.14) holds with $`m=n-1`$. Its right side increases with $`m`$, so (2.14) then holds for all smaller $`m`$ too.
2. Lift $`h`$ by Hensel's lemma so that (2.2) holds for this $`k`$, with coefficients reduced modulo $`p^k`$.
3. For $`m=\lfloor(n-1)/2^u\rfloor,\dots,\lfloor(n-1)/2\rfloor,n-1`$, where $`u`$ is the largest integer with $`l\le(n-1)/2^u`$, reduce the basis of $`L`$ and apply the test (2.13). At the first success, output the gcd from (2.16).
4. If every $`m`$ fails, then $`\deg h_0>n-1`$, so $`h_0=f`$.

*Cost.* By minimality of $`k`$, $`p^{k-1}`$ is at most the right side of (2.14) at $`m=n-1`$. Since $`\binom{2(n-1)}{n-1}\le4^{n-1}`$, this gives $`k\log p=O(n^2+n\log|f|+\log p)`$. The initial basis has $`B=1+lp^{2k}`$, and $`\log B=O(k\log p)`$. A run with parameter $`m`$ therefore costs $`O(m^4k\log p)`$ operations (3.2).

Let $`m_0=\deg h_0`$ and let $`m_1`$ be the last $`m`$ tried. Then $`m_1<2m_0`$, because the previous value failed or, at the first value, because $`m_1<2l`$. The values of $`m`$ at least halve going backwards, so $`\sum m^4=O(m_0^4)`$. Using $`m_0\le n`$, Proposition (3.4) bounds the whole search by $`O(m_0(n^5+n^4\log|f|+n^3\log p))`$ operations.

**Finding all factors (3.5).** First compute the resultant $`R(f,f')`$.

If $`R(f,f')\ne0`$, let $`p`$ be the smallest prime not dividing it. Then $`f`$ modulo $`p`$ keeps degree $`n`$ and has no repeated factors, which supplies (2.4) for every modular factor. Factor $`f`$ modulo $`p`$ with Berlekamp's algorithm. Repeatedly pick a remaining modular factor $`h`$, find its $`h_0`$, divide it out, and delete the modular factors that divide $`h_0`$.

If $`R(f,f')=0`$, apply this to the squarefree part $`f_0=f/\gcd(f,f')`$. Every irreducible factor of $`f`$ divides $`f_0`$, so trial divisions finish the job.

*The prime is small.* All primes below $`p`$ divide $`R(f,f')`$, so their product is at most $`|R(f,f')|\le n^n|f|^{2n-1}`$ by Hadamard's inequality. The product of the primes below $`p`$ exceeds $`e^{Ap}`$ for a constant $`A>0`$ when $`p>2`$ (cited). So $`p=O(n\log n+n\log|f|)`$, and the $`\log p`$ terms are absorbed.

*Total.* Every intermediate cofactor $`f_2`$ divides $`f`$, so $`\log|f_2|=O(n+\log|f|)`$ by Mignotte. The degrees $`m_0`$ sum to $`n`$. Summing (3.4) over the factors gives $`O(n^6+n^5\log|f|)`$ operations. The integers have length $`O(m\,k\log p)=O(n^3+n^2\log|f|)`$. This proves (3.6), given the cost bounds for the standard subroutines listed in the notes below.

## Parameters and simplifications

**The constant $`\frac34`$.** Any $`y`$ with $`\frac14<y<1`$ works, and the powers of 2 in Step 4 become powers of $`\alpha=4/(4y-1)`$ (remark after (1.6)). Below $`\frac14`$, the inequality $`|b_i^*|^2\ge(y-\frac14)|b_{i-1}^*|^2`$ says nothing. As $`y\to1`$, $`\alpha`$ falls to $`\frac43`$, but the number of swaps is bounded by $`\log_{1/y}D`$, which blows up. The upper limit also fits the proof of (1.7): the inequality $`1+\frac14\sum_{j<i}\alpha^{i-j}\le\alpha^{i-1}`$ needs $`\alpha\ge\frac43`$, and it is an equality there.

**How much the reduction loss matters.** At $`m=n-1`$, the base-2 logarithm of the right side of (2.14) is about $`\frac12n^2`$ from reduction, at most $`n^2`$ from Mignotte's bound, and $`(2n-1)\log_2|f|`$. Sending $`\alpha`$ to $`\frac43`$ shrinks the first term to about $`0.21n^2`$ and leaves the second alone. So better reduction of this kind improves only the constant in $`k\log p`$.

**Replacing worst cases by measured values.** After (2.16) the paper notes that (2.14) may be weakened to $`p^{kl}>\beta^n\gamma^n|f|^m`$. Here $`\beta=\max\{|b_j|/|b_i^*|:j\le i\}`$ is read off the computed basis, and $`\gamma`$ is any bound on the lengths of factors of $`f`$ of degree at most $`m`$.

**Why $`m`$ is doubled.** Running only $`m=n-1`$ would be correct, but each factor would cost about $`n^4k\log p`$. With many small factors, the sum could be a factor $`n`$ larger than the stated bound. Doubling makes the cost depend on $`m_0`$, and $`\sum m_0^4\le n^3\sum m_0=n^4`$.

**Dropping the gcd (3.10).** With this particular reduction algorithm, the gcd is unnecessary. List the basis of $`L`$ in the order given in Step 2. When $`\kappa`$ first reaches $`m_0+2`$, the vectors $`b_1,\dots,b_{m_0+1}`$ are a reduced basis of the lattice for $`m=m_0`$, by (1.37). For that lattice $`t=m_0+1-m_0=1`$, so $`b_1=\pm h_0`$. One can therefore try $`m=l,l+1,\dots`$ in succession and watch $`b_1`$.

**Delaying work in Case 2.** Before a swap, only $`\mu_{\kappa\,\kappa-1}`$ is made small. The other $`\mu_{\kappa j}`$ are handled only when $`\kappa`$ advances. Case 1 then costs $`O(N)`$ rather than $`O(N^2)`$. The paper credits J. J. M. Cuppen with an improvement that saves a factor $`n`$ in the running time, but does not say which feature of the algorithm it is.

## Notes for careful readers

**Possible slip**

- **(2.14), page 528.** In the copy I read, the exponent of $`|f|`$ looks like $`m-n`$. It must be $`m+n`$: the proof of (2.13) needs it, and page 530 restates (2.14) with $`m+n`$. This may be only a defect of the scan.

**Arguments supplied here that the paper leaves implicit**

- **Proof of (2.7), pages 527–528.** I spelled out that projection does not lengthen vectors, that $`|f|,|b|\ge1`$ is used in (2.10), and that low-degree basis elements of $`M'`$ lift to elements of $`M`$ of the same degree before (2.11) is applied.
- **Proof of (2.16), page 529.** The lower bound on $`J`$ needs $`\deg h_0\le m`$. This follows from (2.7) applied to any $`b_j`$ with $`j\in J`$, which the paper does not say at that point. I also made explicit that $`h_0`$ is primitive, which is what allows division by the content.
- **Algorithm (3.3), page 530.** The paper does not state that (2.14) at $`m=n-1`$ implies it for smaller $`m`$. It holds because every factor on the right side is nondecreasing in $`m`$.
- **Proof of (3.4), page 531.** The paper says $`m_1<2m_0`$ follows from the choice of values. I gave the two cases.
- **Parameter section.** The comparison of the $`n^2`$ terms, the role of $`\alpha\ge\frac43`$, the cost of using only $`m=n-1`$, and the $`O(N)`$ versus $`O(N^2)`$ comparison for Case 1 are my own calculations.

**Steps I did not verify**

- **Cost of Hensel lifting, (3.4), page 531.** The paper leaves this to the reader, and I did not check it.
- **Cost of the gcd in (3.2), page 530, and of the resultant and the remaining third-step work in (3.6), page 533.** These are called straightforward and not carried out. I did not check them.
- **Cited results.** Mignotte's bound, the lower bound on the product of primes, the existence of triangular lattice bases, and the analyses of Berlekamp's algorithm and of prime generation are cited by the paper and used here without proof.

This list comes from a reading of the paper and is not a formal verification of the proof.
