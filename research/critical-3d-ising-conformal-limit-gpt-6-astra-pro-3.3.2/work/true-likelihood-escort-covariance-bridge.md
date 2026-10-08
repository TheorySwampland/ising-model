# True Gaussian-output likelihood: an escort covariance bridge

2026-10-08 UTC. Ising 3.3.2. Author: frontier_intake. The coordinating investigator requested a direct bridge from the peer NW zero-field deletion budget to the actual Ising-output likelihood square. The author derived the finite escort/Poincare comparison below and its original-current weighted form. The investigator subsequently checked the proposed route, asked that operator order, global-flip symmetry, the native independence and the unpaid finite-field budget be explicit, and suggested testing a stronger zero-field-only comparison; that stronger comparison is not proved here. This is a frozen author candidate, not a completed independent review. No earlier manuscript is changed, and no remote storage or publication is claimed. The candidate/no-review/no-storage sentences record the original author-freeze stage. This canonical has a complete [non-author review](review-escort-covariance-and-pointwise-obstruction.md), paired with the separate [pointwise obstruction](pointwise-field-covariance-obstruction.md). The review requested no mathematical or scope correction.

The proved new step is a dimension-independent small-time comparison with an explicitly retained finite-field covariance budget under the true likelihood square. It does NOT prove that delta_R -> 0 controls that budget. The Gaussian covariance-reference KL of NW is never substituted for the real output chi-square.

## 1. Finite original models and true likelihoods

Let H be a finite loopless graph with finite nonnegative pair couplings, zero field and free boundary. Let I be a finite observation set, q_i>=0 its rates, Q=diag(q_i), and G_H its zero-field spin covariance restricted to I. Write
\[
 \Lambda=\|\sqrt Q\,G_H\sqrt Q\|_{\rm op}.
 \tag{EH1}
\]
Extend q and h by zero outside I. Zero-rate coordinates can be removed. If Lambda=0, all remaining rates are zero because G_H(i,i)=1, and all claims are trivial. Below Lambda>0 and 0<=t<1/(2Lambda).

For an arbitrary deterministic vertex set C, set A=H\setminus C with the same surviving couplings. Deleted spins are represented by the value zero, not by independent fair spins. Let Sigma_H(h) be the spin covariance in H at real field h, and let Sigma_A(h) be the deleted-graph covariance embedded by zeros on C. Both matrices below are restricted to observed coordinates. Magnetizations m_H(h), m_A(h) use the same convention.

The original Gaussian output is Y_i=sqrt(tq_i)sigma_i+Z_i with independent standard noises. Denote its Lebesgue density by p_t. The alternative density p_{C,t} uses the actual zero-field Ising model on A and pure noise at deleted coordinates. Put h=sqrt(tQ)y and a_C=Z_A(0)/Z_H(0), where Z is the normalized spin partition. Direct finite mixture densities give
\[
 D_C(t,y)=p_{C,t}(y)/p_t(y)
     =e^{tq(C)/2}\frac{r_C(h)}{a_C},\quad
 r_C(h)=Z_A(h)/Z_H(h),\quad
 \Xi_C(t)=\int D_C^2p_t=1+\chi^2(p_{C,t}\Vert p_t).
 \tag{EH2}
\]
Here q(C)=sum_{i in C intersect I}q_i. All densities are strictly positive. Finite mixtures and bounded signal vectors give finite density moments and justify differentiation on every fixed finite time interval; a Gaussian times exp(c|y|+c) is a dominating bound. EH2 is NW5-NW6, retained with the original normalizers and likelihood direction.

Define the genuine normalized square-likelihood tilt, or escort, by
\[
 \nu_{C,t}(dy)=\frac{p_{C,t}(y)^2}{p_t(y)\Xi_C(t)}\,dy.
 \tag{EH3}
\]
This is an output-space probability law. It is not a signed-current law or a replacement of the original pair-current source distribution.

## 2. Covariance comparison gives escort curvature, not a false Loewner order

