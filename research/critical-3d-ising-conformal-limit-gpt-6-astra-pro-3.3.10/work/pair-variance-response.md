# Pair-history variance loss and its actual local coupling response

Unit **Ising 3.3.10**, batch 13. Author: **/root (Lacia)**.
Date: 2026-10-12 UTC. Fixed read baseline:
**a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9**.

**Status: PV1--PV27 and the full manuscript passed complete nonauthor
review by /root/sct_annulus after the explicit PV17 hypothesis
correction.** The reviewed mathematical freeze is
**1036473127417262d5ee56752dbdbe1b37fead35** (22,140 bytes, 515 LF).
The [complete review](pair-variance-response-review.md), Git blob
**c3844467f633064d699348da9188ee5a3c409fae** (27,712 bytes, 558 LF),
was read in full by the author in two continuous ranges, LF1--290
and LF291--558, on 2026-10-12 UTC. Its exact scope and sole correction
are accepted. This update changes only this status/provenance block;
the mathematical body from Section 1 through EOF remains unchanged.
The source-pair identity is
the separately authored batch-13 [SP manuscript](source-pair-response.md).
The root author contributed its integrated hit bound and removal of the
avoidance indicator; that collaboration is not an independent review.
This note develops the resulting positive variance-loss experiment and
its first two derivatives in actual nearest-neighbor coupling coordinates.
The critical bump bound and any lower variance or positive Binder
amplitude remain hypotheses. The original full problem is open.

## 1. Statement and unchanged mesh quantifiers

Let \(\mu=\mu^f_{\beta_c}\) be the exact zero-field, unit-NN critical
state in the problem, and put \(\beta=\beta_c>0\). On any original mesh
set \(\mathcal A\subset(0,1/4]\), let \(b_a\ne0\) and assume precisely
the WM2 bump bound
\[
 \sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]\le\mathfrak M<\infty,
 \qquad \Phi_a(f)=b_a\sum_x f(ax)\sigma_x,\quad
 \rho\ge0,\quad \rho\ge1\text{ on }[-2,2]^3 .
 \tag{PV1}
\]
An arbitrary nonzero nonnegative Schwartz bump can first be enlarged
using M18, only on sufficiently small meshes of the same set. No
unobserved or rescaled meshes enter. Set
\[
 q_a=a^3/|b_a|,\qquad
 \mathcal W(g)=\sum_{k\in\mathbb Z^3}
                 \sup_{z\in k+[0,1)^3}|g(z)|.
 \tag{PV2}
\]
Fix a real, nonnegative, nonzero Schwartz function \(f\), and take
sufficiently small meshes so that \(f(ax)>0\) at some lattice site.
Write \(X=\Phi_a(f)\), \(V=\mu X^2>0\), and \(M_4=\mu X^4\).
At fixed mesh these variables are bounded by absolute source
summability. The sign of \(b_a\) is immaterial.

For an ordered pair \((x,y)\), run the actual two-source EX
exploration under \(P^{\{x,y\}}_\beta\), rooted at \(x\), with
its fixed neighbor order. When \(x=y\), use the empty source set
and single empty history. HC proves almost-sure finite completion
at each fixed pair. Let \(\pi_{xy}(h)\) be the history law, \(K_h\)
all queried edges including zero answers, and \(\mu^{K_h}\) the
genuine free spin law with those edges deleted. Define
\[
 \nu_a(x,y,h)=
 \frac{b_a^2 f(ax)f(ay)G(x,y)\pi_{xy}(h)}{V},\qquad
 V_h=\mu^{K_h}X^2,\qquad \overline V=E_{\nu_a}V_h .
 \tag{PV3}
\]
This is a positive source-weighted history law followed, if needed,
by a fresh spin sample. It is not a spin-pair posterior with density
\(\sigma_x\sigma_y\). Positivity of \(f\) is essential for this
probability construction. Pair monotonicity gives \(0\le V_h\le V\).

