<!-- {"key": "upload-65cda2584dca", "title": "A Parallel Repetition Theorem", "authors": "Ran Raz", "summary": "If a two-prover one-round game has value below 1, then playing k independent copies in parallel has value exponentially small in k, at a rate depending only on the original value and on the logarithm of the answer size. The main idea is that, after conditioning on a large product event, fixing one question in every other coordinate makes the remaining coordinate behave like a single copy of the game, and an information-theoretic count shows this copy is locally almost undistorted.", "paper_url": "", "date": "2026-12-28", "model": "claude-opus-5-6"} -->
# A Parallel Repetition Theorem

Ran Raz

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

A **game** $`G`$ consists of finite sets $`X,Y,U,V`$, a probability measure $`\mu`$ on $`X\times Y`$, and a predicate $`Q(x,y,u,v)\in\{0,1\}`$. A referee draws $`(x,y)`$ from $`\mu`$, sends $`x`$ to player I and $`y`$ to player II, and receives answers $`u(x)\in U`$ and $`v(y)\in V`$. The players cannot communicate. They win if $`Q(x,y,u(x),v(y))=1`$. The **value** $`w(G)`$ is the largest winning probability. Shared randomness does not help, because some fixed choice of it does at least as well as the average. The **answer size** is $`s=|U||V|`$, assumed to be at least 2.

In $`G^{\otimes k}`$ the referee draws $`k`$ independent question pairs and sends each player all $`k`$ of its questions at once. The players win only if they win every coordinate. Bars denote $`k`$-fold objects: $`\bar X=X^k`$, $`\bar\mu=\mu^{\otimes k}`$, and so on.

> **Theorem 1.1.** There is a function $`W:[0,1]\to[0,1]`$, with $`W(z)<1`$ whenever $`z<1`$, such that every game $`G`$ with $`s(G)\ge 2`$ satisfies $`w(G^{\otimes k})\le W(w(G))^{k/\log_2 s(G)}`$.

The function $`W`$ is the same for all games, so the number of possible questions does not matter. In a two-prover proof system the value on a false statement is the error probability. The theorem therefore says that error can be driven down exponentially without adding rounds, which is what hardness-of-approximation reductions need. The paper cites Feige and Verbitsky [27] for the fact that the $`\log s`$ is nearly necessary in general.

All logarithms are base 2 unless written $`\ln`$.

## Why the obvious argument fails, and the idea that replaces it

One would like to say that the copies are independent, so the value is $`w(G)^k`$. This is false; the paper cites a counterexample [21]. Player I's answer in coordinate 1 may depend on all of $`x_1,\dots,x_k`$, so the events "win coordinate $`i`$" are not independent.

The natural repair is to condition. Suppose the players have won some coordinates; we want to show that some other coordinate is still hard. Conditioning distorts the question distribution in two ways:

- **The pair $`(x_l,y_l)`$ may no longer be distributed as $`\mu`$.** This is easy to control. An event of probability $`2^{-\Delta k}`$ can distort only a few of $`k`$ independent coordinates by much.
- **The other coordinates may carry information.** Player I sees all of $`x`$, and under the conditioned measure the rest of $`x`$ may be correlated with $`y_l`$. This is the real difficulty.

If $`\mu`$ is a product measure, the second problem disappears (page 778). When $`\mu`$ correlates $`x`$ with $`y`$, it does not.

The idea to repeat to a colleague is this. *For every coordinate other than $`l`$, reveal one of the two questions, chosen by a coin flip. Once this is fixed, the unrevealed questions of player I and those of player II are linked only through coordinate $`l`$, so each player can sample its own from $`x_l`$ or $`y_l`$ alone. The conditioned $`k`$-fold game in coordinate $`l`$ then becomes an ordinary one-shot game with a modified question distribution. An entropy count shows that, on average, this distribution has nearly the same conditionals $`y\mid x`$ and $`x\mid y`$ as $`\mu`$. Finally, a family of such "locally correct" games whose average is $`\mu`$ cannot be much easier than $`\mu`$ itself.*

The proof has three parts:

1. Reduce to finding one hard coordinate (Section 2).
2. Reveal questions and count information (Sections 4 and 5).
3. Glue local protocols together (Section 6).

## Part 1: One hard coordinate is enough

For a product set $`A=A_X\times A_Y\subset\bar X\times\bar Y`$, let $`\bar\pi=\bar\mu_A`$ be $`\bar\mu`$ conditioned on $`A`$. Let $`w_i(\bar\pi)`$ be the best probability of winning coordinate $`i`$ alone when the full questions $`(x,y)`$ are drawn from $`\bar\pi`$.

