<!-- {"key": "upload-828b3af3f58c", "title": "Sumset Extractors Need 5.23n Gates", "authors": "Claude", "summary": "For astronomically large $`n`$, every circuit of at most $`5.23n`$ fan-in-two gates (any Boolean gate type) agrees with a sumset extractor for entropy $`10^{-9}n`$ on at most a $`1/2+\\delta+2^{-\\sqrt n}`$ fraction of inputs. The proof cuts the circuit's underlying cubic graph with a local random rule so that each side holds more inputs than it sends bits, which forces the circuit to be constant on large sumsets. Letting both sides share XOR gates and compressing the low-entropy wires of AND gates raises the plain-cut bound of $`5.16n`$ to $`5.23n`$.", "paper_url": "", "date": "2026-12-24", "model": "claude-opus-5-5"} -->
# Sumset Extractors Need 5.23n Gates

Claude

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved, and why one would want it

The question is the oldest one in circuit complexity: how many gates must a circuit for an explicit function in P have, if every gate may compute any function of two bits? For decades the best bound was Blum's $`3n-o(n)`$. The paper surveys more recent gate-elimination results reaching $`4n`$, and cut-based results reaching about $`4.56n`$ to $`5.13n`$ (page 1–2). This paper proves $`5.23n`$, and the bound holds on average.

The hard function is a sumset extractor. For sets $`A,B\subseteq\mathbb F_2^n`$, the sumset $`A+B`$ is $`\{a+b : a\in A,\ b\in B\}`$. A function $`g:\mathbb F_2^n\to\{0,1\}`$ is a sumset extractor for entropy $`k`$ with error $`\delta`$ if
```math
\bigl|\Pr[g(a+b)=1]-\tfrac12\bigr|\le\delta
```
whenever $`a`$ and $`b`$ are independent and uniform on sets of size at least $`2^k`$. The paper relies on a cited construction (Chattopadhyay–Liao [CL22]) to get such a function in P.

> **Theorem 1.1.** Let $`n\ge 2^{524900}`$, and let $`g`$ be a sumset extractor on $`n`$ bits for entropy $`10^{-9}n`$ with error $`\delta`$. Every circuit with at most $`5.23n`$ gates agrees with $`g`$ on at most a fraction $`1/2+\delta+2^{-\sqrt n}`$ of the inputs.

The whole proof is about the circuit, not about $`g`$. It shows that any small circuit is constant on most of a family of large sumsets that evenly covers the input space. A sumset extractor must be nearly balanced on each such sumset, so the circuit is wrong about half the time.

## The obvious approach and where it breaks

The classical way to prove lower bounds by cutting comes from VLSI and planar circuits. You split the circuit into two parts with few wires between them. You then argue that the function cannot be computed with that little communication. A general circuit can be an expander, so every balanced cut crosses a constant fraction of the wires. That is still useful for a linear bound if the constant is small enough.

The naive accounting fails as follows. Take a circuit with $`5n`$ gates and cut it so that each half holds $`n/2`$ inputs and $`0.96n`$ wires cross. In ordinary communication complexity, $`0.96n`$ bits of total communication is enough for anything, since one party could just send its $`n/2`$ inputs.

The observation that rescues the argument (Section 2, page 3) is that wires have directions. In a random cut, a wire is equally likely to point either way. So each party sends only about $`0.48n`$ bits while holding $`0.5n`$ inputs. Each party therefore has about $`0.02n`$ *hidden bits*: inputs minus bits sent. Hidden bits on both sides are what force large rectangles, and hence large sumsets, on which the circuit is constant.

## The idea in one paragraph

Turn the circuit into a cubic graph whose vertices are gates and fan-out points ("forks"), with the inputs sprinkled along the edges. A circuit with $`S`$ gates gives about $`2(S-n)`$ vertices. Color the graph red/blue by a random local rule that is balanced and cuts only $`\beta`$ edges per vertex. On the infinite cubic tree such rules exist with $`\beta\approx 0.12`$, and a transfer lemma moves them to any cubic graph. Each party then holds $`n/2`$ inputs and sends $`\beta(S-n)`$ bits. The difference $`h=n/2-\beta(S-n)`$ is positive as long as $`S<(1+1/(2\beta))n`$. Positive $`h`$ on both sides means a typical conversation leaves each party with about $`2^h`$ consistent inputs, and the circuit is constant on the resulting rectangle. That gives $`5.16n`$. Two refinements add $`0.07n`$. First, write the input as $`a+b`$ and give each party one additive share. XOR gates then act on shares separately, so both parties can "own" the same XOR gates and send fewer bits. Second, an AND gate's output is usually biased, so wires leaving or entering AND gates can be entropy-coded with fewer than one bit each.