The source-pair result, with its error kept explicitly, reads
\[
 \boxed{\quad
 0\le\mathcal E_a:=3V\overline V-M_4
 \le(48\mathfrak M^3q_a^2+
                  96\mathfrak M^2a^3)\mathcal W(f)^4 .
 \quad}
 \tag{PV4}
\]
Thus the ordinary Binder deficit and the actual fractional fresh
variance loss satisfy
\[
 B_a:=1-\frac{M_4}{3V^2},\qquad
 L_a:=E_{\nu_a}\!\left[1-\frac{V_h}{V}\right],\qquad
 0\le B_a-L_a=\frac{\mathcal E_a}{3V^2}.
 \tag{PV5}
\]
If \(V\ge v_->0\) and \(q_a\to0\) on the original mesh set, this
difference tends to zero. PV1 gives neither the lower variance nor
a positive \(B_a\). Under the target normalization
\(b_a=ca^{3-\Delta}\), the error is \(O(a^{2\Delta}+a^3)\).
This calculation does not establish that normalization or exponent.
PV4--PV5 re-express SP's source-pair theorem; they are not a second
independent discovery of the same four-point estimate.

The new local response conclusion is as follows. For fixed
\(m_0<\infty\), take any set \(F=F_a\) of at most \(m_0\) actual NN
edges, with arbitrary locations, and change their couplings to
\(\kappa_e\in[\kappa_-,\kappa_+]\Subset(0,\infty)\), keeping every
other coupling at \(\beta\). Definitions PV3--PV4 now use these
couplings in both histories and fresh laws. For \(|\alpha|\le2\),
\[
 \sup_{\kappa\in[\kappa_-,\kappa_+]^F}
   |\partial_\kappa^\alpha\mathcal E_a(\kappa)|
 \le C_{m_0,\kappa_-,\kappa_+,\beta,\alpha}
                  \mathcal E_a(\beta)
 \le C_{f,\mathfrak M,m_0,\kappa_-,\kappa_+,\beta}(q_a^2+a^3).
 \tag{PV6}
\]
The constants are independent of mesh, source positions, history
length and locations of \(F\), but not uniform as \(|F|\to\infty\).
With the stated lower variance, the same \(C^2\) estimate holds for
\(B_a(\kappa)-L_a(\kappa)\). Section 4 proves this by a positive
finite-parameter polynomial, without differentiating an uncontrolled
history tail.

## 2. Positive remainder, actual point hits, and collisions

The operative SP input is the exact first-pair recursion. For four
distinct labeled sites \(\mathbf x=(x_1,x_2,x_3,x_4)\), fix
\(j\in\{2,3,4\}\) and let \(k,l\) be the other labels. Let \(A_j\)
mean that the two-source trail from \(x_1\) to \(x_j\) reaches
neither \(x_k\) nor \(x_l\) by an odd step before its terminal hit.
A zero query whose other endpoint is a marked source is allowed.
SP gives, on finite graphs and in the critical free limit,
\[
 G_{\mathbf x}=\sum_{j=2}^4G_{1j}
       E_{\pi_{1j}}[1_{A_j}G^{K_h}_{kl}].
 \tag{PV7}
\]
The deleted graph retains all actual zero queries. For arbitrary
labeled sites, including repeated ones, put
\[
 e(\mathbf x)=
 \sum_{j=2}^4G_{1j}E_{\pi_{1j}}G^{K_h}_{kl}-G_{\mathbf x}.
 \tag{PV8}
\]
For distinct sites this is exactly
\(\sum_jG_{1j}E[1_{A_j^c}G^{K_h}_{kl}]\ge0\), bounded above by
\(\sum_jG_{1j}G_{kl}P(A_j^c)\).

