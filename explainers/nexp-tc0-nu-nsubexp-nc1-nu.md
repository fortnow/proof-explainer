<!-- {"key": "upload-d6938d963b8d", "title": "NEXP ⊄ TC0_nu, NSUBEXP ⊄ NC1_nu", "authors": "Shiva Kintali", "summary": "The paper claims NEXP ⊄ nonuniform TC0 and NSUBEXP ⊄ nonuniform NC1, via Williams' route from faster circuit-analysis algorithms to lower bounds. The new ingredient is a claimed deterministic algorithm that counts satisfying assignments of polynomial-size log-depth circuits in time $`2^{n-\\lfloor\\sqrt n\\rfloor}\\mathrm{poly}(n)`$. It rests on two claims: every such circuit has a short number-on-the-forehead protocol for about $`n^{1/64}`$ players, and sums of products of tables, each table missing one input block, can be computed in time near the output size.", "paper_url": "", "date": "2026-12-26", "model": "claude-opus-5-5"} -->
# NEXP ⊄ TC0_nu, NSUBEXP ⊄ NC1_nu

Shiva Kintali

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is claimed, and what would have to be true

The paper states two theorems (page 4):

> **Theorem 1.1.** NEXP ⊄ TC$`^0_{\mathrm{nu}}`$.

> **Theorem 1.2.** NSUBEXP ⊄ NC$`^1_{\mathrm{nu}}`$.

These classes are defined as follows.

- NEXP is nondeterministic time $`2^{n^a}`$ for some constant $`a`$.
- NSUBEXP is the set of languages lying in $`\mathrm{NTIME}(2^{n^\epsilon})`$ for every $`\epsilon>0`$.
- TC$`^0_{\mathrm{nu}}`$ is the class of languages with polynomial-size, constant-depth circuit families built from unbounded fan-in AND, OR and MAJORITY gates. A different circuit may be used at each input length; this is what "nonuniform" (nu) means.
- NC$`^1_{\mathrm{nu}}`$ is the class of languages with polynomial-size, depth-$`O(\log n)`$ circuit families of fan-in two. Equivalently, it is polynomial-size Boolean formulas.

Section 6 shows that TC$`^0`$ ⊆ NC$`^1`$. Since NSUBEXP ⊆ NEXP, Theorem 1.2 implies NEXP ⊄ NC$`^1`$, which implies Theorem 1.1. Section 8 is therefore a simpler warm-up for the exponential case.

Both statements are long-standing open problems. The strongest separations of NEXP from nonuniform classes that the paper itself cites are Williams' NEXP ⊄ ACC$`^0`$ [34] and its extensions such as [32, 35]; [33] is the earlier paper connecting faster SAT algorithms to lower bounds. A reader should judge the paper by locating the step that carries this jump and checking whether that step is proved. I will be explicit about which steps I checked and which I could not.

The overall plan is Williams' "algorithmic method." That part is well established, and the paper's versions of it look standard. The new content is a single algorithm:

> **Theorem 6.1 (core claim).** For fixed $`A,H`$, the satisfying assignments of an $`n`$-input circuit of size $`(n+1)^A`$ and depth $`H`$ over the TC$`^0`$ basis can be counted deterministically in time $`2^{n-\lfloor\sqrt n\rfloor}\mathrm{poly}(n)`$. The same holds for fan-in-two circuits of depth $`O(\log n)`$.

Everything else in the paper is machinery that turns this algorithm into a lower bound.

## Background: why a fast SAT algorithm gives a lower bound

Suppose every language in NEXP had small circuits of class $`\mathcal C`$. Williams' method then derives a contradiction in three steps.

1. **Easy witnesses.** Under the assumption, every yes-instance of a NEXP verifier has an accepting witness whose bits, as a function of their address, are computed by a small circuit. This is the Impagliazzo–Kabanets–Wigderson lemma, reproved as Lemma 7.3.
2. **Fast verification.** A nondeterministic machine guesses that small witness circuit. It then checks the exponentially long witness by asking whether a certain circuit, which outputs 1 exactly at the index of a failed local test, is unsatisfiable. That circuit has $`n+O(\log n)`$ inputs. A SAT algorithm running in time $`2^{\mu}/\text{(superpolynomial)}`$ on $`\mu`$ inputs therefore speeds up every $`\mathrm{NTIME}(2^n)`$ language to slightly less than $`2^n`$ nondeterministic time.
3. **Hierarchy.** This speedup contradicts the nondeterministic time hierarchy theorem.

