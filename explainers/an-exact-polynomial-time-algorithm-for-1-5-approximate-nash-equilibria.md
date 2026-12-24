<!-- {"key": "upload-32196e6a64d1", "title": "An Exact Polynomial-Time Algorithm for 1/5-Approximate Nash Equilibria in Bimatrix Games", "authors": "No author line in the PDF; the work is attributed to the Cogentic framework (harness built by Yang Cai, Vineet Gupta, Yanchen Jiang, Christopher Liaw, Aranyak Mehta, Grigoris Velegkas, Di Wang)", "summary": "The paper claims a deterministic algorithm that outputs an exact 1/5-approximate Nash equilibrium of any rational [0,1]-bimatrix game in time poly(L). After a zero-sum screen, the algorithm runs a constant (but astronomically large) number of linear-programming steps on a multi-scale exponential average of row strategies anchored to a maximin strategy. If it never halted, the dual certificates would solve an integral-inequality (\"Volterra\") system, and the paper shows that system infeasible by reducing it, with Fourier and Fundamental-Theorem-of-Calculus averaging, to a three-variable inequality certified by exact algebra.", "paper_url": "", "date": "2026-12-24", "model": "claude-opus-5-5"} -->
# An Exact Polynomial-Time Algorithm for 1/5-Approximate Nash Equilibria in Bimatrix Games

No author line in the PDF; the work is attributed to the Cogentic framework (harness built by Yang Cai, Vineet Gupta, Yanchen Jiang, Christopher Liaw, Aranyak Mehta, Grigoris Velegkas, Di Wang)

*An AI-written explainer of an uploaded PDF, whose authorship has not been checked. It has not been checked by a person and may contain mistakes.*

<!-- body -->

## What is claimed, and why one would want it

A bimatrix game has payoff matrices $`R, C \in [0,1]^{m\times n}`$ for the row and column player. A mixed profile is $`(x,y) \in \Delta_m \times \Delta_n`$. The paper measures quality by the regrets (eq. (1.1)):
```math
f_1(x,y) = \max_i e_i^\top R y - x^\top R y,\qquad f_2(x,y) = \max_j x^\top C e_j - x^\top C y,
```
and $`f = \max\{f_1,f_2\}`$. A profile is an $`\epsilon`$-NE if $`f(x,y)\le \epsilon`$.

Computing an exact NE is PPAD-hard (standard background, not stated in the paper). Under an exponential-time hypothesis for PPAD, some constant $`\epsilon^*`$ cannot be achieved in polynomial time (Rubinstein [11]). The best polynomial-time constants previously proved are $`1/3+\delta`$ (Deligkas et al. [4]) and, per the paper's citation, about $`0.3095+\delta`$ (Li and Li [8]). The paper claims:

> **Theorem 1.1.** There is a deterministic algorithm MaximinKiteNE that, given a rational game $`G=(R,C)`$ with entries in $`[0,1]`$ and total encoding length $`L`$, runs in time $`\mathrm{poly}(L)`$ and outputs a rational profile of encoding length $`\mathrm{poly}(L)`$ with $`f(x^{\mathrm{out}},y^{\mathrm{out}})\le 1/5`$.

Two remarks on the form of the claim. First, "exact" means no additive $`\delta`$. Corollary 1.2 restates the result as a "PTAS at threshold $`1/5`$", which is the paper's own terminology and not the usual meaning of PTAS. Second, the polynomial bound hides a constant of extraordinary size. The algorithm may perform up to $`T_1 = 40\cdot 2^{54}\cdot 64^{K_1-1}+1`$ kite-LP solves (plus two zero-sum LPs), with $`K_1 = 3\cdot 2^{56}`$. That is roughly $`2^{1.3\cdot 10^{18}}`$ iterations: constant in $`L`$, but not a usable algorithm. The paper acknowledges this (Remark 1.3).

If correct, this would improve substantially on the known constants. It is therefore worth being clear about which parts are routine, which are checkable, and which are the heavy lifting. I return to this at the end.

## Two elementary tools

**The kite trick (Lemma 2.3(a)).** For $`s\in(0,1/2)`$, define the region
```math
\mathcal K_s = \{(r_1,r_2)\ge 0 : (1-s)r_1 + s r_2 \le s,\ \ s r_1 + (1-s) r_2 \le s\}.
```
At $`s=1/5`$ these constraints read $`4r_1 + r_2\le 1`$ and $`r_1+4r_2\le 1`$. So $`\mathcal K_{1/5}`$ is the quadrilateral with vertices $`(0,0),(1/4,0),(1/5,1/5),(0,1/4)`$.

