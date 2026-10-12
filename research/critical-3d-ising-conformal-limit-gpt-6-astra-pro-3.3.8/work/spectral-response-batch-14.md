# Original energy response at finite susceptibility and along local cooling

Unit: **Ising 3.3.8**. Author: **audit_base**. 2026-10-12 UTC.

This is an author derivation from the fixed main snapshot
`63a39a234d604e289221b6c7de66893e6e23f8b2`. It has not yet received its
designated non-author review. The newly read marked-edge dispersion in
plain-3 is credited below; its critical-energy theorem is not reported
again as new.

There are two additions. First, at every original homogeneous
subcritical temperature, the energy susceptibility and its full momentum
covariance satisfy a bound in terms of the logarithmic derivative of the
ordinary spin susceptibility. This statement does not select or assume
either classical-amplitude branch. Second, on the positive classical
branch, the new homogeneous defect window keeps the marked-edge
potential nondegenerate along an actual bounded-region cooling path.
That pays a stronger full-spin local-cooling entropy window. Neither
addition identifies thermal differentiation with physical dilation or
constructs the anomalous field in the original problem.

## 1. Model, pressure convention, and inherited inputs

Fix once and for all \(0<\beta_*<\beta_c\). In Sections 2–5 the law is
the original zero-field nearest-neighbor free Ising state at
\(\beta\in[\beta_*,\beta_c)\). Write

\[
G_\beta(x)=E_\beta\sigma_0\sigma_x,\qquad
\chi_\beta=\sum_{x\in\mathbb Z^3}G_\beta(x)<\infty.
\tag{SR1}
\]

Every unoriented lattice bond is indexed exactly once by \((x,i)\),
\(x\in\mathbb Z^3\), \(i\in\{1,2,3\}\), and denotes
\(\{x,x+e_i\}\). Put \(\epsilon_{x,i}=\sigma_x\sigma_{x+e_i}\).
The pressure is per lattice site, with no division by inverse temperature:

\[
p(\beta)=\lim_{\Lambda\uparrow\mathbb Z^3}
\frac1{|\Lambda|}\log
\sum_{\sigma\in\{-1,1\}^{\Lambda}}
\exp\!\left\{\beta\sum_{\substack{x,i\\x,x+e_i\in\Lambda}}
\epsilon_{x,i}\right\}.
\tag{SR2}
\]

Thus \(p(0)=\log2\). We call \(\mathcal C_\beta=p''(\beta)\) the
bond-energy susceptibility. A thermodynamic convention that includes
\(\beta^2\) in the specific heat differs by that explicit factor.
There is no hidden \(1/2\), oriented-edge doubling, or \(\beta\) in
\(\epsilon_{x,i}\).

The inherited inputs are as follows.

- GKS, Lebowitz, finite energy, finite subcritical susceptibility, and
  the original three-dimensional pointwise infrared/MMS upper bound:
  \(0<G_\beta(x)\le G_c(x)\le C_0/(1+|x|_\infty)\).
  The upper bound is unconditional; a lower Coulomb asymptotic is not
  used in Sections 2–5.
- For each fixed marked pair \(a,b\), the DSS matrix
  \(Q^{ab}_{uv}=-\kappa_{4,\beta}(\sigma_u,\sigma_v,\sigma_a,\sigma_b)\)
  is positive semidefinite on every finite list. Its exact scope and
  actual free-state passage are in the fully read
  [native inverse-covariance note](../../critical-3d-ising-conformal-limit-3/work/native-scale-comparison.md).
- The decomposition of a fixed marked-edge covariance into Gram and
  correlation-ratio dispersion is the new result in plain-3's fully read
  [native energy curvature](../../critical-3d-ising-conformal-limit-3/work/native-energy-curvature.md),
  equations (9)–(12). Section 3 repeats its short algebra to specify the
  different, summable all-space weight used here.
- The endpoint corollaries SR18a–SR18c additionally use the actual
  same-temperature finite-response inequality and the divergence of
  the original critical susceptibility. Their precise source scope
  and short integration are given in Section 5. They assume no
  susceptibility exponent or amplitude branch.

The branch-dependent Section 6 separately uses the positive classical
field theorem, raw fourth-deficit coupling order, finite NB2, exact
finite nonuniform attenuation, and the new homogeneous defect window.
Their uses are identified there. No Gaussian premise, Euclidean tangent,
deficit decay or classical amplitude enters Sections 2–5.

All constants in Sections 2–5 depend only on \(\beta_*\), the fixed
model and its pointwise upper-bound constant. In particular they do not
depend on how close \(\beta<\beta_c\) is to criticality.
In SR18b–SR18c the constants may also depend on the indicated fixed
cutoff and, for the weighted integral, on its fixed exponent.

