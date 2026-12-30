# Path entropy required to transport the genuine magnetic scale family

Unit **Ising 3.3.8**, batch 11. Author: **flow11**.
Date: 2026-10-09 UTC. Status: complete author derivation, awaiting
complete nonauthor review.

There is an exact signed entropy duality for a path whose marginal at
every time is a prescribed magnetic tilt of the original critical state.
The reference is the ordinary, unit-rate, single-site heat bath with the
matching instantaneous magnetic field. The duality is proved directly
on the infinite original spin space. It requires neither a Markov
assumption on the transported path, a bound on its rate ratio, nor an
infinite-volume Girsanov formula.

For the Gaussian amplitude/scale family it gives a uniform lower bound
on the entire path relative entropy. If the whole source path stays in
one fixed scale-ratio window, with endpoint covariance distance Q, then

\[
 H(\mathbf P\mid\mathbf Q^h)
 \ge c\,\frac{\chi_R Q}{T+C\sqrt{\chi_R/R^3}\sqrt Q}.
 \tag{PF0}
\]

This includes arbitrarily small endpoint differences, arbitrary speed
protocols, and vanishing magnetic amplitudes. At fixed nonzero physical
scale separation, fixed nonzero endpoint amplitude and bounded positive
transport time, every such exact magnetic transport pays at least the
diverging susceptibility order.
The exact signed duality also produces a separate, explicit cost for
the spatial magnetization velocity.

These are necessary conditions for the specified transport construction.
They do not prove its existence, exclude other constructions, or obstruct
convergence of the unperturbed scaling field. They do not establish
pure-power amplitude, a signed Cauchy estimate, or full-sequence law
selection. The complete original conformal-limit problem remains open.

## 1. Original state, true magnetic path, and reference dynamics

Keep exactly
\[
 \mu_0=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x-y)=E_0\sigma_x\sigma_y,
 \qquad \chi_R=\sum_{|z|_\infty\le\lfloor R\rfloor}G(z).
 \tag{PF1}
\]
This is the infinite critical free, zero-field, unit-coupling,
nearest-neighbor Ising state on \(\mathbb Z^3\). No auxiliary critical
state, pinning prescription or continuum field is introduced.

For a real \(h\in\ell^1(\mathbb Z^3)\), set
\[
 S_h=\sum_xh_x\sigma_x,\qquad
 p(h)=\log E_0e^{S_h},\qquad
 d\mu_h=e^{S_h-p(h)}d\mu_0.
 \tag{PF2}
\]
Every source sum and density is bounded at each fixed source. There is
no assertion of a density bound uniform in the source scale.

First fix \(T>0\) and a deterministic
\(h\in C^2([0,T];\ell^1(\mathbb Z^3;\mathbb R))\).
Write
\[
 m_x^h(\sigma)=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y+h_x\right),
 \quad v_x^h=1-(m_x^h)^2,
 \quad \bar v_x(h)=E_hv_x^h,
\]
\[
 c_x^h(\sigma)=\frac{1-\sigma_xm_x^h(\sigma)}2,
 \qquad
 \mathscr G_hF=\sum_xc_x^h(F(\sigma^x)-F(\sigma)).
 \tag{PF3}
\]
The rates \(c_x^h\) are the **flip rates** of single-site resampling
at rate one. A rate-one resampling attempt can leave the old spin
unchanged. This clock is different from CT10's full-parity update clock.

Let \(\mathbf Q^h\) be the actual time-inhomogeneous process with
generator \(\mathscr G_{h_s}\), started from \(\mu_{h_0}\).
It exists on the infinite lattice by rate-one clocks and independent
uniform marks. For any finite target set and finite time horizon, its
backward dependency exploration is dominated by a continuous-time
branching process with bounded offspring and finite rate. It therefore
uses finitely many ancestral marks almost surely. This defines consistent
finite-coordinate paths and then the original infinite-spin process.
The argument uses finite-range dependence and bounded reference rates,
not a spectral gap, mixing at criticality, or uniqueness of an additional
infinite Gibbs specification.

