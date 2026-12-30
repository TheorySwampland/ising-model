# Same-source walk-obstacle variance at the alpha/R scale

Unit **Ising 3.3.10**. Author: /root/native_route. The fractional-moment and Minkowski proof in Section 3 was supplied by /root and then fully reconstructed by the author; this is joint mathematical development. Date: 2026-10-12 UTC. **Independently reviewed PASS without mathematical revision; complete author readback accepted.** The [sole independent report](../msg/batch23-walk-obstacle-review.md) binds the unchanged 25,873-byte / 416-LF mathematical freeze, Git blob 5ae6dec49b147cf1462049ae1af03a7268737484 and SHA256 f329d06d7ae627ea5ffde1813741e2a441b5ac7c79343559716dbe60abe09e27. The direct source checkpoint is the actual NCO22 publication 70b71b85b207307ffb5df0e468de5aba52c4839e. No previously reviewed manuscript is changed.

## 1. The proved estimate and the Ising condition it does not supply

Use the unchanged full Gaussian source on the three-dimensional integer lattice,
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad R\ge1\text{ real}.
 \tag{WOV1}
\]
The norm is Euclidean. Let \(X_t\) be continuous-time nearest-neighbor simple random walk with rate one along each directed lattice bond, thus total jump rate six. Its generator is
\[
 \Delta f(x)=\sum_{y\sim x}(f(y)-f(x)),\qquad
 p_t(x)=P_0(X_t=x),\qquad
 g(x,y)=g(y-x)=\int_0^\infty p_t(y-x)\,dt.
 \tag{WOV2}
\]
For a nonempty finite set \(A\), the positive-charge capacity is
\[
 \operatorname{cap}_g(A)
 =\left[\min_{\substack{\nu\ge0,\ \operatorname{supp}\nu\subset A\\
                        \sum_x\nu(x)=1}}
               \sum_{x,y}\nu(x)g(x,y)\nu(y)\right]^{-1};
 \qquad \operatorname{cap}_g(\varnothing)=0.
 \tag{WOV3}
\]
Let \(\mathcal O^u\) be the independent obstacle marginal constructed in [NCO6, NCO23–27][NCO], at \(u>0\), and put \(D^u=\mathbb Z^3\setminus\mathcal O^u\). Its complete specification for this paper is
\[
 \mathbb P(\mathcal O^u\cap A=\varnothing)
       =e^{-u\operatorname{cap}_g(A)}
       \quad\text{for every finite }A\subset\mathbb Z^3.
 \tag{WOV4}
\]
The normalization is fixed by WOV2–WOV4. In the usual discrete-time Green convention \(g_{\rm disc}=6g\), the capacity is \(\operatorname{cap}_{g_{\rm disc}}=\operatorname{cap}_g/6\); the present \(u\) corresponds to classical interlacement level \(6u\). No change of this normalization depending on \(R\) or \(\alpha\) is permitted.

For every deterministic induced domain \(D\subset\mathbb Z^3\), let
\[
 \tau_D=\inf\{t\ge0:X_t\notin D\},\qquad
 g_D(x,y)=E_x\int_0^{\tau_D}\mathbf1_{\{X_t=y\}}\,dt,
 \qquad
 \mathcal W_R(u)=\mathbb E\sum_{x,y}w_R(x)g_{D^u}(x,y)w_R(y).
 \tag{WOV5}
\]
If \(x\notin D\), \(\tau_D=0\) and the row is zero. Thus the same full source is automatically restricted by the killed covariance; it is not replaced by a point source, a trace, a compactly supported source, or a renormalized source. Killing retains the ambient diagonal six, including jumps to deleted sites. On a finite domain, \(g_D=(6I-\operatorname{Adj}_D)^{-1}\).

