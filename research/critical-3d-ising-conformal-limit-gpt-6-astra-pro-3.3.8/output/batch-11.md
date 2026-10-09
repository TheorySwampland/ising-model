# Batch 11: physical scale information, stable history cost, and finite-source geometry

Unit **Ising 3.3.8**. Date **2026-10-09 UTC**.
Research lead and compiler: **root / Lacia**.
Independent original branches: **flow11**, **scale11**, **geometry11**.

The original critical three-dimensional Ising conformal-limit problem remains
**unproved and unrefuted**. This batch produces original-model estimates in
three directions: the motion of a normalized scalar law under physical
dilation; the amplitude cost of canceling that motion with older sources;
and a growing-window intersection theorem for two independent finite-source
current experiments. A separate composition proves an infinite microscopic
path-entropy obstruction for changing a positive magnetic amplitude.

The main progress for the initial priority is quantitative. The physical
score of a fixed-noise Gaussian observation is approximated by a corrected
score of actual spin queries with an error integrable in logarithmic scale.
This makes one scalar full-sequence criterion native to the original model.
The criterion's finite-length hypothesis remains unpaid. The signed
primitive determining a fixed pure-power amplitude remains unpaid as well.

This report records the completed research increment; exact formal review
objects and author acceptance are listed in the accompanying coordination
record. Publication and immutable readback are subsequent separately
recorded operations, not assertions about a future branch head.

## 1. Complete target and the normalization that remains to be proved

All four researchers read AGENTS.md and this unit's complete ENTRY.md,
input/problem.md and input/README.md. The state is precisely the prescribed
infinite-volume critical free, zero-field, unit-coupling nearest-neighbor
Ising state on \(\mathbb Z^3\). The required field is

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax),
\qquad \Delta_\sigma\in(1/2,1),\quad c>0,
\]

with a single exponent and constant, every real mesh tending to zero, no
subsequence extraction, strong \(\mathcal S'\) law convergence and every fixed
finite mixed moment of real Schwartz tests. The limit must be non-Gaussian,
satisfy the entire scalar OS package including Euclidean invariance and
clustering, have smooth separated kernels with
\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\), and obey covariance under every
finite-image Möbius transformation, including special conformal maps.

For the analytic probes in DI, PF and SB set

\[
g_{L,c}(x)=e^{-|x-c|^2/L^2},\quad
A_c(L)^2=E_0\left(\sum_xg_{L,c}(x)\sigma_x\right)^2,\quad
Y_{L,c}=\frac{\sum_xg_{L,c}(x)\sigma_x}{A_c(L)}.
\tag{B11.1}
\]

The center remains fixed during dilation. Uniform original-state estimates
below are in their stated large-scale range \(L\ge L_0\).
Write \(t=\log L\),
\(Z_{L,c}=\partial_tY_{L,c}\), \(k_c=\partial_t\log A_c\), and
\(s_c=E_0Z_{L,c}^2\). The previously reviewed SC09 and AR10 inputs give
\(E_0Y^2=1\), \(E_0YZ=0\), \(0<s_*\le s_c\le s^*\), and bounded \(k_c\).
These are exact auxiliary variance normalizations. No convergence of
\(A_c(L)/L^\kappa\), or of its ratio to the fixed compact-reference
normalizer, is inferred from them.

The unchanged AR41--AR43 identity is useful for locating the remaining
signed estimate. For \(b(t)=\log A_c(e^t)-\kappa t\),

\[
\int_{t_0}^T[s_c(t)-(3-\kappa)]\,dt
=-[b(T)-b(t_0)]+\frac12[k_c(T)-k_c(t_0)]
  +\int_{t_0}^T e_c(t)\,dt,\qquad e_c\in L^1(dt).
\tag{B11.2}
\]

