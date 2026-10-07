# A normalized defect response with four smooth bulk legs

Research date: 2026-10-08. The model is the homogeneous zero-field nearest-neighbor Ising model, with the prescribed critical free state used after the thermodynamic limit. A sign-flipped auxiliary bond is used only as a response measurement. No scaling limit, critical exponent, or conformal assumption enters the finite identities and inequalities below.

## Result

There is a genuine lower comparison between a fourth cumulant with four separately smeared bulk legs and the normalized covariance response to one microscopic sign flip. It follows from a recent primary-source random-current deletion argument, not from an inference that a positive defect response is itself non-Gaussian. Its coefficient is bounded and explicit. A finite-window dilution version sums such responses and retains an explicit propagator error, without a global defect partition-ratio factor.

The one-bond witness is quantitatively too small at the target normalization: for every fixed \(\Delta\in(1/2,1)\), it is \(O(a^{4-4\Delta})\), uniformly in the bond position, and hence tends to zero. The collective inequality does not yet provide a positive critical-scale lower bound. This note supplies the exact normalized interface and its actual error estimate, rather than assuming that missing lower bound.

## Source and convention

The pointwise input is Liu–Panis–Slade, [The torus plateau for the high-dimensional Ising model, arXiv:2405.17353v2](https://arxiv.org/pdf/2405.17353v2), Appendix B, especially (B.19), (B.34), and (B.35). Although the paper's principal non-Gaussian theorem concerns \(d>4\) and finite periodic volume, these pointwise steps use only finite zero-field ferromagnetic currents, cluster deletion, switching, and GKS. Translation invariance first enters the subsequent spatial summation. Their finite-graph scope and coefficients were checked separately in [bulk-nongaussian-literature.md](../msg/bulk-nongaussian-literature.md).

Work first on a finite connected free graph \(G=(V,E)\) with dimensionless couplings \(K_e\ge0\), and Gibbs exponent \(\sum_eK_e\sigma_{\partial e}\). Write

\[
G(x,y)=\langle\sigma_x\sigma_y\rangle,
\qquad E_e=\sigma_u\sigma_v\quad(e=\{u,v\}),
\]

and let \(M_i=\sum_xw_i(x)\sigma_x\), \(i=1,2,3,4\), for finite nonnegative weights with **pairwise disjoint supports**. This restriction is imposed throughout the deletion and dilution comparisons below, so every source tuple in their expansion has four distinct vertices. Define

\[
\mathfrak D=-\kappa(M_1,M_2,M_3,M_4)\ge0,
\qquad F_i(z)=\langle M_i\sigma_z\rangle.
\tag{1}
\]

The sign in (1) is the ordinary ferromagnetic Lebowitz inequality, summed with nonnegative coefficients. Every source normalization is included in the weights \(w_i\) and held fixed while a coupling is changed.

The current proof is first made with strictly positive couplings on the connected graph, so every two-source normalization used below is nonzero. Degenerate zero-coupling cases follow by continuity of finite spin expectations and of the final finite spin-only bounds.

## One-bond lower comparison

For \(e=\{u,v\}\), write \(\langle\cdot\rangle^{e,0}\) for the law with that coupling deleted, and \(\langle\cdot\rangle^{e,-}\) for the law with \(K_e\) replaced by \(-K_e\). Define the changes in the two *smooth* legs by

\[
\Delta_e^0 C_{34}
=\langle M_3M_4\rangle-\langle M_3M_4\rangle^{e,0},
\qquad
\Delta_e^- C_{34}
=\langle M_3M_4\rangle-\langle M_3M_4\rangle^{e,-}.
\tag{2}
\]

Then

\[
\boxed{\quad
\mathfrak D\ge
[F_1(u)F_2(u)+F_1(v)F_2(v)]\,\Delta_e^0 C_{34}.
\quad}
\tag{3}
\]

There is no fused-leg substitution on the left of (3): it is the cumulant of exactly the four original linear spin sums.

Here is the proof with the normalization retained. For four distinct sites \(x_1,x_2,x_3,x_4\), let \(\mathbb P^{x_1x_2,\varnothing}\) be the product of two normalized positive-current measures with those source sets. Let \(\mathcal C\) be the component of \(x_1\) in their union. The source normalization in this measure is \(Z_{\{x_1,x_2\}}Z_\varnothing\), with the same current partition functions that give \(G(x_1,x_2)=Z_{\{x_1,x_2\}}/Z_\varnothing\).

Cluster peeling and switching give the deletion comparison

\[
-\frac12U_4(x_1,x_2,x_3,x_4)
\ge G(x_1,x_2)\,
\mathbb E^{x_1x_2,\varnothing}
\left[\mathbf1_{\{\mathcal C\cap\{u,v\}\ne\varnothing\}}
\big(G(x_3,x_4)-G^{e,0}(x_3,x_4)\big)\right].
\tag{4}
\]

This means deleting \(e\) exactly when at least one of its endpoints belongs to \(\mathcal C\); otherwise no edge is deleted. The switching identity further gives, for either endpoint \(z\in\{u,v\}\),

\[
G(x_1,x_2)\,
\mathbb P^{x_1x_2,\varnothing}(z\in\mathcal C)
=G(x_1,z)G(z,x_2).
\tag{5}
\]

The union probability is at least half the sum of the two endpoint probabilities. Substitute (5) into (4), multiply by the four nonnegative source weights, and sum. The \((x_1,x_2)\) and \((x_3,x_4)\) sums factor, proving (3). This also proves the slightly stronger bound with \(2\max\{F_1(u)F_2(u),F_1(v)F_2(v)\}\) instead of their sum, but the symmetric version is convenient.

## Exact sign-flip normalization

Let \(t=\tanh K_e\) and \(g_e=G(u,v)\). Binary-spin reweighting, with every \(M_i\) unchanged, gives

\[
\Delta_e^0 C_{34}
=\frac{t}{1-tg_e}\operatorname{Cov}(M_3M_4,E_e),
\]

\[
\Delta_e^- C_{34}
=\frac{\tanh(2K_e)}{1-\tanh(2K_e)g_e}
\operatorname{Cov}(M_3M_4,E_e).
\tag{6}
\]

These changes are nonnegative, since the common covariance is nonnegative by GKS. Hence, for \(K_e>0\),

\[
\Delta_e^0 C_{34}=\gamma_e\Delta_e^- C_{34},
\qquad
\gamma_e=\frac{1+t^2-2tg_e}{2(1-tg_e)},
\qquad
\frac{1-t}{2}\le\gamma_e\le\frac12.
\tag{7}
\]

The interval follows from \(t\le g_e\le1\), obtained by ferromagnetic coupling monotonicity, and the fact that \(\gamma_e\) decreases with \(g_e\). Combining (3) and (7) proves the promised literal-defect comparison:

\[
\boxed{\quad
\mathfrak D\ge\gamma_e
[F_1(u)F_2(u)+F_1(v)F_2(v)]\,
\Delta_e^- C_{34}.
\quad}
\tag{8}
\]

For a bulk bond at criticality, \(K_e=\beta_c\) and \(\gamma_e\ge(1-\tanh\beta_c)/2>0\). The normalized auxiliary law in (2) is precisely a single flipped coupling, equivalently an elementary closed twist loop. Its local partition ratio is

\[
q_e^{\rm bulk}=\langle e^{-2K_eE_e}\rangle
=\cosh(2K_e)-\sinh(2K_e)g_e,
\]

so (6) can also be read as

\[
\operatorname{Cov}(M_3M_4,E_e)
=\frac{q_e^{\rm bulk}}{\sinh(2K_e)}\Delta_e^-C_{34}.
\tag{9}
\]

This \(q_e^{\rm bulk}\) is a bulk single-bond ratio, not the straight-line bulge normalization \(q\). No global sheet normalization has been divided out or discarded.

## A diluted finite bond window

There is a collective version of (3) that explicitly records the interaction error between different deleted edges. Fix a finite set \(\mathcal E\subset E\). For \(e=\{u_1,u_2\}\), \(f=\{v_1,v_2\}\), put \(\bar1=2\), \(\bar2=1\), and define

\[
\begin{aligned}
\mathsf P_{12}(e,f)
&=\sum_{i,j=1}^2G(u_i,v_j)
\big[F_1(u_i)F_2(v_j)+F_2(u_i)F_1(v_j)\big],\\
\mathsf Q_{34}(e,f)
&=\sum_{i,j=1}^2G(u_{\bar i},v_j)
\big[F_3(u_i)F_4(v_{\bar j})+F_4(u_i)F_3(v_{\bar j})\big].
\end{aligned}
\tag{10}
\]

All entries here are normalized original-background two-point functions. Write

\[
\begin{aligned}
A_{\mathcal E}
&=\frac12\sum_{e=\{u,v\}\in\mathcal E}K_e
\big[F_1(u)F_2(u)+F_1(v)F_2(v)\big]
\operatorname{Cov}(M_3M_4,E_e),\\
B_{\mathcal E}
&=\sum_{\substack{e,f\in\mathcal E\\e\ne f}}
K_eK_f\,\mathsf P_{12}(e,f)\mathsf Q_{34}(e,f).
\end{aligned}
\tag{11}
\]

The second sum is over ordered pairs of distinct edges. For every \(p\in[0,1]\),

\[
\boxed{\quad
\mathfrak D\ge2pA_{\mathcal E}-2p^2B_{\mathcal E}.
\quad}
\tag{12}
\]

For \(B_{\mathcal E}>0\), the exact maximum of the right side of (12) over \(p\in[0,1]\) is \(2A_{\mathcal E}-2B_{\mathcal E}\) when \(B_{\mathcal E}\le A_{\mathcal E}/2\), and \(A_{\mathcal E}^2/(2B_{\mathcal E})\) otherwise. In the first case that maximum is at least \(A_{\mathcal E}\). Thus a convenient coarser consequence is

\[
\mathfrak D\ge
\min\left\{A_{\mathcal E},
\frac{A_{\mathcal E}^2}{2B_{\mathcal E}}\right\}.
\tag{13}
\]

If \(B_{\mathcal E}=0\), (12) gives \(\mathfrak D\ge2A_{\mathcal E}\). Every quantity in (11)–(13) is of degree four in the source weights, so dividing by a common fourth-order normalization preserves the comparison without introducing extra powers of that normalization.

To verify (12), retain each edge of \(\mathcal E\) independently with probability \(p\), independently of the two currents in (4). Delete only retained edges incident to the source component. Interpolate their couplings from zero to their original values. The first-order term at the original coupling is bounded below using (5), and averages to \(pA_{\mathcal E}\).

For the remainder, differentiate the energy covariance once more. The diagonal repeated-edge term has the exact sign

\[
\kappa(\sigma_{x_3}\sigma_{x_4},E_e,E_e)
=-2\langle E_e\rangle
\operatorname{Cov}(\sigma_{x_3}\sigma_{x_4},E_e)\le0.
\tag{14}
\]

It may therefore be omitted from an upper bound on that remainder. This binary-spin cancellation is what makes the error quadratic in \(p\), rather than linear. For distinct edges, (B.34) bounds the triple covariance by twice a sum of three propagators. Its factor two cancels \(\int_0^1\theta\,d\theta=1/2\) from the interpolation remainder. The two-edge visitation estimate (B.35), which has no factor two, bounds the normalized current probability by its own three-propagator sum. Contracting these two sums with the four source weights gives exactly \(\mathsf P_{12}\) and \(\mathsf Q_{34}\) in (10). Averaging the distinct-edge inclusion event gives \(p^2\), proving (12).

The original ferromagnetic propagators bound the ones in every weakened intermediate graph by GKS. This is why no unknown reweighted current normalization enters (10)–(12). The proof uses the finite-graph pointwise ingredients, not the torus susceptibility theorem as an unlocalized substitute.

## Critical state and smooth tests

Take four nonnegative \(f_i\in C_c^\infty(\mathbb R^3)\) with pairwise disjoint compact supports, and set

\[
M_{a,i}=b_a\sum_{x\in\mathbb Z^3}f_i(ax)\sigma_x,
\qquad b_a>0.
\tag{15}
\]

This is a finite spin sum for every fixed mesh \(a\). Reflection-related legs are included by choosing two supports in an open half-space and reflecting them to two disjoint supports on the other side. All four sums retain the same reference normalization \(b_a\) throughout a response measurement.

For fixed \(a\), a chosen bond or a finite window \(\mathcal E_a\) fits inside sufficiently large free boxes. The coefficients and expressions in (3), (6)–(12) are finite-spin expectations or finite sums of products of them. Critical uniqueness and the bounded finite-defect reweighting theorem therefore pass these inequalities to the prescribed infinite-volume free state. Pass (12) at each \(p\) first and then optimize to obtain (13), so no continuity of a quotient at \(B_{\mathcal E}=0\) is assumed. No limit of an entire random-current component or an infinite-plane deletion event is needed. Only after that passage is \(a\downarrow0\) considered.

At the target normalization \(b_a=c_0a^{3-\Delta}\), for \(0<a\le1\), the infrared estimate gives

\[
\sup_zF_{i,a}(z)
\le C_i a^{1-\Delta}.
\tag{16}
\]

Indeed, uniformly in \(z\), \(\sum_xf_i(ax)/(1\vee\|x-z\|_\infty)=O(a^{-2})\); multiply by \(b_a\). This estimate includes the diagonal contribution \(G(x,x)=1\).

Lebowitz also gives, for every bond,

\[
0\le\operatorname{Cov}(M_{a,3}M_{a,4},E_e)
\le F_{3,a}(u)F_{4,a}(v)+F_{3,a}(v)F_{4,a}(u).
\tag{17}
\]

Since \(t/(1-tg_e)\le t/(1-t)\) is bounded at \(K_e=\beta_c\), equations (3), (6), and (16)–(17) show that the entire right side of the one-bond comparison satisfies

\[
0\le
[F_{1,a}(u)F_{2,a}(u)+F_{1,a}(v)F_{2,a}(v)]
\Delta_e^0C_{34}
\le C a^{4-4\Delta}.
\tag{18}
\]

Thus for every \(\Delta<1\) requested in the problem, a single microscopic defect cannot make this witness stay positive under mesh refinement, even if its position depends on \(a\). Equation (18) is an upper bound on the **particular lower-bound witness**, not an upper bound on \(\mathfrak D\) itself. It does not prove Gaussianity.

## Planar-window error estimate

The window comparison has a useful bound adapted to a macroscopic planar branch patch. Suppose \(\mathcal E_a\) consists of bonds crossing a coordinate plane, with transverse centers in a fixed bounded macroscopic patch. Then \(|\mathcal E_a|=O(a^{-2})\), and the endpoint multiplicity per plane site is bounded. For bonds whose transverse centers are at lattice distance \(r\), (2) of [critical-modulus.md](critical-modulus.md) and (16) give

\[
\mathsf P_{12}(e,f)\mathsf Q_{34}(e,f)
\le\frac{C a^{4-4\Delta}}{(1\vee r)^2}.
\]

The sum of \((1\vee r)^{-2}\) over a two-dimensional patch of diameter \(O(a^{-1})\), at one fixed edge, is \(O(\log(2/a))\). Therefore

\[
\boxed{\quad
0\le A_{\mathcal E_a}\le C a^{2-4\Delta},
\qquad
0\le B_{\mathcal E_a}\le C a^{2-4\Delta}\log(2/a).
\quad}
\tag{19}
\]

The first inequality uses (17) bond by bond; the second retains the two spatial propagators between distinct window edges. These estimates are unconditional for the actual critical model at the displayed source normalization. They control the error but provide no lower bound on \(A_{\mathcal E_a}\). In particular (19) alone must not be substituted into (13) as though an upper bound for its numerator were a lower bound.

The leading term \(A_{\mathcal E}\) is a weighted sum of exact normalized local flip responses, by (9). What remains missing is a collective lower estimate for that weighted response relative to its explicit interaction error. A planar sign-flip geometry does not by itself supply it; deleting only those bonds hit by a source current is not the same operation as deleting the entire separating plane.

A subsequent [source-window calculation](collective-response-transfer.md) proves an unconditional lower bound for specified windows: \(A_{\mathcal E_{a,3}}\ge ca^{6-4\Delta}\) when the window contains all bonds incident to the third smooth source, and \(A_{\mathcal P_a}\ge ca^{7-4\Delta}\) for at least one mesh-dependent planar subwindow. The proof controls the local thermal derivative by conditioning on the exterior FK clusters. That selected plane may meet the third source and is not a prescribed separating plane. The explicit fourth-cumulant lower bounds obtained after the error estimate still vanish; this statement does not bound the actual optimized witness from above. The same note retains a stronger, credited source-star lower bound with all four smooth legs.

## What folding does and does not add

The spatial allocation law gives an exact additional identity for homogeneous reflection-related fields, recorded with full proof in [folded-bulk-fourpoint.md](../msg/folded-bulk-fourpoint.md). For four nonnegative half-space probes \(X_f,X_g,X_h,X_k\), with reflected copies denoted by primes, let

\[
B_{fg}=(X_fX_g-X_f'X_g')/2.
\]

Writing the folded sum- and difference-color covariances as \(S\) and \(T\), define

\[
W=S_{fh}T_{gk}+T_{fh}S_{gk}
+S_{fk}T_{gh}+T_{fk}S_{gh},
\qquad
\Delta=W-\langle B_{fg}B_{hk}\rangle\ge0.
\]

The allocation-FKG proof of the product bound gives the sign of \(\Delta\), while expansion of the normalized cumulants gives the exact identity

\[
\kappa(X_f,X_g,X_h',X_k')
=\kappa(X_f,X_g,X_h,X_k)+2\Delta.
\tag{20}
\]

All four underlying smooth supports can be chosen distinct, so this identity has no microscopic fusion. It does give \(-\kappa(X_f,X_g,X_h,X_k)\ge2\Delta\) in the homogeneous ferromagnet. But for the reflected target, \(-\kappa_{\rm reflected}=-\kappa_{\rm same}-2\Delta\): the positive allocation gap is subtracted rather than added. The known defect product upper bound gives \(\Delta\ge0\), not a scale-uniform lower bound on it or on the remaining reflected deficit.

The same independent calculation supplies exact four-distinct-site examples in which changing a positive on-site folded coupling to a negative one can either raise or lower an individual mixed-color deficit. A separate five-site half-chain gives both directions for the full gap \(\Delta\) as well, with exact rational values verified in the normalized allocation and original spin laws. These auxiliary nearest-neighbor examples exclude either general monotonicity direction based only on the modular-field FKG property. They do not refute a comparison requiring additional full critical three-dimensional information.

## Literature and remaining normalization gap

The most relevant newer quantitative four-point input found in the primary-source audit is Proposition 1.11 of the 2025 Liu–Panis–Slade paper. For a torus of volume \(r^d\), all \(d\ge1\), it bounds the fully summed fourth cumulant below using \(\chi\), \(\partial_\beta\chi\), and the torus bubble diagram. A normalized cumulant divides that sum by \(r^d\chi^2\). The paper's nonzero normalized lower conclusion uses \(d>4\), periodic boundary conditions, and a specified volume-dependent subcritical parameter. Those hypotheses do not give a lower bound for four fixed smooth legs in the infinite-volume three-dimensional critical free state. The pointwise deletion proof, by contrast, does yield the finite-window comparison above.

The 2025 Duminil-Copin–Panis reflected-current estimate concerns products of two-point functions and yields critical bubble divergence in dimension three; it is not already a lower bound on the normalized four-point interaction. The primary-source audit also distinguishes numerical/bootstrap non-Gaussianity from the absent lattice theorem. No bootstrap certificate, assumed exponent, or continuum defect-CFT statement is used here.

The reliable result is therefore (8) and its collective extension (12)–(13), with the explicit vanishing of the one-bond witness and the planar error control (19). A nonzero limit of the actual fourth cumulant would still require a lower estimate for the collective term after the correct normalization. The present comparisons retain that obligation rather than replacing it with a defect response whose Gaussian or contact contribution is uncontrolled.

## Verification record

The single-edge cluster factorization, switching normalization, exact deletion/flip coefficient, critical free-box passage, and bound (18) were independently checked in the final addendum to [bulk-nongaussian-literature.md](../msg/bulk-nongaussian-literature.md). That note also verifies the precise pointwise coefficients used in (10)–(14), including the factor two in (B.34), its cancellation by the interpolation integral, the absent factor two in (B.35), and the omission of the nonpositive diagonal term. A separate [written-proof audit](../msg/smooth-bulk-response-review.md) passed the contracted window inequality, its optimization, fixed-mesh thermodynamic limit, and the planar error bound; its zero-coupling clarification is included above. The research lead's final written review required the pairwise-disjoint source restriction to match the distinct-source proof and the distinction between the exact dilution maximum and its coarser minimum form; both are now explicit. The fold identity and its finite calibration are independently recorded in [folded-bulk-fourpoint.md](../msg/folded-bulk-fourpoint.md). No previously passed numerical test was rerun as evidence for a continuum conclusion.
