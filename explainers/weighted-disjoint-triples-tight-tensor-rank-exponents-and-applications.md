<!-- {"key": "upload-5bac77b85063", "title": "Weighted Disjoint Triples: Tight Tensor-Rank Exponents and Applications to Multilinear Coefficient Summation", "authors": "G. V. Sumukha Bharadwaj", "summary": "For three families of sets of fixed sizes in an $`n`$-element universe, the paper determines the exact growth exponent of the rank and asymptotic rank of the \"pairwise disjoint triples\" tensor. For three $`2p`$-sets the exponent is $`p\\omega`$. The proof rests on one inclusion–exclusion identity. Written in the basis of upper zeta transforms, it turns disjointness into a cyclic \"triangle\" structure. Read forwards, that structure is a sum of traces of matrix products, which gives the algorithm. Read backwards, it contains independent copies of matrix multiplication, which gives the lower bound.", "paper_url": "", "date": "2026-12-31", "model": "claude-opus-5-5"} -->
# Weighted Disjoint Triples: Tight Tensor-Rank Exponents and Applications to Multilinear Coefficient Summation

G. V. Sumukha Bharadwaj

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and why one would want it

Fix a field $`\mathbb F`$ and three weight functions $`a,b,c`$ on subsets of $`[n]=\{1,\dots,n\}`$, each supported on sets of size at most $`\ell`$. The paper studies

```math
\Delta(a,b,c)=\sum_{\substack{A,B,C\subseteq[n]\\ A\cap B=A\cap C=B\cap C=\varnothing}} a(A)\,b(B)\,c(C)
```

(Definition 3.1, eq. (2)). This primitive appears whenever three partial solutions must have disjoint supports: three groups of hyperedges forming one matching, three pieces of a path, or the three factors of a product whose multilinear monomials must be kept. Björklund, Kaski and Kowalik (BKK, reference [1]) gave algorithms for it based on matrix multiplication.

Two notions are needed. A *trilinear form* $`\sum t_{ijk}x_iy_jz_k`$ has *rank* $`R_{\mathbb F}`$, the least number of terms in a representation $`\sum_h L_h(x)M_h(y)N_h(z)`$ with linear forms $`L_h,M_h,N_h`$. Its *asymptotic rank* is $`\widetilde R_{\mathbb F}(T)=\lim_j R_{\mathbb F}(T^{\otimes j})^{1/j}`$. The matrix multiplication exponent is $`\omega=\omega_{\mathbb F}=\inf\{\gamma: R(\langle N,N,N\rangle)=O(N^\gamma)\}`$. The rectangular exponent $`\omega_{\mathbb F}(u,v,w)`$ is defined the same way for $`\langle N^u,N^v,N^w\rangle`$, the trilinear form $`\sum x_{ij}y_{jk}z_{ki}`$ with $`i\in[N^u]`$, $`j\in[N^v]`$, $`k\in[N^w]`$ (Section 4.1).

In Section 4 the letters $`a,b,c`$ denote set *sizes*, not weight functions. The paper uses the same letters for both, and so does this explainer. The tensor of interest is

```math
D_{n;a,b,c}=\sum_{\substack{|A|=a,\ |B|=b,\ |C|=c\\ \text{pairwise disjoint}}} X_AY_BZ_C ,\qquad D_{n,\ell}=D_{n;\ell,\ell,\ell}.
```

Let $`\mathcal P_{\mathbb F}(a,b,c)`$ be the set of nonnegative integer quadruples $`(u,v,w,t)`$ with $`u+w+t\le a`$, $`u+v+t\le b`$, $`v+w+t\le c`$, and additionally $`t=0`$ when $`\operatorname{char}\mathbb F=2`$. Put $`\gamma_{\mathbb F}(a,b,c)=\max_{\mathcal P_{\mathbb F}(a,b,c)}\big(t+\omega_{\mathbb F}(u,v,w)\big)`$.

> **Theorem 4.1 (Exact rank exponent).** For any fixed field and fixed nonnegative $`a,b,c`$, as $`n\to\infty`$,
> $`R_{\mathbb F}(D_{n;a,b,c})=n^{\gamma_{\mathbb F}(a,b,c)+o(1)}`$ and $`\widetilde R_{\mathbb F}(D_{n;a,b,c})=n^{\gamma_{\mathbb F}(a,b,c)+o(1)}`$. The lower bound is in fact $`\Omega(n^{\gamma})`$.

