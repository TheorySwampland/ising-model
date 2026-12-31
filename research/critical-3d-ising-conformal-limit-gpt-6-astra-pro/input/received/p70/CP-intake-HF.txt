# A growing upper-coupling window in genuine free boxes

Ising 3.3.2. Research batch 107, 2026-10-12 UTC. Formation author:
`thermal_frontier`. Root proposed checking whether the newly paid complete
current likelihood could close the free-boundary bridge and pointed out
the smaller trace on the zero-residue branch. The author derived the
finite-box comparison, full-source tail treatment, simultaneous schedule,
and appendix below. The complete independent review by
`magnetic_envelope_review` is adopted at its explicit source boundary;
see [the review and exact formation binding](review-growing-upper-coupling-free-box-window.md).
Root read the complete manuscript and review and accepts their stated scopes.
Root contributed to formation and is not counted as an independent reviewer.

The original fixed-power non-Gaussian conformal-limit problem remains
open. The result here is a window for the actual nearest-neighbor Ising
model at a coupling **above** its critical value, in a simultaneously
growing genuine free box. The parameter \(\beta\) is inverse temperature
(or dimensionless coupling): for \(\delta>0\), \(\beta_c+\delta\)
lies on the ordered side and corresponds to physical temperature below \(T_c\).
It improves the previously read upper-coupling
free-box condition \(\delta_NN^2\to0\): the new sufficient window permits
\(\delta_NN^2\to\infty\) at a specified slow rate. No infinite-volume
supercritical law is substituted for these finite boxes.

There are two proofs serving different observables. Spin moments use an
ordered-coupling sandwich and the local spin likelihood. The complete
marked native **parity** component additionally uses CT and the exact
free-box inside-record comparison. That component is not the complete
positive support of a sourced-plus-vacuum pair used in LNR.

## 1. Models and a general local likelihood budget

Let \(\mu_c\) be the prescribed infinite critical free, zero-field,
nearest-neighbor Ising state on \(\mathbb Z^3\). For an integer \(R\),
write

\[
 D_R=\{x:|x|_\infty<R\},\qquad
 E_R^{\mathrm{int}}=\sum_{\substack{\{x,y\}\subset D_R\\x\sim y}}
                         \sigma_x\sigma_y.
 \tag{HF1}
\]

Every unoriented edge is counted once. For \(\delta\ge0\), define

\[
 d\mu_{R,\delta}^{\mathrm{loc}}
 =\frac{e^{\delta E_R^{\mathrm{int}}}}
        {\mu_c e^{\delta E_R^{\mathrm{int}}}}\,d\mu_c,
 \qquad
 \nu_{R,\delta}=\mu^{\mathrm f}_{D_R,\beta_c+\delta}.
 \tag{HF2}
\]

The first model changes the finitely many internal couplings of \(D_R\)
and retains coupling \(\beta_c\) outside. The second model has only the
vertices of \(D_R\), every internal coupling exactly
\(\beta_c+\delta\), zero field and free boundary. It is a finite
homogeneous model. There are no crossing edges in that second model.

Put

\[
 \epsilon_{R,\delta}
 =\sqrt{\chi^2(\mu_{R,\delta}^{\mathrm{loc}}\Vert\mu_c)}.
 \tag{HF3}
\]

For a nonzero summable source \(w\ge0\), let
\(Q_{c,w}\) and \(Q_{R,\delta,w}^{\mathrm{loc}}\) be the respective
marked native parity-component laws: ordered marks have their actual
\(w_xw_yG(x,y)/V(w)\) probabilities, a single original sourced current
is sampled, and its odd-edge component containing the first mark is
retained together with both marks and all its internal odd edges.
Coincident marks and marked singletons remain in this definition. Let

\[
 \alpha_{R,\delta}
 =\sup_{0\ne w\in\ell^1,\ w\ge0}
 \big\|Q_{R,\delta,w}^{\mathrm{loc}}-Q_{c,w}\big\|_{\rm TV}.
 \tag{HF4}
\]

