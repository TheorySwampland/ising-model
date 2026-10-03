# Linear information on a source cluster and the susceptibility screening identity

Research date: 2026-10-03. Baseline: `e6f928606433b02049b3e206b21fd8870a512697`. This isolates the finite boundary response behind the preceding capacity discussion. The actual source-current cluster carries a nonvanishing amount of linear information about the source whenever its source/bubble ratio stays positive. Free deletion does not subtract that information alone: a positive boundary-field suppression term must be subtracted. The latter is quantitatively necessary on a vanishing-defect branch, and is not bounded away from saturation here.

## 1. Deletion, conditioning, and three different variances

Let H be a finite free zero-field ferromagnetic Ising graph with finite K_e>=0. Fix nonzero w>=0, M=sum_i w_i sigma_i, V=E M^2, F_i=E M sigma_i and G_ij=E sigma_i sigma_j. For a deterministic deleted set S, let R be its complement. The free Ising model on the induced R keeps the surviving w values. Put

\[
 V^S=\operatorname{Var}_{R,0}M_R,\qquad L(S)=V-V^S.
 \tag{1}
\]

Every boundary experiment below samples a FRESH spin configuration from the original H law after choosing S. It does not condition the spin replicas which were used to generate a current component.

For a boundary pattern xi on S, the conditional spin law on R is exactly the Ising model with its original internal couplings and fields

\[
 h_j(\xi)=\sum_{i\in S}K_{ij}\xi_i\quad(j\in R).
 \tag{2}
\]

Edges internal to S only affect the probability of xi. Define

\[
 P(S)=\operatorname{Var}_H E_H[M\mid\sigma_S],\qquad
 T(S)=V^S-E_H\operatorname{Var}_H(M\mid\sigma_S).
 \tag{3}
\]

Thus T is the averaged suppression of the remaining source variance by its ACTUAL boundary fields, relative to zero field on the deleted graph. The averaging weights are the original H boundary marginal, not a uniform or independent boundary law.

Ding--Song--Sun, Corollary 1.3, equation (1.4), applies on R to arbitrary mixed-sign fields (2):

\[
 0\le\operatorname{Cov}_{R,h(\xi)}(\sigma_i,\sigma_j)\le G^S_{ij}.
 \tag{4}
\]

The lower bound is finite FKG. Contracting (4) with nonnegative w_i w_j gives T(S)>=0. GKS domain monotonicity separately gives L(S)>=0. Total variance gives the exact identity

\[
 \boxed{L(S)=P(S)-T(S),\qquad0\le T(S)\le P(S)\le V.}
 \tag{5}
\]

No monotonicity along a mixed-field ray is used: DSS explicitly warns that such a stronger assertion can fail. No Loewner version of (4) is assumed. Both distinctions are important for signed sources.

Let G_SS be the covariance of the boundary spins in the ORIGINAL law. Finite couplings give full support on every spin pattern, so this matrix is strictly positive definite when S is nonempty. Set

\[
 Q(S)=F_S^{\mathsf T}G_{SS}^{-1}F_S,\qquad Q(\varnothing)=0.
 \tag{6}
\]

This is exactly the variance of the optimal linear predictor of M from sigma_S. Orthogonal projection in L2(mu_H) gives

\[
 N(S):=P(S)-Q(S)\ge0,\qquad
 \boxed{L(S)=Q(S)+N(S)-T(S).}
 \tag{7}
\]

Q is a source-dependent energy quotient, not an assertion that Ising conditioning is Gaussian. Indeed

\[
 Q(S)=\sup_{z\ne0,\ \operatorname{supp}z\subset S}
              {(z\cdot F)^2\over z^{\mathsf T}Gz}.
 \tag{8}
\]

The optimizing z may have either sign. The lower bound below only needs an explicit nonnegative trial vector, so it invokes no positivity property of G_SS^{-1}. If T is omitted, a Gaussian Schur-complement calculation can give the wrong deletion response even when N=0.

## 2. A source-cluster carries order-one linear information at the source/bubble scale

Let Q_w be the existing marked source-current law: choose ordered endpoints x,y with probability w_x w_y G_xy/V, then sample independent currents with sources xy and empty, retaining the component C of the marked endpoint. Repeated endpoints retain their mark although their parity sources cancel. For any observation set D, put

