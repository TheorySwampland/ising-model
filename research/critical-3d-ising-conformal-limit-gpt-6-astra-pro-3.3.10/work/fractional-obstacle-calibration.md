# A fractional obstacle probe calibrated to a possible Ising power

Unit **Ising 3.3.10**. Author: `/root`. Date: 2026-10-12 UTC. **One complete independent noncontributor PASS, received and accepted by the author after reading the entire report.** The reviewed mathematical freeze is 29,713 UTF-8 bytes / 433 LF, Git blob f5a2fe2cc546ef7e8d3b57da6cfc69827370a6de, SHA256 5ffa98848c19bb829d230d52173a67df8e462aa1eff051953a09f059f58aaa9f. The sole reviewer is /root/fsp_independent_review; the [complete report](../msg/batch25-fractional-obstacle-review.md) is 35,956 bytes / 436 LF, Git blob 8bfb0c0f7717f6fe0f6fd346990b581b9a93a08d, SHA256 65ffc99ca6bacda764e719141356a97bd248d7ee6342e74f3c4f78f902439cc9. This author reception is not an independent vote. The actual Ising model, Gaussian source, ordered marks, and complete marked odd-edge component are the ones fixed in [NCO22][NCO].

## 1. Scope and conclusions

Fix a parameter
\[
 1<p<\tfrac32,\qquad \nu=3-p\in(\tfrac32,2),\qquad s=\nu/2\in(\tfrac34,1).
 \tag{FOC1}
\]
No such exponent is asserted to be proved for the three-dimensional Ising model. Constants below may depend on this fixed parameter. They are not asserted to remain bounded as either endpoint in FOC1 is approached.

Let \(A=-\Delta\) denote the full-space nearest-neighbor lattice Laplacian with jump rate one per directed edge. The full-space operator \(A^s\) is the nonnegative operator whose negative is a symmetric, finite-rate, long-jump Markov generator. Its Green kernel \(g_s\) satisfies
\[
 g_s(x)\asymp_p(1+|x|)^{-p}.
 \tag{FOC2}
\]
We construct an independent obstacle marginal \(\mathcal O_s^u\) with avoidance law
\[
 \mathbb P(\mathcal O_s^u\cap E=\varnothing)
 =\exp[-u\operatorname{cap}_{g_s}(E)]
 \quad(E\subset\mathbb Z^3\text{ finite}),
 \tag{FOC3}
\]
where capacity is the reciprocal least energy of a nonnegative probability charge. This is the classical weighted interlacement avoidance marginal, with its normalization specified here; it is not a newly invented interlacement process. A direct finite construction sufficient for FOC3 is given in Section 4.

For the full Gaussian \(w_R(x)=\exp[-|x|^2/(2R^2)]\) at every real \(R\ge1\), write \(g_{s,D}\) for the Green kernel of the **already constructed full-space long-jump walk killed when it leaves \(D\)**. Then
\[
 \begin{split}
 W_{s,R}(u)&:=\mathbb E\,w_R^{\mathsf T}g_{s,\mathbb Z^3\setminus\mathcal O_s^u}w_R,\\
 W_{s,R}(\alpha/R^p)&\le C_pR^{6-p}
       \min\{1,\alpha^{-\nu/p}\}\qquad(\alpha>0),\\
 W_{s,R}(\alpha/R^p)&\ge c_pR^{6-p}
       \min\{1,\alpha^{-\nu/p}\}\qquad(0<\alpha\le R^p).
 \end{split}
 \tag{FOC4}
\]
These are walk statements, proved below without an Ising exponent premise. Fractionalization is performed **before killing**. In particular \(g_{s,D}\) is not identified with \((A_D)^{-s}\), nor with a mass mixture of already killed nearest-neighbor Green kernels. Killing and fractionalization do not commute in general.

Let \(G,F_R,V_R,\lambda_R,Q_R,S,c_R\) retain their actual Ising meanings from NCO1–NCO3. The original-law confinement inequality gives
\[
 E_{Q_R}\exp[-u\operatorname{cap}_{g_s}(S)]
 \le \mathcal A_R^{(p)}(u):=
 \frac{\mathbb E V_R^{\mathrm{Ising}}
       (\mathbb Z^3\setminus\mathcal O_s^u)}{V_R}\le1.
 \tag{FOC5}
\]
The covariance in the numerator is still the free **nearest-neighbor** Ising covariance on the induced domain with every retained coupling equal to the unchanged \(\beta_c\). The independent long-jump walk changes only the probe.

