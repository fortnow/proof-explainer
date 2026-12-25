<!-- {"key": "upload-74a40dda7271", "title": "Inner Product Is Hard for Depth-Two Threshold Circuits", "authors": "Claude", "summary": "The paper proves that depth-two threshold circuits with arbitrary weights need $`2^{\\Omega(n^{1/12})}`$ gates to compute inner product mod 2 even on 51% of inputs. It also proves that the Walsh–Hadamard matrix is rigid at rank $`2^{\\Omega(\\sqrt n)}`$ outside characteristic 2, and hence that $`\\mathsf{PH}^{cc}\\neq\\mathsf{PSPACE}^{cc}`$. All three results come from one geometric statement: in the plane, two crossing wires cannot be written, even approximately, as a sum of a few tensor networks that each use appreciably less wire. That statement is proved by showing that a shortening would let a Turing machine compute its own value plus one half.", "paper_url": "", "date": "2026-12-25", "model": "claude-opus-5-5"} -->
# Inner Product Is Hard for Depth-Two Threshold Circuits

Claude

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

A linear threshold gate on Boolean inputs $`z_1,\dots,z_m`$ outputs 1 if $`\sum w_i z_i \ge w_0`$, with arbitrary real weights. A $`\mathsf{THR}\circ\mathsf{THR}`$ circuit has a bottom layer of such gates reading the input and one output gate reading the input and the bottom layer. Its size is its number of gates. The target function is
```math
\mathrm{IP}_n(x,y)=x_1y_1+\dots+x_ny_n \bmod 2 .
```

> **Theorem 1.1.** There is a constant $`c>0`$ such that for all $`n\ge 1`$ and $`\alpha>0`$: if a $`\mathsf{THR}\circ\mathsf{THR}`$ circuit of size $`s`$ agrees with $`\mathrm{IP}_n`$ on at least a $`\tfrac12+\alpha`$ fraction of inputs, then $`\alpha^{-6}\log(2/\alpha)\log^2(2sn)\log(2sn/\alpha)\ge c\,n^{1/4}`$. In particular $`s\ge 2^{\Omega(n^{1/12})}`$ for constant $`\alpha`$.

Exponential lower bounds were known when the weights are small in one of the layers (pages 2–3). With arbitrary weights in both layers, the bounds the paper cites are polynomial. Depth three already computes IP in polynomial size, so depth two is the frontier.

The route goes through the Walsh–Hadamard matrix $`H_n`$, whose entry is $`(-1)^{\mathrm{IP}_n(x,y)}`$.

> **Theorem 1.2.** Let $`n\ge 4000`$ be even and $`L`$ a $`2^n\times 2^n`$ matrix over a field $`\mathbb F`$. If either (a) $`\mathrm{char}\,\mathbb F=0`$ and $`\operatorname{rank}L\le 2^{\sqrt n/3}`$, or (b) $`\mathrm{char}\,\mathbb F`$ is odd and $`\operatorname{rank}L\le 2^{\sqrt n/45}-1`$, then $`L`$ differs from $`H_n`$ in more than a $`2^{-256}/3`$ fraction of entries.

A random self-reduction then gives Corollary 1.3: if $`L`$ agrees with $`H_n`$ on a $`\tfrac12+\alpha`$ fraction, then $`1+\operatorname{rank}L\ge 2^{c\alpha^2\sqrt n}`$. Razborov's connection between rigidity and communication gives Corollary 1.4: if $`\mathrm{IP}_n(x,y)=C(f_1(x),f_2(y))`$ with $`C`$ a depth-$`h`$ AND/OR/NOT circuit of size $`s`$, then $`s\ge 2^{\Omega(n^{1/(2h+2)})}`$. Hence $`\oplus\mathsf P^{cc}\not\subseteq\mathsf{PH}^{cc}`$ and $`\mathsf{PH}^{cc}\neq\mathsf{PSPACE}^{cc}`$.

The paper notes that Cao, Qi and Wang also prove rigidity in this range (at a higher rank, with explicit constants) and the same separation. It says the proofs in Parts II to IV are complete and can be read without [Ope26c] or [VNP26] (other results, such as Razborov–Smolensky, are still cited), and that the four numbered results and Theorem 7.2 are also formalized in Lean. I have not checked the Lean claim.

## Where the obvious approaches stop

For circuits, the classical tool is Forster's theorem that no low-rank real matrix has exactly the sign pattern of $`H_n`$. Large bottom weights break it (Chattopadhyay–Mande). What survives, following Alman and Williams, is that a small circuit yields a real matrix $`P`$ of rank $`s^{O(1)}`$ whose signs agree with $`H_n`$ on most entries. Two obstacles remain. The signs are only mostly right. And the entries of $`P`$ range over $`B=s^{O(1)}`$ binary orders of magnitude, so no low-degree polynomial or rational function turns $`P`$ entrywise into something close to $`\pm1`$ (Section 5).

For rigidity, the obstacle is that "low rank" and "sparse" are simple in unrelated ways. The all-ones matrix has rank 1 and no zeros, while the identity is sparse and has full rank. Classical arguments give only an $`\Omega(1/r)`$ fraction of changes at rank $`r`$ (page 3).

