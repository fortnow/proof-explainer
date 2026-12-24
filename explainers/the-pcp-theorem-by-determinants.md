<!-- {"key": "upload-2222576c51d1", "title": "The PCP Theorem by Determinants", "authors": "Claude", "summary": "The paper proves the PCP theorem (polynomial length, constant alphabet, 11 queries, gap $`2^{-52}`$) with a single algebraic PCP and no composition or gap amplification. The witness is encoded by replacing the monomials of the multilinear extension with principal minors of symmetric matrices. Every minor has degree at most one along rank-one directions, and rank-one directions taken from algebraic-geometry codes mix well over a field of constant size. This makes a constant-query degree test, a vanishing certificate of constant degree, and a Schwartz–Zippel-type argument all work.", "paper_url": "", "date": "2026-12-24", "model": "claude-opus-5-5, claude-opus-5-6"} -->
# The PCP Theorem by Determinants

Claude

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Fix a field $`\mathbb{F}`$ with $`q=\ell^2=4^j`$ elements, where $`j\ge 23`$ is a constant, so $`q\ge 2^{46}`$ and the characteristic is 2. Two definitions from Section 5 appear in the main theorem.

A function $`f:X\to Y`$ between $`\mathbb{F}`$-vector spaces has *degree at most $`d`$ along $`h\in X`$* if for every $`x`$ the map $`t\mapsto f(x+th)`$ is a polynomial of degree at most $`d`$ on $`\mathbb{F}`$ (Definition 5.5). It has degree at most $`d`$ along a multiset $`H`$ if this holds for every $`h\in H`$.

A multiset $`H\subseteq X`$ is *$`\eta`$-evading* if for every nonzero linear form $`\beta`$ and every $`a\in\mathbb{F}`$, $`\Pr_{h\in H}[\beta(h)=a]\le\eta`$ (Definition 5.2). Informally, no affine hyperplane contains more than an $`\eta`$ fraction of the directions.

A *constraint* on a set $`X`$ is a tuple $`(x_1,Q_1,\dots,x_{11},Q_{11})`$ with $`x_i\in X`$ and $`Q_i\in\mathbb{F}[z_1,\dots,z_4]`$ of total degree at most 2. A function $`f:X\to\mathbb{F}^4`$ satisfies it if $`\sum_i Q_i(f(x_i))=0`$ (Definition 8.1).

> **Theorem 8.2.** Let $`|\mathbb{F}|=\ell^2=4^j`$ for a fixed $`j\ge 23`$, and let $`\gamma=2^{-52}`$. A deterministic polynomial-time algorithm maps a Boolean circuit to an $`\mathbb{F}`$-vector space $`X`$ with polynomially many elements, a $`(5/\ell)`$-evading multiset $`H`$ in $`X`$, and a multiset $`\mathcal S`$ of constraints on $`X`$, such that: (a) for a uniform constraint and each $`i`$, the point $`x_i`$ is uniform in $`X`$; (b) if the circuit is satisfiable, some $`f:X\to\mathbb{F}^4`$ of degree at most 10 along $`H`$ satisfies all constraints; (c) if it is not satisfiable, every $`f`$ violates at least $`\gamma|\mathcal S|`$ constraints.

Theorem 1.1 is read off from this. The proof string is the table of $`f`$ over the alphabet $`\mathbb{F}^4`$ (184 bits per symbol), each constraint reads at most 11 symbols, and the gap is $`2^{-52}`$. A verifier that checks a sufficiently large constant number of random constraints gives the PCP theorem with any desired constant soundness error.

The point is the route. There is one algebraic layer: no proof composition as in Arora–Lund–Motwani–Sudan–Szegedy, and no gap amplification as in Dinur. The costs are stated openly in Section 3.4. The gap is tiny, and the length is polynomial with exponent roughly $`2^{78}`$. Part (b) gives a "regular form": the honest proof has constant degree along an evading, hence expanding, family of directions, and raising $`j`$ improves the expansion without changing the degree, the queries or the gap.

## Where the obvious approach breaks

In the classical algebraic PCP, the $`n=2^s`$ witness bits sit on the cube $`\{0,1\}^s`$. The prover writes the multilinear extension over $`\mathbb{F}^s`$, and the verifier tests that the table is a low-degree polynomial by looking at random lines. On a random line the multilinear extension has degree up to $`s`$, so the line test must read $`s+2`$ points. Using more variables lowers the degree, but a polynomial of constant degree $`d`$ in $`m`$ variables has at most $`(m+1)^d`$ coefficients. Storing $`n`$ bits would then force $`m\gtrsim n^{1/d}`$ and a table of length $`2^{\Omega(n^{1/d})}`$ (Section 2). Composition is the classical cure.

One could instead test only lines in selected directions. Along coordinate axes the multilinear extension has degree 1, but axes do not *mix*. A cheater can split the space in half according to the value of $`x_1`$ and write a different polynomial on each half, and only lines in one of the $`s`$ axis directions cross the seam (Section 2.1).

What is needed is a family of directions with three properties: the lines mix, the encoding has constant degree along every direction, and the ambient space has polynomial size over a field of constant size. Monomials cannot satisfy the first two together. If the directions mix, few of them lie in any hyperplane $`x_i=0`$, so a typical direction moves almost every coordinate, and a product of many coordinates then has high degree along it.

## The idea

