<!-- {"key": "arxiv-2612.37030", "title": "The Welfare-Stability Equilibrium: Escaping the Prisoner's Dilemma via Individual Subsidies", "authors": "Huaiguang Cai", "summary": "The paper defines a Welfare-Stability Equilibrium (WSE) as a profile where no single player's change of mixed strategy raises \"welfare minus the social cost of the subsidies needed to stabilize the profile\", and proves that an approximate WSE can be found in time polynomial in the input size and 1/ε for payoffs in [0,1]. The main idea is that a suitable subsidy rule gives all players one common bounded potential, and each player's part of maximizing it is a small linear program, so coordinate ascent works.", "paper_url": "https://arxiv.org/abs/2612.37030v1", "date": "2026-12-24", "model": "claude-opus-5-6"} -->
# The Welfare-Stability Equilibrium: Escaping the Prisoner's Dilemma via Individual Subsidies

Huaiguang Cai

*An AI-written explainer of [the paper](https://arxiv.org/abs/2612.37030v1). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Fix a finite game with players $`1,\dots,n`$, action sets $`A_i`$, and payoffs $`u_i`$. Players randomize independently, so a profile is a point $`x=(x_1,\dots,x_n)`$ in the product of simplices $`\mathcal X=\prod_i\Delta(A_i)`$. Four quantities matter:

- $`\mathrm{SW}(x)=\sum_i u_i(x)`$ is the expected social welfare.
- $`BR_i(x_{-i})=\max_{a_i}u_i(a_i,x_{-i})`$ is the most player $`i`$ could get against the others, and $`B(x)=\sum_i BR_i(x_{-i})`$.
- $`R(x)=B(x)-\mathrm{SW}(x)\ge 0`$ is the total amount players could gain by deviating unilaterally. It is zero exactly at Nash equilibria.
- $`\alpha\ge 1`$ is the social cost of raising one dollar of public money.

Suppose a coordinator pays players just enough to remove their incentives to deviate from $`x`$. This costs $`R(x)`$ in transfers. The transfers go back to the players, so the net social loss is $`(\alpha-1)R(x)`$. The resulting objective is (equation (3))

```math
F^0_\alpha(x)=\mathrm{SW}(x)-(\alpha-1)R(x)=\alpha\,\mathrm{SW}(x)-(\alpha-1)B(x).
```

The paper's actual objective $`F_\alpha`$ also charges for a small compliance bonus of scale $`\eta>0`$, where $`n\eta(\alpha-1)<1`$. It turns out to be an increasing affine function of $`F^0_\alpha`$, as shown below. A profile is an **$`\varepsilon`$-WSE** if no single player, by changing only its own mixed strategy, can raise $`F_\alpha`$ by more than $`\varepsilon`$. A WSE is the case $`\varepsilon=0`$ (Definition 1).

The paper proves many results. This explainer treats the following as the central one, together with the results it rests on.

> **Theorem 6 (convergence of BlockAscent), main case.** Let payoffs lie in $`[0,1]`$, let $`\alpha\ge1`$ be a fixed rational, and let $`\eta>0`$ be rational with $`n\eta(\alpha-1)<1`$. From any start, BlockAscent accepts at most $`\lfloor 2\alpha n/\varepsilon\rfloor`$ updates, solves $`O(n^2/\varepsilon)`$ linear programs, and returns an $`\varepsilon`$-WSE. From a rational start, a finite-precision version runs in time polynomial in the input size and $`1/\varepsilon`$.

> **Proposition 7 (welfare non-regression).** The output $`\hat x`$ satisfies $`\mathrm{SW}(\hat x)\ge \mathrm{SW}(x^{(0)})-(\alpha-1)R(x^{(0)})`$. In particular, starting from a Nash equilibrium, welfare does not decrease.

The contrast is with Nash equilibrium. By a cited result of Chen, Deng and Teng, finding an $`\varepsilon`$-Nash equilibrium of a two-player game is PPAD-complete when $`\varepsilon`$ is inverse-polynomial, so no polynomial-time algorithm is expected.

## A running example

In the Prisoner's Dilemma of the paper, mutual cooperation pays $`(-5,-5)`$, mutual defection $`(-9,-9)`$, and a lone defector gets $`0`$ while the cooperator gets $`-15`$. If the players cooperate with probabilities $`p_1,p_2`$, then (Section 4.3)

```math
F^0_\alpha(p_1,p_2)=-18+(9-6\alpha)(p_1+p_2)+2\alpha p_1p_2 .
```

At mutual cooperation this is $`-10\alpha`$: welfare is $`-10`$, and stabilizing it takes a subsidy of $`5`$ per player. At mutual defection it is $`-18`$, with no subsidy. So cooperation is worth buying when $`\alpha<1.8`$.

The word "equilibrium" is local, however. At mutual defection the derivative in either $`p_i`$ is $`9-6\alpha`$, so defection is a WSE as soon as $`\alpha\ge1.5`$. For $`1.5\le\alpha<1.8`$, an algorithm started there stays there, although cooperation is better. The theorem promises a local optimum and nothing more.

## The obvious approaches and where they break

**On the incentive side**, the natural rule is to pay each player exactly its deviation gain when it follows its assigned action. A compliant player $`i`$ then earns $`BR_i(x_{-i})`$ in total, whatever its own strategy $`x_i`$ is. It is only indifferent about complying, and it has no reason to prefer one $`x_i`$ over another. Nothing steers the players toward a good profile.

**On the computational side**, a stable profile is usually a simultaneous fixed point: everyone best-responds to everyone else. Letting players best-respond in turn can cycle, because one player's improvement can undo another's.

**The idea.** Add to each player's payment a small bonus proportional to the coordinator's own objective at $`x`$. The deviation-gain payment has already made the rest of player $`i`$'s payoff independent of $`x_i`$, so the bonus is the only part of its payoff that $`i`$ can influence. Every player is then climbing the same function. Turn-by-turn improvement cannot cycle, and since the function is bounded, only boundedly many sizeable improvements exist. What remains is to carry out one player's improvement step efficiently, and this works because the objective is concave and piecewise linear in each player's own strategy.

## Step 1: the subsidy rule creates a common potential

This step justifies calling the object an equilibrium. The algorithm itself needs only the function $`F_\alpha`$.

The coordinator announces a constant $`C_\alpha`$, chosen from payoff bounds in equation (4) so that $`F^0_\alpha(x)+C_\alpha\ge0`$ everywhere. A profile $`x`$ is selected, and each player privately draws $`r_i\sim x_i`$. If player $`i`$ plays $`a_i=r_i`$ it is paid (equation (5))

```math
BR_i(x_{-i})-u_i(r_i,x_{-i})+\eta\bigl(F^0_\alpha(x)+C_\alpha+1\bigr),
```

and otherwise it is paid nothing.

**Compliance is strictly optimal (Lemma 1).** Suppose the others follow their draws. The draws are independent, so $`r_i`$ tells player $`i`$ nothing new and the opponents still play $`x_{-i}`$. Complying gives $`u_i(r_i,x_{-i})`$ plus the payment, which totals $`BR_i(x_{-i})+\eta(F^0_\alpha(x)+C_\alpha+1)`$. Any other action forfeits the payment and gives at most $`BR_i(x_{-i})`$. The difference is at least $`\eta>0`$.

This makes compliance an equilibrium, but not the only one. The paper notes that in the Prisoner's Dilemma, joint defection survives as another equilibrium of the execution stage (page 5).

**Choosing strategies is a potential game (Theorem 3).** Anticipating compliance, player $`i`$ values the profile $`x`$ at

```math
U_i(x)=BR_i(x_{-i})+\eta\bigl(F^0_\alpha(x)+C_\alpha+1\bigr).
```

The first term does not involve $`x_i`$. So when $`i`$ alone changes its strategy, $`U_i`$ changes by exactly $`\eta`$ times the change in $`F^0_\alpha`$. This is the definition of an exact potential game with potential $`\eta F^0_\alpha`$.

**The bonus does not distort the objective.** The bonus is itself a subsidy and must be charged for, and it depends on $`F^0_\alpha`$, which looks circular. It resolves cleanly. The total expected subsidy is $`S(x)=R(x)+n\eta(F^0_\alpha(x)+C_\alpha+1)`$, so

```math
F_\alpha(x)=\mathrm{SW}(x)-(\alpha-1)S(x)=\sigma F^0_\alpha(x)-n\eta(\alpha-1)(C_\alpha+1),\qquad \sigma:=1-n\eta(\alpha-1).
```

This is equation (7); the symbol $`\sigma`$ is mine. The hypothesis $`n\eta(\alpha-1)<1`$ is used exactly here, to make $`\sigma>0`$. Hence $`F_\alpha`$ and $`F^0_\alpha`$ have the same maximizers, both overall and in each player's block, and the WSEs are exactly the pure Nash equilibria of the game with payoffs $`U_i`$. Also $`\sigma\le1`$, which is used later.

A WSE always exists (Proposition 2). $`F_\alpha`$ is continuous on a compact set, so it has a global maximizer, and no single player can improve on a global maximizer.

## Step 2: one player's problem is a small linear program

The algorithm must maximize $`F^0_\alpha(x_i,x_{-i})`$ over $`x_i`$ with everyone else fixed. This step shows that doing so is easy.

> **Lemma 5 (block concavity).** For fixed $`x_{-i}`$, the map $`x_i\mapsto F_\alpha(x_i,x_{-i})`$ is concave on $`\Delta(A_i)`$.

*Proof.* Look at $`F^0_\alpha=\alpha\,\mathrm{SW}-(\alpha-1)B`$ as a function of $`x_i`$ alone.

- Because players randomize independently, $`\mathrm{SW}`$ is linear in $`x_i`$.
- The term $`BR_i(x_{-i})`$ is constant, since it does not mention $`x_i`$.
- For $`j\ne i`$, $`BR_j`$ is a maximum over $`j`$'s actions $`a_j`$ of expected payoffs, each linear in $`x_i`$. A maximum of linear functions is convex.

So $`B`$ is convex in $`x_i`$. Since $`\alpha\ge1`$, subtracting $`(\alpha-1)B`$ from a linear function leaves a concave one. Multiplying by $`\sigma>0`$ and adding a constant preserves concavity. $`\square`$

This is where $`\alpha\ge1`$ enters. For $`\alpha<1`$ the sign flips and the objective becomes convex in each block (Appendix H.3).

To turn the maximization into a linear program, replace each $`BR_j`$ by a variable $`v_j`$ that is required to be at least each of the linear functions in the maximum. Let $`c_i(a_i)`$ be the expected welfare when $`i`$ plays $`a_i`$, and let $`d_{ij}(a_i,a_j)`$ be $`j`$'s expected payoff when $`i`$ plays $`a_i`$ and $`j`$ plays $`a_j`$, with the others following $`x`$. The program (14) is

```math
\begin{aligned}
\max_{x_i,\,v}\quad & \alpha\sum_{a_i}x_i(a_i)c_i(a_i)-(\alpha-1)\Bigl[BR_i(x_{-i})+\sum_{j\ne i}v_j\Bigr]\\
\text{s.t.}\quad & v_j\ge\sum_{a_i}x_i(a_i)d_{ij}(a_i,a_j)\quad\text{for all } j\ne i,\ a_j\in A_j,\\
& x_i\in\Delta(A_i).
\end{aligned}
```

For $`\alpha>1`$ the objective pushes each $`v_j`$ down until it equals $`BR_j`$. For $`\alpha=1`$ the $`v_j`$ do not affect the objective. Either way the optimal value is $`\max_{x_i}F^0_\alpha(x_i,x_{-i})`$. There are $`|A_i|+n-1`$ variables and $`\sum_{j\ne i}|A_j|+1`$ constraint rows (Lemma 12), so the size does not grow with the number of joint action profiles.

**Why a linear program and not just a check of pure actions.** In the $`3\times3`$ game of Section 7.2 with $`\alpha=2`$, suppose player 2 plays $`c`$ and player 1 mixes between $`a`$ and $`c`$, with probability $`p`$ on $`c`$. Welfare is $`25+p`$, and player 1's best-response value is $`15`$. Player 2's best-response value is $`\max\{14-12p,\,10+4p\}`$, from its actions $`a`$ and $`c`$. Therefore

```math
F^0_2=2(25+p)-15-\max\{14-12p,\,10+4p\}=
\begin{cases}21+14p & p\le\tfrac14,\\ 25-2p & p\ge\tfrac14.\end{cases}
```

The pure choices give $`21`$ and $`23`$, while $`p=\tfrac14`$ gives $`24.5`$. The maximum sits at the kink where player 2 becomes indifferent. By mixing, player 1 makes player 2 cheaper to stabilize. A pure-action check would miss this.

## Step 3: ascent stops after few updates

BlockAscent (Algorithm 1) scans the players in order. For each it solves the program and computes the gain in $`F_\alpha`$. If the gain exceeds $`\varepsilon`$, it makes the update and restarts the scan. It stops when a full scan finds no such gain.

**Correctness.** When it stops, every player's best possible gain is at most $`\varepsilon`$, because the linear program computes that best gain exactly. This is the definition of an $`\varepsilon`$-WSE.

**Counting updates.** Each accepted update raises $`F_\alpha`$ by more than $`\varepsilon`$, so it is enough to bound the range of $`F_\alpha`$. Let $`U_{\max}=\max|u_i(a)|`$. Then $`|\mathrm{SW}|\le nU_{\max}`$ and $`0\le R\le 2nU_{\max}`$, so

```math
-(2\alpha-1)nU_{\max}\le F^0_\alpha\le nU_{\max}.
```

The range of $`F^0_\alpha`$ has length at most $`2\alpha nU_{\max}`$. Since $`0<\sigma\le1`$, the same bound holds for $`F_\alpha`$. With payoffs in $`[0,1]`$ we have $`U_{\max}\le1`$, so at most $`\lfloor2\alpha n/\varepsilon\rfloor`$ updates are accepted.

**Counting programs.** With $`K`$ accepted updates there are at most $`K+1`$ scans of at most $`n`$ programs each. For fixed $`\alpha`$ this is $`O(n^2/\varepsilon)`$.

For general payoffs the count is proportional to $`U_{\max}`$, which can be exponential in the number of bits used to write the payoffs. The bound is then only pseudopolynomial, as the theorem says.

## Step 4: keeping the numbers short

The count above assumes exact arithmetic. Solving each program exactly could let the description of the current profile grow from one update to the next. Appendix C.2 prevents this by rounding every new block to one fixed grid, and the point to check is that the errors fit inside $`\varepsilon`$.

The modified algorithm, for payoffs in $`[0,1]`$, does the following at each step:

1. Solve the program to within $`\varepsilon/8`$ of its optimal value.
2. Round the resulting $`x_i`$ to a fixed rational grid on the simplex, with $`\ell_1`$ error at most $`\varepsilon/(16\alpha n)`$.
3. Compute the rounded candidate's gain in $`F_\alpha`$ exactly, and accept if it exceeds $`\varepsilon/2`$.

**How much rounding costs.** An expected payoff is linear in $`x_i`$ with coefficients in $`[0,1]`$, so moving $`x_i`$ by $`\ell_1`$ distance $`\delta`$ changes it by at most $`\delta`$. A maximum of such functions has the same property. Hence $`\alpha\,\mathrm{SW}`$ changes by at most $`\alpha n\delta`$ and $`(\alpha-1)B`$ by at most $`(\alpha-1)n\delta`$, so $`F^0_\alpha`$ changes by at most $`2\alpha n\delta`$. With $`\delta=\varepsilon/(16\alpha n)`$ this is at most $`\varepsilon/8`$, and passing to $`F_\alpha`$ only shrinks it.

**The two conclusions.** The rounded candidate is within $`\varepsilon/8+\varepsilon/8=\varepsilon/4`$ of the best possible gain. If no candidate gains more than $`\varepsilon/2`$, then no player's true gain exceeds $`\varepsilon/2+\varepsilon/4<\varepsilon`$, and the output is an $`\varepsilon`$-WSE. Each accepted update truly gains more than $`\varepsilon/2`$, since the test is exact, so there are at most $`\lfloor4\alpha n/\varepsilon\rfloor`$ of them. Every block is always either part of the input or a grid point, so bit lengths stay polynomial. $`\square`$

## Step 5: welfare does not fall from a Nash start

Every accepted update raises $`F_\alpha`$, hence also $`F^0_\alpha`$. Using $`R(\hat x)\ge0`$ and $`\alpha\ge1`$,

```math
\mathrm{SW}(\hat x)\;\ge\;\mathrm{SW}(\hat x)-(\alpha-1)R(\hat x)\;\ge\;\mathrm{SW}(x^{(0)})-(\alpha-1)R(x^{(0)}).
```

At a Nash equilibrium $`R(x^{(0)})=0`$, which gives Proposition 7. If the start is only a $`\delta`$-approximate Nash equilibrium, then $`R(x^{(0)})\le n\delta`$, and welfare can fall by at most $`(\alpha-1)n\delta`$.

## Why "local" cannot be dropped

One might hope to strengthen the theorem to a near-global maximum of $`F_\alpha`$. The paper shows this would solve Nash (Theorem 9(2), Appendix C.6), and the argument is short.

Take any two-player game $`G`$ and fix $`\alpha>1`$. Add a third player whose payoff is $`-(u_1+u_2)`$ and whose own action affects nothing. For a larger fixed $`n`$, pad with players who always receive zero. Now $`\mathrm{SW}\equiv0`$, and the added players can never gain by deviating. So

```math
F^0_\alpha(x)=-(\alpha-1)R(x),
```

where $`R(x)`$ is the total deviation gain of the two original players. Its maximum is $`0`$, attained exactly when they play a Nash equilibrium of $`G`$. A profile within $`\varepsilon`$ of the maximum of $`F_\alpha`$ has $`R(x)\le\varepsilon/(\sigma(\alpha-1))`$, so it is an approximate Nash equilibrium of $`G`$ with that error. When $`\sigma`$ is at least inverse-polynomial, near-global maximization to inverse-polynomial accuracy is therefore PPAD-hard, by the cited hardness of approximate Nash.

This does not conflict with Theorem 6, because coordinate ascent can stop at a profile that is far from Nash. The paper gives a three-player zero-sum game in which $`(0,\tfrac12,0)`$, listing each player's probability of its second action, is a WSE with $`R=\tfrac12`$ (Appendix C.6). No single player can lower the total deviation gain from there, yet the profile is not a Nash equilibrium. In zero-sum games with $`\alpha>1`$, every Nash equilibrium is a WSE but not conversely, so there a WSE asks for less. In general neither condition implies the other: in the Prisoner's Dilemma, mutual defection is a Nash equilibrium but not a WSE for $`\alpha<1.5`$, while mutual cooperation is a WSE but not a Nash equilibrium for $`\alpha\le2.25`$. What makes an $`\varepsilon`$-WSE tractable in Theorem 6 is that all updates raise one bounded function and each update is a small linear program.

## What the rest of the paper contains

These parts are summarized here, not proved.

- **Nash versus WSE (Proposition 4).** A Nash equilibrium is a WSE exactly when $`\alpha`$ is at least one plus the largest ratio of welfare gain to required subsidy over unilateral deviations.
- **Exact and pure versions.** Exact mixed WSE for explicit payoff tables is placed in CLS for two players, relying on a cited theorem of Hollender, Maystre and Nagarajan, and in FIXP for each fixed $`n\ge3`$ (Theorem 8). For succinctly described games, exact mixed WSE is CLS-hard (Appendix C.3), pure WSE is PLS-complete (Theorem 11), and global maximization is NP-hard (Theorem 10).
- **Case studies.** Section 7 treats the Braess network, the $`3\times3`$ game used above, and an electricity-demand game with continuous actions. In the last, $`F_\alpha`$ is strongly concave in all variables jointly, so the WSE is unique and globally optimal (Theorem 15).

## Notes for careful readers

**Arguments supplied here**

- **Termination (Theorem 6(a), pages 7 and 17).** The proof of part (a) says that strict increase rules out cycling. On a continuous strategy space that alone does not imply the algorithm stops. Termination follows from the count in part (b), which uses the threshold $`\varepsilon`$ and the boundedness of $`F_\alpha`$.
- **Rounding on the simplex (Appendix C.2, page 17).** The paper does not say how to round while keeping probabilities summing to one. One way is to round every coordinate down to a multiple of $`1/N`$ and then give the missing units of $`1/N`$ to distinct coordinates. Each coordinate moves by at most $`1/N`$, so the $`\ell_1`$ error is at most $`|A_i|/N`$, and $`N=\lceil16\alpha n|A_i|/\varepsilon\rceil`$ suffices.
- **Lipschitz constant (Appendix C.2, page 17).** The paper states the constant $`2\alpha n`$; the short derivation in Step 4 is added.
- **General payoffs in finite precision (Theorem 6(b)).** The rounding argument is written only for payoffs in $`[0,1]`$. Shifting each player's payoffs by a constant and scaling all payoffs by a common factor changes $`F^0_\alpha`$ by an increasing affine map, so the general case reduces to the normalized one with $`\varepsilon`$ divided by $`2U_{\max}`$.

**Points about how to read the statements**

- **The guarantee is measured in $`F_\alpha`$, not $`F^0_\alpha`$.** An $`\varepsilon`$-WSE for $`F_\alpha`$ is an $`(\varepsilon/\sigma)`$-WSE for $`F^0_\alpha`$, as the paper states after Definition 1. Theorem 6 allows any valid $`\eta`$, including values that make $`\sigma`$ tiny, and then the guarantee says little about $`F^0_\alpha`$. Taking $`\eta=1/(2n\alpha)`$, a choice the paper uses elsewhere, gives $`\sigma\ge\tfrac12`$ and removes the issue.
- **A Nash start must be supplied (Proposition 7).** The polynomial running time holds from any rational start, but the clean non-regression statement needs a Nash equilibrium as input, and computing one is itself hard in general. The version for $`\delta`$-approximate Nash starts is at the end of the proof on page 17.
- **What makes the local problem easy (Section 6, page 8).** The text credits block concavity with allowing sequential maximization. In the proof, the bound on the number of updates uses only that all updates raise one bounded function. Concavity is used to make each update a linear program.

**A constant that can be improved**

- For payoffs in $`[0,1]`$, $`\mathrm{SW}\ge0`$ and $`B\le n`$ give $`-(\alpha-1)n\le F^0_\alpha\le n`$. The range is then at most $`\alpha n`$, and the bound $`\lfloor2\alpha n/\varepsilon\rfloor`$ can be halved. The paper's bound is correct as stated.

**Not checked**

- The results listed as summarized, the experiments, and the cited theorems were not verified for this explainer. I found no error in the steps proved in full above, but this is not a verification of the paper.
