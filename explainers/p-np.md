<!-- {"key": "upload-c04eaca61916", "title": "P ≠ NP", "authors": "Vinay Deolalikar", "summary": "The paper claims P ≠ NP. Its argument is that a polynomial-time solver for k-SAT, written as a least-fixed-point (FO(LFP)) formula, would generate solutions whose distribution factors through interactions among only poly(log n) variables, and that such a distribution cannot have the exponentially many, linearly separated, frozen solution clusters proved to exist for random k-SAT with k > 8. Several steps do not go through, most decisively the passage from a factorization on an enlarged \"hidden\" space to conditional independence among the actual solution variables, so the claimed theorem is not established.", "paper_url": "", "date": "2026-12-25", "model": "claude-opus-5-5"} -->
# P ≠ NP

Vinay Deolalikar

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is claimed, and how this explainer is organized

The main result is the following.

> **Theorem 7.7.** $`\mathbf{P} \neq \mathbf{NP}`$.

The proof is by contradiction. Assume $`\mathbf{P} = \mathbf{NP}`$. Then there is a polynomial-time algorithm that extends partial assignments of a k-SAT formula to full satisfying assignments. The paper wants to show that such an algorithm, run on random k-SAT instances in a certain dense regime, would produce a set of solutions whose geometry contradicts proved facts about that regime.

A proof of this kind would be wanted not only for the conclusion. It would also explain the empirical "hard phase" of random k-SAT, the clause densities where every known solver fails, as a provable property of polynomial time.

I reconstruct the argument in the order that makes its logic clearest, with the paper's numbering. At each step I say what the paper proves, what it cites, and what it only asserts. I state plainly that the argument does not establish its theorem. A section near the end pins down where it fails, using arguments you can check yourself. A further section discusses what is new in the approach and whether anything like it could yield concrete lower bounds for 3-SAT or Circuit-SAT.

## Background the reader needs

**FO(LFP) and polynomial time.** Take a first-order formula $`\varphi(R, x)`$ in which a new relation symbol $`R`$ occurs only positively, meaning under an even number of negations. On a finite structure it defines a monotone operator: $`F_\varphi(X)`$ is the set of tuples $`a`$ satisfying $`\varphi`$ when $`R`$ is interpreted as $`X`$. Iterate it from the empty set, $`F^0 = \emptyset`$ and $`F^{i+1} = F_\varphi(F^i)`$.

Because $`\varphi`$ is positive, the sets only grow (Lemma 3.11, Theorem 3.5). The iteration therefore stops after at most $`|A|^k`$ stages if $`R`$ is $`k`$-ary. That bound is polynomial; the paper calls the number of stages the closure ordinal $`|\varphi^{\mathfrak A}|`$. Once a tuple enters, it never leaves.

> **Theorem 3.14 (Immerman–Vardi, cited).** Over finite ordered structures, the queries expressible in FO(LFP) are exactly those computable in polynomial time.

The word "ordered" matters. The structure must carry a linear order, or something from which LFP can define one.

**Locality of first-order logic.** The Gaifman graph of a structure joins two elements if they appear together in some tuple of some relation (Definition 4.2). The $`r`$-neighborhood of an element is the substructure on its radius-$`r`$ ball (Definition 4.3).

> **Theorem 4.8 (Gaifman, cited).** Every first-order formula $`\varphi(x)`$ is equivalent to a Boolean combination of (1) formulas that are $`r`$-local around $`x`$, and (2) sentences of the form $`\exists x_1 \dots x_s \big(\bigwedge_i \phi(x_i) \wedge \bigwedge_{i<j} d(x_i,x_j) > 2r\big)`$ with $`\phi`$ $`r`$-local. Here $`r`$ and $`s`$ depend only on $`\varphi`$.

Informally, a first-order formula sees a bounded radius around its free variable, plus a bounded number of global "does there exist a far-away spot with local property $`\phi`$" facts.

**Random k-SAT and its clustered phase.** $`\Phi_k(n,\alpha)`$ has $`m = \alpha n`$ clauses drawn uniformly at random (Section 5.1). For large $`k`$ and $`\alpha`$ somewhat below the satisfiability threshold, the solutions split into exponentially many clusters. Solutions in different clusters differ in $`\Theta(n)`$ variables. Inside a cluster most variables are frozen, meaning they take the same value throughout the cluster (Section 5.2). The paper cites this precise form:

