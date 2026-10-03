# Quadratic overlap observables: a uniform gap and a nonlinear information remainder

Research date: 2026-10-03. This note continues the [even spectral-gap route](even-spectral-gap-criterion.md). It proves unconditional estimates for every finite zero-field ferromagnetic Ising graph, including graphs with loops. It does not assume uniform covariance under tilts, log-concavity of the Gaussian output, or a continuum limit. The distinction between quadratic polynomial prediction and all even measurable prediction is essential.

## 1. Setting and results

Let sigma and sigma' be independent matched zero-field Ising configurations on a finite graph with finite nonnegative pair couplings and free boundary. The observation set D is any finite subset of its vertices. Write

\[
 X_i=\sigma_i\sigma'_i,\qquad G_{ij}=\mathbb E\sigma_i\sigma_j,
 \qquad C=G\circ G=\operatorname{Cov}(X_D),\quad B=\|C\|_{2\to2}.
\tag{1}
\]

The circle denotes entrywise product. All matrices indexed by D use the actual marginal correlations, including paths outside D. Empty observation sets give zero information and are omitted when dividing by B. Let

\[
 Y_s=\sqrt{s}X_D+Z,\qquad Z\sim N(0,I_D)
\tag{2}
\]

with independent noise. For any real symmetric matrix H, define the centered quadratic

\[
 q_{H,s}(Y_s)=Y_s^{\mathsf T}HY_s-\operatorname{tr}[H(I+sC)].
\]

**Theorem 1 (quadratic overlap and output bounds).** For every such graph and H,

\[
 \boxed{\operatorname{Var}(X_D^{\mathsf T}HX_D)\le8B^2\|H\|_F^2.}
\tag{3}
\]

If t=sB is at most 1/2, the infimum of the output Rayleigh quotient over nonzero centered quadratic polynomials obeys

\[
 \boxed{\lambda_2(s):=\inf_{H=H^{\mathsf T}\ne0}
 \frac{\mathbb E|\nabla q_{H,s}|^2}{\operatorname{Var}q_{H,s}}
 \ge\frac{2(1+t)}{1+2t+4t^2}.}
\tag{4}
\]

In particular, t at most 1/4 gives lambda_2(s) at least 10/7. This is a restricted variational statement, not a lower bound on the full even spectral gap. The quadratic subspace need not be invariant under the output Langevin generator.

For a nonnegative source M=sum_x w_x sigma_x, supported anywhere in the original graph, set

\[
 V=\mathbb EM^2,\quad D_4=3V^2-\mathbb EM^4,\qquad
 F_i=\mathbb E[M\sigma_i],\quad A=\sum_{i\in D}F_i^4.
\tag{5}
\]

Let I_e(s)=Var(E[M^2|Y_s]). Denote by P_{2,s} the L2(p_s) orthogonal projection onto the finite-dimensional linear space of centered quadratic polynomials in all coordinates of Y_s. Put

\[
 f_s=\mathbb E[M^2\mid Y_s]-V,\quad
 I_{e,2}(s)=\|P_{2,s}f_s\|_2^2,\quad
 R_2(s)=\|f_s-P_{2,s}f_s\|_2^2=I_e(s)-I_{e,2}(s).
\tag{6}
\]

**Theorem 2 (all-coordinate quadratic prediction).** Without any smallness condition on s,

\[
 \boxed{I_{e,2}(s)\le2s^2BA.}
\tag{7}
\]

Combining (7) with the finite fourth-defect information identity gives

\[
 \boxed{R_2(s)\ge\frac{sA}{1+sB}-2s^2BA-\frac{D_4}{2}.}
\tag{8}
\]

For V>0 and r=A/(BV^2), at one fixed inverse-bubble signal strength this becomes

\[
 \boxed{\frac{R_2(1/(4B))}{V^2}\ge\frac{3r}{40}-\frac{D_4}{2V^2}.}
\tag{9}
\]

Thus a sequence with r bounded below and normalized fourth defect tending to zero must retain a positive source-square prediction remainder beyond *all* quadratic polynomial predictors, even though every such quadratic has a Rayleigh quotient at least 10/7 at that same strength. This is a necessary property of such a sequence, not a contradiction or a construction of it.

