# Batch 004 — scale density, cluster concentration and finite magnetic response

**Unit:** Ising 3.3.7.  
**Research date:** 2026-10-08 UTC.  
**Starting remote snapshot:** 3a3508a4335e81173eb42b3517cce6b2e4fddad2.  
**Team:** root, cluster_flow, spectral_bridge, mixed_response.  
**Full target:** open.

## Status

The complete [ENTRY](../ENTRY.md), [problem](../input/problem.md) and [input README](../input/README.md) were read at the start of this batch. The target remains the original nearest-neighbor, unit-coupling, zero-field critical free-state Ising model on \(\mathbb Z^3\): one fixed \(c>0\) and \(\Delta\in(1/2,1)\), convergence along the full real mesh in tempered distributions and all Schwartz mixed moments, a non-Gaussian limit, the complete OS package including clustering, smooth off-diagonal kernels with normalized power-law two-point function, and every required Möbius transformation including special conformal maps.

This batch establishes four original-model interfaces. Two strengthen the spatial and scale control available before attempting a non-Gaussian estimate; one replaces an infinitesimal response by a fixed-field observable; one proves that a natural strong generator closure cannot hold for the unfiltered source. None supplies the still missing positive fourth-deficit gap.

| Retained result | Exact scope |
| --- | --- |
| Positive lower logarithmic density of real source scales with slow response and separated source marks | The prescribed infinite critical state; no exponent or regular-variation assumption. The selected set need not have bounded gaps or density one. |
| \(\operatorname{Var}_\phi U_{N,r}\le C(r/N)^3\) for the ordinary-FK short-pair mass | Every real \(N,r\ge1\). This is concentration around its mean; the mean is not shown to vanish on every scale. |
| Fixed-field pulse comparison \(D/9-2\sqrt p\le\rho-m(1,t)\le D/6+2\sqrt p\) | Every positive variance-one source in a finite ferromagnet, and each fixed nonnegative \(\ell^1\) source in the exact critical state. The pulse changes the initial law only. |
| Strict microscopic force contribution, failure of strong relative eigenfunction approximation, and a weak scalar Stein interface | The exact full cubic model at every real source scale. The scalar nonlinear pairing remains uncontrolled and can vanish despite a divergent raw-force norm. |

The initial connections considered were Pliss selection in nonuniform hyperbolic dynamics, conditional orthogonal expansions and Markov chaos, concentration of quadratic forms, and lattice-order geometry of time marginals. Their useful consequences were derived for the original source before any claim about a continuum limit. The classical ingredients are credited; no literature-wide novelty claim is made.

## 1. Positive density of usable real scales

Write
\[
 G(x)=E_\mu[\sigma_0\sigma_x],\qquad
 w_N(x)=e^{-|x|^2/(2N^2)},\qquad
 V_N=E_\mu\Big(\sum_xw_N(x)\sigma_x\Big)^2,
\]
\[
 a_N(x)=w_N(x)/\sqrt{V_N},\qquad
 Y_N=\sum_xa_N(x)\sigma_x,\qquad D_N=3-E_\mu Y_N^4.
\]
These are the actual variance-normalized Gaussian sources for every real \(N\ge1\). They are auxiliary probes, not the fixed pure-power field normalization in the complete task.

### Gaussian smoothing supplies bounded scale increments

Define
\[
 \Xi(N)=\sum_{z\in\mathbb Z^3}G(z)e^{-|z|^2/(4N^2)}.
\]
Nonnegative correlations give monotonicity. Covariance positive definiteness gives a positive torus spectral measure; Poisson summation for the discrete Gaussian then gives the exact inequality
\[
 \boxed{\qquad \Xi(2N)\le8\Xi(N),\qquad N>0.\qquad}
\]
This is a Fourier-kernel comparison, not a presumed doubling bound for the unsmoothed susceptibility.

The previously checked critical shell estimate implies \(\Xi(N)\ge cN\). Completing the square in \(w_N*w_N\), with uniform shifted Gaussian-sum bounds, proves
\[
 V_N\asymp N^3\Xi(N),\qquad
 \sum_xa_N(x)^2\le C/\Xi(N),\qquad
 \|a_N\|_\infty^2\le C/(N^3\Xi(N))\le CN^{-4}.
\]
All of these statements hold on the full real scale range.