The claim is that any profile whose regret pair lies in $`\mathcal K_s`$ can be converted, with no LP, into an $`s`$-NE. Suppose $`r_1 = f_1(x,y) > s`$. Mix the row strategy toward a best response $`e_{i^*}`$ with weight $`\theta = 1 - s/r_1`$. The row regret becomes exactly $`(1-\theta)r_1 = s`$. The column regret is convex in $`x`$ and at most 1 at the pure strategy, so it becomes at most $`(1-\theta)r_2 + \theta`$. This is at most $`s`$ exactly when $`(1-s)r_1 + s r_2 \le s`$.

For example, take $`r_1 = 0.24`$, $`r_2=0`$, which is inside the kite. Then $`\theta = 1/6`$, the new row regret is $`0.2`$, and the new column regret is at most $`1/6 < 0.2`$. The case $`r_2>s`$ is symmetric. This is a direct calculation and I have checked it.

**The security screen (Lemma 2.2).** Solve the zero-sum LPs for $`R`$ and for $`C^\top`$. This gives values $`v_R, v_C`$, maximin strategies $`x_{\mathrm{mm}}, y_{\mathrm{mm}}`$ and minimax strategies $`x_{\min}, y_{\min}`$. Payoffs are nonnegative, so a player's regret at the minimax profile is at most their best-response payoff, which is at most their security value. Hence if $`\max\{v_R,v_C\}\le 1/5`$, the minimax profile is already a $`1/5`$-NE.

Otherwise, swap roles if needed (Step 2 of the algorithm) so that the row player has $`v_R > 1/5`$. Then the maximin strategy guarantees
```math
r_j := x_{\mathrm{mm}}^\top R e_j \ge v_R > 1/5 \quad \text{for every column } j.
```
This "payoff floor" is the only fact about the game, beyond the LP certificates, that the later analysis uses.

## The obvious approach, where it breaks, and the idea

The natural scheme is an iterative one. Hold a row strategy $`\tilde x`$ and ask by LP whether some $`y`$ puts $`(\tilde x,y)`$ in the kite. If so, finish with the kite trick. If not, use the LP dual to move $`\tilde x`$, as in no-regret or fictitious-play dynamics.

The dual gives a weight $`\lambda^*\in[1/5,4/5]`$ and a row strategy $`u^*`$ such that, for every column $`j`$,
```math
(1-\lambda^*)(u^*-\tilde x)^\top R e_j + \lambda^*\big(M_2(\tilde x) - \tilde x^\top C e_j\big) > \tfrac15 . \tag{1.2}
```
Here $`M_2(\tilde x) = \max_j \tilde x^\top C e_j`$.

This is a mixture of two statements: "$`u^*`$ beats $`\tilde x`$ against column $`j`$" and "column $`j`$ is not a best response to $`\tilde x`$". Moving $`\tilde x`$ toward $`u^*`$ makes the first part telescope. The second part, however, can stay large forever. In addition, the mixing weight $`a = \lambda/(1-\lambda)\in[1/4,4]`$ can oscillate at any timescale, and that defeats any single averaging rate. The paper names both obstacles (page 4).

The paper's idea, stated so it could be repeated to a colleague, has four parts.

1. Always query an *anchored* strategy $`\tilde x = \frac14 x_{\mathrm{mm}} + \frac34 \bar x`$. Every comparison then carries the floor $`r_j\ge 1/5`$.
2. Let $`\bar x`$ be the average of a bank of $`K`$ exponential moving averages of the dual responses, with geometrically separated rates $`64^{-(k-1)}`$.
3. Abstract a run that never halts into a continuous-time system of inequalities. Then integrate the inequality at the *currently best-responding column*, weighted by these filters, so that cross-column structure disappears.
4. The only per-time information left is a "scale profile" of the filtered dual weights. Averaging identities ($`\int \varphi(A)A'\,dv`$ is a boundary term) let one add zero-mean terms with chosen multipliers. What remains is a pointwise function of three numbers, which exact algebra shows is uniformly negative.

## The algorithm (Section 2.3)

After the screen and role swap, initialize $`x_k^{(0)} = e_1`$ for $`k\in[K_1]`$. For $`t = 0,\dots,T_1-1`$, do the following.

- Form $`\bar x^{(t)} = \frac1{K_1}\sum_k x_k^{(t)}`$ and $`\tilde x^{(t)} = \frac14 \tilde x_{\mathrm{mm}} + \frac34 \bar x^{(t)}`$.
- Call the kite LP oracle (Lemma 2.3(b)) at $`r=1/5`$. If it returns a $`1/5`$-NE, output it, un-swapping roles if necessary.
- Otherwise it returns $`(\lambda^{(t)},u^{(t)})`$. Update each bank member by an Euler step $`w_k = (1-\alpha_k h_1)x_k + \alpha_k h_1 u^{(t)}`$, with $`\alpha_k = 64^{-(k-1)}`$, and round to a fixed denominator $`D_1`$ (Lemma 2.1(b)) so that bit lengths stay bounded.