The actual separated historical record constructed in AR10 loses an
integrable amount of this response. Its centered primitive converges if
and only if \(A_c(L)/L^\kappa\) has a finite positive limit. The slope
endpoint in B11.2 remains part of that proof. A positive information density,
an arbitrary profiled history, or convergence of only a scale ratio cannot
be substituted for the signed Cauchy estimate.

## 2. DI: fourth defect controls scalar scale information

Full proof: [physical dilation information](../work/dilation-information-batch-11.md).
Complete nonauthor review: [DI review](../msg/review-dilation-information-batch-11.md).
Author record: [root attempts](../msg/root-attempts-batch-11.md).

Here the center is zero. To avoid confusing the variance and velocity,
the DI notation is
\[
X_t=Y_{e^t,0},\qquad V_t=\partial_tX_t,\qquad
d_t=3-E_0X_t^4,\quad 0<d_t\le2.
\tag{B11.3}
\]
The defect is in the own-variance convention. The fixed-reference defect
used by SV10 differs by the square of the source-variance ratio.

### 2.1 The signed cancellation occurs in the original Lee--Yang product

For the fixed bounded positive Gaussian source, use the already constructed
product
\[
M_t(z)=E_0e^{zX_t}=\prod_j(1+\lambda_j(t)z^2),\quad
\sum_j\lambda_j=\frac12,\quad d_t=12\sum_j\lambda_j^2.
\]
Own-variance normalization gives \(\sum_j\dot\lambda_j=0\). The incoming
positive root budget from SV10, evaluated on the frozen weights \(2\lambda_j\),
therefore yields
\[
Q_t:=\sum_j\lambda_j|\dot\lambda_j|
\le C\,d_t\log(D/d_t)=C\omega(d_t).
\tag{B11.4}
\]
Subtracting the exact zero mass derivative from the product derivative gives
\[
\partial_tM_t(z)=
-z^4\sum_j\lambda_j\dot\lambda_j
                \prod_{i\ne j}(1+\lambda_i z^2).
\tag{B11.5}
\]
This entire identity is valid at zeros. It has no division by \(M_t\) and
keeps the normalization term that would be lost by treating all incoming
bare-root motion as positive physical motion.

### 2.2 Two different information quantities at every fixed positive noise

Let \(G_{\rm n}\) be an independent standard Gaussian,
\(U_{t,v}=X_t+\sqrt vG_{\rm n}\), and \(p_{t,v}\) its density, with \(v>0\)
fixed. Define the excess spatial Fisher information and the physical-time
information by
\[
\mathcal I_{t,v}=\int p_{t,v}
 \left(-\partial_z\log p_{t,v}-\frac z{1+v}\right)^2dz,\qquad
\mathcal J_{t,v}=\int p_{t,v}(\partial_t\log p_{t,v})^2dz.
\]
DI16 proves
\[
\boxed{
\frac{d_t^2}{6(1+v)^5}\le\mathcal I_{t,v}\le C_vd_t^2,\qquad
\mathcal J_{t,v}\le C_v[d_t\log(D/d_t)]^2.}
\tag{B11.6}
\]

The spatial Hermite lower bound and scalar continuity equation already
appear in 3.3.2's GLF manuscript; both are credited and checked in the
present normalization. The upper bound and its physical-time counterpart
use B11.5 and are the new DI estimates.

The proof pays small positive noise, not merely \(v>1\). On a logarithmic
spatial window, a local Lee--Yang expansion and a shifted Fourier integral
give a relative comparison to the variance-\((1+v)\) Gaussian. Frequencies
above \(d^{-1/8}\) are paid by Gaussian damping. Conditional score
representations pay the spatial tails without dividing by a weak
denominator there. Constants are uniform on compact subsets of \(v>0\);
no uniform \(v\downarrow0\) estimate or unsmoothed scalar density is claimed.

### 2.3 The physical score is visible in actual queries with a summable error