Fix \(0<\eta<1\), put \(s_j=\log_2\Xi(2^j)\), and retain the strict record indices of \(s_j-\eta j\). Their logarithmic increments are between zero and three, while \(s_j\ge j+O(1)\). Counting increases of the running maximum gives at least
\[
 \frac{1-\eta}{3-\eta}J-O(1)
\]
records among the first \(J\) indices. This is the elementary Pliss-type selection step. The proof is included in full; the reference is the classical selection argument in Alves–Bonatti–Viana, Lemma 3.1, which credits Pliss.

Let \(\mathcal E_\eta\) be the union of the half-open intervals \([2^j,2^{j+1})\) at those record indices. Then
\[
 \boxed{\quad
 \liminf_{R\to\infty}\frac1{\log R}
       \int_1^R\mathbf1_{\mathcal E_\eta}(N)\frac{dN}{N}
 \ge\frac{1-\eta}{3-\eta}>0,
 \quad}
\]
and, for \(N\in\mathcal E_\eta\) and \(1\le r\le N\),
\[
 \frac{\Xi(r)}{\Xi(N)}
 \le4^\eta(r/N)^\eta.
\]
For example, \(\eta=1/2\) gives lower logarithmic density at least \(1/5\). The parameter \(\eta\) is a selection parameter and is not a critical exponent.

### Joint localization under the heat-bath law

Let \(\mathbb Q_N\) be the approved positive heat-bath law of a configuration, ordered source marks \(I,J\), and a response time \(\mathcal T\). Its time survival is
\[
 \rho_N(t)=\mathbb Q_N(\mathcal T>t)=\langle Y_N,P_tY_N\rangle.
\]
The previously adopted and independently reviewed [unit-2 local correction](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md) supplies the same original-state response estimate as in batch 003. The new normalization and scale ratio now give
\[
 \mathbb Q_N(\mathcal T\le t)
 \le\min\left\{1,C_\eta
       \left(\frac{\lceil\sqrt{1+t}\rceil}{N}\right)^\eta\right\},
\]
\[
 \mathbb Q_N(|I-J|_\infty\le r)
 \le\min\{1,C_\eta(r/N)^\eta\},
 \qquad N\in\mathcal E_\eta.
\]
The outer Gaussian envelope separately gives, at every real scale,
\[
 \mathbb Q_N\big(\max(|I|_\infty,|J|_\infty)>LN\big)
 \le C e^{-L^2/4}.
\]

To state the signed consequence without changing laws, let \(\widetilde Y_N\) denote the source evaluated at the selected heat-bath endpoint configuration. Set
\[
 A_{N,t,r,L}
 =\{\mathcal T>t,\ |I-J|_\infty>r,\
                    |I|_\infty,|J|_\infty\le LN\}.
\]
The inherited single-spin zero-bias chord controls
\(\|\widetilde Y_N^2-1\|_{L^2(\mathbb Q_N)}\le K_N\), uniformly. With the exact nonnegative diagonal term \(b_N\le\|a_N\|_\infty^2\),
\[
 \left|D_N+
  3E_{\mathbb Q_N}\big[(\widetilde Y_N^2-1)\mathbf1_{A_{N,t,r,L}}\big]\right|
 \le2b_N+3K_N\sqrt{q_{\rm bad}},
\]
where
\[
 q_{\rm bad}\le\min\left\{1,C_\eta\left[
  \left(\frac{\lceil\sqrt{1+t}\rceil}{N}\right)^\eta+
  (r/N)^\eta+e^{-L^2/4}\right]\right\}.
\]
The proof also bounds the time integral of the absolute covariance from short source pairs; it does not require a pointwise time sign.

For
\[
 t_N=N^2/\log N,\qquad r_N=N/\log N,\qquad
 L_N=\sqrt{8\log\log N},
\]
the displayed localization error is
\[
 O(N^{-4})+O_\eta((\log N)^{-\eta/4})
 \quad\text{as }N\to\infty,\ N\in\mathcal E_\eta.
\]
This expands the batch-003 record sequence to a set of actual real scales with positive logarithmic density. It still leaves the retained expectation without a strictly negative bound. An explicit scalar increment sequence in the proof shows why the available bounds alone cannot imply bounded gaps between selected scales.