Here is the exact conditional native-capacity consequence. Suppose that, for this fixed \(p\),
\[
 G(x)\le C_0(1+|x|)^{-p},\qquad
 \lambda_R\ge aR^{3-p}\quad(R\ge R_0),
 \tag{FOC6}
\]
and that for some fixed \(\alpha>0\), \(\theta\in(0,1)\),
\[
 \mathcal A_R^{(p)}(\alpha/R^p)\le\theta
 \quad\text{for all sufficiently large real }R.
 \tag{FOC7}
\]
Then \(Q_R\{c_R(S)\ge c\}\ge\eta\) for fixed \(c,\eta>0\) and all sufficiently large real \(R\). The proof uses the already paid native containment statement, not an obstacle-domain replacement of the current law. Neither FOC6 nor FOC7 is proved here. Section 8 gives a sufficient, also unpaid, source-variance comparison for FOC7.

The point of FOC4–FOC7 is a calibration: the required native capacity is on scale \(R^p\), and the probe Green kernel has exactly the matching spatial power. The ordinary nearest-neighbor probe has capacity scale \(R\); that difference matters when a putative \(p\) exceeds one. No result here gives a critical Ising exponent, an actual positive native-capacity amplitude without the stated assumptions, a full-mesh field limit, or a special conformal transformation identity. The original problem remains **OPEN**.

## 2. A finite-rate fractional lattice walk

### 2.1 Construction and normalization

Let \(p_t(x)\) be the heat kernel of the continuous-time nearest-neighbor walk with generator \(-A\). Its Fourier symbol on \([-\pi,\pi]^3\) is
\[
 a(k)=2\sum_{j=1}^3(1-\cos k_j),\qquad
 p_t(x)=(2\pi)^{-3}\int e^{-ta(k)}e^{ik\cdot x}\,dk.
\]
For \(0<s<1\), integration by parts in the Gamma integral gives
\[
 z^s=\frac{s}{\Gamma(1-s)}
       \int_0^\infty(1-e^{-tz})\,t^{-1-s}\,dt
       \quad(z\ge0).
 \tag{FOC8}
\]
Set, for \(z\ne0\),
\[
 q_s(z)=\frac{s}{\Gamma(1-s)}
           \int_0^\infty p_t(z)t^{-1-s}\,dt,
 \qquad \rho_s=\sum_{z\ne0}q_s(z).
 \tag{FOC9}
\]
Each rate is strictly positive and symmetric. Tonelli and
\(1-p_t(0)\le\min(1,6t)\) give \(0<\rho_s<\infty\). Thus the compound Poisson process with total rate \(\rho_s\) and jump distribution \(q_s/\rho_s\) is nonexplosive. The negative of its Markov generator acts as
\[
 (A^sf)(x)=\sum_{z\ne0}q_s(z)[f(x)-f(x+z)]
 \tag{FOC10}
\]
on bounded functions, and its symbol is \(a(k)^s\) by FOC8–FOC9. This also establishes agreement with the spectral fractional power on \(\ell^2\). The semigroup representation and its long-jump interpretation are classical; [Ciaurri et al.][CRSTV] provides the direct discrete fractional-Laplacian source. Its explicit one-dimensional formulas are not being used as three-dimensional estimates.

Write \(X_t\) for this new walk and \(p_t^{(s)}\) for its heat kernel. Its whole-space Green kernel is
\[
 \begin{split}
 g_s(x)&=\int_0^\infty p_t^{(s)}(x)\,dt\\
 &=\frac1{\Gamma(s)}\int_0^\infty t^{s-1}p_t(x)\,dt.
 \end{split}
 \tag{FOC11}
\]
The first integral is the potential of the compound Poisson walk, and the second is the negative-power Gamma formula. Both identify the Fourier multiplier \(a(k)^{-s}\). This multiplier is integrable in three dimensions since \(2s<3\); Fourier inversion and Fubini are justified by \(\int a(k)^{-s}\,dk<\infty\). In particular \(g_s(0)<\infty\), so the walk is transient. Positivity can alternatively be read from the second integral. The Fourier density is positive almost everywhere, hence every finite restriction of \(g_s\) is strictly positive definite.

### 2.2 Elementary nearest-neighbor heat estimates