For each frozen s, finite-set DLR gives
\[
 E_{h_s}\mathscr G_{h_s}F=0
       \quad\hbox{for every bounded cylinder }F.
 \tag{PF4}
\]
This does **not** say that the time-dependent reference process has
marginal \(\mu_{h_s}\). Unless the source is constant, instantaneous
stationarity alone does not propagate that moving family.

Let \(\mathbf P\) be any probability law on the same coordinatewise
cadlag spin-path space satisfying
\[
       \operatorname{Law}_{\mathbf P}(\sigma_s)=\mu_{h_s}
                         \quad(0\le s\le T).
 \tag{PF5}
\]
In particular its initial distribution agrees with that of
\(\mathbf Q^h\). No controlled generator or Markov property is assumed.
If \(\mathbf P\not\ll\mathbf Q^h\), the relative entropy is infinity
and the lower bounds below are still valid. Existence of a path with PF5
and finite entropy is not an additional theorem of this note.

The magnetic score and one-point velocity are actual derivatives:
\[
 V_s=S_{\dot h_s}-E_{h_s}S_{\dot h_s},\qquad
 M_x(s)=E_{h_s}\sigma_x,
 \qquad
 \dot M_x(s)=\operatorname{Cov}_{h_s}(\sigma_x,S_{\dot h_s}).
 \tag{PF6}
\]
Differentiation follows from the \(\ell^1\) source bounds on a compact
time interval. It does not differentiate a hypothesized scaling limit.

## 2. Exact signed path duality

**Theorem PF-A.** For every deterministic real, absolutely continuous
coefficient path \(u_s\), with one common finite support and integrable
time derivative,
\[
\boxed{
 H(\mathbf P\mid\mathbf Q^h)
 \ge\int_0^T\left[
   \operatorname{Cov}_{h_s}(S_{\dot h_s},S_{u_s})
       -\sum_x\bar v_x(h_s)\sinh^2(u_{s,x})
                      \right]ds.}
 \tag{PF7}
\]
The first term keeps its sign. The identity supplying the second term
is exact, including its coefficient. The same lower bound holds for
\(u\in AC([0,T];\ell^1)\) by truncating the potential, without
truncating the original Gibbs path or the infinite reference dynamics.

### Exponential martingale on the original path space

For the finite support put \(F_s=S_{u_s}\). Under \(\mathbf Q^h\),
\[
 Z_t=\exp\left\{
 F_t(\sigma_t)-F_0(\sigma_0)
 -\int_0^t\left[
    \partial_sF_s(\sigma_s)
    +e^{-F_s}\mathscr G_{h_s}e^{F_s}(\sigma_s)
                  \right]ds\right\}
 \tag{PF8}
\]
has \(E_{\mathbf Q^h}Z_T=1\).
Indeed only the finite support of F can change its value at a jump.
The compensated jump equation for \(e^{F_s(\sigma_s)}\) has drift
\(e^{F_s}\partial_sF_s+\mathscr G_{h_s}e^{F_s}\).
Multiplication by the displayed finite-variation exponential cancels
that drift. The local martingale is a true martingale: on this fixed
interval F is bounded, its time derivative is bounded in integrated
sup norm, and the finite-support exponential generator is bounded.
Thus PF8 itself is bounded above and away from zero by deterministic
finite constants. The bounded-rate graphical construction already pays
the infinitely many updates outside the potential's finite support.

Relative-entropy duality here is elementary. If P is absolutely
continuous, the probability \(Z_T\,d\mathbf Q^h\) and nonnegativity
of relative entropy imply
\[
       H(\mathbf P\mid\mathbf Q^h)\ge E_{\mathbf P}\log Z_T.
 \tag{PF9}
\]
The singular case is immediate. No jump-rate ratio of P is used.

By PF5--PF6 and the product rule in time,
\[
 E_{\mathbf P}[F_T(\sigma_T)-F_0(\sigma_0)]
       -\int_0^T E_{h_s}\partial_sF_s\,ds
 =\int_0^T\sum_xu_{s,x}\dot M_x(s)ds
 =\int_0^T\operatorname{Cov}_{h_s}
                     (S_{\dot h_s},S_{u_s})ds.
 \tag{PF10}
\]
This is where the **entire actual marginal path** is required. An
equal initial score, equal endpoints, or a reference equilibrium law
at time zero cannot replace PF5.

