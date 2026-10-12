# A signed product-covariance obstruction in the original critical state

Unit **Ising 3.3.7**; batch **020**; 2026-10-12 UTC.
Author: **audit_response**. Mathematical contributors: **audit_response** and **root / Lacia**.
**Author manuscript v1; complete noncontributor review pending. The complete original problem remains OPEN.**

## 1. The precise comparison that fails

Keep the prescribed zero-field nearest-neighbor critical free state \(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\), with \(0<\beta_c<\infty\). Use the physical site reflection
\[
 P=\{x_1=0\},\qquad H=\{x_1>0\},\qquad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\qquad
 q_x=\frac{\sigma_x-\sigma_{\theta x}}2,\quad
 r_x=\frac{\sigma_x+\sigma_{\theta x}}2 .
 \tag{FPO1}
\]
Thus \(r\) is the variable called \(t\) in [CC](conditional-cumulant.md). These are two sectors of **one physical configuration**. In particular, \(q_xr_x=0\) pointwise.

For upper vertices \(x_1,\ldots,x_m\) and \(y_1,\ldots,y_n\), put
\[
 K^q_{ik}=E_\mu(q_{x_i}q_{x_k}),\qquad
 K^r_{jl}=E_\mu(r_{y_j}r_{y_l}),\qquad
 Z(H)=\sum_{i,j}H_{ij}q_{x_i}r_{y_j},
 \tag{FPO2}
\]
where \(H\) is an arbitrary real \(m\)-by-\(n\) matrix. Reflection changes the sign of \(q\) and preserves \(r\), so
\[
 E_\mu(q_{x_i}r_{y_j})=0,\qquad E_\mu Z(H)=0.
 \tag{FPO3}
\]
Both sectors are centered by global spin flip. Define the nonnegative covariance reference
\[
 \mathcal I(H)=
 \sum_{i,j,k,l}H_{ij}H_{kl}K^q_{ik}K^r_{jl}
 =\operatorname{tr}(H^{\mathsf T}K^qH K^r).
 \tag{FPO4}
\]
It is the variance of the same bilinear form in two **independent** centered vectors having covariance matrices \(K^q,K^r\), for example independent Gaussian vectors. It does not assert independence of the physical \(q,r\).

**Theorem FPO-A.** There are two upper vertices in the original critical state, and a real \(2\)-by-\(2\) matrix \(H\), for which
\[
 E_\mu Z(H)^2>\mathcal I(H).
 \tag{FPO5}
\]
Consequently \(\operatorname{Cov}_\mu(q\otimes r)\preceq K^q\otimes K^r\), with the paired-index convention in FPO4, is false in this model. The counterexample below uses a fixed matrix and two tangential nearest neighbors at every sufficiently large **finite integer** height above the plane. It needs no H2, exponent hypothesis, scaling limit, or Gaussian premise.

The assertion concerns the comparison with **constant one** for all signed matrices. It does not exclude an estimate with a larger constant, another norm, a restricted matrix class, or a special family of kernels that occurs in a legitimate collision estimate.

## 2. The valid positive-coefficient statement

The classical folded-domain mechanism in CC does give, for any upper vertices \(x,z,y,w\),
\[
 0\le E_\mu(q_xq_zr_yr_w)
 \le E_\mu(q_xq_z)\,E_\mu(r_yr_w).
 \tag{FPO6}
\]
This includes repeated vertices. Here is the required scope and passage, rather than a signed extension of a pointwise inequality.

