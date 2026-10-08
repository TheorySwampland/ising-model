# Non-author review of the EH escort bridge and PG pointwise obstruction

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Reviewer: branch_energy_audit. Author of EH: frontier_intake; this unit's coordinating investigator supplied the direction request and later author-side checks described in EH. I did not participate in the EH escort/Poincare derivation or supply a correction to its mathematics. My older author roles in this unit's current, native and conditional-mean work, including AF, NT and LC, and my older reviews of NP/PQ and related fixed-source passages, are not independent reviews of themselves here. The present nonauthor review concerns EH's new combination and its stated boundaries; Sections 11-15 separately review the subsequently supplied PG companion.

**Raw-manuscript verdict: PASS.** I read the entire actual 235-LF author manuscript, rebuilt EH1-EH17 and the unnumbered finite and limiting assertions, and found no necessary mathematical or scope correction. The conclusion is a finite small-time bridge to an explicit positive-time posterior-weighted covariance budget. That budget is not paid by the zero-field estimate or by a hypothetical vanishing fourth deficit. This review does not certify any later canonical text, source index, report or publication ref.

Reviewed actual author object: Git blob 44c174bd8929cfd1cbf79052ae1723455d7835fb, 21,365 UTF-8 bytes /235 literal LF, SHA256 4ff5defccb6e7cd97d3a43c195cc31c0ec41c4ea57ebbf191c1e284236881fc4. Its 17 complete display blocks and EH1-EH17 were all read. The author reported actual preservation at 2026-10-08 10:43:33 UTC; I independently fetched the actual SHA and recomputed its complete identities. The EH source reading and EH mathematical reconstruction recorded in Sections 1-10 were completed by 2026-10-08 10:48:45 UTC. No new numerical experiment, checker replay or remote write was performed for this review.

## 1. Actual reading and adopted inputs

I freshly read all of the following main texts and reviews in full, then fetched their exact paths at commit 25df46635032d00e6cc751fdb62e60e063d8937d. Each path's complete string matched the actual blob string and its local Git hash matched the returned path SHA. Their common prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/.

| Path suffix | Actual blob | UTF-8 B / LF | SHA256 | This review's scope |
| --- | --- | --- | --- | --- |
| native-witness-response.md |97a40fe3eafd90e7bdf95ca4692b9f19eacfc132|21437 /388|70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3|Whole main freshly read; finite likelihood/current formulas and NW23-NW28 adopted for EH were independently reconstructed |
| native-witness-review.md |ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed|13614 /273|a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47|Whole review freshly read; its PASS and finite computations were not substituted for a proof or rerun |
| metric-pressure-response.md |fcfc1420c0bf9fe2a6a4f53d795db6b4a767b267|22892 /548|77e46b5e481e3b5e92136136ba123e7a8d55abbbdffcc22913b6df784f96c960|Whole main freshly read; reconstructed the MT8-MT18 mechanism and checked MT38-MT40 for EH's scope comparison |
| metric-pressure-review.md |ceb581d1119c175906162f827d62531040e4c81b|21163 /471|5e37007b8f8b59a73768071e26ee785be9a5f00e2a7de04062e3a6014e99e27c|Whole review freshly read; no new independent vote on its complete ancestral source chain or computational certificates |

For the independent-native initial comparison and the signed-field hard-prediction argument, I additionally fetched exact whole objects but READ ONLY the following specified parts, at the source pin 472fd74f18c1200ea51e901e61199aec39289567:

| Path | Actual blob and identity | Fresh reading |
| --- | --- | --- |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/nonlinear-prediction-response.md |ee37977f9e835bf372755a938c4a5870130ca8f0; 25274 B /572 LF; SHA256 afe19999c84c546e7c738be60392e2385859168a55c74bb228a5516fe85a09f1|LF1-194, including NPR8's original native/augmented comparison and its finite inside-record explanation; later sections not newly read |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/conditional-current-likelihood-and-erasure-budget.md |6de5d42da401a98627380983940f6c155f04f3a8; 19551 B /264 LF; SHA256 1ceb2633489d803b51d8c53e9caa87cbfb57b255fd8c19856cef75ebd5da4b49|LF1-133, including CL1-CL6 and the real signed-field component/pin mechanism; its earlier full reads remain retained, not claimed fresh here |

The NW source JSON was fetched to identify these paths and exact objects. I inspected its relevant source entries, not its entire narrative or every listed ancestor. The old HP/NA/NP fixed-record constructions and the original SQ/potential/infrared inputs remain explicitly inherited where needed. I did not freshly audit all of their primary histories. MT's ADCS critical-uniqueness source is not an EH premise, and I did not reopen that complete primary chain for this comparison.