## 2. Actual derivative identities and their summability

For each positive coordinate direction define

\[
\begin{aligned}
A_i(\beta)&=\sum_{u,v\in\mathbb Z^3}
\operatorname{Cov}_\beta(\epsilon_{0,i},\sigma_u\sigma_v),\\
B_i(\beta)&=\sum_{x\in\mathbb Z^3}\sum_{j=1}^3
\operatorname{Cov}_\beta(\epsilon_{0,i},\epsilon_{x,j}).
\end{aligned}
\tag{SR3}
\]

Every summand is nonnegative by GKS. Lebowitz gives

\[
\begin{aligned}
\operatorname{Cov}_\beta(\epsilon_{0,i},\sigma_u\sigma_v)
&\le G_\beta(u)G_\beta(v-e_i)
+G_\beta(v)G_\beta(u-e_i),\\
A_i(\beta)&\le2\chi_\beta^2.
\end{aligned}
\tag{SR4}
\]

The corresponding bound for \(B_i\) is a finite sum of translates of
\(\sum_xG_\beta(x)G_\beta(x+z)\), with \(|z|_1\le2\). It is finite
by Cauchy–Schwarz and \(\sum_xG_\beta(x)^2\le\chi_\beta\).

On a compact subcritical parameter interval choose a larger, still
subcritical \(\bar\beta\). Every product in these Lebowitz bounds is
dominated by the same product at \(\bar\beta\), whose all-space sums
are finite. Finite free-volume differentiation can consequently pass
first to every fixed correlation and then through the displayed sums.
This is the same dominated subcritical passage recorded in the native
inverse-covariance note. It uses no critical derivative.

The direction factors are exactly

\[
\boxed{
\chi_\beta'=\sum_{i=1}^3 A_i(\beta),\qquad
p'(\beta)=\sum_{i=1}^3G_\beta(e_i),\qquad
p''(\beta)=\sum_{i=1}^3B_i(\beta).
}
\tag{SR5}
\]

For the first identity differentiate \(\sum_yE_\beta\sigma_0\sigma_y\):
the derivative is the sum over \((x,i),y\) of
\(\operatorname{Cov}_\beta(\sigma_0\sigma_y,\epsilon_{x,i})\).
Translate by \(-x\), then set \(u=-x\), \(v=y-x\). This is a bijection
of the ordered pair indices and gives \(A_i\), without a factor two.
The energy derivative similarly gives \(B_i\).