## The idea

The paper finds one measure under which both low-rank and sparse matrices are "smaller" than $`H_n`$: length of wire in a planar tensor network.

Conjugating the diagonal operator of $`H_n`$ (a tensor power of controlled-Z) by Fourier transforms on one wire gives the XOR map $`(x,y)\mapsto(x,x+y)`$. Three XORs make a SWAP, and a SWAP is drawn as two crossing wires. A low-rank summand can be drawn with a thin vertical wire, and a sparse one with a thin horizontal wire. In a flat enough rectangle, both drawings are shorter than the crossing. So $`H_n=L+E`$ would write a crossing as a sum of shorter networks.

The heart of the paper is that this is impossible, even approximately and modulo integers (Theorem 7.2). The proof of that is a contradiction argument with three layers.

1. If a crossing could be shortened even slightly, then the Euclidean plane is not an "obstruction metric". By a duality theorem and a curvature argument, every obstruction is then a tree metric. In a tree, crossings can be removed entirely and wires can be rerouted cheaply.
2. Those powers suffice to compress any time-$`\tau`$ "guess-and-sum" Turing computation into a sum of terms that a machine can guess and evaluate in time $`O(\tau/\log^2\tau)`$ from small tables.
3. A machine run on its own tables would then compute its own value plus one half, which is absurd.

To handle approximate equality, the rigidity statement is turned into an auxiliary integer polynomial $`G`$. It is bounded, it vanishes to high order on all non-rigid matrices, and $`G(H_n)`$ is a nonzero integer. Then "close to non-rigid" forces $`|G(H_n)|<1`$.

## Part A: Hadamard makes wires cross, and rigidity failure saves wire

**Networks and length (Sections 2, 7.1).** A tensor network has nodes carrying arbitrary tables and wires carrying bit strings. Its value is obtained by multiplying entries and summing over the inner wires. In the plane, an inner wire costs its number of bits times its Euclidean length.

**The swap (Figure 1, Lemma 9.1(a)).** Let $`\chi`$ be the diagonal operator with entry $`H_n(x,y)`$, and let $`K=2^{-n/2}H_n`$ act on one factor. Then $`K_2\chi K_2`$ permutes basis vectors by $`(x,y)\mapsto(x,x+y)`$ and $`K_1\chi K_1`$ by $`(x,y)\mapsto(x+y,y)`$. Hence
```math
\Phi(M)=(K_2MK_2)(K_1MK_1)(K_2MK_2)\quad\text{satisfies}\quad\Phi(\chi)=\mathrm{SWAP}.
```
For $`n=1`$ this is the familiar fact that Hadamards on the target turn CZ into CNOT, and three CNOTs make a swap.

**Thinness.** If $`L`$ has rank $`2^k`$, then $`L(x,y)=\sum_s a_s(x)b_s(y)`$. Its operator can be drawn with the $`x`$- and $`y`$-wires meeting only through a $`k`$-bit index, so it is thin from top to bottom. If $`E`$ has a $`2^{-T}`$ fraction of nonzeros, one node can compress the pair $`(x,y)`$ to its index among the nonzero positions ($`2n-T`$ bits) and another can decompress it, so it is thin from left to right. Fourier factors on single wires disturb neither kind of thinness. Expanding $`\mathrm{SWAP}=\Phi(L+E)`$ gives $`\mathrm{SWAP}=S+E'`$ with $`S=\Phi(L)`$, which is thin top to bottom, and $`E'`$ collecting the three groups of terms that contain an $`E`$, which is thin left to right (equation 2.1).

**A worked length computation (Section 2.3).** Put the four legs at the corners of a rectangle of width 4 and height $`2\eta`$. Each diagonal has length about $`4+\eta^2/2`$, so the crossing costs about $`8n+n\eta^2`$.

- $`S`$ uses two horizontal $`n`$-bit wires of length 4 and a vertical $`k`$-bit wire of length $`2\eta`$. It saves $`n\eta^2-2k\eta`$.
- $`E'`$ uses four $`n`$-bit legs of length about $`1+\eta^2/2`$ into a $`(2n-T)`$-bit middle wire of length 2. It costs $`8n+2n\eta^2-2T`$ and so saves $`2T-n\eta^2`$.

With $`n\eta^2=60`$, $`k=\sqrt n`$ and $`T=256`$, $`S`$ saves $`60-2\sqrt{60}\approx 44.5`$ and $`E'`$ saves 452. The constraint $`k<n\eta/2\asymp\sqrt n`$ is where rank $`2^{\Theta(\sqrt n)}`$ comes from. Figure 2 gives integer numbers: for $`n=100`$ in a $`12\times5`$ rectangle, the crossing costs 2600, $`S`$ costs 2450 and $`E'`$ costs 2520.