> **Corollary 4.2 (Equal sizes).** For $`\ell=2p`$ the exponent is $`p\omega`$ in every field. For $`\ell=2p+1`$ it is $`1+p\omega`$ if $`\operatorname{char}\mathbb F\ne2`$, and $`\omega_{\mathbb F}(p+1,p,p)`$ if $`\operatorname{char}\mathbb F=2`$.

The practical meaning is this. Any trilinear algorithm for disjoint triples of $`2p`$-sets with $`O(n^{p\tau})`$ terms would give $`\omega\le\tau`$. This holds for a single fixed $`p`$, with no assumption about other sizes, which is stronger than the family-wide implication in BKK (page 2). Conversely, the algorithmic side is:

> **Theorem 3.2.** $`\Delta(a,b,c)`$ can be computed deterministically with $`2^{O(\ell)}n^{(\omega+\eta)\lfloor\ell/2\rfloor+(\ell\bmod 2)}`$ field operations, for every fixed $`\eta>0`$.

The paper then applies Theorem 3.2 to *multilinear coefficient summation*: summing the coefficients of all degree-$`k`$ squarefree monomials of a polynomial given by an arithmetic circuit (Theorem 5.1). The core of the paper is one identity used in both directions, and that is where most of this explainer's space goes. The circuit application is covered more briefly at the end.

## The obvious approaches and where they stop

Direct enumeration of triples costs about $`n^{3\ell}`$. A meet-in-the-middle bound of about $`n^{3\ell/2}`$ is easy once disjointness is expressed by inclusion–exclusion (Section 3.4). To use fast matrix multiplication one needs a product structure $`\sum_{i,j,k}X_{ki}Y_{ij}Z_{jk}`$, in which each index is *shared* by two of the three factors. Disjointness is the opposite of sharing: it says the three sets have no element in common.

The same mismatch blocks the obvious lower-bound attempt. Suppose you try to find a matrix multiplication tensor inside $`D_{n,2}`$ by keeping only variables $`X_{\{i,k\}},Y_{\{i',j\}},Z_{\{j',k'\}}`$ with $`i,i'`$ from one block, $`j,j'`$ from another and $`k,k'`$ from a third. Disjointness forces $`i\ne i'`$, $`j\ne j'`$, $`k\ne k'`$. That is the complement of the matching condition a matrix product needs.

**The idea.** Write the disjointness indicator as a product over elements of a local polynomial that is 1 exactly when at most one of the three sets contains the element. Expand it, then sum out the actual sets. What remains is a trilinear form in the *upper zeta transforms* $`H_a(U)=\sum_{A\supseteq U}a(A)`$. In this form a term survives only if every element of the three transform arguments lies in *at least two* of them. "Every element is shared" is exactly the triangle pattern of a trace $`\operatorname{tr}(XYZ)`$.

Read forwards, this gives the algorithm. Read backwards, it gives the lower bound. The zeta transform is an invertible change of variables, so the transformed variables can be set freely, and in that basis matrix multiplication tensors appear as restrictions.

## Step 1: the collision-witness identity (Sections 3.1–3.3)

*Purpose:* to replace the global disjointness condition by a sum of terms, each of which factors into separate conditions on $`A`$, $`B`$ and $`C`$.

For fixed $`A,B,C`$, let $`x_i,y_i,z_i\in\{0,1\}`$ indicate whether $`i`$ belongs to $`A`$, $`B`$, $`C`$. Then

```math
L_i=1-x_iy_i-y_iz_i-z_ix_i+2x_iy_iz_i
```

takes the value $`1`$ if $`i`$ lies in zero or one of the sets. It takes the value $`1-1=0`$ for two of the sets and $`1-3+2=0`$ for all three (eq. (4) and the table on page 8). This is an integer identity on Boolean inputs, so it holds in every field. In characteristic two the last term vanishes and the identity still holds, since $`1+3=0`$. The disjointness indicator is $`I(A,B,C)=\prod_iL_i`$ (eq. (5)).

