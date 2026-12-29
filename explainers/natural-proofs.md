<!-- {"key": "upload-5866e265ab9a", "title": "Natural Proofs", "authors": "Alexander A. Razborov, Steven Rudich", "summary": "If a circuit lower bound proof against P/poly rests on a property of Boolean functions that holds for a noticeable fraction of all functions and is easy to test from the truth table, then every pseudo-random generator in P/poly can be broken in subexponential size. The main idea is that such a property is itself a test separating random functions from pseudo-random ones, and that shrinking the input length of the pseudo-random function relative to its key makes this test cheap enough to matter.", "paper_url": "", "date": "2026-12-29", "model": "claude-opus-5-6"} -->
# Natural Proofs

Alexander A. Razborov, Steven Rudich

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is proved

The paper asks why known methods have not shown that some explicit function lacks polynomial-size circuits. It isolates a feature shared by the known arguments against nonmonotone circuits, calls proofs with this feature *natural*, and shows that natural proofs cannot succeed against general circuits unless strong pseudo-random generators do not exist.

The central result is Theorem 4.1. It uses one definition from cryptography. A generator is a map $`G_k:\{0,1\}^k\to\{0,1\}^{2k}`$. Its *hardness* $`H(G_k)`$ is the least $`S`$ for which some circuit $`C`$ of size at most $`S`$ satisfies
```math
\bigl|\mathbf P[C(G_k(\mathbf x))=1]-\mathbf P[C(\mathbf y)=1]\bigr|\ \ge\ 1/S ,
```
where $`\mathbf x`$ is uniform on $`\{0,1\}^k`$ and $`\mathbf y`$ is uniform on $`\{0,1\}^{2k}`$ (page 30). As in the paper, bold letters are random.

> **Theorem 4.1.** There is no lower bound proof which is P/poly-natural against P/poly, unless $`H(G_k)\le 2^{k^{o(1)}}`$ for every pseudo-random generator $`G_k:\{0,1\}^k\to\{0,1\}^{2k}`$ in P/poly.

Many researchers believe that generators of hardness $`2^{k^{\varepsilon}}`$ exist for some fixed $`\varepsilon>0`$. Under that belief, no natural proof can show that SAT, or any other function, needs superpolynomial circuits. The theorem does not say that such lower bounds are false or unprovable. It says that a proof of one must avoid a specific and common shape.

## What a natural proof is

Let $`F_n`$ be the set of all Boolean functions on $`n`$ variables. View $`f_n\in F_n`$ as its truth table, a string of $`N=2^n`$ bits. A *combinatorial property* is a choice of a set $`C_n\subseteq F_n`$ for each $`n`$.

A proof that an explicit function $`g_n`$ is hard typically names some property $`C_n`$, shows that every function with the property is hard, and shows that $`g_n`$ has it. The definition (Sections 2.1 and 2.2) concerns this property. Let $`\Gamma`$ and $`\Lambda`$ be complexity classes and $`\delta_n`$ a density. The property is $`\Gamma`$-natural with density $`\delta_n`$ if some subset $`C_n^*\subseteq C_n`$ satisfies two conditions:

- **Constructivity.** Given the $`2^n`$-bit truth table of $`f_n`$, deciding whether $`f_n\in C_n^*`$ is in $`\Gamma`$.
- **Largeness.** $`|C_n^*|\ge\delta_n\,|F_n|`$.

It is *useful against* $`\Lambda`$ if any sequence $`\{f_n\}`$ with $`f_n\in C_n`$ for infinitely many $`n`$ lies outside $`\Lambda`$.

The default values are $`\Gamma=P`$, $`\Lambda=`$ P/poly and $`\delta_n=2^{-O(n)}`$. Theorem 4.1 allows the larger class $`\Gamma=`$ P/poly. Both conditions are measured against $`N`$, not $`n`$. Constructive means polynomial in $`N`$, hence time $`2^{O(n)}`$, and large means density at least $`1/N^{O(1)}`$.

Neither condition can be dropped.

- **Without constructivity,** let $`C_n`$ be all functions of circuit complexity greater than $`n^{\log n}`$. This is useful by definition, and it is large because almost all functions are that hard. It is the property behind the counting argument (page 26). Nothing is known that tests it in time polynomial in $`N`$.
- **Without largeness,** let $`C_n=\{g_n\}`$, where $`g_n`$ needs superpolynomial circuits for all large $`n`$. A circuit of size $`O(N)`$ tests membership by comparing the input with a stored copy of the truth table. The property is useful, but it contains one function out of $`2^{2^n}`$.