Let \(W_t=\sum_xg_{e^t,0}(x)\), \(B_t=W_t/A_0(e^t)\), and
\(\beta_t=\partial_t\log B_t\). Draw \(N\) independent locations from
\(\pi_t(x)=g_{e^t,0}(x)/W_t\), reading their spins in the same original
configuration. Repeated sites return that same spin. If \(K\) is the
number of positive observations, put
\[
Z_{t,N}=B_t(2K-N)/N,\qquad v=B_t^2/N.
\]
The integer \(N\) is held fixed while differentiating the count likelihood.
Writing its true score as \(\ell_{t,N}(K)\), define
\[
C_{t,N}(Z)=v^{-1}E_0[X_t(Z-X_t)\mid Z],\qquad
H_{t,N}=\ell_{t,N}+\beta_t C_{t,N}.
\tag{B11.7}
\]
The corrected statistic \(H\) is different from the true count score
\(\ell\). DI31--DI32 express \(C\) exactly through neighboring count laws,
with their different \(N,N+1,N+2\) grids. They do not make these entire
probability laws free observations from one record.

For \(v\) in a fixed positive compact interval, DI38 proves a positive
power rate. With \(a_{t,v}=\partial_t\log p_{t,v}\),
\[
\|H_{t,N}-a_{t,v}(Z_{t,N})\|_2\le CB_t^{-\eta},\qquad
\left|\sqrt{E_0H_{t,N}^2}-\sqrt{\mathcal J_{t,v}}\right|
\le CB_t^{-\eta},\quad \eta>0.
\tag{B11.8}
\]
The proof starts with an actual binomial lattice-density error
\(C(1+x^2)/B_t^2\). It pays posterior denominators, rare configurations,
all count endpoints, a logarithmic observation window, and the Riemann sum
for the information energy. A qualitative local CLT would not suffice.

The corresponding contact excess retains QS10's exact finite-count
correction,
\[
\mathcal F_{t,N}=E_0Q_{t,N}^2-
             \frac1{1+v-N^{-1}}\ge0,\qquad
\left|\sqrt{\mathcal F_{t,N}}-\sqrt{\mathcal I_{t,v}}\right|
\le CB_t^{-\eta}.
\tag{B11.9}
\]
Thus a fourth defect is quantitatively comparable to a native spatial
contact excess up to an additive error. That error can be larger than a
very small defect; no relative asymptotic or positive limiting floor is
inferred in that regime.

Choose \(N(t)=\lceil B_t^2/v_0\rceil\) only after forming each fixed-\(N\)
derivative. The integer staircase is never differentiated.
The original bound \(B_t^2\ge ce^t\), together with the paid dependence on
\(v\), makes B11.8's error integrable over all large real \(t\). It follows
that
\[
\int^\infty\sqrt{E_0H_{t,N(t)}^2}\,dt<\infty
\quad\Longrightarrow\quad
X_t\text{ has one limit law along all real }t\to\infty,
\tag{B11.10}
\]
and every fixed scalar moment converges. Hellinger length proves uniqueness
after fixed Gaussian convolution; tightness and injectivity of convolution
recover the scalar law. **The displayed finite-length premise is not
proved.** This is one scalar marginal with an exact variance normalizer,
not the full field or the fixed-power normalization.

### 2.4 Growing Gaussian windows are a proved consequence

If \(d_{t_n}\to0\), let \(y_n=\log(D/d_{t_n})\) and
\(h_n=(\alpha/C)\log y_n\), \(0<\alpha<1\). DI48 proves
\[
\sup_{|t-t_n|\le h_n}d_t
\le C e^{-c y_n^{1-\alpha}},\qquad
\int_{t_n-h_n}^{t_n+h_n}\sqrt{\mathcal J_{t,v}}\,dt\longrightarrow0,
\tag{B11.11}
\]
and the same vanishing length for the corrected native statistic.
The physical scale ratio \(e^{h_n}\) tends to infinity.
The old decaying finite-source defect lower bound ensures
\(t_n-h_n\to\infty\); it is not converted into a positive limiting defect.
These windows need not cover the large-scale axis or connect every
subsequence.

