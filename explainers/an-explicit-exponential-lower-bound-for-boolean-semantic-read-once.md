<!-- {"key": "upload-c280af0c7143", "title": "An Explicit Exponential Lower Bound for Boolean Semantic Read-Once Nondeterministic Branching Programs", "authors": "Chengyao Xiao, Leyu Huang", "summary": "The paper constructs an explicit Boolean family $`f_N`$, a parity check combined with a shift-operator interpolation test. It shows that any sound nondeterministic branching program with at most $`2^{4u}`$ states, where $`u=\\lfloor (N-1)/M\\rfloor`$, can accept at most a $`2^{-16u}`$ fraction of the positive inputs along walks that read each data bit once. So every semantic (weakly) read-once 1NBP for $`f_N`$ needs more than $`2^{\\lfloor N/M\\rfloor}`$ states. The core is a slice bound for sensitive, grid-free predicates. Walks are cut into eight segments and spliced. A polynomial-method count discards inputs whose partial certificates are rare. On the remaining inputs, grid-freeness yields a multiplicity cap, and a 513/512 density-increment argument then closes the count.", "paper_url": "", "date": "2026-12-24", "model": "claude-opus-5-5"} -->
# An Explicit Exponential Lower Bound for Boolean Semantic Read-Once Nondeterministic Branching Programs

Chengyao Xiao, Leyu Huang

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and in what model

**Programs.** A directed NBP (Definition 1, page 2) has a state set $`Q`$ with a start and an accept state. It has free edges and test edges $`(a,i,c,b)`$ meaning "go from $`a`$ to $`b`$ if $`w_i=c`$". Cycles are allowed. A walk on input $`w`$ is a path whose tests are all consistent with $`w`$. Its *test mask* is the set of coordinates it tests. The program is *sound* for $`F`$ if every accepting walk on $`w`$ forces $`F(w)=1`$. This is a condition on all walks, with no read-once restriction. An accepting walk is *read-once on* a coordinate set $`X`$ if it tests each coordinate of $`X`$ at most once.

Two facts are used constantly (page 3):

- **Exchange.** A walk on $`w`$ with mask $`U`$ is also a walk on any $`w'`$ that agrees with $`w`$ on $`U`$.
- **Concatenation.** Walks compose.

Jukna's weakly read-once 1NBP is acyclic and computes $`F`$, and every *consistent* start-to-accept path in it tests each variable at most once; inconsistent paths are unrestricted. Such a program is sound for $`F`$, and every positive input has an accepting walk that is read-once on every coordinate set. That implication is all the lower bound needs.

**The function** (Section 2.1, page 3). The constants are
```math
P=2^{42},\quad C=(2P-1)\cdot 8P=2^{88}-2^{45},\quad r=2^{100},\quad D=r^2=2^{200},\quad M=D(4+64DC)+64C .
```
For $`N\ge 2M+1`$, put $`u=\lfloor (N-1)/M\rfloor\ge 2`$, $`p=(N-1)\bmod M`$, $`m=64Cu`$ and $`\ell=4u`$. The input splits into four parts:

- a data word $`x\in\{0,1\}^m`$;
- $`D`$ coefficient rows $`a_0,\dots,a_{D-1}\in\{0,1\}^{\ell+Dm}`$;
- $`p`$ padding bits;
- one check bit.

The shift operator acts on streams $`s:\mathbb{N}\to\mathbb{F}_2`$ by
```math
(A_x s)(t)=\bigoplus_{i=0}^{m-1} x_i\, s(t+i).
```
Then $`f_N(w)=1`$ iff two conditions hold:

1. the XOR of all $`N`$ bits is 0, and
2. the first $`\ell`$ bits of $`\sum_{j<D} A_x^j a_j`$ vanish.

> **Theorem 3.** Let $`G`$ be a directed NBP over $`\{0,1\}^N`$ with $`S`$ states that is sound for $`f_N`$. Let $`X`$ be the number of positive inputs having at least one accepting walk that reads no data coordinate twice, and let $`Y=|f_N^{-1}(1)|`$. If $`S\le 2^{4u}`$, then $`X/Y\le 2^{-16u}`$. Consequently, if every positive input has such a walk, then $`S>2^{4u}\ge 2^{\lfloor N/M\rfloor}`$.

Rows, padding and the check bit may be reread arbitrarily, and alternative walks are unconstrained. The constant $`M`$ has about 149 decimal digits, so this is $`2^{\Omega(N)}`$ only with an extremely small constant. The paper places the result against Jukna's Research Problem 16.12 and the 3-ary bound of Cook, Edmonds, Medabalimi and Pitassi. Those results are cited, not reproved. Proposition 4 notes that $`f_N`$ is in L and in logspace-uniform $`\mathrm{AC}^0[2]`$.

