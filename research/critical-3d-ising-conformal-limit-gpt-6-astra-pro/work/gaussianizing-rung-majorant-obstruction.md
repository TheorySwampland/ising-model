# The absolute-rung obstruction on a connected vanishing-deficit family

Ising 3.3.1, P26 addendum by p26_allocation. The previously reviewed
SG1–SG12 manuscript is unchanged. This addendum keeps its actual Gaussian
observation and the off-diagonal signed-clock majorant B_i, while strengthening
the finite family to connected positive-coupling graphs with δ→0 and A→0.
No finite scan is used.

## Statement and exact graph

For every integer n≥2 make a single free path of n² vertices, divided into n
consecutive blocks of n vertices each. Every within-block edge has coupling

\[
 J_n=2\log n,\qquad a_n=\tanh J_n=\frac{n^4-1}{n^4+1}.
\]

Each of the n−1 joining edges has coupling \(k_n=n^{-8}>0\). Write

\[
 \lambda_n=\tanh k_n,\quad
 \eta_n=(n-1)k_n,\quad
 \epsilon_n=\frac{2(n-1)}{n^4+1},\quad
 h_n=\frac{1+\lambda_n}{1-\lambda_n},\quad
 b_n=\frac{1+\lambda_n^2}{1-\lambda_n^2}.             \tag{RG1}
\]

The graph is connected and all couplings are finite and positive. Let w_i=1
at all n² vertices, \(X=\sum_i\sigma_i\), \(C_n=EX^2\),
\(F_i=E(X\sigma_i)\), and choose \(u_i=(n b_n)^{-1/2}\). As usual,

\[
 s_i=F_i^2/C_n,\quad
 M_{ij}=u_iu_jG_n(i,j)^2,\quad
 A_n=\sum_i u_i^2s_i^2,\quad
 \delta_n=\frac{3C_n^2-EX^4}{2C_n^2}.                \tag{RG2}
\]

Take two original independent replicas and the actual Gaussian observations
\(dO_i=u_iq_i\,dt+dB_i\), q_i=σ_iτ_i. Let
\(m=E[X^2/C_n\mid q]\) and \(V_m(t)=\operatorname{Var}(E[m\mid O_{[0,t]}])\).
For \(r_i=u_iO_i(t)\), retain exactly the off-diagonal majorant

\[
 B_i(r)=\frac{u_i}{C_n}\sum_{x\ne y}
 \left[
  G^+_r(\sigma_x,\sigma_i)G^+_r(\sigma_y,\tau_i)
 +G^+_r(\sigma_x,\tau_i)G^+_r(\sigma_y,\sigma_i)
 \right],                                          \tag{RG3}
\]

where \(G^+_r\) is the full doubled-graph Ising correlation with both original
horizontal layers and rungs |r_i|. The diagonal source terms are removed
before taking this comparison. The valid signed-clock and posterior identities
remain \(|\operatorname{Cov}_t(m,u_iq_i)|\le B_i(r)\) and
\(V_m(t)\le\int_0^t E\sum_iB_i(r(s))^2\,ds\).

**Theorem.** This family has \(0\preceq M\preceq I\) and

\[
 nA_n\longrightarrow1,\qquad n\delta_n\longrightarrow1,\qquad
 \sup_{t\ge0}\frac{V_m(t)}{A_n}\longrightarrow0,      \tag{RG4}
\]

but for every fixed t>0,

\[
 \boxed{\lim_{n\to\infty}\frac{E\sum_iB_i(r(t))^2}{A_n}=4,\qquad
 \lim_{n\to\infty}
 \frac{\int_0^tE\sum_iB_i(r(s))^2\,ds}{A_n}=4t.}     \tag{RG5}
\]

Every expectation in RG5 is under the actual output law of this connected
model. Thus an assumption of connectedness, small δ and small A does not repair
the proposed bound \(E\sum_iB_i^2\le KtA\) for this specific majorant. This is
not an actual-posterior counterexample and not a fixed-β_c cubic-lattice model.

## Source and observation normalization

Free-path correlations are the products of the edge tangents along the unique
path. For i,j in the same block, \(G_n(i,j)\ge1-\epsilon_n\). If their blocks
are r≥1 blocks apart, \(G_n(i,j)\le\lambda_n^r\). Summing over at most n
vertices in each block and at most two blocks at each distance gives

\[
 n(1-\epsilon_n)\le F_i\le nh_n,\qquad
 n^3(1-\epsilon_n)\le C_n\le n^3h_n.                 \tag{RG6}
\]