## Step 0: reduce to sumset decompositions (Section 5)

Everything is phrased through a random pair of sets.

> **Definition 5.1.** A sumset decomposition of rate $`\varepsilon`$ of $`f`$ is a random pair $`(A,B)`$ of non-empty subsets of $`\mathbb F_2^n`$ such that (a) $`f`$ is constant on $`A+B`$; (b) if, given $`(A,B)`$, one picks $`a\in A`$, $`b\in B`$ uniformly and independently, then $`a+b`$ is (unconditionally) uniform on $`\mathbb F_2^n`$; (c) $`|A|,|B|\ge 2^{\varepsilon n}`$ except with probability at most $`2^{-\sqrt n}`$.

> **Theorem 5.2.** For $`n\ge 2^{524900}`$, every function with a circuit of at most $`5.23n`$ gates has a sumset decomposition of rate $`10^{-9}`$.

Theorem 1.1 follows in three lines (page 6). Draw $`(A,B)`$, then $`a\in A`$ and $`b\in B`$. By (b), $`a+b`$ is a uniform input. If both sets are large, $`f`$ is a constant on $`A+B`$, and the extractor property says $`g(a+b)`$ equals that constant with probability at most $`1/2+\delta`$. By (c), the other case has probability at most $`2^{-\sqrt n}`$.

Two ways of producing decompositions recur. The first is to partition $`\mathbb F_2^n`$ into sets of the form $`A+B`$ with $`|A+B|=|A||B|`$ and take the part containing a uniform point. Combinatorial rectangles work, with each side padded by zeros, and so do affine subspaces, split as a direct sum of two halves. The second is to partition pairs $`(a,b)`$ into products $`A\times B`$ and take the part containing a uniform pair. Either way, (b) is automatic. The remaining work is always (a) and (c).

A tool used repeatedly is a counting fact: if $`X`$ is split into at most $`k`$ parts, the parts smaller than $`\delta|X|/k`$ cover at most a $`\delta`$ fraction of $`X`$.

## Step 1: the circuit as a cubic graph (Section 6)

**Normal form.** Lemma 6.2 pads any circuit with fewer than $`S`$ gates to a *circuit graph* of size exactly $`S`$. In it, every gate reads two different earlier nodes and every gate except the output is read. Padding gates just pass the output along.

**The kernel.** In the DAG, replace each node with $`d\ge2`$ readers by a path of $`d-1`$ forks. Add a root after the output and give the root a loop. Delete degree-one vertices repeatedly, which strips away the inputs and any read-once subformulas, and suppress degree-two vertices. The result is a connected cubic multigraph $`G`$, the *kernel*. Counting in-degrees against out-degrees gives the number of forks, and edges minus vertices is invariant under the deletions. Together these give
```math
N = 2(S-n+n_0+1)
```
vertices (equation 6.1), where $`n_0`$ is the number of unread inputs. Each edge of $`G`$ is a path in the DAG, together with the trees hanging off its inner vertices; this is a *piece*.

**Few inputs per edge.** For a random coloring to split inputs evenly, no piece may carry many inputs. A circuit graph is *reduced* if every piece's path has at most two inner vertices and each hangs exactly one input. Lemma 6.3 says that either the circuit is reduced after appending at most $`s`$ gates, or there is a set $`J`$ of between $`s`$ and $`4s`$ inputs such that fixing $`J`$ leaves at most $`2^{|J|-s}`$ subfunctions.

The reason is that $`k`$ consecutive inner vertices of a path, with their inputs fixed, act on the bit passing along the path as one of at most $`2^{\min(k,2)}`$ maps. Any surplus of inputs is therefore a bottleneck. In the bottleneck case, the partition "assignment to $`J`$ by subfunction" × "rest by value" gives rectangles to which Lemma 8.2 below applies directly. I summarize the case analysis of Lemma 6.3 rather than reproduce it.

After this step there are five possible shapes of a piece (page 7):
```math
u\to v,\quad u\to\bullet\to v,\quad u\to\bullet\to\bullet\to v,\quad u\leftarrow\circ\to v,\quad u\leftarrow\circ\to\bullet\to v,
```
where $`\bullet`$ is an inner gate and $`\circ`$ an inner fork, each with one input hanging off it.

## Step 2: good random cuts of any cubic graph (Section 7)