> **Theorem 1.2.** There are a function $`W_2`$, with $`W_2(z)<1`$ for $`z<1`$, and a constant $`c_0`$ such that for every $`G`$, $`k`$, $`0\le\Delta\le1`$ and product set $`A`$ with $`\bar\mu(A)\ge 2^{-\Delta k}`$, some coordinate $`i`$ has $`w_i(\bar\pi)\le W_2(w(G))+c_0\Delta^{1/16}`$.

Parts 2 and 3 prove this with the explicit choice $`W_2(z)=1-(1-z)^2/4`$. The paper instead defines $`W_2`$ as an infimum, but the explicit function comes from its Corollary 6.4 and makes this part cleaner. We may assume $`c_0\ge1`$.

**Setting up the induction.** Let $`C_G(k,r)`$ be the maximum of $`w(G^{\otimes k}_A)`$ over product sets $`A`$ with $`-\log\bar\mu(A)\le r`$, and set $`C_G(0,r)=1`$. We want $`C_G(k,0)`$. The more general quantity is needed because the induction conditions on product sets.

Fix $`\Delta`$, let $`\hat w=W_2(w(G))+c_0\Delta^{1/16}`$, and assume $`\hat w<1`$. Take $`r\le\Delta k`$ and an optimal $`A`$ and protocol $`(u,v)`$. By Theorem 1.2 some coordinate, say the first, is won with probability at most $`\hat w`$.

**Splitting into product sets.** The event "win coordinate 1" is not a product set, so we refine. For $`z=(x',y',u',v')`$, let $`A(z)`$ be the set of $`(x,y)\in A`$ with $`x_1=x'`$, $`u_1(x)=u'`$, $`y_1=y'`$, $`v_1(y)=v'`$. The first two conditions concern only $`x`$ and the last two only $`y`$, so $`A(z)`$ is a product set. Let $`\alpha(z)=\bar\pi(A(z))`$. Then:

- Pieces with $`Q(z)=0`$ lose outright. The other pieces have total weight $`\sum_{z\in Q}\alpha(z)\le\hat w`$ (Claim 2.1).
- On a piece with $`Q(z)=1`$, coordinate 1 is fixed and won, so what remains is a $`(k-1)`$-fold game on a product set. Its measure is $`\bar\mu(A)\alpha(z)/\mu(x',y')`$, since fixing the first question pair costs exactly the factor $`\mu(x',y')`$ (Claim 2.2).

Therefore

```math
C_G(k,r)\le\sum_{z\in Q,\ \alpha(z)>0}\alpha(z)\,C_G\!\left(k-1,\ r-\log\frac{\alpha(z)}{\mu(x',y')}\right).
```

**Why only the answers cost anything.** The set shrinks by the factor $`\alpha(z)/\mu(x',y')`$, not $`\alpha(z)`$. Specifying the questions is free, because the measure is renormalized. Only the split by answers costs, and there are $`s`$ answer pairs, so the typical loss is about $`\log s`$ bits per round. The budget is $`\Delta k`$ bits, so the argument runs for about $`\Delta k/\log s`$ rounds and gains a factor of about $`\hat w`$ in each. This is where the exponent $`k/\log s`$ comes from.

**Solving the recursion (Claim 2.4).** Let $`c=\hat w^{1/(2(\log s+\Delta))}`$. The claim is $`C_G(k,r)\le c^{\Delta k-r}`$. If $`r>\Delta k`$ or $`k=0`$, the right side is at least 1 and there is nothing to prove. Otherwise substitute the inductive bound into the recursion. It then suffices to show

```math
\sum_z\alpha(z)\,c^{-\Delta+\log(\alpha(z)/\mu(x',y'))}\le1 .
```

Put $`p(z)=\mu(x',y')/s`$, which sums to 1 over all $`z`$, and $`t(z)=\alpha(z)/p(z)`$ on the surviving pieces, with $`t(z)=0`$ elsewhere. Since $`c^{-\Delta-\log s}=\hat w^{-1/2}`$, the requirement becomes $`\sum_z p(z)\,t(z)^{1+\log c}\le\hat w^{1/2}`$.

Our $`W_2`$ is at least $`3/4`$, so $`\hat w>1/2\ge 2^{-\Delta}/s`$, which is equivalent to $`\log c>-1/2`$. The exponent $`1+\log c`$ thus lies in $`(1/2,1)`$, and the power function is concave. Jensen's inequality gives

```math
\sum_z p(z)\,t(z)^{1+\log c}\le\Big(\sum_z p(z)\,t(z)\Big)^{1+\log c}\le\hat w^{\,1+\log c}\le\hat w^{1/2}.
```