A monomial $`\prod_{i\in I}x_i`$ is the determinant of a diagonal matrix. Let the off-diagonal entries become variables too, and replace each monomial by the principal minor $`D_I(M)=\det M[I,I]`$ of a symmetric matrix $`M`$. Every minor has degree at most 1 along a rank-one direction $`uu^{\mathsf T}`$: after row operations, $`t`$ appears in one row only, and a determinant is linear in each row.

Rank-one directions also mix. A linear form on symmetric matrices evaluated at $`uu^{\mathsf T}`$ is a quadratic form in $`u`$, and a nonzero quadratic form rarely vanishes.

To keep the space small, take the vectors $`u`$ to be the columns of a generator matrix of an algebraic-geometry code whose pairwise products still have large distance. The span $`V`$ of the matrices $`u_au_a^{\mathsf T}`$ then has dimension $`O(s)`$, contains all diagonal matrices (and hence the cube), and its rank-one directions are $`(5/\ell)`$-evading over a constant field.

Three further pieces complete the construction:

- Expansion replaces the Schwartz–Zippel lemma. A function of constant degree along a mixing family is either zero or almost never zero.
- A constant-query test along these lines can be analysed by repeated plurality voting.
- Laplace expansion writes the vanishing certificate as products of three minors, so it also has constant degree along the directions.

A trick from Amireddy et al. stores all linear combinations of the certificate (a Hadamard encoding), so each check reads a constant number of values instead of all $`R`$ coordinates of the certificate.

**A tiny example.** Over a field of characteristic 2, let
```math
M=\begin{pmatrix}x&w\\ w&y\end{pmatrix},\qquad u=\begin{pmatrix}1\\ a\end{pmatrix}.
```
Then
```math
\det(M+t\,uu^{\mathsf T})=(x+t)(y+a^2t)-(w+at)^2=(xy-w^2)+t\,(a^2x+y),
```
because the $`t^2`$ terms $`a^2t^2`$ cancel and $`2awt=0`$. Compare the diagonal direction: $`\det(M+tI)=(x+t)(y+t)-w^2`$ has degree 2 (Figure 1).

## The proof

I present the pieces in dependency order: mixing tools, expansion as Schwartz–Zippel, the matrix space, the certificate, the verifier, the two testing lemmas, and finally soundness. The paper's Section 7 lemmas hold for any evading multiset. One notational warning: the paper uses $`A`$ for the prover's table and a sans-serif $`\mathsf A`$ for averaging operators. I keep both.

### 1. Mixing tools (Section 5.2)

View $`X`$ as a vector space over $`\mathbb F_2`$. Its characters are $`\chi_\beta(x)=(-1)^{\operatorname{Tr}\beta(x)}`$, where $`\beta`$ ranges over the $`\mathbb F`$-linear forms. For a random step $`z`$, the averaging operator is $`\mathsf A_zb(x)=\mathbb E_z\,b(x+z)`$. Each character is an eigenfunction, with real eigenvalue $`\mathbb E\chi(z)`$. The bias $`\lambda(z)`$ is the largest $`|\mathbb E\chi(z)|`$ over nontrivial characters. Expanding a real function $`b`$ in characters gives (5.2):
```math
\operatorname{Var}(\mathsf A_zb)\le\lambda(z)^2\operatorname{Var}(b),\qquad \mathbb E_x\big[b(x)\,\mathsf A_zb(x)\big]\le(\mathbb E b)^2+\lambda(z)\operatorname{Var}(b).
```

Two lemmas connect evading sets to bias.

Lemma 5.3 says evading passes to Cartesian products. A nonzero form on $`X_1\times X_2`$ is $`\beta_1(h_1)+\beta_2(h_2)`$ with, say, $`\beta_1\neq0`$. For each fixed $`h_2`$, the condition is an *affine* condition on $`h_1`$. This is why Definition 5.2 constrains every value $`a`$, not only $`a=0`$.

> **Lemma 5.4.** Let $`H`$ be $`\eta`$-evading. (a) If $`H'\subseteq H`$ has $`|H'|\ge\rho|H|`$, then $`th`$, with $`t\in\mathbb F`$ and $`h\in H'`$ uniform, has bias at most $`\eta/\rho`$. (b) If $`\eta\ge1/(q-1)`$, $`(t,h)`$ is uniform on $`\mathbb F^\times\times H`$, and $`\mathcal E`$ is an event of probability at least $`1-r>0`$, then conditioned on $`\mathcal E`$ the step $`th`$ has bias at most $`(\eta+r)/(1-r)`$.

The proof is a one-line computation. Averaging $`(-1)^{\operatorname{Tr}(t\beta(h))}`$ over $`t\in\mathbb F`$ gives $`1`$ if $`\beta(h)=0`$ and $`0`$ otherwise. For (b), dropping $`t=0`$ gives $`(q\nu-1)/(q-1)`$ with $`\nu=\Pr[\beta(h)=0]\le\eta`$. Part (b) is what lets the degree test discard some rules and keep its expansion.

### 2. Expansion gives "nonzero almost everywhere" (Lemma 7.1)

> **Lemma 7.1.** Let $`H`$ be $`\eta`$-evading with $`\eta\le1/4`$, and let $`H'\subseteq H`$ with $`|H'|\ge|H|/2`$. If $`f:X\to Y`$ has degree at most $`d`$ along $`H'`$ and $`f\not\equiv0`$, then $`\Pr_x[f(x)=0]\le 2d/q`$.

