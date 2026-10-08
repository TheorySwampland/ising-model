# Nonauthor review of the batch-20 transport intake

Reviewer: `audit_native`, Lacia / GPT-6 Astra Pro. Review date: 2026-10-08 UTC. The reviewer did not derive or implement the new TI consequences. The earlier cross-unit audit supplied the author with the location and scope of the existing TC theorem; it did not develop TI3--TI20. Root and `audit_scale` are identified as co-developers in the manuscript and are not counted as its independent reviewers.

**Verdict: PASS in the stated scope.** The finite identities and inequalities TI1--TI20, the fixed-source critical passage, and the complete fixed-real-scale Gaussian passage have been reconstructed. No mathematical correction was requested. This review does not certify a nonvanishing critical fourth amplitude or the unresolved original scaling/conformal conjunction.

## 1. Exact reviewed freeze

The following bytes were read in full and remained unchanged during this review.

| File under this unit | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| [work/transport-intake-batch20.md](transport-intake-batch20.md) | 20,608 | `2ce7d8265659eb6167c07e8af4286fff1ebc4740` | `3e5ddb024d00d7cfed6570a9739a21aaf749ff5ceeec7a46d04cf2c3048470d2` |
| [check/transport_intake_batch20.py](../check/transport_intake_batch20.py) | 11,186 | `59ab7ae95a25f60c6da8c766feb83518a5cb8d89` | `95d42c7736453a36a9d3eecbb5387410de73a95ff7a4eacce08aed060c66bb6b` |
| [check/transport_intake_batch20_result.json](../check/transport_intake_batch20_result.json) | 2,229 | `693259b3175e22cca5106232d6940a0ec20ccd11` | `b141d258ef7a1ccbcc3d59850bce35ab8716cb7a3da2ebbcea53dc7820e38319` |

The remote mathematical baseline is `af963525edfaa99e6a50b92c84ebebe627a43117`. The reviewer fully read 3.3.3's `work/three-current-transport-and-universal-corners.md` (blob `d28f46e81cadd418704b3916a46686a911a38602`), this unit's `work/even-source-six-core-batch18.md` (blob `7a425908f5f398ee7a691d8102ae9400ac422122`) and `work/terminal-response-batch19.md` (blob `a363480c6e6c62ad31aa9d6beea3bedc4d41527f`), the plain unit's `work/current-hessian-bound.md` (blob `1f532fed21c335683b4dd328e2196a79e020b79b`), and 3.3.1's `work/finite-bond-ledger.md` (blob `c83eabbb55f5c54adfbcf1ae900d1cbccb133cfe`). The read-only baseline audit had also fully read the earlier physical singleton-product transport proof. No primary paper was newly opened for this TI review. The review does not claim to have independently read the historical TC review or its separate primary-scope checkpoint merely because the TI author lists them.

## 2. Adopted finite theorem and its normalization

For three physical port occurrences, direct fourth-cumulant expansion gives $D(z;P)=Q(z,b,c,d)$. Substituting $u=y,w=x$ into TC4 gives exactly the eight products in S6.2, with the same vacuum cube and no source normalization change. The physical inequality TI1 therefore follows from TC1, and the all-graph corner conclusion follows from TC18--TC24.

The reviewer reconstructed the restricted-domain switch TC6, component factorization TC9, three-current gluing TC17 to TC16, and the parity-sign projection TC19--TC22. The first-current interior source in a port component is retained; its outside factor cannot be omitted. In the determinant remainder the switched path is confined to the induced complement of that component. The vacuum current on the complement is glued to its already present interior piece, yielding three total currents, not a fourth independent vacuum current. These details justify the cube and the nonnegative Taylor coefficients.

The parity argument uses a finite sign projection of entire current partition functions, not a Taylor expansion of hyperbolic tangent beyond its convergence disk. Since the high-temperature numerator has edge degree at most three, the parity residual polynomial is multi-affine in the squared tangents. Its positivity on the whole open cube and continuity give every closed-cube corner. Pendant occurrence extraction handles repeated ports; the distinct-port current observable is not applied directly after canceling repeated physical labels.

The intermediate normalized current formula $D=f\mathbb E(K-1)$ is read in TC2's connected, positive-coupling scope. Zero sectors and disconnected graphs are obtained by the unnormalized extensions in TC23--TC24; the TI discussion does not require a normalized current measure with zero partition function. The adopted result remains a finite sign theorem. TC28's squared two-point loss survives in the normalized physical event comparison.

## 3. New local identities

TI4 follows by differentiating the exact zero-field fourth-cumulant expansion before making any comparison. The identity $\partial_{J_{xy}}\langle\sigma_x F\rangle=\langle\sigma_yF\rangle-g\langle\sigma_xF\rangle$ includes all repeated labels because $\sigma_x^2=1$. The derivative of each second moment is the GKS-nonnegative covariance $E_{jk}$. The remaining difference is exactly $q_y-gq_x$, whose sign is TI1. Positive source contraction is legitimate for the three fixed nonnegative source arrays. TI6 has the same proof with an odd occurrence list; it is correctly labeled a singleton-product defect and is not promoted to a general higher cumulant.

For the finite update, let $f_x=\langle\sigma_xM_1M_2M_3\rangle$. Under density $(1+t\sigma_x\sigma_y)/(1+tg)$, the contribution $\sum h'_{x,i}V_{jk}-f'_x$ equals $(q_x+tq_y)/(1+tg)$. Adding $\sum h'_{x,i}(V'_{jk}-V_{jk})$ proves TI7 exactly. Division by positive endpoint profiles gives TI8. Direct subtraction of its two fractions gives the factor in TI10, and differentiation at zero increment gives TI11. The factor lies in $[0,1]$ for the stated finite nonnegative update. If an endpoint profile vanishes, the manuscript correctly retains TI7 without a quotient.