## Why the standard approach breaks, and the idea that replaces it

The textbook rectangle argument for read-once programs cuts each accepting path at a middle state $`q`$. Suppose $`x`$ and $`y`$ both pass through $`q`$, $`x`$ reads the set $`U_x`$ before $`q`$, and $`y`$ reads $`U_y`$ before $`q`$. One then splices $`x`$'s first half with $`y`$'s second half.

When the order of reads is fixed, $`U_x=U_y`$, and the spliced inputs form a combinatorial rectangle. In the semantic setting the sets differ from input to input. To recover a rectangle one fixes $`U`$ as well, which costs a factor of about $`\binom{n}{n/2}\approx 2^n`$. Over a binary alphabet that factor swamps everything: the trivial bound is already $`2^n`$. Cook et al. beat it only for $`|\Sigma|\ge 3`$.

The paper's idea is to avoid paying for the support. It shows instead that, after cheap filtering, the supports carry almost no extra information. The argument has four layers.

1. **Splicing.** Cut each read-once accepting walk into eight segments and fix the seven internal states. Any two inputs with the same states can be spliced segment by segment. Soundness, which covers all walks including non-read-once ones, forces the spliced word to be accepted.
2. **Tags as certificates.** Because the predicate is *sensitive* (no two positive inputs at Hamming distance 1), splicing makes the pair "support plus values on the support" (the *tag*) an exact certificate. The tag bucket is a subcube intersected with the input set.
3. **Rare tags are few.** A triangular-matrix rank argument (the polynomial method) shows that few inputs lie in small tag buckets.
4. **Common tags give structure.** On inputs whose tags are common, grid-freeness forces each class of half-supports to have few projections. This caps how many inputs share a given pair of quarter-supports $`(A(x),B(x))`$.

These layers bound $`|E|`$ by roughly $`\#\{A\text{-supports}\}\cdot\#\{B\text{-supports}\}\cdot 2^{O(g)}\approx 2^{n+O(g)}`$. This is only slightly worse than trivial. A density-increment argument then multiplies the bound by $`2^{-\Omega(n)}`$. It uses a third disjoint support $`C`$ to guarantee a coordinate where both $`A`$ and $`B`$ are non-negligible, and the gain beats the $`2^{O(g)}`$ loss.

The function $`f_N`$ is designed so that every slice obtained by fixing the non-data bits has two properties. The parity bit makes it sensitive. Exact interpolation in the shift operators, together with a union bound over random rows, makes it $`r\times r`$ grid-free for almost all row arrays.

## Part I: what the function provides (Section 3, pages 4–5)

**Grid-freeness** (Definition 2). Here $`\mathrm{patch}(u,y,z)`$ is the word equal to $`y`$ on the mask $`u`$ and to $`z`$ off $`u`$. A predicate $`F`$ is $`r\times r`$ grid-free if the following holds for every mask $`u`$. Take any sets $`L`$ of words supported in $`u`$ and $`R`$ of words supported in $`\bar u`$ with $`F(\mathrm{patch}(u,y,z))=1`$ for all $`(y,z)\in L\times R`$. Then $`|L|<r`$ or $`|R|<r`$.

> **Lemma 5.** $`A_xA_y=A_yA_x`$, and if $`x\ne y`$ then $`A_x+A_y`$ is surjective on $`\mathbb{F}_2^{\mathbb{N}}`$.

Here $`\mathbb{F}_2^{\mathbb{N}}`$ is the space of infinite streams $`s:\mathbb N\to\mathbb F_2`$, as in Section 2.1 and the proof of Lemma 6.

Commutativity follows by swapping the two finite sums. For surjectivity, first note that $`A_x+A_y=A_{x\oplus y}`$, since $`A_x`$ is linear in $`x`$. Let $`k`$ be the top index of $`x\oplus y`$. Then
```math
\big((A_x+A_y)s\big)(t)=s(t+k)\oplus\bigoplus_{i<k}(x_i\oplus y_i)s(t+i).
```
Hence $`s(t+k)`$ can be solved for successively.

> **Lemma 6.** For pairwise distinct $`x^{(1)},\dots,x^{(d)}`$ and any targets $`y^{(c)}\in\{0,1\}^\ell`$, there are rows with $`\sum_{j<d}A_{x^{(c)}}^j a_j`$ equal to $`y^{(c)}`$ on the first $`\ell`$ bits, for all $`c`$. For uniformly random rows with $`D\ge d`$, the probability that all $`d`$ points pass the zero test is exactly $`2^{-\ell d}`$.

