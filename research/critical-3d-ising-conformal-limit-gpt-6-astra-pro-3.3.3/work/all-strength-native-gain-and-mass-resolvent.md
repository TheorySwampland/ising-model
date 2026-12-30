# All-strength native gain and the original component-mass resolvent

Adopted in Ising 3.3.3, batch 78, with the [complete independent nonauthor review](review-all-strength-native-gain-and-mass-resolvent.md). The frozen 371-LF manuscript is unchanged. Every asymptotic conclusion is conditional on the same-SQ Binder-defect-zero branch. Complete-bulk all-strength gain bounds do not supply a positive native or natural-plane lower bound. [Sources and exact scope](../input/all-strength-native-source-audit.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. Joint author manuscript by **root and retained_profile_continuation**. This new composition requires a complete nonauthor review. The already frozen DX and SHF manuscripts, all earlier reviews, and every peer object remain unchanged.

The conclusion is conditional on the original Binder defect tending to zero along the same prescribed SQ branch. It extends the small-strength actual-output result to prediction energies at all finite bulk strengths, including arbitrary strength schedules. It also identifies a moving spectral exponential-mixture approximation to the original source-pair-plus-vacuum component mass. The earlier plain-pro occupation-resolvent theorem is credited explicitly in Section 10; an exponential-mixture law is not claimed as a new general discovery.

## 1. Original laws, normalization and statement

Use the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\), with covariance \(G\), and the original SQ tail. At each radius \(R\), put
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad
 \lambda=\sum_iw_iG(0,i),\quad q_i=w_i/\lambda,\quad
 X=\sum_iw_i\sigma_i,\quad V=E X^2,\quad
 \delta_R=-\kappa_4(X)/(2V^2).
 \tag{AS1}
\]
The retained estimates are
\[
 G*w\le\lambda,\quad
 0<c_0\le r_R:=V/(\lambda W)\le1,\quad
 Q_R^{\rm tot}:=\sum_iq_i=W/\lambda<\infty
 \quad\hbox{at each fixed }R .
 \tag{AS2}
\]
The constant \(c_0\) is common to the declared SQ tail. No rate for \(\delta_R\), fixed pure-power susceptibility, or convergence of a continuum covariance kernel is assumed.

The complete bulk Gaussian record at strength \(t\ge0\) is
\[
 Y_i(t)=\sqrt{tq_i}\,\sigma_i+Z_i,\qquad
 \mathcal G_t=\sigma(Y_i(t):i\in\mathbb Z^3),
 \tag{AS3}
\]
with independent standard Gaussian noises independent of the original spins. Let \(P_G(t)=E|E[X\mid\mathcal G_t]|^2\), and let \(P_{\rm lin}(t)\) be the energy of the orthogonal projection of \(X\) on the closed deterministic linear span of these same coordinates.

Let \(\mathcal Q_R\) be the actual original complete marked component law constructed in ID: first sample ordered physical endpoints with weight \(w_aw_bG(a,b)/V\); then sample an \(a\triangle b\)-sourced current and an independent vacuum current; retain their complete marked positive-union component \(C\). Repeated endpoints remove parity sources but do not erase the physical root. This is a probability on finite complete records, and its component marginal is used below. Put
\[
 M_R=q(C),\qquad L_R(t)=E_{\mathcal Q_R}e^{-tM_R}.
 \tag{AS4}
\]
There is no collision conditioning, current escort, or replacement by one color's odd component.

For each \(C\), \(P_{C,t}\) is the Gaussian output of the genuine free spin state on \(\mathbb Z^3\setminus C\), with zero signal at deleted sites and the original rates elsewhere. Let \(P_{0,t}\) be the original output law. Section 2 constructs the full likelihood \(D_C=dP_{C,t}/dP_{0,t}\) at every fixed \(R,t<\infty\). Define
\[
 \Xi_C(t)=E_{P_{0,t}}D_C^2,\quad
 \mathcal E_R(t)=E_{\mathcal Q_R}
       [e^{-tM_R}(\Xi_C(t)-1)],\quad
 \Delta_R(t)=\frac{P_G(t)-P_{\rm lin}(t)}V .
 \tag{AS5}
\]
All these are actual output quantities. The alternative spin law only defines a likelihood; it does not replace the target law or the original geometry marginal.

