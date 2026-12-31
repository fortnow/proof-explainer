<!-- {"key": "upload-82fe36dc1aba", "title": "A sofic shift with no equal-entropy cover", "authors": "requirebuzz", "summary": "For every d ≥ 2 the paper constructs a factor of a full shift on Z^d whose entropy is strictly smaller than that of every shift of finite type covering it. The shift contains rectangles whose left and right halves must carry different data. This condition has a high-rank matrix, while any cover, once resampled locally, can only produce a low-rank one, and the discrepancy costs entropy.", "paper_url": "", "date": "2026-12-31", "model": "claude-opus-5-6"} -->
# A sofic shift with no equal-entropy cover

requirebuzz

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Fix a dimension $`d`$ and a finite alphabet. A *subshift* $`X`$ on $`\mathbb{Z}^d`$ is a closed, translation-invariant set of colorings of $`\mathbb{Z}^d`$ by the alphabet. If $`\mathcal{L}_Q(X)`$ denotes the set of patterns that points of $`X`$ show on a finite cube $`Q`$, the *topological entropy* $`h(X)`$ is the limit of $`|Q|^{-1}\log|\mathcal{L}_Q(X)|`$ as $`Q`$ grows. It is the exponential growth rate, per site, of the number of visible patterns.

- A *full shift* is the set of all colorings.
- A *shift of finite type* (SFT) is the set of colorings that avoid a finite list of forbidden patterns at every translate. I will call checking one forbidden pattern at one location a *test*.
- A *factor map* is a continuous, shift-commuting surjection. Equivalently, it is a surjection given by a local rule with a finite window.
- A *sofic shift* is a factor of an SFT. An SFT together with a factor map onto $`X`$ is a *cover* of $`X`$.

A useful analogy is nondeterminism. The SFT is a locally checkable labeling with hidden fields, and the sofic shift is what remains when the hidden fields are forgotten. The hidden fields act as a witness. Since factor maps cannot raise entropy, $`h(Y)\ge h(X)`$ for every cover $`Y`$ of $`X`$. The question is whether some cover always achieves equality, so that the witness costs no entropy.

> **Theorem 1.** For every $`d\ge 2`$ there is a positive-entropy factor $`X_d`$ of a full shift on $`\mathbb{Z}^d`$ such that $`h(Y)>h(X_d)`$ for every SFT cover $`Y`$ of $`X_d`$.

The paper attributes the question to Hochman and Meyerovitch and, through Desai, to Weiss (page 1). It also cites Desai for the fact that covers can have entropy arbitrarily close to that of the sofic shift. Together with that cited result, Theorem 1 says that for $`X_d`$ the infimum of cover entropies is $`h(X_d)`$ and is not attained.

## Why the usual argument fails, and what replaces it

The standard way to show that a local witness is too weak is a counting and swapping argument. Take a region $`L`$ with about $`n^d`$ sites. A cover with bounded-range tests communicates between $`L`$ and the rest of the world only through a collar of about $`n^{d-1}`$ sites. If $`L`$ can hold more patterns than the collar has states, two patterns share a collar state and can be swapped. For a rule such as "the left half equals the right half", swapping breaks the rule, so no cover exists at all.

That proves too much here, because $`X`$ must have a cover. The paper uses the opposite rule, "the left half *differs from* the right half". Swapping one left half for another usually leaves the halves different, so no contradiction arises. There is also a cheap witness, namely the position of one mismatch. This is the familiar situation in communication complexity, where disequality is easy nondeterministically.

The cheap witness is ambiguous, however: a pair with many mismatches has many witnesses. An unambiguous witness would split the matrix of allowed pairs into one rank-one piece per collar state. The matrix for disequality, $`J-I`$, has full rank, so this is impossible with few collar states. An equal-entropy cover need not be exactly unambiguous, so the rank argument must be made robust, and entropy does that.

