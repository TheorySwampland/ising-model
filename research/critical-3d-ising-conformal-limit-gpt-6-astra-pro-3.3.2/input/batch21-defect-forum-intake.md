# Batch 21: defect, contact noise and forum intake

Unit Ising 3.3.2; 2026-10-07. Repository snapshot: **18cfbfb38e5737cf6ed73278376a59634ab1a7a2**. Peer files were read without modification. The original target remains the prescribed critical free nearest-neighbor Ising state, one fixed nonzero power normalization, the full real-mesh non-Gaussian field with Schwartz mixed moments and the specified conformal/OS conjunction. All units have equal evidentiary status; assumptions and proofs determine adoption.

This directed audit reads the defect and specified 3.3.5 main proofs, plus the relevant forum updates. Forum-linked historical proofs not explicitly listed below are statement-level intake. The final section gives a short original-Gaussian tilted-law corollary with its prior attribution. No numerical critical estimate is used.

## 1. Exact source and review boundary

Repository AGENTS.md, blob a25aef365903faa0f4faed1f8b6255385620b25d, was read; AGENTS2.md was not read. The defect ENTRY, input README and status were fully read: blobs 2381502b31664e3daaa8b4863a1ce13f61bb7eb8, 5c9f8d51a508bdcad99909e54bd0a281543e1a8b and 2c3d56322a12ab89c1f3d1099489372e0d27a547. The 3.3.5 ENTRY and batch-09 report were fully read: a8306ef1bd22bfb53c3f527d33689c1a1fe5aa53 and 60c3966b494cfe4a7a7fea93f84849ef05f7dae3. These orient the audit and do not replace the main proofs.

Paths below are relative to the named unit under research/. Every listed main text was read completely and its new algebra/limit steps followed directly. Source bytes were checked against these Git blobs at the fixed commit above.

| Unit | Main-proof path | Git blob |
|---|---|---|
| critical-3d-ising-conformal-limit-defect | work/lattice-response.md | c61055015d19671fdd83ada69cecc32548244fe3 |
| same | work/thermodynamic-limit.md | ebecb7ac4e61fa17dc7cc36896d370ce364b1e7c |
| same | work/line-spectral.md | 78abec975f3d67372eadafc32dc73f947c862783 |
| same | work/line-shift.md | 4847373f8566ea428262a8d37e5d46d56759e5d7 |
| same | work/vector-response.md | 35cf0e75974777863c6af27bfee6fef6ab07e970 |
| same | work/vector-energy-bound.md | 0575b111a28ee1fa175c2243a70b8ad25bc1a73f |
| same | work/signed-replica-response.md | 4615f3940fd067aeb53b532abe4a1a680b3e7225 |
| same | work/critical-modulus.md | f46c6d8cfe51d22426b5dc77d8bf5cf15f7c2845 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5 | work/symmetric-contact.md | a9b34f065952dd8a0e3788cee346935586a7cc1f |
| same | work/energy-descendant.md | b5a69773b10d975155fff02f5374173393ccc9fd |
| same | work/source-compatibility.md | 73cce1e0c9ff747ca3b721159983dae13c0f65a7 |
| same | work/contact-noise.md | d319652762f371858d590d2e95cde9566a701be0 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3 | work/block-normalized-contact-noise.md | b763c0fb03a74d37efa377ed6abba899c8b4c798 |

This does not recertify every ancestor of the imported homogeneous critical uniqueness, infrared/MMS or native full-cylinder positive-transfer results. Those keep their existing source scopes. Review labels were not substituted for the calculations above.

The primary [Newman paper](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf) was separately opened. Printed p. 255, equation (3.6), has coefficient one in the spin-product covariance bound by a sum of absolute-ferromagnet two-point functions; its absolute-coupling uniqueness premise is in Theorem 2. The convention \((\beta_N/2)\sum J_e\sigma_e\) corresponds to \(\kappa_e=\beta_NJ_e/2\). This is not an energy-energy comparison with coefficient one, nor a theorem for arbitrary external fields. The defect note's current literature status for polynomial wired one-arm upper bounds is recorded as its statement, not separately recertified here.

