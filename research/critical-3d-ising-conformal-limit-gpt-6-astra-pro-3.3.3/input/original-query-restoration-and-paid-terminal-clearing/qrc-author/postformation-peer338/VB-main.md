# Actual vacuum repair budgets and fourth-cumulant witnesses

**Unit:** Ising 3.3.8. **Batch:** 44, 2026-10-12 UTC.
**Mathematical author:** /root.
**Status:** complete author candidate; nonauthor review pending.
The original non-Gaussian conformal-limit problem remains **OPEN**.

The geometric parity cost in GR42 can exceed the lower FK source
square by an unbounded factor. The actual vacuum mixture nevertheless
has a uniform second moment and exponential moment, normalized by
the original source variance. This note proves that fact, pays for
arbitrary rare events in the original triple experiment, and connects
a positive repair event to a fourth-cumulant deficit.

The moment proof needs the actual q_K weights. It does not put a
uniform moment bound on every parity label. A scalar Gaussian
normalization and a conditional fourth-cumulant witness are also
different from the original fixed-power, full-field theorem.

## 1. The same graph, cost, and actual two-level law

Begin with a finite connected free zero-field NN Ising graph E at beta>0.
The infinite application is the original full cubic lattice at
beta_c in its canonical free state. Let K be finite, H=E minus K,
and retain every vertex. For a nonzero nonnegative summable source,
write

\[
 X_w=\sum_xw_x\sigma_x,\quad W=\sum_xw_x,\quad
 V=\mu_EX_w^2>0,\quad
 S_w^H(\omega)=\sum_{C\in\mathcal C_H(\omega)}M_w(C)^2,
 \quad M_w(C)=\sum_{x\in C}w_x .
 \tag{VB1}
\]

Thus 0<=S_w^H<=W^2, and its coloring mean is V_H(w).
Use the exact GR/PM definitions

\[
 \begin{split}
 t&=\tanh\beta,\qquad
 I_A^H=1_{\{\text{every H-open cluster has even A parity}\}},\\
 g_A^H&=\varphi_HI_A^H,\qquad
 D_K=\sum_{B\subseteq K}t^{|B|}I_{\partial B}^H,\qquad
 Z_K=\varphi_HD_K,\\
 q_K(B)&=\frac{t^{|B|}g_{\partial B}^H}{Z_K},\qquad
 d\psi_K=(D_K/Z_K)d\varphi_H .
 \end{split}
 \tag{VB2}
\]

Here psi_K is the actual H-edge marginal of the full phi_E.
The probability q_K is the restriction to K of an independent
original vacuum HT configuration. It is not a choice of favorable
parity labels. Labels with g=0 have q=0.

For feasible finite even A, the GR42 cost is

\[
 G_A(\omega;w)=
 \inf_{\substack{F\subset H\ {\rm finite}\\\partial F=A}}
       [S_w^H(\omega\cup F)-S_w^H(\omega)] .
 \tag{VB3}
\]

As in GR7, infeasible A has cost zero; all later q averages omit
its zero-mass labels. Empty A has the empty repair and cost zero.
The cost is a measurable countable infimum bounded by W^2.
It uses every actual retained H path and the full source masses of
all clusters that a repair merges.

Let Q_K denote the actual product law on B and a fresh lower omega:

\[
 Q_K(dB,d\omega)=q_K(B)\varphi_H(d\omega),\qquad
 T_K(B,\omega)=G_{\partial B}(\omega;w),\qquad
 \mathcal P_K(w)=E_{Q_K}T_K .
 \tag{VB4}
\]

GR16 already proves

\[
 0\le \mathcal P_K(w)\le R_K(w)\le L_K(w)\le V,
 \quad
 R_K=\psi_KS_w^H-\varphi_HS_w^H,\quad L_K=V-V_H(w).
 \tag{VB5}
\]

The new task is to control the unaveraged T_K, which need not be
bounded by V or by S_w^H in its lower sample.

## 2. The actual mixture supplies stochastic domination

