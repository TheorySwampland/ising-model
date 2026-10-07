# Annealed deletion covariance and a trace-normalized response operator

Ising 3.3.1. Research date: 2026-10-07. Read-only baseline: `e51eef63b1cb869c7d8d9c64b97d4762eaa749e9`. Original obligation investigated: O3. No original O1–O5 obligation is completed.

## Research decision

The preceding two batches show that arbitrary contact-minimizing couplings can discard a genuinely non-Gaussian deletion response, even after a local wire realization. This continuation parks further transport/topology extensions and returns to the actual source-weighted free-deletion response. The new conclusion is a matrix order after the correct current-cluster averaging, although that order fails for individual deleted sets. The order gives an all-root square-root response bound, a positive unit-trace operator, and bounded multiscale response scores. These statements keep the original graph, source weights and every surviving coupling. They do not establish a positive limiting response score for the critical cubic model.

The main input beyond the already inspected finite switching identities is Ding–Song–Sun (DSS), arXiv:2107.09243v3, Corollary 1.3: each individual connected spin covariance, as a scalar function of arbitrary signed external fields, is maximized at zero field. Its Hessian implication is reconstructed below. No finite-field Loewner covariance order is attributed to that entrywise theorem. The old field-curvature/pinning work already uses this Hessian mechanism; the contribution here is its source-current deletion interpretation and spectral consequences. No literature-wide priority or independent mathematical certification is claimed.

[Checker](../checks/check_annealed_deletion_response.py) | [Source record](../input/sources/annealed-deletion-response.json) | [Self-review](review-annealed-deletion-response.md)

## 1. Original source law and the deletion matrix

Let H have a finite vertex set Omega, free boundary, zero field, and finite nonnegative pair couplings. Write G_xy=E_H[sigma_x sigma_y], including G_xx=1. Fix a nonzero nonnegative source w and put

\[
 M=\sum_xw_x\sigma_x,\qquad V=E_HM^2>0,\qquad
 F_x=E_H[M\sigma_x]=(Gw)_x,\qquad
 \delta=\frac{3V^2-E_HM^4}{2V^2}.
 \tag{1}
\]

Draw an ordered source pair a,b with probability w_a w_b G_ab/V. Draw independently an ab-sourced current and a vacuum current on H, and retain the full positive-support component K of the marked a. Its law is Q_w. Repeated endpoints retain their mark when their parity sources cancel. The component contains both marks. This is the same augmented one-component experiment as before; the physical delta itself is the meeting probability of TWO sourced currents, not the independent intersection probability of two Q_w samples.

For a deterministic set S, let G^(S) be the covariance of the genuine free induced graph H minus S, extended by zero on deleted coordinates:

\[
 G^{(S)}_{xy}=\begin{cases}G_{H\setminus S}(x,y),&x,y\notin S,\\0,&\text{otherwise.}\end{cases}
\]

In particular G^(S)_xx is zero if x is deleted, even though sigma_x squared would be one in an undeleted model. All surviving couplings and all surviving source coefficients are inherited, not retuned. Define

\[
 \overline G_w=E_{Q_w}G^{(K)},\qquad L_w=G-\overline G_w.
 \tag{2}
\]

This definition involves one original component sample followed by covariance evaluation in its actual free complement. It does not minimize over a coupling, pin spins, or insert an effective critical coupling in the complement.

**Theorem 1.** On the entire vertex space, including source-free observed vertices,

\[
 \boxed{(L_w)_{xy}=-\frac{\kappa_4(M,M,\sigma_x,\sigma_y)}{2V},
 \quad 0\preceq L_w\preceq G,\quad 0\preceq\overline G_w\preceq G.}
 \tag{3}
\]

All orders in this display are Loewner orders; neither is asserted before averaging over Q_w. Additionally,

\[
 \boxed{0\le (L_w)_{xy}\le \frac{F_xF_y}{V},\qquad
 (L_w)_{xx}=\frac{F_x^2}{V},\qquad
 w^{\mathsf T}L_ww=\delta V.}
 \tag{4}
\]

Consequently every fixed signed probe h on the full graph satisfies

\[
 0\le E_{Q_w}\left[\operatorname{Var}_H(M_h)
       -\operatorname{Var}_{H\setminus K}(M_{h|H\setminus K})\right]
 \le\operatorname{Var}_H(M_h).
 \tag{5}
\]