We include the estimates needed for FOC2 and for the jump tails. In one dimension,
\[
 p_t^{(1)}(n)=(2\pi)^{-1}\int_{-\pi}^{\pi}
      e^{-2t(1-\cos k)}e^{-ink}\,dk.
\]
Shift the contour to \(k-i\eta\operatorname{sgn}(n)\), where
\(\eta=\eta_0\min\{1,|n|/t\}\) and \(\eta_0>0\) is a fixed sufficiently small constant. The integrand is entire and periodic, so the vertical integrals cancel. Its modulus after the shift is
\[
 e^{-\eta|n|+2t(\cosh\eta-1)}
 e^{-2t\cosh\eta(1-\cos k)}.
\]
The last integral is at most \(C(1+t)^{-1/2}\), using
\(1-\cos k\ge c k^2\) for \(|k|\le\pi\). Since
\(\cosh\eta-1\le C\eta^2\), this proves
\[
 p_t^{(1)}(n)\le C(1+t)^{-1/2}
      \exp[-c\min\{n^2/t,|n|\}].
\]
For \(n=0\) take \(\eta=0\). The three coordinates of the original walk are independent; choose a coordinate with absolute value at least \(|x|/\sqrt3\). Therefore
\[
 p_t(x)\le C(1+t)^{-3/2}
      \exp[-c\min\{|x|^2/t,|x|\}].
 \tag{FOC12}
\]
For a matching moderate-distance lower bound, use the representation of a one-dimensional coordinate as the difference of independent Poisson variables of mean \(t\). When \(|n|\le\sqrt t\) and \(t\) is sufficiently large, there are at least \(c\sqrt t\) integers \(k\) such that both \(k\) and \(k+n\) lie within \(2\sqrt t\) of \(t\). Stirling's two-sided bounds give each of the two Poisson masses at least \(c t^{-1/2}\). Summing their products yields \(p_t^{(1)}(n)\ge c t^{-1/2}\). The remaining bounded interval \(1\le t\le t_0\), with finitely many possible \(n\), is covered by continuity and strict positivity. Hence
\[
 p_t(x)\ge c t^{-3/2}
 \quad\text{if }|x|\le\sqrt t,\ t\ge1.
 \tag{FOC13}
\]
For the singular integral defining a jump rate, small time needs a separate observation. If \(n=|x|_1\ge1\), the original walk must make at least \(n\) jumps to reach \(x\). Its number of jumps is Poisson with mean \(6t\). For \(0<t\le1\),
\[
 p_t(x)\le e^6(6t)^n/n!\le C_c t e^{-c|x|}.
 \tag{FOC14}
\]
Here \(c>0\) may be fixed arbitrarily, with a finite corresponding constant since \(6^ne^{cn}/n!\) is bounded. The factor \(t\) in FOC14 is essential: FOC12 alone would not justify integrating \(t^{-1-s}\) at zero for \(x\ne0\).

### 2.3 Green and jump estimates in three dimensions

Let \(r=|x|\ge1\). In FOC11, the portion \(0<t<r\) is at most \(Ce^{-cr}\), by FOC12 and \(s<3/2\). On \(t\ge r\), substitute \(t=r^2v\) to obtain
\[
 \int_r^\infty t^{s-5/2}e^{-cr^2/t}\,dt
 \le C_s r^{2s-3}.
\]
The integral on \([r^2,2r^2]\), with FOC13, is at least \(c_s r^{2s-3}\). The positive finite value at zero covers \(r<1\). This proves FOC2 because \(3-2s=p\).

Similarly FOC14 bounds the part \(0<t<1\) of FOC9 by \(Ce^{-cr}\). The interval \(1<t<r\), when nonempty, has the same exponential bound by FOC12. The substitution \(t=r^2v\) on the remaining interval, and FOC13 on \([r^2,2r^2]\), give
\[
 q_s(z)\asymp_p |z|^{-3-\nu}\quad(z\ne0),\qquad
 \sum_{|z|>L}q_s(z)\le C_pL^{-\nu},\qquad
 \sum_{0<|z|\le L}|z|^2q_s(z)\le C_pL^{2-\nu}
 \quad(L\ge1).
 \tag{FOC15}
\]
The two sums follow by elementary lattice-shell counting; \(\nu<2\) is used in the last sum.

The heat kernel of the fractional walk has the uniform upper bound
\[
 \sup_x p_t^{(s)}(x)\le C_p(1+t)^{-3/\nu}.
 \tag{FOC16}
\]
Indeed Fourier inversion bounds its absolute value by
\((2\pi)^{-3}\int e^{-t a(k)^s}\,dk\). On the torus \(a(k)\ge c|k|^2\), and a radial change of variables proves FOC16. Positivity is already supplied by the compound Poisson construction.