For repeated labels one term in PV8 equals \(G_{\mathbf x}\).
If \(x_1=x_j\), select that \(j\): the empty history leaves precisely
the remaining pair. Otherwise \(x_1\) is unique and two remaining
labels coincide; choose \(j\) to be the remaining unpaired label.
The equal residual pair has correlation one on every graph, and
\(G_{1j}=G_{\mathbf x}\). For a triple coincidence among the
remaining three labels, any \(j\) works. The other two terms are
nonnegative. Pair monotonicity therefore proves, for every tuple,
\[
 0\le e(\mathbf x)\le D_4(\mathbf x):=
 G_{12}G_{34}+G_{13}G_{24}+G_{14}G_{23}-G_{\mathbf x}.
 \tag{PV9}
\]
For a coincidence \(x_i=x_j=z\), direct spin cancellation gives
\[
                 D_4(\mathbf x)=2G(z,x_k)G(z,x_l),
 \tag{PV10}
\]
including any further coincidences.

At the same original mesh, WM5--WM7 and lattice counting give
for every nonnegative Schwartz envelope \(g\)
\[
 h_g(z):=|b_a|\sum_xg(ax)G(x,z)
          \le\mathfrak Mq_a\mathcal W(g),\qquad
 |b_a|\sum_xg(ax)\le8q_a^{-1}\mathcal W(g).
 \tag{PV11}
\]
HS10 bounds the actual visited-vertex set \(V_h^{\rm visit}\),
with the empty visited set for the diagonal empty history:
\[
 G(x,y)P_{\pi_{xy}}(z\in V_h^{\rm visit})
                              \le G(x,z)G(z,y).
 \tag{PV12}
\]
For one forbidden point hit in one pairing, nonnegative summation
then gives
\[
 \begin{split}
 &b_a^4\sum_{\mathbf x}\prod_i g_i(ax_i)\,
 G_{1j}G_{kl}P_{\pi_{1j}}(x_k\in V_h^{\rm visit})\\
 &\quad\le |b_a|\sum_z g_k(az)
                     h_{g_1}(z)h_{g_j}(z)h_{g_l}(z)
 \le8\mathfrak M^3q_a^2\prod_i\mathcal W(g_i).
 \end{split}
 \tag{PV13}
\]
The unrestricted sum only enlarges the distinct-site sum being
estimated. The three pairings and two forbidden sites yield the
first constant in PV4, without an expected query length.

For one coincidence \(x_i=x_j=z\), PV10 gives
\[
 \begin{split}
 b_a^4\sum_{z,x_k,x_l}
   g_i(az)g_j(az)g_k(ax_k)g_l(ax_l)D_4
 &=2b_a^2\sum_zg_i(az)g_j(az)h_{g_k}(z)h_{g_l}(z)\\
 &\le16\mathfrak M^2a^3\prod_i\mathcal W(g_i).
 \end{split}
 \tag{PV14}
\]
Here \(\sum_zg_i(az)g_j(az)\le
8a^{-3}\mathcal W(g_i)\mathcal W(g_j)\) and
\(b_a^2q_a^2a^{-3}=a^3\). Summing over six coincidences gives a
valid upper bound, with harmless overcounting of multiple collisions.
Set every \(g_i=f\). Absolute convergence permits relabeling the
three pairing sums in PV8; each is \(V\overline V\), while the last
term is \(M_4\). This proves PV4--PV5. The same estimates hold in
finite free boxes at \(\beta\), since their two-point functions
are bounded by the infinite \(G\).

## 3. Consequence for the real query dose