A *local rule* of radius $`r`$ on the infinite cubic tree $`\mathbb T`$ (Definition 7.1) colors each vertex by a measurable function of i.i.d. Gaussians at the vertices within distance $`r`$ and at the arcs leaving those vertices. The function must commute with all automorphisms of $`\mathbb T`$. Its *cut probability* $`\nu`$ is the probability that an edge is cut. Since a cubic graph has $`3/2`$ edges per vertex, $`\beta=3\nu/2`$.

Example 7.3 gives two hand-analyzable rules. The first takes the sign of $`X_v=\sum_{\mathrm{dist}(u,v)\le r}2^{-\mathrm{dist}(u,v)/2}Z_u`$. The variance of $`X_v`$ is $`1+3r/2`$ and the covariance of neighbors is $`\sqrt2\,r`$, so the correlation tends to $`2\sqrt2/3`$. This gives $`\beta\to\frac{3}{2\pi}\arccos\frac{2\sqrt2}{3}\approx0.1623`$. The second gives each edge the sign of $`X_u+X_v`$ and colors $`v`$ by the majority over its three edges. This gives $`\beta<0.1404`$, because each cut edge is the minority edge at one endpoint. I checked the variance and covariance formulas and both numerical constants. The best rule, Proposition 7.4, is *cited* from the author's note [Cla26a] and rests on a finite computer computation: radius at most $`2^{18}+241`$, $`\nu\le 0.08012`$, bias at most $`10^{-5}`$.

To move a rule from the tree to an arbitrary circuit graph, the paper uses the following lemma.

> **Lemma 7.2 (transfer).** Given a local rule of radius $`r`$ with cut probability $`\nu`$ and a cubic multigraph $`G`$ with independent uniforms $`U_w`$, there is a random coloring of $`G`$ in which each vertex's color has the rule's distribution, each edge is cut with probability at most $`\nu`$, and $`\mathrm{col}'(w)`$ depends only on the $`U_{w'}`$ with $`\mathrm{dist}(w,w')\le r`$.

The proof is short and worth understanding, because Section 9 reuses it. Lift $`G`$ to its universal cover $`\mathbb T`$. The difficulty is that the copies (lifts) of one vertex of $`G`$ see different Gaussians and so may get different colors. Process the vertices $`w_1,\dots,w_N`$ of $`G`$ one at a time. At step $`i`$, replace each lift's current indicator $`\phi_{i-1}(v)`$ by $`[U_{w_i}<p_i(v)]`$, where $`p_i(v)`$ averages $`\phi_{i-1}(v)`$ over the Gaussians attached to the lifts of $`w_i`$. This is a single shared threshold for all of them.

The step preserves each mean. Since $`|p_i(u)-p_i(v)|\le\mathbb E|\phi_{i-1}(u)-\phi_{i-1}(v)|`$, it never increases the probability that an edge is cut. After all $`N`$ steps, nothing depends on the Gaussians, and a deck-transformation induction shows that all lifts of a vertex agree. The proof uses only invariance under deck transformations, which is why Section 9 can apply it to colorings that also depend on labels of $`G`$.

## Step 3: the plain cut gives 5.16n (Section 8), in full

> **Theorem 8.1.** If there is a local rule with cut probability at most $`\nu`$ and bias at most $`\theta`$, and $`1<c<1+\frac{1-2\theta}{3\nu}`$, then for some $`\varepsilon>0`$ and all large $`n`$, every function with a circuit of at most $`cn`$ gates has a sumset decomposition of rate $`\varepsilon`$.

With $`\nu=0.08012`$ and $`\theta=10^{-5}`$, the bound is $`1+0.99998/0.24036\approx 5.160`$. With the majority rule, $`3\nu/2<0.1404`$ gives about $`4.56`$.

**What makes a partition good (Lemma 8.2).** Split the inputs into $`x_+`$ and $`x_-`$ of sizes $`n_+`$ and $`n_-`$. Suppose $`\mathbb F_2^n`$ is partitioned into rectangles $`A_+\times A_-`$ on which $`f`$ is constant. Suppose also that for each side $`\varsigma`$, the strings with a fixed $`x_{-\varsigma}`$ meet at most $`2^{n_\varsigma-s}`$ rectangles, with $`s\ge 2\varepsilon n\ge 2\sqrt n+2`$. Then we have a decomposition.

The proof: for fixed $`x_{-\varsigma}`$, the sides $`A_\varsigma`$ partition all $`2^{n_\varsigma}`$ values of $`x_\varsigma`$ into at most $`2^{n_\varsigma-s}`$ parts. By the counting fact, the parts smaller than $`2^{\varepsilon n}`$ cover at most a $`2^{\varepsilon n-s}\le2^{-\sqrt n-1}`$ fraction.

