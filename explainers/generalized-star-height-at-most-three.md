<!-- {"key": "upload-eeae440333d9", "title": "Generalized Star Height at Most Three", "authors": "OpenAI", "summary": "Every regular language over a finite alphabet has a generalized regular expression (complement allowed) with stars nested at most three deep. The proof cuts a word into self-delimiting pieces, transmits a finite state across a cut in each piece using deliberately altered affine updates that can later be undone by Boolean operations, and handles the pieces where this fails with a second cut whose position is recovered from the failure itself.", "paper_url": "", "date": "2026-12-30", "model": "claude-opus-5-6"} -->
# Generalized Star Height at Most Three

OpenAI

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

A *generalized regular expression* over a finite alphabet $`\Sigma`$ is built from $`\emptyset`$, $`\{\varepsilon\}`$ and single letters by union, concatenation, complement (always relative to $`\Sigma^*`$) and Kleene star. Its *height* is the nesting depth of stars; the other operations cost nothing. In particular $`\Sigma^*=\neg\emptyset`$ has height 0, and intersections are free.

> **Theorem 1.1.** For every finite alphabet $`\Sigma`$ and every regular language $`L\subseteq\Sigma^*`$, some generalized regular expression over $`\Sigma`$ defining $`L`$ has height at most 3.

Without complement, star height is unbounded even over two letters (cited from Dejean and Schützenberger). With complement, height 0 already gives the star-free languages, and $`(aa)^*`$ needs height 1. The question is whether some fixed number of nested stars suffices for all regular languages. The theorem says three do. It does not exhibit a language needing more than one, and it bounds nesting only, not expression size.

## The setup, and where the obvious approach breaks

Every regular language is a finite union of fibers of a morphism $`T:\Sigma^*\to M`$ into a finite monoid, so it suffices to express each $`T^{-1}(m)`$. Let $`V=\mathbf F_2^M`$ with basis $`(e_m)`$, and let $`d\in M`$ act on the right by $`e_m d=e_{md}`$. Then $`e_{1}T(w)=e_{T(w)}`$, so computing $`T(w)`$ means tracking a vector in $`V`$.

Turning an automaton into an expression by eliminating states nests stars to a depth that grows with the automaton. A flatter plan is to cut the word into pieces $`e_1e_2\cdots e_r`$, cut each piece again as $`e=uv`$, and write one star over factors of the form (suffix of one piece)(prefix of the next). The prefix language $`P_x`$ should mean "the state on entry is $`x`$" and the suffix language $`Q_y`$ should mean "the state on exit is $`y`$".

This breaks because the two factors of a concatenation make their choices independently. The prefix knows $`x`$ and the letters of $`u`$; the suffix knows $`y`$ and the letters of $`v`$. Neither can check $`y=xT(e)`$, which needs both. The only thing they share is the position of the cut.

## The idea

Do not insist on the update $`x\mapsto xT(e)`$. Use an affine update $`x\mapsto xT(e)+b_e`$, with the shift $`b_e`$ chosen, as a function of the piece, so that independent guesses on the two sides of a cut can only succeed when they transmit the right state. The shift is harmless: running the computation from $`x`$ and from $`0`$ on the same word and subtracting removes it, and this uses only Boolean operations. The shift does two jobs. It makes the output insensitive to one unknown block, the one containing the cut. It also absorbs the single pair of disagreeing guesses that a "clock" on the cut position cannot rule out. The method fails on some exceptional pieces, but each failure leaves a visible trace near a known place in the piece. A second cut, placed much earlier, uses that trace to work out where it is, so its two sides agree on their guess. Two splits, one using the other as a subroutine, give heights $`0\to2\to3`$.

## Step 1: the split identity

This step says exactly what $`P_x`$ and $`Q_y`$ must satisfy. A *prefix code* $`E`$ is a set of nonempty words, none a proper prefix of another; words of $`E^*`$ then factor uniquely into members of $`E`$, called *episodes*. Suppose each episode $`e`$ determines a map $`G_e:S\to S`$ on a finite set. The *graph language* from $`x`$ to $`y`$ on $`D^*`$ is the set of $`w\in D^*`$ whose composite update sends $`x`$ to $`y`$.