Expanding the product means choosing one of the five summands of $`L_i`$ for each $`i`$. Record the choices as an ordered partition $`[n]=S\sqcup P\sqcup Q\sqcup R\sqcup T`$: $`S`$ for the constant 1, $`P`$ for $`-x_iy_i`$, $`Q`$ for $`-y_iz_i`$, $`R`$ for $`-z_ix_i`$, and $`T`$ for $`2x_iy_iz_i`$. Grouping the indicators by family gives eq. (6):

```math
I(A,B,C)=\sum_{P,Q,R,T\text{ disjoint}}(-1)^{|P|+|Q|+|R|}2^{|T|}\,
\mathbf 1\{P\cup R\cup T\subseteq A\}\,\mathbf 1\{P\cup Q\cup T\subseteq B\}\,\mathbf 1\{Q\cup R\cup T\subseteq C\}.
```

Multiply by $`a(A)b(B)c(C)`$, sum over all triples, and swap the finite sums. Each containment condition involves only one input set, so the sum over $`A,B,C`$ factors into three zeta transforms:

> **Lemma 3.4 (Collision-witness expansion).** Over every field,
> ```math
> \Delta(a,b,c)=\sum_{P,Q,R,T\text{ pairwise disjoint}}(-1)^{|P|+|Q|+|R|}2^{|T|}\,H_a(P\cup R\cup T)\,H_b(P\cup Q\cup T)\,H_c(Q\cup R\cup T).
> ```

**Small check ($`\ell=1`$, page 12).** Take singleton weights $`a_i=a(\{i\})`$ and totals $`a_*=\sum_ia_i`$, and similarly for $`b`$ and $`c`$. The only feasible witnesses are the empty tuple, a single element in one of $`P,Q,R`$, or a single element in $`T`$. The identity becomes

```math
\Delta=a_*b_*c_*-c_*\sum_i a_ib_i-a_*\sum_ib_ic_i-b_*\sum_ic_ia_i+2\sum_ia_ib_ic_i.
```

This is ordinary inclusion–exclusion for $`\sum_{i,j,k\text{ distinct}}a_ib_jc_k`$.

## Step 2: reading the identity in the zeta basis

*Purpose:* to state precisely which triples of transform arguments interact. Both the upper and the lower bound use this. The paper says it in words inside the proof of Theorem 4.1 (page 15). The cleaner formulation here is mine.

Treat $`\Delta`$ as a trilinear form in independent variables $`a(A)`$, $`b(B)`$, $`c(C)`$ with $`|A|,|B|,|C|`$ at most the respective bounds. The map $`a\mapsto H_a`$ restricted to sets of size at most $`\ell`$ is unitriangular with respect to inclusion. Its inverse is $`a(A)=\sum_{S\supseteq A,|S|\le\ell}(-1)^{|S\setminus A|}H_a(S)`$ (page 14). Hence it is an invertible linear change of variables in every characteristic, and Lemma 3.4 expresses $`\Delta`$ as a trilinear form in the variables $`H_a(U),H_b(V),H_c(W)`$.

What is the coefficient of $`H_a(U)H_b(V)H_c(W)`$? A witness tuple produces this monomial only if $`P\cup R\cup T=U`$, $`P\cup Q\cup T=V`$ and $`Q\cup R\cup T=W`$. Because $`P,Q,R,T`$ are disjoint, each element of $`U\cup V\cup W`$ lies in exactly two or exactly three of $`U,V,W`$. Elements in exactly $`U\cap V`$ must be in $`P`$, elements in exactly $`V\cap W`$ in $`Q`$, elements in exactly $`U\cap W`$ in $`R`$, and elements in all three in $`T`$. So:

- the coefficient is zero unless every element of $`U\cup V\cup W`$ lies in at least two of $`U,V,W`$;
- otherwise the witness is unique, and the coefficient is $`(-1)^{|P|+|Q|+|R|}2^{|T|}`$, which vanishes in characteristic two when $`T\ne\varnothing`$.

This "covered at least twice" rule is the whole mechanism. In the original basis the rule is "covered at most once".

## Step 3: the upper bound — a sum of traces (Sections 3.4–3.6)

*Purpose:* to evaluate Lemma 3.4 quickly, and in doing so to bound the rank.

