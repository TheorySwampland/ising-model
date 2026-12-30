# Strong-to-weak coefficient summation for the complete physical quotient

Adopted in Ising 3.3.3 batch99 after the [complete independent nonauthor review](../../../../gaussian-interface/own99-intake/sources/review-strong-to-weak-source-coefficient-summation.md), PASS with zero mandatory changes. Both original authors remain coauthors; root supplies no independent vote. Historical pending statements and every proof byte are retained. See the [report](../../../../../output/continuation-strong-weak-quotient-2026-10-09.md), [source audit](../../../../strong-weak-quotient-source-audit.md) and [exact originals](../../../../strong-weak-quotient-intake/frozen-manuscripts.json).

Unit Ising 3.3.3. Authors: review_native_initial_cost and root. Version QNC-v1, 2026-10-09 UTC. Author candidate awaiting complete independent nonauthor review. Root supplied the NCS strong-end / QNB negative-moment combination, its density-sum comparison, and the degree-weighted source-cap strengthening; review_native_initial_cost independently checked all three, resolved the copied-coordinate and countable-density details, and wrote this proof. Neither author is an independent reviewer of QNC.

This is a composition of already proved inputs, not the first payment of the complete posterior. The separately published QP package already proves whole-quotient decay for growing squared plane strength. Its NCS coefficient contraction and spin-covariance determinant are essential here. We combine them with the separately proved QNB moving-reference denominator bridge with a degree-weighted source cap to obtain the sharper whole-quotient rates R^(-2+o(1)) and R^(-5/2+o(1)), at a fixed factor 36 between auxiliary strong and target weak physical precisions. The original Ising problem remains open.

## 1. Exact finite experiment and parameters