For each positive-q label, use GR13--GR17's ordered coupling

\[
 \omega^-\sim\varphi_H,\qquad
 \omega^+\sim\varphi_H(\,\cdot\mid I_{\partial B}^H=1),\qquad
 \omega^-\le\omega^+ .
 \tag{VB6}
\]

Its pointwise finite-parity-witness bound gives

\[
 0\le T_K(B,\omega^-)
 \le S_w^H(\omega^+)-S_w^H(\omega^-)
 \le S_w^H(\omega^+).
 \tag{VB7}
\]

No distribution is assigned to a minimizing repair. The upper
sample is the actual conditional FK law in VB6. Mixing these
couplings with q_K leaves the lower marginal exactly Q_K, while
the upper H marginal is exactly psi_K, by VB2.

For every nonnegative increasing Borel function F on [0,infinity),
allowing extended expectations, VB7 proves

\[
 \boxed{\quad
 E_{Q_K}F(T_K)
 \le\psi_KF(S_w^H)
 \le\varphi_EF(S_w^E).
 \quad} \tag{VB8}
\]

The second inequality uses an actual phi_E configuration and its
restriction to H: S_w^H(omega restricted to H)<=S_w^E(omega).
Thus VB8 is stochastic domination by the original full source
square, not just a first-moment response inequality.

For the original infinite state, GR17 supplies VB6 separately
for each fixed finite K,A. Its conditional second marginal is
identified before the pointwise parity witness is applied.
Therefore VB7--VB8 hold directly; no finite-box repair-infimum
limit is needed. At each fixed source W is finite. Truncating F
and using monotone convergence handles unbounded F. There are only
finitely many B for a fixed K, so no label-summability issue arises.

## 3. GHS and cluster coloring give the numerical budget

We use the nonnegative-field GHS theorem in the precise finite
form PB6, including repeated vertices. On a finite graph let
f(r)=log mu_E exp(r X_w). For r>=0,
f'''(r)<=0, f'(0)=0 and f''(0)=V. Twice integrating
f''(r)<=V and using spin-flip symmetry gives

\[
 \mu_Ee^{rX_w}\le e^{Vr^2/2}\qquad(r\in\mathbb R).
 \tag{VB9}
\]

Analyticity at zero and f'''(0)=0 also give
f''''(0)=lim_{r down to 0}f'''(r)/r<=0. Consequently

\[
 \mu_EX_w^4\le3V^2 .
 \tag{VB10}
\]

For the original free state, first pass these inequalities with a
fixed finitely supported w through free boxes, then truncate a
summable w. The deterministic bound |X_w|<=W and convergence of
V justify both passages at fixed source. There is no mesh limit
or critical exponent in this step.

Under the original Edwards--Sokal coloring,
S_w^E=E[X_w^2|omega]. Conditional Jensen and VB10 imply
phi_E(S_w^E)^2<=3V^2. For 0<=s<1/2, use an independent
standard real Gaussian Z, the nonnegative Gaussian integral,
VB9, and conditional Jensen:

\[
 \begin{split}
 \varphi_Ee^{s S_w^E/V}
 &\le\mu_Ee^{s X_w^2/V}\\
 &=E_Z\mu_Ee^{\sqrt{2s/V}\,Z X_w}\\
 &\le E_Ze^{sZ^2}=(1-2s)^{-1/2}.
 \end{split}
 \tag{VB11}
\]

Tonelli justifies the Gaussian integral; its final finite value
also proves integrability. The only Gaussian variable introduced
here is an auxiliary integration device, not a replacement for
the Ising field or its FK law.

Combining VB5, VB8, VB10 and VB11, with Y_K=T_K/V, yields

\[
 \boxed{\quad
 E_{Q_K}Y_K\le1,\qquad
 E_{Q_K}Y_K^2\le3,\qquad
 E_{Q_K}e^{sY_K}\le(1-2s)^{-1/2}
       \quad(0\le s<1/2).
 \quad} \tag{VB12}
\]

