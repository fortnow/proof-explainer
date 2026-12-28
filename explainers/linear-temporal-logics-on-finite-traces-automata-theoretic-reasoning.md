<!-- {"key": "upload-c45c65758396", "title": "Linear Temporal Logics on Finite Traces: Automata-Theoretic Reasoning and Synthesis", "authors": "Giuseppe De Giacomo, Moshe Y. Vardi", "summary": "Deciding whether an agent has a strategy that forces an LTLf specification to hold against every environment is 2EXPTIME-complete. The upper bound turns the formula into a deterministic finite automaton and solves a reachability game on it; the lower bound makes the environment check an exponential-space alternating computation by challenging one cell at a time.", "paper_url": "", "date": "2026-12-28", "model": "claude-opus-5-6"} -->
# Linear Temporal Logics on Finite Traces: Automata-Theoretic Reasoning and Synthesis

Giuseppe De Giacomo, Moshe Y. Vardi

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

The paper develops the automata theory of two logics on finite traces, LTLf and LDLf, and proves many results along the way. This explainer follows the one that uses most of the machinery: the exact complexity of synthesis for LTLf.

**LTLf.** Fix a finite set $`\mathbb{P}`$ of propositions. A trace is a nonempty finite word $`\pi=\pi_1\cdots\pi_n`$ over the alphabet $`2^{\mathbb{P}}`$. LTLf has the syntax of ordinary linear temporal logic, read over such words. The point that matters is the last position. Strong next $`\bigcirc\varphi`$ says "there is a next position and $`\varphi`$ holds there", so it is false at position $`n`$. Weak next $`\bullet\varphi`$ says "if there is a next position, $`\varphi`$ holds there", so it is true at position $`n`$. The formula $`\mathit{Last}=\neg\bigcirc\mathit{true}`$ holds exactly at position $`n`$. The operators $`\Diamond`$ (eventually), $`\Box`$ (always) and $`\mathcal{U}`$ (until) range over positions up to $`n`$.

**Synthesis.** Split $`\mathbb{P}`$ into agent propositions $`\mathbb{A}`$ and environment propositions $`\mathbb{E}`$. In each round $`i`$ the agent picks $`a_i\subseteq\mathbb{A}`$, and then the environment, having seen it, picks $`e_i\subseteq\mathbb{E}`$. The agent also controls a signal $`\mathsf{done}`$. If $`\mathsf{done}`$ is first raised in round $`k+1`$, the trace that gets judged is the first $`k`$ rounds. The agent wins if $`\mathsf{done}`$ is eventually raised, $`k\geq 1`$, and the judged trace satisfies $`\varphi`$. The formula $`\varphi`$ is *realizable* if some agent strategy, a function of the environment's past moves, wins against every environment behavior (Section 6.1).

> **Theorem 13.** LTLf realizability is 2EXPTIME-complete, and a winning finite-state agent strategy, when one exists, can be constructed in doubly exponential time.

Realizability asks for a program that meets a specification whatever its surroundings do. The theorem says how expensive that is. Its upper-bound half is also an algorithm, using only standard finite-word automata constructions (removing alternation, then the subset construction) and the solution of a two-player reachability game.

## Where the obvious approaches break

**Upper bound.** A natural plan is to turn $`\varphi`$ into a nondeterministic automaton (NFA) and play the game on it, letting the agent resolve the nondeterminism. This fails because an NFA may guess the future. Take $`\varphi=\bigcirc p\vee\bigcirc\neg p`$ with $`p`$ controlled by the environment. Any two-round trace satisfies it, so it is realizable. But the NFA built below must commit after the first letter to "$`p`$ next" or "$`\neg p`$ next", and the environment then does the opposite. The game needs an automaton whose state depends only on what has already happened, that is, a DFA.

**Lower bound.** We want a short formula that forces the agent to write out a computation of a machine whose configurations have $`N=2^m`$ cells. The formula must relate each cell to the cell at the same address in the next configuration, $`2^m`$ positions later. Writing $`\bigcirc^{2^m}`$ takes exponential space. Giving each cell a binary address does not immediately help either, because LTLf has no direct way to say, for all positions at once, "the next position with *my* address".