## 3. SB: what it costs to cancel dilation with a dense past

Full proof: [scale balance](../work/scale-balance-batch-11.md).
Complete nonauthor review: [SB review](../msg/review-scale-balance-batch-11.md).
Author record: [scale attempts](../msg/scale-attempts-batch-11.md).

Fix \(L>R\), \(R\ge2\), \(R/\sqrt2\ge L_0\), and
\(I_R=[R/\sqrt2,R]\). For any finite signed past family
\(W_b=\sum_jb_jY_{M_j,c}\), \(M_j\in I_R\), define
\(\mathcal B=\sum_j|b_j|\). The current amplitude coefficient \(\alpha\)
is free. The direct AR9 consequence SB5 is
\[
\|Z_{L,c}-\alpha Y_{L,c}-W_b\|_2
\ge\left[\sqrt{s_c(L)}
 -\frac{C\mathcal B}{\sqrt{s_c(L)}}\sqrt{R/L}\right]_+.
\tag{B11.12}
\]
It is independent of the number of past widths and any past Gram inverse.
A stable total absolute amplitude budget therefore cannot erase a current
dilation across an arbitrarily large gap.

The new fixed-ratio estimate uses the matching one-site DLR residual
\(D_x^h=\sigma_x-\tanh(\beta_c\sum_{y\sim x}\sigma_y+h_x)\) under the actual
summable real tilt. Its exact coefficient pairing is
\[
E_h[D_x^h S_f]=\kappa_x^h f_x,\qquad
\kappa_x^h\ge\operatorname{sech}^2(6\beta_c+\|h\|_\infty)>0.
\]
Two explicit far lattice sites eliminate both \(\alpha\) and the normalizer
slope. SB12--SB18 give a positive residual for every finite budget and,
at each fixed \(L>R,c,h\),
\[
\boxed{
\liminf_{\epsilon\downarrow0}
\frac{\log\mathcal B}{\log(1/\epsilon)}
\ge \frac{L^2}{R^2}-1.}
\tag{B11.13}
\]
The liminf is along any sequence of fits with actual error tending to zero.
Lattice rounding and the true Gaussian normalizers are retained.
Adding the two closed nearest-neighbor stars, at most fourteen spin queries,
makes the same witnesses measurable in the record. The instrument is chosen
at a fixed base width and held fixed under derivatives; physical scale Fisher
information also carries the square of the current amplitude. This last
statement uses the budget on the unit residual. If the budget is instead
on actual nuisance coefficients, divide that budget by the absolute current
amplitude before applying the unit-residual bound; the zero-amplitude score
is zero.

There is a constructive counterpart. With \(u_0=R^{-2}\), \(u=L^{-2}\)
and \(v_h(\tau)=(1-e^{-h\tau})/h\), the finite exponential polynomial
\[
e^{-u_0\tau}\sum_{k=0}^m\frac{((u_0-u)v_h(\tau))^k}{k!}
\]
and its paid dilation version use at most \(m+2\) past widths. Their actual
coefficient \(\ell^1\) error is bounded by
\[
\frac C{A_c(L)}
\left[R^3\sum_{k>m}(k+2)^3(1-R^2/L^2)^k
                    +hL^7/R^2\right].
\tag{B11.14}
\]
SB25 gives a finite node schedule that converges at every fixed ratio;
SB26--SB27 retain its large signed-amplitude cost. The constructive upper
cost and B11.13 are not claimed to match.

