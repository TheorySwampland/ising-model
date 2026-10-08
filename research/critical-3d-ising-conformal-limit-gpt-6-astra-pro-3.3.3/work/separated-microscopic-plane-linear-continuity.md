# Hard linear prediction from finitely many separated microscopic planes

Batch 93 adoption, 2026-10-08 UTC: frozen raw blob 4800df82392c1fa727c9ac3a6a54a533b64beea8; its original pending-review text below is historical. The [complete review](review-separated-microscopic-plane-linear-continuity.md) is frozen PASS with zero mandatory changes. Author: review_native_initial_cost. Complete independent nonauthor reviewer: retained_profile_continuation, whose earlier UPF/FPG coauthorship is disclosed and is not an additional ancestor review. Exact source objects and reversible adoption are recorded in [the adoption audit](../input/total-dose-and-quotient-source-audit.md).

Unit Ising 3.3.3. New author: review_native_initial_cost. Root requested the separated finite-plane extension and supplied source navigation, but supplied no step of the proof below. The author previously independently reviewed UPF and FPG; those earlier roles and freezes are unchanged. This new manuscript requires a separate complete nonauthor review. It is not itself another review of HPC, UPF or FPG.

## 1. Statement and exact original normalization

Work in the actual critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\). Retain the original full Gaussian normalization
\[
 G(x)=\langle\sigma_0\sigma_x\rangle,\quad
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 \lambda_R=\sum_xw_R(x)G(x),\quad
 X_{R,\varphi}=\sum_x\varphi(x/R)\sigma_x .
 \tag{MPC1}
\]
Here \(R\) follows the prescribed SQ list and \(\varphi\in\mathcal S(\mathbb R^3;\mathbb R)\) is fixed. In particular \(\varphi=w=e^{-|\cdot|^2/2}\) gives the unchanged original full-Gaussian target \(X_R\), with variance \(V_R\). All sums are over the complete lattice. A signed source is not renormalized by its own variance.

Fix \(M\ge1\), \(A<\infty\), and \(d>0\). Choose integer heights \(h_{j,R}\) with
\[
 s_{j,R}=h_{j,R}/R\longrightarrow s_j,\qquad
 |s_j|\le A,\qquad |s_j-s_k|\ge d\quad(j\ne k).
 \tag{MPC2}
\]
For \(M=1\) the separation condition is empty. Let \(\Pi_{\mathbf h,R}\) be the orthogonal projection in the actual Ising probability \(L^2\) onto the closed real linear span of **all** spins on the union of the planes \(x_1=h_{j,R}\). For sufficiently large \(R\) these are distinct planes. This is not conditional expectation on their joint sigma-field.

Select any actual NKO kernel subsequence from these SQ radii. We use the full spectral density \(F(q,p)\), \(q\in\mathbb R\), \(p\in\mathbb R^2\), of its covariance \(\kappa\), in the convention \(\kappa(x)=\int e^{iQ\cdot x}F(Q)\,dQ\). Put \(\Phi=\widehat\varphi\) with the minus Fourier sign. Define
\[
 \begin{split}
 e_j(q)&=e^{-iqs_j},\\
 A_{\mathbf s,jk}(p)&=\int\overline{e_j(q)}e_k(q)F(q,p)\,dq,\\
 b_{\mathbf s,j}(p)&=\int\overline{e_j(q)}\Phi(q,p)F(q,p)\,dq,\\
 e_\varphi(p)&=\int|\Phi(q,p)|^2F(q,p)\,dq,\qquad
 v_\varphi=\int e_\varphi(p)\,dp,\\
 J_{\mathbf s,\varphi}&=\int b_{\mathbf s}(p)^*
                    A_{\mathbf s}(p)^\dagger b_{\mathbf s}(p)\,dp .
 \end{split}\tag{MPC3}
\]
The dagger is the finite Hermitian Moore–Penrose inverse. The matrix is positive definite whenever its common diagonal \(m(p)=\int F(q,p)dq\) is positive, except on a null set; otherwise both matrix and vector are zero. In particular the convention in MPC3 is unambiguous. We prove these facts below, rather than assume inverse continuity.

