# Original Gaussian observation reveals vanishing information about finite pins

Ising **3.3.9**, 2026-10-13 UTC. Candidate **GPI-author-v1**.
Sole mathematical author: **/root**. No prospective reviewer has been
selected or consulted. At formation this is an unreviewed candidate,
not a completed proof-chain adoption or a solution of the original goal.

This manuscript proves a finite-graph information inequality from the
single-boundary influence comparison, and applies it to the unchanged
critical Gaussian observation. It controls the full posterior law of a
finite set of physical spins, uniformly in their positions. It also passes
to the actual infinite spin/noise experiment for fixed real R. None of
these statements inserts or removes the original current likelihood weight.

## 1. A finite-graph theorem with arbitrary retained observations

Let V be a finite ferromagnetic graph with finite nonnegative couplings.
The prior is the free Ising measure with arbitrary finite real external
field h^0; write G^0(i,j) for the zero-field free correlation on this same
graph. Choose deterministic q_i>=0, let s_i=sqrt(q_i)sigma_i, and observe
the one original sample through
\[
 O_t=t s+B_t,\qquad t\ge0,
 \qquad \mathcal F_t=\sigma(O_u:0\le u\le t).
 \tag{GPI1}
\]
B is a standard Brownian vector independent of sigma. For deterministic
drift s, the endpoint O_t is sufficient for the path up to t: the bridges
O_u-(u/t)O_t are Brownian bridges independent of (sigma,O_t).
The posterior is the same graph at h^0_i+sqrt(q_i)O_{t,i}, since
sum_i s_i^2=sum_i q_i is independent of the spins.

For each physical pin a define the deterministic influence energy
\[
 d_q(a)=\sum_{i\in V}q_iG^0(i,a)^2.
 \tag{GPI2}
\]
For a finite set P={a_1,...,a_k} of distinct physical vertices, let
pi_P be its prior law, pi_{P,t} its actual posterior law, and use natural
logarithms. Then
\[
 \boxed{\quad
 I(\sigma_P;\mathcal F_t)
 =E D_{\rm KL}(\pi_{P,t}\Vert\pi_P)
 \le\frac t2\sum_{a\in P}d_q(a).
 \quad}
 \tag{GPI3}
\]
The bound is valid for every finite t, without a spectral cap or a
small-time restriction. Empty P has zero information. Repeated requested
labels refer to the same physical spin and are first identified.

### Single-pin influence with other pins already fixed

Fix any assignment of earlier pins a_1,...,a_{j-1}. At any actual output,
compare the conditional means of sigma_i with sigma_{a_j}=+1 and -1.
The Ding--Song--Sun boundary comparison, Theorem 1.1 of the primary
paper cited below, and FKG give
\[
 0\le E[\sigma_i\mid\sigma_{a_j}=+,\sigma_{<j},\mathcal F_t]
      -E[\sigma_i\mid\sigma_{a_j}=-,\sigma_{<j},\mathcal F_t]
 \le2G^0(i,a_j).
 \tag{GPI4}
\]
To check the use of that theorem, encode the already fixed pins as
infinite fields of their assigned signs. Put the changing boundary only
at a_j; its base field may be set to zero because it does not affect
either pinned conditional measure. The theorem permits the previous
infinite fields because the changing field is zero there. Its right side
has only the single plus/minus boundary at a_j, so zero-field symmetry
identifies it as 2G^0(i,a_j). If i is an earlier pin the left side is zero;
if i=a_j both sides equal two. Mixed earlier signs cause no exception.
This uses boundary influence, not covariance comparison divided by a
possibly small conditional variance.

### Entropy production for the actual finite channel