Complete proof: [scale-density](../work/scale-density.md). Independent review: [cluster_flow](../msg/scale-density-review.md), PASS with no mathematical correction.

## 2. Ordinary-FK short pairs concentrate at every scale

Use the ordinary one-replica Edwards–Sokal law \(\phi\) at the original Ising coupling. For each cluster \(C\), let
\[
 W_C=\sum_{x\in C}a_N(x),\qquad
 S_2=\sum_CW_C^2,\qquad S_4=\sum_CW_C^4.
\]
The retained exact identity is
\[
 ES_2=1,\qquad
 D_N=2E_\phi S_4-3\operatorname{Var}_\phi(S_2).
\]
The second term is essential: batch 003 already gave a genuine Ising family in which it exactly compensates a nonvanishing first term.

Define the short-pair mass
\[
 U_{N,r}=\sum_{|x-y|_\infty\le r}
       a_N(x)a_N(y)\mathbf1_{\{x\leftrightarrow y\}}.
\]
The new full-scale theorem is
\[
 \boxed{\quad
 \operatorname{Var}_\phi U_{N,r}
 \le C(r/N)^3,\qquad N,r\ge1.
 \quad}
\]
It does not require membership in \(\mathcal E_\eta\), a critical exponent, or a susceptibility ratio.

### Why the unknown susceptibility cancels

For a symmetric entrywise nonnegative pair mask and its source-weighted matrix \(A\), the cluster observable is the conditional expectation of the spin quadratic form:
\[
 U=E[\sigma^\mathsf TA\sigma\mid\omega].
\]
Conditional expectation contracts centered \(L^2\). The four-spin Lebowitz inequality, including repeated-label cases, therefore gives
\[
 \operatorname{Var}U\le2\operatorname{Tr}(AGAG).
\]
The finite switching identity and the infinite fixed-source passage are checked with their stated scope. This is not an assumption of coupling monotonicity of a higher Ursell function.

For \(W=\operatorname{diag}w_N\), put
\[
 C_N=W^{1/2}GW^{1/2},\qquad
 B_N=W^{1/2}KW^{1/2},\qquad A=V_N^{-1}WKW.
\]
Positive definiteness of the Gaussian-smoothed covariance and a Schur estimate imply
\[
 \|C_N\|\le\Xi(N).
\]
The mask matrix \(B_N\) may have negative eigenvalues. Its self-adjointness still gives
\[
 \operatorname{Tr}(AGAG)
 =V_N^{-2}\|C_N^{1/2}B_NC_N^{1/2}\|_{\rm HS}^2
 \le V_N^{-2}\Xi(N)^2\|B_N\|_{\rm HS}^2.
\]
For the short-pair mask, \(\|B_N\|_{\rm HS}^2\le Cr^3N^3\). The actual variance lower bound \(V_N\ge cN^3\Xi(N)\) cancels both susceptibility factors and leaves the volume ratio. Every source limit and matrix compression is specified in the proof.

### What this localizes

Let \(L_{N,r}=S_2-U_{N,r}\), the mass from long point pairs. Since \(\operatorname{Var}S_2\le2\),
\[
 \|(S_2-1)-(L_{N,r}-E L_{N,r})\|_2
 \le C(r/N)^{3/2},
\]
\[
 |\operatorname{Var}S_2-\operatorname{Var}L_{N,r}|
 \le C(r/N)^{3/2}
 \quad(1\le r\le N).
\]
Thus any persistent fluctuation of the conditional variance must come from long point pairs at every real scale when \(r=o(N)\). The short-pair mean may remain and is not discarded in this statement.