**The idea.** For the upper bound, determinize, then compute backward the states from which the agent can force acceptance. For the lower bound, do not ask the formula to check all cells. Let the environment point at one cell it believes is wrong, and end the trace there. The pointed cell is then the unique last position, so any earlier position can refer to it by a formula such as $`\Diamond(\mathit{err}\wedge p)`$. The formula checks one cell, and quantification over all environment behaviors supplies "for every cell".

## Upper bound, step 1: from formula to DFA

**Alternating automaton.** The aim is an automaton with only linearly many states. In an alternating finite automaton (AFA), reading a letter in state $`q`$ yields a positive Boolean formula over states. A disjunction means "some option must succeed" and a conjunction means "all must succeed from here on".

First push negations down to the propositions, which costs only linear size. The states are the formulas in the *closure* of $`\varphi`$: its subformulas, plus $`\bigcirc\psi`$ for each subformula $`\psi`$ of the form $`\Diamond\chi`$ or $`\psi_1\,\mathcal{U}\,\psi_2`$, and $`\bullet\psi`$ for each $`\Box`$ or release subformula $`\psi`$. There are linearly many (Theorem 3). For convenience the last letter of the input is marked with an extra proposition $`\mathit{Last}`$. The transitions evaluate a formula against the current letter $`\Pi`$:

- A literal becomes true or false; $`\wedge`$ and $`\vee`$ are passed through.
- $`\delta(\bigcirc\psi,\Pi)`$ is the state $`\psi`$ if $`\mathit{Last}\notin\Pi`$, and false otherwise.
- $`\delta(\bullet\psi,\Pi)`$ is the state $`\psi`$ if $`\mathit{Last}\notin\Pi`$, and true otherwise.
- The other operators use their unfoldings, for example $`\psi_1\,\mathcal{U}\,\psi_2\equiv\psi_2\vee(\psi_1\wedge\bigcirc(\psi_1\,\mathcal{U}\,\psi_2))`$.

There are no accepting states. A run succeeds only if every branch is discharged to true by the end.

> **Theorem 4.** For every nonempty trace $`\pi`$, $`\pi\models\varphi`$ iff the AFA accepts $`\pi`$ with its last letter marked.

The proof shows, for every closure formula $`\psi`$ and position $`i`$, that $`\pi,i\models\psi`$ iff the AFA accepts the marked suffix from $`i`$ starting in state $`\psi`$. The induction is on the length of the suffix, and within that on the structure of $`\psi`$. An unfolding reintroduces the same formula only under a next operator, hence on a strictly shorter suffix, so the induction is well founded. At the last position the two next operators take exactly their semantic values, and nothing is left pending.

**NFA.** The aim is to remove alternation. An NFA state is a set $`q`$ of closure formulas, read as "all of these must hold from here". On letter $`\Pi`$, move from $`q`$ to any minimal set satisfying $`\bigwedge_{\psi\in q}\delta(\psi,\Pi)`$. Minimal sets suffice because the formulas are positive and fewer obligations are easier to meet. The start state is $`\{\varphi\}`$, and the accepting state is $`\emptyset`$, meaning no obligations remain. There are $`2^{O(|\varphi|)}`$ states.

**Removing the marker.** The agent's real trace carries no $`\mathit{Last}`$. So add an accepting state $`\mathit{ended}`$ with no outgoing transitions, and let $`q`$ go to $`\mathit{ended}`$ on $`\Pi`$ whenever $`q`$ goes to $`\emptyset`$ on $`\Pi\cup\{\mathit{Last}\}`$. The automaton thereby guesses that this letter is the last. The state $`\emptyset`$ stays accepting. That is sound because if $`q`$ reaches $`\emptyset`$ on an unmarked letter, it also does so on the marked one. Under the empty assignment a pending strong next is false in both cases, while a pending weak next goes from false to true, so marking can only help (page 13).

**DFA.** The subset construction gives a DFA $`A^D_\varphi`$ with at most $`2^{2^{O(|\varphi|)}}`$ states that accepts exactly the traces satisfying $`\varphi`$ (Theorem 6). In the example above, after one letter its state contains both guesses, so nobody has to commit.

## Upper bound, step 2: solving the game

Now let the two players move in the DFA, whose state set is $`S`$, with accepting set $`F`$ and initial state $`s_0`$. The aim is to find the states from which the agent can force a visit to $`F`$. Define

