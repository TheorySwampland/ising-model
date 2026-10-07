# Hidden-terminal trace and the energy-odds interface

Research date: 2026-10-08. This follow-up to the [four-spin theorem](k4-energy-certificate.md) proves a sufficient boundary-trace criterion, identifies the normalized quantity needed in a general cubic background, and gives an explicit weak-coupling cubic obstruction to one tempting comparison of that quantity. It does not prove or refute the general signed energy product inequality. No graph scan is used.

The general product inequality is subsequently proved by the [clock comparison](../work/signed-energy-product.md). Together with (3)–(4) below, it also bounds the cavity contraction by \(\cosh^2(12\beta_c)D_c(e,f)\). The counterexamples to direct positive-reference odds domination and coefficientwise trace domination remain valid; neither is a counterexample to the proved product theorem.

## Exact cavity interface

Let \(e=xy\) and \(f=uv\) have four distinct endpoints in a finite zero-field signed Ising graph, and put \(A=\sigma_x\sigma_y\), \(B=\sigma_u\sigma_v\). Remove the two probe couplings, retaining all other couplings, and let

\[
w_{ab}=\mathbb P_{\kappa\setminus\{e,f\}}(A=a,B=b),
\qquad a,b\in\{-1,+1\}.
\]

All four probabilities are positive at finite couplings. The original energy-pair marginal is proportional to \(e^{\kappa_e a+\kappa_f b}w_{ab}\). Define the cavity energy interaction and its contraction coefficient by

\[
K_E=\frac14\log\frac{w_{++}w_{--}}{w_{+-}w_{-+}},
\qquad
\tau_E=\tanh|K_E|.
\tag{1}
\]

Changing either probe coupling leaves \(K_E\) exactly unchanged. Any positive binary law has the form \(p_{ab}\propto e^{ha+kb+K_Eab}\), so

\[
|\operatorname{Cov}_\kappa(A,B)|
=
\frac{2|\sinh(2K_E)|}
{[e^{K_E}\cosh(h+k)+e^{-K_E}\cosh(h-k)]^2}
\le\tau_E.
\tag{2}
\]

This reduces the covariance problem to a normalized ratio of four cavity probabilities. It introduces no partition ratio between the complete signed and positive systems.

Local finite energy also gives a reverse comparison with a constant independent of volume, separation, and the remote sign pattern. Put

\[
S_z=\sum_{r:\,zr\in E}|\kappa_{zr}|,
\qquad
S_e=\min(S_x,S_y),\qquad S_f=\min(S_u,S_v).
\]

Flipping only \(\sigma_x\) maps the event \((A,B)=(a,b)\) bijectively onto \((-a,b)\). The Gibbs-weight ratio is between \(e^{-2S_x}\) and \(e^{2S_x}\). Flipping \(\sigma_y\) gives the same conclusion with \(S_y\). Hence

\[
|h+K_E|\le S_e,\qquad |h-K_E|\le S_e,
\]

or \(|h|+|K_E|\le S_e\); similarly \(|k|+|K_E|\le S_f\). Bounding both hyperbolic cosines in (2) from above proves

\[
\boxed{
\frac{\tau_E}{\cosh^2(S_e+S_f-2|K_E|)}
\le|\operatorname{Cov}_\kappa(A,B)|
\le\tau_E.
}
\tag{3}
\]

The denominator argument is nonnegative by the preceding inequalities. In particular the weaker denominator \(\cosh^2(S_e+S_f)\) is always available.

For the actual cubic class \(|\kappa_{zr}|\le\beta_c\), one has \(S_e,S_f\le6\beta_c\). Write

\[
D_c(e,f)=G_c(x,u)G_c(y,v)+G_c(x,v)G_c(y,u).
\]

Then a bound \(\tau_E\le C D_c(e,f)\) implies the desired covariance bound with constant \(C\). Conversely, a uniform covariance bound with constant \(C\) implies

\[
\tau_E\le C\cosh^2(12\beta_c)\,D_c(e,f).
\tag{4}
\]

Thus, up to an explicit local constant, controlling the cavity energy odds is equivalent to the uniform cubic product problem. This is a reduction, not the missing estimate. The strict constant-one finite-graph statement has only the forward implication from \(\tau_E\le D_{|\kappa|}\).

For an infinite canonical signed state, define \(w\) as the four event probabilities after removing the two local couplings using the established finite-tilt identity. Local finite energy keeps them positive, and equations (1)–(4) pass by the same local marginal argument. No infinite-volume partition function is needed.

## The extra four-spin term