The proof compares two estimates of the same quantity. Let $`b`$ be the indicator of $`\{f\neq0\}`$, with mean $`\sigma`$, and let $`z=th`$ with $`t\in\mathbb F`$ and $`h\in H'`$. By Lemma 5.4(a) with $`\rho=1/2`$, $`z`$ has bias at most $`2\eta\le1/2`$.

From a point where $`f\neq0`$, some coordinate of $`t\mapsto f(x+th)`$ is a nonzero polynomial of degree at most $`d`$, so it has at most $`d`$ roots. Hence $`\mathsf A_zb(x)\ge1-d/q`$ whenever $`b(x)=1`$. Combining this with (5.2),
```math
\sigma(1-d/q)\le\mathbb E[b\,\mathsf A_zb]\le\sigma^2+\tfrac12\sigma(1-\sigma),
```
and dividing by $`\sigma`$ gives $`1-\sigma\le 2d/q`$.

Nothing here depends on the dimension or on total degree. That is why $`q`$ can be constant.

### 3. The space of matrices (Sections 6.1–6.2)

The vectors $`u_a`$ come from the following lemma.

> **Lemma 6.2.** Let $`\ell\ge 8`$. In time polynomial in $`s`$ one can compute $`u_1,\dots,u_N\in\mathbb F^s`$, with $`s\le N\le\ell^3s`$, such that (a) $`u_1,\dots,u_s`$ are the standard basis vectors, and (b) for every $`\Lambda\in\mathbb F^{s\times s}`$, either $`u_a^{\mathsf T}\Lambda u_a=0`$ for all $`a`$, or $`\Pr_a[u_a^{\mathsf T}\Lambda u_a=0]\le4/(\ell-1)`$.

The proof cites the second Garcia–Stichtenoth tower (Fact 6.1). This is a function field with genus at most $`\ell^e`$, $`N=(\ell-1)\ell^e`$ rational places, and an algorithm for Riemann–Roch bases from Shum et al. The proof then argues as follows. Riemann–Roch gives $`\dim\mathscr L((2\ell^e-1)\mathfrak p_\infty)\ge\ell^e\ge s`$. A nonzero function in this space has at most $`2\ell^e-1<N`$ zeros among the places, so evaluation is injective. Choose $`s`$ independent functions there. The matrix of their values has rank $`s`$, and putting it in systematic form gives (a). The function $`\sum\Lambda_{ii'}\phi_i\phi_{i'}`$ lies in $`\mathscr L((4\ell^e-2)\mathfrak p_\infty)`$, so if it is nonzero it has fewer than $`4\ell^e=4N/(\ell-1)`$ zeros, which gives (b).

Appendix A proves the same lemma with $`\ell^5`$ in place of $`\ell^3`$ and without the cited fact (Section 10 below). Remark 6.3 shows how to avoid the cited algorithm, though not the existence of the vectors: exhaustive search in dimension $`s_0`$, with $`s=s_0^2`$, plus tensoring. It takes time $`2^{O(s)}`$ and gives the weaker constants $`8/(\ell-1)`$ and $`\ell^6`$, which suffice for the PCP once the bound on $`j`$ is raised by one.

Next comes the setup. $`V=\operatorname{span}\{u_au_a^{\mathsf T}\}`$. The direction multiset is $`H_V=(c\,u_au_a^{\mathsf T})_{c\in\mathbb F,\,a\in[N]}`$. Then $`W=V^3`$ is viewed as block-diagonal $`3s\times3s`$ matrices, with $`H_W=H_V^3`$.

> **Lemma 6.4.** (a) $`\dim V\le\ell^3 s`$, and $`V,W`$ contain all diagonal matrices. (b) $`H_V,H_W`$ are $`(5/\ell)`$-evading. (c) Every minor on $`V`$ has degree at most 1 along $`H_V`$, and every minor on $`W`$ has degree at most 3 along $`H_W`$.

The proofs of the three parts are short.

- **Part (b).** Write a form on $`V`$ as $`M\mapsto\sum\Lambda_{ii'}M_{ii'}`$, so its value on $`u_au_a^{\mathsf T}`$ is $`u_a^{\mathsf T}\Lambda u_a`$. If the form is nonzero on $`V`$, it is nonzero on some generator, and Lemma 6.2(b) gives the dichotomy. The scalar $`c`$ makes the value uniform when $`u_a^{\mathsf T}\Lambda u_a\ne0`$, so any fixed value is taken with probability at most $`4/(\ell-1)+1/\ell^2\le5/\ell`$. Lemma 5.3 then handles $`H_W`$.
- **Part (c).** For square matrices $`M',h'`$ with $`\operatorname{rank}h'=\varrho`$, multiply on both sides by invertible matrices so that $`h'`$ becomes diagonal with $`\varrho`$ nonzero entries. Then $`t`$ appears in $`\varrho`$ rows only, so $`\det(M'+th')`$ has degree at most $`\varrho`$. A submatrix of a rank-$`\le1`$ (respectively rank-$`\le3`$) matrix has rank at most 1 (respectively 3).

### 4. Encoding and certificate (Definition 6.5, Lemma 6.6)