The constants are uniform in the finite deleted K and the
nonnegative summable w. The common normalizer is its actual full
variance V. These are q-weighted statements; no supremum over
unweighted labels is on their left side.

VB11 is a Laplace-transform comparison, not a coefficientwise
assertion that every even Ising moment equals or is bounded by
the corresponding Gaussian moment. Only the fourth-moment bound
explicitly proved in VB10 is needed for the sharp second constant.

## 4. Original histories, arbitrary rare events and uniform tails

Preserve the actual proper first-pair history law

\[
 \nu_w(x,y,h)=\frac{w_xw_yG_E(x,y)}{V}\pi_{x\to y}(h),
 \qquad
 \mathbb Q_w(dh,dB,d\omega)
     =\nu_w(dh)q_{K_h}(dB)\varphi_{E\setminus K_h}(d\omega).
 \tag{VB13}
\]

All zero queries remain in K_h, and diagonal pairs have their
genuine empty history. The adopted critical completion theorem
makes K_h finite almost surely. The new vacuum and fresh lower
sample are independent conditional on h, exactly as in GR25.
Set Y=T_{K_h}/V. Applying VB12 before the history average proves
the same three bounds conditionally on every such h and hence
under the unchanged mathbb Q_w. No |K_h| moment is used.
The same integration would work for any prior on finite K; its
original application here is specifically VB13.

Let E be any measurable event of this entire triple experiment
and p=mathbb Q_w(E). It may use all of h, B and the lower FK sample.
Cauchy--Schwarz gives

\[
 E_{\mathbb Q_w}[Y1_E]\le\sqrt{3p}.
 \tag{VB14}
\]

For p>0, conditional Jensen and VB12 at s=1/4 give the additional
bound p exp(E[Y|E]/4)<=sqrt(2). Together with VB12,

\[
 \boxed{\quad
 E_{\mathbb Q_w}[Y1_E]\le
 \min\{1,\sqrt{3p},\,4p\log(\sqrt2/p)\}.
 \quad} \tag{VB15}
\]

For p=0 the right side is defined to be zero, as is the left.
An event of small true probability therefore cannot carry an
uncontrolled amount of geometric repair mean.
This permits sample-dependent bad events; it does not resample
or optimize the underlying graph/label law.

Exponential Markov at s=1/4, and its optimized version for u>=1,
give

\[
 \mathbb Q_w(Y>u)\le\sqrt2 e^{-u/4}\quad(u\ge0),
 \qquad
 \mathbb Q_w(Y>u)\le\sqrt u\,e^{-(u-1)/2}\quad(u\ge1).
 \tag{VB16}
\]

For the latter choose s=(1-1/u)/2; at u=1 the bound is one.
The simple first bound is convenient for integration. In particular,
for every B>=0 and every real p>0,

\[
 \begin{split}
 E[Y1_{\{Y>B\}}]&\le\sqrt2(B+4)e^{-B/4},\\
 E[Y^p]&\le\sqrt2\,4^p\Gamma(p+1).
 \end{split}
 \tag{VB17}
\]

The first line is B times the tail at B plus its integral from B
to infinity. The second is the layer-cake formula applied to
VB16. Gamma in this line is the Euler gamma function, not a
Gaussian-weighted susceptibility.

Thus any family of these actual experiments is uniformly
integrable in every finite positive power. In particular,

\[
 E Y_n\longrightarrow0
 \quad\Longleftrightarrow\quad
 Y_n\longrightarrow0\ {\rm in\ its\ own\ probability}
 \quad\Longleftrightarrow\quad
 E Y_n^p\longrightarrow0\quad\hbox{for every fixed }p>0.
 \tag{VB18}
\]

For the forward implication use Markov. For the reverse and all
powers, use the uniform exponential tail to truncate at a fixed
level, and then bounded convergence in probability. More directly,
if Y_n<=epsilon_n off an event E_n, epsilon_n tends to zero and
Q_n(E_n) tends to zero, VB15 bounds its full mean. This is a
criterion, not a newly proved good-event construction.