The two external mathematical inputs were directly checked at their primary versions. Ding--Song--Sun, arXiv:2107.09243v3, https://arxiv.org/html/2107.09243v3 : I read the model setup, Theorem 1.1 and Corollary 1.3 at parsed LF48-83, and the corollary derivation LF263-286. They supply an entrywise covariance upper bound at arbitrary real fields. The full induction proving Theorem 1.1 was not reconstructed in this review. Carlen--Cordero-Erausquin--Lieb, arXiv:1106.0709v2, https://arxiv.org/pdf/1106.0709v2 : I read the introduction/BL statement and Theorem 1.1 through parsed LF154, and its proof LF246-459, specializing to p=2. This is the inverse-Hessian variance bound for a smooth strictly log-concave density. I did not read the entire paper or claim to have opened the original 1976 BL full text. The scalar-curvature semigroup proof below also verifies the particular constant EH needs.

## 2. EH1-EH3: zero signal, correct likelihood direction, and the escort

All statements begin in a fixed finite, loopless, free, zero-field ferro graph. The observation coordinates belong to the graph. Since G_H(i,i)=1, the weighted covariance matrix K=sqrt(Q)G_Hsqrt(Q) has diagonal q_i. Thus Lambda=0 forces every rate to be zero, and discarding zero-rate coordinates is legitimate. K is positive semidefinite.

For A=H\C, deleted coordinates of the alternative signal are ZERO. With the normalized spin partitions used in NW, the two densities against standard Gaussian measure are
\[
 p_t(y)/\varphi(y)
 =e^{-t\sum_Iq_i/2}\frac{Z_H(h)}{Z_H(0)},\qquad
 p_{C,t}(y)/\varphi(y)
 =e^{-t\sum_{I\setminus C}q_i/2}
       \frac{Z_A(h)}{Z_A(0)},\qquad h=\sqrt{tQ}\,y.
 \tag{REH1}
\]
The norm of the undeleted spin signal is deterministic. Their quotient is exactly EH2: D=e^{tq(C)/2}r_C/a_C. This establishes both its direction and its normalization E_p D=1. Had deleted coordinates been fair independent spins rather than zero signals, extra cosh terms would appear and the proof would fail.

Every finite mixture has positive density. A ratio of finite mixtures with bounded signal vectors is bounded by exp(c|y|+c) on a fixed compact time interval; the same type of domination controls the finite derivatives/integrals used away from zero. The innovation representation below handles the endpoint t=0 and its limits. In particular Xi=E_p D^2 is finite and at least one, and nu=p_C^2/(p Xi) is a genuine probability density. If C is empty then D=Xi=1, the covariance difference is zero and every excess vanishes. If A is empty, its partition is one, magnetization and covariance are zero, and the same formulas apply. None of these cases requires conditioning on a zero current mixture weight.

## 3. EH4-EH6: why the Hessian estimate is valid

At arbitrary real h, FKG gives nonnegative spin covariances, and the adopted DSS result bounds them ENTRYWISE by the zero-field covariance in the same graph. Zero-field GKS comparison then gives G_A<=G_H entrywise, after embedding zeros on deleted vertices. This proves EH4 even for mixed signs of h. It does not prove a covariance Loewner order.

The required operator statement follows for any real vector v from
\[
 v^{\mathsf T}\sqrt Q\,\Sigma_A(h)\sqrt Q\,v
 \le |v|^{\mathsf T}\sqrt Q\,G_H\sqrt Q\,|v|
 \le \Lambda\|v\|^2.
 \tag{REH2}
\]
Both weighted covariances are PSD because they are covariance matrices. Thus their operator norms are at most Lambda; the absolute-value argument also covers disconnected graphs and zero rates. No difference matrix is declared PSD.

Directly differentiating REH1 gives Hess_y log p=-I+t sqrt(Q)Sigma_H sqrt(Q). Since log nu=2 log p_C-log p-constant,
\[
 \operatorname{Hess}\log\nu
 =-I+t\sqrt Q(2\Sigma_A-\Sigma_H)\sqrt Q
 \preceq-(1-2t\Lambda)I .
 \tag{REH3}
\]
The last step drops the negative PSD term -t sqrt(Q)Sigma_Hsqrt(Q) and uses REH2 on 2Sigma_A. It does not compare Sigma_A and Sigma_H in operator order. The strict range t<1/(2Lambda), rather than a claimed critical-spin spectral gap, supplies the curvature.