Here is the needed channel identity, included to fix its law and factor.
Condition first on the earlier pin assignment, and abbreviate the remaining
binary pin by U. Under that conditional prior put
\[
 p_u(t)=P(U=u\mid\mathcal F_t),\quad
 m^u_t=E[s\mid U=u,\mathcal F_t],\quad m_t=E[s\mid\mathcal F_t].
\]
Finite Bayes differentiation, or Ito's rule for the Gaussian mixture
likelihood, gives for the actual innovation dW_t=dO_t-m_tdt
\[
 dp_u=p_u(m^u_t-m_t)\cdot dW_t.
 \tag{GPI5}
\]
Ito applied to -sum_u p_u log p_u gives
\[
 \frac d{dt} I(U;\mathcal F_t\mid\sigma_{<j}=\tau)
 =\frac12 E\sum_{u=\pm}p_u\|m^u_t-m_t\|^2
 =\frac12 E[p_+p_-\|m^+_t-m^-_t\|^2].
 \tag{GPI6}
\]
The prior has full support, and the posterior probabilities are positive
on every finite continuous output path. One may stop before any posterior
probability is smaller than epsilon and then let epsilon decrease. The
entropy is bounded by log 2; its martingale coefficient is bounded since
p log p is bounded and every mean vector is bounded by the finite spin
norm. The nonnegative drift is bounded as below. These facts justify
expectations and the limiting identity without unproved information
regularity assumptions.

By GPI4 the squared norm in GPI6 is at most 4d_q(a_j); since p_+p_-<=1/4,
the derivative is at most d_q(a_j)/2. Integrating from zero, averaging
the actual earlier-pin distribution, and applying the elementary chain
rule for finite-alphabet information proves GPI3. Previous observations
are not resampled between the conditional experiments; the chain rule
uses the conditional laws of the same joint experiment.

## 2. The entire posterior law and bounded local observables

Use total variation TV(nu,mu)=sup_A|nu(A)-mu(A)|. The elementary
Pinsker bound KL(nu||mu)>=2TV(nu,mu)^2 yields
\[
 E\operatorname{TV}(\pi_{P,t},\pi_P)^2
 \le\frac t4\sum_{a\in P}d_q(a),\qquad
 E\operatorname{TV}(\pi_{P,t},\pi_P)
 \le\frac12\sqrt{t\sum_{a\in P}d_q(a)}.
 \tag{GPI7}
\]
For completeness, lump the finite alphabet into an event attaining TV
and its complement. The log-sum inequality reduces KL to the binary
relative entropy; its second derivative in the first probability is
1/[p(1-p)]>=4, with zero value and first derivative at p=q.
Integration proves the stated factor two, including endpoint limits.

Thus every f of these pins with |f|<=1 satisfies
\[
 E|E[f\mid\mathcal F_t]-Ef|^2
 \le t\sum_{a\in P}d_q(a).
 \tag{GPI8}
\]
This is uniform over bounded functions, including all mixed spin moments
on P, rather than a comparison of only posterior means.

There is also a finite-graph path consequence. Since the probability
vector pi_{P,t} is a martingale, its convex nonnegative functional
D_KL(pi_{P,t}||pi_P) is a submartingale. The nonnegative submartingale
maximal inequality and Pinsker imply
\[
 P\{\sup_{0\le u\le T}\operatorname{TV}(\pi_{P,u},\pi_P)\ge r\}
 \le\min\{1,\ T\sum_{a\in P}d_q(a)/(4r^2)\},\qquad r>0.
 \tag{GPI9}
\]
No supremum over all possible pin sets is taken. Constants independent
of the selected set do not license an uncharged union over such sets.

## 3. The unchanged critical Gaussian rate

Now use the specified infinite critical zero-field free nearest-neighbor
state on Z^3, with covariance G. For every real R>=1 keep
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 q_x=w_R(x)/\lambda_R,\quad
 B_R=\sum_xw_R(x)G(x)^2,\quad\delta_R=B_R/\lambda_R.
 \tag{GPI10}
\]
These are full infinite Gaussian sums and the same lambda_R in every
finite free approximation. The already closed SFA input supplies
G(x)<=C/(1+|x|_infty), positive definiteness, and lambda_R->infinity.
No exponent or pure-power asymptotic is assumed.