Begin with a finite free zero-field ferromagnetic pair-Ising law, two independent original replicas sigma and tau, and a nonzero nonnegative source w. Put
\[
 X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
 V=EX^2>0,\quad q_x=\sigma_x\tau_x,\quad
 d=E(XX'/V\mid q),\quad m=E(X^2/V\mid q).
 \tag{QNC1}
\]
The targets are d and m-1, both centered. Write G_{xy}=E(sigma_x sigma_y) and F_x=E(X sigma_x). All normalizations below use this same V.

Let I be a finite set of observation copies, with physical site x_i and stronger precision rho_i^+. Distinct copies may have identical sites. Their Gaussian noises are independent. At precision rho the physical quotient is
\[
 Z_i^\rho=(|Y_i|,|Y_i'|,\operatorname{sgn}Y_i\operatorname{sgn}Y_i'),
 \quad Y_i=\sqrt{\rho_i}\sigma_{x_i}+N_i,\quad
 Y_i'=\sqrt{\rho_i}\tau_{x_i}+N_i'.
 \tag{QNC2}
\]
The signs at zero can be assigned arbitrarily. Each quotient kernel depends on the original pair only through q_{x_i}; conditional on the entire q the copied kernels are independent. This is PAI's quotient, not the raw ordered pair of physical records.

Let mu_rho be QNB's product reference, with one-coordinate density
\[
 \phi(y)e^{-\rho_i/2}\cosh(\sqrt{\rho_i}y)\,
 \phi(y')e^{-\rho_i/2}\cosh(\sqrt{\rho_i}y').
\]
With T_i^rho=tanh(sqrt(rho_i)y_i)tanh(sqrt(rho_i)y_i'), set
\[
 D_\rho=E_q\prod_{i\in I}(1+q_{x_i}T_i^\rho),\quad
 N_{\rho,h}=E_q\!\left[h\prod_{i\in I}(1+q_{x_i}T_i^\rho)\right],
 \quad {\cal J}_\rho(h)=\int N_{\rho,h}^2/D_\rho\,d\mu_\rho .
 \tag{QNC3}
\]
The reference uses independent unbiased one-spin Gaussian mixtures; it does not replace the original q prior. These invariant functions push forward to the actual quotient. Thus D is its true density and J is its complete finite posterior energy.

At the stronger end define
\[
 e_i=b(\rho_i^+)^2=E_{\mu_{\rho^+}}(T_i^{\rho^+})^2,\quad
 t_i=\operatorname{arctanh}(2e_i),\quad
 T=D_{\sqrt t}G_I D_{\sqrt t},\quad
 r=\|T\|,\quad H=\operatorname{Tr}T^2,\quad
 a=\sum_i t_iF_{x_i}^2/V,\qquad s_*=\sup_{i\in I}F_{x_i}^2/V.
 \tag{QNC4}
\]
For an empty observer set s_*=0. Here b is the original one-spin posterior energy, with b(rho)<=min(rho,1). The factor 2 inside arctanh is part of this theorem; t is not NCS's original atanh(e) parameter. The matrix T contains the spin covariance G, not GP's overlap covariance G squared. Neither H nor the positive density moment below is identified with GP's Tr K^2.

Assume
\[
 0\le\rho_i^+\le\rho_0<1,\quad c=1-\rho_0,\quad
 0\le\rho_i^-\le6^{-1/c}\rho_i^+,\qquad e_i\le1/4,\qquad r<1 .
 \tag{QNC5}
\]
The zero-weight rows may be retained or removed. No assumption H<1 is imposed.

**Finite theorem.** Under QNC1--5,
\[
 \boxed{\quad
 \int D_{\rho^-}^{-2}\,d\mu_{\rho^-}
       \le \exp\!\left({H\over1-r^2}\right),\qquad
 {\cal J}_{\rho^-}(d)
       \le {2s_*a\over1-r^2}\exp\!\left({H\over1-r^2}\right),\qquad
 {\cal J}_{\rho^-}(m-1)
       \le {2s_*ar\over1-r^2}\exp\!\left({H\over1-r^2}\right).
 \quad} \tag{QNC6}
\]
The inverse integral is under the actual weak product-mixture reference. It is not an expectation under standard Gaussian measure or under the actual output density.

## 2. The inherited source sums and the additional density comparison

For a formal subset S of copies, sigma_S is the product of its physical spins, with all repetitions retained until parity cancellation inside that product. Put G_S=E sigma_S and e_S=product_{i in S}e_i, with the empty product equal to one. Replica independence and the original conditional source definitions give
\[
 E q_S=G_S^2,\qquad
 b_o(S):=E(dq_S)=(EX\sigma_S)^2/V,\qquad
 b_e(S):=E[(m-1)q_S]=G_S\operatorname{Cov}(X^2,\sigma_S)/V .
 \tag{QNC7}
\]
These are DL's and PAI's existing identities. Orthogonality of the independent symmetric reference T_i gives exactly
\[
 {\cal B}_I^+:=\int D_{\rho^+}^2\,d\mu_{\rho^+}
       =\sum_{S\subset I}e_SG_S^4,\qquad
 {\cal S}_{o,I}^+=\sum_{S\subset I}e_S b_o(S)^2,\quad
 {\cal S}_{e,I}^+=\sum_{S\subset I}e_S b_e(S)^2 .
 \tag{QNC8}
\]
The source sums are the strong reference L2 norms of the signed source numerators, not posterior energies.

NCS supplies the nonnegative source caps
\[
 0\le b_o(S)\le1,\qquad 0\le b_e(S)\le G_S(1-G_S)\le1/4.
 \tag{QNC9}
\]
Indeed the odd cap is Cauchy--Schwarz, since sigma_S squared is one. For the even cap, GKS and nonnegative w give Cov(X^2,sigma_S)>=0, while X^2>=0 and sigma_S<=1 imply EX^2 sigma_S/V<=1. Thus these bounds hold also with repeated physical labels. Empty centered coefficients vanish. Wrong-parity coefficients vanish by the original zero-field symmetry.

The additional source-sensitive caps use DL's original first-root and connected two-source bounds. For a formal subset of size n, every residual spin correlation is in [0,1], including after physical repetitions. Since F_i<=sqrt(Vs_*), DL9 gives EX sigma_S<=n sqrt(Vs_*) for odd n. DL8 gives Cov(X^2,sigma_S)<=2 sum_{a<b}F_{x_a}F_{x_b}<=n(n-1)Vs_* for even n. Multiplying by G_S/V<=1/V in the latter case yields
\[
 0\le b_o(S)\le n^2s_*,\qquad 0\le b_e(S)\le n(n-1)s_*\le n^2s_*.
\]
These inequalities also cover the vanished parity sectors and n=0. Nonnegativity is essential: it implies b_h(S)^2<=n^2s_* b_h(S). For every integer n>=0, n^2<=2^(n+1); check n<=3 and then use (1+1/n)^2<2 for n>=3. Thus the degree weight can be paid by doubling each e_i without an uncontrolled factorial. This is the new cap refinement, not a claim that s_*a equals the finer quantity sum e_i(F_i^2/V)^2.

For t=atanh(2e), permitted by 2e_i<=1/2, the exact sign identity is
\[
 \prod_i(1+2e_iq_{x_i})
       =c_{2e}\exp\!\left(\sum_i t_iq_{x_i}\right),
 \qquad c_{2e}=\prod_i\sqrt{1-4e_i^2}\le1.
 \tag{QNC10}
\]
Coefficient positivity, rather than a pointwise sign assumption on d or m-1, pays its use with sources. Namely QNC7--9 and their degree-sensitive refinement hold for all formal power-series repetitions, so both E[h exp(sum t_i q_i)] are nonnegative. Summing b_h^2<=2s_*2^{|S|}b_h gives
\[
 {\cal S}_{h,I}^+
 \le2s_*\sum_{S\subset I}(2e)_S b_h(S)
 =2s_*E\!\left[h\prod_i(1+2e_iq_{x_i})\right]
 \le2s_*E[h e^{\sum t_iq_i}],\quad h=d,\ m-1.
 \tag{QNC11}
\]
The equality is a finite expansion of the true source coefficients. Dropping c_{2e} is justified by the nonnegative expectation, not by a pointwise source sign. This extends the published NCS cap mechanism at the auxiliary stronger precision; it does not alter NCS's own theorem.

For the density sum, 0<=G_S<=1 implies G_S^4<=G_S^2, including all repeated-label and empty cases. Therefore
\[
 {\cal B}_I^+\le\sum_{S\subset I}e_SG_S^2
       \le\sum_{S\subset I}(2e)_SG_S^2
       =E_q\prod_i(1+2e_iq_{x_i})
       \le E_q e^{\sum_i t_iq_{x_i}} .
 \tag{QNC12}
\]
The last expectation is positive, so dropping c_{2e} in this line requires no source sign argument. No Wick inequality for the four-replica product field is used.

DL's first-root Wick and connected two-source comparisons dominate the three expectations in QNC11--12 coefficientwise by two independent Gaussian fields with the original covariance G. Include source and copied coordinates in a finite covariance matrix Gamma, allowing duplicated rows. Extend t by zero on separate source coordinates, and put
\[
 B=\Gamma^{1/2}D_t\Gamma^{1/2},\qquad z=\Gamma^{1/2}w/\sqrt V.
\]
The nonzero eigenvalues of B and T agree, ||z||=1 and z^T Bz=a. Singular covariance and duplicate labels cause no difficulty. With Z_phi=(w dot phi)/sqrt(V) and Z_psi=(w dot psi)/sqrt(V), Gaussian integration gives
\[
 {\cal Z}=\det(I-B^2)^{-1/2},\quad
 E[Z_\phi Z_\psi e^{\sum t_i\phi_i\psi_i}]
       ={\cal Z}\,z^TB(I-B^2)^{-1}z,\quad
 E[(Z_\phi^2-1)e^{\sum t_i\phi_i\psi_i}]
       ={\cal Z}\,z^TB^2(I-B^2)^{-1}z.
 \tag{QNC13}
\]
The last comparison is the connected DL inequality, not a difference of unrelated upper bounds. Absolute integrability follows from r<1; for example sum t_i|phi_i psi_i| is at most (sum t_i phi_i^2+sum t_i psi_i^2)/2, whose Gaussian quadratic exponential is integrable in precisely this domain.

Spectral calculus, with 0<=B<=rI, now yields
\[
 {\cal Z}\le e^{H/[2(1-r^2)]},\quad
 {\cal B}_I^+\le{\cal Z},\quad
 {\cal S}_{o,I}^+\le {2s_*a\over1-r^2}{\cal Z},\quad
 {\cal S}_{e,I}^+\le {2s_*ar\over1-r^2}{\cal Z}.
 \tag{QNC14}
\]
The determinant estimate is -log(1-x)<=x/(1-r^2) for x<=r^2. Thus its cost depends on H even if H grows; it does not require summing an invalid fixed-degree factorial majorant. The Gaussian source factors and determinant are inherited from DL/NCS. The degree-sensitive cap in QNC11 and density comparison QNC12 are the additional elementary inputs for this QNB combination.

## 3. Applying the actual-denominator bridge

QNB13--14, at the original prior and the same centered target, state
\[
 E_{\mu_{\rho^-}}D_{\rho^-}^{-2}\le({\cal B}_I^+)^2,\qquad
 {\cal J}_{\rho^-}(h)\le{\cal S}_{h,I}^+{\cal B}_I^+.
 \tag{QNC15}
\]
For clarity about the imported hypothesis, QNB evolves the reference, actual output and signed source density by the same OU kernel. Under rho_i^+<=rho_0<1, the reference Hessian is at least cI. Its reverse norm curve from p=1/2 to p=-2 and forward curve from p=2 to p=7 have common time log(6)/(2c). The resulting precision ratio is 6^(-1/c). Signed targets are treated by a positive majorant, and further coordinatewise degradation preserves the inverse and information inequalities. This is the proved QNB theorem; this paper supplies no new reverse-hypercontractivity claim.

Insert the three QNC14 bounds into QNC15. The two determinant factors produce exp(H/(1-r^2)), proving exactly QNC6. The factors 2s_*a, 2s_*ar and 1-r^2 are exactly those in QNC14. In particular no positivity of the realized signed target m-1 was used. If r=0 then all effective observations vanish and both source gains are zero; if a=0 the bounds again give zero. The inverse upper bound remains one in the zero-observation case. None of these cases requires division by a or r.

## 4. Genuine critical sources and complete countable records

For fixed finitely many observation copies and finite source support, DL/GKS identities are finite original-spin moments and pass through the prescribed free-box exhaustion. One may then construct the finite Gaussian comparison from the limiting covariance matrix. Restoring any fixed nonnegative summable source gives uniformly convergent spin sums and a variance bounded away from zero after retaining a positive source portion. F and the source coefficients converge. The physical precision sequences, copied sites and their normalization are held fixed throughout this source approximation; V is never recalibrated under a tilt or deletion.

Equivalently QNB applies directly to the actual critical free law at each fixed R and its finite copied channels. Its finite posterior identity and bridge require no convergence of allocation disintegrations. If using the finite-box construction, QNB7's finite-coordinate exponential lower bound and the fixed-source boundedness give its stated integrable majorant before the observer is exhausted. Constants used only for that passage are not claimed uniform in R.

For a countable observer let I_n increase to all copies. Suppose the corresponding strong finite matrices obey common bounds
\[
 r_{I_n}\le\bar r<1,\qquad H_{I_n}\le\bar H<\infty,\qquad
 a_{I_n}\le\bar a<\infty,\qquad
 s_*:=\sup_{i\in\cup_n I_n}F_{x_i}^2/V<\infty .
 \tag{QNC16}
\]
Cauchy--Schwarz always gives s_*<=1; the sharper spatial bound below is separate. Then the positive sums in QNC8 increase to finite limits, bounded by QNC14 with the barred constants. The finite strong D and signed N are L2-bounded martingales under the consistent stronger product reference, so their limits are the genuine complete density and signed density. This is a density-martingale statement, not an assertion that the complete Gaussian noise lies in l2.

The finite weak density moments are bounded by their strong counterparts by reference-kernel Jensen. The weak densities are consequently uniformly integrable, and their limit is the actual complete weak output density. Fatou applied to D_{rho^-,I_n}^{-2} and QNC6 proves the complete inverse bound and forces this limit to be strictly positive almost everywhere under the weak product reference. Independently, actual weak conditional expectations of h converge in L2 to its complete-record posterior. Thus
\[
 E_{\mu^-}D_-^{-2}\le e^{\bar H/(1-\bar r^2)},\quad
 {\cal J}_-(d)\le{2s_*\bar a\over1-\bar r^2}e^{\bar H/(1-\bar r^2)},\quad
 {\cal J}_-(m-1)\le{2s_*\bar a\bar r\over1-\bar r^2}
                      e^{\bar H/(1-\bar r^2)} .
 \tag{QNC17}
\]
No infinite inverse or determinant has been assumed. The complete quotient contains all magnitudes and all signs, with no degree ceiling. All the stated laws are the actual original law and the specified product references.

## 5. Natural planes at the original weak precision

Use the original full Gaussian source and actual normalizations on the existing SQ list:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad V_R\asymp R^3\lambda_R,\quad
 \lambda_R\ge cR^{3/2},\quad
 \Lambda_R=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|\asymp\lambda_R/R,
 \quad \zeta_R(u)=e^{-|u|^2/(2R^2)} .
 \tag{QNC18}
\]
No assumption that the original deficit tends to zero is used in this theorem. These are the existing QT/PC complete-Gaussian estimates, used by NCS. They are on this same SQ, not a new all-real-scale estimate or a pure-power hypothesis.

For any finite ordered list of integer heights s_j, with arbitrary repetitions and no separation or bounded-height condition, define the target weak and auxiliary strong precisions by
\[
 \rho_{j,u}^-={\alpha_j\zeta_R(u)\over\Lambda_R},\qquad
 \rho_{j,u}^+=36\rho_{j,u}^-,\qquad
 S_{2,R}=\sum_j\alpha_j^2,\qquad
 S_{2,R}^+=\sum_j(36\alpha_j)^2=36^2 S_{2,R}.
 \tag{QNC19}
\]
The stronger experiment is only used to bound the target original weak one. It retains the same source, V, Lambda and physical locations. In particular there is no replacement of the original channel normalizer by one computed for the stronger observations.

Choose rho_0=1/2, so c=1/2 and 6^(-1/c)=1/36. If S_{2,R}^2=o(log R), then max_j 36alpha_j/Lambda_R<=C sqrt(S_{2,R})/sqrt R tends to zero. Hence rho_i^+<=1/2 eventually, and QNC5 holds exactly. Also e_i<=rho_i^{+2}<=1/4 and t_i=atanh(2e_i)<=4e_i. The extra factor two is a coefficient-summation device, not an additional change of physical precision.

For completeness the NCS plane estimates can be checked directly. Its inherited all-space SQ envelope implies, uniformly in all normal displacements,
\[
 G((s_j-s_k,u-v))\le C\lambda_R
   \{R^{-3/2}(1+|u-v|_\infty)^{-3/2}+R^{-3}\}.
 \tag{QNC20}
\]
The Gaussian-weighted two-dimensional row sum of the power-3/2 kernel is O(R^{1/2}): inside |u-v|<=R sum shells, and outside use R^{-3/2} sum_v zeta_R(v)^2. Weighted Schur with weight sqrt(t_i), plus F<=lambda_R, then gives
\[
 \bar r\le C S_{2,R}^+R/\lambda_R,\qquad
 \bar a\le C S_{2,R}^+R/\lambda_R,\qquad
 s_*\le\lambda_R^2/V_R\le C\lambda_R/R^3 .
 \tag{QNC21}
\]
When squaring QNC20, the power-three kernel is summable on the plane. Its double Gaussian-weighted sum is O(R^2); the constant far term has double sum O(R^4). Consequently
\[
 \bar H\le C(S_{2,R}^+)^2\Lambda_R^{-4}\lambda_R^2(R^{-1}+R^{-2})
       \le C(S_{2,R}^+)^2 R^3/\lambda_R^2 .
 \tag{QNC22}
\]
All diagonals, repeated sites and plane copies are included. A zero strength contributes no active Schur row. These bounds are uniform for every finite observer and every ordered height list. At each fixed R the full t sequence is summable; no uniform smallness of that trace is needed.

Eventually bar r<=1/2. Substituting QNC21--22 into QNC17, and absorbing only the fixed factors 36^2 and 36^4 in constants, proves
\[
 \begin{aligned}
 {\cal J}_-(d)&\le C{S_{2,R}\over R^2}
       \exp\!\left(C{S_{2,R}^2R^3\over\lambda_R^2}\right),\\
 {\cal J}_-(m-1)&\le C{S_{2,R}^2\over R\lambda_R}
       \exp\!\left(C{S_{2,R}^2R^3\over\lambda_R^2}\right),\\
 E_{\mu^-}D_-^{-2}&\le
       \exp\!\left(C{S_{2,R}^2R^3\over\lambda_R^2}\right).
 \end{aligned}\tag{QNC23}
\]
Thus, with the complete original weak quotient and S_{2,R}^2=o(log R),
\[
 \boxed{\quad
 {\cal J}_-(d)\le R^{-2+o(1)},\qquad
 {\cal J}_-(m-1)\le R^{-5/2+o(1)},\qquad
 E_{\mu^-}D_-^{-2}\le R^{o(1)}.
 \quad}\tag{QNC24}
\]
The zero-strength case has zero gains and inverse moment one. No lower bound on S2 or source gain is needed for these upper rates.

Only after the fixed-R source and complete-observer passages is R varied along SQ. Independently sampled original height metadata may be retained: condition on the ordered list first and apply the uniform bounds, then average using the same metadata distribution. The joint reference uses that metadata distribution and its conditional product mixture. The assertion does not cover heights chosen adaptively from the spin or noise records.

## 6. Exact comparison with previous results and unresolved scope

NCS, by transport_review with the existing new_unit_intake review, already pays the complete positive source series using the cap contraction and its actual spin-G operator. PTA, by new_unit_intake with the other coordinating root's review, supplies the true small-density/Parseval observer interface. FQP, by that other coordinating root with transport_review's review, already gives whole quotient decay for S2 squared=o(log R), with rates R^(-1/4+o(1)) and R^(-1/2+o(1)). Those seven QP bodies were actually read in full at published commit 0448e0c6327f240855879ed7fb41f534425bc933 before this proof was written. This paper makes no priority claim for complete-posterior payment.

QNB, by retained_profile_continuation with review_native_initial_cost's earlier independent review, pays the general moving-reference negative-moment bridge for arbitrary priors and signed centered targets. QNC is not another independent review of QNB. The new composition adds the degree-weighted source caps and QNC12, applies the DL/NCS determinant mechanism at the 36-times stronger physical precision and doubled coefficient weights, and obtains QNC6/QNC23--24 including a genuine complete weak inverse moment. Root is a substantive coauthor of that composition and cannot review it independently.

The smaller-dose QAB result remains useful: where its overlap-based J budget is uniformly below one, it retains the finer source quantity A=sum e_i(F_i^2/V)^2 and gives its previously proved odd O(S2/R^2) and even O(S2^2/R) bounds. QNC extends complete-posterior control to the growing budget above and strengthens the stated even spatial rate, but does not prove a general A exp(C Tr K^2) bound. Its source factor is s_*a, which need not equal A, and its determinant cost H uses G squared, not G to the fourth. The spatial product s_*a<=CS2/R^2 is paid by actual same-SQ geometry; it must not be inserted in arbitrary finite-model applications.

No claim is made for arbitrary latent GKS laws, non-pair interactions, signed original source weights, the raw paired record, a uniform WA0 bound for every normalized BSC, or strengths beyond the displayed matrix/spatial hypotheses. This theorem gives no native positive floor or lower bound on the original fourth deficit, and no complete non-Gaussian conformal scaling limit. It does not import the unreviewed forest exploration, a four-replica Wick assertion on cyclic graphs, or the later RQS/raw-reconstruction candidate. None is a premise.

Only source retrieval, exact-string metadata and cryptographic identity operations were performed. No mathematical program, symbolic computation, numerical scan, received helper, filesystem or shell was used. The two new author objects are orphan blobs; no earlier author or reviewer object, peer path, tree, commit, ref or Forum is modified. A complete independent review of this new proof is still required.