The row sum of \(G_n\circ G_n\) is at most
\(n(1+2\sum_{r\ge1}\lambda_n^{2r})=nb_n\).
Since M is a covariance matrix, the chosen u therefore gives
\(0\preceq M\preceq I\). Directly from RG6,

\[
 \frac{(1-\epsilon_n)^4}{n b_n h_n^2}
 \le A_n\le
 \frac{h_n^4}{n b_n(1-\epsilon_n)^2}.                \tag{RG7}
\]

All h_n,b_n tend to one and ε_n=O(n^−3), proving nA_n→1. In particular
relative errors below must be compared with 1/n; an absolute o(1) would not
suffice.

## Weak-bridge density and the original deficit

Let μ_0 be the single-spin law with the n−1 weak joining edges removed, with
the source and within-block couplings unchanged. It has n independent blocks.
The weak-edge energy U obeys |U|≤η_n, so the exact normalized density comparison
is

\[
 e^{-2\eta_n}\le\frac{d\mu}{d\mu_0}
 =\frac{e^U}{E_0e^U}\le e^{2\eta_n}.                \tag{RG8}
\]

Let C_0 and m_{4,0} be the source variance and fourth moment under μ_0. Since
X² and X⁴ are nonnegative,
\(C_n/C_0\in[e^{-2\eta_n},e^{2\eta_n}]\) and
\(EX^4/m_{4,0}\in[e^{-2\eta_n},e^{2\eta_n}]\). Consequently the ratio of
the two normalized fourth moments lies between e^−6η_n and e^6η_n.
The original zero-field finite Wick inequality gives m_{4,0}/C_0²≤3, whence

\[
 |\delta_n-\delta_{0,n}|
 \le\frac32(e^{6\eta_n}-1)=O(\eta_n).                \tag{RG9}
\]

For one block write C_b=EX_b² and δ_b for its deficit. Its free-path estimate
gives C_b≥n²(1−ε_n), while Jensen and |X_b|≤n imply

\[
 1\le EX_b^4/C_b^2\le(1-\epsilon_n)^{-2}.
\]

Thus δ_b→1. Independence and fourth-cumulant additivity give
\(\delta_{0,n}=\delta_b/n\). Since η_n=O(n^−7)=o(1/n), RG9 proves
nδ_n→1. This comparison retains the normalizer and pays the error relative to
the vanishing deficit.

## Actual even source remains smaller than A

Let ν=μ⊗μ and ν_0=μ_0⊗μ_0. From RG8 the two-replica density is between
e^−4η_n and e^4η_n. Conditioning on any q preserves the exact bounds

\[
 e^{-8\eta_n}\le
 \frac{d\nu(\,\cdot\mid q)}{d\nu_0(\,\cdot\mid q)}
 \le e^{8\eta_n}.                                   \tag{RG10}
\]

There is no zero-probability issue: every spin configuration and every q
configuration in these finite models has positive probability. Under ν_0,
conditioning on q still factors over the blocks, and simultaneously flipping
both replica layers in a block preserves that conditional law. Thus
\(E_0[X_b\mid q]=0\), all cross-block terms in
\(E_0[X^2\mid q]\) vanish, and

\[
 m_0(q):=E_0[X^2/C_0\mid q]
   =\frac1n\sum_{b=1}^n E_0[X_b^2/C_b\mid q_b]
   \le\frac1{1-\epsilon_n}.
\]

By RG10 and C_0/C_n≤e^2η_n,
\(m(q)\le e^{10\eta_n}m_0(q)\le e^{10\eta_n}/(1-\epsilon_n)\).
Since m≥0 and Eνm=1, this gives

\[
 V_m(t)\le\operatorname{Var}_\nu(m)
 \le \frac{e^{10\eta_n}}{1-\epsilon_n}-1
 =O(\epsilon_n+\eta_n)\quad(t\ge0).
\]

Divide by the explicit lower bound in RG7:

\[
 \boxed{\sup_{t\ge0}\frac{V_m(t)}{A_n}
 =O\!\left(n\epsilon_n+n\eta_n\right)
 =O(n^{-2})\longrightarrow0.}                       \tag{RG11}
\]

This is a bound for the actual conditional source, not an unconditional raw
source bound multiplied by a growing source maximum. The conditional block
symmetry and the exact density comparison are why the estimate remains useful
relative to A_n.