This framework is known not to relativize, so the usual barriers do not rule out the strategy in advance. The difficulty has always been the SAT algorithm. For ACC$`^0`$, Williams turned the circuit into a sum of products using the Beigel–Tarui polynomial representation and evaluated it with fast rectangular matrix multiplication. Nothing comparable is known for TC$`^0`$ or NC$`^1`$.

## The obvious approach, and the paper's idea

The obvious approach would be to find a low-degree polynomial representation of NC$`^1`$ circuits, as for ACC$`^0`$. No such representation is known. This is background, not a claim from the paper. The obstacle is not majority itself, which is a symmetric function of linear forms. It is that no low-degree "symmetric function of low-degree polynomials" representation is known for compositions of majority gates, let alone for NC$`^1`$.

The paper replaces polynomials with communication protocols.

- Split the $`n`$ inputs into a public block and $`T\approx n^{1/64}`$ private blocks $`x_1,\dots,x_T`$.
- In the number-on-the-forehead (NOF) model, player $`i`$ sees everything except $`x_i`$, and players write bits on a public board.
- A deterministic protocol with $`p`$ bits produces an exact identity:
```math
F(x,z)=\sum_{\pi\in\{0,1\}^p}\prod_{i=1}^T Y_i(x_{-i},z,\pi),
```
where $`Y_i`$ checks whether player $`i`$'s messages in transcript $`\pi`$ are the ones it would have sent.
- Summing $`F`$ over the public bits $`z`$ is then a sum over an index $`\lambda=(z,\pi)`$ of products of $`T`$ tables, each table missing one block.

For $`T=2`$ this is exactly a rectangular matrix product. For general $`T`$, the paper gives a multiparty analogue (Lemma 5.1) that runs in time near the size of the output table. The savings over brute force come from folding the $`\sqrt n`$ public bits into the summation index.

For this to work, every NC$`^1`$ function must have such a protocol with $`p\le n^{1/3}`$, for $`T\approx n^{1/64}`$ players and every partition of the inputs. That claim is Lemma 3.1, proved in Sections 2–4.

I will present the proof bottom-up: first the identity, then the summation algorithm, then the counting algorithm assuming the protocol exists, then the protocol, and finally the reduction to lower bounds.

## Step 1: From a protocol to an exact sum of products

> **Lemma 3.1 (Constant-height transcripts).** Fix $`h,B`$. Let $`F`$ be an $`n`$-variable tree of height at most $`h`$ with at most $`n^B`$ vertices, whose gates are truth tables of fan-in $`m\le n^{1/10}`$. Let $`T=2^{\lfloor(\log n)/64\rfloor}`$, and partition the inputs into blocks $`x_1,\dots,x_T`$ and a public block $`z`$. For large $`n`$ there is a schedule of $`p\le n^{1/3}`$ public bits, together with checks $`Y_i(x_{-i},z,\pi)\in\{0,1\}`$, such that $`\sum_\pi\prod_i Y_i=F(x,z)`$ over the integers. Compilation and each full check take time at most $`2^{\sqrt n}`$.

Assuming the protocol exists, identity (2) itself is easy (end of Section 3.4).

- Each position of the board has a designated sender, and $`Y_i`$ recomputes every bit that player $`i`$ sends, using $`x_{-i}`$, $`z`$ and the proposed prefix of $`\pi`$.
- One fixed player additionally checks that the final $`T`$ bits, the XOR shares of the output, XOR to 1.
- On a fixed input exactly one transcript is consistent with all senders. Any other transcript fails at its first wrong position.
- So the product of checks is 1 for at most one transcript, and for that one exactly when $`F=1`$.

