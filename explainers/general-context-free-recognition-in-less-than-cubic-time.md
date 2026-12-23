<!-- {"key": "upload-737d349bb27f", "title": "General Context-Free Recognition in Less than Cubic Time", "authors": "Leslie G. Valiant", "summary": "For a fixed context-free grammar, deciding whether a length-n string is in the language costs, up to at most a logarithmic factor, no more than multiplying two n × n Boolean matrices; Strassen's algorithm then gives O(n^2.81). The main idea is to compute a transitive closure under a non-associative product by splitting the matrix into overlapping parts, so that one matrix product absorbs the innermost part of every expression that crosses the gap.", "paper_url": "", "date": "2026-12-23", "model": "claude-opus-5-6"} -->
# General Context-Free Recognition in Less than Cubic Time

Leslie G. Valiant

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

Fix a context-free grammar. The recognition problem is to decide, given a string of length $`n`$, whether the grammar generates it. The classical algorithms (Cocke–Kasami–Younger, Earley) take $`O(n^3)`$ time in the worst case. The paper reduces the problem to Boolean matrix multiplication.

Write $`R(n)`$ for the cost of recognition, $`BM(n)`$ for multiplying $`n\times n`$ Boolean matrices, $`M(n)`$ for multiplying matrices whose entries are sets of nonterminals, and $`T(n)`$ for the transitive closure of an upper triangular matrix of that kind. The last two are defined below. The proof is a chain of three reductions.

> **Theorem 1.** $`R(n) \le T(n+1) + O(n^2)`$.

> **Theorem 2.** Suppose there are constants $`\gamma \ge 2`$ and $`\iota > 0`$ such that for all $`m`$, $`2^{\gamma} M(2^m) \le M(2^{m+1})`$, and for all $`0 \le p < 2^m`$, $`M(2^{m+1}) \le \iota\, M(2^m+p)`$. Then there is a closure algorithm with $`T(n) \le M(n)\, f(n)`$, where $`f`$ is constant if the condition holds for some $`\gamma > 2`$, and $`f(n) = O(\log n)`$ in any case.

> **Theorem 3.** $`M(n) \le BM(n)\cdot \text{const}`$, where the constant depends on the grammar.

Theorem 2 contains the main difficulty. The other two are short.

## Why the result matters, and what a 9/4 bound would do

The reduction uses matrix multiplication as a black box. Nothing in it depends on how Strassen's algorithm works, so a faster multiplication algorithm immediately gives a faster recognizer for every fixed context-free grammar.

You asked about a new $`9/4`$ bound on matrix multiplication. The paper dates from 1975 and uses Strassen's exponent, 2.81. I do not know of a proof of an exponent of $`9/4`$, and I cannot confirm one; the best bound I know of is about 2.371. What follows is therefore conditional.

Suppose Boolean matrices can be multiplied in $`Cn^{9/4}`$ time. This function satisfies the hypotheses of Theorem 2 with $`\gamma = 9/4`$ and $`\iota = 2^{9/4}`$. Since $`\gamma > 2`$, there is no logarithmic loss, and recognition takes $`O(n^{9/4})`$ time. If the bound were instead on arithmetic operations over a suitable ring, one would also pay for arithmetic on $`O(\log n)`$-bit numbers. If it were a statement that the exponent is at most $`9/4`$, one would get $`O(n^{9/4+\varepsilon})`$ for every $`\varepsilon>0`$.

The proof also shows what happens as the exponent falls towards 2. The overhead is governed by the geometric series $`\sum_m 2^{(2-\gamma)m}`$. Its sum is $`7/3`$ for Strassen's exponent $`\log_2 7`$ and about $`6.3`$ for $`\gamma = 9/4`$. At $`\gamma = 2`$ the series no longer converges, and its $`\log n`$ terms give the logarithmic factor.

The second reason the result is fundamental is its generality. Theorem 2 is not about grammars. It holds for any pair of operations in which the outer one is commutative and associative, the inner one distributes over it, and there is an element that is a zero for the inner operation and an identity for the outer one (Section 4, page 310). The inner operation need not be associative.

## Definitions

By Chomsky normal form, every production is $`A_i \to A_jA_k`$ or $`A_i \to x`$ with $`x`$ a terminal, plus possibly a marker $`\Lambda`$ saying that the empty string is in the language. The nonterminals are $`N = \{A_1,\dots,A_h\}`$, with start symbol $`A_1`$.

For subsets $`N_1, N_2`$ of $`N`$, define

