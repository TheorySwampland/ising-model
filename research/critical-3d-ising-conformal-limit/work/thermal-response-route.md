# Thermal response route

**Source correction and repair, 2026-09-29.** The [cumulant monotonicity audit](cumulant-monotonicity-audit.md) verifies a counterexample to an auxiliary lemma used in the cited CJN proof. It does not disprove their main monotonicity assertion. A separate [current Hessian proof](current-hessian-bound.md) now restores the weighted inequality and its energy consequences without that assertion. Only the weaker-coupling fourth-defect comparison (2), its Gaussian-transfer consequence, and the auxiliary comparison (19) remain conditional on fourth-cumulant coupling monotonicity, denoted (CM4).

**Later transfer result.** The separate [current Hölder comparison](current-holder-transfer.md) proves Gaussian field law and moment transfer on bounded thermal windows without (CM4). It is a weaker quantitative comparison than (2), with a curvature cost, and does not validate the stronger conditional claims here.

Under a two-point power law with \(1<p<3/2\), this note bounds the response of a squared macroscopic spin average to a local energy perturbation by its fourth-cumulant defect. A hypothetical Gaussian bulk limit would then force this normalized thermal response to vanish, excluding a nonzero Gaussian Wick-square identification at this normalization. No positive response lower limit, non-Gaussianity, or canonical exponent is proved. The exact target remains [the specified critical free state](../input/problem.md). Written 2026-09-29; its fifth-pass proof is corrected here.

## Source and monotonicity