**Conclusion.** Since $`\Delta\le1\le\log s`$, taking $`r=0`$ gives $`w(G^{\otimes k})\le c^{\Delta k}\le(\hat w^{\Delta/4})^{k/\log s}`$. Write $`t=1-w(G)`$ and choose $`\Delta`$ so that $`c_0\Delta^{1/16}=t^2/8`$. Then $`\hat w=1-t^2/8`$, and $`W=\hat w^{\Delta/4}`$ depends only on $`w(G)`$. It satisfies $`1-W=\Omega(t^{34})`$. This proves Theorem 1.1 from Theorem 1.2.

## Part 2: Reveal one question per coordinate

Fix $`A`$ with $`\bar\mu(A)\ge2^{-\Delta k}`$, and write $`L=-\log\bar\mu(A)\le\Delta k`$.

### When the other coordinates are useless

Let $`\bar\alpha`$ be a measure on $`\bar X\times\bar Y`$, and let $`\bar\alpha^i`$ be its projection to coordinate $`i`$. Always $`w(\bar\alpha^i)\le w_i(\bar\alpha)`$, since the players may ignore the other coordinates.

> **Lemma 4.1.** If $`\bar\alpha(x,y)=\alpha_1(x_i,y_i)\,\alpha_2(x)\,\alpha_3(y)`$, then $`w_i(\bar\alpha)=w(\bar\alpha^i)`$.

*Proof.* The factorization says that, given $`(x_i,y_i)`$, the vectors $`x`$ and $`y`$ are independent, with $`x`$ depending only on $`x_i`$ and $`y`$ only on $`y_i`$. In the one-shot game with questions from $`\bar\alpha^i`$, each player can therefore sample the rest of its vector privately. The pair $`(x,y)`$ then has law $`\bar\alpha`$, and the players can run any protocol for coordinate $`i`$ with the same winning probability. $`\square`$

If $`\mu`$ is a product measure, then $`\bar\pi`$ already factors this way, because $`A`$ is a product set. In general it does not.

### Schemes

A **scheme** $`M`$ of type $`\mathcal M^l`$ (page 778) consists of a partition $`I\cup J`$ of $`[k]\setminus\{l\}`$, values $`a_i\in X`$ for $`i\in I`$, and values $`b_j\in Y`$ for $`j\in J`$. It also denotes the set of $`(x,y)`$ with $`x_i=a_i`$ on $`I`$ and $`y_j=b_j`$ on $`J`$. For each $`(x,y)`$ and each partition there is exactly one scheme containing $`(x,y)`$, so every point lies in $`2^{k-1}`$ schemes. Hence $`\rho_l(M)=\bar\pi(M)/2^{k-1}`$ is a probability measure, and

```math
\bar\pi=\sum_{M\in\mathcal M^l}\rho_l(M)\,\bar\pi_M .
```

In words: draw $`(x,y)`$ from $`\bar\pi`$, flip a coin for each coordinate other than $`l`$, and reveal $`x_i`$ or $`y_i`$ accordingly.

Inside $`M`$, each factor $`\mu(x_i,y_i)`$ with $`i\ne l`$ has one argument fixed, so it depends on $`x`$ alone or on $`y`$ alone. Membership in $`A`$ and in $`M`$ also splits into a condition on $`x`$ and one on $`y`$. This is where the product form of $`A`$ is used. Lemma 4.1 therefore applies, giving $`w_l(\bar\pi_M)=w(\bar\pi_M^l)`$ (Claim 4.1). A protocol for a mixture is also a protocol for each part, so

```math
w_l(\bar\pi)\le\sum_{M}\rho_l(M)\,w(\bar\pi_M^l). \tag{3}
```

It remains to bound the average value of the one-shot games $`\bar\pi^l_M`$.

### Why these games need not be close to $`G`$

One might hope that $`\bar\pi^l_M`$ is close to $`\mu`$ for typical $`M`$. It need not be. Let $`X=Y=\{0,1\}`$, let $`\mu`$ be uniform on $`\{(0,0),(1,1)\}`$, let $`k=2`$, and let $`A`$ be the event $`x_1=x_2`$, which has probability $`1/2`$. Take $`l=1`$ and the scheme that reveals $`x_2=0`$. Then $`\bar\pi^1_M`$ is concentrated on the single point $`(0,0)`$.

What survives is local. Given $`x_1=0`$, the law of $`y_1`$ is still exactly what $`\mu`$ prescribes, and the same holds with the roles exchanged. The right notion of closeness compares only the conditionals.

For measures $`\vartheta,\psi`$, let $`\mathbf D(\vartheta\,\|\,\psi)=\sum_z\vartheta(z)\log\frac{\vartheta(z)}{\psi(z)}`$ be the informational divergence. On $`X\times Y`$ define