The case $`d=2`$ already contains the whole idea. We need
```math
a_0+A_{x^{(1)}}a_1=Y^{(1)} \quad\text{and}\quad a_0+A_{x^{(2)}}a_1=Y^{(2)}.
```
Adding the two equations gives $`(A_{x^{(1)}}+A_{x^{(2)}})a_1=Y^{(1)}+Y^{(2)}`$. This is solvable by Lemma 5, and then $`a_0=Y^{(1)}+A_{x^{(1)}}a_1`$.

The general case is Lagrange-style induction. Write the target polynomial as
```math
s+(X+A_z)Q(X),
```
where $`Q`$ interpolates the solutions $`v^{(c)}`$ of $`(A_{x^{(c)}}+A_z)v^{(c)}=Y^{(c)}+s`$. Commutativity is what lets one evaluate a product of stream-coefficient polynomials at an operator. Characteristic 2 makes $`A_z+A_z=0`$.

Output bit $`t<\ell`$ of $`A_x^ja_j`$ reads only indices below $`\ell+dm`$, so truncation to the row length is harmless. The map from rows to the $`\ell d`$ test bits is linear and surjective, so all fibers have equal size.

**Counting positives** (eq. (4)). For fixed $`x`$ and padding, the zero test is a surjective linear condition on the first $`\ell`$ bits of $`a_0`$. Exactly one value of the check bit then makes the parity even. Writing $`A=2^{D(\ell+Dm)}`$ for the number of row arrays, this gives
```math
2^\ell Y=A\cdot 2^p\cdot 2^m.
```

> **Lemma 7.** Call a row array bad if its zero test accepts a whole $`r\times r`$ grid in $`\{0,1\}^m`$. Then $`B_{\rm bad}\,2^{64u}\le A`$.

An $`r\times r`$ grid has $`r^2=D`$ distinct points. It is specified, with overcounting, by a mask and $`2r`$ words, giving at most $`2^{m+2mr}`$ grids. By Lemma 6 each grid survives with probability $`2^{-\ell r^2}`$, so a union bound gives $`B_{\rm bad}2^{\ell r^2}\le 2^{m+2mr}A`$. What remains is the arithmetic $`m+2mr+64u\le 4ur^2`$. Dividing by $`u`$, it becomes $`64C+128Cr+64<2^{195}<2^{202}=4r^2`$.

**The slice.** Fix the rows, padding and check bit. Turn satisfied tests on these bits into free edges and delete falsified ones. The resulting program has the same states, is sound for the restricted predicate, and keeps every walk that was read-once on $`x`$ read-once. The restricted predicate is sensitive, because flipping one data bit flips the parity. If the row array is good, the slice is $`r\times r`$ grid-free: an accepted grid would in particular pass the zero test.

## Part II: the slice bound (Section 4)

> **Lemma 15.** Let $`b\ge 100`$, $`n=Cb`$ and $`r\le 2^{16Pb}`$. Let $`F:\{0,1\}^n\to\{0,1\}`$ be sensitive and $`r\times r`$ grid-free, and let $`G`$ be a sound directed NBP for $`F`$ with $`S`$ states. Then at most $`S^7 2^{n-b+4}`$ inputs of $`F^{-1}(1)`$ have a read-once accepting walk.

The parameters (page 9) are
```math
L=8Pb,\ n=(2P-1)L,\ q=\tfrac n4,\ g=f=2L,\ h=e=\tfrac n2-g,\ k=j=(P-1)L,\ s=2^{n-b},\ t=\tfrac{n}{65536},\ M_0=2^{n-b-12t}.
```
Since $`8P=2^{45}`$, $`65536`$ divides $`n`$, so all of these are integers. Throughout, $`r\le 2^g`$.

### II.1 Segments and splicing (Step 1)

Fix one read-once accepting walk for each counted input $`x`$. This walk tests every coordinate. Otherwise, flip an untested coordinate: by Exchange the walk still accepts, so by soundness the flipped word is positive, which contradicts sensitivity. The walk therefore tests each of the $`n`$ coordinates exactly once.

Cut it by test count into eight consecutive segments $`0,\dots,7`$ of sizes
```math
g,\ q-g,\ g,\ q-g,\ g,\ q-g,\ g,\ q-g,
```
which sum to $`4q=n`$. Record the cut states $`\sigma=(q_1,\dots,q_7)`$ and the map $`\pi_x:[n]\to\{0,\dots,7\}`$ sending each coordinate to the segment that tests it. There are at most $`S^7`$ signatures. Fix $`\sigma`$ and let $`E_\sigma`$ be the inputs with that signature. The goal is
```math
|E_\sigma|\le 9\cdot 2^{n-b}.
```