## Step 2: Summing products in which each factor misses one block

> **Lemma 5.1.** Let $`T=2^t`$, $`x=(x_1,\dots,x_T)`$ with $`x_i\in\{0,1\}^L`$, and let tables $`Y_i(x_{-i},\lambda)\in\mathbb Z/M_0\mathbb Z`$ be given for $`\lambda\in\{0,1\}^b`$. If $`L\ge 2^{16}T^{11}b`$, the full table $`S(x)=\sum_\lambda\prod_i Y_i(x_{-i},\lambda)`$ can be computed in time $`2^{TL}\mathrm{poly}(TL,\log M_0)`$ on a fixed number of tapes.

Brute force costs $`2^{TL+b}`$, so the lemma saves the full factor $`2^b`$.

**The base case (one word).** Suppose for each $`\lambda`$ we have $`f_\lambda(Q)`$ for $`Q\subseteq[l]`$, and $`f_\lambda`$ ignores the coordinates in a set $`S_\lambda`$ of size at least $`s`$. We want $`\sum_\lambda f_\lambda`$.

1. Apply the Möbius transform to $`f_\lambda`$ on the visible coordinates $`[l]\setminus S_\lambda`$. This gives coefficients $`g_\lambda(U)`$, supported on visible sets $`U`$, with $`f_\lambda(Q)=\sum_{U\subseteq Q}g_\lambda(U)`$.
2. Add all the coefficient tables into one table.
3. Apply one zeta transform to that table.

There are at most $`2^{a+l-s}\le 2^l`$ coefficients when $`a\le s`$, so the whole computation is linear in the output size. This is the only place where a factor ignoring part of its input is used directly.

**The case $`T=2`$, worked out.** We want $`S(x_1,y_1)=\sum_\lambda F(y_1,\lambda)G(x_1,\lambda)`$: a $`2^l\times 2^a`$ matrix times a $`2^a\times 2^l`$ matrix, with $`a`$ tiny compared to $`l`$. Fast rectangular multiplication of this shape is known (Coppersmith), so this case is consistent with the literature. The paper's method avoids algebraic matrix multiplication and works as follows.

1. **Selectors.** Choose $`2^a`$ codewords of length $`D=64(a+1)`$ with pairwise Hamming distance at least $`D/4`$. Each codeword picks one element from each of $`D`$ fixed pairs in $`[d]`$, where $`d=2D`$, giving sets $`W_\lambda`$. A set $`C\subseteq[d]`$ is *admissible* if it meets every difference $`W_\mu\setminus W_\lambda`$. The first $`2^r`$ admissible sets, with $`r=d-1`$, are the selectors $`\mathcal C`$. They are indexed by the $`r`$-bit prefix of $`x_1`$.
2. **Interleaving.** Fix $`y_1`$'s prefix in an outer loop. The suffixes of $`x_1`$ and $`y_1`$ are read off a new word $`z`$ of length $`2(l-r)`$ through a string $`B_C`$: $`x_1(e)=z(e,B_C(e))`$ and $`y_1(e)=z(e,1-B_C(e))`$.
3. **Two child sums.** Compute
```math
A(U)=\sum_{\lambda,\,C_1\in\mathcal C:\ C_1\cap W_\lambda=U}F(C_1,\lambda),\qquad
B(V)=\sum_{\lambda,\,C_2\in\mathcal C:\ C_2\setminus W_\lambda=V}G(C_2,\lambda).
```
Each is a one-word instance whose factors ignore positions of $`z`$: $`F`$ never looks at $`x_1`$'s positions.
4. **Ranked subset convolution** (Björklund–Husfeldt–Kaski–Koivisto) at every $`z`$ gives
```math
H(C)=\sum_{U\sqcup V=C}A(U)B(V).
```
5. **Why the two indices agree.** A term pairing left index $`\lambda`$ with right index $`\mu`$ satisfies $`C\subseteq W_\lambda\cup([d]\setminus W_\mu)`$. So $`C`$ misses $`W_\mu\setminus W_\lambda`$. Admissibility forbids this unless $`\mu=\lambda`$.
6. **Correction.** The surviving terms are $`F(C_1,\lambda)G(C_2,\lambda)`$ with $`C_1\cap W_\lambda=C\cap W_\lambda`$ and $`C_2\setminus W_\lambda=C\setminus W_\lambda`$. The term with $`C_1=C_2`$, which forces both to equal $`C`$, is the one we want. The terms with $`C_1\neq C_2`$ are removed by a correction call with index $`(\lambda,C_1,C_2)`$. Its factor $`FG`$ still ignores the positions $`e`$ where $`B_{C_1}(e)\neq B_{C_2}(e)`$, because there the $`x_1`$-position under $`C_1`$ coincides with the $`y_1`$-position under $`C_2`$. The strings $`B_C`$ are chosen pairwise far apart, so at least $`(s-r)/4`$ such positions exist.