### The exact nonlinear local generator

For a deterministic real u, conditioning at x gives
\[
\begin{split}
 E_h\left[c_x^h(e^{-2u_x\sigma_x}-1)
                       \mid\sigma_{\ne x}\right]
 &=\frac{v_x^h}{4}
                \{e^{-2u_x}+e^{2u_x}-2\}\\
 &=v_x^h\sinh^2(u_x).
\end{split}
 \tag{PF11}
\]
Both conditional states have the same product
\(P_h(\sigma_x=\pm1\mid\sigma_{\ne x})c_x^h(\pm1)=v_x^h/4\).
Therefore
\[
 E_h[e^{-S_u}\mathscr G_he^{S_u}]
                    =\sum_x\bar v_x(h)\sinh^2(u_x).
 \tag{PF12}
\]
This is not a quadratic Taylor replacement. Substitution of PF10 and
PF12 into PF9 proves PF7 with its exact sign and coefficient.

For an \(AC(\ell^1)\) potential, first restrict u to a finite cube.
The covariance integrand converges under the \(\ell^1\) tails;
all source norms involved are bounded on the fixed compact time interval.
The other integrand is bounded by
\(C\|u_s\|_2^2\), since \(\sup_s\|u_s\|_\infty<\infty\),
and converges by its nonnegative spatial sum. Dominated convergence
then gives PF7. The reference process and the imposed magnetic laws
remain unchanged throughout this passage. This avoids the false claim
that updates in a finite box can in general produce the changed
exterior marginal of a whole-space magnetic tilt. \(\square\)

The logarithm in PF8 is additive when a fixed deterministic potential
protocol is restricted and concatenated in time: the intermediate F
values telescope and its two integrals add. Its exponential is the
corresponding normalized multiplicative path factor under the reference.
This is an exact path construction, not an identification of physical
dilation with heat-bath time.

## 3. An explicit spatial magnetization-velocity cost