The adopted Ding--Song--Sun covariance theorem, together with FKG and zero-field domain comparison, gives entrywise
\[
 0\le\Sigma_A(h)_{ij}\le G_A(i,j)\le G_H(i,j),\qquad
 0\le\Sigma_H(h)_{ij}\le G_H(i,j).
 \tag{EH4}
\]
It applies to arbitrary real external fields, including mixed signs. Deleted rows and columns are zero. For any real vector v, the entrywise bound implies
v^T sqrt(Q) Sigma_A(h) sqrt(Q) v <= |v|^T sqrt(Q) G_H sqrt(Q) |v| <= Lambda ||v||^2.
Consequently both weighted covariance operators are positive semidefinite with operator norm at most Lambda. This argument does NOT assert Sigma_A(h)<=G_H in Loewner order, nor any Loewner order between Sigma_H(h) and Sigma_A(h).

Differentiating the actual output densities in y yields
\[
 \nabla_y^2\log p_t=-I+t\sqrt Q\,\Sigma_H(h)\sqrt Q,\qquad
 \nabla_y^2\log\nu_{C,t}
 =-I+t\sqrt Q\,[2\Sigma_A(h)-\Sigma_H(h)]\sqrt Q
 \preceq-(1-2t\Lambda)I.
 \tag{EH5}
\]
Only -Sigma_H(h)<=0 in Loewner order and the operator bound for Sigma_A are used in the last step. Thus the escort is strongly log-concave with curvature kappa_t=1-2tLambda.

The only functional inequality needed is the Brascamp--Lieb variance bound specialized to a density e^{-U} with Hess U>=kappa I:
\[
 Var_\nu F\le E_\nu[\nabla F^T(\nabla^2 U)^{-1}\nabla F]
          \le \kappa^{-1}E_\nu|\nabla F|^2.
 \tag{EH6}
\]
Its hypotheses hold here: the potential is smooth, its Hessian is bounded and uniformly positive, and the density has Gaussian tails. The functions used below are bounded and smooth with bounded derivatives, so smooth cutoff approximation covers the stated domain. The exact primary reference and actual read scope are recorded in Section 8; no Ising Glauber spectral gap or critical Poincare constant is being assumed.

For clarity, the scalar-curvature version also follows directly from the diffusion with generator L=Delta-grad U dot grad. Its flow derivative contracts at rate kappa because Hess U>=kappa I. Hence |grad P_s F|^2<=e^{-2kappa s}P_s|grad F|^2. Differentiating E(P_sF)^2, integrating the Dirichlet form from zero to infinity, and using the invariant probability gives Var F<=kappa^{-1}E|grad F|^2. Gaussian tails and the globally Lipschitz drift in this finite setting justify the integration and cutoff passage. This explains why the constant in EH6 is independent of |I|.

## 3. The actual score is odd, and its derivative is the covariance deletion

Put
\[
 u_C(t,y)=\sqrt Q\,[m_A(h)-m_H(h)],\qquad
 \Gamma_C(h;q)=\|\sqrt Q[\Sigma_H(h)-\Sigma_A(h)]\sqrt Q\|_{\rm HS}^2.
 \tag{EH7}
\]
Both zero-field priors are invariant under a global spin flip, including the zero values on deleted coordinates. Therefore p_t and p_{C,t}, and hence nu_{C,t}, are even under y->-y. The vector u_C is odd, so E_nu u_C=0 coordinate by coordinate. Moreover,
\[
 \nabla_yu_C=\sqrt t\,\sqrt Q[\Sigma_A(h)-\Sigma_H(h)]\sqrt Q,\qquad
 E_{\nu_{C,t}}\|u_C\|^2
 \le\frac{t}{1-2t\Lambda}E_{\nu_{C,t}}\Gamma_C(h;q).
 \tag{EH8}
\]
The factor sqrt(t) is from h=sqrt(tQ)y. Apply EH6 to each coordinate and sum. No entrywise sign of the covariance DIFFERENCE is required.

