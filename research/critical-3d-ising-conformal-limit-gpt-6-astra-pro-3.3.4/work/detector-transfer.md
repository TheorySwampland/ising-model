# Quantitative transfer from one compact fourth-defect detector

Date: 2026-10-07, seventh batch. The proof has passed [independent review](review-detector-transfer.md); the missing plus sign identified there in (1.6) has been restored. All statements concern the actual block-variance-normalized critical Ising tangent family \(\mathcal K\). This note strengthens the qualitative detector equivalence in [compact-detector.md](compact-detector.md) by a power estimate on each separated compact set and an explicit, nonoptimal double-logarithmic estimate for the global Schwartz detector.

No new positive fourth-defect lower bound is proved. In particular, the estimate below is compatible with every actual tangent being Gaussian.

## 1. Inputs and claims

Use \(x=(x_0,x_1,x_2)\), \(\theta x=(-x_0,x_1,x_2)\), and the fixed tests
\[
 h_0(x)=
 \begin{cases}
 \exp[-1/(1-16|x-e_0|^2)],&|x-e_0|<1/4,\\
 0,&\text{otherwise},
 \end{cases}
 \qquad
 h_*(x)=\mathbf1_{\{x_0>0\}}\exp(-|x|^2-x_0^{-2}).
 \tag{1.1}
\]
Write
\[
 d_0(P)=\mathsf Q_{4,P}(\theta h_0,\theta h_0,h_0,h_0),
 \qquad
 d(P)=\mathsf Q_{4,P}(\theta h_*,\theta h_*,h_*,h_*).
 \tag{1.2}
\]
The following inputs have already been established in this unit.

1. Every \(P\in\mathcal K\) has all affine-plane polynomial reflection positivities and Euclidean invariance. Its separated Schwinger kernels are real analytic. See [rotation-audit.md](rotation-audit.md), including its independent review.
2. The covariance measure is \(c_P\delta_0+k_P(z)\,dz\), where \(c_P\ge0\), \(k_P\ge0\), \(k_P\in L^1_{\rm loc}\), and, uniformly in \(P\),
   \[
   k_P(z)\le C\begin{cases}|z|^{-3},&0<|z|\le1,\\|z|^{-1},&|z|\ge1.\end{cases}
   \tag{1.3}
   \]
   Its displacement measures have common polynomial growth and hence a common weighted mass \(\int(1+|z|)^{-N}\mu_P(dz)<C_N\) for one sufficiently large \(N\). The corresponding Schwartz variances and moments are uniformly bounded. These are the actual-family estimates of two-point-kernel.md and variance-field.md, not merely bounds for one \(P\).
3. Ordinary Wick domination holds in every even order. The fourth defect is globally absolutely continuous and satisfies
   \[
   \mathsf Q_{4,P}=q_P(\mathbf x)\,d\mathbf x\ge0,\qquad
   0\le q_P\le2\min\{k_{12}k_{34},k_{13}k_{24},k_{14}k_{23}\}.
   \tag{1.4}
   \]
   It has a real-analytic representative on \(\operatorname{Conf}_4\). See [schwinger-measure.md](schwinger-measure.md), §4, and [contact-removal.md](contact-removal.md). The a.e. inequality (1.4) is all that is needed for the integral bounds below.

These inputs do not use the withdrawn all-order ADC fourth-defect upper bound. The valid Gaussianity equivalence \(q_P=0\Longleftrightarrow P\) Gaussian is supplied separately by [gaussian-detection-repair.md](gaussian-detection-repair.md). The quantitative estimates in this note need positivity and analyticity of \(q_P\), but not that equivalence.

**Theorem 1.** There are constants \(D,C,A,c>0\), independent of \(P\), such that \(D>1+\sup_{\mathcal K}d_0\) and the following hold. Put \(t=d_0(P)/D\).

