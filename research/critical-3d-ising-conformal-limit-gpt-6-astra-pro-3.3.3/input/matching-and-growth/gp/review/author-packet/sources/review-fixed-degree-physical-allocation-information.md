# Independent review of fixed-degree physical allocation information

Batch 93 adoption, 2026-10-08 UTC: exact completed review raw blob 13b865a03309a597932e141ac0fcf5299a922a9e, concerning author raw e636e06164fb5facbcb1ec0f23d79e2c34e652f7; this insertion adds no review vote and changes no frozen proof. See [the adoption audit](../../../../own93-intake/sources/input/total-dose-and-quotient-source-audit.md).

Unit Ising 3.3.3. Reviewer: retained_profile_continuation. Author: current_six_degree_continuation. Decision: **PASS for QPI1–QPI13 and all unnumbered arguments in the frozen version, with zero mandatory mathematical or scope changes.** This review concerns the exact original-law polynomial spaces defined there, not a full-posterior estimate.

The reviewed author manuscript is blob **e636e06164fb5facbcb1ec0f23d79e2c34e652f7**, 16,551 UTF-8 bytes / 233 LF, SHA256 **df1cd3955b3f33018e2cdddf7d4dd062e168175838d5a840df30b9dce535440d**. Its companion is blob **fd15771d9f06f75731675c65e9b04dc81f7356a5**, 23,586 bytes / 385 LF, SHA256 **21f08d74c753fab9e277fad25c6421483729766600132079d6a803b0334e4be4**. Both complete texts were fetched, read and independently rehashed; neither was modified. The stated author freeze was prepared at 22:21:28 UTC and both objects were fully read back at 22:21:47 UTC on 2026-10-08. This reviewer first saw the new proof after that freeze and supplied no derivation, repair or prefreeze mathematical feedback. Root supplied the task/source navigation, not new QPI proof.

I previously independently reviewed PAI, NDT and RLS, and authored/coauthored upstream work including UPF/FPG; those historical roles do not create additional reviews of those ancestors. UPF/FPG, my earlier NDT verdict and the separate raw-record recovery theorem are not substitutes for any step below. The present review is one new nonauthor review of QPI. No author/peer helper, numerical experiment, shell command or graph enumeration was executed.

## 1. The actual law, local channels and allowable observables

At finite volume, two independent original zero-field ferromagnetic replicas give \(q_x=\sigma_x\tau_x\), \(X=\sum w_x\sigma_x\), \(X'=\sum w_x\tau_x\), and \(V=EX^2>0\). Nonnegative nonzero source weights are essential for the coefficient inequalities. The source functions remain \(d=E(XX'/V\mid q)\), \(m=E(X^2/V\mid q)\); conditional interchange of the replicas also identifies this \(m\) with the symmetrized definition in MP. Global reversal of the second replica gives \(Ed=0,Em=1\), odd \(d\), and even \(m\). No allocation prior, conditional source normalizer or physical source is replaced.

For the actual two-record quotient \(Z_\ell=(|Y_\ell|,|Y'_\ell|,\operatorname{sgn}Y_\ell\operatorname{sgn}Y'_\ell)\), its conditional law given both replicas depends only on \(q_{x_\ell}\): simultaneous local reversal of both latent spins and both outputs preserves the quotient. Independent copy noises therefore give a product kernel conditional on the entire \(q\), even when distinct copied labels occupy the same physical site. This is the source-insertion conditional independence needed to use \(d,m\); existence of a conditional kernel for the raw pair alone would not suffice. PAI2–7, fully reread, establish this original channel.

