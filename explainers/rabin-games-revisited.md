<!-- {"key": "arxiv-2610.15495", "title": "Rabin Games Revisited", "authors": "Antonio Di Stasio, Moshe Y. Vardi", "summary": "The paper turns Rabin's 1972 proof into an explicit recursive solver for Rabin games, gives a variant that eliminates one Rabin pair at a time, and shows that memoization bounds both by $`2^{O(n)}\\cdot \\mathrm{poly}(n,M,k)`$ time. The main idea is that any winning strategy contains a position from which some right-hand side $`R_j`$ is never visited again, so new winning states can always be found by solving a game in which $`R_j`$ is simply forbidden.", "paper_url": "https://arxiv.org/abs/2610.15495", "date": "2026-12-24", "model": "claude-opus-5-6"} -->
# Rabin Games Revisited

Antonio Di Stasio, Moshe Y. Vardi

*An AI-written explainer of [the paper](https://arxiv.org/abs/2610.15495). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Two players move a token through a finite set $`V`$ of $`n`$ states. At state $`v`$, Player 0 picks an action $`\sigma_0`$, then Player 1, having seen it, picks $`\sigma_1`$, and the token moves to $`\delta(v,\sigma_0,\sigma_1)`$. A **Rabin condition** is a list $`\rho`$ of pairs $`(L_1,R_1),\dots,(L_k,R_k)`$ of sets of states. Player 0 wins an infinite play if, for some $`i`$, the play visits $`L_i`$ infinitely often and $`R_i`$ only finitely often. The task is to compute the states from which Player 0 can force a win.

These games matter because synthesizing a system from a temporal-logic specification reduces to solving one. The number of pairs $`k`$ is the **Rabin index**. The states in $`R=\bigcup_i R_i`$ are the **Rabin states**, and $`r=|R|`$ is the **Rabin number**.

The paper gives two recursive algorithms. One eliminates a single Rabin state at a time (Section 4, following Rabin's 1972 proof). The other eliminates a whole set $`R_j`$ at a time (Section 5, new here). The claimed bound is as follows.

> **Theorem (Sections 4.4 and 5, complexity analyses).** With memoization, both algorithms solve Rabin games in time $`2^{O(n)}\cdot \mathrm{poly}(n,M,k)`$, where $`M`$ is the size of the game representation.

There is no factorial in $`k`$ or $`n`$, unlike in most earlier direct algorithms. The dependence on $`n`$ is exponential.

The core of the paper is the correctness of the reduction to smaller games. Below I prove it for both algorithms at once. The pseudocode as printed needs some repairs. I use a repaired form in the text and list the repairs at the end.

## The generalized game

The recursion needs a richer winning condition. An **extended Rabin game** has a condition $`\langle U,F,B,\rho\rangle`$, with unsafe states $`U`$, target states $`F`$, Büchi states $`B`$ and a Rabin condition $`\rho`$. I read it this way: Player 0 wins a play if

- it visits $`F`$ before any visit to $`U`$, or
- it never visits $`U`$, and it either visits $`B`$ infinitely often or satisfies $`\rho`$.

So reaching $`F`$ ends the game in Player 0's favour. When $`B=\emptyset`$ this is a **reachability-Rabin game**.

I write $`\mathrm{Win}(G)`$ for the set of states from which Player 0 wins $`G`$, where the starting state itself counts as visited. Two simpler objects are also needed. $`\mathrm{Force}_0(X,U)`$ is the set of states outside $`U`$ from which Player 0 has an action that puts the next state in $`X\setminus U`$ whatever Player 1 does. $`\mathrm{Win}^r(A,U,F)`$ is the set of states from which Player 0 can force a visit to $`F`$ while avoiding $`U`$. It is computed by starting with $`F`$ and repeatedly adding $`\mathrm{Force}_0`$ of the current set (page 105).

For a set $`X`$, the condition $`\rho-X`$ replaces each pair $`(L,R)`$ by $`(L-X,R-X)`$.

Three simplifications can always be made, and I call a game **normalized** once they have been.

1. States of $`\mathrm{Win}^r(A,U,F)`$ are winning, so add them to $`F`$ and delete them from $`\rho`$ and $`B`$. Afterwards $`\mathrm{Win}^r(A,U,F)=F`$, and $`F`$ is disjoint from $`R`$ and $`B`$.
2. A pair $`(\emptyset,R)`$ can never be satisfied, so drop it.
3. A pair $`(L,\emptyset)`$ just says "visit $`L`$ infinitely often", so drop it and add $`L`$ to $`B`$.

After this, every remaining pair has both sides nonempty.

## Why the obvious approach fails

A natural attempt is to pick a pair $`(L_j,R_j)`$, declare $`R_j`$ unsafe, and ask whether Player 0 can visit $`L_j`$ infinitely often. This fails for two reasons. Player 0 may have to pass through $`R_j`$ a few times before avoiding it for good. And which pair gets satisfied may depend on what Player 1 does, so no single $`j`$ works from the start.

The way around this is to stop asking for a win from the initial state. Suppose Player 0 has a winning strategy, and look at the tree of all plays consistent with it. Either somewhere in this tree there is a position after which some $`R_j`$ never appears again, or $`R_1`$, $`R_2`$, …, $`R_k`$ can each be reached from every position. In the second case one can walk down the tree visiting $`R_1,R_2,\dots,R_k,R_1,\dots`$ forever, and that play satisfies no pair, which contradicts winning. So the first case holds: some state is winning even when $`R_j`$ is forbidden outright. That is a simpler game, because pair $`j`$ has lost its right-hand side. Solve it, declare the winning states found to be targets, and repeat. When no new state turns up, there are none left to find.

## A small example

Let the states be $`v_0,b,c,d`$ with moves $`v_0\to b`$, $`b\to d`$ and $`c\to c`$. At $`d`$, Player 0 chooses between $`b`$ and $`c`$. There is one pair, $`(\{c,d\},\{b\})`$.

Forbid $`b`$. From $`c`$ the play loops in $`c`$ and wins, and from $`d`$ Player 0 moves to $`c`$ and wins. From $`v_0`$ the play enters $`b`$ and loses. So this round finds $`\{c,d\}`$. Make these states targets. Now $`b`$ and $`v_0`$ can force a visit to a target, so Player 0 wins from every state. The play from $`v_0`$ does visit $`b`$, which is why forbidding $`b`$ from the start gave the wrong answer for $`v_0`$.

## The reduction

The two algorithms differ only in what they forbid. Let $`C_1,\dots,C_m`$ be either the singletons $`\{v\}`$ for $`v\in R`$ (Section 4) or the sets $`R_1,\dots,R_k`$ (Section 5). In a normalized game both families have the one property the proof needs:

> **Property (\*).** Each $`C_i`$ is a subset of $`R`$, and a play that visits every $`C_i`$ infinitely often does not satisfy $`\rho`$.

For $`C_j=R_j`$ this is immediate. For singletons, each $`R_j`$ is nonempty and so contains a state that is visited infinitely often. This is where the nonemptiness of the right-hand sides is used.

Let $`G`$ have condition $`\langle U,F,\emptyset,\rho\rangle`$. Let $`G_i`$ be $`G`$ with $`C_i`$ declared unsafe, so its condition is $`\langle U\cup C_i,F,\emptyset,\rho-C_i\rangle`$. Nothing need be removed from $`F`$, since $`F\cap R=\emptyset`$. Let $`W=\bigcup_i \mathrm{Win}(G_i)`$, and let $`G_W`$ have condition $`\langle U,F\cup W,\emptyset,\rho-W\rangle`$.

> **Reduction theorem (Corollaries 4.5 and 5.4, restated for winning regions).** Let $`G`$ be a normalized reachability-Rabin game with $`\rho`$ nonempty. Then (a) $`\mathrm{Win}(G)=\mathrm{Win}(G_W)`$, and (b) if $`W\subseteq F`$, then $`\mathrm{Win}(G)=F`$.

Part (a) says that adding $`W`$ to the targets is harmless. Part (b) says that when a round finds nothing new, the search is complete.

### Part (a): what we find is really winning

First, $`W\subseteq \mathrm{Win}(G)`$. Take a strategy that wins $`G_i`$ from $`v`$, and a play consistent with it. If the play reaches $`F`$ before $`U\cup C_i`$, it reaches $`F`$ before $`U`$ and wins $`G`$. Otherwise it avoids $`U\cup C_i`$ forever and satisfies some pair $`(L-C_i,R'-C_i)`$ of $`\rho-C_i`$. Since it never visits $`C_i`$, it also satisfies the original pair $`(L,R')`$. So it wins $`G`$.

Next, $`\mathrm{Win}(G)\subseteq \mathrm{Win}(G_W)`$, using the same strategy. A play that wins $`G`$ either meets $`F\cup W`$ before $`U`$, which wins $`G_W`$, or never meets $`W`$. In the latter case deleting $`W`$ from $`\rho`$ does not affect whether the play satisfies it.

Finally, $`\mathrm{Win}(G_W)\subseteq \mathrm{Win}(G)`$. Follow a winning strategy for $`G_W`$. If the play enters $`W`$, switch to a strategy that wins $`G`$ from that state. This is sound because satisfying $`\rho`$ depends only on what happens infinitely often, so the finite prefix does not matter. If the play never enters $`W`$, then it reaches $`F`$ or satisfies $`\rho-W`$, and in the second case it satisfies $`\rho`$.

### Part (b): if anything is left, we find something

This is the heart of the paper (Lemma 4.2, the State-Avoidance Lemma, and Lemma 5.1, the Set-Reduction Lemma).

Let $`s`$ be a winning strategy for Player 0 in $`G`$ from a state $`v\notin F`$. Its **pruned game tree** $`g_s`$ has a node for each finite sequence of Player 1 actions, labelled by the state reached. We cut the tree below every node labelled in $`F`$, because the game is over there. So the leaves are exactly the nodes labelled in $`F`$, and no label is in $`U`$.

> **Avoidance Lemma (Lemmas 4.2 and 5.1).** Some infinite subtree of $`g_s`$ contains no label from $`C_i`$, for some $`i`$.

*Proof.* We first record why the search can always continue downward. Let $`x`$ be a node whose label is not in $`F`$.

- Some child of $`x`$ also has a label outside $`F`$. Otherwise Player 0's action at $`x`$ forces the next state into $`F`$, so the label of $`x`$ lies in $`\mathrm{Win}^r(A,U,F)=F`$.
- Hence the subtree at $`x`$ is infinite, by repeating the previous point.

This is the only use of the assumption $`\mathrm{Win}^r(A,U,F)=F`$.

Now suppose the lemma fails, so every infinite subtree contains a label from every $`C_i`$. Start at the root, whose label $`v`$ is not in $`F`$. Move to a child whose label is not in $`F`$. Its subtree is infinite, so it contains a node labelled in $`C_1`$. Go there. That label is in $`R`$, hence not in $`F`$, so we can again step to a child outside $`F`$ and from there descend to a node labelled in $`C_2`$. Continue through $`C_3,\dots,C_m`$, then back to $`C_1`$, and so on forever.

Each round goes at least one level deeper, so this traces an infinite branch of $`g_s`$. The branch never meets $`F`$, because nodes labelled in $`F`$ are leaves. It visits every $`C_i`$ infinitely often, so by (\*) it does not satisfy $`\rho`$. It is therefore a losing play consistent with $`s`$, which contradicts the choice of $`s`$. $`\square`$

To finish part (b), suppose $`\mathrm{Win}(G)`$ contains some $`v\notin F`$. Take the infinite subtree given by the lemma, and let $`u`$ be the label of its root. The root is not a leaf, so $`u\notin F`$. From $`u`$, Player 0 can keep playing as $`s`$ does in that subtree. Every resulting play wins $`G`$ and never visits $`C_i`$, so it wins $`G_i`$ (this is Lemma 4.3 or Lemma 5.2). Hence $`u\in W\setminus F`$, and $`W\not\subseteq F`$. This is the contrapositive of (b), since $`F\subseteq\mathrm{Win}(G)`$ always holds. $`\square`$

The lemma gives a new winning state $`u`$, but not necessarily the state $`v`$ we started from. That is why the algorithm has to iterate.

## Removing the Büchi condition

Forbidding $`R_j`$ turns pair $`j`$ into $`(L_j-R_j,\emptyset)`$, which normalization moves into $`B`$. So the smaller games have a Büchi condition, while the reduction above assumed $`B=\emptyset`$. Lemma 4.1 closes this gap.

The idea is to treat a visit to $`B`$ as a win, provided that Player 0 can start again from there. Which states of $`B`$ allow this is found by repeated pruning. Let $`B_0=B`$, and for each $`i`$ let

```math
\alpha_i=\langle U,\;F\cup B_i,\;\emptyset,\;\rho\rangle,\qquad
B_{i+1}=B_i\cap \mathrm{Force}_0\bigl(\mathrm{Win}(A,\alpha_i),\,U\bigr).
```

So $`b`$ survives if Player 0 can make one move from $`b`$ and then be in a winning position for "reach $`F\cup B_i`$ or satisfy $`\rho`$". The one move matters. Without it, $`b`$ would count as reaching $`B_i`$ just by being there. The paper expresses the same thing by letting the non-recurrent initial state $`v_0`$ copy the moves of $`b`$, written $`A[v_0\mapsto b]`$. The sets decrease, so they stabilize at some $`B_\infty`$ after at most $`|B|`$ strict decreases. Let $`\alpha_\infty=\langle U,F\cup B_\infty,\emptyset,\rho\rangle`$.

> **Lemma 4.1.** Player 0 wins $`\langle U,F,B,\rho\rangle`$ from a state if and only if Player 0 wins $`\alpha_\infty`$ from it.

*If.* Player 0 follows a winning strategy for $`\alpha_\infty`$. Whenever the play reaches a state of $`B_\infty`$, Player 0 makes the forcing move back into $`\mathrm{Win}(A,\alpha_\infty)`$ and starts a new winning strategy from there. If this happens infinitely often, the play visits $`B_\infty\subseteq B`$ infinitely often. If it happens finitely often, the last strategy reaches $`F`$ or satisfies $`\rho`$. All of this avoids $`U`$.

*Only if.* Suppose Player 0 does not win $`\alpha_\infty`$ from the starting state. These games are determined, so Player 1 has a strategy that spoils $`\alpha_\infty`$. Player 1 follows it. The play can still visit states of $`B\setminus B_\infty`$, and we must show that this happens only finitely often. Give $`b\in B\setminus B_\infty`$ the rank $`k`$ for which $`b\in B_k\setminus B_{k+1}`$. When the play visits such a $`b`$, the definition of $`B_{k+1}`$ says that whatever Player 0 does, Player 1 can answer with a move to a state outside $`\mathrm{Win}(A,\alpha_k)`$. From there Player 1 switches to a strategy spoiling $`\alpha_k`$. Unless Player 0 loses by entering $`U`$, the play now avoids $`F\cup B_k`$, so the next visit to $`B`$, if there is one, has rank smaller than $`k`$. Ranks cannot decrease forever, so there are finitely many switches. After the last one, $`B`$ is not visited again, $`F`$ is never reached, and $`\rho`$ fails. So Player 1 wins. $`\square`$

With $`\rho`$ empty, this argument is exactly Lemma 3.1, which handles the base case of the recursion.

## Putting the recursion together

To solve $`\langle U,F,B,\rho\rangle`$:

1. Normalize.
2. If $`\rho`$ is empty, solve the reachability-Büchi game directly.
3. If $`B\ne\emptyset`$, use Lemma 4.1, which calls for the solution of several games $`\langle U,F\cup B_i,\emptyset,\rho\rangle`$.
4. If $`B=\emptyset`$, solve every $`G_i`$ and form $`W`$. If $`W\subseteq F`$, return $`F`$. Otherwise solve $`G_W`$ and return its answer.

Correctness of each step is what we have just proved. The paper's Algorithms 5 and 6 compute $`W`$ before treating $`B`$, rather than after. That order is also sound, because the argument for part (a) works unchanged when a Büchi condition is present.

**Termination.** Solving $`G_i`$ lowers the measure being eliminated: the Rabin number drops because $`C_i`$ is deleted from $`\rho`$, and in the pair-based version the index drops too. Solving $`G_W`$ need not lower either one, but it strictly enlarges $`F`$, because step 4 continues only when $`W\not\subseteq F`$. Step 3 either enlarges $`F`$ or, when $`B_i=\emptyset`$, leaves a normalized game with no Büchi part, which goes straight to step 4. No step increases $`r`$ or shrinks $`F`$. So the pair $`(r,|V\setminus F|)`$, ordered lexicographically, decreases, with at most one extra step in between.

The modified example shows why the $`F`$ component is needed. Change $`d`$ so that its only move is $`d\to b`$. Forbidding $`b`$ now finds only $`W=\{c\}`$. In $`G_W`$ the pair is $`(\{d\},\{b\})`$, so there is still one pair and one Rabin state. The next round finds $`\{c\}`$ again, which is already in $`F`$, and the algorithm stops with the correct answer $`\{c\}`$.

## The complexity bound

Unfolded as a tree, the recursion can be factorial in size, because the $`C_i`$ can be eliminated in many different orders. Many of these orders lead to the same subgame, so we store the answer to each subgame and count distinct subgames instead.

The arena never changes. The normalized Rabin condition is determined by the set $`X`$ of all states deleted so far: take the input pairs, delete $`X`$ from both sides, and drop any pair with an empty side. The order of deletion is irrelevant. So a normalized subgame is described by four subsets of $`V`$, namely $`U`$, $`F`$, $`B`$ and $`X`$, and there are at most $`(2^n)^4=2^{O(n)}`$ of them.

Each subgame makes polynomially many recursive calls: at most $`n+1`$ rounds of Lemma 4.1, or one call for each $`C_i`$ plus one for $`G_W`$. The rest of its work consists of reachability computations and set operations, polynomial in $`n`$, $`M`$ and $`k`$. The recursion terminates, so no subgame depends on itself and the stored answers are well defined. The total is $`2^{O(n)}\cdot\mathrm{poly}(n,M,k)`$. $`\square`$

The bound is the same for both algorithms. The advantage claimed for the pair-based version is practical: when $`k`$ is much smaller than $`r`$, each call branches less and fewer eliminations are needed. The paper gives no experiments and leaves the comparison to future work.

The paper cites, and does not prove, a lower bound from [2]: under the Exponential Time Hypothesis, no algorithm runs in time $`2^{o(k\log k)}n^{O(1)}`$. There is no conflict, because the bound here is exponential in $`n`$.

## Notes for careful readers

**Arguments supplied here**

- **Theorems 4.4 and 5.3, Corollaries 4.5 and 5.4.** The paper introduces the two theorems with "Combining the lemmas, we obtain" and states the corollaries without proof. The proof of part (a), and the derivation of (b) from the avoidance lemma, are written out here.
- **Lemmas 4.2 and 5.1, progress down the tree.** The paper repeatedly picks a node of the current subtree labelled by the next Rabin state (or by a state of the next $`R_j`$), without ensuring that this node is strictly deeper. It may be the same node, for instance when $`R`$ has one state, or when the sets $`R_j`$ share a state. Stepping first to a child outside $`F`$ repairs this.
- **Lemma 4.1.** The existence of Player 1's spoiling strategies uses determinacy of these games, which the paper does not mention at that point.
- **Section 5, counting subproblems.** The paper indexes subproblems by $`(U,F,\rho)`$, with $`\rho`$ determined by the deleted set. Normalization also moves pairs into a Büchi set, which that index does not record. Adding $`B`$ as a fourth set keeps the bound at $`2^{O(n)}`$.

**Apparent slips that affect correctness**

- **Algorithms 5 and 6, last line: possible non-termination.** There is no test for $`W\subseteq F`$. In the modified example above, with $`v_0\to b`$, $`b\to d`$, $`d\to b`$, $`c\to c`$ and the pair $`(\{c,d\},\{b\})`$, the second round calls itself with identical arguments. A fix is to return $`F`$ when $`W\subseteq F`$ and $`B_0=\emptyset`$.
- **Remarks after Corollaries 4.5 and 5.4.** The claim that $`G_W`$ has a smaller Rabin number or index is false in the same example. Termination needs the growth of $`F`$ as well. For the same reason, the statement on page 114 that a branch needs at most $`k`$ rounds does not count the $`G_W`$ rounds.
- **Corollaries 4.5 and 5.4, the condition $`W\neq\emptyset`$.** $`W`$ contains $`F`$ whenever $`F`$ is nonempty, so the informative condition is $`W\not\subseteq F`$. In Corollary 4.5, $`W\ne\emptyset`$ also appears as an assertion, and it fails when Player 0 wins from nowhere.
- **Theorem 5.3, condition (2).** The game $`G''`$ uses $`\rho-R_j`$, and it should use $`\rho-\{v\}`$, as in Theorem 4.4. As printed the equivalence fails. Take $`v_0\to a`$, $`a\to b`$, $`b\to a`$, $`c\to c`$, and the single pair $`(\{a,c\},\{b\})`$. With $`v=c`$ both conditions hold, but Player 0 loses from $`v_0`$. Corollary 5.4 and Algorithm 6 are not affected by this slip.
- **Algorithm 4, lines 8–9.** The set $`X`$ always contains $`F\cup B`$, because targets count as already reached. So $`B\cap X=B`$ and the loop never removes anything. Take $`v_0\to b\to d\to d`$, $`e\to d`$, $`f\to d`$, and the pairs $`(\{b\},\emptyset)`$ and $`(\{e\},\{f\})`$. Algorithm 5 then reports $`v_0`$ as winning, although $`b`$ is visited only once. Replacing line 9 by $`B\leftarrow B\cap \mathrm{Force}_0(X,U)`$ matches the definition in Section 4.2.
- **Algorithm 4, lines 4–5, and Remark 4.6.** The remark concedes that the early exit may return less than the full winning region. Recursive callers need the full region. Once line 9 is repaired, the early exit can make the loop discard good Büchi states. An example is $`v_0\to b\to c`$, with Player 1 choosing $`b`$ or $`e`$ at $`c`$, $`e\to e`$, $`g\to g`$, $`B=\{b\}`$, and the pair $`(\{e\},\{g\})`$. The exit is safe only at the top level.

**Hypotheses and definitions**

- **Lemma 4.2** needs every pair to have a nonempty right-hand side. With $`a\to b\to a`$ and the pairs $`(\{a\},\emptyset)`$ and $`(\{c\},\{b\})`$, Player 0 wins, but every infinite subtree contains the only Rabin state $`b`$. Section 4.1 makes this assumption by moving such pairs into $`B`$, whereas Section 4.3 takes $`B=\emptyset`$.
- **Section 4.1.** "While avoiding unsafe states" does not say whether $`U`$ must be avoided after $`F`$ is reached. The pruning in Section 4.3 requires that it need not be, and I used that reading.
- **Section 4.2.** $`\mathrm{Win}^{rR}`$ is defined by letting $`v_0`$ copy $`v`$, so that the start does not count as a visit. The inclusion $`\mathrm{Win}^r(G_r)\subseteq \mathrm{Win}^{rR}(G)`$ in Section 4.3 needs the start to count. I kept the two notions apart by using $`\mathrm{Force}_0`$.

**Smaller points**

- **Lemma 4.1, end of the "if" direction.** The winning strategy is the one that switches at $`B_\infty`$, not the original $`\sigma`$.
- **Corollary 4.5.** The union should run to $`n`$, the number of Rabin states, not to $`k`$.
- **Section 4, opening.** Memoryless winning strategies are claimed for whichever player wins. This holds for Player 0 but not for Player 1. If Player 1 repeatedly chooses $`x`$ or $`y`$ from a state $`c`$, with pairs $`(\{c\},\{x\})`$ and $`(\{c\},\{y\})`$, Player 1 must visit both forever and needs memory. The proof does not use the claim.
- **Page 111.** The citation [17] for absorbing the alphabet into the states appears to mean [19].
- **Page 114.** The new algorithms are called the first to be exponential in both $`n`$ and $`k`$. Table 1 lists the dynamic-programming algorithm of [11] with a bound that is already exponential in $`|V|`$ and linear in $`k`$, and page 103 reports it as described there as the first exponential-time method.

I did not check the cited results, or the paper's account of what is in Rabin's 1972 text.