The probe h is fixed before sampling K. The theorem does not permit choosing a different signed h(K) inside this expectation.

### 1.1 Exact switching before using matrix positivity

For a feasible fixed source pair ab, let Q_ab be its full component law. The finite complete-component switching identity is

\[
 G_{xy}-E_{Q_{ab}}G^{(K)}_{xy}
 =\frac{D_4(a,b,x,y)}{2G_{ab}},
 \quad D_4=-\kappa_4.
 \tag{6}
\]

One direct route is the first equality of ADC (A.7): the probability that the ab and xy marked components in two sourced currents do not meet is E_Qab[G^(K)_xy/G_xy]. ADC (3.11) identifies its complement as D4/(2G_ab G_xy). Multiplication gives (6). The zero-correlation cases can instead be evaluated by positive-component factorization, or by continuity after temporarily making zero bonds positive. The deleted repeated-mark convention in G^(K) is essential when x=y. The full component factorization retains zero counts on every crossing edge; no current multiplicity is truncated.

Multiply (6) by w_a w_b G_ab/V and sum the ordered labels, giving the identity in (3). Each G^(K) is a positive semidefinite covariance extended by zero. Ordinary GKS also gives its entrywise upper bound by G. Thus L_w is entrywise nonnegative, and its U4 expression is independently well defined. However, the positive semidefiniteness of L_w does NOT follow from that entrywise GKS comparison.

### 1.2 The missing matrix order follows from the DSS Hessian

Fix two actual vertices a,b, repetitions allowed. The finite analytic function

\[
 h\longmapsto \operatorname{Cov}_{h}(\sigma_a,\sigma_b)
\]

has a global maximum at h=0 by DSS Corollary 1.3, for all signed field vectors h. Its Hessian at zero is the matrix [kappa4(sigma_a,sigma_b,sigma_x,sigma_y)]_xy. Therefore

\[
 [-\kappa_4(\sigma_a,\sigma_b,\sigma_x,\sigma_y)]_{xy}\succeq0.
 \tag{7}
\]

The linear combination of (7) with coefficients w_a w_b/(2V), all nonnegative, is exactly L_w. This proves L_w positive semidefinite. Since G-L_w=overline G_w is itself an average of positive semidefinite matrices, L_w<=G follows. This uses a Hessian at zero, not an unjustified conversion of an entrywise finite-field inequality into matrix order.

The spin identity sigma_x squared=1 gives -kappa4(M,M,sigma_x,sigma_x)=2F_x squared. Thus the diagonal in (4) is exact, also agreeing with the ordinary one-visit current formula. Matrix Cauchy–Schwarz then gives |L_xy|<=sqrt(L_xx L_yy)=F_xF_y/V; combine with entrywise nonnegativity. Finally w^T Lw=-kappa4(M)/(2V)=delta V. These prove (3)–(5).

## 2. Every rooted source response is controlled without a rare-label denominator

Extend the remaining source potential by zero at deleted x:

\[
 F^{(S)}_x=\sum_yw_yG^{(S)}_{xy}.
\]

For every x with F_x>0 define

\[
 \ell_x=1-\frac{E_{Q_w}F^{(K)}_x}{F_x}
       =\frac{(L_ww)_x}{F_x}.
\]

**Corollary 2.** Uniformly over all such roots, including roots with w_x=0,

\[
 \boxed{0\le\ell_x\le\sqrt\delta.}
 \tag{8}
\]

Indeed (Lw)_x squared <=L_xx(w^T Lw)=delta F_x squared. GKS gives the nonnegative sign. If F_x=0, all corresponding nonnegative source correlations and deleted potentials vanish, so there is no ratio to estimate.

The quantity has an original-current interpretation. Draw ab with the original w_a w_b G_ab/V law, independently draw y with probability w_y G_xy/F_x, and draw two independent sourced currents with boundaries ab and xy. Their physical meeting probability is

\[
 p_x=\frac{-\kappa_4(M,M,M,\sigma_x)}{2VF_x}=\ell_x.
 \tag{9}
\]

Thus (8) controls a genuinely rooted two-current experiment, not independent augmentation. If mu_x=w_xF_x/V is the first-mark distribution of Q_w, then sum_x mu_x ell_x=delta. The bound (8) is uniform over roots, rather than just a Markov estimate outside an exceptional set of roots.

