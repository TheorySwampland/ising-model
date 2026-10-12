# Original-pool optimal prediction

Ising 3.3.1. P62 / OPP, 2026-10-12 UTC. New proof authors: Lacia (/root) for Sections 1–5 and the source-biased exponential estimate; /root/peer_audit_b for the same-observer no-hit energy transfer in Section 6 and author-side checks. /root/peer_audit_a supplied source-contract checks and the separate unsuccessful light-component audit. None is an independent reviewer. This author version awaits a separate complete review; the eventual review record does not rewrite this historical statement.

The original fixed-power, full-real-mesh non-Gaussian conformal scaling-limit proposition remains **OPEN in O1–O5**. This note proves an upper bound for the entire optimal nonlinear predictor in the unchanged original Gaussian-pool experiment. It neither proves a positive predictor nor replaces the unpaid physical-response lower bound.

## 1. Statement and unchanged experiment

Use the original finite free zero-field ferromagnetic nearest-neighbour graph first, with coupling \(J>0\), a nonzero nonnegative source \(w\), and
\[
 M_w=\sum_z w_z\sigma_z,\quad
 V=\langle M_w^2\rangle>0,\quad W=\sum_z w_z,\quad
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2},\quad
 \pi(a,b)=\frac{w_aw_bG(a,b)}V.
 \tag{OPP1}
\]
The finite algebra keeps an arbitrary comparison unit \(\lambda>0\).
The original probability \(P\) draws the generating ordered pair \((a,b)\) and an independent ordered target pair \((x,y)\), both with law \(\pi\), then the original integer currents with sources \((a\triangle b,\varnothing)\). Repeated physical labels are retained. Let \(N=n_1+n_2\). Run precisely the stipulated nominal NS policy to its ordinary completion, preserving every queried integer and the stipulated proper history. Write \(\beta\) for the existing full observer record, including its four marks. The actual pool is \(E=A_\beta\cup V(F_\beta)\), including queried-zero endpoints.

Append the original CFK/SSG kernel. Give each complete raw \(N\)-component an independent fair color \(q\); on equal-\(q\) edges use the original independent augmentation coins \(1-e^{-2J}\); let \(\Omega\) contain the positive support of \(N\) and the successful eligible coins. On every complete augmented component \(C\), independently sample a fair first-spin sign \(\epsilon_C\), and put
\(\sigma_z^1=\epsilon_C,\ \sigma_z^2=q_C\epsilon_C\).
Denote this extension of \(P\) by \(\overline P\). No independence of \(q_C\) conditional on \(\Omega\) is assumed.

Let \(j\) be any actual completion density measurable before this coloring, with \(0\le j\le B<\infty\), and let \(m=E_Pj\). In particular the two stipulated IRM/RPF choices \(j^\chi,j^{\min}\) are allowed. A growing bound \(B_R\) is retained explicitly. The physical target and the unchanged observed channels are
\[
 U=\frac{M_1M_2}{V},\quad M_i=M_w(\sigma^i),\qquad
 Y_z^i=\sqrt{\alpha w_z/\lambda}\,\sigma_z^i+Z_z^i
 \quad(z\in E,\ i=1,2),\qquad
 \mathscr O=\sigma(\beta,Y_E^1,Y_E^2).
 \tag{OPP2}
\]
Here \(\alpha\ge0\) is deterministic and finite, and the original noises are independent standard Gaussians, independent of all pre-noise variables. All expectations below include these same noises when needed. On the finite measure \(\mathfrak F=j\overline P\), define
\[
 \mathscr E_j(\alpha)
 =\int\big(E_{\mathfrak F/m}[U\mid\mathscr O]\big)^2\,d\mathfrak F
 \quad(m>0);
 \qquad \mathscr E_j(\alpha)=0\quad(m=0).
 \tag{OPP3}
\]
No zero-mass law is normalized. This is WPV33's actual optimal energy, not its lower Rayleigh certificate.