For $`T\subseteq\{0,\dots,7\}`$, let $`Z_T(x)`$ be the set of coordinates tested in the segments of $`T`$. The paper's key property is that, for all $`x,y\in E_\sigma`$ and all $`z`$,
```math
z=x \text{ on } Z_T(x) \ \text{ and } \ z=y \text{ off } Z_T(y)\ \Longrightarrow\ F(z)=1 .
```
The paper calls this $`\mathrm{Mixes}(F,E_\sigma,Z_T)`$.

The proof is direct. For $`i\in T`$, $`x`$'s segment $`i`$ runs from $`q_i`$ to $`q_{i+1}`$ on $`z`$ by Exchange. For $`i\notin T`$, $`y`$'s segment $`i`$ does the same, because $`y`$'s segment-$`i`$ coordinates lie off $`Z_T(y)`$. Concatenating the eight pieces gives an accepting walk on $`z`$. The spliced walk need not be read-once, and that is harmless: soundness alone gives $`F(z)=1`$.

This is the only place the program enters. Everything after it is about a family of sets with the Mixes property.

### II.2 Tags are exact certificates (Lemma 10)

The tag of $`x`$ under a support map $`T`$ is $`\mathrm{tag}_T(x)=(T(x),\,T(x)\wedge x)`$, the support together with $`x`$'s values on it.

> **Lemma 10.** Let $`F`$ be sensitive with $`\mathrm{Mixes}(F,\mathcal X,T)`$. (1) If $`x,y\in\mathcal X`$ agree on $`T(x)`$, then $`\mathrm{tag}_T(x)=\mathrm{tag}_T(y)`$. (2) Hence, if $`|T|\le q`$, each realized tag $`(u,v)`$ has a conjunction $`\bigwedge_{u_i=1}(x_i=v_i)`$ of width at most $`q`$ that holds on $`x\in\mathcal X`$ exactly when the tag equals $`(u,v)`$.

For (1), suppose $`j\in T(y)\setminus T(x)`$. Let $`z`$ be $`y`$ with bit $`j`$ flipped. Then $`z`$ agrees with $`x`$ on $`T(x)`$, because $`j\notin T(x)`$ and $`x=y`$ there. It agrees with $`y`$ off $`T(y)`$, because $`j\in T(y)`$. Mixes gives $`F(z)=1`$; applying Mixes to the pair $`(y,y)`$ gives $`F(y)=1`$. This contradicts sensitivity, so $`T(y)\subseteq T(x)`$. Now $`x`$ and $`y`$ also agree on $`T(y)`$, so the same argument with the roles swapped gives equality. Part (2) is immediate from (1).

### II.3 Rare tags are few (Lemma 8, Corollary 9)

> **Lemma 8.** Let $`\mathcal C_1,\dots,\mathcal C_s`$ be disjoint, each of size at most $`2^e`$. Suppose each $`\mathcal C_i`$ has a conjunction of width at most $`q`$ that is 1 on $`\mathcal C_i`$ and 0 on all earlier classes. With $`M_{\rm tot}=\sum|\mathcal C_i|`$, for every $`k\ge 0`$,
```math
2(k+1)\big(M_{\rm tot}-V(n,k)\big)_+\le (2q+e)M_{\rm tot},\qquad V(n,k)=\textstyle\sum_{i\le k}\binom ni .
```

The proof gives each point its own short certificate, with average width at most $`q+e/2`$, arranged so that the certificates are triangular.

*Short certificates.* Inside each class, build a decision tree on the points. At each internal node, send the larger child left. Let $`w(x)`$ be the number of right ("minority") turns on $`x`$'s path. Induction gives $`4^{\sum_x w(x)}\le c^c`$ for a tree on $`c`$ points. The step reduces to
```math
4^b a^a b^b\le (a+b)^{a+b}\quad\text{for } a\ge b,
```
which follows from $`(a+b)^2\ge 4ab`$ and $`(a+b)^{a-b}\ge a^{a-b}`$. Taking logarithms, the average of $`w`$ over the class is at most $`\tfrac12\log c\le e/2`$. For example, a balanced tree on four points has right-turn counts $`0,1,1,2`$, and $`4^{4}=4^4`$ shows the bound is tight.

*Triangularity.* Let $`c_x`$ be the class certificate conjoined with the literals at $`x`$'s right turns. Order points by class and then depth-first, left before right. Then $`c_x(x)=1`$ and $`c_x(y)=0`$ for every earlier $`y`$. An earlier class fails the class certificate. An earlier point of the same class went left where $`x`$ went right, so it falsifies the literal recorded at that turn.