There is also a bounded record comparison. On the original independent pair (K,y) with law Q_w(K)w_yG_xy/F_x, use acceptance factor G^(K)_xy/G_xy, omitting zero-weight pairs. This lies in [0,1] and has mean 1-ell_x. When ell_x<1, the normalized accepted record law is within ell_x in probability total variation of the original record law, hence within sqrt(delta). This is the elementary accept/reject coupling (a rejection has probability ell_x). When ell_x=1 the accepted law is not defined. The record contains the hole and a source endpoint; no bound on the full exterior current law is inferred.

For the prescribed infinite critical free state and any fixed finite source w, (3) and (8) pass through actual free-box limits of the finite spin moments. On each finite observed index set the matrix order is closed under this limit. In particular, for w_(N,x)=f(x/N), f>=0 fixed smooth and compactly supported,

\[
 \boxed{\sup_{x:F_N(x)>0}
 \frac{-\kappa_4(M_N,M_N,M_N,\sigma_x)}{2V_NF_N(x)}
 \le\sqrt{\delta_N}.}
 \tag{10}
\]

First fix N and each queried root, then exhaust the original free boxes; the bound is independent of the root, so it holds for all roots and hence their supremum. No critical exponent, fixed-power normalization, current scaling limit, or uniqueness on random punctured domains is assumed. The infinite-state expression is defined by its spin moments; a new infinite-current construction is unnecessary.

## 3. A unit-trace response operator and its spectral constraints

Let I={x:w_x>0}. Here F_x>=w_x>0. Define diagonal D and a unit vector psi by

\[
 D_{xx}=\sqrt{w_x/F_x},\qquad
 \mu_x=\frac{w_xF_x}{V},\qquad\psi_x=\sqrt{\mu_x}.
\]

Restrict all matrices in the following display to I:

\[
 A_w=D L_w D,\qquad B_w=DGD.
 \tag{11}
\]

**Theorem 3.** These are ordinary real finite matrices, with

\[
 \boxed{0\preceq A_w\preceq B_w\preceq I,\quad
 (A_w)_{xx}=\mu_x,\quad \operatorname{Tr}A_w=1,\quad
 \langle\psi,A_w\psi\rangle=\delta.}
 \tag{12}
\]

Furthermore

\[
 \boxed{\delta^2\le\operatorname{Tr}(A_w^2)\le\delta,
 \qquad\delta\le\|A_w\|_{\rm op}\le\sqrt\delta.}
 \tag{13}
\]

The normalization is tied to the ACTUAL source potential, not to cardinality or a replacement two-point function. It keeps the deletion response lost by the contact-transport relaxation.

Proof: (3) gives A<=B. Directly B psi=psi. The entries of B are nonnegative, and for any real vector z,

\[
 \|z\|^2-z^{\mathsf T}Bz
 =\frac12\sum_{x,y}B_{xy}\psi_x\psi_y
       (z_x/\psi_x-z_y/\psi_y)^2\ge0.
\]

This proves B<=I without assuming connectedness. The exact diagonal and the contraction with psi follow from (4). For the Hilbert–Schmidt norm, the entrywise bounds in (4) give

\[
 \operatorname{Tr}A^2
 =\sum_{x,y}\frac{w_xw_yL_{xy}^2}{F_xF_y}
 \le\frac1V\sum_{x,y}w_xw_yL_{xy}=\delta.
 \tag{14}
\]

Cauchy–Schwarz against the rank-one matrix psi psi^T gives delta squared<=Tr A squared. The operator bounds follow from the Rayleigh quotient and the Hilbert–Schmidt bound. In particular delta>0 on every finite nonzero-source experiment, since otherwise A=0 would contradict its trace. This does not give a scale-uniform lower bound.

For every orthogonal projection P of rank r>=1,

\[
 \boxed{\delta\ge\operatorname{Tr}(A^2)
       \ge\frac{[\operatorname{Tr}(PA)]^2}{r}.}
 \tag{15}
\]

More generally replace r by Tr T squared and Tr PA by Tr TA for any nonzero symmetric Hilbert–Schmidt test matrix T. These are response estimates, not assertions that a chosen projection already captures positive critical mass. The participation ratio 1/Tr A squared is at least 1/delta. Consequently vanishing defect requires a growing number of effective response modes.

The matrix bound also gives, for a fixed signed h supported in I,

\[
 0\le h^{\mathsf T}L_wh\le\sqrt\delta\sum_{x\in I}\frac{F_x}{w_x}h_x^2.
 \tag{16}
\]