> **Theorem 5.1 ([ART06], cited).** For every $`r \in [0, \tfrac12]`$ there is $`k_r`$ such that for all $`k \ge k_r`$ there is $`\alpha(k,r) < \alpha_c`$ with the following property. For $`\alpha \in [\alpha(k,r), \alpha_c]`$, asymptotically almost surely, every cluster has at least $`(1-r)n`$ frozen variables.

The linear separation between clusters is attributed to [ACO08].

**Conditional independence and parameter counting.** Write $`X \perp\!\!\!\perp Y \mid Z`$ if $`P(x,y\mid z) = P(x\mid z)P(y\mid z)`$ (Definition 2.1). In a directed acyclic graphical model the joint distribution factors as $`\prod_v P(x_v \mid x_{\mathrm{pa}(v)})`$. If every node has at most $`k`$ parents, about $`n 2^k`$ numbers specify the distribution, compared with $`2^n - 1`$ in general (Section 2.6). Moralizing the DAG (joining co-parents and dropping directions) gives an undirected graph over whose cliques the distribution factors. Theorem 2.13 states this, citing [LDLL90], and it needs no positivity assumption.

## Why the obvious route fails, and the paper's idea

The standard tool for showing that fixed-point logics cannot express a property is to embed them in the infinitary logic $`\mathcal{L}^k_{\infty\omega}`$ and use pebble games. The paper notes (Section 4.1) that this cannot separate P from NP. The logic FO(PFP), which captures PSPACE (Theorem 3.15), also embeds there, and NP is contained in PSPACE. So any separation must use something that LFP has and partial fixed points lack. In Remark 7.11 the paper identifies the candidate as monotonicity: LFP never revises a decision.

The paper's idea, in a paragraph you could repeat to a colleague, is this. An LFP computation is a polynomial-length sequence of first-order stages. Each stage decides which new elements enter the relation using only bounded-radius neighborhoods and boundedly many global local-type facts. In a random sparse k-SAT structure those neighborhoods have only poly(log n) elements. Run the computation on many random partial assignments and record everything, stage by stage, as a directed graphical model, the "ENSP". This model is polynomially large and its cliques have poly(log n) size. So the distribution of produced solutions "factors through" poly(log n)-size interactions. Conditional independence between blocks then forces cross-combinations of solutions to be solutions too, which yields pairs of solutions differing in only poly(log n) variables. That contradicts the $`\Theta(n)`$ separation between frozen clusters.

## The argument, step by step

### Step 1: from P = NP to an LFP sampler of solutions (Section 7.2.3)

*Purpose: turn the hypothesis into a concrete object whose behavior can be analyzed.*

If $`\mathbf{P}=\mathbf{NP}`$, deciding whether a partial assignment extends to a satisfying assignment is in P. By self-reducibility, finding such an extension is also in P. Theorem 3.14 then gives an FO(LFP) formula, on a suitable encoding, whose output is a unary relation containing exactly the literals set true.

The paper fixes an arbitrary partial assignment of $`O(n)`$ variables, stored in a relation $`R_P`$, and runs the formula. Runs that fail are discarded. Repeating this exponentially many times gives a collection of solutions, which the paper treats as a distribution. This is the only place the hypothesis $`\mathbf{P}=\mathbf{NP}`$ is used. The logic here is fine: a worst-case polynomial-time algorithm must in particular succeed on random instances.

### Step 2: encoding formulas as structures (Section 7.2.1)

*Purpose: meet the "ordered" hypothesis of Theorem 3.14 while keeping the Gaifman graph sparse.*

The universe has $`2n`$ elements, the literals $`x_1,\dots,x_n,\neg x_1,\dots,\neg x_n`$. The vocabulary has three relations:

- $`R_C`$, $`k`$-ary, holds the clauses.
- $`R_P`$ holds the partial assignment.
- $`R_E`$ is a successor chain $`(x_i,x_{i+1})`$, $`(\neg x_i,\neg x_{i+1})`$, together with $`(x_n,\neg x_1)`$.

A full linear order is deliberately avoided, because it would make the Gaifman graph complete. The paper cites [EF06, §11.2] for the claim that FO(LFP) captures P on structures with a successor relation. The reason is that LFP can define the linear order as the transitive closure of the successor. The paper also asserts (page 44) that "each stage of the LFP is order-invariant", and on that basis invokes Gaifman locality for order-invariant formulas [GS00].