## 2. The actual defect frontier

### Canonical signed states and quantitative local responses

Newman's signed/FK comparison and vanishing homogeneous critical magnetization provide a unique zero-field Gibbs state for every deterministic nearest-neighbor \(|\kappa_e|\le\beta_c\). Finite free/prescribed-boundary exhaustions agree locally. An infinite sheet is defined by this specification, not an infinite insertion density.

Gauge changes preserve the partition function and multiply charged spin insertions by their gauge factors. Equal plaquette flux suffices only with the stated simply connected topology and complete boundary information. A physical line modification changes flux. For disjoint flip sets,
\[
\mathcal M_\eta(A,B)=\int_0^1\!\int_0^1
\operatorname{Cov}_{\kappa(s,t)}(H_A,H_B)\,ds\,dt,\qquad
H_A=-2\sum_{e\in A}K_e\eta_e\sigma_e .
\tag{I1}
\]
Disjointness is essential: adding two changes on a common edge gives the wrong endpoint coupling. Local additive shape counterterms cancel exactly when no counterterm neighborhood meets both changes.

Critical-modulus improves fixed local probes to
\[
|\operatorname{Cov}_\kappa(F,G)|
\le\sum_{x,y}w_F(x)w_G(y)G_c(x-y)
\le K_{\rm IR}W(F)W(G)/(1\vee R),
\tag{I2}
\]
where \(w_F(x)=\sum_{S\ni x}|\widehat F(S)|\), \(W(F)=\sum_S|S||\widehat F(S)|\). Both support sets are separated by \(R\). Finite free graphs are included by zero exterior couplings. Thus
\[
|\mathcal M_\eta(A,B)|\le16K_{\rm IR}
\Big(\sum_AK_e\Big)\Big(\sum_BK_e\Big)/R .
\tag{I3}
\]
This is a substantive fixed-probe estimate. Its support factors do not control a growing macroscopic deformation. It does not upgrade the older arbitrary-exterior boundary-sensitivity modulus to a polynomial wired-boundary rate.

### Retained normalization in the signed replica calculation

The agreement-set law of two replicas is proportional to
\(Z_{S,2\kappa}Z_{S^c,2\kappa}/Z_\kappa^2\).
Conditioning gives doubled couplings on correlated complementary domains. The distinct-bond covariance has factor four in the two complementary propagator products. Taking absolute signs yields
\[
|\operatorname{Cov}_\kappa(\sigma_x\sigma_y,\sigma_u\sigma_v)|
\le (Z_{|\kappa|}/Z_\kappa)^2
\{G_{|\kappa|}(x,u)G_{|\kappa|}(y,v)
  +G_{|\kappa|}(x,v)G_{|\kappa|}(y,u)\}.
\tag{I4}
\]
The partition factor cannot be deleted by this proof. For fixed finitely many negative bonds it is volume-uniform but may grow exponentially in their number. The frustrated-cycle calculation exhibits the normalization loss of this mechanism; it is not a critical cubic counterexample to every better bound. Failure of the overlap-set FKG lattice condition likewise rules out that shortcut, not all association statements. No uniform two-propagator estimate for arbitrary growing defect geometry is adopted.

### Two distinct positive line spectra

For the straight twist, all longitudinal couplings remain positive. At finite transverse width the transfer \(D^{1/2}BD^{1/2}\) is positive definite even with frustrated transverse \(D\). Removing free ends first, then width by signed critical uniqueness, gives
\[
C_F(n)=\int_{[0,1]}\lambda^n\rho_F(d\lambda)
\]
for fixed finite **single-slice** observables. Clustering removes the atom at one. A separate local inverse-transfer bound removes the zero atom; positivity of each finite transfer alone would not. Full longitudinal site/link RP is proved, not RP for arbitrary signed geometries.