```math
\mathit{PreAdv}(Z)=\{s\in S\mid \exists a\subseteq\mathbb{A}\ \forall e\subseteq\mathbb{E}:\ \delta(s,a\cup e)\in Z\},
```

the states from which one round suffices to enter $`Z`$. The order $`\exists a\,\forall e`$ reflects that the agent moves first. Put $`W_0=F`$ and $`W_{i+1}=W_i\cup\mathit{PreAdv}(W_i)`$, and let $`\mathit{Win}`$ be the union of the $`W_i`$. Since $`S`$ is finite, the sequence stabilizes within $`|S|`$ steps.

> **Theorem 10.** The agent can force a visit to $`F`$ from $`s`$ iff $`s\in\mathit{Win}`$.

*If $`s\in\mathit{Win}`$.* Let the rank of $`s`$ be the least $`i`$ with $`s\in W_i`$. If the rank is positive, then $`s\in\mathit{PreAdv}(W_{i-1})`$, so some agent move leads to smaller rank whatever the environment does. Ranks are natural numbers, so rank 0, which is $`F`$, is reached.

*If $`s\notin\mathit{Win}`$.* For every $`a`$ there is some $`e`$ with $`\delta(s,a\cup e)\notin\mathit{Win}`$; otherwise $`s\in\mathit{PreAdv}(\mathit{Win})\subseteq\mathit{Win}`$, using that the sequence has stabilized. The environment answers with such an $`e`$ forever, and the play never meets $`F\subseteq\mathit{Win}`$.

> **Theorem 12.** $`\varphi`$ is realizable iff $`s_0\in\mathit{Win}`$ for the DFA $`A^D_\varphi`$.

A winning strategy raises $`\mathsf{done}`$ just after a trace satisfying $`\varphi`$, which is just after the DFA has entered $`F`$. So it forces a visit to $`F`$, and $`s_0\in\mathit{Win}`$. Conversely, if $`s_0\in\mathit{Win}`$, play a rank-decreasing move until $`F`$ is reached and then raise $`\mathsf{done}`$. The judged trace is nonempty because $`s_0\notin F`$: the NFA's start state $`\{\varphi\}`$ is neither $`\emptyset`$ nor $`\mathit{ended}`$. This strategy needs only the current DFA state as memory, so it is a finite-state transducer (Section 6.3).

Every stage is polynomial in the size of the DFA and its alphabet, so the whole procedure runs in doubly exponential time.

## Lower bound: the setup

The reduction (Appendix C) starts from alternating Turing machines using exponential space. Their acceptance problem is 2EXPTIME-complete, a result cited from Chandra, Kozen and Stockmeyer. Such a machine $`M`$ has existential and universal states. Each nonhalting configuration $`C`$ has two successors, $`\mathrm{Succ}_0(C)`$ and $`\mathrm{Succ}_1(C)`$. An existential configuration is accepting if at least one successor is, and a universal one if both are.

Fix an input $`w`$, and let $`M`$ use at most $`N=2^m`$ cells with $`m`$ polynomial in $`|w|`$. The paper assumes without loss of generality that every branch halts, that the head never leaves the $`N`$ cells, and that the initial state is existential. The goal is a formula $`\varphi_{M,w}`$ of polynomial size that is realizable iff $`M`$ accepts $`w`$.

**What a play looks like.** The agent writes configurations one after another, one cell per round. Each group of $`N`$ rounds is a *block* encoding one configuration. In each round the agent writes:

- the address $`a_0,\dots,a_{m-1}`$ of the cell, in binary;
- the cell's symbol $`C`$, which is either a tape symbol or a pair (state, tape symbol) if the head is there;
- the symbols $`L`$ and $`R`$ of the two neighboring cells;
- two candidates $`D^0`$ and $`D^1`$: the symbols this address would carry in $`\mathrm{Succ}_0`$ and $`\mathrm{Succ}_1`$;
- some flags, including $`t_\exists`$, which says whether this configuration's state is existential, and a bit $`e`$.

The environment controls two propositions. The bit $`u`$ is its transition choice, and $`\mathit{err}`$ is its challenge: "the cell you just wrote is wrong". At the last cell of a block the chosen transition is

```math
\beta=(t_\exists\wedge e)\vee(\neg t_\exists\wedge u),
```

so the agent chooses at existential states and the environment at universal ones.