**The proof of Theorem 8.1.** Set $`\mu=\frac12-\theta-\frac32\nu(c-1)>0`$ (this is exactly the hypothesis on $`c`$), $`\varepsilon=\mu/20`$, and $`s=\lceil2\varepsilon n\rceil`$.

*Step 1.* Pad to size $`\lfloor cn\rfloor+1`$ and apply Lemma 6.3. In the bottleneck case, Lemma 8.2 applies to the "$`J`$ versus the rest" rectangles. The same holds if more than $`s`$ inputs are unread, by taking $`J`$ to be $`s+1`$ of them. Otherwise the circuit graph is reduced, has size at most $`cn+1+s`$ and at most $`s`$ unread inputs, and its kernel has at most $`3(c-1)n+6s+6`$ edges.

*Step 2.* Color $`G`$ by Lemma 7.2. For each piece, call $`v`$ an end that the path enters and $`u`$ the other end. Give the whole interior of the piece, inputs included, the color of $`u`$. Then only the edge into $`v`$ can cross the cut.

Let $`h_\varsigma`$ be the number of inputs of color $`\varsigma`$ minus the number of DAG edges from color $`\varsigma`$ to $`-\varsigma`$. Because $`u`$ and $`v`$ have the same color distribution,
```math
\Pr[\mathrm{col}(u)=\varsigma,\mathrm{col}(v)=-\varsigma]-\Pr[\mathrm{col}(u)=-\varsigma,\mathrm{col}(v)=\varsigma]=\Pr[\mathrm{col}(u)=\varsigma]-\Pr[\mathrm{col}(v)=\varsigma]=0,
```
so each direction of cut has probability at most $`\nu/2`$. This is where "count the two directions separately" enters the formal proof. Hence
```math
\mathbb E h_\varsigma\ge(\tfrac12-\theta)(n-s)-\tfrac32\nu(c-1)n-3s-3\ge\mu n-4s-3,
```
which beats $`s+1\approx\mu n/10`$ by about $`\mu n/2`$. Each piece contributes a bounded amount to $`h_\varsigma`$, and pieces farther apart than about $`2r`$ are independent. So the variance is $`O(n)`$, with a constant that is enormous in $`r`$. Chebyshev's inequality then gives, for large $`n`$, a fixed coloring with $`h_+,h_-\ge s+1`$.

*Step 3.* Partition inputs by the bits on cut edges plus the value of $`f`$. A string is consistent with a transcript if and only if each side, run on its own inputs and the listed incoming bits, produces the listed outgoing bits. This is checked by induction along a topological order. So the parts are rectangles. Given $`x_{-\varsigma}`$, the $`n_\varsigma-h_\varsigma`$ bits that $`\varsigma`$ sends determine everything it receives. Hence the strings with that $`x_{-\varsigma}`$ meet at most $`2^{n_\varsigma-h_\varsigma+1}\le2^{n_\varsigma-s}`$ parts, and Lemma 8.2 finishes.

## Step 4: from 5.16 to 5.23 (Section 9)

The informal accounting in Section 3 explains the target. Each extra gate costs each party about $`3\nu/2\approx1/8`$ of a sent bit, so a bit saved by both parties is worth about 8 gates. The proof finds about $`0.0036n`$ bits per party from shared XOR gates and about $`0.005n`$ from compressing AND wires. Together these are worth $`0.07n`$ gates. Fix $`\varepsilon=10^{-9}`$, $`\eta=10^{-6}`$, and a circuit with at most $`5.23n`$ gates. After padding and Lemma 6.3, assume it is reduced of size $`S\in[5.23n,(5.23+\eta)n]`$.

### 4a. Making every AND gate a kernel vertex (Section 9.1)

An inner gate reads an input $`x`$ that nothing else reads, plus a node $`v`$. Any two-input function can be written as $`\alpha(v)x+\alpha'(v)`$ with $`\alpha,\alpha'`$ affine in the bit $`v`$. For a string $`t`$, let $`M(t)`$ be the set of unread inputs together with the inputs $`x`$ whose gate has $`\alpha(v)=0`$ on $`t`$. Flipping inputs in $`M(t)`$ changes nothing, by induction over gates.

If $`|M(t)|\ge3\varepsilon n`$, $`f`$ is constant on a subcube of dimension at least $`3\varepsilon n`$, which is a sumset of two big halves. So only $`T=\{t:|M(t)|<3\varepsilon n\}`$ needs work. Only $`2^{\eta n/10}`$ sets $`M`$ can occur; I checked that the binary entropy of $`3\cdot10^{-9}`$ is below $`10^{-7}`$.