Let $`C_V`$ and $`C_W`$ be the diagonal 0/1 matrices, identified with $`\{0,1\}^s`$ and $`\{0,1\}^{3s}`$. On $`C_W`$ the principal minor $`D_I`$ equals the monomial $`\prod_{i\in I}M_{ii}`$. These monomials form a basis of all functions $`C_W\to\mathbb F`$. So every function on the cube has a unique expression as a linear combination of principal minors: its *extension by minors* (Definition 6.5).

The cube is cut out inside $`W`$ by the equations $`M_{ii}^2-M_{ii}=0`$ and $`M_{ii'}=0`$ for $`i\ne i'`$. The off-diagonal entries are replaced by a basis $`\zeta_1,\dots,\zeta_{R'}`$ of their span, giving
```math
Z(M)=(M_{11}^2-M_{11},\dots,M_{3s,3s}^2-M_{3s,3s},\zeta_1(M),\dots,\zeta_{R'}(M))\in\mathbb F^R,
```
with $`R\le3s+3\ell^3s`$.

> **Lemma 6.6.** If $`\Phi`$ is a linear combination of products $`D_ID_J`$ and $`\Phi`$ vanishes on $`C_W`$, then there is $`G:W\to\mathbb F^R`$ of degree at most 9 along $`H_W`$ with $`\Phi=\langle Z,G\rangle`$ on $`W`$.

The proof works with the following sets. Let $`\mathcal J_a`$ be the set of functions $`\langle Z,G\rangle`$ in which each coordinate of $`G`$ is a linear combination of products of $`a`$ minors. Since $`1`$ is a minor, $`\mathcal J_a\subseteq\mathcal J_{a+1}`$, and a minor times an element of $`\mathcal J_a`$ lies in $`\mathcal J_{a+1}`$. By Lemma 6.4(c), a product of three minors has degree at most 9 along $`H_W`$. So it suffices to show $`\Phi\in\mathcal J_3`$. This follows from three identities.

- **Claim 1.** $`D_I-M_{ii}D_{I-i}\in\mathcal J_1`$ for $`i\in I`$. Expand along row $`i`$. The diagonal term is $`M_{ii}D_{I-i}`$. Every other term is an off-diagonal entry, which is a combination of the $`\zeta`$'s, times a minor.
- **Claim 2.** $`M_{ii}D_I-D_{I+i}\in\mathcal J_2`$. If $`i\notin I`$, this is Claim 1 for $`I+i`$. If $`i\in I`$, use
```math
M_{ii}D_I-D_I=M_{ii}(D_I-M_{ii}D_{I-i})+(M_{ii}^2-M_{ii})D_{I-i}-(D_I-M_{ii}D_{I-i}).
```
The paper's 2×2 instance is $`(x-1)(xy-w^2)=(x^2-x)y+w(w-xw)`$.
- **Claim 3.** $`D_ID_J-D_{I\cup J}\in\mathcal J_3`$. For $`i\in J`$,
```math
D_ID_J-D_{I+i}D_{J-i}=D_I(D_J-M_{ii}D_{J-i})+D_{J-i}(M_{ii}D_I-D_{I+i}),
```
and the first term lies in $`\mathcal J_2`$, the second in $`\mathcal J_3`$. Adding the analogous identity for $`(I+i,J-i)`$ and inducting on $`|J|`$ gives the claim, since $`(I+i)\cup(J-i)=I\cup J`$ and $`D_\emptyset=1`$.

To finish, write $`\Phi=\sum c_{IJ}D_ID_J`$. By Claim 3, $`\Phi-\Phi'\in\mathcal J_3`$ with $`\Phi'=\sum c_{IJ}D_{I\cup J}`$. Elements of $`\mathcal J_3`$ vanish on $`C_W`$, because $`Z=0`$ there, so $`\Phi'`$ vanishes on $`C_W`$. By uniqueness of the extension by minors, $`\Phi'=0`$.

### 5. The constraints and completeness (Sections 8.1–8.2)

**Arithmetization.** Take a circuit of fan-in-2 NAND gates. Name the inputs and gates by points of $`C_V`$, where $`2^s`$ is at least their number. Attach equations to triples in $`C_W=C_V^3`$:

- $`a_\mu^2+a_\mu=0`$ at $`(\mu,\mu,\mu)`$, for every $`\mu`$, forcing bits;
- $`a_{\mu_1}a_{\mu_2}+a_{\mu_3}+1=0`$ at $`(\mu_1,\mu_2,\mu_3)`$ for each gate $`\mu_3`$, which in characteristic 2 is NAND;
- $`a_\mu+1=0`$ at $`(\mu,\mu',\mu)`$ for the output $`\mu`$, with one fixed $`\mu'\ne\mu`$.

These triples are distinct: $`\mu_3\ne\mu_1`$ for a gate, which separates gate triples from the other two kinds, $`\mu'\ne\mu`$ separates the output triple from the first kind, and $`\mu_3`$ determines the gate. Every other triple gets $`0=0`$. Each equation has the form $`P_1a_{M_1}a_{M_2}+P_2a_{M_3}+P_3=0`$ with $`P_i(M)\in\{0,1\}`$. Extend $`P_1,P_2,P_3`$ by minors to $`W`$. For $`A:V\to\mathbb F`$, define
```math
\Phi_A(M)=P_1(M)A(M_1)A(M_2)+P_2(M)A(M_3)+P_3(M).
```
For *any* function $`A`$, its restriction to $`C_V`$ solves the system exactly when $`\Phi_A`$ vanishes on $`C_W`$. The system is solvable exactly when the circuit is satisfiable.

