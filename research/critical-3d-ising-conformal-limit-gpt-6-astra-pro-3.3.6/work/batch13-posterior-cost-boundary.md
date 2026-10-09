# B13: the critical source boundary of the spin-covariance loop cost

Unit: Ising 3.3.6. Author: root / Lacia. Date: 2026-10-09 UTC. Complete development freeze; full nonparticipant review pending. The earlier mathematical manuscripts and the separate PS freeze remain unchanged.

The complete-posterior estimate [PS](batch13-posterior-marked-source-budget.md) preserves the exact source coefficient A, but pays the additional cost \(\Xi=\operatorname{Tr}(D_uGD_u)^2\). This note checks that cost against the actual critical Gaussian source, without choosing an observation window or assuming a two-point power law. The result is a uniform obstruction to keeping both A positive and Xi bounded. It also bounds the best lower bound certified by the particular PS24 formula. It does not rule out a finer use of PS23, a different source-sensitive determinant estimate, or the original critical theorem.

## 1. The exact original odd-variable inequality

Use a finite original free zero-field ferromagnetic Ising law and two independent replicas \(\sigma,\tau\). Let \(w\ge0\) be nonzero, and retain the original definitions

\[
X=\sum_xw_x\sigma_x,\qquad X'=\sum_xw_x\tau_x,\qquad C=EX^2>0,
\qquad q_x=\sigma_x\tau_x,
\]

