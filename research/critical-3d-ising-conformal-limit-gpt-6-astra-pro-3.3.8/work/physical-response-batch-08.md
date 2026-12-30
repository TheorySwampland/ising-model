# Physical scale information survives optimal magnetic amplitude adjustment

Unit **Ising 3.3.8**, batch 08. Date: 2026-10-09 UTC.
Core author: **response08**. The finite-query application in Section 7.2
is joint work with **root / Lacia**. Status: analytic author draft;
complete nonauthor review is required before adoption as a reviewed result.

The prescribed critical free nearest-neighbor Ising state has a positive
amount of physical scale information on every sufficiently long logarithmic
scale interval. This remains true in its genuine bounded magnetic experiment,
after optimizing the magnetic amplitude, and after observing an actual grid
record with a summable information loss. At a fixed sufficiently large scale
ratio, the two genuine magnetic experiments stay separated in Hellinger,
total variation, and relative entropy, even if their magnetic amplitudes
are adjusted independently in a bounded range.

These are statements about source experiments on the **same original spin
space**. They do not contradict convergence of the unperturbed rescaled field
laws. They show that asking these source experiments to become a Cauchy family
in the indicated distances would be an incorrect way to impose that goal.
The new scale-speed identity also expresses a fixed Gaussian-source amplitude
as convergence of a centered physical-information primitive. The same test
is retained by finitely many actual spin queries on each scale interval,
with a count smaller than its volume order. That primitive's convergence,
and the full non-Gaussian conformal limit in the problem, remain unproved.

## 1. One original state and an explicit auxiliary normalization

Let \(\mu_0=\mu_{\beta_c}^{\mathrm f}\) be exactly the state in the problem.
All spins below have this joint law before a specified magnetic tilt. Set

\[
 g(y)=e^{-|y|^2},\quad
 S_L=\sum_x g(x/L)\sigma_x,\quad
 V(L)=E_0 S_L^2,\quad A(L)=\sqrt{V(L)},\quad
 Y_L=S_L/A(L),\qquad L>0.
 \tag{PR1}
\]

Thus \(E_0Y_L^2=1\) exactly. This auxiliary normalization is used to separate
changes of source shape from changes of magnetic amplitude. It does not
replace the fixed compact reference \(\Gamma_L\) in the existing field
construction or supply a new choice of the unknown constant in the problem.
The established comparisons in RE22 and the Gaussian source comparison give

\[
 A(L)^2\asymp\Gamma_L^2\asymp L^3\chi_{\lfloor L\rfloor},\qquad
 c n^{4/3}\le\chi_n\le C(n+1)^2,
 \quad \chi_n=\sum_{|z|_\infty\le n}E_0\sigma_0\sigma_z,
 \tag{PR2}
\]

for all large real \(L\). The constants can be enlarged to cover \(L\ge2\).
In particular \(cL^{13/6}\le A(L)\le CL^{5/2}\).

Write \(t=\log L\), \(D=\partial_t\), and

\[
 k(t)=D\log A(e^t),\qquad Z_L=DY_L,
 \qquad s(t)=E_0 Z_{e^t}^{2}.
 \tag{PR3}
\]

The sampled sources and all fixed derivatives are in \(\ell^1\), uniformly
on each compact positive scale interval. All source derivatives used here
are consequently actual derivatives in every finite \(L^p(\mu_0)\), and
also pointwise under the uniformly convergent spin sums. Spin flip makes
\(Y_L,Z_L\) odd, and differentiation of the exact variance gives

\[
 E_0Y_LZ_L=0.
 \tag{PR4}
\]

The family of actual magnetic laws is

\[
 d\mu_{t,\theta}=e^{\theta Y_{e^t}-p(t,\theta)}d\mu_0,
 \qquad p(t,\theta)=\log E_0 e^{\theta Y_{e^t}}.
 \tag{PR5}
\]

Every source is summable at fixed \(t,\theta\). No uniform infinite-volume
magnetic field and no replacement block law occur in PR5.

## 2. The all-ratio input, its original-state proof, and prior credit

Define the Gaussian susceptibility

\[
 H(L)=\sum_zG(z)e^{-|z|^2/(2L^2)},\qquad G(z)=E_0\sigma_0\sigma_z.
\]

We use the original-model estimate

\[
 1\le \frac{H(M)}{H(L)}\le C_H(M/L)^2,
 \qquad M\ge L\ge2.
 \tag{PR6}
\]

The lower bound is termwise positivity. The upper bound is the Gaussian
form of Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
Theorem 5.6. It is a \(d>2\) estimate and applies in \(d=3\); the paper's
four-dimensional Gaussianity theorem is not used. The complete peer
[sequence-scale-germ.md](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/sequence-scale-germ.md),
blob `dd9c09ba93a021e22f8db686d06c747068ec2876`, was read. Its SG3 already
gives the zero-field overlap bound below. That bound is an adopted antecedent,
not a novelty claim of this manuscript.

The adopted Fourier scale conversion was checked directly, including the
fixed-domain clarification in Section 3 of the complete peer
[review-variance-density-envelope.md](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-variance-density-envelope.md),
blob `6b4be6a806115ad2a5baec4053527144ee73ea52`. Here is the needed argument,
with the Gaussian width and the Fourier volume kept explicit.

First let \(\beta<\beta_c\). The original subcritical Fourier density
\(F_\beta(p)\) is nonnegative and continuous. The primary Proposition 5.4
and Corollary 5.5, in their small Fourier domain, give coordinatewise decrease
in \(|p_i|\), increase of \(u^2F_\beta(ue_1)\) for \(u\in[0,\pi]\), and