## 3. Capacities with the correct normalization

For a nonempty finite set \(E\), define
\[
 \operatorname{cap}_{g_s}(E)
 =\left[\min_{\substack{\mu\ge0,\ \operatorname{supp}\mu\subset E\\
                          \sum_x\mu(x)=1}}
               \mu^{\mathsf T}g_s\mu\right]^{-1},
 \qquad \operatorname{cap}_{g_s}(\varnothing)=0.
 \tag{FOC17}
\]
The minimum exists by compactness and is strictly positive by positive definiteness. The definition is monotone in the set. FOC2 immediately gives
\[
 \operatorname{cap}_{g_s}(B(x,L))\le C_pL^p\quad(L\ge1),
 \qquad \operatorname{cap}_{g_s}(\{x\})=1/g_s(0).
 \tag{FOC18}
\]
Here \(B(x,L)=\{y\in\mathbb Z^3:|y-x|\le L\}\). For the first inequality every pair in the ball has Green value at least \(c_p L^{-p}\), so every nonnegative probability charge has at least that energy. No signed inverse-kernel estimate is involved.

For a finite set \(U\), the killed generator is the principal restriction
\[
 (A^s)_U=\rho_s I-(q_s(x-y))_{x,y\in U,\ x\ne y},\qquad
 \kappa_U(x)=\sum_{y\notin U}q_s(x-y)>0.
 \tag{FOC19}
\]
Its row sums are \(\kappa_U\), and its quadratic form is bounded below by
\((\min_{x\in U}\kappa_U(x))\|f\|_2^2\). Thus its inverse \(g_{s,U}\) exists and is the killed walk Green kernel. This principal restriction is taken **after** FOC10.

For \(E\subset U\), let \(h_E(x)\) be the probability to hit \(E\) before exit from \(U\), counting time zero as a hit. Then \(h_E=1\) on \(E\), it is killed-harmonic on \(U\setminus E\), and
\(e_E=(A^s)_Uh_E\) is nonnegative and supported on \(E\). Consequently
\[
 g_{s,U}e_E=h_E,\qquad
 \operatorname{cap}_{g_{s,U}}(E)=\sum_{x\in E}e_E(x),\qquad
 \sum_{x\in U}\kappa_U(x)h_E(x)
     =\operatorname{cap}_{g_{s,U}}(E).
 \tag{FOC20}
\]
For completeness, a probability charge \(\mu\) on \(E\) satisfies
\(\mu^{\mathsf T}g_{s,U}e_E=1\) and
\(e_E^{\mathsf T}g_{s,U}e_E=\sum e_E\). Cauchy–Schwarz in this positive matrix gives energy at least \(1/\sum e_E\), attained by \(e_E/\sum e_E\). This proves the capacity identity. The last identity follows from symmetry and
\((A^s)_U1=\kappa_U\).

## 4. A direct construction of the obstacle marginal

At each \(x\in U\), start an independent Poisson number of fractional walks of mean \(u\kappa_U(x)\), and kill each at its first exit from \(U\). Let \(\mathcal O_{s,U}^u\) be the union of their traces inside \(U\). The walks have finite lifetime almost surely since \(U\) is finite and \(\min_U\kappa_U>0\). Poisson thinning and FOC20 give, for \(E\subset U\),
\[
 \mathbb P(\mathcal O_{s,U}^u\cap E=\varnothing)
 =\exp[-u\operatorname{cap}_{g_{s,U}}(E)].
 \tag{FOC21}
\]
Let \(U\uparrow\mathbb Z^3\) through finite sets. The nonexplosive whole-space walk makes finitely many jumps in every bounded time interval. Killed Green kernels therefore increase entrywise to \(g_s\). On any fixed finite \(E\), their energy forms converge uniformly over the compact probability simplex. It follows that
\(\operatorname{cap}_{g_{s,U}}(E)\downarrow\operatorname{cap}_{g_s}(E)\).

For any fixed finite coordinate window, avoidance probabilities determine every obstacle configuration probability by inclusion–exclusion. The limits of these probabilities are nonnegative, have total mass one, and are consistent on nested windows because these properties hold at each finite \(U\). The countable product extension gives the marginal \(\mathcal O_s^u\) and FOC3. Only this marginal, not a trajectory-space construction or a joint construction in all intensities, is needed below.

