# Tree boundary prediction

Written 2026-10-02. For a single target spin in a finite zero-field ferromagnetic Ising tree, prediction from the union of two observed sets satisfies a multiplicative bound that strengthens subadditivity. The proof gives a comparison of binary observation channels: replacing the two blocks by conditionally independent copies of their own marginal channels can only increase information about the target.

This is a tree theorem, not a result for the three-dimensional lattice in [the entry](../ENTRY.md). It does not establish the desired union bound for a nonnegative linear spin sum on a graph with cycles. Two exact zero-field Ising examples below also rule out stronger diminishing-return and edge-monotonicity arguments that might otherwise appear to prove that bound.

## Statement

Let \(T=(V,E)\) be a finite tree with law

\[
\mu(\sigma)\propto
\exp\!\left(\sum_{uv\in E}J_{uv}\sigma_u\sigma_v\right),
\qquad 0\le J_{uv}<\infty.
\tag{1}
\]

Fix a vertex \(o\), let \(X=\sigma_o\), and for \(S\subseteq V\setminus\{o\}\) define

\[
P_o(S)=\operatorname{Var}_\mu
\bigl(\mathbb E_\mu[X\mid\sigma_S]\bigr)
=\mathbb E_\mu\bigl[\mathbb E_\mu[X\mid\sigma_S]^2\bigr].
\tag{2}
\]

The second equality uses zero-field spin-flip symmetry. For arbitrary disjoint \(A,B\subseteq V\setminus\{o\}\),

\[
\boxed{
P_o(A\cup B)
\le P_o(A)+P_o(B)-P_o(A)P_o(B)
\le P_o(A)+P_o(B).
}
\tag{3}
\]

More precisely, write \(Q_A\) for the channel \(X\mapsto\sigma_A\), and similarly for \(B\) and \(A\cup B\). Write \(K\preceq L\) when an input-independent random postprocessing of the output of \(L\) has exactly channel law \(K\). This is the Blackwell, or garbling, order. Let \(Q_A\otimes Q_B\) denote the channel obtained by sampling the two outputs independently conditional on \(X\), retaining their original conditional marginal laws. Then

\[
\boxed{Q_{A\cup B}\preceq Q_A\otimes Q_B.}
\tag{4}
\]

The independent product in (4) is an auxiliary experiment. The actual two blocks need not be conditionally independent given the target. The proof below constructs the required garbling.

## Binary experiment

A binary-input channel is symmetric if there is an involution on its output alphabet that exchanges its conditional output laws for inputs \(+1\) and \(-1\). Every finite zero-field Ising spin-observation channel has this property, with simultaneous spin flip as involution.

Under the uniform input law, every finite binary symmetric channel is equivalent to an observable mixture of binary symmetric channels of fixed reliability. Its output can be represented by a flag \(L\) and a sign \(Z\), where

\[
L\ \text{is independent of }X,\qquad
\mathbb P(Z=z\mid X=x,L)=\frac{1+xz\,a(L)}2,
\qquad 0\le a(L)\le1.
\tag{5}
\]

Here equivalence means that each representation is a garbling of the other. To verify (5), pair each output \(y\) with its flipped output \(\bar y\). Use their orbit as the flag and choose its orientation so that the posterior mean at the positive representative is nonnegative. The probability of the orbit is the same under both inputs. The reliability is the absolute posterior mean on that orbit. Outputs of zero posterior mean can be assigned a fair independent sign; extra flags with the same reliability can be retained or simulated without knowing the input.

The posterior mean in this representation is \(a(L)Z\), so its squared-posterior information is \(\mathbb E a(L)^2\). Garbling decreases this quantity by conditional Jensen. Garbling also survives precomposition by any channel and taking a product with another channel whose output is conditionally independent given the input. These facts follow by using the same output postprocessing kernel.

The tree law (1), rooted at \(o\), is a broadcast process: \(X\) is uniform, and each child spin is its parent spin passed through an independent binary symmetric channel of reliability

\[
\theta_{uv}=\tanh J_{uv}.
\tag{6}
\]

