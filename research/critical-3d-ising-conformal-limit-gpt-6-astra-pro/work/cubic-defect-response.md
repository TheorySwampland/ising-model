# Positive cubic contrast response and a source-inserted tensor bound

Research date: 2026-10-03. Read baseline: `7dd0e3f6b47707ce8861f58c1bccecd9240bf347`. The preceding contrast theorem controls its first two origin coefficients, but not a volume-uniform remainder. This note proves that the third coefficient is nonnegative and bounded at the original bubble/source scale, for both binary and Gaussian observations. It also bounds the odd source-inserted third tensor at every finite graph. These are finite-order results; they do not justify summing the divergent all-order cumulant majorant or substituting a fixed-volume remainder into a growing-volume limit.

## 1. Notation and finite-spin input

Take a finite free zero-field ferromagnetic Ising model, matched replicas sigma,tau, a nonnegative source M=sum w_x sigma_x, and any nonempty observed set D. The source may extend outside D. Write

\[
 X_i=\sigma_i\tau_i,\quad O=MM',\quad E=M^2-V,\quad V=\mathbb E M^2,
\]

\[
 F_i=\mathbb E[M\sigma_i],\quad r_i=F_i^2,\quad
 C_{ij}=G_{ij}^2,\quad B=\|C\|,\quad A=\sum_{i\in D}r_i^2,
 \quad C_0=C-I.
 \tag{1}
\]

The subscript on C_0 means removal of its diagonal, not a different Gibbs state. C is PSD and entrywise nonnegative. C_0 is entrywise nonnegative but need not be PSD. Define the symmetric matrix

\[
 d_{ij}=\operatorname{Cov}(M^2,X_iX_j)
       =G_{ij}\operatorname{Cov}(M^2,\sigma_i\sigma_j),\quad d_{ii}=0.
 \tag{2}
\]

Finite GKS and the four-spin Wick bound give

\[
 0\le d_{ij}\le2G_{ij}F_iF_j,\qquad
 \|d\|_F^2\le4r^{\mathsf T}Cr\le4BA.
 \tag{3}
\]

They also give, for every ordered triple, including repetitions,

\[
 \max(F_iG_{jk},F_jG_{ik},F_kG_{ij})
 \le T_{ijk}:=\mathbb E[M\sigma_i\sigma_j\sigma_k]
 \le F_iG_{jk}+F_jG_{ik}+F_kG_{ij}.
 \tag{4}
\]

Indeed expand M with nonnegative weights and apply GKS to each pairing and the upper Wick inequality to each four-spin moment. Repeated labels are treated as indexed factors with sigma_i^2=1, not discarded from a tensor norm. These are the usual finite-spin inequalities, not an unverified monotonicity theorem for higher Ursell functions. The finite Wick input is stated in Aizenman--Duminil-Copin, arXiv:1912.07973v4, equation (6.44); its four-dimensional limiting theorem is not used.

## 2. A genuinely source-inserted tensor

Since E O=0 and the overlap law is even, the mixed tensor

\[
 \Gamma_{ijk}=\kappa(O,X_i,X_j,X_k)
 =T_{ijk}^2-r_i C_{jk}-r_j C_{ik}-r_k C_{ij}
 \tag{5}
\]

has ONE odd source insertion and three overlap insertions. It is not the pure fourth-overlap tensor from the earlier cycle theorem, or the five-slot even-source tensor kappa(M^2-V,X_i,X_j,X_k,X_l).

**Tensor theorem.**

\[
 \boxed{\|\Gamma\|_F^2\le36r^{\mathsf T}C^2r\le36B^2A.}
 \tag{6}
\]

The norm sums over every ordered triple. To prove it, put a=F_iG_jk, b=F_jG_ik, c=F_kG_ij. Equation (4) gives max(a,b,c)<=T<=a+b+c. Hence

\[
 |T^2-a^2-b^2-c^2|\le2(ab+ac+bc).
\]

For the negative sign, take a to be the largest: a^2+b^2+c^2-T^2<=b^2+c^2<=ab+ac. For the positive sign use the upper bound on T. Squaring and summing gives at most 12 times the sum of the three squared products. Each such sum equals

\[
 \sum_{i,j,k}F_i^2F_j^2G_{ik}^2G_{jk}^2=r^{\mathsf T}C^2r.
\]

This proves (6), including coincident labels and arbitrary hidden source vertices. The constant 36 is not claimed optimal.

