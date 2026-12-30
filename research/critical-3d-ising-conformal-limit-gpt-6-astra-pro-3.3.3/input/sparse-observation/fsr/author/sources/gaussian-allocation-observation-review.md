# Nonparticipant review of Gaussian allocation observation

Unit: Ising 3.3.6. Reviewer: endpoint-bridge contributor. Author: energy contributor. Verdict: **PASS** for the complete manuscript (GA1)–(GA26), its actual critical finite-observation scope, and its fixed nonnegative summable-source passage. No mathematical revision is requested.

Reviewed [gaussian-allocation-observation.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md), mathematical freeze SHA-256 e201ad1fc74893c7918eb75619d2f9f9a3354df56ad115fd4e7cff3c80b61838. The proof was read in full and independently reconstructed. The reviewer previously performed a bounded literature intake but did not develop this Gaussian proof. The companion BSC manuscript is not a premise of this review. The Gaussian filtering framework and the linear odd projection are overlapping general mechanisms, not separate new theorems obtained by treating one channel as the other.

The sole computational replay was the submitted exact 65-term certificate, after independently checking its grouped-spin law and moment formulas. There was no new graph, parameter, or generic-bound scan.

An additional, separately submitted Section 8 containing (GA27)–(GA29) subsequently passed the incremental nonparticipant review recorded below. The original GA1–GA26 review and its mathematical freeze are preserved.

Final canonical manuscript SHA-256: 11e330c27ac42e7e7aebde514a6883d0f0c1ac93cf928083429f2c649dec239c. The author subsequently changed only the header and closing review metadata after the clarified GA1–GA29 mathematical freeze 4fc139aea1b90ba9c63be8d16ec50f8a4d90d1d2a9a3db1573e5279b186c8d3f. All original and incremental mathematical review scopes below remain unchanged.

## 1. Original source, complete allocation and the observation sigma-field

The retained source densities are those of the separately reviewed [query-bridge.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md), canonical SHA-256 a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca. In particular their mean-one normalization, opposite allocation monotonicities, and actual critical complete-allocation product identity are inputs at their proved scopes. No newly chosen mark prior or additional vacuum current enters the Gaussian experiment.

