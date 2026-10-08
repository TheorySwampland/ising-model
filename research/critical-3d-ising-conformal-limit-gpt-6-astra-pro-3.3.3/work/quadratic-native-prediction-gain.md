# Quadratic native prediction gain at positive Gaussian strength

> Adopted in Ising 3.3.3 batch 68 after a complete independent nonauthor review. The following author-v1 body is unchanged; root is an author-side contributor. See [review](review-quadratic-native-prediction-gain.md) and [source audit](../input/native-gain-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. New author-side combination by review_native_initial_cost. The coordinating root received the finite ODE candidate, checked its coefficient inequality and the subsequent resolvent argument, and proposed the monotone-envelope extension in section 6; those are author-side contributions, not an independent review. Retained_profile_continuation has not seen this manuscript or supplied proof steps before its freeze and is the designated subsequent nonauthor reviewer.

The finite result controls the actual extra prediction energy from an independently sampled hard spin record after the original Gaussian observations. In the original calibration it gives
\[
J_{\rm nat,G}(t)/V\le 2\delta-\delta^2+\frac{t^2}{1+t}.
\]
It uses normalized DSS, the existing uniform conditional channel-energy mechanism, and ordinary linear regression. WF's posterior energy envelope, SA's small-strength budget and CS's monotone FKG envelope are existing results, not discoveries of this note. The new item is their explicitly normalized original-native difference bound and its ordered passage. The proof does not control the component likelihood \(\Xi_C(t)\), its higher moments or the positive part of NW17's drift. It does not supply the remaining native lower bound or prove a Binder-vanishing sequence exists.

## 1. Finite model, actual calibration and the weighted Schur bound

Let \(\Lambda\) be a finite free graph with finite nonnegative pair couplings and zero external field. Its Ising law is \(\mu\), and
\[
G_{ij}=E_\mu[\sigma_i\sigma_j],\quad
X=\sum_i b_i\sigma_i,\quad F_i=E_\mu[X\sigma_i],\quad
V=E_\mu X^2>0,\quad b_i\ge0.
\]
Take a deterministic \(\lambda>0\) and the actual precision rates
\[
q_i=b_i/\lambda,\quad Q=\operatorname{diag}(q_i),\quad
\rho=F_*/\lambda,\quad F_*=\max_iF_i,\quad
a=Q^{1/2}F,\quad A_0=|a|^2=\sum_iq_iF_i^2.
\tag{NG1}
\]
The symbol \(\lambda\) is not recomputed after pinning or deleting a graph. In the critical application it is the full original Gaussian convolution value \(\lambda_R\), even in a finite free outer box.

Set \(\mathsf K=Q^{1/2}GQ^{1/2}\). It is positive semidefinite. Omit zero-rate coordinates; on the remaining support use the strictly positive Schur weight \(v_i=\sqrt{b_i}\). Then
\[
(\mathsf K v)_i
=\frac{\sqrt{b_i}}{\lambda}\sum_jG_{ij}b_j
=\frac{F_i}{\lambda}v_i\le\rho v_i.
\]
For a real vector \(z\), positivity of the entries and
\(2|z_iz_j|\le z_i^2v_j/v_i+z_j^2v_i/v_j\) imply
\[
0\preceq\mathsf K\preceq\rho I,\qquad
A_0\le\rho\sum_i b_iF_i=\rho V.
\tag{NG2}
\]
No inverse of \(G\), \(Q\) on its zero coordinates, or covariance-difference matrix is introduced. Restricting observation to any subset merely restricts this matrix and its source-score vector; NG2 remains valid with the same \(\rho\) and \(V\). Equivalently the same proof works when rates outside a finite observation window are set to zero. All later formulas for a finite observation window use its restricted score vector, matrix, \(A_0\) and deleted-graph energy sum; \(V,F,\rho\) keep their full-source meanings. The main finite calibration remains NG1.

## 2. Original Gaussian observations and the independent hard record

Use the continuous observation
\[
dY_i(t)=\sqrt{q_i}\sigma_i\,dt+dW_i(t),\qquad t\ge0,
\tag{NG3}
\]
where all Brownian motions and the original spin sample are independent. Its history up to \(t\) has the same spin information as its endpoint, equivalently the usual coordinates \(\sqrt{tq_i}\sigma_i+N_i\). Let \(\mathcal G_t\) denote that observation sigma-field.

Let \(U\) be an independent geometry/flag record, independent jointly of the original spin sample and every \(W_i\). Let \(S=S(U)\subseteq\Lambda\) and retain the entire record
\(\mathcal H=\sigma(U,(\sigma_i)_{i\in S})\).
In particular, geometry metadata and absence flags are not discarded. Conditional on \(U\), this is a fixed hard-pin set. It may overlap every Gaussian observation coordinate; no native coordinate is removed from the Gaussian experiment.

Define
\[
\begin{split}
g(t)&=E|E[X\mid\mathcal G_t]|^2,\\
g_{\mathcal H}(t)&=E|E[X\mid\mathcal H\vee\mathcal G_t]
                         -E[X\mid\mathcal H]|^2,\\
J_{\mathcal H}(t)&=E|E[X\mid\mathcal H\vee\mathcal G_t]
                         -E[X\mid\mathcal G_t]|^2.
\end{split}
\tag{NG4}
\]
All expectations use the same actual experiment. Zero-field symmetry and independence of \(U\) give \(EX=E[X\mid U]=0\). Orthogonal conditional-expectation projections give exactly
\[
J_{\mathcal H}(t)=J_{\mathcal H}(0)+g_{\mathcal H}(t)-g(t).
\tag{NG5}
\]
Thus the calculation concerns a difference of two genuine prediction energies. It is not a comparison of fictitious Gaussian spin priors.

## 3. Uniform energy bound after arbitrary signed pins

For a deterministic \(S\), write
\[
\widetilde F_{S,i}=
\begin{cases}
\displaystyle\sum_{x\notin S}b_xG_{\Lambda\setminus S}(x,i),&i\notin S,\\
0,&i\in S.
\end{cases}
\]
The remaining graph is the actual induced free graph with restricted, unchanged source coefficients. In a posterior conditioned on \(U,\sigma_S\) and any finite Gaussian observation history, the unpinned spins have those same pair couplings and arbitrary real local fields. The fields caused by the hard pins can have either sign. Normalized DSS and monotonicity give, for every such record,
\[
0\le c_i^{\mathcal H}(t)
:=\operatorname{Cov}(X,\sigma_i\mid\mathcal H\vee\mathcal G_t)
\le\widetilde F_{S,i}\le F_i.
\tag{NG6}
\]
For a pinned \(i\), the covariance is zero. For an unpinned \(i\), apply the normalized single-site half-jump bound in \(\Lambda\setminus S\), multiply by the conditional variance of \(\sigma_i\), which is at most one, and sum with the nonnegative coefficients \(b_x\). Zero-field graph monotonicity then gives the last comparison. This is the existing DSS/conditional-channel mechanism of WF1--WF4 and SA28, with an informative initial record retained.

For completeness, the finite Gaussian filtering calculation is direct. The posterior conditional mean of any bounded spin function \(A\) satisfies
\[
dm_A(t)=\sum_i\sqrt{q_i}\operatorname{Cov}(A,\sigma_i
          \mid\mathcal H\vee\mathcal G_t)\,dI_i(t),
\]
where \(I_i(t)=Y_i(t)-\int_0^t\sqrt{q_i}\,
E[\sigma_i\mid\mathcal H\vee\mathcal G_u]\,du\) are the innovations. It follows either by differentiating the finite likelihood
\(\exp\{\sum_i\sqrt{q_i}Y_i(t)\sigma_i-\frac t2\sum_iq_i\}\)
or by the finite conditional Bayes formula. The innovations have identity quadratic covariation; Itô isometry gives
\[
g_{\mathcal H}(t)
=\int_0^t E\sum_i q_i(c_i^{\mathcal H}(u))^2\,du
\le t\,\overline A_S\le tA_0,\qquad
\overline A_S=E_U\sum_iq_i\widetilde F_{S,i}^{\,2}.
\tag{NG7}
\]
All sums are finite. The same statement with no hard record gives \(g(t)\le tA_0\).

NG7 does not assert that the pinned prior's gain derivative decreases from its value at zero. Such a claim is not supplied by DSS for signed fields. Only the time-independent zero-field graph envelope in NG6 is used.

## 4. The original linear regression lower bound and the difference estimate

At a fixed positive \(t\), write the sufficient endpoint as
\(Z(t)=\sqrt t\,Q^{1/2}\sigma+N\). Its actual covariance and cross covariance are
\[
E[Z(t)Z(t)^{\mathsf T}]=I+t\mathsf K,\qquad
E[XZ(t)]=\sqrt t\,a.
\]
The best linear predictor is an admissible trial for the full conditional expectation, regardless of whether the spin law is Gaussian. Therefore
\[
g(t)\ge t\,a^{\mathsf T}(I+t\mathsf K)^{-1}a
\ge\frac{tA_0}{1+\rho t}.
\tag{NG8}
\]
The middle inverse exists even when \(G\) is singular. NG2 and the finite spectral theorem prove the second inequality. At \(t=0\), both sides are zero.

Combine NG5, NG7 and NG8 to obtain the finite matrix estimate and its scalar consequence:
\[
\boxed{\begin{split}
0\le J_{\mathcal H}(t)
&\le J_{\mathcal H}(0)+t\overline A_S
           -t\,a^{\mathsf T}(I+t\mathsf K)^{-1}a\\
&\le J_{\mathcal H}(0)+\frac{\rho t^2}{1+\rho t}A_0\\
&\le J_{\mathcal H}(0)+\frac{\rho^2t^2}{1+\rho t}V.
\end{split}}
\tag{NG9}
\]
The first upper bound retains the actual deleted-graph envelope. Its right side is nonnegative because the proof bounds the nonnegative quantity on its left. It should not be estimated by deleting arbitrary signed pieces of its matrix expression. The last line holds for every finite \(t\ge0\); its useful new scale is quadratic at small positive \(t\).

An independent ODE check gives a weaker bound without the linear trial. With
\(c_i(t)=\operatorname{Cov}(X,\sigma_i\mid\mathcal G_t)\),
DSS gives \(0\le c_i\le F_i\), while total covariance gives
\(F_i-Ec_i=E[E(X\mid\mathcal G_t)E(\sigma_i\mid\mathcal G_t)]\ge0\).
Since \(q_iF_i\le\rho b_i\),
\[
g'(t)=E\sum_iq_ic_i(t)^2\ge A_0-2\rho g(t),\qquad
g(t)\ge\frac{A_0}{2\rho}(1-e^{-2\rho t}).
\tag{NG10}
\]
Here \(\rho>0\) because \(V>0\). This check uses no higher derivative or Taylor expansion. The main conclusion NG9 uses the sharper resolvent trial. Neither proof assumes \(G-\widetilde G_S\) is positive semidefinite.

## 5. The original native law and the initial defect

For the original native application, sample the ordered physical endpoints with law
\(b_ab_bG_{ab}/V\), then one sourced current with boundary
\(\{a\}\mathbin{\triangle}\{b\}\). Let \(S\) be its complete marked odd-component vertex set, retaining the actual complete geometry metadata in \(U\). As specified in NW section 5, this current experiment is independent of the new target spin sample and its Gaussian noises. It is not replaced by the source-plus-vacuum complete component, a double-vacuum root, an accepted source law or collision conditioning. If \(a=b\), the parity source is empty but the physical root marks remain and the native root can be isolated.

Use the existing original NPR8/NI16 initial comparison exactly as recorded in NW16--NW17:
\[
J_{\rm nat,G}(0)\le E_S\mathcal H_0(S)
\le\theta V,\qquad
\delta=-\frac{\kappa_4(X)}{2V^2},\quad
\theta=2\delta-\delta^2.
\tag{NG11}
\]
This is a retained initial-input theorem, not a new switching argument here. The current marks and all repeated physical labels keep its original convention. It is also different from the separately bounded NI weighted initial magnetization cost.

For each real R>0 and the original Gaussian lattice weights \(w_{R,i}=e^{-|i|^2/(2R^2)}\), use
\(b_i=w_{R,i}\) and the original full convolution
\(\lambda_R=\sum_iw_{R,i}G(0,i)\).
The established original potential bound is \(F_{R,i}\le\lambda_R\). In every genuine finite free outer box use \(b=w_R\) restricted to that box and the same full \(\lambda_R\); domain comparison gives \(F_{\Lambda,i}\le\lambda_R\), so \(\rho_\Lambda\le1\). NG9 therefore gives
\[
\boxed{\quad
\frac{J_{\rm nat,G}(t)}V
\le 2\delta-\delta^2+\frac{t^2}{1+t}.
\quad}
\tag{NG12}
\]
The fraction \(\rho^2/(1+\rho t)\) is increasing in \(\rho\ge0\), which justifies using \(\rho\le1\). The theorem has not reset the noise calibration to a finite-box susceptibility.

The bound is for the actual energy on the left of NW16. It does not bound the larger hit-weighted likelihood expression on its right, the positive part of the NW17 drift, or \(\Xi_C(t)-1\). A small difference of actual prediction energies need not pay those separate sufficient budgets. The pending TV third-derivative/third-mass manuscript is not a premise for NG9--NG12.

## 6. Existing monotone-envelope mechanism for other targets

Let a real spin function \(F^\circ\) and a constant \(C\ge0\) satisfy that both \(CX+F^\circ\) and \(CX-F^\circ\) are coordinatewise increasing. This includes the coordinate half-jump condition
\(|F^\circ(\sigma^{i,+})-F^\circ(\sigma^{i,-})|\le2Cb_i\).
At a fixed actual Gaussian output and fixed \(U\), the conditional Ising law \(\mu_h\) has the original ferromagnetic pair couplings and arbitrary real fields. Conditional monotone coupling as the spins in \(S\) vary shows that
\[
C\,E_h[X\mid\sigma_S]+E_h[F^\circ\mid\sigma_S],
\qquad
C\,E_h[X\mid\sigma_S]-E_h[F^\circ\mid\sigma_S]
\]
are both increasing functions on the marginal spin space of \(S\). That marginal is associated by FKG. Taking the covariance of these two functions cancels the cross terms and gives
\[
\operatorname{Var}_{\mu_h}(E_h[F^\circ\mid\sigma_S])
\le C^2\operatorname{Var}_{\mu_h}(E_h[X\mid\sigma_S]).
\tag{NG13}
\]
Averaging the same actual output and geometry laws proves
\[
J_{F^\circ,\mathcal H}(t)
\le C^2J_{X,\mathcal H}(t)
\le C^2\!\left[J_{X,\mathcal H}(0)
                 +\frac{\rho^2t^2}{1+\rho t}V\right].
\tag{NG14}
\]
This is the established monotone-envelope/FKG mechanism, used explicitly in HG and CS17, applied to the present native prediction problem. The root proposed this application during author-side checking; it is not claimed as a new FKG inequality or an independent-root review.

For example, let \(\Phi:\mathbb R^d\to\mathbb R\) be one-Lipschitz and let the fixed profiles \(\varphi_a\) be bounded. For
\[
F_R^\circ=\Phi\!\left(
\frac{\sum_iw_{R,i}\varphi_1(i/R)\sigma_i}{\sqrt{V_R}},
\ldots,
\frac{\sum_iw_{R,i}\varphi_d(i/R)\sigma_i}{\sqrt{V_R}}\right),
\qquad B_0=\sum_a\|\varphi_a\|_\infty^2,
\]
one may take \(C=\sqrt{B_0/V_R}\). Consequently
\[
J_{F_R^\circ,{\rm nat}}(t)
\le B_0\!\left[2\delta_R-\delta_R^2+\frac{t^2}{1+t}\right].
\tag{NG15}
\]
The target need not itself be increasing or centered. This is an upper bound for the gain from the added native record. It does not say that the record is sufficient for the target.

## 7. Fixed-R limits, complete flags and the order in strength

Here are two separate legitimate passages.

First, keep the actual finite-box native experiment itself. NG12 holds in every free outer box with the original fixed \(\lambda_R\). At each fixed \(R\), its positive summable source moments converge, so \(V_\Lambda\to V_R>0\) and \(\delta_\Lambda\to\delta_R\). Thus
\[
\limsup_{\Lambda\uparrow\mathbb Z^3}
\frac{J_{{\rm nat},G,\Lambda}(t)}{V_\Lambda}
\le 2\delta_R-\delta_R^2+\frac{t^2}{1+t}.
\tag{NG16}
\]
This numerical statement does not itself construct or identify an infinite complete native-current record.

Second, suppose the already retained original fixed-R native law and its independent spin/noise experiment are used. NG9's general independent-hard-record statement passes to that law directly. At fixed \(R\), \(w_R\in\ell^1\), so \(X_R\) is bounded and its source tails vanish uniformly over all spins. Truncate hard pins to \(S\cap K_m\) and Gaussian queries to a fixed finite set \(I_n\), keeping all of \(U\). Because \(U\) is independent of the target spins, at these finite cutoffs the predictor depends on its pin choice in a finite set; the remaining geometry metadata changes no conditional spin law. Finite free outer convergence, finite-spin probabilities and finite Gaussian mixtures pass each such posterior energy to the original state. Source truncation is removed by the uniform \(\ell^1\) tail and the \(L^2\) contraction of conditional expectation. This also justifies using full restricted Gaussian sources in the finite-box inequalities rather than changing the calibration when a proof cutoff is inserted.

Now increase \(m\) at fixed \(n\). The hard-record conditional expectations converge in \(L^2\) to those for all of \(S\), with every flag and every geometry variable retained. Then increase \(n\). Each of the two prediction energies in NG5 converges by its own increasing-sigma-field martingale theorem. Their difference therefore converges, although it need not be monotone in \(n\). The same reasoning applies to NG14 and to the bounded-profile Lipschitz targets in NG15; their fixed-R source tails also vanish uniformly. No Gaussian sample is required to be an \(\ell^2\) vector.

The existing initial native bound NG11 is still required for NG12 in this actual infinite experiment. This note does not replace the original native-law construction or its localization input by a limit inferred from scalar moments. It also does not interchange the scale limit with complete-record exhaustion.

After these fixed-R operations, on any actually specified same-SQ subsequence with \(\delta_R\to0\), the bound gives
\[
\limsup_R\frac{J_{{\rm nat},G,R}(t)}{V_R}\le\frac{t^2}{1+t}
\quad(t>0\ {\rm fixed}),\qquad
\limsup_{t\downarrow0}\limsup_R
\frac{J_{{\rm nat},G,R}(t)}{tV_R}=0.
\tag{NG17}
\]
The corresponding assertion for NG15 holds with the factor \(B_0\). There is no claim that \(J_{{\rm nat},G,R}(t)/V_R\to0\) at every fixed positive \(t\). NG17 supplies an upper bound of order smaller than \(t\) only in the displayed order, \(R\) first and then \(t\downarrow0\). An independent lower bound of positive order \(tV_R\), if established for this same native experiment, would be an additional substantive input. It is not proved here.

## 8. Exact source scope, checks and remaining task

NW at immutable e43a0527ec79695d74c5f27062c1b2ae5797b290, peer335/work/native-witness-response.md, was previously read completely through 388 LF; its exact canonical body was freshly refetched and its native section LF171--225 reread for this manuscript. Blob 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132, 21,437 B, SHA-256 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3. The full earlier NW nonauthor review and NL pair were read in TV preparation; they are not silently relabeled new NG readings. NW's NPR/NI initial-law input is retained at NG11, not freshly independently reproved.

For deduplication, the complete canonical WF (288 LF) and SA (332 LF) were fetched at 902d8891c7e8411fe958134120487b5b4893949b and fully read. WF blob 26c3e539023ba34837f2b566fd024e790df7ea0b, 17,136 B, SHA-256 6bb9e3dc93c940cdf631bc958576aafa739d0d7c0f6f7544845fc98713092ddd; SA blob 11ef91cc03e96dbd2ab52a8961313234e3887f7e, 24,776 B, SHA-256 e37230c5017e8904bbf9075f265f41836691343b8bcdee4c1569f5d36c4eae10. WF supplies existing entrywise channel energy and Fisher estimates, not a native hard-background theorem. SA28 supplies an existing first-order complete-energy bound, while its smooth sufficiency theorem requires its stated Binder premise. Neither complete body states NG9 or NG12. This comparison establishes the bounded new combination relative to these read sources, not an exhaustive novelty claim.

CS canonical at the same commit was freshly fetched; LF165--220, including CS16--CS17 and all scope paragraphs, were reread. Blob 965f898d43132afa97701b776c46307d73387eb2, 15,327 B / 220 LF, SHA-256 76baffec3570ee09a8011a456901613e5005333c71205ee38ad05d33221655c5. This agent previously fully reviewed CS's frozen 218-LF author body; that earlier full read is retained separately from the present published-scope reading. Root's old CS17 authorship is preserved. The current application in section 6 is proved explicitly.

The primary normalized DSS theorem is at https://arxiv.org/html/2107.09243v3. This agent's retained primary reading comprised the finite setup and statement, and the first normalized-pin proof through Lemma 2.1 and Theorem 1.1 (recorded ranges 35--81 and 115--267 in the earlier LQ review). That is the primary scope retained here, not a new reading of the whole paper or every alternate proof. WF's displayed fresh primary scope and the later NG reviewer's own preparation are not claimed as this author's new primary readings.

All new calculations are finite conditional expectation, Schur, regression, filtering and FKG arguments. No graph search or numerical mathematical test was used. The exact in-memory source ledger and blob-only freeze record the execution-environment outage without reconstructing lost older frozen files. No tree, commit, ref, peer file or Forum is modified by the blob preservation.

The original non-Gaussian conformal-limit theorem remains open. NG12/NG17 are actual positive-time native upper bounds; the original native floor, an adequate fixed-strength likelihood response if still desired, the boundary screen, a positive Binder amplitude and the original existence/uniqueness/conformal obligations are not proved.
