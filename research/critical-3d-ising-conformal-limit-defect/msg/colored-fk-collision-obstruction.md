# Independent colored FK collision obstruction

Research date: 2026-10-08. This finite-graph calculation tests the [ordinary bulk opposite-color interface](bulk-frontier-update.md). On homogeneous free Ising paths, the normalized four-point deficit is exponentially smaller than the intersection probability of two independently sampled, source-conditioned colored FK clusters. Four independently weighted source regions retain the discrepancy exactly.

The same example shows why the single-pivot allocation bound cannot be summed over distinct pivots, even when the overlap susceptibility is uniformly bounded or the pivot set satisfies the small-correlation assumptions of the repeated-profile collective theorem. These are obstructions to graph-uniform substitutions in the new interface. They are not counterexamples in the full three-dimensional critical lattice.

## Physical path coupling

Let \(P\) be a finite integer path with free boundary, zero field, and homogeneous coupling \(0<\beta<\infty\). Write

\[
t=\tanh\beta,\qquad
G(a,b)=t^{|a-b|}.
\tag{1}
\]

For two independent Ising configurations \(\sigma,\widetilde\sigma\), let \(\eta_v=\mathbf1_{\{\sigma_v=\widetilde\sigma_v\}}\). Conditional on \(\eta\), the plus and minus colors are independent free Ising models on their respective induced vertex sets, at coupling \(2\beta\). Their Edwards–Sokal configurations are denoted \(\omega^+,\omega^-\), and

\[
A_{ab}^{\pm}
=\mathbf1_{\{a,b\text{ are in color }\pm,\ a\leftrightarrow b
\text{ in }\omega^\pm\}},
\qquad
\mathbb E A_{ab}^{\pm}=\tfrac12G(a,b).
\tag{2}
\]