For U=-log nu, the Hessian is smooth, globally bounded and bounded below by kappa I, kappa=1-2tLambda>0. The p=2 BL specialization therefore gives EH6. Alternatively, for the stationary diffusion with generator L=Delta-grad U dot grad, differentiation of its flow yields |grad P_s F|^2<=e^{-2kappa s}P_s|grad F|^2. Integration by parts and stationarity give
\[
 \operatorname{Var}_\nu F
 =2\int_0^\infty E_\nu|\nabla P_sF|^2\,ds
 \le \kappa^{-1}E_\nu|\nabla F|^2 .
 \tag{REH4}
\]
Global Lipschitz drift, uniform curvature and Gaussian tails justify this bounded-smooth application; cutoff approximation supplies the usual domain. This independently checks the scalar constant and dimension independence. No Ising Glauber-dynamics assumption enters.

## 4. EH7-EH9: symmetry, covariance derivative, and true likelihood growth

Both zero-field signal priors are invariant under global spin flip, including the alternative's zero coordinates. Hence p, p_C and nu are even functions of y. The field magnetizations are odd functions of h, so u=sqrt(Q)(m_A-m_H) is odd and each coordinate has exactly zero nu mean.

Using h=sqrt(tQ)y and differentiating magnetizations gives
\[
 \nabla_y u
 =\sqrt t\,\sqrt Q(\Sigma_A-\Sigma_H)\sqrt Q,
 \qquad
 E_\nu\|u\|^2
 \le\frac{t}{1-2t\Lambda}E_\nu\Gamma_C(h;q).
 \tag{REH5}
\]
The HS norm arises by summing the coordinatewise Poincare inequalities. This computation has one factor t, not t^2 or one; there is no need for an entrywise sign of Sigma_H-Sigma_A. The bounded score and its bounded derivatives satisfy the finite functional-inequality hypotheses.

To check the time derivative independently, use the equivalent channel dO_i=sqrt(q_i)sigma_i dt+dB_i and h_i=sqrt(q_i)O_i. Under the original output filtration, dh_i=q_i m_i dt+sqrt(q_i)dW_i. For i outside C, log r has first derivative d_i=m_A(i)-m_H(i) and second derivative -2m_i d_i-d_i^2. Ito on r cancels the drift from these coordinates. For i in C, the numerator contains no h_i, its covariance is zero, and the remaining drift is -q_i r/2. Multiplication by exp(tq(C)/2)/a_C gives dD=D u dot dW. Consequently Xi'=E_p[D^2||u||^2], including the derivative obtained by taking the right limit at zero.

Division by Xi and REH5 prove EH9 for the actual finite Ising-output likelihood. Its logarithmic derivative is nonnegative, and integration gives the stated function [-log(1-2Lambda t)-2Lambda t]/(4Lambda^2) if a uniform bound on E_nu Gamma is separately supplied. At t=0, u=0 and its leading squared mean is t Gamma_C(0;q), so Xi''(0)=Gamma_C(0;q), consistent with NW. This is a fixed-model identity only; it is not a uniform scale expansion.

## 5. EH10-EH14: original-current weights and exact cancellation

The current internal weights are sums of nonnegative integer-current weights over complete occupied components. Ordered endpoints and coincident physical roots are retained, including W_xx({x})=1. The normalized original law is Q_X(C)=W_X(C)a_C^2/V. No individual W(C) matrix need be positive semidefinite; nonnegative source coefficients are what make W_X(C)>=0.

The signed-field component identity sum_C W_X(C)r_C(h)^2=Var_h X is valid as a finite algebraic identity. A ghost-current expansion at real fields is absolutely convergent after replacing field couplings by their absolute values. Fixed-total-current switching preserves its algebraic signs. Subtracting the magnetization product leaves the complete component avoiding the ghost, with internal weight W_X(C) and exterior squared partition. This does not construct a signed-current probability measure. It also retains the diagonal physical root.

Combining this identity with REH1 yields EH11:
E_p Var(X|Y)/V=E_Q[e^{-tq(C)}Xi_C].
Subtracting E_Q e^{-tq(C)} gives the nonnegative damped excess E(t). Both terms lie in [0,1]; no unweighted current law has been changed to an independent erasure law.

Differentiate this finite sum. Its damping derivative is -q(C)(Xi_C-1)<=0. After discarding only this nonpositive term and applying REH5, the potentially troublesome normalizers cancel EXACTLY:
\[
 Q_X(C)e^{-tq(C)}D_C(t,y)^2
 =\frac{W_X(C)r_C(h)^2}{V}.
 \tag{REH6}
\]
Both partition squares and the factor exp(tq(C)) are necessary. Averaging with p_t and summing gives precisely J(t) in EH12, not an upper envelope obtained by dropping a_C. Hence E'(t)<=t J(t)/(1-2tLambda), and E(0)=0 proves EH14. The estimate remains useful even if E' happens to be negative at some time.