I checked this logic step by step and it holds.

**General $`T`$.** Pair the words as $`(x_i,y_i)`$ and form $`K/2`$ interleaved words. Each new factor still ignores a common set of positions of its own word. Recurse $`t=\log T`$ times.

- Index lengths grow by $`a_{i+1}=a_i+2r_i`$, and omission sizes shrink by $`s_{i+1}=(s_i-r_i)/4`$.
- The hypothesis $`L\ge 2^{16}T^{11}b`$ is what keeps $`s_i/a_i\ge 2^{14}`$ through all levels. I rechecked the inequality chain on pages 22–23.
- The children of a node have total output size exactly $`5Q_0`$, where $`Q_0`$ is the node's own output size. Over $`t`$ levels this costs a factor $`5^t=T^{\log 5}`$, which is polynomial.

The fixed-tape implementation (pages 23–24) uses sorting and merge passes; I only skimmed it.

## Step 3: The counting algorithm (Theorem 6.1), assuming Lemma 3.1

**Reducing to a wide tree** (Section 6, pages 25–26).

1. Each majority gate is replaced by a carry-save adder tree followed by a comparator, giving depth $`O(\log n)`$. This also shows TC$`^0`$ ⊆ NC$`^1`$.
2. The fan-in-two, depth-$`O(\log n)`$ circuit is unfolded into a tree with polynomially many leaves.
3. Groups of $`\lfloor(\log n)/10\rfloor`$ layers are collapsed into single truth-table gates of fan-in at most $`n^{1/10}`$. The result has constant height $`h`$.

**Parameters.** Take $`s=\lfloor\sqrt n\rfloor`$ public bits $`z`$, $`T=2^{\lfloor(\log n)/64\rfloor}`$, $`L=\lfloor(n-s)/T\rfloor`$, and a leftover block $`u`$ of fewer than $`T`$ bits that is handled by an outer loop. For each $`u`$, set $`\lambda=(z,\pi)`$, so $`b=s+p\le 2\sqrt n`$. By identity (2),
```math
\sum_{z,\pi}\prod_i Y_{i,u}(x_{-i},(z,\pi))=\sum_{z\in\{0,1\}^s}F(x,z,u).
```

**Applying Lemma 5.1.** The hypothesis holds because $`L=\Theta(n^{63/64})`$ while $`T^{11}b\le 2n^{43/64}`$. The modulus $`2^{b+2}`$ exceeds every possible sum, so the residues are the true integers.

**Time.**

- Building the tables costs $`T\,2^{n-L+p+\sqrt n}\mathrm{poly}(n)`$, which is far below $`2^{n-s}`$.
- Lemma 5.1 costs $`2^{TL}\mathrm{poly}(n)`$ per $`u`$, so $`2^{n-s}\mathrm{poly}(n)`$ in total.
- Summing the output table over $`x`$ and $`u`$ gives the count.

I verified this accounting. Given Lemmas 3.1 and 5.1, Theorem 6.1 follows.

## Step 4: The protocol (Lemma 3.1), where the novelty lies

**Why this lemma is the hard part.**