> **Lemma 2.1 (Split identity).** Let $`D'\subseteq D\subseteq E`$ with $`E`$ a prefix code. Suppose (i) *soundness*: if $`w\in D^*`$ has a prefix $`uv`$ with $`u\in P_x`$, $`v\in Q_y`$, then $`uv`$ is exactly the first episode $`e`$ of $`w`$ and $`G_e(x)=y`$; and (ii) *completeness*: for every $`e\in D\setminus D'`$ and every $`x`$, $`e\in P_xQ_{G_e(x)}`$. If $`D`$, $`P_x`$, $`Q_y`$ have height at most 1 and the graph languages $`W_{x,y}`$ on $`(D')^*`$ have height at most $`H`$, then the graph languages on $`D^*`$ have height at most $`\max\{2,1+H\}`$.

The expression is
```math
D^*\cap\Big[W_{x,y}\cup\Big(\bigcup_i W_{x,i}P_i\Big)\Big(\bigcup_{j,i}Q_jW_{j,i}P_i\Big)^{*}\Big(\bigcup_l Q_lW_{l,y}\Big)\Big].
```

Every correct computation has this form: split each episode outside $`D'`$ by (ii), and group the runs of skipped episodes into $`W`$-factors. Conversely, read an accepted factorization from the left. The first $`W`$-factor starts at a true episode boundary, so by the prefix-code property it consumes whole episodes. The next $`P_iQ_j`$ also starts at a true boundary, so (i) says it is exactly one episode with the right update. Induction aligns everything. Soundness is therefore needed only at true boundaries, but for *every* pair of guesses. The height comes from $`D^*`$, which costs 2, and the middle star, which costs $`1+\max\{1,H\}`$.

## Step 2: undoing affine shifts

> **Lemma 2.2.** If $`G_e(v)=vL_e+b_e`$ on a finite vector space $`S`$ and $`R_{x,z}`$ are the graph languages of the composites, then the graph language from $`x`$ to $`y`$ for the product of the linear parts is $`\bigcup_{b\in S}(R_{x,y+b}\cap R_{0,b})`$, with the same height bound.

The composite on a word is $`v\mapsto vL+b`$, with $`L`$ the product of the linear parts. The output at $`0`$ is $`b`$, and the output at $`x`$ is $`y+b`$ exactly when $`xL=y`$. No invertibility is needed.

The second split must compute the affine maps of the first. Lemma 2.3 therefore turns $`v\mapsto vL+b`$ into the linear map $`(v,c)\mapsto(vL+cb,c)`$ on $`U=V\oplus\mathbf F_2`$; setting $`c=1`$ recovers the affine map.

## Step 3: hiding one coordinate

A cut falls inside some block, whose product neither side can read. This step makes one block irrelevant.

> **Lemma 2.4 (Shift table).** For a finite nonempty set $`A`$ and a finite vector space $`S`$ there is $`l\ge1`$, depending only on $`|A|`$ and $`|S|`$, such that for every $`f:A^l\to\mathrm{End}(S)`$ there is $`\beta_f:A^l\to S`$ with this property: for every tuple $`\mathbf a`$ and every $`x\in S`$, some coordinate $`i`$ can be varied over all of $`A`$ without changing $`xf(\cdot)+\beta_f(\cdot)`$.

Here is a small case. Take $`S=\mathbf F_2`$, $`A=\{0,1\}`$, $`l=2`$, and let $`f(a_1,a_2)`$ be multiplication by $`a_1+a_2`$. With no correction and $`x=1`$, changing either coordinate changes the output. With $`\beta(a_1,a_2)=a_1`$, the input $`x=0`$ gives $`a_1`$, so coordinate 2 is hidden; the input $`x=1`$ gives $`a_2`$, so coordinate 1 is hidden. The hidden coordinate depends on $`x`$, but $`\beta`$ does not. That order of quantifiers is what makes the update a function of the episode.

*Proof.* The cases $`|A|=1`$ and $`|S|=1`$ are trivial. Otherwise put $`a=|A|`$, $`q=|S|`$, and choose the values of $`\beta`$ independently and uniformly. For fixed $`x`$ and $`\mathbf a`$, a given line through $`\mathbf a`$ is constant with probability $`q^{1-a}`$, whatever $`f`$ is. The $`l`$ lines share only their center, so all fail with probability $`(1-q^{1-a})^l`$. This bad event depends only on cells at Hamming distance at most 1 from $`\mathbf a`$, so it is independent of the family of bad events with centers at distance more than 2. That leaves at most $`q(1+la+l^2a^2)`$ neighbors. The failure probability decays exponentially in $`l`$ and the neighborhood grows quadratically, so the Lovász local lemma (proved on pages 8–9) lets all bad events be avoided at once. $`\square`$