The finite normalization check is also correct. DSS entrywise domination and b>=0 give Var_h X<=V. EH4 implies |Sigma_H(h)-Sigma_A(h)|<=G_H entrywise, so
\[
 \Gamma_C(h;q)\le\|K\|_{\rm HS}^2
 \le\Lambda\,\operatorname{tr}K=\Lambda\sum_iq_i.
 \tag{REH7}
\]
Thus J is finite and at most this deterministic finite-model quantity. J(0)=E_Q Gamma_C(0;q), and E''(0)=J(0). The coefficient bound is generally scale-dependent. Neither REH7 nor that initial derivative gives small positive-time J.

EH14 controls E_Q[e^{-tq(C)}(Xi_C-1)]. It does not control E_Q(Xi_C-1) with a scale-uniform factor. Multiplying by exp(t sum q_i) would in general lose exactly the uniformity needed at critical scales. The manuscript explicitly retains this distinction.

## 6. EH15: independent hard records and the actual initial term

For deterministic S and real h, use L_{C,h}=exp[-sum_{e meeting C}J_e sigma_e-sum_{i in C}h_i sigma_i] in the original field-h spin model. When S avoids C, its conditional expectation given sigma_S is the corresponding fresh partition ratio, and its unconditional expectation is r_C(h). The signed-field component identity and total variance then give
\[
 \operatorname{Var}_h(E_h[X|\sigma_S])
 \le\sum_{C:C\cap S\ne\varnothing}W_X(C)r_C(h)^2.
 \tag{REH8}
\]
The difference is a sum of nonnegative conditional ratio variances for components avoiding S. Thus the same hard-prediction argument extends to the actual signed posterior field. It is not a zero-field prediction inequality applied without conditioning.

Now sample S independently of the new spin/noise realization and of C's original current experiment. Conditioning on S does not change that spin/noise law. Average REH8 over S and the genuine output, and use REH6. Splitting Xi=1+(Xi-1), the first term is at most theta_S=P(S intersects C), while the second is at most E(t) after removing the hit indicator. This is EH15. Independence is essential both when conditioning on S and when expressing the right side as the product of the two original geometry laws.

For the declared original native odd record, NW17/NPR8 supply the older theta_S<=2delta-delta^2. Their finite inside-record comparison has 1-h=s E a^2, 1-rho=s E(ab), 0<a<=b<=1 and 0<=s<=1. Cauchy-Schwarz gives (1-rho)^2<=s E a^2=1-h, hence h<=2rho-rho^2. Average the original physical-meeting probability and use its exact fourth-deficit identity E rho=delta and Jensen. The branch s=0 has h=rho=1. This reconstructs the relevant scalar comparison while retaining the credited inside-record identity; it does not freshly re-audit every NP/NA ancestor.

The native S in this statement is NOT the first color of the same pair-current realization whose full component is C. AF's affine-fiber law concerns that latter coupling, which has different dependence. Equal marginal labels do not allow it to replace the independent experiment in REH8-EH15. Repeated endpoints, isolated native roots, zero source coordinates and empty complements remain allowed. Removing the native specialization leaves the new bound for arbitrary independent S unchanged.

## 7. EH16: the adopted zero-field budget and its finite limit order

For the full Gaussian source w_R and fixed rate q=w_R/lambda_R, the potential bound sum_j G_H(i,j)w_R(j)<=lambda_R is inherited from the prescribed infinite critical state. On any fixed finite observation set I, v_i=sqrt(w_R(i)) is strictly positive and K v<=v. Symmetry and nonnegative entries yield ||K||<=1. One explicit proof is to use 2x_i x_j<=x_i^2 v_j/v_i+x_j^2 v_i/v_j after replacing x by |x|; summing gives x^T K x<=sum_i x_i^2(Kv)_i/v_i<=||x||^2. This proves the same bound without a hidden Loewner inference. The covariance in a true smaller free outer box remains entrywise below the infinite G, so the constant persists under both restrictions.

I reconstructed the zero-field part of NW rather than relying on its review label. The derivative of the signed-field current identity gives E_Q B_C(i,j)=-kappa_4(X,X,sigma_i,sigma_j)/(2V), with B_C=G_H-G_{H\setminus C} entrywise in [0,G_H]. Contracting by the source gives E_Q(V-V_deleted)=delta V. GKS applied to the nonnegative expansion of X^2 also gives E_Q B_C(i,j)<=F_iF_j/V. These statements include all repeated and diagonal labels.