Let \(\mathcal B\) be the complete original base colored-FK law. Its physical replicas are independent original Ising spins; conditional on their overlap \(q\), the free FK parameter on equal-\(q\) edges is \(1-e^{-4J}\). This differs from the augmentation probability above. For its complete components define
\[
 a_C=\sum_{z\in C}w_z,\quad b_C=\sum_{z\in C\cap E}w_z,\quad
 r_C=\frac{a_C^2}{V},\quad \rho=\sum_Cr_C,\quad
 d=\sum_Cq_Cr_C,\quad r_*=\sup_Cr_C,\quad T_4=\sum_Cr_C^2,
\]
\[
 \upsilon=\operatorname{Var}_{\mathcal B}\rho,\quad
 s=\upsilon+\delta,\quad t=\tfrac32\upsilon+\delta,\quad
 X=\frac{W_E}{\lambda},\quad L_E=(E_P X^2)^{1/2}.
 \tag{OPP4}
\]
The notation \(b_C\) and \(X\) refers to the original record in the full experiment; the unselected \(\mathcal B\) definitions of \(\rho,d,T_4\) do not need that record. Include isolates and zero-weight components.

Set \(f(0)=g(0)=0\), and on the ranges used here set
\[
 f(s)=s[1+2\log(96/s)]\quad(0<s\le1),\qquad
 g(t)=t[1+\{2\log(7680/t)\}^3]\quad(0<t\le3/2).
 \tag{OPP5}
\]
Then the finite-graph assertion is
\[
 \boxed{\quad
 \mathscr E_j(\alpha)\le
 B\,[f(s)+4\alpha L_E\sqrt{g(t)}].
 \quad}
 \tag{OPP6}
\]
The exact finite \(L_E\) is part of the statement. No homogeneous convolution estimate is asserted on a finite or deleted graph.

For the prescribed infinite-volume critical free model on \(\mathbb Z^3\), put, at each real \(R\ge1\),
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 \lambda_R=\sum_z w_R(z)G(0,z),\qquad
 p_{\rm D}=\tanh^2\beta_c>0.
\]
The original GM/SP/PPD pool bound \(L_{E,R}\le\sqrt2/p_{\rm D}\) gives
\[
 \boxed{\quad
 \mathscr E_{j,R}(\alpha_R)\le B_R
 \left[f(\upsilon_R+\delta_R)
 +\frac{4\sqrt2\alpha_R}{p_{\rm D}}
       \sqrt{g(\tfrac32\upsilon_R+\delta_R)}\right].
 \quad}
 \tag{OPP7}
\]
All the measures, the observer, the two ordered priors, \(V_R,\lambda_R\), the cap/guard and the nominal record in this formula are unchanged.

## 2. Exact prediction after an upper-bound enlargement

For this calculation only, reveal
\[
 \mathscr A=\sigma(a,b,x,y,n_1,n_2,\beta,q,\Omega).
 \tag{OPP8}
\]
The actual observer stays \(\mathscr O\). Both \(j\) and \(E\) are fixed given \(\mathscr A\), and conditional on it the first signs \(\epsilon_C\) are still independent fair signs, also under \(\mathfrak F/m\) wherever that law has positive mass. Revealing the entire pre-spin current record is essential: a proper-prefix Bayes factor is not discarded.

For a component \(C\), the observations of the two replicas are observations of the same binary sign, with known opposite or equal coefficients according to \(q_C\). Their sufficient statistic has total precision
\[
 \tau_C=\frac{2\alpha b_C}{\lambda}.
 \tag{OPP9}
\]
In particular the factor two counts both actual channels. The posterior mean is \(\tanh T_C\), where conditional on the sign,
\(T_C=\tau_C\epsilon_C+\sqrt{\tau_C}\,Z_C\).
Different components have independent observations and posterior means given \(\mathscr A\). Define
\[
 Q(u)=E_{Z\sim N(0,1)}\tanh^2(u+\sqrt u Z),\qquad Q(0)=0.
\]
Then their posterior means have mean zero and second moment \(Q(\tau_C)\).
The standard binary posterior identity gives
\(Q(u)=E\tanh(u+\sqrt u Z)\).
Since \(E\tanh(\sqrt u Z)=0\) and \(\tanh\) is one-Lipschitz,
\[
 0\le Q(u)\le\min\{1,u\}\quad(u\ge0).
 \tag{OPP10}
\]
This is the existing SSG20 argument, reproduced with the current two-channel precision.