```math
N_1\cdot N_2 = \{A_i \mid \exists A_j\in N_1,\ A_k\in N_2 \text{ with } (A_i\to A_jA_k)\in P\}.
```

Matrices with subsets of $`N`$ as entries are multiplied in the usual way, using this product and union as the sum. The **transitive closure** is

```math
a^+ = a^{(1)}\cup a^{(2)}\cup\cdots,\qquad a^{(1)}=a,\quad a^{(i)}=\bigcup_{j=1}^{i-1}a^{(j)}\cdot a^{(i-j)}.
```

**Upper triangular** here means strictly so: $`a_{ij}=\varnothing`$ whenever $`i\ge j`$.

The product on sets is generally not associative. In $`(N_1\cdot N_2)\cdot N_3`$ and $`N_1\cdot(N_2\cdot N_3)`$ the bracketing corresponds to different parse trees. This is why $`a^{(i)}`$ takes a union over all ways of splitting $`i`$.

## From recognition to closure (Theorem 1)

For the input $`x_1\cdots x_n`$, form the $`(n+1)\times(n+1)`$ matrix $`b`$ with $`b_{i,i+1}=\{A_k \mid (A_k\to x_i)\in P\}`$ and all other entries empty. Think of the indices as the gaps between letters. The claim is that

```math
A_k\in b^+_{ij}\iff A_k \text{ derives } x_i\cdots x_{j-1}.
```

The paper calls this inductively evident. The induction is on the length $`j-i`$. For length 1, only productions $`A_k\to x_i`$ apply, and they are recorded in $`b_{i,i+1}`$. For greater length, a derivation starts with some $`A_k\to A_pA_q`$, where $`A_p`$ derives $`x_i\cdots x_{s-1}`$ and $`A_q`$ derives $`x_s\cdots x_{j-1}`$ for some $`i<s<j`$. By induction this says $`A_p\in b^+_{is}`$ and $`A_q\in b^+_{sj}`$, which is exactly how $`A_k`$ enters $`b^+_{ij}`$.

So the string is accepted iff $`A_1\in b^+_{1,n+1}`$. Building $`b`$ costs $`O(n^2)`$, which gives Theorem 1.

## The obvious approaches, and where they break

One approach is repeated squaring: set $`X_0=b`$ and $`X_{t+1}=b\cup X_t\cdot X_t`$. After $`t`$ rounds this covers only expressions whose bracketing tree has height at most $`t`$. With an associative product, any expression can be rebalanced to logarithmic height. Here it cannot, and a tree with $`n`$ leaves can have height $`n-1`$, so this method may need about $`n`$ multiplications.

Another approach is to split in half. Suppose the closures of the two diagonal halves are known and we want the top-right block. In the associative case, every expression that crosses from the first half to the second has one crossing entry, with a product on its left and a product on its right, and each side can be collapsed to a known closure. Without associativity this fails. In $`a_1\cdot((a_2\cdot c)\cdot b_1)`$, the left factors $`a_1`$ and $`a_2`$ are applied at different moments, with $`b_1`$ in between, so $`a_1`$ and $`a_2`$ cannot be combined.

## The idea in one paragraph

Take an expression that starts in the first part of the index range and ends in the last part, and look at its bracketing as a tree. Among its subexpressions that also cross from the first part to the last, there is a unique smallest one. If it is not a single matrix entry, its top-level split falls in the middle part. Both halves of that split then lie in regions whose closures are already known, so *all* smallest crossing pieces can be computed together with one matrix product. Treat each such piece as a single new matrix entry, and the middle part is no longer needed. What remains is a smaller closure problem of the same kind.

## Closure as a union of terms

This step replaces the recursive definition of $`b^+`$ by something we can manipulate. A **term** is a fully bracketed product of entries $`b_{i_1i_2}, b_{i_2i_3},\dots,b_{i_ti_{t+1}}`$ with $`i_1<i_2<\cdots<i_{t+1}`$. It is called an $`(i_1,i_{t+1})`$-term. Two terms are formally distinct if their entries or their bracketings differ.

The paper observes that $`b^+_{kl}`$ is the union of all formally distinct $`(k,l)`$-terms. The reason is that a term with $`i>1`$ components has a unique outermost product, splitting it into terms with $`j`$ and $`i-j`$ components. Distributivity turns the union over pairs of terms into the product $`b^{(j)}\cdot b^{(i-j)}`$. Sequences whose indices do not increase contain an empty entry, so they contribute $`\varnothing`$. This is where triangularity and the zero property of $`\varnothing`$ are used. Since indices increase, terms have at most $`n-1`$ components, and the union is finite.