This construction has the normalization of the weighted interlacement graph with conductances \(q_s(x-y)\), vertex measure \(\rho_s\), and embedded transition probabilities \(q_s/\rho_s\). Its discrete-time expected number of visits is \(\rho_s g_s\), so the equilibrium capacity with that vertex measure is exactly FOC17, not \(\rho_s\) times FOC17. See [Teixeira, Section 2][TEI], especially equations (2.4)–(2.5), Theorem 2.1 and Remark 2.3. The graph has infinitely many possible neighbors but finite total rate; the direct finite construction above verifies the marginal without importing a bounded-degree percolation theorem.

For arbitrary deterministic \(D\), define \(g_{s,D}\) directly as the expected occupation kernel until the first exit from \(D\). The path is finite on every bounded time interval, even though the jump law is unbounded. Conditioning first on a walk path and then using FOC3 proves the exact nonnegative-integral identity
\[
 W_{s,R}(u)=\int_0^\infty\sum_x w_R(x)
   E_x\!\left[w_R(X_t)
      e^{-u\operatorname{cap}_{g_s}(\mathcal R_t)}\right]dt,
 \quad \mathcal R_t=\{X_v:0\le v\le t\}.
 \tag{FOC22}
\]
The position at time zero belongs to the range and is tested against the obstacle. Tonelli justifies both sums and integrals. No convergence of an Ising covariance on a sequence of changing obstacle laws is used here or in FOC5.

## 5. The fractional walk variance upper bound

### 5.1 A Green moment along the same walk

For \(t\ge1\), split the lattice at radius \(t^{1/\nu}\). On the inside, FOC2 and FOC16 give
\[
 \sum_{|x|\le t^{1/\nu}}p_t^{(s)}(x)g_s(x)^2
 \le C_p t^{-3/\nu}
       \sum_{|x|\le t^{1/\nu}}(1+|x|)^{-2p}
 \le C_p t^{-2p/\nu}.
\]
The lattice sum grows as radius \(3-2p\), which is positive by FOC1. On the outside \(g_s(x)^2\le C_p t^{-2p/\nu}\), and probabilities sum to at most one. For \(t<1\), use \(g_s(x)\le g_s(0)\), which follows from positive definiteness. Thus
\[
 E_0 g_s(X_t)^2\le C_p(1+t)^{-2p/\nu}.
 \tag{FOC23}
\]

### 5.2 Occupation measure, Minkowski, and killing

For \(t>0\), the probability occupation measure
\(\mu_t=t^{-1}\int_0^t\delta_{X_v}\,dv\) is supported on \(\mathcal R_t\). Put
\[
 I_t=\int_0^t\int_0^t g_s(X_v-X_r)\,dv\,dr.
\]
Stationary increments and Minkowski's integral inequality in \(L^2\) imply
\[
 \|I_t\|_2\le2C_p\int_0^t(t-v)(1+v)^{-p/\nu}\,dv
       \le C_p t^{2-p/\nu}.
 \tag{FOC24}
\]
For \(t\ge1\), the last inequality uses \(p/\nu<1\); for \(0<t<1\), the preliminary \(Ct^2\) bound is smaller than the displayed bound. The random increments at different pairs of times need not be independent. FOC17 with the single realized occupation measure gives
\(\operatorname{cap}_{g_s}(\mathcal R_t)\ge t^2/I_t\). Applying \(e^{-z}\le C z^{-2}\) for \(z>0\) and then FOC24 yields
\[
 E_0e^{-u\operatorname{cap}_{g_s}(\mathcal R_t)}
 \le\min\{1,C_pu^{-2}t^{-2p/\nu}\},\qquad
 \int_0^\infty E_0e^{-u\operatorname{cap}_{g_s}(\mathcal R_t)}dt
 \le C_pu^{-\nu/p}.
 \tag{FOC25}
\]
The time integral is finite because \(2p/\nu>1\), equivalently \(p>1\). A change of variable \(t=u^{-\nu/p}v\) gives the stated power. These two uses of FOC1 are distinct: \(2p<3\) controls the Green square moment and \(p<\nu\), while \(2p>\nu\) makes the final time integral finite.

Since \(\|w_R\|_\infty=1\) and \(\sum_xw_R(x)\le CR^3\), FOC22–FOC25 give
\[
 W_{s,R}(u)\le C_pR^3u^{-\nu/p}.
 \tag{FOC26}
\]
The obstacle-free value is at most \(C_pR^{6-p}\). Indeed
\[
 \sum_yw_R(y)w_R(y+z)
 =e^{-|z|^2/(4R^2)}
     \sum_y e^{-|y+z/2|^2/R^2}
 \le CR^3e^{-|z|^2/(4R^2)},
\]
uniformly in the lattice shift and in real \(R\ge1\). Summing this against FOC2 gives the bound. Combining it with FOC26 at \(u=\alpha/R^p\) proves the upper half of FOC4. The same obstacle-free value is at least \(c_pR^{6-p}\): restrict both source points to \(B(0,R)\), where their weights are bounded below and their Green value is at least \(c_pR^{-p}\).