If a guess names all entries except the $`j`$-th, one side can check that the output equals $`Y`$ for *every* value of the missing entry. That is a finite test requiring no knowledge of the hidden block.

## Step 4: a clock that limits disagreement

The prefix guesses a *tag* $`\alpha`$ and the suffix a tag $`\lambda`$ from a finite set $`\Lambda`$. They share the cut $`k`$, so the prefix can test a function of $`k-t`$ and the suffix a function of $`q-k`$, where $`t`$ is a reference point at a fixed offset from the start and $`q`$ is one computed from later letters (not necessarily near the end of the episode). The two arguments sum to $`q-t`$, which the episode determines.

> **Lemma 3.1 (Robust tag clock).** For finite nonempty $`\Lambda`$ (with $`m=|\Lambda|`$) and $`\mathcal P`$ there are a finite-dimensional torus $`\mathcal T`$, sets $`I_\alpha,J_\alpha,W\subseteq\mathcal T`$, points $`v_p`$ for $`p\in\mathcal P`$, and constants $`\rho,\eta_0>0`$ such that:
> (i) for each $`z`$, the set $`\mathcal E_z=\{(\alpha,\lambda): z\in I_\alpha+J_\lambda\}`$ is either contained in the diagonal or is a single off-diagonal pair;
> (ii) if $`z\notin W`$, then for every $`\alpha`$ the set $`I_\alpha\cap(z-J_\alpha)`$ contains a ball of radius $`\rho`$;
> (iii) for every translate $`a`$, at most $`10^7\log(2m)`$ ordered pairs $`p\ne p'`$ satisfy $`a+v_{p'}-v_p\in W`$, and this survives moving each $`v_p`$ by less than $`\eta_0`$.

(The paper writes $`\eta`$ for $`\eta_0`$; that letter is reused later for something else.)

*Why (i) holds.* Some circle coordinates come from left/right partitions of $`\Lambda`$. For a left tag, $`I`$ lies within $`\epsilon`$ of 0 and $`J`$ at distance at least $`4\epsilon`$; for a right tag the roles are swapped. A left-to-right pair has total within $`2\epsilon`$ of 0, while a same-side pair has total at least $`3\epsilon`$ away, so they cannot share a total. About $`64\log(2m)`$ random partitions suffice so that whenever $`\alpha\neq\lambda`$ and $`\{\gamma,\nu\}\ne\{\alpha,\lambda\}`$, some partition puts $`\alpha`$ left, $`\lambda`$ right, and $`\gamma,\nu`$ together. An off-diagonal pair thus excludes everything except possibly its reversal.

To exclude the reversal, $`\lceil\log_2 m\rceil`$ further partitions into Types 1 and 2 separate all tags, and each receives a *batch* of coordinates. If both orientations occurred, then $`i_\alpha+j_\lambda=i_\lambda+j_\alpha`$, hence $`i_\alpha-j_\alpha=i_\lambda-j_\lambda`$. Type 1 sets are built around $`\{0,1,3\}/6`$ and $`\{2,4,5\}/6`$, so that $`i-j`$ is at least $`1/24`$ from 0 in *every* batch coordinate. A Type 2 vector must be within $`1/100`$ of 0 in a majority of the coordinates; two majorities intersect, so $`i-j`$ is within $`2/100`$ of 0 in *some* coordinate. These contradict each other.

*Why (ii) holds.* The set $`W`$ consists of totals with some left/right coordinate within $`6\epsilon`$ of 0, or some batch with *no* coordinate within $`1/200`$ of 0. Outside $`W`$, explicit decompositions with room to spare exist in each block (page 11).

*Why (iii) holds.* In a left/right coordinate, take $`v_{p_j}=\theta2^j`$. All differences are distinct and well separated, so each such coordinate obstructs at most one pair. In a batch, reserve one coordinate for every ordered list of $`F=400`$ directed pairs whose edges form a forest, and there set the differences to $`0,1/F,2/F,\dots`$; this is possible because a forest has no cycles. For any translate, one of those pairs lands within $`1/200`$ of 0 and is not obstructed. So the graph of obstructed pairs contains no forest with $`F`$ edges, hence has fewer than $`2F`$ non-isolated vertices and fewer than $`4F^2`$ directed pairs. The number of coordinates in a batch is huge but never enters the count. Summing gives the logarithmic bound. $`\square`$

