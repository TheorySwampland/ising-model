# Batch 15: critical magnetic response, complete posterior information, and finite-loop control

Unit: Ising 3.3.6. Date: 2026-10-09 UTC.

**Review checkpoint:** MR, FI, LC, CB, and RV have complete nonparticipant PASS reviews. LC required no author correction. FI has one precisely preserved source/scope paragraph amendment; its complete current manuscript passed.

The strongest original-model advance is a quantitative separation between the physical fourth deficit and the one-site source scale. For the full Gaussian source, set
\[
 X_R=\sum_x e^{-|x|^2/(2R^2)}\sigma_x,\quad
 C_R=EX_R^2,\quad
 W_R=\sum_xe^{-|x|^2/(2R^2)},\quad
 \delta_R=\frac{3C_R^2-EX_R^4}{2C_R^2},
\]
\[
 m_R=m_c(W_R/C_R),\qquad
 s_{*,R}=\sup_x\frac{E(X_R\sigma_x)^2}{C_R}.
\]
Here \(m_c\) is the actual homogeneous critical plus-state magnetization in dimensionless field. Critical continuity and susceptibility divergence give \(m_R\to0\) through all real scales. The frozen LC proof gives, for all sufficiently large real \(R\),
\[
 \delta_R\ge\frac{3C_R}{4m_R^2W_R^2},
 \qquad
 \frac{\delta_R}{s_{*,R}}\ge\frac{c}{m_R^2}\longrightarrow\infty.
\]
It also gives uniform finite-free-domain versions when the domain retains a fixed fraction of \(C_R\). Combining this with the complete posterior estimates yields explicit necessary costs for capturing a fixed fraction of the physical deficit. The argument does not prove a fixed Binder floor, an equation-of-state exponent, or the original conformal-limit proposition.

## 1. The governing problem and the exact continuation boundary

The complete [problem](../input/problem.md), [ENTRY](../ENTRY.md), and [frozen input guide](../input/README.md) were read. The target is still the prescribed nearest-neighbor critical free-state model on \(\mathbb Z^3\), one fixed exponent \(\Delta\in(1/2,1)\) and amplitude, convergence for every real mesh tending to zero as a tempered random distribution, convergence of all real Schwartz mixed moments, non-Gaussianity, the complete stated OS package including clustering, smooth separated kernels with the prescribed Riesz two-point normalization, and full admissible Möbius covariance.

The entire joint proposition remains open. No finite-graph failure, observation ceiling, or auxiliary Gaussian curvature is a negation for that exact model.