Directly adding and subtracting the two squares in (GA2) gives
\[
m=\frac{E(X^2+(X')^2\mid q)}{2C},\qquad
r=\frac{E(XX'\mid q)}{C}.
\]
Replica interchange preserves \(q\), so the two conditional square expectations coincide. This proves (GA3). Flipping the entire second original replica maps \(q\) to \(-q\), preserves \(X^2\), and changes the sign of \(XX'\). It gives the even/odd assertions and the displayed means.

For a static latent \(q\), the likelihood of the observed Brownian path up to time \(t\), relative to a zero-drift Brownian path, is
\[
\exp\left\{\sum_i u_iq_iO_i(t)-\frac t2\sum_i u_i^2q_i^2\right\}.
\]
Since \(q_i^2=1\), the second term is independent of the latent state. Thus the full observation path has the posterior (GA5), depending only on the endpoint \(O(t)\). This verifies sufficiency and every factor of \(t\) and \(u_i\). For \(t>0\), division by \(\sqrt t\) indeed gives signal \(\sqrt t\,\operatorname{diag}(u)q\) plus standard independent Gaussian noise.

The posterior is an arbitrary signed external-field tilt of the actual allocation measure. The field factor satisfies the lattice-condition equality, so it preserves the allocation lattice condition and FKG. This does not make the allocation into a product law or into an ordinary pair-interaction Ising model.

## 2. Filtering, signed deficit and relative-entropy normalization

For each coordinate, \(W_i(t)=O_i(t)-\int_0^t u_iE(q_i\mid\mathcal F_s)\,ds\) is the innovations martingale. Its joint quadratic variation is \(tI\), so the vector is standard Brownian in the observation filtration. All latent coordinates are bounded, making the integrability required for this argument immediate for finite \(I\).

Differentiating the finite exponential-tilt numerator and denominator and applying Itô gives the drift-free conditional-mean equation
\[
dF_t=\sum_i u_i\operatorname{Cov}_t(F,q_i)\,dW_i.
\]
For an infinite latent allocation this same computation involves only a finite sum in the exponent and bounded \(F\). No finite-to-infinite interchange of a complete conditional law is needed.

Write \(c_i^F=\operatorname{Cov}_t(F,q_i)\). The product rule gives
\[
\frac d{dt}E(f_tg_t)=\sum_i u_i^2E(c_i^fc_i^g).
\]
Posterior FKG and the opposite monotonicities yield \(c_i^f\ge0\), \(c_i^g\le0\). Since \(c_i^m=(c_i^f+c_i^g)/2\), \(c_i^r=(c_i^f-c_i^g)/2\), one has
\[
c_i^fc_i^g=(c_i^m)^2-(c_i^r)^2,\qquad
|c_i^m|\le c_i^r.
\]
This proves (GA7)–(GA8), including the pointwise sign. Finally,
\[
\delta-\delta_t=E(f_tg_t-fg)=-E\operatorname{Cov}_t(f,g)\ge0,
\]
which verifies (GA9) with the original full-allocation fourth-deficit normalizer.

For a mean-one nonnegative allocation density \(a\), the observed source has density \(a_t\). Itô applied to \(z\log z\) gives
\[
\frac d{dt}E[a_t\log a_t]
=\frac12E\frac{\sum_i u_i^2\operatorname{Cov}_t(a,q_i)^2}{a_t}.
\]
Bayes under the source gives
\[
E_a(q_i\mid\mathcal F_t)-E(q_i\mid\mathcal F_t)
=\frac{\operatorname{Cov}_t(a,q_i)}{a_t}.
\]
Changing the outer expectation to the source multiplies by \(a_t\), proving precisely the second equality in (GA10). It would be incorrect to omit this denominator or average the squared bias under the base measure without the density. Positive regularization, if used, can be normalized before passing to the limit.

I independently opened [Guo–Shamai–Verdú, fixed arXiv v1](https://arxiv.org/html/cs/0412108v1), Section II.B, equations (19)–(22), and checked that its vector MMSE is the error of the weighted signal \(Hq\). Thus the separately stated mutual-information derivative is \(\tfrac12\sum_i u_i^2E\operatorname{Var}_t(q_i)\), in natural logarithms. That classical identity is distinct from the source-relative-entropy formula reconstructed here.

## 3. Mixed covariance equation and the negative drift

Independently apply the filter to \(Fq_i\) and subtract the Itô differential of \(F_t\langle q_i\rangle_t\). The stochastic coefficient in coordinate \(j\) is
\[
u_j\left\langle(F-F_t)(q_i-\langle q_i\rangle_t)
(q_j-\langle q_j\rangle_t)\right\rangle_t,
\]
where the last two centered factors are multiplied. The drift is
\[
-\sum_j u_j^2
\operatorname{Cov}_t(F,q_j)\operatorname{Cov}_t(q_i,q_j).
\]
Multiplication by \(u_i\) gives exactly
\[
db^F=H^F\,dW-Rb^F\,dt.
\]
The minus sign and the factor \(u_i u_j^2\) are therefore fixed by the product correction, not an asserted covariance contraction principle. The matrix \(R\) is positive semidefinite because it is a diagonally weighted covariance matrix for the actual posterior.

The quadratic variation of \(F_t\) gives \(V_F'=E\|b^F\|^2\). Applying Itô once more to \(\|b^F\|^2\), taking expectations and using bounded coefficients gives
\[
V_F''=E\|H^F\|_{\mathrm{HS}}^2-2E[(b^F)^TRb^F].
\]
For \(F=m\), evenness gives \(b^m(0)=0\), and \(m_0=1\) gives \(V(0)=0\). Integrating twice yields (GA14); dropping the nonpositive drift term proves the stated upper bound. This checks (GA11)–(GA14) and does not insert an unproved uniform bound for \(H^m\).

## 4. Initial spin contraction, spectral estimate and odd projection

Replica independence yields \(E(q_iq_j)=G_{ij}^2\) and
\[
E(rq_i)=\frac{E(X\sigma_i)^2}{C}=a_i.
\]
Moreover,
\[
E(mq_iq_j)=\frac{G_{ij}}C E(X^2\sigma_i\sigma_j),
\]
so subtracting \(E(m)E(q_iq_j)=G_{ij}^2\) gives (GA16).

The original GKS and repeated-label Lebowitz inequalities imply
\[
0\le\operatorname{Cov}(X^2,\sigma_i\sigma_j)
\le2E(X\sigma_i)E(X\sigma_j).
\]
Nonnegative \(w\) is essential in this contraction. Multiplying by \(G_{ij}/C\) gives (GA17). When \(i=j\), the left covariance vanishes, as required.

At time zero all posterior means of \(q_i\) vanish, and \(m_0=1\). Thus \(H^m_{ij}(0)=u_i u_j\operatorname{Cov}(m,q_iq_j)\). Squaring the entrywise bound and summing gives
\[
\|H^m(0)\|_{\mathrm{HS}}^2
\le4\sum_{ij}u_i^2u_j^2G_{ij}^2a_i a_j
=4(ua)^TM(ua)\le4A.
\]
This verifies all factors in (GA18). Continuity at a fixed finite experiment gives the stated second-order expansion, but no uniform remainder as the graph or observation window grows.

For the odd estimate, \(Y_t=O(t)/\sqrt t\) has mean zero and covariance \(I+tM\), while \(\operatorname{Cov}(r,Y_t)=\sqrt t\,ua\). The posterior \(r_t\) is the full conditional projection onto the observation sigma-field. Its squared norm dominates the projection onto the linear span of \(Y_t\), giving
\[
E r_t^2\ge t(ua)^T(I+tM)^{-1}(ua)\ge\frac{tA}{1+t}.
\]
The inverse is well-defined even if \(M\) is singular or some strengths vanish. Combining the proved upper bound on \(V\), the exact even/odd identity and \(\delta_t\le\delta\) yields (GA20). Its remaining averaged-kernel hypothesis is clearly marked as unproved, and a lower estimate for the intended spatial \(A\) remains separate.

## 5. Independent reconstruction of the original \(K_{64}\) certificate

Let \(T=\sum_{i=1}^n\sigma_i\) for an exchangeable original Ising model. Counting ordered labels gives
\[
ET^2=n+n(n-1)g,\qquad
ET^4=n(3n-2)+(6n-8)n(n-1)g+(n)_4h.
\]
For the overlap sum \(S=\sum_i\sigma_i\tau_i\), independence replaces distinct-label moments \(g,h\) by \(g^2,h^2\). Subtracting \(3(ES^2)^2\) therefore gives exactly (GA21), including the coefficient \(-8n(n-1)g^2\).

At \(n=64\), the original energy for \(k\) plus spins is \(J[(2k-64)^2-64]/2\). With \(r=k-32\) and \(e^{2J}=65/63\), the spin-dependent factor is \((65/63)^{r^2}\). Multiplying all weights by the same \(63^{1024}\) gives precisely the integers in (GA22); both exponents are nonnegative for all 65 choices. Solving the two original moment identities for \(g,h\) gives the coefficients \(6n-8=376\) and \(3n(n-2)=11904\) in (GA23).

I read the certificate and replayed exactly its submitted command:

    uv run --no-project python check/gaussian_allocation_certificate.py

It passed all integer/Fraction assertions, including \(0\le g<13/100\), \(h>4/125\), the strict positive rational bound \(395456368/390625\), and the stronger diagnostic interval \(1793<\kappa_4(S)<1794\). The diagnostic decimal values are not proof inputs.

The checked artifacts are:

| Artifact | SHA-256 |
| --- | --- |
| [gaussian_allocation_certificate.py](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/gaussian_allocation_certificate.py) | 6debf94a0c1dfeed341dab4f7161609aa04db76cab0c78cf595fa202bbbdb7a8 |
| [gaussian_allocation_certificate.json](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/gaussian_allocation_certificate.json) | 2259df932d8b6d0128d9f7d2065cdd1aa8f08ffbd8c35cae8d267ed7a2a2e77b |

The signs used to replace \(g\) by its upper bound and \(h\) by its positive lower bound in (GA24) are correct.

## 6. From the exact cumulant to a positive-probability posterior violation

Finite support makes \(K(z)=\log E e^{zS}\) real analytic near zero; global flip makes it even. Its fourth derivative is the cumulant just certified. Thus
\[
K''(z)-K''(0)=\tfrac12\kappa_4(S)z^2+O(z^4)>0
\]
for all sufficiently small nonzero \(z\).

At zero field, the overlap covariance has diagonal one and off-diagonal \(g^2\). Uniform \(u=(1+63g^2)^{-1/2}\) makes its weighted top eigenvalue exactly one. At a uniform tilt, exchangeability makes the all-ones vector an eigenvector of the weighted posterior covariance, with eigenvalue \(u^2\operatorname{Var}_z(S)/64>1\). Hence its norm exceeds one; this also excludes the asserted Loewner bound.

The violation is strict and continuous in all posterior field coordinates, so it holds on an open neighborhood of a uniform field. Under the actual Gaussian experiment at every \(t>0\), the field \(uO(t)\) is a finite mixture of nondegenerate Gaussian densities. Every such neighborhood has positive probability. The counterexample therefore concerns an actual random posterior event, not a zero-probability equality of all observations.

It rejects pathwise covariance domination from the initial operator hypothesis. It does not bound \(H^m\) adversely under the channel average, and says nothing by itself about failure of a uniform \(V(t)\le Kt^2A\) theorem. The complete graph and degree 63 are expressly outside the nearest-neighbour cubic geometry. These restrictions are correctly stated.

## 7. External-field comparison and actual critical passage

I independently read [Ding–Song–Sun, fixed arXiv v3](https://arxiv.org/pdf/2107.09243v3), Corollary 1.3 on printed page 2, together with its finite ferromagnetic pair-interaction setup. It concerns the covariance of single spins under external fields. In the manuscript's two-replica lift (GA26), arbitrary Gaussian fields become signed vertical interactions; even when positive, \(q_i\) is a product of two spins. The quoted theorem therefore does not make the required product-covariance assertion. Conditioning one original layer changes the marginal of the other through its partition function, so discarding the covariance of conditional means is invalid. No such step is used in the proved Gaussian flow.

For the actual critical state, the source observables are the already constructed complete-allocation conditional expectations with monotone induced-domain versions. Only a finite observation set is tilted. Posterior FKG follows from the lattice-condition input and finite-cylinder approximation; the bounded monotone source approximations permit its use for \(f\) and \(g\). The Gaussian calculations are then performed directly on that actual measure. The argument does not exchange thermodynamic limits with conditioning on the whole allocation.

The initial spin moments, GKS and repeated-label inequalities pass through ordinary finite-source free-box limits. For fixed nonnegative summable \(w\), common-background truncation bounds the squared-field errors by a constant times \(W^2-W_A^2\), with a positive eventual diagonal lower bound on \(C_A\). Conditional expectation is a contraction in the uniform norm, so the source densities, posterior means and every finite matrix coefficient converge uniformly. At bounded times and fixed \(I,u\), the same bounded coefficient estimates justify the integrated identities. There is no uniformity over an enlarging observation set or changing source scale.

## Final decision

All GA1–GA26 statements pass in their written scopes. The exact flow, initial spectral control, odd linear-projection bound and original-Ising pathwise obstruction are valid. Neither the initial coefficient nor the counterexample has been promoted into the unresolved averaged even-mode theorem. The proof remains an exact reduction of that missing estimate, not a positive macroscopic critical-deficit or conformal-limit theorem.

## Incremental nonparticipant review: GA27–GA29

The author submitted a new Section 8 at v2 SHA-256 f5198b0f75390caa60612747909e62083e688eb764f05501004f209b9cc7ce85, without changing GA1–GA26. The reviewer requested one scope clarification in the justification of the positive diagonal lower bound: use the already proved actual density projection \(m=E_{\mathcal B}(\rho\mid q)\), rather than asserting a new complete infinite spin disintegration. The corrected mathematical freeze is SHA-256 4fc139aea1b90ba9c63be8d16ec50f8a4d90d1d2a9a3db1573e5279b186c8d3f. All GA1–GA29 formulas remained unchanged.

The [saved strict v1-to-v2 patch](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/gaussian-allocation-v2.patch) has SHA-256 e0db3ddd5990442c5a6f43b34a20747b284d20c5d1e45a30c1599582784cd346. I also independently removed the added Section 8 and reversed the sole subsequent section-number change; hashing the reconstructed text reproduced exactly the original e201ad1fc74893c7918eb75619d2f9f9a3354df56ad115fd4e7cff3c80b61838. Thus no earlier proof or certificate was silently modified.

**Verdict for the added section: PASS.** Its identities were independently reconstructed as follows.

For \(Z=\operatorname{diag}(u)q_I\), the base mean is zero and its covariance is \(M\). Total covariance under the actual base observation experiment gives
\[
M=E R_t+\operatorname{Cov}(z_t),
\]
which proves (GA27). This is a bound on the expectation of the posterior covariance matrix, not a pointwise matrix bound and not a bound on the expectation of its operator norm.

For the source posterior, the corrected lower-bound proof uses precisely the previously reviewed full-output density:
\[
\rho=\frac1C\sum_D W_D^2\ge\frac1C\sum_xw_x^2>0,\qquad
m=E_{\mathcal B}(\rho\mid q).
\]
Conditional expectation preserves the bound, so \(m_t\) has the same strictly positive lower bound at a fixed source. The actual source posterior is \(m\,\mu_t/m_t\), and
\[
z_t^m-z_t=\frac{\operatorname{Cov}_t(m,Z)}{m_t}
=\frac{b_t}{m_t}.
\]
Centering under that source posterior gives
\[
E_t[m(Z-z_t)(Z-z_t)^T]
=m_tR_t^m+\frac{b_tb_t^T}{m_t}.
\]
Subtracting \(m_tR_t\) proves (GA28), including both its density factor and the positive rank-one mean-shift correction. This argument neither substitutes an independent source configuration nor changes the base outer expectation.

Evenness of \(m\) implies \(E_mZ=0\). At time zero,
\[
H_0^m=E[(m-1)ZZ^T],\qquad
\operatorname{Cov}_m(Z)=M+H_0^m.
\]
Total covariance under the original source experiment gives
\[
\operatorname{Cov}_m(Z)=E_mR_t^m+E_m[z_t^m(z_t^m)^T].
\]
On the observation sigma-field the source density is \(m_t\), so converting both terms to base expectations yields exactly (GA29). The right initial matrix is positive semidefinite because it is a covariance; no positivity of \(H_0^m\) alone is asserted.

All terms are finite-dimensional bounded conditional moments at a fixed source. The common-background source truncation and its positive denominator pass these identities to fixed nonnegative summable sources. The actual critical versions use the already established density projection and ordinary conditional expectation, requiring no new thermodynamic/quenched interchange.

The two covariance budgets control first moments in the positive-semidefinite order. They do not in this manuscript control the squared Hilbert–Schmidt norm of the covariance difference and rank-one term in (GA28), averaged with its actual source factors. The missing estimate in (GA20) remains missing. This distinction is stated accurately. No certificate replay was needed for this incremental addition.