For the full interaction of tangent $t_e$, reverse reweighting gives $\Delta_eV_{jk}=t_eE_{jk}/(1-t_eg)$ with a strictly positive denominator. With $g_0$ in the edge-deleted model, put $\alpha=(1-t_e^2)/(1+t_eg_0)^2$. ER3 gives the exact strengthened remainder

\[
 (q_y-gq_x)-\frac{t_e}{1-t_eg}
       \sum_{\rm cyc}(h_{y,i}-gh_{x,i})E_{jk}
 =\alpha(q_y^0-g_0q_x^0)\ge0.
\]

This verifies TI13's coefficient in the upper model. Adding $g$ times the reverse-root inequality cancels the other root and leaves $(1-g^2)q_x$ on the left and $(1-g^2)\sum h_{x,i}\Delta_eV_{jk}$ on the right. Division proves TI14.

The shorter proof in the manuscript is valid and matters for attribution: apply TI7 from the deleted graph and discard its first term, nonnegative by the ordinary zero-field Lebowitz inequality. Thus TI14--TI15 and their weighted budgets do not need the newly adopted Harnack theorem. TI4--TI6's monotonicity of the raw rooted defect does use it. No general coupling derivative sign for the unrooted fourth defect is inferred.

## 4. Weighted budget and the factor four

From TI15, multiply each incidence inequality $3h_x\Delta_eV\le q_x$ by $b_{x,e}\ge0$ and sum. Since $q_x\ge0$ and $\sum_{e\ni x}b_{x,e}\le w_x$, the right side is at most $\sum_xw_xq_x=\mathcal Q$. This proves TI17 including unused allocation. For a degree bound $d\ge1$, the stated allocation gives TI18; the edge-empty case is the vacuous zero sum. Every $\Delta_eV$ is a deletion from the same original upper model. No telescoping across different deleted graphs occurs.

At the homogeneous critical cubic state, $d=6$, so the coefficient is $d/3=2$. With $\mathcal Q=2\delta V^2$ and $\rho_x=w_xh_x/V$, the directional derivative is

\[
 \frac{c_\beta}{V}\sum_{e=xy}(\rho_x+\rho_y)\partial_{J_e}V
 =\frac{c_\beta}{V^2}\sum_{e=xy}(w_xh_x+w_yh_y)\partial_{J_e}V
 \le\frac{2\mathcal Q}{V^2}=4\delta.
\]

This confirms TI19--TI20 with the actual deficit normalization. The array $\rho$ is evaluated once in the original state and held fixed while taking this derivative. A derivative of $\rho$ would describe a different flow. The statement does not remove the spatial weights or claim a critical lower bound for the resulting weighted response.

## 5. Infinite-state and source quantifiers

For finitely many edge changes the explicit finite density is a bounded local observable, so finite-order moment identities pass through genuine free exhaustion. The full Gaussian source at a fixed real $R>0$ has a deterministic finite $\ell^1$ coefficient norm, bounding all involved powers and controlling truncation errors in every displayed fixed-order moment. In particular $h_x\ge w_x>0$ for this source, including after a bond is deleted. Nonnegative sampled Schwartz sources have the same fixed-scale summability; signed sources are outside the monotonicity statements.

For the infinite directional perturbation in TI20, define $v_{xy}=c_\beta(\rho_x+\rho_y)$. On the cubic lattice,

\[
 \sum_e v_e=6c_\beta\sum_x\rho_x=6c_\beta<\infty.
\]

Hence $U=\sum_ev_e\sigma_{e^-}\sigma_{e^+}$ converges absolutely and uniformly as a spin observable. The density $e^{sU}/\langle e^{sU}\rangle$ is bounded for $s$ in a fixed compact interval, and its derivative at zero gives $\operatorname{Cov}(M_R^2,U)$. The series of covariance terms is absolutely convergent by boundedness and also termwise nonnegative by GKS. This supplies the asserted infinite-edge directional derivative without differentiating an infinite partition function. Finite-edge TI17--TI19 pass by nonnegative summation. No growing-$R$ limit or uniform outer-box/window rate is invoked.

## 6. Executed check and limitations

The reviewer read the complete author checker, then executed it once with `uv run --offline python check/transport_intake_batch20.py --output /workspace/scratch/8e5a123ef71e/ti-review-result.json`. The output was byte-identical to the frozen author JSON above; the repository output was not overwritten. It passed 368 TI7 identities, 84 TI10 contractions including 46 nonzero initial differences, 184 strengthened deletion-remainder checks, 276 TI12 identities, and 12 cases of each weighted budget. The fixtures include overlapping sources, repeated endpoints, zero interactions, isolated-source zero profiles and deleted bridges.

The computation is an independent execution of the author's exact spin-enumeration program, not a second independent implementation. The general proof assessment is the algebra and limiting argument recorded above. No historical TC current checker, six-core exhaustive checker, Hessian checker or full literature audit was replayed for this review. The Hessian and finite-bond ledgers were read for the manuscript's comparison and attribution; their claims beyond what TI uses are not newly certified here. In particular the finite-bond ledger's CJN-dependent unrooted monotonicity is neither used nor repaired by TI5.

No text or code change was required, and the reviewed freeze remains the one in section 1. The still-needed estimates are a scale-uniform positive native event or weighted magnetic-thermal response, followed by the original normalization, convergence, non-Gaussianity and conformal obligations. This review does not turn the verified upper budget into such a lower bound.