- For $`h\le 3`$ the tree depends on at most $`m^3\le n^{3/10}<n^{1/3}`$ input bits. Two players can simply announce all of them.
- The lemma has content only for larger constant height, that is, for genuine formulas of size $`n^c`$.
- The standard NOF technique handles polynomials of degree below the number of players: each monomial misses at most $`d`$ blocks, so some player sees it. Here the gates have degree up to $`n^{1/10}`$, far more than the $`n^{1/64}`$ players.
- If the lemma is true, every NC$`^1`$ function, under every partition into about $`n^{1/64}`$ blocks, is a disjoint union of at most $`2^{n^{1/3}}`$ cylinder intersections. The NOF protocols for general circuit classes I know of (Håstad–Goldmann, and the Beigel–Tarui route for ACC$`^0`$) need more players than the degree of a polynomial representation, which is polylogarithmic. Lemma 3.1 goes far beyond them.

**The strategy.** The protocol keeps each gate value as an XOR of one local share per player, level by level up the tree. It needs two tools.

**Tool 1: the referee identity (Section 2).**

> **Lemma 2.3.** Let $`x,y_1,\dots,y_k`$ have length $`\lambda\le n^{1/8}`$. There are bilinear maps $`A,A'`$ with at most $`\lambda U`$ outputs, where $`U=n^{o(1)}`$ and $`k\le U`$, such that for all masks $`w,w_i`$,
> ```math
> [x,y]\subseteq [y,\zeta,(\zeta_i)_i]+\sum_{i=1}^k [x,w,w_*,y_{-i}],
> ```
> where $`\zeta=w+A(x,y)`$, $`\zeta_i=w_i+A'(y_i,(x,w))`$, and $`[\cdot]`$ denotes all Boolean functions of the listed bits.

In words: any function of $`(x,y)`$ splits into one function for a "referee" who sees $`y`$ and masked bilinear data, plus one function for each player $`i`$, who sees everything except $`y_i`$.

The simplest case shows the mechanism. With $`A(x,y)=xy`$ on single bits,
```math
xy=\zeta+w,
```
where the referee computes $`\zeta`$ and a player who knows the mask computes $`w`$. The difficulty is to handle all high-degree monomials while $`A`$ has only near-linear output length.

- **Lemma 2.1** constructs such maps from polynomial multiplication combined with derivative operators on "sections." It proves a property called *goodness at $`\gamma-1`$*: after multiplying $`x_iy_j`$ by any $`\gamma-1`$ further $`y`$-bits, the result is visible plus a part of low $`y`$-degree.
- **Lemma 2.2** upgrades goodness to *exposure*: every monomial $`x^Iy^S`$ with $`|S|\ge g|I|`$ equals a visible function plus a part of $`y`$-degree at most $`(1-1/g)|S|`$. The proof uses a linear code and a decoding table.
- **Lemma 2.3** then reduces any monomial by a branching procedure:
  - If $`|S|\ge 3g|T|`$, substitute for the mask and apply exposure for $`A`$. The $`y`$-degree drops by a factor $`1-1/G`$.
  - Otherwise, choose an unused player with a small share of $`S`$ and apply exposure for $`A'`$, which lowers the degree in $`v=(x,w)`$.
  - Counting branches shows that $`k=2B_0^2`$ players suffice.

I checked the inequalities in the proof of Lemma 2.3 and they hold, given exposure. I could not verify Lemma 2.1 (see the notes).

**Tool 2: splitting short lists (Section 3.2).** Players are grouped into nested teams. A team's view is the intersection of its members' views. Each team's polynomial is split by interpolation as $`P_\tau=v_\tau\cdot C+P^\bullet_\tau`$. Here $`C`$ is a polynomial list common to all teams, $`v_\tau`$ is a team-specific vector, and $`P^\bullet_\tau`$ is visible throughout team $`\tau`$. Applying Lemma 2.3 repeatedly at constant depth halves the number of members who miss each monomial, until no monomial is missed. The result: after $`qm\,n^{o(1)}`$ broadcast bits, any function of any short list becomes an XOR of local functions. I followed the invariant at the level of the outline, including the halving of miss counts. I did not check every length and degree bound.

**One gate level (Section 3.3).**