So natural proofs are the ones whose notion of hardness is both checkable and typical.

## The obvious approach, and where it fails

A natural property accepts a noticeable fraction of random functions and rejects every function with small circuits. A pseudo-random function generator produces functions that have small circuits and look random. The property should therefore distinguish the two, which should contradict pseudo-randomness.

The difficulty is the running time of the distinguisher. It reads a whole truth table and has size $`2^{O(n)}`$. The usual definition of a pseudo-random function considers adversaries of size polynomial in $`n`$, so this one is far outside its scope. If the secret key has length $`k=n`$, an adversary of size $`2^{O(n)}`$ may be able to try every key, and defeating such a function contradicts nothing.

## The idea

The key length and the input length do not have to be equal. Take a key of length $`k`$ and functions on only $`n=\lceil k^{\varepsilon}\rceil`$ input bits, for a small constant $`\varepsilon`$.

Since $`k\le n^{1/\varepsilon}`$, a circuit of size polynomial in $`k`$ is still of size polynomial in $`n`$, so the pseudo-random functions remain in P/poly and the natural property must reject them. The distinguisher has size $`2^{O(n)}=2^{O(k^{\varepsilon})}`$, which is subexponential in the key length. It therefore breaks a generator that was supposed to resist attacks of that size. Because $`\varepsilon`$ can be any positive constant, no generator in P/poly can have hardness $`2^{k^{\varepsilon'}}`$ for a fixed $`\varepsilon'>0`$.

This also shows why the hypothesis concerns *subexponential* hardness. The key length must stay polynomial in $`n`$, and the attack costs $`2^{O(n)}`$. If the generator were only known to have hardness $`k^{\log k}`$, we would need $`n`$ below roughly $`\log^2 k`$. Then $`k`$ would be superpolynomial in $`n`$, and the functions would no longer be guaranteed to lie in P/poly.

## The proof

Suppose a property $`C_n`$ is P/poly-natural with density $`2^{-O(n)}`$ and useful against P/poly. Fix a generator $`G_k`$ in P/poly and a constant $`\varepsilon>0`$. The goal is a circuit of size $`2^{O(k^{\varepsilon})}`$ that breaks $`G_k`$ with advantage $`2^{-O(k^{\varepsilon})}`$.

**Step 0: simplify the property.** We may assume $`C_n^*=C_n`$. A subset of a useful property is useful, so replacing $`C_n`$ by $`C_n^*`$ keeps usefulness and gives constructivity and largeness directly.

**Step 1: build pseudo-random functions from the generator.** The construction is that of Goldreich, Goldwasser and Micali [12], with $`n=\lceil k^{\varepsilon}\rceil`$. Let $`G_0(x)`$ and $`G_1(x)`$ be the first and last $`k`$ bits of $`G(x)`$. For $`y\in\{0,1\}^n`$ put
```math
G_y = G_{y_n}\circ G_{y_{n-1}}\circ\cdots\circ G_{y_1},
\qquad f(x)(y)=\text{the first bit of } G_y(x).
```

Picture a complete binary tree of height $`n`$. The root carries the key $`x`$. A node carrying $`z`$ gives $`G_0(z)`$ to one child and $`G_1(z)`$ to the other. The input $`y`$ selects a path from the root to a leaf, and the output is the first bit of the leaf's string. Each key $`x`$ thus defines a function $`f(x)\in F_n`$.

**Step 2: the property separates these functions from random ones.** Computing $`f(x)(y)`$ takes $`n`$ evaluations of $`G`$, so it has circuits of size polynomial in $`k`$, and hence in $`n`$. This bound is the same for all keys, because the key is simply wired into one circuit.

Usefulness now implies that for all large $`k`$, no key $`x`$ gives $`f(x)\in C_n`$. Suppose instead that there were bad keys for infinitely many $`k`$. Each $`n`$ arises from finitely many $`k`$, so bad keys would occur for infinitely many $`n`$. Choose one bad function for each such $`n`$ and the zero function for every other $`n`$. This sequence is in P/poly but meets $`C_n`$ infinitely often, contradicting usefulness.