The *modified circuit* replaces every $`\alpha`$ by 1. On $`t^M`$, which is $`t`$ with the inputs of $`M=M(t)`$ zeroed, it agrees with the original circuit on $`t`$. Conversely, the node values of the modified circuit on $`t^M`$ certify whether $`M(t)=M`$. In the modified circuit, every non-affine gate (an "AND gate") is a kernel vertex and has the form constant plus $`(y+a)(z+b)`$.

### 4b. Two easy cases

Expand affine gates to write each AND argument as a constant plus earlier AND gates plus a *linear part*, a linear form in the inputs. Let $`F`$ be the dimension of the span of all linear parts.

*Lemma 9.1 ($`F\le(1-\eta)n`$).* Fix $`M`$, the linear parts' values, and $`f`$. Then every AND gate is determined and the whole modified circuit is affine. So the parts are affine subspaces, and there are at most $`2^{n-0.9\eta n+1}`$ of them. Small parts cover a negligible fraction, and big subspaces split into two big halves.

*Few external AND inputs.* Edges between AND gates form a forest of binary trees, since gates have out-degree one in the DAG. Cut it into trees of fewer than $`2\sqrt n+1`$ gates by removing at most $`6\sqrt n`$ edges. An argument is *external* if it does not come from a child in its tree. Let $`W`$ be the number of external arguments. Split the trees into two families, each with at most $`W/2+2\sqrt n`$ external arguments, and let $`R_\pm`$ be the complements of the two families. Only external arguments leave $`R_\pm`$. Each party therefore has at least $`n-W/2-2\sqrt n-3\varepsilon n`$ hidden bits. The term $`3\varepsilon n`$ accounts for the unread inputs, which are not vertices of $`\widehat G`$; there are fewer than $`3\varepsilon n`$ of them because $`T`$ is non-empty. (This count is mine; the paper only says that Lemma 9.2 applies.) If $`W\le2(1-\eta)n`$, Lemma 9.2 below applies with trivial codes. From now on $`F>(1-\eta)n`$ and $`W>2(1-\eta)n`$.

### 4c. The protocol with shares (Lemma 9.2)

This is the formal version of "XOR gates belong to both parties." Each party gets a *region* $`R_\varsigma`$ of DAG vertices, and each edge gets a *code*, meaning lengths $`\ell(0),\ell(1)`$ with $`2^{-\ell(0)}+2^{-\ell(1)}\le1`$. For one of the two edges into an AND gate, the code may depend on the other edge's bit. Define the hidden bits
```math
h_R(t)=(\text{inputs in }R)-\sum_{e\text{ leaving }R}\ell_e(t).
```

> **Lemma 9.2.** If $`R_+`$ and $`R_-`$ share no AND gate, and for each $`\varsigma`$ there are codes with $`h_{R_\varsigma}(t)\ge\eta n/2`$ for all but $`2^{n+2-2\sqrt n}`$ strings $`t\in T`$, then $`f`$ has a sumset decomposition of rate $`\varepsilon`$.

The protocol works as follows. Parties hold shares $`a_+,a_-`$ with $`a_++a_-=t`$, and both know $`M=M(t)`$. Party $`\varsigma`$ announces its share of each input outside $`R_\varsigma`$ and of each edge leaving $`R_\varsigma`$. XOR gates, affine gates and forks act on shares separately, so regions may overlap on them.

An AND gate lies outside some $`R_\varsigma`$. By induction, both parties know $`\varsigma`$'s shares outside $`R_\varsigma`$. So the other party can compute the gate's actual value and take it as its share, while $`\varsigma`$ takes 0. This is why the regions must not share an AND gate.

At the end, both parties also announce their shares of the output and of each node $`v`$ feeding an inner gate with non-constant $`\alpha`$. The shares of the nodes $`v`$ certify $`M(t)=M`$, and the output shares fix the value of $`f`$. As a result, a cross pair $`(a_+,a'_-)`$ in the same part also has sum in $`T`$ with the same $`M`$. That is what makes the parts genuine products $`A_+\times A_-`$ on which $`f`$ is constant.

These final announcements cost nothing, for a reason the paper states in a single clause. Fix $`a_{-\varsigma}`$, $`M`$ and the output value. A non-constant affine $`\alpha`$ of one bit is $`v`$ or $`v+1`$, so the value of $`v`$ is pinned down by whether $`x\in M`$. Hence $`\varsigma`$'s share of $`v`$ is determined.

Order the announcements so that each code is fixed by what came before. Then Kraft's inequality gives $`\sum_{\text{parts}}2^{h-n}\le1`$, and the counting fact shows that parts with $`|A_\varsigma|<2^{h-\eta n/4}`$ are rare.