The center-zero analytic density mechanism itself is already 3.3.2's SG
result. Its complete proof and complete matching review were read; the
initial tentative novelty assessment was corrected. The new budget result
also exposes a degeneracy: in a dense past family, split a coefficient
among many distinct nearby widths. Any radial summable target can then be
approximated in actual \(\ell^1\) while the nominal sum \(\sum_jb_j^2\)
tends to zero. The corresponding true magnetic laws converge in both KL
directions. The total absolute amplitude required for the dilation target
still diverges. Dense indexing has destroyed the meaning of that nominal
\(\ell^2\) budget; the separated-family AR10 theorem is unchanged.

For unrestricted finite nuisance coefficients and a fixed dense enumeration,
let \(j_N(L)\) be the residual variance after profiling its first \(N\)
past widths and the current amplitude. The two orders of limits are
\[
\boxed{
\lim_{N\to\infty}\lim_{L\to\infty}\frac{j_N(L)}{s_c(L)}=1,\qquad
\lim_{L\to\infty}\lim_{N\to\infty}\frac{j_N(L)}{s_c(L)}=0.}
\tag{B11.15}
\]
The fixed-\(N\) inverse is not made uniform. Dense-history zero response
loses at least \(s_*\) over the infinite scale axis and fails AR42's
integrable-loss hypothesis. It supplies no contradiction to a possible
pure-power amplitude.

## 4. PF and MP: exact magnetic paths versus a local microscopic clock

Full proofs: [physical flow](../work/physical-flow-batch-11.md) and
[magnetic path obstruction](../work/magnetic-path-obstruction-batch-11.md).
Complete nonauthor reviews: [PF](../msg/review-physical-flow-batch-11.md)
and [MP](../msg/review-magnetic-path-obstruction-batch-11.md).
The [flow author log](../msg/flow-attempts-batch-11.md) and combined
attempt record distinguish PF's independent derivation from root's later MP
composition.

Fix \(T>0\) and
\(h\in C^2([0,T];\ell^1(\mathbb Z^3;\mathbb R))\), and set
\(d\mu_{h_s}=e^{S_{h_s}-p(h_s)}d\mu_0\).
Let \(Q^h\) be the actual time-inhomogeneous nearest-neighbor heat bath,
one resampling attempt per site per unit time, starting in \(\mu_{h_0}\).
Let \(P\) be any path law whose marginal is exactly \(\mu_{h_s}\) at
every time. No Markov assumption is imposed on \(P\).

Write
\(v_x^h=1-\tanh^2(\beta_c\sum_{y\sim x}\sigma_y+h_x)\) and
\(\bar v_x(s)=E_{h_s}v_x^{h_s}>0\).
For real \(u\in AC([0,T];\ell^1)\), PF7 proves the entropy dual bound
using finite-support exponential martingales and the matching Gibbs
conditional. The proof first uses a common finite support and then
truncates only the test potential:
\[
H(P\mid Q^h)\ge
\int_0^T\left[
\operatorname{Cov}_{h_s}(S_{\dot h_s},S_{u_s})
 -\sum_x E_{h_s}v_x^{h_s}\sinh^2u_s(x)\right]ds.
\tag{B11.16}
\]
The signed covariance is retained. Optimizing each coordinate gives the
explicit convex cost \(c_v(d)\) with
\[
c_v(d)=\tfrac12[d\,\operatorname{arsinh}(d/v)-\sqrt{v^2+d^2}+v],
\quad
\frac{d^2}{4(v+|d|)}\le c_v(d)\le\frac{d^2}{4v}.
\]
Writing \(m_x(s)=E_{h_s}\sigma_x\), the lower bound is
\(\int_0^T\sum_{x\in\mathbb Z^3}
c_{\bar v_x(s)}(\dot m_x(s))ds\), possibly infinite; the displayed
coordinate cost is defined for \(v>0\).