For a finite history at the baseline, set \(D_h=\beta|K_h|\).
The genuine two-leg deletion bound DS9 yields
\[
 0\le V-V_h\le\min\{V,\ C_fq_a^2D_h\},\qquad
                 C_f=2\mathfrak M^2\mathcal W(f)^2.
 \tag{PV15}
\]
All queried zero edges remain in this dose. Averaging uses exactly
\(\nu_a\), not an unweighted path law. If \(V\ge v_->0\), then
for every \(\eta>0\)
\[
 L_a\le C_f\eta/v_-+\nu_a(q_a^2D_h>\eta).
 \tag{PV16}
\]
Thus \(q_a^2D_h\to0\) in \(\nu_a\)-probability, together with
\(q_a\to0\), forces \(B_a\to0\). No finite mean dose is needed.
Conversely, retaining \(V\ge v_->0\) and \(q_a\to0\), suppose
\(\liminf B_a>b_*>0\). Then PV5 gives \(L_a\ge b_*/2\)
for sufficiently small meshes. Taking
\(\eta=b_*v_-/(4C_f)\) in PV16 proves
\[
 \liminf_{a\downarrow0,\ a\in\mathcal A}
       \nu_a(q_a^2D_h>\eta)\ge b_*/4 .
 \tag{PV17}
\]
These are SP's necessary macroscopic-query consequences, restated
in the fractional variance convention. A large dose is not sufficient
for a large loss, since DS9 is an upper bound. The useful positive
quantity is \(E_{\nu_a}(V-V_h)\).

A positive limiting fourth deficit of one nonnegative test, when
fourth moments converge, is sufficient to certify non-Gaussianity.
No such amplitude is proved here. Vanishing of one fourth cumulant
alone also does not prove Gaussianity of the whole field. The
original full non-Gaussianity requirement is not replaced by this
single observable.

## 4. Positive HT remainder and uniform local C2 control

First work on a finite free graph containing \(F\), with source sums
restricted to its vertices. Let \(t_e=\tanh\kappa_e\) and
\(Z_B^{\rm HT}\) be its positive parity partition polynomial.
The inhomogeneous terminal-history formula HS1 gives exactly
\[
 G^\kappa_{xy}\pi^\kappa_{xy}(h)G^{\kappa,K_h}_{zw}
 =\frac{(\prod_{e\in k_h}t_e)
          Z_{\{z,w\}}^{\rm HT}(E\setminus K_h;\kappa)}
        {Z_\varnothing^{\rm HT}(E;\kappa)} .
 \tag{PV18}
\]
The first-pair recursion PV7 holds at these inhomogeneous positive
couplings as well: in SP2--SP4 replace each \(t^{L_h}\) by
\(\prod_{e\in k_h}t_e\). The same deterministic first-hit cylinder
partition and cancellation prove the identity, with no constant-
coupling step. Its infinite-state extension under a fixed finite
parameter set follows from HC21 completion and the same truncated
history passage as SP6. This elementary extension is included here;
the constant-coupling SP statement is not cited as already asserting
the new parameter estimate.
Coincident labels mean the empty parity boundary. Queried odd edges
and residual edges are disjoint, so every numerator monomial has
edge exponents at most one, and every coefficient is nonnegative.

For distinct four-tuples, the numerator of \(e(\mathbf x)\) is the
sum of PV18 over the three bad-avoidance events. Those events
depend on labels and the fixed exploration, not on positive coupling
values. For colliding tuples, first cancel the pairing selected in
Section 2: its entire history sum equals \(G_{\mathbf x}\) for every
parameter. The two remaining sums are positive PV18 terms.
Consequently \(\mathcal E_{\Lambda,a}(\kappa)\) has a nonnegative
multi-affine HT numerator and a single vacuum denominator.