The complete integer-current theorem CT supplies a source-uniform upper
bound tending to zero for HF4; the map taking the odd component is the
same map at both couplings. No claim about the positive two-current
component is made through that map.

Fix the GLH envelope constants for a cube of diameter \(3R\), coefficient
bound one, and its function \(h(R)\to\infty\). Rounding only changes
these fixed constants. LHC, GLH and CT give

\[
 \delta_RR^2=o(h(R))
 \quad\Longrightarrow\quad
 \epsilon_{R,\delta_R}\to0,\qquad
 \alpha_{R,\delta_R}\to0.
 \tag{HF5}
\]

In particular \(h(R)=O(\log\log R)\), and every physical coupling is
positive. The appendix gives another sufficient budget on the
zero-residue branch. The finite-box argument first treats
\(\epsilon\) and \(\alpha\) as the actual errors in HF3--4, so its
boundary estimate is visible independently of the chosen thermal window.

## 2. Exact deletion comparison, including source mass outside the box

The credited P331 localization theorem gives, for every compact source
supported in \(\Lambda_N=\{|x|_\infty\le N\}\),

\[
 e_{c,w}(R):=Q_{c,w}(C\not\subset D_R)
 \le \rho(N,R):=\min\{1,C_0N/(R-N)\},\qquad R\ge2N.
 \tag{HF6}
\]

Its proof uses the critical reflected-current screen and sliding
infrared estimate before any scale limit. It applies to arbitrary
nonnegative weights, without a diffuse-source assumption. In particular
the right side need not vanish at a fixed ratio \(R/N=L\).

Here is the exact arbitrary-graph comparison needed after the local tilt.
In a finite free graph \(H\), let the nonnegative source \(w\) be
arbitrary; it may have mass outside an induced subgraph \(D\). Denote
its variance in \(H\) by \(V_H\), and the variance of
\(w\mathbf1_D\) in the free graph \(D\) by \(V_D>0\). Write
\(t_e=\tanh J_e\) and
\(Z_{\rm ev}(U)=\sum_{\partial\eta=\varnothing}t^\eta\)
on the induced graph \(U\). For any complete legal marked record
\(r=(a,b,C,\xi)\) lying in \(D\), its exact probabilities satisfy

\[
 Q_H(r)=\frac{w_aw_bt^\xi Z_{\rm ev}(H\setminus C)}
                  {Z_{\rm ev}(H)V_H},\qquad
 Q_D(r)=\frac{w_aw_bt^\xi Z_{\rm ev}(D\setminus C)}
                  {Z_{\rm ev}(D)V_D}.
 \tag{HF7}
\]

The even-partition insertion ratio is increasing under enlargement by
finite GKS, hence

\[
 \frac{Z_{\rm ev}(H\setminus C)}{Z_{\rm ev}(H)}
 \le\frac{Z_{\rm ev}(D\setminus C)}{Z_{\rm ev}(D)}.
\]

Together with \(V_D\le V_H\), this gives exactly

\[
 Q_H(r)\le(V_D/V_H)Q_D(r)\le Q_D(r),
\]

\[
 \boxed{
 \|Q_H-Q_D\|_{\rm TV}=Q_H(C\not\subset D),\qquad
 0\le1-V_D/V_H\le Q_H(C\not\subset D).}
 \tag{HF8}
\]

Indeed the difference has one sign on every inside record, and \(Q_D\)
is supported on those records. Summing the stronger first inequality
proves the variance statement. The proof never used
\(\operatorname{supp}w\subset D\); outside marks simply contribute
to the exit event. Thus the extension to a source with a tail is part
of this finite calculation, without renormalizing away that tail.