On the retained SQ, set a=lambda/W and mu_i=w_i/W. The normalized c(i,j)=E B_C(i,j)/a is nonnegative, uniformly bounded and has mu-product integral comparable to delta. The inherited kernel envelope K_R(i,j)=max(1,(R/(1+|i-j|_infinity))^{3/2}) has a weak-L2 tail under mu times mu by lattice ball counting, including the diagonal. Since B_C^2<=G B_C entrywise, splitting at L gives E_Q Gamma<=C(L delta+L^{-1}); choose L=delta^{-1/2}. The infrared weak-L3 alternative gives C(R^2/lambda)delta^{2/3}. At delta=0 the integral of nonnegative c is zero, so the conclusion is direct.

For actual outer boxes, fixed R summability gives V_H->V and delta_H->delta, while G_H<=G and F_H<=lambda. The same normalization uses the prescribed infinite-state lambda_R, and sufficiently large H has V_H>=V/2. Thus the identical truncation proof gives NW28's limsup, including any observation restriction by nonnegative sums. This establishes exactly the adopted EH16 range: same SQ, outer limit first, and no new global infinite-component construction. I did not newly prove the SQ or infrared primary inputs themselves.

## 8. EH17 and the limits which remain conditional

With Lambda<=1, all finite comparisons hold uniformly for t<=t_0<1/2. Replacing 1-2sLambda by the smaller positive denominator 1-2s produces the sufficient integral in EH17. A small J(0) does not prove a small integral over a fixed positive interval. No continuity bound uniform in R, volume or observation dimension was supplied. The score Poincare argument changes the unknown into a precise posterior-weighted covariance square; it does not remove that unknown.

The safe critical statement retains limsup_H of the finite positive-time budget before limsup_I and then R along the prescribed SQ. For finite targets and observation windows, convergence of actual free spin atoms gives convergence of their Gaussian-mixture energies. Fixed-R summable source tails are restored using L2 contraction. Increasing observation windows give separate L2 convergence of the relevant projectors; a difference of their energies need not be monotone. These standard finite-to-infinite steps do not require a probability interpretation for signed currents.

If actual infinite independent native records or current Laplace terms are desired, their already-established fixed-source complete-record localization and summable endpoint-mixture passage must additionally be retained. EH does so explicitly. The displayed finite-volume limsups avoid asserting convergence or uniform integrability of the new J integrand itself. In particular, the fixed finite identity E''(0)=J(0) is not differentiated through a critical limit.

Under EH17, EH14 implies vanishing actual damped likelihood excess. Under the additional hypothesis delta_R->0, EH15 then implies vanishing normalized extra information from the independent native spins after Gaussian observation. These are conditional information-budget consequences, not a proof of a native positive witness, a Binder lower bound or a conformal field limit.

## 9. Why the freshly read MT result does not pay the missing budget

MT's operative local estimate concerns a genuine finite-range signed multibody perturbation whose per-site absolute strength tends to zero. Conditioning its actual normalized spin law on a finite box cancels the global pressure. Original critical uniqueness and finite-box comparison then control all fixed local functions; weighted averages of those fixed local contacts self-average. The innovation conditional log-Laplace remainder is separately bounded deterministically. I checked the MT8-MT18 chain with precisely these hypotheses, including cross-boundary potential counting and the fixed-box-before-small-perturbation order.

EH's escort potential is instead a function of the complete observation vector, involving 2 log Z_{H\setminus C}(sqrt(tQ)y)-log Z_H(sqrt(tQ)y). It has not been represented as that weak finite-range spin perturbation. J additionally weights a covariance square over all observation pairs by complete-current component factors. This is not MT's fixed-local contact observable. Therefore MT's successful payment of its own normalized tilt cannot be imported into EH17.

The MT38-MT40 example retains the actual critical model but uses a different linear magnetization source. Its variance and fixed nonzero-parameter Laplace grow while the local weak-perturbation conclusions still hold. I checked the stated counting, susceptibility and symmetry argument as a scope comparison, retaining its published critical-susceptibility input. It does not refute EH17. I did not independently re-audit MT's ADCS or RR ancestry, nor rerun its finite calibrations.

The stronger proposed estimate Xi_C(t)-1<=C_t Gamma_C(0;q) for nested deleted ferromagnetic models remains neither proved nor disproved. The manuscript correctly avoids an unrelated-prior counterexample and does not turn an averaged HS budget into a uniform exponential moment. A background factor involving the full zero-field HS norm would be a new scale-dependent cost, not a harmless constant.