\[
 F_\beta(\|p\|_\infty e_1)\ge F_\beta(p)
 \ge F_\beta(\|p\|_1e_1)-C/\beta.
 \tag{PR7}
\]

For \(a\ge1\), put

\[
 \widetilde H_\beta(a)=\sum_zG_\beta(z)e^{-|z|^2/a^2},\qquad
 I_\beta(a)=\int_{[-\pi,\pi]^3}
                 e^{-a^2|p|^2/4}F_\beta(p)\,dp.
\]

The exact periodized Gaussian, including all its aliases, is comparable
above and below to its central Gaussian on this torus. Poisson summation
therefore gives \(\widetilde H_\beta(a)\asymp a^3 I_\beta(a)\).
Fix \(r_0=\pi/12\). For \(a\ge b\ge1\), restricting \(I_\beta(a)\)
to \(Q=[-r_0b/a,r_0b/a]^3\) costs a fixed factor: in one coordinate the
outer integral is at most the boundary value of \(F_\beta\) times the
Gaussian tail, and the inner integral is at least that value times the
inner Gaussian mass. The tail-to-inner ratio is bounded because the scaled
cutoff is \(r_0b\ge r_0\). The zero-boundary-value case gives zero outer
integral. Iterating this argument in the three coordinates proves the claim.

On \(Q\), let \(q=(a/b)p\). Then \(\|q\|_1\le\pi/4\). Except at
the irrelevant integration point \(p=0\), PR7 and axial monotonicity yield

\[
 F_\beta(p)
 \le F_\beta(\|p\|_\infty e_1)
 \le (3a/b)^2F_\beta(\|q\|_1e_1)
 \le (3a/b)^2[F_\beta(q)+C/\beta].
\]

Every intermediate axial argument stays in \([0,\pi]\), and every vector
argument stays in the proved domain. The change of variable now gives

\[
 I_\beta(a)\le C(a/b)^{-1}
           [I_\beta(b)+C\beta^{-1}b^{-3}],
\qquad
 \widetilde H_\beta(a)
 \le C(a/b)^2[\widetilde H_\beta(b)+C/\beta].
 \tag{PR8}
\]

The additive \(b^{-3}\) is the integral of the Gaussian. The outer
\(a^3\) and inner \(b^3\) factors have not been discarded. Since the
onsite term is one, the additive constant is absorbed uniformly for
\(\beta\in[\beta_c/2,\beta_c)\). This verifies the adopted scale
conversion rather than repeating the incorrect printed prefactor in (5.35).

The critical passage is to the required free state. For each fixed \(z\),
finite-volume GKS monotonicity and continuity give

\[
 \sup_{\beta<\beta_c}G_\beta^{\mathrm f}(z)
 =\sup_{\beta<\beta_c}\sup_nG_{\Lambda_n,\beta}^{\mathrm f}(z)
 =\sup_nG_{\Lambda_n,\beta_c}^{\mathrm f}(z)
 =G(z).
 \tag{PR9}
\]

Monotone convergence in the positive Gaussian sum passes PR8. Rescaling
\(a=\sqrt2 M,b=\sqrt2 L\) proves PR6. No quantitative critical exponent
or equality of different critical-state prescriptions is needed here.

For reference, square completion in the two-source covariance gives

\[
 A(L)^2\asymp L^3H(L),\qquad
 0\le E_0S_LS_M\le C L^3H(M)\quad(M\ge L\ge2).
\]

The center Gaussian in the unequal-width sum has width
\(LM/\sqrt{L^2+M^2}\), between \(L/\sqrt2\) and \(L\), so its lattice
sum is uniformly at most \(CL^3\). Its displacement width is at most
\(M\). Consequently

\[
 0\le \rho(L,M):=E_0Y_LY_M
 \le C(L/M)^{3/2}\sqrt{H(M)/H(L)}
 \le C_\rho(L/M)^{1/2}.
 \tag{PR10}
\]

This is precisely the peer's SG3 mechanism in the present Gaussian width
convention. It will be used to distinguish **true magnetic** experiments,
including their actual retained records, in Section 6.

## 3. An exact scale-speed identity up to an integrable lattice error

The adopted own-unit [TP proof](two-point-scale-response-batch-05.md),
TP26--TP28, gives

\[
 E_0S_LS_M=
 \left(\frac{2LM}{L^2+M^2}\right)^3
 V\!\left(\sqrt{\frac{L^2+M^2}{2}}\right)
 [1+\epsilon(L,M)].
 \tag{PR11}
\]

