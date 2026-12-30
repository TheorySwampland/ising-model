# A matrix deletion clock and a linear heat-response certificate

**Review status:** passed the root's complete [independent non-author review](review-deletion-clock-bridge.md). The realized matrix jumps are not assumed PSD; original normalizers, full-lifetime constants, and the localized linear bound were checked separately.

Date: 2026-10-07, batch 8. Read checkpoint: [ebb004c0d9f62e2e27cd89c79249941493201241](https://github.com/TheorySwampland/ising-model/tree/ebb004c0d9f62e2e27cd89c79249941493201241). This note connects the new full-lifetime deletion clock and visit-conditioned loss identities to this unit's [original-source matrix and heat criterion](deletion-transfer.md). It proves a positive matrix compensator for the actual deletion history, a full-lifetime Hilbert–Schmidt estimate after spatial heat smoothing, and a **linear**, localized heat-gap lower certificate for the original fourth deficit. No positive critical heat gap or macroscopic deletion jump is established.

Individual deletion differences remain entrywise nonnegative but need not be positive semidefinite. Their conditional means are positive semidefinite. Keeping this distinction, and freezing the original source normalization throughout the history, is essential.

## 1. Pinned sources and the part independently reconstructed

The following six texts were read completely through the GitHub plugin at the checkpoint above. Their companion reviews are source records, not substitutes for the reconstruction below.

| Source | Blob |
|---|---|
| [Plain unit: deletion-variance-clock.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/deletion-variance-clock.md) | `b9e66583e6289859428f7bdceb3f924339802ef0` |
| [Plain unit: review-deletion-variance-clock.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-deletion-variance-clock.md) | `64c17c4d1ff8ba2bdffdd4f29c1cd979e9dac9b0` |
| [Unit 2: relative-deletion-defect.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/relative-deletion-defect.md) | `6febd0c7eb433a039d7cfc3addb35535e0b26015` |
| [Unit 2: relative-deletion-defect-review.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/relative-deletion-defect-review.md) | `dc858d173b9dd2998fe2063fdc73664816a13dad` |
| [Unit 2: visited-deletion-loss.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss.md) | `5643076271f091a8193151ca2ae1a05f827703af` |
| [Unit 2: visited-deletion-loss-review.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/visited-deletion-loss-review.md) | `960e68a101120ee0bda96261af24d00cc0a3dbf6` |

The clock's conditional-moment constants and maximal argument are reconstructed in §2. The visit exchange is reconstructed in §4. The relative-history theorem's magnetic comparison, changing variance denominator, and two sharpness examples were read; §8 identifies what they do and do not add here. Those source theorems retain their attribution. The new matrix and spatial deductions begin in §3.

## 2. The actual finite experiment and inherited scalar lifetime estimate

Let the original graph be a finite free zero-field pair ferromagnet, and let \(w\ge0\) be a nonzero finite source. At a remaining induced domain \(A_j\), select ordered marks with weights \(w_aw_bG_{A_j}(a,b)/V_j\), draw the sourced and vacuum currents, and delete their complete marked positive-support component. All multiplicities, repeated marks and surviving source coefficients are retained. Absorb at source extinction \(\tau\); then \(\tau\le n_w:=|\{x:w_x>0\}|\). Put
\[
 V_j=\mathbb E_{A_j}M_{w,A_j}^2,\quad
 D_j=-\kappa_{4,A_j}(M_{w,A_j}),\quad T_j=\kappa_{6,A_j}(M_{w,A_j}),
 \quad V=V_0,\quad \delta=D_0/(2V^2),
\]
\[
 v_j=V_j/V,\quad J_j=(V_j-V_{j+1})/V,\quad
 a_j=\mathbb E[J_j\mid\mathcal F_j]=D_j/(2VV_j).
 \tag{2.1}
\]
Divided expressions are zero after extinction. Ordinary GKS makes \(J_j\ge0\), and \(\sum_{j<\tau}J_j=1\).

The accepted complete-component exchange makes \(D_j\) a nonnegative supermartingale. The exact replica coefficient identity gives
\[
 \mathbb E[(V_j-V_{j+1})^2\mid\mathcal F_j]\le T_j/(12V_j).
\]
The positive-source Lee–Yang product gives \(D_j=12\sum r_k^2\), \(T_j=240\sum r_k^3\), hence
\[
 T_j\le\frac{10}{\sqrt3}D_j^{3/2},\qquad
 \mathbb E[(V_j-V_{j+1})^2\mid\mathcal F_j]
 \le\frac5{3\sqrt3}\sqrt{D_j}\,
             \mathbb E[V_j-V_{j+1}\mid\mathcal F_j].
 \tag{2.2}
\]
The finite positive-source product is the same valid Lee–Yang input used in [gaussian-detection-repair.md](gaussian-detection-repair.md); no actual-spectator higher-moment inequality is used.

For clarity, the lifetime integration has no small-variance cutoff. If \(H=\max_{j\le n_w}D_j\), predictability first gives
\[
 \mathbb E\sum_{j<\tau}J_j^2
 \le\frac5{3\sqrt3 V}
      \mathbb E\sum_{j<\tau}\sqrt{D_j}J_j
 \le\frac5{3\sqrt3 V}\mathbb E\sqrt H.
\]
The supermartingale maximal bound and layer cake give
\(\mathbb E\sqrt H\le\int_0^\infty\min(1,D_0/t^2)dt=2\sqrt{D_0}\). Thus, writing \(c_0=5\sqrt2/(3\sqrt3)\),
\[
 \boxed{\quad
 \mathbb E\sum_{j<\tau}J_j^2\le2c_0\sqrt\delta.
 \quad}
 \tag{2.3}
\]
This is the peer's lifetime estimate, independently reconstructed from its exact inputs. The intermediate maximum is introduced only after conditional expectation; it is not treated as predictable. The same source also proves \(\mathbb E(1-v_m)\le\min(1,2m\delta)\).

## 3. A positive matrix compensator in the original normalization

All matrices now have the fixed index set \(S=\{x:w_x>0\}\). Covariances on a remainder are zero-extended on removed coordinates, including their diagonal. Define
\[
 F_{j,x}=\sum_yG_{A_j}(x,y)w_y,\qquad F_x=F_{0,x}>0,
 \quad \mathsf D=\operatorname{diag}\sqrt{w_x/F_x},
 \quad \psi_x=\sqrt{w_xF_x/V},
\]
\[
 B_j=\mathsf D G_{A_j}\mathsf D,
 \quad R_j=B_j-B_{j+1},\quad
 S_j=\mathbb E[R_j\mid\mathcal F_j],\quad
 \mathcal C_k=\sum_{j<k}S_j.
 \tag{3.1}
\]
The diagonal matrix \(\mathsf D\) and vector \(\psi\) are frozen at time zero. At extinction \(B_j=R_j=S_j=0\). We use \(S_j\) for a matrix drift, not a random vertex set.

**Theorem 1.** In this exact experiment,
\[
 \|\psi\|_2=1,\quad B_0\psi=\psi,\quad
 0\preceq B_j\preceq I,\quad R_j(x,y)\ge0,
 \quad S_j\succeq0,
 \tag{3.2}
\]
\[
 \psi^TB_j\psi=v_j,\qquad
 \psi^TR_j\psi=J_j,\qquad \psi^TS_j\psi=a_j,
 \tag{3.3}
\]
and
\[
 \boxed{\quad
 v_j\le\operatorname{Tr}S_j\le\mathbf1_{\{j<\tau\}},
 \quad B_k+\mathcal C_k\text{ is a positive-matrix martingale},
 \quad\mathbb E\mathcal C_\tau=B_0.
 \quad}
 \tag{3.4}
\]
In particular, with \(r_w=\operatorname{Tr}B_0=\sum_xw_x/F_x\),
\[
 \mathbb E\sum_{j<\tau}v_j\le r_w\le\mathbb E\tau.
 \tag{3.5}
\]

**Proof.** Positive source contraction gives the norm and eigenvector assertions. The nonnegative symmetric matrix \(B_0\) is a contraction: for every real vector \(z\),
\[
 |z^TB_0z|\le\frac12\sum_{x,y}B_0(x,y)
       \left(z_x^2\frac{\psi_y}{\psi_x}
             +z_y^2\frac{\psi_x}{\psi_y}\right)=\|z\|_2^2.
\]
The covariance matrix \(B_j\) is positive semidefinite, and GKS gives \(0\le B_j(x,y)\le B_0(x,y)\) entrywise. The same calculation proves \(B_j\preceq I\). GKS also gives the entrywise assertion for \(R_j\). None of these observations makes \(R_j\) positive semidefinite or compares \(B_j\) and \(B_{j+1}\) in Loewner order.

Conditional on \(\mathcal F_j\), the annealed deletion identity and the DSS Hessian argument, as reconstructed in [deletion-transfer.md, §1](deletion-transfer.md), give
\[
 S_j=\mathsf D L_j\mathsf D,\qquad
 L_j(x,y)=-\frac{\kappa_{4,A_j}(M_{w,A_j},M_{w,A_j},\sigma_x,\sigma_y)}{2V_j}
 \succeq0,
\]
\[
 L_j(x,x)=F_{j,x}^2/V_j.
 \tag{3.6}
\]
Removed coordinates are zero. Since \(\mathsf D\psi=w/\sqrt V\), (3.3) follows. Also
\[
 \operatorname{Tr}S_j
 =\frac1{V_j}\sum_x\frac{w_xF_{j,x}^2}{F_x}.
 \tag{3.7}
\]
The upper bound uses \(F_{j,x}\le F_x\). Weighted Cauchy–Schwarz gives
\[
 \sum_x\frac{w_xF_{j,x}^2}{F_x}
 \ge\frac{(\sum_xw_xF_{j,x})^2}{\sum_xw_xF_x}
 =V_j^2/V,
\]
which proves the lower bound. The conditional drift definition proves the matrix martingale assertion. Its positivity comes from \(B_k\succeq0\) and every \(S_j\succeq0\). Since \(\tau\le n_w\) and \(B_\tau=0\), finite optional stopping gives the terminal identity. Taking traces proves (3.5). \(\square\)

An exact comparison with the normalized density matrix in a remainder is useful. On its surviving source coordinates, let
\(\mathsf D_j=\operatorname{diag}\sqrt{w_x/F_{j,x}}\),
\(A_j^{\rm nat}=\mathsf D_jL_j\mathsf D_j\). Then
\[
 S_j=\operatorname{diag}\sqrt{F_j/F_0}\;
 A_j^{\rm nat}\;\operatorname{diag}\sqrt{F_j/F_0},
 \quad \operatorname{Tr}A_j^{\rm nat}=1,
 \quad \operatorname{Tr}\big[(A_j^{\rm nat})^2\big]\le D_j/(2V_j^2).
 \tag{3.8}
\]
This formula separates the changing native density matrix from the fixed original compensator. At time zero, \(S_0\) is exactly the matrix called \(A\) in deletion-transfer.

## 4. What the visit exchange adds to the matrix picture

For one deletion write \(R=B_0-B_1\), \(J=\psi^TR\psi\), \(Z=\operatorname{Tr}R\), and \(r_x=F_{1,x}/F_x\). Then
\[
 Z=\sum_{x\in K}\frac{w_x}{F_x},\qquad
 (R\psi)_x=\psi_x(1-r_x),\qquad
 \mathbb EZ=1,\quad\mathbb EJ=\delta.
 \tag{4.1}
\]
The peer's accepted two-component subprobability is symmetric under exchanging its two disjoint components. Integrating the visit of \(x\) before and after this exchange, and using the exact one-visit probability \(F_x^2/V\), gives
\[
 \mathbb E[\mathbf1_{\{x\in K\}}V_1]=\mathbb E F_{1,x}^2.
 \tag{4.2}
\]
The acceptance weight is \(V_1/V\), so it vanishes at extinction; it has not been replaced by a freshly normalized probability law. Define
\(m_x=(L_0w)_x/F_x\). The annealed covariance identity gives \(\mathbb Er_x=1-m_x\), while (4.2) gives
\(\mathbb E[J\mid x\in K]=1-\mathbb Er_x^2\).
Multiply by \(\psi_x^2=w_xF_x/V\) and sum. This reconstructs the peer's weighted visit identity in the following matrix form:
\[
 \boxed{\quad
 \mathbb E\|R\psi\|_2^2+\mathbb E[(\psi^TR\psi)\operatorname{Tr}R]
 =2\psi^TS_0\psi=2\delta.
 \quad}
 \tag{4.3}
\]
Since \(0\le r_x\le1\), \(r_x=0\) on a visit, and \(\sum_x\psi_x^2m_x=\delta\), the same calculation gives
\[
 \delta^2\le\mathbb E\|R\psi\|_2^2\le\delta,
 \qquad
 \delta\le\mathbb E[JZ]\le2\delta-\delta^2,
 \quad \operatorname{Cov}(J,Z)=\delta-\mathbb E\|R\psi\|_2^2\ge0.
 \tag{4.4}
\]
The upper bound on \(\mathbb E\|R\psi\|^2\) is equivalent to \(\mathbb E[JZ]\ge\delta\), which follows from \(r_x^2\le r_x\). The lower bound follows from Jensen and \(\psi^TS_0\psi=\delta\). This is a matrix interpretation of the credited visit theorem, not a new claim that visit bias or trace bias forces a large variance jump. In particular the trace coordinate of the matrix clock has mean increment one initially, while its source coordinate has mean increment \(\delta\).

## 5. A general smoothing theorem over the entire lifetime

Let \(P\) be any deterministic matrix on the original source coordinates satisfying
\[
 P\succeq0,\qquad 0\le P(x,y)\le K\psi_x\psi_y
 \quad\text{for all }x,y,
 \tag{5.1}
\]
where \(K<\infty\). The matrix is held fixed throughout the actual deletion history. Set
\[
 \widehat R_j=P^{1/2}R_jP^{1/2},\quad
 \widehat S_j=P^{1/2}S_jP^{1/2},\quad
 \mathcal Z_k=P^{1/2}(B_0-B_k-\mathcal C_k)P^{1/2}.
 \tag{5.2}
\]
The matrices \(\widehat R_j\) may be indefinite. Nevertheless entrywise nonnegativity before smoothing gives the deterministic inequalities
\[
 0\le\operatorname{Tr}\widehat R_j\le KJ_j,
 \qquad \|\widehat R_j\|_{\rm HS}^2
 =\operatorname{Tr}(PR_jPR_j)\le K^2J_j^2.
 \tag{5.3}
\]
For the second inequality expand the trace as a four-index sum. Every factor \(P_{ab},(R_j)_{bc},P_{cd},(R_j)_{da}\) is nonnegative. Replacing the two \(P\) entries by (5.1) leaves exactly \(K^2(\psi^TR_j\psi)^2\). This does not require a sign for the eigenvalues of \(R_j\).

**Theorem 2.** With \(c_0\) from (2.3),
\[
 \boxed{\quad
 \mathbb E\sum_{j<\tau}\|\widehat R_j\|_{\rm HS}^2
 \le2c_0K^2\sqrt\delta,
 \qquad
 \mathbb E\max_{k\le\tau}\|\mathcal Z_k\|_{\rm HS}^2
 \le8c_0K^2\sqrt\delta.
 \quad}
 \tag{5.4}
\]
Indeed \(\mathcal Z\) is a martingale in the finite-dimensional real Hilbert space of symmetric matrices. Conditional centering reduces its squared Hilbert–Schmidt increment in expectation. Martingale orthogonality, (5.3) and (2.3) bound its terminal second moment by \(2c_0K^2\sqrt\delta\). Doob's Hilbert-space \(L^2\) inequality supplies the factor four. There is no dimension-dependent factor and no bound on the number of deletions in (5.4), beyond using the finite source-count bound to justify stopping.

Consequently, if a smoothed covariance jump of Hilbert–Schmidt size at least \(\epsilon\) occurs somewhere in the lifetime with probability \(p\),
\[
 \boxed{\quad \delta\ge\frac{27}{200}\frac{\epsilon^4p^2}{K^4}.\quad}
 \tag{5.5}
\]
This follows either from (5.3) and the peer's original-variance jump certificate or from (5.4) and Markov. At extinction, (5.4) controls the difference between the accumulated positive matrix compensator and the original smoothed covariance \(P^{1/2}B_0P^{1/2}\). It describes a matrix-valued predictable clock, not a deterministic evolution in deletion count.

There is also an elementary finite-count stability estimate, valid pathwise:
\[
 \|P^{1/2}(B_0-B_m)P^{1/2}\|_{\rm HS}
 \le K\sum_{j<m}J_j=K(1-v_m).
 \tag{5.6}
\]
Thus its expectation is at most \(K\min(1,2m\delta)\). This absolute stability has the inherited \(m\delta\) horizon; it does not upgrade relative stability of \(D_j/D_0\) beyond the different horizon in the peer relative theorem.

## 6. Actual lattice heat tests with constants independent of source scale

Return to the prescribed infinite critical free state and \(w_{N,x}=g(x/N)^2\), with fixed nonzero nonnegative \(g\in C_c^\infty\). All assertions use \(N\ge N_g\) sufficiently large that this source and the auxiliary sources below are nonzero. Let \(H_N=N^2\Delta_{\Lambda_N}^{\rm D}\) be the same physical-scale auxiliary Dirichlet box as in deletion-transfer. The original Ising state is not replaced by the Dirichlet-box Ising model.

Choose \(0\le\chi\le1\), smooth, compactly supported, nonzero, with a fixed positive margin inside a cube where \(g\ge c>0\). Write \(\chi_N(x)=\chi(x/N)\), and restrict the matrix
\[
 P_{N,t}=\operatorname{diag}(\chi_N)e^{-tH_N}
                  \operatorname{diag}(\chi_N),\qquad0<t\le1,
 \tag{6.1}
\]
to the original positive source coordinates. Then
\[
 \boxed{\quad
 0\le P_{N,t}(x,y)\le C_{g,\chi}t^{-3/2}\psi_{N,x}\psi_{N,y}.
 \quad}
 \tag{6.2}
\]
Here are complete reasons for uniformity. For \(x\in\operatorname{supp}\chi_N\), the positive plateau contains a cube of radius \(rN\) around \(x\), so
\(F_{N,x}\ge c_g\chi_{rN}^{\rm sus}\), where \(\chi_R^{\rm sus}=\sum_{|z|_\infty\le R}G(z)\). Fixed-factor susceptibility comparison gives \(\chi_{rN}^{\rm sus}\ge c_r\chi_N^{\rm sus}\). This comparison needs no power law: the cube-overlap formula gives \(2^{-6}n^3\chi_n^{\rm sus}\le\Gamma_n^2\le n^3\chi_n^{\rm sus}\); a finite cube cover and the \(L^2\) triangle inequality compare \(\Gamma_N\) with \(\Gamma_{\lfloor rN\rfloor}\). The compact-source cube bound gives \(V_N\le C_gN^3\chi_N^{\rm sus}\). Since \(w_N\ge c_g\) on the cutoff support, these estimates imply
\[
 \psi_{N,x}^2=w_{N,x}F_{N,x}/V_N\ge c_{g,\chi}N^{-3}.
 \tag{6.3}
\]
These elementary bounds are also used in the compact-plateau part of the new visited-loss note; no fourth-root defect-norm comparison is needed here.

The killed heat kernel is bounded by the whole-lattice kernel. Its Fourier formula and \(\sin(|p_i|/2)\ge |p_i|/\pi\) on \([-\pi,\pi]\) give
\[
 0\le e^{-tH_N}(x,y)
 \le\frac1{(2\pi)^3}\int_{[-\pi,\pi]^3}
           e^{-4N^2t\sum_i\sin^2(p_i/2)}\,dp
 \le C N^{-3}t^{-3/2}.
 \tag{6.4}
\]
The bound remains true when \(N^2t<1\), because its right side is then at least a fixed constant. Combining (6.3)–(6.4), and noting that \(P_{N,t}\) vanishes outside the cutoff support, proves (6.2). Thus (5.4) applies with \(K=C_{g,\chi}t^{-3/2}\), uniformly in \(N\) at each fixed physical heat time.

An alternative which needs no plateau lower bound is the test
\[
 P_{N,t}^{\rm wt}=N^3\operatorname{diag}(\psi_N)e^{-tH_N}
                           \operatorname{diag}(\psi_N).
 \tag{6.5}
\]
Equation (6.4) directly gives (5.1) with \(K=Ct^{-3/2}\). This test retains all original source coordinates and their exact weights. It is a different test from the unweighted heat trace of deletion-transfer; no equality between them is asserted.

## 7. A linear original-source heat-gap certificate

Use the cutoff heat test (6.1), the time-zero density \(A_N=S_0\) of deletion-transfer, and its original even response
\[
 \eta_N(x,y)=\frac{\operatorname{Cov}(M_N^2,\sigma_x\sigma_y)}{F_{N,x}F_{N,y}},
 \quad u_{N,x}=\sqrt{w_{N,x}F_{N,x}},\quad
 \mu_{N,\chi}=\frac{\|\chi_Nu_N\|_2^2}{V_N}.
\]
Define
\[
 b_{N,\chi}(t)=\frac{\langle\chi_Nu_N,e^{-tH_N}\chi_Nu_N\rangle}{V_N},
\]
\[
 \mathcal F_{N,\chi}(t)=\frac1{V_N}\sum_{x,y}
 \chi_N(x)\chi_N(y)e^{-tH_N}(x,y)u_{N,x}u_{N,y}\eta_N(x,y).
 \tag{7.1}
\]
The exact matrix cumulant decomposition from deletion-transfer gives
\[
 h_{N,\chi}(t):=\operatorname{Tr}(P_{N,t}A_N)
 =b_{N,\chi}(t)-\tfrac12\mathcal F_{N,\chi}(t)\ge0.
 \tag{7.2}
\]
Its entries are nonnegative and \(\psi_N^TA_N\psi_N=\delta_N\). Applying (6.2) entrywise therefore improves the localized heat bound from square-root to linear dependence on the deficit:
\[
 \boxed{\quad 0\le h_{N,\chi}(t)
       \le C_{g,\chi}t^{-3/2}\delta_N.\quad}
 \tag{7.3}
\]
This step uses original-source weights, not merely \(\operatorname{Tr}A_N^2\le\delta_N\). The localization and its plateau hypothesis are explicit; it is not a claim that an uncut heat kernel is dominated by \(\psi\psi^T\) at arbitrarily small source coefficients.

The geometric estimate in deletion-transfer §4 also controls \(\chi_Nu_N\): expanding one nearest-neighbor difference of this product and using \(\|\nabla\chi_N\|_\infty\le C_\chi/N\) gives
\[
 \frac{\langle\chi_Nu_N,H_N\chi_Nu_N\rangle}{V_N}\le C'_{g,\chi}.
\]
Furthermore \(\mu_{N,\chi}\ge\operatorname{Var}(M_N(\chi^2g^2))/V_N\ge c_{g,\chi}>0\), because \(0\le\chi^2g^2\le g^2\), the covariance is entrywise positive, and both are fixed nonzero positive smooth probes. Thus
\[
 c_{g,\chi}\le\mu_{N,\chi}\le1,\qquad
 b_{N,\chi}(t)\ge\mu_{N,\chi}-C'_{g,\chi}t.
\]
Combining these facts gives the new certificate
\[
 \boxed{\quad
 \delta_N\ge c'_{g,\chi}t^{3/2}
 \big[\mu_{N,\chi}-C'_{g,\chi}t
                    -\tfrac12\mathcal F_{N,\chi}(t)\big]_+,
 \qquad0<t\le1.
 \quad}
 \tag{7.4}
\]
The bracket occurs to the first power. A uniform strictly positive localized bracket at one fixed heat time would suffice for all block-variance tangents to be non-Gaussian; a bound along an unbounded subsequence would suffice for at least one. These consequences use the already proved positive-probe variance comparison and moment convergence, with their original quantifiers.

If instead \(\delta_{N_j}\to0\), (7.3) gives the more precise localized saturation rate
\[
 0\le2b_{N_j,\chi}(t)-\mathcal F_{N_j,\chi}(t)
 \le2C_{g,\chi}t^{-3/2}\delta_{N_j}.
 \tag{7.5}
\]
Consequently the two ordered limits of \(\mathcal F_{N_j,\chi}(t)/\mu_{N_j,\chi}\), first \(j\to\infty\) through either liminf or limsup and then \(t\downarrow0\), both equal two. For each fixed \(N\), the same ratio tends to zero as \(t\downarrow0\), since \(\eta_N(x,x)=0\). This strengthens the quantitative heat saturation estimate, while preserving the earlier noncommuting-limits obstruction. It does not prove the positive bracket.

## 8. Ordered critical passage and what is still not supplied

The matrix-clock experiment is finite. For the actual critical conclusions, first fix \(N\), use the finite source \(w_N\), and exhaust genuine free outer boxes at \(\beta_c\). All original finite matrices and normalizers converge through spin moments. On the cutoff support the limiting \(F_{N,x}\) are positive, so for all sufficiently large outer boxes their \(\psi_x^2\) satisfy (6.3) with a uniformly reduced constant. The lifetime is bounded by the same finite \(n_{w_N}\), regardless of the outer box. Equations (5.4)–(5.6) therefore pass as finite-box limsup bounds; only afterward may \(N\) vary. No unique infinite deletion-history law is claimed. The static infinite-state bound (7.4) follows directly from moments and needs no such history limit.

The relative-defect theorem supplies \(D_j/D_0\to1\), and also relative stability of \(D_j/(2V_j^2)\), through deterministic horizons with \(mT_0/(D_0V_0)\to0\); \(m\sqrt\delta\to0\) suffices. It does not give this relative control throughout the lifetime. The new matrix compensator sums positive drifts to the original covariance in expectation, but may do so through many small drifts. Replacing those drifts by time-zero matrices or replacing their changing source denominators by \(V_0\) would invalidate the argument.

The visited-loss theorem gives \(m_N(x)\le C\delta_N\) on a Gaussian core, or on an inner compact-source plateau with its stated defect-norm input. Even this improved endpoint bound does not control the pair metric \(\eta_N(x,y)\) as \(|x-y|/N\downarrow0\). It is a contraction against the observing source, not a positive fusion exponent. Its exact loss-weighted exceptional event \(\{\delta Z<a\ell\}\) remains uncontrolled, and the distinct quartic-component term in \(T/(DV)\) remains present. Neither the new trace identity (4.3) nor the matrix clock removes those terms.

The peer's flat-source star example has zero endpoint Schur forcing even at later history times, but growing degree and vanishing couplings. It blocks a proposed universal implication from those two properties; it is not a critical cubic counterexample. No further graph example is added here. The useful new information for the actual lattice is instead (3.4), (5.4), and (7.4): a positive matrix decomposition over the genuine lifetime, spatially smoothed covariance-clock control with original normalization, and a stronger localized heat-response certificate. A positive critical gap, fixed pure-power normalization, uniqueness of the field limit and full conformal covariance remain unproved.