## 2. Finite-spin input and the ordered-pair covariance kernel

The only model-specific inequalities used in the matrix argument are finite zero-field GKS and the four-point Lebowitz/upper-Wick bound. For every ordered quadruple, including repeated labels, let

\[
 T=\mathbb E\sigma_i\sigma_j\sigma_k\sigma_l,\quad
 a=G_{ij}G_{kl},\quad b=G_{ik}G_{jl},\quad c=G_{il}G_{jk}.
\]

Then

\[
 0\le a\le T\le a+b+c.
\tag{10}
\]

GKS gives the lower bound; the upper bound is the ordinary Ising four-point pairing inequality. Its repeated-label cases follow either directly from sigma_i^2=1 or from the indexed form of that inequality. A primary reference is Aizenman--Duminil-Copin, arXiv:1912.07973v4, the finite switching discussion and equation (6.44): https://arxiv.org/html/1912.07973v4 . Only these dimension-independent finite-spin inequalities are used, not that paper's four-dimensional limiting theorem.

The covariance matrix K of the ordered-pair vector (X_i X_j) has entries

\[
 K_{ij,kl}=T^2-a^2.
\]

It is PSD and entrywise nonnegative, and (10) gives the entrywise estimate

\[
 0\le K_{ij,kl}\le b^2+c^2+2bc+2ab+2ac.
\tag{11}
\]

One must bound the *operators* in this expression before applying it to a signed quadratic coefficient. Replacing T by its Wick upper bound inside an arbitrary signed polynomial square is not a valid Loewner comparison.

## 3. A weighted Schur estimate for the five diagrams

The next lemma is purely matrix theoretic. Let G be any symmetric entrywise nonnegative matrix and C=G circ G, with B=||C||. It applies in particular when G is the actual correlation matrix. All operators below act on ordered pairs with the usual counting measure.

The b^2 kernel is C tensor C and has norm B^2. The c^2 kernel is its column-swap permutation and has the same norm. For the remaining diagrams, choose epsilon>0 and a vector p with strictly positive entries and

\[
 Cp\le (B+\epsilon)p.
\tag{12}
\]

For example p=sum_{m>=0}(C/(B+epsilon))^m 1 has this property. This construction works with zero couplings and reducible C as well as strictly positive correlations.

For a symmetric nonnegative matrix Q, a positive weight w with Qw<=Lw bounds its norm by L. Indeed diagonal similarity bounds the spectral radius by the maximal weighted row sum, and symmetry and entrywise nonnegativity identify the norm with that radius. No PSD hypothesis on Q is needed.

**The bc diagram.** Set Q_{ij,kl}=G_{ik}G_{il}G_{jk}G_{jl} and w_{ij}=p_i p_j. Then Cauchy--Schwarz and (12) give

\[
 (Qw)_{ij}=
 \left(\sum_kG_{ik}G_{jk}p_k\right)^2
 \le (Cp)_i(Cp)_j\le (B+\epsilon)^2w_{ij}.
\tag{13}
\]

So its norm is at most (B+epsilon)^2, and hence at most B^2 on sending epsilon to zero.

**The ab diagram.** Put Q_{ij,kl}=G_{ij}G_{kl}G_{ik}G_{jl}. Rows and columns with G_{ij}=0 vanish; omit them and use w_{ij}=G_{ij}sqrt(p_i p_j)>0 on the remainder. Its weighted row sum is

\[
 \frac{(Qw)_{ij}}{w_{ij}}=
 \frac{\sum_{k,l}G_{ik}\sqrt{p_k}\,C_{kl}\,G_{jl}\sqrt{p_l}}
 {\sqrt{p_i p_j}}
 \le B\frac{\sqrt{(Cp)_i(Cp)_j}}{\sqrt{p_i p_j}}
 \le B(B+\epsilon).
\tag{14}
\]

The middle inequality is the Euclidean operator bound for C applied to the vectors (G_{ik}sqrt(p_k))_k and (G_{jl}sqrt(p_l))_l. This proves a norm bound B^2 after the same limit. The ac diagram is the column-swapped version of ab, so has identical norm. It too is symmetric and nonnegative, though a PSD assertion is unnecessary.

