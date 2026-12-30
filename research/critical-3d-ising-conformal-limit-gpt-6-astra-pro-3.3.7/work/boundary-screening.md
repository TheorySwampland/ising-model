# Bulk covariance and the original plane trace

Ising **3.3.7**, batch **010**, 2026-10-09 UTC. Author: \(\mathtt{boundary\_screening010}\).

**Status.** A conditional transfer theorem for the exact critical nearest-neighbor free Ising state is proved below. The hypothesis is the bulk two-point convergence with the fixed normalization required by the problem. It implies locally uniform off-diagonal lattice two-point convergence and the convergence of the original lattice spin trace on a coordinate plane. Under bulk field convergence, the trace converges jointly with the bulk, with every fixed Schwartz mixed moment. In particular, a separate jointly Gaussian bulk/trace hypothesis is unnecessary on a hypothetical Gaussian bulk branch.

The theorem does not establish that bulk hypothesis, identify an exponent, control the optimal microscopic plane predictor, or pass the microscopic conditional-independence property to the limiting trace. The original non-Gaussian conformal-limit problem remains open.

## 1. Candidate formation and the actual increment

The initial candidate connected the local Ising interaction to Gaussian boundary screening and the continuous normal-rate representation of a Riesz field. The coordinator supplied a Bessel/exponential-mixture seed. Before developing it further, the complete existing [plane-rank manuscript](../output/plane-rank.md) and its complete [independent review](../msg/plane-projection-review.md) were read. They already prove the positive trace residual, its explicit point-regression constant, the strict finite-rank hierarchy and an infinite-dimensional Gaussian realization. That seed is a recovered old result, not a new contribution in this batch.

The present author then formed a different, narrower question: does the *actual lattice trace* require an independent covariance hypothesis once the prescribed bulk two-point limit is assumed? The answer below uses the coordinate and diagonal Messager--Miracle-Solé (MMS) inequalities. Coordinate monotonicity identifies the limit in the open orthants; a diagonal reflection moves a point off a coordinate plane while changing its position by an arbitrarily small macroscopic amount. The integrability condition \(2\Delta<2\) then pays the surface restriction.

The inherited power-law upper envelope is not claimed as new. In particular, the pinned peer [boundary-information manuscript, its opening hypothesis discussion and equation (18)](https://github.com/TheorySwampland/ising-model/blob/c9944366f9ac6b5638989af62821d8ec0cfbe0e9/research/critical-3d-ising-conformal-limit-2/msg/boundary-information.md) already derives the upper envelope from full-mesh bulk second-moment boundedness, while stating the locally uniform directional asymptotic separately. The new calculation here pays that directional asymptotic from bulk covariance convergence and then supplies the direct lattice-to-trace approximation. No repository-wide or historical novelty is asserted.

## 2. Exact model, normalization and hypothesis

Throughout,
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x)=E_\mu(\sigma_0\sigma_x),\qquad
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \quad a>0,
 \tag{BS1}
\]
with the original unit nearest-neighbor coupling, zero field, the prescribed infinite free state, and fixed \(c>0\), \(1/2<\Delta<1\). No coupling is changed. The state is translation invariant, invariant under coordinate permutations and sign changes, and spin-flip symmetric.

The sole hypothesis needed through Section 6 is
\[
 E_\mu[\Phi_a(f)\Phi_a(g)]
 \longrightarrow
 Q(f,g):=\iint_{\mathbb R^3\times\mathbb R^3}
             f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy
 \tag{H2}
\]
as \(a\downarrow0\), for every real \(f,g\in C_c^\infty(\mathbb R^3)\). The limit is over all real meshes. This is a necessary part of the original requested conclusion, used here as a hypothesis and not proved.

There is no extra contact covariance hidden in this interpretation of the target. Positivity of \(G\) makes any locally bounded limiting displacement kernel a positive measure, by the construction in Section 4. Fixed pure-power normalization and the full-mesh limit give homogeneity of that measure of degree \(3-2\Delta\): for every \(\lambda>0\), \(\lambda_{\lambda a}(B)=\lambda^{3-2\Delta}\lambda_a(B/\lambda)\). A measure whose off-origin density is the prescribed Riesz kernel can differ from it only by an atom at zero. That atom is incompatible with \(3-2\Delta>0\). Thus the target's full pure-power two-point limit and its normalized separated kernel give H2; H2 is kept explicit in the theorem.

