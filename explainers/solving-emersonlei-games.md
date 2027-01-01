<!-- {"key": "upload-437b5a029f6e", "title": "Solving Emerson–Lei Games", "authors": "Antonio Di Stasio, Daniel Hausmann, Moshe Y. Vardi", "summary": "The paper reduces solving a game with an Emerson–Lei winning condition (any positive Boolean combination of \"visit P infinitely often\" and \"visit P finitely often\") to solving simpler games on the same states. The main idea is that any winning strategy must contain a point after which one fixed \"finitely often\" set is never visited again, so that set can be declared unsafe and the state at that point can be declared a target.", "paper_url": "", "date": "2027-01-01", "model": "claude-opus-5-6"} -->
# Solving Emerson–Lei Games

Antonio Di Stasio, Daniel Hausmann, Moshe Y. Vardi

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Two players move a token on a finite arena $`A=\langle V,v_0,\Sigma^0,\Sigma^1,\delta\rangle`$. At state $`w`$, Player 0 picks $`\sigma^0\in\Sigma^0`$, Player 1 answers with $`\sigma^1\in\Sigma^1`$, and the token moves to $`\delta(w,\sigma^0,\sigma^1)`$. The result is an infinite play.

An **Emerson–Lei (EL) condition** $`\phi`$ is a positive Boolean combination of two kinds of atoms. The Büchi goal $`\infty P`$ says that $`P\subseteq V`$ is visited infinitely often. The co-Büchi goal $`\overline{\infty}P`$ says that $`P`$ is visited only finitely often. Parity, Rabin, Streett and Muller conditions can all be written this way. EL conditions are **prefix-independent**: changing a finite prefix of a play does not change whether $`\phi`$ holds.

A **reachability-EL game** has winning condition $`\langle U,F,\emptyset,\phi\rangle`$. Player 0 wins a play if it reaches $`F`$ or satisfies $`\phi`$, and it loses on entering the unsafe set $`U`$. (The empty slot is for an extra Büchi set, used later.) I use the convention that the first visit to $`F`$ or $`U`$ settles the play.

The condition is **strict** if $`\phi=\bigvee_j(\phi'_j\wedge C_j)`$, where every $`C_j`$ is a nonempty disjunction of co-Büchi goals. So $`\phi`$ cannot hold unless some set from the $`C_j`$'s is visited only finitely often. Write $`CB(\phi)=\{\overline{\infty}P_1,\dots,\overline{\infty}P_k\}`$ for the goals occurring in the $`C_j`$'s.

Let $`Win^r(G)`$ be the set of states from which Player 0 can force a visit to $`F`$ while avoiding $`U`$. The game is **trivial** if $`v_0\in Win^r(G)`$. Finally, $`\phi-Q`$ is $`\phi`$ with every set $`P`$ replaced by $`P\setminus Q`$, where $`\infty\emptyset`$ is read as false and $`\overline{\infty}\emptyset`$ as true.

> **Theorem 3.1.** Let $`G`$ be a nontrivial strict reachability-EL game with condition $`\langle U,F,\emptyset,\phi\rangle`$, with $`CB(\phi)=\{\overline{\infty}P_1,\dots,\overline{\infty}P_k\}`$ and $`Win^r(G)\subseteq F`$. Player 0 wins $`G`$ if and only if there are a state $`v`$ and an index $`i`$ such that
> (1) Player 0 wins from $`v`$ the game $`G'`$ with condition $`\langle U\cup P_i,\;F\setminus P_i,\;\emptyset,\;\phi-P_i\rangle`$, and
> (2) Player 0 wins the game $`G''`$ with condition $`\langle U,\;F\cup\{v\},\;\emptyset,\;\phi-\{v\}\rangle`$.

In $`G'`$ the set $`P_i`$ has been declared unsafe, and in $`G''`$ the state $`v`$ has been declared a target. Both games live on the original states.

The standard way to solve EL games is to convert them to parity games by adding memory to the arena. That can destroy a compact symbolic representation of the arena. A recursion that only changes $`U`$, $`F`$ and $`\phi`$ avoids this (page 2).

## The obvious approach and the idea that replaces it

