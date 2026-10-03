# Selected scales with a nondegenerate macroscopic source ratio

Research date: 2026-10-03. Read baseline: `a14d131f7cc5692bd24357bd6f047c1e80862481`. This note addresses a scaling premise of the channel/contrast route, rather than asserting its missing finite-strength estimate. On scales with an inner susceptibility exponent strictly above 3/2, the actual overlap operator norm is comparable to `chi_N^2/N^3`, and one fixed smooth plateau source has a uniformly positive source ratio. Such scales exist if the upper susceptibility growth exponent is strictly above 3/2. That strict inequality is a hypothesis, not a newly proved fact about critical 3D Ising. In particular this resolves the source-ratio premise on the predecessor's hypothetical quadratic-growth branch without proving that branch occurs or independently certifying its full field-construction argument.

## 1. Fixed state and the scale hypotheses

Throughout this note G(z) is the two-point function of the prescribed INFINITE-VOLUME critical free nearest-neighbor Ising state on Z^3. Thus all finite observation matrices are marginals of the same state. No lower estimate is transferred by domain monotonicity to a finite Ising measure whose boundary is the observation cube.

Put

\[
 \chi_N=\sum_{|z|_\infty\le N}G(z),\qquad
 D_N=\{-N,\ldots,N-1\}^3,\qquad
 C_N=(G(x-y)^2)_{x,y\in D_N},
\]

\[
 B_N=\|C_N\|_{2\to2},\qquad m_N=\chi_N^2/N^3.
 \tag{1}
\]

The symbol m_N is a normalization scale, not a magnetization. C_N is PSD by the Schur product theorem, entrywise nonnegative, and has unit diagonal. Use integers N in an unbounded selected set. Assume constants a>3/2, K_0,K_1<infinity, with a<2, satisfy

\[
 \chi_r\le K_0\chi_N(r/N)^a\quad(1\le r\le N),
 \qquad \chi_{6N}\le K_1\chi_N.
 \tag{2}
\]

Using a<2 is convenient for the later spectral application; the elementary estimates work more generally. Constants in this note may depend on these fixed budgets, but not on N.

The known inputs used from the critical Ising model are G(0)=1, nonnegative correlations, translation invariance, and the MMS consequences

\[
 G(|z|_1\mathbf e_1)\le G(z)\le G(|z|_\infty\mathbf e_1),
 \quad G(k\mathbf e_1)\ \text{nonincreasing in }k.
 \tag{3}
\]

They imply G(y)>=G(z) whenever 3|y|_infty<=|z|_infty. The primary source Duminil-Copin--Panis, arXiv:2404.05700v2, introduction footnote 1 and equation (1.6), records precisely these MMS consequences and the infrared upper bound. These are dimension-three auxiliary inequalities, not a four-dimensional scaling-limit conclusion. The source record is `input/sources/selected-bubble-scales.json`.

## 2. The actual operator norm has the selected susceptibility scale

**Theorem 1.** Under (2), constants c_B,C_B>0 independent of N satisfy

\[
 \boxed{\frac{m_N}{216}\le B_N\le C_B m_N,\qquad
 m_N\ge K_0^{-2}N^{2a-3}\longrightarrow\infty.}
 \tag{4}
\]

Here the last lower bound uses chi_1>=1. Neither B_N comparable to N nor a pure-power asymptotic for chi_N is asserted.

**Lower bound, with the distinction between bubble sums and norms retained.** The constant vector on D_N has squared norm (2N)^3. Counting ordered pairs with a given displacement gives

\[
 \frac{\mathbf1^T C_N\mathbf1}{(2N)^3}
 =\sum_zG(z)^2\prod_{j=1}^3(1-|z_j|/(2N))_+.
 \tag{5}
\]

For |z|_infty<=N the product is at least 1/8. Cauchy--Schwarz on the inner cube therefore gives

\[
 B_N\ge\tfrac18\sum_{|z|\le N}G(z)^2
 \ge\frac{\chi_N^2}{8(2N+1)^3}\ge m_N/216.
 \tag{6}
\]

This part does not require the selected-scale hypothesis. It does not identify B_N with a maximum row sum.