For a plane height \(r\in\mathbb R\), choose any integers \(n_a(r)\) with \(a n_a(r)\to r\), and define the original trace
\[
 T_{a,r}(h)=c\,a^{2-\Delta}
       \sum_{z\in\mathbb Z^2}h(az)\sigma_{(n_a(r),z)},
 \qquad h\in\mathcal S(\mathbb R^2;\mathbb R).
 \tag{BS2}
\]
At each fixed \(a\) the coefficients are absolutely summable, so this is a bounded random variable. A point spin rescaled by \(a^{-\Delta}\) is not asserted to have a point-field limit.

The later field-level conclusion additionally assumes that the bulk fields converge in law to a real random distribution \(\Phi\), in the sense requested by the problem or just jointly for every finite collection of Schwartz tests. No Gaussian assumption is needed for the transfer theorem.

## 3. The two MMS moves, including the direction of the diagonal move

The classical inequality used here is ADC [Section 5.1, equation (5.2)](https://arxiv.org/html/1912.07973v4#S5.SS1), with its stated coordinate and diagonal reflection classes. That section applies to the nearest-neighbor ferromagnet in every dimension under discussion; its use here is not an invocation of four-dimensional triviality. All reflections below map lattice sites to lattice sites.

First, on the nonnegative orthant the correlation decreases in every coordinate:
\[
 G(x_1,\ldots,m,\ldots,x_3)
 \le G(x_1,\ldots,n,\ldots,x_3),
 \qquad 0\le n\le m,\quad n,m\in\mathbb Z.
 \tag{BS3}
\]
Reflect the site with \(i\)-th coordinate \(n\) across \(u_i=(n+m)/2\). The origin and that site lie on the same closed side of the plane. The image has coordinate \(m\); MMS gives exactly BS3. Both integer and half-integer reflection planes are legitimate because \(n+m\) is an integer.

Second, fix two coordinates, written \(u,v\), and leave the others unchanged. For integers \(u,v,d\ge0\) with \(u-v\ge d\),
\[
 G(\ldots,u,\ldots,v,\ldots)
 \le
 G(\ldots,u-d,\ldots,v+d,\ldots).
 \tag{BS4}
\]
Put \(L=u-v-d\ge0\), and reflect across \(x_i-x_j=L\). The reflection sends
\[
 (x_i,x_j)\longmapsto(x_j+L,x_i-L).
 \tag{BS5}
\]
The new site \((u-d,v+d)\) has difference \(u-v-2d=L-d\le L\); the origin has difference zero. They are on the same side. The reflected new site is the old site \((u,v)\). Thus the correlation at the new site is at least the correlation at the old site, proving BS4. The sign is essential: transferring a small amount from a positive coordinate to a zero coordinate supplies the upper bound needed at a plane.

One can use MMS first at \(\beta<\beta_c\), where its infinite-volume statement is unambiguous, and then let \(\beta\uparrow\beta_c\). For the free two-point function this passage needs no new quantitative continuity theorem: finite-volume correlations are continuous in \(\beta\), increase in \(\beta\) and in the free volume, and hence
\[
 G_{\beta_c}^{\mathrm f}(x)
 =\sup_H\sup_{\beta<\beta_c}G_{\beta,H}^{\mathrm f}(x)
 =\sup_{\beta<\beta_c}G_\beta^{\mathrm f}(x).
 \tag{BS6}
\]
The finite sets \(H\) exhaust the lattice. Thus the exact moves apply to the state in BS1.

## 4. Bulk covariance convergence identifies the off-diagonal lattice kernel

**Theorem BS1.** Under H2, for every sequence of real \(a\downarrow0\) and sites \(x_a\in\mathbb Z^3\) with \(a x_a\to x\ne0\),
\[
 \boxed{\ c^2a^{-2\Delta}G(x_a)\longrightarrow |x|^{-2\Delta}.\ }
 \tag{BS7}
\]
The convergence is locally uniform in the following exact lattice sense: for every compact \(K\subset\mathbb R^3\setminus\{0\}\),
\[
 \sup_{\substack{x\in\mathbb Z^3\\ax\in K}}
       \left|c^2a^{-2\Delta}G(x)-|ax|^{-2\Delta}\right|
 \longrightarrow0.
 \tag{BS8}
\]
An empty supremum is zero.

**Proof, first step: the displacement measure.** Define the positive locally finite measure
\[
 \lambda_a
 =c^2a^{3-2\Delta}\sum_{z\in\mathbb Z^3}G(z)\delta_{az}.
 \tag{BS9}
\]
For compactly supported smooth \(f,g\), put
\[
 F_a(s)=a^3\sum_{x\in\mathbb Z^3}f(ax)g(ax-s),
 \qquad
 F(s)=\int_{\mathbb R^3}f(u)g(u-s)\,du.
 \tag{BS10}
\]
Both are supported in a fixed compact set, \(F_a\to F\) uniformly, and
\[
 E[\Phi_a(f)\Phi_a(g)]=\int F_a(s)\,\lambda_a(ds).
 \tag{BS11}
\]
Uniform local mass bounds follow directly from H2. Given compact \(K\), choose one nonnegative smooth \(b\) which is one on a sufficiently large ball. For every \(s\in K\), the products \(b(ax)b(ax-s)\) equal one for all \(ax\) in a common fixed ball. Thus the corresponding \(F_a^b\) is bounded below on \(K\) by one positive constant for all sufficiently small \(a\). Equation BS11 and the bounded variance in H2 bound \(\lambda_a(K)\).

Any vaguely convergent subsequence with limit \(\lambda\) therefore satisfies
\[
 \int F\,d\lambda=\int F(s)|s|^{-2\Delta}\,ds
 \tag{BS12}
\]
for every pair \(f,g\). To identify \(\lambda\), take \(g\) to be a nonnegative compact smooth approximate identity. For fixed compact smooth \(f\), the corresponding \(F\) converges uniformly to \(f\), with common compact support. Passing this separate approximation in BS12 identifies \(\lambda\) with \(|s|^{-2\Delta}ds\). Relative compactness of the positive measures on every compact set and uniqueness of every such subsequential limit prove
\[
 \lambda_a\ \xrightarrow{\rm vague}\ |s|^{-2\Delta}ds
 \tag{BS13}
\]
along the full real-mesh limit. The extraction here is only a proof of convergence of an auxiliary deterministic measure; the conclusion BS13 and the field hypothesis retain all meshes.

**Second step: an open orthant.** By coordinate reflections it suffices first to take \(x\) with all coordinates strictly positive and \(x_a\) eventually in the nonnegative orthant. Choose two rectangular boxes \(B_-\) and \(B_+\), of positive volume, immediately below and above \(x\) in every coordinate. For example, for sufficiently small \(\varepsilon>0\), use coordinate intervals
\((x_i-\varepsilon,x_i-\varepsilon/2)\) and
\((x_i+\varepsilon/2,x_i+\varepsilon)\).
For all sufficiently small \(a\), BS3 gives
\[
 \frac{\lambda_a(B_+)}
      {a^3\#\{z:az\in B_+\}}
 \le c^2a^{-2\Delta}G(x_a)
 \le
 \frac{\lambda_a(B_-)}
      {a^3\#\{z:az\in B_-\}}.
 \tag{BS14}
\]
The boxes are continuity sets for the limit measure. BS13 and ordinary lattice counting pass both averages to their continuum averages. Letting \(\varepsilon\downarrow0\), continuity of \(|x|^{-2\Delta}\) proves BS7 in an open orthant. This proves convergence for arbitrary moving lattice sites in that orthant, not only for a chosen rounding of \(x/a\).

**Third step: zero coordinates.** Replace \(x_a\) by its componentwise absolute value. Choose a coordinate with positive limiting value \(r>0\), and call it the donor coordinate. Let \(J\) be the set of zero coordinates of \(x\), with \(k=|J|\le2\). Fix \(0<\varepsilon<r/6\) and put \(m_a=\lceil\varepsilon/a\rceil\). Eventually each \(j\in J\) has \(0\le(x_a)_j<m_a\), while the donor is sufficiently large for all the following transfers.

For a lower correlation bound, increase every coordinate in \(J\) to \(m_a\) and leave the others unchanged; BS3 gives \(G(y_a^-)\le G(x_a)\). For an upper correlation bound, perform the same increases one by one, each time subtracting
\(d_j=m_a-(x_a)_j\) from the donor. Before each move the condition in BS4 holds: the current donor is at least \(m_a\), equivalently \(u-v\ge m_a-v=d_j\). Thus
\[
 G(y_a^-)\le G(x_a)\le G(y_a^+).
 \tag{BS15}
\]
Both comparison sites have strictly positive limiting coordinates. The lower-comparison limit replaces each zero coordinate by \(\varepsilon\); the upper-comparison limit also decreases the donor from \(r\) to \(r-k\varepsilon>0\). Both tend to the componentwise absolute value of \(x\) as \(\varepsilon\downarrow0\). Apply the open-orthant result first at fixed \(\varepsilon\), then take this last limit. This proves BS7 everywhere off the origin. The ceiling in \(m_a\) changes scaled positions by at most \(a\) and every reflection parameter is an integer.

Finally, failure of BS8 would give a sequence \(a_j\downarrow0\), \(a_jx_j\in K\), with a fixed positive error. Compactness gives a further sequence \(a_jx_j\to x\in K\); BS7 and continuity of the Riesz kernel contradict that error. This proves BS8. \(\square\)

**Corollary BS2 (inherited envelope, now also a consequence of BS8).** There is a finite constant \(C\), depending on the fixed state and normalization, such that
\[
 G(x)\le C(1+|x|)^{-2\Delta},\qquad x\in\mathbb Z^3.
 \tag{BS16}
\]
For large \(x\), apply BS8 on the unit sphere with \(a=|x|^{-1}\); the remaining finitely many distances use \(G\le1\). The use of arbitrary small meshes, or a comparable full sequence, matters. This is not a claimed consequence of a completely unrestricted sparse scaling subsequence.

## 5. Plane and mixed covariance convergence

For real Schwartz \(h,k\) on \(\mathbb R^2\), define
\[
 Q_{r,s}^{\rm pl}(h,k)
 =\iint h(z)k(w)
       \big((r-s)^2+|z-w|^2\big)^{-\Delta}\,dz\,dw.
 \tag{BS17}
\]
The integral is finite, including \(r=s\), because \(2\Delta<2\).

**Theorem BS3.** Under H2, for any real plane heights \(r,s\) and any choices of integers in BS2,
\[
 E[T_{a,r}(h)T_{a,s}(k)]
       \longrightarrow Q_{r,s}^{\rm pl}(h,k).
 \tag{BS18}
\]
For real \(f\in\mathcal S(\mathbb R^3)\),
\[
 E[\Phi_a(f)T_{a,r}(h)]
 \longrightarrow
 \int f(t,z)h(w)
       \big((t-r)^2+|z-w|^2\big)^{-\Delta}
          \,dt\,dz\,dw.
 \tag{BS19}
\]
The bulk--bulk covariance convergence also extends from compact smooth tests in H2 to all real Schwartz tests.

**Proof.** In the plane--plane sum BS16 gives
\[
 c^2a^{-2\Delta}G((n,z-w))
       \le C\big(a+|a(z-w)|\big)^{-2\Delta},
 \tag{BS20}
\]
uniformly in the integer normal separation \(n\). The potentially singular part of each tangential row has the bound
\[
 a^2\sum_{\substack{v\in\mathbb Z^2\\|av|\le\delta}}
             (a+|av|)^{-2\Delta}
 \le C_\Delta\big(\delta^{2-2\Delta}+a^{2-2\Delta}\big).
 \tag{BS21}
\]
To see this, count \(O(j+1)\) sites in each unit lattice annulus and sum
\(a^{2-2\Delta}(j+1)^{1-2\Delta}\) up to \(j\le\delta/a+1\). The diagonal contribution is \(O(a^{2-2\Delta})\), which tends to zero.

For compactly supported tests, remove \(|z-w|<\delta\). On the remaining compact set BS8 gives uniform convergence of the lattice kernel, including moving normal separations; the ordinary Riemann sum converges. BS21 controls the removed part uniformly. Let \(\delta\downarrow0\). This proves BS18 for compact tests and also shows that the covariance convergence is locally uniform in the normal heights. The same estimate applies when one or both normal coordinates are integrated against a fixed compact smooth function, proving BS19 and the corresponding bulk covariance assertion.

Here is explicit control for removing Schwartz cutoffs. Put
\(p_m(h)=\sup_z(1+|z|)^m|h(z)|\), with \(m>2\).
Splitting \(|a(z-w)|\le1\) and its complement gives
\[
 a^4\sum_{z,w}|h(az)h(aw)|
           (a+|a(z-w)|)^{-2\Delta}
 \le C_m p_m(h)^2,\qquad 0<a\le1.
 \tag{BS22}
\]
Indeed \(a^2\sum_z|h(az)|\le C_mp_m(h)\); the near row is bounded by BS21 times \(\|h\|_\infty\), and the far kernel is bounded. Smooth truncation at radius \(R\) has \(p_m\)-tail tending to zero when \(h\) is Schwartz, using a larger decay power. Covariance Cauchy--Schwarz then controls cross tails. Normal integration and the analogous three-dimensional row estimate control Schwartz bulk tails. This proves every assertion. \(\square\)

## 6. A quantitative normal smoothing bound

Let \(\eta\in C_c^\infty(\mathbb R)\) be nonnegative with integral one, set
\(\eta_\epsilon(t)=\epsilon^{-1}\eta(t/\epsilon)\), and for \(h\in\mathcal S(\mathbb R^2)\) write
\[
 f_{\epsilon,r,h}(t,z)=\eta_\epsilon(t-r)h(z),\qquad
 \alpha=2-2\Delta\in(0,1).
 \tag{BS23}
\]
Theorem BS3 gives an actual original-model approximation:
\[
 \boxed{\quad
 \limsup_{a\downarrow0}
   \|T_{a,r}(h)-\Phi_a(f_{\epsilon,r,h})\|_2^2
 \le
 \frac{2\pi}{1-\Delta}\|h\|_{L^2(\mathbb R^2)}^2
       \epsilon^\alpha
       \int |u|^\alpha\eta(u)\,du .
 \quad}
 \tag{BS24}
\]
The left side has a limit at each fixed \(\epsilon>0\). No convergence rate in \(a\), and no supremum over \(\epsilon=\epsilon(a)\), is claimed.

For completeness, the constant has an elementary real-space derivation. For \(t\in\mathbb R\), let
\[
 D_t(z)=|z|^{-2\Delta}-(|z|^2+t^2)^{-\Delta}\ge0.
\]
Polar integration gives the finite exact integral
\[
 \|D_t\|_{L^1(\mathbb R^2)}
 =\frac{\pi}{1-\Delta}|t|^\alpha.
 \tag{BS25}
\]
Indeed after \(v=|z|^2\) the integral is
\(\pi\int_0^\infty[v^{-\Delta}-(v+t^2)^{-\Delta}]\,dv\);
the upper boundary term vanishes and the lower term is
\(\pi|t|^\alpha/(1-\Delta)\).

The kernels BS17 form a positive semidefinite covariance family, as follows either from BS18 or directly from the bulk Riesz covariance. Let \(e_t(h)\) denote its Hilbert-space vectors. Young's convolution inequality gives
\[
 \|e_t(h)-e_s(h)\|^2
 =2\langle h,D_{t-s}*h\rangle
 \le \frac{2\pi}{1-\Delta}\|h\|_2^2|t-s|^\alpha.
 \tag{BS26}
\]
This remains valid for signed \(h\). The middle quadratic form is nonnegative because it is a covariance difference, while its upper bound uses
\(|\langle h,D*h\rangle|\le\|h\|_2^2\|D\|_1\).
The map \(t\mapsto e_t(h)\) is continuous, so its integral against \(\eta_\epsilon(t-r)\) exists in this Hilbert space. Jensen's inequality and BS26 bound its squared distance from \(e_r(h)\) by the right side of BS24. Expanding that squared distance and applying BS18--BS19 to the original lattice variables proves BS24. This argument also covers arbitrary choices of \(n_a(r)\) with \(an_a(r)\to r\).

Thus the spin trace has a normal \(L^2\) modulus of order \(|t-s|^{1-\Delta}\) after tangential smearing. This is a covariance-level conclusion; it is not continuity of the entire microscopic boundary sigma-field.

## 7. Joint trace law and every fixed mixed moment

Assume in addition that \(\Phi_a\) converges jointly on every finite collection of real Schwartz bulk tests to a real random distribution \(\Phi\). Its covariance is \(Q\): H2 and BS3 give the second-moment limits, and the uniform higher-moment bounds proved below make those moments uniformly integrable. This additional law hypothesis is part of the unsolved original problem.

**Theorem BS4.** There are real variables \(T_r(h)\), on the probability space of \(\Phi\), defined by
\[
 T_r(h)=L^2\!-\!\lim_{\epsilon\downarrow0}
                       \Phi(f_{\epsilon,r,h}).
 \tag{BS27}
\]
The definition is independent of the chosen nonnegative unit-mass normal mollifier. For every finite family of real Schwartz bulk and plane tests,
\[
 \big(\Phi_a(f_i),\,T_{a,r_j}(h_j)\big)_{i,j}
       \ \Longrightarrow\
 \big(\Phi(f_i),\,T_{r_j}(h_j)\big)_{i,j}
 \tag{BS28}
\]
over the full real-mesh limit. Every fixed mixed moment of this finite vector converges as well. Its plane and mixed covariances are BS17 and BS19. If the bulk \(\Phi\) is Gaussian, this joint family is Gaussian.

**Proof.** The bulk covariance \(Q\) and the covariance estimate BS26 make the mollified bulk variables in BS27 Cauchy in \(L^2\); the same estimate applied to two mollifiers proves independence of the definition. Equivalently their covariance Hilbert vectors converge to \(e_r(h)\). In particular the bound in BS24 holds for the corresponding limiting variables.

At fixed \(\epsilon\), the vector obtained from the left side of BS28 by replacing every trace with its mollified bulk observable converges in law by the bulk hypothesis. BS24 makes the replacement error tend to zero in \(L^2\), with \(\epsilon\downarrow0\) after \(a\downarrow0\), for each of finitely many coordinates. The limiting replacements converge to BS27 in \(L^2\). For a bounded Lipschitz test of the finite vector, these \(L^2\) estimates bound its expectation error. Taking the limits in the indicated order proves BS28.

We give the moment justification separately to avoid inferring unbounded moments from weak convergence. For the zero-field ferromagnetic Ising model the classical current pairing bound gives, for every finitely supported \(b\ge0\),
\[
 E\left(\sum_x b_x\sigma_x\right)^{2m}
 \le(2m-1)!!
       \left[E\left(\sum_x b_x\sigma_x\right)^2\right]^m.
 \tag{BS29}
\]
The dimension-independent input is the left side of ADC (6.44), not its subsequent four-dimensional improvement. One short recovery is to fix an even set \(A\), put a marked root in its total \(A,\varnothing\) current, and note that its component contains another marked vertex. The union bound over that vertex and switching give
\(G_A\le\sum_{y\in A\setminus\{x\}}G(x,y)G_{A\setminus\{x,y\}}\).
Induction gives the Gaussian pairing sum. Repeated physical labels are allowed: pair each canceled repeated label with its identical copy, for which \(G(x,x)=1\), and use the pairing bound for the remaining parity set. Expansion against the nonnegative coefficients proves BS29. The free exhaustion and positive \(\ell^1\) truncation pass it to the state and sources used here.

For a real signed coefficient vector \(b\), GKS positivity of the even spin correlations and absolute values of the coefficients give
\[
 E\left|\sum_xb_x\sigma_x\right|^{2m}
 \le E\left(\sum_x|b_x|\sigma_x\right)^{2m}.
 \tag{BS30}
\]
This is an inequality of even moment expansions, not a pointwise bound by a signed spin sum. In particular the variance on the right of BS29 is the variance of the *absolute coefficient envelope*, not the variance of the signed source.

BS16 and BS22 uniformly bound that envelope variance for each fixed bulk or plane Schwartz test. They also bound it for all the normal mollifications in BS23 with \(0<\epsilon\le1\), in the order \(\limsup_{a\downarrow0}\): the nonnegative normal weights have asymptotic total mass one and the tangential covariance bound is uniform in their heights. Thus every finite-vector coordinate has bounded moments of every fixed order, uniformly along the limit. The limiting coordinates inherit these bounds by truncation. Choosing an order higher than the degree of a desired mixed monomial gives uniform integrability by Hölder, and BS28 then proves its moment convergence. Alternatively, BS24 plus a uniform higher-moment bound makes the smoothing error small in any fixed \(L^p\) by interpolation.

Finally, \(L^2\) limits of jointly Gaussian linear bulk observables are jointly Gaussian. Hence on a Gaussian bulk branch the trace in BS27 is automatically a Gaussian trace jointly with the bulk. \(\square\)

No assertion of convergence of conditional expectations has been used in this theorem. Finite-dimensional convergence of fixed plane observables is not convergence of the microscopic observation algebra.

## 8. What this pays for boundary screening

For a smooth bulk source supported a positive distance above the plane, BS18--BS19 pay the plane, mixed and reflected covariance limits used by the inherited explicit macroscopic decoder in [plane-rank, Section 8](../output/plane-rank.md). Compact truncations can be removed with BS16. For the point-regression version, BS7 pays the reflected two-point limit, while separation from the plane controls its mixed kernel. The positive fractional Poisson decoder has decay \(|z|^{-(4-2\Delta)}\). Choose \(2<m<4-2\Delta\); its smooth cutoff tails tend to zero in the \(p_m\) bound of BS22. For its mixed kernel with a point at fixed height \(R>0\), the product is bounded by a constant times \((1+|z|)^{-4}\), which is integrable on the plane. These bounds pay the noncompact cutoff.

Consequently the inherited decoder-risk identity there no longer needs a *separate* plane/directional covariance hypothesis once H2 holds. In particular, its point-regression constant
\[
 \big[2^{-2\Delta}-(1-\Delta)\big]R^{-2\Delta}
 \tag{BS31}
\]
is still the error of that specified macroscopic decoder under the stated bulk hypothesis. The formula and its positivity are old results from the fully read plane-rank manuscript and review, not new calculations claimed here.

Two different limitations survive.

1. If \(\mathcal L_a\) is the closed linear span of **all** microscopic spins on the plane, the energy
   \(L_a=\|P_{\mathcal L_a}U_a\|_2^2\) is a supremum over coefficients that may depend on \(a\) arbitrarily. Theorem BS4 controls each fixed smooth test. It does not by itself give the upper bound
   \(\limsup_a L_a\le\|P_{\rm continuum\ trace}U\|_2^2\).
   A trial macroscopic decoder gives the opposite variational direction.
2. Even convergence of optimal linear energies would not prove that
   \(E[U_a\mid\sigma_{\{x_1=0\}}]\) is approximable, uniformly as \(a\downarrow0\), by fixed continuous functions of finitely many macroscopic trace coordinates. That is the stronger conditional-projection continuity condition in the pinned peer CP6/CP7. Joint Gaussian convergence of all fixed bulk and trace tests does not supply it.

Field-theoretically, BS4 identifies the spin field restricted to a surface from its bulk law. It does not identify the complete boundary state needed to transmit the local lattice interaction. Odd composite observables or increasingly fine information may remain relevant to conditional prediction even if every fixed smooth spin trace has a Gaussian limit.

## 9. Source, verification and continuation

The repository AGENTS.md, unit ENTRY.md, input/problem.md and input/README.md were read in full. Other units were read only.

- **Primary MMS input.** M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), version date 2021-06-17. The complete Section 5.1, including (5.2)--(5.4) and both allowed reflection classes, was freshly read. Its inequality is classical; the pointwise squeezing and trace-limit application are derived here. The original historical MMS proof is not claimed to have been freshly audited. Section 5.3 was inspected as a possible further Fourier route but is not an assumption of Theorems BS1--BS4.
- **Primary moment input.** In the same source, the dimension-independent Gaussian upper pairing inequality on the left of (6.44) was freshly inspected. The short switching recovery used here is given above. No four-dimensional logarithmic estimate, critical exponent or Gaussianity theorem is transferred to dimension three.
- **Own ancestry.** The complete existing plane-rank manuscript, complete plane-projection review and complete information-flow manuscript were read. They supply the prior obstruction and distinguish the specified macroscopic decoder from optimal microscopic projection. No old checker was rerun.
- **Pinned peer comparison.** At commit \(\mathtt{c9944366f9ac6b5638989af62821d8ec0cfbe0e9}\), boundary-information was read in its opening hypothesis discussion and Sections containing (18)--(28); conditional-boundary-projection-continuity was read through CP10. These are comparison scopes, not fresh complete certifications of all their posterior or saturation theorems. The full-plane-hilbert-reconstruction text was retrieved and inspected for scope; its full mathematical proof is not a new input to this trace theorem.

There is no numerical or finite-graph experiment behind BS1--BS4. The inequalities, lattice rounding, singular row bound and all limits are analytic. An independent review of this new manuscript remains a separate step.

The next question is the upper bound for the optimal microscopic linear plane energy. Tangential stationarity and the classical Fourier monotonicity may help, but a passage through inverse covariance requires a separate proof; it is deliberately not included in the theorem above. The still stronger nonlinear boundary sufficiency estimate remains the decisive condition for this route to exclude a Gaussian bulk limit.
