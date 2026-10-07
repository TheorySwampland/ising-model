# Allocation deficit and the role of the intervening geometry

Research date: 2026-10-08. This is a detailed report to the lattice-response parent. It concerns the exact allocation law of [replica-localization.md](../work/replica-localization.md), not a new assumption on the continuum defect. The local deficit below is strict but independent of separation. The explicit strip calculation proves that endpoint adjacency and the signed allocation field alone cannot supply a factor tending to zero with separation.

## Local deficit

Write the folded allocation weight as

\[
w(A)=Z_{H[A],2J}Z_{H[A^c],2J}
e^{2\sum_{x\in A}h_x},\qquad J_e\ge0.
\]

For an edge \(ab\), define

\[
R_{ab}=\cosh^2(2J_{ab}),\qquad
M_x=\cosh\left(2\sum_{y:y\sim x}J_{xy}\right),
\]

\[
\epsilon_x^0=\frac1{1+e^{2h_x}M_x},\qquad
\epsilon_x^1=\frac1{1+e^{-2h_x}M_x},\qquad
\rho_{a\to b}=\frac1{1+(R_{ab}-1)\epsilon_a^0\epsilon_b^1}.
\tag{1}
\]

If \(f\ge0\) is increasing and vanishes when \(a\notin A\), and \(g\ge0\) is decreasing and vanishes when \(b\in A\), then

\[
\boxed{\mathbb E(fg)\le\rho_{a\to b}\,\mathbb E f\,\mathbb E g.}
\tag{2}
\]

The factor is strictly below one when \(J_{ab}>0\) and the couplings and fields are finite. Here the direction \(a\to b\) records which endpoint is required to be occupied and which empty; it does not orient the graph edge.

To prove (2), first condition on all allocations except \(a,b\), and write their conditional probabilities as \(p_{ij}\). The conditional odds ratio obeys

\[
\frac{p_{00}p_{11}}{p_{10}p_{01}}\ge R_{ab}.
\tag{3}
\]

Indeed, each of the two color partition ratios is at least \(\cosh(2J_{ab})\). With the direct edge removed, the ratio is at least one by the established partition supermodularity. Adding that edge multiplies its two-endpoint partition function by
\(\cosh(2J_{ab})[1+\tanh(2J_{ab})\langle\sigma_a\sigma_b\rangle]\), at least \(\cosh(2J_{ab})\) by ferromagnetic positivity.

The single-site conditional odds are between \(e^{2h_x}/M_x\) and \(e^{2h_x}M_x\). This follows by adding the site to each of the two color graphs: the partition ratio is twice an expectation of a hyperbolic cosine whose argument has absolute value at most \(2\sum_yJ_{xy}\). Hence all conditional laws satisfy

\[
\mathbb P(x\notin A\mid\text{other sites})\ge\epsilon_x^0,
\qquad
\mathbb P(x\in A\mid\text{other sites})\ge\epsilon_x^1.
\tag{4}
\]

In particular \(p_{01}\ge\epsilon_a^0\epsilon_b^1\). Since only state \(10\) can contribute to \(fg\), monotonicity gives

\[
\frac{\mathbb E(fg\mid\text{rest})}
{\mathbb E(f\mid\text{rest})\mathbb E(g\mid\text{rest})}
\le\frac{p_{10}}{(p_{10}+p_{11})(p_{00}+p_{10})}
=\frac1{1+[(p_{00}p_{11})/(p_{10}p_{01})-1]p_{01}}
\le\rho_{a\to b}.
\tag{5}
\]

The zero-denominator cases are trivial. By the allocation lattice condition, the conditional expectation of \(f\) is increasing in the remaining allocation, and that of \(g\) is decreasing. Applying their negative FKG covariance after averaging proves (2).

There is a two-endpoint version. For four distinct sites with edges \(ab\) and \(cd\), if \(f\) also vanishes when \(c\notin A\) and \(g\) also vanishes when \(d\in A\), then

\[
\boxed{\mathbb E(fg)\le
\rho_{a\to b}\rho_{c\to d}\,\mathbb E f\,\mathbb E g.}
\tag{6}
\]

The point requiring care is that the second direct-edge odds bound survives integration over the first pair. Let \(\eta_x=\mathbf1_{x\in A}\). Dividing \(w\) by \(R_{cd}^{\eta_c\eta_d}\) preserves every elementary lattice inequality: only the \((c,d)\) square changes, and (3) bounds its change. A marginal of a positive log-supermodular weight is again log-supermodular. The factor \(R_{cd}^{\eta_c\eta_d}\) is unaffected by summing over \(a,b\); consequently the marginal still has conditional \((c,d)\) odds ratio at least \(R_{cd}\). The bounds (4) survive marginalization by conditional averaging. Finally the first conditional expectations retain their required zeros at \(c\) and \(d\), so the argument for (2) can be applied a second time.

For the actual folded cubic boundary, the degree is at most five, \(J=\beta_c\), and \(|h|=\beta_c\). Thus a common factor valid for every orientation is

\[
\rho_*=
\left[1+\frac{\sinh^2(2\beta_c)}
{[1+e^{2\beta_c}\cosh(10\beta_c)]^2}\right]^{-1}<1.
\tag{7}
\]

Applying (6) to the four mixed-color terms gives the strict refinement

\[
C(n)\le\rho_*^2v^2
\big[G_c(0,0,n)^2+G_c(0,1,n)^2\big],\qquad n\ge1.
\tag{8}
\]

This changes the constant, not the exponent or the inverse-gap endpoint. No new verification of the already reviewed folding or bulk comparison is needed for this consequence.

## Exact obstruction to an endpoint-only distance factor