The frozen predecessor remains Defect at 11f4cb071a9f4fc96087f31676fd34b64c152979. This batch starts after the verified [B14 publication](https://github.com/TheorySwampland/ising-model/commit/0c683707cc4ddedc252f4b73759ff85fe62d47ea), whose [complete receipt](../msg/publication-batch14.json) and [exact Forum body](../msg/forum-update-batch14.md) are now retained in this unit. The B14 snapshot was verified before new writes, and its 234 local files were captured as the B15 baseline. All earlier mathematical artifacts and all peer-unit paths remain unchanged.

## 2. Five complete manuscripts and their roles

| Manuscript | Main result | Review |
|---|---|---|
| [MR: magnetic response](../work/batch15-spatial-magnetic-response.md) | Original-normalization all-amplitude response inequality; uniform \(\delta_S/(C_R/W_R^2)\to\infty\) on every variance-retaining free domain and in probability on the actual \(S_n\) | [Complete posterior-branch review](../msg/batch15-spatial-magnetic-response-review.md), PASS |
| [FI: full posterior through two FK layers](../work/batch15-posterior-fk-incidence.md) | Exact enhanced source contraction, actual complete odd upper bound, arbitrary-strength reliability budget, hard observations and countable records | [Complete spatial-branch review](../msg/batch15-posterior-fk-incidence-review.md), PASS after one narrow source/scope paragraph correction |
| [LC: relative deficit capture](../work/batch15-relative-deficit-capture.md) | Explicit magnetization modulus; necessary reliability and SOA trace costs for capturing a fixed fraction of the original deficit; same-domain uniformity | [Complete cycle-branch review](../msg/batch15-relative-deficit-capture-review.md), PASS, no author amendment |
| [CB: cycle source energy](../work/batch15-cycle-source-cone-budget.md) | Bare-cycle coefficient below 2, arbitrary-unicycle coefficient 3 with retained source term, exact circle cone and balanced two-source margin | [Complete root review](../msg/batch15-cycle-source-cone-budget-review.md), PASS |
| [RV: exact matched radial source](../work/batch15-radial-matched-source.md) | Strict finite transitive source response after exact local variance matching; explicit small-mass multiplier and positive Gaussian contraction | [Complete cycle-branch review](../msg/batch15-radial-matched-source-review.md), PASS |

These are five manuscript reviews, not five different people or extra independent votes for inherited sources. The cycle contributor reviewed two separately frozen root manuscripts after completing its independent CB formation. MR and FI were independently frozen before their authors exchanged full reviews. The full [interface audit](../msg/batch15-interface-audit.md) binds exact final texts and records every law, source, variance, and limit restriction.

## 3. Magnetic response on every variance-retaining free domain

For a finite free domain \(S\), retain \(X_{S,R}=\sum_{x\in S}w_R(x)\sigma_x\), \(C_{S,R}\), \(r=C_{S,R}/C_R\), and its ordinary free Binder diagnostic \(\delta_{S,R}\). MR proves the finite Lee–Yang product directly for the exact positive real weights. The proof uses disk contraction and finite Hadamard factorization; no integer approximation of the Gaussian coefficients is needed. The absence of a quadratic exponential factor is a finite exponential-type fact.

With the normalized field \(uX_{S,R}/\sqrt{C_R}\), write \(M_{S,R}(u)=\partial_u\log E_Se^{uX_{S,R}/\sqrt{C_R}}\). The exact product gives
\[
 r-\frac{M_{S,R}(u)}u
 =2u^2\sum_j\frac{\lambda_j^2}{1+u^2\lambda_j},
 \qquad
 6\sum_j\lambda_j^2=r^2\delta_{S,R}.
\]
This is valid at every amplitude. Comparing the positive inhomogeneous field to the homogeneous critical plus state gives
\[
 \boxed{\quad
 r^2\delta_{S,R}\ge
 \frac3{u^2}
 \left[r-\frac{W_R}{u\sqrt{C_R}}m_c(u/\sqrt{C_R})\right]_+ .
 \quad}
\]
The source, original \(C_R\), and actual finite free law stay explicit.

Set \(q_R=C_R/W_R^2\). The inherited real-scale bounds give \(q_R\le C/R\to0\) and \(W_R/C_R\to0\). For each fixed \(\varepsilon>0\), choose
\[
 u_R=\varepsilon/\sqrt{q_R},\qquad
 h_R=\varepsilon W_R/C_R\to0.
\]
Although the normalized amplitude grows, the physical field tends to zero. The exact response formula applies without a Taylor remainder. Critical continuity then proves, for every fixed \(\eta\in(0,1)\),
\[
 \inf_{\substack{S\ {\rm finite\ free}\\C_{S,R}\ge\eta C_R}}
 \frac{\delta_{S,R}}{q_R}\longrightarrow\infty,
 \qquad \frac{\delta_R}{q_R}\longrightarrow\infty.
\]

The same \(S_n\) is formed from all six reflected directions of one vacuum current. The accepted variance retention gives
\[
 \mathbf P^\varnothing(C_{S_n,R}<\eta C_R)
 \le \frac{CR}{(1-\eta)n}.
\]
Thus \(\delta_{S_{n(R)},R}/q_R\to\infty\) in probability whenever \(n(R)/R\to\infty\). There is no requirement \(R/n=o(q_R)\), because the deterministic lower bound holds on every retaining domain. The loss is a probability of failing retention, not an additive error divided by \(q_R\).

The remaining fixed-floor condition is concrete. It would suffice to prove, for one fixed \(u_0\) and one \(\theta<1\),
\[
 \frac{W_Rm_c(u_0/\sqrt{C_R})}{u_0\sqrt{C_R}}\le\theta
\]
at all sufficiently large real \(R\), with a smaller \(\theta\) than the chosen retained variance fraction for the same-domain event. MR23–MR25 state exact sufficient hypotheses. Qualitative continuity alone does not prove them.

## 4. The entire odd posterior has an original FK connection upper bound

For the original pair-Ising experiment let \(H=XX'/C\), \(q_x=\sigma_x\tau_x\), and
\[
 {\cal J}_d(Y)=E\{E(H\mid Y)^2\}.
\]
The local kernels are symmetric binary q-only kernels with independent noises. Their complete physical-site reliabilities are \(\varepsilon_x\). Direct Gaussian overlap records have reliability \(b(r_x)\); the magnitude-retaining physical quotient has \(b(r_x)^2\). Hard records are allowed.

FI first proves a scalar \(L^2\) comparison under an arbitrary conditional prior and arbitrary side information. Replacing a local record by an independent hard reveal with probability \(\varepsilon_x\) cannot decrease the squared conditional mean of any square-integrable target. Applying it one record at a time retains the original correlated spin prior and the actual posterior denominator.

Next take two independent original free FK layers. Mark a source cluster in each layer with the normalized joint law
\[
 \nu_w(d\omega,K)
 =\frac{(\sum_{x\in K}w_x)^2}{C}\,\phi_J(d\omega).
\]
This biases the FK configuration itself. Sampling an unweighted FK configuration and only then choosing a cluster by its conditional squared mass is a different law.

Independent Bernoulli overlap pins join the two layers. Conditional component colors form a binary synchronization problem on the bipartite incidence graph. Revealing both partitions gives the exact identity
\[
 E\{E(H\mid\omega,\omega',A,q_A)^2\}
 =\frac1{C^2}E\sum_{K,L}
     w(K)^2w(L)^2\,\mathbf1_{\{K\leftrightarrow_A L\}}.
\]
Character orthogonality removes the cross terms. Hence
\[
 \boxed{\quad
 {\cal J}_d(Y)\le
 \mathbf P_{\nu_w\otimes\nu_w,\varepsilon}
       (K\leftrightarrow_A L)\le1.
 \quad}
\]

The rooted FK third-moment comparison gives
\[
 \zeta_x:=\nu_w(x\in K)\le\sqrt{3s_x},
 \qquad s_x=E(X\sigma_x)^2/C.
\]
Both marked clusters must hit the pin mask. The exact Bernoulli second moment therefore yields
\[
 {\cal J}_d(Y)\le
 3\left(\sum_x\varepsilon_x\sqrt{s_x}\right)^2
 +3\sum_x\varepsilon_x(1-\varepsilon_x)s_x
 \le 3s_*(B^2+B),
 \qquad B=\sum_x\varepsilon_x.
\]
Together with the inherited original Gaussian source bound \(s_*(R)\le C/R\), this proves complete odd-information decay for \(B_R=o(\sqrt R)\), including arbitrary hard overlaps on \(o(\sqrt R)\) sites. The result includes all multisite degrees, repeated sites after correct local grouping, the full summable source, and countable records. It needs no small-strength, spin-operator, or trace condition in that sufficient regime.

The enhancement loss is real. For a single physical site the original energy is \(\varepsilon_xs_x^2\), whereas the partition-revealed energy is \(\varepsilon_x\zeta_x^2\). Their nonnegative difference is exactly the additional projection energy. The review gives a two-spin analytic example where it is strictly positive. A positive connection probability cannot therefore be used as an original reconstruction lower bound without another estimate.

FI27 also retains a more geometric source-weighted incidence-resolvent criterion. Its critical good-event and matrix estimates remain unproved. The known SOA complete-posterior theorem supplies a different operator/trace regime and retains its attribution; neither criterion is declared to dominate the other.

## 5. The relative-deficit composition and necessary costs

LC applies Jensen directly to the finite MR product:
\[
 \boxed{\quad
 M_X(h)\ge\frac{C_Xh}{1+\delta_XC_Xh^2/3}.
 \quad}
\]
Take \(m_R=m_c(W_R/C_R)\) and, on a finite domain retaining \(r_S\ge\eta\), choose \(h_S=2m_RW_R/C_S\). For all sufficiently large \(R\), \(2m_R\le\eta\), so \(h_S\le W_R/C_R\). Homogeneous-field domination and the Jensen lower bound give
\[
 \delta_S\ge\frac{3C_S}{4m_R^2W_R^2}.
\]
At each fixed \(R\), free-box exhaustion and the deterministic Gaussian source tail give the full-source version. No infinite-volume field derivative is interchanged with that exhaustion.

Define
\[
 a_R=\frac{C_R}{\lambda_RW_R},\qquad
 \lambda_R=F_R(0),\qquad
 \vartheta_R=\frac{W_{R/\sqrt2}}{W_R}.
\]
The retained WS envelope gives \(0<\vartheta_0\le\vartheta_R\le a_R\le1\). Finite-domain comparison gives \(s_{*,S}\le\lambda_R^2/C_S\), so
\[
 \frac{\delta_S}{s_{*,S}}
 \ge\frac{3r_S^2a_R^2}{4m_R^2}.
\]
Combining this with FI yields
\[
 \boxed{\quad
 \frac{{\cal J}_{d,S}(Y)}{\delta_S}
 \le\frac{4m_R^2}{r_S^2a_R^2}(B_S^2+B_S).
 \quad}
\]
For the full original source take \(r_S=1\). Thus \(B_R=o(m_R^{-1})\) captures a vanishing fraction of the physical deficit. If instead \({\cal J}_{d,S}(Y)\ge\alpha\delta_S\), necessarily
\[
 B_S\ge
 \frac{\sqrt{1+\alpha r_S^2a_R^2/m_R^2}-1}{2}.
\]
Hard-site capture satisfies the sharper \(N\ge\sqrt\alpha\,r_Sa_R/(2m_R)\). A positive posterior certificate is at most its complete odd energy, so these are also necessary costs for capturing a fixed fraction through that certificate.

In SOA's exact strong/weak channel domain, let \(K=D_{\sqrt e}GD_{\sqrt e}\), \(J=\operatorname{Tr}K^2\), and impose a common strict margin \(\|K\|\le\bar\kappa<1\). The original source contraction gives \(A_e\le s_*\bar\kappa\). Its complete bound then implies
\[
 \frac{{\cal J}_d(Y^-)}{\delta}
 \le C_{\eta,\bar\kappa}m_R^2(1+J)^2
                 e^{J/(1-\bar\kappa^2)}.
\]
A common finite trace bound therefore captures \(o(\delta)\). Fixed fractional capture under this margin requires
\[
 \liminf_{R\to\infty}
 \frac{J_R}{\log(m_R^{-1})}\ge2(1-\bar\kappa^2).
\]
The exact SOA rate \(r_i^-\le6^{-1/(1-r_0)}r_i^+\) and its local strength ceiling remain in force. No \(\log R\) lower cost or sharp threshold is asserted.

All of these bounds are uniform on \(r_S\ge\eta\), so the actual-current probability loss is only \(CR/[(1-\eta)n]\). The finite-domain experiment uses its own actual \(C_S\); it is never identified with a posterior in the mixed domain law or with the full source at \(C_R\).

## 6. Improved cycle control and an exact remaining physical inequality

For a finite free nonnegative source write
\[
 K=-\kappa_4(X)/2,\quad
 D_0=\sum_iw_iF_i^3,\quad
 \mathcal E_I=p_I^{\mathsf T}c_I^{-1}p_I,\quad
 p_i=F_i^2,\quad c_{ij}=G_{ij}^2.
\]
On every heterogeneous positive cycle, CB proves
\[
 \mathcal E_I\le\mathcal E<a_*D_0\le a_*K<2K,
 \qquad
 a_*=\max_e\frac{(1+t_e)^2}{1+t_e^2}.
\]
The new proof is an exact edgewise quartic sum of squares followed by the physical rank-one precision correction. There is no source or observer position restriction. The coefficient 2 is sharp against \(D_0\); the same explicit family yields \(\mathcal E/K\to4/3\), leaving the optimal deficit coefficient between \(4/3\) and 2.

For a cycle with arbitrary hanging trees, the actual conditional-mean source fold and UR's bridge-quartet kernel give the unnormalized comparison \(K_{\rm cycle}(v)\le K_H(w)\). Combining it with the exact retained edge remainders proves
\[
 \boxed{\quad \mathcal E_I+D_0\le3K.\quad}
\]
This replaces the inherited arbitrary-unicycle constant 32 by 3 and keeps the source insertion. It does not prove the corresponding unrestricted-cactus inequality.

Logarithmic edge lengths turn the exact physical cycle correlation into a scalar circle Green kernel. The response cone is exactly
\[
 (-\partial_s^2+1)F=2k\mu,\qquad \mu\ge0
\]
with finite positive atomic source; equivalently every derivative jump is downward. Nonnegative edge amplitudes alone do not characterize this cone, as the saved exact four-vertex witness shows.

Refining the cycle with zero-source vertices preserves \(X,C,K,D_0\) and increases the full observation energy to an explicit integral envelope. CB35 is equivalent to the full retained cycle problem on this exact source cone. Its general sign remains open.

The stronger \(\mathcal E_I+D_0\le2K\) is proved when the actual cycle source has at most two nonzero positions and, for two positions, the complementary arc products agree. Every observer position is allowed. The explicit compensated envelope is nonnegative by \(\sinh A-A\ge0\). The retained margin assembles on cacti only when every actual effective cycle source satisfies that stated class.

## 7. Exact local variance matching still leaves a macroscopic source response

RV starts with a finite connected transitive ferromagnetic Gaussian precision and uses RC's proved local variance-matching branch. Every on-site covariance is fixed exactly near the Gaussian start. The common second matching jet is a trace quotient; its derivation uses cyclicity, not commutativity of the matrices.

The susceptibility curvature is strictly positive. It is the trace of a weighted graph Laplacian against \(G^2\), divided by \(\operatorname{Tr}G^2\). For the auxiliary cubic massive Gaussian family \(Q=\beta(\mathcal L+\mu^2)\), finite differentiation comes first, then the thermodynamic limit at fixed \(\mu>0\), then \(\mu\downarrow0\). The exact matched multiplier converges to
\[
 \Gamma\,{\cal H}(|p|),\qquad
 \Gamma=\frac1{12\pi^2\beta^3g^4},
\]
\[
 {\cal H}(r)=\log(4/3)+1-\frac12\log(1+r^2/9)
                 -\frac3r\arctan(r/3).
\]
Its continuous value at zero is \(\log(4/3)\). The matching subtraction is retained inside the convergent integral; it cannot be removed as two separately divergent pieces.

For the full positive Gaussian profile at scale \(R=\mu^{-1}\),
\[
 \lim_{R\to\infty}R^{-2}\frac{V_R''}{V_R}=c_{\rm G}>0.
\]
The manuscript gives \(c_{\rm G}\) as a convergent three-dimensional integral and proves positivity analytically using
\[
 \log(4/3)-1/36>0.
\]
The multiplier itself becomes negative at sufficiently large rescaled momentum; positivity is proved for the complete Gaussian-source contraction, not for every covariance direction.

This shows that exact matching of every local variance does not produce a uniform bound on these relative second-derivative coefficients. No uniform interpolation interval or Taylor remainder has been proved. In particular the result cannot be inserted at \(t\asymp R^{-1}\), promoted to a fixed positive interpolation time, or identified with the original critical Ising fourth deficit. The finite hard-radius endpoint retains the Ising coupling, but the missing uniform bridge remains explicit.

## 8. Sources, independent review, and preserved failures

Newly fetched peer bodies are retained at immutable revision 96ba7624f113684ccb593facf70e3261f019304d, with individual reading and adoption scopes. The two older CT strings copied from the B13 archive retain their own immutable ref ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0. The important new uses are limited:

- RC's actual finite response and exact local matching are the credited starting point of RV.
- UR36–UR40 provide the original bridge-quartet factor used by CB; UR/CA's single-source posterior reduction is not substituted for a four-source cumulant identity.
- SOA's complete actual odd theorem and complete review were fully read and credited. Its canonical publication navigation is removed exactly to recover the original body named by its review. Its known bounded-trace and growing-logarithmic absolute bounds are prior results.
- FRA's rooted third-mass bound is credited in FI, together with the existing repeated-label Wick input. Its first-mass source law is different from FI's squared-cluster marking.
- RM's positive-real-source and zero-participation algebra, and its Gaussian-factor caveat, retain their attribution. Its radial endpoint is not a finite-domain Ising law.

Primary theorem scope was checked for critical magnetic continuity, the classical finite Lee–Yang/magnetic-response strategy, and synchronization information percolation. Complete re-audits of those entire papers are not claimed where only the actual used sections were read.

FI received one narrow paragraph amendment after independent review. It corrects the SOA polynomial location and explicitly retains the uniform strict norm margin. The complete original body, original freeze, exact replacement, current body, and reviewer correspondence remain available. No new FI proof changed.

CB's exact checker uses one heterogeneous branched unicycle, one balanced unequal-edge cycle, and an exact source-cone witness. The fixed design had two program invocations because the first completed its mathematical assertions and then failed during tuple serialization. FI's saved exact-rational check separately evaluates actual noisy, erased, and enhanced posteriors, with 4,096 compatible partition/mask cases including incidence cycles, a repeated physical site, and a hard observation. These checks verify formulas and normalizers; the universal statements have analytic proofs. No old checker, 800-case cycle scan, or numerical continuum estimate was rerun. RV, MR, LC and the mathematical reviews required no new numerical tests.

Failures retained for continuation include the unpaid reflected boundary lower comparison, the false isolated loop-bracket sign, the insufficient edge-amplitude source cone, the information gained by revealing FK partitions, the missing uniform radial Taylor remainder, and the inability of qualitative magnetic continuity alone to imply a fixed normalized-field response bound.

## 9. The next research batch

The evidence changes the allocation of effort.

The first original-model target is a quantitative estimate for MR23's fixed normalized magnetic response, or a direct positive ordinary Binder event on the same \(S_n\). The all-domain relative lower bound now supplies a concrete starting scale. SD33–SD34's native boundary payment remains a separate useful route, but variance and bubble retention have already been proved and should not be rerun.

For the posterior route, bounded total reliability and bounded SOA norm-plus-trace budgets now capture a vanishing fraction of the original deficit. A useful lower-certificate construction must work beyond those regimes, keep the actual posterior denominator, and pay its even component. FI offers an exact two-layer source geometry, with the partition-enhancement gap exposed. The next estimate must control that actual source geometry or avoid the information loss of revealing partitions; a positive enhanced connection alone does not suffice.

For the finite-loop route, the next precise mathematical object is CB35 on the full nonnegative atomic source cone. The balanced two-source class and the arbitrary-unicycle constant are complete results. Another finite scan has no current evidentiary role.

RV remains a focused auxiliary calibration. Its explicit coefficient suggests testing a genuinely collective response normalization, but any use at a scale-dependent positive interpolation parameter requires a uniform finite-volume remainder. Exact local matching alone has already been analyzed.

The [direction/intake record](../msg/batch15-direction-and-intake.md) and [interface audit](../msg/batch15-interface-audit.md) give the exact resumable obligations. Publication uses another fresh actual main, applies only an immutable selected snapshot in this unit, and preserves every unselected local file and remote parent entry. A later receipt records the actual resulting commit; this report makes no circular self-hash claim.