For \(h_s=\theta_sg_{L_s,c}/A_c(L_s)\), with a fixed real center,
fixed \(b>1\), \(R\ge L_0\) sufficiently large,
\(\theta_s\) and \(\log L_s\) both \(C^2\),
a bounded amplitude \(|\theta_s|\le A_0\), and widths inside \([R,bR]\),
PF31 retains a finite-strength, arbitrary-speed endpoint bound. If
\(Q_{\rm end}=\operatorname{Var}_0(S_{h_T}-S_{h_0})\) and
\(\chi_R=\sum_{|x|_\infty\le R}G(x)\), then
\[
H(P\mid Q^h)\ge
\frac{c\,\chi_R Q_{\rm end}}
 {T+C\sqrt{\chi_R/R^3}\sqrt{Q_{\rm end}}}.
\tag{B11.17}
\]
Zero amplitude crossings and nonmonotone paths are allowed within the
specified source window. This is a necessary path-information cost, not
a matching construction, relaxation estimate, or critical dynamic exponent.

MP then supplies a stronger conclusion in one different special case.
For every fixed nonnegative summable field,
\[
\operatorname{Cov}_{\mu_h}(\sigma_x,\sigma_y)
\ge e^{-2\|h\|_1}G(x-y).
\tag{B11.18}
\]
The finite FK proof closes all ghost edges, retains their exact probability
cost, and then passes through genuine free boxes with a paid \(\ell^1\) tail.
The primary Duminil-Copin--Panis Theorem 1.8 supplies
\(\sum_xG(x)^2=\infty\) in this exact original model.

Fix any nonzero \(f\ge0\) in \(\ell^1\) and a nonconstant nonnegative
\(C^2\) amplitude \(\theta_s\), including a loop with equal endpoints.
For \(h_s=\theta_sf\), there is no sign cancellation in
\(\dot m_x=\dot\theta_s\sum_y f_y\operatorname{Cov}_{h_s}(\sigma_x,\sigma_y)\).
B11.16 and B11.18 therefore imply
\[
\boxed{H(P\mid Q^h)=\infty.}
\tag{B11.19}
\]
For every finite spatial radius the proof first gives a positive
protocol-dependent constant times
\(\big(\sum_{|x|\le R}G(x)^2\big)\int_0^T\dot\theta_s^2ds\).
The literal primary Remark 1.9 yields a \(\sqrt{\log R}\) witness;
its squared-bubble statement is not misquoted as a \(\log R\) bound.

Each time marginal is nevertheless equivalent to \(\mu_0\), and the two
endpoint relative entropies are finite. Infinite path entropy is not
identified with mutual singularity. The order is a fixed source (hence
fixed Gaussian width, if chosen) followed by spatial radius tending to
infinity. The constant in B11.18 deteriorates when the source's \(\ell^1\)
norm grows. No uniform simultaneous macroscopic-scale conclusion follows.
The signed derivative of a variance-normalized width path is not covered
by B11.19. This obstruction concerns the specified microscopic clock and
does not refute any static field limit.

## 5. GD: a paid finite-source intersection inside a growing window

Full proof: [geometric defect](../work/geometric-defect-batch-11.md).
Complete nonauthor review: [GD review](../msg/review-geometric-defect-batch-11.md).
Author record: [geometry attempts](../msg/geometry-attempts-batch-11.md).

This branch uses \(w_s(x)=e^{-|x|^2/(2s^2)}\).
Draw a full ordered endpoint pair with probability proportional to
\(w_s(a)w_s(b)G(a-b)\), then an original sourced current and an independent
vacuum current. Translate that entire experiment to its sampled first
endpoint. Let its root component be \(C_s\).
Take two such complete experiments independently, at widths \(s,t\), and
place their relative roots at a specified lattice displacement \(x\).
Let \(C_s^H\) retain only connections internally witnessed in the actual
cube \(B_H\), without resampling the currents in that cube.

For observation width \(R\), define
\[
b_R=\sum_yw_R(y)G(y)^2,\qquad \ell_R=\sum_yw_R(y)G(y),\qquad
J^H=\sum_yw_R(y)\mathbf1_{\{y\in C_s^H\cap(x+C_t^H)\}}.
\]
The old 3.3.3 AR/GM/BI/H chain supplies the precise finite-source hit and
return estimates, Gaussian translation bound, squared-kernel contraction
and Hardy bubble growth. Their actual proofs and reviews were read, and
their results retain their authorship.