### Step 3: reduction to monadic LFP (Section 4.3, Appendix A, Remark 7.4)

*Purpose: make the relation being built unary, so that building it adds no new edges to the Gaifman graph.*

Nested fixed points can be turned into simultaneous ones (transitivity theorem, A.1). Simultaneous ones can be packed as sections of one higher-arity fixed point (simultaneous join, Definitions A.2 and A.7). Both facts are standard and cited from [EF06, Ch. 8]. The paper then says a $`k`$-ary LFP "can be encoded into a monadic LFP over a polynomially ($`n^k`$) larger product space" (Remark 7.4). The structure is replaced by one whose elements are $`k`$-tuples, and the analysis proceeds as if all neighborhood bounds carry over.

### Step 4: neighborhoods are poly(log n)-sized (Sections 6.1.2 and 7.2.2, Lemma 7.1)

*Purpose: bound how much information one first-order stage can look at.*

In the factor graph of random k-SAT, variable degrees are asymptotically Poisson with mean $`k\alpha`$, and the maximum degree is $`O(\log n)`$ a.a.s. (Lemma 6.4, cited from [MM09]; the precise order is $`\Theta(\log n/\log\log n)`$). In the Gaifman graph, an element's degree is at most $`(k-1)d_{\max}+2`$. The extra 2 comes from the successor chain. This bound assumes $`R_P`$ is unary, one literal per tuple. The paper's own example (page 46) stores the partial assignment $`x_1=1,x_2=0,x_3=1`$ as the single tuple $`(x_1,\neg x_2,x_3)`$. Read literally, an $`O(n)`$-ary tuple of this kind would join all assigned literals in the Gaifman graph.

Let $`r`$ be the locality radius of the iterated formula $`\varphi`$. The "interaction graph" joins each element to everything within distance $`r`$. Any clique in it is contained in a radius-$`r`$ ball, so

```math
\text{clique size} \le 1 + D + D^2 + \dots + D^r = O(D^r), \qquad D = (k-1)d_{\max}+2 = O(\log n).
```

> **Lemma 7.1.** The cliques of the interaction graph have size at most poly(log n), asymptotically almost surely.

As a sanity check, take $`k=9`$, $`\alpha \approx 50`$, $`r=2`$. Typical degrees in the Gaifman graph are a few thousand. The maximum degree grows like $`\log n/\log\log n`$ in absolute terms; it is not the typical degree multiplied by that factor. For any realistic $`n`$ it exceeds the typical degree only by a lower-order amount. A radius-2 ball therefore has $`O((\log n)^2)`$ elements, which is tiny compared with $`n`$, though not small in absolute terms. This step is correct as stated, for a fixed $`r`$ and a monadic relation on the original structure.

The paper also uses Theorem 6.3, local tree-likeness, to stress that small neighborhoods reveal nothing about the long loops responsible for global correlations.

### Step 5: the ENSP model (Section 7.3, Figure 7.1)

*Purpose: put every run of the computation, whatever its trajectory, into a single directed model of polynomial size.*

For each LFP stage $`t`$ there are two layers of vertices:

- element vertices $`X_{i,t}`$, recording whether literal $`i`$ has entered by stage $`t`$;
- neighborhood vertices $`N(x_{i,t})`$, whose value is the local $`r`$-type of element $`i`$ at stage $`t`$.

Each LFP stage becomes two ENSP layers:

- an *explicit* layer, where a new element vertex gets its value from its own neighborhood vertex and from the neighborhood vertices of the boundedly many elements that witness the Gaifman sentences;
- an *implicit* layer, where neighborhood vertices near newly entered elements update their types.

Edges point only forward in stage number, so the graph is acyclic. With $`3n`$ vertices per layer and $`2|\varphi^{\mathfrak A}|`$ layers, the size is polynomial. The original solution is the final layer.

### Step 6: parametrization (Section 7.4, Proposition 7.6)

*Purpose: count the parameters of any distribution that factors over an ENSP.*

Combining Steps 4 and 5, each node's parents lie within poly(log n) neighborhoods, each of which takes $`2^{\text{poly}(\log n)}`$ possible types. Theorem 2.13 then gives a factorization over moral-graph cliques of poly(log n) size.

> **Proposition 7.6.** A distribution that factorizes according to the ENSP can be parameterized with $`2^{\mathrm{poly}(\log n)}`$ independent parameters, and the scope of the factors grows as poly(log n).