## Step 5: markers, or else periodicity

The sides also need landmarks in the letters.

> **Lemma 4.1 (Local markers).** For $`d\ge2`$ and $`K>3d^2`$ there is a translation-invariant rule placing markers in words, decided by a bounded window, such that distinct markers are at distance at least $`d`$, and if $`[z-d,z+d]`$ has no marker then the block $`[z,z+K)`$ has a period less than $`d`$.

List the length-$`K`$ words with no period below $`d`$. For each in turn, mark its occurrences that are at distance at least $`d`$ from earlier markers. Two occurrences of one listed word cannot start at distance $`a<d`$, since $`a`$ would be a period. If the block at $`z`$ is listed, it was marked or blocked by a marker nearby.

By Lemma 4.2, two periodic words with periods $`a,b`$ that agree on $`ab`$ consecutive positions agree everywhere. So overlapping short-period blocks extend to one common periodic continuation, and a long marker-free stretch is a single periodic run.

## Step 6: the layout of an episode

An episode starts at $`s`$ and has a *sampling origin* $`t=s+L`$. In order, it contains:

1. **Early cuts** $`s+p`$, $`p\in\mathcal P`$, a fixed finite *stencil* used by the second split.
2. **Inner searches.** For $`0\le j\le g`$ and $`0\le u<B`$, $`f^u_j(t)`$ is the first inner marker in $`[z_j(t),z_j(t)+H_u]`$, where $`z_j(t)=t+(j+1)G`$, or $`\bot`$ if there is none. Here $`g`$ is the length from Lemma 2.4 for $`M`$ and $`V`$. The *outer cuts* of the first split lie among these searches, at offsets from $`t`$ forming a finite set $`\mathcal H`$ of multiples of $`B`$.
3. **End searches**, using a second, sparser marker rule: a smaller search $`\eta(t)`$ and a larger one $`\zeta(t)`$, both centered at a fixed offset from $`t`$.

The end is defined by $`\eta`$. If $`\eta(t)`$ finds a marker, put $`q_0=\eta(t)`$. Otherwise the letters at the search center form a short-period seed, and $`q_0`$ is the first later position where the word departs from the seed's periodic continuation. The episode ends at $`b=q_0+L_{\text{tail}}`$. The *clock anchor* is $`q=\zeta(t)`$ if present and $`q=q_0`$ otherwise. The set $`E`$ of complete episodes is a prefix code (Lemma 6.2), because all these data lie inside the episode and do not change when the word is extended.

The parameters are chosen in Section 5 and (33)–(38), and I summarize only the order, which is what prevents circularity:

- The stencil is a list of *kinds* (Step 9), each in $`\mu`$ copies. The stencil offsets have pairwise differences that are distinct modulo $`B`$, where $`B`$ is polynomial in $`\mu`$. The number $`m`$ of clock tags is a constant times $`B`$. We need $`\mu>20(10^7\log(2m)+4(g+1))+10`$, which holds for large $`\mu`$ because the right side grows only logarithmically. This is where the logarithm in Lemma 3.1 is essential.
- A provisional clock $`\varphi^0:\mathbf Z\to\mathcal T`$ fixes the stencil positions, a number $`R`$ of cut positions per block, and $`w_0=BR`$. Only then is the marker spacing $`d`$ chosen, larger than the stencil diameter $`h`$ and $`w_0`$. Then $`\varphi^0`$ is approximated by a final clock $`\varphi`$ whose period $`n`$ has only prime factors exceeding $`d`$, $`|M|!`$ and $`B`$. Two margins permit this late change: the tolerance $`\eta_0`$ preserves the count in Lemma 3.1(iii) for the stencil, and slack in the covering radius of the provisional net keeps the final net's covering radius below $`\rho`$.
- The widths $`H_u`$ are very far apart, then $`G`$ is chosen, then the end-marker scale, then the gaps. Lemmas 5.1 and 6.1 together record that every bounded window, even when computed from any of the false origins considered below, lies strictly inside the episode and on the correct side of the relevant cuts.

## Step 7: the first split

