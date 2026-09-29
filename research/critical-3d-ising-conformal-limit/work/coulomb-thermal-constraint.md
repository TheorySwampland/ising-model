# Thermal and deletion constraints on a Coulomb tangent

Written 2026-09-29. The quadratic-growth branch of the [Euclidean tangent theorem](euclidean-tangent-field.md) supplies a selected Gaussian field with exact Coulomb covariance. Its selector also controls the square of the lattice covariance. Consequently the natural bounded local thermal window has width \(1/\chi_N\), even when \(\chi_N/N^2\) tends to zero. Gaussianity makes that window enlarge: a fixed variance loss requires a weakening of at least order \(\sqrt{\log(1/u_N)}/\chi_N\), where \(u_N\) is the normalized critical fourth defect of the chosen spin average.

At the same normalization, every joint bond-energy limit is independent of the Coulomb field. A separate exact identity makes the covariance loss from sourceless-cluster deletion infinitesimal under its own loss-biased law. These are necessary relations for the selected Gaussian branch. None contradicts an established finite-size estimate or excludes that branch.

## Selected-scale hypothesis

Use the exact critical free nearest-neighbor model and notation of the [problem](../input/problem.md). Suppose

\[
\limsup_{N\to\infty}\frac{\log\chi_N}{\log N}=2,
\qquad
\chi_N=\sum_{x\in\Lambda_N}G(x),
\qquad \Lambda_N=[-N,N]^3\cap\mathbb Z^3.
\tag{1}
\]

Choose the sequence supplied by the quadratic-growth branch of the Euclidean tangent theorem. In this note \(N\) ranges only over that sequence, with subsequence indices suppressed. Its fields

\[
Y_N(f)=\frac1{\sqrt{N^3\chi_N}}\sum_xf(x/N)\sigma_x
\]