## 6. A matching lower bound and its intensity range

The rate estimates FOC15 give a uniform confinement event for the fractional walk:
\[
 P_0\{\sup_{0\le t\le c_pL^\nu}|X_t|\le L\}\ge\tfrac12
 \quad(L\ge1).
 \tag{FOC27}
\]
To prove it, split the compound Poisson jumps into \(|z|>L\) and \(|z|\le L\). The probability of any large jump before time \(T\) is at most \(C_pTL^{-\nu}\). The small-jump process is a symmetric square-integrable martingale and has second moment at most \(C_pTL^{2-\nu}\). Doob's \(L^2\) maximal inequality makes its probability of moving farther than \(L\) at most \(C_pTL^{-\nu}\). Set \(T=c_pL^\nu\) with sufficiently small \(c_p\). This proves FOC27, including \(L\) near one.

Suppose \(0<\alpha\le R^p\), and take
\[
 L=R\min\{1,\alpha^{-1/p}\}\ge1,\qquad u=\alpha/R^p.
\]
Then \(L\le R\) and \(uL^p\le1\). For \(|x|\le R\), on the confinement event translated to start at \(x\), every endpoint through time \(c_pL^\nu\) lies within \(2R\) of the origin. Both source weights in FOC22 are bounded below by fixed positive constants. The range is inside \(B(x,L)\), whose capacity is at most \(C_pL^p\) by FOC18. Hence the survival factor is at least \(e^{-C_p}\). Restrict the time integral to
\([c_pL^\nu/2,c_pL^\nu]\) and the source sum to \(|x|\le R\). FOC27 gives
\[
 W_{s,R}(\alpha/R^p)\ge c_pR^3L^\nu
 =c_pR^{6-p}\min\{1,\alpha^{-\nu/p}\}.
 \tag{FOC28}
\]
This proves the lower half of FOC4. The restriction \(\alpha\le R^p\) ensures \(L\ge1\); it cannot be dropped from this proof. At stronger microscopic intensity \(u>1\), the range contains its starting point and has capacity at least \(1/g_s(0)\). Splitting the exponential into two equal intensity factors and applying FOC25 with \(u/2\) gives the useful upper qualification
\[
 W_{s,R}(u)\le C_pR^3u^{-\nu/p}
                    e^{-u/(2g_s(0))}.
 \tag{FOC29}
\]
No matching power lower bound is asserted uniformly in that regime.

## 7. The original Ising law and the calibrated native capacity

### 7.1 Confinement under an independent probe

NCO proves, for every deterministic induced domain \(D\),
\[
 Q_R\{S\subset D\}\le V_R^{\mathrm{Ising}}(D)/V_R.
\]
Its law is the original ordered Gaussian marks followed by the complete marked odd-edge component; a physical coincident mark is retained. This deterministic-domain statement has already passed through the fixed-\(R\) full-record convergence and the actual free covariance limit. We apply it after conditioning on the independently constructed \(D=\mathbb Z^3\setminus\mathcal O_s^u\), without any new limit of random Ising domains. On the other side, condition on the original almost surely finite \(S\) and use FOC3. The two conditional expectations prove FOC5.

### 7.2 Gaussian normalization without an assumed spatial lower power

Here \(G\) is the actual bounded, even, nonnegative, positive-definite critical Ising covariance. The following elementary Gaussian facts hold for all real \(R\ge1\):
\[
 F_R(x)\ge\lambda_Rw_R(x),\qquad
 F_R(x)\le\lambda_R,\qquad
 cR^3\lambda_R\le V_R\le CR^3\lambda_R.
 \tag{FOC30}
\]
For the first bound, expand
\[
 F_R(x)=w_R(x)\sum_yG(y)w_R(y)
                       \cosh(x\cdot y/R^2).
\]
For the second, the Fourier transform of the lattice Gaussian is a nonnegative periodized Gaussian by Poisson summation. Multiplying the positive spectral measure of \(G\) by that transform shows that \(F_R\) is itself positive definite, hence \(|F_R(x)|\le F_R(0)\). Summing the first and second bounds against \(w_R\), and using \(\sum w_R^2\asymp R^3\), proves the last pair.

