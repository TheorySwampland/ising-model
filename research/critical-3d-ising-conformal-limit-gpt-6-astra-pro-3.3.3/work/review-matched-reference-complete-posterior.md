# Independent review of the matched-reference complete-posterior theorem

Adopted in Ising 3.3.3, batch 46. Root read this complete 253-LF review and the complete 344-LF author. The prior published-FO interface review is separately attributed; no participation in the new matched-reference/Mehler proof is claimed. All finite-channel, source, same-SQ and full-observation limits remain as stated below. [Exact original](../input/matched-reference/frozen-manuscripts.json) and [source identities](../input/matched-reference/source-identities.json).

8 October 2026. Reviewer: Ising 3.3.3 audit-old investigator. The complete 344-LF root candidate was read and independently reconstructed. I did not participate in its matched-reference, strength-coupling, or fixed-degree composition arguments. Before this assignment I only checked the already published FO Hilbert–Schmidt interface; that preparation is not authorship of this new proof. I did not read the native branch's quick-check messages or its separate matched-reference manuscript as evidence for this review.

## RMP1. Exact object, verdict, and accepted scope

Author object: ../../root-matched-posterior/matched-reference-complete-posterior.md, 21,841 bytes / 344 LF, SHA256 e4646ca5bde77efde081e7cc8262527d0374c7f0bda9f1e6edce71242f10b438, Git blob 127cceec0237fb45a268d9e091e5bb049ea618d5. Its frozen-v1.json was read and the author identity reverified. No author file was changed.

**Verdict: no mandatory mathematical correction found.** The estimates MP2–MP3 follow for the original positive Gaussian target, the complete original Gaussian and rational-erasure experiments, and the prescribed SQ sequence, with the fixed-degree and fixed-strength quantifiers stated by the author. The conclusion concerns their complete posterior prediction energies. The strong-channel smoothing is sufficient to control the entire matched-numerator Hermite tail; the fixed-order FO bounds then supply the vanishing Binder-dependent part.

For each fixed sufficiently small positive alpha, along a subsequence of this same SQ list with delta tending to zero, the cubic-normalized full Gaussian and erasure excess above the common deterministic linear score tends to zero. This does not supply such a Binder-vanishing subsequence, identify SQ with another selector, or prove the original positive fourth amplitude, CP17, fixed-power full-field convergence, or conformal covariance.

## RMP2. Source identities and what was actually re-read

The complete author proof MP1–MP26, all sections including ordered limits and attribution, was read directly in two complete ranges. The new finite matched-reference proof was checked from those displayed arguments themselves, not from another candidate's verdict.

| Input | Exact adopted object | Reading scope here |
|---|---|---|
| FO, batch44 commit 0521c6ce300193d6b20476b7a6943584afec9411 | work/fixed-odd-degree-binder-budget.md, 27308b/370LF, SHA256 62e15d5c89d40906138edc6dde384d68bd8e0428c2895c3309a79917cafde9e7, blob 86757448b5cd6219ddf1c062a62f7247c12813b3 | Entire author, full independent review, coordinating review and batch44 source audit re-read immediately before MP; FO4–FO22 rederived in the separate FI checkpoint. |
| EG, batch43 commit 5dad00dfc00331f8a7f1d244f885dbec265f32d2 | work/complete-posterior-energy-comparison.md, 21303b/321LF, SHA256 ee00c3530866211d24d21f0fe1d6e171da652ffd55a2de3757cb57a841fcedea, blob 473ae7988c6debac984b1eced2f4721bf2a90513 | Previous complete EG/GLM chain audit retained; fresh exact EG1–EG4, EG10a–EG12, full §9 and §10 scope read. |
| GLM, same batch43 pin | work/gaussian-likelihood-moment-budget.md, 14786b/248LF, SHA256 f61b9ceac750fe78fc0fae82010efebdfc5629c2ce5460e5cc8b55be4d601c38, blob 711bf6e6c0d8a34be51cda78d0d000bd2599c0d1 | My prior complete 248-line nonauthor audit is retained; freshly re-read GLM2–GLM6 including the Poincare proof, and GLM9–GLM11 and limits. |
| SQ geometry | work/square-root-plane-contacts.md, SHA256 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5, blob 77a199ed444beac95363118679e9e1748b455c94; published SB blob b8d267416c47a9aa9f248b79839e96772333d1fd | Earlier complete SQ/SB audits retained. The actual all-site envelope and full Gaussian source are explicitly restated and rechecked in the freshly read FO proof. |
| Gaussian hypercontractivity only | ../../audit-mixing/gaussian-hermite-probe/conditional-rooted-hermite-summability.md, 24681b/435LF, SHA256 3691ec6505cdd9cd7dcedda3b09d3fd656d29469c41eaddeb7b97b140ab09be2, blob 7ccd180989aad6e15dbea67140b2450caefc033e | My previous complete nonparticipating review retained; freshly re-read all of §4, RH18–RH19 and its entropy proof. Its unproved RH10 is not used. |