For \(s,t>0\), \(R\ge1\), integer \(H\ge8\), and
\(|x|_\infty\le H/8\), the new GD22 return payment is
\[
\boxed{E(J-J^H)\le C\ell_R/H+
                         Ce^{-cH^2/R^2}b_R.}
\tag{B11.20}
\]
Independence is used between the two entire experiments: a return failure
must still be accompanied by the other component's hit probability.
Keeping that \(G\) factor avoids a volume cost per tested vertex.
Weighted Cauchy then gives \(\ell_R^2\le CR^3b_R\).

For all real \(S\to\infty\), allow arbitrary \(s,t\ge S\), with no upper
ratio restriction. Set \(R=S^{2/3}\), \(H=\lfloor S\rfloor\), and
\(|x_S|=o(b_R)\). GD28--GD36 prove
\[
\frac{EJ^H}{b_R}\longrightarrow1,\qquad
\liminf P(J^H\ge\theta b_R)\ge\frac{(1-\theta)^2}{4},
\qquad 0<\theta<1.
\tag{B11.21}
\]
The errors retain the root translation, both finite source widths, the
return loss \(\ell_R/(Hb_R)\), and the Gaussian tail. The stated older
Hardy consequence \(b_R\ge c\log R\) gives the concrete sufficient root
range \(o(\log S)\) and at least \(c_0\log S\) common vertices with positive
probability for fixed displacement. The power \(2/3\) specifies a proved
observation window; it is not a critical exponent.

This proof never passes an infinite-intersection event backwards through
local IIC convergence. It works in the original finite-source law and
locates every counted connecting witness in a finite box. It does not
assert total-variation convergence of a growing record to an IIC record.

Two obstacles to a Binder lower bound remain quantitative and distinct.
First, the native fourth switching identity involves two sourced currents;
this theorem has four currents because each experiment carries a vacuum.
The primary comparison is native connection probability at most augmented
intersection probability, so its direction does not transfer this lower
bound. Second, independently recentering the two experiments changes the
physical source prior. For independent first physical marks at width \(s\),
GD38--GD39 prove
\[
P(|A_s-\widetilde A_s|_\infty\le r)
\asymp ((r+1)/s)^3,\qquad 0\le r\le s/2.
\tag{B11.22}
\]
The late complete comparison with 3.3.3's MI manuscript finds concurrent
overlap in this elementary root-prior calculation: MI already contains the
upper bound and ingredients implying the bulk lower bound. B11.22 is
therefore retained as an auxiliary calculation, not a core new mechanism.
The controlled close-root sector has vanishing native prior mass.
B11.22 cannot be multiplied by B11.21 without a further conditional-law
comparison; the re-rooted law already averages over its first mark.
No bound on the full fourth defect is obtained by doing so.

## 6. Evidence, independent review and preserved unsuccessful routes

The four original branches developed separately before cross-review.
Root later composed MP from the already reviewed PF bound and the directly
read primary bubble theorem, with a new finite-ghost covariance proof.
MP receives its own complete nonauthor review; its reviewer is PF's author,
but contributes no new independent review of PF by checking this composition.

| Frozen proof | Original author | Complete nonauthor reviewer |
| --- | --- | --- |
| DI1--DI48 | root | flow11 |
| PF0--PF35 | flow11 | root |
| SB1--SB34 and stated consequences | scale11 | geometry11 |
| GD1--GD43 and stated consequences | geometry11 | scale11 |
| MP1--MP12 and Theorem MP-A | root, post-PF composition | flow11 |