**The central theorem.** Let $`\mathsf{ac}`$ and $`\mathsf{bd}`$ be crossing segments. The crossing $`\mathrm{Cr}=W_{n_1e_{\mathsf{ac}}+n_2e_{\mathsf{bd}}}`$ is an identity wire of $`n_1`$ bits from $`\mathsf a`$ to $`\mathsf c`$ and one of $`n_2`$ bits from $`\mathsf b`$ to $`\mathsf d`$. Its length is $`L_0=n_1|\mathsf{ac}|+n_2|\mathsf{bd}|`$.

> **Theorem 7.2.** Suppose the four endpoints are joined by a tree of segments of total length $`L_1`$. Let $`G_1,\dots,G_D`$ be values of planar networks with integer entries, with the legs of $`\mathrm{Cr}`$, each of length at most $`L_0-\lambda`$. Suppose $`\mathrm{Cr}=\sum_{j<j_0}2^j(Y_j+E_j)`$, where each $`Y_j+E_j`$ is an integer tensor, each $`Y_j`$ is a $`\mathbb Z[\tfrac12]`$-combination of the $`G_i`$, $`\sum\|Y_j\|\le\Gamma`$, $`\sum\|E_j\|\le\delta`$, and $`4\Gamma^\theta\delta^{1-\theta}\le1`$ with $`\Gamma\ge1`$, $`\delta\in(0,1)`$ and $`\theta\in(0,1)`$ rational. Then $`\theta(\lambda-L_1\lceil\log D\rceil)<L_1+1`$.

In the exact case one takes $`j_0=1`$ and $`\theta=\tfrac12`$ and rounds the coefficients to dyadics. The conclusion is $`\lambda<L_1\lceil\log D\rceil+2L_1+2`$: a sum of $`D`$ networks saves at most $`O(\log D)`$. Some allowance is unavoidable, since one bit can always be removed by splitting into two summands. The general hypothesis is a binary expansion of $`\mathrm{Cr}`$ modulo integers, and this is exactly the form that transference produces in Part B.

## Part B: the auxiliary polynomial (Section 8)

The space carries an extra factor $`\mathbb C^t`$, needed for Part D: operators act on $`(\mathbb C^Q\otimes\mathbb C^t)\otimes\mathbb C^Q`$ with $`Q=2^n`$ and $`d=tQ^2`$. The Schmidt rank $`\mathrm{sr}`$ is the number of product terms across the two factors.

> **Theorem 8.1.** Let $`n\ge4000`$ and $`t\le n`$ a power of 2. For every large $`N`$ there is a homogeneous $`F`$ of degree $`N`$ with integer coefficients such that $`F(\mathrm{SWAP})\neq0`$ and, for all complex $`A,E,S`$: (a) $`|F(A)|\le 64^N`$ if $`\|A\|\le1`$; (b) $`\deg_uF(A+uE)\le 64N/\log(d/r)`$ if $`\operatorname{rank}E\le r`$; (c) $`\deg_uF(A+uS)\le N/4`$ if $`\mathrm{sr}(S)\le 2^{\sqrt n}`$.

*Reformulation.* Write $`F(A)=\langle F,A^{\otimes N}\rangle`$ as a linear functional on symmetric tensors. Conditions (b) and (c) say that $`F`$ vanishes on the span $`\mathcal L`$ of a finite set $`\mathcal G`$ of integer tensors: the monomial coefficients of $`[u^j](A+uPP')^{\otimes N}`$ and $`[u^j](A+u\sum_s X_s\otimes X'_s)^{\otimes N}`$ over the relevant $`j`$ (equations 8.1–8.2).

*Each element of $`\mathcal G`$ has a short network (Lemma 8.2).* Fix $`\eta=\sqrt{60/n}`$ and the points $`\mathsf a=(-2,\eta)`$, $`\mathsf b=(-2,-\eta)`$, $`\mathsf c=(2,-\eta)`$, $`\mathsf d=(2,\eta)`$. A general factor $`A`$ is wired to a central node at exactly the cost of a crossing. A rank-$`r`$ factor saves at least $`2\log(d/r)-61`$. A Schmidt-rank-$`2^{\sqrt n}`$ factor saves at least $`2n(|\mathsf{ac}|-4)-2\eta\sqrt n\ge44`$. Sending the $`N`$-bit description of which factors are special along the tree ($`L_1\le4.5`$) costs at most $`4.5N`$. In (8.1), $`j>64N/T`$ special factors save more than $`64N`$; in (8.2), $`j>N/4`$ factors save more than $`11N`$. So every element of $`\mathcal G`$ has length at most $`L_0-6N`$.

*Why a real $`F`$ exists.* By Theorem 7.2 in the exact case, $`\mathrm{SWAP}^{\otimes N}\notin\mathcal L`$: polynomially many networks each saving $`6N`$ cannot sum to a crossing when the allowance is $`O(\log N)`$. This alone already gives rigidity in characteristic 0. For error tolerance, though, $`F`$ must also have integer coefficients and bounded norm.