## Lower majorant: each comparison block aligns

Fix a rung realization r. Remove the weak horizontal bridges from the
positive comparison graph. Correlations within a block cannot increase on
deletion, by GKS. Apply the SG7–SG8 argument to its strong bilayer path.
If \(R_b=\sum_{i\in b}|r_i|\) and
\(c_b=(\tanh R_b-2\epsilon_n)_+\), then for x,y in block b,

\[
 G^+_r(\sigma_x,\sigma_y)\ge1-\epsilon_n,\qquad
 G^+_r(\sigma_x,\tau_y)\ge c_b.
\]

Restrict RG3 to the ordered pairs x≠y in the block of i, and use C_n≤n³h_n.
This yields

\[
 B_i(r)\ge
 \frac{2u_i}{n}
 \frac{(1-1/n)(1-\epsilon_n)}{h_n}\,c_b.             \tag{RG12}
\]

Under the actual Gaussian output, conditional on any original q,
\(r_i=tq_i/(nb_n)+\sqrt{t/(nb_n)}\,\xi_i\).
For every block and every q,

\[
 R_b\ge\sqrt{\frac{t}{nb_n}}\sum_{i\in b}|\xi_i|
       -\frac{t}{b_n}.
\]

For fixed t>0 the right side tends to infinity in probability by the ordinary
law of large numbers, uniformly over blocks and q. Hence
\(\inf_bE c_b^2\to1\), under the actual output mixture. Squaring RG12,
summing over the n vertices in each of the n blocks and taking expectations gives

\[
 \liminf_{n\to\infty}nE\sum_iB_i(r(t))^2\ge4.        \tag{RG13}
\]

Only within-block terms of the full comparison graph were retained; no false
decoupled propagator upper bound was used.

## Upper majorant: all cross-block corrections are paid

For a fixed r, compare the full positive doubled-graph law with the one having
all weak horizontal bridges removed. Their energy difference has absolute
value at most 2η_n. The normalized density is therefore between e^−4η_n and
e^4η_n, uniformly over r. In the disconnected law every block has its own
simultaneous spin-flip symmetry, so a spin correlation between two different
blocks is zero. It follows that every such correlation in the full positive
law is at most

\[
 d_n=e^{4\eta_n}-1.                                  \tag{RG14}
\]

Indeed the absolute change in the expectation of a bounded spin product is
at most \(E_0|dP/dP_0-1|\le e^{4\eta_n}-1\).
For a fixed observation vertex i, each of the two source sums
\(\sum_xG^+_r(\sigma_x,\sigma_i)\) and
\(\sum_xG^+_r(\sigma_x,\tau_i)\) is at most
\(n+(n^2-n)d_n\). Enlarge the off-diagonal source sum in RG3 to all pairs
and use C_n≥n³(1−ε_n). The resulting uniform upper bound is

\[
 \sum_iB_i(r)^2\le
 \frac4{n b_n(1-\epsilon_n)^2}
       [1+(n-1)d_n]^4.                              \tag{RG15}
\]

Here nd_n=O(nη_n)=O(n^−6), so the upper bound multiplied by n tends to four.
Together with RG13 and nA_n→1 this proves the first limit in RG5.
RG7 and RG15 also bound \(\sum_iB_i^2/A_n\) by a constant independent of n
and time. Dominated convergence on [0,t], with the isolated time zero omitted,
proves the second limit in RG5.

## Quantifier and scope

Given any t_0>0 and finite K>0, choose
\(0<t<\min(t_0,4/K)\), and then choose n sufficiently large. RG5 gives
\(E\sum_iB_i(r(t))^2>KtA_n\), while this same connected model has arbitrarily
small δ_n and A_n by RG4. Nonpositive K is ruled out by the positive limit.
Thus connectedness or a small-deficit restriction does not recover the proposed
universal estimate for B.

The actual even response satisfies the stronger RG11, so the sought posterior
bound is not refuted. The source law, baseline normalizer and actual output
mixture have all been retained. This is a connected nearest-neighbor path
family with n-dependent strong and weak couplings, not the homogeneous
infinite critical cubic model. It cannot exclude a theorem using that model's
additional geometry or fixed coupling.

The practical obstruction is narrower: taking every Gaussian rung to its
absolute value before the clock comparison can lose the needed quadratic time
scale even on a connected family with vanishing original fourth deficit.
A replacement method must retain the relevant cancellation or source-specific
response before that enlargement. No original scaling-limit obligation is
closed here.