If Player 0 wins a strict game without reaching $`F`$, some $`P_i`$ is eventually avoided. The obvious approach is to guess $`i`$, declare $`P_i`$ unsafe, and solve the smaller game. This fails for two reasons. Different plays of the same strategy may avoid different sets, and Player 1 may control when the last visit to $`P_i`$ happens, so $`P_i`$ cannot be declared unsafe from the start.

The idea is this. Look at the tree of all plays consistent with a winning strategy. If every infinite subtree still contained visits to every $`P_i`$, we could walk down the tree visiting $`P_1,\dots,P_k`$ cyclically forever. That play would violate every $`C_j`$, so it would be losing. Hence some infinite subtree avoids some $`P_i`$ entirely. Its root $`v`$ wins even with $`P_i`$ unsafe, so $`v`$ is as good as a target. Add it to $`F`$ and repeat.

**A small example.** Take states $`a_0,a_1,a_2,p_1,p_2`$, with $`\phi=\overline{\infty}P`$ for $`P=\{p_1,p_2\}`$, and $`F=U=\emptyset`$.

- $`a_0`$ loops forever.
- At $`a_j`$, for $`j=1,2`$, Player 1 either stays or moves to $`p_j`$.
- $`p_j`$ always moves to $`a_{j-1}`$, and $`v_0`$ moves to $`a_2`$.

Every play visits $`P`$ at most twice, so Player 0 wins. But from $`a_2`$ or $`a_1`$, Player 1 can enter $`P`$, so declaring $`P`$ unsafe at the start loses. Only $`a_0`$ wins with $`P`$ unsafe.

Make $`a_0`$ a target. Then $`p_1`$ can force a visit to it, so $`p_1`$ becomes a target too. Now only $`p_2`$ remains dangerous, and $`a_1`$ wins with $`p_2`$ unsafe: either the play stays at $`a_1`$ forever or it hits the target $`p_1`$. Next $`p_2`$ becomes a target, and then $`a_2`$ and $`v_0`$ are winning. The winning region is built from the inside out.

## Step 1: preparing the strict game

This step arranges that states outside $`F`$ cannot simply force a visit to $`F`$.

Compute $`Win^r(G)`$, add it to $`F`$, and replace $`\phi`$ by $`\phi-F`$ (page 8). Nothing changes for the players, since a play entering $`Win^r(G)`$ can be steered to $`F`$, and a play that never visits $`F`$ satisfies $`\phi`$ exactly when it satisfies $`\phi-F`$. Afterwards $`Win^r(G)\subseteq F`$ and $`P_i\cap F=\emptyset`$ for all $`i`$. Both facts are used below.

A strategy is a function $`s:(\Sigma^1)^*\to\Sigma^0`$, from Player 1's past moves to Player 0's next move. Its **game tree** $`g_s`$ labels each finite sequence of Player 1 moves with the state reached. We prune the tree below every node labelled in $`F`$, because the play is already won there. In the pruned tree of a winning strategy:

- the leaves are exactly the nodes labelled in $`F`$, because $`\delta`$ is total;
- no label is in $`U`$;
- every infinite branch avoids $`F`$ and therefore satisfies $`\phi`$;
- the subtree at any node is again a pruned winning tree from that node's label, by prefix-independence.

## Step 2: the Set-Avoidance Lemma

This is the core of the proof. It finds the state $`v`$ and the index $`i`$.

> **Lemma 3.3.** Let $`G`$ be prepared as in Step 1, and let $`s`$ be a winning strategy for Player 0 from some $`v\notin F`$, with pruned tree $`g_s`$. Then $`g_s`$ is infinite, and for some $`i`$ it has an infinite subtree in which no label belongs to $`P_i`$.

*Proof.* We first record a fact used twice.

**Fact.** If a node's label is not in $`F`$, the subtree at that node is infinite. Suppose it were finite. Then every branch would end at a leaf labelled in $`F`$, without meeting $`U`$. So Player 0 could force a visit to $`F`$ from that label, which would put the label in $`Win^r(G)\subseteq F`$, a contradiction. This is where the hypothesis $`Win^r(G)\subseteq F`$ is used.

Since $`v\notin F`$, the whole tree is infinite.