For probes dominated pointwise by w, the simpler entrywise contraction can be sharper. Equation (16) instead permits arbitrary signed probes with this weighted quadratic norm, without assuming a pointwise amplitude bound. It still does not apply to h chosen after observing K.

## 4. A bounded partition-of-source score, with monotone refinement

Partition I into r nonempty deterministic cells I_1,...,I_r. Set M_i=sum_(x in I_i)w_x sigma_x and a_i=Cov_H(M_i,M)>0. Define the actual-hole score

\[
 T_{\mathcal P}(K)=\sum_{i=1}^r
 \frac{\operatorname{Var}_H(M_i)
       -\operatorname{Var}_{H\setminus K}(M_{i|H\setminus K})}{a_i}.
 \tag{17}
\]

Each term is in [0,1]: GKS compares the two genuine nonnegative-source variances, and a_i>=Var_H(M_i). Thus 0<=T_P(K)<=r, with no unbounded likelihood and no source retuning. If P is the orthogonal projection onto the r disjoint vectors psi 1_(I_i)/sqrt(mu(I_i)), then

\[
 t_{\mathcal P}:=E_{Q_w}T_{\mathcal P}(K)=\operatorname{Tr}(PA).
\]

Equations (12),(15) give the bounded certificate and response budget

\[
 \boxed{0\le t_{\mathcal P}\le1,\qquad
        \delta\ge t_{\mathcal P}^{\,2}/r.}
 \tag{18}
\]

Refining the cells enlarges the projection subspace, so t_P is nondecreasing. At one cell it equals delta; at individual source vertices it equals one. This is a precise multiscale allocation of the deletion response. The fine-scale unit response alone gives only delta>=1/|I|, which is not competitive with the stronger existing critical path bounds. A positive critical lower certificate requires nonzero response already at a bounded number of macroscopic cells (or another bounded-rank test), not just the microscopic trace identity.

To formulate the limiting obstruction cleanly, embed the source-site basis at scale N into L2 of a fixed box containing supp f, using normalized lattice-cell indicators. Each embedded A_N is positive with trace one. If delta_N->0, then ||A_N||_HS->0, and its trace captured by every fixed finite-rank projection tends to zero. Its unit trace therefore cannot be relatively compact in trace norm. Conversely, a fixed rank bound r and trace capture t>=c>0 would force delta_N>=c squared/r. Full trace-norm compactness is sufficient but stronger than needed; no such compactness or positive macroscopic capture is established for the original lattice.

## 5. Calibration and a finite thermal sum rule

### 5.1 Individual deletions, wrong averaging and signed sources

On a single edge with tanh K=3/5, deleting one endpoint and extending the remaining covariance by zero gives

\[
 G-G^{(\{0\})}=\begin{pmatrix}1&3/5\\3/5&0\end{pmatrix},
\]

which is indefinite; its quadratic form on (-3/5,1) is -9/25. Even averaging the two singleton deletions with equal probabilities gives an indefinite matrix, with quadratic form -1/5 on (1,-1). That averaging is NOT Q_w.

For the true w=(1,1) source, Q_w gives probabilities 1/5,1/5,3/5 to {0},{1},{0,1}. Its averaged loss is

\[
 L_w=\begin{pmatrix}4/5&3/5\\3/5&4/5\end{pmatrix}\succeq0,
 \qquad A_w=\begin{pmatrix}1/2&3/8\\3/8&1/2\end{pmatrix}.
\]

The defect is 7/8 and the purity is 25/32. Conversely a signed source w=(1,-1) has no probability Q_w of the specified kind; its formal fourth-slice matrix has quadratic form -4/5 on (1,-1). The nonnegative-source hypothesis cannot be dropped. These controls prevent using (3) for deterministic holes, arbitrary hole laws or adaptive signed probes.

### 5.2 Independent spins and the preceding mean-field gap

For independent spins with arbitrary positive source coefficients on I, A is diagonal with diagonal entries mu_x=w_x squared/V. Thus Tr A squared=delta exactly. For n equal sources, A=I/n and every rank-r projection captures r/n. The disappearance of macroscopic response is correctly retained.

On a homogeneous complete graph with uniform source, exchangeability and the row sum imply the exact spectrum

\[
 \operatorname{spec}(A)=
 \left\{\delta,\ \frac{1-\delta}{n-1}\text{ with multiplicity }n-1\right\}.
 \tag{19}
\]