### 4d. Compressing AND wires (Lemmas 9.3 and 9.4)

Process the AND gates in order. The *rank* $`r\in\{0,1,2\}`$ of a gate is how much its two arguments increase the span of linear parts, so the ranks sum to $`F`$.

For rank 1, arrange that $`z`$'s linear part lies in the earlier span. Either swap $`y`$ and $`z`$, or replace $`z`$ by $`y+z+1`$, which leaves $`yz`$ unchanged because $`y\cdot y=y`$. Set $`\bar\pi=\pi,\ z/2,\ 1/4`$ for ranks $`0,1,2`$. Under uniform inputs, $`\bar\pi`$ is the conditional expectation of the gate's output $`\pi=yz`$ given the earlier linear parts: an argument with a new linear direction is a fresh fair coin.

The *coded* edges are both inputs of a rank-0 gate, the $`z`$-edge of a rank-1 gate, and the outgoing edge of each top gate that does not enter an AND gate. Lemma 9.3 says each piece contains at most one coded edge. An edge leaving an inner gate carries a linear part containing a private input $`x`$, which makes that argument "new," so its edge is not coded.

> **Lemma 9.4.** There are codes, trivial off the coded edges, such that all but $`2^{n-\varepsilon n}`$ strings in $`T`$ satisfy $`\sum_e(1-\ell_e(t))\ge0.126n+0.0496(W-2n)`$. All code lengths are at most 4, and at least $`1/2`$ except on edges leaving children.

The proof is a telescoping potential argument. Each AND gate gets weights $`(w_0,w_1)`$ from Table 1, interpolated as $`w_x=w_0^{1-x}w_1^x`$. Let $`Y_y=\kappa=1.035`$ for an external argument and $`Y_y=w_\pi(\text{child})`$ for an argument from a child, and similarly $`Z_z`$. Set $`\lambda=1.019`$. The finitely many inequalities (9.2) say that the numbers $`Y_yZ_z/(4w_{yz})`$ for rank 0, $`\kappa\lambda Z_z/(2w_{z/2})`$ for rank 1, and $`\kappa^2\lambda^2/w_{1/4}`$ for rank 2 are sub-probabilities. Using them as code distributions, the edges into a rank-$`r`$ gate save at least $`\log(\lambda^rY_yZ_z/w_{\bar\pi})`$ bits.

Sum over all gates. Each child's $`\log w_{\pi}`$ appears once in its parent's term (as $`Y`$ or $`Z`$) and once negatively as $`-\log w_{\bar\pi}`$ in its own term. Each top gate's $`\log w_\pi`$ is paid back by its outgoing coded edge, whose code gives $`\pi`$ probability $`w_\pi/2`$ (Table 1's top-gate pairs sum to 2). What remains is
```math
W\log\kappa+F\log\lambda-6\sqrt n+\Delta,\qquad\Delta=\sum_{\text{AND gates}}(\pi-\bar\pi)\log\frac{w_1}{w_0},
```
because $`\log w_x`$ is linear in $`x`$. Here $`\Delta`$ is a martingale with bounded increments, so Azuma–Hoeffding makes $`\Delta<-2\cdot10^{-4}n`$ exponentially unlikely. The map $`t\mapsto t^{M(t)}`$ is at most $`2^{3\varepsilon n}`$-to-one, which transfers this from uniform inputs to $`T`$. Finally $`\log\kappa>0.0496`$, $`2\log\kappa+\log\lambda>0.1264`$, and $`F>(1-\eta)n`$.

A worked check of one entry. Take a rank-0 top gate with no children, $`(w_0,w_1)=(1.25,0.75)`$. Then
```math
\sum_{y,z}\frac{\kappa^2}{4w_{yz}}=\frac{1.0712}{4}\Bigl(\frac{3}{1.25}+\frac1{0.75}\Bigr)\approx0.9998\le1.
```
The paper says the full table is checked by code/check.py. I verified several entries by hand, and some are tight to about $`3\times10^{-4}`$.

### 4e. Choosing the regions: shared XOR clusters (Lemma 9.6)

On the tree, a *boundary vertex* has exactly one neighbor of the other color. A *pair* is two adjacent boundary vertices of the same color. A *star* is a center together with three boundary neighbors, all of one color. Flipping a star or pair does not change the cut size.

Proposition 9.5, *cited* from [Cla26a], selects stars and pairs invariantly, with no selected cluster adjacent to one of the other color. Each vertex is a center of a selected star of color $`\varsigma`$ with probability $`s_\varsigma`$ ($`s_+=0.00094`$, $`s_-=0.00075`$), and each edge is a selected pair of color $`\varsigma`$ with probability $`s^*=0.00169`$.