After summing all hidden spins out of a zero-field model, the positive four-terminal weight has the unique expansion

\[
W(\sigma_0,\sigma_1,\sigma_2,\sigma_3)
=
\exp\!\left[
c+\sum_{i<j}L_{ij}\sigma_i\sigma_j+
\Lambda\,\sigma_0\sigma_1\sigma_2\sigma_3
\right].
\tag{5}
\]

These are Fourier coefficients of \(\log W\) on the terminal hypercube. For example,

\[
\Lambda=2^{-4}\sum_{\sigma\in\{\pm1\}^4}
\sigma_0\sigma_1\sigma_2\sigma_3\log W(\sigma).
\]

Global reversal removes all odd terms; hidden-spin summation need not remove \(\Lambda\). Applying the same \(A,B,T\) substitution as in the four-spin proof yields

\[
\begin{aligned}
K_E=\Lambda+\frac14\log
\frac{
\cosh^2(L_{02}+L_{13})+
\cosh^2(L_{03}+L_{12})-1
}{
\cosh^2(L_{02}-L_{13})+
\cosh^2(L_{03}-L_{12})-1
}.
\end{aligned}
\tag{6}
\]

The coefficients \(L_{01},L_{23}\) only affect the two energy fields. Equation (6) pinpoints what the K4 argument omits on a general hidden graph: the four-spin interaction and its cancellation with the pair contribution. Taking absolute values of these contributions separately already loses exact cancellation on a single hidden star, whose two disjoint leaf-pair energies are independent.

## A sufficient trace criterion

There is nevertheless a class of hidden components for which the K4 proof applies directly.

**Proposition.** Remove the four terminals \(0,1,2,3\) from a finite signed graph. Suppose each remaining connected component attaches to at most three terminals and its signed internal and attachment edges are gauge-equivalent to a ferromagnet. Direct terminal-terminal edges are unrestricted. Then the full signed energy product comparison holds for all three terminal pairings, with reference couplings \(J\ge|\kappa|\).

**Proof.** It suffices first to take \(J=|\kappa|\). Integrate each hidden component separately. Its zero-field trace on at most three boundary spins is globally even, so its logarithm contains only a constant and pair terms. In the positive reference, these induced pair coefficients are nonnegative: the ferromagnetic marginal is log-supermodular, and the mixed discrete difference in either boundary pair equals four times its pair coefficient.

By hypothesis the signed component is a spin gauge of that same positive component. Its boundary trace therefore has identical coefficient magnitudes, multiplied by the products of the corresponding boundary gauge signs. Components may have different, mutually incompatible boundary gauges. On multiplying their traces and the direct terminal-edge factors, their pair coefficients add. The resulting signed and positive four-terminal pair models consequently satisfy

\[
|\kappa^{\mathrm{eff}}_{ij}|
\le J^{\mathrm{eff}}_{ij}
\quad\text{for every pair }i<j.
\tag{7}
\]

No four-spin term is produced. Apply the K4 theorem with the comparison couplings \(J^{\mathrm{eff}}\). The positive effective correlations are exactly the original positive graph's terminal correlations. Ferromagnetic monotonicity handles \(J\ge|\kappa|\). \(\square\)

This is a criterion on component traces, allowing global frustration caused by incompatible component gauges. It includes one batch of independent hidden stars of degree at most three. It does not require or assert closure under arbitrary repeated elimination. In a generic cubic background, the hidden remainder is one component attached to all four terminals, so the proposition does not settle that case.

## Failure of inherited odds domination

A natural proposed replacement for the missing estimate is

\[
|K_E(\kappa)|\stackrel{?}{\le}K_E(|\kappa|).
\tag{8}
\]

It is false, including at arbitrarily weak allowed cubic couplings.

First consider a hidden hub \(h\) with four terminal spokes of common tangent \(t\in(0,1)\), and one additional \(02\) path with effective tangent \(x\in(-1,1)\). The edges \(01,23\) may have arbitrary probe couplings; they do not change \(K_E\). Before adding them, summing the two independent leaf spins gives

\[
\mathbb E A=\mathbb E B=
\frac{t^2(1+x)}{1+xt^2},
\qquad
\mathbb E AB=\frac{t^2(t^2+x)}{1+xt^2}.
\tag{9}
\]

Using \(4p_{ab}=1+a\mathbb EA+b\mathbb EB+ab\mathbb EAB\), its energy odds simplify exactly to

\[
R_x=e^{4K_E(x)}
=1+\frac{4xt^2}{(1+t^2)^2}.
\tag{10}
\]

