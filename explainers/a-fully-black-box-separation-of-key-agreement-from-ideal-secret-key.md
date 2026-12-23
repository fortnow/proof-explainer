<!-- {"key": "arxiv-2612.37351", "title": "A Fully Black-Box Separation of Key Agreement from Ideal Secret-Key Pseudorandom Codes", "authors": "Lizheng Wang, Yunhao Wang", "summary": "The paper builds one fixed oracle relative to which ideal secret-key pseudorandom codes exist, but every polynomial-size key-agreement protocol is broken by a passive eavesdropper, so such codes do not imply key agreement in a fully black-box way. The oracle is a sparse random codebook with nearest-row search. The eavesdropper learns every search region likely to contain a row known to Alice or Bob, after which a swapping argument shows that their views are nearly independent.", "paper_url": "https://arxiv.org/abs/2612.37351v1", "date": "2026-12-23", "model": "claude-opus-5-5, claude-opus-5-6"} -->
# A Fully Black-Box Separation of Key Agreement from Ideal Secret-Key Pseudorandom Codes

Lizheng Wang, Yunhao Wang

*An AI-written explainer of [the paper](https://arxiv.org/abs/2612.37351v1). It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and why one would want it

A **secret-key pseudorandom code** (PRC) is an encoding scheme with a secret key. Codewords look uniformly random to anyone without the key, yet the key holder can still decode after a constant fraction of the bits has been corrupted. In the *zero-bit* version there is no message: the decoder only says whether a string is a corrupted codeword. *Ideal security* is a strong form of secrecy. The adversary may adaptively query both the encoder and the decoder, and still cannot distinguish them from an ideal pair in which each encoding is a fresh uniform word and the decoder accepts $`y`$ exactly when $`y`$ is within distance $`j`$ of a word already issued (Definition 3.1).

In **key agreement**, Alice and Bob talk over a public channel and end with a shared secret bit that a passive listener, Eve, cannot predict. Public-key encryption implies key agreement.

Most known PRC constructions use assumptions, such as LPN or LWE, that also give public-key encryption. This raises the question of whether secret-key PRCs already imply public-key cryptography. The paper shows they do not, at least not by a *fully black-box* construction, meaning one that uses the PRC only through its input-output behaviour and whose security reduction uses the adversary the same way.

> **Theorem 3.5 (core separation).** There is a single fixed oracle $`\Gamma`$ such that:
>
> (a) For every fixed rational $`0\le p<1/2`$, $`\Gamma`$ supports a zero-bit secret-key PRC that decodes every corruption of up to $`\lfloor pu\rfloor`$ of its $`u`$ bits, has negligible false-positive probability, and has ideal security $`2^{\Omega(\sqrt u)}`$ against circuits with access to $`\Gamma`$.
>
> (b) For every polynomial-size two-party protocol $`\Pi`$ with output bits $`A,B`$, and every inverse polynomial $`\varepsilon(n)`$, there is a polynomial-size passive eavesdropper $`E`$ relative to $`\Gamma`$ with $`\Pr[E=B]\ge \Pr[A=B]-\varepsilon(n)`$ for all large $`n`$.

**Why this rules out black-box constructions** (Lemma 3.4). Suppose a black-box construction existed. Apply it to the PRC from (a). The result is a polynomial-size protocol relative to $`\Gamma`$, so (b) breaks it. The security reduction would then turn Eve into an attack on the PRC. Reduction, PRC and Eve are all polynomial-size circuits with $`\Gamma`$-gates, so the composed attack is one too, contradicting (a).

## The oracle

The oracle has to make noisy decoding easy for a key holder without giving Alice and Bob a way to share secrets.

For each length $`u\ge1`$ ("level $`u`$") there is a random table $`F_u`$. It is divided into $`2^{h_u}`$ *groups*, labelled by $`v\in\{0,1\}^{h_u}`$. Each group contains $`2^{h_u}`$ independent uniform *rows* $`F_u(v,\iota)\in\{0,1\}^u`$. The parameters (Section 4.1) are
```math
h_u=\lceil\sqrt u\,\rceil,\qquad r_u=\max\Big\{0,\Big\lfloor u\Big(\tfrac12-\tfrac1{\lceil\log(2u)\rceil}\Big)\Big\rfloor\Big\}.
```
There are three gates.

- $`\mathsf{Read}(1^u,v,\iota)`$ returns the row $`F_u(v,\iota)`$.
- $`\mathsf{Find}(1^u,v,y,j,\Lambda)`$ returns the first index $`\iota\notin\Lambda`$ in group $`v`$, with its row, such that the row is within Hamming distance $`j\le r_u`$ of $`y`$. It returns $`\bot`$ if there is none.
- $`\mathsf{QBF}`$ solves PSPACE problems and knows nothing about the tables. It lets Eve do heavy computation on data she already has.

The quantity that controls the whole proof is the **sparsity**
```math
\delta_u=2^{h_u}\cdot\frac{V(u,r_u)}{2^u}\le \exp\big(-\Omega(u/\log^2u)\big),
```
where $`V(u,r)`$ is the volume of a Hamming ball. It bounds the expected number of rows of a fresh group that fall in one fixed search ball, and the inequality is Hoeffding's. So a search almost never hits a row that nobody has seen.

The parameters balance two demands. Since $`r_u/u\to1/2`$, every fixed $`p<1/2`$ is eventually covered. Since $`h_u\approx\sqrt u`$, a cutoff at $`u=\ell^2`$, with $`\ell=\lceil\log n\rceil`$, splits the levels cleanly:

- **Short levels** ($`u\le\ell^2`$) contain only $`O(n^2\log^4n)`$ bits in total, so Eve can read all of them.
- **Long levels** ($`u>\ell^2`$) all have sparsity at most $`\delta:=\max_{u>\ell^2}\delta_u=\mathrm{negl}(n)`$.

## The obvious approach and where it breaks

For a plain random oracle, with only $`\mathsf{Read}`$, key agreement is impossible by Impagliazzo–Rudich and Barak–Mahmoody (both cited, not reproved here). Their eavesdropper keeps the posterior distribution of Alice's and Bob's private views $`(\alpha,\beta)`$ given her history $`\mathbf h`$. Whenever some address has posterior probability at least $`\theta`$ of having been queried by Alice or Bob, she queries it herself. Once no such address remains, Alice and Bob are unlikely to share any table entry that Eve has not seen. Their views are then nearly independent given $`\mathbf h`$, and Eve can guess Bob's most likely output bit. If $`A`$ and $`B`$ are independent, Alice agrees with Bob no more often than that guess does.

With $`\mathsf{Find}`$ this argument fails in two ways (Section 2.3).

**Negative constraints.** A failed search $`\mathsf{Find}(1^u,v,y,j,\Lambda)=\bot`$ tells you that every row of group $`v`$ outside $`\Lambda`$ lies outside the ball of radius $`j`$ around $`y`$. That is a constraint on up to $`2^{h_u}`$ rows nobody has seen. The true posterior weight of a pair $`(\alpha,\beta)`$ therefore includes a "survival probability": the chance that the unseen rows are consistent with every failed or successful search in $`\alpha`$, $`\beta`$ and $`\mathbf h`$. How large it is depends on how Alice's and Bob's search balls overlap. That is a joint property of $`(\alpha,\beta)`$, so the posterior is coupled even when the two parties share no entry.

**Shared entries reached through different queries.** Here is a concrete example. Alice reads a random row $`x=F_u(v,\iota)`$ of a public group $`v`$ at a long level. She writes $`x=a\|b`$ with $`|b|=j=\lfloor 0.4u\rfloor`$ and sends only $`a`$. Bob picks a uniform $`r_B\in\{0,1\}^j`$ and asks $`\mathsf{Find}(1^u,v,a\|r_B,j,\emptyset)`$. Since $`d_H(x,a\|r_B)=d_H(b,r_B)\le j`$, and by sparsity $`x`$ is almost surely the only row of the group in that ball, Bob recovers $`(\iota,x)`$. From Eve's point of view, each specific index has probability $`2^{-h_u}`$ and each specific search center has probability $`2^{-j}`$. No individual query is heavy, so the Impagliazzo–Rudich eavesdropper sees nothing to query.

## The idea that gets around it

There are two changes to the classical argument. First, Eve looks for heavy *regions* as well as heavy addresses. A Hamming ball $`(u,v,y,j)`$ is $`\theta`$-heavy if, under her posterior, it contains a row that Alice or Bob knows and she does not, with probability at least $`\theta`$. She queries such a ball with $`\mathsf{Find}`$, excluding the indices she already knows, so that whenever the ball really does contain such a row, the query returns either a new party row or, with probability at most $`2\delta`$, a row nobody knew. (A heavy query can also miss and return $`\bot`$; heaviness only guarantees a hit with probability about $`\theta`$.)

In the example, the ball of radius $`j`$ around $`a\|0^j`$ contains every string $`a\|b`$. It therefore contains Alice's row with posterior probability close to 1, and once $`j\le r_u`$ a single $`\mathsf{Find}`$ hands Eve the row. After that, Bob's search returns a row that Eve already knows.

Second, instead of the true posterior, Eve works with a *surrogate* $`P_{\mathbf h}`$ that simply ignores constraints on unseen rows. Because the table is so sparse, the surrogate is within $`N\delta`$ of the truth. Under the surrogate, two things still couple $`\alpha`$ and $`\beta`$. The parties may share a hidden row, which is handled by conditioning on the event $`G`$ that they do not. And replayability requires that a hidden row of one party not contradict a search made by the other. Lightness makes that rare, and a swap argument turns "rare" into a total-variation bound on the distance from independence.

A separate amplification step turns "Eve wins on average over a random table" into "Eve wins on one fixed table, against every polynomial-size protocol, including nonuniform ones whose advice depends on the table."

## Part (a): the zero-bit PRC (Section 4)

The secret key is $`sk=(v,\mu)`$, with a uniform label $`v\in\{0,1\}^{h_u}`$ and a uniform mask $`\mu\in\{0,1\}^u`$.

- $`\mathsf{Enc}(sk)`$ picks a fresh uniform index $`\iota`$ and outputs $`F_u(v,\iota)\oplus\mu`$.
- $`\mathsf{Dec}(sk,y)`$ outputs 1 iff $`\mathsf{Find}(1^u,v,y\oplus\mu,j,\emptyset)\neq\bot`$.

**Correctness and soundness (Theorem 4.1(a)).** If $`y`$ is within distance $`j`$ of a codeword, then $`y\oplus\mu`$ is within distance $`j`$ of the row, and $`\mathsf{Find}`$ finds a match. This holds deterministically for every error pattern of weight at most $`j`$, as long as $`j\le r_u`$. For a fixed string $`y`$, the mask makes $`y\oplus\mu`$ uniform and independent of the group. The false-accept probability is therefore at most $`2^{h_u}V(u,j)/2^u\le\delta_u`$.

**Ideal security (Theorem 4.1(b), via Lemma 4.2).** This is the technical heart of part (a). It is mostly self-contained, so I summarize the structure.

1. *Coupling one trial over a random table.* Pre-sample the uniform ideal words $`w_1,\dots,w_S`$ and independent uniform indices $`\iota_t`$. When the indices are distinct, *program* the real table by setting $`F_u(v,\iota_t)=w_t\oplus\mu`$. XOR with a fixed $`\mu`$ is a bijection, so the programmed table is still exactly uniform, and real encodings equal the ideal words.

   The two games can then differ only in three ways. Two indices could collide, with probability at most $`\binom S2 2^{-h_u}`$. The distinguisher could query the secret group directly, with probability at most $`S2^{-h_u}`$. Or a decoding query $`y_q`$ could match a row that has not yet been issued.

   The last case is where adaptivity bites. The paper conditions only on the ideal transcript up to query $`q`$ (the "ideal prefix"). Given that prefix, every unissued row, including the future programmed slots $`w_t\oplus\mu`$ for $`t>t_q`$, is still i.i.d. uniform. So each decoding query matches some unissued row with probability at most $`\delta_u`$, and this third case occurs in a trial with probability at most $`S\delta_u`$. The total failure probability of the trial also includes the first two terms.

   The paper is careful not to condition on the event "the distinguisher never queries $`v`$ later". That would bias the unissued rows (page 24).

2. *From average to fixed table.* The distinguisher's advantage on a fixed table is a signed number, so a bound on its average says little about individual tables. Instead, run $`T=S^6`$ trials with fresh keys on the same table, exposing after each trial the groups it touched.

   Each new trial's secret group is untouched with high probability. Hence the conditional bias of each trial is at most $`1/(4S)`$, and Azuma's inequality makes the empirical average exceed $`1/(2S)`$ with probability at most $`2e^{-\Omega(S^4)}`$. On the other hand, on any fixed table where the advantage exceeds $`1/S`$, Chebyshev's inequality makes the empirical average exceed $`1/(2S)`$ with probability at least $`1/2`$. Together these give $`\Pr_F[|\mathrm{adv}_F(D)|>1/S]\le 4e^{-\Omega(S^4)}`$.

3. *Union bound.* There are at most $`2^{O(S^2\log S)}`$ circuits of size $`S=\lfloor 2^{h_u/16}\rfloor`$, and at most $`u+1`$ radii. The total bad probability is summable over $`u`$, so by Borel–Cantelli almost every table is good for all large $`u`$. The parameter conditions $`S^8 2^{-h_u}=o(1)`$ and $`S^2\delta_u=o(1)`$ are where the choice $`S\le 2^{h_u/16}`$ is used.

## Part (b): the eavesdropper (Section 5)

**Setup.** Fix a protocol $`\Pi`$ with $`m`$ turns, at security parameter $`n`$. Eve reads all short levels first. Let $`Q`$ bound the combined number of long-level queries made by Alice and Bob, let $`M_E`$ be Eve's query budget, and set $`N=Q+M_E`$. The parties' final output computations are treated as extra turns. This is what makes $`A`$ a function of Alice's view and $`B`$ a function of Bob's view at the end.

The analysis is carried out in a reference experiment. A set $`D_0`$ of long rows is public (empty in a single fresh trial), and all other long rows are i.i.d. uniform (Section 5.1). A record of Alice or Bob is *hidden* if Eve does not know it.

### Step 1: the surrogate posterior is accurate (Lemma 5.1)

*Purpose:* replace the intractable true posterior by one whose weights factor.

Call $`(\alpha,\beta)`$ *replayable* with $`\mathbf h`$ if the parties' local executions reproduce $`\mathbf h`$, they agree on any address both of them queried, and every recorded $`\mathsf{Find}`$ reply is consistent with the set $`K(\alpha,\beta,\mathbf h)`$ of rows known to anyone. The surrogate $`P_{\mathbf h}`$ gives each replayable pair the weight
```math
\Pr[\text{tapes}]\cdot 2^{-\sum_{(u,v,\iota)\in K}u},
```
and then normalizes.

> **Lemma 5.1.** If $`(\alpha,\beta,\mathbf h)`$ contain at most $`N_{\text{tot}}`$ long searches, then (i) $`P_{\text{true}}(\alpha,\beta\mid\mathbf h)\ge(1-N_{\text{tot}}\delta)P_{\mathbf h}(\alpha,\beta)`$; (ii) $`\mathrm{TV}(P_{\text{true}}(\cdot\mid\mathbf h),P_{\mathbf h})\le N_{\text{tot}}\delta`$; and (iii) given full views, the unknown rows are within $`N_{\text{tot}}\delta`$ of uniform in TV.

*Proof.* The true joint probability of $`(\alpha,\beta,\mathbf h)`$ is the tape probability, times $`2^{-u}`$ for each known row, times the survival probability $`w(\alpha,\beta)`$, which is the chance that no unknown row alters any recorded search. A single search is altered with probability at most $`\delta`$ by sparsity, so a union bound gives $`w\in[1-N_{\text{tot}}\delta,1]`$.

By Bayes, $`P_{\text{true}}=wP_{\mathbf h}/\mathbb E_{P_{\mathbf h}}[w]`$. This gives (i) because $`\mathbb E[w]\le1`$. Summing the pointwise deficits gives (ii). For (iii), conditioning a measure on an event of probability $`w`$ moves it by exactly $`1-w`$ in TV. $`\square`$

Note that the bound holds no matter how unlikely $`\mathbf h`$ is, because $`\Pr[\mathbf h]`$ cancels out.

### Step 2: Eve's loop terminates (Algorithm 1, Lemma 5.2)

*Purpose:* show that Eve reaches a *light* history, one with no $`\theta`$-heavy address or region, within her budget.

> **Lemma 5.2.** If $`N\delta\le 1/2`$, Algorithm 1 aborts with probability at most $`2(Q+2M_E\delta)/(M_E\theta)`$.

*Proof.* By Lemma 5.1(i), a heavy query covers a hidden party row with true probability at least $`(1-N\delta)\theta\ge\theta/2`$.

If the query is a $`\mathsf{Read}`$, Eve learns that row. If it is a $`\mathsf{Find}`$ with exclusion list $`\Lambda_E`$ (the indices Eve knows in that group), then on this event $`\mathsf{Find}`$ cannot return $`\bot`$ or an already-known row. It returns either a hidden party row or a row unknown to everyone. Given the views, the latter has probability at most $`\delta/w\le2\delta`$, by the same calculation as Lemma 5.1(iii).

The parties hold at most $`Q`$ hidden rows over the whole run. Hence
```math
\tfrac\theta2\,\mathbb E[\#\text{queries}]\le Q+2M_E\delta,
```
and Markov's inequality bounds the chance of reaching $`M_E`$ queries. $`\square`$

This is where the exclusion list is used. Without it, a heavy ball containing a row Eve already knows at a smaller index would return that row forever.

### Step 3: views are nearly independent at a light history (Lemma 5.3)

*Purpose:* quantify how close $`P_{\mathbf h}`$ is to a product distribution.

Let $`G`$ be the event that Alice and Bob share no hidden address, let $`g=P_{\mathbf h}(G)`$, and let $`P^*=P_{\mathbf h}(\cdot\mid G)`$. On $`G`$, the surrogate weight factors as $`W_A(\alpha)W_B(\beta)`$. Each known address is counted once: shared addresses are known to Eve, and hidden ones are disjoint. Only the replayability indicator still couples the two views.

For example, suppose $`\alpha`$ contains a failed search around $`y`$ and $`\beta`$ contains a hidden row inside that ball. Then the pair is not replayable and has weight 0, even though both factors are positive.

> **Lemma 5.3.** At every light $`\mathbf h`$ with $`g>0`$, $`g\cdot\mathrm{TV}(P^*,P^*_A\otimes P^*_B)\le 4Q\theta`$.

*Proof.* Draw $`(\alpha,\beta)`$ and $`(\alpha',\beta')`$ independently from $`P^*`$, and swap Bob's views. Let $`\mathcal V`$ be the event that both crossed pairs $`(\alpha,\beta')`$ and $`(\alpha',\beta)`$ are replayable and satisfy $`G`$.

On $`\mathcal V`$, the swap is an involution of $`\mathcal V`$, and it preserves the product weight because $`W_A(\alpha)W_B(\beta)W_A(\alpha')W_B(\beta')`$ is symmetric under the swap. Therefore, for any event $`E`$, the mass of $`\{(\alpha,\beta)\in E\}\cap\mathcal V`$ equals the mass of $`\{(\alpha,\beta')\in E\}\cap\mathcal V`$. Since $`(\alpha,\beta')\sim P^*_A\otimes P^*_B`$, this gives
```math
P^*(E)\le(P^*_A\otimes P^*_B)(E)+(P^*\otimes P^*)(\mathcal V^c).
```

It remains to bound $`\mathcal V^c`$. Public messages and Eve's own searches replay automatically. A crossed pair can fail in only two ways: an address of one view coincides with a hidden address of the other, or a search region of one view contains a hidden row of the other. Removing a view cannot break a successful $`\mathsf{Find}`$, because the returned row is stored in the searcher's own view.

Fix one view. The other view comes from an independent sample, and by lightness any fixed address or region contains one of its hidden rows with $`P_{\mathbf h}`$-probability below $`\theta`$, hence $`P^*`$-probability below $`\theta/g`$. Taking a union bound over the calls gives $`4Q\theta/g`$. $`\square`$

The factor $`1/g`$ could be huge, which is why $`g`$ stays on the left-hand side. Every later use evaluates an event intersected with $`G`$, which supplies the factor $`g`$ back.

### Step 4: a single turn rarely creates a shared hidden row (Lemma 5.4)

*Purpose:* show that $`G`$ survives the protocol.

> **Lemma 5.4.** At a light history just before a turn, $`\Pr_{\text{true}}[G\wedge\neg G'\mid\mathbf h]\le 5Q\theta+O(N\delta)`$, where $`G'`$ is $`G`$ after the turn.

*Proof idea.* Say Alice speaks. Simulate her turn "lazily", using only her view, $`\mathbf h`$, fresh uniform values for newly read addresses, and $`\mathsf{Find}`$ answers computed from known rows only. The true turn and the simulation agree, and $`G`$ is preserved, unless one of two events occurs.

- *Event (i):* a simulated $`\mathsf{Find}`$ is altered by a row unknown to everyone. Condition only on the simulated prefix up to the $`k`$-th query. Then the not-yet-read unknown rows are uniform, so this costs $`\delta`$ per query, $`Q\delta`$ in total, plus $`N\delta`$ for replacing the true residual law by the uniform one (Lemma 5.1(iii)).
- *Event (ii):* a call of Alice hits a hidden row of Bob. Move to $`P_{\mathbf h}`$, which costs $`N\delta`$, and then to the product law on $`G`$, which costs $`4Q\theta`$ by Lemma 5.3. Under the product law, Alice's whole simulated path is independent of $`\beta`$, so lightness gives $`\theta/g`$ per call. Multiplying by $`g`$ leaves $`Q\theta`$.

The order of conditioning matters (page 32). Fixing Alice's entire simulated path in advance would reveal which unseen rows she reads later and bias earlier $`\mathsf{Find}`$ calls. So Event (i) is bounded step by step, and Event (ii) is bounded only after switching to the product law. $`\square`$

### Step 5: assembling one trial (Section 5.4)

Sum Lemma 5.4 over the $`m`$ turns. Then
```math
\Pr[A=B]-\Pr[E=B]\le\Pr[\text{abort}]+\Pr[\neg G_{\text{final}}\wedge\neg\text{abort}]+\mathbb E\big[\mathbf 1\{\neg\text{abort},\,g>0\}\,\Delta_{\mathbf h}\big],
```
where $`\Delta_{\mathbf h}`$ compares $`G\wedge A=B`$ with $`G\wedge E=B`$ at the terminal history.

Eve outputs Bob's majority bit under $`P^*_B`$. Under the product law, $`\Pr[A=B]=\sum_b P^*_A(b)P^*_B(b)\le\max_bP^*_B(b)`$. Hence
```math
g\big(P^*[A=B]-P^*[E=B]\big)\le g\,\mathrm{TV}\le 4Q\theta.
```
Moving between the true law and $`P_{\mathbf h}`$ costs $`2N\delta`$. The total is
```math
(5m+4)Q\theta+\frac{2(Q+2M_E\delta)}{M_E\theta}+O((m+1)N\delta).
```
Take $`\theta=\varepsilon/(1000(m+1)Q)`$ and $`M_E=\lceil 1000Q/(\varepsilon\theta)\rceil`$. Then every term is at most a small fraction of $`\varepsilon`$, and $`N\delta`$ is negligible, so the total is at most $`\varepsilon/8`$.

Eve is polynomial size. Views are polynomially long and weights are dyadic rationals with polynomially many bits, so every sum, the heavy-region search and the majority computation are PSPACE tasks on explicit data, answered by $`\mathsf{QBF}`$.

### Step 6: from a random table to one fixed oracle (Section 5.5)

*Purpose:* defeat every polynomial-size protocol on one fixed $`F`$, including protocols whose advice depends on $`F`$. This needs an exponentially small failure probability before a union bound over the $`2^{O(s^2\log s)}`$ protocols of size $`s(n)=n^c`$.

1. *Sequential trials.* Run $`T`$ trials of $`(\Pi,E_t)`$ on the same random table. After each trial, give all returned long rows $`D_t`$ to the next eavesdropper.

   Conditioned on the full history $`\mathcal F_{t-1}`$, the undisclosed rows are uniform conditioned on the event that no recorded search is altered. That event has probability at least $`1-TN\delta`$, so the residual law is within $`TN\delta`$ of uniform. The single-trial analysis then applies with $`D_0=D_{t-1}`$, giving
   ```math
   \mathbb E[L_t\mid\mathcal F_{t-1}]\le\varepsilon/8+2TN\delta\le\varepsilon/4,
   ```
   where $`L_t=\mathbf 1\{A_t=B_t\}-\mathbf 1\{E_t=B_t\}`$.

2. *Concentration.* Azuma's inequality gives $`\Pr[Z>\varepsilon/2]\le e^{-\Omega(T\varepsilon^2)}`$ for the average $`Z`$ of the $`L_t`$. Since $`Z\le 1`$, a table with $`\mathbb E[Z\mid F]>\varepsilon`$ must have $`\Pr[Z>\varepsilon/2\mid F]>\varepsilon/2`$. Markov's inequality over $`F`$ then bounds the probability of such tables by $`\tfrac2\varepsilon e^{-\Omega(T\varepsilon^2)}`$. With $`T\approx n^2s^2\log s/\varepsilon^2`$, this survives the union bound and is summable in $`n`$. Borel–Cantelli, followed by an intersection over the countably many pairs $`(c,d)`$, gives a probability-one set of tables.

3. *Private simulation.* On a good table, the final eavesdropper $`E_{\Pi,\varepsilon}`$ picks a uniform $`j\in[T]`$. It simulates $`j-1`$ trials itself, with fresh coins, to build $`D_{j-1}`$, and then runs $`E_j`$ on the real transcript. Its loss is exactly $`\mathbb E[Z\mid F]\le\varepsilon`$, and its size is polynomial.

**Completion (Section 5.6).** Intersect the probability-one sets from parts (a) and (b). A key-agreement protocol with $`\Pr[A=B]\ge1-\mathrm{negl}`$ is broken with advantage about $`1/4`$ by taking $`\varepsilon=1/4`$. Public-key encryption gives such a protocol. Lemma 3.4 then rules out a fully black-box construction.

## The rest of the paper, summarized

I did not check the following parts at the same level of detail.

**Reverse direction (Corollary 5.6(ii)).** The claim that PKE does not imply PRCs is taken from Garg–Gunn–Wang. It is transported through a distributed crypto-oracle model of Lin–Mook–Wichs, with a bridging claim (Claim 5.7). This is a different model from the forward direction, and the paper says so.

**Stronger codes in the same $`\Gamma`$ (Section 6).** Section 6.1 gives a positive-rate code for oblivious errors. A random linear payload is placed on $`b<(1/2-p)u`$ coordinates under a secret permutation, so the row is still within $`r_u`$ of the received word. Section 6.2 gives a worst-case unique-decoding code for $`p<1/4`$. The payload is written in both halves, so XORing the halves cancels it and exposes a noisy copy of a table row. Section 6.3 gives universal edit-channel codes via majority expansion.

**Exponential security (Section 7).** Corollaries 7.1 and 7.2 use linear labels $`h_u=\lceil\gamma u\rceil`$ together with a protocol-dependent cutoff $`C\log n`$. Theorem 7.3 shows that no universal binary-symmetric-channel code has $`2^{\Omega(n)}`$ security under any oracle. The argument uses Cauchy–Schwarz to get $`\mathbb E_U[L_{sk}^2]\ge 9/2`$, and then a two-sample Hamming-threshold test. I checked the arithmetic of Theorem 7.3 (the identity $`z^d=z^n+\sum_j(z^j-z^{j+1})\mathbf 1\{d\le j\}`$ and the Chebyshev amplification), and it holds as written.

## Notes for careful readers

- **Notation drift.** The overview (Section 2) writes $`\lambda`$ for the security parameter and $`Q_{\mathcal E}`$ for Eve's budget. The formal sections use $`n`$ and $`M_E`$. Section 7.1 then reuses $`\lambda`$ for the sparsity exponent ($`\delta_u\le 2^{1-\lambda u}`$). In Lemma 4.2, $`\ell`$ denotes a trial index, while elsewhere $`\ell=\lceil\log n\rceil`$.

- **Lemma 5.2, first inequality (page 30).** The displayed $`\tfrac\theta2\mathbb E[\#\text{queries}]\le\sum_k\Pr[H_k]`$ should be read with $`H_k`$ intersected with the event that query $`k`$ is issued. The bound $`\Pr[H_k\mid\mathbf h]\ge\theta/2`$ holds at each issued step, and summing gives the claim. This is a supplied reading, not an error.

- **Lemma 5.3, the "4Q tests" count (page 31).** $`Q`$ bounds the combined calls within one execution. A single crossed pair mixes views from two samples, so its own number of tests need not be at most $`2Q`$. The paper's count is over both crossings together, and there it is deterministic: the four views contain at most $`2Q`$ calls in total, each call is tested in exactly one crossing, and each contributes at most two tests (its returned address and its search region). For the probabilities, fix one sample; each of its at most $`2Q`$ tests hits a hidden row of the other, independent sample with probability at most $`\theta/g`$. Doing this for both samples gives $`4Q\theta/g`$.

- **Timing of lightness in Algorithm 1 versus Lemma 5.4.** In iteration $`t`$, Eve makes the history light and only then appends message $`t`$. So "light history immediately before a turn" refers to the history after message $`t-1`$ and before turn $`t`$'s computation. That is consistent, but it is implicit.

- **Uniformity of the single-trial bound in Step 6 (page 34).** Azuma needs $`\mathbb E[L_t\mid\mathcal F_{t-1}]\le\varepsilon/4`$ for every realizable history, so the single-trial bound must hold uniformly over the public set $`D_0`$. Lemmas 5.1–5.4 depend on $`D_0`$ only through $`\delta`$ and the count $`Q`$ of hidden records, so this holds. The paper prepares for it: Section 5.1 sets up the reference experiment with a fixed public set $`D_0`$, naming $`D_0=D_{t-1}`$ as the case needed here, and Lemma 5.1 is stated in that setting.

- **Theorem 3.5(a), robustness at radius $`\lfloor pu\rfloor`$.** This requires $`\lfloor pu\rfloor\le r_u`$, which holds only for large $`u`$. "Eventually" is implicit in the statement.

- **Interface variants (Sections 5.6, 5.7, Appendix A).** The "explicit-tape chosen-key" adversary recovers table rows by calling the encoder with mask $`0^u`$. Whether this matches a given black-box model depends on modeling choices that I did not verify. The core separation through Definitions 3.2–3.3 and Lemma 3.4 does not need this: there the adversary may be the $`\Gamma`$-circuit $`E_{\Pi,\varepsilon}`$ itself.

- **Section 7.1 scope.** Section 7.1 fixes $`p<1/4`$. The exponential-security claims for zero-bit and oblivious positive-rate codes with $`p<1/2`$ come from the tagged oracle in Corollary 7.2 and Appendix D.

- **Not verified.** I did not verify the appendix proofs for Theorems 6.1, 6.4 and 6.5, including the CLT and Bernstein estimates and the dynamic-programming decoder. I also did not verify the reverse-direction reduction to [GGW25] and [LMW25], which rests on those papers.

Outside these points I found nothing to flag in the core argument. This is not a verification of the proof.