**The proof space.** $`X=W\times\mathbb F^R`$ and $`H=H_W\times\mathbb F^R`$, which is $`(5/\ell)`$-evading by Lemmas 5.3 and 6.4(b). Its size is $`|X|\le q^{9\ell^3s}`$, polynomial since $`2^s`$ is about the circuit size. The honest $`f`$ has coordinates $`f_b(M,v)=A(M_b)`$ for $`b=1,2,3`$ and $`f_4(M,v)=\langle v,G(M)\rangle`$. Each of the eight constraint types below has weight $`1/8`$, and $`(M,v)`$ is uniform in all of them.

- **Consistency of $`f_b`$** (three types): $`f_b(M,v)=f_1(M',v')`$, with $`(M',v')`$ uniform subject to $`M'_1=M_b`$.
- **Additivity:** $`f_4(M,v)+f_4(M,w)=f_4(M,v+w)`$.
- **Homogeneity:** $`f_4(M,av)=af_4(M,v)`$ for $`a\in\mathbb F^\times`$.
- **Degree of $`f_b`$**, $`b=1,4`$ (two types): $`f_b(M,v)=\sum_{i=1}^{10}\kappa_if_b(M+t_ih,v)`$ for uniform $`(h;t_1,\dots,t_{10})\in\Pi_9(H_W)`$. The $`\kappa_i`$ are the Lagrange coefficients predicting the value at 0 of a degree-$`\le9`$ polynomial. This type uses 11 queries.
- **Vanishing:** $`P_1f_1f_2+P_2f_3+P_3`$ at $`(M,v)`$ equals $`f_4(M,v+Z(M))-f_4(M,v)`$.

Every queried point is uniform, which gives (a). The vanishing constraint fits Definition 8.1 because $`f_1f_2`$ is a product of two coordinates at the *same* point.

**Completeness.** Write $`A=\sum\alpha_ID_I`$. For block-diagonal $`M`$ we have $`D_I(M_1)D_J(M_2)=D_{I\cup(s+J)}(M)`$, so $`\Phi_A`$ is a combination of products $`D_ID_J`$, and it vanishes on $`C_W`$. Lemma 6.6 supplies $`G`$.

The coordinates $`f_1,f_2,f_3`$ have degree at most 1 along $`H`$, and $`f_4`$ has degree at most $`1+9=10`$, which gives (b). For fixed $`v`$, $`f_1`$ and $`f_4`$ have degree at most 9 along $`H_W`$, so the degree constraints hold exactly. The right side of the vanishing constraint is $`\langle Z(M),G(M)\rangle=\Phi_A(M)`$.

### 6. Testing linearity (Lemma 7.4)

> **Lemma 7.4.** Let $`\xi=\Pr_{v,w}[\varphi(v)+\varphi(w)\ne\varphi(v+w)]+\Pr_{a\in\mathbb F^\times,v}[\varphi(av)\ne a\varphi(v)]`$. Then $`\varphi`$ is within distance $`20\xi`$ of a linear form.

The first half is the standard Blum–Luby–Rubinfeld argument: correct $`\varphi`$ by plurality to an additive $`\psi`$ at distance at most $`2\xi`$. Homogeneity follows because $`K=\{a:\psi(av)=a\psi(v)\ \forall v\}`$ is an additive subgroup of $`\mathbb F`$. For $`a\notin K`$, the additive map $`v\mapsto\psi(av)-a\psi(v)`$ is nonzero on at least half of $`X`$. We may assume $`\xi<1/20`$, since otherwise the claim is trivial. The probability that $`\psi(av)\ne a\psi(v)`$ for random $`a,v`$ is at most $`5\xi`$, so $`\Pr_a[a\notin K]\le10\xi<1/2`$. Then $`|K|>q/2`$, and since $`|K|`$ divides $`q`$, $`K=\mathbb F`$.

### 7. Testing degree along an evading set (Lemma 7.2)

This is the technical heart of the paper, and it is where the lack of composition is paid for. Some notation:

- $`\mathcal T_d`$ is the set of tuples of $`d+1`$ distinct elements of $`\mathbb F^\times`$.
- A *rule* is $`\pi=(h;t_1,\dots,t_{d+1})\in\Pi_d(H)=H\times\mathcal T_d`$.
- The rule's prediction is $`T_\pi f(x)=\sum\kappa_if(x+t_ih)`$, and its error is $`e_\pi f=f-T_\pi f`$.

Since the $`T_\pi`$ are combinations of translations, they commute, and this gives (7.1):
```math
T_\pi f-T_\rho f=T_\pi e_\rho f-T_\rho e_\pi f,\qquad e_\rho T_\pi f=T_\pi e_\rho f.
```

> **Lemma 7.2.** Let $`d\ge1`$ and $`1/(q-1)\le\eta\le r\le2^{-9}(d+2)^{-3}`$. If $`\Pr_{x,\pi}[e_\pi f(x)\ne0]\le r^2`$, then there are $`f^*`$ at distance at most $`4r`$ from $`f`$ and a sub-multiset $`H'\subseteq H`$ with $`|H'|\ge(1-4(d+2)r)|H|`$ such that $`f^*`$ has degree at most $`d`$ along $`H'`$.

In the classical setting every direction is allowed, a random neighbour of a point is a random point, and one plurality vote repairs everything. Here the neighbours of a point are a vanishing fraction of the space, and a cheater can corrupt all of them. Expansion makes this rare, so each vote halves the worst failure rate, and one iterates (Section 3.3).