\[
F_x=E(X\sigma_x),\qquad s_x=F_x^2/C,
\qquad d=E(XX'/C\mid q).
\tag{CB1}
\]

Observation copies are indexed by a finite set I; the physical labels \(x_i\) may repeat. For arbitrary \(u_i\ge0\) put

\[
a_i=u_i^2,\qquad A=\sum_i a_i s_{x_i}^2,
\qquad \Xi=\sum_{i,j}a_i a_jG(x_i,x_j)^2,
\qquad s_I=\max_{i\in I}s_{x_i}.
\tag{CB2}
\]

For the empty set every sum is zero and set \(s_I=0\). These are the original A and PS21 Xi. In particular Xi contains \(G^2\); the different quantity \(\operatorname{Tr}(D_uG^{\circ2}D_u)^2\) contains \(G^4\). No norm constraint on the overlap operator is imposed here.

**Finite-source theorem.** Every such source and copied observation profile satisfies

\[
\boxed{\quad
A\le s_I\sqrt{(Ed^2)\Xi}\le s_I\sqrt\Xi.
\quad}
\tag{CB3}
\]

To prove it, independence of the original replicas and conditional Jensen give

\[
Ed=0,\qquad Ed^2\le E(XX'/C)^2=1.
\tag{CB4}
\]

The finite linear statistic \(T=\sum_i a_iq_{x_i}\) has mean zero. Its exact second moment and covariance with d are

\[
ET^2=\sum_{i,j}a_i a_jG(x_i,x_j)^2=\Xi,
\qquad EdT=\sum_i a_i\frac{E(X\sigma_{x_i})E(X'\tau_{x_i})}{C}
=\sum_i a_i s_{x_i}.
\tag{CB5}
\]

The identity includes every repeated label; no independence of different physical q coordinates is asserted. Since \(s_{x_i}\ge0\),

\[
A\le s_I\sum_i a_i s_{x_i}
=s_I EdT
\le s_I\sqrt{Ed^2\,ET^2},
\tag{CB6}
\]

which proves CB3. This argument only uses the original two-replica covariance identity and the L2 contraction in CB4. Ferromagnetic diagram estimates and posterior comparison theorems do not enter it. If \(\Xi=0\), its diagonal terms give \(0\ge\sum_i a_i^2\), so every u is zero; no ratio is defined in that case.

The same theorem holds directly in the prescribed infinite free critical state for every fixed nonnegative summable source. That X is a bounded random variable, its original C is positive, and the two replicas, q and conditional expectation in CB1 are the actual infinite-state ones. Thus CB4–6 apply without any interchange of a posterior disintegration and a volume limit. Alternatively, the finite-window identities pass through the prescribed free-box limit, then the fixed summable source is restored by uniform convergence.

## 2. Applying the theorem to the full Gaussian source at every real scale

On the full critical cubic lattice take exactly the source of [WS](weak-observation-gaussian-source.md), with all its original weights:

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad X_R=\sum_xw_R(x)\sigma_x,
\qquad C_R=EX_R^2,
\]

\[
W_R=\sum_xw_R(x),\qquad
\lambda_R=\sum_xG(x)w_R(x),\qquad
F_R(i)=(G*w_R)(i),\qquad R\ge1\text{ real}.
\tag{CB7}
\]

The exact WS4–5 bounds, including the distinction between \(W_{R/\sqrt2}\) and \(W_R/\sqrt2\), are

\[
0\le F_R(i)\le F_R(0)=\lambda_R,
\qquad
C_R\ge\lambda_R W_{R/\sqrt2}.
\tag{CB8}
\]

Their original proofs use covariance positive definiteness for the upper bound and Gaussian convolution for the lower bound. For clarity, the latter follows from
\(F_R(i)=w_R(i)\sum_yG(y)w_R(y)\cosh(i\cdot y/R^2)\ge w_R(i)\lambda_R\), followed by summation against \(w_R(i)\). The upper bound follows by writing \(F_R(i)=\int e^{ik\cdot i}\widehat w_R(k)\gamma(dk)\), with the positive spectral measure of the actual G and the nonnegative Fourier transform of the summable sampled Gaussian. Hence

\[
s_*(R):=\sup_{i\in\mathbb Z^3}\frac{F_R(i)^2}{C_R}
=\frac{\lambda_R^2}{C_R}
\le\frac{\lambda_R}{W_{R/\sqrt2}}.
\tag{CB9}
\]

The supremum is attained at the origin. For arbitrary finite copied observations anywhere on the lattice, CB3 therefore gives the all-window estimate

\[
\boxed{\quad
A_R(u)\le\frac{\lambda_R^2}{C_R}\sqrt{\Xi_R(u)}
\le\frac{\lambda_R}{W_{R/\sqrt2}}\sqrt{\Xi_R(u)}.
\quad}
\tag{CB10}
\]

This already excludes a bounded Xi together with a positive A whenever \(\lambda_R/R^3\to0\). In the actual three-dimensional model a quantitative bound follows from the established critical infrared estimate

\[
G(x)\le\frac{C_{\rm IR}}{1+|x|},\qquad x\in\mathbb Z^3.
\tag{CB11}
\]

The norm choice only changes its constant. The precise source is Duminil-Copin–Panis, arXiv:2404.05700v2, equation (1.6), together with \(G(0)=1\). Its model is the nearest-neighbor ferromagnetic Ising model in dimension at least three and its stated range includes the critical free-state two-point function. The source credits the infrared bound combined with the Messager–Miracle-Solé inequalities. No sharp exponent or regular variation assumption is used.

For completeness, lattice shells have at most \(C(k+1)^2\) points with \(k\le|x|<k+1\). CB11 thus implies

\[
\lambda_R\le C\sum_{k\ge0}(k+1)e^{-k^2/(2R^2)}\le C'R^2,
\qquad W_{R/\sqrt2}\ge cR^3\quad(R\ge1).
\tag{CB12}
\]

The first sum is bounded by its elementary Gaussian integrals after separating k=0. The second estimate follows by retaining a cube of side comparable to R, on which the Gaussian is bounded below. All constants are independent of real R and of the observation profile. Combining CB10–12 proves

\[
\boxed{\quad
A_R(u)\le\frac{C_*}{R}\sqrt{\Xi_R(u)}.
\quad}
\tag{CB13}
\]

The source remains the full Gaussian and the denominator remains \(C_R\); enlarging, translating, fragmenting or duplicating the observation window does not change this conclusion.

## 3. Two exact consequences for the PS route

First, for a fixed \(a_0>0\), any profile with \(A_R(u)\ge a_0\) must pay

\[
\Xi_R(u)\ge a_0^2\frac{C_R^2}{\lambda_R^4}
\ge a_0^2\frac{W_{R/\sqrt2}^2}{\lambda_R^2}
\ge c_*a_0^2R^2.
\tag{CB14}
\]

In particular the bounded-Xi class in PS23 cannot contain a family with a fixed positive original A as \(R\to\infty\). This remains true if the usual condition \(\|D_uG^{\circ2}D_u\|\le1\) is imposed, because CB14 already holds without it. Replacing a proposed profile by many weak copies does not avoid CB14: both CB5 and its diagonal terms count copies exactly.

Second, PS24 provides the valid lower bound \(\delta_R\ge A_R(u)/(40000\sqrt{\Xi_R(u)})\) for every nonzero finite profile. Define only the numerical lower bound certified by that formula, not the actual deficit itself, by

\[
\mathcal L_R(u)=\frac{A_R(u)}{40000\sqrt{\Xi_R(u)}}.
\tag{CB15}
\]

Then

\[
\boxed{\quad
\sup_{u,\,I:\,0<\Xi_R(u)<\infty}\mathcal L_R(u)
\le\frac{s_*(R)}{40000}
\le\frac{C_*}{40000R}\longrightarrow0.
\quad}
\tag{CB16}
\]

The supremum allows all finite sets, physical placements and repetitions. This is an upper bound on this particular proof certificate, not an upper bound on \(\delta_R\). It does not contradict the valid PS24 inequality or prove that the critical deficit vanishes. It proves that optimizing PS24 alone cannot supply a scale-uniform positive deficit.

CB16 is not a statement about every possible optimization of the fuller PS23 bound. PS23 also contains the independent operator factor \(\rho\) and its full time dependence; regimes with \(\rho/\sqrt\Xi\to0\) are not reduced to the particular choice \(t=(20000\sqrt\Xi)^{-1}\). This note has not excluded improvements using that additional information or cancellations lost before the determinant comparison. No such improvement is claimed here either.

## 4. Countable profiles and boundary cases

At each fixed R allow countably many copies, with a fixed nonnegative profile and finite \(\Xi=\sum_{i,j}a_i a_jG_{ij}^2\). The partial statistics \(T_n=\sum_{i\le n}a_iq_{x_i}\) are Cauchy in L2: the tail variance is the corresponding tail of this convergent nonnegative double sum. They converge to T with \(ET^2=\Xi\). CB5 passes by L2 continuity, and \(\sum_i a_i s_{x_i}\) is the increasing limit of its finite sums. CB3 bounds every partial A by \(s_*(R)\sqrt\Xi\); its increasing limit is finite and obeys the same inequality. Thus CB10, CB13–14 and the ceiling CB16 hold for countable finite-cost profiles too. No almost surely convergent Gaussian noise vector in a Hilbert space is assumed.

If the source is zero the original normalization is undefined and the source is excluded from the outset. In the actual Gaussian source \(C_R>0\) follows, for example, from the nonnegative diagonal contribution. If the observation profile is zero then A and Xi are zero, and CB3 and CB13 still hold; CB15 is simply not invoked. Every real R is treated at its actual fixed source before a family is varied. There is no chosen subsequence, changed source variance, dropped Gaussian tail or changed allocation law in these statements.

## 5. What this changes, and provenance

The original odd-variable Jensen estimate was already used in WS10 to prove A at most one under the overlap norm condition. CB3 applies that same exact covariance mechanism to a different linear statistic, with coefficients \(u_i^2\), in order to compare the newly explicit spin-covariance loop cost with the source. WS4–5 and the infrared estimate are prior inputs, not new B13 claims. The new use is the all-profile cost obstruction CB13–16 for PS. It is an inexpensive exact consistency check, not a numerical search or an independent solution of a critical exponent problem.

The loop factor in the current PS proof counts observation correlations that need not remain attached to the source insertion. CB14 quantifies why paying a uniformly finite value of that factor is too restrictive for a positive critical source signal. A source-sensitive resummation that cancels those terms could escape this conclusion by changing the paid functional; this note supplies neither that cancellation nor an obstruction to every such attempt. The spatial same-domain boundary response in SD33–34 and the general cactus deficit budget remain independent open targets.

Sources and exact reading scope:

* [PS](batch13-posterior-marked-source-budget.md), PS21–24 and the complete manuscript, read in the coordinator's separate full nonparticipant review. This note does not modify PS or count that review as a review of CB.
* [WS](weak-observation-gaussian-source.md), WS1–13 and the [complete preserved independent review](../msg/weak-observation-gaussian-source-review.md), fully read. The coordinator was the prior developer of WS; reusing its already independently reviewed proof is not a new independent vote for WS.
* [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), model definition and introduction through equation (1.6), checked directly for CB11. This is a check of the exact established statement and its hypotheses, not a claim that this note newly reconstructs the infrared theorem or reads the paper's complete proof for that purpose. The separate SD contributor and reviewer record their broader use of the paper independently.

No mathematical program, symbolic calculation, graph enumeration or old test replay was used for CB. Its complete manuscript is being handed to a nonparticipant reviewer. The full original non-Gaussian conformal-limit problem remains open.