*Rank.* Let $`L_k`$ be the points with $`q+w(x)\le k`$. The matrix $`(c_x(y))_{x,y\in L_k}`$ is unitriangular over $`\mathbb F_2`$, so it has full rank. Each row is the evaluation of a multilinear polynomial of degree at most $`k`$, so the rank is at most $`V(n,k)`$. Hence $`|L_k|\le V(n,k)`$. Markov's inequality on $`q+w(x)`$ finishes the proof.

Corollary 9 applies Lemma 8 to the buckets of a map $`\varphi`$ that have size at most $`2^e`$, when each bucket has an exact certificate of width at most $`q`$. It concludes that fewer than $`s`$ points lie in such small buckets, provided
```math
2(k+1)V(n,k)+(2q+e)s<2(k+1)s. \tag{7}
```

Step 3 (page 10) checks (7) for the eight filters used later. Two tag types are used:

- quarter supports $`A,B`$ of width $`q`$, with threshold $`e`$;
- six "trimmed half-supports" of width $`h`$, with threshold $`f`$.

In both cases $`2\cdot\text{width}+\text{threshold}=n-2L=2k-L`$. So (7) reads $`2(k+1)V(n,k)<(L+2)s`$.

A binomial tail bound gives $`V(n,k)2^{2b}\le 2^n`$. The bound itself: if $`n'=2k'+j'`$, $`k'\le(p'-1)j'`$ and $`4p'z\le j'`$, then $`V(n',k')2^z\le 2^{n'}`$. It comes from comparing with $`a^{k'}c^{n'-k'}`$, where $`a=2p'-1`$ and $`c=2p'+1`$, and then applying Bernoulli's inequality. It is used here with $`p'=P`$, $`z=2b`$ and $`j'=L`$. Together with $`2(k+1)\le 2PL\le L2^b`$, this gives $`2(k+1)V(n,k)\le Ls`$.

By Lemma 10(2) and Step 1, every filter has exact certificates. So each filter removes fewer than $`s`$ inputs, and the set $`E'_\sigma`$ passing all eight satisfies $`|E_\sigma|\le |E'_\sigma|+8s`$.

This explains the trimming. Lemma 8 is useful only if $`\text{width}+\text{threshold}/2`$ is noticeably below $`n/2`$. A full half-support of width $`n/2`$ can never be filtered. Dropping one segment of size $`g`$ leaves width $`n/2-g`$ and room for the threshold $`f=g`$. That threshold is still at least $`\log r`$, which Lemma 11 needs.

### II.4 Common tags force a multiplicity cap (Lemmas 11, 12)

> **Lemma 11.** Assume $`\mathrm{Mixes}(F,\mathcal X,T)`$, that $`F`$ is $`r\times r`$ grid-free, and that $`r\le 2^\eta`$. If $`x`$'s $`T`$-tag bucket has more than $`2^\eta`$ elements and $`u=T(x)`$, then the inputs $`y\in\mathcal X`$ with $`T(y)=u`$ have fewer than $`r`$ distinct projections $`u\wedge y`$.

Take $`L=\{u\wedge y\}`$ and $`R=\{\bar u\wedge y\}`$ over these $`y`$. The tag bucket alone contributes more than $`2^\eta\ge r`$ distinct members of $`R`$, since its elements share $`u\wedge y`$. By Mixes every patch lies in $`F^{-1}(1)`$. Grid-freeness then forces $`|L|<r`$.

> **Lemma 12.** Let $`F`$ be $`r\times r`$ grid-free with $`r\le 2^f`$. Let $`P,T_L,T_R`$ be support maps with $`\mathrm{Mixes}(F,\mathcal X,T_L)`$ and $`\mathrm{Mixes}(F,\mathcal X,T_R)`$, where $`T_L\subseteq P`$ and $`T_R\subseteq\bar P`$, each missing at most $`g`$ coordinates of its side. On inputs whose $`T_L`$- and $`T_R`$-tags are both big (more than $`2^f`$), at most $`(V(n,g)\,r\,2^g)^2`$ inputs share any value of $`P`$.

Here $`P`$ is a support map, not the constant $`2^{42}`$. Fix $`P(y)=u`$. The set $`K=u\setminus T_L(y)`$ has at most $`V(n,g)`$ possible values. For each $`K`$, Lemma 11 gives fewer than $`r`$ values of $`(u\setminus K)\wedge y`$, and $`y|_K`$ adds at most $`2^g`$ choices. So $`u\wedge y`$ takes at most $`V(n,g)r2^g`$ values. The same bound holds for $`\bar u\wedge y`$, and the two projections determine $`y`$.