```math
\mathbf V(\vartheta\,\|\,\psi)=\tfrac12\sum_x\vartheta(x)\,\mathbf D\big(\vartheta(x,\cdot)\,\|\,\psi(x,\cdot)\big)+\tfrac12\sum_y\vartheta(y)\,\mathbf D\big(\vartheta(\cdot,y)\,\|\,\psi(\cdot,y)\big),
```

where $`\vartheta(x,\cdot)`$ is the conditional law of $`y`$ given $`x`$. In the example, $`\mathbf V(\bar\pi^1_M\,\|\,\mu)=0`$.

Four standard facts are used:

- $`\mathbf D\ge0`$ (Lemma 3.1, cited).
- If $`\psi`$ is a product measure, then $`\mathbf D(\vartheta\,\|\,\psi)\ge\sum_i\mathbf D(\vartheta^i\,\|\,\psi^i)`$ (Lemma 3.3, from a cited lemma). For two factors, the difference is $`\mathbf D(\vartheta\,\|\,\vartheta^1\times\vartheta^2)\ge0`$.
- $`\|\vartheta-\psi\|_1^2\le(2\ln2)\,\mathbf D(\vartheta\,\|\,\psi)`$ (Lemma 3.4, cited).
- $`\mathbf D(\psi_A\,\|\,\psi)=-\log\psi(A)`$ (Lemma 3.5, a one-line computation).

### The main lemma

> **Lemma 4.2.** There is a coordinate $`l`$ with $`\mathbf E_{M\sim\rho_l}\mathbf V(\bar\pi^l_M\,\|\,\mu)\le 2L/k`$ and $`\mathbf D(\bar\pi^l\,\|\,\mu)\le 2L/k`$.

The difficulty is that schemes for different $`l`$ are different objects, so it is unclear how to add their contributions. The trick is to use one kind of scheme that serves all coordinates at once. Let $`\mathcal M`$ be the schemes that reveal one question in *every* coordinate, including $`l`$, with $`\rho(M)=\bar\pi(M)/2^k`$ and $`\nu(M)=\bar\mu(M)/2^k`$.

**Step 1: the total information is at most $`L`$ (Claim 5.1).** For $`M\in\mathcal M`$, Lemma 3.5 gives

```math
\mathbf D(\bar\pi_M\,\|\,\bar\mu_M)=-\log\frac{\bar\mu(M\cap A)}{\bar\mu(M)}=-\log\frac{\rho(M)\,\bar\mu(A)}{\nu(M)} .
```

Averaging over $`\rho`$ gives $`L-\mathbf D(\rho\,\|\,\nu)\le L`$. Revealing questions at random does not, on average, increase the cost of having conditioned on $`A`$. Since $`\bar\mu_M`$ is a product over coordinates, Lemma 3.3 yields

```math
\sum_{l=1}^k\mathbf E_{M\sim\rho}\,\mathbf D(\bar\pi^l_M\,\|\,\bar\mu^l_M)\le L .
```

**Step 2: each term is a $`\mathbf V`$ (Claim 5.2).** Fix $`l`$. Drawing $`M`$ from $`\rho`$ is the same as drawing $`M'\in\mathcal M^l`$ from $`\rho_l`$, flipping a coin for coordinate $`l`$, and revealing $`x_l`$ or $`y_l`$ drawn from $`\bar\pi_{M'}`$. If $`x_l=a`$ is revealed, then $`\bar\pi^l_M`$ is the conditional law $`\bar\pi^l_{M'}(a,\cdot)`$, and $`\bar\mu^l_M`$ is $`\mu(a,\cdot)`$. The case of $`y_l`$ is symmetric. Averaging over the coin and the revealed value gives exactly the two halves of $`\mathbf V`$:

```math
\mathbf E_{M\sim\rho}\,\mathbf D(\bar\pi^l_M\,\|\,\bar\mu^l_M)=\mathbf E_{M'\sim\rho_l}\,\mathbf V(\bar\pi^l_{M'}\,\|\,\mu).
```

So the coin flip serves two purposes: it decouples the players, and it makes the two conditionals appear symmetrically.

**Step 3: choose $`l`$.** By Steps 1 and 2, $`\sum_l\mathbf E_{\rho_l}\mathbf V(\bar\pi^l_{M'}\,\|\,\mu)\le L`$. Lemmas 3.3 and 3.5 applied to $`\bar\pi`$ itself give $`\sum_l\mathbf D(\bar\pi^l\,\|\,\mu)\le L`$. The two sums total at most $`2L`$, so some $`l`$ has both terms together at most $`2L/k`$. Both are nonnegative, so each is at most $`2L/k`$. $`\square`$