The conclusion is
\[
 \begin{split}
 \frac{\operatorname{Var}X_{R,\varphi}}{R^3\lambda_R}&\longrightarrow v_\varphi,\\
 \frac{\|\Pi_{\mathbf h,R}X_{R,\varphi}\|_2^2}{R^3\lambda_R}
       &\longrightarrow J_{\mathbf s,\varphi},\\
 \frac{\|X_{R,\varphi}-\Pi_{\mathbf h,R}X_{R,\varphi}\|_2^2}
             {R^3\lambda_R}&\longrightarrow v_\varphi-J_{\mathbf s,\varphi}.
 \end{split}\tag{MPC4}
\]
The limit \(J_{\mathbf s,\varphi}\) is exactly the complete continuum linear trace energy for the \(M\) planes, including the closure of every Schwartz test on each plane. If \(v_\varphi>0\), division by the actual source variance is consequently legitimate.

For the original Gaussian, MPC4 and the reviewed FPG theorem imply a qualitative uniform microscopic consequence. For each fixed \(M,A,d\) there are \(c>0,R_0<\infty\) such that at every prescribed SQ radius \(R\ge R_0\) and for every deterministic integer configuration satisfying
\[
 |h_j|/R\le A,\quad |h_j-h_k|/R\ge d,\qquad
 c\le\frac{\|X_R-\Pi_{\mathbf h,R}X_R\|_2^2}{V_R}\le1-c .
 \tag{MPC5}
\]
An empty configuration class makes this assertion vacuous. No defect-collapse hypothesis is used. Positions which coalesce as \(R\to\infty\), a growing number of planes, varying orientations and nonlinear records are not covered.

## 2. Inputs actually used from HPC and FPG

HPC is the published Ising 3.3.2 manuscript hard-plane-linear-energy-continuity.md at commit 142478613bc44351228b7a413802d3fe02075fb2, together with its complete existing nonauthor review. It proves, for the actual original critical free state, the full torus density \(S_c\), and on the selected kernel subsequence the following facts:
\[
 \begin{gathered}
 B_R=[-\pi R,\pi R]^3,\quad
 f_R(Q)=\frac{S_c(Q/R)}{(2\pi)^3\lambda_R}1_{B_R}(Q),\quad
 d\nu_R=f_R\,dQ,\quad m_R(p)=\int f_R(q,p)\,dq,\\
 \nu_R\ \xrightarrow{\rm vague}\ F(Q)\,dQ,\qquad
 m_R(p)\,dp\ \xrightarrow{\rm vague}\ m(p)\,dp,\qquad
 m(p)=\int F(q,p)\,dq .
 \end{gathered}\tag{MPC6}
\]
The second convergence is the independently proved **true** plane marginal statement HPC14. It is not obtained by projecting vague three-dimensional convergence through an unbounded normal direction. Both \(m\) and \(m_R\) are locally integrable; each \(m_R\) has finite total mass. The density \(F\) is nonnegative and continuous away from the origin. HPC16 proves essential-uniform convergence \(f_R\to F\) on compact unions of rectangles avoiding every coordinate plane. This is where the old actual lattice Fourier monotonicity, carefully passed to the critical free state in HPC, is used.

For the unchanged fixed source put
\[
 \Phi_R(Q)=R^{-3}\sum_x\varphi(x/R)e^{-iQ\cdot x/R}
          =\sum_{z\in\mathbb Z^3}\Phi(Q+2\pi Rz)
          \quad(Q\in B_R),
 \tag{MPC7}
\]
and extend it by zero outside \(B_R\). HPC18 and HPC36–38 prove its local uniform convergence to \(\Phi\) and, for every prescribed power \(N\),
\[
 \sup_{R\ge1}\int_{|Q|>L}
          (|\Phi_R|+|\Phi_R|^2)\,d\nu_R
 \le C_{\varphi,N}(1+L)^{-N}.
 \tag{MPC8}
\]
Consequently the finite measures \(|\Phi_R|^2\nu_R\) converge weakly, with total masses, to \(|\Phi|^2F\,dQ\). For the original Gaussian these are HPC19–23, with Gaussian tails. These are established source-tail inputs, not new estimates of this paper.