In a finite reflection-symmetric free box, condition on the actual disagreement set \(D=\{x:q_x\ne0\}\). CC5–CC9 give independent zero-field sign laws on \(D\) and \((H_\Lambda\setminus D)\cup P_\Lambda\), and an FKG law \(\rho_\Lambda\) for \(D\). The upper and upper-to-plane agreement couplings are \(2\beta_c\), while plane edges have coupling \(\beta_c\). Define
\[
 F_{xz}(D)=E(q_xq_z\mid D),\qquad
 J_{yw}(D)=E(r_yr_w\mid D).
 \tag{FPO7}
\]
The first function is nonnegative and increasing in \(D\); the second is nonnegative and decreasing. GKS domain monotonicity proves this for active vertices, and the zero value at an absent vertex preserves it. In particular \(F_{xx}=\mathbf1_{\{x\in D\}}\) and \(J_{yy}=\mathbf1_{\{y\notin D\}}\), rather than constant diagonal correlations. Conditional independence and FKG give
\[
 E(F_{xz}J_{yw})\le E F_{xz}\,E J_{yw}.
\]
At fixed four vertices, the free-box cylinder limit gives FPO6 in \(\mu\). No exchange with a moving mesh or with a conditional tail field is involved.

Multiplying FPO6 by \(H_{ij}H_{kl}\) and summing is justified when \(H\) is entrywise nonnegative (also when all entries have the same sign). It yields \(E Z(H)^2\le\mathcal I(H)\) in that class. For a signed \(H\), some coefficient products are negative, so this multiplication does not preserve the inequality. FPO-A shows that the missing matrix order cannot be supplied merely by reflection and the original critical model.

## 3. Qualitative separation of two fixed physical cylinders

We use the established original-model input recorded as [FE4](folded-boundary-exhaustion.md):
\[
 m_{\Omega_n}^{+}(z):=
 \langle\sigma_z\rangle^{+}_{\Omega_n,\beta_c}
 \longrightarrow0
 \quad\text{for every fixed }z,\qquad
 \Omega_n=[-n,n]^3\cap\mathbb Z^3.
 \tag{FPO8}
\]
Its source is Aizenman–Duminil-Copin–Sidoravicius, Theorem 1.2 and Corollaries 1.4–1.5, as adopted with its precise scope in FE. No rate is used.

For completeness, this input implies uniqueness of the original physical Gibbs state. The plus and minus extremal Gibbs states admit a monotone coupling. At any site their disagreement probability is half their difference of spin means, namely the limiting plus magnetization, which is zero by FPO8. A countable union shows the two configurations agree everywhere almost surely. Every original Gibbs state lies between these extremes by its finite-set DLR kernels and ferromagnetic boundary comparison. Hence \(\mu\) is unique. Translation, reflection, coordinate symmetries and global spin flip preserve its specification, and therefore preserve \(\mu\).