The exact quadratic sign expansion is
\[
 U=d+2\sum_{\substack{C<D\\q_C=q_D}}
       q_C\sqrt{r_Cr_D}\,\epsilon_C\epsilon_D.
 \tag{OPP11}
\]
Indeed the diagonal contributes \(q_Ca_C^2/V\), and a distinct unordered pair contributes
\((q_C+q_D)a_Ca_D/V\). Replace every \(\epsilon_C\) by its posterior mean to get the conditional predictor given \((\mathscr A,Y)\). Distinct unordered products are orthogonal under the true output law: a component occurring once supplies a mean-zero factor. Each is also orthogonal to the constant term. Thus
\[
 \int\!\big(E_{\mathfrak F/m}[U\mid\mathscr A,Y]\big)^2d\mathfrak F
 =E_{\overline P}\!\left[
 j\left\{d^2+
 4\sum_{\substack{C<D\\q_C=q_D}}
 r_Cr_DQ(\tau_C)Q(\tau_D)\right\}\right].
 \tag{OPP12}
\]
The right side has already averaged the original Gaussian noises and first signs. Conditional Jensen, applied under the same selected law, bounds the actual OPP3 energy above by OPP12. This enlargement is not a legal positive certificate for the original observer.

Let \(S=\sum_Cr_CQ(\tau_C)\). From OPP9–10,
\[
 S\le\min\{\rho,2\alpha r_*X\},\qquad
 4\sum_{\substack{C<D\\q_C=q_D}}r_Cr_DQ(\tau_C)Q(\tau_D)
 \le2S^2\le4\alpha\rho r_*X.
 \tag{OPP13}
\]
The last inequality uses \(\min(a^2,b^2)\le ab\) for nonnegative \(a,b\); it requires no independence between the record and the latent components. Applying Cauchy only after the exact expansion gives
\[
 \mathscr E_j(\alpha)\le
 B E_{\overline P}d^2+
 4B\alpha L_E
       \big(E_{\overline P}[\rho^2r_*^2]\big)^{1/2}.
 \tag{OPP14}
\]

## 3. The exact source bias and its moment cost

CFK F7–9, with all diagonal ordered pairs retained, gives the marginal identity
\[
 \overline P_{a,b,q,\Omega}
 =\frac{w_aw_b}{V}\,1_{\{a\leftrightarrow b\ {\rm in}\ \Omega\}}
       \mathcal B(dq,d\Omega),\qquad
 \overline P_{q,\Omega}=\rho\mathcal B,\qquad E_{\mathcal B}\rho=1.
 \tag{OPP15}
\]
It also holds after appending the same conditional first signs. The independent target prior integrates to one only in these unselected marginal statements. A selected output has a further conditional \(j\) factor, bounded by \(B\); it is not generally \(\rho\mathcal B\). OPP14 has already used that bound without deleting any source weight. No density identity for the entire original integer-current space is asserted.

Here are the needed WPV/BFV moment facts, with their calculations. Under the base law let
\(H=(M_1^2+M_2^2)/(2V)\). Its physical replicas are independent, and
\[
 \rho=E_{\mathcal B}[H\mid q,\Omega],\qquad
 d=E_{\mathcal B}[U\mid q,\Omega].
\]
The usual nonnegative-source Ising Wick bound
\(\langle M_w^{2k}\rangle\le(2k-1)!!V^k\), conditional Jensen, and independence give
\[
 E_{\mathcal B}\rho^k\le E_{\mathcal B}H^k
 \le2^{-k}\sum_{r=0}^k {k\choose r}
             (2r-1)!!(2k-2r-1)!!=k!\quad(k\ge0).
 \tag{OPP16}
\]
The last equality follows by squaring the series \((1-z)^{-1/2}\). This is not a higher-cumulant monotonicity assertion. At order two the exact fourth moment yields
\(E\rho^2\le2-\delta\), so \(0\le\upsilon\le1-\delta\), and \(0\le\delta\le1\).