At each fixed \(N,R,\delta,w\), the same formulas pass to the
infinite locally perturbed law. The starting critical parity component
is finite almost surely for each fixed pair by the credited screen.
The countable source mixture preserves this property. At fixed local
perturbation, CT's exact strictly positive density identifies the
locally perturbed current law and makes it mutually absolutely
continuous with the critical law. The parity component is therefore
also finite almost surely under that law. Each particular finite
record is a cylinder event, including the absence of its crossing
odd edges. Pass HF7's inequality from common free outer boxes to
these cylinders. Summing over the countable finite records gives
HF8. For a full summable source, first restrict its marks to a finite
set; the exact mark-tail error is \(1-V_B/V\to0\), then restore
the source at that fixed scale. The independent outer-volume limit is
taken before any \(N\to\infty\) or growing coupling-perturbation schedule.

Consequently, whenever \(w\mathbf1_{D_R}\ne0\), the genuine free-box native law at increased coupling
\(Q^{\mathrm f}_{R,\delta,w\mathbf1_{D_R}}\) satisfies

\[
 \boxed{
 \big\|Q^{\mathrm f}_{R,\delta,w\mathbf1_{D_R}}-Q_{c,w}\big\|_{\rm TV}
 \le e_{c,w}(R)+2\alpha_{R,\delta}.}
 \tag{HF9}
\]

To check the two error payments, CT gives
\(Q^{\mathrm{loc}}(C\not\subset D_R)
\le e_{c,w}(R)+\alpha_{R,\delta}\).
HF8 identifies this probability with the free-box/local-law TV;
one more triangle inequality costs the second \(\alpha\).
No reflected-current estimate is asserted for the inhomogeneous law.

## 3. The spin variance needs only the ordered-coupling sandwich

Write

\[
 V_c(w)=\mu_c\Big(\sum_xw_x\sigma_x\Big)^2,\quad
 V^{\mathrm f}_{R,\delta}(w)=
 \nu_{R,\delta}\Big(\sum_{x\in D_R}w_x\sigma_x\Big)^2.
\]

Ordinary GKS, first for the finite graph and then in a common free
exhaustion, gives

\[
 V^{\mathrm f}_{R,0}(w)
 \le V^{\mathrm f}_{R,\delta}(w)
 \le V^{\mathrm{loc}}_{R,\delta}(w\mathbf1_{D_R})
 \le V^{\mathrm{loc}}_{R,\delta}(w).
 \tag{HF10}
\]

The lower critical variance is at least
\((1-e_{c,w}(R))V_c(w)\) by HF8. The positive-source repeated-label
fourth bound \(\mu_c M_w^4\le3V_c(w)^2\) gives

\[
 \left|\frac{V^{\mathrm{loc}}_{R,\delta}(w)}{V_c(w)}-1\right|
 =\left|\mu_c[(L-1)(M_w^2/V_c(w)-1)]\right|
 \le\sqrt2\,\epsilon_{R,\delta}.
\]

Thus the actual free box at increased coupling obeys the particularly simple bound

\[
 \boxed{
 1-e_{c,w}(R)
 \le\frac{V^{\mathrm f}_{R,\delta}(w)}{V_c(w)}
 \le1+\sqrt2\,\epsilon_{R,\delta}.}
 \tag{HF11}
\]

This part does not need CT. It also does not require a lower bound on
the critical source potential at vertices near the free boundary.
Such a bound would be an unjustified replacement for HF10 in a
marked-energy argument. The direct spin sandwich avoids that problem.

## 4. Full Gaussian and Schwartz source tails at their actual normalizer

Fix any nonzero nonnegative \(\psi\in C_c^\infty\), and use the
original critical normalization

\[
 \Gamma_N^2=\mu_c\Big(\sum_x\psi(x/N)\sigma_x\Big)^2.
 \tag{HF12}
\]

For every fixed nonzero nonnegative Schwartz function \(r\), put
\(w_N(x)=r(x/N)\), and write
\(\chi_j=\sum_{|z|_\infty\le j}G_c(z)\).
Critical positive-cone and sliding estimates imply

