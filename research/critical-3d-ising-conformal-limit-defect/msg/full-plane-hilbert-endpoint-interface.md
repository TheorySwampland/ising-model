# Full-plane peer estimates and the homogeneous endpoint interface

Research date: 2026-10-08. This note assesses the actual [Ising 3.3.3 full-plane Hilbert reconstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md) and [vacancy influence and covariance concentration](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/vacancy-influence-and-covariance-concentration.md) against the fixed-strength homogeneous physical-plane endpoint problem. The first peer theorem genuinely concerns the complete microscopic physical plane. Its observation is therefore relevant, but its law, target class, likelihood coordinates, and order of limits do not supply the missing endpoint transport. The second theorem controls an actual random vacancy mask and its deleted-domain covariances, with a different probability law and calibration.

The positive imports below are its conditional-product identity at the original homogeneous ferromagnet, the resulting exact identities for finite physical deletion laws, and fixed-target prediction recovery. The new calculations identify two concrete obstructions to a stronger import: the endpoint density requires higher integrability than the Hilbert coordinates provide, and dense row targets cannot share the required fixed summable positive envelope. These are obstructions to applying this theorem as stated. They are not counterexamples to the desired endpoint estimate.

## Source and exact hypothesis

The complete Hilbert manuscript was read, including its finite-current derivation, canonical half-space passage, reflected tail proof, clock identity, real-envelope comparison, and remaining limit-order statement. The bytes read have SHA-256 ff5d1f92f64200457b0783b7a55af4c90febec2d8f80ce6265eec86fa08d6f04 and 650 lines. Its established inputs are used at the interfaces restated there; no old proof, numerical scan, peer review, or primary-source audit is rerun.

Put \(\beta=\beta_c>0\), and write \(\mu_+\) for the peer's prescribed homogeneous zero-field ferromagnetic critical state. A coordinate permutation identifies its reflection plane with \(\Pi=\{z=0\}\), its open half-space with \(D=\{z>0\}\), and its reflection with \(\theta(x,y,z)=(x,y,-z)\). This coordinate change does not change the observation law.

| Peer statement | Hypothesis and actual conclusion |
| --- | --- |
| IHR1--4, IHR14, IHR17, IHR30 | The pair couplings are nonnegative. The target is a nonnegative linear spin sum \(Z=\sum_{x\in D}b_x\sigma_x\), first finitely supported and then fixed with \(\sum_xb_x<\infty\). Positive current coefficients give an exact conditional-variance component expansion. |
| IHR22--23a | At \(\mu_+\), conditioning on every microscopic plane spin gives the product of two reflected half-space kernels. The proof controls arbitrary signed pin-induced fields while retaining ferromagnetic pair couplings. The product identity extends to \(L^2\) half-space targets. |
| IHR25a, IHR31a | The likelihood coordinates are conditional expectations of bounded local vertex-deletion factors. Their squared moments and a target-weighted sum of their variances are identified exactly. They are not the likelihood ratios of arbitrary bond-change endpoint laws. |
| IHR31--38 | For one fixed target and one fixed positive summable plane precision profile, the Hilbert vector is complete and the actual erasure residual has an exact countable compensator. Target and likelihood gains remain distinct. |
| IHR39--40 | A real half-space target \(F\) is covered when \(Z+F\) and \(Z-F\) are increasing for such a positive summable linear envelope. Prediction recovery holds as observation strength tends to infinity at that fixed target and profile, under the same underlying \(\mu_+\). The Gaussian statement concerns its specified noisy record. |
| IHR41--42? | The original scale-dependent profile is admissible at each fixed scale. The scale-first uniform recovery remains open. The source-dependent current paths, component tails, half-box constants, target norm, and total precision are not controlled uniformly in that scale. |

The signed-field wording in this table does not authorize signed pair couplings. In the actual proofs, IHR22 uses a monotone heat-bath coupling and ferromagnetic comparisons after removing the signed field. IHR27--29 use nonnegative Walsh coefficients and zero-field GKS. Likewise, entrywise nonnegative current coefficients in IHR3 do not provide a positive-semidefinite coefficient matrix that would permit an arbitrary signed or nonlinear target substitution.