- Gate occurrences ("rows") are labelled by $`\kappa`$-tuples $`\zeta`$ of low-degree polynomials over a field $`K`$.
- Players are labelled by tuples $`(c,f)`$.
- For each $`r`$-subset $`S`$ of label coordinates and each root $`b\in E`$, a team $`U_b(S,s)`$ consists of the labelled players $`(c,f)`$ for which, at some chosen point $`\beta`$, the packed difference $`H_S(f)(Y,\beta)-H_S(s)(c,Y,\beta)`$ is nonzero in $`E[Y]`$ and vanishes at $`Y=b`$. The nonzero requirement is what limits each player to at most $`J(v-1)`$ teams, and hence what bounds the miss counts in the child calls.
- A child call computes shares $`\sigma_{S,b}`$ of each argument value, one per team.

To recover a row's argument $`a_\zeta`$ from these shares, the paper uses the following identity.

> **Lemma 4.1 (Disjoint matching identity).** Let $`D`$ be a power of two and $`\kappa=rD+D-1`$. There are coefficients $`g_{\mathcal M}\in\mathbb F_2`$, indexed by sets $`\mathcal M`$ of $`D`$ pairwise disjoint $`r`$-subsets of $`[\kappa]`$, such that
> ```math
> G(z,\alpha)=\sum_{\mathcal M}g_{\mathcal M}\,\alpha^{[\kappa]\setminus\bigcup\mathcal M}\prod_{S\in\mathcal M}z_S
> ```
> satisfies $`G((z_S+\sigma\alpha^S)_S,\alpha)+G(z,\alpha)=\sigma\alpha^{[\kappa]}`$.

**Checking the algebra.** Expand the product. A term keeps $`z_S`$ for the slots in some $`\mathcal L\subseteq\mathcal M`$, and the remaining slots contribute $`\sigma\alpha^S`$. The $`\alpha`$-exponent is then $`[\kappa]\setminus\bigcup\mathcal L`$, which depends only on $`\mathcal L`$. So the identity follows from
```math
\sum_{\mathcal M\supseteq\mathcal L}g_{\mathcal M}=[\mathcal L=\emptyset]\qquad\text{for all }|\mathcal L|<D.
```
Such $`g`$ exist by building weights on ordered matchings level by level, filling cycles in a colored matching complex (Lemmas 4.2 and 4.3). Because $`D`$ is a power of two, $`\binom Dj`$ is even for $`0<j<D`$.

**A concrete case:** $`r=1`$, $`D=2`$, $`\kappa=3`$, with all $`g=1`$, so
```math
G=\alpha_3z_1z_2+\alpha_2z_1z_3+\alpha_1z_2z_3.
```
Replace each $`z_i`$ by $`z_i+\sigma\alpha_i`$.

- The cross terms appear in pairs and cancel; for example, $`\sigma\alpha_1\alpha_3z_2`$ appears twice.
- The $`\sigma^2`$ terms give $`3\sigma\alpha_1\alpha_2\alpha_3`$, which equals $`\sigma\alpha_1\alpha_2\alpha_3`$ over $`\mathbb F_2`$ (using $`\sigma^2=\sigma`$ for a bit).

So $`G'+G=\sigma\alpha_1\alpha_2\alpha_3`$, as claimed.

**How the identity is used.**

- Set $`\alpha_j=\mathbf 1[\zeta_j=\zeta'_j]`$.
- Let $`z_S`$ be the sum of the shares $`\sigma_{S,b}(\zeta')`$ over the roots $`b`$ where the packed labels of $`\zeta`$ and $`\zeta'`$ agree.
- Let $`z'_S=z_S+a_{\zeta'}\alpha^S`$.

Summing (3) over source rows gives
```math
a_\zeta=\sum_{\zeta'}G(z,\alpha)+\sum_{\zeta'}G(z',\alpha),
```
which is equation (4). It holds because only $`\zeta'=\zeta`$ has $`\alpha^{[\kappa]}=1`$.

The two sums are handled differently.