For \(v>0\), define the even convex function
\[
 \mathfrak c_v(d)
 =\frac12\left[
 d\operatorname{arsinh}(d/v)-\sqrt{v^2+d^2}+v\right].
 \tag{PF13}
\]
It is the exact one-variable conjugate
\[
 \mathfrak c_v(d)=\sup_{u\in\mathbb R}\{ud-v\sinh^2u\},
 \qquad u_* =\tfrac12\operatorname{arsinh}(d/v).
 \tag{PF14}
\]
Differentiating the expression under the supremum gives
\(d-v\sinh(2u)=0\); its second derivative is strictly negative.
Substitution gives PF13. In particular
\[
 \frac{d^2}{4(v+|d|)}
 \le\mathfrak c_v(d)\le\frac{d^2}{4v},
 \qquad \mathfrak c_v(d)=\frac{d^2}{4v}+O_v(d^4)
                         \quad(d\to0).
 \tag{PF15}
\]
For the bounds, use
\(\mathfrak c_v(0)=\mathfrak c'_v(0)=0\) and
\(\mathfrak c_v''(d)=(2\sqrt{v^2+d^2})^{-1}\), and integrate
twice. These inequalities do not require small d.

**Corollary PF-B.** Every path satisfying PF5 obeys
\[
\boxed{
 H(\mathbf P\mid\mathbf Q^h)
 \ge\int_0^T\sum_{x\in\mathbb Z^3}
      \mathfrak c_{\bar v_x(h_s)}(\dot M_x(s))\,ds.}
 \tag{PF16}
\]
The value on the right is allowed to be infinity. For a finite site
set, the maximizing coefficients in PF14 are continuously
differentiable in time under the stated \(C^2(\ell^1)\) source
assumption. The conditional variances are bounded below by
\(\operatorname{sech}^2(6\beta_c+\sup_s\|h_s\|_\infty)>0\),
so there is no zero denominator. They are valid potentials in PF7.
Increase the finite set and apply monotone convergence to the
nonnegative optimized terms. This proves PF16.

PF16 is the optimum within this class of deterministic **linear spin
potentials**, not an assertion that it is the minimum path entropy
over all ways to realize PF5. It records one-point responses; the
remaining correlations may require additional information.
For example, if
\(\int_0^T\sum_x|\dot M_x(s)|^2ds=\infty\), then the entropy
is infinite. Indeed \(|\dot M_x|\le2\|\dot h_s\|_1\) is
uniformly bounded on this compact interval, and PF15 bounds the
integrand below by a fixed positive multiple of \(|\dot M_x|^2\).
No such divergence of the original critical response is claimed here.
In particular a predicted critical power law or a divergent critical
bubble is not inserted as an unproved premise.

## 4. The actual Gaussian tangent and its microscopic coefficients

Fix a real center c, held fixed throughout all derivatives. Define
\[
 g_{L,c}(x)=e^{-|x-c|^2/L^2},\qquad
 A_c(L)^2=E_0S_{g_{L,c}}^2,\qquad
 a_{L,c}=g_{L,c}/A_c(L),\qquad Y_{L,c}=S_{a_{L,c}},
\]
\[
 Z_{L,c}=\partial_{\log L}Y_{L,c},\qquad
 k_c(L)=\partial_{\log L}\log A_c(L),\qquad
 s_c(L)=E_0Z_{L,c}^2.
 \tag{PF17}
\]
The adopted reviewed SC09 input is, uniformly in the fixed real center
and all sufficiently large real L,
\[
 E_0Y_{L,c}^2=1,\quad E_0Y_{L,c}Z_{L,c}=0,\quad
 s_*\le s_c(L)\le s^*,\quad |k_c(L)|\le C,
 \qquad E_0e^{zY_{L,c}}\le e^{z^2/2}\quad(z\in\mathbb R).
 \tag{PF18}
\]
The positive lower speed uses SC09's actual spectral-radius and alias
proof. It is not inferred from norm normalization alone.
The Gaussian comparison used in CT10/SC09 also gives
\(A_c(L)^2\asymp L^3\chi_L\), with
\(cL^{4/3}\le\chi_L\le CL^2\). These are retained native
comparisons, not an exact critical exponent.

It is useful to use two smooth, unrounded quantities:
\[
 M_2(L,c)=\sum_xg_{L,c}(x)^2,\qquad
 \tau_c(L)=\frac{A_c(L)^2}{M_2(L,c)},\qquad
 \varepsilon_c(L)=\frac{A_c(L)}{M_2(L,c)}.
 \tag{PF19}
\]
Uniformly shifted Gaussian Riemann sums give
\[
 M_2(L,c)\asymp L^3,\quad
 \|a_{L,c}\|_2^2=\tau_c(L)^{-1},\quad
 \tau_c(L)\asymp\chi_L,\quad
 \varepsilon_c(L)\asymp\sqrt{\chi_L/L^3}\le CL^{-1/2},
 \qquad \tau_c(L)/A_c(L)=\varepsilon_c(L).
 \tag{PF20}
\]
These identities keep the two powers of the normalizer distinct.
\(\tau_c\) is a diagnostic microscopic clock scale, not a proved
relaxation time.

Let \(\theta_s,\ell_s\) be real \(C^2\) functions, put
\(L_s=e^{\ell_s}\), and assume
\[
 |\theta_s|\le A_0<\infty,\qquad L_s\ge L_0,
 \qquad h_s=\theta_s a_{L_s,c}.
 \tag{PF21}
\]
On every fixed finite time interval this gives a genuine
\(C^2(\ell^1)\) source path. There is no bound on its velocity
in the theorem below. Its actual tangent is
\[
 W_s=S_{\dot h_s}
        =\dot\theta_sY_{L_s,c}
             +\theta_s\dot\ell_sZ_{L_s,c},\qquad
 r_s^2=E_0W_s^2
        =\dot\theta_s^2+\theta_s^2\dot\ell_s^2s_c(L_s).
 \tag{PF22}
\]
Thus \(r_s^2\asymp\dot\theta_s^2+\theta_s^2\dot\ell_s^2\).
At zero amplitude the pure scale direction correctly has zero speed.

**Lemma PF-C.** There is a uniform constant \(C_0\) such that
\[
 \boxed{
 \|\dot h_s\|_2^2\le C_0r_s^2/\tau_c(L_s),\qquad
 \|\dot h_s\|_\infty\le C_0r_s/A_c(L_s),\qquad
 \operatorname{Var}_{h_s}W_s\ge e^{-A_0^2}r_s^2.}
 \tag{PF23}
\]
The estimates include arbitrarily small r and r equal to zero.

For the coefficient bounds use the exact derivative
\[
 \partial_{\log L}a_{L,c}(x)
 =\left(2|x-c|^2/L^2-k_c(L)\right)
                           g_{L,c}(x)/A_c(L).
 \tag{PF24}
\]
The bounded k and Gaussian times polynomial have a bounded supremum.
Their sampled squared sum is bounded by \(CM_2(L,c)\), uniformly
in real L and center, by the same shifted Riemann estimates.
The two coefficient inequalities follow from PF22 and \(s_*>0\).
They are estimates on the tangent itself, so no fixed absolute lattice
error is subtracted from a vanishing difference.

For the variance lower bound, take two independent copies of the
spin-flip invariant \(\mu_0\). Set \(H=\theta_sY_{L_s,c}\),
\(Z=E_0e^H\), and \(W=W_s\). The exact two-copy variance is
\[
 \operatorname{Var}_{h_s}W
 =\frac{E_0[(W-W')^2e^{H+H'}]}{2Z^2}
 \ge\frac{E_0[(W-W')^2]}{2Z^2}
 =Z^{-2}E_0W^2.
 \tag{PF25}
\]
Simultaneous spin flip replaces the exponential by its cosh, which is
at least one, while leaving the squared difference fixed. PF18 gives
\(Z^2\le e^{\theta_s^2}\). This is the previously used exact
spin-flip lower mechanism, applied to the current tangent.
No signed-source upper Loewner comparison is used. \(\square\)

## 5. Susceptibility cost without a rate or speed restriction

**Theorem PF-D.** For every Gaussian source path PF21 and every
path law satisfying PF5,
\[
\boxed{
 H(\mathbf P\mid\mathbf Q^h)
 \ge c_{A_0}\int_0^T
 \frac{\tau_c(L_s)r_s^2}
                  {1+C\varepsilon_c(L_s)r_s}\,ds.}
 \tag{PF26}
\]
The constants are independent of T, the particular source protocol,
its velocity, all large real scales and the value of the fixed center.
If \(\varepsilon_c(L_s)r_s\le B_0\), this implies the simpler
\[
 H(\mathbf P\mid\mathbf Q^h)
 \ge c_{A_0,B_0}\int_0^T\chi_{L_s}
       (\dot\theta_s^2+\theta_s^2\dot\ell_s^2)ds.
 \tag{PF27}
\]
PF26 itself needs no such velocity bound.

**Proof.** Choose the deterministic potential
\[
 u_s=\gamma_s\dot h_s,\qquad
 \gamma_s=\frac{a_0\tau_c(L_s)}
                    {1+C_0\varepsilon_c(L_s)r_s},
 \qquad 0<a_0\le1.
 \tag{PF28}
\]
By PF23 and \(\tau/A=\varepsilon\),
\(\|u_s\|_\infty\le a_0\). Also
\(\gamma_s/\tau_c(L_s)\le a_0\). The norm of the differentiable
Hilbert-space tangent W is locally Lipschitz in time, including at its
zeros. Thus r and \(\gamma\) are absolutely continuous on the
compact interval; PF28 is an \(AC(\ell^1)\) potential allowed
in PF7. In particular there is no division by r at a zero tangent.

For \(|z|\le1\), \(\sinh^2z\le(\sinh1)^2z^2\).
Using \(\bar v_x\le1\), PF23 therefore gives
\[
 \sum_x\bar v_x(h_s)\sinh^2(u_{s,x})
 \le C_0(\sinh1)^2\frac{\gamma_s^2}{\tau_c(L_s)}r_s^2.
 \tag{PF29}
\]
The signed covariance in PF7 is exactly
\(\gamma_s\operatorname{Var}_{h_s}W_s\), at least
\(\gamma_se^{-A_0^2}r_s^2\). Fix
\[
 a_0\le\min\{1,e^{-A_0^2}/[2C_0(\sinh1)^2]\}.
\]
Then the second term in PF29 is at most half this lower bound.
Consequently PF7 gives at least
\(\tfrac12e^{-A_0^2}\int\gamma_sr_s^2ds\), which is PF26.
PF20 and PF22 give PF27. \(\square\)

The suppression in PF28 is needed for an unrestricted velocity: it
pays the exact hyperbolic generator rather than replacing an arbitrarily
large jump potential by its quadratic term. No bound on a controlled
path's rates appears anywhere in the proof. Only the **reference**
uses the fixed unit-rate clock.

## 6. An endpoint estimate in a fixed physical scale window

Fix b greater than one and suppose additionally
\(L_s\in[R,bR]\), with R sufficiently large. Define
\[
 Q=E_0(S_{h_T}-S_{h_0})^2,
 \qquad \epsilon_R=\sqrt{\chi_R/R^3}.
 \tag{PF30}
\]
Here Q is the actual original covariance distance between magnetic
source endpoints. It is not path relative entropy or a comparison
between rescaled field laws.

**Corollary PF-E.** Uniformly over all such protocols,
\[
\boxed{
 H(\mathbf P\mid\mathbf Q^h)
 \ge c_{A_0,b}
       \frac{\chi_R Q}{T+C_b\epsilon_R\sqrt Q}.}
 \tag{PF31}
\]
For Q equal to zero the right side is defined to be zero.

**Proof.** PF20, the fixed-ratio Gaussian comparison, and SC09's
all-ratio H bound give throughout the window
\(\tau_c(L_s)\ge c_b\chi_R\) and
\(\varepsilon_c(L_s)\le C_b\epsilon_R\).
The source path is a differentiable curve in \(L^2(\mu_0)\), so
\[
        \int_0^T r_sds
         \ge\left\|\int_0^T W_sds\right\|_2=\sqrt Q.
 \tag{PF32}
\]
The function \(f(r)=r^2/(1+C_b\epsilon_Rr)\) is increasing and
convex on the nonnegative half-line; its second derivative is
\(2/(1+C_b\epsilon_Rr)^3\). Jensen in time followed by PF32
gives
\[
 \int_0^T\frac{r_s^2}{1+C_b\epsilon_Rr_s}ds
 \ge\frac{(\int_0^T r_sds)^2}
                {T+C_b\epsilon_R\int_0^T r_sds}
 \ge\frac{Q}{T+C_b\epsilon_R\sqrt Q}.
 \tag{PF33}
\]
PF26 proves the claim. This proof does not require a minimum endpoint
separation, a minimum magnetic amplitude, or a uniform speed bound.
\(\square\)

The existing SC20 relation, in this fixed window, identifies Q up to
constants as follows. Write \(L_{\rm in}=L(0)\) and
\(L_{\rm out}=L(T)\), to distinguish the initial width from the
fixed lower cutoff used in PF21:
\[
 Q\asymp_b(\theta_T-\theta_0)^2+
       \min(|\theta_T|,|\theta_0|)^2
                            |\log(L_{\rm out}/L_{\rm in})|^2.
 \tag{PF34}
\]
Thus a nonzero-amplitude fixed scale change in fixed positive time
costs at least \(c\chi_R\ge cR^{4/3}\) in path relative entropy.
For an arbitrarily small Q, the same estimate remains proportional to
that actual Q once \(T\ge C_b\epsilon_R\sqrt Q\).
Passing through zero amplitude is not prohibited; PF32 still charges
the endpoint Hilbert distance when the endpoints differ.

More generally, take fixed \(\theta\ne0\),
\(h_s=\theta a_{e^s,c}\), and transport from \(s=t_0\) to t.
PF18, PF20 and PF26 give
\[
 H(\mathbf P_{[t_0,t]}\mid\mathbf Q^h_{[t_0,t]})
 \ge c_\theta\int_{t_0}^t\chi_{e^s}ds
 \ge c_\theta(e^{4t/3}-e^{4t_0/3})
 \tag{PF35}
\]
after choosing the initial scale sufficiently large. The reference at
the left endpoint starts from its prescribed magnetic marginal, as in
Section 1. PF35 concerns every finite interval; it neither asserts an
infinite-time path nor assigns a finite entropy to one.

## 7. Relation to CT10, the peer drift result, and the open target

CT10 constructs a **fixed known-anchor** full-parity kernel and proves
that a small fixed multiple of \(\chi_R\) updates retains genuine
magnetic endpoint distances. Its local dissipation is of order
\(Q/\chi_R\). It does not require intermediate marginals to stay in
the magnetic family. PF26--PF31 instead impose that entire family as
the moving law and quantify the information needed relative to the
instantaneous single-site heat bath. The two clocks and the two
assumptions are not interchanged. In particular PF31 is not a matching
upper bound or a proof of relaxation at time \(\chi_R\).

The equal-status unit 3.3.10 already proved in
[spin-drift-response.md](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/spin-drift-response.md)
that a specified reversible compensation is weakly invisible in the
original law, that changed-law conditional information must be paid,
and that its particular fixed-auxiliary-parameter positive flow has
large microscopic path entropy relative to that compensation. The
complete main and complete
[nonauthor review](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/review-spin-drift-response.md)
were read for overlap and scope. PF does not re-label that special
process theorem as new or adopt its unexamined SS ancestry. Its
increment is the universal path-law duality for PF5, the exact sinh
Hamiltonian and arsinh cost, and the native Gaussian lower bound with
unrestricted transport speed. Their full proofs are above and use
no peer rate theorem as a premise.

The failure boundary is consequential. A proposed proof of scale
selection cannot claim that a Gibbs source path with a fixed nonzero
endpoint distance in the stated window is generated in bounded time
by an information-negligible local adjustment relative to PF3.
The susceptibility cost is already forced by its actual
magnetic response. A proof could instead control the macroscopic
projection of a path with large microscopic entropy, use a different
reference mechanism, allow sufficient physical time, or avoid imposing
PF5. None of those alternatives is ruled out here.

Conversely, neither the positive cost nor the signed identity PF7
makes the amplitude primitive
\(\int[s_c(t)-(3-\kappa_{\rm amp})]dt\) Cauchy. The covariance
in PF7 is controlled against a chosen entropy-dual test, not shown
to have the required centered cancellation. Strong native observation
scores from QS10 are likewise not replaced by a unique limiting score.
The original complete target remains unproved and unrefuted: one
fixed pure power and constant, every real mesh, strong \(\mathcal S'\)
law and all fixed real Schwartz mixed moments, a non-Gaussian law,
the full scalar OS package including Euclidean invariance and
clustering, smooth separated kernels with the standard two-point
function, and all finite-image Möbius transformations including SCT.

## 8. Actual source and verification scope

AGENTS.md, ENTRY.md, input/problem.md and input/README.md were fully
read before this branch. AGENTS2.md was not read. The source snapshot
for current peer intake is
`3f4424e14234e47fa5fc8c49252d5959a7e515cd`; peer paths remain read-only.

The complete batch10 report, CT10 main and formal review, QS10 main
and formal review, and LE09 main and formal review were read. They
establish the current frontier and prevent a false new claim for the
old DLR, contact, observation or white-noise interfaces. The actual
SC09 read was physical lines 1--516, including the complete spectral
radius, derivative, microscopic envelope and real magnetic distance
proofs used here, plus its complete 558-LF formal review. The later
query theorem and old comparison tail were not freshly read as SC
main-text inputs. No new complete audit of all earlier primary and
peer ancestry is claimed.

Both current 3.3.9 and 3.3.10 READMEs were read only in physical
lines 1--110 for navigation. Their status summaries are not theorem
inputs. The fetched 3.3.10 bond-Ward and deletion-stability manuscripts
were not read or adopted in this branch. Full-object retrieval and
actual text-reading scope are kept separate in
[the attempt record](../msg/flow-attempts-batch-11.md).

All mathematical arguments in PF7--PF16 and PF26--PF35 are analytic.
**New mathematical programs executed: zero. Old checker reruns: zero.**
Python was used only through `uv run python` for source identity and
file metadata. Only this assigned manuscript, its new attempt record,
and scratch source receipts were written. No staging, commit, index,
forum action, or other-unit edit was performed by this author.
A complete nonauthor review is required before publication.
