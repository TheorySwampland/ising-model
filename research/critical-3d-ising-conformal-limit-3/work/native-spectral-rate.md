# Defect rate for the homogeneous thermal window

Date: 2026-10-12. Batch baseline: `464bf526`. The [entry](../ENTRY.md) was reread in full. This note gives a quantitative refinement of the [homogeneous thermal window](homogeneous-thermal-window.md) on the branch \(A_c>0\). All temperatures, source variances, native records, and spectral measures below belong to the original nearest-neighbor model. The sign of \(A_c\), the anomalous critical normalization, and the complete target remain unresolved.

The finite arbitrary-observer square-root mass inequality used here is inherited, specifically [NB2 in the native mean–bubble bridge](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md), which was read completely. It cancels the boundary potentials without a lower bound on them. The new step is to keep its dependence on the containing-box radius, combine it with genuine finite free-box capture, and optimize that radius before taking the homogeneous nearcritical limit. The inherited positive-source Minkowski inequality then permits a quantitative comparison across source scales. Together these give an explicit rate in terms of the fourth deficit at one critical source scale, beyond the previously recorded fixed bare thermal window.

## Result

Assume \(A_c>0\). Fix \(0\ne f\in C_c^\infty((-1,1)^3)\), \(f\ge0\), and, for all sufficiently large real \(N\), put

\[
w_{N,x}=f(x/N),\qquad M_N=\sum_xw_{N,x}\sigma_x,\qquad
V_N=E_cM_N^2,\qquad
\delta_N=\frac{3V_N^2-E_cM_N^4}{2V_N^2}.
\tag{1}
\]

The inherited classical theorem gives \(V_N\asymp_f N^5\) and \(\delta_N\to0\). For \(\beta_c/2\le\beta\le\beta_c\), write

\[
\varepsilon=\beta_c-\beta,\qquad
\lambda=\varepsilon N^2,\qquad
\eta_{N,\beta}=\min\{1,\sqrt\lambda,(\lambda\sqrt{\delta_N})^{1/3}\}.
\tag{2}
\]

Let \(V_N(\beta)=E_\beta^{\mathrm f}M_N^2\), and let \(Q_{N,\beta}\) be the complete original marked odd-component law with this source and its own variance normalizer \(V_N(\beta)\). There is a constant \(C_f<\infty\), independent of \(N,\beta\), such that

\[
\boxed{
\max\left\{
1-\frac{V_N(\beta)}{V_N},\
\|Q_{N,\beta}-Q_{N,\beta_c}\|_{\rm TV}
\right\}\le C_f\eta_{N,\beta}.
}
\tag{3}
\]

In particular, the actual homogeneous cooling is invisible to the normalized source and to the complete native record whenever

\[
\boxed{\varepsilon_NN^2\sqrt{\delta_N}\longrightarrow0.}
\tag{4}
\]

Here the temperatures are restricted to the stated interval; the conclusion concerns in particular every nearcritical sequence. Condition (4) allows \(\varepsilon_NN^2\to\infty\), provided it grows slowly enough relative to the original fourth deficit. No monotonicity of \(\delta_N\) in \(N\) is used.

There is also an explicit thermal rate at one source scale. For every real \(M\ge N\ge N_0\),

\[
\boxed{\delta_M\le C_f(M/N)^2\delta_N.}
\tag{5a}
\]

This source comparison allows quadratic growth; it is not monotonicity of the normalized deficit. With \(r=\varepsilon^{-1/2}\), it implies

\[
\boxed{
\varepsilon\chi_\beta\ge c_f\delta_r^{-1/3},\qquad
\frac{m_\beta^2}{\varepsilon}\le C_f\delta_r^{1/3}.
}
\tag{5b}
\]

A tail envelope gives a complementary bound. Define

\[
d(r)=\sup_{s\ge r}\sqrt{\delta_s},\qquad
\omega(r)=\min\{d(r),\delta_r^{1/3}\},\qquad r\ge N_0.
\tag{5}
\]

The supremum is over real source scales. Both entries in the minimum tend to zero and are strictly positive. The combined form, valid for all sufficiently small \(\varepsilon>0\) with \(\beta=\beta_c-\varepsilon\), is