Correctness on halting and the polynomial bit complexity are routine (pages 12–13). The number of steps is bounded by a universal constant. The rounding denominator $`D_1(\tilde m) = \lceil 100\,\tilde m\,T_1/\varepsilon_{0,1}\rceil`$ grows only linearly in the row dimension $`\tilde m`$, so $`\log D_1 = O(\log L)`$, and rounding resets the iterates' sizes each step. The whole proof is about showing the loop *must* halt.

## Step A: what a failed LP step certifies (Lemma 2.3(b))

The primal LP, in variables $`(y,\xi,t)`$, minimizes $`t`$ subject to three constraints:
- $`\xi \ge \sum_j r_{ij} y_j`$ for all $`i`$, so $`\xi\ge f_1(\bar x,y)`$;
- $`t \ge (1-r)\xi + r\sum_j d_j y_j`$;
- $`t \ge r\xi + (1-r)\sum_j d_j y_j`$.

Here $`d_j = M_2(\bar x) - \bar x^\top Ce_j`$, so $`\sum_j d_jy_j = f_2(\bar x,y)`$. The optimal value is at most $`r`$ exactly when some $`y`$ puts the regret pair in $`\mathcal K_r`$.

If the value exceeds $`r`$, the dual (with $`\theta_1+\theta_2=1`$ and $`\sum p_i = (1-r)\theta_1 + r\theta_2`$) yields $`\lambda^* = r\theta_1 + (1-r)\theta_2\in[r,1-r]`$ and $`u^* = p^*/(1-\lambda^*)`$ satisfying (1.2).

The oracle then also tests the pure profiles $`(u^*,e_j)`$ against the kite. If all of them escape, then using $`f_1(u^*,e_j)\le 1 - X_j`$ and $`f_2(u^*,e_j)\le 1 - Y_j`$, where $`X_j = u^{*\top}Re_j`$ and $`Y_j = u^{*\top}Ce_j`$, one gets the *welfare cap*
```math
X_j + Y_j < 2 - \frac{r}{1-r} = \frac74 \quad (r=1/5).
```
I have checked the weak-duality identity and this derivation. The cap is used exactly once later, in the "box maximization" of Step E.

## Step B: from a non-halting run to the Volterra system (Section 2.4)

Suppose all $`T_1`$ steps fail. Make $`u(\tau)`$ and $`a(\tau) = \lambda^{(t)}/(1-\lambda^{(t)})`$ piecewise constant on intervals of length $`h_1`$, and run the exact continuous filters
```math
x_k^{\mathrm{ct}}(\tau) = e^{-\alpha_k\tau}e_1 + \int_0^\tau \alpha_k e^{-\alpha_k(\tau - v)}u(v)\,dv .
```
The Euler-plus-rounding iterates track these within $`\tfrac{11}{100}\varepsilon_{0,1}`$ in $`\ell_1`$ (eq. (2.5)). The error recursion $`E^{(t+1)}\le (1-\tfrac12\alpha_kh_1)E^{(t)} + (\alpha_kh_1)^2 + \tilde m/D`$ and its induction are correct as written.

Now write $`X_j(\tau) = u(\tau)^\top \tilde R e_j`$, $`Y_j(\tau) = u(\tau)^\top\tilde Ce_j`$, and use the averaged kernel
```math
k_0(u) = \frac1K\sum_k \alpha_k e^{-\alpha_k u}.
```
Then $`\bar X_j = \bar x^{\mathrm{ct}\top}\tilde Re_j`$ is $`e_0 p_{j,0} + k_0 * X_j`$, the anchored versions are $`\tilde X_j = \frac14 r_j + \frac34\bar X_j`$ and $`\tilde Y_j = \frac14 c_j + \frac34 \bar Y_j`$, and $`M_2(\tau) = \max_i \tilde Y_i(\tau)`$.

Divide (2.3) by $`1-\lambda`$, using $`1/(1-\lambda) = 1+a`$, and absorb the discretization shift (at most $`\tfrac{297}{400}\varepsilon_{0,1}`$). This yields a solution of:

> **Definition 2.4 (the system $`\mathcal V_{1/5}`$).** Measurable $`a:[0,S]\to[\tfrac14,4]`$ and $`X_j,Y_j:[0,S]\to[0,1]`$, constants $`r_j\in[v_R,1]`$ with $`v_R \ge 1/5`$, and $`c_j,p_{j,0},q_{j,0}\in[0,1]`$, such that for all $`\tau`$ and $`j`$: (1) $`X_j+Y_j\le 7/4`$; (2) $`X_j - \tilde X_j + a(M_2 - \tilde Y_j)\ge \frac15(1+a) - \varepsilon_0`$.