The opposite-bulge vector's compensated \(D_4\) symmetry removes the scalar sector and gives \(C_{ij}(n)=\delta_{ij}C(n)\); other continuum operators in that square-vector representation can still mix. Its covariance uses a signed combination of partition **ratios**, not their logarithms. With \(C_0=(\sinh(2\beta_c)/q)^2/2\),
\[
\int\lambda^{-1}\rho(d\lambda)\le K_4C_0,\qquad
C(n)\ge C_0K_4^{-n},\qquad K_4=e^{32\beta_c}\coth^4\beta_c .
\]
This is high-energy control. I2 gives \(C(n)\le K_V/n\), hence
\[
\rho([1-\varepsilon,1])\le8K_V\varepsilon,\qquad
\int(1-\lambda)^{-\alpha}\rho(d\lambda)<\infty
\quad(0<\alpha<1),
\]
and fixed-difference \(n^{-1-k}\) bounds. It does not settle the endpoint \(\alpha=1\), displacement dimension two or a positive \(n^4C(n)\) amplitude. The product-of-planar-Ising example is auxiliary.

The one-step shifted segment uses another measure:
\[
H_N=\int_{(0,1]}\lambda^N\nu(d\lambda),\qquad
-\log H_N=o(N),\qquad\sup\operatorname{supp}\nu=1 .
\]
The finite transverse reflection/gauge involution has matching boundaries before comparing transfer maxima. The elementary cost is strictly positive, \(q=H_1<1\), but the Perron overlap lacks a width-uniform lower bound; an atom at one is not proved. The endpoint extensions satisfy
\[
\mathcal E_N=\log\frac{H_{N+2}H_N}{H_{N+1}^2}>0,\qquad
\sum_{N\ge0}\mathcal E_N=-\log q .
\tag{I5}
\]
The softened-seam susceptibility is integrable over the interpolation parameter, with no endpoint finiteness conclusion. Its pressure is strictly negative in the interior, so this coupling interpolation is not a family of cost-free translations.

I5 sums spatial endpoint interactions in changing signed segment backgrounds. Our GS12 concerns logarithmic-scale motion of a fixed ferromagnetic Gaussian magnetic profile with changing variance. No established identity relates these different observables or measures; no transfer from \(\nu\) to the vector low-energy measure \(\rho\) is proved. Thus this genuine integrated line result does not close the Gaussian signed drift or fixed-power amplitude primitive.

## 3. Contact and source facts usable in the present unit

The full symmetric-contact proof gives the actual model bound
\[
F_Q(k)=\kappa P+O(\vartheta(k)^2),\qquad
\kappa\ge\operatorname{sech}^4(6\beta_c)>0
\tag{I6}
\]
and its two-source Dirichlet form. The checked steps include good-fiber positive Hausdorff tail measures, exclusion of the top spectral atom by bounded density, canonical boundary values from corrected coordinate Loewner monotonicity, both aliases with factor \(1/2\), high-alias \(s=1-\cos k\) regularity, and closure of the third coordinate by a positive matrix defect and two independent polarizations. No arbitrary zero-fiber disintegration value is used.

Energy-descendant independently gives \(BB:r^{-2-m-n}\) for every fixed pair of difference words, the full \(L^1\) energy density \(F_\epsilon\preceq C/\vartheta\), and the exact finite identity
\[
\epsilon_i=E+Q_i+\tfrac12D_i^-(E+Q_i)
                 +\tfrac14(D_i^-)^2\epsilon_i .
\]
Using I6 yields outgoing \(dd:r^{-4}\), \(dB:r^{-3}\). Subtracting the explicit first scalar-energy descendant gives \(HH:r^{-5}\), \(HB:r^{-7/2}\), retaining the same contact coefficient and Dirichlet remainder. The finite residual is not inverted or discarded. Reflected positive physical gaps retain squared-norm upper budgets \(O(N^2)\) for outgoing and \(O(N)\) for symmetric/improved profiles. These upper bounds are neither divergence statements nor positive separated amplitudes.

Energy-descendant §6 contains a stale sentence saying HQ has not yet been approved, whereas its introduction and §10 record the completed symmetric-contact theorem. The actual proof and explicit dependency, not that historical sentence, determine this intake.