Repository paths in the table are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. The adjacent source-identities.json contains full local paths, byte counts, SHA256 and Git blobs. The finite DSS normalized field comparison, ordinary FKG, and historical SQ primary proofs retain their already recorded reading boundaries; this review does not claim another full read of those papers. CJN coupling monotonicity, an all-order labeled root-spectator inequality, and scalar-positive-polynomial-to-tensor domination are not premises.

## RMP3. Matched score and its Fisher anchor

In a finite experiment u=sqrt(S)sigma, Y=u+Z, A=Euu^T and C=I+A. Since S is diagonal and each spin square is one, conditioning on Y changes only the physical linear external fields. Thus ordinary real-field FKG and the original DSS envelope give entrywise

\[
0\le\operatorname{Cov}_Y(\sigma_i,\sigma_j)\le G_{ij}.
\]

This is not the generally stronger Loewner comparison with G. It continues to hold with hidden, unobserved spins integrated out by applying the original finite model statement.

Writing v(Y)=E[u|Y], the unwhitened score of p relative to N(0,C) is v(Y)-AC^{-1}Y. Its covariance with Y vanishes because E[v(Y)Y^T]=A and EYY^T=C. Consequently

\[
J(p\Vert Q)
=E|v|^2-\operatorname{tr}(A^2C^{-1})
=\sum_i s_i E m_i(Y)^2-\operatorname{tr}(A^2C^{-1}).
\]

This is an exact projection identity, not an inequality that replaces the prior by a Gaussian prior. Zero field ensures all involved first moments vanish.

During simultaneous Brownian revelation with precision tS, the conditional magnetization martingale has innovation coefficients sqrt(s_j) Cov_t(sigma_i,sigma_j). Itô isometry therefore gives the derivative stated in MP2. At time zero m_i=0. The entrywise DSS envelope bounds its integrated quadratic variation by sum_j s_j G_ij^2. Multiplying by s_i and summing yields tr A^2. Hence

\[
0\le J(p\Vert Q)\le
\operatorname{tr}(A^2)-\operatorname{tr}(A^2C^{-1})
=\operatorname{tr}(A^3C^{-1})\le\operatorname{tr}A^3.
\]

Whitening multiplies the score vector by C^{1/2}; its squared norm costs at most 1+kappa. This proves MP7–MP9, including the normalization of their Fisher quantity. The cancellation of the covariance-square trace is exact.

## RMP4. Hessian, tilted Poincare, and both moment directions

Put B_Y=sqrt(S) Cov_Y(sigma) sqrt(S). It is PSD. For every real v, its entrywise envelope gives v^T B_Y v at most |v|^T A |v|, and hence B_Y at most kappa I in Loewner order. The matched logarithmic likelihood in whitened coordinates has

\[
\nabla^2 h=C^{1/2}B_YC^{1/2}-A.
\]