For \(R\ge2\), \(0<\epsilon<\epsilon_0\), and \(0<t<1\),
\[
 \sup_{\substack{|x_i|\le R\\\min_{i<j}|x_i-x_j|\ge\epsilon}}
 q_P(\mathbf x)
 \le C\epsilon^{-6}
 t^{\,c\exp[-A(R+1)/\epsilon]}.
 \tag{1.5}
\]
Consequently
\[
 d(P)\le C\left\{
 \epsilon^3+e^{-R^2/2}
 +\epsilon^{-6}t^{\,c\exp[-A(R+1)/\epsilon]}
 \right\}.
 \tag{1.6}
\]
In particular, as \(t\downarrow0\), with \(L=\log\log(1/t)\),
\[
 \boxed{\quad
 d(P)\le C\,{(\log L)^{3/2}\over L^3}
 \quad}
 \tag{1.7}
\]
for all sufficiently large \(L\). Equivalently, a convenient all-range consequence is: for every \(0<p<3\), there is \(C_p<\infty\) such that
\[
 \boxed{\quad
 d(P)\le C_p
 \left[\log\log\!\left(e^e+{D\over d_0(P)}\right)\right]^{-p}.
 \quad}
 \tag{1.8}
\]
The right side is defined to be zero at \(d_0(P)=0\).

For each fixed compact \(E\subset\operatorname{Conf}_4\), (1.5) gives constants \(C_E,\alpha_E>0\), independent of \(P\), with
\[
 \sup_E q_P\le C_E\,d_0(P)^{\alpha_E}.
 \tag{1.9}
\]
These are propagation estimates, not optimal exponents. In particular (1.7) does not assert the unproved linear comparison \(d\le C d_0\).

## 2. A common complex neighborhood at every separated configuration

**Lemma 2.** There are \(a,b>0\), independent of \(P\) and of the real configuration \(\mathbf x\), such that, with
\[
 \rho=\min\{1,\min_{i<j}|x_i-x_j|\},
\]
the function \(q_P\) extends holomorphically to the complex Euclidean ball \(B_{\mathbb C^{12}}(\mathbf x,a\rho)\), and there
\[
 |q_P|\le b\rho^{-6}.
 \tag{2.1}
\]
The extension is the germ of the existing real-analytic representative.

**Proof.** Choose an orthonormal frame \(n_1,n_2,n_3\) for which all eighteen pair projections obey
\[
 |(x_i-x_j)\cdot n_\ell|\ge\rho/40.
 \tag{2.2}
\]
Such a frame exists. Under Haar measure on \(SO(3)\), the marginal law of each frame axis is uniform on the sphere. For a fixed nonzero vector \(v\), the probability that \(|v\cdot n_\ell|<|v|/40\) is \(1/40\). The union of the eighteen bad events has probability at most \(18/40<1\), and \(|v|\ge\rho\). No independence of these events is required.

For each axis, order the four labels by projection and use its three nested upper-suffix translations and one common translation as coordinates. The twelve resulting translation directions form a basis of \(\mathbb R^{12}\). For a fixed axis, the inverse is the successive-difference matrix in that ordering. Since there are finitely many orderings and the frame is orthonormal, both coordinate-change norms are bounded by an absolute constant. A coordinate cube of side \(c\rho\), with fixed sufficiently small \(c>0\), preserves all the gaps in (2.2), reduced by at most a fixed factor.

We next track the constants in the strict-cut Hankel argument of rotation-audit.md §5.1. Smooth all four insertions by the same nonnegative radial unit bump at radius \(\eta\ll\rho\). For a suffix cut \(I|J\), place its plane inside the gap and reflect the \(p=|I|\) left points to form the positive-side polynomial \(A_1\). The \(4-p\) right points form \(A_2\). Shift the base positions slightly toward the plane so that the original suffix displacement is a positive interior value of the Hankel variable, with distance \(c\rho\) from its boundary. All points used in the two diagonal reflected norms are separated by \(c\rho\); their cross-plane distances stay at least \(c\rho\) for all nonnegative Hankel times.

The full affine-plane RP and translation invariance give the positive matrix Hankel kernel
\[
 H_{ab}(u)=L_P((\Theta A_a)\tau_{u n_\ell}A_b),\qquad u\ge0.
 \tag{2.3}
\]
Its two diagonal norms have, by ordinary Wick domination and (1.3), the respective uniform bounds
\[
 H_{11}(u)\le C_p\rho^{-3p},\qquad
 H_{22}(u)\le C_{4-p}\rho^{-3(4-p)}.
 \tag{2.4}
\]
No covariance contact contributes, since all the smearing supports in each norm are disjoint. Bounded positive Hankel kernels have a positive matrix Laplace representation on \([0,\infty)\); the matrix Cauchy inequality for that representation gives the holomorphic cross bound
\[
 |H_{12}(z)|\le C\rho^{-6},\qquad \operatorname{Re}z>0
 \tag{2.5}
\]
in the shifted variable. This is the bounded Hankel lemma proved in rotation-audit.md §2. In particular the original suffix parameter has a holomorphic disk of radius \(c\rho\), with this bound. Common-translation parameters are constant. The construction is uniform when the other eleven parameters remain real in the smaller coordinate cube. It uses the already proved full-plane RP; it is not a new proof of that RP or of rotation invariance.