One consequence is used throughout. A $`(k,l)`$-term uses only indices between $`k`$ and $`l`$. So the closure of a diagonal block on consecutive indices is the corresponding block of $`b^+`$.

## The Lemma: removing the middle

> **Lemma.** Let $`b`$ be an $`n\times n`$ upper triangular matrix and $`r>n/2`$. Suppose the closures of the blocks $`[1\le i,j\le r]`$ and $`[n-r<i,j\le n]`$ are known. Then $`b^+`$ can be computed by (i) a single matrix multiplication and (ii) finding the closure of a $`2(n-r)\times 2(n-r)`$ upper triangular matrix whose two diagonal halves already have known closures. (The proof allows an additional $`O(n^2)`$ for bookkeeping.)

I name three index ranges, which the paper leaves unnamed:

```math
I=\{1,\dots,n-r\},\qquad J=\{n-r+1,\dots,r\},\qquad K=\{r+1,\dots,n\}.
```

The hypothesis says that $`b^+`$ is known on $`I\cup J`$ and on $`J\cup K`$. Only the block with rows in $`I`$ and columns in $`K`$ is missing. Call a term **crossing** if it starts in $`I`$ and ends in $`K`$.

**Step 1: every crossing term has a unique minimal crossing subterm.** This isolates the piece that one multiplication can compute. Suppose a crossing term is a product of a $`(k,s)`$-term and an $`(s,l)`$-term.

- If $`s\in I`$, the right factor is crossing and the left factor stays inside $`I`$.
- If $`s\in K`$, the left factor is crossing and the right factor stays inside $`K`$.
- If $`s\in J`$, neither factor is crossing.

So at most one factor is crossing. Following it downwards gives a single path, which ends either at a single entry $`b_{pq}`$ or at a product split at some $`s\in J`$. That endpoint is the unique minimal crossing subterm.

**Step 2: compute all minimal crossing terms together.** By Step 1 and distributivity, the union of all minimal $`(p,q)`$-terms, for $`p\in I`$ and $`q\in K`$, is

```math
c_{p,q-r}=b_{pq}\cup\bigcup_{s\in J}b^+_{ps}\cdot b^+_{sq}.
```

Every closure entry on the right is known: $`p,s\in I\cup J`$ and $`s,q\in J\cup K`$. The big union is a product of an $`I\times J`$ block and a $`J\times K`$ block. This is the single multiplication in the Lemma, and the overlap $`J`$ is what makes it possible.

**Step 3: delete the middle.** Let $`d`$ be the $`2(n-r)\times2(n-r)`$ matrix obtained from $`b`$ by deleting the rows and columns in $`J`$ and replacing the $`I\times K`$ block by $`c`$. The claim is that the top-right block of $`d^+`$ is the missing block of $`b^+`$.

Take any crossing term of $`b`$ and replace its minimal crossing subterm by a single entry. By Step 1, everything above that subterm on the path was split at an index in $`I`$ or in $`K`$, and each sibling factor lies entirely inside $`I`$ or entirely inside $`K`$. These factors use only entries that survive in $`d`$, so the result is a crossing term of $`d`$.

Conversely, a crossing term of $`d`$ goes from $`I`$ to $`K`$ exactly once, so it contains exactly one entry of $`c`$. Expanding that entry as the union in Step 2 and distributing gives a union of crossing terms of $`b`$. The two operations are inverse to each other: a crossing term of $`b`$ corresponds to exactly one pair consisting of a crossing term of $`d`$ and a choice of minimal term for its $`c`$-entry. So the two unions agree.

**Step 4: the new problem has the right form.** The diagonal halves of $`d`$ are the $`I\times I`$ and $`K\times K`$ blocks of $`b`$. Their closures are blocks of $`b^+`$ that are already known. This proves the Lemma.

**A small case.** Take $`n=6`$ and $`r=4`$, so $`I=\{1,2\}`$, $`J=\{3,4\}`$, $`K=\{5,6\}`$. Consider the term $`b_{12}\cdot((b_{23}\cdot b_{35})\cdot b_{56})`$. Its outermost split is at $`2\in I`$, so we go right. The next split is at $`5\in K`$, so we go left. We reach $`b_{23}\cdot b_{35}`$, which splits at $`3\in J`$ and is minimal. It is one of the contributions to $`c_{2,1}`$. In $`d`$, the old indices 5 and 6 become 3 and 4, and the term becomes $`d_{12}\cdot(d_{23}\cdot d_{34})`$. The bracketing outside the minimal piece is unchanged, so associativity was never needed.