Put \(r_e=\tanh\kappa_e/\tanh\beta\), group the monomials by their
parity pattern on \(F\), and divide both polynomials by the baseline
vacuum partition function. Then
\[
 \mathcal E_{\Lambda,a}(\kappa)=
 \frac{\sum_{\xi\subset F}A_{\Lambda,a,\xi}\prod_{e\in\xi}r_e}
      {\sum_{\xi\subset F}p_{\Lambda,\xi}\prod_{e\in\xi}r_e},
 \quad A_{\Lambda,a,\xi},p_{\Lambda,\xi}\ge0,\quad
 \sum_\xi p_{\Lambda,\xi}=1,\quad
 \sum_\xi A_{\Lambda,a,\xi}=\mathcal E_{\Lambda,a}(\beta).
 \tag{PV19}
\]
Here \(p_{\Lambda,\xi}\) is the baseline vacuum parity-pattern
probability on \(F\). The \(A\)'s need not be explicitly known.
Every monomial and its first two actual \(\kappa\) derivatives are
uniformly bounded on the stated compact interval for \(|F|\le m_0\).
Every monomial also has a common positive lower bound. The
denominator therefore has that lower bound, while its derivatives
are uniformly bounded. Positivity of \(A\) bounds the numerator
and its derivatives by a constant times
\(\sum_\xi A_\xi=\mathcal E_{\Lambda,a}(\beta)\).
The quotient rule proves the finite-volume PV6.

For the infinite-volume derivative passage, fix \(a,F\) first.
The probabilities \(p_{\Lambda,\xi}\) converge by HC13 and
inclusion-exclusion. At any fixed positive parameter vector, the
fourth moment converges by the free spin limit and absolute source
summability. Each fixed pair-history distribution converges too:
finite terminal cylinders converge, and their limiting masses sum
to one by HC completion and HC21. On this countable terminal
space, this implies total-variation convergence. At each fixed
history the fresh spin variance converges and is bounded by
\(b_a^2(\sum_x|f(ax)|)^2\). Absolute summability of the pair
weights now proves pointwise convergence of \(V\overline V\)
and hence \(\mathcal E_{\Lambda,a}(\kappa)\).

To obtain coefficient convergence, choose two distinct positive
\(r\)-values for each edge and evaluate the numerator at the
\(2^{|F|}\) product corners. Every evaluation converges by the
preceding pointwise convergence and convergence of the denominator.
The tensor product of the two-by-two evaluation matrices is
invertible. It recovers convergent coefficients \(A_{\Lambda,a,\xi}\).
Their limits stay nonnegative and sum to \(\mathcal E_a(\beta)\).
Formula PV19 survives, and its finite-dimensional rational form
converges in \(C^2\) on each positive compact coupling box.
The quotient estimate proves PV6 in the infinite free state
without interchanging differentiated history tails. Locations of
\(F_a\) can vary with mesh because the estimate uses only their
bounded cardinality.

For the normalized difference, the actual finite local spin tilt is
\[
 \frac{d\mu_\kappa}{d\mu_\beta}
 =\frac{\exp(\sum_{e\in F}(\kappa_e-\beta)\tau_e)}
        {\mu_\beta\exp(\sum_{e\in F}(\kappa_e-\beta)\tau_e)}.
 \tag{PV20}
\]
It and its first two derivatives have bounded absolute ratios on
the compact coupling box. Since \(X^2\ge0\), this gives
\(cV(\beta)\le V(\kappa)\le CV(\beta)\) and
\(|\partial^\alpha V(\kappa)|\le C_\alpha V(\beta)\) for
\(|\alpha|\le2\). If \(V(\beta)\ge v_->0\), differentiate
\(\mathcal E_a/(3V^2)\) to obtain the normalized \(C^2\) estimate.
The available upper bound is \(V(\beta)\le
8\mathfrak M\mathcal W(f)^2\), by PV11.

## 5. Actual local stress records and the variance Hessian