Now suppose, for contradiction, that every infinite subtree contains a label from every $`P_i`$. We build an infinite branch, keeping the invariant that the subtree at the current node is infinite. Start at the root. At each stage, with the index $`i`$ cycling through $`1,\dots,k`$, do the following.

1. Move to a child whose subtree is infinite. One exists because the current subtree is infinite and each node has only $`|\Sigma^1|`$ children.
2. By assumption, the subtree at that child contains a node labelled in $`P_i`$. Move to it. Its label is not in $`F`$, because $`P_i\cap F=\emptyset`$, so by the Fact its subtree is infinite and the invariant holds.

The branch obtained visits every $`P_i`$ infinitely often, so every goal $`\overline{\infty}P_i`$ fails on it. Each $`C_j`$ is a disjunction of such goals, so every $`C_j`$ fails, and therefore $`\phi`$ fails. This is where strictness is used. But the branch is infinite in the pruned tree of a winning strategy, so it must satisfy $`\phi`$. This is a contradiction. ∎

The root of the subtree we found is not in $`F`$, since nodes labelled in $`F`$ are leaves. The theorem's statement does not mention this, but it is what makes the later iteration progress.

## Step 3: declaring the avoided set unsafe

This step turns "the strategy happens to avoid $`P_i`$" into a win in a simpler game.

> **Lemma 3.4.** If Player 0 has a winning strategy from $`v`$ whose pruned tree has no label in $`P_i`$, then Player 0 wins from $`v`$ the game with condition $`\langle U\cup P_i,F\setminus P_i,\emptyset,\phi-P_i\rangle`$.

*Proof.* Use the same strategy. Until $`F`$ is reached, its plays never enter $`U\cup P_i`$, and a visit to $`F`$ is a visit to $`F\setminus P_i`$, since the label is not in $`P_i`$. An infinite branch never visits $`P_i`$, so it visits $`P`$ infinitely often exactly when it visits $`P\setminus P_i`$ infinitely often. Hence $`\phi`$ and $`\phi-P_i`$ agree on it. ∎

In $`\phi-P_i`$ the goal $`\overline{\infty}P_i`$ has become $`\overline{\infty}\emptyset`$, which is true. One set has disappeared from the condition.

## Step 4: proof of Theorem 3.1

**If Player 0 wins $`G`$, then (1) and (2) hold.** The game is nontrivial, so $`v_0\notin Win^r(G)`$. We may take $`v_0\notin F`$, since otherwise the game would be trivial. Take a winning strategy $`s`$ from $`v_0`$. Lemma 3.3 gives an index $`i`$ and an infinite subtree avoiding $`P_i`$. Let $`v`$ be the label of its root. The subtree is a winning tree from $`v`$, so Lemma 3.4 gives (1).

For (2), use $`s`$ itself in $`G''`$. A play that reaches $`F\cup\{v\}`$ wins. A play that never does satisfies $`\phi`$ without visiting $`v`$, so it satisfies $`\phi-\{v\}`$.

**If (1) and (2) hold, then Player 0 wins $`G`$.** Play the winning strategy for $`G''`$ until the play visits $`F\cup\{v\}`$, if it ever does.

- If it reaches $`F`$, Player 0 has won $`G`$.
- If it never reaches $`F\cup\{v\}`$, it satisfies $`\phi-\{v\}`$ and never visits $`v`$, so it satisfies $`\phi`$.
- If it reaches $`v`$, switch to the winning strategy for $`G'`$ from $`v`$. From then on the play either reaches $`F\setminus P_i\subseteq F`$, or avoids $`P_i`$ forever and satisfies $`\phi-P_i`$. In the second case the suffix satisfies $`\phi`$, and by prefix-independence so does the whole play.

Unsafe states of $`G`$ are avoided throughout, because both strategies avoid $`U`$. ∎

The second direction uses neither strictness nor $`Win^r(G)\subseteq F`$. Those hypotheses serve only to guarantee that a suitable $`v`$ exists.

## Step 5: from the theorem to a recursion

Trying every pair $`(v,i)`$ is unnecessary.