\[
 \Gamma_N^2\asymp N^3\chi_{\lfloor N\rfloor},\qquad
 V_c(w_N)\asymp_r\Gamma_N^2.
 \tag{HF13}
\]

For clarity, the lower bound follows by retaining a cube on which the
fixed source is positive, counting displacements in that cube, and
using sliding at a fixed ratio. For the upper bound, partition the
lattice into cubes of side \(\lceil N\rceil\). Every cube sum has
variance at most \(C N^3\chi_{\lfloor N\rfloor}\). Covariance
Cauchy--Schwarz and the summable block suprema of a Schwartz source
give the required bound. These arguments are valid for every
sufficiently large real \(N\), with rounding absorbed in fixed
constants.

The same block argument treats the tail without differentiability of
its sharp cutoff. For any fixed \(q>0\), if
\(w_N^{M}=w_N\mathbf1_{\Lambda_{MN}}\), then

\[
 \frac{V_c(w_N-w_N^M)}{\Gamma_N^2}\le C_{r,q}M^{-2q},
 \qquad
 0\le1-\frac{V_c(w_N^M)}{V_c(w_N)}
 \le C_{r,q}M^{-q}.
 \tag{HF14}
\]

To see the first assertion, use a block-decay exponent greater than
three and another \(q\) powers on the tail. The \(L^2\) triangle
inequality for the block sums gives a tail norm
\(C_{r,q}M^{-q}\Gamma_N\). The second assertion follows from
\(V(w)-V(w^M)=2\operatorname{Cov}(M_{w^M},M_{w-w^M})
+V(w-w^M)\), positivity and covariance Cauchy--Schwarz.

Conditioning both original marks to lie in \(\Lambda_{MN}\) gives
exactly the source \(w_N^M\) law with conditioning probability
\(V_c(w_N^M)/V_c(w_N)\). Hence HF6 and HF14 imply, whenever
\(2M N\le R\),

\[
 e_{c,w_N}(R)
 \le C_{r,q}M^{-q}
       +\min\{1,C_0MN/(R-MN)\}.
 \tag{HF15}
\]

For \(L=R/N\to\infty\), choosing \(M=\sqrt L\) and, for example,
\(q=1\), gives

\[
 \boxed{e_{c,w_N}(R)\le C_r L^{-1/2}}
 \quad\text{for all sufficiently large }L,N.
 \tag{HF16}
\]

Changing ceilings in HF15 only changes \(C_r\). Full Gaussian
sources are included. The source in the free box at increased coupling is its
actual restriction \(w_N\mathbf1_{D_R}\); the infinite critical
reference uses the full source. Both its omitted source mass and
its original mark normalization have been paid in HF14--16.

No assertion is made uniformly over every arbitrary summable
scale-dependent source with an uncontrolled spatial tail. The
compact-source estimate HF6 has its separate source-uniform scope.

## 5. All fixed signed Schwartz moments and entire transforms

For real Schwartz probes \(f_i\), define

\[
 X_N(f_i)=\Gamma_N^{-1}\sum_x f_i(x/N)\sigma_x
 \quad(\mu_c),\qquad
 Y_{N,R,\delta}(f_i)=\Gamma_N^{-1}
        \sum_{x\in D_R}f_i(x/N)\sigma_x
 \quad(\nu_{R,\delta}).
 \tag{HF17}
\]

Choose one fixed nonnegative Schwartz envelope \(r\), not identically
zero, dominating \(|f_i|\) for the finite list in question. Such an
envelope can be obtained from a smooth annular partition and rapidly
decreasing annular suprema. Put

\[
 H_N(r)=V_c(r_N)/\Gamma_N^2\le C_r,
 \qquad e_N(r;R)=e_{c,r_N}(R).
\]

The finite all-even Wick-increment theorem, with physical repeated
labels retained, gives for a positive source inside a deleted free
domain