A nonperturbative finite-degree consequence is available. For Y_s=sqrt(s)X+Z, let I_o,<=3(s) be the optimal simultaneous projection information of O onto ALL centered polynomials of degree at most three. The finite polynomial source identity and conditional Gaussian Gram inequality give

\[
 \boxed{I_{o,\le3}(s)\le sA+\frac{s^3}{6}\|\Gamma\|_F^2
                    \le sA+6s^3B^2A,\quad s\ge0.}
 \tag{7}
\]

For completeness, for an odd polynomial P of degree at most three the source covariance equals sqrt(s) r dot E grad P plus s^(3/2) Gamma:E D^3P/6. Conditioning on X and expanding in independent Gaussian Hermite polynomials gives Var P>=|E grad P|^2+||E D^3P||^2/6. Cauchy--Schwarz and the variational formula for simultaneous projection prove (7). Even polynomials are orthogonal to the odd posterior. This is not an upper bound on complete odd information; higher-degree posterior components are not removed by assertion.

## 3. Binary contrast: a positive sum for the cubic coefficient

Let Delta_bin(q)=Var E[O|U_q]-Var E[E|U_q], where every binary coordinate has squared reliability q. At every fixed finite model,

\[
 \boxed{\Delta_{\rm bin}(q)=qA-q^2 S_b+q^3 T_b+O_{\mathcal G,w,D}(q^4),}
 \tag{8}
\]

with exact coefficients

\[
 S_b=r^{\mathsf T}C_0r+\tfrac12\|d\|_F^2,
\]

\[
 \boxed{T_b=\sum_{i<j<k}\Gamma_{ijk}^2+\|C_0r\|_2^2
                      +\operatorname{tr}(d^2C_0).}
 \tag{9}
\]

In particular,

\[
 \boxed{0\le S_b\le3BA,\qquad0\le T_b\le11B^2A.}
 \tag{10}
\]

The trace in (9) is nonnegative because d and C_0 have nonnegative entries, NOT because C_0 is PSD. It can be written as twice the sum over triangles of d_ij d_ik C_jk and its two other placements. Its upper bound is tr(d^2 C)<=B||d||_F^2<=4B^2A. Also C_0r<=Cr coordinatewise, so ||C_0r||^2<=B^2A. The distinct-triple sum is at most ||Gamma||_F^2/6<=6B^2A. These prove (10).

Here is an independent derivation of (9) retaining the entire output density. Relative to uniform output signs, write its density and centered target-mass densities as

\[
 P_q=1+qP_2+q^2P_4+\cdots,\quad
 N_o=\sqrt q O_1+q^{3/2}O_3+\cdots,\quad
 N_e=qE_2+q^2E_4+\cdots,
\]

where

\[
 P_2=\sum_{i<j}C_{ij}u_i u_j,\quad O_1=\sum_i r_i u_i,
 \quad O_3=\sum_{i<j<k}T_{ijk}^2u_i u_j u_k,
 \quad E_2=\sum_{i<j}d_{ij}u_i u_j.
\]

These are square-free Walsh polynomials; P_4 and the other unnamed terms have their displayed distinct-coordinate degrees. The information contrast is E_unif[(N_o^2-N_e^2)/P_q]. At order q^3, Walsh orthogonality eliminates O_1 O_5, O_1^2 P_4 and E_2 E_4. The remaining coefficient is

\[
 \mathbb E_{\rm unif}(O_3-O_1P_2)^2+
 \mathbb E_{\rm unif}E_2^2P_2.
\]

The degree-one part of O_1P_2 has vector C_0r; its degree-three part has coefficients r_iC_jk+r_jC_ik+r_kC_ij. Parseval produces the first two terms of (9), and counting the three edges of a triangle gives its trace term. No inverse-density bound uniform in volume was invoked.

## 4. Gaussian contrast and the role of repeated indices

For independent Gaussian coordinates of strength s,

\[
 \boxed{\Delta_{\rm G}(s)=sA-s^2S_g+s^3T_g+O_{\mathcal G,w,D}(s^4),}
 \tag{11}
\]

where

\[
 S_g=r^{\mathsf T}Cr+\tfrac12\|d\|_F^2=S_b+A,
\]

\[
 \boxed{T_g=r^{\mathsf T}C^2r+\operatorname{tr}(d^2C)
                              +\tfrac16\|\Gamma\|_F^2,}
 \tag{12}
\]

