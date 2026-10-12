# Homogeneous energy spectrum and specific heat

Date: 2026-10-12. Batch baseline: `354c8512`. The complete [entry](../ENTRY.md) was reread. This note uses the original critical and homogeneous subcritical nearest-neighbor Ising laws. It continues the [critical energy and spectral bounds](native-critical-rate.md), keeping the actual temperature-dependent source normalizers in every intermediate estimate. The sign of \(A_c\), the anomalous critical normalization, and the full target remain unresolved.

Fix \(0<\beta_0<\beta_c\). Let \(E_N\) be the sum of the products \(\sigma_u\sigma_v\) over every undirected nearest-neighbor edge meeting the cube \(\Lambda_N\), with each edge counted once. For one fixed smooth nonnegative envelope \(g\) with a sufficiently wide positive plateau, set

\[
M_N=\sum_xg(x/N)\sigma_x,\qquad
d_N=\frac{-\kappa_{4,c}(M_N)}{N^{10}}.
\]

The original critical classical theorem gives \(d_N\to0\) without choosing an amplitude alternative. The first new estimate is uniform over actual homogeneous temperatures:

\[
\boxed{
\sup_{\beta_0\le\beta\le\beta_c}
\frac{\operatorname{Var}_\beta(E_N)}{N^4}
\le C\left[N^{-1}+d_N^{1/7}\right]\longrightarrow0.
}
\tag{R1}
\]

The proof retains the subcritical bubble in the native response bound and uses the envelope potential in the same homogeneous state. It does not assert that energy covariances are monotone in temperature. The original finite-box source variance cancels before exhaustion.

This estimate makes the preceding pointwise bond-energy decay uniform in \(\beta\). Together with the actual massive spin bound, it gives a specific-heat statement for the original pressure \(p(\beta)\):

\[
\boxed{
m_\beta p''(\beta)
\le C d_{m_\beta^{-1}}^{1/7}
\left[1+\log\frac1{d_{m_\beta^{-1}}}\right]^{9/7}
\longrightarrow0
\qquad(\beta\uparrow\beta_c).
}
\tag{R2}
\]

Here \(m_\beta\) is the actual axial inverse exponential spin length. The argument evaluates a single original critical fourth deficit at that physical length and explicitly pays every larger cutoff. It does not assign an exponent to either quantity.

There is also a genuine energy Fourier and transfer conclusion. For a fixed oriented nearest-neighbor bond, its centered covariance has a canonical Fourier density, continuous away from zero, satisfying

\[
\boxed{
\lim_{\rho\downarrow0}
\sup_{\substack{\beta_0\le\beta\le\beta_c\\0<|k|\le\rho}}
|k|\,g_{E,\beta}(k)=0.
}
\tag{R3}
\]

For a bond tangential to the chosen transfer plane, the actual transverse-zero axis is Stieltjes. Its subcritical measure is supported above the squared lattice threshold associated with twice the spin mass, and its low spectral mass is \(o(\sqrt t)\), uniformly in \(\beta\). This is an energy-plane spectral statement, extending the preceding separated local-star transfer estimate. It neither assumes an energy pole nor identifies the bare lattice energy with a continuum Wick square.

## Homogeneous energy control with the original critical deficit

Fix \(0<\beta_0<\beta_c\). Let \(\Lambda_N\) be the lattice cube of radius \(N\), let \(F_N\) contain every nearest-neighbor edge meeting that cube, and keep the fixed energy convention

\[
E_N=\sum_{e\in F_N}\sigma_e.
\]

Choose one nonnegative smooth compact envelope \(g\) which is at least one on a cube containing \(a+\Lambda_N\), after division by \(N\), for every endpoint \(a\) of \(F_N\). For example, a plateau on \([-3,3]^3\) suffices for all large \(N\). Put

\[
M_N=\sum_xg(x/N)\sigma_x,
\qquad V_{\beta,N}=E_\beta M_N^2,
\qquad D_{\beta,N}=-\kappa_{4,\beta}(M_N),
\qquad d_N=\frac{D_{c,N}}{N^{10}}.
\tag{U1}
\]

The classical field theorem gives \(d_N\to0\) without selecting the sign of \(A_c\): on the positive-amplitude alternative this follows from its Gaussian fourth-moment limit; on the zero-amplitude alternative, \(V_{c,N}=o(N^5)\) and \(0\le D_{c,N}\le2V_{c,N}^2\) suffice. These are raw fourth deficits. In particular no monotonicity of their variance-normalized ratios is used below.

The new bound is