converge in strong \(\mathcal S'\), with all mixed Schwartz moments, to the centered Gaussian field \(\Phi\) of covariance

\[
C(x)=\frac1{I_Q|x|},\qquad
Q=[-1,1]^3,\qquad I_Q=\int_Q|x|^{-1}\,dx.
\tag{2}
\]

The selector gives exponents \(\alpha_N\uparrow2\) and a fixed \(2<\beta<3\) such that

\[
\frac{\chi_m}{\chi_N}\le
\begin{cases}
(m/N)^{\alpha_N},&1\le m\le N,\\
(m/N)^\beta,&m\ge N.
\end{cases}
\tag{3}
\]

The rescaled covariance \(N^3G(x)/\chi_N\), interpolated at \(x/N\), converges locally uniformly away from zero to (2). These are consequences of that particular selector, not consequences attributed to arbitrary Gaussian convergence. No global two-point power law is assumed.

## A convergent local bubble

For every fixed \(R>0\),

\[
\boxed{
\frac{N^3}{\chi_N^2}\sum_{x\in\Lambda_{\lfloor RN\rfloor}}G(x)^2
\longrightarrow
\int_{RQ}C(x)^2\,dx
=\frac{R}{I_Q^2}\int_Q|x|^{-2}\,dx.
}
\tag{4}
\]

To justify the origin in this limit, fix \(a\in(3/2,2)\), and discard finitely many scales so that \(\alpha_N\ge a\). Equation (3) at \(m=1\) gives \(\chi_N\ge cN^a\). MMS and (3), applied to a cube whose radius is a fixed multiple of \(|x|\), give a constant \(c_0>0\) and

\[
G(x)\le C\frac{\chi_N}{N^a}(1+|x|)^{a-3}
\quad(1\le |x|\le c_0N).
\]

Changing \(c_0\) or considering a fixed larger multiple of \(N\) changes only a fixed constant, using the outer part of (3). In particular, for \(0<r<c_0\),

\[
\frac{N^3}{\chi_N^2}
\sum_{|x|_\infty\le rN}G(x)^2
\le C r^{2a-3}+C\frac{N^3}{\chi_N^2}.
\tag{5}
\]

The last term tends to zero because \(2a>3\). On any annulus separated from zero, local uniform convergence and Riemann sums give (4); (5) removes the inner annulus. There is no unidentified diagonal contribution to the squared covariance.

As a uniform bound, (4) implies

\[
\sum_{x\in\Lambda_{RN}}G(x)^2
\le C_R\frac{\chi_N^2}{N^3}.
\tag{6}
\]

Thus, if \(W_N\) is the endpoint set of nearest-neighbor edges in a fixed macroscopic box \(\Lambda_{RN}\),

\[
|W_N|\max_{u\in W_N}\sum_{v\in W_N}G(u-v)^2
\le C_R\chi_N^2.
\tag{7}
\]

Translation invariance is used only for these critical correlation sums. Under weaker, possibly inhomogeneous couplings, GKS bounds their replacements by the same critical quantities.

## Quantitative local thermal stability

Fix a nonnegative nonzero \(f\in C_c^\infty\), and standardize its spin average at criticality:

\[
M_N=\frac{Y_N(f)}
{\sqrt{\mathbb E_cY_N(f)^2}},\qquad
u_N=-\kappa_{4,c}(M_N),\qquad
\ell_N=\log(2/u_N).
\tag{8}
\]

Here \(0<u_N\le2\) at every finite \(N\), and \(u_N\to0\) by the Gaussian moment limit. Fix \(R<\infty\), and weaken every edge contained in \(\Lambda_{RN}\) from \(\beta_c\) to \(\beta_c-s\). Leave all other edges at \(\beta_c\). Let \(v_N(s)=\mathbb E_sM_N^2\), \(u_N(s)=-\kappa_{4,s}(M_N)\), and keep the critical normalization in (8) fixed along the path.

There are constants \(A,B>0\), depending on the fixed box factor and the model but not on \(N,s\), such that for \(0\le s\le\beta_c/2\),

\[
0\le-v_N'(s)\le A\chi_N\sqrt{u_N(s)},
\qquad
u_N(s)\le
2\exp\!\left[-\bigl(\sqrt{\ell_N}-B\chi_Ns\bigr)_+^2\right].
\tag{9}
\]

The first bound follows directly from the finite-graph [adaptive dilution inequality](thermal-stability.md#adaptive-dilution-theorem), its bounded-degree consequence, and (7). That proof does not require a positive lower profile for \(F_x\) or a sign for a fourth-cumulant coupling derivative.

For the second bound use the [optimized current Hölder comparison](current-holder-transfer.md#finite-comparison). Its logarithmic tilt coefficients satisfy \(\lambda_e=\log(\beta_c/(\beta_c-s))\le C s\). The comparison's curvature budget is at most

\[
D_N(s)\le C_Rs^2
\left[N^3+N^3\sum_{x\in\Lambda_{C_RN}}G(x)^2\right]
\le B^2s^2\chi_N^2,
\tag{10}
\]

where (6) and \(N^3=o(\chi_N^2)\) were used. The comparison is normalized by the original critical variance, which is one in (8), so it yields exactly the second inequality of (9).

Every step is first applied in a finite free box containing the spin support and the changed edges. Free-box exhaustion is taken at fixed \(N,s\). All inequalities then involve only finitely many spin correlations; no infinite partition function or global infinite-current event is needed.

Integrating (9), while \(\sqrt{\ell_N}-B\chi_Nt\ge0\), gives the explicit bound

\[
\boxed{
1-v_N(t)
\le\frac{A\sqrt2}{B}
\int_{\sqrt{\ell_N}-B\chi_Nt}^{\sqrt{\ell_N}}
e^{-r^2/2}\,dr.
}
\tag{11}
\]

Consequently, for every fixed \(\varepsilon>0\), choose \(L_\varepsilon>0\) so that
\((A\sqrt2/B)\int_{L_\varepsilon}^{\infty}e^{-r^2/2}\,dr<\varepsilon\).
Any local weakening time \(t_N\le\beta_c/2\) for which
\(1-v_N(t_N)\ge\varepsilon\) must satisfy

\[
\boxed{
t_N\chi_N\ge
B^{-1}\bigl(\sqrt{\log(2/u_N)}-L_\varepsilon\bigr).
}
\tag{12}
\]

If \(B\chi_Nt_N\ge\sqrt{\ell_N}\), this inequality is automatic; otherwise it follows from (11). In particular, any such positive-loss schedule has \(t_N\chi_N\to\infty\).

A growing interval with negligible loss is also explicit. For any fixed \(c>0\) with \(Bc\le1/2\), equations (9) give

\[
\sup_{0\le s\le c\sqrt{\ell_N}/\chi_N}u_N(s)
\le2e^{-\ell_N/4},\qquad
\sup_{0\le s\le c\sqrt{\ell_N}/\chi_N}
\bigl(1-v_N(s)\bigr)
\le C\sqrt{\ell_N}\,e^{-\ell_N/8}\longrightarrow0.
\tag{13}
\]

This interval remains in the positive-coupling range. Indeed, the [visitation rarity bound](current-visitation-identity.md#conditional-mass-and-event-rarity) gives
\(\ell_N\le\log(4m_N/3)=O(\log N)\), where \(m_N=|\{x:f(x/N)>0\}|=O(N^3)\). Together with \(\chi_N\ge cN^a\), this proves \(\sqrt{\ell_N}/\chi_N\to0\).

The same necessary lower bound (12) applies if each edge in the fixed box is weakened by an arbitrary amount between zero and \(t_N\): GKS bounds the variance deficit of a nonnegative spin test by that under uniform weakening \(t_N\). These assertions concern a local change of couplings. They do not compare the critical state with a state weakened on every edge of the infinite lattice.

## Field transfer and independent energy

For each fixed \(T,R<\infty\), any ferromagnetic weakening bounded by \(T/\chi_N\) and supported in \(\Lambda_{RN}\) preserves the whole selected Gaussian field law and all mixed Schwartz moments:

\[
Y_N\ \Longrightarrow\ \Phi
\quad\text{under the weakened free states, with the normalization (2).}
\tag{14}
\]

Here is the passage from (9) to this field statement. Apply (9) to a nonnegative smooth envelope for any fixed finite family of compact spin probes. Its fourth defect tends uniformly to zero on the bounded window, and its variance deficit tends to zero. GKS sandwiches arbitrary weakenings by the uniform one. Polarization through nonnegative envelopes gives convergence of every covariance entry to its critical value. Current Hölder and the nonnegative Ising Wick-defect inequality give Gaussian mixed moments for that family. Critical domination supplies the same Schwartz moment seminorms and strong-\(\mathcal S'\) tightness as in the selected critical family; compact tests identify the unique limiting Gaussian law, and cutoff approximation gives all mixed Schwartz moments.

The explicit growing window (13) controls each fixed finite probe family dominated by its chosen envelope. It does not give a common explicit rate for every probe from one envelope alone. A single slower sequence \(T_N\to\infty\) can be selected diagonally from countably many compact positive envelopes so that (14) holds for all weakenings bounded by \(T_N/\chi_N\) in the same fixed box. This diagonal assertion does not permit a growing macroscopic box factor \(R\).

Define the directional bond-energy fields at the susceptibility normalization:

\[
\mathcal E_{N,i}(h)=\frac1{\chi_N}
\sum_xh\!\left(\frac{x+e_i/2}{N}\right)
\bigl[\sigma_x\sigma_{x+e_i}-G(e_i)\bigr],
\qquad i=1,2,3.
\tag{15}
\]

They are tight jointly with \(Y_N\) in the product of four strong Schwartz duals. Every joint subsequential limit has its entire energy-field vector independent of \(\Phi\).

For completeness, the two estimates needed to apply the proof of [energy independence](energy-independence.md) can be verified directly here. First, GKS and the fourth-point inequality bound a bond covariance by the sum of two products of spin correlations. Neighboring shifts satisfy \(G(x\pm e_i)\le(\tanh\beta_c)^{-1}G(x)\), again by GKS. Thus (6) gives variance at most \(C\chi_N^2\) for any bond sum in a cube of side \(O(N)\). Partitioning space into such cubes and using Cauchy–Schwarz between cubes gives, for \(m>3\),

\[
\sup_N\mathbb E|\mathcal E_{N,i}(h)|^2
\le C_m\left[\sup_x(1+|x|)^m|h(x)|\right]^2.
\tag{16}
\]

This supplies the claimed joint tightness and first-moment uniform integrability.

Second, take a finite vector \(H_N\) of energy averages with nonnegative compact directional profiles. For fixed \(\mathbf t\ge0\), the exact density proportional to \(e^{-\mathbf t\cdot H_N}\) weakens only finitely many couplings, each by \(O(1/\chi_N)\). Its centered log moment-generating function has zero value and derivative at the origin; its second derivative along the linear spin-coupling path is an energy variance. The same bound (6), valid at every weaker configuration by GKS, gives, for each fixed \(\mathbf t\) and all sufficiently large \(N\),

\[
1\le\mathbb E e^{-\mathbf t\cdot H_N}
\le e^{C_{\mathbf h}\|\mathbf t\|_1^2/2}.
\tag{17}
\]

The bound also at \(2\mathbf t\) supplies uniform integrability. Under that tilt, (14) leaves the limiting spin field unchanged. The exact tilt identity therefore passes to every joint limit as

\[
\mathbb E\!\left[F(\Phi)e^{-\mathbf t\cdot H}\right]
=\mathbb EF(\Phi)\,\mathbb E e^{-\mathbf t\cdot H}
\tag{18}
\]

for bounded continuous \(F\). Tilting this finite signed measure by a parameter strictly inside the positive cone makes its bilateral Laplace transform defined in a neighborhood of zero. Uniqueness gives independence. Decomposing signed profiles into smooth nonnegative parts and then using a countable determining collection of compact tests proves the complete energy-field assertion.

All limiting energy evaluations are centered by (16). Convergence of their second moments and absence of additional energy randomness are not asserted. In particular, an energy limit cannot be \(Z:\!\Phi^2\!:\) for nonzero \(Z\): the Coulomb Wick square exists after testing because \(C^2\) is locally integrable, and has a nonzero covariance with suitable quadratic spin observables. An independent energy limit remains possible.

## An exact deletion-loss identity

There is also a finite-graph constraint that does not require the Coulomb hypothesis. In a finite free ferromagnetic graph, take \(M=\sum_v f_v\sigma_v\), \(f_v\ge0\), \(f\not\equiv0\), and use

\[
\chi=\mathbb EM^2,\quad U=-\kappa_4(M),\quad
F_v=\mathbb E[M\sigma_v],\quad
D_v=-\kappa_4(M,M,M,\sigma_v),\quad a_v=f_v/F_v
\]

on \(f_v>0\), with \(a_v=0\) otherwise. Under two sourceless currents let \(C_v^0\) be the component of \(v\), and let

\[
L_v=\chi-\chi_{V\setminus C_v^0},
\]

where the second variance uses the original weights restricted to the induced free complement. Write \(\mu_v\) and \(Q^{\mathcal E}\) for the unnormalized visitation mass and conditioned four-source law in the [visitation identity](current-visitation-identity.md), and \(S_C=\sum_va_v\mathbf1_{\{v\in C\}}\) under that law.

The exact identities are

\[
E_0L_v=F_v^2,\qquad
E_0L_v^2=\frac{2F_vD_v-\mu_v}{3},\qquad
\boxed{
\sum_va_vE_0L_v^2=\frac U6\bigl(4-E_{Q^{\mathcal E}}S_C\bigr).
}
\tag{19}
\]

Indeed, the visitation identity says
\(\mu_v=2F_vD_v-3F_v^4-3\operatorname{Var}_0(\chi_{V\setminus C_v^0})\).
Since \(E_0L_v=F_v^2\), its last two terms combine into \(-3E_0L_v^2\). Summing with \(a_v\), using \(\sum_vf_vD_v=U\) and \(\mu_v=(U/2)Q^{\mathcal E}(v\in C)\), proves (19).

Introduce the loss-biased probability law

\[
d\widehat P_f(v,n,m)=\frac{a_vL_v}{\chi}\,
dP^{\varnothing,\varnothing}(n,m).
\tag{20}
\]

It has mass one because \(\sum_va_vE_0L_v=\sum_vf_vF_v=\chi\), and its root marginal is \(f_vF_v/\chi\). Equation (19) gives

\[
\boxed{
E_{\widehat P_f}\frac{L_v}{\chi}
=\frac{U}{6\chi^2}\bigl(4-E_{Q^{\mathcal E}}S_C\bigr)
\le\frac{2U}{3\chi^2}.
}
\tag{21}
\]

A deterministic geometric quantity is also controlled. For any deleted vertex set \(D\), put \(J_D=\sum_{x\in D}f_xF_x\). GKS gives

\[
\chi-\chi_{V\setminus D}
\ge2J_D-\mathbb E[M_D^2]\ge J_D,
\qquad M_D=\sum_{x\in D}f_x\sigma_x,
\tag{22}
\]

because \(\mathbb E[M_D^2]\le J_D\). Thus (21) also bounds
\(E_{\widehat P_f}[J_{C_v^0}/\chi]\).

Apply these identities in finite free boxes at a selected scale, then exhaust the box. Equations (19)–(22) are uniform finite-current statements; no global component law is inferred from local current convergence. Since the normalized spin fourth defect tends to zero, the relative deletion loss and its lower bound \(J_{C_v^0}/\chi\) tend to zero in \(L^1\) under these loss-biased laws, in the iterated finite-volume/selected-scale sense. Equivalently their limsup expectations are bounded by \(2u_N/3\). This says that even after biasing toward deletions that affect the spin variance, a deletion causing a fixed positive relative loss becomes negligible.

The limiting root distribution is not concentrated on exceptional macroscopic positions. For the weights of \(Y_N(f)\), local covariance convergence, the integrable selector bound, and Riemann sums give

\[
\sum_v\frac{f_vF_v}{\chi}\delta_{v/N}
\Longrightarrow
\frac{f(x)(C*f)(x)}{\iint f(x)f(y)C(x-y)\,dx\,dy}\,dx.
\tag{23}
\]

This identifies the root marginal only. It does not identify a limiting deleted component or turn (22) into a capacity estimate.

## Transfer after the loss-biased deletion

The same deleted component is asymptotically invisible to every fixed compact spin probe, including probes outside the support of the test defining its loss bias. First this is a finite-graph estimate. Add a nonnegative test \(g\), put \(h=f+g\), and attach the test name as a subscript to \(\chi,F,U,L,a\). Suppose

\[
K(f,g)=\max_{v:f_v>0}\frac{F_h(v)}{F_f(v)}<\infty.
\]

Then \(a_f(v)\le K(f,g)a_h(v)\). For every fixed deleted set, the mixed covariance loss for two nonnegative tests is nonnegative by GKS; hence \(L_h\ge L_f+L_g\). Equation (19) applied to \(h\) consequently gives

\[
\boxed{
E_{\widehat P_f}L_g
=\frac1{\chi_f}\sum_va_f(v)E_0[L_f(v)L_g(v)]
\le\frac{K(f,g)}{4\chi_f}\sum_va_h(v)E_0L_h(v)^2
\le\frac{K(f,g)U_h}{6\chi_f}.
}
\tag{24}
\]

The notation \(L_g(v)\) means the variance loss of test \(g\) upon deletion of the same sourceless component \(C_v^0\); no second component is sampled.

For the common selected normalization and fixed nonnegative smooth compact \(f\not\equiv0,g\), the ratios \(K(f,g)\) stay bounded after finite-volume exhaustion. Indeed, convolution with the locally integrable selector envelope gives locally uniform convergence

\[
\frac{F_f(\lfloor Nx\rfloor)}{\sqrt{\chi_N/N^3}}
\longrightarrow(C*f)(x).
\]

The function \(C*f\) is continuous and strictly positive on the compact root support, while \(C*(f+g)\) is bounded there. Also \(\chi_f\to\operatorname{Var}(\Phi(f))>0\) and \(U_h\to0\). Thus (24) tends to zero for every such \(g\).

Here is the coupling needed to pass from covariance loss to the whole deleted-field law. For a deterministic deleted set \(D\) in a finite graph, monotonically couple a full free FK configuration and a free FK configuration on \(R=V\setminus D\). Regard the latter as a subconfiguration of the former. Fix nonnegative weights \(g\). In a full FK cluster let its \(g\)-mass be \(a\), the retained subcluster masses be \(b_i\), and the deleted mass be \(d=a-\sum_i b_i\ge0\). Give retained subclusters independent fair signs \(\eta_i\). Choose an index \(I=i\) with probability \(b_i/a\), or \(I=0\) with probability \(d/a\); for \(I=0\) use a new independent fair sign \(\eta_0\). Give the full cluster sign \(\eta_I\). Clusters of zero \(g\)-mass can be colored in any independent valid manner.

Both spin marginals are correct. For any real weights \(\psi\) with \(|\psi|\le g\), write \(A_\psi\) and \(b_{\psi,i}\) for their full-cluster and retained-subcluster masses. Conditional on \(I=i\), the squared difference of the two spin sums has expectation

\[
(A_\psi-b_{\psi,i})^2+\sum_{j\ne i}b_{\psi,j}^2
\le(a-b_i)^2+\sum_{j\ne i}b_j^2.
\]

The fresh-sign case is bounded by \(a^2+\sum_jb_j^2\). Averaging \(I\) makes the upper bound exactly \(a^2-\sum_i b_i^2\). Summing clusters and averaging FK gives

\[
\mathbb E\left|M_V(\psi)-M_R(\psi)\right|^2
\le\chi_V(g)-\chi_R(g)=L_D(g).
\tag{25}
\]

The deleted spin sum is zero on \(D\); no independently colored isolated deleted spins are included in it. This is the [FK envelope coupling](near-critical-normalization.md#a-coupling-controlled-by-a-variance-deficit), with the fresh-sign probability accounting explicitly for that omitted mass.

Now sample the root and both auxiliary currents under \(\widehat P_f\), set \(D=C_v^0\), and condition on their entire record \(\mathcal R\). Sample a fresh free Ising field on \(V\setminus D\). Conditional on \(\mathcal R\), apply the preceding coupling. Its full spin marginal is the original critical free measure for every record, so that marginal is independent of \(\mathcal R\). For finitely many compact probes dominated by \(g\), equations (24)–(25) make the averaged squared coupling error tend to zero.

For clarity about the volume quantifier, these are first finite-box statements. At each selected \(N\), exhaust the free box so that its finitely many spin moments and potential ratios approximate those of the prescribed infinite state. Then let \(N\to\infty\). Equivalently choose a sufficiently large diagonal box for the first \(k_N\) compact test envelopes, with \(k_N\to\infty\) slowly; the diagonal is fixed by finite-spin convergence, not by an unproved uniform rate in the box size. No limiting law of a global current component is required.

Let \(Z_N^D\) denote the fresh free-complement field, with the same coefficients as \(Y_N\) and zero contribution from deleted vertices. For each fixed finite family \(g_1,\ldots,g_m\) and \(\mathbf t\in\mathbb R^m\), the conclusion is the conditional statement

\[
\boxed{
E_{\widehat P_f}
\left|
\mathbb E\!\left[e^{i\sum_jt_j Z_N^D(g_j)}
\mid\mathcal R\right]
-\mathbb E e^{i\sum_jt_j\Phi(g_j)}
\right|\longrightarrow0.
}
\tag{26}
\]

Its meaning is the preceding iterated limit, or an adequate diagonal. The characteristic-function bound follows from (25), Cauchy–Schwarz, and critical finite-probe convergence. Uniform Ising moment bounds and the same coupling also give convergence in \(L^1(\widehat P_f)\) of every conditional mixed compact-probe moment to its Gaussian value: expand the difference of products and apply Cauchy–Schwarz with the uniform higher moments.

Critical domination gives the common Schwartz seminorm bounds for the zero-extended free-complement fields. Therefore their annealed laws converge in strong \(\mathcal S'\) to \(\Phi\), with all mixed Schwartz moments. They are also asymptotically independent of any uniformly bounded observable of the auxiliary record: multiply the error in (26), or the conditional moment error, by that observable. This assertion does not require that the record itself have a limit, and does not assert convergence of the deleted domains. It is an actual deletion comparison, including zero couplings, derived from the loss bias rather than a logarithmic thermal budget.

## Limitation

The new scale in (12) is a necessary lower bound on a local variance-collapse time. The presently available collapse estimates operate at larger times and therefore do not contradict it. The independence in (18) permits an independent or vanishing microscopic energy limit. The concentration in (21) and free-complement transfer (26) concern the particular loss-biased component law; no competing lower bound on its macroscopic covariance effect follows from three-dimensional current geometry here. In particular, no uniform residual-source restart estimate, limiting-domain identification, or current-intersection lower bound is implicit in these deductions.

The conclusion is a constrained Gaussian alternative under (1), not exclusion of that alternative. The full pure-power non-Gaussian conformal-limit problem remains unresolved.

## Review

The research lead and two existing independent reviewers, `local_lambda_derivative` and `boundary_cumulant_search`, each read and passed the complete written proof through (26). Their checks covered the selector's squared-covariance bound, thermal constants and probe quantifiers, energy tilt and independence, loss-Palm normalization, cross-probe bound, fresh-sign FK deletion coupling, conditional moment transfer, and explicit finite-volume diagonal. Separate collaborating helpers checked the thermal substitution and deletion coupling; `tilt_audit` also read and passed the written deletion extension. The nonzero-test and eventual positive-coupling conditions were made explicit after review; varying record observables are required to be uniformly bounded. Local links, equation numbering, and math delimiters were checked.