## 10. Final raw-review determination

EH1-EH3, EH4-EH6, EH7-EH9, EH10-EH14 and EH15 all pass as finite original-law statements, with the nonnegative source and independent-S hypotheses where used. EH16 passes as an adoption and reconstruction of the declared same-SQ, outer-first zero-field budget. EH17 is correctly marked an unproved sufficient positive-time estimate; neither MT nor DSS has been misrepresented as proving it. The Gaussian covariance-reference law is never exchanged with the true Ising-output likelihood.

There is no necessary change to the author's mathematical formulas or scope. This verdict binds only actual raw 44c174bd8929cfd1cbf79052ae1723455d7835fb. Any eventual canonical provenance edits require a separate complete binding and must not silently replace the raw-review history. This review is frozen in memory for the coordinator; its creation involved read-only tools and mathematical reconstruction, with no remote storage, repository edit, Forum post, new simulation or optional numerical test.

## 11. Second reviewed manuscript: PG identity, role and verdict

**PG raw-manuscript verdict: PASS, with its explicitly pointwise scope.** I independently fetched and read every line of actual 7845865144eeec7ad7ca88785cc0a075f1591f29, "A pointwise obstruction for finite-field covariance deletion": 10,357 UTF-8 B /129 literal LF, SHA256 96fb0a5f85f0c8787e825fccb64f52845a5192bf4e1237fda3d0976911369b5a. All eight full display blocks and PG1-PG8 were independently reconstructed algebraically. The author reported exact preservation/readback at 2026-10-08 10:56:37 UTC; my fresh actual fetch matched the complete identities. No numerical program, enumeration or external theorem is needed for these finite two-spin formulas.

The PG author is frontier_intake. This unit's root subsequently checked the author's limiting state weights; that is author-side input, not an independent review. I had not contributed a mathematical step to this construction. Before receiving the actual text, the coordinator sent a summary and I privately checked its limiting algebra; I did not treat that summary as the manuscript review or send a proof correction to the author. The present verdict follows the later COMPLETE actual-text reading and finite-r verification. Neither EH nor PG was altered.

PG proves failure of a uniform pointwise bound on the finite-field covariance DIFFERENCE in terms of the zero-field covariance difference, for a nested class of genuine finite ferromagnets with Lambda<=1. It does not prove failure of an escort-averaged inequality, of a true likelihood-square comparison, or of EH17. I found no necessary correction to either the algebra or that distinction.

## 12. PG1-PG3: exact trace and zero-field normalization

The triangle has xy coupling J>0 and xz=yz=L with cosh(2L)=2. The deleted set is C={z}, and only x,y are observed with rate one half. At h_z=0, the normalized sum over sigma_z is cosh[L(sigma_x+sigma_y)]. For equal observed spins this is 2 and for opposite spins it is 1. Therefore it is exactly sqrt(2) exp(K sigma_x sigma_y) with K=log(2)/2. This identity holds before introducing arbitrary observed fields, so the full observed prior and field-dependent covariance are precisely those of the two-spin model at coupling J+K. Deleting z gives coupling J. These are nested actual models, not unrelated priors sharing selected moments.

At zero field both observed variance diagonals equal one, while their off-diagonal entries are tanh(J+K) and tanh J. Multiplication on both sides by sqrt(Q) divides the difference matrix by two. Consequently Gamma_J(0) is half the square of the off-diagonal difference. With s=e^{-2J},
\[
 \tanh(J+K)-\tanh J
 =\frac{2-s}{2+s}-\frac{1-s}{1+s}
 =\frac{2s}{(1+s)(2+s)},
 \quad
 \Gamma_J(0)=\frac{2s^2}{(1+s)^2(2+s)^2}.
 \tag{RPG1}
\]
Its leading asymptotic is e^{-4J}/2. The zero-field weighted covariance eigenvalues are (1 plus or minus tanh(J+K))/2, so Lambda_J<1 and the common upper bound one is valid for the entire family. No covariance-difference Loewner order is used.

## 13. PG4-PG6: finite signed-field matrices and the nonzero limiting loss

At h_x=J, h_y=-J, write r=e^{-4J}. For the deleted graph the unscaled weights in state order (++),(--),(+-),(-+) are e^J,e^J,e^J,e^{-3J}. After a common division they are (1,1,1,r). The additional effective coupling K doubles the relative weight of same-sign configurations, giving (2,2,1,r) for the full graph after its own common division. Their denominators are 3+r and 5+r.