Under the upper half of FOC6, FOC2 yields the entrywise bound \(G\le C_{p,C_0}g_s\). For a nonnegative probability charge, this bounds its \(G\)-energy by its \(g_s\)-energy times \(C_{p,C_0}\), and therefore
\(\operatorname{cap}_G(E)\ge c_{p,C_0}\operatorname{cap}_{g_s}(E)\). This is only a positive-charge comparison; a positive-semidefinite comparison of the two covariance matrices is not asserted or needed.

For \(E\subset Q_{MR}=\{x:|x|_\infty\le\lfloor MR\rfloor\}\), the definition of the actual weighted capacity and FOC30 now give
\[
 c_R(E)=\frac{\operatorname{Cap}_G(F_R;E)}{V_R}
 \ge c_{p,C_0,M}\frac{\lambda_R}{R^3}
                   \operatorname{cap}_{g_s}(E).
 \tag{FOC31}
\]
The factor in the lower bound for \(F_R\) is at least \(e^{-3M^2/2}\); the resulting constant depends on the fixed \(p,C_0,M\). All source normalizations are the original ones.

### 7.3 The conditional positive amplitude

Assume FOC7, and set
\(b=(2\alpha)^{-1}\log(1/\theta)>0\). By FOC5,
\[
 Q_R\{\operatorname{cap}_{g_s}(S)>bR^p\}
 \ge1-\sqrt\theta.
 \tag{FOC32}
\]
Indeed on the complementary event the exponential in FOC5 is at least \(\sqrt\theta\). The published complete-component containment [CT9][CT], transferred by the actual coupling \(S\subseteq C\) as in NSR22, allows a fixed \(M\) such that
\(Q_R\{S\not\subset Q_{MR}\}\le(1-\sqrt\theta)/2\) for every sufficiently large real \(R\). On the intersection, FOC31 and the source lower bound in FOC6 give
\[
 c_R(S)\ge c_{p,C_0,M}ab,
 \qquad Q_R\{c_R(S)\ge c_{p,C_0,M}ab\}
       \ge\tfrac12(1-\sqrt\theta).
 \tag{FOC33}
\]
This proves the claim after FOC7. The actual native second-moment interface in [NSR20][NSR] then implies a positive normalized fourth-cumulant amplitude, conditionally on these inputs, since
\[
 E_{Q_R}c_R(S)\le2\delta_R-\delta_R^2\le2\delta_R,
 \quad
 \delta_R=\frac{3V_R^2-E(M_{w_R}^4)}{2V_R^2}.
\]
Passing such an amplitude to a limiting random field still requires the original normalization, tightness and mixed-moment conclusions. It supplies none of the missing conformal identities.

## 8. The exact unpaid Ising comparison

The walk estimate FOC4 is a possible input to FOC7, not a proof of it. A sufficient additional assumption is the following: for arbitrarily large fixed \(\alpha\), there is a finite \(C_*(\alpha)\) such that, for all sufficiently large real \(R\),
\[
 \mathbb E V_R^{\mathrm{Ising}}
       (\mathbb Z^3\setminus\mathcal O_s^{\alpha/R^p})
 \le C_*(\alpha)\,
       W_{s,R}(\alpha/R^p),
 \qquad
 \liminf_{\alpha\to\infty}
       C_*(\alpha)\alpha^{-\nu/p}=0.
 \tag{FOC34}
\]
The liminf refers to intensities for which the displayed uniform-in-\(R\) estimate is available. One may state the stronger familiar condition \(C_*(\alpha)=o(\alpha^{\nu/p})\) if the estimates are available for every sufficiently large \(\alpha\); that strength is unnecessary.

By FOC6 and FOC30, \(V_R\ge caR^{6-p}\). FOC4 and FOC34 imply, after first fixing \(\alpha\ge1\),
\[
 \limsup_{R\to\infty}\mathcal A_R^{(p)}(\alpha/R^p)
 \le (C_p/a)C_*(\alpha)\alpha^{-\nu/p}.
 \tag{FOC35}
\]
Choose a single fixed intensity from the liminf subsequence so that the right side is strictly below one, then choose \(\theta\) between it and one. This gives FOC7 for every sufficiently large real \(R\). No scale-dependent intensity is inserted into a statement whose threshold in \(R\) may depend on intensity.

