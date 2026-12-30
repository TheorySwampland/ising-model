# Joint scale response and the amplitude criterion after profiling past scales

Unit **Ising 3.3.8**, batch 10. Author: **amplitude10**.
Date: 2026-10-09 UTC. Status: complete analytic author draft; a complete
nonauthor review is required before adoption as a reviewed result.

The original critical state has a uniformly conditioned magnetic response
to an arbitrary finite number of sufficiently separated physical scales.
The constants below do not grow with the number of scales. This statement
includes the physical dilation direction at each scale, simultaneous
adjustment of the other magnetic amplitudes and scales, and finite records
of actual spin queries. The whole finite scale history can be observed at
the native query order of its largest scale.

There is a closer connection to the fixed-power question. After leaving a
specified gap between the current scale and a separated set of past scales,
profiling all those past amplitudes and dilation directions loses at most
an exponentially small amount in the logarithmic gap. Under a finite
record, its additional loss is charged to the current query accuracy; it
does not accumulate one error for every past nuisance. A growing gap and a
summable query schedule therefore preserve PR08's exact centered-primitive
criterion, including its slope endpoint.

These conclusions do not prove that the centered primitive is Cauchy. The
covariance part still follows from the SC09 hypotheses, whose oscillatory
comparison remains a limitation. No fixed exponent, positive limiting
amplitude, full-sequence field law, non-Gaussian tangent or conformal
covariance is asserted.

## 1. Original state and the adopted scale input

Use exactly the prescribed infinite critical free nearest-neighbor Ising
state with unit couplings and zero field, denoted by \(\mu_0\). Its
covariance is \(G(z)=E_0\sigma_0\sigma_z\). Fix a real center
\(c\in\mathbb R^3\), held fixed under all physical derivatives, and put

\[
g_{L,c}(x)=e^{-|x-c|^2/L^2},\quad
A_c(L)^2=E_0\Big(\sum_xg_{L,c}(x)\sigma_x\Big)^2,\quad
a_{L,c}=g_{L,c}/A_c(L),
\]
\[
Y_{L,c}=\sum_xa_{L,c}(x)\sigma_x,\qquad
Z_{L,c}=D Y_{L,c},\qquad D=L\partial_L,
\quad s_c(\log L)=E_0Z_{L,c}^2.
\tag{AR1}
\]

The auxiliary exact variance \(A_c\) is not a replacement for the fixed
pure-power normalizer required in the problem. The center will usually be
suppressed. Every constant below is uniform in its fixed value.

The following already reviewed original-state facts from
[SC09](scale-cancellation-batch-09.md) are used:

\[
H(L)=\sum_zG(z)e^{-|z|^2/(2L^2)},\qquad
1\le \frac{H(M)}{H(L)}\le C_H(M/L)^2,
\quad M\ge L\ge2;
\tag{AR2}
\]

\[
E_0Y_L^2=1,\quad E_0Y_LZ_L=0,\quad
0<s_*\le s_c(\log L)\le s^*,\quad L\ge L_0;
\tag{AR3}
\]

\[
A_c(L)^2\asymp L^3H(L)\asymp L^3\chi_{\lfloor L\rfloor}.
\tag{AR4}
\]

Here and below \(L_0\) can be enlarged by a fixed factor. SC09 also
pays the bounded logarithmic derivatives of the normalizer and the actual
source derivative, and proves the all-small-ratio estimate

\[
\begin{split}
q(L,M;\theta,\eta)
&=E_0(\theta Y_L-\eta Y_M)^2\\
&\asymp (\theta-\eta)^2+
\min(|\theta|,|\eta|)^2\min\{|\log(M/L)|^2,1\}.
\end{split}
\tag{AR5}
\]

All real amplitudes are permitted in this covariance statement.
It includes arbitrarily close real widths. The source and review were
read completely; source identities and the other read boundaries are in
the accompanying [attempt record](../msg/amplitude-attempts-batch-10.md).

For arbitrary real summable magnetic sources, the entrywise
Ding--Song--Sun inequality in this same state is

\[
0\le C_h(x,y)\le G(x-y),\qquad
\operatorname{Var}_{\mu_h}\sum_xv_x\sigma_x
\le\sum_{x,y}|v_x|G(x-y)|v_y|.
\tag{AR6}
\]

The right side keeps absolute values. It is not an upper covariance
matrix order. The finite-graph primary hypotheses and both deductions of
Corollary 1.3 were freshly checked. The free-box and summable-source
passages are those explicitly paid in SC24. No high-temperature mixing
result is used at criticality.

## 2. Decay between distant physical scales

### 2.1 The normalized Gaussian overlap has a power tail