Take \(x=-q\), \(0<q<1\), and put \(z=4qt^2/(1+t^2)^2\in(0,1)\). The positive absolute reference has \(R_+=1+z\), while the signed law has \(R_-=1-z\). Therefore

\[
e^{4|K_E(-q)|}=\frac1{1-z}>1+z=e^{4K_E(q)}.
\tag{11}
\]

For the simple exact values \(t=q=1/2\), the odds are \(R_+=33/25\) and \(R_-=17/25\). If both probe couplings are zero, the signed energy covariance is \(-9/98\), while the positive cross-product sum is \(5/18\), so this example does not violate the target comparison. These last two values depend on the probe couplings; only the odds ratio is unchanged when those couplings vary.

For a cubic realization, take coordinates

\[
\begin{aligned}
h&=(0,0,0),&
0&=(1,0,0),&
1&=(1,0,1),\\
2&=(0,1,0),&
3&=(0,1,-1).
\end{aligned}
\]

Use direct spokes \(h0,h2\); the spoke to terminal \(1\) follows \(h,(0,0,1),1\), and the spoke to terminal \(3\) follows \(h,(0,0,-1),3\). Realize the \(02\) path through \((1,1,0)\). Every listed step is a cubic nearest-neighbor bond, as are both probe bonds \(01\) and \(23\).

Choose \(0<\rho\le\tanh\beta_c\). Give each two-edge spoke tangent \(\rho\) per edge, and each direct spoke tangent \(\rho^2\), producing the common effective tangent \(t=\rho^2\). Give the two chord-path edges magnitudes \(\rho\), with exactly one negative sign, producing \(x=-\rho^2\). All other background couplings may be zero. The absolute reference has \(x=+\rho^2\). The probe bonds may have any allowed couplings. Exact degree-two series reduction gives (9)–(11), with every original coupling satisfying \(|\kappa_e|\le\beta_c\). Thus the failure concerns the actual cubic class, not only an abstract triangle or a large-coupling limit.

## Failure of unrestricted triangle-coefficient domination

The balanced-component hypothesis in the proposition cannot simply be discarded, even for three boundary terminals. Eliminating a positive star with couplings \(a,b,c\) gives the pair coefficient

\[
L_{01}(a,b,c)
=
\frac14\log
\frac{\cosh^2(a+b)+\sinh^2c}
{\cosh^2(a-b)+\sinh^2c}.
\tag{12}
\]

For \(a,b>0\), this decreases when \(c\) increases. Consequently, coordinatewise domination of incoming coupling magnitudes need not survive the next elimination.

There is an exact signed-graph realization. Take hidden vertices \(z,w\), terminals \(0,1,2\), and tangent couplings

\[
t_{z0}=t_{z1}=t_{zw}=\frac12,
\qquad
t_{z2}=\frac14,
\qquad
t_{w2}=-\frac12.
\]

Eliminating \(w\) adds effective tangent \(-1/4\) along the \(z2\) path, which cancels the direct \(z2\) coupling. In the positive reference, the two equal couplings add instead. Eliminating \(z\) then yields

\[
L^{\mathrm{signed}}_{01}
=\frac14\log\frac{25}{9}
>
\frac14\log\frac{689}{289}
=L^{\mathrm{positive}}_{01}.
\tag{13}
\]

For the reference calculation, the doubled \(z2\) coupling has tangent \(8/17\), and equation (12) gives the stated ratio. This refutes coefficientwise domination of general frustrated three-terminal traces; it does not refute domination of their spin correlations or the target energy inequality.

## A symmetric hidden-hub test family

A natural candidate for a violation has one hidden hub, four equal spoke couplings \(h\ge0\), equal probe couplings \(\kappa_{01}=\kappa_{23}=\alpha\), and four equal cross couplings

\[
\kappa_{02}=\kappa_{03}=\kappa_{12}=\kappa_{13}=J.
\]

Both \(\alpha\) and \(J\) may have either sign. This is a three-parameter family on the full five-vertex graph; its hidden spin generally produces a nonzero four-spin interaction. Nevertheless the target comparison holds throughout this family.

Gauge the hub spin to \(+1\) when computing the even observables. Each terminal pair then has total spin \(0\) if its energy is \(-1\), and total spin \(\pm2\) if its energy is \(+1\). Put

\[
c=\cosh(2h),\qquad d=\cosh(4h)=2c^2-1,\qquad
B_J=\frac{e^{4J}d+e^{-4J}}2.
\]