\[
\boxed{
\varepsilon\chi_\beta\ge\frac{c_f}{\omega(\varepsilon^{-1/2})},\qquad
\frac{m_\beta^2}{\varepsilon}\le C_f\omega(\varepsilon^{-1/2}),
}
\tag{6}
\]

where \(\chi_\beta=\sum_xG_\beta(x)\) and \(m_\beta\) is the actual axial inverse exponential length. The same rate controls the susceptibility-weighted spectral probability \(\pi_\beta\) and the original endpoint law \(P(X_\beta=x)=G_\beta(x)/\chi_\beta\): for fixed \(c>0\), \(R\ge0\),

\[
\pi_\beta([c\varepsilon,\infty])\le C_{f,c}\omega(\varepsilon^{-1/2}),
\qquad
P\!\left(\sqrt\varepsilon\,|(X_\beta)_j|\le R\right)
\le C_f(1+R)\sqrt{\omega(\varepsilon^{-1/2})}.
\tag{7}
\]

Every fixed positive moment length \(\xi_p\) and every fixed positive susceptibility quantile \(\ell_q\), in the conventions of [native spectral response](native-spectral-response.md), satisfy

\[
\boxed{
\xi_p(\beta)\ge c_{f,p}\varepsilon^{-1/2}\omega(\varepsilon^{-1/2})^{-1/2},\qquad
\ell_q(\beta)\ge c_{f,q}\varepsilon^{-1/2}\omega(\varepsilon^{-1/2})^{-1/2}.
}
\tag{8}
\]

In particular (7) has the one-scale bounds \(C\delta_r^{1/3}\) for the spectral probability and \(C_R\delta_r^{1/6}\) for the scaled slab probability; (8) is at least \(c\varepsilon^{-1/2}\delta_r^{-1/6}\). These are rates in terms of an actual critical observable. No power decay rate for that observable is proved.

## Genuine finite box