The local posterior is \(T_\ell=\tanh(\sqrt{r_\ell}Y_\ell)\tanh(\sqrt{r_\ell}Y'_\ell)\). For one original unbiased sign, \(b(r)=E\tanh^2(\sqrt rY)\le\min(r,1)\): in the Brownian representation the mean \(a_t=\tanh(t\sigma+B_t)\) obeys \(da_t=(1-a_t^2)dW_t\), so \((Ea_t^2)'=E(1-a_t^2)^2\le1\). Consequently \(e_\ell=ET_\ell^2=b(r_\ell)^2\le r_\ell^2\). Bit-flip symmetry and \(E(Tq)=ET^2\) imply \(E(T\mid q)=eq\), while \(T^2\) has identical conditional laws for the two bit signs. Thus \(U=T/\sqrt e\) satisfies \(E(U\mid q)=\sqrt e\,q\), \(E(U^2\mid q)=1\), and the conditional variance is the deterministic \(1-e\).

For the sign-product subrecord, let \(a(r)=2\Phi(\sqrt r)-1\). Its BSC correlation is \(\eta=a(r)^2\), so \(T=\eta\xi\), \(e=\eta^2\) and \(U=\xi\) at positive rate. Since \(a(r)\le\sqrt{2/\pi}\sqrt r\), \(e\le(2/\pi)^2r^2\le r^2\), and the same identities hold. Zero-rate outputs are independent of the source and may be removed. Distinct copied indices, rather than distinct physical sites, index the monomials; all coincidences of the latter are retained.

The continuous-quotient observable space is exactly the span/closure of square-free monomials \(U_S\) of bounded cardinality, with coefficients fixed before the outputs (but allowed to depend on independent location metadata). Powers or other functions of a single continuous \(U_\ell\), and coefficients selected from observed magnitudes, are not included. In the sign-only case \(U_\ell^2=1\), so these are precisely the usual degree-bounded Walsh polynomials as functions, without an assertion that they are orthogonal under the actual correlated output measure. This scope distinction is correctly stated throughout.

## 2. Highest conditional noise degree and the Gaussian Gram comparison

Set \(\varepsilon_\ell=U_\ell-\sqrt{e_\ell}q_{x_\ell}\). Given \(q\), products of these independent centered variables with distinct supports are mutually orthogonal and have squared norms \(\prod_{\ell\in S}(1-e_\ell)\). In a polynomial \(P=\sum_{|S|\le k}a_SU_S\), the coefficient of the noise product on a support \(S\) of size \(k\) is exactly \(a_S\); no different top support or lower-degree monomial contributes. Integrating the conditional orthogonal expansion yields
\[
 \|P\|_2^2\ge\sum_{|S|=k}a_S^2\prod_{\ell\in S}(1-e_\ell)
 \ge2^{-k}\sum_{|S|=k}a_S^2.
\]
This proves QPI6 for arbitrary mixtures, not only homogeneous polynomials. It also rules out hidden polynomial identities with a nonzero highest coefficient in the stated weak-noise range. Lower conditional coefficients can depend on \(q\); the argument does not discard them or assume independent allocation spins.

For equal-degree supports \(S,T\), conditional second moments at common copied coordinates equal one, so
\[
 E(U_SU_T)=\sqrt{e_{S\triangle T}}\,G_{x_{S\triangle T}}^2\ge0.
\]
DL7 holds for formal repeated labels: a root repeated at another position already supplies a term equal to the parity-canceled left side; otherwise the ordinary first-root current switching argument applies. Iterating gives \(G_{x_1\cdots x_{2h}}\le\sum_\pi\prod_{\{a,b\}\in\pi}G_{x_ax_b}\). Squaring and applying finite-sum Cauchy–Schwarz gives QPI8 with \((2h-1)!!\); at \(h=0\) the empty term is one. This uses only ordinary correlations and Wick pairing, not a general cumulant sign.

Let \(K=D_{\sqrt e}(G^2)D_{\sqrt e}\), \(B=\operatorname{Tr}K^2\), and \(\Sigma=I+K\). The matrix \(K\) is positive semidefinite (the actual \(q\)-covariance with rates) and entrywise nonnegative, including physically coincident labels. In a Wick expansion of Gaussian monomials of covariance \(\Sigma\), pair each common copied index across the two monomials. Those diagonal factors are at least one. Pair the remaining labels according to QPI8; their factors are the needed \(\sqrt{e_a e_b}G_{ab}^2\). All other Gaussian Wick terms are nonnegative, giving an entrywise upper comparison with a constant depending only on the degree. For arbitrary real coefficients one first replaces \(a_S\) by \(|a_S|\); this bounds the actual quadratic form because its entries are nonnegative and preserves the coefficient \(\ell^2\) norm.

The resulting Gaussian homogeneous bound is dimension independent, including its mean. To see every contraction cost, represent the coefficients by a symmetric degree-\(j\) tensor \(A\) supported on tuples of distinct copied indices, with the \(j!\) normalization absorbed in \(C_j\). Any Wick pattern has \(h\) internal pairs in each tensor and \(j-2h\) cross pairs, since both tensors have degree \(j\). Each internal identity contraction vanishes: identifying two indices in one tensor leaves its distinct-index support. Physical-site coincidence does not change this fact about copied indices. Hence internal contractions use only \(K\). Their squared contracted-tensor norm is at most \(B^h\|A\|_{\rm HS}^2\), by repeated tensor Cauchy–Schwarz. The cross part costs at most \(\|\Sigma\|^{j-2h}\). Thus each pattern is bounded by
\[
 B^h(1+\sqrt B)^{j-2h}\|A\|_{\rm HS}^2
 \le C_j(1+B)^{j/2}\|A\|_{\rm HS}^2.
\]
There are at most a degree-dependent number of patterns. This proves QPI7, including \(j\) even with all contractions internal. No trace of the identity or observation dimension has been introduced.

## 3. Exact odd/even source coefficients and the path–cycle sums

From the original two replicas and the quotient kernel,
\[
 E(dU_S)=\sqrt{e_S}\,V^{-1}[E(X\sigma_{x_S})]^2,\qquad
 E((m-1)U_S)=\sqrt{e_S}\,V^{-1}G_{x_S}\operatorname{Cov}(X^2,\sigma_{x_S}).
\]
These are DL10 with actual source normalization and copied formal positions. The first-root bound gives \(E(X\sigma_{x_S})/\sqrt V\le\sum_{\ell\in S}\sqrt{s_{x_\ell}}G_{x_{S\setminus\ell}}\). For \(|S|=2q+1\), raise this finite sum to the fourth power, bound by its sum of fourth powers with a degree-dependent factor, then do the same for the ordinary Wick pairing bound on the remaining \(2q\) labels. Every term has one \(e_\ell s_{x_\ell}^2\) source factor and \(q\) pair factors \(e_i e_jG_{ij}^4\). Dropping exclusions only enlarges these nonnegative sums. Hence
\[
 \sum_{|S|=2q+1}|E(dU_S)|^2\le C_q A_eB_e^q.
\]
For \(q=0\), the coefficient is precisely \(\sqrt e\,s\), giving the exact sum \(A_e\). No normalization of the physical source to a Gaussian one occurs.

For the centered even coefficient, the two-source inequality has the required centered direction. Before source smearing, apply the first-root recursion with labels \(x,y,S\), isolate the term \(G_{xy}G_S\), and subtract that same term. Apply the recursion again to the remaining root \(y\). Nonnegative source summation yields
\[
 0\le\operatorname{Cov}(X^2,\sigma_{x_S})
 \le2\sum_{\ell<k\in S}F_{x_\ell}F_{x_k}G_{x_{S\setminus\{\ell,k\}}},
\]
including all repeated formal positions; GKS supplies the lower side. This is DL8, not a difference of two unrelated upper estimates.

For \(|S|=2q\), square the finite sum over the two marked source positions. Apply QPI8 separately to \(G_{x_S}^2\) and \(G_{x_{S\setminus\{\ell,k\}}}^2\). One matching is on all \(2q\) formal vertices and the other on all except the two source positions. Their union has one path between the two degree-one source vertices and disjoint alternating cycles. Cycles have length at least two, including a doubled edge; the path has at least one edge. The total number of edges is \(2q-1\). With \(v_\ell=\sqrt{e_\ell}s_{x_\ell}\), summing a path of length \(l\) gives \(v^TK^lv\le A_eB_e^{l/2}\). A cycle of length \(h\ge2\) gives \(\operatorname{Tr}K^h\le B_e^{h/2}\), by the nonnegative eigenvalues and their squared sum \(B_e\). Dropping distinct-copy exclusions is legitimate because every summand is nonnegative, even if the resulting physical sites or copied labels coincide. Summing the finitely many patterns therefore gives exactly
\[
 \sum_{|S|=2q}|E((m-1)U_S)|^2
 \le C_q A_eB_e^{(2q-1)/2}.
\]
This independently verifies QPI10, including the half power and source factors. In particular the degree-two case is a single path \(v^TKv\), rather than a new trace bound. If \(B_e=0\), its diagonal terms \(\sum e_\ell^2\) force all rates to vanish; this case is separately trivial. If \(A_e=0\), all source coefficient bounds vanish.

## 4. Mixed degrees, parity and the two exponents

Global allocation flip changes every \(U_\ell\) to \(-U_\ell\), so odd and even sectors of the actual polynomial space are orthogonal. It suffices to handle odd polynomials against \(d\) and even polynomials against \(m-1\). Raw degrees of equal parity are not assumed orthogonal. At the highest remaining degree \(j\), QPI6 bounds its coefficient norm by \(2^{j/2}\|P_{\le j}\|_2\), while QPI7 controls its homogeneous polynomial. The genuine triangle inequality then gives
\[
 \|P_{\le j-2}\|_2\le C_j(1+B_e)^{j/4}\|P_{\le j}\|_2 .
\]
Recursing pays all lower-degree counterterms. For an odd term of degree \(2q+1\le2p+1\), coefficient Cauchy–Schwarz and QPI9 give a covariance exponent at most
\[
 \frac14\sum_{r=q+1}^p(2r+1)+\frac q2
 =\frac{p(p+2)-q^2}{4}\le\frac{p(p+2)}4 .
\]
The finite sum over \(q\) changes only \(C_p\). Squaring the resulting bounded linear-functional norm gives QPI4. For an even degree \(2q\), \(1\le q\le p\), QPI10 instead contributes \(q/2-1/4\), so the combined exponent is
\[
 \frac14\sum_{r=q+1}^p2r+\frac q2-\frac14
 =\frac{p(p+1)-q^2+q-1}{4}
 \le\frac{p(p+1)-1}{4}.
\]
The final constant polynomial has zero covariance with \(m-1\), and has already been allowed in the degree-stripping argument. Squaring proves QPI5. These computations pay the mixed-degree projection rather than only the collection of homogeneous projections. The variational formula used is \(\|\operatorname{Proj}_{\mathcal P}D\|^2=\sup_{0\ne P\in\mathcal P}|E(DP)|^2/E(P^2)\), so no Gram inverse or lower eigenvalue assumption beyond QPI6 is missing.

## 5. Original full Gaussian plane budgets

At the fixed original SQ radius, \(r_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R\), \(\zeta_R=e^{-|u|^2/(2R^2)}\), and \(S_2=\sum_j\alpha_j^2\). The full Gaussian plane calibration is PC6/PC9, \(\Lambda_R\asymp\lambda_R/R\); compact-profile QT30 alone would not suffice. QT2/PAI give \(F_R(x)\le\lambda_R\), \(V_R\ge cR^3\lambda_R\), and \(\sum_u\zeta_R(u)^2\le CR^2\). Thus
\[
 A_e\le\frac{S_2}{\Lambda_R^2}\sum_u\zeta_R(u)^2\frac{\lambda_R^4}{V_R^2}
 \le C S_2R^{-2}.
\]
These inequalities are uniform in every normal height and retain every observation copy.

QT3 gives, at all lattice separations on that same SQ, \(G(x)\le C\lambda_R R^{-3}\max(1,(R/(1+|x|_\infty))^{3/2})\). Raising to the fourth power and using \(|(s-t,u-v)|_\infty\ge|u-v|_\infty\) yields the precise bound in QPI12. The near kernel has exponent six on \(\mathbb Z^2\):
\[
 \sum_{u,v}\zeta_R(u)^2\zeta_R(v)^2(1+|u-v|_\infty)^{-6}\le CR^2,\quad
 \sum_{u,v}\zeta_R(u)^2\zeta_R(v)^2\le CR^4.
\]
Accordingly \(B_e\le C S_2^2(\lambda_R^4/\Lambda_R^4)(R^{-4}+R^{-8})\le C S_2^2\) for \(R\ge1\). This includes all diagonal terms and all coincident planes; it does not apply a large-distance-only bound at zero separation. No additional infrared hypothesis or bound on normal displacement enters.

The condition \(\max_j\alpha_j/\Lambda_R\le1/\sqrt2\) implies \(e_*\le1/2\). Substituting the two budgets into QPI4–5, and using \(S_2\le1+S_2\), produces exactly the exponents \((p+1)^2\) and \(p(p+1)\) in QPI13. These are deliberately loose at \(S_2=0\), where the actual projections vanish. Constants depend on the fixed degree and original SQ/model constants, not the number of planes or observation coordinates.

## 6. Critical passage, full records, metadata and interpretation

For finite source support and finite copied coordinates, all source coefficient identities are bounded local two-replica moment identities and pass through genuine free boxes to the original critical state. At fixed summable source, the spin sums and their squares/products converge uniformly under source cutoff, with an eventual positive variance denominator. Conditional expectation contracts this convergence. The channels and their deterministic rates may be kept fixed while truncating the source; no change of source normalization is hidden in the observation. One can then prove the finite-polynomial inequalities directly in the actual limiting law by their moments, without passing an entire conditional allocation disintegration through the outer-volume limit.

At each fixed \(R\), every finite polynomial is square integrable: its copied coordinates have fixed positive rates and finite local \(U\)-bounds. Increasing finite observer sets gives nested finite-degree polynomial spaces. Their projection energies increase to the energy of the closed union specified by the manuscript. Nonnegative sums \(A_e,B_e\) are bounded uniformly by the complete-plane estimates, so QPI13 passes to that closure without an infinite inverse or interchange of scale and observer limits. Only afterwards does \(R\) vary on the same SQ. Neither a growing degree nor arbitrary local functions of continuous quotients have been inserted.

For fixed \(\alpha\), \(S_2=\alpha^2M_R\), and \(\Lambda_R\ge cR^{1/2}\) eventually ensures weak individual precision. Thus every fixed stated degree has vanishing energy for \(M_R=O(\sqrt{\log\log(3+R)})\). The separate NDT schedule enters only through its definition. PAI12 follows from repeated-label fourth-cumulant nonpositivity and the retained diagonal value \(-\kappa_4(\sigma_x)=2\): \(-\kappa_4(X_R)\ge2\sum w_R^4\), hence \(\delta_R\ge cR^{-9}\) using \(V_R\le W_R^2\), \(W_R\asymp R^3\), \(\sum w_R^4\asymp R^3\). Therefore the NDT floor of \(\sqrt{\log\log(e^e/\delta_R)}\) has the stated growth. This is not a use of NDT's separate output theorem and does not assume the existence of a vanishing-deficit branch.

Original random locations are independent of replicas and noises. Conditional on the complete ordered metadata the proved bound is uniform for every list, including repeats. Allowing coefficients to be measurable functions of that metadata gives the corresponding direct-integral polynomial spaces; the fiber inequality integrates, and Hilbert closure preserves it. Metadata alone has zero centered source covariance. This does not allow coefficients selected from output magnitudes.

In the sign case any function of at most \(k\) copied bits has a Walsh expansion of degree at most \(k\), and finite sums and the stated \(L^2\) closure are covered. In the continuous case the theorem covers only the particular multilinear local-posterior space. Degree must remain fixed before increasing windows/scales. Neither version estimates the entire nonlinear \(E(d_R\mid Z)\) or \(E(m_R\mid Z)\), nor gives a native positive floor. MP and its complete review were additionally fully read as context: their hard-allocation even lower bounds, including the credited WS/WA/QB branch, concern a different observation. QPI neither contradicts them nor transports their estimator through this physical noise for free. All original/current-deleted laws remain distinct.

## 7. Sources, roles and final decision

The companion binds all 14 author-listed source blobs, separating fresh semantic reading from full-byte verification. Fresh full readings here are DL260, DLR160, PAI204, MP213 and MPR183. Fresh selected ranges are QT1–106, QTR1–74, PC1–116, PCR1–35, NDT285–347, MPO1–45 and WA1–70. This totals 1,529 distinct source LF; both author objects total 618 LF. Older full readings of WA/WAR, my full RLS/PAI/NDT reviews, and previous selected QT/PC readings are explicitly retained as history, not claimed newly repeated. MP/MPR/MPO are contextual and their external ancestry is not adopted into the QPI proof. No primary external paper was newly opened; the required first-root and centered source inequalities were reconstructed directly from DL and its full review.

**Final decision: PASS, zero mandatory revisions.** The author proved dimension-independent fixed-degree information bounds for the actual physical quotient and its sign subrecord, with the stated natural-plane budgets and limits. The complete posterior, arbitrary continuous low-coordinate function classes, growing-degree recovery, native positive information and the original non-Gaussian conformal scaling-limit problem remain outside the conclusion. All author and peer objects are unchanged.