The allocation and conditional color structure are the free-boundary case of [Alcalde López–Heeney–Lis, Definition 2.19 and Proposition 3.1](https://arxiv.org/html/2602.05886v1). Only that finite coupling is used below; neither association of the union nor a continuum assertion is imported.

For completeness, on a path the overlap signs \(2\eta_v-1=\sigma_v\widetilde\sigma_v\) form a stationary two-state Markov chain with edge correlation \(t^2\). Indeed the edge increments of each free Ising chain are independent, and the product increments have mean \(t^2\). If \(a<b\), conditional FK independence on the induced path gives

\[
\mathbb E[A_{ab}^+\mid\eta]
=\left(\frac{2t}{1+t^2}\right)^{b-a}
\mathbf1_{\{\eta_a=\cdots=\eta_b=1\}},
\tag{3}
\]

with the analogous all-zero formula for minus. Averaging (3) proves (2), including its factor \(1/2\).

## Exact intersection mismatch

Take \(x<y<z<w\), and set \(d=z-y\). The path moment formula gives

\[
\begin{aligned}
U_4(x,y,z,w)
&=-2G(x,z)G(y,w),\\
\delta_d
&:=\frac{-U_4(x,y,z,w)}{2G(x,y)G(z,w)}
=t^{2d}.
\end{aligned}
\tag{4}
\]

The four-spin moment is \(G(x,y)G(z,w)\), while the two crossed Wick products are equal, proving the first line directly.

Now sample a plus colored configuration from its marginal law conditioned on \(A_{xy}^+=1\), and independently sample a minus colored configuration from its marginal law conditioned on \(A_{zw}^-=1\). These are independent copies of the two conditioned marginals, not the two colors in their original joint law. Let \(C_+\) and \(C_-\) be the respective source clusters.

Let \(R\) be the right extension of \(C_+\) past \(y\), and \(L\) the left extension of \(C_-\) past \(z\). For every needed \(0\le r\le d\),

\[
\mathbb P(R\ge r\mid A_{xy}^+=1)
=\frac{\mathbb P(A_{x,y+r}^+=1)}{\mathbb P(A_{xy}^+=1)}
=t^r,
\qquad
\mathbb P(L\ge r\mid A_{zw}^-=1)=t^r.
\tag{5}
\]

Here connection from \(x\) to \(y+r\) implies connection from \(x\) to \(y\), because the graph is a path. The two extension variables are independent. Their clusters intersect exactly when \(R+L\ge d\). Thus the entire intersection probability, rather than just the probability of meeting at a fixed vertex, is

\[
\begin{aligned}
J_d
&:=\mathbb P(C_+\cap C_-\ne\varnothing)\\
&=\mathbb P(R\ge d)
+\sum_{r=0}^{d-1}\mathbb P(R=r)\mathbb P(L\ge d-r)\\
&=t^d[1+d(1-t)].
\end{aligned}
\tag{6}
\]

Finite endpoints beyond \(x,w\) do not change this calculation: all extension thresholds in (5) lie between the two source intervals. Consequently

\[
\boxed{\frac{\delta_d}{J_d}
=\frac{t^d}{1+d(1-t)}\longrightarrow0.}
\tag{7}
\]

For any fixed \(v\in[y,z]\), the independent probability that both source clusters contain \(v\) is \(t^{v-y}t^{z-v}=t^d\). Even this smaller event cannot uniformly lower-bound \(\delta_d\) with a positive constant.

Squaring the full intersection probability does not give such a bound either:

\[
\boxed{\frac{\delta_d}{J_d^2}
=\frac1{[1+d(1-t)]^2}\longrightarrow0.}
\tag{7a}
\]

For collision at one fixed middle vertex, the square of its probability is exactly \(\delta_d\). Passing to the union over possible meeting vertices introduces the gap-dependent factor in (6), which still matters after squaring.

The original joint colors have disjoint vertex sets. Formula (6) concerns the tempting replacement by independent conditioned marginals, for which collision becomes possible. It does not give a switching identity between this collision and the original deficit.

## Four independently weighted legs

Choose nonnegative nonzero weights \(w_1,w_2,w_3,w_4\) with ordered disjoint supports,

\[
\max\operatorname{supp}w_i<\min\operatorname{supp}w_{i+1}.
\]

Set \(M_i=\sum_aw_i(a)\sigma_a\), \(C_{ij}=\mathbb E(M_iM_j)\), and define the two independent endpoint-pair laws

\[
\nu_{12}(x,y)=\frac{w_1(x)w_2(y)G(x,y)}{C_{12}},
\qquad
\nu_{34}(z,w)=\frac{w_3(z)w_4(w)G(z,w)}{C_{34}}.
\tag{8}
\]

These are exactly the endpoint laws obtained by weighting the marked plus and minus connection events in (2). After selecting each pair, condition its colored configuration on the corresponding connection as above. Write \(D=z-y\), and \(d_{\min}=\min\operatorname{supp}w_3-\max\operatorname{supp}w_2>0\). Independent summation of (4) and (6) gives

\[
\begin{aligned}
\delta_w
&:=\frac{-\kappa(M_1,M_2,M_3,M_4)}{2C_{12}C_{34}}
=\mathbb E_{\nu_{12}\otimes\nu_{34}}t^{2D},\\
J_w
&:=\mathbb P(C_+\cap C_-\ne\varnothing)
=\mathbb E_{\nu_{12}\otimes\nu_{34}}
\big[t^D(1+(1-t)D)\big].
\end{aligned}
\tag{9}
\]

Since \(t^d/[1+(1-t)d]\) decreases with \(d\),

\[
\boxed{0<\frac{\delta_w}{J_w}
\le\frac{t^{d_{\min}}}{1+(1-t)d_{\min}}.}
\tag{10}
\]

No source coordinate is identified with another or with a pivot. Arbitrary multiplicative normalizations of the four weights cancel from this ratio. In particular, fixed nonnegative smooth profiles in four ordered disjoint intervals, discretized with any common mesh \(a\downarrow0\), have \(d_{\min}\ge c/a\) and an exponentially vanishing ratio in (10). This is a one-dimensional finite-path family; it makes no statement about the desired three-dimensional smooth scaling limit.

## Redundant pivot information

For every vertex \(v\) between \(\operatorname{supp}w_2\) and \(\operatorname{supp}w_3\), including their nearest endpoints, put \(g_i(v)=\mathbb E(M_i\sigma_v)\). Ordered path distances imply

\[
\prod_{i=1}^4g_i(v)
=C_{12}C_{34}\delta_w
=-\tfrac12\kappa(M_1,M_2,M_3,M_4),
\tag{11}
\]

independently of \(v\). Therefore an unrestricted sum of this star over \(N\) such pivots equals \(N/2\) times the exact negative cumulant. A positive graph-uniform coefficient multiplying that sum is impossible.

This redundancy is visible in the actual allocation law. For single source sites let

\[
f(\eta)=\mathbb E[A_{xy}^+\mid\eta],\qquad
h(\eta)=-\mathbb E[A_{zw}^-\mid\eta].
\]

Both are increasing. Direct replica expansion, or the Markov formula (3), gives

\[
\operatorname{Cov}(f,\eta_v)=\tfrac14G(x,v)G(y,v),\qquad
\operatorname{Cov}(h,\eta_v)=\tfrac14G(z,v)G(w,v).
\tag{12}
\]

For \(y\le v\le z\), conditioning on \(\eta_v\) separates the left and right allocation chains. Thus

\[
\operatorname{Cov}(f,h\mid\eta_v)=0,\qquad
\operatorname{Cov}(f,h)
=4\operatorname{Cov}(f,\eta_v)\operatorname{Cov}(h,\eta_v)
=-\tfrac18U_4.
\tag{13}
\]

Every middle pivot already accounts for the same entire covariance. Revealing one such separator first leaves zero residual cross-covariance; adding the unconditional one-site contributions repeats its information. The identities extend to the weighted conditional connection functions by independently summing the source pairs.

Nor does bounded overlap susceptibility repair that addition. On every finite path,

\[
\chi_\eta:=\max_u\sum_v\operatorname{Cov}(\eta_u,\eta_v)
\le\frac14\frac{1+t^2}{1-t^2}.
\tag{14}
\]

The ratio of \(\sum_{v\in B}\operatorname{Cov}(f,\eta_v)\operatorname{Cov}(h,\eta_v)\) to \(\operatorname{Cov}(f,h)\) is exactly \(|B|/4\) for any middle pivot set \(B\). Hence a universal lower bound by a positive constant times this influence sum divided by \(\chi_\eta\) also fails, although \(\chi_\eta\) stays bounded and all quantities come from the physical Ising allocation.

## Sparse pivot qualification

The repeated-profile theorem in [allocation-collective-lower.md](../work/allocation-collective-lower.md) assumes

\[
s_B=\max_{u\in B}\sum_{v\in B\setminus\{u\}}G(u,v)\le\tfrac12,
\qquad
\eta_B=\sum_{\{u,v\}\subset B}G(u,v)^2\le\tfrac1{64}.
\]

These hypotheses alone do not give the formal four-distinct-profile extension
\(-\kappa(M_1,M_2,M_3,M_4)\ge\sum_{v\in B}\prod_i g_i(v)\).
Indeed choose \(N\) middle pivots spaced by an integer \(\ell\) satisfying \(t^{2\ell}\le(128N)^{-1}\), and choose the middle source gap long enough to contain them strictly. Then

\[
s_B\le\frac{2t^\ell}{1-t^\ell}<\tfrac12,\qquad
\eta_B\le\frac{Nt^{2\ell}}{1-t^{2\ell}}
\le\frac{N}{128N-1}<\tfrac1{64}.
\tag{15}
\]

Nevertheless (11) makes the proposed right side exactly \(N/2\) times its left side, contradicting it for \(N>2\). The same argument excludes any fixed positive coefficient in that proposed extension as \(N\to\infty\).

This does not contradict the existing theorem for one repeated nonnegative profile: its fourth cumulant also includes source tuples lying in the same or neighboring groups. A coefficientwise extraction of the four separated groups from that nonlinear inequality is unjustified. The present calculation preserves four distinct legs throughout.

## Scope

The result rejects independent marginal colored-FK collision as a graph-uniform lower certificate for the normalized opposite-color deficit, and rejects the stated additive unconditional-pivot replacements. It does not reject the exact conditional Doob certificate, a coupling retaining the original opposite-color dependence, a current switching formula, or a new estimate exploiting full three-dimensional critical geometry. The primary coupling was checked directly; the path argument itself uses only finite Ising and Markov calculations.

## Contribution and review

The coordinating contributor suggested testing independently conditioned colored source clusters on the ordered path and reviewed the complete written equations (1)–(15), including all weighted normalizations and sparse-grid constants. That review is a contributor check, rather than an independent nonauthor audit of the collision mechanism.

The completed [nonauthor actual-file review](colored-fk-collision-obstruction-review.md) independently reconstructed equations (1)–(15), including (7a), and passed the complete result without a mathematical correction.

The complete proof is consolidated as equations (O1)–(O15), including (O7a), in [opposite-color-cutset-control.md](../work/opposite-color-cutset-control.md), alongside the separately reviewed compulsory-cutset theorem.