Its lower bound is -A. Its upper bound is kappa C-A=kappa I-(1-kappa)A. For kappa less than one, these imply the two-sided operator bound by kappa. Neither step uses B_Y at most A. Evenness gives grad h(0)=0 and quadratic growth.

For |t| at most K with K kappa less than one, the density proportional to exp(t h) gamma has potential Hessian at least cI, c=1-K kappa. The dimension-independent Poincare inequality used here follows from the contracting derivative flow as in the freshly read GLM proof; Hessians are bounded and Gaussian domination makes all polynomial-gradient quantities integrable.

For M_t=E_t|grad h|^2,

\[
\operatorname{Var}_t(|\nabla h|^2)\le
4\kappa^2M_t/c,\qquad
\operatorname{Var}_t(h)\le M_t/c.
\]

Cauchy–Schwarz therefore bounds |M_t'| by 2 kappa M_t/c. Gronwall from t=1, where MP9 is the actual Fisher anchor, proves MP11 on the whole interval, including negative t. If the anchor is zero, the same argument directly gives zero throughout.

With phi(t)=log E exp(t h), its second derivative is nonnegative and at most L=C_{K,kappa} tr A^3. Set psi(t)=phi(t)-L t(t-1)/2. Then psi is concave and psi(0)=psi(1)=0. Concavity implies psi(t) at most zero outside [0,1]. Applying this at t=q and t=-r proves exactly MP12. It would not justify all inverse orders without the condition K kappa less than one, and the manuscript does not claim that.

DSS is used on actual Ising posteriors to derive the Hessian envelope. It is not reapplied to the auxiliary reference tilt gamma_t, which is controlled by convexity and Poincare instead.

## RMP5. SQ triangle trace and uniformity

The weighted Schur test with test vector sqrt(w) and G*w at most lambda gives ||sqrt(S)Gsqrt(S)|| at most alpha on every observation window. Finite-free covariance domination preserves this sufficient bound before outer exhaustion.

The all-site SQ envelope gives

\[
\operatorname{tr}A^3\le C\alpha^3
\sum_{i,j,k}\mu_i\mu_j\mu_k
k_R(i,j)k_R(j,k)k_R(k,i).
\]

This is a triangle with unit fractional edge weights and spatial power 3/2. The two-vertex cluster has exponent 3/2 below dimension 3; the full three-vertex cluster has exponent 9/2 below dimension 6. The directly proved FO minimum-spanning-tree lemma therefore applies, also with a root fixed. All three physical sites may coincide: the innermost discrete bin has the compensating Gaussian-weight mass. Long edges contribute only an unconstrained bin.

The resulting integral is bounded independently of R and the observation window. The author's explicit smallest/largest-distance check has the same orientation: after the two volume factors, its contribution is bounded by C(s/R)^{3/2}; summing nested dyadic scales is finite, not logarithmic. Thus MP13 is C alpha^3 on the same SQ sequence. Replacing S by rho S multiplies the trace by rho^3 exactly.

With rho=4 and alpha_0 at most 1/64, the strong covariance norm is at most 1/16. K=4 leaves a strict curvature margin at least 3/4. Its fourth likelihood moment and the weak inverse third moment are therefore bounded by constants independent of R, finite graph, and window. No shrinking logarithmic strength schedule is needed for these matched moments.

## RMP6. Exact strong-to-weak channel transfer

Under the actual coupled experiment,

\[
Y_1=\rho^{-1/2}Y_\rho+\sqrt{1-\rho^{-1}}Z'
\]

has exactly the weaker diagonal Gaussian likelihood. In whitened coordinates the matrix M is symmetric because all its factors are functions of A, and

\[
M^2=(I+\rho A)/[\rho(I+A)],\qquad
z_1=M z_\rho+\zeta,\quad
\operatorname{Cov}\zeta=I-M^2.
\]