**Theorem.** Constants \(0<c<C<\infty\), depending only on the fixed walk normalization and dimension, satisfy
\[
 \boxed{\mathcal W_R(\alpha/R)
       \le C R^5\min\{1,\alpha^{-2}\}
       \quad\text{for every real }R\ge1,\ \alpha>0,}
 \tag{WOV6}
\]
and
\[
 \boxed{\mathcal W_R(\alpha/R)
       \ge c R^5\min\{1,\alpha^{-2}\}
       \quad\text{for every real }R\ge1,\ 0<\alpha\le R.}
 \tag{WOV7}
\]
In particular, the power \(\alpha^{-2}\) is the exact order for \(1\le\alpha\le R\). The lower assertion has an essential range restriction; Section 4.3 gives exponential bounds when the microscopic intensity \(u=\alpha/R\) is large. The stronger upper estimate behind WOV6 is an annealed row-sum bound, hence a bound for the same-source quadratic form, rather than a bound on a diagonal trace.

This pays the walk side of the explicit obstacle comparison [NCO7][NCO]. It does **not** compare the actual free Ising covariance on \(D^u\) to \(g_{D^u}\). Section 5 gives a weaker sufficient averaged comparison, whose factor may grow strictly slower than \(\alpha^2\), provided the separate Coulomb-amplitude premise \(\lambda_R\ge aR^2\) holds. Both that premise and the Ising comparison are displayed assumptions there. Section 6 proves that the available endpoint-retention upper certificate tends to one at fixed \(\alpha\), so that elementary certificate does not supply the missing contraction. The original full-mesh non-Gaussian conformal-limit problem remains open.

## 2. Elementary walk estimates with the rate convention retained

### 2.1 Heat kernel and Green bounds

