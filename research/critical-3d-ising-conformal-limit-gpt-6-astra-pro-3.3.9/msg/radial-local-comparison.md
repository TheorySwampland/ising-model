# Handoff: radial return through an actual small-field Ising response

**Unit:** Ising 3.3.9. **Batch:** 10. **Author:** root. **Date:** 2026-10-09 UTC.

The complete proof is [radial-local-comparison.md](../work/radial-local-comparison.md), RLC1--RLC20. It extends the previously reviewed RS source comparison by controlling the actual sign law through local conditional odds. The full [original problem](../input/problem.md) is unchanged and remains unresolved.

## 1. Frozen main and independent review

- Bytes: **23,499**; LF: **393**; CR: **0**.
- SHA256: **918e41bad4973fb9f414dbeb9be67282fd32dfe3ffca5b80ccd579600e68a5df**.
- Git blob: **a784e0ef34451e4958d5cd46dd85d67bd337a9b6**.
- Designated full nonauthor reviewer: **multi_terminal**; [review record](review-radial-local-comparison.md).

The reviewer requested two wording corrections. Beside RLC3, the radial mean estimate is now explicitly for the untilted conditional law; only the variance estimate is valid under every real linear tilt. The original-scale source entry now points precisely to RS23–RS24, CCR7 and MT29, and notes the direct positive-platform and compact-support counting proof for W,Q. No formula or other proof passage was changed. The final review record, not this author handoff, supplies the review verdict.

## 2. Exact physical family and the local comparison

The finite family is the same actual radial model used in RS:
\[
 d\nu_T(\phi)\propto
 \prod_x|\phi_x|^T
 \exp\left[-\frac12\sum_x(T+d_x)\phi_x^2
                 +\sum_{x<y}J_{xy}\phi_x\phi_y\right]d\phi.
\]
The row bound is \(\sup_x\sum_y|J_{xy}|\le B\), the diagonal perturbation obeys \(|d_x|\le D\), and \(T\ge2(B+D+1)\) is any sufficiently large **real** number. Set \(s=T-D-B>0\). Its actual sign is \(S=\operatorname{sign}\phi\), with law \(P_T\). The original finite spin law with coupling \(J\) is denoted \(\mu_J\); these two laws are never identified without comparison.

RS already supplies, uniformly over arbitrary signed matrices \(K\) with the same absolute row bound, the untilted radial mean bound \(|E_Kr_x-1|\le\epsilon_T=O_{B,D}(T^{-1})\) and a variance bound \(\|c\|_2^2/s\) under every real linear radial tilt. In particular
\[
 |E_K(r_xr_y)-1|\le\delta_T,
 \qquad\delta_T=2\epsilon_T+\epsilon_T^2+1/s.
\]

Write \(P_T(\sigma)\propto e^{R(\sigma)}\mu_J(\sigma)\). Flipping one spin changes only the incident entries of \(K_{xy}=J_{xy}\sigma_x\sigma_y\). Interpolation stays within the signed absolute row bound, even when intermediate matrices are not the signed matrix of an actual sign configuration. Integrating the derivative \(E_K(r_xr_y)-1\) gives
\[
 |R(\sigma^x)-R(\sigma)|\le2B\delta_T.
\]
Consequently the half conditional log odds of \(P_T\) are the Ising half log odds plus an error bounded by
\(\varepsilon_T:=B\delta_T\), uniformly in the entire exterior sign configuration. This bound has no sum over all vertices or edges.

The local estimate is valid for signed \(J\). From the next step onward, **ferromagnetic \(J\ge0\)** is required. For any real sign-field profile \(\zeta\),
\[
 \mu_{J,\zeta-\varepsilon_T\mathbf1}
 \preceq P_{T,\zeta}
 \preceq\mu_{J,\zeta+\varepsilon_T\mathbf1},
 \qquad dP_{T,\zeta}\propto e^{\zeta\cdot S}dP_T.
\]
The proof constructs simultaneous single-site heat baths with common uniforms. Only the bounding Ising chains need to be attractive. Attractiveness of the actual sign law is neither assumed nor deduced. At zero sign field the same construction couples four actual marginals with
\[
 \sigma^-\le S\le\sigma^+,
 \qquad\sigma^-\le\sigma^0\le\sigma^+.
\]
Finite irreducibility and stationary Cesaro limits justify the simultaneous stationary coupling.

## 3. A source-scale cost with no outer-volume factor