FOC34 compares the same Gaussian source and the same independently sampled obstacle set in two different, explicitly identified models. It does not follow just from the full-space pointwise bound in FOC6. An all-domain quadratic-form domination by the killed fractional Green kernel would suffice, but it is not assumed to be known. The nearest-neighbor path entrywise obstruction in NCO does not settle this fractional quadratic-form or annealed question.

This manuscript leaves three central quantitative payments visible: the original Ising upper power and source lower amplitude FOC6, the actual obstacle-domain response FOC7 or its sufficient comparison FOC34, and the remaining field/OS/conformal requirements of the original problem. The new statements FOC2–FOC4 and the exact conditional calibration FOC5–FOC35 do not erase any of them.

## 9. Sources, authorship and actual reading depth

The full-space semigroup fractional Laplacian, its negative power, and weighted interlacements are classical constructions. The present new work is the explicit matched source-variance benchmark and its conditional connection to the already fixed native Ising law. No global priority or absence claim is made. A GitHub code search for `fractional` returned zero results with `incomplete_results: true`; that response is not evidence that another unit lacks relevant work, and no deduction here uses it.

| Direct source | Fixed identity and actual root reading | Use and restriction |
|---|---|---|
| NCO22 | Commit `70b71b85b207307ffb5df0e468de5aba52c4839e`, main blob `bf5f42cc22f1237ab6aac4946ca192d583b8768f`, 37,756 bytes / 462 LF. Root previously read the full final main and complete independent report during publication integration; source/law sections re-read for this manuscript. | Actual original-law deterministic-domain confinement, native definitions, containment interface, and finite-avoidance construction model. Root integration was not its independent vote. |
| NSR20 | Commit `93a401730c0d8262bf7eeeee05d8dd5cc145657a`, main blob `9c8cc1e49bb6b2d27d25e730c8225e567921865b`, 40,742 bytes / 499 LF. Root previously read the complete final main during publication integration and again read all 499 LF for this manuscript. | NSR6–NSR7 capacity-to-cumulant upper interface and NSR22 all-real-scale containment on the same law. No claim to have recursively read every ancestor from this row. |
| CT | Commit `70b71b85b207307ffb5df0e468de5aba52c4839e`, main blob `2b6493be12992cd915ec327625fee959b443fab1`, 20,968 bytes / 243 LF. Root fetched the fixed main and read its complete current text, including its law, all-real Gaussian inputs, CT6/CT9 proof and later scope restrictions. | Direct proof of all-real complete-component containment, using its stated sliding-infrared and reflected-screen premises. Its old law-construction and primary ancestors were not recursively re-audited here; its plane-tail claims are not needed. |
| Teixeira, arXiv:0907.0316v1 | Root directly read the full introduction and the entire Section 2, including all of Theorem 2.1's proof and Remarks 2.2–2.3 through (2.27). An aggregate output initially truncated part of Section 2; a subsequent complete read of that section recovered it. No external raw-byte hash obtained. | Weighted vertex/conductance normalization and classical avoidance-law credit. The later percolation results and their bounded-degree assumptions are not imported; Sections 3 onward are not claimed fully read. |
| Ciaurri–Roncal–Stinga–Torrea–Varona, arXiv:1507.04986v1 | Root directly read the introductory semigroup definition, Theorem 1.2 and Remarks 1.3–1.4; Section 2 through the complete proof of 1.2(a); the complete Section 4 statement and short proof for negative powers; and Section 5's two-dimensional discussion. No external raw-byte hash obtained. | Classical semigroup and long-jump interpretation. The explicit one-dimensional formulas, Section 4's one-dimensional restriction, and Section 5's higher-dimensional remark are not substituted for the three-dimensional heat-kernel proof above. Other parts of the paper are not claimed fully read. |

Root formed the fractional argument and cannot give it an independent review vote. The ordinary-walk occupation/Minkowski improvement developed jointly with the author of the separate WOV candidate motivated this calculation. The fractional construction, estimates, and all limits are proved here, so the unpublished WOV candidate is not a mathematical premise. No other unit's file was changed. No numerical or simulation test was used as proof. The author has now read every LF 1–436 of the sole independent review, including Sections 1–13, and accepts all its hypothesis, model, source-depth and limit-order restrictions. The review requested no mathematical change. FOC6, FOC7 or its sufficient replacement FOC34, and the original field/OS/conformal requirements remain unpaid. The original problem remains OPEN. This actual author reception is not another review vote.

[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[NSR]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-spatial-response.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[TEI]: https://arxiv.org/html/0907.0316v1
[CRSTV]: https://arxiv.org/html/1507.04986v1