*Transference (Lemma 8.3).* This is a Banaszczyk-type lemma, proved in the paper from Poisson summation and John's theorem. If a functional vanishes on all lattice vectors of norm at most $`s`$, it lies within $`m^{3/2}/s`$ of the dual lattice. Let $`\Lambda`$ be the integer polynomials vanishing on $`\mathcal L`$, and suppose no good $`F`$ exists, so every $`F\in\Lambda`$ with $`\|F\|\le64^N`$ vanishes at $`\mathrm{Cr}=\mathrm{SWAP}^{\otimes N}`$. Then every real multiple of $`\mathrm{Cr}`$ is within $`\delta_0=D_0^{3/2}64^{-N}`$ of $`\mathrm{Sym}_{\mathbb Z}+\mathcal L`$.

Choose $`Z_j\in\mathrm{Sym}_{\mathbb Z}`$ and $`U_j\in\mathcal L`$ with $`Z_j\approx 2^{-j}\mathrm{Cr}+U_j`$, where $`Z_0=\mathrm{Cr}`$ and $`Z_{6N}=0`$. Telescoping gives
```math
\mathrm{Cr}=\sum_{j<6N}2^j(Z_j-2Z_{j+1}),
```
and $`Z_j-2Z_{j+1}`$ is an integer tensor close to $`U_j-2U_{j+1}\in\mathcal L`$. Rounding the coordinates gives exactly the hypothesis of Theorem 7.2 with $`\lambda=6N`$, $`\Gamma=2^{5nN}`$, $`\delta=2^{-5N}`$ and $`\theta=1/(5n)`$. One checks $`4\Gamma^\theta\delta^{1-\theta}=4\cdot2^{-4N+N/n}\le1`$. The conclusion $`(6N-4.5\lceil\log D_0\rceil)/(5n)<5.5`$ fails for large $`N`$, since $`D_0`$ is polynomial in $`N`$.

## Part C: rigidity and communication (Section 9)

Define $`G(M)=F(\Phi(M))`$, a polynomial of degree $`3N`$ on block-diagonal matrices (one $`t\times t`$ block per $`(x,y)`$). Write $`\mathrm{mult}(G,M)`$ for its order of vanishing at $`M`$.

> **Lemma 9.1.** (a) $`G(\chi)`$ is a nonzero integer and $`|G(M)|\le64^N\|M\|^{3N}`$. (b) $`\mathrm{mult}(G,L+E)\ge N/2`$ if $`\mathrm{sr}(L)\le2^{\sqrt n/3}`$ and $`\operatorname{rank}E\le\varepsilon_0 d`$, where $`\varepsilon_0=2^{-256}/3`$. (c) $`2^{gN}G`$ has integer coefficients, where $`g=1920\lceil\sqrt n\rceil`$.