The power in the next estimate is already present in 3.3.2's SG3 in
[sequence-scale-germ.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/sequence-scale-germ.md).
Its statement and complete Section 3 proof were read. The calculation
below reproduces that bound in the current Gaussian-width convention,
uniformly in the fixed real center; it is not counted as a new decay
exponent. SG's nonlinear concentration and exact scale-germ results are
not additional premises here.
The corresponding independent review was read through its complete
overlap and envelope check in Section 3; the exact partial-read boundary
is recorded in the attempt log.

For all \(M\ge L\ge L_0\),

\[
\boxed{0\le E_0Y_LY_M\le C(L/M)^{1/2}.}
\tag{AR7}
\]

To prove this, retain SC09's periodic spectral measure and write

\[
\mathcal Z(L)=\int e^{-L^2|p|^2/2}\,\mu^\#(dp),\qquad
H(L)=(2\pi)^{3/2}L^3\mathcal Z(L).
\]

The exact two-width calculation in SC12--SC13 gives

\[
E_0Y_LY_M=
\frac{\mathcal Z(B)}{\sqrt{\mathcal Z(L)\mathcal Z(M)}}
[1+E_c(L,M)],\qquad
B^2=(L^2+M^2)/2,
\]

where the value error is bounded uniformly at all ratios and centers.
Since \(M/\sqrt2\le B\le M\), spatial positivity gives

\[
\frac{\mathcal Z(B)}{\mathcal Z(M)}
=\left(\frac MB\right)^3\frac{H(B)}{H(M)}\le2^{3/2}.
\]

Also AR2 gives \(\mathcal Z(M)/\mathcal Z(L)\le C_H L/M\).
Combining these two inequalities proves AR7. This argument uses the
all-ratio value formula only; it does not differentiate an error bound at
an unbounded ratio.

### 2.2 A coefficient envelope pays every mixed first derivative

For \(r=0,1\), let \(a_L^{(r)}=D^ra_L\). There is a fixed constant
such that

\[
|a_L^{(r)}(x)|\le C a_{\sqrt2L}(x),\qquad L\ge L_0.
\tag{AR8}
\]

Indeed
\(Da_L=[2|x-c|^2/L^2-D\log A_c(L)]a_L\).
The slope is uniformly bounded by SC09, a polynomial times a Gaussian
is bounded by a wider Gaussian, and AR2--AR4 bound
\(A_c(\sqrt2L)/A_c(L)\). Consequently, for \(r,s\in\{0,1\}\),

\[
\boxed{
\sum_{x,y}|a_L^{(r)}(x)|G(x-y)|a_M^{(s)}(y)|
\le C\left(\frac{\min(L,M)}{\max(L,M)}\right)^{1/2}.}
\tag{AR9}
\]

This follows directly from AR7 applied to both widened sources. In
particular it controls the absolute mixed covariance, including signs
in \(Z\), at every ratio. This is an envelope argument, not an
assertion that mixed derivatives of the theta error decay at all ratios.

For each fixed \(b>1\), every \(L\in[R,bR]\) also satisfies

\[
|a_L(x)|+|Da_L(x)|\le C_b a_{2bR}(x).
\tag{AR10}
\]

If \(v=\theta a_L-\eta a_M\), with \(L,M\in[R,bR]\), AR5 and
integration of AR10 along the real width interval yield the stronger
pointwise difference envelope

\[
\boxed{|v_x|\le C_b\sqrt{q(L,M;\theta,\eta)}\,a_{2bR}(x).}
\tag{AR11}
\]

For amplitudes of the same sign, split at the smaller absolute amplitude.
The coefficient is bounded by
\(C_b[|\theta-\eta|+\min(|\theta|,|\eta|)|\log(M/L)|]a_{2bR}\).
The fixed upper ratio \(b\) and AR5 pay this by \(C_b\sqrt q\).
For opposite signs the amplitude difference already equals the sum of
the absolute amplitudes. The zero contrast is included. No fixed additive
error is introduced in AR11.

## 3. A uniformly invertible scale susceptibility operator

Fix \(b>1\). There is \(B_0(b)>b\) such that the following holds for
every \(B\ge B_0(b)\), every \(R_0\ge L_0\), and every finite set of
integer indices \(I\subset\{0,1,\ldots\}\). Set

\[
R_j=B^jR_0,\qquad L_j\in[R_j,bR_j].
\tag{AR12}
\]

For arbitrary real \(u_j,v_j\),

\[
\boxed{
c\sum_{j\in I}(u_j^2+v_j^2)
\le E_0\left[\sum_{j\in I}(u_jY_{L_j}+v_jZ_{L_j})\right]^2
\le C\sum_{j\in I}(u_j^2+v_j^2).}
\tag{AR13}
\]

The constants depend on the fixed band ratio and a chosen lower
separation, but not on \(|I|\), \(R_0\), the widths within the bands,
or the fixed center. Thus a physical dilation cannot be canceled by
arbitrarily many well-separated Gaussian amplitude and dilation sources.