This follows directly by writing each edge factor as a constant times \(1+\theta_{uv}\sigma_u\sigma_v\) and summing successively over leaves.

## Shared edge

Consider a uniform input \(X\), one binary symmetric edge of reliability \(\theta\), and two conditionally independent binary symmetric channels of reliabilities \(a,b\) after that shared edge. Compare this experiment with one in which the edge is replaced by two independent copies, one before each of the two channels. Both experiments have the same individual marginal channels, of reliabilities \(\theta a\) and \(\theta b\).

Assume \(a\ge b\), exchanging the two output labels if necessary. In the shared-edge experiment the two output signs agree with probability \((1+ab)/2\). The posterior magnitudes, according to agreement or disagreement, are

\[
r_+=\frac{\theta(a+b)}{1+ab},
\qquad
r_-=\frac{\theta(a-b)}{1-ab},
\qquad
\mathbb P(R=r_\pm)=\frac{1\pm ab}{2}.
\tag{7}
\]

In the split-edge experiment they are

\[
s_+=\frac{\theta(a+b)}{1+\theta^2ab},
\qquad
s_-=\frac{\theta(a-b)}{1-\theta^2ab},
\qquad
\mathbb P(S=s_\pm)=\frac{1\pm\theta^2ab}{2}.
\tag{8}
\]

These formulas follow either from Bayes' rule or by first combining the two descendant observations and then multiplying the posterior mean by \(\theta\). All the agreement flags in (7)–(8) are independent of the input. Direct algebra gives

\[
s_-\le r_-\le r_+\le s_+,
\qquad
\mathbb ER=\mathbb ES=\theta a.
\tag{9}
\]

For the middle ordering, \((a-b)/(1-ab)\le(a+b)/(1+ab)\) is equivalent to \(b(1-a^2)\ge0\). The outer orderings follow from \(0\le\theta\le1\).

Here is an explicit garbling, rather than only a comparison of moments. Draw \(R\) with its law in (7), and conditionally draw \(S\in\{s_-,s_+\}\) with

\[
\mathbb P(S=s_+\mid R=r)
=\frac{r-s_-}{s_+-s_-}.
\tag{10}
\]

Equation (9) ensures valid probabilities, \(\mathbb E[S\mid R]=R\), and the correct marginal law (8) for \(S\): a distribution on two distinct endpoints is determined by its mean. In the split-edge experiment, retain its posterior sign \(Z\) and sample \(R\) using the reverse kernel \(\mathbb P(R\mid S)\) from this coupling. This kernel does not depend on \(X\) or \(Z\). The resulting conditional sign law is

\[
\mathbb P(Z=z\mid X=x,R=r)
=\sum_s\frac{1+xzs}{2}\mathbb P(S=s\mid R=r)
=\frac{1+xzr}{2}.
\tag{11}
\]

Thus \((R,Z)\) has exactly the shared-edge channel law in its representation (5). If a flag has been collapsed because two reliabilities coincide, its original conditional flag distribution can be resampled without the input. Zero-mass atoms are discarded. When the endpoints in (10) coincide, both experiments have the same fixed reliability and the comparison is immediate. The remaining endpoint cases follow directly or by continuity; equivalently, approximate by strictly interior parameters and take a convergent subsequence of the finite-alphabet postprocessing kernels.

Consequently splitting the shared edge improves the entire binary experiment in the garbling order. For two arbitrary finite binary symmetric descendant channels, first condition on their flags in (5). Conditional independence of those descendant channels implies that their flags are independent of each other and of the parent input, in both the shared and split experiments. Apply (7)–(11) at each pair of flags and retain the flags. This proves the same comparison for arbitrary such descendant channels.

There is also a direct sign-level verification of the local garbling. For fixed \(a\ge b\), start from the split output signs \((V,W)\), put \(d=1-\theta^2a^2\), retain \(V\), and replace \(W\) by \(W,V,-V\) with respective probabilities

\[
\frac{1-a^2}{d},\qquad
\frac{a(a+b)(1-\theta^2)}{2d},\qquad
\frac{a(a-b)(1-\theta^2)}{2d}.
\tag{11a}
\]

