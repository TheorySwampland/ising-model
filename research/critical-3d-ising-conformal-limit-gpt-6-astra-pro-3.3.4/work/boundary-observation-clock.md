# Polynomial estimators and spatial clocks for boundary observation

Date: 2026-10-07, batch 9. Author: root. **Review status: passed the complete [independent non-author review](review-boundary-observation-clock.md).** The original three-dimensional critical non-Gaussian conformal-limit problem remains open.

This note gives two quantitative improvements to the boundary observation interface. First, an explicit Gaussian polynomial estimator removes the polynomial degree from the logarithmic observation horizon for each fixed coarse boundary polynomial, under a stated two-point power upper bound. Second, a spatially varying diagonal observation clock gives a uniform finite-box tail estimate for the complete microscopic linear predictor with the actual block-variance normalization, using only established three-dimensional critical estimates.

Both results control the omitted observation tail. Neither establishes a positive retained nonlinear response, an approximation by a macroscopic boundary sigma-algebra, or a positive normalized connected four-point function. The observation time in this note is an auxiliary statistical parameter, distinct from the physical lattice heat time in [gaussian-linear-heat.md](gaussian-linear-heat.md).

## 1. Sources and exact scope

The following unit 3.3.3 files were read completely at the fixed repository commit
[52d694c8b02206c991d8d7483f129b8eeddcbb41](https://github.com/TheorySwampland/ising-model/tree/52d694c8b02206c991d8d7483f129b8eeddcbb41):

| File | Git blob | Use in this note |
| --- | --- | --- |
| [linear-plane-projection.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/linear-plane-projection.md) | 30228b0357c27b2d89bfae101f172be9f104b99b | Complete microscopic boundary predictor and conditional power assumptions; no adoption here of its infinite-plane inverse theorem |
| [linear-prediction-observation-cutoff.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/linear-prediction-observation-cutoff.md) | 28f9bd3a59e9d2496d0c521ef7f8efd507892d84 | Finite-energy/DSS tail and the linear Bayes estimator |
| [review-linear-prediction-observation-cutoff.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-linear-prediction-observation-cutoff.md) | ca67c091f462b89f220066a86a5702cfe2526d9d | Independent checks of finite-box posterior, coercivity and ordered limits |
| [markov-gaussian-observation.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/markov-gaussian-observation.md) | be79080b5aa80c42cdb35a0bc9a92ea74087428b | Finite planted observation, Markov defect and the coarse-observation coupling obstruction |
| [polynomial-boundary-observation.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/polynomial-boundary-observation.md) | faa3f5f14465c05e5c1ebc72b6a4305efb233c95 | Fixed polynomial observable and the previous degree-dependent oscillation envelope |
| [review-polynomial-boundary-observation.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-polynomial-boundary-observation.md) | 713648194517e0745aaf92c140874762dd9b61f3 | Polynomial moments, finite-volume limit order and retained-response limitation |

The finite identities used below are rederived rather than inferred from those files' status labels. The full separate reviews of linear-plane-projection and markov-gaussian-observation were not read in this root audit; no claim of reviewing their entire theorem stacks is made.

The primary field comparison is [Ding–Song–Sun, arXiv:2107.09243v3, Theorem 1.1 and Corollary 1.3](https://arxiv.org/html/2107.09243v3). The single pinned-spin consequence is used for arbitrary finite signed fields on the original ferromagnetic graph. Its high-temperature spatial-mixing corollaries are not used at criticality.

The actual critical inputs in Section 6 are the spatial infrared upper bound and the block-variance floor already audited in [scale-orbit.md, Section 4](scale-orbit.md). The sliding susceptibility estimate and critical lower susceptibility estimate were reopened in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6 and Corollary 5.8](https://arxiv.org/html/1912.07973v4). The sliding estimate requires \(d>2\); the lower estimate is stated for \(d\ge1\). The prescribed nearest-neighbor three-dimensional model qualifies for both. This use does not assume its conjectured spin exponent or a pure power asymptotic.

## 2. Finite diagonal observation and its exact tail

Let \(\Lambda\) be a finite induced subgraph of the cubic lattice, with free zero-field Ising law \(\mu\) and couplings at most \(\beta_c\). Let \(B\subset\Lambda\) be a finite observed set. Fix deterministic numbers \(r_z>0\), \(z\in B\), and sample independently the planted spin configuration \(\sigma\sim\mu\) and standard Brownian motions \(W_z\). Observe
\[
 Y_z(s)=s r_z\sigma_z+\sqrt{r_z}\,W_z(s),\qquad s\ge0.
 \tag{BO1}
\]
Let \(\mathcal F_s\) be the observation filtration. At time \(s\), the likelihood relative to the zero-drift Gaussian observation is
\[
 \exp\!\left\{\sum_{z\in B}Y_z(s)\sigma_z
                 -\frac{s}{2}\sum_{z\in B}r_z\sigma_z^2\right\}.
 \tag{BO2}
\]
Since \(\sigma_z^2=1\), the second term is independent of \(\sigma\). Thus the posterior has exactly the original edge couplings and the signed fields \(Y_z(s)\) on \(B\), with zero field elsewhere. The entire observation path has the same sufficient statistic \(Y(s)\).

For a real finite-spin observable \(R\), write \(m_R(s)=E[R\mid\mathcal F_s]=\langle R\rangle_{Y(s)}\). Filtering or a direct finite Bayes/Itô calculation gives
\[
 dm_R(s)=\sum_{z\in B}\sqrt{r_z}\,
        \operatorname{Cov}_{Y(s)}(R,\sigma_z)\,dI_z(s),
 \tag{BO3}
\]
where the \(I_z\) are independent innovation Brownian motions in the observation filtration. One can check the cancellation of the drift by differentiating the finite partition function:
\(\partial_zm_R=\operatorname{Cov}_Y(R,\sigma_z)\) and
\(\partial_z^2m_R=-2\langle\sigma_z\rangle_Y\operatorname{Cov}_Y(R,\sigma_z)\).
Insert \(dY_z=r_z\langle\sigma_z\rangle_Y\,ds+\sqrt{r_z}\,dI_z\) into Itô's formula.
All finite-spin observables are bounded, so the martingale is square integrable without localization.

For each \(z\), \(Y_z(s)/(s r_z)\to\sigma_z\) almost surely. Conditional on \(\sigma_B\), the observation noises contain no information about the remaining spins. Therefore
\[
 m_R(s)\ \longrightarrow\ E[R\mid\sigma_B]\quad\hbox{in }L^2,
\]
and martingale isometry gives the exact tail
\[
 \begin{split}
 \mathcal T_R^r(T)
 &:=E\big|E[R\mid\sigma_B]-m_R(T)\big|^2\\
 &=\int_T^\infty E\sum_{z\in B}r_z\,
          \operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds .
 \end{split}
 \tag{BO4}
\]
In particular, \(\mathcal T_R^r(T)\le E|E[R\mid\sigma_B]-A(Y(T))|^2\) for every square-integrable estimator \(A(Y(T))\). This is the usual \(L^2\) projection inequality: \(m_R(T)\) is also the conditional expectation of \(E[R\mid\sigma_B]\) given the observations.

For a centered \(R\), the total integral from zero is
\(\|E[R\mid\sigma_B]\|_2^2\). If \(R\) is not centered, its squared mean must be added to that integral.

## 3. An exact polynomial estimator and its risk

This section needs no Ising property. Keep a finite planted vector \(\sigma_B\) with any prior and let
\[
 S_j=\sum_{z\in B}c_{jz}\sigma_z,\quad j=1,\ldots,q,\qquad
 Z_j=\sum_{z\in B}c_{jz}\frac{Y_z(T)}{T r_z}.
\]
Conditional on the planted configuration,
\[
 Z=S+\xi,\qquad
 \xi\sim N(0,Q_T),\quad
 Q_T=\frac1T C\,\operatorname{diag}(r_z^{-1})C^{\mathsf T},
 \tag{BO5}
\]
and \(\xi\) is independent of \(\sigma\). The nonnegative matrix \(Q_T\) may be singular.

Let \(P:\mathbb R^q\to\mathbb R\) be a polynomial of degree at most \(d\). Define the finite differential expression
\[
 \widehat P_{Q_T}(z)
   =\exp\!\left[-\frac12 Q_T:\nabla^2\right]P(z)
   =\sum_{\ell=0}^{\lfloor d/2\rfloor}
       \frac{(-1)^\ell}{2^\ell\ell!}
       (Q_T:\nabla^2)^\ell P(z).
 \tag{BO6}
\]
Gaussian expectation applies the forward heat operator
\(\exp[+\tfrac12Q_T:\nabla^2]\), which cancels the inverse heat operator in BO6. Hence
\[
 E_\xi[\widehat P_{Q_T}(S+\xi)\mid S]=P(S).
 \tag{BO7}
\]
More precisely, with ordinary symmetric derivative tensors and full index contraction,
\[
 \boxed{
 E\big|\widehat P_{Q_T}(S+\xi)-P(S)\big|^2
 =\sum_{k=1}^d\frac1{k!}\,
   E\left\langle D^kP(S),
             Q_T^{\otimes k}D^kP(S)\right\rangle .
 }
 \tag{BO8}
\]
Here
\(\langle A,Q^{\otimes k}A\rangle
 =\sum A_{i_1\ldots i_k}A_{j_1\ldots j_k}
       Q_{i_1j_1}\cdots Q_{i_kj_k}\).

To prove BO8, expand the generating function
\[
 e^{t\cdot(S+\xi)-t^{\mathsf T}Q_Tt/2}
   =e^{t\cdot S}
      e^{t\cdot\xi-t^{\mathsf T}Q_Tt/2}.
 \tag{BO9}
\]
Matching the finitely many coefficients needed for \(P\) expresses
\(\widehat P_{Q_T}(S+\xi)\) as
\(\sum_{k=0}^d (D^kP(S):\!:\xi^{\otimes k}:_{Q_T})/k!\).
Different Gaussian chaos degrees are orthogonal. At equal degree \(k\), the contraction of symmetric tensors with the two Wick products is \(k!\) times the \(Q_T^{\otimes k}\) contraction. The degree-zero term is \(P(S)\). Conditional expectation over \(S\) proves BO8. One may write \(\xi=Q_T^{1/2}g\) to justify the same argument when \(Q_T\) is singular.

For example, in one variable with noise variance \(q_0\), the exact risks for \(P(s)=s^2\) and \(P(s)=s^3\) are, respectively,
\[
 4q_0E S^2+2q_0^2,\qquad
 9q_0E S^4+18q_0^2E S^2+6q_0^3.
 \tag{BO10}
\]
In particular, no deterministic supremum of \(P'\) over the full spin box is needed.

Because \(P(S)\) is \(\sigma_B\)-measurable and BO6 is an estimator made from the full microscopic observations, BO4 and BO8 imply
\[
 \boxed{
 \mathcal T_{P(S)}^r(T)
 \le\sum_{k=1}^d\frac1{k!}\,
   E\left\langle D^kP(S),
             Q_T^{\otimes k}D^kP(S)\right\rangle .
 }
 \tag{BO11}
\]
If \(\|C\operatorname{diag}(r^{-1})C^{\mathsf T}\|\le\eta\) and the fixed derivative moments are bounded, then
\[
 \mathcal T_{P(S)}^r(T)\le C_P\sum_{k=1}^d(\eta/T)^k.
 \tag{BO12}
\]
For \(\eta/T\le1\), this is at most another fixed \(C_P\eta/T\).

BO11 does not replace the posterior by one obtained by observing only \(C\sigma_B\). Such a replacement would introduce the spin-quadratic likelihood term
\(-s\,\sigma^{\mathsf T}C^{\mathsf T}C\sigma/2\), which changes off-diagonal couplings in general. In BO11 the posterior remains BO2 on the original graph; a coarser statistic is used only to construct a candidate estimator for its Bayes risk.

## 4. The linear finite-energy tail, including variable rates

For a linear observable \(X=\sum_x a_x\sigma_x\), let
\[
 A_z(X)=\sum_x|a_x|G_{\Lambda,0}(x,z),\qquad
 v_z(h)=1-\langle\sigma_z\rangle_h^2.
 \tag{BO13}
\]
The exact binary covariance identity and the DSS single-pin comparison imply
\[
 \begin{split}
 \operatorname{Cov}_h(\sigma_x,\sigma_z)
 &=\frac{v_z(h)}2
       \left(\langle\sigma_x\mid\sigma_z=+1\rangle_h
              -\langle\sigma_x\mid\sigma_z=-1\rangle_h\right),\\
 |\operatorname{Cov}_h(X,\sigma_z)|
 &\le v_z(h)A_z(X).
 \end{split}
 \tag{BO14}
\]
The pinned mean difference in the first line is at most \(2G_{\Lambda,0}(x,z)\) under arbitrary finite signed fields. It is nonnegative by ferromagnetism. Applying the triangle inequality to the signed \(a_x\) proves the second line.

At any fields on the other vertices, the marginal at \(z\) has mean
\(\tanh(h_z+b_z)\), where \(|b_z|\le J_*:=6\beta_c\).
This bound follows by comparing the two finite partition sums with \(\sigma_z=+1,-1\), whose incident-edge energies differ by at most \(2J_*\). Thus \(v_z(h)^2=\operatorname{sech}^4(h_z+b_z)\).
Under the planted observation, put \(u=r_zs\). On \(\{|Y_z(s)|>u/2\}\), this is at most \(16e^{4J_*-2u}\); the complementary event has probability at most \(2e^{-u/8}\). Hence, with a constant independent of \(\Lambda,B,r,z,s\),
\[
 E\,v_z(Y(s))^2\le C_\beta e^{-r_zs/8}.
 \tag{BO15}
\]
The possible dependence of \(b_z\) on the other observed fields is immaterial to this deterministic bound. Integrating \(r_ze^{-r_zs/8}\) in BO4 gives
\[
 \boxed{
 \mathcal T_X^r(T)
 \le8C_\beta\sum_{z\in B}A_z(X)^2 e^{-r_zT/8}.
 }
 \tag{BO16}
\]
There is no residual factor \(r_z\) on the right. For a linear boundary observable \(L=\sum_{z\in B}g_z\sigma_z\), the degree-one case of BO11 gives the independent useful bound
\[
 \boxed{
 \mathcal T_L^r(T)
 \le\frac1T\sum_{z\in B}\frac{g_z^2}{r_z}.
 }
 \tag{BO17}
\]
Finally, the \(L^2\) triangle inequality squared gives
\[
 \mathcal T_{X-H}^r(T)
 \le2\mathcal T_X^r(T)+2\mathcal T_H^r(T)
 \tag{BO18}
\]
for every boundary observable \(H\).

## 5. A degree-independent horizon under an explicit power bound

Only this section assumes that for some fixed \(p=2\Delta\in(1,2)\),
\[
 G_{\mathbb Z^3,\beta_c}(x)\le C(1+|x|_\infty)^{-p}.
 \tag{P}
\]
This assumption is not currently proved for the prescribed model at any \(p>1\) in the present research record. No Riesz limit, unique scaling limit, or value of the exponent is assumed in the argument conditional on P.

Let \(a\in(0,1)\) be real, let \(f\in C_c^\infty(\{x_1>0\})\) have a fixed positive gap from the plane, and set in a sufficiently large reflection-symmetric finite free box
\[
 X_a=c\,a^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 S_{a,j}=c\,a^{2-\Delta}\sum_{z\in B}h_j(az)\sigma_z,
 \quad h_j\in C_c^\infty(\mathbb R^2).
 \tag{BO19}
\]
The number \(q\), tests \(h_j\), constant \(c\), and polynomial \(P\) are fixed before \(a\downarrow0\). Use homogeneous rates \(r_z=1\).

The positive gap, P and a lattice sum give
\[
 A_z(X_a)\le C_f a^\Delta(1+|az|_\infty)^{-p},
 \qquad
 \sum_{z\in B}A_z(X_a)^2\le C_f a^{p-2}.
 \tag{BO20}
\]
The square is summable on the far two-dimensional plane precisely because \(p>1\). Its near part has \(O(a^{-2})\) sites. These bounds hold uniformly in the outer box by GKS domination by the infinite free two-point function.

The trace coefficient matrix in BO5 obeys
\[
 \|C_aC_a^{\mathsf T}\|\le C_h a^{2-p}.
 \tag{BO21}
\]
Also every fixed absolute trace moment is bounded uniformly in \(a\) and the outer box. Indeed,
\[
 E\left(ca^{2-\Delta}\sum_z |h_j(az)|\sigma_z\right)^2\le C_{h_j}
 \tag{BO22}
\]
by a two-dimensional lattice convolution, using \(p<2\) for the near-diagonal sum. The diagonal contribution is \(O(a^{2-p})\). The zero-field ferromagnetic spin pairing bound then controls each even moment of this positive-coefficient linear statistic by its Gaussian pairing moment; arbitrary signed trace moments follow by expanding even products and taking absolute coefficients. Hölder controls products of finitely many traces. Consequently all the derivative moments required in BO12 are bounded. This uses the valid Gaussian pairing envelope for linear spin moments, not the previously withdrawn all-order spectator cumulant bound.

For the residual \(R_a=X_a-P(S_a)\), BO12, BO16 and BO18 yield, for \(T\ge1\),
\[
 \boxed{
 \mathcal T_{R_a}(T)
 \le C_{f,P,h}\left[
      a^{p-2}e^{-T/8}
       +\sum_{k=1}^d(a^{2-p}/T)^k\right].
 }
 \tag{BO23}
\]
For every fixed \(\epsilon>0\), take
\[
 T_a=8(2-p+\epsilon)\log(1/a)
 \tag{BO24}
\]
for \(a\) sufficiently small that \(T_a\ge1\). Then
\[
 \boxed{
 \mathcal T_{R_a}(T_a)
 \le C_{f,P,h,\epsilon}
       \left[a^\epsilon+\frac{a^{2-p}}{\log(1/a)}\right]\longrightarrow0 .
 }
 \tag{BO25}
\]
The coefficient in BO24 is independent of the fixed polynomial degree. Constants and derivative moments still depend on the chosen polynomial and its degree. The prior deterministic polynomial-oscillation argument had the coefficient \(8[2+(d-2)p+\epsilon]\) for degree \(d\ge1\). BO25 replaces that bound for each fixed polynomial without introducing a mesh-dependent polynomial complexity.

For the polynomial alone, BO12 also shows that its tail vanishes at any times with \(a^{2-p}/T_a\to0\), including a fixed positive time or \(T_a=a^{\theta(2-p)}\), \(0<\theta<1\). This is an estimation statement about a fixed coarse boundary quantity; it gives no corresponding control of the full microscopic boundary sigma-algebra.

In a reflection-symmetric finite box with site plane \(B\), conditional independence of the two half-boxes gives, for \(m_a=E[X_a\mid\sigma_B]\),
\[
 \begin{split}
 D_a(P)&=E|m_a-P(S_a)|^2\\
 &=E[X_a\,\theta X_a]-2E[X_aP(S_a)]+E[P(S_a)^2].
 \end{split}
 \tag{BO26}
\]
The full observation energy of \(R_a\) equals \(D_a(P)-(ER_a)^2\). Therefore the difference between \(D_a(P)\) and its energy retained through \(T_a\), with the squared mean included, is bounded by BO25. For odd \(P\), the mean is zero by spin flip. At each fixed \(a\), all three zero-field expressions in BO26 have finite support; their free outer-volume limits exist. Uniform BO25 controls the corresponding ordered limsup and liminf of the finite-box observation integrals without constructing an infinite-dimensional posterior.

This result does not estimate the retained signed response
\(\operatorname{Cov}_Y(X_a,\sigma_z)-\operatorname{Cov}_Y(P(S_a),\sigma_z)\).
It is therefore compatible with a positive nonlinear defect and does not prove that defect positive or zero.

## 6. A spatial clock with actual block-variance normalization

This section does not assume P. Let \(N\ge2\) be real, \(L=\lfloor N\rfloor\), and
\[
 \Gamma_L^2=
 E_{\mathbb Z^3,\beta_c}
    \left(\sum_{x\in\{0,\ldots,L-1\}^3}\sigma_x\right)^2.
\]
The inherited actual critical bounds are
\[
 G(x)\le\frac{C}{1+|x|_\infty},
 \qquad
 cL^4\le\Gamma_L^2\le CL^5.
 \tag{BO27}
\]
For the lower bound, Corollary 5.8 at \(\xi(\beta_c)=\infty\) gives
\(G(x)\ge c(1+|x|_\infty)^{-2}\). Restrict the first block point to a central subcube of order \(L^3\) sites, and its displacement to a cube of radius a fixed multiple of \(L\) still inside the block. Summing that lower kernel gives order \(L\) per first point. The upper bound follows by summing the infrared kernel over at most order \(L^3\) first points and order \(L^2\) displacement mass. These arguments also handle bounded \(L\) after adjusting the constants.
Fix \(f\in C_c^\infty(\{x_1>0\})\) with a positive gap. In a reflection-symmetric free cube \(\Lambda_M\) large enough to contain the support at scale \(N\), put
\[
 X_{N,M}=\Gamma_L^{-1}\sum_{x\in\Lambda_M}f(x/N)\sigma_x,
 \quad B_M=\Lambda_M\cap\{x_1=0\}.
 \tag{BO28}
\]
The normalization is the infinite-volume block variance; it is fixed while the outer box varies.

Let \(C_{B_M}=(G_{\Lambda_M}(z,z'))_{z,z'\in B_M}\). The checkerboard conditional-variance argument gives
\[
 C_{B_M}\succeq c_\beta I,\qquad
 c_\beta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
 \tag{BO29}
\]
For completeness, conditional on one parity of the entire box, the opposite-parity spins are independent with conditional variances at least \(\operatorname{sech}^2(6\beta_c)\). Applied to a boundary linear combination, this gives that constant times the squared coefficients in the opposite parity. Reversing the parities and taking the larger bound proves BO29.

Let \(L_{N,M}=\sum_{z\in B_M}g_{N,M}(z)\sigma_z\) be the full \(L^2\)-optimal linear predictor of \(X_{N,M}\) from every boundary spin. It exists uniquely by BO29. Uniformly in \(N,M\),
\[
 E X_{N,M}^2\le C_f,\qquad
 \|g_{N,M}\|_{\ell^2(B_M)}^2
 \le c_\beta^{-1}E L_{N,M}^2\le C_f/c_\beta.
 \tag{BO30}
\]
To see the first inequality with no exponent assumption, dominate the signed quadratic form in absolute value by its positive coefficient envelope and then use GKS to pass to the infinite free state. The compact support is covered by a fixed number of translates of the block defining \(\Gamma_L\). The \(L^2\) triangle inequality bounds the variance of the sum over their union by that fixed number squared times \(\Gamma_L^2\); boundedness of \(f\) completes the estimate.

Define the diagonal rates before choosing the outer box by
\[
 r_{N,z}=1+\log(1+|z|_\infty/N),\qquad z\in\{x_1=0\}.
 \tag{BO31}
\]
Restrict them to \(B_M\) in each finite experiment BO1. The clock accelerates slowly at large distances and is at least one. No bounded-rate infinite-plane observation process is being postulated.

The infrared bound and the positive gap imply
\[
 A_z(X_{N,M})\le
 C_f\frac{N^2}{\Gamma_L}(1+|z|_\infty/N)^{-1}.
 \tag{BO32}
\]
For \(|z|\le C_fN\), every bulk-plane distance is at least a fixed multiple of \(N\), so the \(O_f(N^3)\) summands are each at most \(C_f/N\). For more distant \(z\), use the distance from the whole compact support. These two estimates prove BO32, with constants also absorbing \(N/\lfloor N\rfloor\).

For \(T\ge8\), the two-dimensional lattice sum satisfies
\[
 \begin{split}
 \sum_{z\in B_M}A_z(X_{N,M})^2e^{-r_{N,z}T/8}
 &\le C_f\frac{N^4}{\Gamma_L^2}e^{-T/8}
       \sum_{z\in\mathbb Z^2}(1+|z|_\infty/N)^{-2-T/8}\\
 &\le C_f\frac{N^6}{\Gamma_L^2}e^{-T/8}
 \le C_fN^2e^{-T/8}.
 \end{split}
 \tag{BO33}
\]
The sum is uniformly at most \(CN^2\) because its exponent is at least three. The last step uses the actual \(L^4\) floor in BO27. This removes the logarithmically non-summable far-plane majorant encountered by the homogeneous clock at the infrared exponent \(p=1\).

Write \(m_{N,M}=E[X_{N,M}\mid\sigma_{B_M}]\) and
\[
 D_{N,M}=\|m_{N,M}-L_{N,M}\|_2^2,\qquad
 R_{N,M}=X_{N,M}-L_{N,M}.
\]
These are centered by spin flip. Define the retained energy in the finite experiment with rates BO31,
\[
 I^r_{N,M}(T)
 =\int_0^T E\sum_{z\in B_M}r_{N,z}
       \operatorname{Cov}_{Y(s)}(R_{N,M},\sigma_z)^2\,ds.
 \tag{BO34}
\]
Since \(E[R_{N,M}\mid B_M]=m_{N,M}-L_{N,M}\), BO4, BO16–BO18, BO30 and BO33 prove the unconditional estimate
\[
 \boxed{
 0\le D_{N,M}-I^r_{N,M}(T)
 \le C_f\left[N^2e^{-T/8}+\frac1T\right],
 \qquad T\ge8 .
 }
 \tag{BO35}
\]
Its constant is independent of the sufficiently large finite outer box. For each \(\epsilon>0\), choose
\[
 T_N=8(2+\epsilon)\log(e+N).
 \tag{BO36}
\]
Then, for every real \(N\ge2\) and every admissible finite \(M\),
\[
 \boxed{
 0\le D_{N,M}-I^r_{N,M}(T_N)
 \le C_{f,\epsilon}
       \left[N^{-\epsilon}+\frac1{\log(e+N)}\right]\longrightarrow0.
 }
 \tag{BO37}
\]
This is a complete microscopic linear-predictor cutoff under the modified diagonal clock, with the actual \(\Gamma\) normalization. It does not require a two-point upper power \(p>1\), a power-law normalization, or a scaling-limit existence assumption.

The exact finite Markov formula here is
\[
 D_{N,M}=E[X_{N,M}\,\theta X_{N,M}]-E L_{N,M}^2.
 \tag{BO38}
\]
The reflected spin term has a free outer-volume limit at fixed \(N\). An unconditional limit of the optimal complete-plane projection term has not been proved in this note. Its coefficient vector and observation support both vary with \(M\); coefficient coercivity alone does not justify an infinite-plane inverse limit.

One may safely take ordered limsup or liminf in BO37. If \(e_N\) denotes its right side, for either choice of ordered limit in \(M\),
\[
 \limsup_M D_{N,M}-e_N
 \le \limsup_M I^r_{N,M}(T_N)
 \le \limsup_M D_{N,M},
 \tag{BO39}
\]
and the identical inequalities hold with liminf throughout. Any separately established limit or positive lower budget for \(D_{N,M}\) transfers to the retained energy with this error. BO37 supplies no such positive budget.

## 7. Consequences, failed shortcuts, and the next mathematical question

The two improvements address different inputs. BO25 works with the original homogeneous microscopic observation and each fixed coarse polynomial under P. BO37 changes the diagonal microscopic clock and handles the actual \(\Gamma\)-normalized complete linear predictor without P. Neither conclusion licenses an exchange between these experiments.

The following tempting shortcuts remain unavailable:

1. Observing a coarse linear combination as the primitive experiment changes couplings through its quadratic likelihood term. The estimator argument BO11 avoids that change, but does not make the coarse posterior itself an original-coupling Ising measure.
2. At the infrared power \(p=1\), the homogeneous plane-square envelope diverges logarithmically with the outer radius. BO33 cures this only by increasing the remote microscopic rates. It is not a proof of an unconditional homogeneous-clock cutoff.
3. An \(\ell^2\) bound on finite-box optimal coefficients does not prove convergence of the complete-plane projection. At this borderline power the bulk-to-plane majorant need not belong to \(\ell^2\), and entrywise GKS order of boundary covariances is not a positive-semidefinite order of their inverses.
4. BO25 is uniform in the mesh for each fixed polynomial, not uniform over a mesh-dependent degree or a growing list of trace tests. A required diagonal approximation theorem must supply its own complexity and moment control.
5. Small omitted observation energy leaves all the retained energy unresolved. Neither a finite-energy upper bound nor a Gaussian polynomial estimator yields the sign or size of the nonlinear response needed for non-Gaussianity.

A precise next target is a positive lower bound, for one fixed bulk test, on the finite-box retained response in BO34 at scales \(N\to\infty\), with compatible outer-volume quantifiers. A complementary route is to control approximation of \(m_{N,M}\) by fixed macroscopic trace polynomials and identify the continuum boundary algebra. The present estimates make the discarded tail explicit in both settings; they do not settle either target.