**Precomputation.** Each table $`H_a`$ has at most $`(\ell+1)n^\ell`$ entries and is built by pushing each $`a(A)`$ to its $`2^{|A|}`$ subsets, at cost $`2^{O(\ell)}n^\ell`$ (page 10).

**Size classes.** Write $`p=|P|`$, $`q=|Q|`$, $`r=|R|`$, $`t=|T|`$. A term can be nonzero only if each transform argument has size at most $`\ell`$:

```math
p+r+t\le\ell,\qquad p+q+t\le\ell,\qquad q+r+t\le\ell \tag{9}
```

There are at most $`(\ell+1)^4`$ such tuples. Enumerating witnesses directly already gives $`2^{O(\ell)}n^{\lfloor 3\ell/2\rfloor}`$, because summing (9) gives $`p+q+r+t\le 3\ell/2`$ (page 10).

**Trace form.** Fix a tuple and a $`t`$-set $`T`$. Index rows and columns by the $`p`$-, $`q`$- and $`r`$-subsets $`P_i`$, $`Q_j`$, $`R_k`$ of $`[n]\setminus T`$, and define

```math
X_{ki}=H_a(P_i\cup R_k\cup T)\mathbf 1\{P_i\cap R_k=\varnothing\},\quad
Y_{ij}=H_b(P_i\cup Q_j\cup T)\mathbf 1\{P_i\cap Q_j=\varnothing\},\quad
Z_{jk}=H_c(Q_j\cup R_k\cup T)\mathbf 1\{Q_j\cap R_k=\varnothing\}.
```

The three pairwise disjointness masks together give exactly the pairwise disjointness of $`P,Q,R`$. Therefore the inner sum of (10) for this $`T`$ equals $`\sum_{k,i,j}X_{ki}Y_{ij}Z_{jk}=\operatorname{tr}(XYZ)`$ (eq. (12)). Each witness set indexes two of the three matrices, as the triangle picture requires.

**Square blocks.** The constraints (9) are symmetric in $`p,q,r`$, and the trace is invariant under cyclic shifts and simultaneous transposition. So we may assume $`p\ge q\ge r`$. Pad the dimensions to $`n^r\times n^p`$, $`n^p\times n^q`$ and $`n^q\times n^r`$; padding with zeros does not change the trace. Cut the $`P`$-dimension into $`n^{p-r}`$ blocks and the $`Q`$-dimension into $`n^{q-r}`$ blocks, each of side $`n^r`$. Then

```math
\operatorname{tr}(XYZ)=\sum_{i=1}^{n^{p-r}}\sum_{j=1}^{n^{q-r}}\operatorname{tr}(X_iY_{ij}Z_j),
```

and each term costs one $`n^r\times n^r`$ product, $`O(n^{(\omega+\eta)r})`$ by Lemma 2.1, plus an $`O(n^{2r})`$ contraction. Over all $`n^t`$ choices of $`T`$ the exponent is $`t+p+q+(\omega-2+\eta)r`$. Two of the inequalities in (9) bound this. First, $`p+q+t\le\ell`$. Second, $`q+r+t\le\ell`$ together with $`r\le q`$ gives $`2r\le\ell-t`$, so $`r\le\lfloor\ell/2\rfloor`$. Since $`\omega-2+\eta\ge0`$,

```math
t+p+q+(\omega-2+\eta)r\le \ell+(\omega-2+\eta)\lfloor\ell/2\rfloor \tag{13}
```

which equals $`(\omega+\eta)\lfloor\ell/2\rfloor+(\ell\bmod 2)`$. That proves Theorem 3.2. Matrix construction costs $`n^t\cdot n^{p+r}\le n^\ell`$ by (9), which is within budget.

**Rank version.** The same computation, with each block product replaced by a rank decomposition and summed, is a trilinear decomposition. For the general Theorem 4.1 upper bound the paper uses rectangular rather than square products. For a fixed $`T`$, the trace tensor is a restriction of $`\langle n^{p},n^{q},n^{r}\rangle`$, up to the order of the factors, so its rank is at most $`n^{\omega_{\mathbb F}(\cdot)+o(1)}`$. Summing over the $`n^t`$ choices of $`T`$ and the finitely many tuples gives $`n^{\gamma+o(1)}`$. Here $`(u,v,w)`$ in Theorem 4.1 plays the role of $`(|P|,|Q|,|R|)`$. In characteristic two every class with $`t>0`$ carries the factor $`2^t=0`$, which is why $`t=0`$ is imposed in $`\mathcal P_{\mathbb F}`$.