Conditionally expanding \(M_1^4\) gives \(3V^2\rho^2-2V^2T_4\).
Writing \(P_\pm=(M_1\pm M_2)/2\), the disjoint component-sign sums give
\(E(P_+^2P_-^2\mid q,\Omega)=V^2(\rho^2-d^2)/4\).
But \(P_+^2P_-^2=(M_1^2-M_2^2)^2/16\), and the base replicas are independent. Hence
\[
 E_{\mathcal B}d^2=\upsilon+\delta=s,\qquad
 E_{\mathcal B}T_4=\tfrac32\upsilon+\delta=t,\qquad
 0\le s\le1,\quad s\le t\le\tfrac32s\le\tfrac32.
 \tag{OPP17}
\]
Pointwise, \(|d|\le\rho\) and \(r_*^2\le T_4\le\rho^2\).

Positive termwise summation in OPP16 gives, for integers \(k\ge0\),
\[
 E_{\mathcal B}[\rho^k e^{\rho/2}]
 \le \frac{k!}{(1-\tfrac12)^{k+1}}.
 \tag{OPP18}
\]
In particular the constants for \(k=3,5\) are \(96,7680\). Split at any \(\rho=L\ge0\):
\[
 E_{\mathcal B}[\rho d^2]\le Ls+96e^{-L/2},\qquad
 E_{\mathcal B}[\rho^3T_4]\le L^3t+7680e^{-L/2}.
 \tag{OPP19}
\]
In the first tail use \(d^2\le\rho^2\), and in the second use \(T_4\le\rho^2\). Choosing respectively \(L=2\log(96/s)\) and \(L=2\log(7680/t)\) proves
\[
 E_{\overline P}d^2=E_{\mathcal B}\rho d^2\le f(s),\qquad
 E_{\overline P}[\rho^2r_*^2]
 \le E_{\mathcal B}[\rho^3T_4]\le g(t).
 \tag{OPP20}
\]
At a zero argument the relevant nonnegative variable is zero almost surely, justifying the stated continuous zero convention. OPP14 and OPP20 prove OPP6.

## 4. The original pool unit and the critical construction

The exact homogeneous critical pool norm is an existing GM/SP/PPD result, rederived in WPV25–26. For clarity, if \(K\) is the complete original raw component of \(a\), \(F_u=(G*w_R)(u)\), and \(B_K=G-G_{G\setminus K}\) is zero-extended on \(K\), GM's original source average gives
\[
 E_PW_K^2+\sum_{u,v}w_R(u)w_R(v)E_P B_K(u,v)^2
 =\frac2{V_R}\sum_{u,v}w_R(u)w_R(v)G(u,v)F_uF_v
 \le2\lambda_R^2.
 \tag{OPP21}
\]
The last inequality is the original positive-spectrum Gaussian convolution bound \(F_u\le\lambda_R\); it is not applied to a deleted graph or a finite box. In the actual SP parity trace, the queried double-even positive-support bits are independent Bernoulli \(p_{\rm D}\). If \(T\) is the queried positive root block, the original padding calculation yields
\(E[W_T^2\mid\text{parity trace}]\ge p_{\rm D}^2W_E^2\), while \(T\subset K\).
Thus \(E_PW_E^2\le2\lambda_R^2/p_{\rm D}^2\), establishing the substitution in OPP7.

The fixed-radius construction is the existing CFK F15–23/SSG contract, not a new local-to-nonlocal inference. First fix source support and physical marks, and take the outer free-box limit of the true currents together with their complete marked components, internal integers and zero boundaries. Complete base augmented-component convergence identifies the colored physical law. Its independent first signs are sampled on those complete components. These components are finite almost surely in the adopted critical construction. Ordinary NS is then run on the already constructed critical current sample.