**Forcing a common end.** The clock helps only if the suffix uses the true $`q`$. A suffix starting at $`k`$ does not know $`t`$, but if $`k`$ is an outer cut then $`t`$ is one of the origins $`k-a`$, $`a\in\mathcal H`$. The *end guard* requires $`\eta`$ and $`\zeta`$ to be constant over all these origins, and requires the suffix to end where the end rule at one fixed reference origin says. Since $`t`$ is among the origins, a common marker value is the true one. If all the $`\eta`$'s are absent, the seeds overlap heavily, so they have the same continuation and the same first mismatch. Either way the suffix ends at the true $`b`$ and uses the true $`q`$ (Lemma 6.3).

**The exceptional set.** Let $`Z(t)`$ say that $`\eta`$ or $`\zeta`$ changes under some shift of $`t`$ by a multiple of $`B`$ of size at most $`w`$, where $`w`$ exceeds the diameter of $`\mathcal H`$. Let $`A_*(t,q)`$, with $`u=(q-t)\bmod B`$, say that at least one of these holds:

1. $`\varphi(q-t)\in W`$;
2. some $`f^u_j`$ changes when $`t`$ shifts by at most $`w_0`$;
3. some $`f^u_j(t)=\bot`$, yet the search extended by a further length $`H_{\text{ext}}`$ finds a marker.

Put $`D=\{e\in E: Z(t)\text{ or }A_*(t,q)\}`$.

**The update.** It is defined on every episode, including those in $`D`$, before any test is described:

- If $`\mathcal E_{\varphi(q-t)}`$ is a single off-diagonal pair $`(\alpha,\lambda)`$, put $`F_e(v)=vT_{s,b}+Y(\lambda)-X(\alpha)T_{s,b}`$, where $`X(\cdot),Y(\cdot)\in V`$ are the input and output states named in a tag.
- Otherwise, if some $`f^u_j(t)`$ is absent, put $`F_e(v)=vT_{s,b}`$.
- Otherwise the markers $`l_j=f^u_j(t)`$ cut the episode into $`A=T_{s,l_0}`$, $`d_i=T_{l_{i-1},l_i}`$ and $`C=T_{l_g,b}`$. Put $`F_e(v)=vAd_1\cdots d_gC+\beta(\mathbf d)`$, with $`\beta`$ the shift table for $`f_{A,C}:\mathbf a\mapsto(v\mapsto vAa_1\cdots a_gC)`$.

In all cases the linear part is the action of $`T_{s,b}=T(e)`$.

**The tests.** The prefix, with tag $`\alpha`$, requires $`x=X(\alpha)`$ and $`\varphi(k-t)\in I_\alpha`$. The suffix, with tag $`\lambda`$, requires the end guard, $`y=Y(\lambda)`$, $`\varphi(q-k)\in J_\lambda`$, and that the tag's field $`u`$ equal $`(q-k)\bmod B`$. There are two forms of tag.

- A *main tag* $`(j,u,A,C,\mathbf d_{-j},X,Y)`$ cuts between searches $`j-1`$ and $`j`$. The prefix checks $`A`$, the $`d_i`$ with $`i<j`$, and the certificate that inserting *any* $`a\in M`$ as the $`j`$-th entry gives output $`Y`$. The suffix checks the $`d_i`$ with $`i>j`$ and $`C`$, requiring its marker positions to agree over all $`R`$ origins this kind of cut allows.
- A *periodic tag* $`(j,u,m_p,X,Y)`$ cuts after search $`j`$. The prefix checks $`f^u_j(t)=\bot`$ and $`T_{s,k}=m_p`$. The suffix checks $`Y=Xm_pT_{k,b}`$.

> **Proposition 7.1 (First split).** With $`D'=D`$, these languages satisfy the soundness and completeness conditions of Lemma 2.1 on $`E`$ for the updates $`F_e`$.

*Soundness.* By the guard, $`b`$ and $`q`$ are true, so $`\varphi(q-t)=\varphi(k-t)+\varphi(q-k)\in I_\alpha+J_\lambda`$, that is, $`(\alpha,\lambda)\in\mathcal E_{\varphi(q-t)}`$.

If this set is a single off-diagonal pair, it is $`(\alpha,\lambda)`$, and $`F_e(X(\alpha))=Y(\lambda)`$ by definition. Nothing else about the tags needs to agree.