So $`C_n`$ accepts $`f(\mathbf x)`$ with probability $`0`$. By largeness it accepts a uniformly random $`\mathbf f_n\in F_n`$ with probability at least $`2^{-O(n)}`$. This is inequality (3) of the paper:
```math
\bigl|\mathbf P[C_n(\mathbf f_n)=1]-\mathbf P[C_n(f(\mathbf x))=1]\bigr|\ \ge\ 2^{-O(n)} .
```
By constructivity, this test has circuit size $`2^{O(n)}`$.

**Step 3: move from random to pseudo-random one node at a time.** We have a test for whole functions and want a test for a single output of $`G`$. The tool is a hybrid argument, a chain of distributions in which neighbours differ by one use of $`G`$.

List the $`2^n-1`$ internal nodes of the tree as $`v_1,v_2,\dots`$, with every child before its parent. Let $`T_i`$ be the forest formed by $`v_1,\dots,v_i`$ and all the leaves. Place an independent uniform string $`\mathbf x_v\in\{0,1\}^k`$ at each root $`v`$ of $`T_i`$, and use $`G_0,G_1`$ to push strings down from the roots to the leaves. Let $`\mathbf f_{i,n}(y)`$ be the first bit of the string arriving at leaf $`y`$.

At the two ends of the chain:

- In $`T_0`$ every leaf is its own root, so all output bits are independent and uniform. Thus $`\mathbf f_{0,n}`$ is a uniformly random function.
- In $`T_{2^n-1}`$ the only root is the root of the whole tree. Thus $`\mathbf f_{2^n-1,n}`$ is $`f(\mathbf x)`$.

The total gap of $`2^{-O(n)}`$ is spread over $`2^n-1`$ steps. By the triangle inequality some $`i`$ satisfies
```math
\bigl|\mathbf P[C_n(\mathbf f_{i,n})=1]-\mathbf P[C_n(\mathbf f_{i+1,n})=1]\bigr|\ \ge\ \frac{2^{-O(n)}}{2^n-1}\ =\ 2^{-O(n)} .
```
Dividing by $`2^n`$ is affordable only because losses of size $`2^{O(n)}`$ are already allowed.

**The case $`n=2`$.** The leaves are $`00,01,10,11`$. Let $`v_1`$ be the parent of $`00,01`$, let $`v_2`$ be the parent of $`10,11`$, and let $`v_3`$ be the root.

- $`\mathbf f_0`$ uses four independent strings, one at each leaf.
- $`\mathbf f_1`$ replaces the strings at $`00,01`$ by the two halves of $`G(\mathbf x_{v_1})`$.
- $`\mathbf f_2`$ does the same for $`10,11`$, using $`G(\mathbf x_{v_2})`$.
- $`\mathbf f_3`$ replaces the independent pair $`(\mathbf x_{v_1},\mathbf x_{v_2})`$ by the two halves of $`G(\mathbf x_{v_3})`$.

Every step replaces one uniform $`2k`$-bit string by one output of $`G`$.

**Step 4: turn one step of the chain into an attack on $`G`$.** Compare $`T_i`$ with $`T_{i+1}`$. Let $`v',v''`$ be the children of $`v_{i+1}`$. They precede it in the list or are leaves, and their parent is not yet in $`T_i`$, so both are roots of $`T_i`$. The two distributions differ only here:

- in $`\mathbf f_{i,n}`$, the pair at $`(v',v'')`$ is $`(\mathbf x_{v'},\mathbf x_{v''})`$, which is $`2k`$ uniform bits;
- in $`\mathbf f_{i+1,n}`$, the pair is $`G(\mathbf x_{v_{i+1}})`$.

All other roots carry the same independent strings in both. The gap is an average over those strings, so some fixed choice of them keeps a gap at least as large in absolute value. Fix that choice.

Now define a circuit $`D`$ on $`2k`$-bit inputs. Given $`z`$, it places the two halves of $`z`$ at $`v'`$ and $`v''`$, pushes strings down to the leaves below them, and reads off those truth-table bits. The remaining truth-table bits are constants, since their strings are fixed. Finally $`D`$ applies $`C_n`$ to the completed table. By construction,
```math
\bigl|\mathbf P[D(G(\mathbf x))=1]-\mathbf P[D(\mathbf y)=1]\bigr|\ \ge\ 2^{-O(n)} .
```