All bounds also hold for any measurable nonnegative cost dominated
pointwise by T_K. In particular source costs with 0<=z<=w are
dominated by GR's nonnegative source-coefficient comparison, even
if the chosen envelope is smaller on some labels. A comparison
of a label-dependent probe's mean with a single R_K(z) would
still require a separate law argument. The present assertion is
only its domination by the fixed-envelope budget.

## 5. An existing first-pair identity gives the field interpretation

The SP source in unit 3.3.10 proves for every four-label tuple,
including coincident labels, D_4>=L_4>=0. It also proves the
distinct-label remainder bound and the original pair-hit estimate
G(x,y) pi_(x to y)(z in V_h)<=G(x,z)G(z,y).
These are SP9--SP11 and the first inequality in SP16, before
its optional M0-normalized bound. We sum those actual identities
with arbitrary nonnegative summable w rather than assume M0.

Define F_w(z)=sum_xw_xG_E(z,x), F_*=sup_zF_w(z), and
delta(w)=3V^2-mu_E X_w^4. All source sums converge absolutely,
since W is finite. Summing the three labeled loss terms gives
exactly 3V E_(nu_w)L_(K_h)(w). For distinct labels, each of the
six possible earlier-source hits contributes at most
sum_z w_zF_w(z)^3. For collisions, SP10 and the union of six
coincident-pair events give at most 12 sum_z w_z^2F_w(z)^2.
Thus

\[
 \begin{split}
 \delta(w)&=3V E_{\nu_w}L_{K_h}(w)+e(w),\\
 0\le e(w)&\le6\sum_z w_zF_w(z)^3
                +12\sum_z w_z^2F_w(z)^2
            \le18F_*^2 V .
 \end{split}
 \tag{VB19}
\]

For the last bound use sum_z w_zF_w(z)=V and
sum_z w_z^2<=V, the latter following from G(z,z)=1 and
nonnegative off-diagonal correlations. No collision history is
replaced by a distinct-source history. The diagonal first pair
is empty; a diagonal residual pair has zero loss.

The sign in VB19 is the already proved SP pointwise sign.
Its explicit arbitrary-source remainder is recorded here to
show the normalizer and to avoid transplanting a physical-mesh
M0 constant. The original Gaussian specialization with an O(N^-1)
error was already paid in this unit's NI55--NI59; it is not a
new critical rate or a newly discovered variance-loss identity.

Combining VB5, VB13 and VB19 proves the exact one-sided interface

\[
 \boxed{\quad
 \frac{\delta(w)}{V^2}\ge
 3\,\frac{E_{\nu_w}\mathcal P_{K_h}(w)}V
 =3E_{\mathbb Q_w}Y .
 \quad} \tag{VB20}
\]

This conclusion uses the original history law. VB12's more general
arbitrary prior version alone would not justify VB20.

For every real N>=4, take the original Gaussian
g_N(x)=exp(-|x|_2^2/N^2), A_N^2=mu_E(sum_xg_N(x)sigma_x)^2,
w_N=g_N/A_N. Then V=1 and PB28--PB31 give
F_{*,N}^2<=1/(c_eff N). Consequently

\[
 3-EX_{w_N}^4
   =3E_{\nu_N}L_{K_h}(w_N)+e_N,\qquad
 0\le e_N\le\frac{18}{c_{\rm eff}N},\qquad
 3-EX_{w_N}^4\ge3E_{\mathbb Q_N}Y_N .
 \tag{VB21}
\]

This is through every real N, with no assumed limiting exponent,
susceptibility lower bound or selected physical subsequence.

## 6. What positive events would suffice, and what is still unpaid

If E Y>=delta_0>0, its part on Y<delta_0/2 contributes at most
delta_0/2. Cauchy--Schwarz and E Y^2<=3 on the remaining event give

\[
 \mathbb Q_w(Y\ge\delta_0/2)\ge\delta_0^2/12 .
 \tag{VB22}
\]