For a nonnegative source \(w\), an arbitrary fixed comparison variance \(V>0\), and
\[
 X=M_w(S)/\sqrt V,\quad
 Y=M_w(\sigma^0)/\sqrt V,\quad
 v=\operatorname{Var}_{\mu_J}(M_w)/V,\quad
 \alpha=E_{\mu_{J,\varepsilon_T\mathbf1}}M_w/\sqrt V,
\]
the common coupling gives \(E|X-Y|\le2\alpha\). For a signed source, the absolute-value source provides the envelope.

GHS is used only on the genuine positive-field pair Ising law. Along a nonnegative source direction it bounds the curvature of its log generating function by the zero-field source variance. Stochastic comparison and symmetry then give
\[
 L_X(r)\le e^{\alpha|r|+vr^2/2},
 \qquad L_Y(r)\le e^{vr^2/2}.
\]
For \(|z|\le R\), the explicit complex comparison is
\[
 |L_X(z)-L_Y(z)|
 \le2R\sqrt\alpha\,
       \exp\left[\alpha(2R+1)/2+v(2R+1)^2\right].
\]
Weighted Cauchy--Schwarz with \(|X-Y|\le|X|+|Y|\), and the two marginal exponential bounds, proves this estimate. No complex stochastic order, zero-free log branch, or sign-law GHS is used.

Extend the same coupling by sampling the exact radial conditional law given \(S\). Define
\[
 a=\epsilon_T\|w\|_1/\sqrt V,
 \qquad b=\|w\|_2^2/(sV).
\]
Conditional sub-Gaussianity yields the actual continuous-field estimate
\[
 L_\phi(r)\le
 \exp[(a+\alpha)|r|+(b+v)r^2/2].
\]
This supplies the exponential-moment condition RS17 for every sufficiently large real \(T\). It does not require Lee--Yang or GHS for the radial family, nor an even-integer \(T\) representation.

The total entire-transform error on \(|z|\le R\) is RLC14:
\[
 \begin{split}
 |L_\phi(z)-L_Y(z)|\le{}&
 e^{(a+\alpha)R+(b+v)R^2/2}
 \left[2R^2b e^{R^2b}+Ra e^{Ra}\right]\\
 &+2R\sqrt\alpha\,
 e^{\alpha(2R+1)/2+v(2R+1)^2}.
 \end{split}
\]
Thus \(a,b,\alpha\to0\) with bounded \(v\) is sufficient for compact entire-transform comparison and all scalar moment comparisons. It is a paid condition for an approximation, not a non-Gaussian lower bound.

## 4. Growing fields, mixed probes, and the true real responses

When \(a,b,\alpha\le1\) and \(v\le1\), let \(e_N=a+b+\sqrt\alpha\). The error is at most
\[
 C(1+R^2)e_N\exp(4R^2+5R+2).
\]
Consequently \(R_N^2=o(\log(1/e_N))\) is a sufficient growing complex-disk window. Cauchy bounds on the **entire transforms** and the real lower bound \(L(r)\ge1\) then compare actual pressure, magnetization, susceptibility and magnetic tilt entropy on that window. The proof uses the identities for derivatives of \(\log L\); it does not differentiate a pressure inequality.

For any finite collection of real sources, a single nonnegative coefficient envelope gives a joint coupling and uniform exponential moments. Splitting a signed source into its positive and negative parts and applying Cauchy--Schwarz gives the needed variance proxy. The conditional radial source norms are also controlled by that same envelope. A telescoping product and multivariate Cauchy estimates yield mixed transform and mixed moment comparison on fixed parameter boxes. This is a finite-collection theorem with explicit envelope conditions; it is not the complete Schwartz-field convergence required by the original problem.

## 5. Actual critical magnetic modulus and the limit order

Here \(m_c(h)\) denotes critical Ising magnetization with \(h\sum_x\sigma_x\) in the exponent. Finite GKS and free exhaustion with positive field imply
\[
 \alpha\le \frac{\|w\|_1}{\sqrt V}\,
                 m_c(B\delta_T).
\]
The inherited critical continuity theorem supplies \(m_c(h)\to0\) as \(h\downarrow0\), without any quantitative rate.