- **First sum.** It is published directly. Each product of $`D`$ shares has a common viewer, obtained by choosing a label whose difference polynomial is $`Y-b_S`$ in every slot. I checked this.
- **Second sum.** Its terms are assigned to evaluation points $`\beta`$, grouped into "projected teams," and split by the short-list construction. At most $`D(d-1)`$ projected teams miss each product. I checked this membership argument at the outline level.

The gate's truth table is then expanded in an indicator basis. Each resulting product of $`J`$ local terms has a common viewer, found by choosing $`c`$ with a prescribed value of $`\theta(c)`$.

Section 3.4 counts the public bits as $`n^{1/10+2\delta+1/100+o(1)}<n^{1/3}`$. I checked the exponent arithmetic for the key counts.

## Step 5: From counting to Theorem 1.1 (Sections 7–8)

**Lemma 8.1: local trace verification.** An accepting run of length $`U=2^m`$ is encoded as follows.

- One chronological record per step, listing states, head positions, and symbols read and written.
- For each tape, a copy of these records sorted by (address, time). Each read must match the previous write to that address, or the initial symbol if there is none.
- A Beneš-style rearrangeable network, with one switch bit per switch, certifying that the sorted list is a permutation of the chronological records.

Every test reads $`\mathrm{poly}(n+m)`$ bits and is indexed by $`m+O(\log(n+m))`$ bits. The routing argument, based on alternating colourings of even cycles, is the standard one.

**Lemmas 7.1–7.3: small witnesses.** These follow the Impagliazzo–Kabanets–Wigderson proof.

- Assume NEXP ⊆ P/poly, and suppose some yes-instances $`w_n`$ have only hard witnesses.
- Choose a PSPACE language $`H`$ of high circuit complexity.
- Shamir's protocol (Lemma 7.1) has an honest prover in PSPACE ⊆ NEXP, so under the assumption the prover is a small circuit.
- A hard witness table, used through a Nisan–Wigderson generator with Sudan–Trevisan–Vadhan list decoding (Lemma 7.2), derandomizes the verifier.
- So with $`w_n`$ as advice, a NEXP machine decides $`H`$ at infinitely many lengths, giving small circuits for $`H`$. This is a contradiction.

These lemmas reprove cited results, and I saw nothing unusual in them.

**Lemma 8.2: speedup.** Assume NEXP ⊆ TC$`^0`$. Take a language in $`\mathrm{NTIME}(2^n)`$ decided by a machine $`M`$.

1. Guess a witness circuit $`D_x`$.
2. Form the circuit $`C(i)`$ that outputs whether test $`i`$ fails on $`D_x`$. It has polynomial size but large depth, so Theorem 6.1 does not apply to it directly.
3. Use the hypothesis again. Circuit evaluation is in P ⊆ NEXP, so some constant-depth $`J(i,g)`$ outputs gate $`g`$ of $`C`$ on input $`i`$. Guess $`J`$.
4. Form
```math
B(i)=J(i,g_{\mathrm{out}})\vee\bigvee_g[\text{gate }g\text{ inconsistent with its inputs under }J].
```
$`B`$ has constant depth.
5. By induction over the gates in order, $`B`$ is unsatisfiable exactly when $`J`$ is correct everywhere and every test passes.
6. Theorem 6.1 on $`\mu=n+O(\log n)`$ inputs runs in time $`2^{n-\sqrt n+O(\log n)}\le 2^{n-\lfloor n^{1/3}\rfloor}`$.

This is where the hypothesis enters, twice:
- Through NEXP ⊆ P/poly (Lemma 7.3), it supplies a polynomial-size witness circuit $`D_x`$. This circuit need not have low depth.
- Through NEXP ⊆ TC$`^0`$ applied to circuit evaluation, it supplies the constant-depth helper $`J`$ for the gates of $`C`$. This absorbs the depth of both $`D_x`$ and the local test.