and

\[
 \boxed{0\le S_g\le3BA,\qquad0\le T_g\le11B^2A.}
 \tag{13}
\]

The trace is nonnegative by C PSD, and the bound follows exactly as above. Repeated indices enter (12). For example, Gamma_iij=-2r_i C_ij for i!=j and Gamma_iii=-2r_i. A single observed fair sign has T_b=0 but T_g=5A/3, which is a useful normalization check.

For the expansion, linear regression of O onto Y is exactly s r^T(I+sC)^(-1)r. Its first nonlinear posterior component is of order s^(3/2), with pure third-Hermite coefficient Gamma/6. Thus the odd information through cubic order is sA-s^2 r^TCr+s^3[r^TC^2r+||Gamma||^2/6]. Alternatively this follows by dividing the Gaussian density and odd target-mass Hermite series directly.

For the even target, its mass density begins s d:He_2/2+s^2 d^(4):He_4/24; its zero-order coefficient vanishes. Its squared-mass numerator divided by the density gives s^2||d||^2/2-s^3 tr(d^2C) through cubic order. The cross second/fourth Hermite term integrates to zero; the third centered-quadratic Gaussian moment gives the displayed trace. Subtracting proves (11)--(12). The checker independently performs multivariate polynomial division and Gaussian monomial integration, rather than using these trace formulas to generate the answer.

All expansions in this note are fixed-volume statements. Finite input support supplies integrable Gaussian derivative envelopes of every fixed order. For sign inputs the relative Gaussian density is at least exp(-s|D|/2), permitting division at fixed |D|; no uniform lower bound of this kind is being claimed as |D| grows. In the binary channel the finite output sum is analytic in squared reliabilities near zero, after invariance under each reliability-sign/output-sign change. These observations justify the stated expansions but do not estimate the fourth-order constants uniformly.

## 5. What is now controlled at critical normalization

These finite-moment bounds pass to finite observation marginals and finitely supported sources of the prescribed infinite critical free state. Put R_N=A_N/(B_N V_N^2), using an uppercase R here to avoid confusing it with the vector r. Normalize either contrast by V_N^2 and its strength by B_N. At the origin both normalized curves obey

\[
 F_N'(0)=R_N,\qquad -6R_N\le F_N''(0)\le0,
 \qquad\boxed{0\le F_N'''(0)\le66R_N.}
 \tag{14}
\]

The Gaussian and binary second and third coefficients generally differ; (14) gives bounds for each, not equality. No exponent or B_N comparable to N is assumed. As before 0<=R_N<=1 follows from the covariance of O and X.

Equation (14) still does NOT give positive area on a fixed normalized strength interval. As a purely logical guard, the entire functions

\[
 h_\delta(\alpha)=\delta\int_0^{\alpha/\delta}e^{-t^4}\,dt
\]

are nondecreasing for alpha>=0, satisfy h_delta'(0)=1 and h_delta''(0)=h_delta'''(0)=0, but are at most 2delta there. Their area on every fixed positive interval tends to zero. They are not Ising curves. They show why even the new third-jet control cannot replace an interval remainder estimate.

The attractive candidate Delta(q)>=qA-q^2S_b was probed during this batch, but no proof is supplied. Nonnegative T_b is not a proof of that finite-strength inequality. Nor is general diminishing returns available: the [source-resolved note](source-resolved-contrast.md) gives a homogeneous five-vertex induced-lattice counterexample. A new input controlling higher response or the complete posterior is needed. The difficult even tensor kappa(M^2-V,X,X,X,X) is not bounded by (6).

## 6. Verification

The standalone [checker](../checks/check_source_resolved_response.py) uses original spin enumeration, a separate original-replica calculation, formal division of binary output masses, and a separately implemented Gaussian-Hermite polynomial expansion. It checks (6), (8)--(13), all repeated-index cases on its graphs, hidden source vertices, disconnected components and zero couplings. The exact [report](../output/source-resolved-response-checks.json) gives counts and the script hash.

The bounds for all sizes rest on (3)--(6), the nonnegative decomposition (9), and the fixed-order projection proof, not on finite tests. No independent-agent, proof-assistant or literature-wide novelty claim is made. All changes stay in the continuation unit. Non-Gaussianity, pure-power normalization, unique full field convergence and special conformal covariance remain unproved for the target model.