The rest of the paper proves Theorem 5.5: for $`K_1 = 3\cdot 2^{56}`$, $`M_{\mathrm{hor}}=30`$ and $`\varepsilon_{0,1}=2^{-24}`$, this system has no solution. The abstraction discards a lot of structure. For example, the $`X_j`$ need not come from a common mixed strategy. So the infeasibility must hold for a strictly larger class of "adversaries" than real runs.

## Step C: why the system ought to be infeasible

It helps to see the steady-state version first. Suppose everything is constant in time and the horizon is long, so $`\bar X_j = X_j`$ and $`\bar Y_j = Y_j`$. Look at a column $`j^*`$ attaining $`M_2`$. There the $`a`$-term vanishes and condition (2) says
```math
X_{j^*} - \tfrac14 r_{j^*} - \tfrac34 X_{j^*} \ \ge\ \tfrac15(1+a) - \varepsilon_0 \ \ge\ \tfrac14 - \varepsilon_0 .
```
The left side is $`\frac14(X_{j^*}-r_{j^*})\le \frac14(1-\frac15) = \frac15`$. That is a contradiction with margin $`1/20`$.

This example shows why the anchor must come with a floor. If one anchored with weight $`1/4`$ to a strategy without $`r_j \ge 1/5`$, the left side could reach $`1/4`$ and the contradiction would disappear. It does not show why anchoring is needed: with no anchor at all, the left side here would be $`0`$. The need for anchoring comes from the time-varying case.

The adversary's freedom in the real system is time variation. It can make $`X_{j^*}`$ large *now* while its filtered history $`\bar X_{j^*}`$ is small. It can rotate which column is active. It can oscillate $`a`$. Everything in Sections 3–5 is machinery that turns this one-line steady-state argument into one robust to all of these. The way to do it is to test the inequality only at the active column $`j^*(s)`$, and to average over time and over scales.

## Step D: three averaging facts

Write $`A_k(v) = e^{-\alpha_k v}\mu_a + \int_0^v \alpha_k e^{-\alpha_k(v-u)}a(u)\,du`$ for the causal filter of $`a`$ at scale $`k`$, where $`\mu_a`$ is the mean of $`a`$. Write $`B_k(v) = \int_v^S \alpha_k e^{-\alpha_k(u-v)}a(u)\,du`$ for the anticausal filter. Three facts drive the reduction.

**(i) FTC averaging (Lemma 3.2(1); Prop. 4.1 Step 2).** Since $`A_k' = \alpha_k(a - A_k)`$, for any bounded $`\varphi`$ with antiderivative $`\tilde\varphi`$,
```math
\frac1S\int_0^S \varphi(A_k)(a-A_k)\,dv = \frac{\tilde\varphi(A_k(S))-\tilde\varphi(A_k(0))}{\alpha_k S}.
```
This is tiny because $`\alpha_k S\ge 2^{M_{\mathrm{hor}}}`$ for every $`k`$; this is why $`S = 2^{M_{\mathrm{hor}}}\cdot 64^{K-1}`$. The same holds, up to a factor $`\alpha_{\text{slow}}/\alpha_{\text{fast}}\le 64^{-L_{\mathrm{buf}}}`$, when $`\varphi`$ depends on a *slower* filter.

Hence $`\frac1S\int H(A_{K_*},\cdot)(A_k - A_{K_*})\approx 0`$ for fast $`k`$ (Step 2(a)), and $`\frac1S\int\varphi(A_k)(A_{K_*}-A_k)\approx 0`$ for slow $`k`$ (Step 2(b)). The buffer of $`L_{\mathrm{buf}}=20`$ scales around the "gate" scale $`K_* = \frac23K + L_{\mathrm{buf}}`$ is what makes the rate ratios small.

These time-averaging identities are different from the "exact FTC identities" of the paper's overview, which refer to the collapse in the scale variable $`u`$ (Step 5 of Prop. 4.1; see E5 below). They supply terms of mean zero that may be added with any slowly-varying multiplier.

**(ii) Forward versus backward filters (Lemmas 3.1, 3.2(2)).** When the order of integration is swapped, a causal filter becomes an anticausal one. At any single scale, $`B_k`$ and $`A_k`$ can differ by $`O(1)`$ for signals oscillating at frequency $`\approx\alpha_k`$. Averaged over scales, they nearly agree:
```math
\frac1K\sum_k \frac1S\int_0^S |B_k - A_k|\,dv \le 22\sqrt{\frac{1+\ln K}K} + 4\cdot 2^{-M}.
```
The mechanism is Plancherel. In Fourier terms $`\widehat{K_k\tilde a} = z_k\hat{\tilde a}`$ and $`\widehat{K_k^*\tilde a}=\overline{z_k}\hat{\tilde a}`$, with $`z_k(\xi) = 1/(1+i\xi/\alpha_k)`$. At each frequency $`\xi`$, only $`O(1)`$ scales have $`|\overline{z_k}-z_k|`$ of order 1; the rest decay geometrically in the distance from the "resonant" scale.