All five kernels in (11) therefore have norm at most B^2. For any ordered-pair coefficient vector h, take absolute values and use the entrywise bounds:

\[
 h^{\mathsf T}Kh\le |h|^{\mathsf T}K|h|
 \le8B^2\|h\|_2^2.
\tag{15}
\]

With h_{ij}=H_{ij}, this proves (3). Off-diagonal coefficients are counted twice in this ordered-pair notation, exactly as in X^T H X; the norm is the Frobenius norm, not the upper-triangular coefficient norm. There is no volume or maximum-row-sum factor in (15).

## 4. Exact Gaussian expansion and the restricted gap

Write a=tr(H^2)>0, b=tr(H^2 C), and d=Var(X^T H X). Since C is PSD,

\[
 0\le b\le Ba,\qquad 0\le d\le8B^2a.
\tag{16}
\]

Expanding q in X and the independent Gaussian Z gives three mutually orthogonal centered terms:

\[
 Z^{\mathsf T}HZ-\operatorname{tr}H,
 \qquad 2\sqrt{s}Z^{\mathsf T}HX,
 \qquad s[X^{\mathsf T}HX-\mathbb E X^{\mathsf T}HX].
\]

The orthogonality uses the first and third Gaussian moments and independence. Their variances and the gradient energy are exactly

\[
 \operatorname{Var}q_{H,s}=2a+4sb+s^2d,
 \qquad \mathbb E|\nabla q_{H,s}|^2=4a+4sb.
\tag{17}
\]

In particular the variance is at least 2a, so no nonzero H gives a constant polynomial under p_s. Combining (16)-(17), with t=sB and x=sb/a in [0,t], bounds the quotient below by

\[
 \frac{2(1+x)}{1+2x+4t^2}.
\]

For t<=1/2 this expression decreases in x, since its derivative has the sign of 4t^2-1. Its minimum is at x=t, giving (4). The scalar lower bound in (4) decreases on t>=0, equals 10/7 at t=1/4, and equals one at t=1/2. This proves all stated restricted-gap claims.

## 5. Optimal quadratic source prediction

Let

\[
 L_{ij}=\operatorname{Cov}(M^2,\sigma_i\sigma_j),\qquad
 d_{ij}=\operatorname{Cov}(M^2,X_iX_j)=G_{ij}L_{ij}.
\tag{18}
\]

Replica independence gives the last equality. Expanding M^2 with nonnegative weights and applying (10) yields

\[
 0\le L_{ij}\le2F_iF_j,
 \qquad \|d\|_F^2\le4\sum_{i,j}C_{ij}F_i^2F_j^2\le4BA.
\tag{19}
\]

These formulas include i=j, when L_{ii}=0, and sources outside D. Noise independence gives

\[
 \operatorname{Cov}(M^2,q_{H,s})=s\langle H,d\rangle_F.
\tag{20}
\]

The squared norm of the best linear projection onto a finite-dimensional feature space is the supremum of squared covariance divided by variance over that feature space. Here every linear combination of centered quadratic features is itself q_H. Thus (17), (19), and (20) imply

\[
 I_{e,2}(s)
 =\sup_{H\ne0}\frac{s^2\langle H,d\rangle_F^2}{\operatorname{Var}q_{H,s}}
 \le\frac{s^2}{2}\|d\|_F^2\le2s^2BA.
\tag{21}
\]

This controls all |D|(|D|+1)/2 quadratic features simultaneously; their number may grow with volume. It is not a conclusion obtained by retaining a fixed number of probes.

### Polynomial projection is not conditioning on the quadratic sigma algebra

The result concerns the *linear span of quadratic polynomials*. The collection of all products Y_iY_j determines Y up to a global sign (apart from the harmless zero vector). Every even measurable function of Y can therefore be written as a measurable function of YY^T. Since the source posterior is even, conditioning it on the sigma algebra generated by all these products does not remove its nonlinear information. Arbitrary nonlinear regression on the quadratic products is not bounded by (21).

## 6. The higher-order remainder and the fourth defect