In Lemma 15 (Step 2, page 9) the three quarter supports are
```math
A=Z_{\{0,1\}},\quad B=Z_{\{2,3\}},\quad C=Z_{\{4,5\}}.
```
They are pairwise disjoint and have size exactly $`q`$. For each pairwise union, one trimmed half lies inside it and one inside its complement, each obtained by dropping one $`g`$-segment:

| Union | Inside (dropped segment) | Complement side (dropped segment) |
|---|---|---|
| $`A\cup B=Z_{0123}`$ | $`Z_{123}`$ (0) | $`Z_{567}`$ (4) |
| $`A\cup C=Z_{0145}`$ | $`Z_{145}`$ (0) | $`Z_{367}`$ (2) |
| $`B\cup C=Z_{2345}`$ | $`Z_{345}`$ (2) | $`Z_{167}`$ (0) |

I checked that each listed set has size $`2q-g=h`$ and lies on the correct side. The eight-segment layout is what makes all six fit.

With $`V(n,g)\le P^g(1+1/P)^n\le 2^{44g}`$ and $`r\le 2^g`$, the cap is
```math
B_{\rm cap}=(V(n,g)\,r\,2^g)^2\le 2^{92g}
```
for each of $`A\cup B`$, $`A\cup C`$ and $`B\cup C`$ on $`E'_\sigma`$.

### II.5 The cover and the density increment (Lemmas 13, 14)

Let $`\mathcal L`$ and $`\mathcal R`$ be the sets of values of $`A(x)`$ and $`B(x)`$ on $`E'_\sigma`$. The paper writes these as $`L,R`$, which also name grid sides elsewhere. Distinct big $`A`$-tags have disjoint buckets of size more than $`2^e`$. The supports are therefore few:
```math
|\mathcal L|,|\mathcal R|\le 2^{n-e}=2^{n/2+g}.
```
The pair $`(A(x),B(x))`$ determines $`(A\cup B)(x)`$, so each pair is shared by at most $`B_{\rm cap}`$ inputs. That alone gives $`|E'_\sigma|\le 2^{n+94g}`$, which is useless. The next two lemmas improve it.

In Lemmas 13 and 14 I write $`m_*`$ for the size threshold and $`\beta`$ for the fiber bound; the paper calls them $`m`$ and $`b`$.

> **Lemma 13.** Let $`\mathcal X`$ be covered by $`\mathcal L\times\mathcal R`$ through maps $`\alpha,\beta'`$, with every fiber of size at most $`\beta`$. Suppose every $`\mathcal X'\subseteq\mathcal X`$ with $`|\mathcal X'|\ge m_*`$ has a disjoint $`1/8`$-witness: predicates $`p`$ on $`\alpha`$ and $`q`$ on $`\beta'`$ that are never both true on $`\mathcal X'`$ and are each true on at least $`|\mathcal X'|/8`$ of it. If $`4096^tm_*\le|\mathcal X|`$, then
```math
513^t|\mathcal X|\le 512^t|\mathcal L||\mathcal R|\beta .
```

The proof is by induction on $`t`$. Call a sub-instance $`(\mathcal X',\mathcal L',\mathcal R')`$ *improving* if
```math
|\mathcal X|\le 4096|\mathcal X'| \quad\text{and}\quad 513|\mathcal X||\mathcal L'||\mathcal R'|\le 512|\mathcal X'||\mathcal L||\mathcal R|.
```
An improving sub-instance still has size at least $`4096^tm_*`$ and inherits both hypotheses, so the induction hypothesis transfers the bound upward. It remains to find one.

Take the witness $`(p,q)`$ and split $`\mathcal L=\mathcal L_1\sqcup\mathcal L_0`$ and $`\mathcal R=\mathcal R_1\sqcup\mathcal R_0`$ according to $`p`$ and $`q`$. There are three cases.

- If $`|\mathcal L_1|\le|\mathcal L|/16`$, then $`(\mathcal X_1,\mathcal L_1,\mathcal R)`$ is improving: the area falls by a factor of 16 while $`\mathcal X`$ falls by at most 8.
- If $`|\mathcal R_1|\le|\mathcal R|/16`$, the symmetric sub-instance is improving.
- Otherwise $`|\mathcal L_1||\mathcal R_1|>|\mathcal L||\mathcal R|/256`$. Disjointness of the witness puts $`\mathcal X`$ inside three cells, $`\mathcal L_1\times\mathcal R_0`$, $`\mathcal L_0\times\mathcal R_1`$ and $`\mathcal L_0\times\mathcal R_0`$, whose total area is at most $`\tfrac{255}{256}|\mathcal L||\mathcal R|`$. If no cell were improving, summing the failed inequalities would give $`4093\cdot 256\le 4104\cdot 255`$, that is $`1047808\le 1046520`$, which is false.