For completeness, the pressure normalization in SR2 gives the middle
identity without a boundary term in the limit. The finite-volume
pressure derivative is the mean of all internal bond expectations per
site. Far from the free boundary these expectations converge to the
homogeneous state; the bounded boundary contribution per site vanishes.
Integrating over a fixed subcritical interval and using bounded
convergence gives the integral of \(\sum_iG_\beta(e_i)\) as the pressure
increment. The local derivative passage just justified makes this
function continuously differentiable there, yielding the last identity.
Cubic symmetry also implies \(A_i=\chi_\beta'/3\), but the proof below
needs only the summed identities.

## 3. Summable marked-edge dispersion

Fix one marked native edge \(e=\{a,b\}\). Put
\(\tau_*:=\tanh\beta_*>0\). Neighboring-site GKS yields

\[
G_\beta(a-b)\ge\tau_*,\qquad
\tau_*G_\beta(u-b)\le G_\beta(u-a)
\le\tau_*^{-1}G_\beta(u-b).
\tag{SR6}
\]

Define

\[
H_u=\sqrt{G_\beta(u-a)G_\beta(u-b)},\quad
r_u=\sqrt{G_\beta(u-a)/G_\beta(u-b)},\quad
W_e=\sum_uH_u.
\]

Then \(r_u\in[\sqrt{\tau_*},\tau_*^{-1/2}]\), and

\[
cG_\beta(u-a)\le H_u\le CG_\beta(u-a),\qquad
c\chi_\beta\le W_e\le C\chi_\beta<\infty.
\tag{SR7}
\]

Since \(Q^{ab}_{uu}=2H_u^2\), the DSS matrix has unit Gram vectors
\(v_u\) with \(Q^{ab}_{uv}=2H_uH_v\langle v_u,v_v\rangle\).
A countable Hilbert realization is obtained by completing the
pre-Hilbert space generated by this positive kernel. Set \(z_u=(v_u,r_u)\).
These vectors are uniformly bounded. The inherited exact identity is

\[
\operatorname{Cov}_\beta(\sigma_a\sigma_b,\sigma_u\sigma_v)
=H_uH_v\left[\|v_u-v_v\|^2+
\frac{(r_u-r_v)^2}{r_ur_v}\right].
\tag{SR8}
\]

Indeed the two Wick cross terms equal
\(H_uH_v(r_u/r_v+r_v/r_u)\), and subtracting the Gram term gives SR8.
The scalar ratio term is retained. Uniform bounds on \(r_u\) imply

\[
cH_uH_v\|z_u-z_v\|^2
\le\operatorname{Cov}_\beta(\sigma_e,\sigma_u\sigma_v)
\le CH_uH_v\|z_u-z_v\|^2.
\tag{SR9}
\]

The Bochner sum \(\bar z_e=W_e^{-1}\sum_uH_uz_u\) exists, because
the vectors are bounded and \(W_e<\infty\). If
\(A_e=\sum_{u,v}\operatorname{Cov}_\beta(\sigma_e,\sigma_u\sigma_v)\),
the weighted barycenter identity now gives

\[
\sum_uH_u\|z_u-\bar z_e\|^2
\le\frac{C A_e}{W_e}
\le C\frac{A_e}{\chi_\beta}.
\tag{SR10}
\]

Every sum here is absolutely finite: boundedness of \(z_u\) and
summability of \(H_u\) suffice, while SR4 independently bounds \(A_e\).
Equivalently one can use finite truncations and their convergent weighted
means. No constant non-summable spin source is being assigned an infinite
random magnetization; only the deterministic covariance sums are used.

## 4. Energy rows, pressure, and the energy spectrum

For \(R\ge2\), split the other energy bonds into those with an endpoint
within distance \(R\) of \(a\), and the remaining bonds. Near the
marked edge, Lebowitz and the pointwise infrared upper bound give

\[
\sum_{f\ \mathrm{near}}\operatorname{Cov}_\beta(\sigma_e,\sigma_f)
\le C\sum_{r\le R+2}(r+1)^2(r+1)^{-2}
\le CR.
\tag{SR11}
\]

This includes shared vertices and \(f=e\). On a far bond
\(f=\{u,v\}\), both \(H_u,H_v\le C/R\). Applying the squared triangle
inequality around the same \(\bar z_e\), then summing the degree-six
incidences, proves

\[
\begin{aligned}
\sum_{f\ \mathrm{far}}\operatorname{Cov}_\beta(\sigma_e,\sigma_f)
&\le\frac CR\sum_uH_u\|z_u-\bar z_e\|^2\\
&\le\frac{C A_e}{R\chi_\beta}.
\end{aligned}
\tag{SR12}
\]

Thus, enlarging constants for \(1\le R<2\),

\[
\boxed{
B_i(\beta)\le C\left[R+\frac{A_i(\beta)}{R\chi_\beta}\right],
\qquad R\ge1.
}
\tag{SR13}
\]

There is a version that retains the actual two-point profile. With
\(\mathscr B_\beta(R)=\sum_{|x|_\infty\le R}G_\beta(x)^2\) and
\(q_\beta(R)=\sup_{|x|_\infty\ge R}G_\beta(x)\), the same proof gives

\[
p''(\beta)\le C\left[
\mathscr B_\beta(2R)+q_\beta(R/2)\frac{\chi_\beta'}{\chi_\beta}
\right],\qquad R\ge2.
\tag{SR14}
\]

To see the near term, use SR6 along the at most two unit shifts in the
Lebowitz products to compare them with \(CG_\beta(u-a)^2\). On the far
term use \(q_\beta(R/2)\) in place of \(C/R\). In particular SR14
does not replace the actual subcritical profile by a conjectured power.

Sum SR13 over the three marked directions, use SR5, and choose
\(R=\sqrt{1+\chi_\beta'/\chi_\beta}\). The main unconditional result is

\[
\boxed{
0\le p''(\beta)
\le C\sqrt{1+\frac{\chi_\beta'}{\chi_\beta}},
\qquad
[p''(\beta)]^2
\le C\left(1+\partial_\beta\log\chi_\beta\right).
}
\tag{SR15}
\]

The same row estimate controls all signed bond-energy probes. For every
finitely supported real \(b=(b_{x,i})\), nonnegativity of energy
covariances and \(2|b_eb_f|\le b_e^2+b_f^2\) imply

\[
\boxed{
\operatorname{Var}_\beta\!\left(\sum_{x,i}b_{x,i}\epsilon_{x,i}\right)
\le C\sqrt{1+\frac{\chi_\beta'}{\chi_\beta}}
\sum_{x,i}b_{x,i}^2.
}
\tag{SR16}
\]

The centered linear map therefore extends to \(\ell^2\) bond sources
in \(L^2(\mu_\beta)\). This uses actual energy covariance, not a
Gaussian surrogate.

For the continuous Fourier matrix of the summable bond kernel

\[
\widehat{\mathsf E}_\beta(k)_{ij}
=\sum_xe^{-ik\cdot x}
\operatorname{Cov}_\beta(\epsilon_{0,i},\epsilon_{x,j}),
\]

positivity of covariance and SR16 give, at every momentum,

\[
\boxed{
0\preceq\widehat{\mathsf E}_\beta(k)
\preceq C\sqrt{1+\frac{\chi_\beta'}{\chi_\beta}}\,I_3,
\qquad k\in[-\pi,\pi]^3.
}
\tag{SR17}
\]

Continuity follows from SR3's absolute summability, so the operator bound
is pointwise, not only almost everywhere. No monotonicity of the energy
spectrum in \(k\) or \(\beta\) is asserted.

## 5. Temperature budget and the critical endpoint

For \(\beta_*\le\beta_1<\beta_2<\beta_c\), integration of SR15 gives

\[
\boxed{
\int_{\beta_1}^{\beta_2}[p''(b)]^2\,db
\le C\left[(\beta_2-\beta_1)+
\log\frac{\chi_{\beta_2}}{\chi_{\beta_1}}\right].
}
\tag{SR18}
\]

There is a branch-independent critical endpoint consequence, using one
additional inherited finite-response input. Write
\(\mathcal B_\beta=\sum_xG_\beta(x)^2\). The same-temperature contraction
in [native offcritical mass](../../critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md),
equation (6), is

\[
\beta\mathcal B_\beta\chi_\beta'
\ge\chi_\beta(\chi_\beta-\mathcal B_\beta).
\]

Its ancestor is the symmetric endpoint, unordered-edge finite inequality
(2) in the fully read
[finite response scope review](../../critical-3d-ising-conformal-limit-2/msg/native-response-scope-review.md).
That inequality applies to arbitrary finite nonnegative pair couplings.
At a fixed subcritical temperature, its finite-source free-volume
passage followed by increasing constant sources is justified by the
same finite-susceptibility Lebowitz domination as in Section 2.
The contraction counts both endpoint incidences and has the displayed
coefficient \(\beta\); a critical \(\limsup\) bubble is not substituted
for \(\mathcal B_\beta\).

The pointwise infrared upper bound and \(G_\beta\le G_c\) give, for
\(R\ge1\),
\(\mathcal B_\beta\le CR+C\chi_\beta/R\). With
\(R=\sqrt{\chi_\beta}\), this is
\(\mathcal B_\beta\le C\sqrt{\chi_\beta}\).
The original critical susceptibility is infinite. The free finite-graph
analyticity and GKS suprema over volume and \(\beta<\beta_c\) commute,
so \(G_c(x)=\sup_{\beta<\beta_c}G_\beta(x)\); monotone summation
therefore gives \(\chi_\beta\to\infty\).
Consequently, near enough to \(\beta_c\),
\(\mathcal B_\beta\le\chi_\beta/2\) and
\(\chi_\beta'\ge c\chi_\beta^{3/2}\).
Integrating
\((\chi_\beta^{-1/2})'\le-c/2\) to its zero limit at criticality gives

\[
\boxed{
\chi_{\beta_c-\varepsilon}\le C\varepsilon^{-2},
\qquad 0<\varepsilon\le\varepsilon_0.
}
\tag{SR18a}
\]

Here \(0<\varepsilon_0<\min\{1,\beta_c-\beta_*\}\) is fixed, after
adjusting the constant on any compact subcritical remainder.
This susceptibility upper bound is already recorded in
[collective composite response](../../critical-3d-ising-conformal-limit-3/work/collective-composite-response.md),
equations (5)–(7), whose relevant LF1–180 were read for this
corollary. Its proof uses only the infrared upper bound and the
same-temperature response inequality. The positive-amplitude premises
used later in that source are not needed for SR18a. Nor are the
strictly super-Coulomb power assumptions of the later corollaries in
the offcritical-mass source imported here.

Combining SR18 with SR18a yields the new truncated squared-response
budget

\[
\boxed{
\int_{\beta_*}^{\beta_c-\varepsilon}[p''(b)]^2\,db
\le C\left[1+\log\frac{\varepsilon_0}{\varepsilon}\right],
\qquad 0<\varepsilon\le\varepsilon_0.
}
\tag{SR18b}
\]

For every fixed \(\alpha>0\), it follows that

\[
\boxed{
\int_{\beta_*}^{\beta_c}
(\beta_c-b)^\alpha[p''(b)]^2\,db<\infty.
}
\tag{SR18c}
\]

For a complete endpoint justification put
\(F(t)=\int_{\beta_*}^t[p''(b)]^2\,db\), so \(F(\beta_*)=0\).
For \(T=\beta_c-\varepsilon<\beta_c\), ordinary integration by parts
on a compact subcritical interval gives

\[
\int_{\beta_*}^{T}(\beta_c-b)^\alpha\,dF(b)
=\varepsilon^\alpha F(T)
+\alpha\int_{\beta_*}^{T}
(\beta_c-b)^{\alpha-1}F(b)\,db.
\]

The first term tends to zero by SR18b. Near criticality the integrand
in the second term is bounded by a constant times
\(s^{\alpha-1}[1+\log(\varepsilon_0/s)]\),
where \(s=\beta_c-b\); this is integrable at zero for every
\(\alpha>0\). Away from the endpoint \(F\) is bounded.
Monotone convergence on the nonnegative left side proves SR18c.
No critical second derivative is assumed or defined in this argument.

For example, write \(h=\beta_2-\beta_1\). The exact sum of the two
pressure Bregman increments is

\[
\begin{aligned}
&[p(\beta_2)-p(\beta_1)-h p'(\beta_1)]
+[p(\beta_1)-p(\beta_2)+h p'(\beta_2)]\\
&\hspace{15mm}=h[p'(\beta_2)-p'(\beta_1)]\\
&\hspace{15mm}\le C h^{3/2}
\left[h+\log\frac{\chi_{\beta_2}}{\chi_{\beta_1}}\right]^{1/2}.
\end{aligned}
\tag{SR19}
\]

The last step is Cauchy–Schwarz in temperature. Each bracket is
nonnegative by convexity. This is a pressure-density statement; no
Radon–Nikodym derivative between homogeneous infinite spin laws is used.

The distinction between the weighted and unweighted endpoints is
material. The right side of SR18 diverges as
\(\beta_2\uparrow\beta_c\), because \(\chi_{\beta_2}\to\infty\).
The added input SR18a bounds the divergence of the squared-response
budget by a logarithm and pays SR18c with every positive power weight.
It does not prove that the unweighted critical squared response is
integrable, or that \(p''(\beta_c)\) is finite. Beyond the inherited
upper bound SR18a, no exact susceptibility rate is obtained, and there
is no signed comparison of two critical momenta. The energy upper
bound may be refined using SR14 if an additional actual two-point
profile estimate is paid. None is assumed here.

In particular the unconditional core applies whether \(L_c=0\) or
\(L_c>0\), and makes no claim selecting either case. HC/CR can move
cooled field observations back to the critical normalization in their
proved windows; they do not bound \(\chi_\beta'/\chi_\beta\) uniformly
at the endpoint or turn SR18 into a spatial-scale length estimate.

## 6. Positive-branch local cooling: a uniformly small energy variance

This section has a separate additional premise: the adopted positive
classical branch \(A_c>0\), including its full classical field and
moment theorem. Keep the actual critical free state \(\mu_c\), a cube
\(B_N\) of fixed shape and diameter \(O(N)\), and

\[
F_N=\{e:e\cap B_N\ne\varnothing\},\qquad
E_N=\beta_c\sum_{e\in F_N}\sigma_e,\qquad
\frac{dQ_\theta}{d\mu_c}
=\frac{e^{-\theta E_N}}{E_c e^{-\theta E_N}},
\quad 0\le\theta\le\tfrac12.
\tag{SR20}
\]

Every crossing bond is retained. At each fixed \(N\) this is a bounded
local likelihood on the entire original infinite spin configuration.
It has coupling \((1-\theta)\beta_c\) on \(F_N\), and \(\beta_c\)
elsewhere. Denote its two-point function by \(G_\theta(u,v)\).

Choose a fixed nonnegative compact smooth envelope \(g\) that is
bounded below by \(g_0>0\) on a fixed open neighborhood of every scaled
energy endpoint. In particular, for some fixed \(c_0>0\), it is bounded
below on \(a/N+[-c_0,c_0]^3\) for every endpoint \(a\). Put

\[
\mathfrak V_N=E_c\left(\sum_ug(u/N)\sigma_u\right)^2,\quad
c_u=g(u/N)/\sqrt{\mathfrak V_N},\quad X_N=\sum_uc_u\sigma_u,
\quad \mathfrak D_N=3-E_cX_N^4.
\tag{SR21}
\]

Here \(\mathfrak V_N\asymp_g N^5\) and
\(0\le\mathfrak D_N\le2\), \(\mathfrak D_N\to0\). This compact
envelope normalizer is explicitly separate from this unit's Gaussian
\(A_N\); neither source is silently substituted for the other.
All constants below may additionally depend on \(g\), \(c_0\), the
fixed energy-region geometry and the positive-branch constants.

### 6.1 The actual potential throughout the window

The fully read [native spectral rate](../../critical-3d-ising-conformal-limit-3/work/native-spectral-rate.md),
equation (3), applies to the same fixed envelope after a fixed rescaling
of its compact support. Its convention has \(\delta_N=\mathfrak D_N/2\).
Therefore there is a fixed \(\kappa>0\) such that

\[
\theta N^2\sqrt{\mathfrak D_N}\le\kappa
\quad\Longrightarrow\quad
E_{\beta_c(1-\theta)}\left(\sum_ug(u/N)\sigma_u\right)^2
\ge\tfrac12\mathfrak V_N\ge cN^5.
\tag{SR22}
\]

The factor \(\beta_c\) in the temperature difference is included in
\(\kappa\). This step does not invoke a monotone normalized deficit.

The homogeneous variance lower bound implies, uniformly throughout this
window,

\[
\chi_{c_0N}(\beta_c(1-\theta))
:=\sum_{|x|_\infty\le c_0N}G_{\beta_c(1-\theta)}(x)
\ge cN^2.
\tag{SR23}
\]

Here is the fixed-scale comparison, including its uniformity in
temperature. Tile a cube containing \(\operatorname{supp}g(\cdot/N)\)
by a bounded number of integer translates of a cube of side
\(\ell=\lfloor c_0N/4\rfloor\), padding the containing cube if needed.
Entrywise positivity bounds the source variance by a fixed multiple of
the variance of the sum over these tiles. Covariance Cauchy–Schwarz and
homogeneous translation invariance bound this by the square of the
number of tiles times the variance of one tile. The latter is at most
\(\ell^3\chi_{2\ell}(\beta)\le CN^3\chi_{c_0N}(\beta)\).
Together with SR22 this proves SR23. No comparison of the pointwise
cooled covariance with a positive Coulomb kernel was assumed.

At every \(0\le s\le\theta\), actual coupling order gives

\[
G_{\beta_c(1-s)}(u-v)\le G_s(u,v)\le G_c(u-v).
\tag{SR24}
\]

For a marked edge \(e=\{a,b\}\in F_N\), the adjacent ratio bounds
SR6 hold in \(Q_s\) with \(\tau_*\) replaced by
\(\tanh(\beta_c/2)\). With
\(H_{s,u}=\sqrt{G_s(u,a)G_s(u,b)}\), the envelope total weight obeys

\[
\begin{aligned}
W_{s,e}:=\sum_uc_uH_{s,u}
&\ge cN^{-5/2}
\sum_{|u-a|_\infty\le c_0N}G_{\beta_c(1-s)}(u-a)\\
&\ge cN^{-1/2}.
\end{aligned}
\tag{SR25}
\]

This is the extra potential input needed to run the marked-edge energy
proof along the actual cooling path. It follows from the new
homogeneous window, not from an assumed ordering of bond-energy
covariances.

### 6.2 A pathwise thermal response with the raw deficit retained

Write

\[
b_s=E_{Q_s}X_N^2,\quad
D_s=3b_s^2-E_{Q_s}X_N^4,\quad
\mathcal A_s=\operatorname{Cov}_{Q_s}(X_N^2,E_N).
\tag{SR26}
\]

The inherited fourth-only ordered comparison for a nonnegative source
gives \(0\le D_s\le\mathfrak D_N\). It applies to the raw deficit in
the original fixed normalization, not to \(D_s/b_s^2\).

The following response calculation is first finite. At the actual
couplings of \(Q_s\), let \(Q^{\rm nat}_s\) denote the finite original
native record for source \(c\), and let \(D\) be all energy endpoints.
The finite arbitrary-observer
[NB2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md)
with observer \(1_D\) gives

\[
\left(E_{Q^{\rm nat}_s}|S\cap D|\right)^2
\le4\left(\sum_{u,v\in D}G_s(u,v)^2\right)
\frac{D_s}{2b_s^2}.
\tag{SR27}
\]

All finite couplings are positive, so the observer's potential-support
condition holds. For an additional infinitesimal local cooling by
\(tE_N\), the exact finite nonuniform attenuation formula in
[native thermal stability](../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md#exact-finite-continuity)
gives

\[
\mathcal A_s
\le Cb_s E_{Q^{\rm nat}_s}|S\cap D|
\le C\left(D_s\sum_{u,v\in D}G_s(u,v)^2\right)^{1/2}.
\tag{SR28}
\]

Indeed the logarithmic derivative of each attenuated \(\tanh J_e\)
is bounded when \(J_e\ge\beta_c/2\); the source-variance loss is at
most its original normalized native occupation sum. The degree-six
bound pays occupied edges by at most \(3|S\cap D|\). The factor
\(b_s\) in this variance derivative cancels the \(b_s^{-1}\) in SR27
exactly. No normalized-deficit monotonicity or lower variance is needed
in this cancellation.

Since \(D\) has diameter \(O(N)\) and \(G_s\le G_c\),
\(\sum_{u,v\in D}G_s(u,v)^2\le CN^4\). Consequently

\[
\boxed{\mathcal A_s\le CN^2\sqrt{\mathfrak D_N}.}
\tag{SR29}
\]

This bound passes from finite free boxes to \(Q_s\) at each fixed
\(N,s\): both \(X_N\) and \(E_N\) are bounded local spin
polynomials. Finite raw deficits are bounded by the original critical
\(\mathfrak D_N\) through the same ordered comparison. Thus the bound
is uniform before exhaustion. The proof uses only finite NB2 and finite
attenuation; it need not exchange any growing-volume native record with
the scale limit.

### 6.3 Uniform energy variance and the full-spin information window

At each fixed \(s\), use the actual \(Q_s\) DSS matrix and the same
finite-support envelope as in SR25. Write
\(A_{s,e}=\operatorname{Cov}_{Q_s}(X_N^2,\sigma_e)\). The weighted
barycenter proof of SR8–SR10 now has weights \(c_uH_{s,u}\), and gives

\[
\sum_uc_uH_{s,u}\|z_{s,u}-\bar z_{s,e}\|^2
\le C A_{s,e}/W_{s,e}.
\tag{SR30}
\]

For far energy edges, \(H_{s,u}\le C/R\) and every energy endpoint
has \(c_u\ge cN^{-5/2}\). The degree bound and SR25 therefore give

\[
\sum_{f\ \mathrm{far}}
\operatorname{Cov}_{Q_s}(\sigma_e,\sigma_f)
\le\frac{CN^{5/2}}R\frac{A_{s,e}}{W_{s,e}}
\le\frac{CN^3}R A_{s,e}.
\tag{SR31}
\]

The near sum remains \(\le CR\) by SR24 and Lebowitz. Sum over
\(e\in F_N\), retaining \(\mathcal A_s=\beta_c\sum_eA_{s,e}\) and
the two factors \(\beta_c\) in \(\operatorname{Var}E_N\). Fixed
\(\beta_c\) factors are absorbed into constants. SR29 yields

\[
\operatorname{Var}_{Q_s}E_N
\le CN^3\left[R+\frac{\mathcal A_s}R\right]
\le CN^3\left[R+\frac{N^2\sqrt{\mathfrak D_N}}R\right].
\tag{SR32}
\]

This remains valid when \(R\) exceeds the diameter of the energy
region. Take \(R=\sqrt{1+N^2\sqrt{\mathfrak D_N}}\). We have proved

\[
\boxed{
\theta N^2\sqrt{\mathfrak D_N}\le\kappa
\quad\Longrightarrow\quad
\sup_{0\le s\le\theta}\operatorname{Var}_{Q_s}E_N
\le C[N^3+N^4\mathfrak D_N^{1/4}].
}
\tag{SR33}
\]

There is no assertion that the energy variance is monotone in cooling.
SR33 proves its upper bound separately in every actual path law.

Put \(a_N=N^{-1}+\mathfrak D_N^{1/4}\), and define the scalar log
normalizer
\(\mathcal L_N(t)=\log E_c\exp\{-t(E_N-E_cE_N)\}\).
At each fixed \(N\), differentiation is exact:
\(\mathcal L_N(0)=\mathcal L_N'(0)=0\) and
\(\mathcal L_N''(t)=\operatorname{Var}_{Q_t}E_N\). Thus

\[
\begin{aligned}
D_{\rm KL}(\mu_c\Vert Q_\theta)&=\mathcal L_N(\theta),\\
D_{\rm KL}(Q_\theta\Vert\mu_c)&=
\theta\mathcal L_N'(\theta)-\mathcal L_N(\theta),\\
D_{\rm KL}(\mu_c\Vert Q_\theta)
+D_{\rm KL}(Q_\theta\Vert\mu_c)
&=\theta\mathcal L_N'(\theta)
\le C(\theta N^2)^2 a_N,\\
\|Q_\theta-\mu_c\|_{\rm TV}&\le C\theta N^2\sqrt{a_N},
\end{aligned}
\tag{SR34}
\]

under the condition of SR33. The TV bound follows from Pinsker with
\(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\). These are the complete
infinite spin laws, whose density is precisely the bounded local
likelihood in SR20. There is no field projection or observation noise.

In particular a sufficient growing window is

\[
\boxed{
(\theta_NN^2)^2
\bigl(N^{-1}+\mathfrak D_N^{1/4}\bigr)\longrightarrow0.
}
\tag{SR35}
\]

It automatically implies \(\theta_N\le1/2\) eventually because
\(a_N\ge N^{-1}\), and implies the hypothesis of SR33 because
\((\theta_NN^2)\sqrt{\mathfrak D_N}
\le C(\theta_NN^2)\sqrt{a_N}\) for \(\mathfrak D_N\le2\).
Both entropy directions and total variation then vanish. The onsite
term \(N^{-1}\) is retained; when the deficit term dominates, SR35 is
the sufficient condition \(\theta_NN^2\mathfrak D_N^{1/8}\to0\).
No decay rate of \(\mathfrak D_N\) is assumed.

The added step beyond plain-3's already proved critical variance is the
uniform bound SR33, paid by SR22–SR29. It removes the exponential factor
from a fixed-critical-variance argument by controlling the entire path
itself. It does not reach the actual variance crossover, assert an
infinite homogeneous likelihood, or remove the positive-branch premise.

## 7. Provenance and remaining original-model requirements

The directly read proof inputs, with the partial read explicitly
identified, have fixed-snapshot blobs:

| Source | Blob | Contribution retained as input |
| --- | --- | --- |
| plain-3 `native-energy-curvature.md` | `aaba91fafbab81553cf285d028b683d4db32dd2c` | Marked-edge Gram and correlation-ratio dispersion, and the prior critical-energy calculation |
| plain-3 `native-spectral-rate.md` | `28aec37a8ab95ec2fe72e1d2cb3aee3a7d879e6f` | Positive-branch homogeneous source-variance window used in SR22 |
| plain-3 `native-scale-comparison.md` | `7db1748327847662e001bc7c4babf0a05b32af74` | Adopted DSS matrix, its actual-law passage, and compact-subcritical differentiation scope |
| unit 3.3.1 `native-mean-bubble-bridge.md` | `f0797b11651fb04ea370486565a62f087bd3ea19` | Finite arbitrary-observer NB2 only |
| plain-2 `native-thermal-stability.md` | `061dd86b6e29d1aa0fbcb857847657b730da735a` | Exact finite nonuniform attenuation with the actual source normalizer |
| plain-2 `native-response-scope-review.md` | `10cb494297a353f959492e22c11b132fc10c4330` | Full finite-response scope and symmetric endpoint convention; input for SR18a only |
| plain-2 `native-offcritical-mass.md` | `d8858772a223bf7af54f63be08e167327b2c9697` | Full same-temperature finite-source contraction and subcritical passage; its later power assumptions are not adopted |
| plain-3 `collective-composite-response.md` | `cc8fd89a2bd5e86630cd745e551df76ad4d42341` | Partial read LF1–180; the inherited unconditional susceptibility upper bound (5)–(7) |

The raw fourth-order coupling comparison and the classical field theorem
remain inherited inputs in Section 6; their upstream proofs are not
re-certified here. The read-only audit specifies which other texts were
fully read, partially read, or only received as report-level context.
The unconditional core does not import the Euclidean-tangent step from
the momentum theorem.

The new content is the summable all-space choice of marked-edge weight,
its exact pressure/susceptibility direction count, the energy-spectrum
and squared-response budget SR13–SR19, and the separately conditional
pathwise energy/information extension SR22–SR35. The author does not
claim literature priority from a limited repository keyword search.

Neither theorem supplies a finite critical susceptibility, a uniform
critical logarithmic derivative, a signed critical dispersion drift or
summable dilation error. The conditional path theorem leaves the sign
of \(A_c\) unresolved. The original fixed pure-power normalization,
whole-real-mesh non-Gaussian field and all moments, and full Möbius
covariance therefore remain unproved. The scope of HC/CR is retained,
including the separate cost of large sources and physical derivatives;
it is not expanded by renaming a thermal or heat-bath parameter as a
spatial scale.