To build $`\tilde R_\varsigma`$, start from color class $`\varsigma`$. Add selected clusters of color $`-\varsigma`$ whose boundary vertices are affine gates (set $`X`$) and whose center, if any, is a fork (set $`C`$). Remove clusters of color $`\varsigma`$ whose boundary is in $`C`$ and whose center, if any, is in $`X`$. Then transfer $`\tilde R_+`$ and the complement of $`\tilde R_-`$ by Lemma 7.2 with the same uniforms. Nothing is moved on $`O`$ (AND gates and the root), so the two indicators agree there and the transferred $`R_\pm`$ are disjoint on $`O`$.

The gain per move is worked out concretely as follows. With signs $`\sigma_v=-1`$ on forks and $`+1`$ otherwise, twice the hidden bits is $`\sum_{v\in R}\sigma_v`$ minus the number of edges leaving $`R`$.

- Moving a boundary vertex alone changes this by $`+1`$ for $`\sigma`$, $`+1`$ for its formerly cut edge, and $`-2`$ for two newly cut edges, a total of 0.
- Moving a center alone changes it by $`-1-3=-4`$.
- Each edge between two moved vertices was wrongly counted as newly cut from both sides, so it adds back $`+2`$.

A pair gains $`0+0+2=2`$. A star gains $`0\cdot3-4+3\cdot2=2`$. Moves of different colors are never adjacent, so every move gains at least 2.

Counting expected moves gives Lemma 9.6(c). The identity $`3|X|-2e_{XX}-e_{XO}=e_{XC}=3|C|-2e_{CC}-e_{CO}`$ turns that count into $`(3s_{-\varsigma}-s_\varsigma)|X|+(3s_\varsigma-s_{-\varsigma})|C|-s^*|\partial O|`$. I re-derived this identity. Parts (a)–(b) control how far the moves can lower the charges. For every edge, $`c_e\ge 2P`$. When $`u`$ or $`v`$ lies in $`O`$, the charge $`P_{uv}`$ drops from $`\nu/2`$ by at most $`s^*`$, so $`P_{uv}\ge P=\nu/2-s^*=0.03837`$.

Note that $`P_{uv}`$ is an upper bound on $`\Pr[u\in R_\varsigma,\ v\notin R_\varsigma]`$, not a lower bound. The count charges each wire $`P_{uv}`$ times its code length. The floor $`P_{uv}\ge P`$ at AND gates is what lets compression act. Rescaling the code to length $`1-(1-\ell)P/P_{uv}`$ gives a valid code because $`P/P_{uv}\le1`$. It turns the charge $`P_{uv}`$ into a saving of $`P(1-\ell)`$ in the count.

### 4f. Adding up (Section 9.5)

Fix $`\varsigma`$ and a good $`t`$. For each piece $`uv`$, there are two cases.

- *No inner gates ($`k=0`$).* Put the interior with $`u`$. Give the edge into $`v`$ the code length $`1-(1-\ell)P/P_{uv}`$. This is a valid code by convexity of $`2^{-x}`$, and it collects $`P(1-\ell)`$ of the Lemma 9.4 saving.
- *Inner gates ($`k\ge1`$).* Put the interior in $`R`$ if either end is in $`R`$, and use trivial codes.

Either way the piece contributes at least (9.3):
```math
\frac{\iota p_u+p_v-c_e}{2}+P(1-\ell)+k(\rho_\varsigma+0.001).
```
Summing uses $`\sum_e(\iota p_u+p_v)=\sum_v\sigma_vp_v`$, since the coefficient of $`p_v`$ is in-degree minus out-degree. It also uses Lemma 9.6(c), Lemma 9.3, (9.1), and the counts $`|X|=S-I-W+D`$, $`|C|=S-2n+I`$, $`\sum\sigma_v=2(n-I)`$, $`|E(G)|=3(S-n)`$. The inner-gate terms cancel exactly against $`\rho\sum\sigma_v/2=\rho(n-I)`$. The result is
```math
\mathbb E h_R(t)\ge\bigl(0.49999-\tfrac32\cdot4.23\,\nu+0.126P+0.00357-\eta\bigr)n>3\cdot10^{-5}n.
```
Here $`0.49999`$ is the balance of the cut, $`\tfrac32\cdot4.23\,\nu`$ the cut cost, $`0.126P`$ the AND compression, and $`0.00357`$ the XOR moves. I get about $`3.2\cdot10^{-5}n`$.