FPG supplies the continuum joint-plane Hilbert convention and, for the original Gaussian, a uniform two-sided residual bound for every fixed \(M,A\). Its frozen text historically marks UPF review pending. Here the exact FPG author object, complete independent FPG review, UPF author object and complete independent UPF review are separately bound. Their later completed reviews do not rewrite that historical sentence. Our new conclusion is the microscopic passage MPC4; neither the old continuum residual certificate nor HPC's single-plane theorem is claimed as new.

## 3. Exact matrix fibers include all microscopic coefficients

In the complexified spin linear space the isometry sends \(\sigma_x\) to \(e^{-ik\cdot x}\) in \(L^2(S_c\,d\bar k)\). After rescaling, the plane at height \(h_{j,R}\) contributes \(e_{j,R}(q)a_j(p)\), where
\[
 e_{j,R}(q)=e^{-iqs_{j,R}},\quad
 A_{R,jk}(p)=\int\overline{e_{j,R}}e_{k,R}f_R\,dq,\quad
 b_{R,j}(p)=\int\overline{e_{j,R}}\Phi_R f_R\,dq .
 \tag{MPC9}
\]
For a vector \(a\in\mathbb C^M\), \(a^*A_Ra\) is precisely the squared normal-fiber norm of \(\sum_j e_{j,R}a_j\), and \(a^*b_R\) is its source pairing. All diagonals of \(A_R\) equal \(m_R\), and \(\operatorname{tr}A_R=M m_R\).

For completeness, if a nonnegative integrable normal density has positive integral and the \(s_j\) are distinct, its exponential Gram matrix is positive definite. A vanishing quadratic form would make the entire exponential polynomial \(\sum_j a_je^{-iqs_j}\) vanish on a positive-Lebesgue-measure set. Its zeros then have an accumulation point, so it vanishes identically. Differentiating at zero through orders \(0,\ldots,M-1\) gives the nonsingular Vandermonde system in the distinct \(s_j\), hence \(a=0\). This applies to the actual finite-R fiber and to its normal-band restrictions whenever they have positive mass, without pointwise positivity of \(S_c\). A zero-mass fiber has zero vector and zero matrix. The same argument proves the assertion after MPC3.

The fiberwise projection is measurable and has squared norm \(b_R^*A_R^\dagger b_R\le e_{R,\varphi}(p)\), where \(e_{R,\varphi}=\int|\Phi_R|^2f_Rdq\). It belongs to the closed microscopic plane span, not just to an artificially enlarged measurable-coefficient space. Indeed take its measurable coefficient \(a_R=A_R^\dagger b_R\), equal to zero on zero fibers. Truncate on \(\{|a_R|\le N\}\). The resulting fiber function tends to the projection in full \(L^2\), dominated by its squared norm. Each truncated coefficient is in \(L^2(m_Rdp)\), since that measure is finite. Trigonometric polynomials are dense there; approximating every coordinate approximates the fiber function because
\[
 \left\|\sum_j e_{j,R}(a_j-c_j)\right\|_{\rm fiber}^2
       \le M m_R(p)\sum_j|a_j-c_j|^2 .
 \tag{MPC10}
\]
The transverse characters have frequencies \(i/R\), \(i\in\mathbb Z^2\), on the transverse torus of side \(2\pi R\); thus they correspond to actual lattice plane spins. Conversely each such plane spin lies in that fiber subspace. The exact all-coefficient identity is therefore
\[
 J_R:=\frac{\|\Pi_{\mathbf h,R}X_{R,\varphi}\|_2^2}
                       {R^3\lambda_R}
       =\int b_R^*A_R^\dagger b_R\,dp,\qquad
 0\le J_R\le\int|\Phi_R|^2d\nu_R .
 \tag{MPC11}
\]
The real spectral involution \(z(Q)\mapsto\overline{z(-Q)}\) preserves the plane span, fixes the real source, and commutes with projection. This proves equality with the real spin prediction energy, including signed nonsymmetric sources.