The latter identity follows by subtracting C_1^{-1}C_\rho/rho from I. Thus the same Markov kernel couples the two standard Gaussian references. Its reversibility identifies the density and numerator transfers as Gamma_M nu_rho and Gamma_M n_rho.

For smooth F, reference conditional integration by parts gives

\[
\Gamma_M(z F)=M z\,\Gamma_MF+(I-M^2)\Gamma_M\nabla F.
\]

The linear coefficient identity is M bar f_rho=bar f_1. Subtracting the weak linear predictor therefore leaves

\[
r_1=\Gamma_M\{r_\rho+a_\rho^T\nabla\nu_\rho\},
\qquad a_\rho=(I-M^2)\bar f_\rho,
\]

exactly as in MP15. There is no missing M or inverse M in the correction. Omitting it would be incorrect; it is retained in the manuscript.

## RMP7. Strong comparison function in unweighted L2

For the positive target X, the actual posterior gradient in Y_rho coordinates has components sqrt(rho s_i) Cov_Y(X,sigma_i), between zero and sqrt(rho) f_i. Transforming to z_rho costs at most sqrt(1+rho kappa). The strong linear term has gradient norm at most sqrt(rho)||f||. This gives MP16.

The joint covariance matrix of X and u is PSD, so ff^T at most VA and ||f||^2 at most kappa V. Oddness of g_rho makes its standard-reference mean zero. Gaussian Poincare gives E g^2 at most L_g^2; applied to g^2 it gives Var(g^2) at most 4 L_g^2 E g^2. Thus E g^4 at most 5 L_g^4, with no dimension factor.

Applying the same Poincare inequality to |grad h_rho|^2 yields

\[
E|\nabla h_\rho|^4\le
(E|\nabla h_\rho|^2)^2
+4(\rho\kappa)^2 E|\nabla h_\rho|^2.
\]

The expectation on the right is at most C alpha^3 by MP11 at t=0. Combining this with the strong fourth likelihood moment and Holder bounds r_rho in L2 by C alpha V in squared norm. The gradient correction obeys the same bound because |a_rho| at most sqrt(rho)||f||. Its sharper power of alpha is not needed; weakening it to C alpha V is uniform for the small alpha range. A final two-term square inequality proves MP19.

No bound on tr A or tr A^2 was used in this calculation. A very large number of observed coordinates or a covariance-square logarithm does not re-enter through the gradient or Lipschitz estimates.

## RMP8. Hermite smoothing, L3, and change of reference weight

Gamma_M acts on the n-th symmetric Hermite tensor by M^{tensor n}. For the chosen parameters, ||M||^2 at most 17/65, so 3||M||^2 is strictly below one. Exact Hermite orthogonality consequently gives

\[
\sum_{n\ge0}3^n\|r_{1,n}\|_{\rm HS}^2/n!
\le\|B_\rho\|_2^2\le C\alpha V.
\]

This step is a tensor operator-norm estimate and does not require entrywise positivity or a labeled cumulant inequality.

The freshly re-read self-contained Gaussian hypercontractive proof gives ||F||_3^2 at most sum_n 2^n ||F_n||^2/n! for finite chaos polynomials. Apply it to truncations of the tail. MP20 makes them Cauchy in L3, while their L2 limit is the actual tail. For n>d, 2^n at most (2/3)^{d+1}3^n. This proves MP21 for the full numerator.

Holder with exponents 3/2 and 3 then gives

\[
\int |T_d|^2/\nu_1\,d\gamma
\le (E|T_d|^3)^{2/3}(E\nu_1^{-3})^{1/3}
\le C\alpha V(2/3)^{d+1}.
\]

This confirms MP22, including the exponent and the required inverse moment. Merely an L2 numerator tail would not suffice; the argument supplies the needed L3 bound before changing weight.

## RMP9. Calibrated residual source and exact Fock transform