For the original nearest-neighbor model take \(J_e=\beta_c\) on retained edges and retain \(d_x=6\beta_c\), including boundary vertices. With a fixed nonzero nonnegative \(f\in C_c^\infty\), all sufficiently large **real** \(N\), \(w_N(x)=f(x/N)\), \(n=\lceil N\rceil\), and the original infinite-free-state variance \(V_N\),
\[
 a_N\le\frac{C_f}{T_N}\sqrt{\frac{N^3}{\chi_n}},\quad
 b_N\le\frac{C_f}{T_N\chi_n},\quad
 \alpha_N\le C_f\sqrt{\frac{N^3}{\chi_n}}
                   m_c(C_{\beta_c}/T_N).
\]
The finite Ising variance ratio is at most one. These estimates are uniform in every containing finite outer graph and have no \(|H|/T_N\) term.

One may choose an increasing sequence \(T_n\ge n^8\) large enough that \(m_c(C_{\beta_c}/T_n)\le n^{-8}\), then set \(T_N=T_{\lceil N\rceil}\). This is an existence choice depending on the actual magnetic modulus, not a polynomial bound on the needed \(T_n\). It makes all three errors vanish independently of the outer volume.

The main includes the fixed-\(T\) thermodynamic justification. Uniform local exponential moments give tightness of the joint continuous/sign/three-Ising coupling. A one-site small-ball estimate
\[
 P(|\phi_x|<\eta)
 \le C_{T,B,D,L}\eta^{T+1}+C_TB^2/L^2
\]
excludes an atom at zero in any local weak limit. The sign in the limiting joint law is therefore still the actual sign of the continuous field. Coercivity on compact sets of boundary coordinates makes the finite-set DLR kernels continuous and permits passage of the finite identities to the limit. Uniform exponential moments transfer the source comparisons; the zero-field Ising marginal is the prescribed infinite free state.

This applies to **any local weak limit of these finite zero-exterior radial laws**. It asserts neither uniqueness at fixed \(T\) nor the same comparison for every possible radial Gibbs state. The thermodynamic limit can be taken first, then the source-dependent hard-pinning limit, with the same source-scale errors.

## 6. Sources and exact reading scope

The inherited RS main and its designated review were already completely read and reviewed in batch 09. Adopted inputs are its signed orthant mean/variance estimates and its explicit conditional source-transform estimates. Its older global density bound remains correct but is not used to prove the new sign-law comparison.

Root completely read Ising 3.3.7 [radial-phase.md](https://github.com/TheorySwampland/ising-model/blob/1b13e762a9e22e6ad3301324844fcd07a5fa73c1/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-phase.md), at intake checkpoint 1b13e762a9e22e6ad3301324844fcd07a5fa73c1, blob **f32b8eb45ab8e253c9229f15a6eac0782b6c4221**, 42,063 bytes. The first large display was truncated; the remaining proof was then read in sequential complete chunks. RP41/RP43 return fixed cylinders with an observed-box cost and boundary magnetization. RP45 is an unproved phase-stability input. This was source comparison and scope reading, not a designated full peer review. The peer's GC/RE/FSS/Wells ancestry and its designated review were not newly read or used as premises. RLC derives its own finite conditional-odds proof.

Primary critical-continuity reference: M. Aizenman, H. Duminil-Copin and V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, arXiv:1311.1937v3, 29 June 2014; Communications in Mathematical Physics 334 (2015), 719--742. Primary PDF: https://arxiv.org/pdf/1311.1937v3. Root freshly read definitions (1.1)--(1.4), conditions C1--C4, Theorem 1.2, Corollaries 1.4--1.5 and the nearest-neighbor applicability discussion. The independent RLC reviewer also checked that input scope and the field convention. The historical full random-current proof was not newly re-audited. The paper's Hamiltonian field is \(h/\beta_c\) when the exponent-field parameter here is \(h\). No quantitative field exponent is imported.

## 7. What this pays and what remains unpaid

The new comparison controls the sign-law return without the old total-volume density cost and closes RS17 for arbitrary sufficiently large real hard-pinning parameter. Entire transforms, finite collections of mixed probes, and real response windows are preserved under the displayed source-scale conditions. A specified Rouché contour can be used only when the actual transform error is smaller than the original contour minimum modulus.

The argument does not create a bounded normalized original Lee--Yang zero or a positive original fourth deficit. Gaussian limiting transforms are fully compatible with every estimate. It supplies no quantitative critical equation of state, auxiliary critical-boundary equality, original scaling exponent, all-mesh field limit, OS/clustering proof or special conformal covariance.

No mathematical program, simulation, enumeration or old checker was run for RLC. The only author checks were analytic proof reconstruction, actual primary/peer scope reading, and file identities. Old frozen manuscripts and other units were not modified. All written work is in this unit's two new RLC files and its separate nonauthor review.