The product of two independent copies of the spin state has covariance
G^2, so G^2 has a finite positive spectral measure. The full lattice
Gaussian has nonnegative Fourier transform. Its convolution with G^2
is maximized at zero by cos(k dot a)<=1. Consequently, for every a,
\[
 \sum_xw_R(x)G(x-a)^2\le B_R.
 \tag{GPI11}
\]
All interchanges are justified by the summable Gaussian and bounded G.
Split B_R at integer L>=1. The infrared bound gives CL for the inner
sum of G^2, while G^2<=CG/L outside gives C lambda_R/L there. Taking
L=ceil(sqrt(lambda_R)) and absorbing bounded radii proves
\[
 \delta_R\le C\lambda_R^{-1/2}\longrightarrow0,
 \qquad 0<\delta_R\le1.
 \tag{GPI12}
\]
These deterministic estimates are credited to the existing Gaussian and
infrared mechanism; they are not claimed as new standalone inequalities.
Finite free/edge comparison G^V(i,a)<=G(i-a) gives d_q^V(a)<=delta_R,
uniformly over finite V and arbitrary moving pin locations. Therefore
\[
 I(\sigma_P;\mathcal F_t)\le\tfrac12kt\delta_R,
 \qquad E\operatorname{TV}(\pi_{P,t},\pi_P)^2\le\tfrac14kt\delta_R.
 \tag{GPI13}
\]
For finite approximations every observation coordinate in V is retained
with its original strictly positive q. The allowance q_i=0 in the
abstract theorem is used below only to justify finite-coordinate limits.

## 4. Actual infinite spin/noise experiment at each fixed R

Sample sigma from the prescribed infinite critical free state and an
independent countable family of Brownian motions. Define O_{t,x}=t sqrt(q_x)
sigma_x+B_{t,x} at every lattice site. This product construction exists
directly; it is not an assumed infinite current or Gram measure.
Fix finite pins P and a finite set of observed coordinates W. Finite
free boxes containing P union W converge on this finite spin marginal.
After attaching the same finite Gaussian channel, the joint laws of
(sigma_P,O_{t,W}) converge in total variation: they are finite mixtures
with fixed Gaussian component laws and converging mixing probabilities.

For this passage conditional entropy converges directly. At t>0,
write p_n(y) for the output mixture density and r_n(a|y) for its
finite pin posterior. Mixing coefficients converge, hence both functions
converge pointwise; the limiting output density is strictly positive.
The integrand p_n(y) H(r_n(.|y)) is bounded by k log 2 times the sum of
the finitely many fixed Gaussian component densities. This dominating
function is integrable. Dominated convergence proves conditional-entropy
convergence; ordinary finite-alphabet entropy treats the prior entropy.
At t=0 the information is zero. Thus GPI13 passes first to the infinite
prior observed only on W, without continuity assumptions on an infinite
output alphabet.

Increase W through the lattice. The finite-alphabet posterior vectors
converge by bounded martingale convergence to the posterior given all
O_{t,x}; their entropy is bounded by k log 2. Taking expectations proves
GPI13 for the actual full infinite output. Countably many Brownian
bridges are independent of the endpoint and spin sample, so this is also
the information for the full observation history through t.

This proves a fixed-t full-output result in the genuine infinite
spin/noise experiment. No infinite-current law, infinite Pi_0, limit
of weighted Gram densities, or interchange of t with R is asserted.
The finite-graph maximal statement GPI9 is not needed for this passage.

In particular finite pin sets P_R may move and grow with R, and t_R may
vary, provided |P_R|t_R delta_R->0. Their actual posterior law then tends
to their original prior in mean total variation. The reference prior
itself may depend on R; this statement does not construct a limiting
spin field or its pure-power normalization.

## 5. Static original-record selection and a fourth-cumulant corollary