Next restore the original summable Gaussian at each fixed real \(R\). For \(w^D=w_R1_D\), \(V_D\uparrow V_R\), and the exact two-prior probability of all marks lying in \(D\) is \((V_D/V_R)^2\). The conditional current laws and the appended kernel depend on the marks, not the coefficients of the source. This restores OPP15 and the base moments with the original repeated labels. It does not identify differently defined finite-support selectors.

Define the actual \(j_R,\beta_R,E_R\) directly on that critical sample. Conditional on the full pre-spin field, OPP11 is an absolutely convergent series, bounded in absolute coefficient sum by \(W_R^2/V_R\). The finite ordinary trace has a finite pool almost surely. Components with \(b_C=0\) have \(Q(\tau_C)=0\); countable versions also follow by finite-coordinate conditional-expectation convergence in \(L^2\). At fixed \(R\), \(|U|\le W_R^2/V_R\); nonnegative sums in the upper bounds pass by monotone convergence. No cap-threshold continuity under weak convergence is needed. Only after these fixed-\(R\) identities and the full Gaussian source are established is \(R\) varied through every real scale.

## 5. Consequence and scope

At fixed \(B\), bounded \(\alpha_R\), and this fixed critical coupling, \(s_R=\upsilon_R+\delta_R\to0\) implies
\[
 \mathscr E_{j,R}(\alpha_R)
 =O_{B,\sup\alpha_R,p_{\rm D}}\!
 \left(\sqrt{s_R}\,[\log(1/s_R)]^{3/2}
              +s_R\log(1/s_R)\right)\longrightarrow0.
 \tag{OPP22}
\]
This is a statement about the entire optimal nonlinear predictor. If \(m_R\) has a positive lower bound, its normalized energy also vanishes after division by the actual \(m_R\). With varying \(B_R,\alpha_R\) or \(m_R\), decay requires the corresponding entire right side of OPP7, or that side divided by \(m_R\), to vanish. A rapidly increasing intensity is not covered by a fixed-cost conclusion.

Conversely, a positive lower bound on this actual unnormalized optimal energy, bounded \(\alpha_R,B_R\), and \(\delta_R\to0\), forces a positive lower limit of \(\upsilon_R\). Indeed the continuous right-side envelope tends to zero as \(s\downarrow0\); otherwise a subsequence with \(\upsilon_R\to0\) would contradict the energy floor. For normalized energy also assume a positive mass floor. No such energy floor, Binder collapse family, or unconditional colored-FK variance floor is proved here.

WPV explicitly left optimal-predictor upper control open after proving the whole-pool quadratic coefficient bound. SSG22 already uses a latent-component enlargement for a one-replica Gaussian upper bound; that general method and SSG20's binary channel are credited. The additional step here is the full two-replica quadratic posterior expansion, followed by its exact source-biased \(\rho^3T_4\) payment. Smallness of a single lower certificate is not used to infer OPP22.

## 6. The same-observer no-hit energy payment

This section uses the specified full-mark IRM/RPF observer, not an observer hiding target marks. RPF2 proves that the actual projected densities
\[
 j^\chi=\sum_k d_k\gamma_k\chi_k,\qquad
 j^{\min}=\sum_kd_k\gamma_k\chi_k\omega_k,\qquad
 0\le j^{\min}\le j^\chi\le B
\]
are measurable with respect to its parity record and the retained target marks, hence to \(\beta\) and \(\mathscr O\).
Here \(d_k\) is the actual answered loss and \(\omega_k\) is the normalized LH hit probability integrated out at the same original prefix. IRM17/LH gives
\[
 h=j^\chi-j^{\min},\quad 0\le h\le B,\qquad
 \epsilon=E_Ph\le\delta_R.
 \tag{OPP23}
\]
This is the old same-input no-hit mass payment, on the family where the original positive-deficit cap schedule and masks are already defined. No selector is newly defined at \(\delta_R=0\), and neither physical current nor the completion is replaced.

