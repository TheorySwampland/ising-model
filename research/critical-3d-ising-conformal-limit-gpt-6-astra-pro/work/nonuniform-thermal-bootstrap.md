# A local thermal bootstrap without transitivity

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. The strengthened upper model is controlled; disputed raw domination and the lower-model weakening proof cannot be smuggled back into the signed result. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`SIGNED_WINDOWS`).

Research date: 2026-10-04. The preceding logarithmic strengthening window uses exact equal-row identities on transitive graphs. The argument here replaces them by a first-crossing estimate on the actual local covariance operator. It works on arbitrary finite free graphs, with a positive source on the changed endpoints and an original square-row bound. Its asymptotic window grows like log log(1/D4), rather than the earlier log(1/D4). The square-row hypothesis is stronger than a bubble operator bound alone. No positive critical defect or thermal-response lower bound is proved.

## 1. Finite data and attributed inputs

Let the law be the finite zero-field pair-ferromagnetic Ising law on a simple graph, with finite couplings K_e>=0. Choose nonnegative numbers b_e on some existing edges, not all zero. Let D contain their endpoints, n=|D|, and let J be the symmetric zero-diagonal matrix on D with J_ij=b_{ij}. Put d=max_i sum_j J_ij>0. Vertices and couplings outside D remain in the model. Neither the full graph nor its changed part needs any transitivity, regularity or geometric symmetry.

Fix chi>0 and one nonnegative source w of finite support, normalized ONCE so that M=sum w_i sigma_i has E_0 M^2=1. The source can extend outside D. Assume

\[
 \omega:=\min_{i\in D}\sqrt{n\chi}\,w_i>0,
 \qquad K_e\ge a b_e\quad(b_e>0)
 \tag{1}
\]

for some a>0. The source-coefficient floor in (1) is not a lower bound on F_i=E(M sigma_i). Strengthen the specified bonds by

\[
 K_e(t)=K_e+t b_e/\chi,\quad t\ge0.
 \tag{2}
\]

All normalizations, source coefficients and the vertex set stay fixed. Write Gamma_t=(G_t(i,j))_(i,j in D), F_t(i)=E_t(M sigma_i),

\[
 v(t)=E_tM^2,\quad D(t)=3v(t)^2-E_tM^4,\quad D_0=D(0),\quad m=\chi^2/n,
\]
\[
 r(t)=\|\Gamma_t\|_{op}/\chi,\quad
 q_i(t)={n\over\chi^2}\sum_{j\in D}G_t(i,j)^2,\quad q(t)=\max_iq_i(t),
\]
\[
 u_i(t)=\sqrt{n/\chi}\,F_t(i),\quad u(t)=\max_i u_i(t).
 \tag{3}
\]

Choose original certificates Q>=q(0), rho_0>=r(0), and u_0>=u(0). In particular r(0)<=sqrt(q(0)), by the Frobenius bound, so rho_0=sqrt(Q) is always allowed. The actual overlap norm B(t)=||Gamma_t circ Gamma_t|| satisfies B(t)<=m q(t); this is a row-sum upper bound, not an identification of B with a row sum. Unit diagonals imply m>=1/Q.

The inputs are finite GKS, the fourth/sixth Ursell signs, and the previously proved finite sparse-bond inequality. The signs are the k=2,3 cases of Shlosman's theorem recorded in Camia--Jiang--Newman (CJN), arXiv:2207.12247v2, equation (6); their Theorem 1 (7) gives raw fourth-defect monotonicity for the signed sandwiches. Repeated labels are permitted. These are attributed published theorems, not certified here by finite tests. The sparse theorem and its proof are in `sparse-bond-response.md`; its dilution strategy is attributed there to Liu--Panis--Slade, arXiv:2405.17353v2, Appendix B. The square-response consequence, rechecked in this batch, is

\[
 \sum_e a_e Q_e^2\le2D+8kBV\sqrt D,
 \quad Q_e=\operatorname{Cov}(M^2,\sigma_i\sigma_j),\quad
 k=\max_i\sum_{e\ni i}a_e,
 \tag{4}
\]

whenever 0<=a_e<=K_e at the model in question. It follows from A=sum F_i^4<=BV^2, the endpoint-safe sparse inversion, and Q_e^2<=2max(F_i^2,F_j^2)Q_e; see `thermal-response-metric.md`. No new general correlation sign is claimed.

## 2. Four local differential bounds

All formulas below hold at the actual model (2), for every finite t, before imposing a comparison barrier:

