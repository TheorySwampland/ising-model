# Nonlinear boundary prediction, connected four-point response, and the interface budget

Unit **Ising 3.3.8**, batch 06. Date: 2026-10-09 UTC.
Author: interface06. A complete nonauthor review is required for this manuscript.

**Result.** An actual boundary cubic observable, after removing its full
linear boundary projection, has a bulk response equal to a precise
connected four-point remainder. Its finite Gram matrix gives a positive
correction to the original two-point boundary prediction bound and hence
to PM05's internal-FK resolvent upper bound. Separately, the original
nearest-neighbor model has a strictly positive, uniform nonlinear
prediction contribution on the actual spacing-two grid, for every real
source. That second assertion uses the local Ising conditional mean,
finite energy, and conditional product orthogonality; it is not a general
Hilbert-space projection identity.

These results do not prove growth of the PM all-edge interface energy.
The new connected four-point term belongs to the **spin predictor**, not
to the geometry remainder. The strict spacing-two contribution remains
microscopic after the macroscopic field normalization. Fixed pure-power
amplitude, full-sequence uniqueness, a non-Gaussian limiting law, and the
full OS and Möbius target remain open.

The repository AGENTS.md and this unit's ENTRY.md, input/problem.md and
input/README.md were read completely. AGENTS2.md was not read. The complete
PM05 manuscript and its complete nonauthor review, and the complete CM03
and CL04 manuscripts, were read. They remain frozen. The fresh read-only
peer pin is ba331f4cfc94aa2237281fbc65d2e5bcce6d911d, tree
dc42a73b5328966c79d36426f5990ca45e2676ad.

## 1. The actual finite boundary observation

Let mu be the prescribed infinite-volume, critical free, zero-field Ising
state. In Sections 1--4, C and O are disjoint finite sets of sites, with
X=sigma_C and Y=sigma_O. Every expectation is in the original state. Put

\[
 M=G_{O,O},\qquad L=G_{C,O}M^{-1},\qquad
 T=G_{C,C}-G_{C,O}M^{-1}G_{O,C},
 \tag{IG1}
\]
\[
 P=E[X\mid Y],\qquad
 Q=E\operatorname{Cov}(X\mid Y),\qquad
 N=\operatorname{Cov}(P-LY).
 \tag{IG2}
\]

Global spin flip centers every displayed odd variable. Conditional
expectation is the best mean-square predictor, and LY is the best linear
one. Orthogonality gives the exact identity

\[
 \boxed{T=Q+N.}
 \tag{IG3}
\]

All finite spin marginals have full support. For the cubic model at a
finite inverse temperature beta, the single-site conditional probability
of either sign is at least

\[
 \epsilon_\beta=(1+e^{12\beta})^{-1}>0.
 \tag{IG4}
\]

The same lower bound holds after conditioning on any subset of other
spins, by the tower property. Sequential conditioning gives probability
at least epsilon_beta^{|A|} to every configuration on any finite A.
Consequently the finite covariance matrices in IG1 are positive definite:
a nonzero linear spin function cannot be constant on the full Boolean
cube. T is their positive Schur complement. At the application beta is
always the same beta_c; no numerical value of beta_c is needed.

This section is finite regression bookkeeping. The original-model input
appears in the connected response identification below, the inherited PM
inequality in Section 4, and the quantitative local result in Section 5.

## 2. A full-boundary cubic Gram budget

Choose distinct triples B subset O, each containing three distinct sites,
and denote their finite collection by mathcal B. Put

\[
 W_B=\prod_{u\in B}\sigma_u,\qquad
 c_B=E[YW_B],\qquad
 Z_B=W_B-c_B^{\mathsf T}M^{-1}Y.
 \tag{IG5}
\]

The cubic observable is projected against **all of O**, not just its
three sites. Let Z denote the column of Z_B's and define

\[
 \mathsf V=E[ZZ^{\mathsf T}],\qquad A=E[XZ^{\mathsf T}].
\]