For completeness, separate disks suffice quantitatively for a joint neighborhood. Rescale the real coordinate cube to \([-1,1]^{12}\), shrinking once so that each separate disk contains a common Bernstein ellipse of parameter \(r>1\). Its tensor Chebyshev coefficient \(a_\nu\) obeys, for every \(j\),
\[
 |a_\nu|\le C\rho^{-6}r^{-\nu_j}.
\]
Thus \(|a_\nu|\le C\rho^{-6}r^{-|\nu|/12}\). On the product ellipse of parameter \(r^{1/24}\), the series is absolutely bounded by \(C'\rho^{-6}\). This proves a joint holomorphic extension on a complex ball of radius \(a\rho\). All constants are independent of \(P,\mathbf x,\eta\).

Letting \(\eta\downarrow0\), Montel compactness and distributional convergence identify the sole possible limit with \(s_{4,P}\) on the real cube; uniqueness of holomorphic continuation gives its germ. The same two-point version of the argument bounds the local holomorphic covariance factors by \(C\rho^{-3}\). Therefore the three Wick products minus \(s_{4,P}\), namely \(q_P\), satisfy (2.1), after one fixed shrink. \(\square\)

The location and the diameter of the configuration do not enter (2.1). The short-distance envelope in (1.3), together with its boundedness for distances at least one, controls all the diagonal norms in (2.4). In particular it is not necessary to assume that compactness of \(\mathcal K\) itself provides a common analytic radius.

## 3. From a positive seed integral to small complex values

Choose the four seed centers
\[
 (-1,1/16,0),\quad(-1,-1/16,0),\quad
 (1,1/16,0),\quad(1,-1/16,0).
 \tag{3.1}
\]
There is a fixed small real product box \(U\) around them whose closure lies in \(\operatorname{Conf}_4\), and on which
\[
 (\theta h_0)(x_1)(\theta h_0)(x_2)h_0(x_3)h_0(x_4)\ge w_0>0.
 \tag{3.2}
\]
Take two successively smaller boxes with the same center. The holomorphic estimate of Lemma 2 and Cauchy's inequality give a common Lipschitz bound \(M_1\) for \(q_P\) on the largest box. Since \(q_P\ge0\),
\[
 \int_U q_P\le w_0^{-1}d_0(P).
 \tag{3.3}
\]
If \(q_P(\mathbf y)=m\) on the middle box, it is at least \(m/2\) on a twelve-dimensional ball of radius
\[
 \min\{r_0,m/(2M_1)\}
\]
inside the largest box; enlarge \(M_1\) to be positive if necessary. This proves, for small \(d_0\), and then for all \(P\) by increasing the constant,
\[
 \sup_{\text{middle box}}q_P\le C d_0(P)^{1/13}.
 \tag{3.4}
\]

There is also a fixed small complex ball \(B_*\) about the seed center on which
\[
 \sup_{B_*}|q_P|\le C d_0(P)^{1/26}.
 \tag{3.5}
\]
Here is an explicit real-to-complex argument. Rescale a sufficiently small real box inside the middle box to \([-1,1]^{12}\). A product Bernstein ellipse \(E_r^{12}\), \(r>1\), lies in the common complex neighborhood given by Lemma 2. If \(m\) is the real supremum in (3.4) and \(M\) is the fixed complex bound, tensor Chebyshev coefficients satisfy both
\[
 |a_\nu|\le2^{12}m,\qquad
 |a_\nu|\le2^{12}M r^{-|\nu|}.
\]
Taking the geometric mean and summing on \(E_{r^{1/4}}^{12}\) gives a bound \(C\sqrt{mM}\). A fixed complex ball about the center lies in that smaller product ellipse, proving (3.5). Only real nonnegativity was used in the seed step; no positivity of signed cumulants as a bilinear form is asserted.

If \(d_0=0\), (3.3) and continuity imply \(q_P=0\) on \(U\). Analytic continuation on connected \(\operatorname{Conf}_4\), and global absolute continuity of \(\mathsf Q_4\), then give \(d=0\). This also deals with the zero case in all statements above without division by a defect or a covariance.

## 4. Quantitative propagation through configuration space

Let the target configuration obey \(|x_i|\le R\), minimum separation at least \(\epsilon\), where \(R\ge2\) and \(\epsilon\) is below a fixed seed separation. It can be connected to the seed by a path of total length at most \(C(R+1)\) whose minimum separation is at least \(\epsilon/4\).

One construction first moves the seed points, one at a time, to four auxiliary positions outside the ball of radius \(R+2\), separated from each other and from that ball by at least one, at distances at most \(C(R+1)\). It then moves them, one at a time, to the four target points. At every stage the stationary points are either seed-plus-auxiliary or target-plus-auxiliary, hence are mutually separated by at least \(\epsilon\). Move the remaining point along a straight segment, replacing its portions inside the at most three disjoint balls of radius \(\epsilon/4\) about stationary points by spherical detours. Each replacement has length at most \(C\epsilon\), and the entire path stays at distance at least \(\epsilon/4\) from the stationary points. Slightly larger detours, or their limiting versions, avoid any boundary tangency issue. The resulting total length has the asserted bound.

Choose \(r=b\epsilon\), with fixed small \(b>0\), so that Lemma 2 gives a holomorphic extension and a common bound
\[
 M_\epsilon=B\epsilon^{-6}
 \tag{4.1}
\]
on every complex ball of radius \(4r\) centered along this path. Increase \(B\) if necessary so that the seed bound in (3.5), divided by \(M_\epsilon\), is at most \(t^\kappa\), with fixed \(\kappa=1/26\) and \(t=d_0/D\). This is possible uniformly for \(0<\epsilon<\epsilon_0\), because \(D\) is fixed and \(M_\epsilon\) has a fixed positive lower bound.

Subdivide the path into \(N\le C(R+1)/\epsilon\) steps of Euclidean length at most \(r\). The first radius-\(r\) ball lies in \(B_*\), after reducing \(\epsilon_0\) once. Holomorphic germs on consecutive balls agree on their overlap, since the overlap contains a real open set and both extend the same real-analytic \(q_P\).

If a holomorphic function is at most \(m\) on \(B_{\mathbb C^{12}}(z,r)\) and at most \(M\) on \(B_{\mathbb C^{12}}(z,4r)\), restrict it to each complex line through \(z\). Hadamard's three-circle inequality gives the bound \(\sqrt{mM}\) on \(B_{\mathbb C^{12}}(z,2r)\). The next radius-\(r\) ball lies there. Iterating gives
\[
 \sup_{B_{\mathbb C^{12}}(\mathbf x,r)}|q_P|
 \le M_\epsilon\,t^{\kappa 2^{-N}}
 \le B\epsilon^{-6}
       t^{\,c\exp[-A(R+1)/\epsilon]}.
 \tag{4.2}
\]
For \(0<t<1\), the final inequality uses \(\kappa2^{-N}\ge c e^{-A(R+1)/\epsilon}\); its direction is therefore correct. This proves (1.5) and (1.9).

The argument also compares any two fixed nonzero nonnegative compact smooth four-test families on separated product supports: use the first as the seed, and integrate (1.9) over the second support. Both comparison directions have positive power exponents depending on the two geometries. The more general case with overlapping supports uses the contact truncation below and does not automatically retain a pure power.

## 5. Global Schwartz contact and tail estimates

To avoid a contact constant growing with the truncation radius, use a common Gaussian envelope
\[
 g(x)=e^{-|x|^2/2},\qquad h_*,\theta h_*\le g,
 \qquad H_P(x)=g(x)(k_P*g)(x).
 \tag{5.1}
\]
There are bounds independent of \(P\),
\[
 \|H_P\|_\infty+\|H_P\|_1\le C.
 \tag{5.2}
\]
Indeed, a polynomial-weight inequality gives
\[
 g(x-z)\le C_N(1+|x|)^N(1+|z|)^{-N},
\]
so the common weighted covariance mass bounds \(H_P(x)\) by \(C g(x)(1+|x|)^N\). Also
\[
 \int H_P
 =\iint g(x)k_P(x-y)g(y)\,dx\,dy
 \le\operatorname{Var}_P X(g)\le C.
\]
The contact coefficient \(c_P\ge0\) only helps the last inequality. No integral of the nonintegrable majorant \(|z|^{-3}\) is taken.

For the near-pair event \(|x_1-x_2|<\epsilon\), use the cross pairing \(q_P\le2k_{13}k_{24}\) in (1.4), then integrate \(x_3,x_4\):
\[
 \begin{aligned}
 &\int_{\{|x_1-x_2|<\epsilon\}}
            q_P(\mathbf x)g^{\otimes4}(\mathbf x)\,d\mathbf x\\
 &\qquad\le
 2\iint_{|x-y|<\epsilon}H_P(x)H_P(y)\,dx\,dy
 \le2|B_1|\epsilon^3\|H_P\|_\infty\|H_P\|_1.
 \end{aligned}
 \tag{5.3}
\]
Each of the other five near-pair events has the same bound with an appropriate cross pairing. Hence
\[
 \int_{\{\min_{i<j}|x_i-x_j|<\epsilon\}}
 q_P g^{\otimes4}\le C\epsilon^3.
 \tag{5.4}
\]
This is a global Schwartz-weighted version of the compact contact estimate in schwinger-measure.md (4.3)–(4.4). It uses that \(\mathsf Q_4\) has no residual singular contact; a covariance delta cannot be inserted into (5.3).

Let \(w_1=w_2=\theta h_*\), \(w_3=w_4=h_*\). If \(|x_i|>R\), then \(w_i(x_i)\le e^{-R^2/2}g(x_i)\), while every other \(w_j\le g\). Moreover,
\[
 \int q_P g^{\otimes4}
 \le2\left(\iint g(x)k_P(x-y)g(y)\,dx\,dy\right)^2\le C.
\]
Summing over the four coordinates gives
\[
 \int_{\{\max_i|x_i|>R\}}q_P\prod_iw_i\le C e^{-R^2/2}.
 \tag{5.5}
\]
On the remaining separated compact set use (1.5). The integral of \(\prod_iw_i\) is a fixed finite constant, so no growing volume factor is necessary. Equations (5.4)–(5.5) prove (1.6).

## 6. An explicit double-logarithmic modulus

Put \(T=\log(1/t)\), \(L=\log T\), and assume \(L\) is sufficiently large. In (1.6) set
\[
 R=\sqrt{6\log L},\qquad
 \epsilon={2A(R+1)\over L}.
 \tag{6.1}
\]
The constraints \(R\ge2\), \(\epsilon<\epsilon_0\) hold for large \(L\). Then
\[
 e^{-R^2/2}=L^{-3},\qquad
 \epsilon^3\le C{(\log L)^{3/2}\over L^3},
\]
and
\[
 t^{\,c e^{-A(R+1)/\epsilon}}
 =\exp[-c T e^{-L/2}]
 =\exp[-c e^{L/2}].
 \tag{6.2}
\]
Multiplying the last term by \(\epsilon^{-6}\), a polynomial in \(L\) up to logarithms, leaves a negligible contribution. This proves (1.7). Since \((\log L)^{3/2}L^{-3}\le C_pL^{-p}\) for every \(p<3\), (1.8) follows for small \(d_0\). The common upper bound on \(d\) handles the complementary compact range by increasing \(C_p\).

Thus uniform analyticity, positivity, and quantitative contact/tail control give more than the abstract compactness modulus
\[
 \sup\{d(P):P\in\mathcal K,\ d_0(P)\le s\}\longrightarrow0.
\]
The slow rate comes from a chain of \(O(R/\epsilon)\) analytic-continuation steps and the subsequent removal of contacts and tails. No optimality is claimed.

## 7. Why these inputs alone do not yield a linear comparison

The following calibration is a family of analytic densities, not a claimed family of Ising tangents or of Schwinger hierarchies. It shows a limitation of positivity and uniform analytic/contact estimates alone.

For \(n\ge1\), define, with \(r_{ij}=|x_i-x_j|\),
\[
 q_n(\mathbf x)=A_0^{-1}e^{-n^2}
 \left(\prod_{i<j}r_{ij}^2\right)^n
 \exp\!\left[-\sum_{i<j}r_{ij}^2\right].
 \tag{7.1}
\]
They are nonnegative, permutation invariant, translation invariant, rotation invariant, and entire in the twelve complex coordinates when each squared distance is interpreted as the polynomial \(\sum_a(z_i^a-z_j^a)^2\).

A fixed \(A_0<\infty\) can ensure
\[
 q_n\le2\min\{k_{12}k_{34},k_{13}k_{24},k_{14}k_{23}\},
 \qquad k(r)=e^{-r}/r.
 \tag{7.2}
\]
To check the uniform bound, put \(S=\sum_{i<j}r_{ij}^2\). For any pairing,
\[
 {\prod_{i<j}r_{ij}^{2n}e^{-S}\over
       (e^{-r_{ij}}/r_{ij})(e^{-r_{kl}}/r_{kl})}
 \le (S/6)^{6n}(S/2)e^{-S+\sqrt{2S}}.
\]
Its supremum in \(S\ge0\), multiplied by \(e^{-n^2}\), is uniformly finite: split off \(e^{-S/2}\), optimize \(S^{6n+1}e^{-S/2}\), and use \(-n^2+O(n\log(n+1))\to-\infty\). Increase \(A_0\) to obtain (7.2).

The densities also have common complex bounds on every ball of radius \(a\min(1,\min r_{ij})\), in fact by a universal constant for fixed small \(a\). On such balls the imaginary parts of all coordinate differences are bounded; the absolute values of the squared-distance polynomials are at most \(C(1+S)\), and the real part of their sum is at least \(S/2-C\), where \(S\) is evaluated at the real center. The same \(e^{-n^2+O(n\log(n+1))}\) estimate gives the asserted uniform bound. In particular they satisfy a bound of the form (2.1), as well as (5.4) and (5.5) using (7.2).

Nevertheless their two detector integrals have no uniform linear comparison. On the support of \((\theta h_0)^{\otimes2}\otimes h_0^{\otimes2}\), the two within-half distances are at most \(1/2\) and the four cross distances are at most \(5/2\). Therefore
\[
 d_0(q_n)\le C e^{-n^2}B_0^n,\qquad
 B_0=(1/2)^4(5/2)^8.
 \tag{7.3}
\]
For the broad detector, take a fixed small product neighborhood of
\[
 (-1,3,0),\quad(-1,-3,0),\quad
 (1,3,0),\quad(1,-3,0).
 \tag{7.4}
\]
All four \(h_*\) weights in their assigned halves are positive there. At the center, the product of the six squared distances equals \(36^2\,4^2\,40^2>B_0\). Shrink the neighborhood so that the product is at least a fixed \(B_1>B_0\); the Gaussian factor and the four test weights have a positive integral lower bound independent of \(n\). Consequently
\[
 d(q_n)\ge c e^{-n^2}B_1^n,\qquad
 {d(q_n)\over d_0(q_n)}\longrightarrow\infty.
 \tag{7.5}
\]
Both defects tend to zero; for \(d(q_n)\) this follows, for example, by domination using (7.2) and pointwise convergence. Adjoining the zero density gives a compact family in local analytic topology and in these weighted integrals. None of this verifies joint ordinary positivity or reflection positivity of a full moment hierarchy with fourth defect \(q_n\). Thus (7.5) does not disprove a linear comparison within the actual class \(\mathcal K\). It only explains why the estimates proved here do not supply such a comparison.

## 8. Scope, dependencies, and remaining input

The transfer bounds are uniform over all actual \(\Gamma\)-normalized field tangents. They require neither a pure power covariance, a scaling dimension, uniqueness of the tangent law, absence of the covariance contact coefficient, nor special conformal invariance. Their continuum analytic step uses the already proved all-plane RP and actual-family covariance constants; it should not be substituted into a proof which is still trying to establish those hypotheses.

The bounds immediately give quantitative conversion between \(d_0\) and any fixed separated smooth positive four-point probe, and a global conversion to the \(h_*\) detector used by smooth-packet.md. Along actual field-law subsequences, both detector integrals converge by the established moment passage. There is no assertion here of an \(L\)-uniform finite-lattice rate or of analytic continuation of unsmeared lattice functions.

What remains missing is a strictly positive lower bound on either actual critical detector, or an actual response/norm certificate implying one. In particular, all estimates above still allow \(d_0=d=0\), and they do not settle whether a strict critical bound is a limsup statement or the stronger liminf statement. Gaussianity detection continues to use the repaired Lee–Yang argument, with no return to the false all-order pointwise/measure fourth-defect bound.