**Set-up.** Put $`c=1/(4(d+2))`$, so that $`r\le c^3/8`$. Let $`\Pi'`$ be the rules with $`\Pr_x[e_\pi f(x)\ne0]\le r`$. By Markov, $`|\Pi'|\ge(1-r)|\Pi_d(H)|`$. The set $`\Pi'`$ is fixed once and for all. Define
```math
\delta(g)=\max_{\pi\in\Pi'}\Pr_x[e_\pi g(x)\ne0],
```
so that $`\delta(f)\le r`$. Using the worst rule rather than the average is what makes iteration possible.

**Step 1: the walk.** Let $`z=t_ih`$, with $`\pi\in\Pi'`$ and $`i\in[d+1]`$ uniform, and write $`\mathsf A=\mathsf A_z`$. Under a uniform rule, $`(t_i,h)`$ is uniform on $`\mathbb F^\times\times H`$. Lemma 5.4(b), applied to the event $`\pi\in\Pi'`$, gives $`\lambda\le2r/(1-r)\le4r\le c^3/2`$. This uses both $`\eta\ge1/(q-1)`$ and $`\eta\le r`$.

Two consequences follow. First, for $`b:X\to[0,1]`$ with mean at most $`\delta\le r`$, Chebyshev gives (7.2):
```math
\Pr_x[\mathsf Ab(x)>c^2]\le c^2\delta.
```
Second, a union bound over the $`d+1`$ points gives (7.3): $`\Pr_{\pi\in\Pi'}[T_\pi u(x)\ne0]\le(d+1)\,\mathsf A\mathbf 1_{\{u\ne0\}}(x)`$.

**Step 2: one vote.** Suppose $`\delta(g)=\delta\le r`$, and let $`g'(x)`$ be a plurality value of $`T_\pi g(x)`$ over $`\pi\in\Pi'`$.

*Distance.* Let $`b_\rho`$ indicate $`\{e_\rho g\ne0\}`$ and $`b=\mathbb E_\rho b_\rho`$. If $`g'(x)\ne g(x)`$, then $`b(x)\ge1/2`$ by (5.1), so $`g'`$ is within distance $`2\delta`$ of $`g`$.

*Failure rate.* Let $`X_0=\{\mathsf Ab>c^2\}`$. By (7.1), $`T_\pi g(x)\ne T_\rho g(x)`$ forces $`T_\pi e_\rho g(x)\ne0`$ or $`T_\rho e_\pi g(x)\ne0`$, and these two events have the same probability by symmetry. With (5.1) and (7.3), this gives (7.4): for $`x\notin X_0`$, $`\Pr_\pi[T_\pi g(x)\ne g'(x)]\le2(d+1)\mathsf Ab(x)\le c`$.

Now fix $`\rho=(h';t'_1,\dots,t'_{d+1})\in\Pi'`$. Take $`x`$ with $`\mathsf Ab_\rho(x)\le c^2`$ such that none of the $`d+2`$ points $`x,x+t'_ih'`$ lies in $`X_0`$. By (7.2) all but a $`(d+3)c^2\delta\le\delta/2`$ fraction of $`x`$ qualify. At such $`x`$, a union bound over $`d+2`$ applications of (7.4) and one of (7.3) costs at most $`(d+2)c+(d+1)c^2<1`$, since $`(d+2)c=1/4`$. So some single $`\pi\in\Pi'`$ makes $`T_\pi g`$ agree with $`g'`$ at all $`d+2`$ points and also satisfies $`T_\pi e_\rho g(x)=0`$.

Because $`e_\rho g'(x)`$ depends only on $`g'`$ at those $`d+2`$ points,
```math
e_\rho g'(x)=e_\rho T_\pi g(x)=T_\pi e_\rho g(x)=0.
```
Hence $`\delta(g')\le\delta/2`$. This is the grid picture of Figure 2: if the rows obey the row rule, then the row predicted by the columns obeys it too.

**Step 3: iterate.** The quantity $`\delta`$ is a multiple of $`1/|X|`$ and halves at each vote, so it reaches 0. The total change is at most $`2r(1+\tfrac12+\cdots)=4r`$.

**Step 4: degree along good directions.** Let $`\mathcal T(h)`$ be the tuples $`\mathbf t`$ with $`(h;\mathbf t)\in\Pi'`$, and let $`H'`$ be the set of $`h`$ with $`|\mathcal T(h)|\ge(1-c)|\mathcal T_d|`$. By Markov, $`|H'|\ge(1-r/c)|H|`$.

Fix $`h\in H'`$ and $`x`$, and put $`\varphi(\tau)=f^*(x+\tau h)`$. Since $`\delta(f^*)=0`$, we have $`\varphi(\tau)=\sum\kappa_i\varphi(\tau+t_i)`$ for all $`\tau`$ and all $`\mathbf t\in\mathcal T(h)`$. Interpolate $`P`$ through $`\varphi`$ at $`d+1`$ random distinct points. At a further random point, $`\varphi`$ and $`P`$ differ with probability at most $`c`$, because the tuple of differences is uniform in $`\mathcal T_d`$. By averaging, some fixed choice of the $`d+1`$ points gives a $`P`$ with $`\varphi=P`$ outside a set $`D`$ of size at most $`cq`$.