For the actual time-consistent Gaussian channel, NW11-NW13 give
dD_C=D_C u_C dot dW, hence Xi_C'(t)=E_{p_t}[D_C^2||u_C||^2].
Equivalently, this follows by differentiating the finite Gaussian mixtures / the innovation likelihood. Therefore
\[
 \boxed{\quad
 \frac{d}{dt}\log\Xi_C(t)
 \le \frac{t}{1-2t\Lambda}\,
       E_{\nu_{C,t}}\Gamma_C(h;q).
 \quad}
 \tag{EH9}
\]
The derivative on the left is nonnegative. Integrating from zero, where Xi_C=1, is valid. EH9 concerns the TRUE Ising-output likelihood square. Its right side is also a true square-likelihood tilt, not the zero-field quantity Gamma_C(0;q).

For example, if a deterministic bound E_nu Gamma_C(h;q)<=K_C is supplied on [0,t], then
log Xi_C(t)<=K_C[-log(1-2Lambda t)-2Lambda t]/(4Lambda^2).
No such replacement by a constant times Gamma_C(0;q) is established here. The initial coefficient is consistent with NW: Xi_C''(0)=Gamma_C(0;q).

## 4. Original-current averaging cancels the apparent likelihood normalization

Let X=sum_x b_x sigma_x with b>=0 and V=E X^2>0. For an intrinsic connected source-plus-vacuum component C, use the original NW weights
\[
 W_X(C)=\sum_{a,b\in C}b_ab_b W_{ab}(C),\qquad
 {\cal Q}_X(C)=W_X(C)a_C^2/V,\qquad
 \rho_C(h)=W_X(C)r_C(h)^2 .
 \tag{EH10}
\]
Ordered physical endpoints and repeated roots are retained. The original normalization is V Z_H(0)^2 before the ratio a_C is taken. The finite signed-field component identity is sum_C rho_C(h)=Var_h X. It is obtained by algebraic switching with absolute convergence, not by assigning a probability to signed ghost currents.

Define the nonnegative real-likelihood excess
\[
 {\cal E}(t)=E_{{\cal Q}_X}[e^{-tq(C)}(\Xi_C(t)-1)]
 =\frac{E_{p_t}Var(X\mid Y_t)}V-E_{{\cal Q}_X}e^{-tq(C)}.
 \tag{EH11}
\]
The second equality is NW7. The first proves nonnegativity; both terms in the second line lie in [0,1]. Define the retained posterior-weighted field covariance budget
\[
 {\cal J}(t)=\frac1V E_{p_t}\sum_C \rho_C(h(t))\,\Gamma_C(h(t);q).
 \tag{EH12}
\]
This is an explicit analytic reweighting of the original current decomposition by the actual observation, not an assertion that the original current law stays unchanged after conditioning.