Here is the uniform matrix argument. The diagonal \(2\)-by-\(2\)
blocks are exactly \(\operatorname{diag}(1,s_c(\log L_j))\), by AR3.
Every off-diagonal entry is bounded in absolute value by
\(C\sqrt b B^{-|j-k|/2}\), by AR9. If
\(d_*:=\min(1,s_*)\), choosing \(B_0\) sufficiently large makes
the sum of off-diagonal block operator norms in each row at most
\(d_*/2\). For a finite block vector, use
\(2|\xi_j||\xi_k|\le|\xi_j|^2+|\xi_k|^2\) to bound the entire
off-diagonal quadratic form by that row sum. This gives AR13. No
Toeplitz property, stationary scale law, or independent-scale assumption
is used.

The same proof applies to any finite increasing list of widths whose
successive ratios exceed a sufficiently large fixed constant: AR9 bounds
an off-diagonal entry by the geometric ratio raised to half the distance
between the two list indices. Exact geometric spacing is a convenient
band arrangement, not an extra premise of the matrix argument.

The same proof with absolute coefficient arrays gives

\[
\left\|\left|\sum_j(u_ja_{L_j}+v_jDa_{L_j})\right|\right\|_G^2
\le C\sum_j(u_j^2+v_j^2),\qquad
\|f\|_G^2:=\sum_{x,y}f_xG(x-y)f_y.
\tag{AR14}
\]

To check this step, first replace the pointwise absolute value by
\(\sum_j(|u_j||a_{L_j}|+|v_j||Da_{L_j}|)\). AR9 and the same
summable row bound control the resulting positive quadratic form.

There is a countable extension with a precise meaning. For
\(\xi=(u_j,v_j)_{j\ge0}\in\ell^2\), the finite partial sums in AR13
converge in \(L^2(\mu_0)\) to an odd random variable \(T\xi\), and

\[
c\|\xi\|_2^2\le E_0(T\xi)^2\le C\|\xi\|_2^2,\qquad
E_0e^{zT\xi}\le e^{Cz^2\|\xi\|_2^2/2}\quad(z\in\mathbb R).
\tag{AR15}
\]

For finite sums the exponential bound follows by integrating AR6 along
the signed source ray and using AR14. The same bound for a difference of
partial sums gives uniform exponential integrability, while their
\(L^2\) convergence gives convergence in probability. These two facts
pass the exponential moments to the limit. They also show that
\(e^{T\xi}/E_0e^{T\xi}\) is the \(L^1(\mu_0)\) limit of the actual
finite-source densities. This defines an actual absolutely continuous
experiment on the original spin probability space. It is not described
as a deterministic \(\ell^1(\mathbb Z^3)\) field: that summability need
not hold for an infinite \(\ell^2\) scale vector.

## 4. Joint genuine magnetic response without a dimension loss

### 4.1 A bounded \(\ell^2\) ball has a uniformly positive Hessian

For the countable experiment in AR15 write

\[
p(\xi)=\log E_0e^{T\xi},\qquad
d\mu_\xi=e^{T\xi-p(\xi)}d\mu_0.
\]

On every ball \(\|\xi\|_2\le A_0<\infty\),

\[
\boxed{
c_{A_0}\|\eta\|_2^2
\le \nabla^2p(\xi)[\eta,\eta]
=\operatorname{Var}_{\mu_\xi}(T\eta)
\le C\|\eta\|_2^2.}
\tag{AR16}
\]

The derivatives exist as Fr\'echet derivatives. For example, Taylor's
formula for the exponential is dominated on a bounded ball by the
exponential moments in AR15 and its polynomially weighted versions;
those bounds are uniform in the direction's unit vector. This proves
the first two derivative formulas and their continuity. Finite
truncations give the same formulas, and uniform integrability passes
their first two tilted moments to the stated limits.

For the lower bound, apply the independent-copy identity to two odd
variables \(S=T\xi\), \(W=T\eta\):

\[
\operatorname{Var}_{e^S\mu_0/Ee^S}W
=\frac{E_0[(W-W')^2e^{S+S'}]}{2(E_0e^S)^2}
\ge\frac{E_0W^2}{(E_0e^S)^2}.
\tag{AR17}
\]