> **Lemma 14.** Let $`A,B,C`$ be pairwise disjoint support maps on $`\mathcal X`$, each pairwise union having multiplicity at most $`\beta`$. Suppose $`11\,V(a',\lfloor 11a'/24\rfloor)\,2^{n-a'}\beta<m_*`$ for all $`n/3\le a'\le n`$. Then every $`\mathcal X'`$ with $`|\mathcal X'|\ge m_*`$ has a disjoint $`1/8`$-witness for $`(A,B)`$. Hence Lemma 13 applies.

Here is why the third support is needed. Fix $`\mathcal X'`$ and one union, say $`A\cup B`$. Call a coordinate bad if its 1-frequency lies outside $`(5/12,7/12)`$.

Suppose there were $`a'\ge n/3`$ bad coordinates. Take the majority vector $`c`$ on them. The average distance to $`c`$ is at most $`5a'/12`$. By Markov's inequality, at least $`|\mathcal X'|/11`$ inputs lie within distance $`\lfloor 11a'/24\rfloor`$ of $`c`$. Counting those vectors and using the multiplicity bound gives $`|\mathcal X'|<m_*`$, a contradiction.

So each union has fewer than $`n/3`$ bad coordinates, and some coordinate $`i`$ is good for all three unions. By disjointness, the frequencies satisfy $`p_A+p_B,\ p_A+p_C,\ p_B+p_C\in(5/12,7/12)`$. This forces
```math
2p_A>\tfrac5{12}+\tfrac5{12}-\tfrac7{12}=\tfrac14,
```
so $`p_A>1/8`$, and likewise $`p_B>1/8`$. The predicates "$`A(x)_i=1`$" and "$`B(x)_i=1`$" form the witness.

With two supports only, a balanced coordinate of $`A\cup B`$ could be all $`A`$ and no $`B`$.

### II.6 Closing the count (Step 4, page 10)

First check the volume hypothesis with $`\beta=B_{\rm cap}`$ and $`m_*=M_0`$. Apply the tail bound with $`p'=7`$ and $`z=n/2048`$: it gives $`V(a',\lfloor 11a'/24\rfloor)\le 2^{a'-n/2048}`$. The hypothesis then reduces to
```math
\frac{n}{2048}\ge 12t+92g+b+4,
```
which holds, but only by a factor of about $`2.67`$ (the paper says "ratio $`>2.66`$"). The binding term is $`12t=12n/65536=3n/16384`$, not $`92g`$. Since $`g=2^{46}b`$ is tiny compared with $`n\approx 2^{88}b`$, the right side is essentially $`3n/16384`$, and $`(n/2048)/(3n/16384)=8/3`$.

Now suppose $`|E'_\sigma|\ge 4096^tM_0=2^{n-b}`$. Lemmas 13 and 14 give
```math
\Big(\tfrac{513}{512}\Big)^t\le\frac{2^{n+2g}\cdot 2^{92g}}{2^{n-b}}=2^{94g+b}.
```
But $`(513/512)^t\ge 2^{t/512}`$, and
```math
\frac{t/512}{94g+b}\approx\frac{2^{21}}{1504}>1394,
```
a contradiction. So $`|E'_\sigma|<2^{n-b}`$, hence $`|E_\sigma|<9\cdot 2^{n-b}\le 2^{n-b+4}`$. Multiplying by the at most $`S^7`$ signatures proves Lemma 15.

## Part III: Theorem 3 from the slice bound (Section 5, page 11)

Apply Lemma 15 to each good slice with $`b=64u`$. Then $`n=m`$ and $`b\ge 128`$, and $`r=2^{100}\le 2^{16Pb}`$ holds trivially. For bad row arrays, count every slice input. This gives
```math
X\le B_{\rm bad}2^{p+1}2^m+A\,2^{p+1}S^72^{m-64u+4}.
```
Divide by $`Y=A2^p2^m/2^{4u}`$ and use $`S\le 2^{4u}`$ and Lemma 7:
```math
\frac XY\le 2^{1-60u}+2^{5-32u}\le 2^{-16u}\qquad(u\ge 2).
```
If every positive input has a walk that is read-once on $`x`$, then $`X=Y`$, which forces $`S>2^{4u}`$. Finally, $`N\le Mu+M`$ gives $`\lfloor N/M\rfloor\le u+1\le 4u`$.