Both candidates are recorded because the choice $`\beta`$ is made only at the end of the block, after the earlier cells have been written. They can be computed locally, because one machine step changes a cell only according to that cell and its two neighbors.

## Lower bound: the formula

**Routine conjuncts.** These relate only a position to itself or to the next one, so they are short. I summarize them; the formulas are on pages 45–47. They say that the address counter starts at zero, increments, and wraps around; that each cell has one symbol and each block one head; that the first block is the initial configuration; that $`L`$ and $`R`$ match the adjacent cells, with blanks at the tape ends; that $`D^0`$ and $`D^1`$ follow from $`L,C,R`$ by a finite table; and that $`t_\exists`$ is correct and constant in each block.

A challenge may cut the trace in the middle of a block, where a constraint using $`\bigcirc`$ would fail for the wrong reason. So every constraint that looks at the next position is guarded by $`\mathrm{Continue}=\neg\mathit{err}\wedge\neg\mathit{Last}`$.

The consequence used below is this: in a complete, unchallenged block encoding a reachable nonhalting configuration $`C`$, the candidate $`D^b`$ at address $`i`$ is exactly $`\mathrm{Succ}_b(C)[i]`$.

**Termination conjuncts.** There are three (the first is defined on page 48, the other two on page 49):

- $`\varphi_{\mathrm{stop}}=\Box(\mathit{err}\to\mathit{Last})`$: a challenge must end the trace.
- $`\varphi_{\mathrm{acc}}`$: if there is no challenge, the trace ends with a complete block in the accepting state.
- $`\varphi_{\mathrm{halt}}`$: if there is no challenge, no block after a halting one.

**The check.** This is the core. Because of $`\varphi_{\mathrm{stop}}`$, $`\mathit{err}`$ occurs at most once, at the last position. Hence $`\Diamond(\mathit{err}\wedge p)`$, evaluated anywhere earlier, means "$`p`$ holds at the challenged cell". Call the block before the challenged one the *source* block, and write $`\mathrm{Max}`$ for "the address is $`N-1`$". Define

```math
\mathrm{NextErr}=\neg\mathrm{Max}\ \mathcal{U}\ \bigl(\mathrm{Max}\wedge\bigcirc((\neg\mathrm{Max}\wedge\neg\mathit{err})\ \mathcal{U}\ \mathit{err})\bigr),
```
```math
\mathrm{AddrEq}=\bigwedge_{j<m}\bigl(a_j\leftrightarrow\Diamond(\mathit{err}\wedge a_j)\bigr),\qquad
\mathrm{Choose1}=\neg\mathrm{Max}\ \mathcal{U}\ (\mathrm{Max}\wedge\beta),
```
```math
\mathrm{SymEq}_b=\bigwedge_{\theta}\bigl(D^b_\theta\leftrightarrow\Diamond(\mathit{err}\wedge C_\theta)\bigr).
```

At a position $`x`$ these say, in order: $`x`$ is in the source block; $`x`$ has the challenged cell's address; transition 1 was chosen at the end of $`x`$'s block; candidate $`D^b`$ at $`x`$ equals the challenged symbol. The check is

```math
\varphi_{\mathrm{check}}=\Box\Bigl(\neg\mathit{err}\wedge\mathrm{NextErr}\wedge\mathrm{AddrEq}\to(\mathrm{Choose1}\to\mathrm{SymEq}_1)\wedge(\neg\mathrm{Choose1}\to\mathrm{SymEq}_0)\Bigr).
```

**A small case.** Let $`m=2`$, so blocks have four cells. Positions 1–4 are the source block, and the environment raises $`\mathit{err}`$ at position 7, which has address 2. $`\mathrm{NextErr}`$ holds at positions 1–4: from each, the first $`\mathrm{Max}`$ is position 4, and from position 5 one reaches position 7 without passing another $`\mathrm{Max}`$. Among these, only position 3 has address 2. There $`\mathrm{Choose1}`$ reads $`\beta`$ at position 4, and the formula compares $`D^\beta`$ at position 3 with $`C`$ at position 7. No distance was counted.

> **Lemma 4.** Suppose a trace satisfies the counter, well-formedness, local, choice and stop conjuncts, contains a complete block encoding a reachable nonhalting configuration $`C`$, and ends with $`\mathit{err}`$ at address $`i`$ of the following block. Let $`\beta`$ be the bit chosen at the end of $`C`$. Then $`\varphi_{\mathrm{check}}`$ holds iff the challenged symbol is $`\mathrm{Succ}_\beta(C)[i]`$.