Because both densities are \(\mathscr O\)-measurable, their conditional predictors equal the same
\(a(\mathscr O)=E_{\overline P}[U\mid\mathscr O]\) wherever their selected laws have positive mass. Therefore, also with the zero-mass convention,
\[
 0\le\mathscr E_{j^\chi}(\alpha)-\mathscr E_{j^{\min}}(\alpha)
 =E_{\overline P}[h\,a(\mathscr O)^2]
 \le E_{\overline P}[hU^2].
 \tag{OPP24}
\]
The last step is conditional Jensen with the same measurable \(h\). It would not be justified for two arbitrary pre-color but observer-unmeasurable densities.

The existing source bias and elementary Wick exponential bound give a uniform physical tail:
\[
 E_{\overline P}e^{|U|/4}
 =E_{\mathcal B}[\rho e^{|U|/4}]
 \le (E_{\mathcal B}\rho^2)^{1/2}
       (E_{\mathcal B}e^{|U|/2})^{1/2}
 \le2.
 \tag{OPP25}
\]
Indeed \(|U|\le H\), \(E_{\mathcal B}\rho^2\le2\), and independence of the base replicas with Wick domination gives
\[
 E_{\mathcal B}e^{H/2}
 =\left\langle e^{M_w^2/(4V)}\right\rangle^2
 \le\left[(1-\tfrac12)^{-1/2}\right]^2=2.
\]
All exponentials are integrated under the unselected law before bounding \(h\); no exponential moment of the selected density is assumed.

For \(B>0\) and \(0<\epsilon\le B\), the finite measure \(h\overline P\) satisfies
\[
 \int 1_{\{|U|>u\}}h\,d\overline P
 \le\min\{\epsilon,2B e^{-u/4}\}.
\]
Integrate \(2u\) times this bound, splitting at \(u=4\log(2B/\epsilon)\), to obtain
\[
 \boxed{\quad
 0\le\mathscr E_{j^\chi}(\alpha)-\mathscr E_{j^{\min}}(\alpha)
 \le16\epsilon\left[
       \{\log(2B/\epsilon)\}^2
       +2\log(2B/\epsilon)+2\right].
 \quad}
 \tag{OPP26}
\]
At \(\epsilon=0\) or \(B=0\) the difference is zero. The bound is independent of the common intensity \(\alpha\), since it controls a change of the same observer-measurable selection through the physical target itself.

For fixed \(B\), the right side is \(O_B(\epsilon\log^2(1/\epsilon))\), and hence \(O_B(\delta_R\log^2(1/\delta_R))\) along \(\delta_R\to0\). To check replacement by the upper mass bound, the derivative of
\(\epsilon[\ell^2+2\ell+2]\), \(\ell=\log(2B/\epsilon)\), is \(\ell^2\ge0\); use \(\min(B,\delta_R)\) if a finite-scale expression is needed. Thus this particular no-hit restriction preserves any fixed positive unnormalized optimal-energy floor, or energy collapse, on the same original family. For normalized energies retain the two actual masses; a lower mass bound plus \(\epsilon\to0\) pays their difference as well, using \(E_{\overline P}U^2\le64\), which follows by integrating OPP25's tail. For an \(\alpha_R^2\)-rescaled comparison the displayed error must separately be \(o(\alpha_R^2)\).

OPP26 does not generate positive energy from the positive hit mass. It removes one specific selection error once an energy statement exists. The unpaid light-first-current/large-connector fee from P60 and the original positive physical-response problem remain open.

## 7. Source and review boundary

The companion [source record](../input/sources/original-pool-optimal-prediction.json) pins every adopted repository input to the read-only main baseline and identifies the precise statements, direct reread scope and inherited limits. It credits peer WPV, RPF, IRM, PPD, SSG and CFK without ranking units by identity. The new posterior formula and no-hit energy transfer require their own review.

The only external analytic input used through those established contracts is standard finite ferromagnetic nonnegative-source Wick domination and the already proved current/FK construction and critical passage. No new higher-cumulant inequality, same-color switching invariance, IIC law replacement, conditional association of original currents, growing-hole estimate, sign-changing-source Wick bound, uniform connector-mass tail, conformal Ward identity or exponent is assumed.