The idea in one paragraph: suppose a cover is given. Pick a uniformly random visible pattern and one lift of it to the cover. Now erase many far-apart left halves in the lift and refill each one uniformly among all fillings its collar allows. The result is still a legal pattern of the cover, and its entropy has gone up by a relative entropy measuring how far the original was from the refilled version. After refilling, a left half depends on the outside only through its collar, so the matrix of (left data, right data) probabilities has low rank. Before refilling, it was a multiple of the full-rank disequality matrix. The two distributions are therefore a definite distance apart at every one of the many locations, and the entropy gain is a positive amount per site.

## The rank obstruction (Lemma 2)

First, a reduction. Any factor map from an SFT can be made *one-block*, meaning that each visible symbol depends only on the hidden symbol at the same site. One replaces hidden symbols by overlapping windows of them (page 2). The new SFT is conjugate to the old one, so its entropy is unchanged.

> **Lemma 2.** Let $`X`$ have a one-block cover by an SFT $`Y`$ on alphabet $`B`$, with every forbidden support of sup-norm diameter at most $`r`$. Fix pairwise disjoint finite sets $`L,R,F`$, a pattern $`w`$ on $`F`$, and $`s`$ distinct patterns $`l_i`$ on $`L`$ and $`r_j`$ on $`R`$. Let $`T=(L+[-r,r]^d)\setminus L`$, and suppose $`L,R,F,T`$ fit inside a cube of side $`a`$. Suppose that, under the uniform law on $`\mathcal{L}_Q(X)`$, the matrix
> ```math
> P_{ij}=\Pr(X_L=l_i,\ X_R=r_j,\ X_F=w)
> ```
> equals $`pM`$ for each translate of the side-$`a`$ cube in any sufficiently large cube $`Q`$. Here $`M`$ is fixed with least singular value $`\sigma>0`$, and $`p\ge p_0>0`$ may depend on the placement. If $`|B|^{|T|}<s`$, then
> ```math
> h(Y)-h(X)\ \ge\ \frac{p_0^2\sigma^2}{2a^d}.
> ```

The set $`T`$ is the collar of $`L`$. It may overlap $`R`$ and $`F`$, which does no harm.

**Step 1: a random hidden word.** The aim is to put the entropy of $`X`$ inside $`Y`$. Pack $`Q`$ with disjoint translates of the side-$`a`$ cube, indexed by $`\nu`$, and write $`L_\nu,R_\nu,F_\nu,T_\nu`$ for the copies. Let $`C=Q\setminus\bigcup_\nu L_\nu`$ be the exterior. For each visible word on $`Q`$, fix one point of $`Y`$ lying over it and restrict that point to $`Q`$. Applying this to a uniformly random visible word gives a random hidden word $`Z`$. The visible word can be read off from $`Z`$, so $`H(Z)=\log|\mathcal{L}_Q(X)|`$.

**Step 2: resampling is legal.** A test that meets $`L_\nu`$ has diameter at most $`r`$, so it lies in $`L_\nu\cup T_\nu`$. That set lies in the $`\nu`$th cube, so no test meets two different interiors. Now take a global point of $`Y`$ whose exterior is $`c`$ and replace each interior by any filling that passes all tests against its own collar $`c_{T_\nu}`$. Every test still passes, so the result is a point of $`Y`$. Hence the legal fillings of $`L_\nu`$ depend only on the collar, and different interiors may be refilled simultaneously. Let $`U_{\nu,t}`$ be the uniform law on legal fillings of $`L_\nu`$ given collar state $`t`$.

Define $`Z'`$ by keeping $`Z_C`$ and drawing each interior independently from $`U_{\nu,Z_{T_\nu}}`$. Then $`Z'`$ takes values in $`\mathcal{L}_Q(Y)`$, so $`H(Z')\le\log|\mathcal{L}_Q(Y)|`$.