## Step 4: the lower bound — transversals in the zeta basis (proof of Theorem 4.1)

*Purpose:* for each feasible $`(u,v,w,t)`$, to show that $`D_{n;a,b,c}`$ restricts to $`B^t`$ disjoint copies of a $`\langle B^w,B^u,B^v\rangle`$ matrix multiplication tensor, with $`B=\Theta(n)`$.

**(a) Work with the at-most-size tensor on $`N`$ elements, in the $`H`$-basis.** By Step 2, this is a valid change of basis, and setting some $`H`$-variables to zero and renaming the others is a linear restriction. In the original variables, the substitution is $`X_A\mapsto\sum_{\text{kept }S\supseteq A}(-1)^{|S\setminus A|}\widehat X_S`$.

**(b) Choose supports by transversals.** Take $`B`$ with $`(u+v+w+t)B\le N`$. Partition elements into blocks $`U,V,W,L`$, subdivided into $`u,v,w,t`$ groups of $`B`$ elements respectively. A transversal picks one element per group. Keep $`H_X`$ only on sets of the form ($`U`$-transversal) $`\cup`$ ($`W`$-transversal) $`\cup`$ ($`L`$-transversal), $`H_Y`$ only on $`U\cup V\cup L`$ transversals, and $`H_Z`$ only on $`V\cup W\cup L`$ transversals. These sets have sizes $`u+w+t\le a`$, $`u+v+t\le b`$ and $`v+w+t\le c`$ by feasibility. Label the kept variables $`\widehat X_{i,k,l},\widehat Y_{i,j,l},\widehat Z_{j,k,l}`$ by their transversal labels.

**(c) The "covered twice" rule forces matching indices.** Take a $`U`$-group. The $`X`$-variable and the $`Y`$-variable each pick an element of it, and the $`Z`$-variable picks none. If the two picks differ, each picked element is covered once and the coefficient is zero. So $`X`$ and $`Y`$ agree on all $`U`$-labels, and in the same way $`Y,Z`$ agree on $`V`$ and $`X,Z`$ agree on $`W`$. In an $`L`$-group all three families pick an element. If the picks are not all equal, some element is picked exactly once, so all three agree, and those elements lie in $`T`$. Every surviving monomial therefore has the coefficient $`(-1)^{u+v+w}2^t`$, which is nonzero precisely when $`t=0`$ or $`\operatorname{char}\mathbb F\ne2`$. After rescaling one family, the restriction is

```math
\sum_{l=1}^{B^t}\sum_{i=1}^{B^u}\sum_{j=1}^{B^v}\sum_{k=1}^{B^w}\widehat X_{i,k,l}\widehat Y_{i,j,l}\widehat Z_{j,k,l}=\bigoplus_{l=1}^{B^t}\langle B^w,B^u,B^v\rangle \tag{15}
```

since different values of $`l`$ use disjoint variables.

**Worked case, sizes $`(2,2,2)`$, $`(u,v,w,t)=(1,1,1,0)`$.** Keep $`H_X(\{i,k\})`$, $`H_Y(\{i',j\})`$, $`H_Z(\{j',k'\})`$ with $`i,i'\in U`$, $`j,j'\in V`$, $`k,k'\in W`$. A monomial survives only if $`i=i'`$, $`j=j'`$, $`k=k'`$. Its witness is then $`P=\{i\}`$, $`Q=\{j\}`$, $`R=\{k\}`$, with coefficient $`-1`$. So the restricted form is $`-\sum_{i,j,k}\widehat X_{ik}\widehat Y_{ij}\widehat Z_{jk}`$, a single $`B\times B`$ matrix multiplication tensor. In the original basis the same supports would have forced $`i\ne i'`$ and so on.

For sizes $`(1,1,1)`$ and $`(u,v,w,t)=(0,0,0,1)`$ the same recipe gives $`2\sum_l\widehat X_l\widehat Y_l\widehat Z_l`$. This is the diagonal tensor, of rank $`B`$, and the factor 2 explains the characteristic-two exception.