## The recursion (Theorem 2)

Let $`P_k`$ be the task of closing an $`n\times n`$ matrix when the closures of its first $`n-n/k`$ indices and of its last $`n-n/k`$ indices are known. We want $`P_2`$, where only the two disjoint halves are known. The Lemma needs an overlap, so the overlap has to be created first.

Assume $`n`$ is a power of 2 and cut the indices into quarters $`Q_1,Q_2,Q_3,Q_4`$. For $`P_2`$ we know the closure on $`Q_1\cup Q_2`$ and on $`Q_3\cup Q_4`$. The missing half-size block consists of four quarter-size blocks, which are filled in this order.

1. **Block $`(Q_2,Q_3)`$.** Apply $`P_2`$ to the middle half $`Q_2\cup Q_3`$. Its two halves are already closed. The cost is $`T_2(n/2)`$.
2. **Blocks $`(Q_1,Q_3)`$ and $`(Q_2,Q_4)`$.** Apply $`P_3`$ to $`Q_1\cup Q_2\cup Q_3`$ and to $`Q_2\cup Q_3\cup Q_4`$. In the first, $`Q_1\cup Q_2`$ was given and $`Q_2\cup Q_3`$ comes from step 1, so the overlap is $`Q_2`$. The second is symmetric, with overlap $`Q_3`$.
3. **Block $`(Q_1,Q_4)`$.** Apply $`P_4`$ to the whole matrix. The first three quarters and the last three quarters are now closed, and the overlap is $`Q_2\cup Q_3`$.

$`P_3`$ and $`P_4`$ are the Lemma with $`r=2n/3`$ and $`r=3n/4`$. In both cases the matrix $`d`$ has two closed halves, so the remaining closure is again a $`P_2`$ task.

For $`P_3`$ on a matrix of size $`n`$, all three ranges have size $`n/3`$. For $`P_4`$, the outer ranges have size $`n/4`$ and the middle has size $`n/2`$, so the rectangular product is done as two $`n/4\times n/4`$ products. This gives (page 312)

```math
\begin{aligned}
T_2(n)&=T_2(n/2)+2T_3(3n/4)+T_4(n),\\
T_3(n)&=M(n/3)+T_2(2n/3)+O(n^2),\\
T_4(n)&=2M(n/4)+T_2(n/2)+O(n^2).
\end{aligned}
```

Substituting $`T_3(3n/4)=M(n/4)+T_2(n/2)+O(n^2)`$ gives

```math
T_2(n)=4T_2(n/2)+4M(n/4)+O(n^2).
```

The four recursive calls are the four quarter blocks, one call each. Four subproblems of half the size contribute an exponent of 2, which matrix multiplication costs anyway. This is why the overlaps add so little.

**Solving the recurrence.** At depth $`m`$ there are $`4^m`$ subproblems of size $`n/2^m`$. Their multiplications cost $`4^m\cdot4M(n/2^{m+2})`$. The first hypothesis on $`M`$, applied $`m`$ times, gives $`M(n/2^{m+2})\le2^{-\gamma m}M(n/4)`$. The $`O(n^2)`$ terms add up to $`O(n^2)`$ per level. Hence

```math
T_2(n)\le O(n^2\log n)+4M(n/4)\sum_{m=0}^{\log n}2^{(2-\gamma)m}.
```

If $`\gamma>2`$, the sum is bounded by a constant. The hypothesis also makes $`M(n)`$ grow at least like $`n^\gamma`$ on powers of 2, which dominates $`n^2\log n`$. So $`T_2(n)=O(M(n))`$. If $`\gamma=2`$, the sum has about $`\log n`$ terms, and since $`M(n)`$ is at least of order $`n^2`$, we get $`T_2(n)=O(M(n)\log n)`$.

**From $`P_2`$ to the full closure.** Close the two halves recursively, then apply $`P_2`$:

```math
T(n)=2T(n/2)+T_2(n)+O(n^2).
```

The recurrence for $`T_2`$ gives $`T_2(n)\ge4T_2(n/2)`$, so level $`m`$ costs at most $`2^m\cdot4^{-m}T_2(n)=2^{-m}T_2(n)`$. Summing over levels, $`T(n)\le2T_2(n)+O(n^2)`$.

**Other values of $`n`$.** Pad with empty rows and columns at the end up to the next power of 2. This does not change the closure on the original indices. The second hypothesis, $`M(2^{m+1})\le\iota M(2^m+p)`$, says that padding increases the multiplication cost by at most a constant factor. This is its only use. Theorem 2 follows.