**Step 3: the entropy gain is a relative entropy.** Let $`N_\nu`$ be the number of legal fillings of $`L_\nu`$ given its collar. Because the refillings are independent and uniform,
```math
H(Z')=H(Z_C)+\sum_\nu \mathbb{E}\log N_\nu .
```
For the original word, the chain rule and subadditivity give
```math
H(Z)\le H(Z_C)+\sum_\nu H(Z_{L_\nu}\mid Z_C).
```
The original interior is itself a legal filling. For any law $`\mu`$ on a set of $`N`$ elements, $`\log N-H(\mu)`$ is the relative entropy of $`\mu`$ from uniform. Subtracting,
```math
\log|\mathcal{L}_Q(Y)|-\log|\mathcal{L}_Q(X)|\ \ge\ \sum_\nu \mathbb{E}\,D_{\mathrm{KL}}\bigl(\mathrm{Law}(Z_{L_\nu}\mid Z_C)\,\|\,U_{\nu,Z_{T_\nu}}\bigr).
```
Each summand is also the relative entropy between the joint laws of (exterior, $`\nu`$th interior) before and after resampling, because the exterior has the same law in both.

**Step 4: resampling forces low rank.** Fix $`\nu`$ and look only at which event $`(l_i,r_j,w)`$ occurs, if any. Before resampling, the probabilities form $`P=pM`$. Let $`\pi`$ be the one-block projection. After resampling they form
```math
P'_{ij}=\sum_t U_{\nu,t}(\pi=l_i)\ \Pr(Z_{T_\nu}=t,\ \pi Z_{R_\nu}=r_j,\ \pi Z_{F_\nu}=w).
```
For each collar state $`t`$, the summand is a function of $`i`$ times a function of $`j`$, which is a matrix of rank at most one. There are at most $`|B|^{|T|}`$ collar states, so $`\operatorname{rank}P'\le|B|^{|T|}<s`$. This is where the hypothesis on $`s`$ is used.

**Step 5: low rank is far from $`pM`$.** Since $`P'`$ is $`s\times s`$ with rank below $`s`$, there is a unit vector $`v`$ with $`P'v=0`$. Then
```math
\|(P-P')v\|_2=p\,\|Mv\|_2\ge p_0\sigma .
```
The operator norm is at most the Frobenius norm, which is at most the sum of absolute values of the entries. So the entrywise $`\ell^1`$ distance between $`P`$ and $`P'`$ is at least $`p_0\sigma`$.

**Step 6: collect.** Merging outcomes into the $`s^2`$ displayed events and one residual event cannot increase relative entropy (data processing). Pinsker's inequality, in natural logarithms, says that relative entropy is at least half the squared $`\ell^1`$ distance. So each $`\nu`$ contributes at least $`p_0^2\sigma^2/2`$. The number of cubes divided by $`|Q|`$ tends to $`a^{-d}`$. Dividing by $`|Q|`$ and letting $`Q`$ grow gives the lemma.

The bound $`p\ge p_0`$ must not depend on $`Q`$ or on the placement, since otherwise the gain per site could vanish. The construction has to guarantee this.

## The shift: rectangles whose halves differ (Section 3)

We now need one shift containing disequality gadgets of every size, because the size used against a cover will depend on the cover. It must also be a factor of a full shift. Work first in the plane.

The alphabet has two blank symbols and finitely many *occupied* symbols. An occupied symbol carries visible fields and hidden fields. Every test fits in a $`2\times2`$ square and is imposed only when all the sites it inspects are occupied. This convention has two consequences used later: replacing sites by blanks never creates a violation, and a blank frame isolates whatever it surrounds.

**Visible fields: shape.** Each occupied site has a row type ($`T`$, $`M`$ or $`B`$, for top, middle, bottom), a column type ($`L_s,L_m,L_e,R_s,R_m,R_e`$, for start, middle and end of the left and right halves), a data bit and two signal bits. Neighbor rules make row types read $`TM^{+}B`$ downward and column types read $`L_sL_m^{*}L_eR_sR_m^{*}R_e`$ rightward. A *complete rectangle* is a fully occupied rectangle with top row $`T`$, bottom row $`B`$, left column $`L_s`$ and right column $`R_e`$.

The signals fix the proportions. The $`+`$ signal is 1 at the top left corner and is copied from northwest to southeast. Wherever it is 1, being in the bottom row must coincide with being in column type $`R_s`$. So the diagonal from the corner must reach the bottom row and the first right-half column at the same step, which makes the left half-width equal to the height minus one. The $`-`$ signal does the same from the top right corner, ending at $`L_e`$. Every complete rectangle is therefore $`2n`$ wide and $`n+1`$ high for some $`n\ge2`$, and each half holds $`n(n+1)`$ data bits. Conversely, on such a rectangle the *standard signals*, 1 exactly on the two diagonals, pass all the visible tests.