The identical coefficient argument in the continuum uses compact support and magnitude truncations, followed by density of \(C_c^\infty\) in \(L^2(mdp)\) on compact sets. It identifies the integral in MPC3 with the complete continuum plane span. The inverse transforms of these compact smooth momentum tests are Schwartz; conversely each Schwartz plane test is in the same span. FPG6–7 identify these actual trace variables and their covariance. Changing the simultaneous Fourier-sign convention changes no real covariance or Gaussian residual.

## 4. The true full matrix marginal and its normal tails

Before using a variational lower bound, the full off-diagonal marginal must be controlled. Let \(0\le\rho\in C_c^\infty(\mathbb R^2)\). The positive finite measures
\[
 d\mu_R^\rho(q,p)=\rho(p)d\nu_R(q,p),\qquad
 d\mu^\rho(q,p)=\rho(p)F(q,p)dq\,dp
 \tag{MPC12}
\]
converge vaguely by MPC6, and their total masses converge by the independent marginal convergence in MPC6. The limit has finite mass because \(m\) is locally integrable. Vague convergence plus convergence of total masses gives weak convergence of finite measures and tightness. Explicitly, a large compact box carrying all but an arbitrarily small amount of \(\mu^\rho\), followed by a compact continuous cutoff equal to one on that box, bounds the mass outside its support for all sufficiently large \(R\). In particular
\[
 \lim_{L\to\infty}\limsup_R
       \int_{|q|>L}\rho(p)f_R(q,p)\,dq\,dp=0 .
 \tag{MPC13}
\]
This is a full **unweighted normal** tail at each compact transverse cutoff, different from the source-weighted tail MPC8.

For a compact smooth transverse test \(a(p)\), choose \(\rho=1\) on its support. The factors \(e^{iq(s_{j,R}-s_{k,R})}\) are bounded by one and converge uniformly on compact \(Q\)-sets. MPC12–13 hence prove the actual matrix marginal limit
\[
 \int a(p)A_{R,jk}(p)\,dp
 \longrightarrow \int a(p)A_{\mathbf s,jk}(p)\,dp .
 \tag{MPC14}
\]
No high normal frequencies have been discarded in either matrix. Likewise compact convergence of the source and phases, together with MPC8, proves
\[
 \int a(p)b_{R,j}(p)\,dp
 \longrightarrow\int a(p)b_{\mathbf s,j}(p)\,dp .
 \tag{MPC15}
\]
Complex transverse tests are allowed by decomposing into real and imaginary parts. These statements prove the full joint covariance limits needed by fixed decoder vectors, rather than assume them from individual plane-energy convergence.

The variational principle now gives, for each \(a\in C_c^\infty(\mathbb R^2;\mathbb C^M)\),
\[
 \liminf_R J_R\ge
     2\operatorname{Re}\int a^*b_{\mathbf s}\,dp
                  -\int a^*A_{\mathbf s}a\,dp .
 \tag{MPC16}
\]
Its supremum is \(J_{\mathbf s,\varphi}\) by the complete continuum span just established. Symmetrization in the real spectral involution gives the same supremum for the real record. Thus \(\liminf_RJ_R\ge J_{\mathbf s,\varphi}\).

## 5. Truncated matrices give the required upper bound