On \(\ell^2(\mathbb Z^3)\), define
\[
 K_R=\sqrt q\,G\sqrt q,\quad u_i=\sqrt{\lambda w_i},\quad
 0\preceq K_R\preceq I,\quad V=\langle u,K_Ru\rangle .
\]
Its source-weighted spectral probability on \([0,1]\) is
\[
 \nu_R(B)=\frac{\langle K_R^{1/2}u,
                \mathbf1_B(K_R)K_R^{1/2}u\rangle}{V}.
 \tag{AS6}
\]
Let \(\Lambda_R\) have law \(\nu_R\) and let \(E_0\sim{\rm Exp}(1)\) be independent. This is an auxiliary scalar probability representation, not a new coupling to the original spins or currents.

**Theorem.** On any specified branch of the same SQ list with \(\delta_R\to0\), the following conclusions hold along that entire branch:
\[
 W_2\big(\operatorname{Law}_{\mathcal Q_R}(M_R),
              \operatorname{Law}(\Lambda_RE_0)\big)\longrightarrow0 ,
 \tag{AS7}
\]
\[
 \sup_{t\ge0}\{\Delta_R(t)+\mathcal E_R(t)\}\longrightarrow0,\qquad
 \sup_{t>0}t^{-3}\Delta_R(t)\longrightarrow0,\qquad
 \sup_{t>0}t^{-2}\mathcal E_R(t)\longrightarrow0 .
 \tag{AS8}
\]
Here \(W_2\) is the ordinary quadratic Wasserstein distance on nonnegative real numbers. No convergence of \(\nu_R\) itself is required.

Independently of the target spins/noises and of \(C\), sample the original marked-odd native record \(U\): its own ordered pair with the same source weights, followed by one sourced current, retaining the complete native geometry and all metadata. Let \(S=S(U)\), \(\mathcal H=\sigma(U,\sigma_S)\), and
\[
 J_{{\rm nat},R}(t)
 =E\left|E[X\mid\mathcal H,\mathcal G_t]
               -E[X\mid\mathcal G_t]\right|^2 .
\]
Then
\[
 \sup_{t\ge0}\frac{J_{{\rm nat},R}(t)}{V}\longrightarrow0 .
 \tag{AS9}
\]
Every \(t\) in these suprema is finite; there is no unconstructed observation at an infinite time. Section 8 gives the corresponding all-strength upper bound for bounded-Lipschitz functions of finite bounded-profile target vectors. None of these assertions supplies a positive native lower bound.

## 2. Every fixed finite strength: genuine full-output likelihoods