## Prescribed straight background and the valid finite tilt

The coordinate definition in the accepted [straight-line geometry](../work/vector-response.md#geometry) is
\[
\eta_e=-1
\quad\text{for}\quad
e=\{(x,0,z),(x,1,z)\},\ x\ge1,
\qquad
\eta_e=+1\quad\text{otherwise}.
\tag{1}
\]
Only that definition and its canonical-state convention are used here. The probe and spectral arguments in that source are not imported or rechecked.

For every integer \(z\), the plaquette with vertices
\((0,0,z),(1,0,z),(1,1,z),(0,1,z)\) has exactly one negative edge. If a spin gauge \(g_v\in\{-1,1\}\) changes edge signs to \(\eta'_e=g_u\eta_eg_v\), then
\[
\prod_{e\in\partial p_z}\eta'_e
=\prod_{e\in\partial p_z}\eta_e=-1.
\tag{2}
\]
Each vertex gauge appears twice in the product. Thus this actual straight background cannot be changed into the peer's all-positive model by a spin gauge. A finite row source leaves infinitely many such plaquettes outside its support unchanged.

Let \(\mu_0\) denote the prescribed canonical straight-twist state. A finite source on \(\mu_0\) has a positive bounded density relative to \(\mu_0\). That fact does not give it a density relative to \(\mu_+\), and it does not place the infinite signed background inside the peer theorem.

There is a narrower valid transfer. Suppose a law is obtained instead by a finite reflected perturbation of \(\mu_+\):
\[
\frac{d\mu'}{d\mu_+}
=
\frac{\exp\{A_++\theta A_++A_0\}}
{\mu_+\exp\{A_++\theta A_++A_0\}},
\tag{3}
\]
where \(A_+\) is bounded and supported in the upper half together with finitely many plane spins, and \(A_0\) is bounded and plane-measurable. The peer's conditional product implies, with \(P_+=\mu_+|_{\Pi}\) and
\(u=\mu_+(e^{A_+}\mid\sigma_\Pi)\),
\[
\frac{d(\mu'|_\Pi)}{dP_+}
=\frac{e^{A_0}u^2}{P_+(e^{A_0}u^2)}.
\tag{4}
\]
Indeed, conditional on the plane, the two half factors are independent and have the same conditional mean; the plane factor is already fixed. The conditional law of \(\mu'\) still factors, with each half-kernel multiplied by its corresponding bounded factor and normalized. This transfer allows a finite signed perturbation of \(\mu_+\). It neither proves the positive-current Hilbert theorem in that signed law nor extends the argument to the infinite straight-twist baseline \(\mu_0\).

## What the deletion likelihood controls

Take a fixed finite \(C\subset D\). In the notation of IHR5, define the actual local deletion factor and its reflected counterpart:
\[
L_C=\exp\!\left[-\beta
\sum_{e:\,e\cap C\ne\varnothing}\sigma_{e^-}\sigma_{e^+}\right],
\qquad
L_C\,L_{\theta C}=L_{C\cup\theta C}.
\tag{5}
\]
There is no nearest-neighbor edge between the two open halves, so the two incident-edge sets in this product do not overlap. Multiplication cancels the physical edges incident to the specified vertices.

Put
\[
u_C=\mu_+(L_C\mid\sigma_\Pi),\qquad
a_C=\mu_+L_C,\qquad
b_C=\mu_+L_{C\cup\theta C}.
\]
IHR25a and the ordinary tower property say exactly
\[
P_+u_C=a_C,\qquad P_+u_C^2=b_C.
\tag{6}
\]
All three quantities are finite and strictly positive for this fixed set.

Let \(Q_C^{\rm half}\) be the plane law after the actual one-half deletion tilt \(L_C/a_C\), and let \(Q_C^{\rm pair}\) be the plane law after the actual paired deletion tilt \(L_CL_{\theta C}/b_C\). Their densities are
\[
\frac{dQ_C^{\rm half}}{dP_+}=\frac{u_C}{a_C},
\qquad
\frac{dQ_C^{\rm pair}}{dP_+}=\frac{u_C^2}{b_C}.
\tag{7}
\]
Therefore the peer second-moment identity gives the useful but specific equality
\[
D_2(Q_C^{\rm half}\Vert P_+)
=D_{1/2}(Q_C^{\rm pair}\Vert P_+)
=\log\frac{b_C}{a_C^2}.
\tag{8}
\]
For the paired law, its affinity is \(P_+u_C/\sqrt{b_C}=a_C/\sqrt{b_C}\). This proves the second equality without identifying a half deletion with a paired deletion.

The next likelihood order and the paired relative entropy require different expressions:
\[
\begin{aligned}
1+\chi^2(Q_C^{\rm pair}\Vert P_+)
&=\frac{P_+u_C^4}{b_C^2},\\
D(Q_C^{\rm pair}\Vert P_+)
&=\frac{2}{b_C}P_+[u_C^2\log u_C]-\log b_C.
\end{aligned}
\tag{9}
\]
The Hilbert identity supplies \(P_+u_C^2\), rather than the fourth moment or the second moment with a logarithmic weight in (9). For each fixed \(C\), boundedness makes these latter expressions finite. The theorem supplies no estimate uniform in growing deletion sets that would produce a homogeneous endpoint entropy or likelihood bound.

The likelihood part of IHR31a is correspondingly, with the sum taken over finite connected current components,
\[
\sum_{C\subset D}W_Z(C)(b_C-a_C^2)
=\sum_{C\subset D}
W_Z(C)a_C^2\,
\chi^2(Q_C^{\rm half}\Vert P_+).
\tag{10}
\]
This is a target-weighted sum of one-half deletion costs. The weights depend on the fixed positive target and can vanish when its physical labels are absent. Dividing by an individual weight or by \(a_C^2\) gives no uniform bound. IHR38 itself retains this likelihood contribution as a separate gain, without absorbing it into the target prediction gain.

The actual endpoint row change is also a different physical operation from (5): changing selected rung couplings does not delete every edge incident to a vertex set. Thus (9) already displays the missing integrability even for the deletion operation natively covered by the peer's coordinates; it is not an identification of those coordinates with the row endpoint density.

## Dense positive-envelope lower bound

The peer's real-target extension requires a positive summable linear envelope. The following elementary calculation quantifies this requirement for the actual row functions.

For a real cylinder function \(F\), write its discrete difference at vertex \(v\) as
\[
\Delta_vF(\sigma_{\ne v})
=F(\sigma_v=+1,\sigma_{\ne v})
-F(\sigma_v=-1,\sigma_{\ne v}).
\]
If \(Z=\sum_v b_v\sigma_v\), \(b_v\ge0\), and both \(Z+F\) and \(Z-F\) are increasing, then
\[
2b_v\ge\sup_{\sigma_{\ne v}}|\Delta_vF|.
\tag{11}
\]
Indeed, the two coordinate differences are \(2b_v+\Delta_vF\) and \(2b_v-\Delta_vF\), and both must be nonnegative. Conversely, for a cylinder \(F\), choosing these coordinate bounds on its finite support makes both functions increasing. This is an order-theoretic calculation on physical spin configurations, independent of which Gibbs law is later used.

Use the actual selected upper-half rungs of the straight geometry (1):
\[
X_j=\sigma_{(1,0,j)}\sigma_{(1,1,j)},\qquad
F_N=2\beta\sum_{j=1}^{N}X_j,\qquad N\ge1.
\tag{12}
\]
At either endpoint of each rung, the absolute discrete difference of \(F_N\) is \(4\beta\). Consequently every such envelope obeys
\[
b_{(1,0,j)},\ b_{(1,1,j)}\ge2\beta
\quad(1\le j\le N),\qquad
\sum_v b_v\ge4\beta N.
\tag{13}
\]
The lower bound is attained by taking coefficient \(2\beta\) at those \(2N\) vertices and zero elsewhere. Thus it is an exact minimum, not merely an estimate from a particular envelope construction.

For \(F_N/\sqrt N\), the same calculation gives minimum total coefficient mass \(4\beta\sqrt N\). Even dividing by \(N\) does not provide a common fixed summable envelope for the entire family. If one sequence \((b_v)\) dominated every \(F_N/N\), then taking \(N=j\) in the coordinate constraint would give
\[
b_{(1,0,j)},\ b_{(1,1,j)}\ge\frac{2\beta}{j}
\quad\text{for every }j\ge1,
\qquad
\sum_vb_v\ge4\beta\sum_{j\ge1}\frac1j=\infty.
\tag{14}
\]
Centering any of these functions by a deterministic constant does not change the argument.

The half-source exponential has a sharper cost. For a fixed real increment \(\delta\), put
\[
G_{N,\delta}
=\exp\!\left(\delta\sum_{j=1}^{N}X_j\right).
\tag{15}
\]
At an endpoint of rung \(j\), the absolute coordinate difference is
\[
2|\sinh\delta|\,
\exp\!\left(\delta\sum_{\substack{\ell=1\\\ell\ne j}}^NX_\ell\right).
\tag{16}
\]
The other rungs are disjoint, so their products can simultaneously be chosen to maximize this expression. Its supremum is \(2\sinh|\delta|\,e^{|\delta|(N-1)}\). Equation (11) gives the exact minimum envelope budget
\[
\boxed{\quad
\sum_vb_v
\ge2N\sinh|\delta|\,e^{|\delta|(N-1)}.
\quad}
\tag{17}
\]
Equality is obtained by assigning coefficient
\(\sinh|\delta|\,e^{|\delta|(N-1)}\) to each rung endpoint. For every fixed nonzero \(\delta\), the required positive-envelope norm grows exponentially with the dense source length.

If the exponential is divided by a positive deterministic normalizer \(m_{N,\delta}\), both sides of the coordinate constraint divide by that same number, giving the exact lower bound
\[
\sum_vb_v\ge
\frac{2N\sinh|\delta|\,e^{|\delta|(N-1)}}{m_{N,\delta}}.
\tag{18}
\]
The actual Gibbs normalizer can be controlled strongly enough to show that normalization does not remove the exponential envelope obstruction.

## Actual normalizer and the normalized envelope

Let \(\mu_\kappa\) be any zero-field nearest-neighbor Gibbs law with \(|\kappa_e|\le\beta\). It may be the prescribed straight-twist law or any admissible finite perturbation of that law. For the physical rung function (15), define
\[
m_{N,\delta}
=\mu_\kappa\exp\!\left(\delta\sum_{j=1}^{N}X_j\right),
\qquad
d=|\delta|,\qquad
p_*=\frac1{1+e^{12\beta}},
\qquad
\rho_\delta=1-p_*(1-e^{-2d}).
\tag{19}
\]
For \(\delta\ne0\), one has \(0<\rho_\delta<1\).

Choose one endpoint on every odd rung:
\[
V_N=\{(1,0,j):1\le j\le N,\ j\ {\rm odd}\},
\qquad |V_N|=\lceil N/2\rceil.
\tag{20}
\]
There is no nearest-neighbor edge between two vertices of \(V_N\). Conditional on all spins outside this finite set, the DLR specification is therefore a product law. For a chosen vertex \(v\), its actual local field and the conditional one-spin probabilities satisfy
\[
h_v=\sum_{w\sim v}\kappa_{\{v,w\}}\sigma_w,
\qquad |h_v|\le6\beta,\qquad
\mu_\kappa(\sigma_v=\pm1\mid\sigma_{V_N^c})
=\frac{e^{\pm h_v}}{2\cosh h_v}\ge p_*.
\tag{21}
\]
The other endpoint \((1,1,j)\) of each selected rung is part of the conditioning. Thus the two signs of the corresponding \(X_j\) each have conditional probability at least \(p_*\). The selected rung products are conditionally independent. Every unselected rung product is fixed by the conditioning.

For each selected rung, the sign opposite to \(\delta\) has probability at least \(p_*\). Hence its conditional exponential moment is at most
\(e^d[1-p_*(1-e^{-2d})]=e^d\rho_\delta\).
Every remaining exponential factor is at most \(e^d\). Multiplying under the product conditional law and then taking the original expectation proves
\[
\boxed{\quad
m_{N,\delta}
\le e^{dN}\rho_\delta^{\,\lceil N/2\rceil}.
\quad}
\tag{22}
\]
This uses only the finite-set DLR specification and the bounded local field. It does not require a ferromagnetic background, a new tilted infinite-volume law, or independence conditional on the whole plane.

Apply (18) with this actual normalizer. Every positive linear envelope for the normalized exponential \(G_{N,\delta}/m_{N,\delta}\) satisfies
\[
\boxed{\quad
\sum_vb_v
\ge 2N e^{-d}\sinh d\,
       \rho_\delta^{-\lceil N/2\rceil}
=N(1-e^{-2d})\rho_\delta^{-\lceil N/2\rceil}.
\quad}
\tag{23}
\]
For every fixed \(\delta\ne0\), the lower bound grows exponentially with \(N\), uniformly over the stated critically dominated signed baselines. For \(\delta=0\), the function is constant and the bound is zero, as it should be. Since a positive linear target has \(\|Z\|_\infty=\sum_vb_v\), this is also a lower bound on the peer theorem's required positive-envelope norm.

## Vacancy influence and the physical color interface

The complete vacancy manuscript was also read, including its finite two-hole interpolation, column-oriented heat-bath comparison, fixed-scale full-mask passage, dose calibration, and final mean-screen limitation. Its SHA-256 is 4076ec612f786f57abfbfe4570974b95aa140e0e7d78e7a854bdc007fe9061ca. This is a read-only use of its stated interfaces, not a rerun of its old source or numerical checks.

In DV2, the actual observation variable is a finite random set of plane vacancies \(B\), with every absence flag retained. The independent law and its annealed reweighting are
\[
\Pi_\alpha=\bigotimes_{i\in\Pi}
\operatorname{Bernoulli}\!\left(\frac{\alpha q_i}{1+\alpha q_i}\right),
\qquad
\widehat\Pi_\alpha(B)=
\frac{\Pi_\alpha(B)\mathcal R(B)}
{\mathbb E_{\Pi_\alpha}\mathcal R(B)},
\]
where \(q_i\ge0\), \(\sum_iq_i<\infty\), and \(\mathcal R(B)\) is the free-volume limit of the normalized vertex-deletion partition ratio. It is not a physical plane spin likelihood ratio. The retained pair couplings in every deleted graph are ferromagnetic and at most \(\beta_c\).

Write \(G(x,y)=\mu_+(\sigma_x\sigma_y)\). The new DV7--DV8 influence bound has a square of this original spin correlation and the receiving site's activity. It supplies the explicit smallness parameter
\[
K_q=\sup_i\sum_{j\in\Pi}q_jG(i,j)^2,\qquad
\gamma=C_\beta\alpha K_q,\qquad
C_\beta=\frac{6\beta}{\tanh\beta}.
\]
For absolutely summable real sources \(c,d\), put \(F_{|c|}(i)=\sum_x|c_x|G(x,i)\), and similarly for \(d\). When \(\gamma<1\), DV15 bounds the variance, under this actual annealed flag law, of the free covariance
\[
C_B(c,d)=
\sum_{x,y\notin B}c_xd_yG_{\mathbb Z^3\setminus B}^{\rm f}(x,y)
\]
by
\[
\operatorname{Var}_{\widehat\Pi_\alpha}C_B(c,d)
\le
\frac{\alpha}{1-\gamma}
\sum_iq_iF_{|c|}(i)^2F_{|d|}(i)^2.
\]
The independent-mask version has the same numerator without the denominator. These are valid concentration statements about a linear-spin covariance evaluated on a random deleted graph. They are not a bound on the conditional variance of a rung-energy sum under the original or opposite physical plane spin law.

The distinction remains at the scale limit. DV21 uses the original Gaussian plane calibration \(q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G}\). The first square-shell bound in DV23 holds at every \(R\ge2\); its decay to zero and the variance-rate corollary use the stated selected scale list. The manuscript keeps \(\alpha\) in a fixed bounded interval before that limit. No identity in this construction makes the deterministic full-strength row change into this vacancy experiment, and no estimate uniform in an arbitrarily growing dose is inferred here.

The same comparison does not directly control the missing physical color lift in the defect fold. Conditional on an allocation, its two color systems have coupling \(2\beta_c\) on random induced domains; the allocation and any disagreement set are part of their joint law. The critical-\(G\) domination used in DV4--DV7 instead concerns retained graphs with couplings at most \(\beta_c\), under the specified vacancy experiment. Replacing that law or coupling range by the conditional color domains would be an additional comparison theorem. The existing [physical color interface](../work/physical-slice-response.md#where-orientation-information-remains) already identifies the relevant trace-partition change and explicitly leaves this averaged comparison open.

Finally, DV27 itself leaves the residual mean screen unresolved. Concentration around a deterministic but possibly nonzero deleted covariance does not prove that the mean is small. Thus the peer's covariance concentration cannot be substituted for the missing homogeneous endpoint susceptibility or entropy estimate.

## Consequence for the homogeneous endpoint question

The microscopic observation planes agree after a coordinate permutation. The remaining hypotheses do not.

* The prescribed straight-twist background is already an infinite frustrated coupling field before a finite row source is added. The peer's homogeneous ferromagnetic law and its positive-current proof do not cover it by a finite change of measure.
* Even at the homogeneous ferromagnetic law, the valid finite reflected product formula (4) produces the square of a conditional half-source exponential. Controlling its second likelihood moment or entropy requires the fourth or logarithmically weighted conditional moment displayed in (9), with uniformity over the growing source.
* The Hilbert coordinate identity has a fixed positive linear target, with target-dependent weights. It gives neither the energy-source conditional-variance theorem by substitution nor a bound on the transported absolute fluctuation of the normalized energy susceptibility.
* At the peer baseline \(\mu_+\), the real-envelope route covers each of the finite functions in (12) and (15) separately, but (13)--(23) prevent treating the homogeneous family as one fixed summable target. The obstruction remains exponential for the likelihood normalized by its actual Gibbs expectation, including in the straight-twist state. The peer's own strength-first convergence and exact compensator do not supply the missing source-uniform rate or justify exchanging that order with the dense-source limit.
* The vacancy theorem has a different actual mask law, a retained ferromagnetic coupling range, and a dose-dependent contraction hypothesis. It controls fluctuations of a deleted linear-spin covariance while leaving its mean screen unresolved. It does not supply the missing comparison for the physical conditional color system or for the endpoint energy susceptibility.

Accordingly, this import does not prove a fixed-strength homogeneous complete-plane likelihood tail, logarithmic endpoint entropy, or opposite-law susceptibility transport. A new signed-background interface and a uniform higher-integrability or gain estimate would be substantive additional mathematics. None of the lower bounds above says that the desired endpoint result is false.

## Review status

This note was developed by the author-side endpoint-interface investigator, with the coordinating lattice-response author clarifying the distinction between a finite perturbation of the original ferromagnet and a finite source on the prescribed infinite straight twist, proposing the finite-energy normalizer refinement proved in (19)--(23), and adding the vacancy-law interface audit. Those contributions are part of development, not a nonparticipating independent review. The [nonparticipating post-freeze actual-file review](full-plane-hilbert-endpoint-interface-review.md) passes all 23 numbered equations, the complete Hilbert hypothesis table, and every vacancy-interface display.

Both peer manuscripts are read-only. This new message-stage note changes no canonical theorem, navigation file, old verification, numerical scan, or commit.
