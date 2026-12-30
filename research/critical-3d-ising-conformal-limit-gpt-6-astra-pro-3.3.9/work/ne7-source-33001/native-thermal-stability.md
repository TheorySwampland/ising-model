# Defect-dependent local thermal stability

Date: 2026-10-06. Under the critical power and source assumptions below, a small original fourth defect enlarges the compact thermal window in which both the source variance and the complete native parity-component law remain close to their critical values. The [inherited ordered-coupling theorem](../../../critical-3d-ising-conformal-limit/work/near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit) then transports the full smeared field law and its moments. That FK coupling is an input already proved in the predecessor unit, not a new construction here.

The new quantitative condition is \(\varepsilon_N\chi_N d_N\to0\), where \(\chi_N=N^{3-p}\), \(d_N=\delta_N^{1/4}\) for \(1<p<3/2\), and \(d_N=[\delta_N\log(2+N)]^{1/4}\) at \(p=3/2\). Here \(\varepsilon_N\) is the largest fractional attenuation of a high-temperature edge parameter in a fixed macroscopic box, and \(\delta_N\) is the original critical source defect. Below the endpoint, a Gaussian branch permits \(\varepsilon_N\chi_N\to\infty\) while retaining this continuity. The dated [square-root corollary](#square-root-corollary-under-a-two-sided-power-bound) improves both fourth-root factors under the additional two-sided power hypothesis. No theorem identifying this window with the actual thermal crossover is asserted. The complete argument passes the [fresh independent review](../../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability-review.md).

## Exact finite continuity

Let \(H\) be a finite free zero-field Ising ferromagnet, with finite couplings \(K_e\ge0\). Fix nonzero nonnegative source weights \(w\), and put
\[
M_w=\sum_xw_x\sigma_x,
\qquad V=\langle M_w^2\rangle_H.
\]
Under \(Q\), choose ordered marks with probability \(w_aw_bG_H(a,b)/V\), then sample the parity graph of the current with sources \(a\triangle b\). Its complete native record is
\[
r=(a,b,S,\xi),
\]
where \(S\) is the entire vertex set of the marked occupied parity component and \(\xi\) its occupied edge set. Repeated marks remain marked. The record does **not** retain the even current counts, the exterior parity graph, or an independent sourceless companion.

Choose a deterministic edge set \(F\). For \(e\in F\), attenuate \(t_e=\tanh K_e\) to \(t'_e=s_et_e\), with \(0<s_e\le1\), and keep the other parameters unchanged. Edges with \(t_e=0\) can be omitted. Write \(Q'\) for the native law with these perturbed couplings and the same source weights, \(V'\) for its own source variance, and
\[
R=V'/V,\qquad
W(r)=\prod_{e\in\xi\cap F}s_e,
\qquad
J_U=Z_U^{\rm ev}(t')/Z_U^{\rm ev}(t).
\tag{1}
\]
Here \(Z_U^{\rm ev}\) is the even-parity partition on the induced graph \(H[U]\), and \(J_H\) uses the full vertex set.

Detailed component factorization, exactly as in [the native Laplace proof](native-component-laplace.md#marked-component-factorization), gives
\[
\boxed{\quad
\frac{dQ'}{dQ}(r)
=\frac{W(r)J_{H\setminus S}}{J_H R},
\qquad
R=\frac{E_Q[WJ_{H\setminus S}]}{J_H}.
\quad}
\tag{2}
\]
All crossing parity edges are absent in the record, so their weight is one; they do not create a missing factor in \(W\). The source normalizer \(R\) is essential in the first formula.

The sourceless domain comparison extends to this nonuniform attenuation:
\[
J_U\ge J_H\qquad(U\subseteq H).
\tag{3}
\]
One way to check it is to follow the path \(t_e(u)=t_es_e^u\), \(0\le u\le1\). Its logarithmic partition derivative is \(\sum_{e\in F}\log(s_e)P^{\rm ev}_{U,u}(e\text{ occupied})\). At the same surviving parameters, sourceless edge occupation increases with the domain by GKS, as proved in the cited Laplace note. Since \(\log s_e\le0\), integration gives (3).

GKS also gives \(0<R\le1\). Thus (2)–(3) imply \(E_QW\le R\) and \(dQ'/dQ\ge W/R\ge W\). With the convention \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\),
\[
\begin{aligned}
\|Q'-Q\|_{\rm TV}
&=E_Q\left[\left(1-\frac{dQ'}{dQ}\right)_+\right]
\le E_Q(1-W),\\
1-R&\le E_Q(1-W).
\end{aligned}
\]
Finally \(1-\prod_i s_i\le\sum_i(1-s_i)\). Therefore
\[
\boxed{\quad
\max\left\{1-\frac{V'}V,\ \|Q'-Q\|_{\rm TV}\right\}
\le E_Q(1-W)
\le\sum_{e\in F}(1-s_e)Q(e\in\xi).
\quad}
\tag{4}
\]
This controls a full component distribution, not only a thermal derivative. The same proof applies to any fixed nonnegative ordered endpoint coefficients, replacing \(w_aw_b\) in both laws and using the corresponding two-point normalizer. In particular it applies to the original cross-source law with coefficients \(w_a^-w_b^+\), without a factor two or a change of source weights.

## Compact perturbation in the actual free state

Fix a source scale \(N\) and a finite attenuated set \(F\) first. Both unperturbed and perturbed models are defined by genuine free exhaustion. Put \(m=\prod_{e\in F}s_e>0\). The product \(J_H R\) is the ratio of the unnormalized source-weighted parity partition sums. It is the expectation of \(\prod_{e\in\eta\cap F}s_e\) under the original full sourced parity law, so
\[
J_H R\ge m,
\qquad
0\le\frac{dQ'}{dQ}(r)\le m^{-1}.
\tag{5}
\]
This bound is uniform in the outer free box at the fixed \(N,F\).

The adopted [complete-component localization theorem](../../../critical-3d-ising-conformal-limit-2/msg/native-localized-mass.md#localization-input) gives tightness and total-variation convergence of the critical native records. Equation (5) transfers that tightness to the perturbed native records. The spin correlations and the finite-support endpoint normalizers converge under free exhaustion. For every fixed finite record, the partition ratios in (2) converge as well: each is a finite-edge exponential spin reweighting, with the indicated induced free graph. Local current limits therefore identify the tight perturbed record limit with the complete native record of the actual perturbed free state. In particular, its marked native component is finite almost surely at this fixed source scale.

The right side of (4) involves finitely many bounded occupation indicators. Hence (4) passes to these two actual infinite free-state laws. No Gaussian assertion for a source-scale finite box is used. The order is fixed \(N,F\), then outer free volume, then \(N\to\infty\). The possibly small \(m\) in (5) needs no uniform lower bound in \(N\).

## Defect estimate for the compact mass

Use now the nearest-neighbor critical Ising model on \(\mathbb Z^3\). Assume
\[
G_c(x)\le C(1+|x|)^{-p},
\qquad 1<p\le\frac32.
\tag{6}
\]
Fix nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\), let \(w_{N,x}=f(x/N)\), and suppose
\[
V_N(f)=\left\langle M_{w_N}^2\right\rangle_c
\ge c_fN^{6-p}.
\tag{7}
\]
The two-sided critical power law implies (6)–(7). Define the original physical defect and the reference scale by
\[
\delta_N(f)=
\frac{3V_N(f)^2-\langle M_{w_N}^4\rangle_c}{2V_N(f)^2},
\qquad
\chi_N=N^{3-p},
\qquad
d_N(f)=
\begin{cases}
\delta_N(f)^{1/4},&p<3/2,\\
[\delta_N(f)\log(2+N)]^{1/4},&p=3/2.
\end{cases}
\tag{8}
\]
Let \(D_N\subseteq\Lambda_{LN}\), with one fixed \(L<\infty\), and require \(F_N\subseteq E(D_N)\). All constants below may depend on \(f,L,p\) and the stated power constants, but not on \(N\) or the attenuation profile.

The independently reviewed native second-moment estimate implies
\[
\left(E_{Q_N}|S\cap D_N|\right)^4
\le
\frac{4\delta_N(f)|D_N|^2 B_{D_N}
\sum_{x\in D_N}P_N(x)^4}{V_N(f)^2},
\tag{9}
\]
where \(P_N(x)=\sum_yw_{N,y}G_c(x-y)\) is the source potential and \(B_{D_N}=\|(G_c(x-y)^2)_{x,y\in D_N}\|_{\rm op}\).

For clarity, the elementary estimates entering (9) are
\[
\sup_xP_N(x)\le C_f\chi_N,
\qquad |D_N|\le C_LN^3,
\qquad
B_{D_N}\le
\begin{cases}
C_LN^{3-2p},&p<3/2,\\
C_L\log(2+N),&p=3/2.
\end{cases}
\]
Together with (7), they give
\[
E_{Q_N}|S\cap D_N|\le C_{f,L}\chi_Nd_N(f).
\tag{10}
\]
This is the original critical native expectation. It follows either directly in that law or by fixed-\(N\) free exhaustion in (9), where the local mass is bounded by \(|D_N|\). No assertion about the defect of an independently chosen finite free box is required.

Set \(\varepsilon_N=\max_{e\in F_N}(1-s_e)\), with value zero for an empty set. Since the cubic degree is six, \(|\xi\cap F_N|\le3|S\cap D_N|\). Equations (4) and (10) prove the central estimate
\[
\boxed{\quad
\max\left\{
1-\frac{V'_N(f)}{V_N(f)},\
\|Q'_N-Q_N\|_{\rm TV}
\right\}
\le C_{f,L}\varepsilon_N\chi_N d_N(f).
\quad}
\tag{11}
\]
Both quantities on the left are at most one, so the bound can always be capped at one. It is uniform over all deterministic spatial profiles in the fixed macroscopic box.

More generally, every subsequent continuity conclusion uses only a deterministic bound \(E_{Q_N}|S\cap D_N|\le C\chi_N\widetilde d_N(f)\). Any independently justified such \(\widetilde d_N\) may replace \(d_N\) in (11)–(14) and in their thermal-window condition. Formula (8) supplies the explicit reviewed defect bound used here; the attenuation argument does not require that particular fourth-root exponent.

For original cross-source coefficients \(a_xb_y\), assume \(a\le A w_N\), \(b\le B w_N\), and \(V_N^{ab}\ge\kappa V_N(f)>0\). The original complete-record law then has density at most \(AB/\kappa\) relative to \(Q_N\). Applying (4) to that cross-source law and using (10) proves (11) with its own normalizer and native records, multiplied by this fixed domination constant.

## Full field law through the inherited coupling

Retain the same critical normalization \(c_N\) in both spin fields, with \(c_N^2V_N(f)\le C_f\). For example, under the two-sided power one may take \(c_N=N^{-(3-p/2)}\), or the prescribed inverse square root of a fixed positive normalization bump's critical variance. Let
\[
\Phi_N(g)=c_N\sum_xg(x/N)\sigma_x,
\qquad
\Phi'_N(g)=c_N\sum_xg(x/N)\sigma'_x.
\tag{12}
\]
For a fixed finite family of real smooth compactly supported tests dominated by \(f\), the [inherited FK source-envelope coupling](../../../critical-3d-ising-conformal-limit/work/near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit), applied to the actual ordered inhomogeneous couplings, gives
\[
\boxed{\quad
W_2\!\left(
\mathcal L((\Phi_N(g_j))_j),
\mathcal L((\Phi'_N(g_j))_j)
\right)^2
\le C_{f,(g_j),L}\varepsilon_N\chi_Nd_N(f).
\quad}
\tag{13}
\]
This step uses a spin coupling, not an identification of the spin configuration with a native-component record. Uniform Ising even-moment bounds for the dominating smear imply uniform integrability of every fixed polynomial, so the same condition transfers all mixed moments.

One can express the local field-law conclusion directly in a distribution space. Fix a smooth compactly supported cutoff \(\zeta\) and \(s>3/2\). The inherited squared-error calculation also holds for Hilbert-valued site coefficients: replace absolute values by norms and use the triangle inequality in the same envelope proof. Apply it in \(H^{-s}(\mathbb R^3)\) to
\[
h_{N,x}=c_N\zeta(x/N)\delta_{x/N}.
\]
The norm of \(\delta_z\) in this space is a finite constant independent of \(z\). Choose \(f\in C_c^\infty\), nonnegative, dominating that constant times \(|\zeta|\). Then the same argument gives a coupling with
\[
E\|\zeta\Phi_N-\zeta\Phi'_N\|_{H^{-s}}^2
\le C_{f,L}\varepsilon_N\chi_Nd_N(f).
\tag{14}
\]
This is an application of the inherited envelope method, not a separate FK construction.

Thus, if \(\varepsilon_N\chi_Nd_N(f)\to0\) for the required compact envelopes, the perturbed and critical fields have the same local distribution-valued limits. For the full tempered-distribution statement, the common power-envelope covariance bound supplies tightness, exactly as in the inherited near-critical theorem; compact tests identify the limits, with Schwartz tails controlled by that same bound. Corresponding mixed moments converge together. If a nonzero positive bump is used for variance normalization, (11) also makes the perturbed and critical normalizers asymptotically equal.

## Enlarged Gaussian-branch window

Without the defect factor, the augmented one-visit upper bound \(Q_N(x\in S)\le P_N(x)^2/V_N(f)\) gives \(E|S\cap D_N|\le C\chi_N\). Thus (4) already gives the unconditional compact window
\[
\varepsilon_N\chi_N\longrightarrow0.
\tag{15}
\]
The earlier [global thermal modulus](../../../critical-3d-ising-conformal-limit/work/near-critical-normalization.md#uniform-thermal-continuity-from-the-bubble-estimate) is another existing comparison. The gain in (11)–(14) is the additional original-defect factor for compact perturbations.

Suppose \(1<p<3/2\) and the original critically normalized field has a Gaussian moment limit, so \(\delta_N(f)\to0\) for each relevant nonnegative envelope. Put \(A_N=\varepsilon_N\chi_N\). For a fixed envelope, the continuity criterion is
\[
A_N\delta_N(f)^{1/4}\longrightarrow0.
\tag{16}
\]
It allows \(A_N\to\infty\). Equivalently, any attenuation satisfying
\[
\varepsilon_N=o\!\left(\chi_N^{-1}\delta_N(f)^{-1/4}\right)
\tag{17}
\]
preserves its normalized field law and complete native record in the senses above. For a countable determining family of compact envelopes, one may choose a single sufficiently slowly diverging \(A_N\) by a diagonal choice so that (16) holds for every envelope. Impose also \(A_N\le\chi_N^{1/2}\), if necessary, to retain divergence while ensuring \(\varepsilon_N=A_N/\chi_N\to0\). This supplies a common expanding thermal window for the full Gaussian field limit, without requiring a defect decay rate.

At \(p=3/2\), the condition is instead
\[
A_N[\delta_N(f)\log(2+N)]^{1/4}\longrightarrow0.
\tag{18}
\]
A Gaussian fourth-moment limit by itself says only \(\delta_N(f)\to0\); it does not imply \(\delta_N(f)\log N\to0\), nor an expanding window at this endpoint.

For a physical additive local energy penalty, use \(K'_e=\beta_c-\lambda_N a_e\) on \(F_N\), with \(0\le a_e\le1\) and \(\lambda_N\to0\). Its fractional high-temperature attenuation satisfies \(1-\tanh K'_e/\tanh\beta_c\le C\lambda_N\). The same conclusions therefore apply when \(\lambda_N\chi_Nd_N(f)\to0\). This specifies the actual nearest-neighbor coupling perturbation represented by the thermal window.

## Square-root corollary under a two-sided power bound

Added 2026-10-07. Impose the additional hypothesis
\[
c(1+|x-y|)^{-p}\le G_c(x,y)\le C(1+|x-y|)^{-p},
\qquad 1<p\le3/2.
\]
Retain the source, deterministic perturbation set, attenuation profile, and normalization conventions above. Define
\[
\widetilde d_N(f)=
\begin{cases}
\sqrt{\delta_N(f)},&1<p<3/2,\\
\sqrt{\delta_N(f)\log(2+N)},&p=3/2.
\end{cases}
\tag{19}
\]
The [native–augmented collision theorem](../../../critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md#square-root-native-mass), equation (15), gives
\[
E_{Q_N}|S\cap\Lambda_{LN}|
\le C_{f,L}\chi_N\widetilde d_N(f).
\tag{20}
\]
Its unit-box source support extends to every fixed compactly supported \(f\) by a fixed rescaling of \(N\); only constants change. The two-sided premise supplies the uniform lower source-potential bound used in that theorem. This corollary does not replace the earlier theorem under its weaker hypotheses (6)–(7).

Since \(F_N\subseteq E(D_N)\) and \(D_N\subseteq\Lambda_{LN}\), degree six gives \(|\xi\cap F_N|\le3|S\cap D_N|\). Equation (4) and (20) consequently imply
\[
\boxed{
\max\left\{
1-\frac{V'_N(f)}{V_N(f)},\
\|Q'_N-Q_N\|_{\rm TV}
\right\}
\le C_{f,L}\varepsilon_N\chi_N\widetilde d_N(f).
}
\tag{21}
\]
The unconditional mass bound preceding (15) permits replacing \(\widetilde d_N\) by \(\min\{1,\widetilde d_N\}\). The actual free-state passage is unchanged: fix \(N,F_N\), exhaust the free outer volumes, and only then let \(N\) grow. The density bound (5), with \(m=\prod_{e\in F_N}s_e>0\), identifies the tight perturbed record limit without any lower bound on \(m\) uniform in \(N\). The record remains the marked native parity component.

Under the common normalization \(c_N^2V_N(f)\le C_f\), the inherited ordered FK coupling gives, for \(|g_j|\le A_jf\),
\[
E\sum_j|\Phi_N(g_j)-\Phi'_N(g_j)|^2
\le C_{(A_j)}c_N^2[V_N(f)-V'_N(f)]
\le C\varepsilon_N\chi_N\widetilde d_N(f).
\tag{22}
\]
Thus (13)–(14), including their field-law and mixed-moment conclusions, hold with \(\widetilde d_N\). The existing envelope and tightness requirements remain in force. Original cross-source records use the same density domination as before, with factor \(AB/\kappa\) and envelope defect \(\delta_N(f)\).

Writing \(A_N=\varepsilon_N\chi_N\), the strict-range sufficient condition improves to
\[
A_N\sqrt{\delta_N(f)}\longrightarrow0,
\qquad\text{equivalently}\qquad
\varepsilon_N=o\!\left(\chi_N^{-1}\delta_N(f)^{-1/2}\right).
\tag{23}
\]
On a Gaussian moment branch, a single sufficiently slowly diverging \(A_N\) works for a countable determining family of envelopes; the cap \(A_N\le\chi_N^{1/2}\) remains available. At the endpoint the condition is
\[
A_N\sqrt{\delta_N(f)\log(2+N)}\longrightarrow0.
\tag{24}
\]
Gaussian convergence alone still does not imply \(\delta_N(f)\log N\to0\), so it does not establish an expanding endpoint window. Additive compact penalties have the corresponding sufficient condition \(\lambda_N\chi_N\widetilde d_N(f)\to0\). This corollary was independently audited in the [dated review supplement](../../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability-review.md#square-root-supplement); it does not identify the actual thermal crossover.

## Scope

The new finite comparison controls the original marked native parity record in total variation with the actual perturbed source normalizer retained. Combined with the reviewed native mass upper bound, it gives the explicit defect-dependent compact window and full-law transport above. It does not control a record that also contains all even current counts or independent background currents.

Stability for a diverging multiple of \(\chi_N^{-1}\) does not by itself contradict finite-range Gibbs structure. The existing offcritical susceptibility and slab-transmission bounds require larger attenuation before they certify macroscopic suppression, and the Gaussian hypothesis supplies no quantitative defect rate that closes that separation. Identifying the microscopic local energy with a limiting Wick-square mass insertion would be an additional theorem. No susceptibility-scale native growth, positive meeting probability, Gaussian exclusion, or conformal conclusion is established here.

The subsequent energy integrability theorem, with [independent review](../../../critical-3d-ising-conformal-limit-2/msg/native-energy-independence-review.md), combines the native estimate here with two-sided exponential control of bond energy. It strengthens the older CJN-free independence theorem by proving all mixed Schwartz energy/spin moment convergence and stability under small signed, spatially decaying thermal perturbations on the Gaussian branch. In that branch, the \(\chi_N\)-normalized bare-energy limit is independent of the spin field and cannot equal a nonconstant spin Wick square under bounded multiplicative renormalization. A diverging energy renormalization and a positive thermal response at a different scale remain outside that result. Its decaying-profile extension does not automatically extend the growing compact weakening window (17).