Let \(H=B_{N,L}=\{x:|x|_\infty<\lceil LN\rceil\}\), where \(L\ge L_0\) and \(L_0\) is a sufficiently large fixed constant. Use \(V_H,\delta_H\) for its critical free quantities with exactly the source in (1). The inherited [uniform free-box capture](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md#deterministic-free-box-variance-capture-is-unconditional), the critical Coulomb bound, and \(V_N\asymp N^5\) give, uniformly in \(N,L\),

\[
1-\frac C L\le\frac{V_H}{V_N}\le1,\qquad V_H\ge\tfrac12V_N.
\tag{9}
\]

Rounding the source support up to \(\lceil N\rceil\) only changes the constant when \(L\ge L_0\). The adopted fourth-only ordered coupling comparison, in the scope used in [local magnetic response](local-magnetic-response.md#the-fourth-only-coupling-sign-and-its-source-boundary), gives

\[
0\le 2V_H^2\delta_H\le2V_N^2\delta_N,
\qquad \delta_H\le4\delta_N.
\tag{10}
\]

For (10), embed \(H\) in an outer free box, turn off every edge leaving or outside \(H\), and then restore those couplings. The source outside \(H\) is zero. Exhaust the outer box at fixed \(N,L\). This is monotonicity of the raw fourth deficit, not of its variance-standardized ratio.

The finite NB2 inequality states that, for every nonnegative observer \(a\),

\[
\left(E_{Q_H}\sum_{x\in S}a_x\right)^2
\le2(2\delta_H-\delta_H^2)
\sum_{x,y\in H}a_xa_yG_H(x,y)^2
\le4\delta_H\sum_{x,y\in H}a_xa_yG_H(x,y)^2.
\tag{11}
\]

The original source determines the ordered marks and the variance normalizer; \(a\) merely observes the native component \(S\). In this connected finite box the potential \(F_x=E_H[M_N\sigma_x]\) is positive everywhere, so NB2's support condition holds. Its proof uses the original native–augmented meeting bound, the finite linear prediction energy, and the upper two-visit inequality. The cancellation of \(F_x\) in that proof is exact. In particular (11) does not invoke a lower potential bound near the free boundary.

Taking \(a=1_H\), the Coulomb bound and three-dimensional shell counting imply

\[
\sum_{x,y\in H}G_H(x,y)^2
\le C(LN)^3\sum_{|z|\le CLN}(1+|z|)^{-2}
\le C(LN)^4.
\tag{12}
\]

Equations (10)–(12) give

\[
E_{Q_H}|S|\le CL^2N^2\sqrt{\delta_N}.
\tag{13}
\]

An additional estimate follows from the inherited augmented one-visit upper bound \(Q_H(x\in S)\le F_x^2/V_H\). The critical potential satisfies

\[
F_x\le E_c[M_N\sigma_x]\le\frac{C_fN^3}{N+|x|}.
\tag{14}
\]

For \(|x|=O(N)\), this follows by summing \((1+|x-y|)^{-1}\) over the source; farther away it follows by distance from the source support. Thus

\[
E_{Q_H}|S|\le\frac1{V_H}\sum_{x\in H}F_x^2
\le CLN^2.
\tag{15}
\]

The combined finite estimate is

\[
\boxed{E_{Q_H}|S|\le CN^2\min\{L,L^2\sqrt{\delta_N}\}.}
\tag{16}
\]

All constants in (9)–(16) are uniform in arbitrarily large \(L\). This uniformity permits choosing \(L\) as a function of both temperature and source scale.

## Homogeneous attenuation and radius optimization

Cool every internal edge of \(H\) from \(\beta_c\) to \(\beta\). For \(\beta\ge\beta_c/2\), its high-temperature attenuation satisfies

\[
1-\frac{\tanh\beta}{\tanh\beta_c}\le C\varepsilon.
\tag{17}
\]

The inherited [exact finite attenuation formula](../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md#exact-finite-continuity), including the perturbed source normalizer, gives

\[
\max\left\{
1-\frac{V_H(\beta)}{V_H},\
\|Q_{H,\beta}-Q_{H,\beta_c}\|_{\rm TV}
\right\}
\le C\varepsilon E_{Q_H}|S|
\le C\lambda\min\{L,L^2\sqrt{\delta_N}\}.
\tag{18}
\]

The degree-six bound \(|\xi|\le3|S|\) pays every occupied edge of the complete native record. Edges next to the free boundary are cooled as well.

GKS gives \(V_H(\beta)\le V_N(\beta)\le V_N\). Combining this with (9) and (18) proves, for every \(L\ge L_0\),

\[
\boxed{
1-\frac{V_N(\beta)}{V_N}
\le C\left[L^{-1}+\lambda\min\{L,L^2\sqrt{\delta_N}\}\right].
}
\tag{19}
\]

For small \(\lambda\), choose \(L\asymp\lambda^{-1/2}\); for small \(\lambda\sqrt{\delta_N}\), choose \(L\asymp(\lambda\sqrt{\delta_N})^{-1/3}\). If either choice lies below \(L_0\), the bound by one absorbs that regime after increasing \(C\). This proves the variance part of (3). At \(\varepsilon=0\) it is immediate.

To obtain the complete-record part, use the already established homogeneous [reflected localization and recordwise domination](homogeneous-thermal-window.md#the-complete-homogeneous-native-record). For either \(b=\beta\) or \(b=\beta_c\), they give

\[
\|Q_{N,b}-Q_{H,b}\|_{\rm TV}
\le\frac{12W_N^2G_b(2(R_N-n_N)e_1)}{V_N(b)},
\quad
W_N=\sum_xw_{N,x},\quad
R_N=\lceil LN\rceil,\quad n_N=\lceil N\rceil.
\tag{20}
\]

Here the finite-volume passage, finiteness of the marked component, and complete-record identity have the inherited homogeneous scope. When the right side of (19) is at most \(1/2\), \(V_N(\beta)\ge V_N/2\), and the Coulomb bound makes (20) at most \(C/L\) at both temperatures. The triangle inequality with (18) therefore gives the same right side as (19) for the native total variation. For the remaining regime, the total variation is at most one. Optimizing as before proves all of (3).

This argument first applies exact finite-box comparisons at each chosen \(N,L,\beta\). Every infinite homogeneous law is restored by the prescribed fixed-parameter exhaustion. It does not replace homogeneous cooling by a bounded local likelihood on the infinite spin configuration, nor interchange an unspecified volume limit with the source-scale limit.

## Transport of the spin field

For compact real tests \(g_j\) with \(|g_j|\le C_jf\), the inherited ordered FK source-envelope coupling gives

\[
E\sum_j\left|
N^{-5/2}\sum_xg_j(x/N)(\sigma_x-\tau_x)
\right|^2
\le C_{f,(g_j)}N^{-5}[V_N-V_N(\beta)]
\le C_{f,(g_j)}\eta_{N,\beta}.
\tag{21}
\]

Here \(\sigma\) and \(\tau\) have the actual critical and homogeneous cooled laws. As before, the coupling is first made in finite volume and then exhausted with its fixed finite sources.

One fixed nonzero \(f\) suffices also for arbitrary compact tests. Choose a ball on which \(f\) is bounded below. A compact test can be partitioned into finitely many pieces supported inside translates of a smaller ball. Translate the lattice source \(w_N\) by integer vectors whose positions divided by \(N\) approach the needed centers. For large \(N\), the same strict lower bound on \(f\) dominates each piece. Homogeneous translation invariance makes every translated envelope's variance loss exactly the loss in (21). Apply the inherited envelope bound to each piece in the same ordered coupling, and use the finite-sum \(L^2\) triangle inequality. The constant may depend on the test, but not on \(N\) or \(\beta\).

Consequently (4) transfers every compact-test finite-dimensional law to its critical Coulomb Gaussian limit. The common bound \(G_\beta\le G_c\le C/(1+|x|)\) supplies the inherited strong-\(\mathcal S'\) tightness and Schwartz-tail control. The Ising even-moment bound supplies uniform integrability of every fixed mixed moment. Thus under (4), the full classically normalized homogeneous field has the same strong-\(\mathcal S'\) limit and all mixed Schwartz moments as the critical field. This uses the already proved classical theorem on \(A_c>0\); it does not establish the anomalous field sought in the original problem.

## Source comparison by translation

For a finitely supported nonnegative source \(w\), put

\[
P(w)=-\kappa_{4,c}(M_w,M_w,M_w,M_w).
\tag{22a}
\]

The inherited [positive-source fourth-root comparison, (26)](collective-thermal-response.md#positive-source-fourth-root-comparison), gives

\[
P(w+v)^{1/4}\le P(w)^{1/4}+P(v)^{1/4}\qquad(w,v\ge0).
\tag{22b}
\]

Its fixed-marked-pair Cauchy–Schwarz proof was read in its existing scope. It is also the positive-cone Minkowski theorem in [the predecessor fourth-cumulant matrix note, Section 7](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md#7-convexity-of-the-fourth-defect-and-positive-source-minkowski). No positivity of a matrix indexed by arbitrary source pairs is assumed. Passing the finite theorem to the critical free state at fixed source support preserves (22b).

Choose a cube \(U\) on which \(f\ge a>0\). For every sufficiently large real \(N\), there is an integer cube

\[
p_N+\{0,\ldots,\ell_N-1\}^3\subset NU,
\qquad \ell_N\ge c_fN.
\tag{22c}
\]

Integer translates of this cube tile the lattice. At most \(K\le C_f(M/N)^3\) tiles meet the support of \(w_M=f(\cdot/M)\) when \(M\ge N\). Let \(z_1,\ldots,z_K\) be their shifts relative to the cube in (22c). Since the corresponding translates of \(w_N\) are at least \(a\) on those tiles,

\[
w_M\le\frac{\|f\|_\infty}{a}
\sum_{j=1}^K w_N(\cdot-z_j).
\tag{22d}
\]

Coefficientwise nonnegativity of \(-U_4\), (22b), and translation invariance of the original infinite critical state give

\[
P(w_M)\le C_fK^4P(w_N)
\le C_f(M/N)^{12}P(w_N).
\tag{22e}
\]

Finally \(V_M\ge c_fM^5\) and \(V_N\le C_fN^5\). Divide (22e) by \(2V_M^2\), retaining \(P(w_N)=2V_N^2\delta_N\), to obtain (5a). This comparison changes only the deterministic source in the infinite critical state. Every subsequent finite-box thermal comparison still has its own exact source and normalizer.

## A rate without scale monotonicity

The source deficit in (1) is positive at every sufficiently large finite scale: coefficientwise nonnegativity of \(-U_4\) and its repeated-site coefficient \(-U_4(x,x,x,x)=2\) give a strictly positive contribution wherever \(w_{N,x}>0\). Hence \(d(r)>0\); the all-real-scale classical fourth-moment limit gives \(d(r)\to0\).

Fix a sufficiently small constant \(\kappa>0\) so that (3)'s variance bound is at most \(1/2\) whenever \(\lambda\sqrt{\delta_N}\le\kappa\). First set

\[
r=\varepsilon^{-1/2},\qquad
M_\varepsilon=a_0r\delta_r^{-1/6},
\tag{22f}
\]

where \(a_0>0\) is a small fixed constant. Eventually \(M_\varepsilon\ge r\), so (5a) gives

\[
\varepsilon M_\varepsilon^2\sqrt{\delta_{M_\varepsilon}}
\le C_f\varepsilon M_\varepsilon^2(M_\varepsilon/r)\sqrt{\delta_r}
=C_fa_0^3\le\kappa.
\tag{22g}
\]

Thus \(V_{M_\varepsilon}(\beta)\ge V_{M_\varepsilon}/2\ge c_fM_\varepsilon^5\). The convolution bound (24) below implies \(\chi_\beta\ge c_fM_\varepsilon^2\), proving the susceptibility part of (5b).

For the complementary tail bound set

\[
r=\varepsilon^{-1/2},\qquad
N_\varepsilon=\left(\frac{\kappa}{\varepsilon d(r)}\right)^{1/2}.
\tag{22}
\]

Eventually \(d(r)\le\kappa\), so \(N_\varepsilon\ge r\), and

\[
\varepsilon N_\varepsilon^2\sqrt{\delta_{N_\varepsilon}}
\le\varepsilon N_\varepsilon^2d(r)=\kappa.
\tag{23}
\]

Thus \(V_{N_\varepsilon}(\beta)\ge V_{N_\varepsilon}/2\ge c_fN_\varepsilon^5\). The exact convolution bound

\[
V_N(\beta)\le\|w_N\|_2^2\chi_\beta\le C_fN^3\chi_\beta
\tag{24}
\]

gives \(\chi_\beta\ge c_fN_\varepsilon^2\). Together with the one-scale choice (22f), this proves the first assertion of (6). The two constructions explicitly control their larger source scales, by (5a) or by the tail envelope, respectively.

For the actual squared lattice mass \(\tau_\beta=2(\cosh m_\beta-1)\), the inherited [support-to-susceptibility estimate](native-spectral-scaling.md#completion-of-the-positive-amplitude-branch) is

\[
\tau_\beta\chi_\beta\le C.
\tag{25}
\]

It follows from the actual Stieltjes support \(t\ge\tau_\beta\), the inequality \(\chi_\beta\le2S_\beta(\tau_\beta)\), and the physical infrared bound. Since \(m_\beta^2\le\tau_\beta\), (25) and the first assertion of (6) prove its mass assertion. No temperature derivative of the pole or uniform pole residue is required.

## Whole spectral weight and spatial length

Use the actual axis representation and its susceptibility weighting,

\[
S_\beta(\lambda)=a_\beta+\int\frac{\nu_\beta(dt)}{t+\lambda},\qquad
\pi_\beta(dt)=\frac{\nu_\beta(dt)}{t\chi_\beta}
+\frac{a_\beta}{\chi_\beta}\delta_\infty(dt).
\tag{26}
\]

The atom at infinity is retained. For \(0<\lambda\le4\), the actual infrared bound and (6) give

\[
\int\frac{t}{t+\lambda}\,\pi_\beta(dt)
=\frac{S_\beta(\lambda)}{\chi_\beta}
\le\frac{C}{\lambda\chi_\beta}
\le C_f\frac{\varepsilon\omega(r)}\lambda.
\tag{27}
\]

At infinity the integrand is one. Taking \(\lambda=c\varepsilon\) and observing that the integrand is at least \(1/2\) for \(t\ge c\varepsilon\) proves the first part of (7). More generally,

\[
\pi_\beta([u,\infty])\le C_f\frac{\varepsilon\omega(r)}u
\qquad(0<u\le4).
\tag{28}
\]

Thus any fixed fraction of the susceptibility spectral weight lies below a constant multiple of \(\varepsilon\omega(r)\). This is a probability statement, not a claim about the unweighted residue or a single pole carrying that fraction.

The normalized geometric-mixture calculation in [the peer thermal-endpoint theorem, TE13–TE17](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/thermal-endpoint.md#3-coordinate-endpoint-as-a-mixture-of-geometric-laws), read in full, supplies for \(L=\lfloor R\rfloor\) the exact inequality

\[
P(|(X_\beta)_j|\le R)^2
\le\left(1+\frac{(2L+1)^2\lambda}{4}\right)
\frac{S_\beta(\lambda)}{\chi_\beta}.
\tag{29}
\]

Indeed, given transfer parameter \(r_0\in[0,1)\), the coordinate law is the normalized two-sided geometric probability \((1-r_0)r_0^{|n|}/(1+r_0)\), with \(r_0=0\) interpreted as a point mass. For \(t=(1-r_0)^2/r_0\), its interval probability is at most \(\min\{1,(2L+1)\sqrt t/2\}\). Squaring, comparing with \((1+(2L+1)^2\lambda/4)t/(t+\lambda)\), and averaging the actual probability \(\pi_\beta\) proves (29). This algebra is inherited; its application with the new denominator rate (6) is the present consequence.

Take \(\lambda=\varepsilon\) in (27)–(29). For all \(R\ge0\),

\[
P(|(X_\beta)_j|\le R)^2
\le C_f\bigl[1+\varepsilon(R+1)^2\bigr]\omega(r).
\tag{30}
\]

Equation (30) proves the slab bound in (7). To obtain a fixed positive probability at the enlarged scale, set

\[
R_\varepsilon=a\,[\varepsilon\omega(r)]^{-1/2}
\tag{31}
\]

with \(a>0\) a sufficiently small fixed constant. For small \(\varepsilon\), (30) makes each of the three coordinate-slab probabilities at most \(1/6\). A union bound gives

\[
P\!\left(\min_{1\le j\le3}|(X_\beta)_j|>R_\varepsilon\right)\ge\tfrac12.
\tag{32}
\]

Every positive spatial moment is therefore at least \(R_\varepsilon\) times its fixed probability factor. For a prescribed quantile level \(q\in(0,1)\), choose \(a=a_q\) smaller so that just one slab has probability less than \(q\); the Euclidean ball is contained in that slab. These deductions prove (8), without any independence assertion between the coordinates.

## Scope and next estimate

The finite arbitrary-observer inequality, raw fourth-deficit comparison, positive-source Minkowski inequality, reflected localization, exact attenuation identity, ordered FK coupling, and spectral probability algebra remain inherited inputs. The new results are the radius-uniform homogeneous optimization in (19), the growing window (4), the translation-cover source estimate (5a), and the explicit observable rates (5b)–(8). The mean–bubble source note and the peer thermal-endpoint note were read fully to distinguish these contributions. The thermal investigator and its delegated optimization probe developed the radius estimate; the thermal investigator also derived the source cover. No independent review was organized, in accordance with the entry's exploration priority.

The one-scale rate uses \(\delta_r\), with the larger-scale cost explicitly paid by (5a); the tail-envelope rate is retained when it is stronger. No decreasing normalized-defect claim is made. A power decay estimate for the critical deficit would immediately give corresponding thermal power inequalities, but no such estimate is established. The result also does not identify the true thermal crossover: it is a sufficient stability window and a resulting lower length bound. In particular, it neither excludes \(A_c>0\) nor proves a strict thermal exponent inequality, a fixed anomalous critical amplitude, or conformal covariance.