*Proof.* First locate where the premise holds. From a position in the source block, the outer until stops at that block's last cell and the inner until then reaches the challenge. This includes the case $`i=N-1`$, since the right side of an until may hold at a $`\mathrm{Max}`$ position. From an earlier block, the inner until would have to pass the $`\mathrm{Max}`$ at the end of $`C`$, so it fails. From the challenged block, the only possible $`\mathrm{Max}`$ is the last position of the trace, where $`\bigcirc`$ is false. So $`\mathrm{NextErr}`$ picks out exactly the source block, and $`\mathrm{AddrEq}`$ picks its cell $`i`$. At that cell the conclusion says that $`D^\beta`$ equals the challenged symbol, and $`D^\beta`$ there is $`\mathrm{Succ}_\beta(C)[i]`$, because the source block is complete and unchallenged. ∎

A challenge in the very first block makes $`\varphi_{\mathrm{check}}`$ vacuous. This is harmless, since that block is fixed directly by the initial-configuration conjunct.

## Lower bound: correctness

> **Theorem 33.** $`\varphi_{M,w}`$ is realizable iff $`M`$ accepts $`w`$.

**If $`M`$ accepts, the agent wins.** Fix choices at existential configurations under which every branch accepts. The agent writes the true computation with all auxiliary values correct, sets $`e`$ by those choices, and follows $`u`$ at universal states. It can do this because $`u`$ is revealed at the last cell of a block, before the next block starts. It raises $`\mathsf{done}`$ right after an accepting block, or right after a challenge.

With no challenge, the branch reaches an accepting block after finitely many rounds and every conjunct holds. With a challenge at round $`j`$, the judged trace ends at $`j`$, so $`\varphi_{\mathrm{stop}}`$ holds. $`\varphi_{\mathrm{acc}}`$ is vacuous, and the guarded constraints say nothing at $`j`$. $`\varphi_{\mathrm{halt}}`$ holds because the challenge lies at or after any halting head. $`\varphi_{\mathrm{check}}`$ holds by Lemma 4, because the challenged symbol is correct.

**If the agent wins, $`M`$ accepts.** Let $`\sigma`$ be a winning strategy. Consider environment behaviors that never challenge and that vary $`u`$ only at the ends of universal blocks, with $`u`$ false elsewhere. Against each of these, $`\sigma`$ produces a judged trace satisfying $`\varphi_{M,w}`$. By the routine and termination conjuncts, it is a sequence of complete blocks, starting with the initial configuration, ending with an accepting one, and with no halting block earlier (Lemma 3). What remains is to show that each block really is the chosen successor of the one before. The formula does not say so directly on such traces, because $`\varphi_{\mathrm{check}}`$ is vacuous without a challenge.

Suppose not. Take the first block that is wrong, let $`C`$ be the block before it, and let $`i`$ be an address where the wrong block differs from $`\mathrm{Succ}_\beta(C)`$. Here $`C`$ is reachable, because all earlier steps were correct, and nonhalting, because it is followed by another block. Change the environment's behavior in one way: raise $`\mathit{err}`$ at that cell.

The agent moves first in each round, so its output up to and including that cell is unchanged, and the wrong symbol is already written. The agent has not yet raised $`\mathsf{done}`$, since the original judged trace includes this cell. Now every continuation loses:

- If $`\sigma`$ never raises $`\mathsf{done}`$, it loses by definition.
- If it raises $`\mathsf{done}`$ later than the next round, $`\mathit{err}`$ is not at the last position and $`\varphi_{\mathrm{stop}}`$ fails.
- If it raises $`\mathsf{done}`$ in the next round, the hypotheses of Lemma 4 hold. The trace is a prefix of one that satisfied the routine conjuncts, and those constrain a successor position only under $`\mathrm{Continue}`$. So $`\varphi_{\mathrm{check}}`$ fails, because the symbol is wrong.

This contradicts that $`\sigma`$ wins. So the unchallenged plays are genuine computations of $`M`$. Reading $`e`$ at the end of each existential block, and letting $`u`$ range over both values at universal blocks, gives a computation tree in which every branch ends in acceptance. The tree is binary with finite branches, hence finite, and working up from the leaves shows that the initial configuration is accepting. ∎