**Step 5: count.** Pushing strings down uses fewer than $`2^n`$ evaluations of $`G`$, each of size polynomial in $`k`$. Applying $`C_n`$ costs $`2^{O(n)}`$. The size of $`D`$ is therefore $`2^{O(n)}\cdot k^{O(1)}=2^{O(k^{\varepsilon})}`$, and its advantage is $`2^{-O(k^{\varepsilon})}`$. Hence $`H(G_k)\le 2^{O(k^{\varepsilon})}`$ for all large $`k`$.

This holds for every constant $`\varepsilon>0`$, which is what $`H(G_k)\le 2^{k^{o(1)}}`$ means. This proves Theorem 4.1.

Each hypothesis has a definite role. Usefulness makes the acceptance probability zero on pseudo-random functions, largeness makes it noticeable on random ones, and constructivity bounds the size of the attack. That $`G`$ is in P/poly is used twice: it puts the functions $`f(x)`$ within reach of usefulness (Step 2), and it keeps the evaluations of $`G`$ inside the attack cheap (Step 5).

## How general the definition is

The paper does not claim that its definition covers every possible proof. Three separate questions are involved.

**Which proofs it covers.** The phrase "natural proof" is deliberately informal: the proof must contain the property "more or less explicitly" (page 25). The theorems are precise because they concern only the existence of natural *properties*. The definition is generous in one respect, since only a subset $`C_n^*`$ has to be large and constructive. Smolensky's argument shows why this matters (Section 3.2.1). Its evident property is that $`f_n`$ is not well approximated by a low-degree polynomial over $`\mathbb Z_3`$. The authors do not know how to test this efficiently, but they find a subproperty, stated through the dimension of a linear space, that is large and testable in $`NC^2`$.

Some arguments fall outside. Unlimited counting and diagonalization are not covered, and the authors say their results have nothing to say about the future of these methods. Lower bounds for monotone circuits are not covered either, because no good analogue of largeness is known there (page 26).

**How far the parameters stretch.** The proof uses only inequality (3) and the size of the test, so the default values have slack.

- *The test.* Theorem 4.4 extends the result to tests of size quasi-polynomial in $`N`$, that is $`2^{n^{O(1)}}`$. The attack then has size $`2^{k^{O(\varepsilon)}}`$, and $`\varepsilon`$ is still arbitrary.
- *The density.* The same calculation tolerates densities as small as $`2^{-n^{O(1)}}`$. The paper does not state this.
- *The circuit class.* The argument applies to any $`\Lambda`$ containing pseudo-random functions secure against $`\Gamma`$ (page 31). Theorem 4.3 is an unconditional instance: no $`AC^0`$-natural proof works against $`AC^0[2]`$. It relies on a generator derived from Nisan's work [22].

The first two extensions cannot go much further. The following two examples are not in the paper.

- *Larger tests.* The property "circuit complexity greater than $`n^{\log n}`$" can be tested by trying all smaller circuits, with size $`2^{n^{O(\log n)}}`$. At that test size a large and useful property exists unconditionally.
- *Smaller densities.* Let $`m=\lceil\log^2 n\rceil`$ and let $`g_m`$ be a function on $`m`$ bits of nearly maximal circuit complexity, which is about $`n^{\log n}`$ up to small factors. Let $`C_n`$ contain every $`f`$ that agrees with $`g_m`$ when its first $`n-m`$ inputs are zero. A small circuit for $`f`$ would give one for $`g_m`$, so $`C_n`$ is useful. It is testable in size $`O(N)`$ with $`g_m`$ stored, and its density is $`2^{-2^m}`$, roughly $`2^{-n^{\log n}}`$.

So test size and inverse density of the form $`2^{n^{O(1)}}`$ are close to the limit of what a theorem of this kind can rule out.

**Why one should expect the two conditions to hold.** For constructivity, the authors offer only experience: the properties used in known proofs are decidable in time $`2^{O(n)}`$ (pages 25 and 26). For largeness they prove something. A *formal complexity measure* $`\mu`$ assigns integers to functions, with value at most $`1`$ on literals and with $`\mu(f\vee g)`$ and $`\mu(f\wedge g)`$ both at most $`\mu(f)+\mu(g)`$. Such a $`\mu`$ bounds formula size from below.