\[
 C_D=(G_{ij}^2)_{i,j\in D},\quad B=\|C_D\|_{op},\quad
 r_i=F_i^2,\quad A=\sum_{i\in D}F_i^4,\quad R_*=A/(BV^2).
 \tag{9}
\]

Here C_D is a matrix and C is a random vertex set. No continuum hypotheses enter this section. We assume A>0; when A=0 the visible-boundary lower bound is zero.

The primary two-visit theorem is Aizenman--Duminil-Copin, Proposition A.3, (A.10)--(A.13). Its source-smeared form, with the subtraction audited in `source-cluster-collision.md`, is

\[
 Q_w(i\in C)=F_i^2/V,
\]
\[
 Q_w(i,j\in C)\le
 [2G_{ij}F_iF_j-G_{ij}^2\max(F_i^2,F_j^2)]/V.
 \tag{10}
\]

The weaker bound without the subtraction already suffices for the main constant. Define

\[
 D_r=r^{\mathsf T}C_Dr,\qquad
 J_r=\sum_{i,j\in D}F_iF_jG_{ij}^3\max(F_i^2,F_j^2),\qquad
 H_r=2D_r-J_r.
\]

**Theorem 1.** Under the original finite source-current law,

\[
 \boxed{{E_{Q_w}Q(C\cap D)\over V}\ge
 k_*:={A^2\over V^2H_r}
 \ge {A\over V^2(2B-1)}
 \ge {R_*\over2}.}
 \tag{11}
\]

In particular k_* is well defined and lies in (0,1]. These are variances of linear predictions from ORIGINAL SPINS on C, not overlap-channel information and not current-intersection probabilities.

**Proof.** On T=C intersection D use z_i=F_i 1_T(i) in (8). Write

\[
 a(C)=\sum_{i\in T}F_i^2,\qquad
 b(C)=\sum_{i,j\in T}F_iG_{ij}F_j.
\]

Then Q(T)>=a(C)^2/b(C), with value zero if a=0. Positivity of G and its diagonal gives b>=a>=0. From (10),

\[
 E a=A/V,\qquad E b\le H_r/V\le2D_r/V.
\]

Cauchy--Schwarz in the form (E a)^2<=(E a^2/b)(E b) proves the first inequality of (11). Since E b>=E a>0, H_r is positive. The diagonal of J_r is A, and D_r<=BA, whence H_r<=(2B-1)A. Also B>=1. This proves the remaining bounds. Finally Q(T)<=V proves k_*<=1. QED.

This controls the random energy quotient directly; it does not insert an unbounded random occupation density into an L2 operator limit. Hidden vertices and source support outside D remain in G, F and Q_w.

A weighted family follows without using the sharper subtraction. For z_i^0>=0 supported where F_i>0, choose trial coefficients z_i^0/F_i on C intersection D. Then

\[
 {E Q(C\cap D)\over V}\ge
 {(z^0\cdot r)^2\over2V^2(z^0)^{\mathsf T}C_Dz^0}.
 \tag{12}
\]

Coordinates with F_i=0 have zero r and can be omitted. Optimizing over the positive cone is legitimate; replacing this constrained optimization by an unrestricted inverse-matrix formula requires another justification.

## 3. A quantitative screening requirement on a small-defect branch

The retained source-current deletion identity is

\[
 E_{Q_w}L(C)=V\delta,\qquad
 \delta={3V^2-E M^4\over2V^2}.
 \tag{13}
\]

It follows from the first equality of (A.7) in the same primary current source, smeared over both endpoint pairs. This is the physical two-sourced-current defect identity, not its larger augmented-cluster intersection comparator.

Since Q(C intersection D)<=P(C), equations (5), (11) and (13) give

\[
 \boxed{{E_{Q_w}T(C)\over V}\ge k_*-\delta\ge R_*/2-\delta.}
 \tag{14}
\]

There is also a probability statement. For 0<t<1 and epsilon>0,

\[
 \boxed{Q_w\{Q(C\cap D)\ge tV,\ L(C)\le\varepsilon V\}
 \ge {k_*-t\over1-t}-{\delta\over\varepsilon}.}
 \tag{15}
\]