**Hidden fields: a mismatch witness.** The four hidden rules (page 3) do the following in a complete rectangle.

1. A row selector with states $`0,1,2`$ is constant along rows and moves downward only by $`00,01,12,22`$. It cannot be 2 at the top or 0 at the bottom, so exactly one row has state 1.
2. A column selector does the same horizontally in each half, so each half has exactly one selected column.
3. A transport bit marks the selected left column in the top row and is copied from northwest to southeast. Over the $`n`$ steps from top to bottom it moves $`n`$ columns right, which is exactly the half-width. At the bottom it must mark the selected right column, so the two selected columns have the same relative index.
4. One hidden bit $`b`$ is constant over the rectangle. At the selected position, the left data bit must be $`b`$ and the right data bit must be $`1-b`$.

If the hidden fields can be filled in, the two data arrays differ at the selected coordinate. Conversely, if they differ somewhere, select such a coordinate, transport the marks (with zeros entering from the left edge, as rule 3 requires) and let $`b`$ be the left bit there. So a complete rectangle with standard signals can be completed exactly when its two data arrays differ.

For example, when $`n=2`$ the rectangle is 4 wide and 3 high, and each half holds 6 bits. If the halves differ in exactly three positions, there are exactly three hidden completions, one for each mismatch, since everything else is determined by the selected coordinate. This is the ambiguity discussed above. It shows only that this particular cover is wasteful; Lemma 2 is needed to handle every cover.

**A factor of a full shift.** Let $`Y_0`$ be the SFT defined by all these tests. Given an arbitrary coloring, replace every site of every violated test by a fixed blank, all at once. In the output, a fully occupied test support is unchanged from the input, and its test was not violated, or it would have been erased. So the output lies in $`Y_0`$. Points of $`Y_0`$ are left alone, so this local map takes the full shift *onto* $`Y_0`$. Forgetting the hidden fields then gives $`X_2`$. For $`d>2`$, apply the planar tests separately in each of the parallel two-dimensional layers to get $`X_d`$. Since the two blanks may be placed freely, $`h(X_d)\ge\log2`$.

## Putting the pieces together (Section 4)

Let $`Y`$ be any SFT cover of $`X_d`$, recoded to be one-block, with alphabet $`B`$ and test diameter at most $`r`$. We must check the hypotheses of Lemma 2.

**The gadget.** Take a $`2n\times(n+1)`$ complete rectangle with fixed types and standard signals, surrounded by a one-site blank frame. In dimension $`d`$, stack one copy in each of $`k=n^{d-2}`$ layers. (The paper calls this number $`j`$; I write $`k`$ because $`j`$ is also a matrix index.) Let $`L`$ and $`R`$ be the stacked left and right halves, $`F`$ the stacked frames, $`w`$ the blank pattern on $`F`$, and $`D=L\cup R\cup F`$. With $`u=2^{n(n+1)}`$, each side has $`s=u^{k}`$ possible data arrays. List them in the same order on both sides.

**The matrix.** A pair of arrays is admissible exactly when the halves differ in *every* layer. The 0–1 matrix of admissible pairs is therefore
```math
M=(J_u-I_u)^{\otimes k},
```
where $`J_u`$ is the all-ones matrix. The eigenvalues of $`J_u-I_u`$ are $`u-1`$ and $`-1`$, and those of $`M`$ are products of $`k`$ of these. Since $`M`$ is symmetric, its singular values are the absolute values of its eigenvalues, and the smallest is $`\sigma=1`$.