The following elementary DLR consequence pays the cylinder-clustering step used below. Let \(V\) be a finite physical cube, and \(F\) a real function of spins in a finite \(S\subset V\). Let
\[
 \alpha_z(F)=
 \sup_{\substack{\eta,\eta'\in\{-1,1\}^{S}\\
                 \eta_v=\eta'_v\ (v\ne z)}}
          |F(\eta)-F(\eta')| .
\]
Couple the finite-volume laws with any two exterior conditions between their plus and minus laws, using the standard common-update monotone heat-bath coupling. A discrepancy at \(z\) between the two middle configurations is possible only if the extreme configurations differ there. This has probability \(m_V^+(z)\), by spin flip. A telescoping spin-flip bound therefore gives
\[
 \sup_{\omega,\omega'}
 \big|\gamma_V^\omega(F)-\gamma_V^{\omega'}(F)\big|
 \le \sum_{z\in S}\alpha_z(F)m_V^+(z).
 \tag{FPO9}
\]
Here \(\gamma_V^\omega\) is the ordinary physical finite-volume Gibbs kernel; the external configuration determines only its finite boundary. This coupling is a proof about finite Gibbs laws, not a simulation.

If \(G\) is any bounded function of spins outside \(V\), DLR and FPO9 imply
\[
 |\operatorname{Cov}_\mu(F,G)|
 \le \|G\|_\infty\sum_{z\in S}\alpha_z(F)m_V^+(z).
 \tag{FPO10}
\]
Indeed \(E(F\mid\sigma_{V^c})\) lies in the expectation interval of those boundary kernels; so does its mean \(E F\). Their difference is bounded by that interval's length. Multiply it by \(G\) and take expectation.

For \(R\ge4\), set
\[
 a_R=(R,0,0),\qquad b_R=(R,1,0),\qquad
 V_R=a_R+\Omega_{\lfloor R/2\rfloor}.
 \tag{FPO11}
\]
The upper pair is inside \(V_R\), and its reflected pair is outside. Apply FPO10 to arbitrary functions of the two respective pairs. Translation of the finite-volume Hamiltonian identifies the two magnetizations on its right side with \(m^+_{\Omega_{\lfloor R/2\rfloor}}(0)\) and \(m^+_{\Omega_{\lfloor R/2\rfloor}}(e_2)\), both tending to zero by FPO8. Thus the two fixed-size spin pairs become independent in distribution as \(R\to\infty\). This is a consequence of the displayed DLR estimate, not an assumed quantitative critical mixing bound.

In particular, with \(g=E_\mu(\sigma_0\sigma_{e_2})\),
\[
 E_\mu(\sigma_{x}\sigma_{\theta y})\longrightarrow0
 \quad(x,y\in\{a_R,b_R\}),\qquad
 c_R:=E_\mu(\sigma_{a_R}\sigma_{b_R}
                 \sigma_{\theta a_R}\sigma_{\theta b_R})
 \longrightarrow g^2 .
 \tag{FPO12}
\]
All statements here are already in the original infinite state before \(R\) increases. There is no simultaneous volume-and-distance limit.

## 4. The full two-site covariance forms and the strict counterexample

The constant \(g\) is strictly between zero and one. GKS comparison with the isolated edge, followed by the free-volume limit, gives \(g\ge\tanh\beta_c>0\). The one-site physical conditional probability of either spin sign is at least
\[
 \varepsilon_{\rm phys}=(1+e^{12\beta_c})^{-1}>0.
\]
Conditioning on every spin except at \(0\), the neighbor \(\sigma_{e_2}\) is fixed and the opposite sign at \(0\) still has probability at least \(\varepsilon_{\rm phys}\). Therefore
\[
 0<\tanh\beta_c\le g\le1-2\varepsilon_{\rm phys}<1 .
 \tag{FPO13}
\]
This uses only the six physical neighbors and finite \(\beta_c\), with no numerical estimate of it.

Use \(x_1=y_1=a_R,\ x_2=y_2=b_R\) in FPO2. Write
\[
 A=\begin{pmatrix}1&g\\g&1\end{pmatrix},\qquad
 (X_R)_{ij}=E_\mu(\sigma_{x_i}\sigma_{\theta x_j}).
\]
Reflection makes \(X_R\) symmetric, and the reflected within-half covariance equals \(A\). Direct expansion gives the exact matrices
\[
 K^q_R=\tfrac12(A-X_R),\qquad
 K^r_R=\tfrac12(A+X_R),\qquad X_R\longrightarrow0.
 \tag{FPO14}
\]
For a completely arbitrary real matrix
\(H=\begin{pmatrix}h_{11}&h_{12}\\h_{21}&h_{22}\end{pmatrix}\),
the **actual** variance has the especially simple exact expression
\[
 E_\mu Z_R(H)^2
 =\frac{1-c_R}{4}\,(h_{12}^2+h_{21}^2).
 \tag{FPO15}
\]
To verify it, \(q_{a_R}r_{a_R}=q_{b_R}r_{b_R}=0\), and
\((q_{a_R}r_{b_R})(q_{b_R}r_{a_R})=0\) pointwise. Further,
\[
 E_\mu(q_{a_R}^2r_{b_R}^2)
 =\tfrac14 E_\mu[(1-\sigma_{a_R}\sigma_{\theta a_R})
                      (1+\sigma_{b_R}\sigma_{\theta b_R})]
 =\tfrac14(1-c_R).
\]
The two single reflection-pair expectations cancel by tangential translation invariance. Interchanging \(a_R,b_R\) gives the other square. All bilinear means are zero by FPO3. Equivalently, in the ordered basis \((11,12,21,22)\), the actual covariance of \(q\otimes r\) is
\(\operatorname{diag}(0,(1-c_R)/4,(1-c_R)/4,0)\).

The independent covariance reference is the different form
\[
 \mathcal I_R(H)=\tfrac14
       \operatorname{tr}\!\left(H^{\mathsf T}(A-X_R)H(A+X_R)\right)
 \longrightarrow \tfrac14\operatorname{tr}(H^{\mathsf T}AHA).
 \tag{FPO16}
\]
For clarity, four times this limiting reference equals
\[
 h_{11}^2+h_{12}^2+h_{21}^2+h_{22}^2
 +2g(h_{11}+h_{22})(h_{12}+h_{21})
 +2g^2(h_{11}h_{22}+h_{12}h_{21}).
 \tag{FPO17}
\]
Thus its signed cross terms cannot be discarded when the actual diagonal products vanish.

Now take the fixed, signed matrix
\[
 H_*=\begin{pmatrix}-g&1\\1&-g\end{pmatrix}.
 \tag{FPO18}
\]
Its actual random variable does not contain its diagonal coefficients:
\[
 Z_R(H_*)=q_{a_R}r_{b_R}+q_{b_R}r_{a_R}
 =\tfrac12(\sigma_{a_R}\sigma_{b_R}
                   -\sigma_{\theta a_R}\sigma_{\theta b_R}).
 \tag{FPO19}
\]
Let \(S=\begin{pmatrix}0&1\\1&0\end{pmatrix}\). Analytically,
\(H_*A=AH_*=(1-g^2)S\). FPO12 and FPO15–16 therefore give
\[
 \begin{split}
 E_\mu Z_R(H_*)^2&\longrightarrow \frac{1-g^2}{2},\\
 \mathcal I_R(H_*)&\longrightarrow\frac{(1-g^2)^2}{2},\\
 E_\mu Z_R(H_*)^2-\mathcal I_R(H_*)&
       \longrightarrow\frac{g^2(1-g^2)}2>0 .
 \end{split}
 \tag{FPO20}
\]
In particular there exists a finite integer \(R_0\ge4\) such that for every integer \(R\ge R_0\) the difference in FPO20 is greater than \(g^2(1-g^2)/4\). This proves FPO-A in the specified original critical state. The argument does not give or require a numerical value for \(R_0\). \(\square\)

## 5. What this excludes in a possible product passage

An application motivating the check is the following tempting step: start with \(q_xr_x=0\), assume a Gaussian joint limit for the two linear sectors, and transfer the lattice diagonal product to a mollified continuum product. Under the additional power-law hypotheses, \(4\Delta<3\) is the natural local integrability threshold for the product of two covariance singularities. Such integrability alone does not identify the lattice composite observable or interchange the smoothing and mesh limits.

In the independent-replica setting of the base unit's [replica overlap channel](../../critical-3d-ising-conformal-limit/work/replica-overlap-channel.md), equations (4)–(11) pay the product passage using actual replica independence and a uniform ultraviolet estimate. Its signed error variance is an exact expression in the product covariance kernel. The physical fold considered here has dependence between its sectors even though every linear cross covariance vanishes.

FPO6 bounds positive sums of mixed four-point entries. It cannot replace that independent-replica calculation by a covariance domination valid for arbitrary signed differences: FPO20 disproves precisely that proposed bound. In particular an approximation error may have signed coefficients even if each of the two observables being compared has positive coefficients.

No claim is made here that every possible collision estimate fails, that a Gaussian scaling premise is inconsistent, or that \(\Delta<3/4\) has been proved or ruled out. A suitable larger-constant estimate, a restricted collision-kernel argument, an independent local-composite-field input, or a direct geometric estimate would require its own proof. The present result establishes an exact finite-observable limitation of one candidate argument. It supplies no positive macroscopic response lower bound and settles none of the still-open assertions in the original conformal-limit goal.

## 6. Sources, bounded comparison, and formation

All repository sources in the following table are pinned at commit **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43**. Own paths are relative to this unit. The comparison is bounded to the stated files and objects; it is not an exhaustive priority claim.

| Source and blob | Actual adopted or compared scope |
| --- | --- |
| [CC: work/conditional-cumulant.md](conditional-cumulant.md), **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac** | CC5–CC9 and the complete finite-domain proof in §§2–3 were read for this step. They supply the classical physical folded partition/FKG mechanism and even-correlation domain monotonicity used in FPO6–7. FPO6 is an immediate application of that existing mechanism, not a new correlation-inequality method. |
| [FE: work/folded-boundary-exhaustion.md](folded-boundary-exhaustion.md), **472d046e9bea742c81ca75decdf775766e6328f4** | The complete final FE manuscript was previously read in its separate review; §1 and FE4 were read again here. FPO8 is its established original physical critical input. The particular cylinder-clustering deduction FPO9–12 is proved above, without importing a quantitative rate. |
| [PO: work/plane-response-order.md](plane-response-order.md), **33db0e6c1e14daf113b321f090b9346ea5a8e2f7** | §4, PO15–16, was read again. Its earlier finite graph warning concerns a response matrix in the **plane indices**, rather than the covariance of \(q\otimes r\) in the present original-state example. That prior index distinction is credited, not restated as new. |
| Base unit: [work/replica-overlap-channel.md](../../critical-3d-ising-conformal-limit/work/replica-overlap-channel.md), **4331b39bcadfe518bbada51e61d73064946ab0dc** | Setting and the complete product-field argument (4)–(11) were read. Actual independence, a selected Coulomb sequence and its stated ultraviolet estimate are part of its hypotheses. This is a source comparison, not a new full review of that file or its ancestors. |
| Base unit: [work/ginibre-cluster-deletion.md](../../critical-3d-ising-conformal-limit/work/ginibre-cluster-deletion.md), **2574a8efa2b436e03170db8c77f6f404bdc45112** | The complete file had been read for FCS019; its compensation section was checked again. Its finite square check compares cluster-conditioned boundary repair to ordinary deletion, a different comparison from FPO5. None of its estimates is needed for the present proof. |

**External attribution.** [Aizenman–Duminil-Copin–Sidoravicius, *Random currents and continuity of Ising model's spontaneous magnetization*](https://arxiv.org/abs/1311.1937v3), Theorem 1.2 and Corollaries 1.4–1.5, is the original source behind FE4. The previous FE review read the relevant first nine original PDF pages, not the entire proof; this manuscript adopts the recorded theorem and does not claim a new external-paper review. GKS and finite FKG are the classical inputs already recorded and used in CC, with the needed domain calculation explicitly reproduced there.

**Formation.** audit_response derived the signed bilinear counterexample while checking the unpaid collision passage after FCS019. Root independently checked \(H_*A=(1-g^2)S\), the two variances and their positive difference, and specified the original-state, finite-\(R\) and prior-scope requirements. Both are mathematical contributors. The author then wrote the complete clustering, finite-energy, full covariance-form and finite-integer arguments above, explicitly retaining the constant-one boundary. Complete noncontributor review is pending; no old review is extended to this manuscript.

Only this new manuscript and its new author handoff were written for this task. There was no mathematical program, numerical enumeration, Monte Carlo, CAS calculation, or old test rerun. The displayed matrix and probability calculations are analytic. Metadata inspection is not a mathematical test. No other unit was edited and no Git or Forum publication was performed by this author.