\[
 \boxed{q_i'(t)\le2d\,r(t)q_i(t),\qquad
       0\le u_i'(t)\le d\sqrt{q_i(t)r(t)v(t)},}
 \tag{5}
\]

\[
 \boxed{D'(t)\le {4d\over\omega}\,u(t)D(t),}
 \tag{6}
\]

\[
 \boxed{0\le v'(t)\le
       \sqrt{{dD(t)\over a m}}+2d\sqrt{q(t)v(t)}D(t)^{1/4}.}
 \tag{7}
\]

Here a and d need not coincide with a physical inverse temperature or space dimension.

**Proof of (5).** The exact fourth-cumulant identity gives 0<=Gamma'_t<=Gamma_t J Gamma_t/chi ENTRYWISE. For the i-th row g_i, multiplication by its nonnegative entries and summation yield

\[
 q_i'\le {2n\over\chi^3}g_iJ\Gamma_tg_i^T
 \le2d\,r(t)q_i.
\]

The last bound uses operator norms ||J||<=d and ||Gamma_t||=chi r(t), not commutation or a Loewner inequality for Gamma'_t. Independently, covariance Cauchy--Schwarz gives F_D F_D^T<=v Gamma_t in Loewner order, hence ||F_D||_2^2<=v chi r. The indexed fourth sign implies 0<=F'_D<=Gamma_t J F_D/chi entrywise. Cauchy--Schwarz on row i then proves the second bound in (5), including sources outside D. QED.

**Proof of (6).** Write U=-kappa_4, entrywise nonnegative. Differentiate the fourth cumulant with the source held fixed. The exact identity is

\[
 D'=4U[J F_D/\chi,w,w,w]
       -\chi^{-1}\sum_{e=ij}b_e\kappa_6(M,M,M,M,\sigma_i,\sigma_j).
 \tag{8}
\]

The first source in U is padded by zero outside D. The sixth term is nonnegative before its minus sign. On D, (JF_D/chi)_i<=d u(t)/sqrt(n chi)<=d u(t)w_i/omega. Positive contraction proves (6). Unlike the transitive closure, no equality of JF_D/chi with a scalar multiple of w is assumed. QED.

**Proof of (7).** Use a_e=a b_e in (4), which remains admissible throughout strengthening. Then k=ad, sum b_e<=nd/2, and

\[
 (v')^2=\chi^{-2}(\sum_e b_eQ_e)^2
 \le {dD\over a m}+4d^2{B\over m}v\sqrt D.
\]

Apply B<=m q and sqrt(x+y)<=sqrt x+sqrt y. This retains the endpoint-safe sparse bound, with no division by an endpoint potential. QED.

## 3. Scalar source loss controls the full local covariance increment

A further estimate closes the operator barrier. Set z(t)=d int_0^t q(s) ds. Then

\[
 \boxed{0\le G_t(i,j)-G_0(i,j)\le {\chi\over n}z(t),}
 \tag{9}
\]

\[
 \boxed{\left\|{\Gamma_t-\Gamma_0\over\chi}\right\|_{op}
 \le \left\|{\Gamma_t-\Gamma_0\over\chi}\right\|_F
 \le {\sqrt{z(t)[v(t)-1]}\over\omega}.}
 \tag{10}
\]

**Proof.** The row form of the same Riccati comparison gives

\[
 {n\over\chi}G_t'(i,j)
 \le {n\over\chi^2}\,g_iJg_j^T
 \le d\sqrt{q_iq_j}\le dq(t).
\]

Integrate to get (9). Let Delta_ij=G_t(i,j)-G_0(i,j)>=0. The source is nonnegative on the WHOLE graph, so changes involving its sites outside D are also nonnegative. Its coefficient floor on D implies

\[
 \sum_{i,j\in D}\Delta_{ij}
 \le {n\chi\over\omega^2}[v(t)-1].
\]

Multiplying this by max Delta_ij<=chi z/n bounds sum Delta_ij^2, proving (10). The matrix Gamma_t-Gamma_0 is generally indefinite; its entrywise positivity, rather than positive semidefiniteness, is what is used. Its diagonal is exactly zero and has not been replaced by the diagonal of a Gaussian majorant. QED.

This estimate is useful precisely because it transfers a small total positive-source response into a bound on all covariance modes in D. The prefactor z is controlled by local row energies, rather than by the total size of the outer graph.

## 4. An entirely original-data first-crossing certificate

Put R=rho_0+1, kappa=dR, c=sqrt(2Q/R), and define

\[
 \overline q(t)=Qe^{2\kappa t},\qquad
 \overline z(t)={Q\over2R}(e^{2\kappa t}-1),\qquad
 \overline u(t)=u_0+c(e^{\kappa t}-1),
\]
\[
 \overline D(t)=D_0\exp\left\{{4d\over\omega}
 \left[u_0t+{c\over\kappa}(e^{\kappa t}-1-\kappa t)\right]\right\},
 \tag{11}
\]

\[
 \mathcal L(t)=t\sqrt{{d\over a m}}\,\overline D(t)^{1/2}
 +{2\sqrt{2Q}\over R}(e^{\kappa t}-1)\overline D(t)^{1/4}.
 \tag{12}
\]

**Theorem 1.** If

\[
 \boxed{\mathcal L(T)<1,\qquad
 \overline z(T)\mathcal L(T)<\omega^2,}
 \tag{13}
\]

then, for every 0<=t<=T,

\[
 \boxed{1\le v(t)\le1+\mathcal L(t)<2,\quad
 r(t)\le\rho_0+\sqrt{\overline z(t)\mathcal L(t)}/\omega<R,}
\]
\[
 q(t)\le\overline q(t),\quad u(t)\le\overline u(t),\quad
 D(t)\le\overline D(t),\quad B(t)\le m\overline q(t).
 \tag{14}
\]

**Proof.** Before the first time v reaches 2 or r reaches R, (5) bounds each q_i by Q exp(2 kappa t). Its potential inequality then integrates to u_i(t)<=u_0+c(exp(kappa t)-1). Equation (6) integrates to (11). Since Dbar is increasing, integrating (7) with v<=2 gives (12), with the exponential term integrated explicitly. Equations (9)--(10) give the remaining operator bound. At a first crossing by T, one of these inequalities would contradict (13). Continuity therefore excludes both crossings. The case of a zero changed-edge profile has exactly zero response and is treated separately. QED.

This finite certificate uses no uncomputed intermediate covariance. Large t may or may not satisfy it for a given model. The comparison is allowed past the radius of a single original-model resolvent if (13) holds; it does not identify any comparison radius with a phase transition.

## 5. A growing double-logarithmic two-sided window

Consider a sequence with n_N->infinity and normalized original variance one. Suppose the parameters above admit UNIFORM bounds

\[
 a_N\ge a_*>0,\quad\omega_N\ge\omega_*>0,\quad
 d_N\le d_*,\quad q_N(0)\le Q_*,\quad u_N(0)\le U_*,
 \qquad D_{0,N}\longrightarrow0.
 \tag{15}
\]

Set R_*=1+sqrt(Q_*), kappa_*=d_*R_*. For every fixed 0<gamma<1 define, for sufficiently large N,

\[
 \boxed{T_N={\gamma\over\kappa_*}\log\log(1/D_{0,N}).}
 \tag{16}
\]

**Theorem 2.** For any fixed 0<eta<1/8, constants depending only on the stated uniform budgets, gamma and eta give, uniformly for 0<=t<=T_N,

\[
 \boxed{D_N(t)\le C_\eta D_{0,N}^{1-\eta},\qquad
 0\le v_N(t)-1\le C_\eta D_{0,N}^{1/4-\eta},}
\]
\[
 \boxed{\left\|{\Gamma_{N,t}-\Gamma_{N,0}\over\chi_N}\right\|_{op}
 \le C_\eta D_{0,N}^{1/8-\eta},\qquad
 q_N(t)\le Q_*[\log(1/D_{0,N})]^{2\gamma}.}
 \tag{17}
\]

In particular T_N tends to infinity. No optimality of this scale or these powers is asserted.

**Proof.** Write L_N=log(1/D0_N). Use rho_0=sqrt(Q_*), Q=Q_* and u_0=U_* in Theorem 1. Unit diagonals give m_N>=1/Q_*. Throughout t<=T_N, exp(d_N R_* t)<=L_N^gamma. Hence

\[
 \log(\overline D(t)/D_0)\le C[\log L_N+L_N^\gamma]=o(L_N),
\]

uniformly. Also Lcal(t)<=C log L_N Dbar^(1/2)+C L_N^gamma Dbar^(1/4), while zbar(t)<=C L_N^(2gamma). Both conditions (13) follow for large N. Fixed powers of L_N and the subexponential factor exp(C L_N^gamma) can each be absorbed into arbitrarily small positive powers of D0_N^(-1). Choosing those margins before combining the bounds gives (17). This is an asymptotic argument after establishing the exact finite certificate; no logarithmic factor is discarded in a finite inequality. QED.

For ANY deterministic signed profile u_e with |u_e|<=T_N b_e/chi_N, sandwich K+u between K^+=K+T_N b/chi_N and K^-=K-T_N b/chi_N. The lower model is eventually ferromagnetic without an additional rate hypothesis. Indeed U(i,i,i,i)=2 and entrywise positivity imply

\[
 D_0\ge2\sum_iw_i^4\ge {2\omega_*^4\over n\chi^2},\qquad
 n\le Q_*\chi^2.
\]

Thus chi_N->infinity and T_N=O(log log chi_N), so T_N/chi_N->0. The comparison assumption K_e>=a_*b_e keeps the lower model admissible. Using the previous complete-weakening theorem with amplitudes a b_e yields

\[
 0\le1-v_-\le T_N\left[2\sqrt{{dD_0\over a m}}+2d\sqrt{Q_*}D_0^{1/4}\right].
 \tag{18}
\]

Consequently all sign patterns have |V(K+u)-1|<=C_eta D0^(1/4-eta) and D4(K+u)<=C_eta D0^(1-eta), by GKS and CJN. The normalized defect is bounded by the latter divided by (1-C_eta D0^(1/4-eta))^2. This is NOT normalized-defect monotonicity.

## 6. Law comparison and its limits

Let L_N^tot=(v_+-1)+(1-v_-). The source-adapted FK coupling from `thermal-curvature-kernel.md` has exact positive-source squared cost equal to the variance drop, and an ENTRYWISE nonnegative spin-error covariance. Apply it between K^+ and K, and between K^+ and K+u, and glue over the common upper spin marginal. For every fixed finite family |h_i^j|<=c_jw_i, one coupling then gives

\[
 E\sum_j|M_{h^j}(K+u)-M_{h^j}(K)|^2
 \le4L_N^{tot}\sum_jc_j^2.
 \tag{19}
\]

For clarity, in the monotone coupling a large FK cluster inherits a lower child cluster's fair spin with probability equal to that child's fraction of the nonnegative source mass. The upper source's conditional mean is the lower source. For two vertices in children A,B of a common upper cluster, the conditional error covariance is 1+1_(A=B)-alpha_A-alpha_B>=0. This proves domination for signed tests without assuming a vector martingale or a PSD covariance difference. A zero-source upper cluster uses a fresh independent fair color. Gluing preserves both complete spin marginals, and the squared triangle inequality supplies the factor four.

Fixed mixed moments pass using (19), Holder and finite Ising pairing bounds, when the original source variances are bounded in the unnormalized convention. With a fixed smooth spatial cutoff inside the source platform, a Fourier sum also gives convergence of the cell-smoothed field difference in mean-square local H^(-s) for s>3/2. Each Fourier test is dominated by a constant multiple of the same source; summability requires precisely this coarse Sobolev range. This does not assert a single random supremum over all probes/profiles, microscopic total-variation convergence, sharper local regularity or singular boundary traces.

The upper comparison is genuinely nonuniform and not a periodic extension of the original model. Still, its log log window is shorter than the log window already proved under transitivity. It requires an original UNIFORM SQUARE-ROW estimate. That estimate implies the spin row bound max_i sum_j G_ij<=chi sqrt(Q_*) and the bubble bound B<=mQ_*; it is not implied by the bubble norm alone. On a star with L^4 leaves and tanh K=1/L, G circ G has norm at most 3, but its central row sum is 1+L^2. The two-dimensional symmetric Perron quotient is [[1,1],[1,2-L^(-4)]], bounded by 3I. This guard concerns a matrix implication, not a critical lattice or a bounded-degree counterexample. The source-coefficient platform is also essential to (10): keep an isolated source spin sigma_0 and change an independent edge {1,2}. Its local covariance changes while the source variance is exactly unchanged. The finite checker retains this guard; no zero platform is divided out.

## 7. Evidence and missing input

The standalone checker computes finite spin laws on nontransitive paths, weighted stars, free rectangles, a punctured cubic cell and local subgraphs with source sites outside the changed region. It independently computes sixth cumulants by even partitions and derivatives by their Gibbs scores. It checks row smoothing, source Schur bounds, raw tensor contraction, sparse response closures, finite first-crossing bounds, actual signed perturbations and the original-normalized matrix increment bound. All changed couplings are represented by rational tanh endpoints, including weighted integer profiles. Positive elapsed-time and analytic bounds use rigorous rational intervals. Acceptance uses LOWER enclosures of the claimed upper bounds. Abstract very small defects test the certificate past the old comparison radius but are explicitly not asserted to be Ising realizations.

The sparse-bond, complete-weakening and fourth-resolvent reference suites reproduce from unchanged bytes. General results depend on their full derivations and the published signs, not finite extrapolation. No independent-agent, proof-assistant or literature-wide novelty certification is claimed. Application to the specified free critical state is spelled out separately in `free-state-local-thermal-window.md`. Critical non-Gaussianity, pure-power normalization, full-limit uniqueness and special conformal covariance remain unproved.