Let \(I_n=[-n,-1/n]\cup[1/n,n]\), \(D_n=I_n^2\), and \(\Omega_n=I_n^3\), for integers \(n\ge2\). By the finite variance-measure convergence,
\[
 d_{R,n}^2:=\int_{\Omega_n^c}|\Phi_R|^2d\nu_R
       \longrightarrow d_n^2:=\int_{\Omega_n^c}|\Phi|^2F\,dQ,
 \qquad d_n\downarrow0 .
 \tag{MPC17}
\]
The union omits only coordinate planes, of zero spectral mass. The compact boundaries also have zero mass. Thus this controls both high frequencies and possible source-weighted concentration near the axes.

Truncate only the source to \(Z_{R,n}=\Phi_R1_{\Omega_n}\), retaining the original full plane record. For \(p\in D_n\), define the normal-band matrix and vector
\[
 A_{R,n,jk}=\int_{I_n}\overline{e_{j,R}}e_{k,R}f_Rdq,\qquad
 b_{R,n,j}=\int_{I_n}\overline{e_{j,R}}\Phi_R f_Rdq .
 \tag{MPC18}
\]
Write \(A_{\mathbf s,n},b_{\mathbf s,n}\) for the analogous limiting objects. The exact projected norm of the truncated source uses the **full** matrix \(A_R\). Since \(A_R\ge A_{R,n}\) in the Hermitian positive order, its inverse is no larger on a positive-mass band; on a zero band \(b_{R,n}=0\). Therefore
\[
 \begin{split}
 \sqrt{J_R}
 &\le\|\Pi_R Z_{R,n}\|+d_{R,n},\\
 \|\Pi_R Z_{R,n}\|^2
 &=\int_{D_n}b_{R,n}^*A_R^\dagger b_{R,n}\,dp\\
 &\le \int_{D_n}b_{R,n}^*A_{R,n}^\dagger b_{R,n}\,dp
       =:J^{\rm tr}_{R,n}.
 \end{split}\tag{MPC19}
\]
This is the correct larger upper bound obtained by discarding normal mass from the denominator matrix. It is not an equality between full and truncated observations.

Here is the needed bounded-band inverse argument, including degeneracy. At fixed \(n\), the density and source converge essential-uniformly on \(\Omega_n\); the moving phases also converge uniformly. Thus \(A_{R,n}\to A_{\mathbf s,n}\), \(b_{R,n}\to b_{\mathbf s,n}\), and
\(m_{R,n}:=\int_{I_n}f_Rdq\to m_n:=\int_{I_n}Fdq\) essential-uniformly on \(D_n\).

For each \(\varepsilon>0\), on the compact set of \(p\in D_n\) with \(m_n(p)\ge\varepsilon\), the limiting matrices have a uniform positive least eigenvalue. More generally this holds uniformly for \(\mathbf s\) in any compact bounded separated configuration set. To prove it, \(F\) is continuous on \(\Omega_n\), so the matrix depends continuously on \(p,\mathbf s\). A positive mass gives a positive-density normal interval (or directly the positive-measure argument of Section 3), and distinct exponential frequencies give positive definiteness. Compactness then makes the least eigenvalue positive uniformly on that set. If the set is empty there is nothing to invert there.

Uniform matrix and vector convergence consequently gives uniform convergence of their energy quotients on this set. On its complement, no inverse estimate is used. The projection inequality in the truncated fiber gives, with a fixed band source bound \(C_{\varphi,n}\),
\[
 0\le b_{R,n}^*A_{R,n}^\dagger b_{R,n}
       \le\int_{I_n}|\Phi_R|^2f_Rdq
       \le C_{\varphi,n}^2m_{R,n},
 \qquad
 0\le b_{\mathbf s,n}^*A_{\mathbf s,n}^\dagger b_{\mathbf s,n}
       \le C_{\varphi,n}^2m_n .
 \tag{MPC20}
\]
On \(m_n<\varepsilon\), both right sides are at most
\(C_{\varphi,n}^2(\varepsilon+o(1))\). Since \(D_n\) has finite area, let \(R\to\infty\) at fixed \(\varepsilon,n\), then \(\varepsilon\downarrow0\), to obtain
\[
 J^{\rm tr}_{R,n}\longrightarrow
 J_n:=\int_{D_n}b_{\mathbf s,n}^*
                     A_{\mathbf s,n}^\dagger b_{\mathbf s,n}\,dp .
 \tag{MPC21}
\]
No uniform full-spectrum eigenvalue bound or general continuity of a pseudoinverse is claimed. The scalar density shared by all exponential entries, together with separation, is essential to this argument.