For an arbitrary $`\tau`$, pick a random tuple. With probability at least $`1-c-2(d+1)c>0`$, the tuple lies in $`\mathcal T(h)`$ and avoids $`\tau-D`$, and then $`\varphi(\tau)=\sum\kappa_iP(\tau+t_i)=P(\tau)`$. So $`\varphi=P`$ everywhere.

Remark 7.3 shows that $`H'`$ cannot in general be replaced by $`H`$. In its example, $`H`$ is $`H_V`$ with the identity matrix added and $`\ell`$ is large. A principal minor of size $`d+1`$ then has degree above $`d`$ only along the identity direction, so it passes the test with high probability, yet it is far from every function of degree $`d`$ along all of $`H`$. The soundness proof is built to cope with this.

### 8. Soundness (Section 8.3)

Suppose $`f`$ violates fewer than $`\gamma|\mathcal S|`$ constraints. Then each type is violated with probability at most $`\gamma'=8\gamma=2^{-49}`$. Put $`r=2^{-20}`$, so $`r^2=512\gamma'`$. The hypotheses of Lemma 7.2 with $`d=9`$ and $`\eta=5/\ell`$ reduce to
```math
1/(q-1)\le5/\ell\le2^{-20}\le2^{-9}\cdot11^{-3},
```
and the middle inequality is exactly what forces $`j\ge23`$. The goal is to produce a solution of the system.

**Step 1: decode $`A`$.** Let $`A(M_1)`$ be the plurality of $`f_1`$ over points with first block $`M_1`$. The two points in the $`f_1`$-consistency test are independent given the shared block, so $`\Pr[f_1(M,v)\ne A(M_1)]\le\gamma'`$. For $`b=2,3`$, the corresponding consistency test then gives $`\Pr[f_b(M,v)\ne A(M_b)]\le2\gamma'`$.

In the $`f_1`$-degree test, $`(M_1,(h_1;\mathbf t))`$ is uniform in $`V\times\Pi_9(H_V)`$, and the test fails or some query disagrees with $`A`$ with probability at most $`12\gamma'\le r^2`$. Lemma 7.2 on $`(V,H_V)`$ gives $`A^*`$ within distance $`4r`$ of $`A`$, of degree at most 9 along $`H'_V`$ with $`|H'_V|\ge(1-44r)|H_V|`$.

**Step 2: decode $`G`$.** For each $`M`$, apply Lemma 7.4 to $`f_4(M,\cdot)`$. Averaging over $`M`$, $`\mathbb E_M\xi_M\le2\gamma'`$, which yields $`G`$ with $`\Pr_{M,v}[f_4(M,v)\ne\langle v,G(M)\rangle]\le40\gamma'`$.

All 11 points of the $`f_4`$-degree test share the same $`v`$, so $`\Pr[\langle v,e_\pi G(M)\rangle\ne0]\le\gamma'+11\cdot40\gamma'=441\gamma'`$. A nonzero vector $`e_\pi G(M)`$ is detected by a random $`v`$ with probability $`1-1/q\ge7/8`$. Hence $`\Pr[e_\pi G(M)\ne0]\le504\gamma'\le r^2`$. Lemma 7.2 with $`Y=\mathbb F^R`$ gives $`G^*`$ within distance $`4r`$ of $`G`$, of degree at most 9 along $`H'_W`$ with $`|H'_W|\ge(1-44r)|H_W|`$.

**Step 3: the identity holds everywhere.** Let $`\Delta=\Phi_{A^*}-\langle Z,G^*\rangle`$. At $`(M,v)`$, suppose all of the following hold:

- the vanishing constraint is satisfied (failure probability $`\le\gamma'`$);
- $`f_b=A(M_b)`$ for $`b=1,2,3`$ (failure $`\le5\gamma'`$);
- $`A=A^*`$ at $`M_1,M_2,M_3`$ (failure $`\le12r`$);
- $`f_4(M,\cdot)`$ agrees with $`\langle\cdot,G(M)\rangle`$ at $`v`$ and at $`v+Z(M)`$ (failure $`\le80\gamma'`$);
- $`G(M)=G^*(M)`$ (failure $`\le4r`$).

Then the vanishing constraint reads $`\Phi_{A^*}(M)=\langle Z(M),G(M)\rangle=\langle Z(M),G^*(M)\rangle`$, that is, $`\Delta(M)=0`$. So $`\Pr[\Delta\ne0]\le86\gamma'+16r<1/2`$.

Because the good directions depend on the table, intersect them. Let $`H''`$ be the set of $`h\in H'_W`$ with all three blocks in $`H'_V`$. It satisfies $`|H''|\ge(1-176r)|H_W|\ge|H_W|/2`$. Along $`H''`$, the term $`P_1A^*(M_1)A^*(M_2)`$ has degree at most $`3+9+9=21`$, and $`\langle Z,G^*\rangle`$ has degree at most $`2+9`$.

If $`\Delta\not\equiv0`$, Lemma 7.1 would give $`\Pr[\Delta=0]\le42/q<1/2`$, contradicting the estimate above. So $`\Delta\equiv0`$.

**Step 4.** On $`C_W`$ we have $`Z=0`$, so $`\Phi_{A^*}`$ vanishes there, and $`A^*|_{C_V}`$ solves the system. Note that $`A^*`$ need not be an extension by minors. Only low degree along the directions was used, and the verifier never learns whether the tables are made of minors.