In a finite free zero-field critical-lattice model one may first draw the
original root/current/endpoint record independently of the actual
spin/noise sample, with the unchanged initial once-g law and complete T_0.
Explicitly, with full source w_R, F=G^Vw_R, f_k=sqrt(q_k)F_k and the
original endpoint-mixture sourced-plus-vacuum root-component law Q_k,
put A=sqrt(q)G^Vsqrt(q), B_C=A minus the zero-extended covariance of s on C^c,
g(C,D)=<B_C,B_D>_HS, T_0=4 sum_k f_k^2||E_{Q_k}B_C||_HS^2, and
dPi_0=(4f_k^2/T_0)g(C,D)dQ_k(C)dQ_k(D). This is the old RP initial
probability law, with one g and the complete T_0>0. There is no positive
semidefinite assertion about an individual deletion matrix B_C.
Let P(record) be any measurable
selection of physical pins, deduplicated, with cardinality at most k.
Conditional application of GPI13 and averaging preserve exactly
\[
 E_{\Pi_0}E D_{KL}(\pi_{P,t}\Vert\pi_P)\le\tfrac12kt\delta_R,
 \qquad E_{\Pi_0}E\operatorname{TV}(\pi_{P,t},\pi_P)^2
 \le\tfrac14kt\delta_R.
 \tag{GPI14}
\]
The original record law has not changed. No observation-dependent
selection or likelihood insertion R_C^2R_D^2 is allowed by this argument.

For four labeled spins, possibly repeated, let k<=4 be their number of
distinct physical pins. Every moment difference is at most 2TV. In
the partition formula for the fourth cumulant the weighted number of
moment factors is 1+14+36+24=75: there are respectively 1,7,6,1
partitions with 1,2,3,4 blocks and coefficient magnitude (blocks-1)!.
Telescoping each product of moments, all bounded by one, gives
\[
 |\kappa_{4,t}-\kappa_{4,0}|\le150\operatorname{TV}(\pi_{P,t},\pi_P),
 \qquad E|\kappa_{4,t}-\kappa_{4,0}|^2\le5625kt\delta_R.
 \tag{GPI15}
\]
This holds for the finite experiment and the just constructed infinite
experiment, and under the independent static-record average where that
finite record is defined. It is an absolute local cumulant estimate.
No sum against the macroscopic source, inverse two-point function or
normalization by a vanishing initial fourth cumulant is bounded here.

## 6. Sources, overlap and exact remaining gap

The sole external comparison used is Ding, Song and Sun, *A New Correlation
Inequality for Ising Models with External Fields*, arXiv:2107.09243v3,
Theorem1.1. Root directly read the official HTML model/boundary setup and
the theorem at lines48–66, plus caveats69–81 (turn306view0). The full
inductive proof is not claimed read. The proof above supplies the channel
entropy identity and its finite/infinite passages explicitly.
Primary URL: https://arxiv.org/html/2107.09243v3.

Own closed SFA provides the original Gaussian/infrared setup; root's
fresh source reading and historical closed-chain status are distinguished
in the accompanying freeze. The frozen GTR-author-v1 main/free/guard were
read while its independent review was pending. GTR motivated comparing
absolute local effects, but no GTR claim is used as an adopted theorem:
GPI11–12 are proved here from the old inputs. This root information
argument was formed independently after those reads, with no formulas
or repair suggestions exchanged with a prospective reviewer.

Bounded own published-file searches for information/TV and direct reads
of the old marked-influence checkpoint and trace-amplitude excerpt found
different quantities: actual weighted deletion costs and frozen magnetic
tilts. They do not establish this pin/output information statement.
This is a bounded scope comparison, not a global novelty search or a
claim of priority for channel identities or Pinsker's inequality.

GPI does not pay the original likelihood-weighted L, M1, covariance-change
cost or the four signed endpoint tensor terms. Small absolute posterior
variation need not be small relative to correlations of distant pins,
and cardinality times delta_R need not vanish for macroscopic regions.
The original positive fourth amplitude, fixed pure-power all-real-mesh
field limit, all Schwartz mixed moments and full OS/Mobius conjunction
remain OPEN. No mathematical program, numerical experiment, enumeration
tool, CAS, received helper, peer edit or shared-file edit was used.