All quantities in this section use a positive parameter vector.
For a fixed history let
\[
 m_{h,e}=
 \begin{cases}
  \mu_\kappa^{K_h}(\tau_e),&e\notin K_h,\\
  \tanh\kappa_e,&e\in K_h\setminus k_h,\\
  \coth\kappa_e,&e\in k_h,
 \end{cases}
 \qquad J_{h,ef}=\partial_{\kappa_f}m_{h,e}.
 \tag{PV21}
\]
Exactly as in HS5, including the ordinary unqueried diagonal,
\[
 J_{h,ef}=
 \begin{cases}
 \operatorname{Cov}_{\mu_\kappa^{K_h}}(\tau_e,\tau_f),
                                      &e,f\notin K_h,\\
 \operatorname{sech}^2\kappa_e,&e=f\in K_h\setminus k_h,\\
 -\operatorname{csch}^2\kappa_e,&e=f\in k_h,\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{PV22}
\]
Differentiating \(G^\kappa_{xy}\pi^\kappa_{xy}(h)\) cancels the
source-specific logarithmic derivative. Division by the actual
variance in PV3 then gives, on its positive support,
\[
 \partial_{\kappa_e}\log\nu_{a,\kappa}(x,y,h)
 =m_{h,e}-\mu_\kappa(\tau_e)-\partial_{\kappa_e}\log V
 =m_{h,e}-\overline m_e,\qquad
             \overline m_e=E_\nu m_{h,e}.
 \tag{PV23}
\]
This includes the empty pair history. The source normalizer remains:
\(\overline m_e=\mu_\kappa(\tau_e)+\partial_e\log V\).

Write \(V_{h,e}=\partial_eV_h\), \(V_{h,ef}=\partial_f\partial_eV_h\).
A queried edge has \(V_{h,e}=0\); otherwise
\(V_{h,e}=\operatorname{Cov}_{\mu_\kappa^{K_h}}(X^2,\tau_e)\).
Differentiating the expectation gives the exact two formulas
\[
 \partial_e\overline V=E_\nu V_{h,e}
                          +\operatorname{Cov}_\nu(V_h,m_{h,e}),
 \tag{PV24}
\]
\[
 \begin{split}
 \partial_f\partial_e\overline V={}&E_\nu V_{h,ef}
  +\operatorname{Cov}_\nu(V_{h,e},m_{h,f})
  +\operatorname{Cov}_\nu(V_{h,f},m_{h,e})\\
  &+\operatorname{Cov}_\nu(V_h,J_{h,ef})
  +\kappa_3^\nu(V_h,m_{h,e},m_{h,f}).
 \end{split}
 \tag{PV25}
\]
Here \(\kappa_3^\nu(U,A,B)=E_\nu[(U-EU)(A-EA)(B-EB)]\).
To check the Hessian, apply
\(\partial_f E_\nu U=E_\nu\partial_fU+
\operatorname{Cov}_\nu(U,m_f)\) to PV24, expand the covariance
and use \(\partial_fm_e=J_{ef}\). Derivatives of the mean
\(\overline m_e\) cancel the product-of-means terms, leaving the
displayed third centered moment. The negative queried-odd contact
has not been replaced by a squared bond observable.

These differentiations remain valid in the infinite state at fixed
mesh. HC21--HC22 bound the first two local derivatives of the
pair-history probabilities uniformly in the pair. Positive HT
polynomial ratios give the same local comparison for
\(G^\kappa_{xy}\). Fresh finite-density spin changes have bounded
derivatives independently of \(h\), with variance entries bounded
by a constant times \(b_a^2(\sum_x|f(ax)|)^2\).
Records PV21--PV22 are bounded on the positive parameter box.
Absolute source summability and probability normalization justify
PV23--PV25. No growing stress-support estimate is asserted.

Unlike a fixed signed spin-pair insertion, the full square bias
\[
                    d\widehat\mu_\kappa=(X^2/V)d\mu_\kappa
 \tag{PV26}
\]
is positive. In finite volume,
\(\partial_e\log(VZ^{\rm spin})=\overline m_e
=\widehat\mu_\kappa(\tau_e)\).
Differentiation using PV23 yields
\[
 \operatorname{Cov}_{\widehat\mu_\kappa}(\tau_e,\tau_f)
       =E_\nu J_{h,ef}
                      +\operatorname{Cov}_\nu(m_{h,e},m_{h,f}).
 \tag{PV27}
\]
The identity passes to fixed local entries in the infinite state
by PV20 and the preceding bounds. Its left side is positive
semidefinite. The first matrix on the right still contains the
negative odd-answer contacts. Positivity of their sum supplies no
mesh-uniform upper bound on a raw stress sum.