Fix \(J>0\) and \(h>0\). Let \(H_n\) have two longitudinal chains \(p_0,\ldots,p_n\) and \(q_0,\ldots,q_n\), with coupling \(J\) on their chain edges and only two transverse edges, \(p_0q_0\) and \(p_nq_n\), also of coupling \(J\). Put the on-site interlayer fields \(h_{p_k}=h\), \(h_{q_k}=-h\) for every \(k\). This is a bounded-degree nearest-neighbor subgraph with the same fixed field step and adjacent endpoint pairs. It deliberately lacks the intermediate transverse edges of the full cubic model.

For one chain the four-state rung transfer is

\[
T_h((\sigma,\tau),(\sigma',\tau'))
=\exp\{J(\sigma\sigma'+\tau\tau')
+\tfrac h2(\sigma\tau+\sigma'\tau')\}.
\tag{9}
\]

Let

\[
e_s=(|++\rangle-|--\rangle)/\sqrt2,
\qquad e_d=(|+-\rangle-|-+\rangle)/\sqrt2.
\]

Their eigenvalues for \(T_h\) are

\[
\lambda_s=2e^h\sinh(2J),\qquad
\lambda_d=2e^{-h}\sinh(2J),
\tag{10}
\]

while the Perron eigenvalue is

\[
\lambda_0=2\cosh(2J)\cosh h
+2\sqrt{1+\cosh^2(2J)\sinh^2h}.
\tag{11}
\]

For \(T_{-h}\), the labels \(s,d\) in (10) exchange. Let \(Q=T_h\otimes T_{-h}\), and let the endpoint vector be

\[
b=\exp\{\tfrac h2(\sigma_p\tau_p-\sigma_q\tau_q)
+J(\sigma_p\sigma_q+\tau_p\tau_q)\}.
\tag{12}
\]

The exact partition function is \(Z_n=\langle b,Q^nb\rangle\). Put \(O=s_pd_q\). A direct four-state calculation gives

\[
Ob=2e^h e_s\otimes e_d,
\qquad
\mathbb E(s_{p_0}s_{p_n}d_{q_0}d_{q_n})
=\frac{4e^{2h}\lambda_s^{2n}}{Z_n}.
\tag{13}
\]

This is exactly the mixed allocation expectation \(\mathbb E[f_{p_0p_n}g_{q_0q_n}]\) in the folding proof.

For completeness the positive asymptotic coefficient can be written explicitly. Use the normalized even basis

\[
e_+=(|++\rangle+|--\rangle)/\sqrt2,
\qquad e_-=(|+-\rangle+|-+\rangle)/\sqrt2.
\]

The Perron vectors are \(\psi_h=xe_++ye_-\), \(\psi_{-h}=ye_++xe_-\), where \(x,y>0\), \(x^2+y^2=1\). Set \(c=\cosh(2J)\) and

\[
\alpha=\langle b,\psi_h\otimes\psi_{-h}\rangle
=2[2cxy+e^hx^2+e^{-h}y^2],
\]

\[
A=\langle s_pb,e_s\otimes\psi_{-h}\rangle
=\langle d_qb,\psi_h\otimes e_d\rangle
=2(cy+e^hx).
\tag{14}
\]

All these coefficients are strictly positive. Since \(h>0\), \(\lambda_s>\lambda_d\), and the largest permitted eigenvalue in each single-color source sector is \(\lambda_s\lambda_0\). Consequently

\[
Z_n\sim\alpha^2\lambda_0^{2n},\qquad
\mathbb E(s_{p_0}s_{p_n})
\sim\mathbb E(d_{q_0}d_{q_n})
\sim\frac{A^2}{\alpha^2}
\left(\frac{\lambda_s}{\lambda_0}\right)^n.
\tag{15}
\]

Combining (13)–(15) yields

\[
\boxed{\lim_{n\to\infty}
\frac{\mathbb E[f_{p_0p_n}g_{q_0q_n}]}
{\mathbb E f_{p_0p_n}\,\mathbb E g_{q_0q_n}}
=\frac{4e^{2h}\alpha^2}{A^4}>0.}
\tag{16}
\]

Equivalently, with \(r=y/x\), the limit is

\[
\frac{e^{2h}[2cr+e^h+e^{-h}r^2]^2}
{(cr+e^h)^4}.
\]

Allocation FKG bounds this number above by one; (6) improves its upper bound to the corresponding two-endpoint constant. The significance is its strict positivity. A bound \(\mathbb E(fg)\le\gamma(n)\mathbb E f\mathbb E g\) with \(\gamma(n)\to0\), based only on this folded-law structure, bounded local couplings, endpoint adjacency, and the nonzero signed field step, is false. The example works with \(J=h=\beta_c\) as well as at any other positive values; it is not an assertion about the full critical cubic graph.

The vector itself also has the exact numerator

\[
\langle Bb,Q^nBb\rangle
=4e^{2h}\lambda_s^{2n}+4e^{-2h}\lambda_d^{2n},
\quad B=s_pd_q+d_ps_q.
\]

Thus the obstruction is visible in the same reflection-odd local channel, not just an unrelated allocation function.

## Review

The `local_deficit` child independently derived the direct-edge odds ratio, the finite-energy bounds, the conditional covariance factor, and the persistence needed to multiply two endpoint factors. Its `ladder_ratio` child independently checked the endpoint-only strip transfer identity and the positive limiting mixed-color ratio for \(h>0\). A subsequent audit of this written note checked \(\alpha,A\), both single-color source sectors, the asymptotic coefficient, and the vector numerator. The restriction \(h>0\) matters for the chosen orientation: reversing the field step changes the dominant propagation sector. No claim of a full-lattice critical counterexample or a second inverse-gap moment is made.