Thus the two magnetization vectors are ((1-r)/(3+r),-(1-r)/(3+r)) and ((1-r)/(5+r),-(1-r)/(5+r)). The spin products have respective expectations (1-r)/(3+r) and (3-r)/(5+r). Subtracting the magnetization products gives exactly the two covariance matrices in PG5:
diagonals 8(1+r)/(3+r)^2 and 12(2+r)/(5+r)^2, and off-diagonals 4(1-r)/(3+r)^2 and 4(4-r)/(5+r)^2. This verifies the entire finite-r claim, not only the displayed limit.

As r tends to zero, the differences of diagonal and off-diagonal entries are 16/225 and 44/225. The weighted HS square counts two entries of each type and a factor one quarter, so
\[
 \lim_{J\to\infty}\Gamma_J(J,-J)
 =\frac12\left[\left(\frac{16}{225}\right)^2+
               \left(\frac{44}{225}\right)^2\right]
 =\frac{1096}{50625}.
 \tag{RPG2}
\]
Together with RPG1 this gives a divergent ratio. In particular a constant controlled only by a COMMON Lambda upper bound, even at a fixed allowed observation time, cannot bound Gamma(h) by Gamma(0) for every real h in this finite class. The field may be realized by an output coordinate for every fixed t>0. This conclusion concerns uniform pointwise control; it does not prohibit constants with extra coupling/field dependence and does not evaluate any averaged field law.

The example is consistent with EH's DSS input. The two field covariances can each be below their own zero-field covariance entrywise while the difference of those two covariances behaves as above. The proof needs no sign or PSD assertion for that difference.

## 14. PG7-PG8: the actual escort probability cost

The two observed zero-field priors differ by the factor exp(-K sigma_x sigma_y) and its actual normalization under the full prior. Both factor and its expectation lie between exp(-K) and exp(K); hence the normalized likelihood on the four spin states lies in [exp(-2K),exp(2K)]=[1/2,2]. Passing these priors through the SAME Gaussian channel preserves the likelihood interval: the output likelihood is the original-prior conditional average of that state likelihood.

Therefore 1/2<=D<=2, E_{p_H}D=1 and 1<=Xi=E D^2<=2. The last upper bound uses D^2<=2D, rather than the weaker bound four. The escort density is D^2 p_H/Xi<=4p_H. These are uniform in J but do not by themselves tend to equality as Gamma_J(0) tends to zero.

In field coordinates h=sqrt(t/2)Y, conditioning on either original spin vector gives mean (t/2)(sigma_x,sigma_y), of norm t/sqrt(2), and covariance (t/2)I_2. On the rectangular neighborhood E_{J,epsilon}, the field norm is at least sqrt(2)(J-epsilon) when that quantity is positive. The triangle inequality therefore forces
\[
 \|Z\|\ge \frac{2}{\sqrt t}(J-\epsilon-t/2)_+ .
 \tag{RPG3}
\]
The standard two-dimensional radial tail equals exp(-a^2/2). Average the conditional estimate over the original spins, multiply by the escort density bound four, and cap at one. This gives PG8 exactly, including its exponent 2/t and the positive-part convention. If the positive part vanishes the statement is only the trivial probability bound. Zero-width rectangles and large epsilon pose no exception.

This calculation checks why a bad pointwise field cannot simply be called typical under the actual likelihood tilt. It is an upper probability cost for the displayed neighborhoods; it is not a proof of an averaged Gamma bound, nor a lower probability bound that would refute one. PG does not draw either inference.

## 15. Joint review boundary and final determination

The entire EH proof and the entire PG proof pass in their declared scopes. Their combination has a consistent interpretation: EH provides a genuine small-time posterior-weighted bridge; PG rules out one uniform pointwise way to replace that posterior quantity by the zero-field deletion loss. The specific averaged positive-time integral EH17 remains open. PG does not contradict EH14 or establish failure of the stronger escort-average or likelihood-square conjectures.

PG's sequence changes the xy coupling J without bound on a fixed three-vertex graph. It is not the fixed-beta_c nearest-neighbor cubic graph, a critical macroscopic-window limit, or the same-SQ delta_R->0 hypothesis. No native source distribution, collision conditioning, Binder amplitude or spatial-energy conclusion is present in PG. EH's independent-native specialization and its old initial theta term retain their separate original laws.

This joint raw review binds exactly EH actual 44c174bd8929cfd1cbf79052ae1723455d7835fb and PG actual 7845865144eeec7ad7ca88785cc0a075f1591f29. Each later canonical text must be completely bound separately to its own raw object. No report, metadata assembly, publication ref or later research claim is pre-certified. The complete review is presently in session memory only; no remote mutation was performed in preparing either review part.