Lemma 3.1 makes this quantitative with the weighted bound $`\sum_k w_k|\overline{z_k}-z_k|^2\le 56K\,D(\xi)`$, where $`w_k = \min\{k,K+1-k\}`$ and $`D \le 1/4`$. Cauchy–Schwarz with $`\sum 1/w_k\le 2(1+\ln K)`$ then gives the $`\sqrt{\log K/K}`$ bound.

I checked the three frequency cases of Lemma 3.1. The reflection $`\tilde\xi = 1/(|\xi|\,64^{K-1})`$ in Case B, paired with the index reversal $`\tilde k = K+1-k`$, gives $`\tilde u_{\tilde k} = 1/u_k`$, and the geometric-series constants hold. This $`\sqrt{\log K/K}`$ term is the dominant error, and it is what forces $`K`$ to be very large. The paper's choice $`K_1 = 3\cdot2^{56}`$ leaves room to spare.

**(iii) Products of scales (Lemma 3.3).** For $`i\ne j`$, the convolution $`k_i*k_j`$ equals the slower kernel $`k_{\max(i,j)}`$ up to $`L^1`$ error $`2/(\rho^{|i-j|}-1)`$. So convolving a scale-weighted kernel with $`k_0`$ is, up to $`O(1/K)`$, again a scale-weighted kernel with explicitly computable weights. I checked the closed form of $`k_i*k_j`$.

## Step E: reduction to three variables (Proposition 4.1(2))

This is the central and most compressed part of the paper (pages 20–25). I give its logic in full and summarize the error bookkeeping.

**E1. Test at the active column with nonnegative weights (Step 3).** Let $`j^*(s)`$ be the smallest index attaining $`M_2(s)`$. The selection is measurable (Step 1). Condition (2) holds for every $`j`$, in particular for $`j = j^*(s)`$ at any earlier time $`\tau\le s`$. Move $`\frac14 r_j`$ to the right side and use $`r_j\ge 1/5`$; this is the only use of the anchor floor. The constant becomes $`\frac14 r_j + \frac15 \ge \frac14`$. Multiply by
```math
W(s,\tau) = a(s)\frac1K\sum_k g_k(s)k_k(s-\tau)\ \ge 0
```
and integrate over $`0\le\tau\le s\le S`$. This gives (4.9): $`I_X + I_{M_2} - I_Y \ge I_{\mathrm{lin}} + I_{\mathrm{quad}} - 6\varepsilon_0`$.

The scale weights are chosen as follows. On the fast "head" $`k\le K_0 = \frac23K`$, $`g_k = \frac34 f(A_{K_*}(s))`$, where $`f`$ is a piecewise-linear "gate" function (4.1). On the slow "tail", $`g_k`$ follows the density $`w(u) = \frac{3}{16}(1-\frac34u)^{-2}`$. (The paper uses $`f`$ both for regret and for the gate, and flags this on page 19.)

Using fact (i), the right side becomes approximately
```math
\frac1S\int \frac1K\sum_k g_k\big(\tfrac14 A_k + \tfrac15 A_k^2\big)\,dv .
```
The quadratic term comes from $`a(s)a(\tau)`$.

**E2. Eliminate $`M_2`$ (Step 3, $`I_{M_2}`$).** In $`I_{M_2}`$, integrate over $`s\ge\tau`$ first. This produces $`B_k(\tau)`$; replace it by $`A_k(\tau)`$ using fact (ii). After renaming, the integrand contains $`M_2(s)`$. At time $`s`$, $`M_2(s) = \tilde Y_{j^*(s)}(s)`$ exactly. So $`M_2`$ becomes a filtered history of $`Y_{j^*(s)}`$, the *same column* that appears in $`I_X`$ and $`I_Y`$. Its constant part $`\frac14 c_{j^*(s)}`$ cancels against the matching part of $`I_Y`$, up to an exponentially small tail.

After Tonelli, the whole left side is
```math
\frac1S\iint \big[K_X(s,v)X_{j^*(s)}(v) + K_Y(s,v)Y_{j^*(s)}(v)\big]\,dv\,ds
```
for explicit kernels $`K_X,K_Y`$. The many-column problem has become a one-column problem with a time-varying column index, and only the values $`X,Y\in[0,1]`$ with $`X+Y\le 7/4`$ matter.