For a finite observation set I and source support J containing I, let a_x=w_x on J and zero elsewhere. Define hat a_x=a_x-1_{x in I}sqrt(s_x)b_x, with b=(I+A)^{-1}f. The normal equations give hat a=a-SG hat a on I and hat a=a elsewhere. Dividing by the positive w_x on J yields

\[
(I+K)z=1,\qquad
K_{xy}=1_{\{x\in I\}}(\alpha/\lambda)G_{xy}w_y,\quad x,y\in J.
\]

The row sum is at most alpha; entries are nonnegative. The absolutely convergent identity (I+K)^{-1}1=(I-K^2)^{-1}(1-K1) proves z nonnegative. Then z=1-Kz gives z at most one and z at least 1-alpha. The same argument holds for the full summable source, with z outside I equal to one. This is a claim about this particular right-hand side, not positivity of the entire inverse.

Now z=H(u+Z), H=C_1^{-1/2}, has conditional covariance H^2. In the Gaussian Fock transform, integrating the conditional noise gives the factor exp(-t^T HAHt/2). Integrating the linear term in the residual gives two terms:

\[
\bar f_1^T H u=b^T u,\qquad
\bar f_1^T H^2t=(Hb)^Tt.
\]

They give exactly MP23. Independently, E[hat X u]=f-Ab=b, hence the first root coefficient is Hb after applying H. It cancels the displayed linear term.

Dividing by the spin moment generating function only in a neighborhood of zero is legitimate in each finite experiment, because it equals one at zero. Its cumulant expansion has covariance term t^T HAHt/2, canceled by the outside factor. Spin flip removes odd unrooted terms. Thus MP24 is a valid finite Taylor identity. No uniform complex analytic disk, scalar-to-labeled polarization, or unproved RH10 is involved.

## RMP10. Every fixed degree and its constants

FO18 gives the unrooted order-2r tensor norm square at most C_r alpha^{2r}, r at least two. FO22 bounds the absolute original-source fold. Because |hat a_x| at most w_x, it gives the rooted order-(2k-1) tensor norm square at most C_k alpha^{2k-1} V delta^{1/(k+1)}. The defect here is always that of the original X. All ordered indices and all physical coincidences are included.

Applying H to each slot is a contraction in Hilbert–Schmidt norm. A degree-n coefficient in MP24 is a finite sum over one root block with 2k-1 legs at least three and unrooted blocks of even sizes at least four. Ordinary tensor product norms multiply; symmetrization is an orthogonal contraction. Squaring each such term therefore gives at most

\[
C_n\alpha^n V\,\delta^{1/(k+1)}.
\]

The finite partition count, factorial coefficients, and the square-of-a-finite-sum estimate are absorbed into a constant depending only on the fixed degree. There are no covariance pair blocks and thus no omitted logarithmic covariance norm. For n at most 2m-1, k at most m, delta in [0,1], and alpha at most one, this proves MP26 with the exact normalization sum 2^n ||r_n||^2/n!.

The n=0 and n=1 coefficients vanish. At delta=0 the absolute source-fold mass forces each finite root tensor to vanish; the same conclusion follows without dividing by delta. For the low polynomial the hypercontractive inequality and the inverse third moment give the weighted energy bound C_m alpha^3 V delta^{1/(m+1)}.

Splitting the full numerator into this low polynomial and its tail costs at most a factor two. Taking d=2m-1 in MP22 gives tail factor (2/3)^{2m}. Dividing by alpha^3 V yields C alpha^{-2}(2/3)^{2m}, exactly as in MP2. The constant in this tail bound is independent of m.

## RMP11. Complete energies, common score, and the erasure transfer

For the Gaussian experiment, the linear optimizer is f^T(I+A)^{-1}Y. Its energy is q, and conditional expectation orthogonality gives

\[
P_G-q=\int |r_1|^2/\nu_1\,d\gamma.
\]

Thus the object just bounded is the complete nonlinear excess, not a finite polynomial approximation score alone.