**The probabilities are exactly $`pM`$.** Fix a large $`Q`$ and a placement of $`D`$ in it. Let $`m_0`$ be the number of patterns on $`Q\setminus D`$ that occur in $`X_d`$. Take any such pattern, lift it to a point of $`Y_0`$ and blank out $`D`$; this remains in $`Y_0`$. Insert the framed gadget with any admissible pair and a valid hidden completion. A test touching the rectangle lies in a $`2\times2`$ square in one layer, so it sees only the rectangle and its frame, never an occupied exterior site. All tests pass. So every exterior pattern combines with every admissible pair, and each admissible entry corresponds to exactly $`m_0`$ visible words. An inadmissible entry corresponds to none, because a lift to $`Y_0`$ would complete a rectangle whose halves agree.

Under the uniform law the matrix is thus $`pM`$ with $`p=m_0/|\mathcal{L}_Q(X_d)|`$. If $`A`$ is the visible alphabet, there are at most $`m_0|A|^{|D|}`$ visible words in total, so $`p\ge p_0:=|A|^{-|D|}`$. This bound does not depend on $`Q`$ or on the placement, as Lemma 2 requires.

**Volume beats surface.** The set $`L`$ is a box with sides $`n`$, $`n+1`$ and, in the remaining $`d-2`$ directions, $`n`$. Its collar of thickness $`r`$ has $`O_{r,d}(n^{d-1})`$ sites, so the number of collar states satisfies
```math
\log|B|^{|T|}=O_{r,d}(n^{d-1})\log|B|,\qquad\text{while}\qquad \log s=n(n+1)n^{d-2}\log2 .
```
The right side grows like $`n^d`$, so for large $`n`$ we have $`|B|^{|T|}<s`$. As a concrete case, let $`d=2`$, $`r=1`$ and $`|B|=2^{10}`$. The collar has $`4n+6`$ sites, and the condition becomes $`10(4n+6)<n(n+1)`$, which holds from $`n=41`$ on.

Fix such an $`n`$ and a cube of side $`a`$ containing $`D`$ and $`T`$. Lemma 2 gives
```math
h(Y)-h(X_d)\ \ge\ \frac{|A|^{-2|D|}}{2a^d}\ >\ 0 .
```
This proves Theorem 1. The size $`n`$, and hence the bound, depends on $`r`$ and $`|B|`$, so more elaborate covers get a weaker bound. That is consistent with the cited result that covers can come arbitrarily close.

The hypothesis $`d\ge2`$ enters through the planar gadget. The comparison above also shows why one dimension is different: there the collar of an interval has bounded size, but so does the information a sofic shift can carry across a cut, so matrices of this kind have bounded rank.

The paper states that its construction does not settle the zero-entropy version of the question (page 4).

## Notes for careful readers

I found no step that fails. This is a reading of the argument and not a formal verification.

**Arguments supplied here that the paper leaves brief or implicit**

- Lemma 2, entropy display (page 2): the paper cites the chain rule and conditional subadditivity. I wrote out the two entropy formulas and the identity between $`\log N-H`$ and relative entropy from uniform.
- Lemma 2, end of proof (page 2): I spelled out the passage from the kernel vector to the entrywise $`\ell^1`$ bound, through the operator and Frobenius norms.
- Section 4, the matrix $`pM`$ (page 4): the paper counts the words for allowed entries. That the other entries are exactly zero follows from the Section 3 equivalence, and I stated this explicitly. I also made explicit that blanking out $`D`$ keeps a point in $`Y_0`$.
- Section 3, number of completions: the remark that a rectangle with standard signals has exactly one hidden completion per mismatch is mine. It is not used in the proof.
- The comparisons with swapping arguments, with communication complexity and with dimension one are also mine and are not used in the proof.

**Wording and notation**

- Section 1 (page 1) says that a strict gap for each cover "need not be uniform over all covers". Given the cited result of Desai, the stronger statement holds: for $`X_d`$ the gap *cannot* be uniform.
- Several letters have two meanings. $`T`$ is a collar in Lemma 2 and a row type in Section 3; $`B`$ is the cover's alphabet and a row type; $`M`$ is a matrix and a row type; $`j`$ is a column index in Lemma 2 and the number of layers in Section 4. The context settles each case.

**Not checked**

- I did not check the cited sources. This covers the attribution and location of the question in [1] and [2], and Desai's approximation result. The proof of Theorem 1 does not depend on them, but the statements about the history of the question and about non-uniformity do.