**(d) Asymptotic rank of the direct sum.** Two facts are needed.

First, eq. (14): $`\widetilde R_{\mathbb F}(\langle B^u,B^v,B^w\rangle)=B^{\omega_{\mathbb F}(u,v,w)}`$. The paper sketches this. The fuller argument: $`r_j=R(\langle B^{ju},B^{jv},B^{jw}\rangle)`$ is submultiplicative in $`j`$, so $`\lim r_j^{1/j}=\inf r_j^{1/j}`$. If some $`r_{j_0}<B^{j_0\gamma}`$ with $`\gamma<\omega(u,v,w)`$, tensor powers and padding would give $`O(N^{\gamma'})`$ for some $`\gamma'<\omega(u,v,w)`$, contradicting the definition. The upper bound comes straight from the definition.

Second, $`\widetilde R(M^{\oplus d})=d\,\widetilde R(M)`$. The paper gets this from Strassen's asymptotic spectrum theorem, which is cited, not proved [12, 13]. That theorem says $`\widetilde R`$ is the maximum over spectral points $`\phi`$, where each $`\phi`$ is additive under $`\oplus`$. Hence $`\widetilde R(M^{\oplus d})=\max_\phi d\,\phi(M)=d\,\widetilde R(M)`$. The paper stresses that this is not additivity of ordinary rank.

Combining the two facts, (15) has asymptotic rank $`B^{t+\omega(u,v,w)}`$. Restriction can only lower rank and asymptotic rank, and $`R\ge\widetilde R`$. So both ranks of the at-most-size tensor are at least $`B^{t+\omega(u,v,w)}`$.

**(e) From "at most" to "exactly".** Set $`N=n-a-b-c`$ and reserve private dummy blocks of sizes $`a,b,c`$, one per family. Map a set $`A`$ with $`|A|\le a`$ to $`A`$ together with the first $`a-|A|`$ elements of the $`a`$-dummy block, and similarly for $`B`$ and $`C`$. The map is injective, and the padded sets are pairwise disjoint iff the originals are, because dummies are private. Setting all other exact-size variables to zero exhibits the at-most tensor as a restriction of $`D_{n;a,b,c}`$. With $`B=\Theta(n)`$, the bound is $`\Omega(n^{t+\omega(u,v,w)})`$ for every feasible tuple. Maximizing over tuples gives the lower bound in Theorem 4.1.

## Step 5: evaluating the maximum (Corollary 4.2)

*Purpose:* to compute $`\gamma_{\mathbb F}(\ell,\ell,\ell)`$ explicitly.

**Upper bound for all tuples.** The square-block bound $`\omega(u,v,w)\le u+v+(\omega-2)w`$ for $`u\ge v\ge w`$, combined with the argument behind (13), shows $`t+\omega(u,v,w)\le\ell+(\omega-2)\lfloor\ell/2\rfloor`$ for every feasible tuple.

**Lower bound for even $`\ell=2p`$.** Take $`(p,p,p,0)`$, which gives $`p\omega=\ell+(\omega-2)p`$.

**Odd $`\ell=2p+1`$, characteristic not two.** Take $`(p,p,p,1)`$, which gives $`1+p\omega`$. This again matches the upper bound.

**Odd $`\ell=2p+1`$, characteristic two.** Now $`t=0`$. Assume $`u\ge v\ge w`$. Then $`u+v\le\ell`$ and $`v\le p`$, so $`(u,v,w)\le(\ell-v,v,v)`$ coordinatewise. The paper writes $`(\ell-v,v,v)`$ as a convex combination,

```math
(\ell-v,v,v)=\Big(1-\tfrac vp\Big)(\ell,0,0)+\tfrac vp\,(p+1,p,p),
```