Each piece's contribution lies in $`[-4,2]`$, and each random variable touches at most $`2^{2^{18}+254}`$ pieces. A read-$`k`$ Hoeffding bound (Finner; Gavinsky–Lovett–Saks–Srinivasan) then gives $`\Pr[h_R(t)<\eta n/2]\le\exp(-2^{-d-40}n)`$. This is at most $`2^{-2\sqrt n}`$ once $`n\ge2^{524900}`$, which is where the astronomical threshold comes from. Averaging over $`t`$ and $`\varsigma`$ fixes one pair $`(R_+,R_-)`$ satisfying Lemma 9.2.

## What is proved here and what is cited

Proved in the paper are the following: the reduction to decompositions, the kernel construction, Lemma 6.3, the transfer lemma (reproduced from [Cla26a]), Theorem 8.1, and all of Section 9. Cited without proof are:

- Propositions 7.4 and 9.5, the numerical cut rule and the star/pair selection, both computer-assisted in [Cla26a];
- the existence of an explicit sumset extractor ([CL22]);
- Azuma–Hoeffding and read-$`k`$ tail bounds;
- the machine check of Table 1.

The paper also mentions Lean formalizations, which I did not inspect.

## Notes for careful readers

- **Section 9.5, Step 1, case $`k\ge1`$.** The argument needs $`\ell\ge1/2`$, but Lemma 9.4 guarantees that only off edges leaving children. I supplied the missing reason. An edge leaving a child goes directly into its parent AND gate, so it forms a piece with no inner vertices. Hence the coded edge of a piece with $`k\ge1`$ never leaves a child.
- **Section 9.5, Step 1, case $`k=0`$.** The new length $`1-(1-\ell)P/P_{uv}`$ must be nonnegative for the bound $`-\Pr[\cdot]\,L\ge-P_{uv}L`$ to hold. This follows because $`\ell\ge0`$ and $`P_{uv}\ge P`$, and coded edges always have an endpoint in $`O`$ (they enter an AND gate or leave a top gate). The paper uses this without saying so.
- **Lemma 9.6, Step 2.** The claim that an edge lies in a move with probability at most $`s^*`$ needs a case analysis on the labels, which I supplied.
  - If both ends are in $`X`$, only an add-pair of color $`-\varsigma`$ applies.
  - If both ends are in $`C`$, only a remove-pair applies.
  - If one end is in $`C`$ and the other in $`X`$, only a star centered at the $`C`$ end (probability $`s_{-\varsigma}`$) or at the $`X`$ end (probability $`s_\varsigma`$) applies.

  The "by symmetry, probability 1/2" step is also fine: the move's eligibility depends only on labels outside the two branches being swapped, and the selection is automorphism-invariant.
- **Lemma 9.6, Step 3.** "Expected change at one lift of each vertex and edge" relies on deck invariance to assign each move's gain to its vertices and internal edges. A center is charged $`-4`$ and each internal edge $`+2`$; summing over edges of $`G`$ gives $`3\Pr[\text{center}]`$ per vertex. The paper states this in one sentence. I checked that the bookkeeping closes, and that moves sharing a boundary vertex (but not an edge) are harmless.
- **Lemma 9.2, cost of the final announcements.** Why the announced shares of the nodes $`v`$ cost no hidden bits is stated only implicitly. The explanation is the one given in 4c above: given $`M`$, the value of $`v`$ is fixed whenever $`\alpha`$ is non-constant.
- **Tight constants.** The margins are very small.
  - $`0.0496P\approx0.001903`$ against $`0.0019`$.
  - The final $`\mathbb E h_R\approx3.2\cdot10^{-5}n`$.
  - Several entries of (9.2): the rank-0 top gate with no children gives about 0.9998; the rank-1 top gate with a reversed $`(1.34,0.64)`$ child gives about 0.9998; the rank-2 top gate has $`\kappa^2\lambda^2\approx1.1123`$ against $`w_{1/4}\approx1.1136`$.

  I verified these by hand, but not every row of Table 1 in every orientation. The statement relies on the cited program for the rest.
- **Lemma 9.4, interval length.** The martingale increments lie in an interval of length about $`1.07`$, not 2. The paper's 2 is conservative and harmless.
- **Lemma 6.3, third case.** I did not check in full detail that appending a gate always increases $`\sum\min(k,2)`$ without creating new redundancy.
- **Cited results.** The entire numerical gain depends on Propositions 7.4 and 9.5 from [Cla26a]. Those are not proved in this paper, and I could not check them.

I found no outright errors. This list is not a verification of the proof.