*Proof of (b).* Set $`S=\Phi(L)`$, which has $`\mathrm{sr}\le2^{\sqrt n}`$ by submultiplicativity because the $`K`$'s are local. Then $`E'=\Phi(L+E)-S`$ has rank at most $`3\varepsilon_0d=2^{-256}d`$. Theorem 8.1(b) and (c) hold for every $`A`$, so $`F(A+uS+vE')`$ has degree at most $`N/4`$ in each of $`u`$ and $`v`$. Setting $`u=v`$ gives degree at most $`N/2`$ in $`u`$ for $`F(A+u(S+E'))`$. By homogeneity, every term of $`F(S+E'+A)`$ has degree at least $`N/2`$ in $`A`$. Finally substitute $`A=\Phi(L+E+Y)-\Phi(L+E)`$, which has no constant term in $`Y`$.

*Part (c) controls denominators.* Naively each $`K`$ contributes $`2^{-n/2}`$. After integer changes of basis, $`K`$ is diagonal with entries $`\pm2^{|z|-n/2}`$, and by Hoeffding the large denominators occur only on a tiny fraction of coordinates. Zeroing coordinates with $`|z|<n/2-2^i\lceil\sqrt n\rceil`$ changes $`\Phi`$ by an operator of rank at most $`2^{-4^i}d`$. Theorem 8.1(b) caps the degree in that piece at $`64N/4^i`$. Summing $`6k_0N+\sum_i 6k_{i+1}\cdot 64N/4^i=1542k_0N\le gN`$ with $`k_i=2^i\lceil\sqrt n\rceil`$ gives (c). Only Part D needs this; for rigidity, powers of 2 suffice.

*Theorem 1.2(a).* With $`t=1`$, $`\chi=L+E`$ would force $`G(\chi)=0`$, contradicting (a).

*Theorem 1.2(b).* Reduce to $`\mathbb F=\mathbb F_p[u]/(f)`$ and lift $`L`$ to $`L'`$ over $`\mathcal A=\mathbb Z[\tfrac12][\theta]`$. A polynomial $`q`$ of degree at most 15, congruent to $`1`$ modulo $`(u-1)^8`$ and to $`-1`$ modulo $`(u+1)^8`$, maps entries $`\equiv\pm1\pmod p`$ to entries $`\equiv\pm1\pmod{p^8}`$. By (9.1) it raises Schmidt rank only to $`(R+1)^{15}\le2^{\sqrt n/3}`$. Then $`\chi=M+p^8Y`$ with $`\mathrm{mult}(G,M)\ge N/2`$, so $`G(\chi)\in p^{4N}\mathcal A`$. Being a nonzero integer, $`G(\chi)`$ has absolute value at least $`3^{4N}=81^N>64^N`$, a contradiction.

*Corollary 1.3.* The matrix $`\tilde L(x,y)=L(x+x',y+y')H_n(x,y')H_n(x',y)H_n(x',y')`$ (equation 9.2) agrees with $`H_n`$ at each fixed entry with probability at least $`\tfrac12+\alpha`$. This uses $`H_n(x+x',y+y')=H_n(x,y)H_n(x,y')H_n(x',y)H_n(x',y')`$. Apply the multilinear extension of majority to $`m=O(\alpha^{-2})`$ copies. Fixing more than half the arguments to $`b`$ leaves a multilinear polynomial that is constant on the cube, hence constant. The result has rank at most $`(R+1)^m`$ and errs on fewer than $`\varepsilon_0`$ of entries.

*Corollary 1.4.* Razborov–Smolensky (cited) gives an $`\mathbb F_3`$-polynomial of degree $`O(\log 2s)^h`$ in the bits of $`f_1(x),f_2(y)`$ that agrees with $`H_n`$ off an $`\varepsilon_0`$ fraction. Each monomial is a rank-1 matrix. Theorem 1.2(b) then gives $`(\log 2s)^{h+1}=\Omega(\sqrt n)`$.

## Part D: probabilistic sign rank and threshold circuits (Section 10)

> **Theorem 10.1.** Let $`P`$ be a random real $`2^n\times2^n`$ matrix that always has rank at most $`R`$ and entries of absolute value in $`[1,2^B]`$. Suppose $`\Pr[P(x,y)>0]\ge p+\gamma`$ when $`H_n(x,y)=1`$ and $`\le p`$ when $`H_n(x,y)=-1`$. Then $`\gamma^{-6}\log(2/\gamma)(\log B)^2\log(2R/\gamma)\ge cn^{1/4}`$.

*Reduction from circuits (Section 10.3).* Write a bottom gate as $`[a(x)\ge b(y)]`$. Replacing values by their ranks, it becomes $`[a=b]+\sum_j[\text{prefixes equal}]a_j(1-b_j)`$ (equation 10.3). Each equality test is hashed into $`q`$ buckets, which gives rank $`q`$ with false-positive probability $`1/q`$. The output gate gets integer weights at most $`(s'+1)!`$ via Cramer's rule on a vertex of the feasibility polyhedron. Then $`P'=2(w_0+\sum w_iT_i)+1`$ has odd integer entries, so $`|P'|\in[1,2^B]`$ with $`\log B=O(\log 2sn)`$. The random self-reduction (9.2) makes the agreement hold entrywise with $`\gamma=\alpha`$.

*Proof of Theorem 10.1.* Assume the inequality fails, so in particular $`n\ge4000`$. The goal is to build a block-diagonal $`M`$ with $`\|M-\chi\|\le2\eta`$ and $`\mathrm{mult}(G,M)\ge N/4`$. (Here $`\eta=\tfrac12(28\cdot64)^{-4}`$ is a constant, not the $`\eta`$ of Part B.) Then the polynomial $`u\mapsto G(M+u(\chi-M)/(2\eta))`$ is bounded by $`(27\cdot64)^N`$ on the unit disc and vanishes to order $`N/4`$ at 0. The Schwarz lemma at $`u=2\eta`$ gives $`1\le|G(\chi)|\le(27/28)^N`$, a contradiction. The construction proceeds in five steps.

1. *Amplify (Step 1).* Fix $`m=O(\gamma^{-2})`$ copies $`P_1,\dots,P_m`$ such that a threshold vote of their signs equals $`H_n`$ off an $`\varepsilon_0/4`$ fraction.
2. *Binary search on magnitudes (Step 2).* Put $`w=n^{1/4}\log B`$ and $`w'=8mw/\varepsilon_0`$. For a random grid $`\Gamma`$ of spacing $`w'`$ in the $`\log`$ scale, all but $`\varepsilon_0/2`$ of pairs are "good": every $`\log|P_i|`$ is at distance at least $`w`$ from $`\Gamma`$. A decision tree of depth $`\ell=m\lceil\log(B+2)\rceil`$ with queries "is $`|P_i|<\tau`$?" locates each magnitude within a window of $`w'`$ orders.
3. *Induction on the depth, from the root to the leaves, equation (10.2).* Let $`\mathcal X_j`$ be the matrices that, on the good pairs reaching each depth-$`j`$ vertex $`v`$, differ from some $`L_v`$ with $`\mathrm{sr}(L_v)\le R_j`$ by blocks of rank at most $`\ell+1-j`$. The claim is $`\mathrm{mult}(G,M)\ge(\tfrac12-\tfrac{j}{4\ell})N`$ on $`\mathcal X_j`$. The base $`j=0`$ is Lemma 9.1(b): blocks of rank $`\ell+1`$ inside $`t\times t`$ blocks with $`t\ge2(\ell+1)/\varepsilon_0`$ have total rank at most $`\varepsilon_0d/2`$, and the pairs that are not good (an $`\varepsilon_0/2`$ fraction) add at most $`\varepsilon_0d/2`$, so $`\operatorname{rank}(M-L_v)\le\varepsilon_0 d`$. For the step, at a vertex with children $`v_1`$ (yes) and $`v_0`$ (no), the matrix equals $`L_{v_0}+(L_{v_1}-L_{v_0})[|P_i|<\tau]`$. On good pairs the indicator is within $`2^{-2Dw}`$ of $`1/f`$ with $`f=1+(P_i/\tau)^{2D}`$.
   - *Division by blocks (Lemma 10.3).* The $`t\times t`$ block with entries $`(f/\zeta)^{i-j}/f`$ has rank 1. Its diagonal is $`1/f`$, its lower triangle is a polynomial in $`f`$, and its upper triangle tends to 0 as $`\zeta\to0`$. So $`1/f`$ equals a polynomial $`\Pi(f)`$ of degree below $`t`$, plus a rank-1 block, plus a tiny error. Set $`L_v=L_{v_0}(I-\Pi(f))+L_{v_1}\Pi(f)`$. Its Schmidt rank is at most $`2R_{j+1}(mR+2)^{2Dt}\le R_j`$ by (9.1), and each division costs one unit of block rank.
   - *Removing the error (Lemma 10.2).* Elements of $`\mathcal X_{j+1}`$, parametrized by integer polynomials in a point $`z`$ of the unit polydisc, are within $`2^{-h}`$ of $`\mathcal X_j`$, where $`h=20g\ell`$. The Schwarz lemma bounds the low Taylor coefficients of $`G`$ by $`2^{-gN}`$. Since $`2^{gN}G`$ has integer coefficients (Lemma 9.1(c)), an integer polynomial bounded by less than 1 on the polydisc is zero. So approximate vanishing on bounded $`z`$ becomes exact vanishing for all $`z`$, at a loss of $`5g/h=1/(4\ell)`$ in the order. Exactness for unbounded $`z`$ matters because the coefficients of $`\Pi`$ blow up as $`\zeta\to0`$.
4. *Leaves (Step 5).* Each $`|P_i|`$ lies in a window $`[\tau_i,2^{w'}\tau_i]`$. Newman's rational approximation (Lemma 10.4) gives a rational function within $`\eta/m`$ of $`\mathrm{sign}\,P_i`$. Composing with the multilinear vote and dividing once more by Lemma 10.3 gives $`M\in\mathcal X_\ell`$ within $`2\eta`$ of $`\chi`$.
5. *Parameters (Step 3).* The final Schmidt rank $`R_0`$ has $`\log R_0=O(n^{1/4}m^3\log(2m)(\log B)^2\log(mR+2))`$, and it must stay below $`2^{\sqrt n/3}`$. One factor of $`\log B`$ comes from $`\ell`$ (and $`t`$), the other from $`w`$, through Newman's degree. With $`B,R=s^{O(1)}`$ this is $`\log^3s\gtrsim n^{1/4}`$, whence the exponent $`1/12`$.

## Part E: why a crossing cannot be shortened (Parts III–IV, summarized)

This is the long part (pages 25–67). I describe its logic and key steps. I did not check every estimate.

**One network versus a sum (Section 3.1).** For a single network the bound is easy. Every straight line cuts wires carrying at least as many bits as the crossing's wires, by rank across the cut. Averaging over lines (Crofton) bounds the length. For a sum, the summand that carries enough bits can vary from line to line.

This is a real obstacle. The same argument works for taxicab distance, and there the statement for sums is false. The crossing identity (Theorem 11.6, proved via Lemma 11.7) writes $`\mathrm{Cr}`$ as $`O(N^2)`$ integer summands, each of rank at most $`2^r`$ across $`\mathsf{ab}|\mathsf{cd}`$ and $`2^{r'}`$ across $`\mathsf{ad}|\mathsf{bc}`$, with $`\sqrt{r^2+r'^2}\le\sqrt{2(n_1^2+n_2^2)}+O(\log N)`$. The proof encodes strings as integer partitions and takes minors of an explicit skew matrix built from Meixner-type polynomials. In a unit square each summand can then be wired along three sides at cost $`3.41n<4n`$. Any proof must therefore use something specific to Euclidean distance.

**Reductions and obstructions (Sections 12–13).** A load $`\sigma`$ reduces to a polytope $`B`$ of loads ($`\sigma\preceq_*B`$) if $`N`$ copies of $`\sigma`$'s wires can be written, modulo integers, up to small error, and with a small fraction of "failing" bundles, as a sum of $`2^{o(N)}`$ networks with loads near $`NB`$ (Definitions 12.1–12.4). The "schemes" carry precisions and counters so that reductions can be substituted into larger networks and composed (Lemmas 12.5, 12.7, 12.13). There are two types: lin, and poly. The poly type allows precision up to $`N^{1+\alpha}`$ and requires explicit, circuit-computable entries, which the final machine needs.

A $`*`$-metric (obstruction) is a function $`\rho`$ on pairs with $`\langle\sigma,\rho\rangle\le\max_{\beta\in B}\langle\beta,\rho\rangle`$ whenever $`\sigma\preceq_*B`$.

> **Theorem 13.4 (Duality).** If $`\langle\sigma,\rho\rangle\le\max_B\langle\beta,\rho\rangle`$ for every $`*`$-metric $`\rho`$, then $`\sigma\preceq_*B`$.

The proof plays a "load game" with a Blackwell-approachability strategy (Lemma 13.3), then uses the game lemma (Lemma 12.13) and limits (Lemma 12.11). Separately, exact reductions from spectral points (Lemma 12.9, via Lemma 11.4, which rests on the Zorn's-lemma construction of Lemma 11.3 in the style of Berkovich) show that every $`*`$-metric is spectral (Lemma 13.2).

**Curvature and the dichotomy.** The parallelogram computation of Section 3.2 is the core. Draw a summand of the crossing identity two ways (Figure 3). Some summand must be at least as long as the crossing in both drawings, so
```math
n_1\|u+v\|+n_2\|u-v\|\le r\|u\|+r'\|v\| .
```
With $`n_i`$ chosen proportional to $`\|u\pm v\|`$, Cauchy–Schwarz and $`r^2+r'^2\le2(n_1^2+n_2^2)`$ give $`\|u+v\|^2+\|u-v\|^2\le2\|u\|^2+2\|v\|^2`$. Substituting $`u\pm v`$ gives the reverse inequality. So a normed obstruction is Euclidean.

The paper turns this into Theorem 11.9: spectral metrics satisfy the Bruhat–Tits CN inequality, i.e. nonpositive curvature. The proof goes through Corollary 11.8 and averaging on grids (Lemma 11.10). Every $`*`$-metric is spectral (Lemma 13.2) and embeds in a Hadamard space whose metric is again a $`*`$-metric (Corollary 13.6, using the extension Lemma 13.5).

> **Theorem 13.7.** If the Euclidean plane is not a $`*`$-metric, every $`*`$-metric satisfies the four-point condition $`|\mathsf{ac}|+|\mathsf{bd}|\le\max(|\mathsf{ab}|+|\mathsf{cd}|,|\mathsf{ad}|+|\mathsf{bc}|)`$, i.e. is a tree metric.

The proof fills a violating quadrilateral with a Lipschitz disc of positive "area" and blows up at a point where segments are almost geodesic. The limit is a $`*`$-metric with a Euclidean norm.

**A counterexample uncrosses (Section 14).** Assume Theorem 7.2 fails (Assumption 14.1: $`\theta\lambda_1\ge L_1+1`$, where $`\lambda_1=\lambda-L_1\lceil\log D\rceil`$). The fixed error of the counterexample must be upgraded to arbitrarily high precision.

The fix is to tile a parallelogram with a $`k\times k`$ grid of crossings, so bits grow like $`k`$ while crossings grow like $`k^2`$. By Lemma 14.3, the terms in which fewer than a $`\theta`$ fraction of the copies use the $`G_i`$ contribute at most $`2^{-R}`$. This is exactly where $`4\Gamma^\theta\delta^{1-\theta}\le1`$ is used. In the remaining terms, each nonzero state saves $`\lambda_1`$ per copy after paying $`L_1\lceil\log D\rceil`$ to broadcast the state along the tree. Averaging gives mean length at most $`kN_1(L_0-\tfrac78)`$. This step uses $`\theta\lambda_1\ge L_1+1`$.

Kirszbraun-type extension into Hadamard spaces (Lemma 14.4) brings the grid networks back to a fixed point set. The result is a lin-reduction that beats Euclidean length (Lemma 14.5). So the plane is not a lin-metric, and duality with the dichotomy gives $`\sigma_\times\preceq_{\mathrm{lin}}B_\times`$. A second, explicit spreading (proof of Proposition 14.2) uses the $`\sqrt2`$ saving of uncrossing a square's diagonals and rounds to a coarse grid of sites. It gives $`\sigma\preceq_{\mathrm{poly}}B_{\le100}`$ with $`\mathrm{len}(\sigma)=120`$. Hence all poly-metrics are tree metrics, and crossings can be removed entirely: $`\sigma_\times\preceq_{\mathrm{poly}}B_\times`$ (Figure 4).

**Cheap rerouting (Section 15).** On the Cayley graph of the unitriangular group $`U_h`$, Lemma 15.1 gives a Poincaré inequality with constant independent of $`h`$. It is cited as known (Stong; Ganguly–Martinelli) and reproved for the needed $`h`$. For a tree metric, Lemma 15.2 projects onto the line: put $`f(a)=\pm|ao|`$, where $`o`$ is the barycentre, with an independent random sign on each branch. This map is 1-Lipschitz, and the expectation of its variance over the signs is at least $`\tfrac18\mathbb E\rho(a,a')^2`$, because each branch carries at most half the first moment. So some choice of signs achieves this. So random pairs are only $`O(\sqrt h)`$ times farther apart than neighbours in root mean square. Cauchy–Schwarz and duality then give Proposition 15.3: any bounded load on $`U_h`$ reduces to a load on the edges with $`\ell_2`$-norm at most $`c_0`$ times larger, with $`c_0`$ independent of $`h`$.

**Regions, partition, and two networks (Sections 16–18).** These sections are summarized here. The wires of an arbitrary bounded-degree network are routed through a tower of graphs related to Kaufman–Oppenheim coset complexes, with $`h`$ edge colours. At each stage the colour with least $`\ell_2`$-traffic is kept, and $`Q_{j,i}\le Q_j/\sqrt h`$ for that colour. Each cluster (a copy of $`U_h`$) is merged into a vertex, and wires are rerouted at cost factor $`O(c_0)`$. With $`1+16c_0^2\le h/16`$ (15.2), the traffic bound halves per stage (Lemma 16.4).

After $`O(\log\log)`$ stages the network is cut into small regions with few bits between them. Inside a region, uncrossings on a convex polygon remove almost all crossings (Lemma 17.3, a potential argument). The triangulation tree then cuts the region into few pieces of only slightly larger degree, recursively (Lemma 17.4). Exceptional outcomes, meaning skipped or failing reroutings, must be rare, and the "tame" condition controls them.

Section 18 replaces the sum over all outcome sequences by just two networks per level, small and large. These sum over outcomes internally and check consistency with a sorting network. After $`r`$ levels only $`2^r`$ networks remain to tabulate.

**Diagonalization (Section 19).** Consider a machine that guesses $`w`$, runs $`\tau=2^\lambda`$ steps, and outputs $`0`$ or $`\pm2^{-X_0}`$. Its value $`\Sigma`$ is the sum of outputs mod 1. The Hopcroft–Paul–Valiant block decomposition writes $`\Sigma`$ as a sum of networks (19.1). The machinery above rewrites it as $`\Sigma^*`$, a sum of "full terms" of at most $`2\mu`$ bits each ($`\mu=\lfloor\tau/\lambda^3\rfloor`$). Each full term is a signed power of 2 times a product of table entries, and $`\Sigma\equiv_{1/4}\Sigma^*`$ (Lemma 19.4).

The tables have length at most $`\sqrt\tau`$ and do not depend on the machine's input. So one can define a machine $`\mathcal M`$ that reads tables $`\xi(\mathcal M,\tau)`$ built from itself, guesses a full term, checks it in $`O(\tau/\lambda^2)`$ steps, outputs its value, and on one extra guess outputs $`\tfrac12`$. Then $`\Sigma=\tfrac12+\Sigma^*`$ (Lemma 19.5). This contradicts $`\Sigma\equiv_{1/4}\Sigma^*`$, and that contradiction proves Theorem 7.2.

## Notes for careful readers

**Arguments I supplied that the paper leaves implicit.**
- Theorem 1.2(b), page 20. Passing from $`G(\chi)\in p^{4N}\mathcal A`$ to "$`G(\chi)`$ is a multiple of $`p^{4N}`$" uses two facts. First, $`1`$ belongs to the $`\mathbb Z[\tfrac12]`$-basis of $`\mathcal A`$, so $`p^{4N}\mathcal A\cap\mathbb Z[\tfrac12]=p^{4N}\mathbb Z[\tfrac12]`$. Second, $`p`$ is odd.
- Corollary 1.3, page 20. The majority-extension property holds because fixing more than half the arguments leaves a multilinear polynomial that is constant on the cube, hence constant everywhere.
- Lemma 9.1(b), page 19. "Degree at most $`N/4`$ in each of $`u,v`$" uses Theorem 8.1(b),(c) with $`A`$ replaced by $`A+vE'`$ and $`A+uS`$, which is allowed because those statements hold for all $`A`$.

**Steps I checked arithmetically.**
- The length savings in Section 2.3 and Lemma 8.2.
- The parameter check $`4\Gamma^\theta\delta^{1-\theta}\le1`$ in the proof of Theorem 8.1.
- The denominator sum $`1542k_0N`$ in Lemma 9.1(c).
- The degree and rank bookkeeping of Theorem 10.1, Steps 3–5, and the constant $`(27/28)^N`$.
- The Chebyshev and Markov constants in Lemmas 12.14–12.15.
- The potential argument of Lemma 17.3, where uncrossing reduces the potential by $`2i_1i_3`$ or $`2i_2i_4`$.
- The final length bound 99.6 against 120 in Proposition 14.2.
- The halving $`Q_{j+1}\le\bar Q_j/2`$ in Lemma 16.4.

**Steps I could not verify in full.**
- The determinant identities of Lemma 11.7 (Steps 2–3: the Schur complement factorization and the symmetry under $`x\mapsto1/x`$).
- The ultrafilter-averaging and concavity argument of Theorem 11.9.
- The blow-up argument of Theorem 13.7.
- The constants in the spectral-gap proof of Lemma 15.1.
- Most of the bookkeeping in Sections 16–19: congestion and error budgets, the explicitness of every scheme, and the running-time accounting of the machine in Lemma 19.5.
- The paper's statement that Lean proofs exist for the main results.

**Slips.** I found nothing that looks like an error. This is not a verification of the proof.