**Lemma 8.3: hierarchy.** This is delayed diagonalization in the style of Seiferas–Fischer–Meyer and Žák, using rapidly growing endpoints $`a_{i+1}=2^{2^{a_i^2}}`$. At the endpoints the machine runs a brute-force complement over all branch histories. The polynomial simulation overhead fits within $`2^n`$ because $`t(n)=2^{n-n^{1/3}}`$. Combining Lemmas 8.2 and 8.3 gives Theorem 1.1.

## Step 6: The subexponential version (Section 9, summarized)

Under NSUBEXP ⊆ NC$`^1`$, the helper circuit's depth is $`O(J(n)\log n)`$ for a slowly growing $`J(n)`$, so the SAT algorithm must run with a growing depth parameter.

- **Lemma 9.1** makes every threshold in Sections 2–6 computable from the depth parameter $`k`$, through a function $`H(k)`$.
- **Section 9.2** defines a clock $`a(n)=\lfloor n^{1/J(n)}\rfloor`$ that grows slower than any $`n^\epsilon`$ and respects these thresholds.
- **Lemma 9.2** proves the witness lemma at this clock by padding queries to the honest strategy.
- **Section 9.4** reruns the speedup and the diagonalization with $`k=J(n)^3`$.

I read this section for structure only.

## What I checked and what I summarized

**Checked:**

- Identity (2).
- The $`T=2`$ logic and the recursion bounds of Lemma 5.1.
- The accounting in Theorem 6.1.
- The inequalities in Lemma 2.3, given Lemma 2.2.
- The algebra of Lemma 4.1 and its example.
- The viewer arguments in Section 3.3 at the outline level.
- The overall structure of Sections 7–8.

**Summarized without checking in detail:** Lemma 2.1, Lemma 4.3, the bookkeeping in Section 3.2, the tape implementation of Lemma 5.1, and Section 9.

## Notes for careful readers

1. **Lemma 2.1 (pages 5–8) is not verified here, and everything downstream depends on it.** I could not follow three parts of it:
   - The "section induction": the claim that products of $`(j+1)`$-sections are fixed combinations of derivative products that are already known to be good.
   - How the goodness parameter compounds to $`\gamma=(2N)^{128b\lceil\log q\rceil}`$.
   - The claim that the determinant-step hypotheses hold uniformly for every section.

   If Lemma 2.1 fails, Lemma 2.3 has no proof, and neither does Lemma 3.1.

2. **The strength of Lemma 3.1 (page 11).** The lemma asserts that every polynomial-size formula, under every partition into about $`n^{1/64}`$ blocks, has an NOF protocol with at most $`n^{1/3}`$ bits. This is the entire new complexity-theoretic content: The reduction in Sections 7–8 is of a familiar kind. Lemma 5.1 is new for general $`T`$, but I checked its logic (see note 4). The proof of Lemma 3.1 in Sections 3.2–3.3 is compressed. In particular, I did not verify:
   - That all list lengths stay below $`n^{1/8}`$ through every merge (page 13).
   - That every recursive call meets the player-count and miss-count requirements uniformly (Section 3.4).

   A careful independent check of this lemma alone would settle most of the question.

3. **The effective referee search (Section 3.1)** only finds maps whose existence Lemma 2.3 guarantees. It adds no evidence for that existence; it only makes the protocol computable once existence is granted.

4. **Lemma 5.1 is consistent with known results.** For $`T=2`$ it amounts to multiplying an $`N\times N^{\alpha}`$ matrix by an $`N^{\alpha}\times N`$ matrix in time $`\tilde O(N^2)`$ for tiny $`\alpha`$, which is consistent with Coppersmith's rectangular multiplication. For $`T\ge 3`$ I know of no comparable known result. For that case the only evidence is the recursion argument checked in Step 2, not agreement with the literature. I found no problem in it, but I did not verify the multi-tape implementation (pages 23–24).

5. **No slips found in the parts I checked.** The arithmetic constants I recomputed all hold: Lemma 2.1's Markov bound, Lemma 2.2's code bound, Lemma 5.1's bound $`s_i/a_i\ge 2^{14}`$, and the exponents in Theorem 6.1. This is not a verification of the proof. The decisive steps, Lemma 2.1 and the protocol construction of Section 3, remain unchecked here.