Indeed its diagonal is 1/n, its constant-vector eigenvalue is delta, and all off-diagonal entries are equal. Consequently Tr A squared=delta squared+(1-delta) squared/(n-1). For the canonical critical Curie–Weiss sequence from the inspected preceding note, delta->delta_*>0, so the response operator retains a nonzero rank-one mode and purity tends to delta_* squared, although both optimized contact-transport certificates vanish. This is a calibration using the already proved classical quartic limit, not a new Curie–Weiss theorem or an independently established value of the unknown cubic defect.

### 5.3 Translation symmetry connects the spectrum to a real response

On any finite vertex-transitive graph with all interaction edges having a common variable coupling beta and uniform source, let n be the number of vertices, chi(beta)=V(beta)/n, and Delta_G the unweighted graph Laplacian. Then

\[
 \boxed{\|A\|_{\rm op}=\delta,\qquad
 \operatorname{Tr}(\Delta_G A)=\frac{\chi'(\beta)}{\chi(\beta)^2}.}
 \tag{20}
\]

The first equality follows from nonnegative entries and constant row sum delta; it is not asserted for a general nonuniform source. For the second, F_x=chi and A_xy=D4(M,M,sigma_x,sigma_y)/(2n chi squared). Differentiating the finite spin sum gives

\[
 \chi'(\beta)=\frac1n\sum_{\{x,y\}\in E}
  \operatorname{Cov}(M^2,\sigma_x\sigma_y),\qquad
 \operatorname{Cov}(M^2,\sigma_x\sigma_y)=2\chi^2-D_4(M,M,\sigma_x,\sigma_y).
\]

Insert these identities into sum_edges(A_xx+A_yy-2A_xy). This proves (20) without a fourth-cumulant coupling-monotonicity theorem.

Writing E=chi'/chi squared, positivity and Jensen in the spectral measure of Delta_G give, for t>0,

\[
 \boxed{\delta\ge\frac{e^{-tE}}{\operatorname{Tr}e^{-t\Delta_G}},\qquad
 \delta\ge\frac1{(1+tE)\operatorname{Tr}(I+t\Delta_G)^{-1}}.}
 \tag{21}
\]

For example Tr(A e^-tDelta)>=e^-tE because Tr A=1, while A<=delta I gives the opposite upper bound delta Tr e^-tDelta. The resolvent version uses convexity of (1+t x)^-1. These are finite response inequalities. They do not provide a bound on E on the prescribed critical scale, and a vertex-transitive torus is not substituted for the original smooth-source infinite-volume proposition. The checker verifies the resolvent version with exact rational inverses; the general heat inequality is the written spectral proof.

## 6. What remains and what was checked

The new positive statement is the annealed covariance order, including all signed deterministic modes and the all-root bound (10). Unlike arbitrary transport, it retains actual free-complement correlations. The trace normalization then exposes the remaining issue: does a nonzero amount of this response survive in finitely many macroscopic modes for the prescribed critical source? The unit microscopic trace does not answer that question. No trace tightness, bounded-rank positive capture, scale-uniform positive delta, fixed pure power, full field limit, or conformal covariance is proved here. Native geometric capacity remains a distinct challenger, not an input disguised as established.

The standalone checker hashes its inherited raw-current implementation before importing it. Nine finite graphs, including hidden source-free vertices, zero edges, a nonuniform square, a homogeneous complete graph and the three-dimensional cube, are checked with separate spin/deleted-domain sums. The raw Q_w laws come from two-current OR convolution with all integer multiplicities summed. The matrix is independently obtained from actual averaged deleted covariances and from the spin fourth slice; neither is set using a proposed spectral formula. Exact symmetric Schur pivots certify the PSD claims on these fixtures. Diagonal visits, unit trace, both purity bounds, 34 all-root response/record comparisons, 36 partition scores and 350 signed probes are checked. Four homogeneous graphs also check the thermal sum rule and exact rational resolvent bounds.

Finite regressions do not prove the DSS theorem, the all-graph deduction, or a critical limit. Evidence is complete derivation, self-review and exact finite calculations, not independent-agent, external-referee or proof-assistant certification. Only new Ising 3.3.1 files belong to this batch. Peer units, repository rules and prior checkers remain read-only. Ordinary Git transport was attempted and failed local DNS. Full-checkout consistency and central generated views have not been run or replaced by a partial-inventory validator. Publication status and replay hashes are recorded only after the actual operations.