[Camia–Jiang–Newman, arXiv:2207.12247v2, Theorem 1](https://arxiv.org/pdf/2207.12247v2), asserts
\[
(-1)^{k-1}\frac{\partial u_{2k}(\sigma_{x_1},\ldots,\sigma_{x_{2k}})}{\partial K_e}\ge0
\tag{1}
\]
for every finite zero-field ferromagnetic Ising graph, including repeated labels. Here \(K_e\) is the dimensionless coefficient of \(\sigma_u\sigma_v\) in the Gibbs exponent. The [archived PDF](../input/arxiv/2207.12247v2/paper.pdf), [original TeX](../input/arxiv/2207.12247v2/source/Manuscript.tex), and [provenance](../input/arxiv/2207.12247v2/metadata.json) preserve the statement; Theorem 1 is at TeX lines 87–92. In this note, **(CM4)** means its \(k=2\) assertion throughout the relevant rectangles of nonnegative couplings, with repeated labels allowed. The newer [source audit](cumulant-monotonicity-audit.md) prevents importing it as an established theorem here.

Conditionally on (CM4), if \(\widetilde K\le K_c\) edgewise, with zero couplings representing deleted edges, then for every nonnegative compact spin weight
\[
0\le-\kappa_{4,\widetilde K}(\Phi_a(f))
\le-\kappa_{4,K_c}(\Phi_a(f)).
\tag{2}
\]
Finite free boxes pass this comparison to the prescribed infinite-volume free state. If the critical fields have a Gaussian moment limit, the right side tends to zero. The Ising comparison with Wick's law in [the non-Gaussian note](non-gaussian-route.md#weighted-connection-criterion), together with a nonnegative envelope for signed tests, then shows that every subsequential limit under such deterministic weakened couplings is Gaussian whenever its covariance converges. The critical covariance bound gives the required uniform moments. This statement allows varying temperatures and deleted edges; it does not identify their limiting covariances or justify replacing an infinite susceptibility by a localized observable.

The geometric ingredient below is stated directly in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Appendix A.2, Proposition A.3, equations (A.10)–(A.12)](https://arxiv.org/pdf/1912.07973v4); see also [the archived TeX](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex), lines 2162–2188. An equivalent bound after switching appears in unnormalized form in [Aizenman–Fernández, *On the critical behavior of the magnetization in high-dimensional Ising models*, Lemma 5.4, equation (5.13), pp. 428–429](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf). Both the finite-graph argument and the weighted deduction below use switching, conditioning on a current cluster, and Griffiths inequalities; no translation invariance is needed.

## Finite-graph weighted inequality

Consider a finite zero-field Ising graph with couplings \(K_e\ge0\). Let
\[
M=\sum_x f_x\sigma_x,\qquad f_x\ge0,\qquad
\chi_f=\mathbb E[M^2],\qquad U=-\kappa_4(M),\qquad
F_u=\mathbb E[M\sigma_u].
\]
Choose a nonempty finite collection \(E_0\) of energy edges with weights \(q_e>0\) and \(K_e>0\), and set
\[
H_q=\sum_{e=\{u,v\}\in E_0}q_e\sigma_u\sigma_v,
\qquad R=\operatorname{Cov}(M^2,H_q)\ge0.
\]
Let \(W\) be the endpoint set of \(E_0\), and assume
\[
m:=\min_{u\in W}F_u>0,\qquad M_0:=\max_{u\in W}F_u,
\qquad \lambda:=\max_{e\in E_0}\frac{q_e}{K_e}.
\]
For \(e,d\in E_0\), write
\[
S_{ed}=\sum_{u\in e}\sum_{v\in d}G(u,v),\qquad
Q=\sum_{e,d\in E_0}q_eq_dS_{ed}^2.
\]
Then
\[
\boxed{\quad R^2\le U\left[4\left(\frac{M_0}{m}\right)^4Q
+\frac{\lambda R}{m^2}\right].\quad}
\tag{3}
\]
Zero energy weights can simply be omitted. If all weights vanish or \(R=0\), the claimed response bound is immediate. Otherwise \(\lambda>0\) and the proof below applies. No periodic boundary condition or translation invariance is assumed.

## Current cluster loss

For two currents with sources \(\{x,y\},\varnothing\), let \(C_x\) be the component of \(x\) in their union. Sources are interpreted modulo two, so \(x=y\) is allowed. Define the finite positive measure \(\mu\) on such clusters by
\[
\int A(C)\,d\mu(C)
=\sum_{x,y}f_xf_yG(x,y)
\mathbb E^{xy,\varnothing}[A(C_x)].
\]
Its total mass is \(\chi_f\); it is not a probability measure. If \(\chi_{f,V\setminus C}\) is the variance of the same weighted spin sum in the induced free graph outside \(C\), with removed weights set to zero, then
\[
U=2\int\bigl[\chi_f-\chi_{f,V\setminus C}\bigr]\,d\mu(C).
\tag{4}
\]
To verify the identity, conditioning on \(C_x\) and switching outside it gives
\[
G(x,y)\mathbb E^{xy,\varnothing}
[G_{V\setminus C_x}(z,w)]
=G(x,y)G(z,w)\mathbb P^{xy,zw}[x\not\leftrightarrow z].
\]
The restricted correlation is defined to be zero if either endpoint is removed, including the case \(z=w\). Subtract from \(G(x,y)G(z,w)\), use the four-point switching identity, and sum all four weights. This proves (4) without an infinite-current construction.

Switching also gives the one-visit identity and the double-visit bound
\[
\mu[u\in C]=F_u^2,\qquad
\mu[u,v\in C]\le2G(u,v)F_uF_v.
\tag{5}
\]
For completeness, after switching at \(u\), the unsummed double-visit term is the weight of currents with sources \(\{x,u\},\{u,y\}\) whose union reaches \(v\). The cited double-visit bound, equivalently the unnormalized form in Aizenman–Fernández Lemma 5.4, bounds it by
\[
G(u,v)\bigl[G(x,v)G(u,y)+G(x,u)G(v,y)\bigr].
\]
Its upper bound follows by conditioning two sourceless currents on the component of \(v\): the complement correlations \(a',b'\) satisfy \(0\le a'\le a\), \(0\le b'\le b\), and \(ab-a'b'\le b(a-a')+a(b-b')\). Switching identifies the two losses with the two products displayed above. Summing \(f_xf_y\) proves (5), also for coincident labels.

Put \(I_e(C)=\mathbf1\{e\text{ has an endpoint in }C\}\). From (5),
\[
\int I_e\,d\mu\ge m^2,\qquad
\int I_eI_d\,d\mu\le2M_0^2S_{ed}.
\tag{6}
\]

## Derivative and dilution

Let \(R_e=\partial_{K_e}\chi_f\). For \(e=\{u,v\}\), differentiation and the definition of a fourth cumulant give
\[
R_e=2F_uF_v-D_e,
\qquad D_e=-\kappa_4(M,M,\sigma_u,\sigma_v)\ge0.
\]
The [direct current proof](current-hessian-bound.md#hessian-bound), equations (11)–(13), bounds the mixed derivative by eight positive chains of two-point functions. It first differentiates an exact current-component expansion, then bounds the surviving terms using switching and GKS. Summing its bound against \(f_xf_y\) and applying GKS at every coupling configuration below the original one gives
\[
\partial_{K_d}\partial_{K_e}\chi_f\le2M_0^2S_{ed},
\qquad
\partial_{K_e}^2\chi_f=-2G(u,v)R_e\le0.
\tag{7}
\]
Here GKS bounds all intermediate profiles and correlations by their original values. No sign for \(\partial_{K_d}D_e\) is used. The second identity follows directly by differentiating the covariance with the binary variable \(\sigma_u\sigma_v\). It is essential: the diagonal terms will not contribute a dilution error of order \(s\).

For a fixed cluster \(C\), take independent Bernoulli variables \(\xi_e\) of parameter \(s\in[0,1]\), and reduce the couplings by
\[
v_e=\frac{q_e}{\lambda}I_e(C)\xi_e.
\]
These reductions stay in the ferromagnetic range. Removing every bond incident to \(C\) leaves the induced complement and isolated spins, whose additional diagonal variance is nonnegative. GKS therefore yields
\[
\chi_f-\chi_f(K-v)\le\chi_f-\chi_{f,V\setminus C}.
\]
Taylor's exact integral formula gives
\[
\chi_f(K)-\chi_f(K-v)
=\sum_ev_eR_e
-\sum_{e,d}v_ev_d\int_0^1(1-t)
\partial_{K_e}\partial_{K_d}\chi_f(K-tv)\,dt.
\]
Discard the nonnegative contribution of the diagonal terms to this lower bound, then use (7). For distinct edges the Bernoulli average of \(\xi_e\xi_d\) is \(s^2\). Integrating (6) and applying (4) gives
\[
U\ge2\left[\frac{s m^2R}{\lambda}
-\frac{2s^2M_0^4Q}{\lambda^2}\right].
\tag{8}
\]
Write \(A=m^2R/\lambda\) and \(B=2M_0^4Q/\lambda^2\). For \(R>0\), choose \(s=A/(A+2B)\), which lies in \([0,1]\). Then
\[
2(sA-s^2B)\ge\frac{A^2}{A+2B}.
\]
Substitution into (8) proves (3). All sums, differentiations, and auxiliary averages in the argument are finite.

For a bounded-degree graph, (3) has a simpler consequence. If the degree is at most \(D\), \(K_e\ge k_0>0\) on \(E_0\), \(q_e\le q_{\max}\), \(N=|W|\), and
\[
B_W=\max_{u\in W}\sum_{v\in W}G(u,v)^2,
\]
then \(Q\le4D^2q_{\max}^2NB_W\), \(R\le DNq_{\max}M_0^2\), and \(B_W\ge1\). Hence
\[
R^2\le q_{\max}^2NB_W U
\left[16D^2\left(\frac{M_0}{m}\right)^4
+\frac{D}{k_0}\left(\frac{M_0}{m}\right)^2\right].
\tag{9}
\]
For fixed finitely supported \(f,q\), every quantity in (3) and (9) is determined by finitely many spin moments. Increasing free boxes therefore pass these inequalities to the infinite-volume free state. The constants in (9) do not depend on the containing box.

## Critical energy consequence

Assume the exact critical two-point function satisfies
\[
c_1(1+|x|)^{-p}\le G(x)\le c_2(1+|x|)^{-p},
\qquad 1<p\le3/2.
\tag{10}
\]
This is a conditional hypothesis supplied by the target-type covariance conclusions in [the exponent note](exponent-obstruction.md), not an unconditional asserted power law. Fix nonnegative nonzero \(f,h\in C_c^\infty(\mathbb R^3)\), choose one coordinate direction \(e_1\), and define
\[
X_a=\Phi_a(f)=c a^{3-p/2}\sum_xf(ax)\sigma_x,
\qquad
E_a(h)=c^2a^{3-p}\sum_z h(az)
\bigl[\sigma_z\sigma_{z+e_1}-G(e_1)\bigr].
\tag{11}
\]
For the spin weights in \(X_a\), (10) gives \(F_u\asymp a^{p/2}\) uniformly over the compact macroscopic support of the energy edges. The upper bound follows by summing \((1+|x-u|)^{-p}\); the lower bound follows by summing over a fixed ball where \(f\) is bounded below. Thus \(M_0/m\) stays bounded. Also \(N=O(a^{-3})\), \(q_{\max}=O(a^{3-p})\), and
\[
B_W\le
\begin{cases}
C a^{-(3-2p)},&p<3/2,\\
C\log(2/a),&p=3/2.
\end{cases}
\]
Applying (9) at \(K_e=\beta_c\) proves
\[
\boxed{\quad
\operatorname{Cov}(X_a^2,E_a(h))^2
\le C_{f,h}\,[-\kappa_4(X_a)]
\quad (1<p<3/2).\quad}
\tag{12}
\]
At \(p=3/2\), the right side is instead bounded by \(C_{f,h}\log(2/a)[-\kappa_4(X_a)]\). No rate adequate to remove this logarithm follows from Gaussian moment convergence alone.

For \(p<3/2\), a hypothetical Gaussian critical bulk limit therefore implies
\[
\operatorname{Cov}(\Phi_a(f)^2,E_a(h))\longrightarrow0.
\tag{13}
\]
Polarization and decompositions into differences of nonnegative smooth tests extend this to \(\mathbb E[\Phi_a(f)\Phi_a(g)E_a(h)]\to0\) for arbitrary real compact smooth \(f,g,h\). At the endpoint, the same conclusion follows for \(E_a(h)/\sqrt{\log(2/a)}\); the unmodified energy statistic would require an additional bound such as \(\kappa_4(X_a)\log(2/a)\to0\).

The energy normalization in (11) is controlled. GKS and the four-point upper bound imply
\[
0\le\operatorname{Cov}(\sigma_z\sigma_{z+e_1},\sigma_w\sigma_{w+e_1})
\le G(z,w)G(z+e_1,w+e_1)+G(z,w+e_1)G(z+e_1,w)
\le C(1+|z-w|)^{-2p}.
\tag{14}
\]
The same sum as above gives \(\sup_a\mathbb E E_a(h)^2<\infty\) below the endpoint, and an \(O(\log(2/a))\) bound at it. Thus fixed finite families of these energy averages are tight below the endpoint, and the logarithmically normalized averages are tight at it. Along joint subsequences with the bulk field, the mixed moments in (13) pass to the limit: Hölder gives a uniform \(4/3\) moment of \(E_a(h)\Phi_a(f)\Phi_a(g)\) from the energy second moment and the fourth moment of \(\Phi_a(f)\Phi_a(g)\); the latter is bounded by the bulk eighth moments.

For a Gaussian Riesz field with covariance \(C(x)=|x|^{-p}\), \(p<3/2\), the usual centered mollified square converges in \(L^2\) after testing against \(h\), because \(C^2\) is locally integrable. Its Wick square satisfies
\[
\mathbb E\bigl[\Phi(f)\Phi(g):\!\Phi^2\!:(h)\bigr]
=2\int h(z)(C*f)(z)(C*g)(z)\,dz.
\tag{15}
\]
This is strictly positive for nonnegative nonzero tests. Equations (13)–(15) show that a joint limit of the microscopic energy averages cannot equal \(Z:\!\Phi^2\!:\) for any nonzero constant \(Z\). More generally its orthogonal projection onto the Gaussian second chaos vanishes. This does not prove that the entire limiting energy vanishes or is independent of the Gaussian spin field: higher chaos and additional randomness have not been controlled. At \(p=3/2\), the unmodified Gaussian Wick-square construction itself has a logarithmically divergent variance.

The exact response interpretation is useful. Perturb the finitely many indicated couplings by \(t c^2a^{3-p}h(az)\). At \(t=0\), differentiation of the Gibbs weight gives
\[
\left.\frac{d}{dt}\mathbb E_t[X_a^2]\right|_{t=0}
=\operatorname{Cov}(X_a^2,E_a(h)).
\]
Thus (12) is a direct critical thermal-response estimate, rather than a boundary conditional-independence criterion.

## Deletion and the direction of a local bound

For a single edge \(e=\{u,v\}\) of strength \(K>0\), let subscripts \(0,K\) indicate its deletion or presence, with every other coupling fixed. Put \(t=\tanh K\), \(b=G_0(u,v)\), and \(A=\sigma_x\sigma_y\). The elementary tilt identity gives
\[
\operatorname{Cov}_K(A,\sigma_u\sigma_v)
=\frac{1-t^2}{(1+tb)^2}
\operatorname{Cov}_0(A,\sigma_u\sigma_v),
\]
\[
G_K(x,y)-G_0(x,y)
=\frac{t}{1-tG_K(u,v)}
\operatorname{Cov}_K(A,\sigma_u\sigma_v).
\tag{16}
\]
The response is nonnegative. Combining the first identity with the four-point upper bound and GKS gives the stronger-than-Wick upper bound
\[
\operatorname{Cov}_K(A,\sigma_u\sigma_v)
\le\operatorname{sech}^2K
\bigl[G_K(x,u)G_K(y,v)+G_K(x,v)G_K(y,u)\bigr].
\tag{17}
\]
This is not a lower bound. Equivalently, switching expresses the response as the sum of the two crossed Wick products multiplied by the respective probabilities that their sourced-current clusters do not connect. Avoidance forces both currents to vanish on \(e\); its conditional probability is at most \(\operatorname{sech}^2K\).

Finite energy cannot by itself give a positive fraction of the Wick products as a lower bound. On the induced nearest-neighbor star with center \(u=0\) and leaves \(x=e_1,y=-e_1,v=e_2\), all three couplings equal \(K\), the three bond variables are independent with mean \(t\). Consequently \(\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)=0\), whereas both crossed Wick products equal \(t^3>0\); the fourth cumulant cancels their sum exactly. This finite graph is not the full critical lattice. It isolates the invalid inference from local finite energy and positivity alone. The direct bound (12) uses additional cluster geometry and the current Hessian bound, but still does not supply a limiting response lower bound.

## Relation to the earlier thermal inequality

[Aizenman–Fernández, *Critical exponents for long-range interactions*, equation (4.12), p. 48](https://webspace.science.uu.nl/~ferna107/papers/papers/_88_AizFer_LMP_longrange.pdf), records the zero-field subcritical inequality
\[
|\overline u_4|
\ge\frac{(\beta\chi'(\beta))^2}
{48(\beta|J|)^2B+2\chi^{-2}\beta\chi'(\beta)},
\tag{18}
\]
where \(|J|=\sum_xJ_{0x}\), \(B=\sum_xG_\beta(x)^2\), and \(\overline u_4=\sum_{x,y,z}U_{4,\beta}(0,x,y,z)\). The page was visually checked against the original PDF. The authors describe its proof as an adaptation of their earlier random-dilution argument. Equation (3) supplies a localized finite-free analogue with its own proof; no substitution of a finite cutoff into (18) is assumed.

A different auxiliary-coupling argument, conditional on (CM4), gives a comparison away from the critical boundary. On a chosen finite set of varied edges, let \(0<K_e<L_e\), with all other couplings unchanged between the base and comparison models. Mix an auxiliary coupling taking values \(0,L_e\) with weights \(\sinh(L_e-K_e),\sinh K_e\). The identity
\[
\sinh(L_e-K_e)+\sinh K_e\,e^{L_es}
=\sinh L_e\,e^{K_es},\qquad s=\pm1,
\]
makes the spin marginal exactly the base model. Conditioning on the auxiliary variables, applying (1), and using total fourth cumulance and Cauchy-Schwarz yields
\[
\operatorname{Cov}_K(M^2,H_q)^2
\le\frac{U_L-U_K}{3}
\left[\operatorname{Var}_K(H_q)+\sum_eq_e^2\nu_e\right],
\tag{19}
\]
\[
\nu_e=
\frac{\cosh(L_e-2K_e)+G_K(e)\sinh(L_e-2K_e)}
{\sinh K_e\sinh(L_e-K_e)}.
\]
To see the variance term, the auxiliary indicator has conditional mean \(a_e+b_e\sigma_u\sigma_v\), with \(a_e=(\sinh K_e/\sinh L_e)\cosh(L_e-K_e)\) and \(b_e=(\sinh K_e/\sinh L_e)\sinh(L_e-K_e)\). Rescale it to have conditional mean \(\sigma_u\sigma_v\); its conditional variance is \(e^{(L_e-2K_e)\sigma_u\sigma_v}/[\sinh K_e\sinh(L_e-K_e)]\). The indicators are conditionally independent. Meanwhile total cumulance gives \(3\operatorname{Var}(\mathbb E[M^2\mid\text{auxiliary}])\le U_L-U_K\). These two facts prove (19).

The noise term in (19) diverges as \((L_e-K_e)^{-1}\). Thus this comparison requires a strictly positive coupling margin and cannot be applied at \(K=L=K_c\). The dilution proof of (3) avoids that restriction by using the exact current-cluster loss and the nonpositive diagonal second derivative.

## Remaining implication

For \(1<p<3/2\), (12) turns any positive normalized local-energy response into a strict fourth-cumulant lower bound, and Gaussian spin convergence forces that response to vanish. Neither the sign of the response nor translation invariance upgrades it to a nonzero lower limit. Its vanishing is not intrinsically inconsistent with a critical Ising scaling limit; the leading thermal observable may require a different normalization. Establishing a positive response at the Wick-square normalization would be additional mathematical content, rather than a consequence of Gaussian bulk moments. The [adaptive dilution theorem](thermal-stability.md) further removes the profile-ratio requirement in (3), but transferring a near-critical defect back to criticality still needs an unproved comparison.

No thermal identity obtained here forces the canonical exponent \(p=1\). Even the Gaussian operator resolvent identity \(-\partial_s C_s=C_s^2\) holds algebraically for every family \(\widehat C_s(k)=(A^{-1}|k|^{3-p}+s)^{-1}\), with \(A>0\). Identifying such a perturbation with the actual Ising thermal path, and transferring a uniform near-critical mass gap, would require further estimates; the fixed-critical target provides neither. The full non-Gaussian conformal-limit problem remains unresolved in this investigation.

## Review

The weighted inequality and its proof were independently checked by the `critical_weighted_audit` reviewer, with a separate `interpolation_check` audit of the Hessian, diagonal sign, Bernoulli interpolation, and constants. The research lead independently reviewed the full written note, including repeated labels, the finite-free comparison, scaling normalization, uniform integrability, endpoint logarithm, and auxiliary-coupling formula. The lead also verified the locally archived CJN theorem and ADC double-visit bound against their source files, and checked the CJN archive metadata and extracted members against the original archive. These checks support the stated conditional thermal-response result; none supplies the missing positive limiting response or resolves non-Gaussianity.

The sixth-pass audit changes the scope of that review record: checking the cited CJN statement and the deductions from it did not certify its combinatorial proof. The false auxiliary lemma is now independently verified. Two independent reviewers and the research lead subsequently checked the replacement current Hessian proof, including component differentiation, overlapping labels, zero couplings, and the unchanged constant in (7). The weighted theorem and its energy consequences therefore have an independent proof. Every remaining use of fourth-order coupling monotonicity, in (2) and (19), is explicitly conditional on (CM4).