**E3. Decouple kernels (Step 3).** Lemma 3.3 rewrites $`K_X`$ as $`a(s)\frac1K\sum_r\eta_r k_r(s-v)`$ plus small error. On the head, $`\eta_r = \frac34 f(A_{K_*})(1-\frac{3(r-1)}{2K})`$.

The tail density $`w`$ is chosen precisely so that $`\eta_r\le \frac{9}{4K}`$ on the tail. For the continuous analogue I checked that $`w(1-\tfrac34u) = \tfrac{3}{16}(1-\tfrac34 u)^{-1}`$ solves the relevant balance equation. So slow scales put essentially no positive weight on $`X`$. When $`f>1`$ the weight there is actually negative, by about $`\frac38(f-1)`$, and it is dropped because $`X\ge0`$.

For $`K_Y`$, the double sum $`\sum_{k,r} g_k I_{k,r}`$ is split by $`k<r`$, $`k=r`$, $`k>r`$. Monotonicity of the kernels gives lower bounds on $`I_{k,r}`$, hence upper bounds on $`K_Y`$, which is all that is needed because $`Y\ge0`$. The result is a coefficient $`\frac34 a(s)\frac1K\sum_r k_r(s-v)\hat B_r(v)`$ with
```math
\hat B_r = \frac1K\sum_{k>r}g_kA_k - g_r\frac1K\sum_{j<r}A_j .
```

**E4. Box maximization and passage to a scale profile (Step 4).** For each $`(s,v)`$, bound $`xX + yY`$ by its maximum over $`\{X,Y\in[0,1],X+Y\le 7/4\}`$. Checking the vertices $`(1,\tfrac34)`$ and $`(\tfrac34,1)`$ gives
```math
\Phi_{\mathrm{box}}(x,y)=\max\{x_++\tfrac34y_+,\ \tfrac34x_++y_+\}.
```
This is the only place the welfare cap enters; without it the bound would be $`x_++y_+`$.

Integrate $`s`$ out, turning $`a(s)k_r(s-v)`$ into $`B_r(v)\approx A_r(v)`$. Then encode the vector $`(A_1(v),\dots,A_K(v))`$ as a step function $`c_v(u)=A_r(v)`$ on $`u\in((r-1)/K,r/K]`$. Sums become integrals up to $`O(1/K)`$.

Now use fact (i) to add four zero-mean terms with multipliers depending on $`z = A_{K_*}(v)`$ and on slow tail averages: two head terms, $`-\Lambda(z,c_2)(c_1-z)`$, and a tail term with $`\psi`$. The result is a functional $`\mathcal J[c_v;A_{K_*}(v)]`$ whose time average is at least $`-\mathcal E_{\mathrm{tot}}`$ (eq. (4.10)). The multipliers $`f,\theta,\Lambda,\psi`$ play the role of a dual certificate. Their exact forms ($`f`$ and $`\Lambda`$ in (4.1)–(4.3), $`\theta`$ and $`\psi`$ in Step 1 of the proof, page 20) are what make Section 5 succeed.

**E5. Collapse the profile to three numbers (Steps 5–6).** Fix $`z`$ and a profile $`c`$, and set $`c_1 = \frac32\int_0^{2/3}c`$ (head mean) and $`c_2 = 2\int_{2/3}^1 wc`$ (tail mean). The goal is $`\mathcal J[c;z]\le \mathcal H(z,c_1,c_2)`$. This is the paper's cleanest piece, and I checked it.

- *Tail.* On the tail the $`X`$-coefficient is zero, so only $`\frac34 B_+`$ appears. With $`U=\int_0^u c`$ and $`V = \int_u^1\Phi c`$, one has $`(UV)' = cB`$. So $`\int c\cdot\frac34B_+`$ is a boundary term, and AM–GM bounds it by $`\frac1{16}(c_2-c_1)_+^2`$. Jensen bounds the quadratic and $`\psi`$ terms, since $`\int_{2/3}^1 w = \frac12`$ and $`\psi`$ was chosen to make this work.
- *Head.* Write $`\Phi_{\mathrm{box}} = \bar\eta + \frac9{16}B_+ + \frac14(\frac34B_+-\bar\eta)_+`$. Each piece integrates exactly by FTC because $`B`$ is affine in $`U`$, and $`c`$ is the derivative of $`U`$. This produces the rational terms in $`F`$ (4.6) plus $`\frac3{16}\int D_+`$.
- *Variance.* Decompose $`c = c_1 - \delta`$ on the head. By convexity of $`(\cdot)_+`$, $`D_+\le D^{\mathrm{const}}_+ + \mathbf 1_E(D-D^{\mathrm{const}})`$, where $`E=\{D>0\}`$. Hence $`\frac3{16}\int D_+\le J + \frac{9f_0}{32}\int\delta\,g`$ with $`g(t)=\int_t^{2/3}\mathbf 1_E`$. Adding the $`\theta`$ head term from E4 replaces $`g`$ by $`\tilde h = g-\bar g-\theta(z)(\frac13-t)`$, where $`\bar g`$ is the mean of $`g`$; constants drop out because $`\int\delta=0`$. Write $`W_2=\int\tilde h^2`$. The $`-\frac{3f_0}{20}\int\delta^2`$ available from the quadratic term absorbs this via Cauchy–Schwarz and AM–GM. The residue is $`\frac{135f_0}{1024}W_2`$, and a Poincaré-type bound gives $`W_2\le\frac2{81}(1-\theta)^2`$. This gives the constant branches of $`E_{\mathrm{var}}`$ (4.7). The cubic branch, for $`z\le\frac34`$ and $`c_1+c_2\le2`$, needs a separate argument: there $`\theta=0`$, and $`c\ge\frac14`$ forces $`E\subseteq[t_*,\frac23]`$ with $`t_*=\frac89\big(1-\frac{c_1+c_2}2\big)`$, so $`W_2\le\frac13(\frac23-t_*)^3`$.