They are nonnegative and sum to one. The resulting signs \((V,W')\) have conditional moments \(\mathbb E[V\mid X]=\theta aX\), \(\mathbb E[W'\mid X]=\theta bX\), and \(\mathbb E[VW'\mid X]=ab\). These three moments determine their conditional law as \([1+\theta aXv+\theta bXw+abvw]/4\), precisely the shared-edge law. If \(d=0\), then \(\theta=a=1\) and the shared and split laws already coincide. This gives an input-independent kernel directly on the two signs and independently verifies (7)–(11).

## Tree comparison

First suppose \(A\cup B\) is an antichain for the tree rooted at \(o\): no observed vertex lies strictly below another observed vertex. Prune every branch that contains no observation and every branch beyond an observed vertex. Each remaining observed leaf has one of the two labels \(A\) and \(B\).

For the subtree rooted at \(v\), let \(K_v\) be the channel from \(\sigma_v\) to all its observed descendants, and let \(K_v^A,K_v^B\) be the two marginal channels. We prove inductively that

\[
K_v\preceq K_v^A\otimes K_v^B.
\tag{12}
\]

At an observed leaf one channel reveals \(\sigma_v\) and the other has no output, so the assertion is immediate. It is also immediate when a subtree has observations of only one color.

For the inductive step, fix a child \(w\) of \(v\). The original branch channel is the edge channel of reliability \(\theta_{vw}\), followed by \(K_w\). By the inductive hypothesis and precomposition, this is a garbling of the shared edge followed by \(K_w^A\otimes K_w^B\). The shared-edge result replaces that channel by an improved one with independent edge copies before \(K_w^A\) and \(K_w^B\). Crucially, each color marginal is unchanged: it is the original marginal channel for that color in this branch, viewed from \(v\).

Different child branches are independent conditional on \(\sigma_v\). Taking their product preserves the comparisons. After every branch has been split, regroup the outputs by color. The resulting channel is precisely \(K_v^A\otimes K_v^B\): within each color the original child-branch product is preserved, and the two color products are now independent conditional on \(\sigma_v\). This proves (12) and hence (4) for an antichain.

For arbitrary observed sets, let \(C\subseteq A\cup B\) consist of the first observed vertex on each path from \(o\) to an observation. Set \(C_A=C\cap A\) and \(C_B=C\cap B\). The tree Markov property gives

\[
X\longrightarrow\sigma_C\longrightarrow\sigma_{A\cup B}.
\tag{13}
\]

Because \(C\subseteq A\cup B\), the observation channels \(Q_C\) and \(Q_{A\cup B}\) are equivalent. Apply the antichain result to \(C\). Dropping coordinates also gives \(Q_{C_A}\preceq Q_A\) and \(Q_{C_B}\preceq Q_B\). Therefore

\[
Q_{A\cup B}\preceq
Q_{C_A}\otimes Q_{C_B}
\preceq Q_A\otimes Q_B,
\tag{14}
\]

which proves (4) in full. In particular, pruning does not assume that either original block separately screens the target.

## Subadditivity

For two independent binary symmetric channels of reliabilities \(a,b\), direct use of (7) with \(\theta=1\) gives

\[
\mathbb E\bigl[\mathbb E[X\mid\text{both outputs}]^2\bigr]
=\frac{a^2+b^2-2a^2b^2}{1-a^2b^2}
\le a^2+b^2-a^2b^2,
\tag{15}
\]

where the nonnegative difference is

\[
\frac{a^2b^2(1-a^2)(1-b^2)}{1-a^2b^2}.
\]

If \(a=b=1\), the left side is one and the inequality is immediate. For two arbitrary symmetric channels that are independent conditional on \(X\), condition on their independent input-independent flags and average (15). The two individual squared-posterior informations are exactly the corresponding averages of \(a^2\) and \(b^2\), and flag independence gives \(\mathbb E[a^2b^2]=\mathbb E[a^2]\mathbb E[b^2]\). Applying this result to \(Q_A\otimes Q_B\), followed by conditional Jensen for the garbling (4), proves (3).

The weaker additive binary-channel inequality also appears in [Abbe–Boix-Adserà, Appendix A, Lemma A.7](https://arxiv.org/html/1902.02431). The additional product term in (15) follows from the explicit symmetric-channel calculation above. Their broader synchronization results average over random edge observations; that different setting is not being used to infer a fixed-graph Ising theorem here. The tree comparison above is proved explicitly for (1).

## Failure of diminishing returns

The set function \(P_o\) need not be submodular, even on a four-vertex zero-field ferromagnetic tree. Thus (3) cannot be strengthened by subtracting a common previously observed set from both sides.

Take a star with target center \(x\) and leaves \(s,a,b\), with

\[
\tanh J_{xs}=\frac9{10},\qquad
\tanh J_{xa}=\tanh J_{xb}=\frac12.
\tag{16}
\]

Exact calculation gives

\[
P_x(\{s\})=\frac{81}{100},\qquad
P_x(\{s,a\})=P_x(\{s,b\})=\frac{262}{319},\qquad
P_x(\{s,a,b\})=\frac{50567}{60200}.
\]

Consequently

\[
P_x(\{s,a\})+P_x(\{s,b\})
-P_x(\{s,a,b\})-P_x(\{s\})
=-\frac{141151}{19203800}<0.
\tag{17}
\]

These fractions can be checked without transcendental arithmetic. On a star with edge reliabilities \(t_i\), an observation of \(k\) leaves has

\[
P_x(S)=2^{-(k+1)}
\sum_{\eta\in\{-1,1\}^S}
\frac{(U_\eta-V_\eta)^2}{U_\eta+V_\eta},
\quad
U_\eta=\prod_{i\in S}(1+t_i\eta_i),
\quad
V_\eta=\prod_{i\in S}(1-t_i\eta_i).
\tag{18}
\]

This follows by summing the target sign out of the broadcast law. The counterexample concerns overlapping sets and the stronger submodular inequality. It is consistent with the disjoint-set theorem (3).

## Failure of edge monotonicity

Another possible strategy is to delete edges joining observed vertices, hoping that the deficit

\[
D=P_o(A)+P_o(B)-P_o(A\cup B)
\]

can only decrease when such edges are deleted. That proposed monotonicity is also false, including when every vertex other than the target is observed.

Take target \(0\), \(A=\{1\}\), \(B=\{2,3,4\}\), with star reliabilities

\[
\tanh J_{01}=\frac45,\qquad
\tanh J_{02}=\frac9{10},\qquad
\tanh J_{03}=\tanh J_{04}=\frac12.
\tag{19}
\]

Add an edge \(J_{34}=J\ge0\) inside \(B\). All fields are zero. The pair \((\sigma_3,\sigma_4)\), viewed as a channel from \(\sigma_0\), is an observation of reliability \(r=4/5\) when its signs agree and gives no information when they disagree. Its agreement probability is

\[
k(J)=\frac{5e^J}{5e^J+3e^{-J}}.
\tag{20}
\]

The agreement flag is independent of the target, and this entire pair channel is independent of \((\sigma_1,\sigma_2)\) conditional on the target. For any existing posterior mean \(m\), adding an independent binary symmetric observation of reliability \(r\) increases the expected squared posterior mean by

\[
G_r(m)=\frac{r^2(1-m^2)^2}{1-r^2m^2}.
\tag{21}
\]

Indeed, the new sign has probabilities \((1+rmz)/2\), and the new posterior is \((m+rz)/(1+rmz)\); summing its squared value and subtracting \(m^2\) gives (21).

Observing spin \(2\) gives posterior magnitude \(9/10\). Observing spins \(1,2\) gives posterior magnitudes \(85/86\) and \(5/14\), with probabilities \(43/50\) and \(7/50\). Substitution in (21) gives

\[
G_{4/5}(9/10)=\frac{361}{7525},\qquad
\frac{43}{50}G_{4/5}(85/86)
+\frac7{50}G_{4/5}(5/14)
=\frac{776511}{10346875}.
\]

The marginal law of \((\sigma_0,\sigma_1,\sigma_2)\) is unaffected by \(J\), because the partition function of the pair \((3,4)\) conditional on \(\sigma_0\) is the same for both target signs. Hence

\[
\boxed{
D'(J)=-\frac{280136}{10346875}k'(J)<0
}
\tag{22}
\]

for every finite \(J\ge0\). In particular,

\[
D'(0)=-\frac{105051}{8277500},\qquad
D(0)=\frac{1190108}{2069375},\qquad
D\!\left(\operatorname{arctanh}\frac12\right)
=\frac{3535307}{6208125}.
\tag{23}
\]

The last change is a decrease of \(35017/6208125\). Both deficits are positive, so this is not a counterexample to the union inequality. In fact, the two blocks in this particular example remain independent conditional on the target, and (15) continues to apply.

The [exact checker](tree-boundary-prediction-check.py) independently enumerates the 16-state example (16) and the 32-state example (19), including the derivative at \(J=0\), using rational arithmetic. Run it from the repository root with `uv run --no-project python research/critical-3d-ising-conformal-limit/work/tree-boundary-prediction-check.py`. The checker verifies these finite certificates; the tree theorem rests on the channel proof above.

## Scope

The exact conclusion (3) holds for one target spin and any two disjoint observation blocks on a finite tree. It extends to overlapping blocks by replacing \(A\) with \(A\setminus B\) and using monotonicity of \(u+v-uv\) in \(u,v\in[0,1]\). Iteration gives

\[
P_o\!\left(\bigcup_{j=1}^k A_j\right)
\le1-\prod_{j=1}^k\bigl(1-P_o(A_j)\bigr)
\le\sum_{j=1}^kP_o(A_j).
\tag{23a}
\]

The proof uses the conditional independence of distinct tree branches at each inductive step. No corresponding branch decomposition has been established for a graph with cycles or for the fixed critical lattice in the problem.

There is a useful distinction concerning nonnegative linear targets. If a universal constant \(C\) in a single-target block inequality were proved for all finite zero-field ferromagnetic graphs, it would extend to every \(M=\sum_xw_x\sigma_x\), \(w_x\ge0\). Add an auxiliary spin \(\tau\) with couplings \(\varepsilon w_x\). Its conditional posterior is exactly

\[
\mathbb E_\varepsilon[\tau\mid\sigma_S]
=\frac{\mathbb E_\mu[\sinh(\varepsilon M)\mid\sigma_S]}
{\mathbb E_\mu[\cosh(\varepsilon M)\mid\sigma_S]},
\qquad
\varepsilon^{-2}P_{\tau,\varepsilon}(S)
\longrightarrow P_{M,\mu}(S).
\tag{24}
\]

The original-spin marginal is tilted by \(\cosh(\varepsilon M)\), and tends to \(\mu\), which justifies the last limit on a finite graph. However, adding this spin to a tree generally creates cycles when more than one weight is positive. Therefore (24) does not extend the present tree theorem to an arbitrary nonnegative linear target. Neither that extension nor the general-graph single-target inequality is proved here.

The [ordered reveal bound](boundary-reveal-bound.md) applies to general graphs but has a different right-hand side. Its failure to yield a block bound is not repaired by assuming diminishing returns, by deleting observed edges monotonically, or by replacing the actual predictor with marked FK mass; (17), (22), and the star separation in that note identify the respective obstructions.

## Review

The complete written note passed independent review by both a theorem reviewer and the route coordinator on 2026-10-02. They checked the reliability-flag representation, both local garbling proofs and their degenerate cases, preservation of the original marginal channels in the colored-subtree induction, the pruning step, the multiplicative bound and its overlap and finite-union extensions, and the auxiliary-spin reduction with its tree-scope limitation. Both reviewers ran the exact checker successfully; supplemental rational calculations also verified the sign kernel and all gain and derivative coefficients. A source-attribution issue was corrected during review: Lemma A.7 supplies the weaker additive inequality, while the additional product term is derived explicitly in (15). No required fixes remain from these reviews.