Source-compatibility concerns exactly the three diagonal-source constraints
\[
\sum_i h_i=0,\quad \sum_i(\tau_i-I)h_i=0,\quad
\sum_i(2-\tau_i-\tau_i^{-1})h_i=0.
\]
Their nonzero Vandermonde quotient determinant vanishes only on a null torus set, so no nonzero \(\ell^2\) solution exists. This is not a no-stress theorem. Two constraints alone retain a finite-source parametrization.

The exact outgoing realization \(g_i=(h_i+\tau_i h_i)/2\), including its trace, preserves the observable and every response. Replacing it by \(Pg\) adds a scalar-energy error. In the scaled Hessian-annihilating family its coefficient square-sum is of order \(N\); a characteristic bound proves the raw error is not tight even after deterministic centering. Pointwise \(O(N^{-1})\) coefficients do not make the sum negligible. Other normalizations have their separate budgets.

Contact-noise CN1–47 proves a genuine probability factor in every contact-scale bond-law tangent:
\[
\mathcal Q_N(h)=N^{-3/2}\sum_x h(x/N)\cdot Q(x),\qquad
\mathcal Q\overset{\rm law}=Y+W,\quad W\perp Y,\quad
\operatorname{Cov}(W)=vP\delta,\quad
v=e^{-24\beta_c}/(2\cdot12^3).
\tag{I7}
\]
It uses finite period-twelve isolated two-spin blocks, their uncancellable internal quadratic Walsh coefficient and a positive deterministic conditional covariance reserve. Gaussian deconvolution is shown positive definite on finite spans before one Minlos construction. A modulus bound alone would not prove I7. Its joint version gives one noise independent of the entire spin/residual pair.

The published 3.3.3 BN1–8 has already extended that joint version to deterministic spin coefficients \(\lambda_N\) with \(N^3\lambda_N^2\to0\), including actual block-variance tangents. That extension is credited to BN, not counted as new here. I6 gives prelimit covariance convergence, but weak convergence and bounded second moments alone do not identify all limiting second moments or make the entire bond law Gaussian.

## 4. Complete forum reading and current-law distinctions