Summing gives $`\mathcal J[c;z]\le\mathcal H(z,c_1,c_2)`$. Choose a time $`v_0`$ where $`\mathcal J`$ is at least its average, and set $`(z,c_1,c_2) = (A_{K_*}(v_0),c_1(v_0),c_2(v_0))\in[\frac14,4]^3`$. The proposition's conclusion follows:
```math
\mathcal H(z,c_1,c_2)\ \ge\ -\Big(6\varepsilon_0 + 360\cdot2^{-M_{\mathrm{hor}}} + 450\cdot64^{-L_{\mathrm{buf}}} + \tfrac{600+800L_{\mathrm{buf}}}{K} + 600\sqrt{\tfrac{1+\ln K}{K}}\Big).
```

## Step F: the algebraic certificate (Section 5)

The remaining claim is purely about an explicit piecewise-rational function on a cube:

> **Lemmas 5.2 and 5.4.** For all $`(z,c_1,c_2)\in[\frac14,4]^3`$, $`\mathcal H(z,c_1,c_2)\le -\frac1{3000}`$.

The strategy has three parts.

First, Lemma 5.1(1) computes $`J`$ in closed form; it is an integral of a positive part of an affine function, so four cases arise.

Second, replace $`J`$ by its trapezoid upper bound $`J_{\mathrm{mid}}`$ (Prop. 4.1(1)). Then split
```math
\mathcal H \le G_{\mathrm{mid}}(z,c_2) + h_{\mathrm{comb}}(c_1) + E_{\mathrm{var}} \quad (5.1).
```
Here $`G_{\mathrm{mid}}`$ is the value on the diagonal $`c_1 = z`$, and $`h_{\mathrm{comb}}`$ is the excess of a $`C^1`$ piecewise-quadratic function over its tangent line at $`z`$, plus kink terms. This works because $`\Lambda(z,c_2) = \Psi_{\mathrm{sm}}'(z)+\lambda_K`$. In other words, the multiplier $`\Lambda`$ was chosen to be the slope of the smooth part at the diagonal, which is the usual way a certificate is built.

Third, case analysis.

- **Low gate, $`z\le1`$** ($`f=1`$). The $`(c_2-c_1)_+^2`$ terms cancel. I verified that expanding (4.8) gives exactly (5.6), and that the square completion (5.7) holds. The bound then follows from 19 subcases (Table 2).
- **High gate, $`z\in[1,4]`$.** Lemma 5.3 bounds $`G_{\mathrm{mid}}`$ in four $`c_2`$-regimes by eliminating $`c_2`$ and checking univariate polynomials (Table 3). Lemma 5.4 bounds the fiber excess $`h_{\mathrm{comb}}`$ using the curvature table (5.2). Positive-curvature windows are controlled by Lemma 5.1(3)–(4) (Tables 4–7).

I spot-checked several items: (5.6), (5.7), (5.9), (5.10), the polynomial $`Q`$ in Lemma 5.1(3), and rows 1a.1 and 2b.1 of Table 2. All were correct. I did not re-derive the remaining table rows.

## Assembling the proof (Theorem 5.5 and page 14)

Take $`L_{\mathrm{buf}}=20`$. The hypotheses of Proposition 4.1(2) hold: $`K_1`$ is a multiple of 3 and at least 30, $`12L_{\mathrm{buf}}<K_1`$, and $`M_{\mathrm{hor}}\ge10`$. The total error satisfies $`\mathcal E < 2^{-14} < \frac1{3000}`$. The dominant term is $`600\sqrt{(1+\ln K_1)/K_1} < 2^{-15}`$; I checked each of the five bounds.