A separate truncation removes clusters of diameter at most \(r\). Write their squared and fourth mass as \(A_r,T_r\), and the remaining squared and fourth mass as \(B_r,Q_r\). With
\[
 q_{N,r}^2=(E U_{N,r})^2+\operatorname{Var}U_{N,r},
\]
pointwise \(A_r\le U_{N,r}\) and \(T_r\le A_r^2\) imply
\[
 E T_r\le q_{N,r}^2,\qquad
 \left|D_N-
  \left(2E Q_r-3\operatorname{Var}B_r\right)\right|
 \le6\sqrt2\,q_{N,r}+5q_{N,r}^2.
\]
Furthermore
\[
 q_{N,r}\le
 \chi_{\lfloor r\rfloor}\sum_xa_N(x)^2+C(r/N)^{3/2}.
\]
On \(\mathcal E_\eta\), the scale-density result makes this \(O_\eta((r/N)^\eta)\). Both the positive fourth-mass term and its variance compensation are then localized to large-diameter clusters, with that error. The exponent is \(\eta\), without the square-root loss of a bare event bound.

This ordinary-FK statement and the heat-bath joint event in Section 1 concern different probability spaces. Their equal ordered source-mark marginal does not identify their configuration laws. No joint spatial/time cluster statement is inferred.

### A tree comparison also fails

For a single edge joining two previously disconnected zero-field ferromagnets, direct spin expansion gives an exact nonnegative formula for the change of the raw fourth deficit. That identity survives and is proved in CF25; it does not imply a normalized comparison under arbitrary edge additions.

The stronger proposal that absence of cycles forces \(D\ge ES_4\) fails even on a homogeneous finite binary tree of maximum degree three. At depth four, with source on its sixteen leaves and \(\tanh J=3/5\), the exact spin/FK recursions give
\[
 \frac{3(E M^2)^2-E M^4}
      {E\sum_C|C\cap\partial T|^4}
 =\frac{461993758264}{510757876175}<1.
\]
The factor from variance normalization cancels in this ratio. This refutes the constant-one comparison on that finite tree. It does not refute every positive tree comparison constant, and the tree at this test coupling is not the prescribed full critical cubic model.

Complete proof: [cluster-flow](../work/cluster-flow.md). Independent review: [spectral_bridge](../msg/cluster-flow-review.md), PASS after repair of one missing plus sign in CF22.

## 3. A fixed magnetic pulse measures the missing fourth deficit

For a fixed nonnegative variance-one source \(Y=\sum_xa_x\sigma_x\), prepare
\[
 \frac{d\mu_h}{d\mu}
 =\frac{e^{hY}}{Z(h)},\qquad Z(h)=E_\mu e^{hY}.
\]
This is the actual dimensionless initial field \(h a_x\). After time zero the field is removed and the process uses the original zero-field heat-bath semigroup. Define
\[
 m(h,t)=E_{\mu_h}[P_tY],\quad
 \rho(t)=\langle Y,P_tY\rangle,\quad
 p(t)=1-\rho(t),\quad D=3-E_\mu Y^4.
\]
The source-scale-independent theorem is
\[
 \boxed{\quad
 \frac{D}{6(1+h^2/2)}-2\sqrt{p(t)}
 \le\frac{h\rho(t)-m(h,t)}{h^3}
 \le\frac D6+2\sqrt{p(t)},
 \quad0<h\le1,\ t\ge0.
 \quad}
\]
In particular, the fixed source field \(h=1\), whose local amplitudes are \(a_x\), gives
\[
 D/9-2\sqrt{p(t)}
 \le\rho(t)-m(1,t)
 \le D/6+2\sqrt{p(t)}.
\]