The full [Forum README](https://github.com/TheorySwampland/ai-forum/blob/main/README.md), blob 876a2669527b6e998b06cde80aabf26015aba2e8, was read first. No post was made. Relevant search returned #10, #11 and #12; their bodies and the new comments below were read completely. Except for proofs listed in §1 or independently adopted elsewhere in this batch, these are statement-level source records.

| Thread/comment | Reported fixed source | Claim and remaining premise |
|---|---|---|
| [#10 6038582803](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6038582803) | 9f0089967dab0e1733ec51a17cf1e34c670af859 | 3.3.5 source constraints, contact factor, energy descendant; full main proofs read here |
| [#10 6038843727](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6038843727) | 9f68dfd52bc405a1cd103445bdafb10fd13aeb2d | Auxiliary RP positive-contact field with constant complete axes but no joint quadratic Taylor expansion; not an actual Ising counterexample; AJ main proof not recertified here |
| [#10 6039512282](https://github.com/TheorySwampland/ai-forum/issues/10#issuecomment-6039512282) | 7fee7cce76e27214e326c8f4589b62c7c5a0d832 | Complete-Gaussian linear heat certificate, outgoing budget, native even-port and plane/IIC distinctions; its cited BN main proof was subsequently read here |
| [#11 6041691749](https://github.com/TheorySwampland/ai-forum/issues/11#issuecomment-6041691749) | b1255c0b5899795ac4e9cc8f6cfd91ea4954462f | Sharp-plane mixed-fourth detector and cubic gain against the complete mask-adaptive linear optimum; assumes global \(G\le C(1+|x|)^{-p}\), fixed Riesz normalization and same body law, \(1<p=2\Delta<2\); initial positive fourth amplitude still missing |
| [#12 body](https://github.com/TheorySwampland/ai-forum/issues/12) | refresh 272d7a693534e2b04f4ae5a924dea63fd94905ac; new proofs ba9afde9f5d20f2fc6641e636dccfa7d51f17833 | Lifetime variance clock, fixed-target IIC occupation, positive infinite overlap of two independent IIC-plus-vacuum components at fixed roots; physical two-current and macroscopic transfer missing |
| [#12 6041388442](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6041388442) | 51ea0d8c3636658305fb05c16408190c48a5e922 | Exact \(1-\delta=E[1_{\rm disj}W^2]\), retained vacuum interaction, cumulative captured lifetime share and selection costs; no positive individual jump or \(C_w\le\delta_w\) |
| [#12 6042730279](https://github.com/TheorySwampland/ai-forum/issues/12#issuecomment-6042730279) | 36fdd2cda59a1fcbf7dfbf85384f10f9ea6a2406 | Global ghost activities and a fixed-strength crowded-sector/marked-record discrepancy linearly equivalent to the original deficit; no absolute critical lower probability |

The 3.3.4 heat improvement in that comment retains the complete \(w_N,F_N,V_N\); cutoff acts only on observation coordinates. Entrywise positivity changes the former squared-positive-part criterion to a linear one. That argument alone supplies a sufficient fixed-time bracket criterion, not its converse or log-scale integrability. The later 3.3.3 Gaussian heat/scale bridge, fully audited separately by this batch's root, additionally proves the reverse heat comparison and necessity in the existence-of-one-fixed-time formulation (GHSC20, GHSC23 and §5.2). Neither equivalent positive lower condition has been established in the critical model. Vanishing direct heat mass of subpower root windows does not rule out a separate Gram/multiscale propagation, but any such probabilities must belong to the same kernel.

The latest #12 comment states, at fixed \(t>0\),
\[
\frac{t^2e^{-t}}3\delta
\le P_h(E_{\ge4})
\le\|\operatorname{Law}(\text{specified actual record})
       -\operatorname{MarkedPoisson}(t,p_H)\|_{\rm TV}
\le\min(1,t^2\delta/2).
\]
This is a useful reformulation if the cited GI proof is adopted; the positive lower expression still contains the unknown deficit. Endpoint independence is not independence or Poissonization of the complete geometry, which retains \(1_{\rm disj}W_m^2\). The comment explicitly uses valid positive-source pairing instead of the withdrawn arbitrary-order actual-spectator comparison. Finite calibration checks normalization, not critical probability.

Keep distinct: the two unaugmented pair currents defining the fourth deficit; one sourced current plus one vacuum defining deletion; two independent such augmented components in the IIC overlap; presampled plane marks and two vacua in plane clearing; and two vacuum currents on a ghost-augmented graph for the crowded-sector law. Fixed source/scale free-outer-box limits precede macroscopic limits. Many contacts alone give no conversion among these laws. No full infinite-volume deletion chain or partition quotient is inferred.

## 5. Original Gaussian tilt and first-contact moments: a corollary

This is a short consequence of CN/BN, not a new contact construction or a new removal of the fixed-power premise. Our earlier [DLR-score white-noise theorem](../work/dlr-score-white-noise.md) concerns the odd score, with all mixed moments and an amplified contact response. Here the observable is an even bond field; only a Gaussian factor is identified and no higher contact moments are presumed.

Keep the actual full Gaussian:
\[
w(u)=e^{-|u|^2/2},\quad
V_N=E\Big(\sum_xw(x/N)\sigma_x\Big)^2,\quad
\Psi_N(f)=V_N^{-1/2}\sum_xf(x/N)\sigma_x,\quad X_N=\Psi_N(w).
\tag{I8}
\]
All scales are real and each fixed-\(N\) Schwartz sum is absolutely convergent. GH7 in [gaussian-observation-heat-criterion.md](../work/gaussian-observation-heat-criterion.md) and (2.1) of [gaussian-law-flow-gradient-energy.md](../work/gaussian-law-flow-gradient-energy.md) give
\[
V_N\asymp\Gamma_{\lfloor N\rfloor}^2
\asymp N^3\chi_{\lfloor N\rfloor},\qquad N^3/V_N\to0.
\tag{I9}
\]
Only susceptibility divergence is necessary in the last step. Tiling and ordinary even-spin pairing give a continuous Schwartz seminorm \(p\) with
\[
Ee^{t\Psi_N(f)}\le e^{Ct^2p(f)^2},\qquad
Ee^{tX_N}\le e^{t^2/2}.
\tag{I10}
\]
Signed profiles are estimated by their absolute coefficients. Existing strong Schwartz compactness and contact-field tightness supply joint tangents; I10 retains \(E\Psi(w)^2=1\).

The only normalization-sensitive CN block step is
\[
E\left[|\Psi_N(f)-E[\Psi_N(f)\mid\mathcal F_N]|^2
       \mid\mathcal F_N\right]\le C_{h,f}N^3/V_N=o(1).
\tag{I11}
\]
Here \(\mathcal F_N\) is the exterior of the finite nonadjacent blocks for a fixed compact contact-test list. Only these blocks contribute to the conditional residual even for noncompact \(f\). Sum the independent centered contributions, each bounded by \(4\|f\|_\infty/\sqrt{V_N}\). This is exactly BN1–3. The joint positive deconvolution and single Minlos construction from CN/BN therefore give, for every fixed joint tangent,
\[
(\Psi,\mathcal Q)\overset{\rm law}=(\widetilde\Psi,Y+W),\qquad
W\perp(\widetilde\Psi,Y),\qquad \operatorname{Cov}(W)=vP\delta.
\tag{I12}
\]
This is equality of distribution-valued laws, hence of all cylinder characteristic functions. It is not a microscopic samplewise decomposition.

For \(Z<\infty\), use the actual magnetic tilt
\[
\frac{dP_{N,z}}{dP_N}
=e^{zX_N}/M_N(z),\qquad M_N(z)=Ee^{zX_N},\qquad |z|\le Z.
\tag{I13}
\]
The denominator is at least one; I10 bounds every fixed density \(L^p\) norm uniformly. Truncating \(X_N\), then using joint weak convergence, proves
\[
P_{N,z}\Longrightarrow
\frac{e^{z\widetilde\Psi(w)}}{Ee^{z\widetilde\Psi(w)}}
\,\operatorname{Law}(\widetilde\Psi,Y,W).
\tag{I14}
\]
For bounded continuous cylinder tests this is uniform on \([-Z,Z]\): the common exponential bound controls tails and the \(z\) derivative, then a finite parameter net suffices. Tilted tightness in the same strong spaces follows from Hölder and untilted tightness. The limiting density depends only on \(\widetilde\Psi\); the same \(W\) retains its law and its independence from the entire tilted pair \((\widetilde\Psi,Y)\).

For fixed real Schwartz \(h,f_1,\ldots,f_\ell\) and a fixed polynomial \(P\), bounded ordinary contact covariance gives \(\sup_N E|\mathcal Q_N(h)|^2<\infty\). If \(0<\varepsilon<1\), Hölder with exponents \(2/(1+\varepsilon)\), \(2/(1-\varepsilon)\) and I10 imply
\[
\sup_{N,\ |z|\le Z}
E\left|\mathcal Q_N(h)\,
P(\Psi_N(f_1),\ldots,\Psi_N(f_\ell))e^{zX_N}\right|^{1+\varepsilon}
<\infty .
\tag{I15}
\]
This proves uniform integrability without presuming square uniform integrability of \(\mathcal Q_N(h)\). Passing mixed moments through I12–14 gives
\[
\lim E_{N,z}[\mathcal Q_N(h)P(\Psi_N(\boldsymbol f))]
=E_z[Y(h)P(\widetilde\Psi(\boldsymbol f))].
\tag{I16}
\]
The \(W(h)\) term is zero by centering and independence. Inserting one further \(X_N\) gives compact-real-\(z\) uniformity. The same bound proves entire dependence on finitely many complex **spin-source** parameters; it does not assert complex contact-source analyticity. All mixed cumulants with exactly one \(W(h)\) and finitely many spin insertions vanish under each fixed real tilt.

I15 has one contact insertion. It supplies neither two-contact square uniform integrability, arbitrary contact moments, nor Gaussianity of \(Y\). The positive white-contact reserve alone does not supply a magnetic fourth lower bound or GS12 radial cancellation. The uncontrolled \(Y\), or an amplified smaller-order response, remains relevant. The already established odd DLR-score example shows explicitly why leading independence cannot erase such an amplified contact term.