which one checks coordinatewise. It then proves convexity of $`\omega(\cdot)`$ at this rational point by tensoring $`\langle (N^{p-v})^{\ell},1,1\rangle`$ with $`\langle (N^v)^{p+1},(N^v)^p,(N^v)^p\rangle`$. The product is $`\langle (N^p)^{\ell-v},(N^p)^v,(N^p)^v\rangle`$. Rank is monotone under padding and submultiplicative, so $`\omega(u,v,w)\le\max\{\omega(\ell,0,0),\omega(p+1,p,p)\}`$. Here $`\omega(\ell,0,0)=\ell`$, and $`\omega(p+1,p,p)\ge 2p+1=\ell`$ by the flattening onto the $`N^{2p+1}`$ variables $`x_{ij}`$. So the maximum is $`\omega(p+1,p,p)`$, attained by the feasible tuple $`(p+1,p,p,0)`$. This argument divides by $`p`$, so it needs $`p\ge1`$. For $`p=0`$ (that is, $`\ell=1`$) the paper argues separately: every feasible tuple has at most one nonzero coordinate, so the maximum is $`1=\omega(1,0,0)`$.

**A consequence (page 17).** For $`\ell=2p`$, even $`\widetilde R(D_{n,2p})=O(n^\beta)`$ forces $`B^{p\omega}=O(n^\beta)`$ with $`B=\Theta(n)`$, hence $`\omega\le\beta/p`$.

## The application: multilinear coefficient summation (Section 5, summarized)

> **Theorem 5.1.** Given a size-$`s`$ division-free circuit for $`f\in\mathbb F[x_1,\dots,x_n]`$ and fixed $`0<\varepsilon\le1`$, the sum $`\mathrm{MLC}_k(f)=\sum_{|A|=k}[x_A]f`$ can be computed deterministically with $`2^{O(k)}n^{(\omega/6+\varepsilon)k}(s+n)^{O(1/\varepsilon)}`$ field operations.

The proof assembles standard tools around Theorem 3.2. I describe each step and check the counting, without reproducing every detail.

1. **Homogenize.** Strassen's homogenization lemma (cited, Lemma 5.2) extracts the degree-$`k`$ part $`f_k`$.
2. **Depth reduction.** The cited theorem [16, 17, 18] gives a normal form in which every product gate has at most five children, each of at most half its degree. The paper then makes the circuit alternate between sums and products (Alternation lemma, pages 18–19). It does this by propagating coefficient vectors through chains of sums, so no exponential path enumeration is needed.
3. **Partial expansion (Lemma 5.3).** Repeatedly expand the first factor of degree greater than $`h`$ through the circuit's sum and product gates. Each expansion has at most $`S`$ alternatives. The key count is the Claim on page 21: after $`r`$ expansions along one derivation, at least $`r+1`$ factor occurrences have degree greater than $`h/8`$. The reason is that every replacement product has two children of degree at least $`d/8`$. Its largest child has at most $`d/2`$, so the other at most four children carry at least $`d/2`$ between them, and the largest of those has at least $`d/8`$. Since all degrees sum to $`k`$, $`r<8k/h-1`$. The expansion tree therefore has depth $`O(k/h)`$ and at most $`S^{O(k/h)}`$ leaves, and each leaf is a scaled product of gates of degree at most $`h`$.
4. **Group into three (Lemma 5.4).** Greedy least-loaded-bin assignment gives three groups of degree at most $`k/3+2h/3`$. When the heaviest bin receives its last item, of degree $`d`$, it holds at most $`(k-d)/3`$.
5. **Disjointness equals multilinearity (Lemma 5.5).** Let $`a_i,b_i,c_i`$ be the squarefree coefficient tables of the three grouped products. A product of three squarefree monomials is squarefree iff their supports are pairwise disjoint. Hence $`\mathrm{MLC}_k(A_iB_iC_i)=\Delta(a_i,b_i,c_i)`$. The tables come from Boolean evaluations, via $`[x_A]g=\sum_{B\subseteq A}(-1)^{d-|B|}g(\mathbf 1_B)`$ for homogeneous $`g`$ of degree $`d=|A|`$ (Lemma 5.6).
6. **Arithmetic.** Take $`h=\max\{1,\lfloor\varepsilon k/4\rfloor\}`$, so $`k/h=O(1/\varepsilon)`$. Each summand costs $`2^{O(k)}n^{(\omega+\varepsilon)q/2}S^{O(1)}`$ with $`q\le(k+2h)/3`$. Here Theorem 3.2's odd-case "+1" is absorbed because $`\omega+\varepsilon\ge2`$. The computation on page 26 then gives exponent $`(\omega/6+\varepsilon/2)k+4/3`$.