> **Corollary 3.1.1.** Let $`G_i`$ be $`G`$ with $`P_i`$ declared unsafe, and let $`W`$ be the union over $`i`$ of the winning regions of the games $`G_i`$. If $`G`$ is not trivial, Player 0 wins $`G`$ if and only if $`W\neq\emptyset`$ and Player 0 wins $`G_W`$, the game $`G`$ with all states of $`W`$ declared targets.

The argument is that of Theorem 3.1. If Player 0 wins $`G`$, the state $`v`$ found there lies in $`W`$, and the same strategy wins $`G_W`$. Conversely, play the $`G_W`$ strategy, and on reaching some $`w\in W`$ switch to a winning strategy for a $`G_i`$ whose winning region contains $`w`$.

This suggests a loop: compute $`W`$, add it to $`F`$, close $`F`$ under forced reachability, and repeat.

**Why the loop is correct when it stops.** Suppose $`F`$ is closed under forced reachability, the condition is still strict, and $`W\subseteq F`$. Then Player 0 wins from no state outside $`F`$. If it won from $`v\notin F`$, Lemma 3.3 and Lemma 3.4 would give a state outside $`F`$ that lies in $`W`$.

**Why the recursion terminates.** The paper says that all the games $`G_i`$, and also $`G_W`$, have smaller co-Büchi index than $`k`$ (page 10). For $`G_W`$ this is false. In the example, $`W=\{a_0\}`$, so $`P\setminus W=P`$ and the index stays 1. What shrinks for $`G_W`$ is the set of states outside $`F`$.

There is also a problem with $`G_i`$. Its condition need not be strict, because $`\overline{\infty}P_i`$ became true, and making it strict again (Step 6) can raise the index.

The following measure repairs both. Let $`m`$ be the number of distinct nonempty sets occurring in atoms of $`\phi`$, Büchi or co-Büchi.

- Passing to $`G_i`$ lowers $`m`$, because $`P_i`$ becomes empty and no new sets appear beyond the images $`P\setminus P_i`$.
- Passing to $`G_W`$ does not raise $`m`$, and it enlarges $`F`$ whenever $`W\not\subseteq F`$.
- If enlarging $`F`$ empties some set, strictness may be lost, but $`m`$ has dropped, so we restart with the general procedure.
- Making a condition strict only reuses sets that already occur, so it does not raise $`m`$.

So the pair $`(m,|V\setminus F|)`$ decreases lexicographically at each pass to $`G_i`$, and at each pass to $`G_W`$ with $`W\not\subseteq F`$. Making a condition strict may leave the pair unchanged, but the result stays strict until some set becomes empty. So this step is not repeated before $`m`$ has dropped, and the recursion terminates. When $`m=0`$, $`\phi`$ is a constant and the game is a plain reachability game (for false) or the game of avoiding $`U`$ until $`F`$ is reached, if ever (for true).

## Step 6: from arbitrary EL conditions to strict ones

Theorem 3.1 handles only strict conditions. This step explains why that is enough.

**Splitting the condition (Section 3.1).** Let $`\overline{\infty}P_1,\dots,\overline{\infty}P_k`$ now be all co-Büchi goals in $`\phi`$. Either all of them fail or at least one holds.

- If all fail, $`\phi`$ is equivalent to $`\infty(\phi)`$, which is $`\phi`$ with these goals set to false, conjoined with $`\bigwedge_i\infty P_i`$. It contains only Büchi goals, say $`\infty Q_1,\dots,\infty Q_l`$.
- If at least one holds, $`\phi`$ is equivalent to $`\phi\wedge\bigvee_i\overline{\infty}P_i`$, which is strict.

Split $`\infty(\phi)`$ again. Either all $`\infty Q_i`$ hold, or some $`\overline{\infty}Q_i`$ does. Provided $`\infty(\phi)`$ is not equivalent to false, it holds whenever all its atoms do, because it is a positive formula. So

```math
\phi\;\equiv\;\bigwedge_{i=1}^{l}\infty Q_i\;\vee\;\Big(\infty(\phi)\wedge\bigvee_{i=1}^{l}\overline{\infty}Q_i\Big)\;\vee\;\Big(\phi\wedge\bigvee_{i=1}^{k}\overline{\infty}P_i\Big).
```