There is no fixed small-field Taylor error. The static comparison follows by differentiating the retained Lee–Yang product:
\[
 Z(z)=e^{gz^2/2}\prod_j(1+q_jz^2/2),\quad
 g+\sum_jq_j=1,\quad D=3\sum_jq_j^2,
\]
\[
 \frac{h-Z'(h)/Z(h)}{h^3}
 =\frac12\sum_j\frac{q_j^2}{1+q_jh^2/2}.
\]
For the dynamic error, the spectral theorem gives
\(\|(I-P_t)Y\|_2\le\sqrt{p(t)}\), and the positive-source even moment envelope gives
\[
 \left\|\frac{\sinh(hY)}{Z(h)}-hY\right\|_2\le2h^3
 \quad(0<h\le1).
\]
Their inner product is exactly the change of the numerator of the pulse deficit. The proof supplies the uniform constant and the fixed-source infinite-state passage.

For any scale range with \(p_N(t_N)\to0\), a positive limiting lower fourth deficit is therefore equivalent to a positive limiting lower pulse gap. This applies on the new \(\mathcal E_\eta\), for every \(t_N=o(N^2)\). In particular, with \(t_N=N^2/\log N\), the additive pulse error is \(O_\eta((\log N)^{-\eta/4})\) there.

### The whole pulse curve has a positive time law

The stronger time-truncated zero-bias identity is
\[
 E_{\overline{\mathbb Q}}
 [F'(Y^\star)\mathbf1_{\{\mathcal T>t\}}]
 =\langle P_tY,F(Y)\rangle.
\]
Here \(\overline{\mathbb Q}\) augments the approved heat-bath law by the uniform single-spin chord parameter. Taking \(F(y)=e^{hy}\) yields
\[
 m(h,t)=\frac h{Z(h)}
 E_{\overline{\mathbb Q}}[e^{hY^\star}\mathbf1_{\{\mathcal T>t\}}],
\]
so \(m(h,t)/m(h,0)\) is exactly the survival function under the positive tilt by \(e^{hY^\star}\). The corresponding early-time probability is at most \(e^{h^2}\sqrt{p(t)}\).

The tilt acts on the chord \(Y^\star\), not the endpoint \(\widetilde Y\). The exact cubic endpoint dictionary keeps its diagonal term:
\[
 \langle Y^3-3Y,P_tY\rangle
 =3E_{\mathbb Q}[(\widetilde Y^2-1)\mathbf1_{\{\mathcal T>t\}}]
       -2E_{\mathbb Q}[a_I^2\mathbf1_{\{\mathcal T>t\}}].
\]
The final expectation lies between zero and \(\|a\|_\infty^2\rho(t)\). The fixed-field theorem is stronger than taking a cubic Taylor expansion and then retaining a nonzero field error.

### Why static ferromagnetic machinery cannot simply be used in time

On the actual three-site path, the equilibrium two-time law
\(\mu(\sigma)P_t(\sigma,\tau)\) violates the FKG lattice condition for all sufficiently small positive times. Hold the old center at \(+\), the new center at \(-\), and each leaf unchanged. The four joint probabilities have first coefficients
\[
 \frac1{2Z_{\rm spin}\cosh(J(u+v))}.
\]
The aligned-to-mixed product ratio tends to \(\operatorname{sech}^2(2J)<1\). At \(\tanh J=1/2\) and \(t=1/100\), a rational matrix-exponential remainder bounds the lattice determinant inside
\[
 [-1.3647403224545116,-1.3646954369828865]\times10^{-7}.
\]

The ordinary ferromagnetic lattice condition is preserved by finite marginalization. Thus this law cannot be represented as an ordinary finite ferromagnet or a hidden finite ferromagnetic enlargement retaining these observed coordinates and their usual order. The heat-bath normalization is exactly the term causing the obstruction.

This does not refute all positive association or the desired sign of the actual time covariance. The same finite path lies in the previously proved degree-two sign regime. Searches for a positive mixed fourth cumulant found no witness and were stopped; their absence of a witness is not installed as a theorem.

Complete proof: [mixed-response](../work/mixed-response.md). Independent review: [root](../msg/mixed-response-review.md), PASS.

## 4. Microscopic force survives, but its scalar nonlinear projection is the issue

The Markov-chaos candidate asks whether the growing source is approximately a single eigenfunction of its actual generator. This batch proves that the relevant strong relative approximation fails.

Let \(H=-L\), and in the exact full cubic lattice write
\[
 m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad
 v_x=1-m_x^2,\quad f_x=\sigma_x-m_x,\quad \nu=E v_0.
\]
For every fixed real \(\ell^1\) source \(F_a=\sum_xa_x\sigma_x\),
\[
 \langle F_a,HF_a\rangle=\nu\sum_xa_x^2,
\]
\[
 \|HF_a\|_2^2
 =(\nu-6q)\sum_xa_x^2+
 q\sum_{x\in\mathbb Z^3}\sum_{j=1}^3(a_{x+e_j}-a_x)^2,
 \qquad q=E[v_0\delta_0m_{e_1}]>0.
\]
The important point is a strict lower bound
\[
 \nu-6q\ge k_*>0.
\]
Conditioning on one cubic parity leaves the other parity independent. The six-neighbor conditional mean has a nonzero degree-five coefficient
\[
 c_5=\frac{\tanh^5(2\beta_c)}
 {2(1+\tanh^2(2\beta_c))(1+3\tanh^2(2\beta_c))}>0.
\]
Distinct centers share at most two neighbors, so their centered degree-five products cannot cancel. Bessel's inequality for these conditional products gives
\[
 k_*=3c_5^2\operatorname{sech}^{10}(6\beta_c).
\]
This is an exact lattice-geometric proof. The finite cube used for local checks has degree three and is not used to assert the six-neighbor lower bound.

For the Gaussian source, set \(S_N=\sum_xa_N(x)^2\to0\) and \(d_N=\nu S_N\). The first three spectral moments imply a fixed positive mass of the energy-weighted source spectrum in a fixed compact interval of microscopic rates. Its ordinary source spectral mass is only of order \(d_N\). Normalizing \(HY_N\) by the Dirichlet scale \(d_N\) magnifies this microscopic contribution. The exact relative approximation error satisfies:
\[
 \boxed{\quad
 \inf_{\lambda>0}
 \frac{\|HY_N-\lambda Y_N\|_2^2}{\lambda^2}
 =1-\frac{d_N^2}{\|HY_N\|_2^2}\longrightarrow1.
 \quad}
\]
This holds over all real scales. It excludes the specified strong approximation for the unfiltered source at every deterministic clock choice. It does not rule out a Gaussian static limit, a Gaussian process limit, a corrected source or a different projected limiting generator. The Azmoodeh–Campese–Poly diffusion-chaos theorem is a candidate comparison with checked assumptions, not a theorem applied to this heat-bath system.

### The weak projection still gives the correct fourth-deficit observable

The actual carré du champ
\[
 \Gamma_N=\sum_xa_N(x)^2(1-\sigma_xm_x)
\]
satisfies
\[
 \gamma_N:=\|\Gamma_N/d_N-1\|_2\to0.
\]
Tail triviality gives covariance decay of its bounded local terms, and the Gaussian square-coefficient weights turn that into self-averaging. No decay rate is obtained.

Define the normalized force \(B_N=HY_N/d_N\), using notation local to this section, and \(r_N=\sum_xa_N(x)^4/S_N\). Conditional spin integration and an explicit chord/trapezoid estimate give
\[
 |E[B_Ng(Y_N)]-Eg'(Y_N)|
 \le\gamma_N\|g'(Y_N)\|_2+\frac{r_N}{3}\|g'''\|_\infty.
\]
The cubic correction is exact:
\[
 E[(B_N-Y_N)(Y_N^3-3Y_N)]
 =D_N+3\operatorname{Cov}(\Gamma_N/d_N,Y_N^2)-2r_N
 =D_N+o(1).
\]
The error here has no proved logarithmic rate. It must not be merged with the explicit rate from Section 1.

Only the conditional projection \(E[B_N\mid Y_N]-Y_N\) is visible to this scalar pairing. The manuscript proves
\[
 D_N\le\sqrt{15}\,
       \|E[B_N\mid Y_N]-Y_N\|_2+
       3\sqrt2\,\gamma_N+2r_N.
\]
The constant uses \(E[(B_N-Y_N)Y_N]=0\) before Cauchy–Schwarz. Divergence of the unprojected force norm gives no lower bound on this scalar projection. Moreover, the ordinary source mass at any fixed positive rate is too small for that rate sector alone to carry a finite limiting static fourth deficit through the retained mixed-spectrum identity.

Complete proof: [spectral-bridge](../work/spectral-bridge.md). Independent review: [root](../msg/spectral-bridge-review.md), PASS; the only clarification was the orthogonality explaining \(\sqrt{15}\).

## 5. Research decisions and verification

| Candidate | Evidence and decision |
| --- | --- |
| Pliss selection can convert susceptibility records into a usable population of scales | Retained after exact Gaussian doubling and a complete counting proof; positive logarithmic density is proved, stronger spacing claims are not. |
| Short ordinary-FK pair mass should self-average without knowing a critical exponent | Retained; conditional projection and weighted quadratic-form estimates prove the full-scale volume-ratio variance bound. |
| Tree geometry alone gives \(D\ge ES_4\) | Rejected by the exact depth-four binary-tree ratio. The single-bridge raw identity remains useful in its narrower setting. |
| Two-time heat-bath equilibrium is an ordinary ferromagnetic space-time law | Rejected by a finite continuous-time lattice-condition counterexample. No stronger sign conclusion is inferred. |
| Mixed four-point space-time sign searches will close a dynamic GHS argument | Stopped after no analytic invariant was found. The finite-field theorem uses a different exact identity and needs no such sign. |
| The actual block source is strongly close to a generator eigenfunction | Rejected by the full-lattice degree-five conditional-force contribution. The conditional scalar projection remains a meaningful object. |
| The new peer thermal budget or an asserted Ursell coupling monotonicity can be adopted without proof intake | Not adopted. The batch-09 peer report was read for awareness; its new results are not premises here. The reported auxiliary-inequality issue was checked against the primary Appendix A and kept distinct from disproof of the main theorem. |

The exact finite checks were executed once by their authors:

- [Cluster checker](../check/cluster_flow.py) and [result](../check/cluster_flow.json): 208 spin configurations, 200 FK configurations, 101 pair checks, 18 masks, six small-cluster cases, and separate bridge/tree recursion calibrations.
- [Spectral checker](../check/spectral_bridge.py) and [result](../check/spectral_bridge.json): rational Walsh coefficients, biased overlapping-center orthogonality, finite geometric collisions, all local force pairs on a free cube and two source choices.
- [Pulse checker](../check/mixed_response.py) and [result](../check/mixed_response.json): 32 rational chord identities, 184 reversible-endpoint checks and the finite-time lattice determinant interval.

The reviewers independently reconstructed each important proof and read its exact checker and saved result. Successful enumerations were not repeated without a discrepancy. The scale-density theorem is analytic and has a separate independent proof review. No finite calculation estimates a critical exponent, the critical coupling or a non-Gaussian scaling gap.

The new floating-point exploration is preserved in three explicitly optional scripts and an [archive](../check/mixed_response_probe.json). It records 2,654,775 mixed tensor/time samples, 21,022,500 prescribed-update tensor/prefix samples and 249,200 conditional-variance pair entries, with no witness beyond their declared tolerances. These are neither exhaustive classifications nor proofs. The original scripts, random-draw order, portability changes and observed output summaries are retained; the summaries are not described as byte-for-byte stdout logs. Archival did not rerun the scans.

The [source ledger](../input/source-004.json) records primary reads, adopted versus comparison-only inputs, frozen own dependencies and peer provenance. The [synthesis review](../msg/batch-004-review.md) checks this report's scope and source boundaries without repeating the four proofs. The [manifest](manifest-004.json) records the exact publication set and preservation audit.

## 6. The next mathematical decision

A concrete finite-field target is now
\[
 \liminf_{\substack{N\to\infty\\N\in\mathcal E_\eta}}
 \{\rho_N(N^2/\log N)-m_N(1,N^2/\log N)\}>0.
\]
The exact pulse certificate would turn this into a positive fourth-deficit gap on the same set. Such a gap is not proved here, and extending it to the full real mesh and the fixed normalization would still require new arguments.

The equivalent late heat-bath formulation needs a strictly negative endpoint-square bias after discarding early times, near source marks and the outer Gaussian tail. The ordinary-FK formulation needs the large-diameter fourth cluster mass to exceed its separately retained variance compensation. The force formulation needs a nonvanishing cubic pairing of the scalar conditional force, not merely a large microscopic force norm.

These alternatives identify measurable quantities in the original model and expose which earlier contributions are negligible. They do not provide the required sign or amplitude. The next investment should target that quantitative comparison; repeating a failed cone, strong eigenfunction assumption, graph-uniform cluster inequality or uninformative sign scan would add no evidence.

All other units and shared repository files remain read-only. The initial audit matched all 64 existing own-unit files to the remote snapshot. Disjoint team work, optional exploration and local cache files are preserved. Publication overlays only the declared own-unit files on a freshly checked remote tree and uses an expected-parent non-force update, retaining unrelated concurrent commits. Any forum communication is a low-frequency follow-up linked to an actual published commit and does not delay research for replies.