## 6. Ward scope, limits, and failure record

PV4 identifies a genuine source-weighted fresh variance loss with
the four-point defect up to controlled point hits and collisions.
PV6 preserves that identification through the first two derivatives
of finitely many actual NN couplings. PV24--PV27 retain the source
normalization and local contacts. These can be used with BW's NN
derivative representation of the tensor, but do not identify a
coordinate deformation with its limiting Ward action.

1. **No positive macroscopic loss is proved.** The explicit identity
   supplies no lower bound on \(L_a\), no critical bump bound and
   no full-mesh normalization or exponent.
2. **Small dose suppresses the fourth deficit.** PV16 shows why
   a vanishing source-weighted total dose cannot prove a positive
   Binder amplitude. PV17 is necessary only; a large dose can
   have little source influence.
3. **Local C2 control does not pay the stress volume.** A bounded
   local tensor assembled from first and second bond derivatives
   can use PV6 term by term. Summing absolute errors over
   \(O(a^{-3})\) centers gives only \(O(a^{-3}q_a^2+1)\).
   Under the target power this contains \(a^{2\Delta-3}\),
   which diverges. Signed cancellation, response regularity or
   the actual Gram estimate remains unpaid.
4. **The record Hessian stays signed.** In particular
   \(J_{h,ee}=-\operatorname{csch}^2\kappa_e\) on an odd query
   and \(\operatorname{Cov}_\nu(V_h,J_{h,ef})\) in PV25 remain.
   Dropping them or centering solely by the vacuum bond mean
   changes the actual derivatives.
5. **Limit order is explicit.** Fixed-source calculations first
   pass through the free outer-box limit at a fixed mesh. The
   finite parameter polynomial then gives the uniform derivative
   estimate. This does not exchange moving-source completion,
   growing stress support, the mesh limit, or the SCT outer radius.

No simulation, numerical enumeration or old checker replay was
used. The positive coefficient and local response arguments are
algebraic. No new external critical theorem or global priority
claim is made.

## 7. Operative sources and review boundary

The batch source ledger records immutable links, identities and
actual reread ranges of every preexisting owned input.

- [SP](source-pair-response.md), batch 13, supplies the full
  first-pair recursion and its query semantics. Author:
  **/root/history_stress**. The root author contributed the
  integrated HS10 hit simplification and removal of avoidance;
  both authors independently obtained the collision cancellation.
  These contributions do not count as an independent SP review.
- [EX](source-exterior-response.md), Sections 1 and 3, fixes the
  HT history, every zero query and the fresh graph. Its
  inhomogeneous weight is HS1.
- [HC](source-completion-response.md), HC13--HC22, supplies
  completion and fixed finite positive coupling changes. Its
  critical input is the previously audited ADCS magnetization
  theorem; this batch claims no new primary-paper read.
- [HS](history-stress-response.md), HS1--HS10, supplies the
  actual coupling score, signed contacts and visit bound.
- [WM](ward-matching-response.md), WM2--WM7, and
  [M](moment-transfer.md), including M18, supply only the
  explicitly conditional same-mesh envelope bounds.
- [DS](deletion-stability-response.md), DS5--DS9, supplies the
  two-leg deletion loss, including zero couplings. Its finite
  covariance argument was already reviewed through BW, without
  assuming FKG for a selected current-history law.

The author has not contributed to the concurrent GT proof and
can review it as a nonauthor. The proposed PV reviewer is
**/root/sct_annulus**, who has not received the evolving PV
derivation. A complete frozen-PV review with the SP input read
directly is required before recording PASS.