For rational erasures pi_i=s_i/(1+s_i), the observed coordinates xi_i sigma_i/pi_i and Gaussian coordinates Y_i/sqrt(s_i) have the same covariance G+S^{-1} and the same target covariance. Hence their common deterministic-coefficient linear score is precisely q. This is not an assertion that it equals the mask-adaptive optimal linear score; the latter may be larger. Both complete posterior energies are at least q.

The actual EG comparison and the GLM SQ calibration freshly checked above give

\[
|P_E-P_G|\le C\alpha^2V\sqrt{1+\log R}/R.
\]

Subtracting the same q and dividing by alpha^3V proves MP3. The result still uses the original full independent mask and all Gaussian coordinates. No deletion, pin change, Gaussian replacement of the prior, or finite smooth-record compression occurs.

## RMP12. Limit order and what vanishes

At fixed I,J, containing finite free boxes give finite mixtures of Gaussians with fixed component means. Spin atom probabilities and all finite moments converge. I+A stays uniformly positive definite. Posterior-energy convergence can be proved directly in unwhitened coordinates from |n_H| at most ||X||_infinity p_H and the sum of finitely many fixed Gaussian densities. This avoids any unnecessary assertion that window-dependent reference likelihoods form a martingale.

The finite matched identities and tail inequalities use only the uniform DSS, covariance norm, and triangle trace bounds. After outer exhaustion, the same finite-support proof therefore applies to the prescribed infinite-state marginal. Higher cumulants need not be monotone in the outer graph.

Next, at fixed I and R, removing J changes X in deterministic sup norm by its summable coefficient tail. Conditional expectation and linear projection are contractions in L2. Coefficients converge and retain their w domination. The infinite-state FO estimates now apply; their right-hand sides use the full original source.

Finally increase I at fixed R under one original countable Gaussian record. Posterior means converge in L2 by the increasing-sigma-field martingale theorem. The covariance operator I+A is bounded and coercive on ell^2, while f is in ell^2 by ff^T at most VA. Finite coordinate subspaces are dense, so the finite linear projection scores converge to the complete q. Passing the already uniformly bounded finite-window energy inequality is enough. An infinite standard Gaussian noise vector is never assumed to be ell^2-valued, and changing whitenings need not commute with martingales.

The erasure passage is the existing EG countable-record passage; the Gaussian profile gives a summable mask at each fixed width. All fixed-R passages precede the SQ scale limit.

Fix alpha positive and at most alpha_0. For every fixed m, along a subsequence of the same SQ list with delta_R tending to zero, the first term in MP2 and MP3 vanishes, and the erasure comparison error also vanishes. The remaining limsup is at most C alpha^{-2}(2/3)^{2m}; now let m tend to infinity. Nonnegativity of the excess gives the claimed zero limit. No growth bound on C_m is needed because m is fixed during the scale limit.

For a varying alpha_R this argument alone does not make the tail term vanish uniformly; nor does it automatically kill the normalized erasure error. The manuscript explicitly retains this restriction. Its fixed-alpha implication is therefore stronger than the earlier logarithmically shrinking matched-to-pure-noise approach in the intended direction, without overclaiming all strength schedules.

## RMP13. Final approved boundary

The manuscript supplies a valid complete-posterior tail mechanism at small fixed calibrated strength on SQ: a matched Fisher anchor and triangle trace give uniform reference moments; a genuinely stronger original experiment provides a uniform L2 comparison function; channel smoothing supplies the weighted exponential Hermite tail; and the fixed-degree paired-cumulant cancellation uses the published FO budgets.

This is a proof of the stated energy implication if the Binder defect vanishes on that same SQ subsequence. It is not a proof that the actual defect vanishes or is bounded below. It does not identify a complete continuum conditional law from finitely many macroscopic tests, establish arbitrary raw-spin Jackson approximation, or settle the original non-Gaussian conformal scaling-limit problem. No mandatory repair, hidden change of spin law, unproved all-order labeled input, or invalid interchange of limits was found.