Summing these pair magnetizations gives the following unnormalized energy weights, after dividing all four by the same constant:

\[
w_{--}=e^{-2\alpha},\qquad
w_{+-}=w_{-+}=c,\qquad
w_{++}=e^{2\alpha}B_J.
\tag{14}
\]

Consequently

\[
\operatorname{Cov}_\kappa(A,B)
=\frac{4(B_J-c^2)}
{(e^{2\alpha}B_J+2c+e^{-2\alpha})^2}.
\tag{15}
\]

In the absolute reference, all four cross correlations equal \(q\). With \(p=|J|\), \(a=|\alpha|\), and \(D_p=(e^{4p}d-e^{-4p})/2\), direct summation of the product of the two pair magnetizations yields

\[
q=\frac{e^{2a}D_p}{e^{2a}B_p+2c+e^{-2a}}.
\tag{16}
\]

Thus the target is exactly \(|\operatorname{Cov}_\kappa(A,B)|\le2q^2\).

This rational inequality has a small exact coefficient certificate. Set

\[
y=e^{4|J|}\ge1,\quad z=e^{2|\alpha|}\ge1,\quad
P=dy^2+1,\quad Q=dy^2-1,\quad M=z^2P+4cyz+2y.
\]

For the sign of \(J\), define

\[
\begin{aligned}
P_+&=P,&N_+&=(y-1)(dy-1),\\
P_-&=y^2+d,&N_-&=(y-1)(y-d).
\end{aligned}
\]

The signed denominator is

\[
M_s=
\begin{cases}
z^2P_s+4cyz+2y,&\alpha\ge0,\\
P_s+4cyz+2yz^2,&\alpha\le0.
\end{cases}
\]

All these denominators are positive. Equations (15)–(16) become

\[
|\operatorname{Cov}_\kappa(A,B)|
=\frac{8yz^2|N_s|}{M_s^2},
\qquad q=\frac{z^2Q}{M}.
\]

After clearing positive denominators, the required inequality is

\[
F_{s,\epsilon,\nu}
=
z^2Q^2M_s^2-4\nu yN_sM^2\ge0.
\tag{17}
\]

For \(J\ge0\), \(N_+\ge0\), so only \(\nu=+1\) is needed. For \(J\le0\), both \(\nu=\pm1\) cover the absolute value. The [exact integer checker](../work/hidden-hub-energy-certificate.py) substitutes

\[
c=1+C,\qquad y=1+Y,\qquad z=1+Z,
\qquad C,Y,Z\ge0,
\tag{18}
\]

and expands the resulting six polynomials, retaining \(d=2c^2-1\). Every coefficient is nonnegative:

| Sign of \(J\) | Sign of \(\alpha\) | \(\nu\) | Nonzero coefficient count | Negative count |
| --- | --- | ---: | ---: | ---: |
| \(+\) | \(+\) | \(+1\) | 543 | 0 |
| \(+\) | \(-\) | \(+1\) | 409 | 0 |
| \(-\) | \(+\) | \(+1\) | 472 | 0 |
| \(-\) | \(+\) | \(-1\) | 473 | 0 |
| \(-\) | \(-\) | \(+1\) | 377 | 0 |
| \(-\) | \(-\) | \(-1\) | 383 | 0 |

The smallest nonzero coefficient is \(1\) in every case. The [compact output](../work/hidden-hub-energy-certificate.json) records the exact degree and coefficient hash for each polynomial. Since (18) covers the entire three-parameter magnitude domain, this proves (17) and the product bound on this family. It is not a sample search.

Reproduce from the repository root with:

~~~sh
uv run research/critical-3d-ising-conformal-limit-defect/work/hidden-hub-energy-certificate.py
~~~

This rules out the equal-spoke, equal-cross, equal-probe family as a source of counterexamples, even at strong frustration. It gives no closure theorem for unequal couplings or arbitrary hidden components.

## Remaining cubic estimate

The useful sufficient object is the cavity interaction \(K_E\) itself, retaining the cancellation in (6). Equations (3)–(4) show precisely how a uniform normalized bound on this interaction would transfer to the desired critical product bound. The positive-reference energy interaction cannot serve as its pointwise majorant by (11), and componentwise pair-coefficient domination cannot be iterated through arbitrary frustrated hidden regions by (13).

The trace mechanisms in this note alone do not establish the general spatial estimate. The subsequent clock theorem does: (3)–(4) transfer its full-reference product bound to the cavity contraction with the explicit local constant. No coefficientwise domination of the eliminated pair and quartic interactions is implied.