Use the bound 0<=Q/V<=1 to prove the first probability lower bound from its mean, and Markov on L/V for the second. On this event T(C)>= (t-epsilon)V. Negative right sides are read as vacuous bounds, not negative probabilities.

On the previously CONDITIONAL Coulomb selector, the fixed smooth ball source has R_* tending to a value greater than one half. If Gaussian fourth moments are also assumed, so delta tends to zero, (14) forces liminf E T/V>1/4. Taking t=1/8 and epsilon_N=sqrt(delta_N)+1/N in (15) gives a probability lower limit greater than 1/7 for order-one linear boundary information accompanied by vanishing actual deletion loss. On that event the boundary magnetic fields suppress almost at least V/8 of the free deleted-graph variance. The candidate-branch assumptions have not been proved or removed.

A useful exact reformulation keeps the correct weighting. Let pbar=E_Qw P(C)>0, and define dQhat=P(C)dQ_w/pbar. Set alpha(C)=L(C)/P(C) when P>0 and zero otherwise. Then

\[
 0\le\alpha\le1,\qquad
 \boxed{E_{\widehat Q}\alpha={V\delta\over pbar}\le{\delta\over k_*}.}
 \tag{16}
\]

A uniform lower bound alpha_0>0 on this P-weighted mean would therefore imply delta>=alpha_0 k_* and D_4/V^2>=alpha_0 R_*. Equivalently one could prove E_Q T<=(1-alpha_0)E_Q P. Neither estimate is proved here for critical source clusters. Equations (14)--(16) identify the actual boundary response that must be controlled, rather than assuming that positive Newtonian capacity equals free-deletion loss.

Finite outer free graphs are used throughout. Candidate infinite-state applications are read along an outer-box diagonal approximating each finite source/observation scale, as in the preceding current notes. No law of an infinite marked component, random-domain inverse convergence, or continuum trace pairing is assumed.

## 4. Exact guards

On one edge with t=tanh K, choose w=(epsilon,1), S={0}. Direct conditioning gives

\[
 V=1+2\varepsilon t+\varepsilon^2,\quad V^S=1,\quad
 Q(S)=P(S)=(\varepsilon+t)^2,\quad
 T(S)=t^2,\quad L(S)=\varepsilon^2+2\varepsilon t.
 \tag{17}
\]

For fixed 0<t<1 and epsilon tending to zero through positive values, L/P tends to zero. Thus no source-independent positive fraction of boundary prediction can bound deterministic deletion loss from below. At epsilon=0 deletion changes no surviving source law. This is NOT a counterexample under the source-current law Q_w: that law need not assign the same S, and a single-site source is always inside its own marked component.

Nonlinear information also cannot be omitted. In a three-leaf star at t=1/2, M is the center spin and S consists of the leaves. Deleting the leaves leaves the center fair, hence L=0, but the conditional predictor contains a cubic term. Exactly P-Q=1/56>0.

Finally, (4) is not Loewner domination. On the path 0-1-2-3 with all t=1/2, condition sigma_0=+1 and sigma_3=-1. On survivors 1,2 the covariance suppression relative to the free deleted edge has nonnegative entries, but its quadratic form on (1,-1) is -5/49. The proof of T>=0 therefore retains nonnegative source weights; it does not use (4) on arbitrary signed probes.

## 5. Evidence and scope

The standalone checker reconstructs every boundary Gibbs law separately from the original marginal grouping, recomputes the induced free graph for each deletion, and calculates linear projections by exact positive-pivot elimination. A separate current support/parity sum obtains Q_w without truncating edge multiplicities. It checks the source-law quotient lower bound, the exact prediction/suppression/deletion balance, probability and reweighting formulas, and the three guards.

All-size statements use the complete proofs and the two explicitly identified primary inequalities. Exact finite checks are regression evidence; no independent-agent, proof-assistant, or literature-wide novelty certification is claimed. The missing step is a positive averaged absorption fraction in (16), or another genuine boundary-loss estimate. This batch does not establish critical non-Gaussianity, pure-power normalization, uniqueness or special conformal covariance.