## Part 3: Locally correct games cannot all be easy

Write $`\gamma_d`$ for the measures $`\bar\pi^l_M`$ and $`p_d`$ for their weights $`\rho_l(M)`$. Since $`\sum_dp_d\gamma_d=\bar\pi^l`$, Lemma 4.2 supplies the hypotheses below with $`\epsilon=2L/k\le2\Delta`$.

> **Lemma 4.3.** Suppose $`p_d\ge0`$, $`\sum_dp_d=1`$, $`\sum_dp_d\mathbf V(\gamma_d\,\|\,\mu)\le\epsilon`$ and $`\mathbf D(\sum_dp_d\gamma_d\,\|\,\mu)\le\epsilon`$, with $`0\le\epsilon\le1`$. Then $`\sum_dp_d\,w(\gamma_d)\le W_2(w(\mu))+c_1\epsilon^{1/16}`$.

Together with (3), this proves Theorem 1.2.

**Intuition.** Suppose $`\epsilon=0`$. Then each $`\gamma_d`$ has exactly the conditionals of $`\mu`$. View $`\mu`$ as a weighted bipartite graph on $`X\cup Y`$. Each $`\gamma_d`$ must be a reweighting of connected components of this graph, as in the example. Each player can see which component its question lies in, so good protocols for the components combine into a good protocol for $`\mu`$, and $`w(\mu)\ge\sum_dp_dw(\gamma_d)`$. For $`\epsilon>0`$ the components are only approximate, and there are two tasks: find approximate components inside each $`\gamma_d`$, and glue protocols although the components overlap.

For a rectangle $`X_d\times Y_d`$, its **relative boundary** is

```math
r_d=\frac{\mu\big[(X_d\times(Y\setminus Y_d))\cup((X\setminus X_d)\times Y_d)\big]}{\mu(X_d\times Y_d)} .
```

It is zero exactly when the rectangle is a union of components.

### Finding approximate components

> **Lemma 6.6.** If both halves $`\mathbf V_X(\vartheta\,\|\,\mu)`$ and $`\mathbf V_Y(\vartheta\,\|\,\mu)`$ (the two sums above without the factor $`\tfrac12`$) are at most $`\epsilon`$, there are partitions $`X=\bigcup X_i`$, $`Y=\bigcup Y_i`$ and weights $`q_i\ge0`$ with $`\|\vartheta-\sum_iq_i\,\mu_{X_i\times Y_i}\|_1\le O(\epsilon^{1/8})`$ and $`\sum_iq_ir_i\le O(\epsilon^{1/8})`$.

*Proof.* We may assume $`\epsilon<2^{-10}`$, since otherwise the trivial partition with $`q=1`$ works. Assume also that all marginals are positive (see the notes).

Let $`R_X(x)=\vartheta(x)/\mu(x)`$ and $`R_Y(y)=\vartheta(y)/\mu(y)`$ be the factors by which $`\vartheta`$ reweights each question. Set $`h_1=R_X(x)\mu(x,y)`$ and $`h_2=R_Y(y)\mu(x,y)`$. Lemma 3.4 applied to each conditional, followed by Cauchy–Schwarz, shows that $`\vartheta`$ is within $`O(\sqrt\epsilon)`$ of both $`h_1`$ and $`h_2`$ (Claim 6.4). So $`\|h_1-h_2\|_1\le\epsilon_1`$ with $`\epsilon_1=O(\sqrt\epsilon)`$, which means that on most edges the two endpoints are reweighted by nearly the same factor. By Markov's inequality, all but $`O(\sqrt{\epsilon_1})`$ of the $`h_1`$-mass lies on edges where $`R_Y/R_X`$ is within $`\sqrt{\epsilon_1}`$ of 1 (Claim 6.5).

This suggests grouping questions by reweighting factor. Cut the line of values of $`\ln R`$ into intervals of length $`\epsilon_2=\Theta(\epsilon^{1/8})`$, with a uniformly random offset. Let $`X_i`$ and $`Y_i`$ be the questions whose value falls in interval $`i`$. The constant in $`\epsilon_2`$ is chosen so that on a good edge the two endpoints differ by at most $`\epsilon_2^2`$. A cut therefore separates them with probability at most $`\epsilon_2^2/\epsilon_2=\epsilon_2`$ (Claim 6.6). Hence for some offset the separated edges carry only $`O(\epsilon_2)`$ of the mass of both $`h_1`$ and $`h_2`$ (Claim 6.7).