\[
 0\le E_cM_w^{2m}-E^{\mathrm f}_{R,0}M_{w\mathbf1_{D_R}}^{2m}
 \le m(2m-1)!!\,[V_c(w)-V^{\mathrm f}_{R,0}(w)]
                         V_c(w)^{m-1}.
 \tag{HF18}
\]

There are two ordered operations in HF18. First cut the source to
\(D_R\). Its nonnegative coefficient differences can be bounded
term by term by the ordinary Wick polynomial, giving
\((2m-1)!![V_c(w)^m-V_c(w\mathbf1_{D_R})^m]\).
Then delete the outside interactions for the retained source, using
the all-even ordered-coupling theorem. The elementary power bound
\(a^m-b^m\le m(a-b)a^{m-1}\) adds the two errors to HF18.
All countable source sums are restored at fixed \(N,R\) by absolute
summability and Wick domination. No arbitrary higher-cumulant sign
is used.

For every even labeled list, the critical free-box correlation is below
the free-box correlation at increased coupling, which is below
the locally perturbed correlation. For lists containing a site outside \(D_R\), assign
the two truncated-field correlations value zero. The critical full
correlation lies between the same lower and upper endpoints.
Therefore its absolute difference from the perturbed free-box correlation
is bounded by the sum of the two endpoint increments. Contract
the absolute probe coefficients against the common envelope.

The local coupling increment is bounded by the true spin likelihood:

\[
 |E^{\mathrm{loc}}M_w^{2m}-E_cM_w^{2m}|
 \le\epsilon_{R,\delta}\sqrt{E_cM_w^{4m}}
 \le\epsilon_{R,\delta}\sqrt{(4m-1)!!}\,V_c(w)^m.
\]

Combining this with HF18 and HF8 proves

\[
 \boxed{
 \left|E_{\nu}\prod_{i=1}^{2m}Y(f_i)
          -E_c\prod_{i=1}^{2m}X(f_i)\right|
 \le H_N(r)^m\left[
 \sqrt{(4m-1)!!}\,\epsilon_{R,\delta}
 +m(2m-1)!!\,e_N(r;R)\right].}
 \tag{HF19}
\]

Odd total degrees vanish at both zero-field endpoints. In particular
no extra uniform-integrability gap remains for the already paid
critical normalization and a fixed list of real Schwartz probes.

There is also an explicit entire-transform estimate. For
\(z\in\mathbb C^j\), set \(a=\sum_i|z_i|\). Expand at the labeled
level and apply the same positive-envelope sandwich. The upper
increment is bounded by
\(\epsilon_{R,\delta}(E_ce^{2aX_N(r)})^{1/2}
\le\epsilon_{R,\delta}e^{a^2H_N(r)}\).
Summing HF18 bounds the lower increment. Thus

\[
 \boxed{
 \left|E_\nu e^{\sum_i z_iY(f_i)}
              -E_c e^{\sum_i z_iX(f_i)}\right|
 \le\epsilon_{R,\delta}e^{a^2H_N(r)}
 +\frac{a^2H_N(r)}2e_N(r;R)e^{a^2H_N(r)/2}.}
 \tag{HF20}
\]

This converges uniformly on each fixed complex compact set when
the two errors vanish. Its exponential amplitude cost has not
been removed. The argument supplies the finite-probe laws and all
fixed mixed moments; it does not identify different critical tangents.