Otherwise $`\alpha=\lambda`$. Because $`B`$ divides $`k-t`$, the tag's $`u`$ is the true residue. For a main tag, the true origin is among those the suffix checked, so the two sides together verify every named product and the presence of all markers. The certificate covers the true hidden $`d_j`$, so $`F_e(x)=y`$. For a periodic tag, an absent search puts us in the second case of $`F_e`$, and $`y=xT_{s,k}T_{k,b}=F_e(x)`$.

*Completeness.* Let $`e\notin D`$ and $`x\in V`$. Since $`Z(t)`$ fails, the guard passes at every outer cut. Since $`\varphi(q-t)\notin W`$, each tag $`\alpha`$ has a ball of radius $`\rho`$ in $`I_\alpha\cap(\varphi(q-t)-J_\alpha)`$, and any cut with $`\varphi(k-t)`$ in that ball passes both clock tests.

If all markers are present, Lemma 2.4 gives a coordinate $`j`$ that can be hidden for this tuple and this $`x`$. Use the main tag with the true data. Its $`R`$ cuts have clock values forming a translate of a net of covering radius less than $`\rho`$, so one hits the ball. The suffix's alternative origins differ from $`t`$ by less than $`w_0`$, so failure of condition 2 makes its marker positions agree.

If some $`f^u_j(t)`$ is absent, failure of condition 3 leaves a long stretch without markers, hence a run of some period $`d'<d`$. Move the cut in steps of $`d'\cdot|M|!\cdot B`$. The prefix product stays fixed, because $`c^{i+|M|!}=c^i`$ for all $`c\in M`$ and $`i\ge|M|`$. The step is coprime to the clock period $`n`$, so the clock runs through all its values (Lemma 5.2), and one of them hits the ball. The suffix's equation then holds with $`Y=xT_{s,b}`$. $`\square`$

## Step 8: finding the cut on exceptional episodes

It remains to compute the same $`F_e`$ on $`D^*`$. Cut early, at $`k=s+p`$ with $`p\in\mathcal P`$. The suffix would like to know $`p`$. Its candidates for the origin are $`\tau_{p'}=k+L-p'=t+p-p'`$, and at the true one the predicate "$`Z`$ or $`A_*`$" holds *because* $`e\in D`$. If no other candidate satisfies it, the suffix has decoded $`p`$.

**Anchors for false origins.** To evaluate $`A_*`$ at $`\tau`$ we need an anchor $`Q_\tau`$: use $`\zeta(\tau)`$ if present, otherwise $`q_0`$. The two search sizes make this sensible. Every radius of the larger search exceeds every radius of the smaller one by more than $`2h`$. So if $`\zeta`$ is absent at one candidate, $`\eta`$ is absent at all of them, and all seeds share the true mismatch $`q_0`$. End markers are sparse, so at most 20 values $`Q_\tau`$ occur (Lemma 8.1).

> **Proposition 8.2 (Whole-stencil sparsity).** For each episode, fewer than $`\mu`$ ordered pairs $`p\ne p'`$ have $`Z(\tau)`$ or $`A_*(\tau,Q_\tau)`$ at $`\tau=t+p-p'`$.

*Proof.* Write $`\delta=p-p'`$. These differences are distinct modulo $`B`$. The stencil positions were also chosen (Section 5.2) so that any two of these differences are more than $`2w_0+2`$ apart as integers.

*End searches, at most 4 pairs.* If a search changes under an allowed shift, some end marker lies within $`w`$ of a boundary of its eligibility range, whose radius depends on the residue $`u`$ modulo $`B`$ of the marker's offset from the search center. Allowed shifts are multiples of $`B`$, so $`u`$ and the radius do not change during the shift. For a fixed search and a fixed side, all such boundaries lie in an interval shorter than the marker spacing, so only one marker is involved. For that marker, different $`\delta`$ give different $`u`$, and hence boundaries more than $`2w`$ apart. So at most one pair arises for each of two searches and two sides.

*Clock.* For a fixed anchor $`Q`$, the condition is $`\varphi(Q-t)+\varphi(p')-\varphi(p)\in W`$. Lemma 3.1(iii) allows at most $`10^7\log(2m)`$ pairs, whatever the translate $`\varphi(Q-t)`$ is.