The inequality pairs the configuration and its simultaneous spin flip
in both independent copies; the resulting \(\cosh(S+S')\) is at
least one. AR13--AR15 then give a lower factor
\(c e^{-CA_0^2}\). The upper bound is AR6 and AR14 for finite sources,
followed by the just-paid limit. Entrywise DSS is never applied directly
to an undefined infinite magnetic sum.

For an ordinary finite multi-scale family

\[
h_{\theta,t}=\sum_{j\in I}\theta_jY_{e^{t_j}},\qquad
\|\theta\|_2\le A_0,
\quad e^{t_j}\in[R_j,bR_j],
\tag{AR18}
\]

its actual Fisher quadratic form therefore satisfies

\[
\boxed{
c_{A_0}\sum_j(\dot\theta_j^2+\theta_j^2\dot t_j^2)
\le I^{\rm full}_{\theta,t}(\dot\theta,\dot t)
\le C\sum_j(\dot\theta_j^2+\theta_j^2\dot t_j^2).}
\tag{AR19}
\]

Indeed the source derivative is exactly
\(\sum_j(\dot\theta_jY_{e^{t_j}}+\theta_j\dot t_jZ_{e^{t_j}})\).
At fixed \(j\), minimizing over all amplitude directions and all
other physical scale directions leaves

\[
c_{A_0}\theta_j^2
\le J^{\rm full}_j(\theta,t)\le C\theta_j^2.
\tag{AR20}
\]

Zero amplitude gives zero physical scale information. The lower bound is
uniform over the number of nuisance directions, since their entire
quadratic form is controlled in AR19.

### 4.2 Finite differences allow all widths to move simultaneously

For two parameter pairs in the same bands let

\[
h=\sum_j\theta_jY_{L_j},\qquad k=\sum_j\eta_jY_{M_j},
\quad \|\theta\|_2,\|\eta\|_2\le A_0,
\]
\[
q_j=E_0(\theta_jY_{L_j}-\eta_jY_{M_j})^2,\qquad
Q=E_0(h-k)^2.
\]

After increasing the fixed separation \(B_0(b)\) once,

\[
\boxed{\tfrac12\sum_jq_j\le Q\le\tfrac32\sum_jq_j,\qquad
\||h-k|_{\rm coef}\|_G^2\le C_b\sum_jq_j.}
\tag{AR21}
\]

Here \(|h-k|_{\rm coef}\) means the pointwise absolute value of its
spin coefficients, not the absolute random variable. To prove AR21,
use AR11 in each band. The absolute covariance of two contrast variables
is at most \(C_bB^{-|j-k|/2}\sqrt{q_jq_k}\), by AR7 at the widths
\(2bR_j\). The diagonal is exactly \(q_j\). The same row-sum argument
as in AR13 proves both assertions. Hence the retained cancellation in an
arbitrarily small individual width difference remains valid when every
other scale changes as well.

With the convention \(\mathsf H(P,Q)^2=1-\int\sqrt{dP\,dQ}\),
the two genuine source laws satisfy

\[
\boxed{
D(\mu_h\Vert\mu_k)\asymp_{A_0,b}\sum_jq_j,\quad
D(\mu_k\Vert\mu_h)\asymp_{A_0,b}\sum_jq_j,}
\]
\[
\boxed{
\mathsf H(\mu_h,\mu_k)^2\asymp_{A_0,b}\sum_jq_j,\qquad
\|\mu_h-\mu_k\|_{\rm TV}\asymp_{A_0,b}\sqrt{\sum_jq_j}.}
\tag{AR22}
\]

For detail, the positive source envelope on the straight segment between
\(h\) and \(k\) has zero-field variance at most \(CA_0^2\), by
AR14's one-source version. AR17 and AR6--AR21 bound the segment variance
of \(h-k\) above and below by fixed multiples of \(Q\). The two KL
Taylor remainders and the midpoint convexity gap give the first three
comparisons. Here \(Q\le CA_0^2\), so the affinity's exponential
conversion is uniform.

For the TV lower bound, the spin-flip identity SC27 gives

\[
\|\mu_h-\mu_k\|_{\rm TV}
\ge\tfrac12e^{-(p_h+p_k)/2}
E_0[e^{-|h+k|/2}|h-k|].
\]

AR6--AR21 give \(E_0(h-k)^4\le C Q^2\) by integration of a
subgaussian tail, and therefore \(E_0|h-k|\ge c\sqrt Q\).
The variable \((h+k)/2\) has a subgaussian proxy \(CA_0^2\).
Truncating it at one fixed large level and using Cauchy--Schwarz on the
discarded part proves the lower bound. Pinsker and the upper KL estimate
give the upper bound. There is no reverse Pinsker step.

AR22 is an assertion on one original spin space. It neither identifies
the unperturbed distribution at different scales nor assumes independent
copies of the lattice at the different source widths.

## 5. One finite record for an entire scale history

### 5.1 Conditional sampling charges the actual contrast in each band

It is convenient to use the equivalent native query quantity

\[
\nu(R)=\frac{R^3}{H(R)}\asymp
n_*(R)=\frac{R^3}{\chi_{\lfloor R\rfloor}}.
\tag{AR23}
\]

Fix an exponent \(s_0>3/2\). For each band choose the fixed location
law

\[
\pi_j(x)=\frac{(1+|(x-c)/R_j|^2)^{-s_0}}{W_j},\qquad
W_j=\sum_x(1+|(x-c)/R_j|^2)^{-s_0}\asymp R_j^3.
\]

Draw \(N_j\) locations independently in every band, independently
between bands and independently of the one original spin configuration.
The record is

\[
\mathcal U_I=\big((J_{ji},\sigma_{J_{ji}}):
j\in I,\ 1\le i\le N_j\big),\qquad
\epsilon_j=\nu(R_j)/N_j.
\tag{AR24}
\]

All locations and counts are fixed in law throughout the parameter
family. Repeated sites, including repeats between bands, return the same
original spin and may be cached. The location support is noncompact.
These are finite query counts, not deterministic spatial cutoffs.

For the coefficient contrast \(v_j=\theta_ja_{L_j}-\eta_ja_{M_j}\),
AR11 and the polynomial weight give

\[
\mathcal B_j(v_j):=\sup_x\frac{|v_j(x)|}{\pi_j(x)},\qquad
\mathcal B_j(v_j)^2\le C_b\nu(R_j)q_j.
\tag{AR25}
\]

The estimator
\(\widehat W=\sum_jN_j^{-1}\sum_i
v_j(J_{ji})\sigma_{J_{ji}}/\pi_j(J_{ji})\)
has conditional mean \(W=h-k\) given every original configuration.
Conditional independence of the sampled locations, including between
bands, gives

\[
\log E_J[e^{\widehat W-W}\mid\sigma]
\le\frac12\sum_j\frac{\mathcal B_j(v_j)^2}{N_j}
\le C_b\sum_j\epsilon_jq_j.
\tag{AR26}
\]

The bound for one summand follows because a variable in
\([-\mathcal B_j,\mathcal B_j]\) has every exponentially tilted
variance at most \(\mathcal B_j^2\); integrate its logarithmic Laplace
second derivative. The independence used here is conditional on all
spins. No independence between repeated spin values is claimed.

Let \(P_h,P_k\) be the genuine source laws enlarged by these common
independent locations, \(\pi_h^{\mathcal U},\pi_k^{\mathcal U}\)
their actual record laws, and \(K_k=P_k(\cdot\mid\mathcal U_I)\).
The conditional-unbiased entropy argument from RQ08, reproduced in
SC32, applies to the sum estimator and yields

\[
\boxed{
0\le D(P_h\Vert P_k)-D(\pi_h^{\mathcal U}\Vert\pi_k^{\mathcal U})
=D(P_h\Vert K_k\pi_h^{\mathcal U})
\le C_b\sum_j\epsilon_jq_j.}
\tag{AR27}
\]

To see the anchor explicitly, under \(P_k\) tilt by
\(e^{\widehat W}\). AR26 places its logarithmic normalizer between
that of \(e^W\) and that value plus the displayed budget. Under the
actual first law, \(E_{P_h}(\widehat W-W)=0\). The auxiliary density
is record-measurable, so its conditional kernel equals \(K_k\).
The entropy chain rule proves AR27 for the actual observed marginal,
not the auxiliary one. The reverse orientation uses \(K_h\).

If \(\sup_j\epsilon_j\le\epsilon_0(A_0,b)\), the actual record
distances have exactly the orders in AR22. For KL subtract AR27. For
Hellinger and TV use the same anchor, its identity
\(K_k\pi_k^{\mathcal U}=P_k\), contraction and the triangle
inequality. The reconstruction error is at most a constant times
\(\sqrt{\sum\epsilon_jq_j}\). A sufficiently small common
\(\epsilon_0\) absorbs it uniformly even if all \(q_j\) tend to zero.

The actual Fisher loss has the corresponding matrix bound

\[
\boxed{
0\le(I^{\rm full}-I^{\mathcal U})[(\dot\theta,\dot t)]
\le C_b\sum_j\epsilon_j
(\dot\theta_j^2+\theta_j^2\dot t_j^2).}
\tag{AR28}
\]

For each tangent use the same unbiased estimator. Its conditional
centered covariance is the coefficient weighted square sum minus the
true tangent square, divided by \(N_j\). Thus the positive square sum
alone is an upper bound under every actual magnetic law. Independent
location groups add these risks with no cross term conditional on the
spins. The optimum record-conditional predictor can only improve the
risk. Gaussian decay, AR4 and the fixed polynomial law pay the right
side. Subtracting AR28 from AR19 preserves its lower bound and all
profiled conclusions when the common accuracy cutoff is small enough.

### 5.2 The total count has the order of the largest scale

The all-ratio estimate, with its constant used once at the actual two
endpoints, gives

\[
\boxed{\frac{\nu(L)}{\nu(M)}
=\left(\frac LM\right)^3\frac{H(M)}{H(L)}
\le C_H\frac LM,\qquad M\ge L\ge2.}
\tag{AR29}
\]

In particular, if \(J=\max I\), then

\[
\sum_{j\in I}\nu(R_j)\le C\nu(R_J).
\tag{AR30}
\]

Since \(G\le1\), the Gaussian lattice sum gives \(\nu(R)\ge c>0\)
for \(R\ge2\). Ceilings consequently cost a constant factor as well.
For a sufficiently large constant \(K=K(A_0,b)\), choosing
\(N_j=\lceil K\nu(R_j)\rceil\) proves

\[
\boxed{\sum_{j\in I}N_j\le C_{A_0,b}\nu(R_J)
\asymp C_{A_0,b}n_*(R_J).}
\tag{AR31}
\]

The same record therefore retains the geometry of every multi-scale
source pair in AR22 and its full profiled Fisher matrix at the native
query order of the largest scale. There is no extra factor \(|I|\).
The inherited \(\chi_{\lfloor R\rfloor}\ge cR^{4/3}\) permits the
weaker explicit order \(O(R_J^{5/3})=o(R_J^3)\).

A sufficiently large constant multiple retains the metric. It is not
asserted to reconstruct every field component with an error tending to
zero, and no such assertion is needed for AR27--AR31.

## 6. Profiling a growing past history preserves the amplitude primitive

### 6.1 Distant nuisance directions have a small total projection

Let the current width be \(L\), and let \(\mathcal P\) be a finite
set of older widths \(M_k\) whose successive ratios are at least the
fixed large separation used in AR13. Assume

\[
M_k\le e^{-g}L,\qquad g\ge g_0.
\tag{AR32}
\]

Here \(g_0\) is a sufficiently large fixed number. Profile the
current amplitude and every old amplitude and dilation direction:

\[
\mathcal N=\operatorname{span}\{Y_L,Y_{M_k},Z_{M_k}:k\in\mathcal P\},
\qquad j^{\rm full}_{\mathcal P}(L)
=\inf_{V\in\mathcal N}E_0(Z_L-V)^2.
\]

Then

\[
\boxed{0\le s_c(\log L)-j^{\rm full}_{\mathcal P}(L)
\le C e^{-g}.}
\tag{AR33}
\]

Indeed AR13 gives a uniform lower bound on the Gram matrix \(A\) of
the nuisance basis, including the current \(Y_L\). Let \(c_L\) be
its covariance vector with \(Z_L\). The first entry is zero. AR9
and geometric separation of the old widths give

\[
\|c_L\|_2^2\le C\sum_k M_k/L\le C e^{-g}.
\]

The lost variance is exactly \(c_L^{\mathsf T}A^{-1}c_L\), which
proves AR33. This pays the aggregate nuisance effect rather than bounding
one projection separately and multiplying by the number of past scales.
At a fixed current width, the lower cutoff \(M_k\ge L_0\) and geometric
separation make this old-width collection finite. Its cardinality may
grow without bound as the current width increases.

### 6.2 Under a finite record, only its current error enters the bound

Suppose a record supplies the original conditional means of the current
pair and all the old pairs, with a residual covariance matrix \(E\)
satisfying

\[
0\preceq E\preceq C\operatorname{diag}
(\epsilon,\epsilon,\epsilon_k,\epsilon_k:k\in\mathcal P),
\qquad \sup_k\epsilon_k\le\epsilon_0.
\tag{AR34}
\]

The two current entries refer to \((Z_L,Y_L)\), and
\(\epsilon\le\epsilon_0\). AR28's explicit sampling proof gives
this bound for the fixed finite query record, even if it contains more
query groups than the displayed ones. Choose the common cutoff small
enough to keep the observed nuisance matrix \(A_U=A-E_{NN}\)
uniformly positive. Define

\[
j^{U}_{\mathcal P}(L)
=\inf_{V\in\mathcal N}
E_0\{E_0[Z_L-V\mid U]^2\}.
\]

Then

\[
\boxed{0\le s_c(\log L)-j^{U}_{\mathcal P}(L)
\le C(e^{-g}+\epsilon).}
\tag{AR35}
\]

For completeness, block decomposition with the target first gives

\[
j^{U}_{\mathcal P}=s_c-E_{00}
-(c_L-E_{N0})^{\mathsf T}A_U^{-1}(c_L-E_{N0}).
\tag{AR36}
\]

Positive semidefiniteness gives
\(\|E_{N0}\|_2^2\le E_{00}\|E_{NN}\|_{\rm op}
\le C\epsilon\epsilon_0\).
Use this, \(E_{00}\le C\epsilon\), the inverse bound on \(A_U\),
and AR33's covariance-vector estimate in AR36. This proves AR35.
In particular a fixed small error at every old nuisance does not add
one error per nuisance to the current profiled density. The positive
residual matrix, including its off-diagonal block, is essential.

This density is a zero-strength limit of actual physical Fisher
information. At each fixed finite set \(\mathcal P\), consider the
ordinary multi-scale family with current magnetic amplitude \(\alpha\)
and old amplitudes \(\alpha b_k\), where every \(b_k\ne0\) is fixed.
Profile all magnetic amplitudes and the old physical scale parameters.
Before taking \(\alpha\to0\), their nuisance score span contains
the current \(Y_L\) and every old \(Y_{M_k},Z_{M_k}\); multiplying
an individual nonzero nuisance score by \(\alpha b_k\) does not alter
its span. Divide the current profiled information by \(\alpha^2\)
and let \(\alpha\to0\). The actual observed scores converge to their
zero-field conditional means, and the nuisance matrix remains positive.
All the finitely many sources are bounded at this fixed scale set, so
conditional tilted quotients and their moments converge uniformly for
small \(\alpha\). Their Schur complement is exactly AR36. Thus old
\(Z\) directions have not been silently assigned nonzero Fisher
information at an identically zero physical amplitude.
This zero-strength limit is taken at each fixed current scale and finite
past set. No uniformity in the growing cardinality, or exchange with the
infinite scale integral, is asserted for that limit.

### 6.3 A nested finite record and an integrable historical correction

Here is a concrete all-real-scale construction. Let
\(R_j=2^jR_0\), \(j\ge0\), and cover the current widths by the
bands \([R_j,2R_j]\). Choose an integer \(m\) sufficiently large
that bands whose indices differ by at least \(m\) meet the separation
condition of Section 3. Choose \(p>1\), a sufficiently large fixed
\(r_0\), and

\[
r_j=r_0+\lceil p\log_2(2+j)\rceil,\qquad
\mathcal P_j=\{k\in\{0,\ldots,j-r_j\}:k\equiv0\pmod m\}.
\tag{AR37}
\]

Fix any \(M_k\in[R_k,2R_k]\) for the selected past probes. At a
current \(L\in[R_j,2R_j]\), the gap is at least
\((r_j-1)\log2\). An empty past set causes no difficulty.
For every integer band, sample the polynomial location law of Section 5
with

\[
N_k=\lceil K\nu(R_k)(1+k)^p\rceil,
\qquad U_{\le j}=\bigcup_{k=0}^j U_k.
\tag{AR38}
\]

The location groups can be chosen once, so the finite records are nested.
There is still only one original spin configuration. On the entire
current band the record is held fixed. If
\(j_{\rm hist}(t)=j^{U_{\le j}}_{\mathcal P_j}(e^t)\) for
\(t\in[\log R_j,\log R_{j+1})\), AR35 gives

\[
\boxed{0\le s_c(t)-j_{\rm hist}(t)
\le C(1+j)^{-p},\qquad
\int_{\log R_0}^\infty[s_c(t)-j_{\rm hist}(t)]dt<\infty.}
\tag{AR39}
\]

For the sampling residual, use only the target group and the separated
old groups when applying AR34. Additional queries in \(U_{\le j}\)
can only reduce that residual matrix. The old accuracies are uniformly
small once \(K\) is large, while the current accuracy is
\(O((1+j)^{-p})\). AR37 pays the other term in AR35. Each current
band has logarithmic length \(\log2\), so summation proves the last
assertion, including any final partial interval. Scores and conditional
means are continuous within a fixed band; the piecewise density is
measurable. No continuity at a change of record is required.
In particular \(j_{\rm hist}(t)\ge s_*/2\) at every sufficiently late
real time, after increasing only a fixed initial cutoff.

Moreover AR29 gives the total count

\[
\boxed{\sum_{k=0}^jN_k
\le C K(1+j)^p\nu(R_j)
\le C'(1+j)^pR_j^{5/3}=o(R_j^3).}
\tag{AR40}
\]

This construction profiles an increasing, geometrically separated set of
past scales, after omitting a logarithmic gap of order \(\log(2+j)\).
It does not profile every densely spaced past scale. The omission in
physical scale ratio is of order \((2+j)^p\), or a power of
\(\log L\), not a fixed fraction of the number of elapsed scale bands.

### 6.4 The exact amplitude equivalence keeps its endpoint

Use the center-uniform SC09 version of PR13,

\[
s_c(t)=3-k_c(t)+\tfrac12k_c'(t)+e_c(t),\qquad
k_c(t)=\partial_t\log A_c(e^t),\qquad e_c\in L^1(dt).
\tag{AR41}
\]

The normalizer and its first two logarithmic derivatives have the actual
bounds paid in SC09. Thus PR39's proof applies at the fixed center.
Explicitly, if \(a_c(t)=\log[1+r_c(e^t)]\) is SC10--SC11's center
correction and \(R\) its normalized spectral radius, then
\(k_c=3-E R+a_c'/2\) and
\((E R)'=2E R-2\operatorname{Var}R\). Together with SC15 these give
AR41, with error
\(e_c=a_c'/2-a_c''/4+O(e^{-c_1e^{2t}})\), which is integrable.
For every proposed real exponent \(\kappa\), AR39 gives the equivalent
criterion

\[
\boxed{
\lim_{L\to\infty}\frac{A_c(L)}{L^\kappa}\in(0,\infty)
\quad\Longleftrightarrow\quad
\lim_{T\to\infty}\int_{\log R_0}^{T}
[j_{\rm hist}(t)-(3-\kappa)]dt
\text{ exists and is finite}.}
\tag{AR42}
\]

For clarity, writing \(b(t)=\log A_c(e^t)-\kappa t\), the full
density has the exact integrated identity

\[
\int_{t_0}^{T}[s_c(t)-(3-\kappa)]dt
=-[b(T)-b(t_0)]+\tfrac12[k_c(T)-k_c(t_0)]
+\int_{t_0}^{T}e_c(t)dt.
\tag{AR43}
\]

If \(b\) converges, bounded \(b''\) implies \(b'\to0\), so the
primitive converges. Conversely convergence of the primitive makes
\(F=b-b'/2\) converge; the bounded slope gives \(b=O(t)\), which
excludes the growing homogeneous solution and yields
\(b(t)=2\int_t^\infty e^{-2(u-t)}F(u)du\).
This proves convergence of \(b\). Finally AR39 changes the primitive
by an absolutely convergent integral, proving AR42. No separate limit
of the effective exponent was assumed, and the slope endpoint was not
discarded. The compact-reference normalizer and full field law require
their own additional convergence steps.

## 7. Failure boundary and the next required estimate

The positive, uniformly conditioned response proved here means that
separated physical source directions remain visible even under growing
nuisance adjustment and finite observation. It supplies no comparison of
the distributions of the unperturbed field at two different absolute
scales, and no sign for the increments in AR42.

In particular the covariance steps AR7--AR15 and AR33 use only the
already checked SC09 two-point hypotheses. SC38's positive,
positive-definite oscillatory comparison satisfies those hypotheses and
has a nonconstant periodic amplitude. The full comparison is not asserted
to have the original Ising DLR law or the actual-spin query construction.
The higher-dimensional magnetic comparison uses the original DSS
inequality and spin flip, but its constants and lower Hessian bound do
not measure any signed evolution of the physical density.

Two tempting upgrades have therefore been rejected:

1. A uniform positive Fisher lower bound cannot replace the Cauchy estimate
   for the centered primitive. The subtraction \(3-\kappa\) and the
   slope endpoint remain necessary.
2. A fixed guard gap gives only a uniformly small nuisance loss
   \(O(e^{-g})\). Its integral over an infinite scale axis need not
   converge. The growing guard in AR37 is an actual requirement of the
   integrable equivalence, not a disposable technical detail.

The initial higher-cumulant alternatives were screened against the
existing PL06/MC05/MD06 source calculations. Their positive pressure
production and first translation-volume identity were already paid.
Merely differentiating those identities again, or introducing a positive
four-point separation measure, supplied no sign for AR42. These routes
were not relabeled as new amplitude estimates.

The next original-model estimate would have to constrain the signed
increments of \(j_{\rm hist}-(3-\kappa)\), or compare the joint
magnetic generating function after a common shift of every physical
scale. Neither is supplied by a within-state Gram bound. This manuscript
makes such a comparison quantitatively well-conditioned and retains it
in one finite observation, while leaving its actual Cauchy estimate open.

## 8. Provenance and execution boundary

The complete AGENTS.md, ENTRY.md, input/problem.md and input/README.md
were read. AGENTS2.md was not read. Only this branch's assigned new main
file and attempt record were written. No git operation, forum action,
other-unit edit or modification of an old frozen source occurred.

SC09's main and its complete nonauthor review were read. PR08's adopted
amplitude-equivalence proof and review were read at their actual ranges.
The inherited sampler is RQ08 as proved explicitly in the read SC09
interface; its original mechanism and native order retain the documented
Galicza--Pete attribution. No fresh Galicza--Pete theorem is used as an
additional premise of the direct conditional sampling proof here.

Fresh primary reading used Ding--Song--Sun,
[arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3): finite model
(1.1), Theorem 1.1, Corollary 1.3, boundary interpretation, Remark 1.4,
and both complete Section 3 deductions of Corollary 1.3. The full
two-parameter induction remains an established primary theorem. Its
high-temperature spatial-mixing conclusion and signed-field ray
monotonicity are not adopted.

The branch's new analytic steps are the all-ratio dilation envelope transfer,
uniform multi-scale Gram and contrast estimates, their genuine magnetic
and finite-query extensions without a scale-count loss, and the growing
past-profile correction AR33--AR42. The exact source-reading boundary,
failure record and final byte identities are recorded in
[amplitude-attempts-batch-10.md](../msg/amplitude-attempts-batch-10.md).

**New mathematical programs executed: zero. Old checker reruns: zero.**
All mathematical work here is analytic. File and hash checks, if run,
are provenance checks and supply no mathematical evidence.