First take a finite free induced graph \(H\), a deterministic deletion \(C\subset H\), and a finite observer \(I\). Use the original \(q\), restricted to observed sites, and zero signals outside the relevant genuine domain. Write \(\xi_i=\sqrt{q_i}\zeta_i\), where \(\zeta_i\) is a surviving spin or zero. Every such zero-field prior is globally symmetric and satisfies
\[
 E\xi=0,\qquad |\xi|^2\le Q_R^{\rm tot}.
\]
Its physical density is
\(p(y)=\varphi_I(y)E\exp(\sqrt t\,y\cdot\xi-t|\xi|^2/2)\).
Jensen and a second independent copy \(\xi'\) give
\[
 p(y)\ge\varphi_I(y)e^{-tQ_R^{\rm tot}/2},\qquad
 \int p(y)^2/\varphi_I(y)\,dy
   =E e^{t\langle\xi,\xi'\rangle}
   \le e^{tQ_R^{\rm tot}} .
 \tag{AS10}
\]
Consequently, for the original and deleted outputs in either order,
\[
 \int p_1^2/p_0,\quad \int p_0^2/p_1
       \le B_R(t):=\exp(3tQ_R^{\rm tot}/2).
 \tag{AS11}
\]
This elementary bound is uniform in \(H,C,I\) at fixed \(R,t\). It is deliberately not uniform in \(R\). Neither a positive or inverse matched likelihood moment nor a high-strength Gaussian approximation is needed here.

At fixed \(R,I,t\), every original/deleted finite mixture also obeys
\[
 \varphi_I(y)e^{-tQ_I/2}\le p_k(y)
       \le\varphi_I(y)e^{\sqrt{tQ_I}|y|},\qquad
 Q_I=\sum_{i\in I}q_i .
 \tag{AS12}
\]
Thus both density-square ratios have the common integrable majorant
\(\varphi_I(y)\exp(2\sqrt{tQ_I}|y|+tQ_I/2)\).
For every fixed finite \(C\), ID's genuine finite-hole free-state passage gives pointwise convergence of the mixtures in true free outer boxes. Dominated convergence passes both ratios. ID's complete marked-record TV, followed by bounded convergence on its countable record space, then passes their original \(\mathcal Q_{R,H}\) averages exactly. The majorant is used at fixed \(R,I,t\); no outer threshold uniform over all \(R\) or random holes is asserted.

Now fix \(R,t\) and define genuine joint probabilities
\[
 \mathsf P_{0,t}(dC,dy)=\mathcal Q_R(dC)P_{0,t}(dy),\qquad
 \mathsf P_{1,t}(dC,dy)=\mathcal Q_R(dC)P_{C,t}(dy).
 \tag{AS13}
\]
The second uses fresh free complementary spins conditional on \(C\). Reveal all of \(C\) and successively \(Y_{I_n}\), where \(I_n\uparrow\mathbb Z^3\). The finite ratios \(D_n=p_{C,I_n,t}/p_{0,I_n,t}\) are a mean-one likelihood martingale under \(\mathsf P_{0,t}\), with \(E D_n^2\le B_R(t)\) by AS11. They converge in \(L^2\) to a mean-one density. Its measure agrees with \(\mathsf P_{1,t}\) on every component event and finite output cylinder, hence on the generated sigma-field. The reverse likelihood martingale has the same bound under \(\mathsf P_{1,t}\). This proves mutual absolute continuity, finite two-sided joint chi-square, and the disintegrated \(\Xi_C(t)\) in AS5 for \(\mathcal Q_R\)-almost every \(C\).

This construction applies at each fixed finite \(t\), including strengths beyond DX's uniformly small range. Its large constant AS11 is used only for existence and fixed-\(R\) limits. It is never multiplied into a scale error. A full Gaussian output is not assumed to lie in \(\ell^2\), and no compatible infinite whitening is introduced.

## 3. Exact current decomposition and the linear resolvent

In a finite graph with target \(X_H=\sum_{i\in H}w_i\sigma_i\), let \(W_{X_H}(C)\) be the internal connected source-pair-plus-vacuum current weight, and \(a_C=Z_{H\setminus C}(0)/Z_H(0)\), with normalized spin partitions. The retained NW3/NW5 identities are
\[
 \operatorname{Var}_hX_H=\sum_C W_{X_H}(C)r_C(h)^2,\quad
 \mathcal Q_{R,H}(C)=W_{X_H}(C)a_C^2/V_H,\quad
 D_C=e^{tq(C\cap I)/2}r_C(h)/a_C .
 \tag{AS14}
\]
Here \(Z_A(h)=2^{-|A|}\sum_{\sigma_A}\exp(\sum_{e\subset A}J_e\sigma_e+\sum_{i\in A}h_i\sigma_i)\), \(r_C(h)=Z_{H\setminus C}(h)/Z_H(h)\), and \(h_i=\sqrt{tq_i}Y_i\) on \(I\), with zero fields elsewhere. The variance identity is algebraic signed-field switching with absolute convergence. It is not a signed-current probability law. Multiplying the two partition factors exactly gives NW7/EH11:
\[
 \frac{E\operatorname{Var}(X_H\mid Y_I)}{V_H}
   =E_{\mathcal Q_{R,H}}
       [e^{-tq(C\cap I)}\Xi_C(t)] .
 \tag{AS15}
\]
No small-\(t\) restriction appears in this finite identity.

The full-source outer passage in Section 2 applies to its right side. To pass its left side, at fixed \(R\) approximate \(X_H\) by \(X_{H\cap J}\). The deterministic source tail is at most \(\sum_{i\notin J}w_i\), uniformly in \(H\); conditional expectation is an \(L^2\) contraction, so squared prediction energies change by at most twice \(W\) times that tail. For finite target and observer, finite spin atom probabilities and finite Gaussian mixtures converge. This proves convergence of the energies with the full restricted source and the original calibration, without replacing \(q\) by a target-cutoff rate. Also \(V_H\to V>0\).

Next increase \(I_n\) at fixed \(R,t\). The target conditional means converge in \(L^2\). On the actual joint space, \(D_n^2\to D^2\) in \(L^1\), while \(e^{-tq(C\cap I_n)}\to e^{-tM_R}\) boundedly. Therefore AS15 passes with equality:
\[
 \frac{{\rm MMSE}_{G,R}(t)}V
   =L_R(t)+\mathcal E_R(t),\qquad
 \mathcal E_R(t)\ge0 .
 \tag{AS16}
\]
The equality, not merely a Fatou upper bound, holds for every fixed finite \(R,t\).

The operator \(K_R\) in AS6 is positive and bounded by \(I\): on finite restrictions the nonnegative Schur vector \(\sqrt w\) gives this bound from \(G*w\le\lambda\), and density of finite sequences gives the full operator. For any \(a\in\ell^2\), the series \(a\cdot Y\) exists in \(L^2\), with variance \(\langle a,(I+tK_R)a\rangle\). Boundedness and coercivity of \(I+tK_R\) show that the map \(a\mapsto a\cdot Y\) has closed range, precisely the closed finite-coordinate linear span. The target/output covariance is \(\sqrt t K_Ru\). Hence
\[
 P_{\rm lin}(t)=t\langle K_Ru,(I+tK_R)^{-1}K_Ru\rangle,\qquad
 H_R(t):=\frac{{\rm MMSE}_{\rm lin,R}(t)}V
 =\frac{\langle u,K_R(I+tK_R)^{-1}u\rangle}V
 =\int_{[0,1]}\frac{\nu_R(d\kappa)}{1+t\kappa}.
 \tag{AS17}
\]
Conditionally on \(\Lambda_R=\kappa\), the last integrand is \(E e^{-t\kappa E_0}\). Combining the two actual projection energies with AS16 gives the crucial nonnegative decomposition
\[
 \boxed{\quad
  H_R(t)-L_R(t)=\Delta_R(t)+\mathcal E_R(t)\ge0 .
 \quad}
 \tag{AS18}
\]
This does not identify the actual spin posterior with its Gaussian linear reference.

## 4. Exactly the small-strength inputs already proved

Fix once and for all \(0<\beta\le\alpha_0\) from DO/SHF. DX supplies one fixed \(t_*>0\), with \(t_*\le\beta/4\), and bounded numbers \(\varepsilon_R\to0\) on the specified branch, such that
\[
 0\le\mathcal E_R(t)\le t^2\varepsilon_R
 \quad(0<t\le t_*).
 \tag{AS19}
\]
This is DX20--DX21 under the original \(\mathcal Q_R\) and the complete actual bulk record, not the unproved EH17 field-covariance integral. The exact DX v1 and its complete nonauthor review were adopted in batch 76 at immutable commit 49750f735354bbf8060266fbb64bbda159d47dee. The ledger binds the two-line canonical adoption to both unchanged frozen bodies.

SHF22--SHF25 applies to the full target \(X/\sqrt V\), whose coefficient vector satisfies
\[
 \sum_i(w_i/\sqrt V)^2/q_i=\lambda W/V=r_R^{-1}\le c_0^{-1}.
\]
It therefore gives bounded \(e_R\to0\) and a fixed \(C_\beta\) with
\[
 0\le\Delta_R(t)\le C_\beta t^3e_R
 \quad(0<t\le t_*).
 \tag{AS20}
\]
The same original \(\delta_R,q,V\) and SQ branch occur in both inputs. Combining them,
\[
 0\le H_R(t)-L_R(t)
       \le C_\beta t^3e_R+t^2\varepsilon_R
 \quad(0<t\le t_*).
 \tag{AS21}
\]
These inputs establish equality of limiting Laplace transforms on a genuine open interval. A varying finite-degree approximation or an unspecified error multiplied by \(\log R\) is not used.

## 5. Original first two moments and fixed-scale passage

The finite all-label visitation identities NW20--NW21 give
\[
 E_{\mathcal Q_R}M_R
     =\frac{\langle u,K_R^2u\rangle}{V}
     =\int\kappa\,\nu_R(d\kappa)\le1,
 \tag{AS22}
\]
and
\[
 E_{\mathcal Q_R}M_R^2+E_{\mathcal Q_R}\Gamma_R(C)
     =\frac{2\langle u,K_R^3u\rangle}{V}
     =2\int\kappa^2\,\nu_R(d\kappa),
 \quad
 \Gamma_R(C)=
 \|\sqrt q\,(G-G^{\mathbb Z^3\setminus C})\sqrt q\|_{\rm HS}^2 .
 \tag{AS23}
\]
Here the complementary covariance is extended by zero on \(C\). The deletion difference is entrywise nonnegative; it is not asserted positive semidefinite. Diagonal sites and repeated physical labels are included.

For clarity, these are exact actual-infinite identities at fixed \(R\), rather than only outer limsups. In finite free boxes use \(w|_H\) and the unchanged full \(q\). The complete marked laws converge in TV by ID. At fixed finite \(C\), complementary and original finite spin covariances converge pointwise. Since \(0\le G_H-G_{H\setminus C}\le1\), the Hilbert--Schmidt sum is bounded by \((Q_R^{\rm tot})^2\), and its fixed-\(C\) value converges by dominated summation. Also \(M_R\le Q_R^{\rm tot}\). Countable-record bounded convergence therefore passes the first two moments and \(E\Gamma\). On the right sides, \(F_{H,i}=(G_H(w|_H))_i\le\lambda\), \(G_H\le1\), and the summable \(q\) give dominating single/double sums for \(\sum q_iF_{H,i}^2\) and \(\sum q_iq_jF_{H,i}G_H(i,j)F_{H,j}\); \(V_H\to V\). This proves AS22--AS23 without any uniform-in-\(R\) moment passage.

The existing NW25--NW28 estimate, now with that exact fixed-\(R\) passage, gives
\[
 0\le E_{\mathcal Q_R}\Gamma_R(C)\le C\sqrt{\delta_R}
           \longrightarrow0 .
 \tag{AS24}
\]
GE supplies a stronger exponential tail under the same law and was required upstream for DX; no new third-moment or exponential-mass estimate is used here. AS22 yields tightness of the original mass laws by Markov, while AS23 yields \(E M_R^2\le2\). The latter bounded second moment alone is not advertised as uniform integrability; Section 7 supplies the missing equality of limiting second moments.

## 6. Laplace rigidity with a moving spectral reference

Let \(\mu_R=\operatorname{Law}_{\mathcal Q_R}(M_R)\) and \(\rho_R=\operatorname{Law}(\Lambda_RE_0)\). The first family is tight by AS22; the spectral measures \(\nu_R\) are probabilities on compact \([0,1]\). From any sequence of radii on the specified branch, extract a joint subsequence on which \(\mu_R\Rightarrow\mu\) and \(\nu_R\Rightarrow\nu\). For a bounded continuous \(f\), the function
\(\kappa\mapsto E f(\kappa E_0)\) is bounded and continuous even at \(\kappa=0\), by dominated convergence. Thus \(\rho_R\Rightarrow\rho=\operatorname{Law}(\Lambda E_0)\), with \(\Lambda\sim\nu\).

For every \(t\in(0,t_*]\), AS21 and weak convergence imply
\[
 \int e^{-tx}\,\mu(dx)
       =\int_{[0,1]}(1+t\kappa)^{-1}\nu(d\kappa)
       =\int e^{-tx}\,\rho(dx).
 \tag{AS25}
\]
A short self-contained uniqueness argument suffices. The Laplace transform of any probability on \([0,\infty)\) is real analytic on \((0,\infty)\): around \(s>0\), expand \(e^{-(s+h)x}\) in powers of \(h\), with absolute domination by \(e^{-(s-|h|)x}\le1\) for \(|h|<s\). Equality on an open interval consequently extends along overlapping such intervals to every positive \(t\). In particular the pushforwards under \(x\mapsto e^{-x}\) have equal moments of all nonnegative integer orders on \([0,1]\). Polynomial approximation of continuous functions, for example by Bernstein polynomials, identifies those compact probabilities. The inverse map on \((0,1]\) identifies the original probabilities. Hence \(\mu=\rho\).

It follows that, for the bounded-Lipschitz metric \(d_{\rm BL}\),
\[
 d_{\rm BL}(\mu_R,\rho_R)\longrightarrow0
 \tag{AS26}
\]
on the whole specified branch. Indeed, otherwise a subsequence with a fixed positive distance would have a further jointly weakly convergent subsequence as above, on which both probabilities have the same limit, a contradiction. These subsequences are only a compactness proof device. The result does not select an additional SQ list or assume that \(K_R\), \(\nu_R\), or the original mass law has a single fixed limit.

Both \(L_R\) and \(H_R\) are uniformly one-Lipschitz on \([0,\infty)\): their represented means are equal and at most one by AS22. Their pointwise difference tends to zero for every fixed \(t\) by AS26. A finite grid on \([0,T]\) followed by its mesh tending to zero proves
\[
 \eta_R(T):=\sup_{0\le t\le T}|H_R(t)-L_R(t)|
                   \longrightarrow0
 \quad\hbox{for every fixed }T<\infty .
 \tag{AS27}
\]
This is the only continuation step in strength. No high-strength matched inverse moment is assumed.

## 7. Quadratic Wasserstein strengthening without a third moment

The reference second moment is \(E_{\rho_R}x^2=2\int\kappa^2\nu_R(d\kappa)\), so AS23--AS24 gives
\[
 E_{\rho_R}x^2-E_{\mu_R}x^2=E_{\mathcal Q_R}\Gamma_R(C)\longrightarrow0 .
 \tag{AS28}
\]
On each jointly weakly convergent subsequence used above, the reference second moments converge to \(2\int\kappa^2\nu(d\kappa)=E_\rho x^2\), since \(\kappa^2\) is continuous on \([0,1]\). Therefore the original second moments converge to that same limiting moment.

Here is the needed uniform-integrability argument. Weak convergence gives convergence of \(E\min(x^2,A^2)\) for every fixed \(A\). Combined with convergence of second moments, the limiting upper bound for \(E(x^2-A^2)_+\) is the corresponding tail of the limit law, which tends to zero as \(A\to\infty\). Since
\(x^2\mathbf1_{\{x>\sqrt2A\}}\le2(x^2-A^2)_+\),
the original squares are uniformly integrable along the subsequence. The reference squares are uniformly integrable as well, directly because \(0\le\Lambda_R E_0\le E_0\) in their defining coupling.

Weak convergence plus these moment tails gives quadratic Wasserstein convergence to the common limit. One direct one-dimensional proof couples inverse distribution functions on a common uniform variable: they converge almost everywhere at the usual continuity points, and the square tails just established make their squared differences uniformly integrable. Thus their \(L^2\) distance tends to zero. Applying this to both \(\mu_R\) and \(\rho_R\) and using the triangle inequality proves their mutual \(W_2\) distance tends to zero on the extracted subsequence. The same compactness contradiction as for AS26 proves AS7 on the entire branch. No mass third-moment bound, no mass exponential tail, and no exchange of a scale limit with a formal Taylor expansion was used.

## 8. All-strength energies and the independent native record

The full scalar linear statistic is an ordinary \(L^2\) series:
\[
 \langle u,Y(t)\rangle=\sqrt t\,X+\langle u,Z\rangle,\qquad
 E\langle u,Z\rangle^2=\|u\|^2=\lambda W .
\]
The noise is independent of \(X\). Its best scalar linear estimator has error \(V/(1+t r_R)\), so
\[
 0\le H_R(t)-L_R(t)\le H_R(t)
       \le(1+t r_R)^{-1}\le(1+c_0t)^{-1}.
 \tag{AS29}
\]
The first inequality and the first upper bound use AS18 and \(L_R\ge0\); the last two use an actual available full-record estimator. Thus AS27 controls a fixed compact strength interval and AS29 controls its complement uniformly in \(R\). Sending its fixed endpoint \(T\to\infty\) proves the first assertion in AS8.

For the homogeneous assertions, split \((0,\infty)\) into \((0,t_*]\), \([t_*,T]\), and \([T,\infty)\). AS19--AS20 pay the first range. On the middle range the bounds are \(\eta_R(T)t_*^{-2}\) for \(t^{-2}\mathcal E_R\) and \(\eta_R(T)t_*^{-3}\) for \(t^{-3}\Delta_R\). On the last range use \(0\le\mathcal E_R,\Delta_R\le1\) to obtain \(T^{-2}\) and \(T^{-3}\). First take the scale limit, with \(T\) fixed, then \(T\to\infty\). This proves the remaining assertions in AS8 without a rate for either small-strength error.

For completeness, the exact all-finite-\(t\) independent-native estimate is
\[
 \frac{J_{{\rm nat},R}(t)}V
 \le E_{S,C}\!\left[
       \mathbf1_{\{S\cap C\ne\varnothing\}}e^{-tM_R}\Xi_C(t)\right]
 \le\theta_R+\mathcal E_R(t),\qquad
 \theta_R:=P(S\cap C\ne\varnothing)\le2\delta_R-\delta_R^2 .
 \tag{AS30}
\]
The first inequality is the retained signed-field hard-record comparison NW16/EH15. It uses the original two geometries independently of each other and of the target spins/noises. In the second inequality split \(\Xi=1+(\Xi-1)\), bound the first damping by one, and drop only the hit indicator in the nonnegative second term. The initial bound is the previously proved original native/augmented hitting theorem, as reconstructed in the complete NW/NG reviews.

To pass that finite comparison, keep all of \(U\), truncate its hard pins and the Gaussian observer separately, and use finite spin/Gaussian mixtures followed by the source-tail bound in Section 3. Increase the hard pins at fixed observer, then increase the observer. Each conditional projection has its own \(L^2\) limit; their energy difference need not be monotone. For the right side the hit indicators converge boundedly and AS13 supplies the \(L^1\) convergence of the density squares. This is the same fixed-\(R\) mechanism as DX21--DX22 and NG Section 7, now justified at each finite strength by AS11. The construction of the complete native record and its initial bound are retained inputs, not inferred from scalar spin moments.

At \(t=0\), \(\mathcal E_R=\Delta_R=0\), and AS30 is the old initial native estimate. Also projection orthogonality directly gives
\(J_{{\rm nat},R}(t)\le{\rm MMSE}_{G,R}(t)\le V/(1+t r_R)\).
Combining AS30 with the already proved \(\sup_t\mathcal E_R(t)\to0\) proves AS9.

There is an immediate original-target consequence using the established NG13--NG15 envelope. For deterministic bounded profiles \(\varphi_1,\ldots,\varphi_d\), let
\[
 A_R=\left(V^{-1/2}\sum_iw_i\varphi_a(i/R)\sigma_i\right)_{a=1}^d,
 \qquad B_0=\sum_a\|\varphi_a\|_\infty^2.
\]
For any one-Lipschitz \(\Phi\), a one-spin change of \(\Phi(A_R)\) is at most \(2w_i\sqrt{B_0/V}\). Hence \(\mathfrak c X\pm\Phi(A_R)\) are increasing for \(\mathfrak c=\sqrt{B_0/V}\). At a finite actual Gaussian output, fix its real field \(h\) and the independently sampled geometry, and set \(m=E_h[X\mid\sigma_S]\), \(v=E_h[\Phi(A_R)\mid\sigma_S]\). Monotone pin coupling makes \(\mathfrak c m\pm v\) increasing on the marginal spin space of \(S\). That marginal is associated by FKG, so
\(\operatorname{Cov}_h(\mathfrak c m+v,\mathfrak c m-v)
=\mathfrak c^2\operatorname{Var}_h(m)-\operatorname{Var}_h(v)\ge0\).
Average the same original output and geometry laws and use the ordered projection limits. For \(J_{F,{\rm nat}}(t)=E|E[F\mid\mathcal H,\mathcal G_t]-E[F\mid\mathcal G_t]|^2\) and \({\rm BL}_1=\{\Phi:|\Phi|\le1,\ {\rm Lip}(\Phi)\le1\}\), this gives
\[
 \sup_{t\ge0}\sup_{\Phi\in{\rm BL}_1}
 J_{\Phi(A_R),{\rm nat}}(t)
 \le B_0\sup_{t\ge0}J_{{\rm nat},R}(t)/V\longrightarrow0 .
 \tag{AS31}
\]
This credits the old envelope and adds the new all-strength consequence. It is not a claim that Gaussian nonlinear-minus-linear energy is small for arbitrary nonlinear targets.

## 9. Quantifier and geometry boundary

All full laws, likelihoods, component sums, target series and projection identities are constructed at fixed \(R\) and each fixed finite strength. Only after those passages do the same-SQ scale and strength suprema occur. AS8--AS9 therefore cover arbitrary finite-valued deterministic schedules \(t_R\), with no assumption on their rates. The homogeneous bounds apply to \(\mathcal E_R\) and \(\Delta_R\) separately; one cannot divide the native estimate by \(t^2\) or \(t\) uniformly near zero while silently dropping \(\theta_R\).

The theorem concerns the **complete bulk** Gaussian record with precision \(tq_i\). The large-strength scalar estimator and the spectral probability AS6 use that complete record. The conclusion is not transferred to an exterior target observed only on a strip or plane: deleting observation coordinates need not decrease the gain supplied by an additional hard record. In the natural compact-profile microscopic-plane calibration of QT, the precision is \(\alpha\zeta(i/R)/\lambda_R^{\rm pl}\), with \(\lambda_R^{\rm pl}\asymp_\zeta\lambda_R/R\). This is a restricted, spatially different experiment, even when its bulk-relative height is of order \(\alpha R\). An all-strength bound for the full bulk is not a bound for that plane experiment.

AS11 only proves finiteness at fixed \(R,t\); AS8 controls the damped excess. No claim is made that \(E_{\mathcal Q_R}(\Xi_C(t)-1)\) vanishes uniformly in \(R\) at arbitrary large fixed or growing \(t\). Nor is the EH17 field-covariance integral, a signed-pin genuine-free replacement, a native lower event, or the remaining boundary-screen mean budget proved. The original fixed-power all-real-mesh non-Gaussian field limit, all Schwartz mixed moments and full conformal covariance remain open.

## 10. Source comparison, contribution and review status

The bounded source audit reads the following earlier statements at immutable identities, rather than reasoning from titles.

- Plain-pro OR, source-occupation-resolvent.md, and its entire 20-LF self-review already give a resolvent occupation law and scalar exponential mixture for the original source-pair-plus-vacuum geometry under a fixed Gaussian candidate, mixed-moment convergence, a power envelope and covariance/source-potential convergence on a bounded observation domain. The full source and self-review were read. OR also gives a conditional Coulomb/Brownian occupation interpretation; that is not used here. AS claims the demonstrated moving full-bulk scalar consequence from DX/SHF and its actual all-strength posterior/native applications, with no fixed continuum-kernel assumption. There is no literature-wide priority claim and no relabeling of OR's self-review as nonauthor review.
- Own SP and its complete review compare complete independent sparse-mask prediction with deterministic linear spectral scores. Own LQ and its complete review concern the collision-conditioned original pair-pair mass and positive quantiles. Their laws, normalizers and conclusions are not AS4 or AS9.
- Unit -2 NL and its complete review concern a single sourced native parity graph, edge-tanh attenuation and an edge-count Laplace bound. They are not a pair-plus-vacuum bulk-rate identity.
- MP and its complete review already prove fixed small-strength complete Gaussian/erasure posterior excess under the same Binder hypothesis. SHF supplies the stronger uniform cubic bound. UE and its full review already give unnormalized smooth-record energy sufficiency at all strengths under their support condition; the new conclusion here concerns the actual current Laplace/damped excess and independent native gain. The coordinating strength audit is an author-side audit, not another independent vote.
- NW/EH supply the finite exact identities and native comparison, ID supplies the actual critical complete-record and finite-hole passages, and NG supplies the already reviewed native law/initial input and monotone-target envelope. Their stated primary histories and earlier author/reviewer roles are retained. GE is an upstream DX premise; its static exponential tail is not renamed as a mass exponential bound.

Root proposed the small-interval Laplace-rigidity continuation, the moving spectral mixture, the complete-bulk high-strength estimator, the homogeneous error consequences, and the optional second-moment strengthening. Retained_profile_continuation independently reconstructed that argument, performed the explicit source comparison, checked the all-strength physical-mixture and actual full-record passage, supplied the detailed fixed-\(R\) moment passage and Wasserstein uniform-integrability proof, and wrote this manuscript. The BL consequence is an application of the credited old NG envelope. Both investigators are authors of this composition. Their earlier DX/SHF authorship and this writer's old NG/WF reviews and IH/UE/HG/CS authorship are not independent reviews of AS.

The exact ledger distinguishes new complete readings, reopened ranges and retained complete readings. No new external primary-paper theorem or numerical test is needed. The compactness, scalar Laplace uniqueness and second-moment arguments used here are supplied above. A new nonparticipating reviewer must reconstruct this frozen candidate before adoption. No earlier frozen object or peer file is modified.

## Exact mathematical references

The source ledger contains every full-byte identity, path and read scope. Published DX76 is bound exactly to its frozen author Git blob 62797872b85daa4113080781afb36f990ba83d39 and complete review blob 5ea295e3c9a61596a7ad8987ecab447110e03930 by removal of only canonical lines 3--4.

- [DX76 and its complete review](https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-original-current-output-chi-square.md).
- [SHF and its complete review](https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/strength-homogeneous-fisher-and-subset-prediction.md).
- [NW and its complete review](https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md).
- [EH and its complete joint review](https://github.com/TheorySwampland/ising-model/blob/e877865c274d51c123ef5ff2a9bb1dfca9c6c24b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/true-likelihood-escort-covariance-bridge.md).
- [ID and its complete review](https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md).
- [NG and its complete review](https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-native-prediction-gain.md).
- [OR and its self-review](https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-occupation-resolvent.md).