**Upper bound.** Averaging (3) on the inner cube of radius floor(|z|/3), and treating distances 0,1,2 separately, gives from (2)

\[
 G(z)\le K_2\chi_N N^{-a}(1+|z|_\infty)^{a-3}
 \quad(|z|_\infty\le2N).
 \tag{7}
\]

For distances at most N the inner susceptibility bound applies. For N<|z|<=2N, the same averaging uses a radius at most N and comparable to N. For the finitely many small distances use G<=1 and chi_N>=N^a/K_0, obtained by setting r=1 in (2). Thus the diagonal is included in (7).

Divide the displacement cube into dyadic shells with radii comparable to 2^{-j}N, down to lattice radius one. A shell of radius r has at most K_3 r^3 sites, so (7) squared bounds its mass by

\[
 K_4\chi_N^2 N^{-2a}r^{2a-3}
 =K_4m_N(r/N)^{2a-3}.
\]

The shell sum is uniformly finite because 2a-3>0. The diagonal contributes one, which is also at most K_0^2 m_N. Consequently

\[
 \max_{x\in D_N}\sum_{y\in D_N}G(x-y)^2
 \le\sum_{|z|\le2N}G(z)^2\le C_Bm_N.
 \tag{8}
\]

Schur's test proves the operator upper bound. The constant deteriorates as a decreases to 3/2; that deterioration is material, not suppressed in a limiting argument. This proves (4).

## 3. One fixed smooth source is visible at the inverse-bubble scale

Fix ONCE a nonnegative f in C_c^infinity(R^3) such that f>=1 on [-2,2]^3, f=0 outside [-3,3]^3, and f<=F_0. Define

\[
 M_N=\frac1{\sqrt{N^3\chi_N}}\sum_z f(z/N)\sigma_z,
 \quad V_N=\mathbb E M_N^2,
 \quad F_{N,i}=\mathbb E[M_N\sigma_i],
\]

\[
 A_N=\sum_{i\in D_N}F_{N,i}^4,\qquad
 r_N=\frac{A_N}{B_N V_N^2}.
 \tag{9}
\]

**Theorem 2.** Under (2), all selected N satisfy

\[
 8\le V_N\le343F_0^2K_1=:V_*,\qquad
 A_N\ge8m_N,
\]

\[
 \boxed{0<c_*:=\frac8{C_BV_*^2}\le r_N\le1.}
 \tag{10}
\]

The constants are intentionally loose. f does not move with the maximizing site or depend on an unknown eigenvector.

For each i in D_N, the entire translate i+[-N,N]^3 lies in [-2N,2N]^3. Nonnegativity gives

\[
 F_{N,i}\ge\sqrt{\chi_N/N^3}.
 \tag{11}
\]

Summing its fourth power over exactly (2N)^3 sites proves A_N>=8m_N. Also V_N=sum_z w_{N,z}F_{N,z}; retain i in D_N, where w_{N,i}>=1/sqrt(N^3 chi_N), to get V_N>=8. For the upper bound, the at most (6N+1)^3 source sites interact over displacements of length at most 6N, so

\[
 V_N\le F_0^2\frac{(6N+1)^3}{N^3}\frac{\chi_{6N}}{\chi_N}\le V_*.
\]

This proves the positive lower bound in (10). For its universal upper bound, use independent replicas and O_N=M_N M_N'. Its variance is V_N^2 and Cov(O_N,X_i)=F_{N,i}^2. If z_i=F_{N,i}^2, covariance Cauchy--Schwarz gives

\[
 A_N^2=\operatorname{Cov}(O_N,z\cdot X)^2
 \le V_N^2 z^T C_N z\le V_N^2 B_N A_N.
\]

Cancel A_N>0. No continuum Gaussian assumption is involved.

## 4. These scales exist on every super-marginal susceptibility branch

Define only the upper growth exponent

\[
 \rho=\limsup_{n\to\infty}\frac{\log\chi_n}{\log n}.
 \tag{12}
\]

The known infrared upper bound implies rho<=2. The following implication, not its strict hypothesis, is proved here:

\[
 \boxed{\rho>3/2\ \Longrightarrow\ \text{there is an unbounded sequence satisfying (2), and hence (4) and (10).}}
 \tag{13}
\]