For completeness, the information ingredients of the earlier criterion are retained with their exact scope. For A_+=(M+M')^2/4 and A_-=(M-M')^2/4, replica exchange and total covariance give

\[
 2[I_o(s)-I_e(s)]=-\kappa_4(M)+8\mathbb E\operatorname{Cov}(A_+,A_-\mid Y_s).
\tag{22}
\]

Given all overlap colors, A_+ and A_- belong to independent same-color ferromagnetic spin systems. Their conditional means are respectively increasing and decreasing with the plus-color set, by GKS and w>=0. The overlap law is log-supermodular, and the coordinate Gaussian likelihood is a linear color field times a color-independent constant. The posterior therefore satisfies FKG, so its covariance in (22) is nonpositive. The finite proof of this fact is in [the Gaussian readout note](gaussian-readout-admissibility.md), Sections 1--3. No arbitrary correlated coarse readout is substituted. Consequently D_4>=2(I_o-I_e).

Also Cov(MM',Y_s)=sqrt(s)(F_i^2)_i, Var(MM')=V^2 and Cov(Y_s)=I+sC. Ordinary linear regression proves

\[
 I_o(s)\ge s(F^2)^{\mathsf T}(I+sC)^{-1}F^2\ge\frac{sA}{1+sB}.
\tag{23}
\]

Combining (21)--(23) with the exact orthogonal decomposition (6) proves (8). The joint covariance of MM' and X gives 0<=r<=1. At s=1/(4B), the difference of the first two terms divided by V^2 is (1/5-1/8)r=3r/40, giving (9).

Equivalently, a sufficient estimate on the nonquadratic remainder is now isolated:

\[
 \frac{D_4}{V^2}\ge\frac{3r}{20}-2\frac{R_2(1/(4B))}{V^2}.
\tag{24}
\]

For example R_2/V^2<=3r/80 would force D_4/V^2>=3r/40. This upper bound on R_2 is *not* proved here. Nor does a quadratic gap lower bound extend to arbitrary even functions: lambda_ev is the infimum over a strictly larger variational domain, so lambda_ev<=lambda_2.

### The first genuinely nonquadratic response at fixed volume

There is a local expansion identifying the next tensor that a uniform remainder argument must address. Define

\[
 d^{(2)}_{ij}=\operatorname{Cov}(M^2,X_iX_j),\qquad
 d^{(4)}_{ijkl}=\operatorname{Cov}(M^2,X_iX_jX_kX_l),
\]

\[
 \Gamma_{ijkl}=d^{(4)}_{ijkl}
 -\bigl(d^{(2)}_{ij}C_{kl}+d^{(2)}_{ik}C_{jl}+d^{(2)}_{il}C_{jk}
       +d^{(2)}_{jk}C_{il}+d^{(2)}_{jl}C_{ik}+d^{(2)}_{kl}C_{ij}\bigr).
\tag{24a}
\]

It is the joint cumulant of the centered source square and four overlap variables. All odd-overlap mixed moments vanish by reversal of one replica. At every *fixed* finite graph,

\[
 \boxed{R_2(s)=\frac{s^4}{4!}\|\Gamma\|_F^2+o(s^4)\qquad(s\downarrow0).}
\tag{24b}
\]

Here the tensor norm sums over ordered quadruples, including repeated indices. The coefficient is not asserted to be uniform in graph size.

To derive (24b), write the output density and centered target-mass density relative to the unit Gaussian as P_s and N_s. Let He_k(y) be the symmetric multivariate probabilists' Hermite tensor. The generating identity exp(z dot y-|z|^2/2)=sum_k z^{tensor k}:He_k(y)/k! gives

\[
 P_s=1+\frac{s}{2}C:\mathrm{He}_2+O(s^2),\qquad
 N_s=\frac{s}{2}d^{(2)}:\mathrm{He}_2+
       \frac{s^2}{4!}d^{(4)}:\mathrm{He}_4+O(s^3).
\tag{24c}
\]