Let $`q_i`$ be $`\mu(X_i\times Y_i)`$ times the smallest factor allowed in interval $`i`$. Within an interval the factor varies by at most $`e^{\epsilon_2}`$, so $`\sum_iq_i\mu_{X_i\times Y_i}`$ is within $`O(\epsilon_2)`$ of $`h_1`$, and hence of $`\vartheta`$ (Claim 6.8). Also $`q_ir_i`$ is at most the $`h_1`$- plus $`h_2`$-mass of the separated edges touching $`X_i`$ or $`Y_i`$, so $`\sum_iq_ir_i=O(\epsilon_2)`$ (Claim 6.9). $`\square`$

### Gluing protocols

> **Lemma 6.1 (with the function of Corollary 6.4).** Let $`\gamma_d=\mu_{X_d\times Y_d}`$ with weights $`p_d\ge0`$. Put $`w=\sum_dp_dw(\gamma_d)`$, $`\epsilon_0=\|\sum_dp_d\gamma_d-\mu\|_1`$ and $`\epsilon_1=\sum_dp_dr_d`$. Then $`w(\mu)\ge1-2\sqrt{1-z}`$, where $`z=w-2\sqrt{\epsilon_1}-\epsilon_0`$.

*Proof.* The plan is greedy: find a rectangle that is nearly a component and has a good protocol, use that protocol there, delete the rectangle's rows and columns, and recurse. The induction is on $`|X|+|Y|`$. If $`z<0`$ the bound is negative and trivial. Note that $`\sum_dp_d\le1+\epsilon_0`$, so $`w\le1+\epsilon_0`$ and $`z\le1`$.

*Choosing a rectangle (Claim 6.1).* Rectangles with $`r_d>\sqrt{\epsilon_1}`$ have total weight at most $`\sqrt{\epsilon_1}`$. The others contribute at least $`w-\sqrt{\epsilon_1}`$ to $`w`$ and have total weight at most $`1+\epsilon_0`$. Let $`d_0`$ be the one with the largest value $`w_{d_0}`$. Then $`w_{d_0}(1+\epsilon_0)\ge w-\sqrt{\epsilon_1}`$, and since $`w_{d_0}\le1`$, we get $`w_{d_0}\ge w-\sqrt{\epsilon_1}-\epsilon_0`$.

*Deleting it.* Let $`X'=X\setminus X_{d_0}`$, $`Y'=Y\setminus Y_{d_0}`$ and $`\delta=\mu(X'\times Y')`$. The rectangle, its boundary and $`X'\times Y'`$ partition the whole space, so $`\mu(X_{d_0}\times Y_{d_0})(1+r_{d_0})=1-\delta`$. With $`r_{d_0}\le\sqrt{\epsilon_1}`$, the protocol for $`d_0`$ wins on $`\mu`$-measure at least $`(1-\delta)(w_{d_0}-\sqrt{\epsilon_1})\ge(1-\delta)z`$. If $`\delta=0`$, then $`w(\mu)\ge z\ge1-2\sqrt{1-z}`$ and we are done.