This argument uses the move order. If the environment had to commit to challenging before seeing the cell, "raise $`\mathit{err}`$ at the wrong cell" would not be available in this form.

**Size.** There are $`m+5|\Delta|+4`$ agent propositions and two environment propositions, where $`\Delta`$ is the set of cell symbols. The largest pieces are the local tables, of size $`O(|\Delta|^3)`$, and the address formulas, polynomial in $`m`$ and $`|w|`$. So the reduction is polynomial, and realizability is 2EXPTIME-hard. Together with the upper bound this proves Theorem 13.

## What else the paper does with this

Appendix B relates this agent-first game to the variant in which the environment moves first, by shifting one player's propositions by one position. This transfers the hardness result. Section 9 and Appendix D extend the automaton construction to LDLf, which adds regular expressions to the temporal operators and captures all regular languages. The new difficulty there is that a starred expression can loop without consuming a letter, and the transition function has to block such loops. The number of AFA states remains linear, so the same upper bound follows. I have not reproduced those proofs.

## Notes for careful readers

**Arguments supplied here**

- Theorem 12 (page 20): the paper does not say why the judged trace is nonempty when $`s_0\in\mathit{Win}`$. It is because $`s_0\notin F`$ in the DFA built from an LTLf formula.
- Theorem 10 (page 19): I spelled out why a state outside $`\mathit{Win}`$ always has a safe environment reply. This uses stabilization of the sequence $`W_i`$.
- Theorem 33, soundness (page 51): the paper treats $`\mathsf{done}`$ raised in the next round or later, but not the case where it is never raised after the challenge. That case loses by definition. I also added the finiteness argument that turns the extracted choices into acceptance.

**Apparent errors outside the proof of Theorem 13**

- Theorem 14 (pages 20–21), the environment-first winning region, appears to be false as stated. The iteration requires that from a given state the agent either can finish for *every* environment move or can continue for every move. It misses states where finishing is right for some moves and continuing for others. Take $`\varphi=(x\wedge\mathit{Last})\vee(\neg x\wedge\bigcirc\mathit{Last})`$ with $`x`$ an environment proposition. The agent wins by raising $`\mathsf{done}`$ at once if it sees $`x`$, and one round later otherwise. Yet $`s_0\notin T`$, and $`s_0`$ is never added, because the state after $`x`$ is not in any $`V_i`$. A fix is to set $`V_0=\emptyset`$ and $`V_{i+1}=\{s\mid\forall e\,\exists a:\ \delta(s,a\cup e)\in F\cup V_i\}`$. Theorem 13 concerns the agent-first game and is unaffected.
- Appendix A (pages 34–36), PSPACE-hardness of model checking: the block encoding $`11\,0v_1\cdots 0v_m`$ does not mark block starts uniquely. If $`v_m=1`$ and another block follows, then $`B=p\wedge\bigcirc p`$ also holds at the last cell of the block, and $`\mathit{WellFormed}_m`$ rejects a legitimate encoding. For $`m=1`$, the word $`1101\,1101`$ is an example. Ending each block with an extra 0, and adjusting $`L`$ and $`\mathit{Block}_m`$, appears to repair it.
- Section 9.2 (page 33) says the synthesis procedure is unchanged for LDLf. An LDLf formula can hold on the empty trace, for example $`[\mathit{true}]\mathsf{ff}`$. Then $`s_0\in F`$, and the transducer raises $`\mathsf{done}`$ in round 1, which Section 6.1 counts as losing. Conjoining $`\langle\mathit{true}\rangle\mathsf{tt}`$ to the formula fixes this.
- Theorem 31 (page 41): the argument that $`\sigma_{\mathrm{AF}}`$ has not raised $`\mathsf{done}`$ earlier covers round 1 and rounds 3 onward, but not round 2. Round 2 is excluded because it would select a one-position trace, violating the conjunct $`\neg\mathit{Last}`$.

**Presentation**

- Pages 30 and 54–55 contain two versions of some passages, with reviewing comments left in the text. Lemma 6 appears to replace Lemma 5. The definitions of the error-detection formulas also appear twice, on pages 48–49.

I found no error in the proof of Theorem 13 itself. This is a careful reading, not a formal verification, and I did not check the cited results.