*Inner markers, at most 3 pairs for each $`Q`$ and $`j`$.* The left ends of the searches, with their allowed shifts, sweep an interval shorter than $`d`$, so at most one marker is there, and at most one $`\delta`$ has its left end within $`w_0`$ of it, because the $`\delta`$'s are more than $`2w_0+2`$ apart. For every other $`\delta`$, a failure of type 2 or 3 forces the first marker after the left end to lie within $`\max(H_{\text{ext}},w_0)`$ of the right end. Only two markers can be that first marker: one inside the sweep, or the first one after it. The right ends for different $`\delta`$ are far apart, because the residues $`u=(Q-t-\delta)\bmod B`$ differ and the widths $`H_u`$ are far apart. So each of the two markers accounts for at most one pair.

The total is at most $`4+20\,(10^7\log(2m)+3(g+1))<\mu`$. $`\square`$

**The decoder.** The suffix computes all $`\zeta(\tau_{p'})`$. If one is absent, it requires all $`\eta(\tau_{p'})`$ to be absent and requires its own end to match the end rule at a fixed reference candidate, which supplies $`q_0`$. It then requires exactly one slot $`p'`$ to satisfy the predicate, and finally checks its end against the end rule at the decoded origin.

> **Lemma 8.3 (Suffix decoder).** Paired with a genuine stencil prefix of a first episode $`e\in D`$, a successful decoder finds the true slot and ends at the true $`b`$. For each $`e\in D`$, fewer than $`\mu`$ slots fail.

For soundness, the bounded windows lie inside the true episode, so the suffix reads their true contents even if it proposes a wrong end. If some $`\zeta`$ is absent, the reference check already forces the true $`q_0`$. If all are present, every anchor is bounded data. In both cases the true slot satisfies the predicate *before* uniqueness is imposed, so a unique witness must be the true one, and the last check forces $`b`$. For completeness, a slot $`p`$ can fail only because of an extra witness $`p'\ne p`$. Distinct failing $`p`$ give distinct pairs counted in Proposition 8.2, so fewer than $`\mu`$ fail. Every kind has $`\mu`$ copies, so at least one copy of each kind works. $`\square`$

## Step 9: the second split

Now the sides can agree on a slot, but the block containing the cut is still unreadable. Fixed boundaries $`b'_0=s<b'_1<\dots<b'_{g'}`$ divide the early region into blocks with products $`d'_1,\dots,d'_{g'}`$, where $`g'`$ is the length from Lemma 2.4 for $`M`$ and $`U`$.

Everything in the definition of $`F_e`$ apart from the product $`m'`$ of the early region is determined by letters after $`b'_{g'}`$. So those letters determine a table $`\psi_e:M\to\mathrm{End}(U)`$, obtained by evaluating the three-case formula for $`F_e`$ with a *hypothetical* early product $`m'`$ and taking the linear lift. At the actual product, $`\psi_e(T_{s,b'_{g'}})=\widehat F_e`$, the lift of $`F_e`$. Set $`f'_\psi(a_1,\dots,a_{g'})=\psi(a_1\cdots a_{g'})`$ and
```math
G_e(x)=xf'_{\psi_e}(\mathbf d')+\beta_{f'_{\psi_e}}(\mathbf d'),\qquad x\in U .
```
This is an affine map with linear part $`\widehat F_e`$. Lemma 2.4 is needed here for an arbitrary table $`f`$, since $`\psi_e`$ has no special structure.

A *kind* is a tuple $`(j,x,y,\mathbf d'_{-j},\psi)`$, and all such tuples occur in the stencil. The prefix picks a slot in block $`j`$, checks its input state, the blocks before $`j`$, and the certificate that every value of the $`j`$-th entry gives output $`y`$. The suffix decodes the slot, checks the output state and the blocks after $`j`$, and checks that the table it computes equals $`\psi`$.

> **Proposition 9.1 (Second split).** These languages satisfy the conditions of Lemma 2.1 on $`D`$ for the updates $`G_e`$, with nothing skipped ($`D'=\emptyset`$).

For soundness, the decoder makes both sides use the same slot and the true end, so together they verify everything except $`d'_j`$, which the certificate covers. For completeness, given $`x`$, Lemma 2.4 supplies $`j`$; the kind with the true data is in the stencil, and Lemma 8.3 supplies a working copy. $`\square`$

## Step 10: the pieces have height at most 1