> **Theorem 5.1(a).** If $`\mu(f)=t`$ for some $`f\in F_n`$, then $`\mu(g)\ge t/4`$ for at least a $`1/4`$ fraction of all $`g\in F_n`$.

The proof is short. For any $`g`$,
```math
f=\bigl(g\wedge(\neg g\oplus f)\bigr)\vee\bigl(\neg g\wedge(g\oplus f)\bigr),
```
because where $`g=1`$ the first part equals $`f`$ and the second is $`0`$, and where $`g=0`$ the reverse holds. If $`g`$ is uniformly random, each of the four functions $`g,\ \neg g\oplus f,\ \neg g,\ g\oplus f`$ is uniformly random. Suppose fewer than $`1/4`$ of all functions had $`\mu\ge t/4`$. By the union bound, some $`g`$ would make all four measures less than $`t/4`$, and then $`\mu(f)<t`$, a contradiction.

A measure that certifies one hard function therefore certifies many, and largeness is automatic for such proofs. Part (b) of the theorem gives a weaker bound for a $`1-\varepsilon`$ fraction of functions. Its proof (pages 33 and 34) is not reproduced here.

## What else the paper does

Section 3 goes through known lower bounds and exhibits a natural property for each. Section 4.1 gives an unconditional variant for the discrete logarithm (Theorem 4.5, stated for half-exponential size bounds, and Corollary 4.6, which is the instance quoted here): no large, P/poly-constructive property useful against sufficiently large circuits, for instance against $`\bigcap_{\varepsilon>0}\mathrm{SIZE}(2^{n^{\varepsilon}})`$, can contain infinitely many of the functions $`B_{p,g}`$. If the discrete logarithm were that hard, the Blum–Micali generator [9] built from it would be hard, and the attack above would break it. These parts are only summarized here.

## Notes for careful readers

**Arguments supplied here that the paper leaves out**

- Proof of Theorem 4.1, page 30: the paper says $`f(x)\notin C_n`$ "for any fixed $`x`$" and sufficiently large $`k`$. Inequality (3) needs one threshold on $`k`$ that works for all keys at once. Step 2 derives it by choosing a sequence of bad keys.
- Same proof, page 30: the reduction to $`C_n^*=C_n`$ is stated without a reason. Step 0 gives one.
- Same proof, page 31: the size of the final distinguisher, including the evaluations of $`G`$ and the constant truth-table bits, is not spelled out. Steps 4 and 5 do so.
- The remark on densities $`2^{-n^{O(1)}}`$ and the two examples limiting the parameters are additions, not claims of the paper.

**Apparent slips**

- Proof of Theorem 4.1, page 31: the sentence defining $`h(i,y)`$ appears to have lost some text, and $`\mathbf f_{i,n}`$ is used without being defined. The likely intended reading is that $`h(i,y)`$ is the distance between $`v_i(y)`$ and $`y`$, and that $`\mathbf f_{i,n}(y)`$ is the first bit of $`G_{i,y}(\mathbf x_{v_i(y)})`$. Step 3 uses this reading.
- Same proof, page 30: the generator is taken to be polynomial-time computable, while the theorem allows any generator in P/poly. Only polynomial-size circuits are used, so the proof covers the stated theorem.
- Section 3.2.1, page 28: after definition (2), the number of representable functions is printed as $`3^{N(1/2)-w}`$. Definition (2) gives $`3^{N(1/2+\varepsilon)-w}`$, and the counting argument needs the $`\varepsilon`$.
- Proof of Theorem 5.1, page 33: a displayed assumption has denominator $`(+\log(1/\varepsilon))^2`$. It should presumably be $`(n+\log(1/\varepsilon))^2`$.

**Points not verified**

- The sentence after Theorem 4.1 speaks of "$`2^{n^{\varepsilon}}`$-hard functions" without defining them. If this means generators of that hardness, as on page 26, the sentence follows at once. If it means one-way functions, a further conversion to generators is needed, which the paper does not cite at that point.
- Theorem 4.2, page 31, is said to follow from "an easy analysis" of Nisan's generator. That analysis is not given and was not checked here, and Theorem 4.3 depends on it.
- The proof of Theorem 4.5 relies on an extension of Theorem 3 of [9] that the paper calls easy to check. It was not checked here.
