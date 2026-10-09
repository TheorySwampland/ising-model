# MR23: original source-potential saturation remains microscopic

Ising 3.3.3, 2026-10-09 UTC. Author of this bounded exploration and source-use checkpoint: review_native_initial_cost. Root supplied the research question and source navigation, not the calculation below. This is an author-side, unreviewed route diagnosis, not a new positive Binder theorem, an independent review of any ancestor, or a claim of priority for the elementary DSS consequence. All previously frozen manuscripts remain unchanged.

The original task remains open. This intake used actual main bff9c50526343056072c624a5748893f97f8d364 and its returned tree ed92f34f460362ad2f3f0f65df33856ae4ccdccc (11,549 entries, not truncated). Every exact source identity and fresh/retained/selected reading distinction is in the companion metadata.

## 1. The fixed original question and the already paid result

Let the state be the free critical nearest-neighbor Ising state on Z³, with dimensionless exponential field coefficient h. Keep the full original source and variance:
\[
 w_R(i)=e^{-|i|^2/(2R^2)},\quad X_R=\sum_iw_R(i)\sigma_i,\quad
 W_R=\sum_iw_R(i),\quad V_R=E X_R^2,\quad
 \delta_R=\frac{3V_R^2-E X_R^4}{2V_R^2}.
\]
MR23 asks for a fixed u≥2 and a scale-independent θ<1 such that
\[
 E_R(u)=\frac{W_Rm_c(u/\sqrt{V_R})}{u\sqrt{V_R}}\le\theta.
\]
It suffices instead to bound the actual inhomogeneous response
\[
 \frac{M_R(u)}u
 =\frac{E[X_R e^{uX_R/\sqrt{V_R}}]}
        {u\sqrt{V_R}\,E[e^{uX_R/\sqrt{V_R}}]}
\]
strictly below one. The latter is bounded above by E_R(u); they are not the same observable.

MR's finite Lee–Yang formula already relates the actual response deficit to the fourth defect, including all repeated physical labels. LC already proves, with m_R=m_c(W_R/V_R)→0,
\[
 \delta_R\ge\frac{3V_R}{4m_R^2W_R^2},
 \qquad
 \frac{\delta_R}{\lambda_R/R^3}\longrightarrow\infty,
 \qquad \lambda_R=\sum_iw_R(i)G(0,i).
\]
The second conclusion uses the existing full-Gaussian comparability V_R≍λ_R R³ and W_R≍R³. It still supplies no nonzero limiting δ_R. Its magnetic input is used at a growing normalized field, not automatically at any fixed u.

## 2. A source-preserving upper bound and its precise cost

On a finite free zero-field ferromagnet, fix w≥0 and write F_i=(G_0w)_i and m_i(t)=E_{tw}σ_i. The normalized boundary-influence consequence of DSS is
\[
 0\le\operatorname{Cov}_{tw}(\sigma_i,\sigma_j)
       \le (1-m_i(t)^2)G_0(i,j).
\]
For distinct i,j, divide covariance by Var(σ_i): it is half the conditional expectation jump at the pinned spin i. DSS Theorem 1.1 bounds that jump by its zero-field value 2G_0(i,j). The diagonal is an equality. Thus
\[
 \frac{d}{dt}\operatorname{arctanh}m_i(t)
 =\frac{\sum_jw_j\operatorname{Cov}_{tw}(\sigma_i,\sigma_j)}
        {1-m_i(t)^2}\le F_i,\qquad
 m_i(t)\le\tanh(tF_i).
\]
Finite couplings and finite t keep |m_i(t)|<1. This calculation uses the actual tilted spin law and its true partition function; it is neither a current-conditioned spin law nor an independent-site approximation.

Apply this at t=u/√V_R, retaining the original V_R. At fixed R, first pass finite sources through free outer boxes; then restore the summable full Gaussian source. The deterministic spin tail is at most the source ℓ¹ tail, and the fixed-R tilt is bounded by exp(uW_R/√V_R). These facts pass the expectations and normalizers. GKS and dominated source sums pass F_i. The result is
\[
 \frac{M_R(u)}u\le T_R(u):=
 \frac1{u\sqrt{V_R}}\sum_iw_R(i)
       \tanh\!\left(\frac{uF_i}{\sqrt{V_R}}\right).
\]
No infinite susceptibility or derivative of an infinite homogeneous-field pressure was substituted.