Conversely Q_w(Y>=a)>=p for fixed a,p>0 implies E Y>=ap.
Thus a positive lower bound on the mean of this repair certificate
is equivalent, up to explicit constants, to a fixed positive
threshold event of fixed positive true probability.
If the latter were established for all sufficiently large real N,
VB20 would give delta(w_N)>=3ap.

Any scalar distributional limit of X_(w_N) would then have variance
one and fourth moment at most 3-3ap, hence would be non-Gaussian.
Indeed VB9 gives uniform tails and all fixed moments are uniformly
integrable, so weak limits preserve the second and fourth moments.
This is a conditional scalar consequence. Neither that positive
event nor a positive mean of Y_N is proved here.

The q weights are essential even before taking a lattice limit.
For an n-vertex path H with n=2r+2, r>=1, all weights one, A its endpoints,
GR23 gives E_H G_A=n^2-E_H S_H and
E_H S_H<=n(1+t)/(1-t). Close H by one K edge to an even NN
rectangle cycle E. Its two-point formula gives

\[
 V_E=n\frac{1+t}{1-t}\frac{1-t^n}{1+t^n}
      \le n\frac{1+t}{1-t},\qquad
 q_K(K)=\frac{t^n}{1+t^n}.
 \tag{VB23}
\]

For the formula, sites at cyclic distance d have correlation
(t^d+t^{n-d})/(1+t^n), 1<=d<n; summing the geometric series
and the diagonal proves VB23. Thus
E_H G_A/V_E>=n(1-t)/(1+t)-1 tends to infinity.
There is no uniform-in-label first or second bound of the form
VB12. The actual small q_K(K) is retained by the theorem.
This finite NN graph is a scope test, not a counterexample to
the original full cubic model.

A larger cost obtained by restricting the permissible repair
paths is also not automatically covered. VB7 requires a lower
bound on every actual conditional upper increment, which GR's
global infimum supplies; a restricted infimum need not supply it.
Neither a hand-picked positive label nor a large restricted-path
cost establishes the original event needed in VB22.

Finally, Y_N tending to zero would only collapse this lower
certificate. It would not imply R_K or L_K tending to zero.
The original fixed c and Delta, unique all-real-mesh field law
and every Schwartz mixed moment, non-Gaussianity, full OS and
clustering, smooth separated Schwinger functions and complete
finite-image Möbius covariance all remain open.

## 7. Source and review boundary

The actual density, mixture, repair witness and infinite conditional
coupling are adopted from
[GR42](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/geometric-parity-repair-response-batch-42.md) and its
[complete review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/review-geometric-parity-repair-response-batch-42.md).
Root is a GR coauthor. This new moment proof is not an independent
review of GR.
[PB18](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pinned-prefix-budget-batch-18.md), PB6 and PB25--PB31,
supplies finite GHS and the exact original Gaussian normalization.
The numerical Laplace and rare-event deductions above are written
out rather than inferred by coefficient comparison.

The direct peer source is
[SP at 63a39a234d604e289221b6c7de66893e6e23f8b2](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md),
whole-file Git blob eb56daf5ed8006712e83bbf71421c4c724e27535.
The author newly read its entire 677 lines in separate complete
ranges 475--677, 1--280 and 281--474. Its own credited HC proper
completion and HS hit theorem are adopted through the operative
SP statements; their underlying full proof packets were not
newly read in this batch. No peer file is modified.
[NI14](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/information-response-batch-14.md), actual lines 770--890,
was read to check the already paid Gaussian specialization and
avoid a false novelty claim. Its other information-theoretic
conclusions are not premises here.

The new VB8--VB18 actual-mixture budget, the explicit
arbitrary-source summation in VB19, and the witness deductions
were formed by root. Numerical simulation, enumeration, CAS and
executable theorem checking are not premises. Precise author
readback, identities and any later independent review are in the
[formation record](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/msg/formation-vacuum-repair-integrability-batch-44.md).
Author checks do not count as the required nonauthor review.