No separate proof is given. The text before it lists the four ingredients just described.

The paper concedes (page 51) that different partial assignments give different ENSPs. The generated distribution is therefore a *mixture* of ENSP-factorizing distributions, one per partial assignment.

### Step 7: cross-terms and the contradiction (Section 7.5, proof of Theorem 7.7)

*Purpose: turn "small factors" into "nearby solutions in different clusters".*

The mechanism is elementary, so here it is in the smallest case. Let the variables be split into blocks $`\alpha, \beta, \gamma`$, and suppose $`\alpha \perp\!\!\!\perp \gamma \mid \beta`$ in a distribution $`P`$ on solutions. Suppose $`(\alpha_1,\beta,\gamma_1)`$ and $`(\alpha_2,\beta,\gamma_2)`$ both have positive probability. Then

```math
P(\alpha_1,\gamma_2 \mid \beta) = P(\alpha_1\mid\beta)\,P(\gamma_2\mid\beta) > 0,
```

so the cross-term $`(\alpha_1,\beta,\gamma_2)`$ is also in the support. If $`\gamma`$ has only poly(log n) variables, this new solution differs from $`(\alpha_1,\beta,\gamma_1)`$ in at most poly(log n) positions.

The paper's proof takes the two original solutions from different clusters and the blocks to be poly(log n)-sized cliques. It claims that once more than $`c^{\mathrm{poly}(\log n)}`$ solutions have been generated, such cross-terms must appear. They would sit within poly(log n) Hamming distance of a solution in another cluster, which contradicts the $`\Theta(n)`$ separation from [ACO08] and Theorem 5.1. The paper also sketches a "channel" version of the same idea (page 53): only $`c^{\mathrm{poly}(\log n)}`$ channels exist to carry long-range correlations.

## Where the argument does not go through

The cross-term computation in Step 7 is valid *when its hypothesis holds*. That hypothesis is conditional independence among blocks of the actual solution variables $`X_1,\dots,X_n`$, with a conditioning set made of such variables. Nothing in Steps 1–6 delivers it. Here are the specific failures, from the most decisive down.

**(a) Factorization on an enlarged space says nothing about the projection.** The ENSP is a model on $`X`$ together with many hidden variables: earlier-stage values and neighborhood types. Its moral graph has small cliques, but the solution distribution is the *marginal* on the last layer. Marginalizing out hidden variables destroys conditional independence.

Section 7.1 asserts the opposite in so many words: embedding into a larger factorizing distribution "would" give "a parametrization of our distribution that would reflect the factorization of the larger distribution". In the proof of Theorem 7.7, the conditioning blocks $`\beta`$ are cliques of the ENSP, which include hidden variables. Yet the cross-terms are read off as statements about solutions alone.