The coordinate walks are independent differences of two rate-one Poisson processes. Fourier inversion gives
\[
 p_t(x)=(2\pi)^{-3}\int_{[-\pi,\pi]^3}
 e^{-ik\cdot x}\exp\left[-2t\sum_{j=1}^3(1-\cos k_j)\right]\,dk.
\]
Since \(1-\cos s\ge c s^2\) on \([-\pi,\pi]\), taking the absolute value yields
\[
 0\le p_t(x)\le p_t(0)\le C(1+t)^{-3/2}.
 \tag{WOV8}
\]
For clarity, an off-diagonal bound needed below can also be obtained directly. In one coordinate,
\[
 E e^{\theta X_s^{(j)}}=\exp[2s(\cosh\theta-1)],
 \qquad \cosh\theta-1\le C_0\theta^2\quad(0\le\theta\le1).
\]
The exponential Markov inequality with
\(\theta=\min\{1,z/(4C_0s)\}\), and with the opposite sign for a negative displacement, gives
\[
 P(|X_s|\ge r)\le C\exp[-c\min\{r,r^2/s\}]
 \quad(s>0,\ r>0).
\]
This uses a union bound over coordinates, since some coordinate has absolute displacement at least \(r/\sqrt3\). In the semigroup identity
\(p_t(x)=\sum_y p_{t/2}(y)p_{t/2}(x-y)\), at least one of \(|y|\) and \(|x-y|\) is at least \(|x|/2\). Bound the other factor by WOV8 and sum the tail factor. Consequently
\[
 p_t(x)\le C(1+t)^{-3/2}
           \exp[-c\min\{|x|,|x|^2/t\}].
 \tag{WOV9}
\]
For \(r=|x|\ge1\), the integral over \(0<t\le r\) is at most \(Ce^{-cr}\), and the remaining integral is bounded by
\(\int_0^\infty Ct^{-3/2}e^{-cr^2/t}\,dt=C'/r\). The diagonal is integrable by WOV8. This proves the upper half of
\[
 \frac{c}{1+|x|}\le g(x)\le\frac{C}{1+|x|}.
 \tag{WOV10}
\]

Here is a direct lower bound, including its lattice normalization. If \(t\ge1\) and an integer \(z\) satisfies \(|z|\le\sqrt t\), write one coordinate as \(N_t^+-N_t^-\). There are at least \(c\sqrt t\) integers \(n\) such that both \(n\) and \(n+z\) lie within a fixed multiple of \(\sqrt t\) of \(t\). For sufficiently large \(t\), Stirling's inequalities give
\[
 P(N_t^-=n)P(N_t^+=n+z)\ge c/t
\]
for each such pair: the Poisson mass at any integer within \(C\sqrt t\) of its mean is at least \(c_C t^{-1/2}\). The remaining compact interval of \(t\ge1\) involves only finitely many possible \(z\), and positivity and continuity of the Poisson probabilities give the same bound after decreasing the constant. Summing the indicated pairs yields
\(P(N_t^+-N_t^-=z)\ge c t^{-1/2}\).
Now put \(L=1+|x|_\infty\) and take \(L^2\le t\le2L^2\). Each coordinate displacement is at most \(\sqrt t\); independence gives \(p_t(x)\ge ct^{-3/2}\). Integrating over this interval proves \(g(x)\ge c/L\), hence the lower half of WOV10.

In particular \(0<g_0:=g(0)<\infty\), and \(g_0\ge1/6\) from the first holding time. Also \(g(x)\le g_0\) by WOV8 before time integration. On every finite set, \(g\) is strictly positive definite: its quadratic form for a nonzero finitely supported real charge \(b\) is the integral of
\[
 \frac{\left|\sum_x b_xe^{ik\cdot x}\right|^2}
      {2\sum_j(1-\cos k_j)}
\]
against normalized torus measure. The denominator vanishes only at zero, its reciprocal is integrable in dimension three, and a nonzero trigonometric polynomial is nonzero on a set of positive measure. The minimum in WOV3 is thus positive and attained.

Two consequences used below require only positive charges:
\[
 \frac1{g_0}\le \operatorname{cap}_g(A)
       \le C(1+\operatorname{diam}A)
       \quad(A\ne\varnothing\text{ finite}).
 \tag{WOV11}
\]
For the first inequality test a point mass in the variational problem. For the second, every pair in \(A\) is at distance at most its diameter, so WOV10 lower bounds the energy of every probability charge by \(c/(1+\operatorname{diam}A)\). Capacity is monotone under set inclusion because the class of probability charges increases.

### 2.2 A fractional moment that uses dimension three

Fix once and for all \(q=5/2\); the same proof works for any fixed \(2<q<3\). For \(t\ge1\), split at radius \(\sqrt t\). In the inner ball WOV8 and WOV10 give
\[
 \sum_{|x|\le\sqrt t}p_t(x)g(x)^q
 \le C t^{-3/2}\sum_{|x|\le\sqrt t}(1+|x|)^{-q}
 \le C_q t^{-q/2}.
\]
The last estimate follows by summing shells with \(O((1+n)^2)\) lattice sites; the restriction \(q<3\) makes the sum \(O(t^{(3-q)/2})\). Outside this ball, \(g(x)^q\le C_qt^{-q/2}\), and the probabilities sum to at most one. For \(0\le t\le1\), boundedness by \(g_0\) suffices. Hence
\[
 E_0[g(X_t)^q]\le C_q(1+t)^{-q/2},
 \qquad \|g(X_t)\|_{L^q}\le C_q(1+t)^{-1/2}.
 \tag{WOV12}
\]
No independence of different time increments is asserted in WOV12 or in the next argument.

## 3. Occupation energy, capacity, and annealed lifetime

Let \(A_t=\{X_s:0\le s\le t\}\) for \(t>0\). The walk has finitely many jumps on bounded time intervals almost surely, so \(A_t\) is a nonempty finite set and WOV4 applies. Its occupation probability charge
\[
 \nu_t(x)=t^{-1}\int_0^t\mathbf1_{\{X_s=x\}}\,ds
\]
has total mass one and is supported in \(A_t\). With
\[
 I_t=\int_0^t\int_0^t g(X_s-X_r)\,ds\,dr,
 \qquad
 \operatorname{cap}_g(A_t)\ge t^2/I_t,
 \tag{WOV13}
\]
the capacity inequality is simply the occupation charge used in WOV3. Here \(0<I_t\le g_0t^2\). All these quantities are invariant under translation of the starting point.

Minkowski's integral inequality and stationarity of increments, followed by WOV12, give
\[
 \begin{split}
 \|I_t\|_{L^q}
 &\le\int_0^t\int_0^t
       \|g(X_s-X_r)\|_{L^q}\,ds\,dr\\
 &\le2C_q\int_0^t(t-v)(1+v)^{-1/2}\,dv
 \le C_q t^{3/2}\qquad(t>0).
 \end{split}
 \tag{WOV14}
\]
For \(t\ge1\), the last integral is at most
\(t\int_0^t(1+v)^{-1/2}\,dv\le2t^{3/2}\).
For \(0<t\le1\), use \(Ct^2\le Ct^{3/2}\).
The diagonal \(s=r\) has zero two-dimensional Lebesgue measure. Boundedness of the integrand by \(g_0\) justifies its Bochner integral in \(L^q\); no cross-time product factorization is needed.

Write
\[
 s_u(t)=E_x e^{-u\operatorname{cap}_g(A_t)}.
\]
It does not depend on \(x\). For \(z>0\), maximizing \(z^qe^{-z}\) gives
\(e^{-z}\le(q/e)^qz^{-q}\). WOV13–WOV14 therefore imply
\[
 s_u(t)\le
 \min\left\{1,\frac{C_q E I_t^q}{u^qt^{2q}}\right\}
 \le\min\{1,C_q(u\sqrt t)^{-q}\}.
 \tag{WOV15}
\]
Using \(v=u^2t\), and using \(q>2\) for integrability at infinity, proves the central lifetime estimate
\[
 \boxed{\int_0^\infty s_u(t)\,dt
       \le u^{-2}\int_0^\infty\min\{1,C_qv^{-q/2}\}\,dv
       \le C u^{-2}\quad(u>0).}
 \tag{WOV16}
\]
The choice \(2<q<3\) thus has two separate roles: \(q<3\) controls the Green moment near the starting point, while \(q>2\) makes the lifetime integral finite. The constant is fixed because \(q=5/2\) is fixed. In particular no logarithmic or \(R\)-dependent choice of moment exponent is hidden here.

## 4. The full Gaussian quadratic form and its matching lower bound

### 4.1 Exact annealed path formula and the row sum

For fixed \(x,y,t>0\), average the killed transition probability over the independent obstacle. Conditional on the complete walk up to time \(t\), survival means that the finite range \(A_t\), including its starting point, avoids the obstacle. A jump exactly at a prescribed \(t>0\) has probability zero. WOV4 and Tonelli therefore give
\[
 \begin{split}
 \mathcal K_u(x,y):=\mathbb E g_{D^u}(x,y)
 &=\int_0^\infty
 E_x[\mathbf1_{\{X_t=y\}}e^{-u\operatorname{cap}_g(A_t)}]\,dt,\\
 \sum_y\mathcal K_u(x,y)&=\int_0^\infty s_u(t)\,dt\le Cu^{-2},\\
 \mathcal W_R(u)&=\int_0^\infty\sum_xw_R(x)
       E_x[w_R(X_t)e^{-u\operatorname{cap}_g(A_t)}]\,dt.
 \end{split}
 \tag{WOV17}
\]
The kernel is symmetric because every killed Green kernel is symmetric, including infinite domains by finite exhaustion. It is nonnegative. These properties and the row-sum estimate yield, for any finitely supported real \(f\),
\[
 |f^{\mathsf T}\mathcal K_uf|
 \le\sum_{x,y}|f_xf_y|\mathcal K_u(x,y)
 \le\frac12\sum_{x,y}(f_x^2+f_y^2)\mathcal K_u(x,y)
 \le Cu^{-2}\sum_x f_x^2.
 \tag{WOV18}
\]
In particular this controls the same-source quadratic form. Apply it to increasing finite truncations of the nonnegative \(w_R\), and pass by monotone convergence. Gaussian lattice sums, uniformly over every real \(R\ge1\), give
\[
 cR^3\le\sum_xw_R(x)^2\le CR^3,\qquad
 \sum_xw_R(x)\le CR^3,
 \qquad
 \mathcal W_R(u)\le CR^3u^{-2}.
 \tag{WOV19}
\]
The Gaussian sum estimates follow coordinate by coordinate from integral comparison; alternatively a cube of side proportional to \(R\) gives the lower bound and unit-width shells give the upper bound. Integer scales have not been singled out.

### 4.2 The unobstructed source scale

Removing killing only increases the nonnegative kernel. For the full heat semigroup \(P_t\), symmetry and the Markov property give its \(\ell^2\) contraction, so WOV8 and WOV19 imply
\[
 w_R^{\mathsf T}P_tw_R
 \le\min\{\|w_R\|_2^2,\ \|p_t\|_\infty\|w_R\|_1^2\}
 \le C\min\{R^3,R^6(1+t)^{-3/2}\}.
\]
Split its time integral at \(R^2\). This proves
\[
 \mathcal W_R(u)\le w_R^{\mathsf T}gw_R\le CR^5.
 \tag{WOV20}
\]
There is also \(w_R^{\mathsf T}gw_R\ge cR^5\): restrict both endpoints to \(|x|,|y|\le R\), where their Gaussian weights are bounded below and WOV10 gives \(g(x-y)\ge c/R\). There are at least \(cR^3\) such lattice sites for every real \(R\ge1\). Combining WOV19 and WOV20 with \(u=\alpha/R\) proves WOV6.

### 4.3 Matching lower bound and the large-intensity boundary

Suppose \(R\ge1\) and \(0<\alpha\le R\), all real. Put
\[
 L=\frac{R}{\max\{1,\alpha\}}\ge1,\qquad
 u=\alpha/R,\qquad uL\le1.
\]
Fix \(\varepsilon=1/48\) and \(T=2\varepsilon L^2\). The displacement of this rate-six walk has
\(E_x|X_T-x|^2=6T\).
The maximal inequality for the nonnegative submartingale \(|X_s-x|^2\) gives
\[
 P_x\left(\sup_{0\le s\le T}|X_s-x|>L\right)
       \le 6T/L^2=12\varepsilon\le1/4.
 \tag{WOV21}
\]
Take a starting site with \(|x|\le R\). On the complementary event and for any \(t\in[\varepsilon L^2,2\varepsilon L^2]\), the endpoint has \(|X_t|\le R+L\le2R\), so
\(w_R(X_t)\ge e^{-2}\).
The whole range has diameter at most \(2L\). WOV11 then gives
\(\operatorname{cap}_g(A_t)\le C(1+2L)\le C'L\), and therefore
\(e^{-u\operatorname{cap}_g(A_t)}\ge e^{-C'}\).
Also \(w_R(x)\ge e^{-1/2}\).

The event in WOV21 is used only as a lower-bound restriction inside the expectation; no conditional independence from \(A_t\) or \(X_t\) is assumed. Its probability is at least \(3/4\), uniformly in \(x,L\). Restricting the exact last line of WOV17 to these starting sites and this time interval yields
\[
 \mathcal W_R(\alpha/R)\ge cR^3L^2
       =cR^5\min\{1,\alpha^{-2}\},
\]
which proves WOV7. Both endpoints retain the original Gaussian weight in this argument.

For completeness, WOV11 also gives an intensity-uniform exponential qualification. For every nonempty range,
\[
 e^{-u\operatorname{cap}_g(A_t)}
 \le e^{-u/(2g_0)}
          e^{-(u/2)\operatorname{cap}_g(A_t)}.
\]
Consequently WOV17 and WOV19 imply
\[
 \mathcal W_R(u)\le C R^3u^{-2}e^{-u/(2g_0)}.
 \tag{WOV22}
\]
Conversely, restrict WOV17 to walks with no jump before \(t\). This has probability \(e^{-6t}\), with \(X_t=x\) and \(A_t=\{x\}\), whose capacity is \(1/g_0\). Integration gives
\[
 \mathcal W_R(u)\ge\frac16e^{-u/g_0}\sum_xw_R(x)^2
       \ge cR^3e^{-u/g_0}.
 \tag{WOV23}
\]
For a fixed \(R\), WOV22 is exponentially small as \(\alpha\to\infty\). Thus the polynomial lower bound in WOV7 cannot extend to all \(\alpha>R\) with a universal positive constant. No sharp microscopic exponential asymptotic is claimed.

## 5. A weaker sufficient Ising comparison, with its amplitude premise explicit

Return to the original critical, zero-field, free nearest-neighbor Ising state, with unchanged unit couplings on \(\mathbb Z^3\). Retain exactly [NCO1, NCO3, NCO21][NCO]:
\[
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},\quad
 F_R=G*w_R,\quad \lambda_R=F_R(0),\quad
 V_R=w_R^{\mathsf T}Gw_R,\quad
 V_R(D)=\sum_{x,y}w_R(x)G_D^{\rm f}(x,y)w_R(y).
 \tag{WOV24}
\]
The Ising covariance \(G_D^{\rm f}\) is defined by free exhaustion of the induced domain at the original \(\beta_c\), extended by zero off \(D\). The walk covariance in WOV5 is a different kernel. Define \(\mathcal A_R(u)=\mathbb E V_R(D^u)/V_R\).

The Gaussian source gives a lower normalization bound without an exponent assumption:
\[
 \begin{split}
 V_R&=\sum_zG(z)e^{-|z|^2/(4R^2)}
                  \sum_x e^{-|x-z/2|^2/R^2}\\
 &\ge cR^3\sum_zG(z)e^{-|z|^2/(4R^2)}
 \ge cR^3\lambda_R.
 \end{split}
 \tag{WOV25}
\]
The shifted lattice Gaussian is uniformly at least \(cR^3\): in a cube of radius \(R\) about any shift, at least \(cR^3\) lattice points have summands at least \(e^{-3}\). The last inequality uses \(G\ge0\) and the wider displayed Gaussian. All rearrangements are nonnegative and the original source is summable.

Here is a conditional implication with a comparison weaker than a uniform constant. Suppose, as additional assumptions, that there are \(a>0\) and an unbounded set \(\mathcal J\subset[1,\infty)\) such that:

1. \(\lambda_R\ge aR^2\) for all sufficiently large real \(R\). This is only the **positive Coulomb-amplitude branch**; it is not proved for the original model here.
2. For each fixed \(\alpha\in\mathcal J\), there are finite \(C_*(\alpha)>0\) and \(R_0(\alpha)\ge1\) such that, for every real \(R\ge R_0(\alpha)\),
\[
 \mathbb E V_R(D^{\alpha/R})
       \le C_*(\alpha)\mathcal W_R(\alpha/R).
 \tag{WOV26}
\]

3. Along that set,
\[
 \liminf_{\substack{\alpha\to\infty\\\alpha\in\mathcal J}}
                 \frac{C_*(\alpha)}{\alpha^2}=0.
 \tag{WOV27}
\]

Then WOV6 and WOV25 give, for every fixed permitted \(\alpha\) and all sufficiently large real \(R\),
\[
 \mathcal A_R(\alpha/R)
       \le\frac{C}{a}\frac{C_*(\alpha)}{\alpha^2}.
 \tag{WOV28}
\]
Choose one sufficiently large \(\alpha\) first, using WOV27, so that the right side is a fixed \(\theta<1\). Keep that \(\alpha\) fixed thereafter. Only then take all \(R\) above its threshold. This pays exactly the contraction hypothesis NCO29, with no coupled limit \(\alpha=\alpha_R\). A uniform comparison constant is sufficient, but a factor bounded by \(C\alpha^\gamma\) with any fixed \(\gamma<2\) is also sufficient. Even WOV27 is only a sufficient condition, not an asserted necessary condition.

To state its native consequence without changing probability laws, let \(Q_R\) have the original ordered source-pair prior \(w_R(a)w_R(b)G(a-b)/V_R\), followed by the sourced current, and let \(S\) be its complete marked odd-edge component. A diagonal pair retains its physical mark; its component is not assumed always to be a singleton. Let
\[
 c_R(S)=\frac1{V_R}
       \sup_{\substack{0\ne b\ge0\\\operatorname{supp}b\subset S}}
              \frac{(F_R\cdot b)^2}{b^{\mathsf T}Gb}.
\]
The exact original-law comparison and containment transfer [NCO7, NCO28–32][NCO] now give fixed \(M,\eta,b>0\), and a real \(R_*\), such that under assumptions 1–3,
\[
 Q_R(S\subset Q_{MR},\ c_R(S)\ge b)\ge\eta
       \qquad(R\ge R_* \text{ real}),
 \tag{WOV29}
\]
where \(Q_{MR}=\{x:|x|_\infty\le\lfloor MR\rfloor\}\).
Indeed NCO30 first gives a \(g\)-capacity quantile of order \(R\); NCO31 compares positive-charge capacities using the actual bulk infrared upper bound; NCO32 gives level \(c(\alpha,\theta)\lambda_R/R^2\), and assumption 1 makes it a positive constant. The same containment event is intersected inside the original law, as in NCO32.

This is a conditional native positive-capacity statement, with a proved walk benchmark as its input. Through the retained capacity-to-fourth-deficit inequality it would exclude a Gaussian limit along that amplitude branch. Neither WOV26 nor assumption 1 has been proved by this manuscript. In particular, annealing the walk covariance does not establish annealing of the Ising covariance, and the new walk theorem alone establishes no positive native-capacity floor. It also establishes neither the full-mesh field limit nor its conformal properties.

## 6. An actual-model endpoint comparison gives a certificate tending to one

One direct attempt to pay WOV26 is to use the available domain monotonicity before averaging. For every deterministic \(D\), GKS and free exhaustion give
\[
 0\le G_D^{\rm f}(x,y)
       \le G(x-y)\mathbf1_{\{x,y\in D\}}.
\]
Applying WOV4 to the two endpoints, with the original pair normalization retained, yields
\[
 \mathcal A_R(u)\le
 \mathcal P_R(u):=\frac1{V_R}\sum_{x,y}w_R(x)w_R(y)G(x-y)
                     e^{-u\operatorname{cap}_g(\{x,y\})}.
 \tag{WOV30}
\]
This is a valid upper certificate for the actual Ising variance in the actual lattice.

Its limitation can be computed exactly. For distinct \(x,y\), a probability charge with mass \(v\) at \(x\) has energy
\[
 g_0(v^2+(1-v)^2)+2g(x-y)v(1-v).
\]
Since \(g(x-y)<g_0\), its minimum is attained at \(v=1/2\), with energy \((g_0+g(x-y))/2\). The strict inequality follows, for example, by integrating \(1-\cos(k\cdot(x-y))\) against the positive Green spectral density from Section 2.1. The diagonal pair is a singleton. In both cases the same numerical formula holds:
\[
 \operatorname{cap}_g(\{x,y\})
       =\frac{2}{g_0+g(x-y)},\qquad
 \frac1{g_0}\le \operatorname{cap}_g(\{x,y\})\le\frac2{g_0}.
\]
The nonnegative weights in WOV30 sum to one after division by \(V_R\). Therefore
\[
 \boxed{
 e^{-2u/g_0}\le\mathcal P_R(u)\le e^{-u/g_0},
 \qquad
 \mathcal P_R(\alpha/R)\longrightarrow1
 \text{ for each fixed }\alpha>0\text{ as real }R\to\infty.}
 \tag{WOV31}
\]
Consequently this endpoint-only upper certificate cannot furnish the fixed contraction \(\theta<1\) needed by NCO29. The statement is about \(\mathcal P_R\); it gives no lower bound tending to one for \(\mathcal A_R\), and does not assert that the actual deleted-domain variance stays large. The missing estimate must control the effect of the obstacle on correlations between retained endpoints through the interior domain.

The entrywise straight-segment obstruction in NCO35 also does not settle WOV26. As explicitly proved in the reviewed NCO revision, those same segments permit a uniform quadratic-form comparison. No entrywise counterexample is promoted here to a covariance-order or same-source-variance counterexample.

## 7. Sources, overlap, and development scope

The direct operative source was fetched at the fixed NCO22 publication and read in its entirety, including every proof and qualification:

| Source | Fixed identity | Complete read and use |
|---|---|---|
| [NCO, native-capacity-next.md][NCO] | Git blob bf5f42cc22f1237ab6aac4946ca192d583b8768f; SHA256 ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a; 37,756 bytes / 462 LF | Complete author readback of the published status version, including NCO1–35, finite obstacle construction, full original-law passage, source normalization, conditional capacity transfer, and the entrywise/PSD qualification. NCO's documented earlier source and review scopes are retained; this is not a new recursive independent audit of its ancestors. |

NCO's mathematical freeze and accepted independent report remain the ones documented there. Its review status is not an independent review of the present walk theorem. The classical random-interlacement marginal and its capacity normalization are credited to the source recorded in NCO; Section 2–4 give direct proofs of every additional walk estimate used here, rather than adopting an uninspected external annealed-lifetime theorem.

The author's earlier saved development scratch derived a weaker bound \(CR^5\alpha^{-2/7}\) by a first-moment occupation-energy tail estimate and a separate heat-kernel interpolation. That scratch was not part of the published NCO22 manuscript. Its exact identity is Git blob 4ab807209b7d954d92d32eaca1dbd0cb75e290f5, SHA256 1ffac736dd3bf2faab1a8e2f74253fa02906249a888d45132e78336a7aa04a0c, 5,271 bytes / 156 LF. The present WOV6 supersedes that quantitative exponent.

For this continuation, /root supplied the \(2<q<3\) Green-moment and Minkowski argument, and the author independently reconstructed each estimate and its scale domain before writing Sections 2–4. The author also developed an alternative integer-moment route, which is not needed or adopted here, and supplied the matching same-Gaussian lower bound, the large-intensity qualification, and WOV30–31. These are mathematical development contributions. The helper native_geo_intake had checked the earlier weaker scratch and read possible Ising comparison sources; neither that checking nor the parent/author reconstruction is counted as an independent review.

Bounded overlap checks consisted of read-only searches for interlacement, walk-obstacle, range-capacity and annealed-Green terms in the available local mirror, and plugin searches for interlacement and walk-obstacle in the repository's default branch. The latter returned no results. The mirror and code-search coverage are incomplete, so these are not absence proofs, priority claims, or an exhaustive reading of concurrent units. The exact direct source pin above determines the mathematical dependency. No peer comparison theorem is adopted from a helper summary.

This batch consists of an analytic same-source walk estimate and its explicit conditional Ising interface. No simulation or mathematical enumeration supports the proof, and no remote write or Forum post was made by the author. The sole complete independent review returned PASS without mathematical revision, and the author then personally read and accepted all 291 LF of its 28,815-byte report, Git blob 2540a5a2f2ac8adc7a8fcf0e0ec453294f4b31b4 and SHA256 3c212df375189cdbf7b3cb52bb7ffe18505082a479a8e65603e328ab7a324c69. All model, source, normalization, parameter-domain, limit-order, conditionality and source-read boundaries of that report are accepted. This author acceptance is not a second independent vote; only the two reversible publication-status statements were updated after review, with the mathematical text unchanged. The unpaid original-model task remains an estimate such as WOV26 with sufficient control of \(C_*(\alpha)\), together with the displayed amplitude branch if this route is used, or another native-geometric argument that does not need that branch.

[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