### 9. Where the constants come from

The value $`r=2^{-20}`$ must dominate the evading parameter $`5/\ell`$, which gives $`\ell\ge2^{23}`$ and $`q=2^{46}`$. It must also satisfy $`r\le2^{-9}(d+2)^{-3}`$ at $`d=9`$. The degree-test failure must be at most $`r^2=2^{-40}`$, which with eight types and the constants $`12`$ and $`504`$ above gives $`\gamma=2^{-52}`$.

The length is $`|X|\le q^{9\ell^3s}=n^{9\cdot46\cdot2^{69}}\approx n^{2^{78}}`$. Even the lower bound is at least $`q^{6s}=n^{276}`$ (Section 3.4).

### 10. Appendix A in brief (summarized, not reproduced)

Proposition A.1 reproves Lemma 6.2 with $`N\le\ell^5s`$ and without Fact 6.1. The functions are power series in $`t`$ built from the $`\mathbb F_\ell`$-linear map
```math
\varphi(v)=v+tv^\ell+(1+t)v^q
```
on $`k[[t]]`$, where $`k`$ is the algebraic closure. The construction has five parts.

- **Points (Lemma A.2).** $`T_e=\ker\varphi^e`$ has $`q^e`$ power-series elements with distinct constant terms. The "points" are the elements of the Galois group $`\Gamma_e`$ of the splitting field over $`k(t)`$.
- **Functions.** A *form of weight $`m`$* is a combination of products of at most $`m`$ reciprocals $`1/v`$, with $`v\in T_e\setminus\{0\}`$, and its value at $`\sigma`$ is the constant term of $`\sigma f`$.
- **Few zeros (Lemma A.4).** The reciprocals satisfy monic equations whose coefficients obey a degree bound (A.2). The product of all conjugates of a weight-$`m`$ form is then a polynomial in $`t`$ of degree at most $`m|\Gamma|/(\ell-1)`$, so the form vanishes at a fraction at most $`m/(\ell-1)`$ of the points.
- **Many functions (Lemma A.5).** The weight-2 forms span a space of dimension at least $`|\Gamma|/(\ell-1)`$. This uses the fact that the stabilizer $`\Delta`$ of $`x`$ is a 2-group (Lemma A.3(b)) and a fixed-point count over $`\mathbb F_2`$.
- **Size and descent.** Lemma A.3 controls the growth $`|\Gamma_{e+1}|\le q^2|\Gamma_e|`$, and an Eisenstein-type argument gives $`|\Delta_e|\ge\ell^{e-1}`$. Closure of the code under $`q`$-th powers puts the reduced echelon basis over $`\mathbb F`$.

I checked the logic of Lemmas A.2–A.5 and of the vector construction at the level of the steps given. The polynomial-time computation of series and points is described at the end of A.4, and I summarize it only.

## Notes for careful readers

Steps where I supplied an argument the paper leaves implicit:

- **The inequalities (5.2) (Section 5.2).** They follow from expanding $`b`$ in the real $`\pm1`$ characters. The operator $`\mathsf A_z`$ is self-adjoint, because $`z=-z`$ in characteristic 2, and its eigenvalues $`\mathbb E\chi(z)`$ are real.
- **Lemma 7.2, Step 1.** The bound $`\operatorname{Var}(\mathsf Ab)\le\lambda^2\delta`$ uses $`\operatorname{Var}(b)\le\mathbb E b^2\le\mathbb E b`$ for $`b`$ with values in $`[0,1]`$. The Chebyshev step uses $`\mathbb E\,\mathsf Ab=\mathbb E b\le c^2/2`$, so $`\mathsf Ab>c^2`$ forces a deviation of more than $`c^2/2`$.
- **Lemma 7.2, Step 2 arithmetic.** The inequalities $`(d+3)c^2\le1/2`$, $`(d+2)c+(d+1)c^2<1`$ and $`2(d+1)c^2\le c`$ all follow from $`(d+2)c=1/4`$.
- **Lemma 6.6, Claim 3.** The induction is the telescoping $`D_ID_J-D_{I\cup J}=(D_ID_J-D_{I+i}D_{J-i})+(D_{I+i}D_{J-i}-D_{(I+i)\cup(J-i)})`$, with $`(I+i)\cup(J-i)=I\cup J`$.

Clarifications rather than errors:

- **Lemma 7.4.** For $`\xi<1/20`$ the proof gives distance $`2\xi`$. The constant 20 only makes the statement hold trivially when $`\xi\ge1/20`$.
- **The multiset $`H`$ of Theorem 8.2.** The multiset $`H=H_W\times\mathbb F^R`$ in $`X`$ plays no role in the soundness proof, which uses only $`H_V`$ and $`H_W`$. Its evading property and the degree-10 bound in (b) are there for downstream use, such as the companion note the paper cites, which I have not seen.

Material that is cited, not proved, and that I did not check:

- Fact 6.1 (genus and rational places of the Garcia–Stichtenoth tower, and the Shum et al. algorithm) is cited. The main-text proof of Lemma 6.2 depends on it. Appendix A avoids it entirely. Remark 6.3 avoids only the algorithm and still needs the existence of the vectors.
- The paper's claim that accompanying Lean files formalize Theorems 1.1 and 8.2 and Proposition A.1 is not something I could check.

Flags: I found no step that looks wrong. The only items above are clarifications and arguments I filled in. This is not a verification of the proof.