The leading coefficient $`\omega/6`$ is below $`1/2`$ for any $`\omega<3`$, for example with Strassen's $`\log_27`$. This improvement over black-box methods does not contradict Pratt's Waring-rank lower bound, because the algorithm reads internal gates. The algorithm uses $`n^{\Theta(k)}`$ space.

Section 6 (packings, paths, trees, bounded treewidth) applies the same primitive through canonical three-way splits or homomorphism-polynomial circuits. I have not reproduced those proofs. For unweighted graph counting, the paper notes that its exponents are worse than those of Curticapean, Dell and Marx.

## What is proved here and what is cited

Proved in the paper: the identity of Lemma 3.4; the trace algorithm (Theorem 3.2); the zeta-basis restriction to (15) together with the padding argument; the evaluation in Corollary 4.2; and the expansion count, grouping and reduction in Section 5.

Cited: the existence of fast bilinear algorithms, which is just the definition of $`\omega`$; Strassen's asymptotic spectrum theorem; homogenization; the depth-reduction normal form; and all numerical bounds on $`\omega`$ and $`\alpha`$.

## Notes for careful readers

- **Numerical claims rest on references I cannot check (abstract; Sections 1.3, 3.7, 4.2, 5.7, 6.1).**
  - The headline "$`9\ell/8`$" and "$`3k/8`$" use $`\omega\le 9/4`$ and $`\alpha\ge1/2`$, attributed to reference [2], an arXiv number dated 2026.
  - Section 4.2 also uses a lower bound $`\omega\ge9/4`$ attributed to reference [9], an "OpenAI, November 2026 preprint".
  - The example $`\omega_{\mathbb F}(2,1,1)\le 25/8`$ is also attributed to [2].
  - These bounds are far stronger than the bounds I know (roughly $`\omega<2.372`$, $`\alpha>0.32`$), and I could not verify them. The symbolic statements (Theorems 3.2, 4.1 and 5.1, Corollary 4.2, and the Strassen-based $`\log_2 7/6`$ bound) do not depend on them. The paper does label the $`\omega\ge9/4`$ consequences as conditional. The abstract's "improve ... from $`4\ell/3`$ to $`9\ell/8`$", however, is unconditional only relative to the bound credited to [2].
- **Arguments I supplied or made explicit.**
  - The coefficient rule of Step 2 is stated more explicitly than on page 15: the coefficient is nonzero iff every element is covered at least twice, and the witness is then unique.
  - The submultiplicativity argument for (14) is sketched on page 14; I spelled it out.
  - The coordinate check of the convex combination in Corollary 4.2 (page 15–16) is mine.
  - In Theorem 3.2's proof, the reduction to $`p\ge q\ge r`$ also uses the fact that the constraints (9) are symmetric in $`p,q,r`$. The paper states only the trace symmetries.
  - In Lemma 5.3, the Claim needs every expanded product to have at least two children of degree greater than $`h/8`$. The paper derives this explicitly from homogeneity and balancing on page 21 ($`d_1\ge d_2\ge d/8>h/8`$), so this is not a gap.
- **Definition of $`\omega_{\mathbb F}(u,v,w)`$ (page 13).** It is called "the rank exponent" without an explicit formula. Reading it as $`\inf\{\gamma: R(\langle N^u,N^v,N^w\rangle)=O(N^\gamma)\}`$, as for $`\omega`$, makes both directions of Theorem 4.1 go through.
- **Direct-sum step (page 15).** This is the one place where a deep external theorem is essential. The upper bound needs only the definitions. The standard form of Schönhage's asymptotic sum inequality bounds direct sums in terms of the square exponent, $`\sum_i(n_im_ik_i)^{\omega/3}`$. It therefore recovers the needed bound $`B^{t+\omega(u,v,w)}`$ directly only in the square case $`u=v=w`$. The general rectangular case needs a rectangular analogue, or the spectrum theorem the paper cites. This alternative is my remark, not the paper's.
- **No errors found in the steps I traced:** the identity, the trace formula, the exponent bound (13), the restriction (15), Corollary 4.2, the expansion count, Lemma 5.4, and the final arithmetic on page 26. This is not a verification of the whole paper. The applications in Section 6 and the bit-complexity discussion in Section 6.5 were only read, not checked in detail.