If $`\infty(\phi)`$ is equivalent to false, the first two parts must be dropped. The paper omits this case. It matters: for $`\phi=\overline{\infty}P`$, the displayed formula would be a tautology.

The first part is a **generalized Büchi** goal (visit each of several sets infinitely often), and the rest is strict. So every reachability-EL game is a game whose objective is "reach $`F`$, or visit each of $`B_0,\dots,B_{k-1}`$ infinitely often, or satisfy a strict $`\phi`$". Here $`k`$ is reused, as in the paper, for the number of Büchi sets.

**Removing the generalized Büchi part (Lemmas 3.1 and 3.2).** Lemma 3.1 treats a single Büchi set and is proved in the paper, using determinacy and a rank argument. Lemma 3.2 treats several sets, but its proof reads "Proof needed here", and its formula needs correcting. Here is a corrected version with an argument of my own, which also covers Lemma 3.1 as the case $`k=1`$.

Indices are modulo $`k`$. Start with $`B_i^0=B_i`$. Let $`B_i^{j+1}`$ be the set of $`v\in B_i^j`$ from which Player 0, *after making at least one move*, can force a visit to $`F\cup B_{i+1}^j`$ or satisfaction of $`\phi`$. Let $`B_i^\infty`$ be the limits.

> **Lemma 3.2 (corrected).** Player 0 wins the generalized EL game from $`v`$ if and only if it wins from $`v`$ the reachability-EL game with condition $`\langle U,F\cup B_0^\infty,\emptyset,\phi\rangle`$.

*If.* Play the strategy for target $`F\cup B_0^\infty`$. On reaching $`B_0^\infty`$, switch to one for $`F\cup B_1^\infty`$, then $`F\cup B_2^\infty`$, and so on cyclically. If there are infinitely many switches, every $`B_i`$ is visited infinitely often. Otherwise, after the last switch the play reaches $`F`$ or its suffix satisfies $`\phi`$, and prefix-independence finishes the case.

*Only if.* Let $`X`$ be Player 0's winning region in the generalized game. We show $`B_i\cap X\subseteq B_i^j`$ by induction on $`j`$. The case $`j=0`$ is clear. For the step, take $`v\in B_i\cap X`$ and a winning strategy from $`v`$. Each of its plays reaches $`F`$, satisfies $`\phi`$, or visits $`B_{i+1}`$ infinitely often, hence also after the first move. As long as $`F`$ has not been reached, all states visited are in $`X`$. So the strategy forces $`F\cup(B_{i+1}\cap X)`$ or $`\phi`$ after at least one move. By induction $`B_{i+1}\cap X\subseteq B_{i+1}^j`$, so $`v\in B_i^{j+1}`$. Hence $`B_0\cap X\subseteq B_0^\infty`$, and the same reasoning from any $`v\in X`$ shows that Player 0 wins with target $`F\cup B_0^\infty`$. ∎

Each round solves reachability-EL games with the same strict $`\phi`$, which is what Steps 1 to 5 handle.

## What is cited and what is summarized

I gave Theorem 3.1 and its lemmas in full. I replaced the paper's rank-based proof of Lemma 3.1 by the argument above. I did not present Section 2 on Büchi and generalized Büchi games, or the pseudocode of Section 4, except for the comments below. The complexity facts for parity, Rabin, Streett and EL games in the introduction are cited from other work. The paper states no running-time theorem for its own algorithm.

## Notes for careful readers

**Arguments supplied here**

- **Lemma 3.3, proof (pages 8–9).** The paper repeatedly finds a node labelled in the next $`P_i`$, but does not ensure that the node is strictly deeper. If a state lies in several $`P_i`$, the construction could stay at one node. Moving first to a child with an infinite subtree fixes this.
- **Lemma 3.2 (page 7).** The paper gives no proof. The one in Step 6 is mine, for the corrected statement.
- **Termination (pages 8 and 10).** The measure $`(m,|V\setminus F|)`$ is mine.

**Apparent errors, with fixes**