Choose 3/2<a<rho and set b=5/2. Then sup_n chi_n/n^a=infinity, whereas chi_n/n^b tends to zero. For each j let

\[
 Q_j=j+\max_{1\le n\le j}\chi_n/n^a,
\]

choose an integer T_j with chi_(T_j)/T_j^a>4Q_j, and maximize over ALL positive integers n the function

\[
 \frac{\chi_n}{n^a+T_j^{a-b}n^b}.
 \tag{14}
\]

It tends to zero at infinity, so its positive maximum is attained. At n=T_j its value exceeds 2Q_j, while for n<=j it is at most Q_j. Any maximizing N_j is therefore greater than j. With s=(N_j/T_j)^{b-a}, maximality gives for every integer r>=1

\[
 \frac{\chi_r}{\chi_{N_j}}
 \le\frac{(r/N_j)^a+s(r/N_j)^b}{1+s}
 \le\begin{cases}(r/N_j)^a,&r\le N_j,\\(r/N_j)^b,&r\ge N_j.\end{cases}
 \tag{15}
\]

Thus K_0=1 and K_1=6^(5/2) work. This selection is existential but explicit in the actual susceptibilities; it is not a numerical determination of the selected scales.

The predecessor's `euclidean-tangent-field.md` uses this kind of selection on its CONDITIONAL rho=2 branch, and chooses inner exponents tending to two. Any fixed a<2 can then be retained eventually. The present argument checks the selector algebra and the bubble/source consequences directly; it does not re-prove the predecessor's higher-point, OS, or Gaussian endpoint claims. For the source-ratio conclusion those claims are not needed at all.

The currently available general critical estimate rho>=3/2 does not supply rho>3/2. The endpoint rho=3/2 remains outside (13). In particular the new theorem must not be summarized as an unconditional positive source ratio on every critical scale.

## 5. Why the strict threshold is real for this argument

The covariance kernel G_*(z)=(1+|z|_2^2)^(-3/4) is positive definite, since it is a positive Laplace mixture of exp(-t|z|_2^2). It is a legitimate Gaussian covariance restricted to Z^3, but is NOT asserted to be an Ising two-point function. Elementary shells give

\[
 \chi_N\asymp N^{3/2},\quad m_N\asymp1,\quad
 B_N\asymp\log N.
 \tag{16}
\]

The lower operator estimate here follows from (5), and the upper one from row sums. The squared kernel decays as |z|^(-3), so its logarithm cannot be discarded. For the fixed plateau source in (9), the same elementary sum estimates give V_N comparable to one and A_N comparable to one, hence r_N comparable to 1/log N. Thus replacing a>3/2 by a=3/2 in Theorems 1--2 is false for this broader covariance class. This example does not settle the critical Ising endpoint.

## 6. Connection to, and limits of, the contrast route

Write Delta_N(q) for the already defined odd-minus-even complete binary information. The unproved quadratic minorant

\[
 \Delta_N(q)\ge qA_N-q^2 S_{b,N},\qquad S_{b,N}\le3B_NA_N,
 \tag{17}
\]

would at q=1/(6B_N) imply Delta_N/V_N^2>=r_N/12 and D_(4,N)/V_N^2>=r_N/6. The new source theorem supplies a positive r_N on the selected branches above. It DOES NOT supply (17), a positive contrast area, a full critical even spectral gap, or a uniform fourth-order remainder. Finite-model floating-point searches in this continuation did not locate a violation of (17), but are not evidence of a proof and are not dependencies of this note.

The companion `overlap-operator-tangent.md` gives operator and source-profile limits when a covariance tangent is independently available. These are stronger scaling identifications, still not a full field-limit construction or conformal-symmetry proof.

## Verification

The standalone exact checker verifies window displacement counts, source and operator normalization identities, Rayleigh/row bounds, selected-scale maximizer algebra, and the eigenvalue-independent fourth-trace identities on finite rational kernels and a separately enumerated finite Ising example. The actual critical susceptibilities and the strict hypothesis rho>3/2 are not numerically certified. The all-size results follow from the displayed proofs. See `review-selected-bubble-scales.md`; no independent-agent, proof-assistant or literature-wide novelty claim is made.