So a solution of $`\mathcal V_{1/5}`$ would give a point with $`\mathcal H > -\frac1{3000}`$, contradicting Section 5. Hence the system is infeasible. Hence no run can survive $`T_1`$ steps. Hence some step halts with a $`1/5`$-NE, either through Lemma 2.3(b)'s kite test on $`(\tilde x, y^*)`$ or through the pure-column test on $`(u^*,e_j)`$.

The proof uses the following cited results: LP strong duality and Khachiyan's polynomial-time LP algorithm (via Schrijver [12]), Plancherel, Young's inequality, Fubini/Tonelli and the Lebesgue FTC (via Folland [6]). Everything else is proved in the paper.

**What I summarized rather than reproduced.** These are the bit-complexity bookkeeping (pages 12–13), the Lipschitz constants in Step 1 of Prop. 4.1, the numerical error constants in Steps 2–4, and the case tables of Section 5.

## Notes for careful readers

- **Size of the constant (Remark 1.3, Section 2.3).** $`T_1 \approx 2^{1.3\cdot10^{18}}`$, and $`\log_2 D_1`$ carries an additive constant of the same order. The poly(L) claim is formally right but carries this constant. This matters for how the result should be compared with Table 1.

- **Prop. 4.1(2), Steps 2–4 (pages 21–24): not fully verified.** I could follow and check the *structure*: which inequalities are combined, why each replacement is justified, and the direction of each bound. Many explicit error constants, however, get only a one-line justification. The examples below do follow from the prefactors the paper states: $`264=12\cdot22`$, $`198=9\cdot22`$ and $`132=6\cdot22`$, with the $`22`$ from Lemma 3.2(2), and $`72=\frac34(12+84)`$. I did not retrace every constant this way. Examples are the "cross-tail" bounds $`\frac{36}{K^2}\sum_{k<r}\frac{\alpha_r}{\alpha_r+\alpha_k}`$, the $`264`$, $`198`$ and $`132`$ multiples of $`\sqrt{(1+\ln K)/K}`$, and the sum-to-integral bounds $`|\tfrac34\hat B_r - \tfrac34B_{c_v,f_v}(u)|\le 72/K`$. Since the final margin is generous ($`2^{-14}`$ against $`\frac1{3000}`$), moderate errors in these constants would not break the proof. A missing term of order one would, and I cannot rule that out from the text as written. This is the part of the paper that most needs independent checking.

- **Sentence on pages 22–23.** "$`I_X - I_Y`$ cancels the $`c_{j_*(s)}`$ terms" comes right after $`M_2(s)=\tilde Y_{j^*(s)}(s)`$ is substituted into $`I_{M_2}`$, so it refers to the combined left side. The $`\frac14c_{j^*(s)}`$ part of the substituted $`I_{M_2}`$ cancels against the $`c`$-part of $`I_Y`$, up to the stated $`12\cdot2^{-M_{\mathrm{hor}}}`$ tail. The sentence is correct as written..

- **Choice of $`v_0`$ (page 25).** The paper invokes continuity of $`v\mapsto\mathcal J[c_v;A_{K_*}(v)]`$. Only measurability is needed: if the average over $`[0,S]`$ is at least $`-\mathcal E_{\mathrm{tot}}`$, some point attains at least that value. This is not an error, just a remark.

- **Abstraction strength (Definition 2.4).** The system lets each $`X_j`$ be an arbitrary $`[0,1]`$-valued function, not $`u^\top Re_j`$ for a common $`u`$. The infeasibility claim is therefore stronger than what the algorithm needs. This is legitimate, but it means the whole burden falls on Sections 3–5.

- **Section 5 tables.** I checked a sample of rows and identities (listed in Step F) and found them correct. The remaining rows of Tables 2–7 I did not recompute.

- **Notation.** The paper reuses $`f`$ (regret and gate), $`\alpha`$ ($`\alpha_k`$ and $`\alpha_1(f_0),\alpha_2(f_0)`$), $`w`$ (density and weights $`w_k`$) and $`D`$ (denominator, dissipative symbol, and $`D(u)`$ in Step 5). Track which is meant from context.

- **Citations and provenance.** The comparison results attributed to Li and Li [8], and the description of Cogentic [2], are cited as arXiv preprints that I did not consult; no step of the proof depends on them. The footnote on page 1 states that the paper was generated by an AI system without human interaction beyond the initial prompt. That bears on how much independent checking the uncertain steps above deserve.

None of this amounts to a verification of the proof. The checked parts are the LP oracle, the kite lemma, the Volterra embedding, the Fourier lemmas, the head/tail FTC collapse and the final arithmetic. The central analytic reduction is checked only structurally.