This apparently sharper replacement for the homogeneous upper bound has an exact scale obstruction. The already established Gaussian estimates are
\[
 \lambda_Rw_R(i)\le F_i\le\lambda_R,\qquad
 V_R\asymp\lambda_RR^3,\qquad
 \lambda_R\le C R^2.
\]
Set μ_i=w_R(i)F_i/V_R and a_i=uF_i/√V_R. Then Σμ_i=1 and T_R(u)=Σμ_i tanh(a_i)/a_i, with the continuous value one when a_i=0. For every fixed u>0, max_i a_i²≤C_u λ_R/R³→0. The Taylor remainder is therefore uniform over the complete infinite source:
\[
 1-T_R(u)
 =\frac{u^2}{3V_R^2}\sum_iw_R(i)F_i^3
   \left[1+O_u\!\left(\frac{\lambda_R}{R^3}\right)\right]
 \asymp_u\frac{\lambda_R}{R^3}\longrightarrow0.
\]
Indeed, the cubic sum lies between λ_R³Σ_iw_R(i)^4 and λ_R²V_R; both are comparable to λ_R³R³. The relative remainder follows from Σμ_i a_i⁴≤(max_i a_i²)Σμ_i a_i². All statements are valid for all sufficiently large real R and do not require a critical exponent or selection of SQ.

Consequently this particular upper certificate cannot yield a fixed θ<1. It only recovers the order already paid by the old endpoint-capture/CAP estimate, which LC strictly improves in ratio. It does NOT show M_R(u)/u→1, does NOT disprove MR23, and does NOT rule out a genuinely collective response comparison. No amplitude theorem is claimed for composing these old inequalities.

## 3. Bounded source exclusions and exact applicability

The newly read P332 balanced-source-radial-curvature main (295 LF) and its entire review (232 LF) use the auxiliary killed Gaussian precision βc(6I−A), a stationary first covariance jet, fixed finitely supported lattice probes, and finite differentiation before the volume limit. The zero-total-mass classification and negative logarithmic row-subtraction cost are not original Ising magnetic-response bounds. They supply neither a positive-parameter thermodynamic family nor a uniform changing-Schwartz-source estimate.

P339 magnetic-amplitude main (310 LF) and entire review (200 LF) already separate the relevant mechanisms. Their actual integer-current edge insertion bounds the local fourth contraction, but its normalized sum in controlled cubic boxes is O(R⁻³), not the full double-source contraction. Their 605 self-avoiding continuation count proves 5 tanh βc>1. Hence the six-regular-tree response, taken at positive field before infinite depth, has a nonzero h↓0 intercept. Such a tree upper envelope cannot pay MR23 after original Gaussian normalization. The finite forest joint-concavity theorem is not a theorem on cubic graphs with cycles.

The new primary arXiv:2609.20866v1 uses βc=atanh(1/(Δ−1)), the TREE threshold. Its bound C(√n+nε), ε=((Δ−1)tanhβ−1)+, has a fixed positive ε at cubic βc and gives no needed scale improvement. Its uniform-field magnetic bound is likewise not a cubic critical equation of state. The complete mathematical article was read; its dynamical ancestors were not independently reviewed.

The original-unit boundary-magnetization and magnetic-mass notes were screened only through LF1–95 each. Their positive power improvements require an additional correlation-decay exponent; they are not unconditional cubic inputs. The P337 batch008 report was screened only through LF1–75: its radial phase law changes the spin model. No result from its unexamined main proofs is used here. The full P332 batch87 report is navigation, not a substitute for its separate proofs.

## 4. Disposition and limits

The finite normalized-DSS consequence and its original-Gaussian scale diagnosis above were checked analytically by this author. The reading pass found no paid fixed-u response loss beyond the existing MR/LC inputs. A useful next estimate must control collective magnetic response at the original variance scale; coordinatewise saturation, a supercritical tree envelope, or an auxiliary Gaussian zero-parameter coefficient cannot stand in for it.

This record is deliberately not a new named criterion or a new theorem-review package. It adds no ancestor vote and contains no positive Binder, native-floor, fixed pure-power, all-real uniqueness or conformal closure claim. No shell, mathematical program, enumeration, received helper, peer modification, path/tree/ref update or Forum post was used. Only exact-source retrieval, text identity calculations and these two new immutable checkpoint blobs are authorized.
