<!-- {"key": "arxiv-2612.08971", "title": "Hilbert's Tenth Problem over Number Fields", "authors": "Manjul Bhargava, Ashay Burungale", "summary": "For every number field $`K`$, the set $`\\mathbb Z`$ is Diophantine in $`K`$, so Hilbert's tenth problem over $`K`$ is undecidable. The proof builds a Diophantine copy of the ring $`\\mathbb Z[\\zeta_3]`$ on the points of a CM elliptic curve over an auxiliary field. Squaring is defined by local congruence tests at the \"contact primes\" of auxiliary parameters, and a height inequality for those parameters makes the tests sound. The inequality is proved by Hilbert modularity for totally real $`K`$, and is deduced from the abc conjecture over $`K`$, which the paper takes from a cited manuscript, in general.", "paper_url": "https://arxiv.org/abs/2612.08971v2", "date": "2026-12-24", "model": "claude-opus-5-5"} -->
# Hilbert's Tenth Problem over Number Fields

Manjul Bhargava, Ashay Burungale

*An AI-written explainer of [the paper](https://arxiv.org/abs/2612.08971v2). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and why one wants it

Let $`K`$ be a number field, that is, a finite extension of $`\mathbb Q`$ such as $`\mathbb Q(\sqrt2)`$. A set $`S\subseteq K^r`$ is *Diophantine over $`K`$* if there are polynomials $`f_1,\dots,f_k`$ with coefficients in $`K`$ such that
```math
S=\{x\in K^r : \exists\, y\in K^m,\ f_1(x,y)=\dots=f_k(x,y)=0\}.
```
Davis, Putnam, Robinson and Matiyasevich (DPRM) proved that the Diophantine subsets of $`\mathbb Z^r`$ are exactly the recursively enumerable sets. Since some r.e. sets are undecidable, no algorithm decides whether an integer polynomial has an integer root.

> **Theorem A.** For any number field $`K`$, $`\mathbb Z`$ is a Diophantine subset of $`K`$. Consequently Hilbert's tenth problem over $`K`$ has a negative answer.

The "consequently" is a many-one reduction. Take an integer polynomial $`P(x_1,\dots,x_n)`$. Let the $`x_i`$ range over $`K`$, and add for each $`x_i`$ a copy of the system that defines $`\mathbb Z`$. The new system has a solution in $`K`$ exactly when $`P`$ has a root in $`\mathbb Z^n`$. Several further consequences follow:

- Diophantine subsets of $`K^r`$ are exactly the r.e. sets (Corollary 1.1(1)).
- If $`K`$ has a real embedding, a single quartic with integer coefficients defines $`\mathbb Z`$ uniformly over every subring of $`K`$ (Corollary 1.1(2)–(3), Proposition 4.3).
- Hilbert's tenth problem is undecidable over every non-zero finitely generated commutative $`\mathbb Q`$-algebra (Corollary 1.2).

The paper factors Theorem A into a criterion and an input.

- **The criterion (Theorem B).** If a certain height inequality (1.1) holds over $`K`$, then $`\mathbb Z`$ is Diophantine in $`K`$. This is proved in §§3–4 and is the heart of the paper.
- **The input.** For totally real $`K`$ of degree $`>1`$, §2 proves (1.1) using Hilbert modularity and Shimura curves. For arbitrary $`K`$, §5 derives (1.1) from the abc conjecture over $`K`$, and then cites "OpenAI's proof of the abc conjecture over number fields" [OAI26, Thm. B]. The case $`K=\mathbb Q`$ follows from $`K=\mathbb Q(\sqrt2)`$.

So for a general number field the result is exactly as strong as [OAI26], which this paper cites and does not prove. Every case, the totally real one included, also uses a Diophantine predicate from the authors' preprint [BB26-Th, Thm. A] (see Step 2).

## Vocabulary

**Places and valuations.** A finite place $`v`$ of $`K`$ is a nonzero prime ideal of the ring of integers $`\mathcal O_K`$. The valuation $`v(x)\in\mathbb Z`$ is the exponent of that prime in $`x`$, and $`\operatorname N v`$ is the size of the residue field $`k_v`$. Write $`\mathfrak m_v`$ for the elements with $`v(x)>0`$.

**Heights.** For $`x=a/b\in\mathbb Q`$ in lowest terms, $`h(x)=\log\max(|a|,|b|)`$, essentially the bit length of $`x`$. The absolute Weil height $`h`$ extends this to number fields. The only property of it used repeatedly is a form of the product formula. If $`x\in M^\times`$ and $`w(x)\ge m`$ at a finite place $`w`$ of a number field $`M`$, then
```math
m\log \operatorname N w\le [M:\mathbb Q]\,h(x).
```
Over $`\mathbb Q`$ this just says that a nonzero rational whose numerator is divisible by $`p^m`$ has numerator at least $`p^m`$.

**The elliptic curve.** The curve is
```math
E_a:\ y^2=x^3+a^2 .
```
Its points form an abelian group whose law is given by rational functions. Over a field containing a primitive cube root of unity $`\zeta_3`$, the map $`(x,y)\mapsto(\zeta_3x,y)`$ is an automorphism. Hence the ring $`\mathcal O=\mathbb Z[\zeta_3]`$ acts on points; write $`[c]P`$ for $`c\in\mathcal O`$.

The canonical height $`\widehat h`$ is a positive quadratic form on points modulo torsion. It satisfies $`\widehat h([c]P)=|c|^2\widehat h(P)`$ and $`h(x(P))=2\widehat h(P)+O(1)`$, so multiplying a point by $`c`$ multiplies its bit size by roughly $`|c|^2`$.

**Reduction.** At a place $`w`$ where the curve stays smooth, points can be reduced modulo $`w`$. A point reduces to the identity exactly when $`w(x)<0`$, equivalently $`w(\rho)>0`$ for $`\rho=1/x`$. On such points the formal parameter $`Z=-x/y`$ has positive valuation. To first order the $`\mathcal O`$-action is multiplication:
```math
\frac{Z([c]U)}{Z(U)}\equiv c \pmod{\mathfrak m_w}\qquad(c\in\mathcal O,\ U\ne 0_E \text{ reducing to the identity}).
\tag{3.2}
```
This congruence is the basic device for reading off an index modulo $`w`$.

## The obvious approach and where it breaks

The strategy that goes back to Pheidas and Poonen has two parts. First, find a Diophantine model of $`\mathbb Z`$ with $`+`$ and $`\times`$. Second, connect that model to the actual integers inside $`K`$.

An elliptic curve $`E/K`$ with $`E(K)\cong\mathbb Z`$ gives addition for free: $`n\leftrightarrow[n]P`$. Multiplication is the hard part. The obstacle the paper names (page 2) is that an elliptic curve of rank one may gain rank under base change, so a rank-one curve over $`\mathbb Q`$ need not stay rank one over $`K`$. Pasten–Vidaux, working under abc$`_K`$, needed to assume that some $`E/\mathbb Q`$ satisfies $`0<\operatorname{rank}E(\mathbb Q)=\operatorname{rank}E(K)`$.

Over $`\mathbb Q`$, the authors' earlier paper [BB26] defined squaring with congruences on quadratic twists plus a height bound. That bound came from a theorem requiring isogenies to all $`G_{\mathbb Q}`$-conjugates of an auxiliary abelian surface, and over $`K`$ only $`G_K`$-conjugates are available (page 2).

## The idea in one paragraph

Do not insist on working over $`K`$. Over an auxiliary field $`M\supset K(\zeta_3)`$, construct a CM curve whose points form a free rank-one module $`\Gamma=\mathcal O P_0`$ (Lemma 3.3). Points over $`M`$ are tuples over $`K`$, so $`\Gamma`$ is still Diophantine over $`K`$, and $`\Gamma`$ with its group law is a copy of $`(\mathcal O,+)`$.

To define squaring of indices, ask that a congruence "$`n_2\equiv n_1^2`$" hold modulo every *contact prime* of an auxiliary parameter $`T\in K`$. Roughly, these are the primes where $`T-\theta`$ has odd valuation for one of finitely many marks $`\theta`$.

- **Completeness.** If $`n_2=n_1^2`$, a cubic-twist identity makes the congruence checkable with existentially quantified points, provided the primes are well chosen. A prime-constellation theorem supplies such $`T`$.
- **Soundness.** If $`\Delta=n_1^2-n_2\ne0`$, the congruences can hold only at primes dividing $`\Delta`$. So every contact prime of $`T`$ divides $`\Delta`$, and the height inequality forces $`h(T)`$ to be small. But $`T`$ can be required to encode $`\rho([k]P_j)`$, whose height grows like $`k^2|n_j|^2`$. Contradiction.

Finally, a $`w`$-adic approximation plus the product formula turns integer indices into actual integers of $`K`$. The assumption that $`K`$ is totally real enters only through the height inequality; the rest of the construction works over any number field.

The reader from complexity can think of this as an interactive proof. The existential witnesses are the prover's messages, completeness says honest witnesses exist, and soundness says that cheating forces a height contradiction.

## The criterion: definitions

Fix a finite set $`\Theta\subset K`$ of *marks* containing $`0`$, a finite Galois extension $`H/K`$, and a finite set $`S_0`$ of places outside which the marks are integral with distinct reductions.

> **Definition 1.3 (Contact primes).** For $`T\in K\setminus\Theta`$, a contact prime is a finite $`v\notin S_0`$ with $`v(T-\theta)`$ positive and odd for some $`\theta\in\Theta`$. Put $`D_\Theta(T)=\prod_{v\text{ contact}}\operatorname N v`$.

> **Definition 1.4 (Admissible).** $`T\in K\setminus\Theta`$ is admissible if (1) $`\tau(T)>0`$ for every real embedding $`\tau`$; (2) $`v(T)\le -b_v`$ for each $`v`$ in a fixed set $`S_{\mathrm p}\subseteq S_0`$ of prescribed poles; (3) every contact prime of $`T`$ splits completely in $`H`$.

> **Theorem B.** Suppose that for some such data there are $`C,\kappa>0`$ with $`h(T)\le C\,D_\Theta(T)^\kappa`$ for all admissible $`T`$ (inequality (1.1)). Then $`\mathbb Z`$ is Diophantine in $`K`$.

Inequality (1.1) is an abc-type statement: if $`T`$ is close to the marks only at few small primes, then $`T`$ itself is small. With one mark it is false; for example $`T=2^{2k}`$ has no odd contacts with $`0`$. The §5 remark explains that five or more marks are needed, which is the condition that $`\mathbb P^1`$ with order-two orbifold points at the marks has negative Euler characteristic.

The proof of Theorem B, in §§3–4 plus Appendix A, is presented next in six steps.

## Step 0: a free rank-one $`\mathcal O`$-module (Lemma 3.3, §3.1, §A.1; summarized)

Let $`M`$ be $`K(\zeta_3)`$ with the square root of a suitable rational prime adjoined, and let $`\sigma`$ be the involution of $`M/K(\zeta_3)`$. Choose an auxiliary prime $`p_*>3`$ and a place $`w_*\mid p_*`$ of $`M`$.

> **Lemma 3.3.** There is $`a\in\mathcal O_M`$ such that $`E_a(M)/E_a(M)_{\rm tors}`$ is free of rank one over $`\mathcal O`$, with $`w_*(a)\equiv1`$ and $`w_*(\sigma(a))\equiv 0\pmod 3`$.

The proof, which I only summarize, is a Selmer-group computation for the isogeny $`\lambda=1-\zeta_3`$. Lemma A.2 shows that twisting $`r`$ by a product of three primes whose Frobenius classes are chosen against the Selmer group lowers the Selmer dimension by at least one. Iterating, the Selmer group shrinks to the line spanned by the torsion class $`[2r]`$.

A final twist $`a=r\pi_1\pi_2\pi_3`$ uses prime elements with $`\pi_3=\pi_1+2r\pi_2`$, supplied by a prime-triple theorem cited from [ABHS26, Prop. 3.1]. This twist raises the Selmer dimension to at most 2 and comes with the explicit point
```math
Q=(\pi_1\pi_3,\ \pi_1\pi_3(\pi_1+r\pi_2)).
```
One checks $`y(Q)^2-x(Q)^3=a^2`$ directly from $`\pi_3=\pi_1+2r\pi_2`$. The Kummer classes of $`(0,a)`$ and $`Q`$ have independent valuation vectors $`(1,1,1)`$ and $`(1,0,2)`$ at the three new primes, so the free $`\mathcal O`$-rank is exactly one.

Put $`\Gamma=e_{\rm tors}E_a(M)`$, where $`e_{\rm tors}`$ is the torsion exponent. Then $`\Gamma`$ is torsion-free, free of rank one over the PID $`\mathcal O`$, and Diophantine over $`K`$ as the image of a fixed multiplication map. Fix a generator $`P_0`$. The *index* of $`P=[n]P_0`$ is $`n\in\mathcal O`$ (Definition 3.4). Since $`\sigma`$ fixes $`\zeta_3`$, applying $`\sigma`$ gives an index-preserving bijection from $`\Gamma`$ to the corresponding group on the conjugate curve $`E_{\sigma(a)}`$. The valuation conditions on $`a`$ make $`\delta=\sigma(a)/a`$ a non-cube, which Lemma 3.8 needs.

## Step 1: a local test for squaring (Definition 3.5, Lemma 3.6)

Fix $`P_j=[n_j]P_0`$ for $`j=0,1,2`$, with $`n_0=1`$, and put $`\Delta=n_1^2-n_2`$. Let $`w\nmid 6a\sigma(a)`$ be a place of $`M`$.

> **Definition 3.5.** $`(P_1,P_2)`$ satisfies the local congruences at $`w`$ if there are $`U_j,V_j\in\Gamma`$ with $`[3]P_j=U_j+V_j`$ ($`j=0,1,2`$), $`U_0,V_0\ne0_E`$, such that $`U_j`$ reduces to the identity on $`E_a`$ at $`w`$, $`V_j^\sigma`$ reduces to the identity on $`E_{\sigma(a)}`$ at $`w`$, and with $`B_j=Z(U_j)/Z(U_0)`$, $`C_j=Z(V_j^\sigma)/Z(V_0^\sigma)`$,
> ```math
> B_j-C_j\in\mathfrak m_w\ (j=1,2),\qquad B_1^2-B_2\in\mathfrak m_w .
> ```

> **Lemma 3.6.** (1) If the local congruences hold at $`w`$, then $`B_j\equiv C_j\equiv n_j`$ and $`\Delta\in\mathfrak m_w`$. (2) If $`\delta=\sigma(a)/a`$ is a non-cube in the residue field at $`w`$, the local congruences hold whenever $`\Delta\in\mathfrak m_w`$.

**Why two curves.** The paper does not spell this out, so the explanation here is mine. With one curve, a cheating prover could pick $`U_j=[c_j]P_0`$ with arbitrary $`c_j`$ in the reduction kernel; then $`B_j\equiv c_j/c_0`$ says nothing about $`n_j`$. The test therefore ties $`c_j`$ to $`n_j`$ through the constraint $`c_j+d_j=3n_j`$. The complementary piece $`V_j`$ must lie in a *different* reduction kernel, namely that of the conjugate curve, so that its ratio is also readable.

**Proof of (1), soundness.** Write $`U_j=[c_j]P_0`$ and $`V_j=[d_j]P_0`$, so $`c_j+d_j=3n_j`$. Since $`[c_0]U_j=[c_j]U_0`$, the formal expansion $`Z([c]U)=Z(U)(c+O(Z(U)))`$ gives
```math
(c_0+e_j)B_j=c_j+e_j'\qquad(e_j,e_j'\in\mathfrak m_w),
```
and likewise $`(d_0+f_j)C_j=d_j+f_j'`$. Replace $`C_j`$ by $`B_j`$ modulo $`\mathfrak m_w`$ and add the two relations. Because $`c_0+d_0=3`$, this gives
```math
(3+\eta_j)B_j=3n_j+\eta_j'\qquad(\eta_j,\eta_j'\in\mathfrak m_w).
```
Since $`w\nmid3`$, the factor $`3+\eta_j`$ is a unit. Hence $`B_j\equiv n_j`$, and $`B_1^2-B_2\equiv\Delta\in\mathfrak m_w`$.

**Proof of (2), completeness.** Let $`k_w=\mathbb F_q`$. The $`q`$-Frobenius $`\pi`$ of the reduced curve $`\tilde E_a`$ commutes with $`[\zeta_3]`$, so it lies in $`\mathcal O`$ and has norm $`q`$. Choose $`\alpha`$ with $`\alpha^3=\delta`$. The map $`(x,y)\mapsto(x/\alpha^2,y/\alpha^3)`$ carries $`\tilde E_{\sigma(a)}`$ to $`\tilde E_a`$. Conjugating Frobenius through it gives $`\xi\pi`$, with $`\xi=\delta^{2(q-1)/3}`$. (I checked this conjugation: the factor on $`y`$ is $`\alpha^{3(q-1)}=\delta^{q-1}=1`$.) Because $`\delta`$ is a non-cube, $`\xi\ne1`$. Put
```math
c=(1-\xi)(1-\pi),\qquad d'=(1-\xi^{-1})(1-\xi\pi).
```
Expanding and using $`\xi+\xi^{-1}=-1`$ gives $`c+d'=3`$. The element $`1-\pi`$ kills $`\tilde E_a(\mathbb F_q)`$, and $`1-\xi\pi`$ kills the points of the second reduction. Take $`U_j=[c]P_j`$ and $`V_j=[d']P_j`$. Both are nonzero when $`j=0`$, because $`\pi`$ has norm $`q>1`$. By (3.2) both ratios reduce to $`n_j`$, so the congruences hold when $`\Delta\in\mathfrak m_w`$.

**Example 3.7, worked.** Over $`\mathbb F_7`$, take $`a=1`$, so $`\sigma(a)=\delta=2`$, and $`\zeta_3\mapsto2`$.

- The cubes in $`\mathbb F_7^\times`$ are $`\{1,6\}`$, so $`\delta=2`$ is a non-cube.
- Counting points, $`y^2=x^3+1`$ has 12 points and $`y^2=x^3+4`$ has 3.
- With $`\pi=-3-2\zeta_3`$ (norm $`9-6+4=7`$), $`N(1-\pi)=N(4+2\zeta_3)=12`$.
- Here $`\xi=2^{4}=16\equiv2`$, i.e. $`\xi=\zeta_3`$, and $`N(1-\zeta_3\pi)=N(-1+\zeta_3)=3`$.
- Formula (3.4) gives $`c=6`$ and $`d'=-3`$, so $`c+d'=3`$. Each annihilates its own group, even though $`\gcd(12,3)\ne1`$.

The point of the example is that a simple coprimality argument, using $`\gcd`$ of the two group orders, would fail; the identity in $`\mathcal O`$ works regardless.

## Step 2: testing at all contact primes at once (Lemma 3.10, Definition 3.11)

Put $`R(T)=\prod_{\theta\in\Theta}(T-\theta)`$. Two arrangements make "odd valuation of $`R(T)`$" equivalent to "contact prime":

- By Lemma 3.2 the number of marks may be assumed even, so at an unprescribed pole $`v(R(T))=|\Theta|v(T)`$ is even.
- The pole conditions are strengthened (§3.3) to require deep poles at every place above a fixed finite set $`S`$.

At a place outside $`S`$ where $`T`$ is integral, at most one $`T-\theta`$ is non-unit, because the marks have distinct reductions. So, after these adjustments, $`R(T)`$ has odd valuation exactly at the contact primes, and all of them are unramified in $`M`$.

> **Lemma 3.10.** For a number field $`k`$ and fixed array dimensions there is a finite set $`S_c`$ such that the following condition on $`g\in k^\times`$ and entries $`t_{ij}\in k`$ is Diophantine: for every $`v\notin S_c`$ with $`v(g)`$ odd, some row has all its entries in $`\mathfrak m_v`$.

The input is Lemma A.3: a Diophantine set $`\mathcal D\supseteq\mathcal O_F`$ none of whose elements has negative odd valuation anywhere. It is built from [BB26-Th, Thm. A], which supplies such a set containing $`\mathbb Z`$, by applying that predicate to the coefficients of a norm polynomial. The existence of [BB26-Th, Thm. A] is cited, not proved here.

**Soundness of Lemma 3.10 (the direction that matters).** Require a square-class representative $`g'\in g\,k^{\times2}`$ and $`e_0,\dots,e_q`$ with $`\sum e_i=1`$, such that
```math
g',\quad c^2e_0^2/g',\quad c^2(e_it_{ij})^2/g'
```
all lie in $`\mathcal D`$. Here $`c`$ is a fixed integer, and $`S_c`$ consists of the places dividing $`c`$.

Take $`v\notin S_c`$ with $`v(g)`$ odd. Then $`v(g')`$ is odd, and $`g'\in\mathcal D`$ forces it to be positive. Each nonzero ratio has odd valuation $`2v(e_0)-v(g')`$, and so on, so membership in $`\mathcal D`$ forces it to be non-negative. That gives $`v(e_0)\ge1`$ and $`v(e_it_{ij})\ge1`$. Since $`\sum_{i\ge1}e_i=1-e_0`$ is a $`v`$-unit, some $`e_i`$ with $`i\ge 1`$ has $`v(e_i)\le0`$, and then that whole row lies in $`\mathfrak m_v`$.

The converse direction chooses $`g'`$ with valuations $`0`$ or $`1`$ outside $`S_c`$, using representatives of the class group, and picks the $`e_i`$ by the Chinese remainder theorem. All displayed quantities are then integral, hence in $`\mathcal D`$ (§A.2, page 29).

**The global condition.** $`\mathcal C(P_1,P_2;T)`$ (Definition 3.11) says that $`T\notin\Theta`$ satisfies the pole and positivity conditions, and that there are decompositions $`[3]P_j=U_{ij}+V_{ij}`$ for $`1\le i\le|\Theta|`$ and some $`y\in K`$. The rows
```math
\bigl(\rho(U_{i0}),\rho(U_{i1}),\rho(U_{i2}),\rho(V^\sigma_{i0}),\rho(V^\sigma_{i1}),\rho(V^\sigma_{i2}),\ B_{i1}-C_{i1},\ B_{i2}-C_{i2},\ B_{i1}^2-B_{i2},\ f(y)\bigr),
```
together with all their $`\mathrm{Gal}(M/K)`$-conjugates, must satisfy Lemma 3.10 over $`M`$ with $`g=R(T)`$. Here $`f`$ is the minimal polynomial of a primitive element of $`H/K`$. A successful row is exactly the local congruences of Definition 3.5, plus $`f(y)\equiv0`$, which encodes that $`v`$ splits in $`H`$.

The relation $`\mathcal T_t`$ (Definition 3.12) holds for $`(P_1,P_2,b_1,\dots,b_t)`$ if some $`s\in K`$ satisfies $`\mathcal C(P_1,P_2;s)`$ and $`\mathcal C(P_1,P_2;s+b_i)`$ for all $`i`$.

## Step 3: soundness, where the height inequality is used (Lemma 3.2, Propositions 3.13 and 3.1(2))

First, the exponent $`\kappa`$ can be made as small as desired.

> **Lemma 3.2.** If (1.1) holds with exponent $`\kappa`$, then for any $`\eta>0`$ one can replace $`\Theta`$ by an even-size union $`\Theta'`$ of integer translates $`\Theta-it_0`$, $`0\le i<r`$, and strengthen the pole conditions, so that $`1+h(T)\ll D_{\Theta'}(T)^\eta`$.

*Proof.* Contacts of $`T`$ with $`\Theta-it_0`$ are contacts of $`T+it_0`$ with $`\Theta`$. These sets are disjoint, so
```math
D_{\Theta'}(T)=\prod_{i<r}D_\Theta(T+it_0).
```
Each $`T+it_0`$ is admissible for the old data and has height $`h(T)+O(1)`$. Apply (1.1) to the translate with the smallest $`D_\Theta`$:
```math
h(T)\ll D_\Theta(T+it_0)^\kappa\le D_{\Theta'}(T)^{\kappa/r},
```
and take $`r\ge\kappa/\eta`$, even. ∎

From now on $`|\Theta|`$ is even and $`\kappa\le1/(4d)`$, where $`d=[K:\mathbb Q]`$.

> **Proposition 3.13 (first half).** $`\mathcal C`$ is Diophantine. If $`\mathcal C(P_1,P_2;T)`$ holds, then $`T`$ is admissible, and if $`\Delta\ne0`$, every contact prime of $`T`$ has residue characteristic dividing $`N_{\mathbb Q(\zeta_3)/\mathbb Q}(\Delta)=|\Delta|^2`$.

*Proof.* Let $`v`$ be a contact prime and $`w\mid v`$ a place of $`M`$. Then $`w(R(T))`$ is odd, so some row is successful at $`w`$. If it is the $`\tau`$-conjugate of an original row, the original row is successful at $`\tau^{-1}w`$. Lemma 3.6(1) then gives $`\Delta\in\mathfrak m_{\tau^{-1}w}`$. The entry $`f(y)\in\mathfrak m_w`$ shows that $`f`$ has a root modulo $`v`$, so $`v`$ splits in $`H`$. ∎

> **Proposition 3.1(2).** If $`(P_1,P_2,\mathbf b)\in\mathcal T_t`$ and $`\Delta\ne0`$, then $`\max_ih(b_i)\ll\sqrt{|\Delta|}`$, uniformly in all variables.

*Proof.* Each tested parameter $`T\in\{s,s+b_i\}`$ is admissible. Its contact primes lie over primes $`p\mid|\Delta|^2`$, and the primes of $`K`$ over a given $`p`$ contribute at most $`p^d`$ to $`D_\Theta`$. The product of the distinct $`p`$ dividing $`|\Delta|^2`$ is at most $`|\Delta|^2`$, so $`D_\Theta(T)\le|\Delta|^{2d}`$. Then (1.1) with $`\kappa\le1/(4d)`$ gives $`h(T)\ll|\Delta|^{1/2}`$. Finally $`h(b_i)\le h(s)+h(s+b_i)+\log2`$. ∎

This is the only place where (1.1) is used.

## Step 4: completeness, where good parameters are found (Lemmas 3.8, 3.9; Proposition 3.13, second half)

We need parameters all of whose contact primes are places where Lemma 3.6(2) applies, i.e. where $`\delta`$ is a non-cube.

**Lemma 3.8.** There is a set $`\mathcal P`$ of totally positive prime elements of $`\mathcal O_K`$, of positive relative upper density, with these properties: each generates a prime splitting completely in $`HM`$, and above it there is a place $`w`$ of $`M`$ with $`w\nmid 6a\sigma(a)`$ at which $`\delta`$ is a non-cube. Moreover, $`\mathcal P`$ contains a pairwise non-associate "constellation" $`\alpha+k\mathcal B`$ of any finite shape $`\mathcal B\subset\mathcal O_K`$.

The proof has two ingredients. Chebotarev applies because $`w_*(\delta)\equiv-1\pmod3`$ makes $`M(\sqrt[3]\delta)/M`$ ramified at $`w_*`$, where $`L`$ is unramified. Counting prime elements in boxes then gives positive density. The constellation statement is the Green–Tao-type theorem of Kai–Mimura–Munemasa–Seki–Yoshino [KMM+20, Thm. 1.4], which is cited.

> **Lemma 3.9.** For finite $`U\ni0`$ there is $`s\in K`$ such that every $`s+u`$ ($`u\in U`$) is totally positive, satisfies the pole conditions, and has at most $`|\Theta|`$ contact primes, all simple and generated by elements of $`\mathcal P`$.

*Proof.* Let $`D`$ clear denominators and carry large valuations above $`S`$. Apply Lemma 3.8 to $`\mathcal B=\{D(u-\theta)\}`$ and set $`s=\alpha/(Dk)`$. Then
```math
s+u-\theta=\frac{\alpha+kD(u-\theta)}{Dk},
```
and each numerator is a chosen prime. A prime dividing $`k`$ and one numerator would divide $`\alpha`$, hence every numerator. That is impossible, since the numerators are pairwise non-associate primes and there are at least two of them. ∎

**Proposition 3.13 (second half).** Choose $`s`$ by Lemma 3.9, and let $`N_U`$ be the product of the residue characteristics at all contacts of all $`s+u`$. If $`\Delta\in N_U\mathcal O`$, Lemma 3.6(2) gives a successful row at the good place above each contact, and Galois conjugates of that row cover the other places above it. Unused rows are filled with $`[3]P_j=P_j+[2]P_j`$. The element $`y`$ is chosen by weak approximation so that $`f(y)`$ vanishes at every contact.

This gives **Proposition 3.1(1)**: for each $`\mathbf b`$ there is $`N_{\mathbf b}>0`$ such that $`\Delta\in N_{\mathbf b}\mathcal O`$ implies $`(P_1,P_2,\mathbf b)\in\mathcal T_t`$. Note that $`s`$ depends on $`\mathbf b`$ but not on the points.

## Step 5: squaring, hence the ring $`\mathcal O`$ (Proposition 4.1)

Let $`\mathcal B_k(P_1,P_2)`$ be the $`K`$-coordinates of $`\rho([k]P_1)`$ and $`\rho([k]P_2)`$, where $`\rho=1/x`$ and $`\rho(0_E)=0`$.

> **Proposition 4.1.** For a fixed large $`k`$, $`n_2=n_1^2\iff (P_1,P_2,\mathcal B_k(P_1,P_2))\in\mathcal T_t`$, with $`t=2[M:K]`$.

*Proof.* If $`\Delta=0`$, Proposition 3.1(1) applies, since $`0`$ lies in every ideal.

Conversely, suppose $`\Delta\ne0`$ and let $`X=\max(|n_1|,|n_2|)\ge1`$. Then $`|\Delta|\le X^2+X\le 2X^2`$, and Proposition 3.1(2) bounds the heights of both $`\rho`$-values by $`CX`$, with $`C`$ independent of $`k`$. On the other hand, for $`j`$ with $`|n_j|=X`$,
```math
h(\rho([k]P_j))=2\widehat h([kn_j]P_0)+O(1)=2k^2X^2\widehat h(P_0)+O(1).
```
For $`k`$ large this exceeds $`CX`$ for every $`X\ge1`$. ∎

Squaring together with addition gives multiplication, since $`2uv=(u+v)^2-u^2-v^2`$ and $`[2]`$ is injective on $`\Gamma`$. So $`\Gamma`$ with $`0_E,P_0`$ is a Diophantine copy of the ring $`\mathcal O`$. Denef [Den75] showed that $`\mathbb Z`$ is Diophantine in $`\mathcal O`$, so the set $`\Gamma_{\mathbb Z}`$ of integer-index points is Diophantine, and quantifiers over integers are available inside the model.

## Step 6: from indices to elements of $`K`$ (Proposition 4.2), and Theorem B

The model contains a copy of $`\mathbb Z`$ made of points. Theorem A needs the subset $`\mathbb Z\subset K`$, so each integer index must be linked to the element $`n\in K`$.

> **Proposition 4.2.** There is a Diophantine $`\mathcal I\subseteq K\times\Gamma_{\mathbb Z}`$ with $`(b,[n]P_0)\in\mathcal I\iff b=n`$.

**Construction.** Fix a place $`w\mid p`$ of $`M`$ away from $`6a`$, and a point $`W=[\#\tilde E(k_w)]P_0`$, which reduces to the identity. Declare $`(b,[n]P_0)\in\mathcal I`$ if there is an integer $`m\ge\max(m_0,|n|)`$ such that:

- $`(0_E,[m]P_0,b)\in\mathcal T`$;
- with $`V=[p^m]W`$ and $`U=[n]V`$, we have $`Z(U)\equiv bZ(V)\pmod{Z(V)^2\mathcal O_{M,w}}`$.

**Why it works.** The first condition is a Diophantine way of saying $`h(b)\ll\sqrt m`$. Here $`\Delta=0-m=-m`$, so Proposition 3.1(2) gives the bound, and Proposition 3.1(1) shows the condition is satisfiable whenever $`N_b\mid m`$.

The second condition is $`w`$-adic approximation. Each multiplication by $`p`$ raises the valuation of the formal parameter by at least one, so $`t=Z(V)`$ satisfies $`w(t)\ge m`$, and $`t\neq0`$ because $`\Gamma`$ is torsion-free. Since $`Z([n]V)-nt\in t^2\mathcal O_{M,w}`$, the congruence gives $`w(b-n)\ge m`$.

If $`b\ne n`$, the product formula then gives
```math
m\log\operatorname N w\le[M:\mathbb Q]\,h(b-n)\le[M:\mathbb Q]\bigl(h(b)+\log(1+m)+\log2\bigr)\ll\sqrt m+\log(1+m),
```
using $`|n|\le m`$. This is impossible for $`m\ge m_0`$. If $`b=n`$, take $`m`$ a large multiple of $`N_b`$; the congruence is the formal-group expansion.

The relation $`e=p^m`$ is r.e., hence Diophantine on integer indices by DPRM, and then $`V=[e]W`$ is multiplication of indices. The inequalities are written with sums of four squares, and the valuation ring $`\mathcal O_{M,w}`$ is Diophantine by Rumely.

**Proof of Theorem B.** $`\mathbb Z`$ is the projection of $`\mathcal I`$ to its first coordinate (end of §4.2). ∎

## Where the height inequality comes from

**General $`K`$, from abc (Lemma 5.1; proof given here in full).** Assume abc$`_K`$ and let $`\Theta`$ consist of $`m\ge5`$ rational marks. The paper takes from [PV26] and [Elk91, Gra98] that abc$`_K`$, via Belyi maps defined over $`\mathbb Q`$, gives the truncated inequality
```math
(m-2-\varepsilon/2)\,h(T)\le N^{(1)}(T)+O(1),
```
where $`N^{(1)}`$ sums $`d^{-1}\log\operatorname N v`$ once over each place at which $`T`$ meets a mark.

At a contact of even order $`r\ge2`$, the count is $`2\le r`$. At a contact of odd order $`r`$, it is $`2\le r+1`$. Summing over the $`m`$ marks, and using that the full zero count of $`T-\theta`$ is at most $`h(T)+O(1)`$,
```math
2N^{(1)}(T)\le m\,h(T)+d^{-1}\log D_\Theta(T)+O(1).
```
Combining the two inequalities gives $`(m-4-\varepsilon)h(T)\le d^{-1}\log D_\Theta(T)+O(1)`$. This is a logarithmic bound, much stronger than (1.1).

Corollary 1.5 uses $`\Theta=\{0,\dots,5\}`$ (even, as Step 2 requires) and $`H=K`$. Theorem A for general $`K`$ then rests on [OAI26, Thm. B], applied to the binary form $`XY(X+Y)`$. I have not seen [OAI26] and cannot assess it.

**Totally real $`K`$ of degree $`d>1`$ (§2; summarized, almost entirely built from cited theorems).** The chain is as follows; the exponent $`24`$ is assembled along the way.

1. The substitution $`z=z_*+1/T`$ sends the five marks to $`\mathcal C=\{\infty,\pm1,\pm2\}`$ (Lemma 2.4). The degree-6 map $`j=16z^4/(z^2-4)^3`$ lands on the Atkin–Lehner quotient of the discriminant-6 Shimura curve. Over that quotient, the level-3 cover pulled back along this map has exactly five orbifold points, each of order two. (I checked the table on page 6 and the orbifold Euler-characteristic count in footnote 5: $`2-5/2=-6/12`$.)
2. The fibre is a quaternionic abelian surface $`A`$, defined over an extension $`L_0`$ with $`[L_0:K]\mid144`$. This extension ramifies only at a fixed set and at the odd contacts (Lemma 2.3, §2.2). Outside finitely many CM fibres, Proposition 2.6 descends the Tate modules to two-dimensional representations $`r_\ell`$ of $`G_K`$ with determinant $`\chi_\ell\chi^{-1}`$, using a Brauer-class/scalar-cochain argument (Lemma A.4).
3. The residual representation $`\bar r_3`$ has dihedral projective image and is induced from the CM field $`K(\sqrt{-P(z)})`$ (Lemmas 2.7–2.10). The auxiliary primes $`q_0,q_1`$ force irreducibility locally at $`v_0`$ and over $`K(\zeta_3)`$. A CM theta series lifts $`\bar r_3`$ (Lemma 2.11), and Gee's modularity lifting theorem makes $`r_3`$ modular, with $`\Pi_{v_0}`$ supercuspidal (Proposition 2.12).
4. Tame inertia of order at most 4 at the odd contacts gives $`\operatorname N\operatorname{cond}(\Pi)\ll D_z^2`$ (Lemma 2.13). Jacquet–Langlands moves $`\Pi`$ to a compact Shimura curve at a level of index $`I\ll D_z^4`$. Javanpeykar's bound for Belyi curves, $`h_F\ll g\cdot\deg_B^5`$ with $`g,\deg_B\ll`$ the covering degree, gives $`h_F(J_U)\ll I^6\ll D_z^{24}`$ (Lemma 2.14).
5. Faltings's isogeny theorem puts $`A`$, up to isogeny, inside $`J_U`$. Height comparisons give $`h_F(A)\ll D_z^{24}`$ (Lemma 2.15) and $`h(j)\ll 1+h_F(A)`$ (Lemma 2.16). Since $`h(j)=6h(z)+O(1)`$, Proposition 2.1 follows with $`\kappa=24`$.

**$`K=\mathbb Q`$.** Apply the result to $`\mathbb Q(\sqrt2)`$ and write all witnesses in the basis $`1,\sqrt2`$.

## The corollaries (§4.3–4.4)

**Corollary 1.1(1).** Encode elements of $`K`$ by integer coordinates and apply DPRM.

**Proposition 4.3, uniform quartic.** Expand a quadratic defining system in a $`\mathbb Q`$-basis to get integer polynomials $`g_{ir}`$ of degree at most 2, and homogenize them using a denominator $`q=1+t_1^2+\dots+t_4^2`$. Under a real embedding $`q\ge1`$, so a zero of the sum of squares $`F_K`$ is a zero of every equation and $`q\ne0`$. Integer inputs have integer witnesses by Lagrange's four-square theorem, so the same quartic works over every unital subring.

**Corollary 1.2.** Map the algebra $`A`$ onto a number field $`L=A/\mathfrak m`$. Combine the system $`F_1=\dots=F_m=0`$ into a single equation via the norm from $`\mathbb Q(\theta)`$, $`\theta^\ell=2`$, where $`\ell`$ is a prime exceeding both $`m`$ and $`[L:\mathbb Q]`$. Then $`\mathbb Q(\theta)\otimes L`$ is a field, and $`1,\theta,\dots,\theta^{m-1}`$ are independent over $`L`$.

**Remark 4.4.** No single formula works for all totally real fields at once. Such a formula would define $`\mathbb Z`$ in the field $`\mathbb Q^{\rm tr}`$ of all totally real algebraic numbers, whose theory is decidable.

## Notes for careful readers

**What the result rests on (cited, not proved here).**
- [OAI26, Thm. B] (abc over number fields; §5, page 26) is the sole input for $`K`$ not totally real. It is a manuscript dated two days before this paper; I have not examined it.
- [BB26-Th, Thm. A] (Lemma A.3, page 28) supplies the odd-valuation predicate. It is used in every case, so the "independent" totally real proof is independent of [OAI26] but not of [BB26-Th].
- Also cited: [ABHS26, Prop. 3.1] (Lemma 3.3), [KMM+20, Thm. 1.4 and Prop. 8.17] (Lemma 3.8), Denef, Rumely, DPRM. Section 2 cites [Sun26], [KLN19], [Gee09], [JL70], [Sai09], [Fal83], [Jav14], [Rem22], [Paz12] and [vKK23]. I did not check any of these statements against their sources.

**Arguments I supplied or checked.**
- The explanation of why Definition 3.5 needs two conjugate curves (Step 1) is my gloss; the paper gives only the computation.
- I verified $`c+d'=3`$, the conjugated Frobenius $`\xi\pi`$ with $`\xi=\delta^{2(q-1)/3}`$ (Lemma 3.6, page 19), and every number in Example 3.7.
- I spelled out $`D_\Theta(T)\le|\Delta|^{2d}`$ (proof of Proposition 3.1, page 22), the arithmetic of Lemma 5.1 (page 25), and the point check for $`Q`$ in §A.1 (page 27).
- I checked the identities $`\gamma^{-1}\mu\gamma=3\mathbf i+4\mathbf j-2\mathbf{ij}`$ (page 8), $`\mathbf j^{-1}\mu\mathbf j=2\mathbf j-\mathbf{ij}`$ (page 12), the identity (2.2), and the ramification table on page 6.

**Steps I could not verify.**
- In Proposition 2.6 (page 10), the vanishing of the Brauer class at the odd contacts depends on [KLN19, Thm. 4.1(1)] identifying the decomposition group with geometric inertia $`C_2`$. I could not check that the hypotheses of that theorem are met here.
- Lemma 2.15 (page 16) uses $`h_F(A')+h_F(J_U/A')\le h_F(J_U)`$, attributed to Rémond. I could not confirm that the cited result is stated in this direction and for stable heights; the bound $`h_F(A')\ll D_z^{24}`$ depends on it.
- In Lemma 2.14 (page 15), the level/index bound at the finite ramified place of the quaternion algebra (when $`d`$ is even) relies on a finiteness argument for Weil representations up to unramified twist. It is plausible, but I did not reconstruct it in detail.

**Notation.**
- $`\mathcal O`$ denotes $`\mathbb Z[\zeta_3]`$ in §§1, 3–4, while §2 uses a script $`\mathcal O`$ for the quaternion order $`\mathbb Z[\mathbf i,(1+\mathbf j)/2]`$. The two are unrelated.
- $`\sigma`$ is the involution of $`M/K(\zeta_3)`$ in §3 but ranges over embeddings in Lemma A.3.
- $`m`$ is variously a maximal ideal, an integer exponent, and the number of marks.

**Slips.** I found no errors in the parts I checked. This is not a verification of the proof, and in particular not of the §2 machinery or of the cited inputs.