For completeness the whole-field tightness step has the same concrete
norm budget as the earlier free-box theorem. Set
\(p_m(f)=\sup_u(1+|u|)^m|f(u)|\), with a fixed \(m>3\).
The block estimate in HF13, the upper correlation comparison and
likelihood Cauchy--Schwarz give, uniformly for \(\epsilon_{R,\delta}\le1\),
\[
 E_\nu|Y(f)|^2
 \le (1+\epsilon_{R,\delta}^2)^{1/2}
       \sqrt{E_c X_N(|f|)^4}
 \le C_m p_m(f)^2.
\]
The same bound applies to complex coefficients and to the summable
polynomial envelope \(\varrho(u)=(1+|u|^2)^{-q}\), with
\(2q>m\), multiplied by \(e^{ik\cdot u}\). Integrating the last
bound against \((1+|k|^2)^{-s}\), \(s>3/2\), proves
\(E_\nu\|\varrho Y\|_{H^{-s}}^2\le C_s\).
Multiplication by one more decaying factor \((1+|u|^2)^{-1}\)
and passage to \(H^{-s-1}\) gives the usual compact weighted
Sobolev embedding: on a compact set use Rellich, and outside it
the multiplying factor and its required derivatives tend to zero.
The target weighted space embeds continuously in strong
\(\mathcal S'\). This is the compactness mechanism used in TW,
§6; bounded moments in the first norm alone are not called tightness
in that same norm. Thus these free-box fields at increased coupling are tight in
\(\mathcal S'\). Along families for which both HF20 errors
\(\epsilon_{R,\delta}\) and \(e_N(r;R)\) vanish for every fixed
finite probe list and its chosen envelope, HF20 identifies their
limit along every already convergent critical subsequence with
that same critical limit.

## 6. Simultaneous free-box growth, with every parameter explicit

At each sufficiently large real \(N\), define the deterministic tail
lower envelope

\[
 H(N)=\inf_{r\ge N}h(r).
 \tag{HF21}
\]

It is positive eventually, tends to infinity and satisfies
\(H(N)\le h(N)=O(\log\log N)\). No monotonicity of the actual
energy variance or of \(h\) is assumed. The infimum is a
mathematical choice of sufficient window, not an effective rate
for that unknown variance.

Let \(s_N\ge0\) be any function of all sufficiently large real
scales with

\[
 u_N:=\max\{1,s_N\}=o(H(N)).
\]

Set

\[
 \boxed{
 \delta_N=s_N/N^2,\qquad
 L_N=(H(N)/u_N)^{1/4},\qquad
 R_N=\lceil NL_N\rceil.}
 \tag{HF22}
\]

Then \(L_N\to\infty\), \(R_N/N\to\infty\), and
\(\delta_N\to0\). Since \(R_N\ge N\), one has
\(h(R_N)\ge H(N)\). Rounding gives, for large \(N\),

\[
 \frac{\delta_NR_N^2}{h(R_N)}
 \le\frac{4s_N L_N^2}{H(N)}
 \le4\sqrt{u_N/H(N)}\longrightarrow0.
 \tag{HF23}
\]

Apply HF5 at the **box scale** \(R_N\), with local strength
\(\delta_NR_N^2\), not at the source scale with strength \(s_N\).
It gives \(\epsilon_{R_N,\delta_N},\alpha_{R_N,\delta_N}\to0\).
For compact sources HF6 tends to zero because \(L_N\to\infty\);
for full fixed Gaussian or nonnegative Schwartz sources, HF16
does so. Therefore HF9, HF11 and HF19--20 give:

* the genuine \(\beta_c+\delta_N\) free box has the same
  asymptotic original-normalized source variance;
* all fixed signed Schwartz probe laws, mixed moments and entire
  transforms have vanishing difference from the critical full-source
  quantities;
* its complete marked native parity component, with its own perturbed
  finite-box source normalizer, converges in TV to the corresponding
  critical full-source native record.

For a concrete diverging sufficient choice, take
\(s_N=\sqrt{H(N)}\). Then
\(\delta_NN^2=\sqrt{H(N)}\to\infty\), while
\(R_N/N\sim H(N)^{1/8}\to\infty\). The perturbation parameter
seen by GLH at scale \(R_N\) is of order \(H(N)^{3/4}\), which
is \(o(H(N))\), so its likelihood orders are actually paid.

Alternatively, for a fixed ratio \(R=\lceil LN\rceil\) and
\(\delta_N=s/N^2\) with fixed \(s\), LHC at box scale gives
vanishing thermal errors but only
\(\limsup\|Q^{\mathrm f}_{R,\delta_N}-Q_c\|_{\rm TV}
\le C_0/(L-1)\) for compact sources. One may next let
\(L\to\infty\). A fixed \(L\) is never claimed to erase
the boundary error. HF22 is the separate simultaneous schedule
that erases both errors in one all-real-scale limit.

## 7. Relation to the original target and the earlier free-box window

The read equal-status 3.3.7 theorem TW18--20 requires
\(\delta_NN^2\to0\) to make its direct finite critical-box
quadratic estimate and boundary cost vanish. Its finite-model
definition agrees with HF2 after the radius relabeling
\(D_R=\Lambda_{R-1}\). The added mechanism here is the
critical infinite-state LHC local heating theorem, followed by the
ordered finite-box sandwich; no unproved critical free-boundary
energy variance collapse is inserted. CT supplies the additional
native-record conclusion through exact component factorization.

The 3.3.8 homogeneous cooling theorem HC17--21 already controls
actual whole-lattice cooling when
\(h_N\chi_{\lfloor N\rfloor}\to0\); the positive-residue
homogeneous theorem separately pays fixed \(h_NN^2\).
The present result is an upper-coupling **simultaneously finite-box**
improvement, so it is not counted as a new all-branch homogeneous
cooling theorem or a new proof of \((\beta_c-\beta)\chi_\beta\to\infty\).

For every fixed \(\delta>0\), taking \(R\to\infty\) first
does not satisfy HF5. Nothing here upper-bounds the infinite
supercritical covariance by its critical value. Large physical FK
clusters do not thereby become large native parity components,
and the original positive two-current inverse-deletion loss is
uncontrolled. The variance normalization HF12 is retained; no
anomalous fixed power, Binder floor, unique critical law, or
Möbius hierarchy is obtained.

## Appendix: the smaller actual trace on the zero-residue branch

Adopt the established direction-uniform zero-residue conclusion
\(G_c(x)=o(|x|^{-1})\). For a fixed large geometric constant \(c\),
put

\[
 B(R)=\sum_{|z|_\infty\le cR}G_c(z)^2\ge1,
 \qquad b(R)=\sqrt{R/B(R)}.
 \tag{HF24}
\]

Shell counting and the stated uniform little-oh give
\(B(R)=o(R)\), so \(b(R)\to\infty\). For any bounded
nonnegative local edge profile on a cube of scale \(R\), its
normalized matrix \(A\), with edge coefficients \(O(R^{-2})\),
satisfies the explicit trace bound

\[
 T_R=\operatorname{Tr}(G_c^{1/2}AG_c^{1/2})^2
 \le C B(R)/R.
 \tag{HF25}
\]

To check it, expand the trace over the two original edges and
use \(2G(u)G(v)\le G(u)^2+G(v)^2\). Bounded degree and
\(O(R^3)\) edges leave at most \(C R^{-1}B(R)\).
Finite translations and rounding are harmless.

For the positive centered energy, the credited Gaussian quadratic
bound is

\[
 0\le g_R(s)\le
 \frac{s^2T_R}{4(1-s\sqrt{T_R})},\qquad
 s\ge0,\ s\sqrt{T_R}<1.
 \tag{HF26}
\]

On a cooling path GKS gives the trace at most \(T_R\), whence
\(0\le g_R(-s)\le s^2T_R/4\) while all couplings stay
nonnegative. Split a signed profile into its positive and negative
parts and use Hölder with the common original center. Thus, for
every fixed real likelihood order, the necessary spin transforms
vanish whenever

\[
 \boxed{|s_R|=o(b(R)).}
 \tag{HF27}
\]

Positivity of all invoked couplings follows from
\(b(R)\le\sqrt R\). The extra complete-current power-parameter
and Bernoulli costs are paid automatically:

\[
 \sum_e d_e^2=O(s_R^2/R)
 =o(1/B(R))=o(1),\qquad d_e=s_Ra_e/R^2.
 \tag{HF28}
\]

Consequently CT's exact power identity gives the same source-uniform
complete-current comparison, and HF5 is also valid with \(h(R)\)
replaced by \(b(R)\), on this branch. The proof HF21--23 can use
the tail infimum of \(\max\{h(R),b(R)\}\): split the scales by
which budget is larger and use its corresponding little-oh theorem.
This can enlarge the sufficient upper-coupling free-box window when
the actual trace budget is better. No general ordering of these
two functions is claimed.

The source-variance coupling-perturbation scale is not silently reached.
With \(\lambda_R\asymp\chi_R\), substituting
\(s=R^2/\lambda_R\) into the trace estimate leaves
\(R^3B(R)/\lambda_R^2\), which need not tend to zero.
The Cauchy--Schwarz lower comparison for the corresponding
truncated mass already explains why its vanishing cannot be
read off from \(A_c=0\). Paying that scale would require another
actual source or energy estimate.

## Direct source scopes

* LHC at commit `4af10b00ac22092d1e9f75960ca2123916ded156`, and
  GLH at `80f8b2a6910cee83768b037f71f87714a4e875ee`, were read in
  full. The critical energy-collapse ancestry is adopted at their
  stated scope, not independently recertified here.
* CT's [published complete-current manuscript](https://github.com/TheorySwampland/ising-model/blob/b8d8c151e590a1c3018ea217333c9f3cdd2aa398/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-energy-full-current-transport.md)
  is fixed at commit `b8d8c151e590a1c3018ea217333c9f3cdd2aa398`,
  blob `c252a8239deac0b5e09db56168f59de612138ab6`.
  Its formation body was read in full at scratch SHA-256
  `2484b0b00a9914e7045002513cef44c6cc077ce6c092704110504e69a57acc26`;
  the published source path, identity and adoption header were checked
  directly. HF4 uses its complete source-uniform likelihood and
  fixed-local mutual absolute continuity.
* P331 [native-component-finite-volume-localization.md](https://github.com/TheorySwampland/ising-model/blob/36dd5e1c01205d9a62dc71c9704ccd316e4aabaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md),
  blob `7884d5518d30a644b4882b25fff05251cf61dc5a`, was read in full.
  HF6 uses its (17)--(23); HF7--8 reproduce its (3)--(7) with the
  now explicit source-tail allowance. Its deeper reflection and
  sliding inputs retain that manuscript's adoption boundary.
* Defect [wick-increment-comparison.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md),
  blob `8adf595f9eb316e9908855e0260afdfddfed08c1`, was read in full.
  Its finite theorem (3), repeated labels and common-exhaustion
  passage are the all-even increment input in HF18--20.
* 3.3.7 [work/thermal-window.md](https://github.com/TheorySwampland/ising-model/blob/ca654c912fd184e6dacb18fa0ef2a2eeaf971501/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/thermal-window.md),
  blob `cfbaa347d32697447c8daa2804abb9a1c56188cc`, was read in full
  from the frozen intake and rechecked at this later pinned main;
  the compared condition is TW18. Its credited
  full-Schwartz boundary theorem is compatible with, and stronger
  in some norms than, the simple fixed-source tail estimate given
  explicitly here. No stronger norm is needed for HF19--20.
* 3.3.8 [homogeneous-cooling-window-batch-13.md](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/homogeneous-cooling-window-batch-13.md),
  blob `8cf9282c5ad138cafa45fd72715d50a5c1ff3723`, was read in full
  to avoid assigning its already paid homogeneous window to the
  present argument.

All deductions above are analytic. No peer file or remote repository
was modified in this development task. Numerical checks cannot
replace the indicated volume and source-tail limits. The new proof
has received the complete independent review linked above. The original
fixed-power non-Gaussian conformal-limit problem remains open.