## Parts summarized rather than proved here

- **Proposition 4 (page 4).** Expanding $`(A_x^ja_j)(t)`$ gives a parity over $`m^j`$ products, with $`j<D=2^{200}`$. This yields logspace and $`\mathrm{AC}^0[2]`$ circuits of polynomial size, though the exponent is about $`2^{200}`$.
- **Corollary 17 (pages 11–12).** This extends the bound to walks rereading up to $`\kappa m`$ data bits, for tiny $`\kappa`$ with $`H_2(\kappa)+\kappa<1/(8C)`$ and $`u\ge\lceil (C+7)/7\rceil`$. It freezes the reread coordinates plus fewer than $`C`$ padding coordinates, applies Lemma 15 to the rest, and pays $`2^{(H_2(\kappa)+\kappa)m+C}\le 2^{8u+C}`$ for the restriction records. I checked its arithmetic, but I treat it as secondary.
- **Lean formalization (Section 6, Table 1).** The paper reports formalization of Lemmas 5–15 and Theorem 3. I did not examine it. My reading of the proof is independent of it.

## Notes for careful readers

1. **Lemma 10(1), page 6.** "Applying the same inclusion with $`x`$ and $`y`$ swapped" needs $`x`$ and $`y`$ to agree on $`T(y)`$. This follows from the first inclusion $`T(y)\subseteq T(x)`$ together with the hypothesis; I supplied it above.

2. **Step 3, page 10.** The inequality $`V(n',k')a^{k'}c^{n'-k'}\le(a+c)^{n'}`$ uses $`a\le c`$, comparing term by term $`a^{k'-i}\le c^{k'-i}`$ for $`i\le k'`$. The same applies to the bound on $`V(n,g)`$ in Step 4. The paper leaves this implicit.

3. **Lemma 7 versus Definition 2, pages 3 and 5.** "Bad" refers to exactly $`r\times r`$ grids, while grid-freeness allows larger sides. Passing to subsets of size $`r`$ bridges the two; this is routine but unstated.

4. **Segment boundaries, page 9.** Free edges between segments are "assigned to either adjacent segment". A fixed rule is needed so that $`\sigma`$ and $`\pi_x`$ are well defined, for example cutting right after the last test of each segment. Any rule works.

5. **Lemma 13 recursion, page 7.** The induction silently uses that a sub-instance inherits the fiber bound and the witness hypothesis (subsets of $`\mathcal X'`$ are subsets of $`\mathcal X`$). It also uses $`|\mathcal L'||\mathcal R'|>0`$, which holds because $`\mathcal X'\neq\emptyset`$. All of this is fine.

6. **Notation collisions.** Several symbols are reused, and I renamed some above:
   - $`P`$: the constant $`2^{42}`$, and a support map in Lemma 12.
   - $`C`$: the constant, and a support map.
   - $`m`$: the data length, and the threshold in Lemmas 13–14.
   - $`b`$: the exponent parameter, and the multiplicity bound.
   - $`F`$: the predicate, and a map in the proof of Lemma 14.
   - $`q`$: a certificate width, the value $`n/4`$, and states $`q_i`$.
   - $`N`$: the input length, and $`\mathbb N`$ in $`\mathbb F_2^{\mathbb N}`$.

   None of these causes a logical error, but Lemmas 12–15 are hard to read without disentangling them.

7. **Corollary 17, page 12.** The count is lossy: it bounds $`2^{n'}`$ by $`2^m`$ and separately counts the frozen values. It remains a valid upper bound. The threshold $`u_0(\kappa)=\max\{2,\lceil(C+7)/7\rceil\}`$ does not actually depend on $`\kappa`$.

8. **Proposition 4.** "Polynomial-size" here means degree around $`2^{200}`$. The statement is formally true but should be read that way.

9. **What I could not check.**
   - I did not check the Lean development, or whether its definitions (for example `NoRepeat`, `Reliable`) match the paper's. The paper itself states that the correspondence with Jukna's textbook model is not mechanized.
   - I could not check the exact wording of Jukna's Problem 16.12 or his definition of weakly read-once programs. The reduction to Theorem 3 relies on the paraphrase on page 1, under which it is immediate.
   - The paper states (page 14) that most derivations were produced by AI systems and that the first author cannot verify every argument.

   Apart from the points listed above, I followed every step of Lemmas 5–15 and Theorem 3, including the numerical inequalities, and found no gap. A claim of this weight, which would settle a known open problem, still deserves independent expert checking. This reading is not a verification.
