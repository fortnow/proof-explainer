<!-- {"key": "arxiv-2612.32313", "title": "A proof of Graver's maximality conjecture", "authors": "Bill Jackson, Shin-ichi Tanigawa", "summary": "The paper proves that the generic 3-dimensional rigidity matroid on a complete graph is the unique maximal matroid in which every K₅ is a circuit, which settles Graver's maximality conjecture in dimension three. The proof reduces this to excluding two kinds of degenerate motion on five vertices. It excludes them by showing that, in a minimal counterexample, a single matrix controls the motion near low-degree vertices, and that its quadratic form would have too many generic zeros.", "paper_url": "https://arxiv.org/abs/2612.32313v1", "date": "2026-12-24", "model": "claude-opus-5-6"} -->
# A proof of Graver's maximality conjecture

Bill Jackson, Shin-ichi Tanigawa

*An AI-written explainer of [the paper](https://arxiv.org/abs/2612.32313v1). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Place the vertices of a graph at generic points of $`\mathbb R^3`$, meaning that all coordinates are algebraically independent over $`\mathbb Q`$. Treat the edges as rigid bars. Each edge imposes one linear condition on the velocities of the vertices. A set of edges is *independent* if its conditions are linearly independent. The independent sets do not depend on which generic placement was chosen, so they define a matroid $`\mathcal R_3(V)`$ on the edge set $`K(V)`$ of the complete graph on $`V`$.

In two dimensions, independence has a simple counting characterization (Pollaczek-Geiringer, Laman). In three dimensions the analogous count is necessary but not sufficient, and no combinatorial characterization was known.

A *$`K_5`$-matroid* on $`K(V)`$ is a matroid in which the edge set of every 5-vertex complete subgraph is a circuit. The matroid $`\mathcal R_3(V)`$ is one example. For two matroids on the same ground set, write $`M_1\preceq M_2`$ if every independent set of $`M_1`$ is independent in $`M_2`$.

> **Theorem 1.1.** For every finite vertex set $`V`$, $`\mathcal R_3(V)`$ is the unique maximal $`K_5`$-matroid on $`K(V)`$ in the weak order $`\preceq`$.

So a set of edges is dependent in generic 3-space only when the rule "every $`K_5`$ is a circuit", together with the matroid axioms, forces it to be.

Combined with a rank formula from earlier work [2, Theorem 5.7(a)], this gives Theorem 1.2. A set $`F`$ is dependent exactly when there are 5-sets $`S_1,\dots,S_t`$ with $`t\ge 1`$, each $`K(S_i)`$ containing an edge not in the earlier ones, such that $`\bigl|\bigcup_i K(S_i)\setminus F\bigr|<t`$. That is a polynomial-size certificate of dependence. Independence has an NP certificate, obtained from the Schwartz–Zippel lemma, so independence testing and deciding generic 3-rigidity both lie in NP ∩ coNP. The paper notes that a deterministic polynomial-time algorithm is still open.

## The obvious approach and where it breaks

The natural proof is induction on vertices. An independent set in a $`K_5`$-matroid has at most $`3|V|-6`$ edges, so some vertex has degree at most 5. Delete that vertex, apply induction to the rest, and put it back.

Putting back a vertex of degree 3 or 4 was long known to preserve independence. A vertex of degree 5 is the problem. The two operations needed, *X-replacement* and *double V-replacement*, were not known to preserve independence in $`\mathcal R_3`$.

The same authors, with Clinch, had carried out this induction for a cousin of $`\mathcal R_3`$, the $`C^1_2`$-cofactor matroid [1]. There, a failure of the operation was turned into a smaller failure by deleting a degree-5 vertex. In the rigidity setting, deleting one degree-5 vertex is not always enough.

## The idea in one paragraph

Suppose putting back a degree-5 vertex fails. Then a certain framework has a very special "bad" motion on five vertices. Take a smallest framework with a bad motion. It has only one nontrivial motion, up to scaling and rigid motions. Delete a vertex $`u`$ of degree 5. The surviving motion must depend on the position $`p_u`$, because a motion described without mentioning $`p_u`$ cannot satisfy the constraints at a generic $`p_u`$ unless it is trivial. Hence any linear condition not mentioning $`p_u`$ that holds for this one motion also holds on a larger, explicitly described space. This leverage shows that the motion is given by a single $`4\times4`$ matrix on the neighbours of each suitable degree-5 vertex. A matrix $`A`$ describing velocities on a sphere gives a quadratic form $`y^\top A y`$ that vanishes at the vertices it governs. Quadratic forms in four variables form a 10-dimensional space, so enough generic zeros force the form to vanish. Then $`A`$ is skew-symmetric and the motion was a rotation all along.

## Setup: points on spheres in four dimensions

The paper works in $`\mathbb R^4`$, with each vertex constrained to a sphere centred at the origin. A placement assigns a vector $`p_v\in\mathbb R^4`$ to each vertex. An infinitesimal motion assigns $`q_v\in\mathbb R^4`$ such that

```math
p_v^\top q_v=0\quad(v\in V),\qquad \sigma_{uv}(q):=p_u^\top q_v+p_v^\top q_u=0\quad(uv\in E).
```

It is well known, and cited here (Proposition 2.1), that this model gives the same matroid as $`\mathcal R_3(V)`$.

- $`M(G,p)`$ is the space of motions. The *trivial* motions $`T(G,p)`$ are those of the form $`q_v=\Omega p_v`$ with $`\Omega`$ skew-symmetric. They form a 6-dimensional space once there are at least three vertices.
- The number of *degrees of freedom* is $`\dim M(G,p)/T(G,p)=3n-6-r(E)`$, where $`r`$ is the matroid rank.
- An edge $`e`$ lies in the closure $`\mathrm{cl}(E)`$ exactly when $`\sigma_e`$ vanishes on $`M(G,p)`$.
- If the edges of a triangle $`\Delta`$ lie in $`\mathrm{cl}(E)`$, every motion can be made zero on $`\Delta`$ by subtracting a unique trivial motion (Lemma 2.4). Such a motion is *pinned* on $`\Delta`$.

**Affine tuples.** Four generic vectors form a basis of $`\mathbb R^4`$. So for a 4-set $`Y`$ there is a unique matrix $`A_Y(q)`$ with $`A_Y(q)p_a=q_a`$ for $`a\in Y`$. (The paper writes this as $`Q_YP_Y^{-1}`$.) On a 5-set $`S`$, call $`q`$ *affine* if one matrix works for all five vertices. Let $`\lambda`$ be the unique relation $`\sum_{v\in S}\lambda_vp_v=0`$ with $`\sum\lambda_v=1`$, and put $`\alpha_S(q)=\sum_{v\in S}\lambda_vq_v`$. Then $`q`$ is affine on $`S`$ exactly when $`\alpha_S(q)=0`$ (Lemma 3.1).

**The quadratic form.** Put $`\phi_Y(y,q)=y^\top A_Y(q)y`$. Two facts are used constantly.

- As a form in $`y`$, $`\phi_Y(\cdot,q)`$ is zero exactly when $`A_Y(q)`$ is skew-symmetric (3.4).
- If $`q_a=Ap_a`$, the sphere constraint at $`a`$ says $`p_a^\top Ap_a=0`$. So the form vanishes at every vertex that $`A`$ governs. The same holds if $`q_a=-A^\top p_a`$. The forms vanishing at $`k\le10`$ generic points have dimension $`10-k`$ (3.3).

**Extending a motion to a new vertex.** Add $`u`$ at position $`y`$, joined to $`S`$.

> **Lemma 3.2.** Let $`|S|\in\{4,5\}`$ and let $`Y\subseteq S`$ have four elements. A motion $`q`$ extends to $`u`$ if and only if $`\phi_Y(y,q)=0`$ and, when $`|S|=5`$, also $`y^\top\alpha_S(q)=0`$. The extension is unique, with $`q_u=-A_Y(q)^\top y`$.

To see this, write $`A=A_Y(q)`$. For $`a\in Y`$ the edge constraint reads $`p_a^\top(q_u+A^\top y)=0`$. As the $`p_a`$ form a basis, $`q_u=-A^\top y`$. The sphere constraint at $`u`$ becomes $`-\phi_Y(y,q)=0`$. The fifth edge $`uv`$ becomes $`y^\top(q_v-Ap_v)=0`$, which is $`y^\top\alpha_S(q)/\lambda_v=0`$.

A degree-5 vertex therefore imposes two linear conditions on the motions of the old framework. Trouble arises exactly when the two are dependent.

## From maximality to two graph operations

> **Theorem 2.7.** Let $`G`$ be obtained from $`H`$ by adding a vertex $`u`$ joined to a 5-set $`S`$. Then $`G`$ is independent if either (i) $`H+\{e,f\}`$ is independent for some disjoint $`e,f\in K(S)\setminus E(H)`$, or (ii) $`H+F`$ and $`H+F'`$ are both independent, where $`F,F'\subseteq K(S)\setminus E(H)`$ are pairs of edges, each pair sharing an endpoint, with distinct shared endpoints.

The paper obtains Theorem 1.1 from this by citing the proof of [1, Theorem 3.6], recorded as Proposition 2.8. Here is an argument for that step.

Let $`M`$ be a $`K_5`$-matroid and $`F`$ independent in $`M`$. We show by induction on $`|V|`$ that $`F`$ is independent in $`\mathcal R_3(V)`$. For $`|V|\le4`$ everything is independent there. Otherwise, build up from a $`K_4`$, adding each new vertex by three edges. The $`K_5`$-circuits put all other edges in the closure, so $`M`$ has rank at most $`3|V|-6`$. Hence some vertex $`v`$ has degree at most 5 in $`F`$. Let $`F_0`$ be $`F`$ without the edges at $`v`$, and let $`N`$ be the neighbourhood of $`v`$.

- **Degree at most 3.** $`F_0`$ is independent in $`\mathcal R_3`$ by induction, and adding $`v`$ is a known safe operation (Lemma 2.6).
- **Degree 4.** Some $`e\in K(N)`$ has $`F_0+e`$ independent in $`M`$. Otherwise $`K(N)\subseteq\mathrm{cl}_M(F_0)`$, and the $`K_5`$ on $`N\cup\{v\}`$ would make $`F`$ dependent. Apply induction to $`F_0+e`$ and use Lemma 2.6.
- **Degree 5.** Contract $`F_0`$ in $`M`$ and restrict to $`K(N)`$. The resulting matroid has rank at least 2. If the rank were at most 1, three edges at $`v`$ would span the other two, so the five edges at $`v`$ would lie in a set of rank at most 4. Also, by the degree-4 argument, for each $`x\in N`$ some non-loop avoids $`x`$. If two disjoint edges are independent in this contraction, we are in case (i). If not, any two disjoint non-loops are parallel. Rank 2 then gives independent edges $`ab,ac`$ sharing $`a`$. Take a non-loop $`g`$ avoiding $`a`$. It cannot miss both $`b`$ and $`c`$, since it would be parallel to both $`ab`$ and $`ac`$. If $`g=bc`$, it is non-parallel to one of $`ab,ac`$. If $`g=bd`$, it is disjoint from $`ac`$, hence parallel to it, hence independent of $`ab`$; the case $`g=cd`$ is symmetric. Either way we get a second independent pair with a different shared endpoint, which is case (ii). Induction and Theorem 2.7 finish.

## What failure looks like: two bad patterns

Before classifying failures, here are the two patterns in action. Both have a 5-set $`S`$ on which the two conditions of Lemma 3.2 collapse to one.

*Affine motions.* If there is one matrix $`A`$ with $`q_v=Ap_v`$ for all $`v\in S`$, then $`\alpha_S(q)=0`$. The second condition is automatic at every $`y`$.

*Proportional motions.* Suppose $`q`$ is zero on a triangle $`\Delta\subset S`$, and the other two vertices satisfy $`q_a=c`$, $`q_b=\eta c`$. At a new vertex $`u`$, the three edges to $`\Delta`$ and the sphere constraint force $`q_u=0`$. The two remaining edges say $`y^\top c=0`$ and $`\eta\,y^\top c=0`$, which is the same condition twice. If $`c`$ ranges over a 2-dimensional space, some nonzero $`c`$ survives at every $`y`$.

**Definition 4.1**, for a space $`U`$ of tuples on $`S`$ containing the trivial ones:

- $`U`$ is *type A bad* if it is not all trivial, every tuple in it is affine on $`S`$, and some edge form $`\sigma_e`$ with $`e\in K(S)`$ vanishes on $`U`$.
- $`U`$ is *type B bad* with respect to $`(\Delta,a,b)`$, where $`S=\Delta\sqcup\{a,b\}`$, if the edge forms on $`\Delta`$ vanish on $`U`$, there is one $`\eta\ne0`$ with $`q_b=\eta q_a`$ for every $`q\in U`$ pinned on $`\Delta`$, and some such $`q`$ has $`q_a\neq0`$.

In type B, the sphere constraints at $`a`$ and $`b`$ give $`q_a\perp p_a,p_b`$, so $`\sigma_{ab}`$ vanishes too.

> **Lemma 4.2.** Let $`U`$ contain the trivial tuples on $`S`$, with $`\dim U/T(S,p)\ge2`$. Suppose the forms $`\phi_Y(y,\cdot)`$ and $`y^\top\alpha_S(\cdot)`$ are linearly dependent on $`U`$ for every $`y`$. Then (i) $`U`$ is affine on $`S`$, or (ii) $`U`$ is type B bad on $`S`$, or (iii) every tuple in $`U`$ is trivial on some fixed 4-subset of $`S`$.

*Proof.* Write $`\phi_q(x)`$ and $`g_q(x)=x^\top\alpha_S(q)`$ as polynomials in $`x`$. Dependence at every point gives $`\phi_qg_r=\phi_rg_q`$ for all $`q,r\in U`$. If every $`g_q`$ is zero, we are in (i). Otherwise some $`g_r\neq0`$. Then $`\alpha_S(q)=0`$ forces $`\phi_q=0`$, so $`q`$ is trivial. Hence $`\dim\alpha_S(U)=\dim U/T(S,p)\ge2`$.

Pick $`q_1,q_2`$ with $`g_{q_1},g_{q_2}`$ independent. They are coprime linear forms, and $`\phi_{q_1}g_{q_2}=\phi_{q_2}g_{q_1}`$, so $`g_{q_1}`$ divides $`\phi_{q_1}`$. This yields one vector $`d`$ with $`\phi_q(x)=(d^\top x)g_q(x)`$ for all $`q\in U`$.

Put $`c_q=\alpha_S(q)`$. The identity says $`A_Y(q)-c_qd^\top`$ is skew-symmetric. Subtracting the corresponding trivial motion from $`q`$ leaves $`q'_z=\mu_zc_q`$ for all $`z\in S`$, where the scalars $`\mu_z`$ do not depend on $`q`$. Where $`\mu_z\ne0`$, the sphere constraint gives $`p_z\perp\alpha_S(U)`$, so $`p_z`$ lies in a space of dimension at most 2. By genericity at most two vertices have $`\mu_z\ne0`$. If at most one does, we get (iii). If exactly two do, we get (ii). ∎

**Reduction to one statement.**

> **Theorem 4.4.** For a generic framework $`(G,p)`$ and a 5-set $`S`$, the space $`M(G,p)|_S`$ is neither type A nor type B bad.

This implies Theorem 2.7. The independence of $`H`$ plus two edges in $`K(S)`$ gives $`\dim M(H,p)|_S/T(S,p)\ge2`$. If $`G`$ were dependent, the two conditions at $`p_u`$ would be dependent on $`M(H,p)|_S`$. This is a polynomial condition on a generic point, so it holds at every $`y`$, and Lemma 4.2 applies.

- Outcome (iii) is impossible. Hypotheses (i) and (ii) of Theorem 2.7 are designed so that, for each $`v\in S`$, some $`H+e`$ with $`e\in K(S\setminus\{v\})`$ is independent.
- Outcome (ii) contradicts Theorem 4.4 for $`H`$.
- In outcome (i), add any edge $`e\in K(S)`$. At least one nontrivial dimension survives, still affine, so $`H+e`$ is type A bad.

The rest of the paper proves Theorem 4.4.

## A minimal counterexample and the rationality principle

Take a counterexample $`(G,p)`$ with 5-set $`S`$ that minimizes, in order: the number of vertices, the degrees of freedom, the number of edges, and finally *minus* the degree sum $`D_S`$ of $`S`$. Standard exchange arguments (Lemma 5.2) give the following.

- $`G`$ is independent, has exactly one degree of freedom and $`3n-7`$ edges, and every nontrivial motion is nontrivial on $`S`$.
- $`K(S)\cap\mathrm{cl}(E)=K(S)\cap E`$. This is what the last tie-breaker buys.
- In type A, $`S`$ spans at least one edge. In type B, it spans at least the four edges $`K(\Delta)\cup\{ab\}`$.

By counting, deleting $`u`$ leaves $`\deg(u)-2`$ degrees of freedom (Lemma 5.3(i)). Also, for $`u\notin S`$, a motion of $`G-u`$ that is trivial on the neighbourhood $`N(u)`$ is trivial (Lemma 5.3(ii)). Otherwise $`G-u`$ with $`N(u)`$ made complete would be a smaller counterexample.

The next lemma drives everything. Let $`\mathbb Q(p|_{G-u})`$ be the field generated by the coordinates of all vertices except $`u`$.

> **Lemma 5.3(iii).** Let $`u\notin S`$. If $`q\in M(G,p)`$ and all entries of $`q`$ on $`G-u`$ lie in $`\mathbb Q(p|_{G-u})`$, then $`q`$ is trivial.

*Proof.* The degree of $`u`$ is at least 4, by the count above and minimality. Pick four neighbours $`Y_0`$ and let $`A=A_{Y_0}(q)`$, whose entries lie in $`\mathbb Q(p|_{G-u})`$. As in Lemma 3.2, the constraints at $`u`$ give $`p_u^\top Ap_u=0`$. Since $`p_u`$ is generic over the field containing $`A`$, the form is identically zero, so $`A`$ is skew-symmetric. Any further neighbour $`v`$ gives $`p_u^\top(q_v-Ap_v)=0`$, and genericity again gives $`q_v=Ap_v`$. So $`q`$ is trivial on $`N(u)`$, hence on $`G-u`$, hence on $`S`$, hence everywhere. ∎

## Telling the true motion apart without mentioning $`p_u`$

After deleting vertices outside $`S`$ to get $`H`$, we want a linear form that vanishes on the true motions $`M(G,p)|_S`$, does not vanish on all of $`M(H,p)|_S`$, and uses only positions in $`S`$. If $`M(G,p)`$ is affine on $`S`$, some $`\ell(q)=p_c^\top\alpha_S(q)`$ with $`c\in S`$ works, since $`H`$ is not a counterexample and so is not affine on $`S`$.

In the non-affine type B case the candidate is $`\ell(q)=p_b^\top\alpha_S(q)`$, which equals $`\lambda_ap_b^\top q_a`$ for $`q`$ pinned on $`\Delta`$. To see that $`\ell`$ does not vanish on $`M(H,p)|_S`$, the paper proves a propagation lemma.

> **Lemma 5.4.** Let $`\Delta`$ be a triangle in $`\mathrm{cl}(E)`$, and let $`W`$ be the space of motions of $`(G,p)`$ that are affine on each member of a given (possibly empty) family of 5-sets. Suppose $`p_b^\top q_a=0`$ for every $`q\in W`$ pinned on $`\Delta`$, and that some $`\tilde q\in W`$ is type B bad with respect to $`(\Delta,a,b)`$. Then $`W|_S`$ is type B bad with respect to $`(\Delta,a,b)`$, where $`S=\Delta\sqcup\{a,b\}`$.

*Proof.* Let $`A(x)`$ be the matrix of all the defining equations (sphere, edge, pinning, affineness) at a placement $`x`$. By hypothesis the functional $`q\mapsto p_b^\top q_a`$ is a combination of rows of $`A(p)`$. By genericity this extends to an identity of rational functions near $`p`$: $`x_b^\top z_a=h(x)A(x)z`$.

Pin $`\tilde q`$, take any pinned $`q\in W`$ and any $`d\in\mathbb R^4`$, and perturb the placement in two ways:

```math
x_v=p_v+t(d^\top\tilde q_v)d,\qquad y_v=p_v+t(d^\top q_v)d .
```

A direct check shows $`A(x)q=A(y)\tilde q=ts`$ for a common vector $`s`$ independent of $`t`$. For example, the edge $`vw`$ contributes $`t\bigl[(d^\top\tilde q_v)(d^\top q_w)+(d^\top\tilde q_w)(d^\top q_v)\bigr]`$ both times. The affineness rows contribute 0, because the perturbations preserve the relation $`\lambda`$. Substituting both into the identity, dividing by $`t`$ and letting $`t\to0`$ gives

```math
(d^\top\tilde q_b)(d^\top q_a)=(d^\top q_b)(d^\top\tilde q_a).
```

With $`\tilde q_b=\eta\tilde q_a`$ this reads $`(d^\top\tilde q_a)\,d^\top(q_b-\eta q_a)=0`$ for all $`d`$. Since $`\tilde q_a\ne0`$, we get $`q_b=\eta q_a`$. ∎

So if $`\ell`$ vanished on $`M(H,p)|_S`$, then $`H`$ would be type B bad, contradicting minimality. This proves Lemma 5.7: a suitable $`\ell`$ exists in every case.

**First use: degrees.** Let $`u\notin S`$, $`H=G-u`$, and $`U=\{q\in M(H,p):\ell(q|_S)=0\}`$. Then $`\dim U/T(H,p)=\deg(u)-3`$, and $`U`$ contains the one-dimensional true motion space. If $`\deg(u)=4`$, the two coincide. But $`U`$ is defined over $`\mathbb Q(p|_H)`$, so it contains a nontrivial motion with entries in that field, contradicting Lemma 5.3(iii). So every vertex outside $`S`$ has degree at least 5 (Lemma 5.8). A separate argument in the same style shows that vertices of $`S`$ have degree at least 4 (Lemma 5.9).

## A degree count leaves three configurations

Let $`Z`$ be the set of degree-5 vertices outside $`S`$, excluding those with neighbourhood exactly $`S`$ when $`M(G,p)`$ is affine on $`S`$.

> **Proposition 5.10.** In a minimal counterexample, at least one of the following holds. *Case 1:* two vertices of $`Z`$ are adjacent. *Case 2:* some vertex of $`Z`$ has two degree-6 neighbours outside $`S`$. *Case 3:* some degree-7 vertex outside $`S`$ has at least five neighbours in $`Z`$.

*Proof.* Suppose none holds. Let $`V_5`$ and $`V_{\ge7}`$ be the vertices outside $`S`$ of degree 5 and at least 7, let $`\Sigma=\sum_{v\in V_{\ge7}}(\deg v-6)`$, and let $`s`$ be the number of edges inside $`S`$. From $`|E|=3n-7`$ we get $`D_S-16=|V_5|-\Sigma`$.

Now count edges between $`V_5`$ and $`S\cup V_{\ge7}`$. Without Cases 1 and 2, each vertex of $`V_5`$ sends at least 4 such edges. Without Case 3, a degree-7 vertex receives at most $`4=4(7-6)`$, and a vertex of degree $`d\ge8`$ receives at most $`d\le4(d-6)`$. The set $`S`$ receives at most $`D_S-2s`$. So $`4|V_5|\le D_S-2s+4\Sigma`$, which combines with the first identity to give $`3D_S+2s\le64`$.

Since $`D_S\ge20`$, we have $`s\le2`$. That excludes type B, which needs $`s\ge4`$. Type A needs $`s\ge1`$, which forces $`D_S=20`$. One tight situation remains: type A, every vertex of $`S`$ of degree 4, and one or two edges inside $`S`$.

Then $`S`$ contains an edge $`uv`$ and a vertex $`w`$ isolated within $`S`$. Delete $`u`$ and put $`Y=S\setminus\{u\}`$. Write $`p_u=\sum_{y\in Y}t_yp_y`$; affineness gives $`q_u=\sum t_yq_y`$ with the same coefficients. The edge $`uv`$ and the sphere constraint at $`u`$ become the two forms

```math
A(t)=\sum_{y\in Y\setminus\{v\}}t_y\sigma_{vy},\qquad B(t)=\sum_{\{a,b\}\in K(Y)}t_at_b\sigma_{ab}
```

on $`M(G-u,p)`$, which has two degrees of freedom. Both vanish on the true motion, so they are dependent, and by genericity of $`t`$ they are dependent for every $`t`$. There is some $`z\in Y\setminus\{v,w\}`$ with $`\sigma_{vz}`$ not proportional to $`\sigma_{vw}`$, because at the actual $`t`$ the form $`A(t)`$ is nonzero (the coefficient of $`t_w`$ is $`\sigma_{vw}\neq0`$, and $`t`$ is generic) and kills the true motion, while $`\sigma_{vw}`$ does not kill it (as $`w`$ is isolated in $`S`$, $`vw\notin\mathrm{cl}(E(G))`$). Setting $`t_w=1`$, $`t_z=\pm1`$ and the rest to 0 makes $`\sigma_{vw}\pm\sigma_{vz}`$ both multiples of $`\sigma_{wz}\ne0`$. Then $`\sigma_{vw}`$ and $`\sigma_{vz}`$ are proportional, a contradiction. ∎

## What happens around a degree-5 vertex

Let $`u\in Z`$ and $`H=G-u`$, with $`U`$ as above. The chain

```math
T(H,p)\subset M(G,p)|_H\subset U\subset M(H,p)
```

goes up by one dimension at each step. By rationality, any linear form with coefficients in $`\mathbb Q(p|_H)`$ that vanishes on $`M(G,p)|_H`$ vanishes on all of $`U`$ (Lemma 6.1(ii)). Otherwise its kernel in $`U`$ would be exactly $`M(G,p)|_H`$ and would contain a forbidden rational motion.

> **Lemma 6.4.** For $`u\in Z`$, $`U`$ is exactly the set of motions of $`H`$ that are affine on $`N(u)`$, and also exactly the set of motions of $`H`$ whose restriction to $`S`$ lies in $`M(G,p)|_S`$.

*Why the first equality holds.* The two extension conditions at $`p_u`$ are independent on $`M(H,p)`$ but dependent on $`U`$, by the dimensions above. By genericity they are dependent on $`U`$ at every position, so Lemma 4.2 applies to $`U|_{N(u)}`$. Outcome (iii) would put a $`K_4`$ on neighbours of $`u`$ into the closure and make $`G`$ dependent. Outcome (ii), if not already affine, is excluded by Lemma 6.2. That lemma adds two edges to $`H`$ to turn such a $`U`$ into a smaller type B counterexample. So $`U`$ is affine on $`N(u)`$. Equality follows because $`M(H,p)`$ itself is not affine there.

*The second equality, in outline.* It amounts to showing that $`U|_S`$ has only one nontrivial dimension. If it had two, then in the non-affine case Lemma 5.4 makes $`U|_S`$ type B bad, which Lemma 6.2 forbids. In the affine case, reattaching $`u`$ to $`S`$ instead of $`N(u)`$ produces a counterexample with the same vertices, degrees of freedom and edges but larger $`D_S`$. This is where $`N(u)\ne S`$ is used.

The consequences used below are in Lemma 6.6:

- (i) the true motion is affine on $`N(u)`$;
- (ii) $`H+K(S)`$ has exactly one degree of freedom;
- (iii) no edge between neighbours of $`u`$ lies in $`\mathrm{cl}(E(H)\cup K(S))`$;
- (iv) no edge between neighbours of $`u`$ lies in $`\mathrm{cl}(E(G))`$. In particular, no two neighbours of $`u`$ are adjacent.

## Case 1: two adjacent vertices of $`Z`$

This case shows the counting idea most cleanly. Let $`u,v\in Z`$ be adjacent, $`Y_u=N(u)\setminus\{v\}`$, $`Y_v=N(v)\setminus\{u\}`$ and $`H=G-\{u,v\}`$. By Lemma 6.6(iv), $`Y_u`$ and $`Y_v`$ are disjoint. Counting gives $`H`$ four degrees of freedom, so $`U=\{q\in M(H,p):\ell(q|_S)=0\}`$ has three.

Write $`A_u=A_{Y_u}(q)`$ and $`A_v=A_{Y_v}(q)`$ for a true motion $`q`$. The velocity of $`u`$ has two descriptions. The edges to $`Y_u`$ give $`q_u=-A_u^\top p_u`$. Affineness on $`N(v)\ni u`$ gives $`q_u=A_vp_u`$. Doing the same at $`v`$, and setting $`D=A_u^\top+A_v`$, we get

```math
Dp_u=0,\qquad D^\top p_v=0 .
```

*Claim: $`D=0`$.* Let $`W`$ be the space of all matrices $`D(q)`$ for $`q\in U`$. It has dimension at most 3 and is defined over $`\mathbb Q(p|_H)`$. Let $`W_u=\{A\in W:Ap_u=0\}`$ and $`W_v=\{A\in W:A^\top p_v=0\}`$. If $`D\neq0`$, it lies in both. Now $`W_u`$ contains a nonzero matrix whose entries do not involve $`p_v`$, and genericity of $`p_v`$ keeps it out of $`W_v`$. The symmetric statement holds too. So $`W_u`$ and $`W_v`$ are incomparable with nonzero intersection, which forces $`\dim(W_u+W_v)\ge3`$ and hence $`W=W_u+W_v`$. Then $`p_v^\top Ap_u=0`$ for every $`A\in W`$, which is impossible for a nonzero $`A`$ not involving $`p_u`$ or $`p_v`$.

So $`A_v=-A_u^\top`$. The single matrix $`A=A_u`$ describes the motion as $`q_a=Ap_a`$ on $`Y_u\cup\{v\}`$ and $`q_b=-A^\top p_b`$ on $`Y_v\cup\{u\}`$. The quadratic form $`y^\top Ay`$ vanishes at all ten of these generic points. Ten generic zeros kill a form in a 10-dimensional space, so $`A`$ is skew-symmetric and the motion is trivial on $`Y_u`$. Then $`K(Y_u)\subseteq\mathrm{cl}(E(G))`$, contradicting Lemma 6.6(iv).

## Case 2: a vertex of $`Z`$ with two degree-6 neighbours

This is the most technical case. I give its structure and prove the steps that carry the idea.

**One degree-6 neighbour $`v`$.** Let $`H_v=G-\{u,v\}`$, $`Y=N(u)\setminus\{v\}`$, and let $`B`$ be the other five neighbours of $`v`$. Then $`Y\cap B=\emptyset`$. Let $`W_v`$ be the motions of $`H_v`$ killed by $`\ell`$. Modulo trivial motions $`W_v`$ has dimension 4, and it contains a copy of $`U`$ of dimension 2.

For $`w\in B`$ define $`\beta_{Y,w}(q)=q_w+A_Y(q)^\top p_w`$. It satisfies $`p_i^\top\beta_{Y,w}(q)=\sigma_{iw}(q)`$ for $`i\in Y`$, so it records how far the four missing edges from $`w`$ to $`Y`$ are from being satisfied. Since motions in $`U`$ are affine on $`N(u)`$, the velocity of $`v`$ must be $`A_Y(q)p_v`$. So $`q\in W_v`$ extends to $`U`$ exactly when $`\phi_Y(p_v,q)=0`$ and $`p_v^\top\beta_{Y,w}(q)=0`$ for all $`w\in B`$ (Lemma 7.1).

These six conditions have rank only two on $`W_v`$, which is a severe restriction. Its consequence is:

> **Lemma 7.4.** There are scalars $`t_w`$ ($`w\in B`$), at least two of them nonzero, with $`\beta_{Y,w}(q)=t_w\alpha_B(q)`$ for all $`q\in W_v`$.

*Summary of the proof.* One first shows that if a subspace $`L`$ of $`W_v`$ is defined without $`p_v`$, no $`\sigma_{ij}`$ with $`ij\in K(Y)`$ vanishes on it, and it meets $`U`$ nontrivially, then $`L+U=W_v`$ (Lemma 7.3). The proof evaluates dependent forms at $`p_i\pm p_j`$, as in the end of Proposition 5.10. Then fix $`w`$ and stack the forms $`z^\top\alpha_B`$ and $`z^\top\beta_{Y,w}`$ into a two-row matrix $`F(z)`$. If $`F(z)`$ had rank 2 for some $`z`$, the quadratic forms $`\phi`$ would factor linearly through $`F`$. The sphere constraints would then force rank at most 1 at five vertices of $`Y\cup B`$, and a linear relation among those five positions gives a contradiction (Claims 7.5–7.7). So the two rows are always proportional, which gives $`t_w`$. That at least two $`t_w`$ are nonzero is again a count of zeros. If four vanished, the quadratic forms of motions in $`U`$ would vanish at $`5+4=9`$ generic points, leaving dimension at most 1, whereas $`U`$ has dimension 2 (Lemma 7.2).

Lemma 7.4 manufactures type B patterns. If $`q`$ vanishes on $`Y`$, then $`\beta_{Y,w}(q)=q_w`$, so $`q_w=t_w\alpha_B(q)`$ and the velocities on $`B`$ are all proportional. Minimality forbids such a pattern, which yields Corollary 7.8: $`H_v+K(S)+K(Y)`$ is rigid.

**Two degree-6 neighbours $`v_1,v_2`$.** Let $`\Delta=N(u)\setminus\{v_1,v_2\}`$, let $`H_0=G-\{u,v_1,v_2\}`$, and let $`B_1`$ be the neighbours of $`v_1`$ other than $`u`$. Using Lemma 7.3 at $`v_2`$, the proportionality from Lemma 7.4 at $`v_1`$ is transferred to the smaller graph (Claim 7.11):

```math
\sigma_{cw}(q)=t_w\,p_c^\top\alpha_{B_1}(q)\qquad(c\in\Delta,\ w\in B_1)
```

for all motions $`q`$ of $`H_0`$ killed by $`\ell`$. A dimension count (Claim 7.10) shows that $`H'=H_0+K(S)+K(\Delta)`$ still has at least two degrees of freedom.

Pick $`a,b\in B_1`$ with $`t_a,t_b\ne0`$ and put $`\rho=t_b/t_a`$. For a motion of $`H'`$ pinned on $`\Delta`$, the display says that $`q_b-\rho q_a`$ is orthogonal to $`P=\langle p_c:c\in\Delta\rangle`$. It is almost a type B pattern; one more orthogonality is needed. The sphere constraints give

```math
(p_b-\rho p_a)^\top(q_b-\rho q_a)=-\rho\,\sigma_{ab}(q).
```

- If $`p_b-\rho p_a\notin P`$, add the edge $`ab`$. The right side becomes 0, so $`q_b=\rho q_a`$. At least one nontrivial motion survives, and Claim 7.12 (which uses Corollary 7.8 at $`v_2`$) ensures $`q_a\neq0`$. This is a type B counterexample on $`n-3`$ vertices.
- If $`p_b-\rho p_a\in P`$, then $`\sigma_{ab}`$ already vanishes. Put back $`v_1`$, joined only to $`a,b`$ and two suitable vertices $`c_1,c_2\in\Delta`$, and pin on $`\{c_1,c_2,v_1\}`$ instead. Now $`q_b-\rho q_a`$ is orthogonal to $`p_{c_1},p_{c_2},p_b-\rho p_a`$, which span $`P`$, and to $`p_{v_1}\notin P`$. So it is zero. This is a type B counterexample on $`n-2`$ vertices.

Both contradict minimality (Lemma 7.9).

## Case 3: a degree-7 vertex with five neighbours in $`Z`$

Let $`w`$ have neighbours $`u_1,\dots,u_5\in Z`$ and two others. Put $`N(u_i)=Y_i\sqcup\{w\}`$ and $`H_0=G-\{u_1,\dots,u_5,w\}`$. By Case 1 the $`u_i`$ are pairwise non-adjacent, so each $`Y_i`$ lies in $`H_0`$. By Lemma 6.6(iv) the two other neighbours of $`w`$ lie in no $`Y_i`$. Counting gives $`H_0`$ ten degrees of freedom, and $`U=\{q\in M(H_0,p):\ell(q|_S)=0\}`$ has nine.

Let $`B_i(q)=A_{Y_i}(q)`$. Let $`W`$ be the set of $`q\in U`$ that extend to $`w`$ so that the extension is affine on every $`N(u_i)`$. This requires all $`B_i(q)p_w`$ to agree.

**Step 1: $`\dim W/T(H_0,p)=6`$** (Lemma 8.3). The aim is to know $`W`$'s size exactly. A motion in $`W`$ extends to $`G`$ exactly when the five numbers $`\phi_{Y_i}(p_{u_i},q)`$ vanish; the edges $`wu_i`$ are then automatic. The motions that do extend have dimension 1. The five forms are independent on $`W`$. If one, say the fifth, depended on the others, the true motion would be cut out by equations not involving $`p_{u_5}`$, contradicting Lemma 5.3(iii). So the dimension is $`5+1=6`$.

**Step 2: if all $`B_i(q)`$ agree for every $`q\in W`$, we are done.** Map $`q\in W`$ to the form $`\phi_{Y_1}(\cdot,q)`$. If the form is zero, the common matrix is skew-symmetric and $`q`$ is trivial (Lemma 8.2(ii)). So the image has dimension 6. But every form in the image vanishes at the five generic points of $`N(u_1)`$, and such forms have dimension only $`10-5=5`$. This is a contradiction.

**Step 3: the $`B_i(q)`$ do agree.** Replace $`p_w`$ by a variable $`y`$. Let $`D(y)`$ be the matrix on $`U`$ whose rows are the entries of $`(B_i(q)-B_1(q))y`$ for $`i=2,\dots,5`$, together with the two edge conditions at $`w`$. Its rows are linear in $`y`$. Now $`W`$ is the kernel of $`D(p_w)`$ cut by one further condition, $`\phi_{Y_1}(p_w,q)=0`$. Since $`\dim U/W=9-6=3`$, $`D(p_w)`$ has rank 2 or 3.

*Rank 2* (Claim 8.5). Suppose $`B_i\ne B_1`$ on $`U`$ for some $`i`$, and let $`d=|Y_i\cap Y_1|`$. Choose two rows spanning generically, the first taken from $`(B_i-B_1)y`$. That row vanishes at the $`d`$ common positions. Requiring both rows to kill $`q`$ for all $`y`$ therefore costs at most $`d+2(4-d)=8-d`$ conditions, leaving a space of dimension at least $`d+1`$. On this space all the $`B_j`$ agree and both edge conditions at $`w`$ hold for every $`y`$. The common quadratic form then vanishes at the $`8-d`$ points of $`Y_1\cup Y_i`$ and at the two other neighbours of $`w`$. That is $`10-d`$ points, so the forms have dimension at most $`d`$. The map to forms is injective modulo trivial motions, a contradiction.

*Rank 3* (Claims 8.6–8.8). Let $`F(y)`$ be three rows of $`D(y)`$ independent at $`p_w`$. Now $`\ker F(p_w)=W`$, and every $`\phi_{Y_i}(p_w,\cdot)`$ vanishes on $`W`$. By genericity, $`\phi_{Y_i}(y,\cdot)`$ is a combination $`c(y)F(y)`$ of the rows whenever $`F(y)`$ has rank 3.

First, stack $`F`$ at $`p_w`$ and two further generic points; the nine rows are independent. If $`q`$ is killed by all of them, each form $`\phi_{Y_i}(\cdot,q)`$ vanishes on the hyperplane spanned by the three points. So it is a product of two linear forms. One of them is nonzero at the vertices of $`Y_i`$, so the other vanishes on a basis. Hence the form is zero for every $`i`$, and $`q`$ is trivial.

Second, the parallelogram identity for quadratic forms, together with this independence, gives

```math
\phi_{Y_i}(x+y,\cdot)=(c(x)+c(y))F(x+y)
```

as an identity of rational functions. If $`F(p_a)`$ and $`F(p_b)`$ both had rank 3 for distinct $`a,b\in Y_i`$, the sphere constraints would give $`c(p_a)=c(p_b)=0`$. Then $`\sigma_{ab}=\phi_{Y_i}(p_a+p_b,\cdot)=0`$, contradicting Lemma 6.6(iv). So each $`Y_i`$ has at least three vertices where $`F`$ has rank at most 2.

Third, there cannot be four such vertices in $`\bigcup_iY_i`$. Their positions would be a basis, and all rows of $`F`$ would lie in a space of dimension at most 8, not 9. So the same three vertices lie in every $`Y_i`$.

For $`q\in W`$, the matrices $`B_i(q)`$ agree on these three positions and on $`p_w`$. Those four vectors form a basis, so the matrices are equal. ∎

All three cases are impossible, so Theorem 4.4 holds. Hence Theorem 2.7 holds, and with it Theorem 1.1.

## What was cited and what was summarized

The paper cites, and does not prove, the equivalence of the spherical and Euclidean models (Proposition 2.1), the safety of adding vertices of degree 3 and 4 (Lemma 2.6), the general maximality criterion (Proposition 2.8, from [1]), and the rank formula behind Theorem 1.2 (from [2]).

Above I only outlined Lemma 5.2, Lemma 5.3(i)–(ii), Lemma 5.9, Lemma 6.2, the second equality in Lemma 6.4, Lemma 6.6, and in Case 2 Lemmas 7.3 and 7.4, Corollary 7.8 and Claims 7.10–7.12. Their full proofs are on pages 13–14, 18–19, 22–26 and 29–35.

## Notes for careful readers

- **Supplied argument (Proposition 2.8, page 6).** The paper says the proof of [1, Theorem 3.6] establishes this statement and does not reproduce it. The induction given above, including the degree-5 analysis in the contracted matroid, is my own reconstruction and may differ from the one in [1].
- **Reading of Proposition 2.8 (page 6).** It is phrased for a single matroid on $`K(V)`$, while the operations add a vertex. I read "preserve independence" as applying to the restrictions to smaller vertex sets. For the rigidity matroids these restrictions are again rigidity matroids, so nothing is lost.
- **Not checked: cited results.** I did not check the sources for Proposition 2.1, Lemma 2.6 or the rank formula of [2]. Theorem 1.2 and the NP ∩ coNP consequence depend on the last of these.
- **Statements about provenance (page 41).** The authors say that the case analysis in the last three sections was carried out by an AI system, that they verified all arguments, and that the proof was formally verified in Lean 4. The PDF does not include the formalization or a pointer to it, so I could not take it into account.
- **Slips.** I followed the arguments of Sections 3–8 and found no step to flag as wrong. This is a reader's pass and not a verification of the proof.