The centered source posterior is f_s=N_s/P_s. The degree-four part of its coefficient of s^2 is exactly Gamma:He_4/4!, while all remaining parts have degree at most two. The leading coefficient of s is already quadratic. Centering and projecting in the actual output law removes it exactly; the quadratic Gram matrix tends to the nonsingular Gaussian Gram matrix. Thus the coefficient of s^2 in the residual is Gamma:He_4/4!. Orthogonality of Gaussian Hermite tensors gives its squared norm ||Gamma||_F^2/4!, proving (24b).

These expansions hold in the needed Gaussian-weighted L2 spaces at fixed volume. Finite input support gives integrable exponential envelopes for every fixed-order derivative near s=0; symmetry removes odd powers of sqrt(s). Moreover P_s(y)=exp(-s|D|/2)E cosh(sqrt(s)y dot X) is bounded below by exp(-s|D|/2), so dividing by it causes no fixed-volume singularity. Continuity of the finite feature Gram matrix then justifies the projection expansion. None of these bounds is volume-uniform. Substituting s=alpha/B_N into a fixed-N little-o estimate and taking N to infinity would be an unsupported interchange.

## 7. Unequal coordinate observation strengths

Let q_i>=0 and observe Y_i=sqrt(q_i)X_i+Z_i. Put

\[
 C_q=\operatorname{diag}(\sqrt q)C\operatorname{diag}(\sqrt q),
 \quad b_q=\|C_q\|,\quad a_q=\sum_iq_iF_i^4.
\tag{25}
\]

The same proofs apply to the rescaled replica variables q_i^(1/4)sigma_i. Their overlap is sqrt(q_i)X_i and their two-point matrix is diag(q^(1/4))G diag(q^(1/4)). Inequalities (10) are homogeneous in these individual factors, and the matrix lemma does not require unit diagonal. Zero q_i can be removed or treated by continuity. It follows that

\[
 I_{e,2}(q)\le2b_q a_q,
 \qquad R_2(q)\ge\frac{a_q}{1+b_q}-2b_q a_q-D_4/2.
\tag{26}
\]

For b_q<=1/2 the quadratic Rayleigh gap is at least 2(1+b_q)/(1+2b_q+4b_q^2). These are strengths, not Bernoulli probabilities, and need not be at most one. Only independent coordinate Gaussian noises are asserted in the information/defect conclusion.

## 8. Critical-model applicability and verification

The estimates are uniform in finite graph size and couplings. Taking the prescribed free-box limit preserves them for any fixed finite observation set and finitely supported source in the infinite-volume critical Gibbs state: only finitely many spin moments and finite matrices enter (3), (17), (19), and (21), while the coordinate-Gaussian information inequality has the same finite marginal law. Thus this batch supplies actual-model finite-observable inequalities without any assumption about a critical exponent or a non-Gaussian tangent.

It does not supply the uniform nonquadratic remainder estimate (24), the full even-gap estimate, pure-power normalization, uniqueness of the scaling law, or special conformal invariance. Its comparison with [the determinant small-field theorem](overlap-determinant-stability.md) is complementary: the latter controls deterministic small tilts; this note controls quadratic tests of the entire noisy experiment at a fixed inverse-bubble scale.

[The checker](../checks/check_quadratic_overlap_information.py) directly enumerates finite spin laws with exact rational arithmetic, compares original two-replica covariance tables with squared spin moments, checks PSD bounds for the full symmetric quadratic feature space, and solves exact quadratic regressions. Gaussian moment identities are checked by indexed Wick contractions against independent matrix-trace formulas, not by numerical quadrature. Its spectral RHS uses an exact Rayleigh *lower* bound on B, so passing these finite tests is stronger than using a rounded eigenvalue. Signed quadratic coefficients, zero couplings, disconnected graphs, stars, a square, overlapping squares, and heterogeneous coordinate strengths are included. Proper observation marginals retain source-bearing sites outside the observed set. Separate Gaussian-Hermite power-series checks compare the s^4 coefficient of full information minus exact quadratic regression against (24b).

The universal results rest on the complete matrix and projection proof above. The report is a regression test, not a proof certificate for the full critical problem. See [the self-review](review-quadratic-overlap-information.md). No independent-agent review, proof-assistant certification, or literature-wide novelty is claimed.