Every entry of V uses the actual original moments, through degree six:

\[
 \mathsf V_{BB'}=E\sigma_{B\triangle B'}-c_B^{\mathsf T}M^{-1}c_{B'}.
 \tag{IG6}
\]

It is not a Gaussian Wick Gram matrix. Distinct cubic Boolean monomials
are linearly independent modulo the linear monomials. Indeed, if a linear
combination vanishes almost surely, full support makes it the zero
function on the Boolean cube; uniform Walsh orthogonality then makes each
coefficient zero. Thus V is positive definite. More quantitatively, for
every vector w,

\[
 w^{\mathsf T}\mathsf Vw
 =\inf_\ell E(w^{\mathsf T}W-\ell^{\mathsf T}Y)^2
 \ge (2\epsilon_{\beta_c})^{|O|}\,|w|^2.
 \tag{IG7}
\]

This finite bound deteriorates exponentially with the number of boundary
sites. It is not a scale-uniform lower bound on a large Gram matrix.

Since Z is boundary measurable and orthogonal to every coordinate of Y,
its covariance with P-LY is A. The covariance of
P-LY-A V^{-1}Z is therefore nonnegative, proving

\[
 \boxed{
 A\mathsf V^{-1}A^{\mathsf T}\preceq N,
 \qquad Q\preceq T-A\mathsf V^{-1}A^{\mathsf T}.
 }
 \tag{IG8}
\]

For a real interior source a and any real vector w on the cubic family,

\[
 a^{\mathsf T}Na\ge
 \frac{(a^{\mathsf T}Aw)^2}{w^{\mathsf T}\mathsf Vw}
 \quad(w\ne0).
 \tag{IG9}
\]

For example, if Aw is nonzero, the concrete real source a=Aw witnesses a
strict positive gain. Neither a nor the entries of A are required to have
one sign. Individual rank-one inequalities cannot be added by replacing
V^{-1} with its diagonal: different cubic observables are generally
correlated. The full Gram matrix pays that correlation.

### 2.1 The connected four-point remainder

Write U_4(x,u,v,w) for the original fourth cumulant, including all allowed
coincidences. For a triple B={u,v,w}, let U_{C,B} be its vector with first
argument in C, and similarly U_{O,B}. Then

\[
 \boxed{
 A_{\cdot B}=U_{C,B}-G_{C,O}M^{-1}U_{O,B}.
 }
 \tag{IG10}
\]

To prove this without dropping contact terms, let v_B be the vector on O
whose u,v,w entries are respectively G(v,w), G(u,w), G(u,v), with all other
entries zero. The definition of the connected four-point function gives

\[
 E[XW_B]=G_{C,O}v_B+U_{C,B},\qquad
 c_B=Mv_B+U_{O,B}.
\]

Subtract the full linear boundary prediction in IG5. The paired two-point
terms cancel exactly, leaving IG10. If the first argument is u, v or w,
the cumulant is still present; for example
U_4(u,u,v,w)=-2G(u,v)G(u,w). These contacts are essential for the identity.

Thus IG8 is a positive budget for the part of the actual connected
four-point response not explained by the original two-point linear
boundary extension. No locality or sign is assumed for M^{-1}. No
identification of this extension with a Laplace-harmonic function is made.

### 2.2 Exhausting the odd boundary space

One can replace the cubic family by any collection of distinct odd
subsets of O of size at least three. The same full-support argument and
Gram proof apply, now using the corresponding higher moments. Taking all
such subsets exhausts the odd Boolean functions of Y. Since P is odd,
there is then equality in IG8. Cubics alone already exhaust the nonlinear
odd sector when |O| is three or four. For six observed spins, the cubic
and quintic monomials together exhaust it. This is a finite-dimensional
description, not an assertion that any fixed degree suffices on a growing
boundary.

## 3. Exactly three revealed spins

For O=B={u,v,w}, write

\[
 a=G(u,v),\quad b=G(u,w),\quad c=G(v,w),\qquad
 M=\begin{pmatrix}1&a&b\\a&1&c\\b&c&1\end{pmatrix},
\]
\[
 d=(ab,ac,bc)^{\mathsf T},\qquad
 \zeta=(c,b,a)^{\mathsf T},\qquad
 s_B=1-\zeta^{\mathsf T}M^{-1}\zeta.
 \tag{IG11}
\]

For each interior source S with g_S=E[SY^{\mathsf T}], the cubic response
and the exact conditional variance are

\[
 t_S=\kappa_4(S,\sigma_u,\sigma_v,\sigma_w)
       +2g_SM^{-1}d,
\]
\[
 \boxed{
 E\operatorname{Var}(S\mid\sigma_u,\sigma_v,\sigma_w)
 =E S^2-g_SM^{-1}g_S^{\mathsf T}-\frac{t_S^2}{s_B}.
 }
 \tag{IG12}
\]

The extra pair-correlation term follows from the three coincident
components of U_{O,B} in IG10. It cannot be omitted even though the
observed triple itself has distinct sites. Equality in IG12 follows from
the four-dimensional odd function space on three spins: its basis can be
chosen as the three linear spins and Z_B.

The denominator has the useful exact expression

\[
 s_B=
 \frac{(1+a+b+c)(1+a-b-c)(1-a+b-c)(1-a-b+c)}
 {1-a^2-b^2-c^2+2abc},
 \qquad 8\epsilon_{\beta_c}^3\le s_B\le1.
 \tag{IG13}
\]

For the expression, the Gram matrix of (sigma_u,sigma_v,sigma_w,W_B)
has eigenvalues equal to the four factors in the numerator. Take its
determinant and the Schur complement of M. For the lower bound, minimize
E(W_B-l dot Y)^2 and use the eight-configuration version of IG7. This
also proves nondegeneracy independently of a separation assumption.

For a separated-triple diagnostic, suppose 0<=a,b,c<=epsilon<1/2 and
max_{z in B}|E[S sigma_z]|<=R_S. A Neumann-series bound gives
||M^{-1}||_infinity<=1/(1-2epsilon), so

\[
 |t_S-\kappa_4(S,\sigma_u,\sigma_v,\sigma_w)|
 \le \frac{6R_S\epsilon^2}{1-2\epsilon}.
 \tag{IG14}
\]

In particular the nonlinear prediction gain for this three-spin
observation is at least

\[
 \left(
 |\kappa_4(S,\sigma_u,\sigma_v,\sigma_w)|
 -\frac{6R_S\epsilon^2}{1-2\epsilon}
 \right)_+^2.
\]

This is useful only when the actual four-point response exceeds its
displayed contact correction. No such macroscopic lower bound is proved
here. If the observation is enlarged to all of a cell boundary, one must
use IG10 with that larger boundary. The nonlinear excess N itself is not
claimed monotone under enlargement of the linear observation space.

## 4. The corrected original-FK precision and a joint budget

Now specialize C=C_r={1,...,r-1}^3 and O=partial C_r, its external
nearest-neighbor boundary. By the DLR property the finite observation of
O gives the same conditional law in C as the full grid F_r. Thus Q is the
bar Q of PM05, and K below is its bar K: the original FK covariance of
clusters wholly confined to C. No free-cell covariance is substituted.

Set

\[
 B=A\mathsf V^{-1}A^{\mathsf T},\qquad T_*=T-B.
\]

The original hidden-singleton argument gives K>=(1-p)^6I, where
p=1-exp(-2beta_c); hence IG8 gives T_*>=Q>=K>0. The separately annealed
PM24 inequality, using its same boundary diagonal D_r, now yields

\[
 \boxed{
 K\preceq(Q^{-1}+D_r)^{-1}
 \preceq(T_*^{-1}+D_r)^{-1}
 \preceq(T^{-1}+D_r)^{-1}.
 }
 \tag{IG15}
\]

All inverses follow their explicitly specified averages. This is an
improvement of an **upper** bound on internal-cluster covariance.

The finite correction can be displayed without a commuting-matrix
assumption. Write D=D_r and

\[
 R=(I+TD)^{-1}A,\qquad
 \mathsf V_D=\mathsf V-A^{\mathsf T}D(I+TD)^{-1}A.
\]

Then V_D>0 and

\[
 \boxed{
 (T^{-1}+D)^{-1}-(T_*^{-1}+D)^{-1}
   =R\mathsf V_D^{-1}R^{\mathsf T}.
 }
 \tag{IG16}
\]

One verification is a two-stage Schur-complement calculation on the
positive block covariance [[T,A],[A^T,V]]. First adding the quadratic
matrix penalty D to its first block leaves first covariance
(T^{-1}+D)^{-1}, cross covariance R, and second covariance V_D.
Conditioning its second block then subtracts R V_D^{-1}R^T. Reversing
these two finite block operations first gives T_* and then
(T_*^{-1}+D)^{-1}. This is a matrix identity, not an identification of the
original Ising observation with a Gaussian law. Alternatively it follows
by multiplying the two sides using the finite inverse formula.
Positivity follows also from
D(I+TD)^{-1}<T^{-1} in PSD order and
V-A^T T^{-1}A>0. The matrix D(I+TD)^{-1} is symmetric even when TD is not.

For a constant source, use PM's period-volume convention and put

\[
 t_r=r^{-3}{\bf1}^{\mathsf T}T{\bf1},\qquad
 n_r=r^{-3}{\bf1}^{\mathsf T}B{\bf1}.
\]

Retain mathfrak m_r, g_r, m_r=mathfrak m_r+g_r and the all-edge original
interface energy mathcal E_r^{piv} of PM25. IG8 gives m_r<=t_r-n_r.
Combining this with the PM scalar regression bound gives

\[
 \boxed{
 n_r+\frac{\mathfrak m_r^2}
              {\mathfrak m_r-\mathcal E_r^{\rm piv}}
 \le t_r.
 }
 \tag{IG17}
\]

Indeed E_piv<=mathfrak m_r-mathfrak m_r^2/m_r, and PM's strict
E_piv<mathfrak m_r justifies the denominator and rearrangement. This is
a joint budget: the four-point nonlinear predictor and the coin/interface
response consume different portions of the same original conditional
variance budget. Neither n_r nor IG17 has been shown to grow critically.
In particular n_r is not a lower bound on g_r.

## 5. A strict original-model nonlinear response on the spacing-two grid

This section supplies a native quantitative assertion beyond the general
regression construction. It holds for the original nearest-neighbor
state at beta=beta_c, and its proof also works in any zero-field Gibbs
state at a fixed finite beta>0 with the same local specification and
global spin-flip symmetry.

Let

\[
 H=(2\mathbb Z+1)^3,\qquad
 \Sigma_2=\mathbb Z^3\setminus H,\qquad
 \mathcal F_2=\sigma(\sigma|_{\Sigma_2}).
\]

The cells indexed by H are single sites. For a finite real source
S_a=sum_x a_x sigma_x, let P_2 S_a=E[S_a|F_2], and let Pi_2 S_a be its
orthogonal projection onto the closed linear span in L^2(mu) of the
observed spins {sigma_y:y in Sigma_2}. Define

\[
 b_\beta=\frac{\tanh(6\beta)-3\tanh(2\beta)}{32}<0,
 \qquad c_\beta=1280\epsilon_\beta^6 b_\beta^2>0.
 \tag{IG18}
\]

Then the original model satisfies

\[
 \boxed{
 \operatorname{Var}(P_2S_a)-\operatorname{Var}(\Pi_2S_a)
 =\|P_2S_a-\Pi_2S_a\|_2^2
 \ge c_{\beta_c}\sum_{x\in H}a_x^2.
 }
 \tag{IG19}
\]

The source is arbitrary real and may also have coefficients on the
observed grid. The right side retains only its unobserved centers.
Pi_2 uses the entire infinite grid linear span, including distant spins.
The theorem does not restrict that comparison to six local neighbors.

### 5.1 The exact local cubic coefficient

For x in H let N(x) be its six nearest neighbors. They all belong to
Sigma_2, and the actual DLR conditional mean is

\[
 P_2\sigma_x=f_\beta(\sigma_{N(x)}),\qquad
 f_\beta(\tau)=\tanh\!\left(\beta\sum_{i=1}^6\tau_i\right).
 \tag{IG20}
\]

This is a local magnetic response of the original model. Expand it in
the uniform Boolean Walsh basis. Permutation symmetry and oddness make
the coefficients depend only on the odd subset sizes 1,3,5. Call them
a_beta,b_beta,d_beta. At all plus spins,
f=tanh(6beta)=6a_beta+20b_beta+6d_beta. At four plus and two minus spins,
the elementary symmetric sums of orders 1,3,5 are 2,-4,2, so
tanh(2beta)=2a_beta-4b_beta+2d_beta. Subtract three times the latter
identity from the former to obtain exactly IG18's b_beta.

It is strictly negative: for z>0,
tanh(3z)=(3t+t^3)/(1+3t^2)<3t with t=tanh z>0. Use z=2beta.
There are twenty distinct cubic subsets. Uniform Walsh orthogonality
therefore gives, for every affine function ell of the six spins,

\[
 2^{-6}\sum_\tau|f_\beta(\tau)-\ell(\tau)|^2
 \ge20b_\beta^2.
 \tag{IG21}
\]

For any six-spin law pi assigning probability at least epsilon_beta^6
to every pattern, it follows that

\[
 \inf_{\ell\ {\rm affine}}
 E_\pi|f_\beta-\ell|^2\ge c_\beta.
 \tag{IG22}
\]

The coefficients used in IG21 are uniform Walsh coefficients. They are
not asserted to remain the same under a biased Ising conditional law.
The pointwise lower bound on that law transfers the squared distance,
which is the statement actually needed.

### 5.2 Conditional orthogonality for every real source

It suffices first to compare P_2S_a with a finite linear combination ell
of observed spins. Contributions of S_a already on Sigma_2 are linear
and can be absorbed into ell. Let A be the finite subset of H on which
the remaining a_x are nonzero, and put U=union_{x in A}N(x).

All sites in U have even coordinate-sum parity. There is no nearest-
neighbor edge with both endpoints in U. Conditional on **all original
spins outside U**, the DLR law on U is therefore a product of one-spin
laws. Each sign has conditional probability at least epsilon_beta.
This conditioning includes unobserved spins too; it is used only to
bound a squared error and does not change the observation P_2.

For this fixed product law, let h_x be the remainder of f_beta on N(x)
after its orthogonal projection onto the affine functions of those six
spins. It has conditional mean zero and is orthogonal to each individual
spin in N(x). IG22 gives E[h_x^2|sigma_{U^c}]>=c_beta.

Distinct centers x,y in H have |N(x) intersection N(y)|<=1. If the
intersection is empty, product independence gives E[h_x h_y|U^c]=0.
If it is a single spin v, the conditional expectation of h_x given
sigma_v is zero: a function of one binary variable is affine, and h_x
is orthogonal to both 1 and sigma_v. The same holds for h_y; conditional
product independence off v then again gives zero cross covariance.

Thus all the h_x are pairwise orthogonal in this conditional product
space, even though neighboring stars can share one observed spin.
They are also orthogonal to every affine function of the whole U.
After the outside is frozen, ell is such an affine function. Subtracting
all local affine projections leaves sum_x a_x h_x, so

\[
 E[|P_2S_a-\ell|^2\mid\sigma_{U^c}]
 \ge\sum_{x\in A}a_x^2E[h_x^2\mid\sigma_{U^c}]
 \ge c_\beta\sum_{x\in A}a_x^2.
 \tag{IG23}
\]

This is why signed coefficients cause no cancellation. Average the
original outside law. Then approximate any vector in the entire closed
grid linear span by finite linear combinations in L^2. The squared
distance lower bound survives that limit. Finally Pi_2S_a equals the
linear projection of P_2S_a, since every grid spin is F_2-measurable.
Orthogonality proves the variance identity and IG19. No critical mixing,
boundary decorrelation, or Swendsen--Wang gap is used.

### 5.3 What the local bound says at large source scale

For sources supported on H, conditioning on F_2 makes their center spins
independent, each with local mean IG20. Translation invariance gives

\[
 E\operatorname{Var}(S_a\mid\mathcal F_2)
 =q_\beta\sum_{x\in H}a_x^2,\qquad
 q_\beta=E[\operatorname{sech}^2(\beta\sum_{y\sim x}\sigma_y)]>0.
 \tag{IG24}
\]

The error of the optimal linear predictor from the whole grid is at
least (q_beta+c_beta)sum a_x^2. There is a strict local difference between
the true conditional variance and the linear boundary prediction error.
For a single spacing-two cell, taking all odd cubic and quintic boundary
observables makes this difference exactly the Gram contribution in
Section 2. Cubics alone are not claimed to exhaust its six-spin odd
space or to capture the whole lower bound c_beta.

Apply IG19 to the original Gaussian probe coefficients
a_x=Gamma_L^{-1}exp(-|x|^2/L^2). Absolute summability permits finite-source
approximation in L^2. The elementary Riemann sum on the density-1/8
sublattice H gives

\[
 \|P_2X_L-\Pi_2X_L\|_2^2
 \ge \frac{c_{\beta_c}}8\left(\frac\pi2\right)^{3/2}
       \frac{L^3}{\Gamma_L^2}(1+o(1)).
 \tag{IG25}
\]

The already established reference normalization obeys
Gamma_L^2 asymp L^3 chi_floor(L). Hence this lower bound has order
1/chi_floor(L), which tends to zero at criticality. It controls a native
microscopic nonlinear contribution, not a positive macroscopic fourth
deficit. No version of IG19 with a fixed c_beta at every increasing grid
spacing r has been proved. The spacing-two grid parameter is not the
physical observation scale L.

## 6. Attempt and source boundary

The initial aim was relative growth of PM's all-edge interface energy.
The following attempts determined the change of direction.

1. **Boundary averaging.** The diagonal PM penalty depends on the same
   boundary as the confined kernel. A phase average of K D K cannot be
   replaced by separately averaged factors. No volume mass term is
   obtained this way. This is still an obstruction, not a new estimate.
2. **Interior contact from finite energy.** For a deep hidden cluster,
   forcing a prescribed path to an observed component pays an exponential
   distance cost. The original confined row is not a free-cell row. No
   growing interface lower bound was obtained from that attempt.
3. **Random spin revelation.** The binary single-site conditional-
   covariance decrement is an outer product divided by a conditional
   spin variance. Random independent revelations give useful precision
   inequalities, but their simplest integrated bound is already obtained
   by the best linear predictor of the masked spins. They do not supply
   new physical-scale drift and are not promoted as a result here.
4. **Three-pin contact omission.** Treating the response in IG12 as just
   U_4 drops coincident four-point terms. Those terms give exactly the
   displayed pair-correlation correction. With the full boundary, the
   correct quantity is the projected remainder IG10.
5. **Nonlinear means versus geometry.** IG8 and IG19 concern the predictor
   variance N. The geometry remainder g_r lies in the residual conditional
   variance Q and remains separate. Neither the sign of U_4 nor a positive
   N can be relabeled as a lower bound on g_r.
6. **Cubic signs under a biased law.** A uniform Walsh coefficient alone
   does not certify the sign of a coefficient in the actual boundary
   orthogonal basis. IG22 transfers a full squared-distance lower bound.
   In IG23 the product law comes from conditioning on the bipartite
   complement, not from assuming independent grid spins.
7. **Microscopic to macroscopic extrapolation.** IG25 decays under the
   current normalization. Repeatedly applying the same microscopic
   decomposition does not make these contributions independent across
   physical scales or sum them into a critical gain.

The complete fresh peer
3.3.7/work/pinning-tangent.md, blob
0aebed24f4781c728dfd04c6624f2f73cac81c59, was read at the pin above. It
constructs a continuous radial pinning interpolation with a stationary
Gaussian covariance tangent and an original-coupling hard endpoint.
That is a different experiment from actual boundary-spin revelation.
Its finite tangent, volume-uniform fixed-cylinder endpoint, and remaining
growing-source limitation were checked for scope only; none is a premise
here. The companion gaussian-cluster.md was identified but not read or
adopted in this branch.

Targeted primary-source searches about critical mixing, random revelation,
and discrete boundary response did not supply a theorem used in this
manuscript. In particular the abstract of Guo--Jerrum,
[arXiv:1605.00139](https://arxiv.org/abs/1605.00139), advertises a finite
unconditioned random-cluster mixing bound; its proof and a mixed observed-
boundary version were not audited, and no such gap is used. The
Galicza--Pete sparse-reconstruction abstract
[arXiv:2406.09232](https://arxiv.org/abs/2406.09232) was revisited only to
check the experiment's scope, not to borrow a critical rate. No literature
claim of novelty or exhaustive absence of an estimate is made.

The inherited PM result uses the original finite Edwards--Sokal dictionary
and a separately annealed regression argument, fully reconstructed in
its already read review. The new proof uses the original nearest-neighbor
DLR formula, finite conditional expectation, Boolean orthogonality, and
positive finite matrix algebra. No new external critical theorem is
imported. The infinite observation closure in IG19 is handled by its
explicit L^2 approximation, not by an unproved infinite inverse matrix.

## 7. Exact calibration and handoff

The new [check_interface_gain.py](../check/check_interface_gain.py) was run
once with uv run python and passed **673 exact rational assertions**.
The [saved result](../check/interface-gain-result.json) records:

- exact three-spin conditional prediction and its contact correction;
- the full-boundary projected connected four-point identity, with mixed
  coincidences retained;
- cubic Gram positivity and the remaining odd-sector covariance on finite
  graphs with three, four and five observed spins;
- the finite noncommuting resolvent correction IG16;
- every one of the twenty local cubic Walsh coefficients at three rational
  values of tanh(beta), and a biased product-law distance lower bound;
- orthogonality and signed-source additivity for two spacing-two stars
  sharing one observed neighbor.

The code uses fractions.Fraction throughout, including all finite Ising
weights and matrix operations. The five-observed-spin example retains a
strict unrepresented odd-sector remainder, whereas cubics exhaust the
three- and four-observed-spin examples. The original PM checker was not
imported or rerun. The calibration does not approximate beta_c and is not
evidence for a critical exponent or a growing-scale bound.

The script SHA256 is
c3c52714cf21b71fc6327d4e08166214b0b0a3dcbe6a68ccc50006719064fb1e.
The analytic proof, including the full infinite grid projection and the
nonlinear prediction/interface distinction, requires the separate full
manuscript review.

The reusable results are IG8--IG10, IG15--IG17 and the strict original-
model IG19. The remaining quantitative target is an actual coarse-scale
lower bound on the projected four-point response or on the all-edge
interface energy, together with a valid link to physical-scale drift.
None of those still missing inputs is supplied by the local constant in
IG19.