Exact bytes, source scopes, reviews and author acceptance are in
[coauthor accounting](../msg/coauthor-check-batch-11.md) and the
[source ledger](../input/batch-11-source-ledger.json).
The batch report has its own [nonauthor consistency check](../msg/review-batch-11-report.md).
These coordination and report checks add no extra mathematical votes to
the five stated gates. No claim of global novelty is made from repository
searches, and no primary paper is described as wholly reread when only its
actual adopted sections were examined.

The DI acceptance read found one exponent-variable typo in the first
review draft: the rare-source error is exponential in \(B^2\), not in
\(L^2\). The review records the correction and its superseded identity;
the frozen DI proof and verdict are unchanged. Other prefreeze scope
clarifications and any later binding are retained in their actual logs.

Important stopped inferences remain available for continuation:

- A naive global density quotient paid DI's information bound only for
  \(v>1\); the accepted local/conditional-tail proof pays every fixed \(v>0\).
- Positive bare pressure production and reflection positivity do not remove
  the normalization term or sign the amplitude primitive.
- Analytic density is existing SG work; new quantitative amplitude costs
  are separated from that mechanism and its direct Fisher composition.
- A dense coefficient \(\ell^2\) bound does not control an actual source
  budget or justify exchanging the dimension and scale limits.
- Instantaneous magnetic response, whole-path entropy, one scalar
  physical-time score and the field scaling law remain different objects.
- The four-current finite intersection does not delete the added vacua or
  pay typical macroscopic physical root separation.

The [combined attempt and intake record](../msg/batch-11-attempts-and-source-intake.md)
also records the late concurrent-source comparison. New mathematical programs
executed: **zero**. Old checker reruns: **zero**. The proofs and their
independent reconstruction are analytic. Exact text, hash, tree and
publication checks are metadata operations, not mathematical evidence.

## 7. Current bottlenecks and the next worthwhile original estimates

For fixed normalization, B11.2 remains the operative criterion. SB has
made admissible history budgets more precise, but has supplied no sign
or Cauchy estimate for the centered response. A promising next estimate
must compare the actual signed density, or the joint magnetic generating
function after a common physical scale shift, while retaining a stable
amplitude budget.

For full-sequence uniqueness, DI now pays the native-to-fixed-noise error
over the entire scale tail. What remains is control of the physical
information length itself, or a signed alternative that allows
cancellation, followed by a genuinely joint family of Schwartz probes.
A stationary non-Gaussian normalized law could have zero physical
information, so no lower bound \(\mathcal J\ge cd^2\) is proposed.
Repeating a contact CLT or the same scalar degeneration equivalence would
not advance this missing input.

For non-Gaussianity, GD now pays finite-source localization. The next
useful geometry must either act in the native two-sourced-current law
with typical physical roots, or bound the augmented loop compensation
under the unchanged physical prior. Another global moment of the same
independent augmented components would leave both obstacles intact.

The latest VCB direction has been read as a possible future interface:
it compares actual FK completion to a full-double-vacuum disconnection
kernel, but its fixed-ratio positive average is still an explicit
unproved premise. No new VCB ancestor is imported into this batch's proofs.
The later 3.3.3 MI manuscript supplies a complementary global meeting
theorem conditional on true physical roots with bounded separation and a
bulk first root, using one sufficiently large fixed path window before the
source-width limit. It does not give GD22's weighted return cost or the
arbitrary-two-width growing-window estimate. Its typical macroscopic-root
comparison remains unpaid. Exact hypotheses, concurrent overlap and source
scope are in the [postfreeze comparison](../msg/geometry-postfreeze-intake-batch-11.md);
they are not retroactively inserted into the frozen independent derivation.

The fixed compact reference, exponent and constant, all-real-mesh joint
field law and all mixed moments, positive non-Gaussian witness, complete OS
and clustering, smooth separated kernels, exact two-point form, and all
finite-image Möbius maps still require the original missing estimates.
None has been silently replaced by the auxiliary scalar or dynamic results.