Its value error is uniformly exponentially small for all ratios. Every
fixed mixed logarithmic derivative is exponentially small on a fixed ratio
range. Only a neighborhood of the diagonal \(L=M\) is differentiated below.
The normalizer and radius estimates TP17--TP21 also give bounded \(k,k'\)
on \(L\ge2\). In particular \(0\le k\le3\) and \(|k'|\le C\).

Let \(f(t)=\log A(e^t)\), \(u=(t+v)/2\), and \(d=t-v\). The logarithm
of the normalized covariance in PR11 is

\[
 -3\log\cosh d
 +2f\!\left(u+\tfrac12\log\cosh d\right)
 -f(t)-f(v)+\log[1+\epsilon(e^t,e^v)].
 \tag{PR12}
\]

At \(t=v\), that covariance is exactly one and each first derivative is
zero, by PR4. Thus its mixed second derivative is also the mixed second
derivative of its logarithm, and equals \(E_0Z_{e^t}^2\). Since
\(\partial_t\partial_v=\frac14\partial_u^2-\partial_d^2\), direct
differentiation of PR12 proves

\[
 \boxed{s(t)=3-k(t)+\tfrac12 k'(t)+e(t),
 \qquad |e(t)|\le Ce^{-c e^{2t}}\quad(t\ge\log2).}
 \tag{PR13}
\]

The coefficient of \(k'\) is one half. It is retained in every integration.
The error is the actual diagonal mixed derivative of
\(\log(1+\epsilon)\), so no differentiation of an unproved pointwise
error estimate has occurred.

Integrating over \(L\le M\), with \(T=\log(M/L)\), gives

\[
 \boxed{\int_{\log L}^{\log M}s(t)\,dt
 =3T-\log\frac{A(M)}{A(L)}
       +\frac{k(\log M)-k(\log L)}2
       +\int_{\log L}^{\log M}e(t)\,dt.}
 \tag{PR14}
\]

PR6 and the Gaussian variance comparison imply
\(A(M)/A(L)\le C(M/L)^{5/2}\). The center formula and termwise
monotonicity of \(H\) also give \(A(M)/A(L)\ge c(M/L)^{3/2}\), with
fixed constants. Boundedness of \(k\) and integrability of \(e\) prove

\[
 \boxed{
 \tfrac12\log(M/L)-C_0
 \le\int_{\log L}^{\log M}s(t)\,dt
 \le\tfrac32\log(M/L)+C_0,
 \qquad M\ge L\ge2.}
 \tag{PR15}
\]

The constants are uniform in the starting scale and the endpoint ratio.
The lower bound is useful once that logarithmic ratio exceeds a fixed
constant. It is **not** a pointwise lower bound on \(s(t)\).
For a fixed initial scale, the stronger global lower growth in PR2 gives

\[
 \frac12\le\liminf_{T\to\infty}\frac1T
       \int_{t_0}^{t_0+T}s(t)\,dt
 \le\limsup_{T\to\infty}\frac1T
       \int_{t_0}^{t_0+T}s(t)\,dt\le\frac56.
 \tag{PR16}
\]

The displayed upper \(5/6\) is an anchored asymptotic assertion, not an
all-interval lower-growth ratio for \(\chi_M/\chi_L\).

## 4. A true magnetic matrix lower bound and amplitude profiling

For any real summable source \(h\), write
\(S_h=\sum_xh_x\sigma_x\), \(F(h)=E_0e^{S_h}\), and
\(\mu_h=F(h)^{-1}e^{S_h}\mu_0\). Let \(W\) be any odd square-integrable
observable with the exponential moments needed below. If primes denote
independent copies under \(\mu_0\), simultaneous spin flip gives

\[
 \begin{aligned}
 \operatorname{Var}_{\mu_h}W
 &=\frac{E_0[(W-W')^2e^{S_h+S'_h}]}{2F(h)^2}\\
 &=\frac{E_0[(W-W')^2\cosh(S_h+S'_h)]}{2F(h)^2}
 \ge F(h)^{-2}E_0W^2.
 \end{aligned}
 \tag{PR17}
\]

Apply this to every real linear combination of a finite odd vector: it is
a **lower** matrix comparison, with the scalar partition function retained.
It asserts no upper Loewner domination at a magnetic field.

The positive-source covariance bound of Ding--Song--Sun and spin flip imply
\(E_0e^{\theta Y_L}\le e^{\theta^2/2}\), exactly as in RE24. PR4 and PR17
therefore give the original-model matrix inequality

\[
 \boxed{
 \operatorname{Cov}_{\mu_{t,\theta}}(Y_{e^t},Z_{e^t})
 \succeq e^{-\theta^2}
           \begin{pmatrix}1&0\\0&s(t)\end{pmatrix}.}
 \tag{PR18}
\]

This is a finite-strength strengthening of PR4, valid for every real
\(\theta\). The lower matrix need not be strictly positive when \(s(t)=0\).

For the actual two-parameter experiment \((t,\theta)\), a tangent
\((\dot t,\dot\theta)\) has centered score associated with
\(\dot\theta Y+\theta\dot t Z\). Its Fisher quadratic form satisfies

\[
 \boxed{I^{\rm full}_{t,\theta}[(\dot t,\dot\theta)]
 \ge e^{-\theta^2}[\dot\theta^2+\theta^2s(t)\dot t^2].}
 \tag{PR19}
\]

Define the physical information after optimizing the amplitude tangent by

\[
 J^{\rm full}(t,\theta)
 :=\inf_{a\in\mathbb R}I^{\rm full}_{t,\theta}[(1,a)]
 =I_{tt}-I_{t\theta}^2/I_{\theta\theta}.
 \tag{PR20}
\]

The denominator is positive by PR18. Taking the infimum in PR19 proves

\[
 \boxed{J^{\rm full}(t,\theta)\ge\theta^2e^{-\theta^2}s(t).}
 \tag{PR21}
\]

Thus the actual scale response cannot be removed by an optimal infinitesimal
choice of magnetic amplitude. In particular, for every fixed \(A_0>0\),
\(|\theta|\le A_0\), and \(M\ge L\ge2\),

\[
 \int_{\log L}^{\log M}J^{\rm full}(t,\theta)\,dt
 \ge\theta^2 e^{-A_0^2}
         [\tfrac12\log(M/L)-C_0].
 \tag{PR22}
\]

These are integrals of Fisher quadratic forms along a family of laws. They
are not asserted to equal the information in independent repeated samples.

For later use, there is also a uniform upper bound
\(J^{\rm full}(t,\theta)\le I^{\rm full}_{tt}(t,\theta)\le C\theta^2\)
on \(L\ge2\). Indeed

\[
 Z_L=A(L)^{-1}\sum_x
      [2|x/L|^2-k(\log L)]g(x/L)\sigma_x.
 \tag{PR23}
\]

Its absolute coefficient envelope is bounded by \(C A(L)^{-1}g(x/(\sqrt2L))\).
The arbitrary-real-field DSS covariance bound, followed by the established
fixed-width variance comparison, bounds its variance under every source
tilt by a constant. Entrywise DSS is used only after absolute values; an
upper matrix order is not inferred from it.

## 5. The profiled response remains in an actual retained experiment

Fix a logarithmic interval \([t_0,t_0+T_0]\), \(R=e^{t_0}\ge2\), and
an integer \(2\le r\le\lfloor R\rfloor\). Retain the actual grid
\(\Sigma_r=\{x:\text{some }x_i\in r\mathbb Z\}\), with
\(P_r=E_0[\cdot\mid\sigma|_{\Sigma_r}]\). One allowed observation is the
full grid. A smaller allowed observation is the fixed continuous path

\[
 U=\big(t\mapsto P_rY_{e^t}\big)_{t\in[t_0,t_0+T_0]}.
 \tag{PR24}
\]

This is a standard Borel record, independent of the unknown \(t,\theta\).
The path and its derivative are measurable, by the same uniform source
summability as RE27. Every probability \(\pi^U_{t,\theta}\) below is the
**actual** marginal of PR5. The grid law retains every original interaction.

Let \(q=\chi_r/\chi_{\lfloor R\rfloor}\). From PR2, PR23, boundedness
of \(k\), and the sampled Gaussian square sums,

\[
 B_r(a w_t+b\dot w_t)
 :=\chi_r\sum_{x\notin\Sigma_r}(a w_t(x)+b\dot w_t(x))^2
 \le Cq(a^2+b^2),\qquad w_t(x)=g(x/e^t)/A(e^t).
 \tag{PR25}
\]

The constant can be chosen independent of \(T_0\): \(\chi_{\lfloor e^t\rfloor}\)
is at least its value at the anchor. RE15 and the exact Fisher decomposition
RE32 consequently give, on \(|\theta|\le A_0\),

\[
 0\le (I^{\rm full}-I^U)[(\dot t,\dot\theta)]
 \le \varepsilon_q(\dot\theta^2+\theta^2\dot t^2),
 \qquad \varepsilon_q=Cq(1+CqA_0^2).
 \tag{PR26}
\]

For the full grid the last factor can be omitted. The nonlinear path record
uses precisely RE15's additional conditional-mean mixture term.

If \(\varepsilon_q\le e^{-A_0^2}/2\), PR19--PR26 imply

\[
 \boxed{\begin{aligned}
 I^U[(\dot t,\dot\theta)]
 &\ge (e^{-A_0^2}-\varepsilon_q)\dot\theta^2
       +\theta^2[e^{-A_0^2}s(t)-\varepsilon_q]\dot t^2,\\
 J^U(t,\theta)
 &:=\inf_a I^U[(1,a)]
 \ge \theta^2[e^{-A_0^2}s(t)-\varepsilon_q]_+.
 \end{aligned}}
 \tag{PR27}
\]

Here \(I^U_{\theta\theta}>0\), so \(J^U\) is its actual Schur complement.
The positive part is justified by nonnegativity of Fisher information; it
does not alter the preceding quadratic form lower bound. No inverse of the
source-loss Gram matrix is used.

For a concrete all-real-scale schedule, fix \(b_0>1\), anchors
\(R_j=R_0b_0^j\), and \(0<\delta<2/3\). On each interval keep one
record PR24 with \(r_j\le R_j^{2/3-\delta}\), \(r_j\ge2\).
For all sufficiently large \(j\),

\[
 q_j\le CR_j^{-2\delta},\qquad \sum_j\varepsilon_{q_j}<\infty.
 \tag{PR28}
\]

Ignore the countable interval endpoints when integrating. Using PR15 and
PR27 gives, for this piecewise fixed family of true observations,

\[
 \boxed{
 \liminf_{T\to\infty}\frac1T
    \int_{t_0}^{t_0+T}J^U(t,\theta)\,dt
 \ge \tfrac12\theta^2 e^{-A_0^2},
 \qquad 0<|\theta|\le A_0.}
 \tag{PR29}
\]

The omitted finitely many initial intervals cost a finite amount. Upper
information is bounded by PR23 and data processing. Thus a positive
logarithmic density of scales has a nonzero profiled physical response;
no particular individual scale is forced to do so by this argument.

There is an amplitude-path form as well. For any continuously differentiable
\(\theta(t)\) with \(0<\theta_-\le|\theta(t)|\le A_0\), after the same
initial cutoff, PR27's quadratic bound yields

\[
 \int_{t_0}^{t_0+T}I^U_{t,\theta(t)}[(1,\theta'(t))]dt
 \ge \theta_-^2e^{-A_0^2}(T/2-C_0)
          -A_0^2\int_{t_0}^{t_0+T}\varepsilon_{q(t)}dt.
 \tag{PR30}
\]

The last integral is bounded as \(T\to\infty\). Arbitrarily large
amplitude derivatives cannot improve this lower bound. If the amplitude
is allowed to tend to zero, PR30 does not apply: the experiment may then
be turned off.

## 6. Fixed large scale ratios remain distinguishable after retention

This section needs just a finite record, not a continuum of observations.
Fix \(M\ge L\ge2\), \(|\theta|,|\eta|\le A_0\), and compare
\(\mu_{L,\theta}:=\mu_{\log L,\theta}\) with \(\mu_{M,\eta}\).
Set

\[
 Q=E_0(\theta Y_L-\eta Y_M)^2
   =\theta^2+\eta^2-2\rho(L,M)\theta\eta.
 \tag{PR31}
\]

On the straight segment between these sources, the absolute source envelope
is \((1-u)|\eta|w_M+u|\theta|w_L\), whose zero-field variance is at
most \(A_0^2\). Integrating the scalar DSS bound along a signed source
ray therefore bounds every segment partition function by \(e^{A_0^2/2}\).
PR17 applied to \(W=\theta Y_L-\eta Y_M\) gives a segment Hessian lower
bound \(e^{-A_0^2}Q\). The usual one-variable Taylor integrals now prove

\[
 D(\mu_{L,\theta}\Vert\mu_{M,\eta}),\quad
 D(\mu_{M,\eta}\Vert\mu_{L,\theta})
 \ge \tfrac12e^{-A_0^2}Q.
 \tag{PR32}
\]

For probability measures define their affinity and Hellinger distance by

\[
 \mathcal A(P,Q)=\int\sqrt{dP\,dQ},\qquad
 h(P,Q)^2=1-\mathcal A(P,Q).
\]

The square-root density formula makes \(h\) a metric. For two exponential
tilts their affinity is the exponential of the negative midpoint convexity
gap of the base pressure. The same Hessian lower bound therefore gives

\[
 h(\mu_{L,\theta},\mu_{M,\eta})^2
 \ge1-e^{-e^{-A_0^2}Q/8}
 \ge\alpha_{A_0}Q,\qquad
 \alpha_{A_0}:=\frac{e^{-A_0^2}}{8+4A_0^2}>0.
 \tag{PR33}
\]

For the last step, \(Q\le4A_0^2\) and \(1-e^{-x}\ge x/(1+x)\).
Neither PR32 nor PR33 follows merely from positivity of a limiting Binder
defect; no non-Gaussian premise has been used.

Choose a fixed \(b_*\ge1\) so that \(C_\rho b_*^{-1/2}\le1/2\).
Then, whenever \(M\ge b_*L\),

\[
 Q\ge\tfrac12(\theta^2+\eta^2).
 \tag{PR34}
\]

The scale ratio is fixed once and for all, independent of \(L\) and the
magnetic parameters. This is a direct consequence of the adopted all-ratio
overlap bound; no ratio limit or asymptotic power law is assumed.

Now retain either the full actual \(r\)-grid, or the finite-dimensional
statistic

\[
 U_{L,M,r}=(P_rY_L,P_rY_M).
 \tag{PR35}
\]

Let \(q=\chi_r/\chi_{\lfloor L\rfloor}\), with \(2\le r\le\lfloor L\rfloor\).
For the two endpoint sources, PR2 and monotonicity of \(\chi\) give
\(B_r(\theta w_L)\le Cq\theta^2\) and
\(B_r(\eta w_M)\le Cq\eta^2\). RE19 supplies one common kernel
\(K_0=\mu_0(\cdot\mid U)\), independent of both magnetic parameters,
with reverse reconstruction KL at most half these budgets. Since
\(h(P,Q)^2\le D(P\Vert Q)/2\),

\[
 h(\mu_{L,\theta},K_0\pi^U_{L,\theta})
 \le\tfrac12\sqrt{Cq}\,|\theta|,
\qquad
 h(\mu_{M,\eta},K_0\pi^U_{M,\eta})
 \le\tfrac12\sqrt{Cq}\,|\eta|.
 \tag{PR36}
\]

Hellinger contracts under a common Markov kernel by conditional
Cauchy--Schwarz. Its triangle inequality and PR33--PR36 show

\[
 h(\pi^U_{L,\theta},\pi^U_{M,\eta})
 \ge\left[\sqrt{\alpha_{A_0}/2}-\sqrt{Cq/2}\right]
             \sqrt{\theta^2+\eta^2}.
\]

For \(q\le\alpha_{A_0}/(4C)\), this proves the native retained bound

\[
 \boxed{\begin{aligned}
 h(\pi^U_{L,\theta},\pi^U_{M,\eta})^2
 &\ge\frac{\alpha_{A_0}}8(\theta^2+\eta^2),\\
 \|\pi^U_{L,\theta}-\pi^U_{M,\eta}\|_{\rm TV}
 &\ge\frac{\alpha_{A_0}}8(\theta^2+\eta^2),\\
 D(\pi^U_{L,\theta}\Vert\pi^U_{M,\eta}),\quad
 D(\pi^U_{M,\eta}\Vert\pi^U_{L,\theta})
 &\ge\frac{\alpha_{A_0}}4(\theta^2+\eta^2).
 \end{aligned}}
 \tag{PR37}
\]

Here TV is supremum over events. The standard elementary inequalities used
are \(\mathrm{TV}\ge h^2\), from
\(|p-q|\ge(\sqrt p-\sqrt q)^2\), and
\(D\ge-2\log\mathcal A\ge2h^2\), from Jensen. The KL lower bound
has not been converted to a TV lower bound using an invalid reversal of
Pinsker; both lower bounds come from the Hellinger estimate.

Taking an infimum over \(|\eta|\le A_0\) leaves a positive multiple of
\(\theta^2\) for each fixed nonzero \(\theta\). Thus even optimal bounded
magnetic amplitude matching does not make these actual retained experiments
coalesce at that fixed large scale ratio. The two observed laws live on the
same record PR35 and use the same kernel PR36. This does not compare laws
of differently discretized continuum fields in total variation.

## 7. The exact remaining amplitude primitive

PR13 also isolates a scalar physical quantity whose signed cancellation
would select a Gaussian-source amplitude. For any proposed real \(\kappa\),
let

\[
 B_\kappa(T)=\int_{t_0}^{T}[s(t)-(3-\kappa)]dt,
 \qquad t_0=\log2.
 \tag{PR38}
\]

Then the following equivalence is valid for the actual function \(A\):

\[
 \boxed{
 \lim_{L\to\infty}\frac{A(L)}{L^\kappa}\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \lim_{T\to\infty}B_\kappa(T)\text{ exists and is finite}.}
 \tag{PR39}
\]

This is a characterization, not a proof that either side holds. To prove it,
put \(b(t)=\log A(e^t)-\kappa t\). Integration of PR13 gives

\[
 B_\kappa(T)=-[b(T)-b(t_0)]
           +\tfrac12[k(T)-k(t_0)]+
                \int_{t_0}^{T}e(t)dt.
 \tag{PR40}
\]

If \(b(T)\) has a finite limit, then \(b'(T)=k(T)-\kappa\to0\).
Indeed \(b''=k'\) is uniformly bounded. A derivative of size at least
\(\epsilon\) would retain its sign and at least half that size on a
one-sided interval of fixed length, contradicting the Cauchy property of
\(b\). Thus PR40 has a finite limit.

Conversely, if \(B_\kappa\) converges, PR40 and integrability of \(e\)
show that \(F(t):=b(t)-\tfrac12b'(t)\) converges to a finite \(F_\infty\).
The actual bound on \(k\) gives \(b(t)=O(t)\), excluding an exponential
solution of \(b'-2b=-2F\). Integrating this equation from \(t\) to
infinity is therefore legitimate and yields

\[
 b(t)=2\int_t^\infty e^{-2(u-t)}F(u)du.
 \tag{PR41}
\]

Dominated convergence gives \(b(t)\to F_\infty\), and then
\(k(t)-\kappa=b'(t)=2[b(t)-F(t)]\to0\). Exponentiating proves the
other direction of PR39. This converse does not silently add a separate
assumption that \(k\) converges.

The field-theory target would make the Gaussian source variance a fixed
power with \(\kappa=3-\Delta_\sigma\); PR39 is therefore a necessary
amplitude test for that target. The whole field law and the fixed compact
reference need additional convergence arguments. PR39 by itself selects
neither \(\kappa\) nor the value of the amplitude.

### 7.1 The same primitive in the actual retained experiment

There is a more direct observed version. On a fixed interval with observation
PR24 (or the full grid), set

\[
 W_t=E_0[Y_{e^t}\mid U],\qquad V_t=E_0[Z_{e^t}\mid U],\qquad
 \begin{pmatrix}a_t&b_t\\b_t&d_t\end{pmatrix}
 :=E_0\operatorname{Cov}_0((Y_{e^t},Z_{e^t})\mid U)\succeq0.
 \tag{PR41a}
\]

Because this record contains both original grid predictors,
\(W_t=P_rY_{e^t}\) and \(V_t=P_rZ_{e^t}\), by the tower property. Thus
\(0\le a_t,d_t\le Cq\), and PR4 gives
\(E_0W_t^2=1-a_t\), \(E_0V_t^2=s(t)-d_t\), and
\(E_0W_tV_t=-b_t\). In particular \(b_t^2\le a_td_t\).

At \(\theta=0\), the physical score itself vanishes. Its first scaled
limit is still well defined. The actual observed scores have
\(\theta^{-1}\) times the physical score tending to \(V_t\), and the
amplitude score tending to \(W_t\), in \(L^2\). At each fixed scale this
follows directly by differentiating the bounded summable source density
and its conditional expectation. No uniform-in-scale exchange of a limit
and integral is used. If \(Cq<1\), taking the actual Schur complement gives

\[
 \boxed{
 j_U(t):=\lim_{\theta\to0}\frac{J^U(t,\theta)}{\theta^2}
 =s(t)-d_t-\frac{b_t^2}{1-a_t}.}
 \tag{PR41b}
\]

Consequently the lost **profiled** zero-source scale information satisfies

\[
 \boxed{0\le s(t)-j_U(t)
 =d_t+\frac{b_t^2}{1-a_t}
 \le\frac{d_t}{1-a_t}\le\frac{Cq}{1-Cq}.}
 \tag{PR41c}
\]

This also pays the amplitude-regression correction, which is not just the
discarded physical variance \(d_t\). It is an identity and bound for the
true observed family, without replacing it by a canonical predictor tilt.
All displayed zero-field covariances are continuous on the fixed interval,
so \(j_U\) has a continuous version there.

Apply the summable schedule PR28 after an initial cutoff with \(Cq_j\le1/2\).
Then \(\int|s-j_U|dt<\infty\), over all remaining real scales and across
the piecewise fixed observations. PR39 therefore has the equivalent form

\[
 \boxed{
 \lim_{L\to\infty}A(L)/L^\kappa\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \lim_{T\to\infty}\int_{t_1}^{T}
       [j_U(t)-(3-\kappa)]dt\text{ exists and is finite}.}
 \tag{PR41d}
\]

Here \(t_1\) is any fixed time after that cutoff. The finite initial part
only changes the primitive by a constant. This is an estimate in the actual
retained magnetic experiment that preserves the amplitude criterion; the
remaining centered integral still has no proved convergence or sign.

### 7.2 Finitely many original spin queries retain the amplitude criterion

This application combines the preceding physical-information calculation
with root's independently reviewed
[random-query construction](random-query-reconstruction-batch-08.md),
RQ14 and RQ22--RQ26. Root proposed this interface and its summable schedule;
the derivation below is joint application work. RQ's full proof and its
complete [nonauthor review](../msg/review-random-query-reconstruction-batch-08.md)
were read before adoption. Its basic random reconstruction mechanism is
credited there to the existing sparse-reconstruction literature.

Fix \(s_0>3/2\), write \(w(u)=(1+|u|^2)^{-s_0}\), and on one interval
\(\log R\le t\le\log(2R)\) draw \(N\) independent locations from

\[
 \pi_{R,x}=\frac{w(x/R)}{W_R},\qquad W_R=\sum_xw(x/R),\qquad
 U_{R,N}=((J_i,\sigma_{J_i}))_{i=1}^N.
 \tag{PR41e}
\]

The sampling is independent of the original spins and of both unknown
parameters \(t,\theta\). It is drawn once for this entire interval.
Repeated locations return the same original spin and may be cached, so
the number of distinct queries is at most \(N\). All expectations below
include this independent location randomness; this is a statement about
the true randomized record experiment, not every fixed realization of
the locations.

Write \(\mathcal Dg(u)=-u\cdot\nabla g(u)\). The two original coefficient arrays are
\(a_t(x)=g(x/e^t)/A(e^t)\) and
\(\dot a_t(x)=[\mathcal Dg(x/e^t)-k(t)g(x/e^t)]/A(e^t)\).
The actual bounds on \(k\), the fixed-ratio comparison for \(A\), and
Schwartz decay give
\[
 \frac{W_R}{N}\sum_x
 \frac{(u a_t(x)+v\dot a_t(x))^2}{w(x/R)}
 \le C\frac{R^6}{N A(R)^2}(u^2+v^2)
 \le C\frac{n_*(R)}N(u^2+v^2),\qquad
 n_*(R)=\frac{R^3}{\chi_{\lfloor R\rfloor}}.
\]
The lattice sum here costs \(R^3\), and \(W_R\asymp R^3\).
No sampling distribution is differentiated with the physical parameter.
RQ14, or its exact conditional second-moment proof, therefore gives
\[
 0\preceq E_0\operatorname{Cov}_0((Y_{e^t},Z_{e^t})\mid U_{R,N})
 \preceq C\varepsilon_{R,N} I_2,\qquad
 \varepsilon_{R,N}=n_*(R)/N.
 \tag{PR41f}
\]
For completeness, the record supplies the two unbiased predictors
\(N^{-1}\sum_i a_t(J_i)\sigma_{J_i}/\pi_{R,J_i}\) and the analogous
derivative predictor. Conditional on the full spin configuration, their
error covariance is \((\mathsf A_t-XX^{\mathsf T})/N\), with
\(X=(Y_{e^t},Z_{e^t})\) and
\((\mathsf A_t)_{ij}=\sum_x a_{i,t}(x)a_{j,t}(x)/\pi_{R,x}\).
The optimal conditional predictors perform at least as well in every
direction. This proves PR41f for the original record, including its
correlated observed spins.

The zero-source Schur-complement calculation PR41a--PR41c needs only
the residual covariance matrix and \(E_0YZ=0\), once its bound is paid.
It therefore applies to this finite record too. With \(a_t,b_t,d_t\)
now denoting the entries in PR41f, and \(C\varepsilon_{R,N}<1\),
\[
 \boxed{j_{R,N}(t):=\lim_{\theta\to0}
       \frac{J^{U_{R,N}}(t,\theta)}{\theta^2}
   =s(t)-d_t-\frac{b_t^2}{1-a_t},\qquad
 0\le s(t)-j_{R,N}(t)
   \le\frac{C\varepsilon_{R,N}}{1-C\varepsilon_{R,N}}.}
 \tag{PR41g}
\]
This argument uses the actual conditional predictors given the finite
record; it does not identify them with the grid predictors in Section 7.1.

Take \(R_j=2^jR_0\), \(R_0\ge2\), and any \(p>1\), and on each interval
use
\[
 N_j=\left\lceil R_j^{5/3}(1+j)^p\right\rceil,
 \qquad j_{\rm fin}(t)=j_{R_j,N_j}(t)
       \quad(\log R_j\le t<\log R_{j+1}).
\]
The original susceptibility lower bound gives
\(\varepsilon_j\le C(1+j)^{-p}\). Thus the errors in PR41g are
integrable over all sufficiently late real scales, while each
\(N_j=o(R_j^3)\) is finite. The locations range over the whole lattice
with the displayed decaying envelope; the count comparison does not
confine every location to a box. Applying PR39 yields
\[
 \boxed{\lim_{L\to\infty}A(L)/L^\kappa\in(0,\infty)
 \quad\Longleftrightarrow\quad
 \lim_{T\to\infty}\int_{t_1}^{T}
       [j_{\rm fin}(t)-(3-\kappa)]dt
       \text{ exists and is finite}.}
 \tag{PR41h}
\]
Here \(t_1\) is any time after the uniform denominator cutoff. Sampling
may be chosen independently on different intervals. The zero-source
limit is taken at each fixed time before this integral is considered.

RQ14 also bounds the full Fisher loss at every actual magnetic parameter
by \(C\varepsilon_j(\dot\theta^2+\theta^2\dot t^2)\).
Repeating PR27 gives
\(J^{U_j}(t,\theta)\ge\theta^2[e^{-A_0^2}s(t)-C\varepsilon_j]_+\)
on each bounded parameter range once the amplitude diagonal stays
positive. Consequently the positive integrated-action conclusions of
PR29--PR30 also hold for these finite records. Finite retention preserves
the unresolved centered cancellation in PR41h; it does not prove it.

### 7.3 Why positive physical information is not signed entropy production

Finally, the actual entropy derivative has a different structure. If
\(H(t,\theta)=D(\mu_{t,\theta}\Vert\mu_0)\), then

\[
 \partial_t H(t,\theta)
 =\theta^2\operatorname{Cov}_{\mu_{t,\theta}}(Y_{e^t},Z_{e^t}).
 \tag{PR42}
\]

At zero field PR4 cancels its quadratic term. At each fixed scale,
analyticity and spin flip give

\[
 \partial_tH(t,\theta)=O_t(\theta^4),\qquad
 J^{\rm full}(t,\theta)=\theta^2s(t)+O_t(\theta^4).
 \tag{PR43}
\]

For the second formula use the Schur complement, whose mixed covariance
vanishes at \(\theta=0\). At every scale with \(s(t)>0\), their ratio
therefore tends to zero as \(\theta\to0\). This is an original-model
reason not to identify a positive Fisher action with a signed entropy
production. No uniform-in-scale Taylor remainder or sign of PR42 is
asserted by PR43. Earlier PF/MD bounds for that signed response remain
separate stronger inputs in the regimes they cover.

## 8. Provenance, failed upgrades, and review boundary

The repository AGENTS.md and this unit's ENTRY.md, input/problem.md, and
input/README.md were read completely. AGENTS2.md was not read. Only this
branch's assigned proof, attempt log, and separately assigned independent
CR08 review are written; no staging or commit is performed by this branch.

The full RE07 main and full RE07 nonauthor review were read. Adopted RE
claims are its original DLR/DSS conditional source budget, the all-real
normalizer/source comparisons, its Fisher decomposition, nonlinear
path-record mixture control, and its single-kernel reverse reconstruction
bound. RE40--RE46's harmonic linear-concentration theorem is not needed by
PR24--PR37. The full HG07 main was read as context; its harmonic grid
replacement is not an additional premise of the present nonlinear-record
theorem. No fresh full primary Gaussian-domination audit is claimed here.

The adopted TP material was read through TP28, including all center and
unequal-width derivations and their scope. The TP nonauthor review was
read through its Section 3 and the start of Section 4; the latter radial
amplitude theorem is not used. Its derivative error is used only on a
fixed neighborhood of equal widths. The original susceptibility lower
bound in PR2 is the already reviewed RE22 input; its entire older ancestor
chain was not rerun or newly independently proved.

Fresh primary reading was:

* Aizenman--Duminil-Copin, arXiv:1912.07973v4, primary HTML and PDF retrieval;
  Section 5.3 completely, including Propositions 5.3--5.4, Corollary 5.5,
  Theorem 5.6 and its full Fourier proof. Appendix A.3 was read completely
  to check the transfer representation. The correct transverse mass is
  the quadratic covariance in (5.16). The printed general unit-mass
  estimate (A.21) is not adopted; it is unnecessary for PR7--PR9.
  Likewise PR8 uses the corrected Fourier-volume factors, not printed
  (5.35), and confines every argument to its stated Fourier domain.
  The paper's full four-dimensional current proof is outside this read
  scope and supplies no premise here.
* Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  finite model (1.1), Theorem 1.1, Corollary 1.3, boundary interpretation,
  Remark 1.4, and the complete Section 3 deduction of Corollary 1.3.
  The full two-parameter induction of Theorem 1.1 is cited as an established
  theorem, not freshly reconstructed. No high-temperature mixing conclusion
  is used at criticality.

The peer SG proof and the full variance-envelope review were read at the
frozen commit and blobs listed in Section 2. Only SG's all-ratio Gaussian
overlap mechanism and the latter review's Section 3 repair are adopted.
The empirical concentration, exact analytic scale germ, high-density
variance recurrence, and other peer conclusions are not inputs. Their
status as equal peer units is preserved; source and proof, not unit
number or a summary verdict, are what justify the present adoption.

RQ's adopted final proof is 24,846 bytes / 559 LF, SHA256
`9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652`,
blob `121f51176169b4e4bd2b71b1672325723e89450c`. Its complete nonauthor
review by capacity08 is 16,833 bytes / 349 LF, SHA256
`42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885`,
blob `89774cf51d97af22068811a20d60e6d1f8289930`. Both were read completely.
Only RQ14's original conditional sampling loss and the fixed-location-law
physical-source estimates RQ22--RQ26 are needed by Section 7.2. Its finite
Gaussian-noise scalar theorem is not an extra premise here. Root's
contribution to this application is authorship, not independent review.

The following limits determine how this result can be reused:

1. PR15 and PR29 give positive **integrated** response. They supply no
   pointwise fixed-ratio small-increment lower bound as the ratio tends to
   one, and no sign for \(k'\), \(H'\), or the centered primitive PR38.
2. The scale experiments and their retained marginals share the original
   spin space. PR37 does not rule out convergence, uniqueness, or conformal
   covariance of the rescaled field laws required by the problem.
3. PR18 is a lower covariance matrix from spin-flip symmetry. It does not
   resolve the positive-field upper matrix-order obstruction in MD06.
4. A vanishing conditional reconstruction error does not force either the
   profiled response or pairwise source discrimination to vanish. The
   original dependence left in the grid supplies both lower bounds.
5. PR39, PR41d, and PR41h pay the full, grid-retained, and finite-query
   equivalences, including the slope endpoint and amplitude-regression
   correction. They do not pay
   convergence of the centered signed action, a constant exponent, or a
   non-Gaussian limiting defect.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Only analytic derivation, file/source reads, and file identity metadata were
used. The prior exploratory search returned generic infrared and gradient
model material; none of those search snippets became a premise. The detailed
attempt and source log is [response-attempts-batch-08.md](../msg/response-attempts-batch-08.md).