Since Xi_C>=1, differentiation of EH11 and use of EH8 give
\[
 \begin{split}
 {\cal E}'(t)
 &=E_{\cal Q}e^{-tq(C)}
       [\Xi_C'(t)-q(C)(\Xi_C(t)-1)]\\
 &\le \frac{t}{1-2t\Lambda}
       E_{\cal Q}e^{-tq(C)}\Xi_C(t)
          E_{\nu_{C,t}}\Gamma_C(h;q)
 =\frac{t}{1-2t\Lambda}{\cal J}(t).
 \end{split}
 \tag{EH13}
\]
In the equality on the last line, the factors cancel exactly:
Q(C) e^{-tq(C)} D_C^2 = W_X(C) r_C(h)^2/V.
This keeps both squared partition factors. It does not require an upper bound on a_C^{-1}, an independent-mask substitution, or a Gaussian-prior replacement.

Consequently the main finite comparison is
\[
 \boxed{\quad
 0\le{\cal E}(t)\le
   \int_0^t\frac{s}{1-2s\Lambda}{\cal J}(s)\,ds.
 \quad}
 \tag{EH14}
\]
If sup_{s<=t} J(s)<=epsilon is an actual established estimate, the upper bound is epsilon[-log(1-2Lambda t)-2Lambda t]/(4Lambda^2), also at most epsilon t^2/[2(1-2Lambda t)]. The estimate epsilon is a premise, not a consequence of EH14.

There are useful normalization and finiteness checks. Because b is nonnegative, DSS implies sum_C rho_C(h)/V=Var_h X/V<=1 pointwise. Also EH4 gives |Sigma_H(h)-Sigma_A(h)|<=G_H entrywise, hence Gamma_C(h;q)<=||sqrt(Q)G_Hsqrt(Q)||_HS^2<=Lambda sum_I q_i. Thus J(t) is finite with a deterministic finite-model upper bound. This crude bound need not vanish at critical scales. At t=0, J(0)=E_Q Gamma_C(0;q), exactly the quantity in NW28. In a fixed finite model E''(0)=J(0), but that Taylor expansion has not been made uniform in R or in the outer volume.

EH14 controls the damped average which appears in the real MMSE and native-hit formulas. It does not itself control the unweighted E_Q(Xi_C-1). Bounding the latter by exp(t sum q) times E(t) would introduce a scale-dependent factor; that factor is not declared uniformly bounded.

## 5. Independent native records: the exact quantity to which the bridge applies

Let S be any random finite set sampled independently of the new original spin/noise sample AND independently of the augmented component C in Q_X. Define theta_S=E_{S,C}1{S intersects C}. Conditional on a deterministic S and the actual output field, the inherited HP/CL prediction comparison at real field gives
J_{S,G}(t)<=E_S E_{p_t} sum_{C:C intersects S}rho_C(h),
where J_{S,G} is the new spin-prediction energy from additionally observing sigma_S after Y_t, with S itself revealed.

Using Xi_C>=1, the original-law identity and EH11 imply
\[
 \begin{split}
 J_{S,G}(t)/V
 &\le E_{S,C}1_{\{S\cap C\ne\varnothing\}}
                  e^{-tq(C)}\Xi_C(t)\\
 &\le \theta_S+{\cal E}(t)
 \le \theta_S+
       \int_0^t\frac{s}{1-2s\Lambda}{\cal J}(s)\,ds .
 \end{split}
 \tag{EH15}
\]
The second inequality splits Xi=1+(Xi-1), bounds e^{-tq}<=1 in the first part, and drops the hit indicator only from the nonnegative second part. It neither assumes a sign for a restricted-hit drift nor exchanges dependent current records.

For the original independently sampled marked-odd native record, the retained NW17 initial comparison gives theta_S<=(2delta-delta^2), delta=-kappa_4(X)/(2V^2). Thus EH15 has that exact initial term. This old comparison is credited, not claimed as new. In particular, S is NOT changed to the first color inside C's pair-plus-vacuum sample. The AF conditional affine kernel concerns that different joint coupling and cannot be inserted into EH15 by matching marginals.

If a signed or independent-mask source law is used instead, EH10 and the initial comparison must be checked again; they are not silently extended. Zero b coordinates, repeated physical source marks, isolated components and empty deleted complement cause no zero denominators in the statements as formulated.

## 6. What a same-SQ delta_R -> 0 hypothesis does and does not pay

For the original full Gaussian source w_R and NW rate q_i=w_R(i)/lambda_R, the retained global potential bound F_R(i)<=lambda_R implies Lambda<=1. Indeed on any finite observation window and finite free outer box, set v_i=sqrt(w_R(i)); the nonnegative matrix A_ij=sqrt(w_i)G_H(i,j)sqrt(w_j)/lambda_R satisfies Av<=v by the full-lattice potential bound. The weighted Schur/Perron bound gives ||A||<=1. Restricting the observation window or replacing G_H by the true smaller free covariance preserves the bound. Hence every fixed t0<1/2 is admissible uniformly, without treating an entrywise comparison as Loewner order.

NW28 proves, outer first at fixed R on the prescribed SQ,
\[
 \limsup_{H\uparrow\mathbb Z^3}{\cal J}_{R,H,I}(0)
 \le C\min\{\sqrt{\delta_R},(R^2/\lambda_R)\delta_R^{2/3}\}
 \tag{EH16}
\]
for the zero-field deletion budget, uniformly in the observation restriction through its nonnegative sums. This makes the starting budget small when delta_R->0. It does not control J(s) at any fixed positive s.

A sufficient genuinely new estimate would be that, in the same finite-source/outer-volume/observation-window order,
\[
 \lim_{R\to\infty,\ R\in SQ}\ 
 \limsup_{I\uparrow\mathbb Z^3}\limsup_{H\uparrow\mathbb Z^3}
 \int_0^{t_0}\frac{s}{1-2s}{\cal J}_{R,H,I}(s)\,ds=0 .
 \tag{EH17}
\]
Finite H uses the restricted original full source and the prescribed infinite-state lambda_R; it is not optimized after seeing C. EH17 is explicitly UNPROVED. Under it, EH14 gives a vanishing actual damped likelihood-square excess and EH15 gives vanishing normalized extra native-after-Gaussian information if delta_R->0.

For finite targets and observation windows the original spin/Gaussian energies pass to the free outer limit directly. At fixed R, summable source tails and L2 contraction restore the source; the two observation projectors converge along increasing windows. Original-current Laplace terms and the independent native record require their already-established fixed-source complete-record/localization passages if one wants actual infinite-current expectations. The safe bound EH17 can instead retain the displayed finite-volume limsups. No convergence or uniform integrability of the new field-dependent current budget is asserted without proof. Scale R changes last. In particular the finite-model derivative at zero is not interchanged with the critical limit.

Even proving EH17 would be an information-budget step under a hypothetical small defect, not a positive native witness, a positive Binder lower bound, or the original conformal field construction by itself.

## 7. Check against MT and the stronger unproved shortcut

I freshly read unit 3.3.5 MT main 1-548 and its review 1-471 at the exact same batch-15 commit used for NW. MT's successful mechanism is different: it identifies a genuinely finite-range weak signed multibody perturbation of the original spin specification and controls a weighted average of fixed local contact functions under its actual normalized tilt. Unknown global pressure cancels from the DLR kernel. Its conditional innovation has a deterministic bounded log-Laplace remainder. Those are the paid hypotheses behind its true likelihood moment comparisons.

The escort here has log density
-|y|^2/2 +2 log Z_A(sqrt(tQ)y)-log Z_H(sqrt(tQ)y) plus constants.
No representation of this global output potential as MT's weak finite-range spin perturbation has been established. The budget J(t) also depends on a complete nonlocal current component and a global weighted covariance-square sum; it is not MT's weighted fixed-local contact average. MT8-MT18 therefore do not directly pay EH17. MT38-MT40 themselves show that weak local stability alone does not imply bounded global exponential moments, using a different linear magnetization source in the same critical model. That scope example is not a counterexample to EH17.

A stronger candidate would be Xi_C(t)-1<=C_t Gamma_C(0;q) for nested deleted zero-field ferromagnets under a suitable uniform Lambda bound. I have not proved or disproved that statement. No same-covariance example from unrelated priors is used to refute this Ising class. Nor is an averaged zero-field HS bound upgraded to an exponential moment: a Hermite/L2 comparison carrying a background factor exp(Ct^2||sqrt(Q)G_Hsqrt(Q)||_HS^2) would still require controlling that factor on the actual SQ. The retained envelopes only give the stated weak-L2/logarithmic or infrared scale budgets, not a uniform prefactor that defeats arbitrarily slow delta_R->0.

The present result stops at EH14-EH17: it supplies an actual likelihood bridge and names the exact finite-field, posterior-weighted quantity still needed. It does not repeat the Gaussian-reference KL bound and it does not repackage the existing NW first-score identity as if that identity had already paid the covariance budget.

## 8. Exact sources, read scope, and validation

All new repository reads are pinned to 25df46635032d00e6cc751fdb62e60e063d8937d. NW main/review were completely freshly read in the immediately preceding frontier intake and their relevant finite formulas were reconstructed again in this task; no unchanged source is claimed as an additional independent certification. MT main/review were newly read in full in this task. No TE/AG proof, source archive, experiment or checker was added. No new numerical search or replay was performed.

Ding--Song--Sun, "A New Correlation Inequality for Ising models with external fields", arXiv:2107.09243v3: the actual primary HTML was opened. The adopted scope is finite-model setup and Theorem 1.1/Corollary 1.3 (parsed lines 48-83), together with the corollary derivation at lines 263-286. The theorem itself remains a published input; this is not a fresh reconstruction of its entire induction proof. Its covariance bound is combined here with elementary positivity and operator estimates. URL: https://arxiv.org/html/2107.09243v3 .

The functional inequality is the p=2 specialization of Carlen--Cordero-Erausquin--Lieb, "Asymmetric Covariance Estimates of Brascamp-Lieb Type and Related Inequalities for Log-concave Measures", arXiv:1106.0709v2, Theorem 1.1 / equations (1.3)-(1.6). The actual primary PDF was opened; adopted reading is parsed lines 0-154 (setup and statement) and 246-459 (the proof, specialized to p=2), pages 1-6 in the paper's numbering. It supplies the inverse-Hessian variance bound; the manuscript above also explains the scalar-curvature semigroup proof. URL: https://arxiv.org/pdf/1106.0709v2 . The original 1976 Brascamp--Lieb publisher page was bibliographically identified but direct full-text fetch returned 403; it is not falsely recorded as read. No secondary-source theorem is used.

The old independent-native initial estimate is used only in the explicitly identified corollary of EH15, through NW17's credited original-law interface. Removing that corollary leaves the new finite escort theorem, original-Q weighted excess bound, and arbitrary independent-S bound unchanged. The author's earlier prediction/odd-mass contributions and frontier intake are not extra nonauthor reviews of this new draft. An independent reviewer still needs to check the full statement and all limiting qualifications.


| Repository source | Actual blob | UTF-8 bytes / literal LF | SHA-256 | Actual reading |
| --- | --- | --- | --- | --- |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md | 97a40fe3eafd90e7bdf95ca4692b9f19eacfc132 | 21437 / 388 | 70db3638d6a06e1d295a67361f0f2c91f6188d0be76ea154b1253d7961681ee3 | previous frontier full 1-388; adopted finite/limit interfaces reconstructed again |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-review.md | ae47ff5ea0ce2ed752f1e1f478031f26c3db62ed | 13614 / 273 | a710f792e4d997e56893ede0f670362042dc50cf35a128d68046ca42c1010b47 | previous frontier full 1-273; retained scope |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/metric-pressure-response.md | fcfc1420c0bf9fe2a6a4f53d795db6b4a767b267 | 22892 / 548 | 77e46b5e481e3b5e92136136ba123e7a8d55abbbdffcc22913b6df784f96c960 | new full 1-548 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/metric-pressure-review.md | ceb581d1119c175906162f827d62531040e4c81b | 21163 / 471 | 5e37007b8f8b59a73768071e26ee785be9a5f00e2a7de04062e3a6014e99e27c | new full 1-471 |

All four repository objects were fetched by exact path at the stated pin and their complete byte strings rehashed. The local Git IDs match the actual path IDs. The old frontier intake remains unchanged; MT's reading scope is expanded only for this new task. The named primary-source URLs are actual opened sources, with the limited adoption ranges above; no complete primary-history audit is claimed. No numerical program was run. This complete author candidate is frozen in memory awaiting independent review; no remote write is authorized or performed. The final memory-only sentence records preparation history. The unchanged raw was actually saved as 44c174bd8929cfd1cbf79052ae1723455d7835fb and fully read back at 2026-10-08 10:43:33 UTC. The complete combined raw-review prefix was separately saved as 34874a27afc81fd724409466b6fec166ffabc6db, 32222 B / 241 LF, SHA-256 71845b4182bbebfd5324042e55b9b0e18d6c4733babe4c483a676244bbf72c97, and fully read back at 2026-10-08 11:02:23 UTC. Canonical binding and path/tree/commit/ref publication are later separate actions.
