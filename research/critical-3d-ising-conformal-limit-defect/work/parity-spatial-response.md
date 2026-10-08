# Spatial budget and source parity excess

Research date: 2026-10-08. The original four-source deficit has an exact physical bond identity, a global cubic-norm response budget, and a polynomial parity excess at its distant source pairs. The bond identity sharpens the upper response comparison; the spatial budget controls all physical edges, including those outside the thermal window. The distant source estimate still requires a separate transfer into the original collar.

The four prescribed nonnegative profiles, their independent source sums and normalization, the collar, and the cooling staircase are unchanged. The original notation and thermal path are fixed in [Parity control of the original thermal response](parity-response-control.md#original-quantity). Equations use prefixes Q, B, and S to distinguish the quartic identity, spatial budget, and source-pair proof. Each proof and its limiting qualification is retained below.

## Quartic identity

The original four-source observable gives an exact refinement of the [bond comparison](parity-response-control.md#parity-moment-and-bond-comparison). Its parity excess equals the complete physical response times \(G_e^3\), plus a nonnegative product of ordinary pair-energy covariances. This improves the comparison constant and identifies the extra positive term. The lower response bound extracted from that term is already contained in [Clock response and deletion comparison, equation (14)](clock-response-comparison.md#deletion-response); it is credited here, not asserted as a new lower estimate.

### Original normalization

Retain the four prescribed nonnegative profiles and all independent source sums. Let \(A_{i,R}=\sum_x w_{i,R}(x)>0\), \(A_R=\prod_i A_{i,R}\), and \(S_i=M_{i,R}/A_{i,R}\). With independent Ising replicas \(\sigma,\tau\), the original normalized clock source is

\[
F_R(\sigma,\tau)
=-\frac14\left[\prod_{i=1}^4 S_i(\sigma)+\prod_{i=1}^4 S_i(\tau)\right]
+\frac14\sum_{\substack{I\subset\{1,2,3,4\}\\|I|=2}}
\prod_{i\in I}S_i(\sigma)\prod_{j\notin I}S_j(\tau).
\tag{Q1}
\]

Indeed, \(e^{i\theta_x}=e^{i\pi/4}(\sigma_x-i\tau_x)/\sqrt2\); expanding the real part of the product of the four independently smeared factors gives (Q1). Its mean is \(\bar c_R=D_R/(2A_R)>0\), with the original \(D_R=-\operatorname{cum}(M_{1,R},M_{2,R},M_{3,R},M_{4,R})\).

For an edge \(e=uv\), put \(E_e(\sigma)=\sigma_u\sigma_v\), \(G_e=\langle E_e\rangle\), and

\[
\begin{gathered}
A_{ij,e}=\operatorname{Cov}(S_iS_j,E_e)\ge0,
\qquad \widetilde B_e=\sum_{\{ij\}\mid\{kl\}}A_{ij,e}A_{kl,e},\\
g_e(\theta)=\frac{E_e(\sigma)+E_e(\tau)}2,
\qquad h_e(\theta)=E_e(\sigma)E_e(\tau),\\
C_e=\operatorname{Cov}_{\rm clk}(F_R,g_e),\qquad
Q_e=\operatorname{Cov}_{\rm clk}(F_R,h_e).
\end{gathered}
\tag{Q2}
\]

The pairing sum has three terms. GKS and the original nonnegative weights give the displayed positivity of \(A_{ij,e}\).

### Exact positive remainder

Independence of the two Ising replicas and their common mean \(G_e\) give

\[
Q_e-2G_eC_e
=\mathbb E\left[F_R(\sigma,\tau)
(E_e(\sigma)-G_e)(E_e(\tau)-G_e)\right]
=\frac12\widetilde B_e\ge0.
\tag{Q3}
\]

To obtain the last equality, the two single-replica terms of (Q1) vanish because the centered factor in the other replica has mean zero. Each mixed term factors into \(A_{ij,e}A_{kl,e}/4\). The six subsets in (Q1) count each unordered pairing twice.

Let \(\Delta_e=\mathbb E_{\mu_{R,J}}p_up_v-G_e^4\) be the excess under the original positive source parity law. The existing exact identities \(\Delta_e=G_e^2Q_e/\bar c_R\) and \(\partial_{J_e}\log D_R=2C_e/\bar c_R\) now give

\[
\boxed{
\Delta_e
=G_e^3\partial_{J_e}\log D_R
+\frac{G_e^2\widetilde B_e}{2\bar c_R}
=G_e^3\partial_{J_e}\log D_R
+\frac{G_e^2 B_e}{D_R},}
\tag{Q4}
\]

where \(B_e=\sum_{\{ij\}\mid\{kl\}}\operatorname{Cov}(M_iM_j,E_e)\operatorname{Cov}(M_kM_l,E_e)=A_R\widetilde B_e\) is exactly the product term in the earlier deletion comparison. There is no change of source normalization in the second equality.

Consequently, whenever \(J_e>0\),

\[
\boxed{
\tanh(2J_e)\frac{\Delta_e}{G_e^2}
\le\partial_{J_e}\log D_R
\le\frac{\Delta_e}{G_e^3}.}
\tag{Q5}
\]

The lower inequality is the already proved doubled-character Gram comparison. The new upper inequality follows directly from (Q4) and needs no deleted-edge finite-energy constant. Wherever \(D_R>0\), it holds in every finite ferromagnetic graph and in the fixed-scale critical exhaustion with the original nonnegative source weights. Along the prescribed physical weakening, \(G_e\ge\tanh(\beta_c/2)>0\) on \(W_R\), so it is uniform there as well.

### Relation to the existing product lower bound

Combining (Q3) with \(Q_e\le2\coth(2J_e)C_e\) gives

\[
\partial_{J_e}D_R
\ge\frac{B_e}{\coth(2J_e)-G_e}
=\frac{\tanh(2J_e)}{1-G_e\tanh(2J_e)}B_e.
\tag{Q6}
\]

This is precisely the previously proved bound \(D_eQ_J\ge R_eB_e\) in the cited deletion comparison, with its notation \(Q_J=D_R\). Equation (Q4) adds its exact interpretation inside the positive parity law. In particular, it must not be counted as a new polynomial response floor.

The [source-pair parity floor](../msg/parity-source-pair-floor.md) gives a new polynomial excess at distant original source sites. Equations (Q4)--(Q6) concern a physical nearest-neighbor edge. Transferring that far excess to the original source-excluding collar remains a separate problem. Neither the positive remainder in (Q4) nor its determinant lower certificate supplies that transfer without an additional estimate.

## Global spatial budget

The original logarithmic bond-response field belongs to \(\ell^3\) on the entire cubic lattice, with a bound controlled by the actual entropy of its positive source parity law. The same bound controls the spatial field of pair-energy covariance products appearing in the exact quartic identity. At the critical endpoint,

\[
\left\|\bigl(\partial_{J_e}\log D_R\bigr)_{e\in E(\mathbb Z^3)}\right\|_3
\le C\log R,
\qquad
\left\|(B_{R,e})_{e\in E(\mathbb Z^3)}\right\|_3
\le CD_R\log R.
\tag{B1}
\]

These are global spatial bounds, including edges outside the thermal window. They yield a collective lower certificate for \(D_R\), but no polynomial collar response follows without a lower estimate for the covariance-product field. The source profiles, normalization, collar and staircase remain unchanged.

### Actual source and response field

Use the original source law and [thermal path](parity-response-control.md#original-quantity):

\[
J_e(s)=\beta_c-s\mathbf1_{W_R}(e),\qquad
0\le s\le\beta_c/2,
\qquad u(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)}.
\tag{B2}
\]

At one fixed parameter, write \(D_R>0\) for the original mixed fourth deficit, \(\bar c_R=D_R/(2A_R)\), \(\pi\) for the four-Ising vacuum parity law, and \(\mu_R\) for the positive source parity law. Its vacuum-conditional lift is \(\widehat\mu_R\), with reference \(\mathbb V\). Put

\[
h_R=D(\mu_R\Vert\pi)=D(\widehat\mu_R\Vert\mathbb V),\qquad
\eta_R=\log(1/\bar c_R),\qquad
0\le h_R\le\eta_R.
\tag{B3}
\]

The established source bounds are
\(\eta_R(0)\le6\log R+C\) at criticality and
\(\eta_R(u)=\eta_R(0)+L_R(u)\le CR+12\log R+C\) throughout (B2). The latter uses the actual fan support theorem; it is not replaced by a logarithmic cooled bound.

Enumerate every unoriented nearest-neighbor edge once. For \(e=uv\), define

\[
\begin{gathered}
G_e=\langle\sigma_u\sigma_v\rangle_J,\qquad
\ell_e=\partial_{J_e}\log D_R\ge0,\qquad
\Delta_e=\mathbb E_{\mu_R}p_up_v-G_e^4\ge0,\\
B_{R,e}=\sum_{\{ij\}\mid\{kl\}}
\operatorname{Cov}_J(M_{i,R}M_{j,R},\sigma_u\sigma_v)
\operatorname{Cov}_J(M_{k,R}M_{l,R},\sigma_u\sigma_v)\ge0.
\end{gathered}
\tag{B4}
\]

The sum has three unordered pairings, with the original independently smeared observables. The [exact quartic bond identity](../msg/parity-quartic-bond-identity.md) is

\[
\boxed{\Delta_e=G_e^3\ell_e+\frac{G_e^2B_{R,e}}{D_R}.}
\tag{B5}
\]

All physical edges, including those outside \(W_R\), have \(J_e\ge\beta_c/2\). Isolated-bond GKS comparison therefore gives
\(G_e\ge t_-:=\tanh(\beta_c/2)>0\) everywhere. Each derivative in (B4) is defined by its bounded local spin tilt; no simultaneous infinite coupling change is taken.

### Finite test field

For a nonnegative finitely supported edge field \(d\), use the critical endpoint matrix

\[
P(d)_{e\alpha,f\gamma}
=\sqrt{d_ed_f}\,G_c(x_e^\alpha,x_f^\gamma),\qquad
H(d)^2=\operatorname{Tr}P(d)^2,\qquad r(d)=\|P(d)\|_{\rm op}.
\tag{B6}
\]

The [replica-product score theorem](spatial-score-concentration.md#product-of-replica-bonds), applied under the actual source lift, gives

\[
\boxed{
0\le\sum_ed_e\Delta_e
\le2H(d)\sqrt{h_R}+r(d)h_R.}
\tag{B7}
\]

Indeed the centered product of the four Ising bond variables is \(p_up_v-G_e^4\), and its source-lift mean is exactly \(\Delta_e\). The theorem permits every finite support, shared endpoints, and the critically dominated background in (B2). No independence is required under the source lift.

The same spatial theorem supplies one constant \(C_{\rm sc}\), independent of the support and the source, such that

\[
H(d),r(d)\le C_{\rm sc}\|d\|_{3/2}.
\]

Set \(\Lambda(h)=C_{\rm sc}(2\sqrt h+h)\). The two useful finite-test consequences of (B5) and (B7) are

\[
\sum_ed_e\Delta_e\le\Lambda(h_R)\|d\|_{3/2},
\qquad
\frac1{D_R}\sum_ed_eG_e^2B_{R,e}
\le2H(d)\sqrt{h_R}+r(d)h_R.
\tag{B8}
\]

The second inequality retains the exact kernel norms and the true source entropy. The discarded term \(\sum_ed_eG_e^3\ell_e\) is nonnegative by the original response theorem.

### Finite duality and exhaustion

Let \(F\) be a finite edge set and choose \(d_e=\Delta_e^2\mathbf1_F(e)\). Every such coefficient is a deterministic quantity at the fixed background. If \(S_F=\sum_{e\in F}\Delta_e^3>0\), (B8) gives
\(S_F\le\Lambda(h_R)S_F^{2/3}\), hence \(S_F^{1/3}\le\Lambda(h_R)\). The zero case is immediate. Exhausting the countable edge set by finite \(F\), monotone convergence proves the actual global bound

\[
\boxed{
\|\Delta\|_{\ell^3(E)}
=\left\|G^3\ell+\frac{G^2B_R}{D_R}\right\|_{\ell^3(E)}
\le\Lambda(h_R).}
\tag{B9}
\]

This argument establishes summability rather than presupposing it when optimizing a test field. It uses only finite-support concentration before the monotone exhaustion.

Both summands inside the norm are nonnegative. Consequently

\[
\boxed{
\|\ell\|_3\le t_-^{-3}\Lambda(h_R),\qquad
\|B_R\|_3\le D_Rt_-^{-2}\Lambda(h_R).}
\tag{B10}
\]

There is also the joint budget
\(\sum_eG_e^9\ell_e^3+D_R^{-3}\sum_eG_e^6B_{R,e}^3\le\Lambda(h_R)^3\), since \((x+y)^3\ge x^3+y^3\) for nonnegative \(x,y\). Substituting \(h_R(0)\le6\log R+C\) proves (B1). At a cooled parameter the valid allowance remains \(\Lambda(h_R(u))\le\Lambda(\eta_R(u))\), with both the actual loss and the separate fan cap retained.

### Collective lower certificate

For \(h_R>0\), the exact finite-test inequality yields

\[
\boxed{
D_R\ge
\sup_{\substack{d\ge0,\ d\ne0\\\operatorname{supp}d\text{ finite}}}
\frac{\sum_ed_eG_e^2B_{R,e}}
{2H(d)\sqrt{h_R}+r(d)h_R}
\ge\frac{\|G^2B_R\|_3}{\Lambda(h_R)}.}
\tag{B11}
\]

To verify the second inequality, optimize the \(\ell^{3/2}\) upper envelope for its denominator. On a finite set \(F\), put \(b_e=G_e^2B_{R,e}\) and choose \(d_e=b_e^2\mathbf1_F(e)\). Its numerator is \(\sum_F b_e^3\), and \(\|d\|_{3/2}=(\sum_Fb_e^3)^{2/3}\). Their ratio gives \(\|b\mathbf1_F\|_3/\Lambda(h_R)\); exhaust only after this finite optimization. If \(h_R=0\), (B7) forces every \(\Delta_e=0\), so (B5) forces \(\ell_e=B_{R,e}=0\); the divided certificate is unnecessary.

At criticality, (B11) in particular gives

\[
D_R\ge\frac{c}{\log R}\|B_R\|_3
\qquad\text{for all sufficiently large }R.
\tag{B12}
\]

The spatial norm collects many probes. If comparable covariance products occupy \(N\) bonds, it is of order \(N^{1/3}\) times their common size; this can improve a single-bond certificate when that spread is established. No lower bound for \(\|B_R\|_3\), or for such a spread in the original collar, is proved here. The pointwise product lower inequality itself remains the previously proved deletion comparison.

### Spatial consequence and scope

For any \(\lambda>0\), (B10) gives a bound on the number of strongly responding physical bonds in the entire lattice:

\[
\boxed{
\#\{e:\ell_e>\lambda\}
\le\frac{t_-^{-9}\Lambda(h_R)^3}{\lambda^3}.}
\tag{B13}
\]

At criticality this is \(C(\log R)^3/\lambda^3\), independent of the volume used to inspect the bonds. For a finite edge set \(F\), Hölder also gives \(\sum_{e\in F}\ell_e\le |F|^{2/3}t_-^{-3}\Lambda(h_R)\). Applied to \(W_R\), it recovers the earlier \(CR^2\log R\) critical full-window allowance; (B9) is the stronger global spatial statement behind that finite-set bound.

Every source scale and cooling parameter is fixed while the finite-test argument is applied and exhausted. The actual Gibbs and source-parity laws are already defined at that stage. No new infinite Gibbs tilt, field law, or interchange with \(R\to\infty\) is used.

## Source-pair floor

The unchanged positive source parity law has a polynomial total excess of parity correlations between the first and second original source supports. The proof retains the full prescribed source mixture and uses only the exact clock algebra, GKS, and the standing critical propagator bounds. This is a source-pinned moment bound. It does not yet transfer that excess to a nearest-neighbor bond in the source-excluding collar.

### Statement

Keep the original profiles, normalization, and notation of [Parity control of the original thermal response](parity-response-control.md). Write

\[
S_{i,R}=\{x:f_i(x/R)>0\},\qquad
\rho_{i,R}(x)=\frac{f_i(x/R)}{\sum_yf_i(y/R)},\qquad
\omega_R(\boldsymbol x)=\prod_{i=1}^4\rho_{i,R}(x_i).
\tag{S1}
\]

All source sets are finite and disjoint, with \(|S_{i,R}|\le CR^3\). Their mutual distances are of order \(R\), and their union has diameter at most \(CR\). For the actual critical source and vacuum parity laws, define the far-pair excess

\[
\Delta_R(a,b)=\mathbb E_{\mu_R}p_ap_b-G_c(a,b)^4\ge0.
\tag{S2}
\]

Then, for all sufficiently large \(R\),

\[
\boxed{
\sum_{a\in S_{1,R}}\sum_{b\in S_{2,R}}\Delta_R(a,b)\ge cR^{-4},
\qquad
\max_{a\in S_{1,R},\ b\in S_{2,R}}\Delta_R(a,b)\ge cR^{-10}.}
\tag{S3}
\]

The inverse-propagator weighting gives the stronger scale-independent statement

\[
\boxed{
\sum_{a\in S_{1,R},\,b\in S_{2,R}}
\frac{\Delta_R(a,b)}{G_c(a,b)^2}
\ge1-\tanh^2(6\beta_c)>0.}
\tag{S3a}
\]

The unweighted sum in (S3) is a choice of probe observable. The source law \(\mu_R\) still contains all four original independent smearing weights. No source profile, thermal window, or staircase is changed.

### Source-pinned identity

The argument first works at an arbitrary ferromagnetic coupling field in finite free volume. For four distinct marks \(a,b,c,d\), let

\[
\begin{gathered}
f_{abcd}(\theta)=\cos(\theta_a+\theta_b+\theta_c+\theta_d),
\qquad c_{abcd}=\langle f_{abcd}\rangle_{\rm clk},\\
H=\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle,
\qquad A=G_{ab}G_{cd},\quad B=G_{ac}G_{bd},\quad C=G_{ad}G_{bc}.
\end{gathered}
\tag{S4}
\]

The two-Ising representation of one clock copy gives

\[
c_{abcd}=\frac{A+B+C-H}{2},
\qquad
\left\langle\cos(-\theta_a-\theta_b+\theta_c+\theta_d)\right\rangle_{\rm clk}
=\frac{H-A+B+C}{2}=B+C-c_{abcd}.
\tag{S5}
\]

For example, use \(e^{i\theta_x}=e^{i\pi/4}(\sigma_x-i\tau_x)/\sqrt2\) with independent Ising replicas and expand the real part. Put \(h_{ab}(\theta)=\cos(2\theta_a+2\theta_b)\). Every clock angle is a multiple of \(\pi/2\), so

\[
h_{ab}f_{abcd}=\cos(-\theta_a-\theta_b+\theta_c+\theta_d),
\qquad \langle h_{ab}\rangle_{\rm clk}=G_{ab}^2.
\tag{S6}
\]

GKS gives \(H\ge A\), hence \(B+C\ge2c_{abcd}\). Combining (S5)–(S6) proves the exact identity and lower bound

\[
\boxed{
\operatorname{Cov}_{\rm clk}(f_{abcd},h_{ab})
=B+C-(1+G_{ab}^2)c_{abcd}
\ge(1-G_{ab}^2)c_{abcd}.}
\tag{S7}
\]

No comparison between a nearest-neighbor response and a nonlocal response is used here.

### Original mixture

For each source tuple, \(c_{\boldsymbol x}\ge0\) by clock positivity. At the original critical endpoint, the positive normalization \(\bar c_R=\sum_{\boldsymbol x}\omega_R(\boldsymbol x)c_{\boldsymbol x}\) permits the posterior source-tuple probability

\[
\nu_R(\boldsymbol x)
=\frac{\omega_R(\boldsymbol x)c_{\boldsymbol x}}{\bar c_R},
\qquad
\nu_R^{12}(a,b)=\sum_{c,d}\nu_R(a,b,c,d).
\tag{S8}
\]

This probability is an accounting device for the existing mixture, not a replacement for its weights. For a fixed probe pair \((a,b)\in S_{1,R}\times S_{2,R}\), Ginibre positivity makes every source-tuple contribution to \(\operatorname{Cov}_{\rm clk}(F_R,h_{ab})\) nonnegative. Retain just the tuples whose first two coordinates equal the probe pair, and apply (S7). The actual parity moment identity then gives

\[
\begin{aligned}
\Delta_R(a,b)
&=\frac{G_{ab}^2}{\bar c_R}
\operatorname{Cov}_{\rm clk}(F_R,h_{ab})\\
&\ge G_{ab}^2(1-G_{ab}^2)\nu_R^{12}(a,b).
\end{aligned}
\tag{S9}
\]

Equation (S9) is the useful finite-volume statement whenever \(\bar c_R>0\), with all quantities at that volume and coupling field.

At criticality, the standing pointwise lower bound \(G_c(a,b)\ge c(1+\|a-b\|_\infty)^{-2}\) gives \(G_c(a,b)^2\ge cR^{-4}\) on the original source pairs. For distinct sites, the one-site conditional mean gives the volume-uniform bound

\[
G_{ab}\le g_*:=\tanh(6\beta_c)<1.
\tag{S10}
\]

Indeed, condition \(\sigma_a\) on every other spin and bound the absolute value of its conditional mean by \(\tanh(6\beta_c)\). Dividing (S9) by \(G_{ab}^2\) and summing gives (S3a) directly. Summing (S9) itself and using \(\sum_{a,b}\nu_R^{12}(a,b)=1\) proves the first inequality in (S3). The support cardinality bound proves the second. The standing critical lower estimate is the same one already used in [the original four-source normalization](fourth-monotone-response.md#four-source-normalization).

All finite-volume algebra passes through fixed-scale free exhaustion before division by the positive limiting \(\bar c_R\). The original supports and probe sums are finite at that fixed scale. No uniform lower propagator estimate near arbitrary finite-volume boundaries is asserted.

### Probe with the original pair weights

A weaker bound also holds if the probe is averaged with the original normalized first-two profile weights:

\[
\boxed{
\sum_{a,b}\rho_{1,R}(a)\rho_{2,R}(b)\Delta_R(a,b)
\ge cR^{-14}.}
\tag{S11}
\]

To see this, write \(v_{ab}=\rho_{1,R}(a)\rho_{2,R}(b)\) and \(k_{ab}=\sum_{c,d}\rho_{3,R}(c)\rho_{4,R}(d)c_{abcd}\). The existing critical source-star bound gives \(c_{abcd}\ge cR^{-6}\), hence \(k_{ab}\ge cR^{-6}\), uniformly on original source tuples. Meanwhile (S5) and \(H\ge A\) give \(c_{abcd}\le(B+C)/2\). The standing upper propagator bound and the separation of the source supports therefore imply \(\bar c_R\le CR^{-2}\). Consequently (S9) yields

\[
\begin{aligned}
\sum_{a,b}v_{ab}\Delta_R(a,b)
&\ge cR^{-4}\frac{\sum_{a,b}v_{ab}^2k_{ab}}{\bar c_R}\\
&\ge cR^{-8}\sum_{a,b}v_{ab}^2
\ge cR^{-14},
\end{aligned}
\tag{S12}
\]

where the last step is Cauchy–Schwarz and \(|S_{1,R}\times S_{2,R}|\le CR^6\).

### Transfer gap

The existing bond comparison concerns \(\Delta_R(u,v)\) for nearest-neighbor \(uv\), with a strictly positive physical edge coupling. Equations (S3) and (S11) concern distant source pairs. Applying that bond comparison to an absent long edge is unjustified: its local comparison constants degenerate as the inserted edge coupling tends to zero.

A sufficient new input would be, for an original collar cut \(B_R\), an inequality of the form

\[
\sum_{a\in S_{1,R},\,b\in S_{2,R}}\Delta_R(a,b)
\le CR^k\sum_{e\in B_R}\Delta_R(e)
\tag{S13}
\]

with a fixed finite exponent \(k\). Such an estimate would combine with (S3) and the existing nearest-neighbor comparison to give a polynomial actual collar response. Equation (S13) has not been proved here.

Positivity of all Walsh excesses and finite energy alone do not provide this transfer. On three parity sites in a path, let \(\pi\) be independent fair spins and let \(d\mu/d\pi=1+\varepsilon p_1p_3\), with \(0<\varepsilon<1\). Both measures have uniform positive one-site conditional probabilities; every Walsh-moment excess is nonnegative. Yet the sole nonzero excess is \(\Delta(1,3)=\varepsilon\), while \(\Delta(1,2)=\Delta(2,3)=0\). This is an abstract obstruction to an inference from those properties alone, not a counterexample for the original Ising source law. A current, backbone, or Markov transfer must use additional structure of that law.

The source-pinned identity (S7) itself explains the caution: multiplying by a parity probe at two source sites reverses their clock charges locally. A polynomial excess of this probe does not by itself quantify where the original source free energy responds to physical coupling changes.

## Transport limitation

The positive results above do not prove a polynomial nearest-neighbor response in the source-excluding collar. Three complete companion proofs specify the limitations of the tested routes.

The [determinant transfer proof](../msg/parity-pair-determinant-transfer.md) gives the actual current identity underlying the lower certificate \(\operatorname{Cov}(\sigma_a\sigma_b,\sigma_u\sigma_v)\ge|G_{au}G_{bv}-G_{av}G_{bu}|\), with its full independent smearing and covariance-product consequence. Its separate Newton-kernel calculation shows that the stated propagator envelopes and source separation alone do not prevent the determinant product from vanishing. That continuum diagnostic does not replace the lattice Ising kernel or the original profiles.

The [comparison-law obstruction](../msg/parity-moment-transport-obstruction.md) constructs laws over the actual parity vacuum with the original posterior source weights. They retain the source-pair lower anchors, exact latent source-quartet moment, every nonnegative Walsh excess, and likelihood \(1\pm CR^{-2}\) with entropy \(O(R^{-4})\), while all physical nearest-neighbor excesses vanish. Its equation (22) proves that the entire parity marginal outside the source supports is exactly the vacuum marginal, by conditional Walsh cancellation and the tower property. Thus vacuum parity-site limits supported away from the sources do not by themselves provide the missing transport. These are comparison laws, not the actual Gram source law; no failure of an actual-source transport theorem is claimed.

The earlier [isolation ensemble cap](../msg/parity-isolation-ensemble-cap.md) bounds the coarse uniform tree certificates at criticality. The stronger [exact tree sector budget](parity-tree-sector-budget.md) now retains the full exterior normalizer and sums every exact isolated two-hub tree sector: \(\mathcal I_R^{\mathrm{tree}}(u)\le Ce^{-cR}\delta_R(u;W_R)\) throughout the original cooling path. Its proof adds boundary features while preserving a recoverable component of feature-one edges, so no tree count or exterior-ratio bound is needed. The exact source-fan ensemble likewise captures at most an exponentially small fraction of \(\bar c_R\). These bounds concern the specified isolated sectors; they do not bound the actual response exponentially or cover richer ensembles that include additional incident features in their defining sectors.

The [charged-leg response theorem](parity-charged-leg-response.md) supplies a nonisolated alternative: three full-kernel trials cancel their signed overlaps into an ordinary leg response, preserving all four original independent weights. Their actual normalized certificate has integral at least \(cR^{-6}\) on the unchanged staircase and captures at least \(cR^{-7}\) of the integrated logarithmic response. Its critical spatial inequality still contains the ordinary two-leg response sum; the polynomial integrated result does not establish a polynomial critical-endpoint collar floor.

## Review

The exact quartic and source-pair proofs were completely audited in [the source-transport review](../msg/parity-source-transport-review.md). The comparison-law proof, including its outside-source marginal addition, and the determinant proof have separate sections in that same review. The complete global-budget source passed [its independent review](../msg/parity-spatial-response-budget-review.md); the isolation cap passed [its separate review](../msg/parity-isolation-ensemble-review.md). The reviewed mathematical sources remain [quartic identity](../msg/parity-quartic-bond-identity.md), [spatial response budget](../msg/parity-spatial-response-budget.md), and [source-pair floor](../msg/parity-source-pair-floor.md).

The research lead proposed the weighted covariance-product consequence of the exact bond identity. The bulk-bridge lane derived its global cubic-norm duality, finite optimizing fields, and spatial counting consequence. This canonical consolidation and its single scoped pointer passed the [independent correspondence audit](../msg/parity-spatial-response-integration-review.md). No nonzero continuum fourth amplitude, improved collar lower floor, or altered cooling staircase is asserted.