For almost every \(p\), \(m(p)<\infty\) and \(e_\varphi(p)<\infty\). The entries of \(A_{\mathbf s,n}\) converge to those of \(A_{\mathbf s}\). The vector converges absolutely, since
\(\int|\Phi|F\,dq\le\sqrt{m e_\varphi}\). If \(m>0\), the full matrix is positive definite and eventually the truncated matrix is too, so its inverse converges. If \(m=0\), every vector and energy is zero. The integrands, extended by zero off \(D_n\), are dominated by \(e_\varphi(p)\) by MPC20. Dominated convergence gives \(J_n\to J_{\mathbf s,\varphi}\). Hence MPC17–21 imply
\[
 \limsup_R\sqrt{J_R}\le\sqrt{J_n}+d_n
 \quad\text{for each fixed }n,
 \qquad \limsup_RJ_R\le J_{\mathbf s,\varphi}.
 \tag{MPC22}
\]
Together with MPC16 and variance convergence this proves all of MPC4.

## 6. Gaussian floor, quantifiers and the remaining gap

For \(\varphi=w\), the continuum variance is the original \(v>0\), and the continuum residual in MPC4 is exactly \(v\,r_{\mathbf s}(\kappa)\) in FPG4. The complete trace space identification in Section 3 is what justifies this connection. FPG5 gives a common \(\epsilon_{M,A}>0\) with
\(\epsilon_{M,A}\le r_{\mathbf s}(\kappa)\le1-\epsilon_{M,A}\).

To prove MPC5, if an eventual uniform bound with \(c=\epsilon_{M,A}/2\) failed, choose failing SQ radii tending to infinity and failing allowed integer configurations. Their scaled positions lie in a compact set. Pass to a convergent labelled-position subsequence and then to an actual NKO kernel subsequence. The limiting positions retain separation at least \(d\). MPC4 forces the normalized microscopic residual to converge to \(r_{\mathbf s}(\kappa)\), contradicting the continuum bounds. There is no claim of an effective \(R_0\) or a useful rate in \(d,M,A\).

All microscopic whole-plane closures in this proof are taken in the already specified actual infinite-volume free state. Its spectral density and critical passage are the established HPC inputs. No artificial finite-volume current law, independent layer record, or replacement Ising measure is introduced. Finite-support plane predictors exhaust their true closed span; source tails are paid before removing each frequency cutoff. The proof applies to every moving integer-height sequence with the stated separated macroscopic limit, on a selected original SQ kernel subsequence. It is not a theorem for arbitrary off-SQ radii.

A finite fixed family of Schwartz targets has the corresponding Gram convergence by applying MPC4 to its fixed sums and differences. No uniform control over changing Schwartz classes, point targets or random coefficients is inferred. Even for the original Gaussian, the proved lower residual is a **linear** prediction floor. The full nonlinear conditional predictor may have more information. Coalescing limits can introduce nearly dependent exponential modes and are deliberately excluded from the bounded-band inverse passage; FPG's continuum treatment of coinciding planes does not remove this microscopic issue.

HPC owns the critical Fourier monotonicity passage, the independently controlled true plane marginal, and the complete source-tail inputs. The new steps here are the full joint matrix marginal with moving heights, all-coefficient fiber identification, positive-mass/zero-mass band inverse control, and the resulting separated finite-microscopic-plane continuity. UPF/FPG own their continuum residual certificates. No new probability floor for native information, defect lower bound, nonlinear trace-retention theorem or non-Gaussian conformal-limit theorem follows. The original research goal remains open.