*What the rest inherits (Claims 6.2 and 6.3).* Restrict every rectangle to $`X'\times Y'`$ and rescale the weights by $`p'_d=\frac{p_d}{\delta}\cdot\frac{\mu(X'_d\times Y'_d)}{\mu(X_d\times Y_d)}`$, so that the new mixture is $`1/\delta`$ times the old one on $`X'\times Y'`$. Write $`w',\epsilon'_0,\epsilon'_1`$ for the new parameters. Boundaries only shrink, so $`\epsilon'_1\le\epsilon_1/\delta`$. In $`w`$ we lose at most the old mixture's mass outside $`X'\times Y'`$, which is at most $`(1-\delta)+\epsilon_0-\delta\epsilon'_0`$. Hence $`\delta w'\ge w-(1-\delta)-\epsilon_0+\delta\epsilon'_0`$, and

```math
z'=w'-2\sqrt{\epsilon'_1}-\epsilon'_0\ \ge\ \frac{z-(1-\delta)}{\delta}=1-\frac{1-z}{\delta}.
```

The cancellation of $`\epsilon'_0`$ is the reason for tracking $`\epsilon_0`$ so carefully.

*Combining.* The rows of the two pieces are disjoint, and so are the columns, so the players can use the protocol for $`d_0`$ on $`X_{d_0},Y_{d_0}`$ and the inductive one on $`X',Y'`$. With $`t=1-z\in[0,1]`$,

```math
w(\mu)\ge(1-\delta)(1-t)+\delta\big(1-2\sqrt{t/\delta}\big)=1-(1-\delta)t-2\sqrt{\delta t}.
```

This is at least $`1-2\sqrt t`$, because

```math
2\sqrt t-2\sqrt{\delta t}-(1-\delta)t=(1-\sqrt\delta)\sqrt t\,\big[2-(1+\sqrt\delta)\sqrt t\,\big]\ge0. \qquad\square
```

The square root is the price of the greedy recursion: the deficit $`t`$ is inflated to $`t/\delta`$ on the part that remains.

### Finishing Lemma 4.3

Apply Lemma 6.6 to each $`\gamma_d`$. Its two halves are at most $`2V_d`$, where $`V_d=\mathbf V(\gamma_d\,\|\,\mu)`$. This replaces $`\gamma_d`$ by a combination of rectangles with weights $`q_{d,i}`$, at a cost of $`O(V_d^{1/8})`$ in both distance and boundary. Take all rectangles together with weights $`p_dq_{d,i}`$. Since $`z^{1/8}`$ is concave, $`\sum_dp_dV_d^{1/8}\le\epsilon^{1/8}`$. By Lemma 3.4, $`\sum_dp_d\gamma_d`$ is within $`O(\sqrt\epsilon)`$ of $`\mu`$. So the combined family has $`\epsilon_0,\epsilon_1=O(\epsilon^{1/8})`$, and its weighted value $`\hat w`$ (not the $`\hat w`$ of Part 1) is at least $`\sum_dp_dw(\gamma_d)-O(\epsilon^{1/8})`$.

Lemma 6.1 gives $`1-w(\mu)\le2\sqrt{1-\hat w+O(\epsilon^{1/16})}`$. Squaring and rearranging,

```math
\sum_dp_dw(\gamma_d)\le1-\frac{(1-w(\mu))^2}{4}+O(\epsilon^{1/16}),
```

which is Lemma 4.3 with $`W_2(z)=1-(1-z)^2/4`$. This completes the proof.

## How later work simplified and extended the proof

This section is not from the paper. It is written from general knowledge of the literature, without checking the sources, and may miss the newest results.

**A shorter Part 3.** Holenstein (2007) kept the outline above and replaced the decomposition and gluing by *correlated sampling*. In the notation here the argument runs as follows. Consider the joint law $`P(d,x,y)=p_d\gamma_d(x,y)`$.

1. Small average $`\mathbf V`$ says that, given $`d`$ and $`x`$, the question $`y`$ is distributed almost as $`\mu`$ prescribes from $`x`$ alone. Combined with $`\sum_dp_d\gamma_d\approx\mu`$, this gives $`P(d,x,y)\approx\mu(x,y)P(d\mid x)`$ with $`L_1`$ error $`O(\sqrt\epsilon)`$. By symmetry $`P(d,x,y)\approx\mu(x,y)P(d\mid y)`$.
2. So on questions from $`\mu`$, player I knows $`P(\cdot\mid x)`$, player II knows $`P(\cdot\mid y)`$, and these are close on average. The players need to sample the *same* $`d`$ without communicating.
3. They read a shared random sequence of points $`(d_j,\tau_j)`$, uniform in $`D\times[0,1]`$. Player I takes the first $`j`$ with $`\tau_j\le P(d_j\mid x)`$, and player II the first with $`\tau_j\le P(d_j\mid y)`$. Each output has the right law, and they disagree with probability at most $`\|P(\cdot\mid x)-P(\cdot\mid y)\|_1`$.
4. They then play the best protocol for $`\gamma_d`$.

This gives $`w(\mu)\ge\sum_dp_dw(\gamma_d)-O(\sqrt\epsilon)`$, so $`W_2(z)=z`$ and the error exponent is $`1/2`$ instead of $`1/16`$. In Part 1, taking $`\Delta`$ proportional to $`(1-w(G))^2`$ then yields $`1-W=\Omega((1-w(G))^3)`$ in place of the 34th power. It also clarifies the role of Part 3: the only remaining obstacle is that the players must agree on the revealed questions.

**Other directions.**

- *Projection games.* Rao (2008) removed the dependence on the answer size for games in which one answer determines the other, with $`1-W`$ quadratic in $`1-w(G)`$.
- *Limits.* Raz (2008) showed, using a game about colouring odd cycles, that the quadratic loss cannot be improved to linear in general.
- *Small values.* The paper leaves open whether $`W(z)`$ can tend to 0 with $`z`$ (page 765, comment 1). Dinur and Steurer (2014) obtained strong bounds of this kind for projection games by an analytic method, and Braverman and Garg (2015) treated general games with information-theoretic tools.
- *More players.* The argument above is specific to two players. Exponential decay for general games with three or more players is, as far as I know, open, with progress on special classes.

## What was summarized

Parts 1 and 2 and Lemma 6.1 are given with their full logic. In Lemma 6.6 the constants were suppressed; they are on pages 792–797. The general form of Lemma 6.1, for an arbitrary function $`f`$, was specialized to one choice. Section 7 extends the theorem to products of different games and to randomized predicates. It is not covered here, and the paper says its proofs were not verified as carefully as the rest.

## Notes for careful readers

**Arguments supplied or changed here**

- *Lemma 6.1, use of induction (pages 787–789).* The lemma assumes $`\epsilon_0,\epsilon_1\le1`$ and $`w\le1`$, but the paper does not check these for the restricted family, where $`\epsilon_1/\delta`$, $`\epsilon'_0`$ and $`w'`$ can exceed 1. The version above avoids the problem: using $`w_{d_0}\le1`$ in Claim 6.1 makes all three assumptions unnecessary. The same change covers the use of Corollary 6.5 on page 799, where $`\hat w`$ may slightly exceed 1.
- *Lemma 6.1, induction parameter.* The paper does not name one. $`|X|+|Y|`$ works, because the deleted rectangle has positive measure.
- *Claim 2.4 (page 772).* Recursion (1) is derived only for $`r\le\Delta k`$. The case $`r>\Delta k`$ needs the remark that the claimed bound is then at least 1.
- *Lemma 6.6, positivity (page 792).* The paper says to "add small constants and normalize". One way is to drop questions of $`\mu`$-measure zero, which finite $`\mathbf V`$ forces to have $`\vartheta`$-measure zero, and replace $`\vartheta`$ by $`(1-\eta)\vartheta+\eta\mu`$. This does not increase $`\mathbf V_X`$ or $`\mathbf V_Y`$, since both are convex in $`\vartheta`$. Then let $`\eta`$ be small.
- *Lemma 4.2 (pages 784–785).* The paper counts coordinates that are good for each bound separately. Adding the two sums is a shortcut.
- *Theorem 1.2 (page 781).* Lemma 4.3 assumes $`\epsilon\le1`$, while $`\Delta\le1`$ gives only $`\epsilon\le2\Delta`$. For $`\Delta>1/2`$ the theorem is trivial once $`c_0`$ is large enough.

**Apparent slips, none of which affects the main theorem**

- *Definition of $`W`$ (page 773).* The infimum is over $`\Delta`$ satisfying a condition that involves $`s`$, so $`W`$ as written depends on $`s`$ and not only on $`w(G)`$. Restricting to $`\Delta`$ with $`1/2\le\hat w<1`$ removes the dependence and suffices for all $`s\ge2`$.
- *Comment 3 on $`W`$ (page 765).* The bound $`1-W(1-t)\le O(t^{1/34})`$ appears to have the wrong direction and a reciprocal exponent. The proof supports $`1-W(1-t)\ge\Omega(t^{34})`$. The displayed formula there also mixes $`t`$ and $`z`$.
- *Convex and concave.* The paper calls $`w`$ concave (page 768) and calls $`t^{1+\log c}`$ (page 772) and $`z^{1/8}`$ (page 798) convex. In standard usage these are reversed. The inequalities used are correct.
- *Page 773.* The last estimate is justified by $`\Delta<2\log s`$. What is needed is $`\Delta\le\log s`$, which also follows from $`\Delta<1`$ and $`s\ge2`$.
- *Pages 775 and 776.* In both examples the $`L_1`$ distance is 1 under the paper's definition, not $`1/2`$.
- *Claim 6.1 (page 786).* With $`Z`$ defined by $`r_d\ge\sqrt{\epsilon_1}`$, the case $`\epsilon_1=0`$ puts every $`d`$ in $`Z`$. A strict inequality fixes this.
- *Claim 6.5, second inequality (page 794).* The first argument repeated for $`h_2`$ gives $`\sqrt{\epsilon_1}(1+\sqrt{\epsilon_1})`$, because $`R`$ is asymmetric. The stated bound does hold if one also uses that $`h_1`$ and $`h_2`$ both have total mass 1. Either version suffices.
- *Page 796.* The final triangle inequality uses $`3\epsilon_2`$ for $`\|h_1-h_3\|_1`$, but the bound proved on page 795 is $`6\epsilon_2`$. Only the constant changes.
- *Page 766.* The inequality $`\rho(G)\le CC(G)`$ seems to need $`\rho`$ to be the logarithm of the exact cover number. I did not check the definition in [42].
- *Page 800.* After Theorem 7.1, the two replacements written for $`w`$ should be for the answer-size term.

**Not verified**

- The cited facts (Lemmas 3.1, 3.2 and 3.4), the cited lower bound [27], the claim that $`\log s`$ can be replaced by $`CC(G)`$ or $`\rho(G)`$, and Section 7 were not checked.