All prefix languages are finite, since their lengths come from a finite list, so they have height 0. For $`E`$, $`D`$ and the suffix languages, the end rule does the work. Either the end is at bounded distance from the start, or the word is a bounded beginning, a repetition of a short word up to the first mismatch, and a tail of fixed length. So each language lies in a finite union of templates $`ac^ib`$ with $`a,b,c`$ fixed words. This holds for each suffix on its own, even one built on false guesses, because every suffix test includes an exact end check.

On one template, everything the tests use is ultimately periodic in $`i`$: letters in bounded windows, monoid products (powers of $`T(c)`$), lengths modulo fixed integers, and agreement with a periodic continuation. The accepted exponents therefore form a finite set plus finitely many progressions, and each progression is $`ac^{i_1}(c^{\ell})^*b`$, of height 1 (Lemma 10.1, Proposition 10.2).

The remainder language $`N_{\text{end}}=\neg(E\Sigma^*)`$, the words with no episode as a prefix, has height at most 1. Its long members are again covered by such templates, so $`B_f=N_{\text{end}}\cap T^{-1}(f)`$ has height at most 1 (Lemma 10.3).

## Step 11: assembly

1. Apply Lemma 2.1 to the second split. The skipped domain is empty, so its graph languages are $`\{\varepsilon\}`$ or $`\emptyset`$, of height 0. The graph languages of $`G_e`$ on $`D^*`$ have height at most 2.
2. Lemma 2.2 removes the shifts and gives graph languages for products of the $`\widehat F_e`$. Restricting to vectors $`(v,1)`$ gives those of $`F_e`$ on $`D^*`$, still of height at most 2.
3. Apply Lemma 2.1 to the first split, with these as the skip languages. This is legitimate because $`F_e`$ was defined identically on all of $`E`$. The height is at most $`\max\{2,1+2\}=3`$.
4. Lemma 2.2 removes the shifts of $`F_e`$, leaving the action of $`T(e)`$. Starting from $`e_1`$, this gives $`A_d=E^*\cap T^{-1}(d)`$ with height at most 3.
5. Every word factors as episodes followed by a word of $`N_{\text{end}}`$. So a language recognized by $`J\subseteq M`$ equals $`\bigcup_{df\in J}A_dB_f`$, of height at most 3. $`\square`$

The local lemma, the marker lemma and the split and recovery lemmas are all proved in the paper, though it credits earlier sources for the methods. The two companion papers, with bounds 13 and 4, are cited for context, and I found no step that relies on their theorems.

## Notes for careful readers

I followed the argument through all sections and found no step that I believe fails. This is a careful reading, not an independent verification.

**Summarized rather than proved here.** The explicit decompositions behind Lemma 3.1(ii) (page 11), the full list of parameter inequalities (Section 5 and (33)–(38)), the window bookkeeping of Lemma 6.1, and the case analysis in Lemma 10.1 and Lemma 10.3.

**Arguments I made explicit.**

- *Proposition 8.2, inequality (55).* The paper passes directly from "eligibility changes" to (55). The reason is this: let $`x`$ be the marker's offset from the search center. If exactly one of $`|x|\le D`$ and $`|x-v|\le D`$ holds and $`|v|\le w`$, then $`x`$ is within $`w`$ of $`D`$ or of $`-D`$.
- *Proposition 7.1, completeness.* A cut with $`\varphi(k-t)`$ in the ball inside $`I_\alpha\cap(\varphi(q-t)-J_\alpha)`$ passes the suffix's clock test as well, because $`\varphi(q-k)=\varphi(q-t)-\varphi(k-t)\in J_\alpha`$.
- *Lemma 2.4.* The two-coordinate example over $`\mathbf F_2`$ is mine. It illustrates one function $`f`$ and does not claim that $`l=2`$ works for all $`f`$ with those sizes.

**Notation that may mislead (not errors).**

- $`\eta`$ is the perturbation tolerance in Lemma 3.1 and the smaller end search from Section 6 on. I wrote $`\eta_0`$ for the first.
- $`\beta`$ denotes shift tables (Lemma 2.4) and also the stencil boundary offsets $`\beta_j`$ (Section 5.2).
- $`b`$ is an episode's endpoint, a translation vector, and a fixed word in the templates $`ac^ib`$.

**Loose constants.** The proof of Lemma 8.1 gives at most 8 anchors, not 20, and the count in Lemma 3.1 gives $`(66+8\cdot400^2)\log(2m)`$, about $`1.28\cdot10^6\log(2m)`$, rather than $`10^7\log(2m)`$. Neither affects the result.