\[
\boxed{
\sup_{\beta_0\le\beta\le\beta_c}
\frac{\operatorname{Var}_\beta(E_N)}{N^4}
\le C_{g,\beta_0}\left[N^{-1}+d_N^{1/7}\right]
\longrightarrow0.
}
\tag{U2}
\]

It is a homogeneous-temperature statement. Its proof uses the same finite NB2, bond-deletion response and marked-edge dispersion inputs as [crossover energy response](crossover-energy-response.md), retaining the subcritical bubble and each temperature's actual source normalizer. It does not order energy covariances in temperature.

### Uniform homogeneous source comparison

Write

\[
\chi_{\beta,N}=\sum_{|x|_\infty\le N}G_\beta(x),
\quad B_{\beta,CN}=\sum_{|x|_\infty\le CN}G_\beta(x)^2,
\quad a=\frac{\chi_{\beta,N}}{N^2},
\quad b=\frac{B_{\beta,CN}}N,
\quad \delta=\frac{D_{\beta,N}}{2V_{\beta,N}^2}.
\tag{U3}
\]

The fixed constant \(C\) in the bubble cutoff is large enough to contain every difference of energy endpoints. Changing it by a fixed factor changes only subsequent constants. MMS gives fixed-factor susceptibility comparison uniformly in \(\beta\): \(\chi_{\beta,CN}\le C'\chi_{\beta,N}\). For completeness, the MMS lower comparison on the \(\ell^1\) ball of radius \(N\) gives \(G_\beta(Ne_1)\le C\chi_{\beta,N}/N^3\); its upper comparison bounds all outer sites between radii \(N\) and \(CN\) by that axial value. This proves the asserted comparison, with integer rounding absorbed into constants.

The envelope plateau and row-sum bound consequently give

\[
c_gN^3\chi_{\beta,N}\le V_{\beta,N}
\le C_gN^3\chi_{\beta,N}.
\tag{U4}
\]

The lower bound follows by summing over a cube of order \(N^3\) possible first sites and all displacements in \(\Lambda_N\), with both endpoints inside the plateau. For the upper bound, every source site sees at most a fixed-factor susceptibility cutoff.

The actual critical infrared bound dominates \(G_\beta\) for all these temperatures. Splitting the bubble at any \(R\ge1\) therefore yields

\[
B_{\beta,CN}
\le CR+\frac C R\chi_{\beta,CN}
\le C\left[R+\frac{\chi_{\beta,N}}R\right].
\]

Indeed the inner squared Coulomb kernel has sum \(O(R)\), whereas outside the cutoff \(G_\beta(x)^2\le(C/R)G_\beta(x)\). Taking \(R=\sqrt{\chi_{\beta,N}}\ge1\) proves

\[
\boxed{b\le C\sqrt a.}
\tag{U5}
\]

The inherited raw fourth-deficit coupling comparison, first in finite free boxes and then under their fixed-source exhaustion, gives \(D_{\beta,N}\le D_{c,N}\). Thus

\[
\delta\le C_g\frac{d_N}{a^2}.
\tag{U6}
\]

### Response and dispersion with the actual normalizer

At this fixed \(\beta,N\), set \(X=M_N/\sqrt{V_{\beta,N}}\), \(c_u=g(u/N)/\sqrt{V_{\beta,N}}\), and

\[
\mathcal A=\operatorname{Cov}_\beta(X^2,E_N).
\]

The exact finite response argument retains its own variance before exhaustion. Namely, in an outer free box \(H\), keep these fixed coefficients and write \(b_H=E_{H,\beta}X^2\), \(\Delta_H=-\kappa_{4,H,\beta}(X)\), and \(\delta_H=\Delta_H/(2b_H^2)\). The native endpoint law uses \(b_H\). NB2 for the observer consisting of the energy endpoints, followed by the exact bond-deletion response and the bounded lattice degree, gives

\[
\begin{aligned}
\mathcal A_H
&\le C_{\beta_0}b_HE_{Q_H}|S\cap V(F_N)|\\
&\le C_{\beta_0}b_H\sqrt{\delta_H}
\left(\sum_{u,v\in V(F_N)}G_{H,\beta}(u,v)^2\right)^{1/2}.
\end{aligned}
\]

The potentially small \(b_H\) cancels exactly, since \(b_H\sqrt{\delta_H}=\sqrt{\Delta_H/2}\). Exhausting at fixed \(\beta,N\), and using translation invariance only in the limiting homogeneous covariance, proves

\[
\boxed{
\mathcal A\le C_{\beta_0}\sqrt\delta
\left(N^3B_{\beta,CN}\right)^{1/2}
=C_{\beta_0}N^2\sqrt{\delta b}.
}
\tag{U7}
\]

All spin polynomials differentiated or passed through this limit have fixed finite support. There is no normalized-defect comparison between the finite and infinite states.

For a marked energy edge \(e=\{a,b\}\), let

\[
H_u=\sqrt{G_\beta(u,a)G_\beta(u,b)},
\qquad W_e=\sum_uc_uH_u,
\qquad A_e=\operatorname{Cov}_\beta(X^2,\sigma_e).
\]

The positive marked coupling and GKS imply \(G_\beta(a,b)\ge\tanh\beta_0\), so \(H_u\) is comparable to \(G_\beta(u,a)\), with uniform constants. The complete envelope plateau therefore gives

\[
W_e\ge\frac{c\chi_{\beta,N}}{\sqrt{V_{\beta,N}}},
\qquad
\frac{\sqrt{V_{\beta,N}}}{W_e}
\le\frac{CV_{\beta,N}}{\chi_{\beta,N}}
\le CN^3.
\tag{U8}
\]

This is a bound in the actual homogeneous state, with its own potential and variance. It does not import a critical potential lower bound into a different temperature.

Apply the already proved marked-edge Gram dispersion identity from [native energy curvature, (9)–(15)](native-energy-curvature.md#marked-edge-dispersion). Its near part is at most \(CR\) per marked edge by Lebowitz and the critical Coulomb upper bound. In the far part, the coefficient lower bound \(c_u\ge1/\sqrt{V_{\beta,N}}\) at every energy endpoint and (U8) replace the old critical denominator estimate. Thus, uniformly in \(\beta\),

\[
\operatorname{Var}_\beta(E_N)
\le CN^3\left[R+\frac{\mathcal A}R\right],
\qquad R\ge1.
\]

Taking \(R=\max\{1,\sqrt{\mathcal A}\}\) and using (U7) proves

\[
\frac{\operatorname{Var}_\beta(E_N)}{N^4}
\le C\left[N^{-1}+(\delta b)^{1/4}\right]
\le C\left[N^{-1}+d_N^{1/4}a^{-1/2}b^{1/4}\right].
\tag{U9}
\]

Separately, the ordinary Lebowitz sum gives \(\operatorname{Var}_\beta(E_N)/N^4\le Cb\). Since (U5) implies \(a\ge cb^2\), these bounds combine to give

\[
\begin{aligned}
\frac{\operatorname{Var}_\beta(E_N)}{N^4}
&\le C\left[N^{-1}
+\min\{b,d_N^{1/4}b^{-3/4}\}\right]\\
&\le C\left[N^{-1}+d_N^{1/7}\right].
\end{aligned}
\tag{U10}
\]

The final step splits at \(b=d_N^{1/7}\). Here \(b>0\) because the bubble includes its diagonal. This proves (U2), without a classical-amplitude dichotomy and without monotonicity of energy variance.

## Uniform pointwise decay and the specific heat

At each homogeneous temperature center the six-bond star using that temperature's own mean:

\[
b_{\beta,x}=\sum_{|u-x|_1=1}
\left(\sigma_x\sigma_u-E_\beta\sigma_x\sigma_u\right),
\qquad K_\beta(x)=E_\beta[b_{\beta,0}b_{\beta,x}].
\tag{U11}
\]

The padded local-cut proof in [native critical rate, (E1)–(E13)](native-critical-rate.md#pointwise-native-energy-covariance) uses only homogeneous lattice reflection positivity, the uniform Coulomb majorant and the box-energy variance. All are now uniform on \([\beta_0,\beta_c]\). In particular its first gradient bound has a common constant, and (U2) supplies a common averaged modulus. Therefore

\[
\boxed{
\lim_{R\to\infty}
\sup_{\substack{\beta_0\le\beta\le\beta_c\\|x|_\infty\ge R}}
(1+|x|_\infty)^2K_\beta(x)=0.
}
\tag{U12}
\]

One explicit version of that argument is

\[
\sup_{\substack{\beta_0\le\beta\le\beta_c\\|x|_\infty=n}}
n^2K_\beta(x)
\le C\left[n^{-1/4}+d_{2n}^{1/28}\right],
\tag{U13}
\]

after increasing constants to absorb fixed cube conventions and the smaller \(n^{-1}\) term. The little-o coordinate-gradient estimate is uniform as well, by feeding (U12) into the two reflected diagonal norms in the same proof. Positivity again makes every oriented nearest-neighbor bond covariance a summand dominated by the scalar-star covariance.

For \(\beta<\beta_c\), write \(m_\beta\) for the actual axial inverse exponential spin length. Positive spin transfer gives a probability measure \(\rho_\beta\) with

\[
q_\beta(n):=G_\beta(ne_1)
=\int_{[0,e^{-m_\beta}]}r^n\rho_\beta(dr),\qquad n\ge0.
\tag{U14}
\]

The support assertion follows directly from positivity of the moment measure and the defining exponential decay rate of \(q_\beta\). For \(k=\lfloor n/2\rfloor\), (U14), GKS and the critical infrared bound imply

\[
q_\beta(n)\le e^{-m_\beta(n-k)}q_\beta(k)
\le\frac C{1+n}e^{-m_\beta n/2}.
\]

The finitely many small \(n\) are absorbed uniformly: \(m_\beta\le-\log\tanh\beta_0\) by the nearest-neighbor path lower bound. MMS and then Lebowitz therefore give, with uniform positive constants,

\[
G_\beta(x)\le\frac C{1+|x|_\infty}e^{-c m_\beta|x|_\infty},
\qquad
0\le K_\beta(x)\le\frac C{(1+|x|_\infty)^2}
e^{-c m_\beta|x|_\infty}.
\tag{U15}
\]

Every shifted endpoint in the bondwise estimate differs by a bounded lattice vector, which is paid by the same uniform bound on \(m_\beta\).

Let \(p(\beta)\) be pressure per lattice site with one copy of each undirected nearest-neighbor edge in the Hamiltonian. Its energy susceptibility is

\[
\mathfrak c_\beta=p''(\beta)
=\sum_x\operatorname{Cov}_\beta(h_0,h_x)
=\frac14\sum_xK_\beta(x),
\qquad h_x=\sum_{j=1}^3\sigma_x\sigma_{x+e_j}.
\tag{U16}
\]

Below criticality these sums converge absolutely by (U15). The derivative identity follows first in finite free boxes; on every compact subcritical temperature interval the exponential bound supplies a common summable majorant, permitting the thermodynamic passage. The factor \(1/4\) retains the star's double counting: each of the two stars contains both orientations of every bond, and translation in the summed displacement gives four copies of the positively oriented energy covariance sum. The physical specific heat convention \(\beta^2p''(\beta)\) differs by a bounded positive factor near \(\beta_c\).

Define the actual uniform tail modulus

\[
\eta(R)=\sup_{\substack{\beta_0\le\beta\le\beta_c\\|x|_\infty\ge R}}
(1+|x|_\infty)^2K_\beta(x),
\qquad \eta(R)\longrightarrow0.
\]

For \(|x|_\infty\ge R\), take the geometric mean of (U15) and the bound defining \(\eta(R)\). Shell counting, and the uniform \(O(r^{-2})\) bound inside radius \(R\), give

\[
\boxed{
m_\beta\mathfrak c_\beta
\le C\left[m_\beta R+\sqrt{\eta(R)}\right].
}
\tag{U17}
\]

For each fixed \(R\), first let \(\beta\uparrow\beta_c\), using the inherited \(m_\beta\to0\), and then let \(R\to\infty\). Consequently

\[
\boxed{m_\beta\,p''(\beta)\longrightarrow0.}
\tag{U18}
\]

This is an actual homogeneous nearcritical response estimate. The quartic source comparison, finite NB2 response and marked-edge dispersion are inherited; the uniform-temperature use of the actual source potential, retention of the subcritical bubble, the \(1/7\) balance, and the resulting uniform energy and specific-heat conclusions are the deductions here. No temperature monotonicity of a bond covariance, critical transverse-plane sum, uniform pole residue, or energy-operator identification is assumed.

### A rate at one critical source scale

The [integer-translation source cover, (22a)–(22e)](native-spectral-rate.md#source-comparison-by-translation) is a raw fourth-deficit comparison and has no classical-amplitude premise. Applying it to the present fixed envelope \(g\), then dividing by \(M^{10}\), gives

\[
\boxed{d_M\le C_g(M/N)^2d_N
\qquad(M\ge N\ge N_0).}
\tag{U19}
\]

Indeed the positive plateau permits a cover by \(O_g((M/N)^3)\) integer translates of \(g(\cdot/N)\), and positive-source fourth-root Minkowski bounds the raw fourth deficit by \(C_g(M/N)^{12}D_{c,N}\). Neither variance normalization nor a lower Coulomb amplitude enters this step. Also the repeated-site fourth coefficient is \(-U_4(x,x,x,x)=2\). Its nonnegative contribution gives

\[
D_{c,N}\ge2\sum_xg(x/N)^4\ge c_gN^3,
\qquad d_N\ge c_gN^{-7}>0.
\tag{U20}
\]

The positive overlap count used in the pointwise proof gives, for every large real \(R\),

\[
\sum_{|x|_\infty\le R}K_\beta(x)
\le CR^{-3}\operatorname{Var}_\beta(E_R)
\le C[1+R d_R^{1/7}].
\]

Equation (U15) controls the remaining tail by \(Cm_\beta^{-1}e^{-c m_\beta R}\). With \(r=m_\beta^{-1}\), \(R=Lr\), and \(L\ge1\), (U16) and (U19) therefore yield

\[
\boxed{
m_\beta p''(\beta)
\le C\left[m_\beta+L^{9/7}d_r^{1/7}+e^{-cL}\right].
}
\tag{U21}
\]

For all sufficiently nearcritical temperatures, \(0<d_r<1\). Choose \(L=C_0[1+\log(1/d_r)]\), with a sufficiently large fixed \(C_0\), so that the exponential term is at most \(d_r^{1/7}\). Equation (U20) absorbs \(m_\beta=r^{-1}\) into the same power. Thus the one-scale bound is

\[
\boxed{
m_\beta p''(\beta)
\le C_g d_{m_\beta^{-1}}^{1/7}
\left[1+\log\frac1{d_{m_\beta^{-1}}}\right]^{9/7}
\longrightarrow0.
}
\tag{U22}
\]

The right side uses one original critical envelope observable at the actual spin correlation-length scale. Its larger cutoff is paid by (U19); no monotonicity of \(d_N\) or of normalized fourth deficits is asserted. This makes the specific-heat improvement quantitative without postulating a power law for that critical observable.
## A genuine energy Fourier axis

This section uses the uniform homogeneous star-covariance estimate (U12) above and the padded matrix-moment construction in [native critical rate, (E4)–(E6)](native-critical-rate.md#pointwise-native-energy-covariance). It upgrades the separated local transfer statement in that note to an actual transverse-zero energy spectrum. The proof keeps the full support of each local bond observable under reflection.

Fix \(0<\beta_0<\beta_c\), write \(I=[\beta_0,\beta_c]\), and use the homogeneous free state at each \(\beta\in I\). Set

\[
B_{\beta,x}=\sigma_x\sigma_{x+e_2}-E_\beta[\sigma_0\sigma_{e_2}],
\qquad
C_\beta(x)=E_\beta[B_{\beta,0}B_{\beta,x}].
\tag{F1}
\]

The choice of a bond tangent to the normal direction \(e_1\) will matter in the transfer argument. Let \(K_\beta\) be the covariance of the centered six-bond stars used above. GKS, Lebowitz, and (U12) give

\[
0\le C_\beta(x)\le K_\beta(x)\le C(1+|x|_\infty)^{-2},
\qquad
\eta(R):=\sup_{\substack{\beta\in I\\|x|_\infty\ge R}}
(1+|x|_\infty)^2K_\beta(x)\longrightarrow0.
\tag{F2}
\]

All suprema are in the actual homogeneous family. In particular \(C_\beta\in\ell^2(\mathbb Z^3)\) uniformly in \(\beta\). Riesz–Fischer and uniqueness of Fourier coefficients therefore identify its positive covariance spectral measure with a nonnegative \(L^2\) density, denoted \(g_{E,\beta}\), with convention

\[
C_\beta(x)=(2\pi)^{-3}
\int_{[-\pi,\pi]^3}e^{-ik\cdot x}g_{E,\beta}(k)\,dk.
\tag{F3}
\]

Below criticality \(C_\beta\) is absolutely summable by the bondwise Lebowitz bound and subcritical spin summability, so this is the ordinary Fourier series. The argument below selects a continuous representative away from zero, including at criticality, and proves

\[
\boxed{
\lim_{r\downarrow0}
\sup_{\substack{\beta\in I\\0<\|k\|_\infty\le r}}
\|k\|_\infty g_{E,\beta}(k)=0.
}
\tag{F4}
\]

It also proves local uniform convergence of these representatives as \(\beta\uparrow\beta_c\). Thus energy Fourier values on a nonzero momentum axis are fixed before any Stieltjes limit is taken.

### Higher differences along an allowed normal

Let

\[
\mathcal V=\{\pm e_j\}\cup
\{\pm e_i\pm e_j:i\ne j\}.
\]

These are the primitive normals of the coordinate and diagonal lattice mirrors already used in the star argument. If \(n=|x|_\infty\) is sufficiently large and \(v\in\mathcal V\) obeys \(v\cdot x\ge c_0n\), then, for every fixed integer \(a\ge0\),

\[
\boxed{
|\Delta_v^a C_\beta(x)|
\le C_{a,c_0}\eta(cn)n^{-2-a},
\qquad
\Delta_v C(x)=C(x+v)-C(x),
}
\tag{F5}
\]

uniformly in \(\beta\in I\). Here \(c>0\) depends only on the fixed projection margin.

To see this, use the same padded mirror and integer shift as in [the preceding local-cut construction](native-critical-rate.md#pointwise-native-energy-covariance): place the mirror within one lattice unit of the midpoint in the \(v\)-projection and choose \(r\asymp n\) so that both complete bond supports remain strictly inside the positive half-space. With \(\Theta\) that reflection, take

\[
A_1=\Theta B_{\beta,0},\qquad
A_2=\tau_{-rv}B_{\beta,x},\qquad
H_{ij}(l)=E_\beta[(\Theta A_i)\tau_{lv}A_j].
\]

The two allowed shifted reflection forms give a positive matrix measure \(Q\) on \([0,1]\), with \(H(l)=\int q^lQ(dq)\). Both diagonal entries \(H_{ii}(0)\) are covariances between two centered nearest-neighbor bonds at separation comparable to \(n\). A reflection may change the bond orientation, but each such covariance is a nonnegative summand of a corresponding star covariance. Thus

\[
0\le H_{ii}(0)\le C\eta(cn)n^{-2}.
\]

The off-diagonal entry satisfies \(H_{12}(r+l)=C_\beta(x+lv)\). Matrix-measure Cauchy–Schwarz and

\[
\sup_{0\le q\le1}q^r(1-q)^a\le C_a(1+r)^{-a}
\]

prove (F5). This uses whole local observables in the reflection algebras; it does not assume a reflection principle for their centers while ignoring their supports. The same fixed-support free-volume passage as in the cited construction applies at every \(\beta\in I\), with uniform bounds (F2).

### Dyadic Fourier summation

Use a smooth dyadic partition of unity on the lattice, with one bounded core and annular cutoffs at radii \(R=2^j\). For each nonzero \(k\in[-\pi,\pi]^3\), put \(\kappa=\|k\|_\infty\). Each annulus has a finite smooth angular partition on whose pieces an allowed normal \(v\in\mathcal V\) satisfies both

\[
v\cdot x\ge cR,
\qquad
|1-e^{ik\cdot v}|\ge c\kappa.
\tag{F6}
\]

Here the cutoffs and all their scaled derivatives can be bounded uniformly in \(k\). For completeness, choose \(i\) with \(|k_i|=\kappa\) and a dominant spatial coordinate \(j\). If \(|k_j|\ge\kappa/2\), a signed \(e_j\) has both required properties. Otherwise choose \(v=\operatorname{sgn}(x_j)e_j+\operatorname{sgn}(x_i)e_i\), with either sign allowed when a coordinate is zero. Its spatial projection is at least \(|x_j|\), while \(|k\cdot v|\) lies between \(\kappa/2\) and \(3\kappa/2\). Since \(\kappa\le\pi\), its phase stays a fixed relative distance from every multiple of \(2\pi\), proving the second inequality in (F6). A finite smooth partition subordinate to slightly enlarged projection cones has a fixed positive margin and uniform derivative bounds.

For an annular term \(A_{\beta,R}(k)\), the direct sum bound from (F2) is \(C\eta(cR)R\). Two summations by parts in its chosen normal give another bound. The discrete product rule and (F5) for \(a=0,1,2\) bound the \(\ell^1\) norm of the twice-differenced, cut-off covariance by \(C\eta(cR)R^{-1}\). The enlarged supports still satisfy the projection condition when \(R\) is sufficiently large; the finitely many smaller annuli enter the core. Equation (F6) consequently gives

\[
|A_{\beta,R}(k)|
\le C\eta(cR)R\min\{1,(R\kappa)^{-2}\}.
\]

Summing the finite angular partition proves the quantitative bound

\[
\boxed{
|g_{E,\beta}(k)|
\le C+C\sum_{j\ge j_0}
\frac{2^j\eta(c2^j)}{(1+2^j\kappa)^2}.
}
\tag{F7}
\]

For every compact momentum set avoiding zero, the dyadic tails converge absolutely and uniformly, with a bound by a constant times \(\sum_j2^{-j}\). The sum therefore defines a continuous representative there, agreeing with the \(L^2\) density in (F3). Since

\[
\sum_{j\ge j_0}\frac{2^j}{(1+2^j\kappa)^2}\le C/\kappa,
\]

(F7) gives the uniform bound \(g_{E,\beta}(k)\le C/\kappa\). To obtain (F4), fix a large annular radius beyond which \(\eta\le\varepsilon\). Its outer contribution to \(\kappa g_{E,\beta}\) is at most \(C\varepsilon\); the finitely many inner terms vanish after multiplication by \(\kappa\) and passage \(\kappa\downarrow0\). Then let \(\varepsilon\downarrow0\).

Each fixed local energy covariance converges as \(\beta\uparrow\beta_c\), by the prescribed free-state passage for its spin moments. The common square-summable bound in (F2) gives \(C_\beta\to C_c\) in \(\ell^2\), hence \(g_{E,\beta}\to g_{E,c}\) in \(L^2\). The uniform dyadic tail bound strengthens this to

\[
\boxed{g_{E,\beta}\longrightarrow g_{E,c}
\quad\text{locally uniformly on the momentum torus away from zero}.}
\tag{F8}
\]

No monotonicity in temperature of an energy covariance or its Fourier transform is required.

### A transverse-zero energy measure

For \(\beta<\beta_c\), fix a finite real tangential vector \(v\), and put

\[
F_v=\sum_zv_zB_{\beta,(0,z)},\qquad
c_{\beta,v}(n)=E_\beta[F_v\,\tau_{ne_1}F_v].
\]

The entire bond observable lies in one layer normal to \(e_1\). The positive layer transfer matrix therefore gives a finite positive measure \(\mu_{\beta,v}\) on \([0,1]\) such that

\[
c_{\beta,v}(n)=\int r^n\,\mu_{\beta,v}(dr),
\qquad
\mu_{\beta,v}([0,1])=E_\beta F_v^2,
\qquad n\ge0.
\tag{F9}
\]

One may first center the observable in a finite tangential cylinder, apply its positive transfer matrix, and then exhaust at this fixed subcritical temperature. Centering subtracts the vacuum component and preserves positivity of the spectral weights. Fixed finite supports and subcritical uniqueness give the stated infinite-volume measure, by the same positive-transfer passage used for spins in [thermal mass input, Section 2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/thermal-mass-input.md#2-positive-transfer-with-the-correct-total-mass).

Let \(q_\beta(n)=G_\beta(ne_1)\). Bondwise Lebowitz and MMS give, for every tangential displacement \(z\),

\[
0\le C_\beta((n,z))
\le G_\beta((n,z))^2
+G_\beta((n,z+e_2))G_\beta((n,z-e_2))
\le2q_\beta(n)^2.
\]

Here the occurrences of \(e_2\) inside the tangential coordinate mean its projection into that layer. Thus

\[
0\le c_{\beta,v}(n)\le2\|v\|_1^2q_\beta(n)^2.
\tag{F10}
\]

The exact exponential rate of \(q_\beta(n)\) is \(m_\beta\). Positivity of the moments in (F9) and (F10) excludes every spectral value \(r>e^{-2m_\beta}\), proving

\[
\operatorname{supp}\mu_{\beta,v}\subset[0,e^{-2m_\beta}].
\tag{F11}
\]

This argument needs neither a pole nor an exponential-rate assertion for a plane sum.

Now take the normalized indicators of expanding tangential boxes for \(v\). Their overlap coefficients lie in \([0,1]\) and tend pointwise to one. Subcritical absolute summability of \(C_\beta\) gives the moment limits

\[
c_{E,\beta}(n)=\sum_zC_\beta((n,z)).
\]

Their transfer measures have uniformly bounded total mass \(c_{E,\beta}(0)<\infty\) and the common closed support (F11). Weak passage gives a positive measure with precisely these moments and the same support. This exhaustion is performed at fixed \(\beta<\beta_c\).

For \(\lambda=2(1-\cos k)\), summing its absolutely convergent normal Fourier series gives the actual energy axis representation

\[
\boxed{
S_{E,\beta}(\lambda):=g_{E,\beta}(k,0,0)
=a_{E,\beta}+
\int_{[\theta_\beta,\infty)}\frac{\nu_{E,\beta}(dt)}{\lambda+t},
\quad
\theta_\beta=2(\cosh(2m_\beta)-1)=4\tau_\beta+\tau_\beta^2.
}
\tag{F12}
\]

The transformation is \(t=(1-r)^2/r\), with positive weight \((1-r^2)/r\). The possible atom at \(r=0\) becomes the retained constant \(a_{E,\beta}\). No finite total mass of the unweighted \(\nu_{E,\beta}\) is assumed.

The uniform Fourier bound makes \(S_{E,\beta}(1)\) uniformly bounded. Apply compactness to the finite measures

\[
a_{E,\beta}\delta_\infty+(1+t)^{-1}\nu_{E,\beta}(dt)
\]

on \([0,\infty]\). Equation (F8) identifies every subsequential Stieltjes transform on the whole physical interval \(0<\lambda\le4\). The same reference-measure uniqueness argument as in [the critical spin axis construction](native-momentum-response.md#critical-axis-measure) therefore gives a unique critical energy representation

\[
\boxed{
S_{E,c}(\lambda)=a_{E,c}+
\int_{[0,\infty)}\frac{\nu_{E,c}(dt)}{\lambda+t},
\qquad
\int\frac{\nu_{E,c}(dt)}{1+t}<\infty.
}
\tag{F13}
\]

Its values are the continuous-off-zero representative already fixed by (F3)–(F8). No summation over a critical transverse plane is needed or asserted.

Finally (F4), the comparison \(2(1-\cos k)\asymp k^2\) near zero, and positivity of each Stieltjes measure yield

\[
\boxed{
\sup_{\beta\in I}\sqrt\lambda\,S_{E,\beta}(\lambda)\longrightarrow0,
\qquad
\sup_{\beta\in I}\frac{\nu_{E,\beta}([0,t])}{\sqrt t}
\longrightarrow0
\quad(\lambda,t\downarrow0).
}
\tag{F14}
\]

For the second assertion use \(\nu_{E,\beta}([0,t])\le2tS_{E,\beta}(t)\), including the critical measure (F13). This is a bound for the genuine transverse-zero energy spectrum, rather than the separated local-star transfer measure in the preceding note.

The spectral construction also recovers the actual specific-heat consequence already proved in (U18). Indeed, the oriented-bond susceptibility \(\chi_{E,\beta}=S_{E,\beta}(0)\) obeys, by the support in (F12),

\[
\chi_{E,\beta}\le2S_{E,\beta}(\theta_\beta),
\qquad
m_\beta\chi_{E,\beta}\longrightarrow0.
\tag{F15}
\]

Here \(\sqrt{\theta_\beta}\sim2m_\beta\). Cubic symmetry and covariance Cauchy–Schwarz at zero momentum bound the full energy susceptibility by nine times this single-orientation susceptibility. This is an alternative spectral deduction of (U18), not a second independent input. No atom or moving-pole derivative for the energy spectrum is assumed.

## Provenance and remaining thermal response

The finite arbitrary-observer inequality, exact bond-deletion response, raw fourth-deficit comparison, marked-edge Gram identity, and critical classical theorem are inherited inputs. The homogeneous proof uses the actual temperature's potential lower bound and retains its bubble before the \(1/7\) interpolation. That produces a uniform-temperature conclusion rather than merely applying the preceding local-cooling likelihood to an infinite homogeneous change. The integer-translation source cover pays the larger spatial cutoff in the one-scale specific-heat estimate.

The energy Fourier proof uses the preceding centered-composite reflection construction, with both matrix moment forms and complete local supports retained. Higher differences along allowed lattice normals and a frequency-dependent cone partition supply the summation argument. The transverse-zero transfer measure is then constructed from a tangential single-layer bond at each fixed subcritical temperature. Its critical limit is identified by the canonical off-zero Fourier values, without presuming a finite critical plane sum. The spin transfer construction and spectral support mechanism remain inherited; the uniform energy Fourier modulus, its critical axis measure, and the doubled spin-mass support are derived here.

The thermal-response and spectral investigators developed the two proof sections in parallel. The section proofs were read when integrated; no independent review or numerical mathematical test was organized. The Markdown style skill remains in use. Only the present research unit was modified, with all predecessor notes treated as read-only sources.

The resulting energy bounds do not yet improve the spin pole's derivative by a new factor. The spin mass derivative is a response involving the spin excitation, while the energy spectral measure above describes vacuum energy fluctuations. An inequality relating those two normalized insertions would be additional input; neither positivity nor the energy susceptibility identity supplies it. The new result therefore constrains the actual specific heat and low energy spectral weight, but does not choose the sign of \(A_c\), prove a strict exponent inequality, determine an anomalous amplitude, or establish the full non-Gaussian conformal limit.