A self-contained counterexample shows the inference is false. Take a linear error-correcting code with constant rate and minimum distance $`\delta n`$, with generator matrix $`G`$. Sample uniform codewords by drawing a uniform message $`u`$ and computing $`uG`$ with a polynomial-size circuit of fan-in-2 XOR gates. Viewed as a DAG, every node has at most two parents, so every conditional factor $`P(x_v \mid x_{\mathrm{pa}(v)})`$ has scope at most 3. This is far better than poly(log n). (Moral cliques need not stay this small, since parents shared through many children get married. But the paper's parameter count in Section 7.4 is driven by the scope of these conditional factors, and that is what matters here.) Yet any two distinct outputs differ in at least $`\delta n`$ coordinates, so no cross-term at small Hamming distance ever appears. The paper's sampler is of exactly this shape: random input, a polynomial DAG of bounded local computations, output read off the last layer.

**(b) The argument proves too much: it would also rule out a polynomial-time problem.** The proof of Theorem 7.7 uses only three things: (i) Step 1's sampler exists, (ii) solutions form exponentially many clusters with linear separation, and (iii) many variables are frozen. Random k-XORSAT in its clustered regime has frozen variables and clusters. Remark 7.10 says as much, citing [MM09, §18.3], and in the clustered regime different clusters are linearly separated. Yet k-XORSAT is solvable by Gaussian elimination, hence by an FO(LFP) formula on the same encoding. Steps 1–7 would run unchanged and "show" it is not in P.

Remark 7.10 tries to escape by saying the relevant quantity is "the number of independent parameters, not frozen variables". But the proof never computes that quantity for the k-SAT solution space. Remark 7.9 only asserts it is $`c^n`$. The contradiction actually derived is purely geometric.

**(c) Gaifman's global sentences are not local.** The second component of Theorem 4.8 is an *existential* statement over the whole structure. Whether $`\exists x_1\dots x_s(\cdots)`$ holds depends on every element's neighborhood. In ENSP terms, an explicit-stage vertex depends on all $`n`$ neighborhood vertices, not on $`s`$ fixed ones. The paper's count of "$`O(n^s)`$ possibilities" (Section 7.4, item 3) acknowledges the global range but then treats it as a bounded parent set. With all neighborhoods as parents, the moral graph has cliques of size $`\Theta(n)`$.

**(d) Higher arity and the defined order break the neighborhood bound.** Example 4.1, the paper's own illustration, builds the transitive closure $`R`$, a *binary* relation. Once $`R`$ contains distant pairs, the Gaifman graph of the structure expanded by $`R`$ acquires long edges, possibly becoming complete. The radius-$`r`$ balls of later stages are then no longer the small balls of Lemma 7.1.

Remark 7.4's way out is to pass to a structure on $`k`$-tuples. In that structure, relations relating tuples that share coordinates (needed to simulate quantification) give every tuple about $`n`$ neighbors, so the poly(log n) bound fails there too. Similarly, using the successor to obtain Immerman–Vardi means LFP *defines* a linear order, a binary relation that is complete as a Gaifman graph. The claim that stages are "order-invariant" (page 44) is unsupported. A self-reduction-based solver, which processes variables in order, is visibly order-dependent.

**(e) The mixture is over exponentially many components.** Even granting a per-run factorization, the generated distribution mixes one ENSP per partial assignment, and there are exponentially many partial assignments (page 51). A mixture of exponentially many components, each with $`2^{\mathrm{poly}(\log n)}`$ parameters, can have exponentially many parameters in total. So the parameter count of the components constrains nothing. The step "when such a mixture is asked to provide exponentially many samples, these will show features of scope poly(log n)" (page 51) is stated, not proved.

Steps 1 and 4 are sound as far as they go. So is Step 2's encoding, apart from the order-invariance claim criticized in (d) and the arity of $`R_P`$. Appendix A reproduces standard results. Theorem 5.1 and the clustering facts are cited, not proved here.

## What is new, and could anything like it give concrete lower bounds?

**Novelties.** Three ideas are genuinely different from earlier attempts.

- *Algorithms as samplers.* An algorithm is treated as a sampler, and the analysis studies the geometry of the distribution of its outputs over random inputs, rather than a single answer.
- *Stage-wise locality of uniform computation.* Descriptive complexity, via Immerman–Vardi plus Gaifman/Hanf locality, is used to expose a "stage-wise local" structure in uniform polynomial-time computation.
- *Monotonicity as the dividing line.* Monotonicity, "no mistakes allowed" in Remark 7.11, is pinpointed as the property that might separate LFP from PFP, since locality alone cannot (Section 4.1).

**Why no quantitative refinement of this argument can work as written.** The counterexample in (a) is just a polynomial-size circuit. Any polynomial-time computation, uniform or not, can be unrolled into a DAG with fan-in 2 on polynomially many hidden variables. That is an "ENSP" whose conditional factors have scope at most 3, much better than poly(log n). So "small-scope factors after embedding into a polynomially larger space" holds for *every* efficient sampler and carries no lower-bound information.

This settles the Circuit-SAT question in the negative for this method. Replacing LFP stages by circuit layers makes the hypothesis trivially true, so it cannot distinguish anything. Any valid refinement must add a constraint that survives marginalization, and it must fail for linear codes and XORSAT, by (b).

**Specific obstacles for 3-SAT.** The geometric input, Theorem 5.1, is proved only for $`k \ge k_r`$, large $`k`$; the paper uses $`k>8`$. For 3-SAT, the corresponding frozen-cluster picture is not established rigorously. A lower bound for large-$`k`$ random SAT would transfer to worst-case 3-SAT through the standard reduction, which increases size only linearly for fixed $`k`$. But it would not say anything about *random* 3-SAT.

Moreover, the argument only ever distinguishes "poly(log n) scope" from "$`\Theta(n)`$ scope". If repaired, its natural quantitative form would rule out computations whose effective interaction radius stays polylogarithmic. That falls far short of a bound like $`2^{\Omega(n)}`$ time for 3-SAT.

**Where the intuition is provably right (outside this paper).** The cross-term mechanism of Step 7 becomes rigorous when the hidden-variable problem in (a) is removed by assumption. That happens when each output variable is a function of only its own bounded-radius neighborhood and local independent randomness, with no global hidden state. This is the setting of later work on the "overlap gap property", for example by Gamarnik and Sudan. That work proves failure of local and sequential-local algorithms on random CSPs by an interpolation and cross-term argument close in spirit to Figure 7.2. The paper's Remark 7.11, on decisions never revised, is likewise the regime of decimation-style algorithms, for which analyses of failure exist. These results are lower bounds for restricted algorithm classes, not for P. The gap between them and P is exactly items (a)–(e).

## Notes for careful readers

- **Section 7.1 (page 43) and proof of Theorem 7.7 (page 53).** The inference from a factorization on the enlarged space to conditional independence among the solution variables is asserted, not proved, and it is false in general. The counterexample is the linear-code sampler in item (a) above, which I supplied. This is the central gap.
- **Proof of Theorem 7.7 versus Remark 7.10 (page 54).** The contradiction uses only clustering, frozen variables and linear separation. Random k-XORSAT shares these and is in P. Clustering and frozen variables are stated in the paper's own Remark 7.10. Linear separation between XORSAT clusters is a known property of its clustered phase, not something Remark 7.10 states., so the argument as written would also refute a true statement. The parameter-count escape in Remark 7.10 is not what the proof uses, and Remark 7.9's $`c^n`$ count is unproved.
- **Section 7.4, item 3 (page 51), using Theorem 4.8.** The global existential sentences in Gaifman's normal form depend on all neighborhoods. Bounded in-degree in the ENSP does not follow from them.
- **Section 4.3 step 3 (page 32) and Remark 7.4 (page 45).** I could not verify that the poly(log n) neighborhood bound survives passage to $`k`$-ary relations or to the $`k`$-tuple structure. The transitive closure of Example 4.1 shows that intermediate relations add long-range Gaifman edges.
- **Page 44.** "Each stage of the LFP is order-invariant" is unsupported. The order (defined by LFP from $`R_E`$) is a binary relation that the formula may use essentially.
- **Page 51 and Section 7.5 (page 52).** The claim that an exponential mixture of ENSP-factorizing distributions exhibits poly(log n)-scope features is not argued. The statement that "a vertex may be in at most $`O(\log n)`$ such cliques" is also asserted without proof.
- **Page 46 / Section 7.2.1.** The arity of $`R_P`$ is never fixed. The example stores a whole partial assignment as one tuple. If taken literally, that tuple puts all $`O(n)`$ assigned literals in a single Gaifman clique and voids Lemma 7.1. A unary $`R_P`$ is needed for Step 4.
- **Remark 7.2 (page 45).** The claim that a constant power can be absorbed "by computing an $`r`$-ary LFP" does not justify ignoring the dependence on $`r`$, since higher arity is exactly what Step 3 must control.
- **Section 2.6 (page 18).** "At most $`n2^n`$ independent parameters" should read $`n2^k`$.
- **Section 5.1 (page 34).** A clause is satisfied iff $`\sum_i C_{li}S_i > -k`$, not $`\sum_i C_{li}S_i - k > 0`$. The Hamiltonian's Kronecker delta at $`-K`$ correctly counts violated clauses.
- **Section 6.1.1 (page 40).** The expected number of copies of a fixed graph is $`O(n^{|V|-|E|})`$, not $`O(|V|-|E|)`$. A connected graph satisfies $`|E| \ge |V|-1`$, with equality for trees; the text writes $`|V| \le |E|-1`$.
- **Section 6.1.2 (page 40).** The degree law should read $`\binom{m}{d}p^d(1-p)^{m-d}`$ with $`p = k/n`$, and the Poisson limit is $`e^{-k\alpha}(k\alpha)^d/d!`$. The maximum degree in Lemma 6.4 is in fact $`\Theta(\log n/\log\log n)`$, which is consistent with the stated $`O(\log n)`$.
- **Theorem 4.8 (page 28).** The distance conjunction should range over $`1 \le i < j \le s`$.
- **Definition 2.16 (page 17).** "perfect man" should be "perfect map". On page 10, $`P(x\,cond\,y,z)`$ should be $`P(x \mid y,z)`$.