**A converse.** The paper also notes, following Fischer and Meyer, that closure is at least as hard as multiplication (page 313). Put $`a`$ and $`b`$ in the blocks $`(1,2)`$ and $`(2,3)`$ of an otherwise empty $`3n\times3n`$ matrix. The $`(1,3)`$ block of its closure is $`a\cdot b`$, so $`M(n)\le T(3n)+O(n^2)`$. This concerns closure, not recognition, and does not show that recognition is as hard as multiplication.

## From set-valued to Boolean multiplication (Theorem 3)

It remains to remove the unusual product. For each nonterminal $`A_l`$, let $`a[l]`$ be the Boolean matrix with $`a[l]_{ik}=1`$ iff $`A_l\in a_{ik}`$, and define $`b[l]`$ in the same way. For every pair $`l,m`$, compute the Boolean product $`c[l,m]=a[l]\cdot b[m]`$. This entry is 1 at $`(i,j)`$ iff some $`k`$ has $`A_l\in a_{ik}`$ and $`A_m\in b_{kj}`$. Therefore

```math
A_p\in c_{ij}\iff\exists\,l,m:\ c[l,m]_{ij}=1\ \text{and}\ (A_p\to A_lA_m)\in P.
```

This takes $`h^2`$ Boolean multiplications, plus $`O(n^2)`$ work per production to combine the results. The grammar is fixed, so both factors are constants, and $`BM(n)`$ is assumed to be at least of order $`n^2`$.

## Putting it together

For Boolean multiplication the paper cites Strassen's algorithm and Fischer and Meyer. Treat the Boolean entries as integers mod $`n+1`$, multiply, and replace nonzero results by 1. Each true entry of the integer product counts at most $`n`$ witnesses, so it is nonzero mod $`n+1`$ exactly when a witness exists. Strassen's exponent is $`\log_27\approx2.807`$, so the logarithmic cost of the arithmetic fits within $`O(n^{2.81})`$.

Theorem 3 turns this into a bound of the form $`Cn^{2.81}`$ for $`M`$, which satisfies the hypotheses of Theorem 2 with $`\gamma=2.81`$. Theorems 2 and 1 then give recognition in $`O(n^{2.81})`$ time.

## Notes for careful readers

**Arguments I supplied**

- **Section 3, page 310.** The paper calls the characterization of $`b^+`$ "inductively evident". I wrote out the induction on substring length.
- **Lemma, page 311.** The paper states without argument that the minimal subterm is unique, and says the final equality for $`d^+`$ "follows easily". I supplied the case analysis on the split index and the correspondence between terms of $`b`$ and terms of $`d`$.
- **Theorem 2, page 312.** The paper does not spell out why the inputs required by $`P_3`$ and $`P_4`$ are available. The description by quarters is mine.
- **Theorem 2, page 313.** For $`\gamma>2`$, the paper drops the $`O(n^2\log n)`$ term without comment. I added the reason: $`M`$ grows at least like $`n^\gamma`$ on powers of 2.
- **Section 6, page 314.** I added the reason why working mod $`n+1`$ is safe, and why the arithmetic cost fits within $`O(n^{2.81})`$.

**Apparent slips and imprecise points**

- **Page 309.** "The case $`B=\{A_1\}`$" should apparently read $`N=\{A_1\}`$; no $`B`$ has been defined.
- **Theorem 1, page 310.** The test $`A_1\in b^+_{1,n+1}`$ does not handle the empty string, since for $`n=0`$ the matrix is a single empty entry. The fix is to check separately whether the grammar contains $`\Lambda`$.
- **Lemma, pages 310–311.** The statement mentions only a multiplication and a smaller closure. The additional $`O(n^2)`$ work appears only at the end of the proof. The multiplication is also rectangular in general, which the paper accounts for by the term $`2M(n/4)`$ in $`T_4`$.
- **Section 6, page 314.** The summary says that only commutativity and associativity of the outer operation and distributivity were assumed. Section 4 also assumes that $`\varnothing`$ is a multiplicative zero and an additive identity, and the proof uses this. For general operations, the time bounds also need each elementary operation to have constant cost.

**Not verified**

- **Section 6, page 314.** The claim that the algorithm runs in $`O(n^{2.81})`$ time on a multitape Turing machine is stated without an argument about data movement on tapes. I did not verify it.
- I did not check the results cited from Strassen and from Fischer and Meyer against their sources.
- The $`9/4`$ bound on matrix multiplication is not in the paper, and I could not confirm it. Everything said about it above is conditional.