## 16. Final independent canonical binding for EH and PG

On 2026-10-08 I independently fetched and read the COMPLETE actual EH canonical (all 235 LF), the COMPLETE actual PG canonical (all 129 LF), and the COMPLETE actual joint binding JSON (all 186 LF). I also fetched the already preserved raw-review object again and compared its whole string with the exact frozen review. The final reading and forward/inverse verification finished at 2026-10-08 11:10:27 UTC. This section is appended to that review; its original 32,222 bytes /241 LF remain an unchanged prefix.

| Bound final object | Planned own-unit path | Actual Git blob | UTF-8 B / LF | SHA256 |
| --- | --- | --- | --- | --- |
| EH canonical | work/true-likelihood-escort-covariance-bridge.md |fcadb26f846610e5e80834f49844d4d065aa0119|22226 /235|852536c99a5553436a3adb48a046d96752bf670e28d82b39692aeb239f5b2d2e|
| PG canonical | work/pointwise-field-covariance-obstruction.md |19c8ca734e6e91e2f09c073911298c6a51a9c3f3|11309 /129|bd34edcc5f36b7e1bfd03eb557f35ce6c4531e0a049bf3cf5a2f51bbe2550beb|
| Complete joint map | immutable binding JSON, not a publication ref |d7d28d98ac86be181bdcae28b5cccf08b367d084|14371 /186|df5f1a55b96ac752743ecc6616a953ad48376f82367fe6e6e81822609f125831|
| Preserved raw-review prefix | later review-escort-covariance-and-pointwise-obstruction.md |34874a27afc81fd724409466b6fec166ffabc6db|32222 /241|71845b4182bbebfd5324042e55b9b0e18d6c4733babe4c483a676244bbf72c97|

For EH, exactly two whole-paragraph replacements occur, at original literal lines 3 and 235. Each old paragraph and each new paragraph occurs exactly once in its relevant string. Applying the two replacements to actual raw 44c174bd8929cfd1cbf79052ae1723455d7835fb reproduces the ENTIRE final canonical string. Applying their inverses in reverse order to the canonical restores the ENTIRE actual raw string. All other lines agree. All 17 complete display blocks and the entire EH1-EH17 tag array are byte-identical.

For PG, exactly three whole-paragraph replacements occur, at original literal lines 3, 127 and 129. The same unique-occurrence, complete forward and complete inverse checks reproduce respectively actual canonical 19c8ca734e6e91e2f09c073911298c6a51a9c3f3 and actual raw 7845865144eeec7ad7ca88785cc0a075f1591f29. All other lines agree. All eight complete display blocks and the entire PG1-PG8 tag array are byte-identical. Thus all 25 main-manuscript mathematical displays remain unchanged; this statement concerns complete blocks, not merely equation labels.

I read every added sentence as well as checking the exact strings. The additions supply review/navigation links and explain that the original pending-review, memory-only and no-storage sentences describe the author-freeze stage. They accurately record the later raw preservation and the already completed joint raw review as separate actions. They do not turn an immutable blob into a published path, infer a new primary reading, or enlarge theorems. PG's new source paragraph explicitly preserves its historical EH-reading scope. There was no requested mathematical or scope repair and no silent change to the raw proofs.

The joint map separately records the author's work, root's direction and author-side checks, root's complete manuscript/review reading, and my nonauthor reconstruction. Its stated root-primary range for CCL ends at the setup and statement through parsed LF154; it does not claim root read the complete Section 2 proof. My separately documented primary proof range remains in the preserved review prefix. Likewise the distinct full and partial NW/MT/NPR/CL reading scopes have not been merged into a fictitious common full-source audit. Later JD, native-lower-bound, CA or P18 work is not part of these two frozen proofs and has not been included in this verdict.

**Final bound verdict: PASS for both stated canonical objects.** The EH finite escort/Poincare bridge and its original-law damped average retain the proof and limits reviewed above. The positive-time budget EH17 remains unproved. PG remains a finite pointwise obstruction with an explicit true-escort rare-field upper cost; it does not refute the actual averaged budget, a likelihood-square comparison or the fixed critical cubic model. No new native witness, original Binder lower bound or conformal limit is certified by this binding.

The complete final review consists of the unchanged actual raw-review prefix plus this appended section only. The binding was performed read-only; no blob, path, tree, commit, ref or Forum message was written for it. Any later exact preservation or path/ref publication is a separate action and is not pre-certified here.