- **Section 3.1, three-part disjunction (page 7).** It fails when $`\infty(\phi)`$ is equivalent to false. For a Rabin condition $`\bigvee_i(\infty Q_i\wedge\overline{\infty}P_i)`$, setting the co-Büchi goals to false makes the formula false. Parts 1 and 2 should then be dropped.
- **Lemma 3.2, definition of $`Win^{GEL}`$ (page 7).** It is given as $`Win^r(A,U,B_0^\infty)`$, which misses plays won through $`F`$ or $`\phi`$ without visiting $`B_0^\infty`$. It should be the winning region of the reachability-EL game with target $`F\cup B_0^\infty`$ and condition $`\phi`$. Similarly, the formula for reachability-generalized-Büchi games on page 5 should use $`F\cup B_0^\infty`$.
- **"Another visit" in Section 2 and Lemma 3.2 (pages 3–5 and 7).** Since $`Win^r(A,B)`$ contains $`B`$, the iteration $`B_{i+1}=B_i\cap Win^r(A,B_i\cup F)`$ never removes anything. Take $`v_0\to b\to c`$ with $`c`$ looping, $`B=\{b\}`$ and $`F=\emptyset`$. Then $`B_\infty=\{b\}`$ and $`v_0\in Win^r(A,B_\infty)`$, yet Player 0 loses, so Lemma 2.1 fails as stated. Requiring at least one move, for example with $`B_i\cap Force_0(Win^r(A,B_i\cup F))`$, repairs it. The generalized versions can have the same problem when some state lies in all of the sets $`B_i`$, which includes the case $`k=1`$ with $`B_0\neq\emptyset`$. Lemma 3.1 avoids it through the device $`A[v_0\mapsto v]`$, although its proof's "Equivalently" sentence blurs the distinction.
- **Index claims (pages 8–10).** $`G_W`$ need not have smaller index, as the example shows. $`G_i`$ need not be strict, and making it strict can raise the index: $`(\infty Q_1\vee\infty Q_2)\wedge\overline{\infty}P`$ has index 1, but after removing $`P`$ and splitting as in Section 3.1, the goals $`\overline{\infty}Q_1`$ and $`\overline{\infty}Q_2`$ appear. The same example shows a problem with the paper's base case. Page 8 says that a game of index 0 is a reachability-generalized-Büchi game, but removing $`P`$ here leaves a disjunction of two Büchi goals, which has no co-Büchi goals and is not in general a generalized Büchi condition. This is why Step 5 uses $`m=0`$ as the base case instead.
- **Corollary 3.1.1 (page 10).** The test $`W\neq\emptyset`$ is correct, but it is automatic when $`F\neq\emptyset`$ and $`k\geq1`$, since $`F\subseteq W`$. The useful test for progress is $`W\not\subseteq F`$.
- **Algorithm 2, line 19 (page 11).** When the loop has stabilized, $`F`$ is closed under forced reachability and $`\phi`$ is still strict with co-Büchi atoms, this line calls Algorithm 1, which appears to lead back to the same game through Algorithms 4 and 3 without progress. Returning $`F`$ in that situation would be correct by Step 5.

**Unclear or unfinished**

- **Meaning of $`U`$ after $`F`$ is reached (pages 5–6).** The winning condition says "$`U`$ is avoided", which read literally applies even after $`F`$ is reached. The reachability computation and the pruning of trees treat reaching $`F`$ as final. I used the latter reading.
- **Section 4 (pages 10–12).** ELBuchiWin and ResetProduct are not defined, and Algorithm 1 refers to a "Lemma 4.2" that does not appear. I could not verify the pseudocode. Algorithm 4 also works on a product with $`2^{Atoms}`$, which sits uneasily with the introduction's statement that the method operates directly on the original arena.
- **Introduction (page 2).** The list of contributions is empty.

**Small slips**

- In the proof of Lemma 3.3, $`g_s(w)=v_1`$ should be $`g_s(x_1)=v_1`$, "$`v_2\in P_1`$" should be $`v_2\in P_2`$, and $`P_n`$ should be $`P_k`$.
- The "Set-Reduction Lemma" on page 9 is the Set-Avoidance Lemma.
- In Lemma 3.4, the final condition should be called $`\alpha'`$.
- On page 7, the Büchi sets are indexed $`1,\dots,k`$ in one place and $`0,\dots,k-1`$ elsewhere.
