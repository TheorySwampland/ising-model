# Cubic amplitude handoff

**Unit:** Ising 3.3.7. **Batch:** 006. **Author:** cubic_amplitude006. **Date:** 2026-10-09 UTC.  
**Status:** complete mathematical draft and one exact-check run; nonauthor review pending.  
**Current research snapshot supplied by root:** `4c5ab3950fe35f0e3679c61fe2e936183966ab2c`.

## 1. Exact deliverable and freeze

Only the following new own-unit paths were written. No existing publication, other unit, shared file, remote ref, or forum was mutated.

| File | Bytes | SHA256 |
|---|---:|---|
| [work/cubic-amplitude.md](../work/cubic-amplitude.md) | 30985 | `2e2ff8e1d4856ccbc7c17c4a5b7469b51bf8ace472509b826b25f0ad51180aa8` |
| [check/cubic_amplitude.py](../check/cubic_amplitude.py) | 6269 | `b1b1281d682643d4b7ca44122858de25a9f78143bac19f01f69cfa6a79e890a8` |
| [check/cubic_amplitude.json](../check/cubic_amplitude.json) | 4514 | `0f85af551f5800c17b7a4ebdaf33782ed8b28753c781e33c9a44170abe1f3ae0` |

This handoff has no self-hash. The table identifies the mathematical freeze before independent review; any subsequent mathematical edit must be recorded with its reason and a new hash.

## 2. New statement and contribution

The same original positive Gaussian source as batch005 is used. Write
\(Y_N=F_N/\sqrt{V_N}\), \(d_N=E(Y_NHY_N)\), \(u_N=E(HY_N)^2\),
\(\lambda_N=d_N/\sqrt{u_N}\), \(\alpha_N=d_N/\sqrt{u_N-d_N^2}\),
\(X_N=HY_N/\sqrt{u_N}\), and
\(R_N=(X_N-\lambda_NY_N)/\sqrt{1-\lambda_N^2}\).
The approved original force covariance, positive bulk coefficient and variance bounds give
\(c/N\le\lambda_N\le C/\sqrt N\), \(\alpha_N\asymp\lambda_N\).

The principal theorem CA6 is uniform for compact \((s,z)\in\mathbb R\times\mathbb C\):
\[
 Ee^{isR_N+zY_N}
 =e^{-s^2/2}\left[M_N(z)
    +is\alpha_N\{zM_N(z)-M_N'(z)\}
       -\tfrac12s^2C_N(z)\right]
        +O(\alpha_NN^{-1/2}),
\]
where \(M_N(z)=Ee^{zY_N}\),
\(C_N(z)=E[(J_N-1)e^{zY_N}]=O(N^{-1})\), and
\(J_N=\Gamma(A_{b_N},X_N)\), \(HA_{b_N}=X_N\).
The even-in-force coefficient \(C_N\) is retained: the available bounds do not imply \(C_N=o(\alpha_N)\).

Root suggested the real positive-source experiment and independently checked its Lee–Yang bracket. With the actual field \(h a_{N,x}\), define
\(d\mu_{N,h}=e^{hY_N}d\mu/M_N(h)\), \(m_N(h)=E_{N,h}Y_N\).
Taking the imaginary part of CA6 cancels \(C_N(h)\), yielding
\[
 \frac{E_{N,h}\sin(sR_N)}{\alpha_N}
 =s e^{-s^2/2}\{h-m_N(h)\}+O_{s,h}(N^{-1/2}).
\]
The observable \(R_N\) keeps the **zero-field force** \(f_x=\sigma_x-\tanh(\beta_c\sum_{y\sim x}\sigma_y)\). It is not recentered in the tilted Gibbs state. For fixed \(h>0\),
\[
 \frac{h^3D_N}{6(1+h^2/2)}\le h-m_N(h)\le\frac{h^3D_N}{6},
 \qquad D_N=3-EY_N^4.
\]
Thus this is a quantitative positive comparison for the **rescaled bounded response**, up to an additive vanishing error. It gives no unconditional finite-\(N\) positivity when \(D_N\) is below that error and no independent positive gap for \(D_N\).

The parallel zero-field version CA49–CA50 gives
\[
 \frac{E[\sin(sR_N)\sin(tY_N)]}{\alpha_N}
 =s e^{-s^2/2}\{t\phi_N(t)+\phi_N'(t)\}+O(N^{-1/2}),
\]
with a negative Lee–Yang bracket comparable to \(-D_N\) for \(0<t<\sqrt2\).

The genuine additional control beyond the inherited linear-force/cubic identity is the full uniform order-\(\alpha_N\) expansion against bounded odd force probes and a finite real magnetic source. Leading force Gaussianity alone has no error sufficient to justify this division.

## 3. Proof mechanism to audit

The whole proof is included in the manuscript; no external CLT, Edgeworth theorem, mixing rate, strict anomalous exponent, diffusion-chain approximation, or pointwise sign of \(J_N\) is assumed.

1. **CA11–CA17: fixed finite graph.** A labeled-edge coloring bijection proves same-graph switching. A component-parity union bound gives the one-step Gaussian pairing inequality. For two disjoint even sets, after switching one cross pair, every Gaussian pairing of the remaining odd sets has another cross factor. This proves a bound by a support-dependent constant times the square of the maximal cross correlation. A sharper even-set/two-spin bound is proved separately, with every coincidence case addressed explicitly.
2. **CA18–CA21: original state and even local average.** Pass the finite spin inequalities through free boxes with marks fixed. MMS plus \(\chi_R\le CR^2\) gives \(G(x)\le C/(1+|x|)\). Walsh expansion of bounded even local observations then gives covariance \(O((1+|x-y|)^{-2})\). Summing weighted covariances yields \(L^2\) averaging error \(O(N^{-1})\). This closes the even-observation candidate explicitly left open in local-noise.md.
3. **CA22–CA25: improved cubic correction.** The sharper two-spin estimate, the positive source, and positive-definite Gaussian convolution yield \(|\operatorname{Cov}(B_x,Y_N^2)|\le C\Xi(N)/N^3\). Insert this into the already reviewed exact SB28 to improve its correction to \(C\Xi(N)/N^3\le C/N\). The old identity is labelled inherited, not newly proved.
4. **CA28–CA32: original force coefficient.** \(J_N\) is a sum of seven bounded even local observations with diffuse Gaussian weights; \(K_N=\Gamma(Y_N,Y_N)/d_N\) is another. Both have \(L^2\) fluctuations \(O(N^{-1})\) and bounded sup norm. In addition, locality gives \(\sum_x|b_{N,x}|\sup|\delta_xJ_N|=O(N^{-3/2})\). The common spatial profile gives the exact cross identity \(\Gamma(A_{b_N},Y_N)=\lambda_NK_N\).
5. **CA34–CA40: weighted coefficient equation.** The potentially delicate tilted second moment is paid by Hölder with exponents \(4/3,4\):
   \[
   E[(J_N-1)^2e^{hY_N}]
   \le C_h(E|J_N-1|^2)^{3/4}=O_h(N^{-3/2}).
   \]
   The boundedness of \(J_N\) and Lee–Yang exponential envelope are essential. Cauchy–Schwarz gives weighted first deviations \(O_h(N^{-1})\). A discrete product rule adds a deterministic derivative error \(O(N^{-3/2})\). Hence the coefficient-weighted characteristic function has a closed approximate Gaussian ODE.
6. **CA41–CA45: integration and orthogonalization.** First solve the coefficient-weighted equation, then the original joint equation. Retain \(-s^2C_N/2\), shift the source by the exact residual relation, and bound the remainder by \(\lambda_N^2+\lambda_N/N+N^{-3/2}\). Dividing by \(\alpha_N\) costs at most \(CN^{-1/2}\), using both sides of CA4. All bounds hold at every sufficiently large real scale, with no subsequence extraction or spin-law convergence assumption.

The original state and all coefficients are fixed before source truncations. At fixed \(N\), all sources are \(\ell^1\), the fields and exponentials are bounded functions of the configuration, and the relevant sums converge uniformly. This supplies the infinite-source conditional identities without any changing-boundary shortcut.

## 4. Exact check and validation scope

The new checker ran once, successfully, via the required runtime:

`uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/check/cubic_amplitude.py`

It uses integer unnormalized spin weights for rational \(\tanh K_e\), followed by an exact Walsh transform. The five finite graphs are a disconnected pair, a heterogeneous four-site path, a square, a six-leaf star, and a heterogeneous cube. These graphs test the general finite-graph lemma; they are not declared to be the infinite critical model.

| Check | Count |
|---|---:|
| Spin atoms | 432 |
| One-step Gaussian pairing inequalities | 784 |
| Even-set/two-spin covariance inequalities | 11712 |
| Of these, coincident or overlapping marked-site cases | 9176 |
| Disjoint even-set first-crossing bounds | 1824 |
| Disjoint even-set two-crossing bounds | 1824 |

Every assertion passed. The script contains no approximation to \(\beta_c\), no stochastic sampler, and no old force or sign scan. It verifies finite algebra and combinatorial inequalities, not the infinite-volume or asymptotic theorem. The latter requires the analytic proof in the manuscript. No repeat run is required absent a concrete mathematical or code concern.

## 5. Source identity and adoption boundary

The complete unit ENTRY.md, input/problem.md and input/README.md and root AGENTS.md were read; AGENTS2.md was not read. The following exact published files supply the adopted input:

| Source | SHA256 | Used part |
|---|---|---|
| spectral-bridge.md | `602d327fb15b91f9238be80ff8602b14dbfc6fcce191c5f0e437d007171475d5` | SB1–SB11 original force covariance and domain; SB28 inherited identity |
| effective-memory.md | `ff162246cbed3e164e41a106a0eaf13b94664396880a12bafe35d068f3ba8251` | exact score, derivative and exponential bounds; no first-order theorem imported |
| local-noise.md | `00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd` | LN1–LN2 infrared/free-state passage and LN6 convolution |
| cluster-compensation.md | `ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3` | CC8 MMS; CC10–CC11 Gaussian convolution |
| scale-density.md | `09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1` | Gaussian scale identities and critical source lower bound |
| zero-spectrum.md | `03d4642c4527d4425f7043c8b98b28e26f67868a94b210ef2ae743a656cb6c8f` | exact positive-source Lee–Yang product and fourth-deficit identity |

Fresh primary inspection: [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973), Section 3.1 through equation (3.7), and Section 5.1, Proposition 5.1 through (5.4). Root may reopen this URL if web citations are needed. The switching proof actually needed here is self-contained; MMS is the already reviewed imported reflection-positivity fact. No dimension-four triviality assertion is used.

Root supplied report-level information about Ising 3.3.5 batch23 at the current snapshot (report blob `822a82b6c96977175c94ec7709f21817d060843b`), concerning a Gaussian-channel cubic variance and an actual posterior fourth-order budget. Their full manuscripts were not read by this author and no theorem from them is used here. The present source tilt is defined directly by CA8.

An accidental retrieval reused the already known unrelated identifier 1808.09986; its returned cluster-algebra title was recognized, and no claim was adopted. The PMC page for an alternative correlation article returned a browser-verification wall. Neither response was treated as a proof read. These retrieval events did not change the mathematical premise.

## 6. Failure, scope, and next estimate

The following candidates were rejected or limited on explicit evidence:

- **Divide the old CLT error by \(\alpha_N\).** The available old error is not uniformly little-oh of that scale. A new coefficient-weighted equation is required and is proved here.
- **Discard every first-order variance modulation.** CA4 and CA30 permit \(C_N\) and \(\alpha_N\) to have the same order. It is retained in CA6; an odd force test removes it exactly.
- **Infer a pointwise sign from the carré.** \(J_N\) is signed. The new proof uses absolute deterministic bounds and expectation identities throughout; the old negative example is not retested.
- **Infer a positive fourth-deficit gap from a bounded response equivalence.** CA48 is an equivalence with explicit errors. Its positive lower amplitude remains an unsupplied original-model estimate.

The next concrete target on this route is an independent positive lower bound of order \(\alpha_N\) for the actual source response \(E_{N,h}\sin(sR_N)\), with fixed \(s,h>0\), using information beyond the same scalar fourth-deficit identity. The even coefficient \(C_N(h)\) and its source derivatives may also be informative, but their leading nonzero amplitude is not supplied here. General unrelated force profiles, temporal processes, and a strict anomalous exponent are outside the proved scope.

The original full field/Schwartz-moment/OS/Möbius target remains OPEN.

## 7. Focused complex-parameter addendum freeze

At root's request, Section 10 was appended to the manuscript on 2026-10-09 UTC. A byte-level check confirmed that its first 30,985 bytes retain exactly the original mathematical SHA256 recorded above. No preceding statement, test script, or saved test output was edited, and no numerical test was rerun.

| Object | Bytes | SHA256 |
|---|---:|---|
| Original mathematical prefix | 30985 | `2e2ff8e1d4856ccbc7c17c4a5b7469b51bf8ace472509b826b25f0ad51180aa8` |
| Appended Section 10, including its separating newline | 8481 | `5af0d36b6a6a073351394efe7f88511759f5c5b4e0cb59763a6fb723b53322c6` |
| Complete manuscript after append | 39466 | `c2b08bc3a6402a479e365d01e4d43530f5824cae44b7fac9728fa8642f33a4cc` |

The addendum proves uniformity of CA6 for complex \(s\) as well as complex \(z\). It spells out the following additional points required for a complete proof:

- EM7 and Lee–Yang give the uniform joint bound \(Ee^{uX_N+vY_N}\le e^{2u^2/\kappa+v^2}\), without independence.
- The weighted first and second coefficient deviations retain errors \(O(N^{-1})\) and \(O(N^{-3/2})\) under the resulting joint exponential weight.
- The endpoint exponential includes \(e^{-(\operatorname{Im}s)X_N+(\operatorname{Re}z)Y_N}\); its modulus is controlled, not discarded.
- Both holomorphic ODEs are integrated along \(u=\theta s\). Explicit path-length and integrating-factor bounds are given before residual source shifting.
- Cauchy's formula yields explicit constants \(k!\ell!\rho^{-k}r^{-\ell}C_{\rho,r}\) for each fixed mixed derivative, with radii fixed before the scale limit.

The resulting Hermite selection rule is
\[
 E[H_k(R_N)e^{zY_N}]=O_{k,z}(\alpha_NN^{-1/2})\quad(k\ge3),
\]
whereas degree one is \(\alpha_N(zM_N-M_N')\) up to that error and degree two retains \(C_N(z)\). In particular,
\[
 \frac{E[H_3(R_N)H_3(Y_N)]}{\alpha_N}=O(N^{-1/2}),
 \qquad
 \frac{E[R_NH_3(Y_N)]}{\alpha_N}=D_N+O(\Xi(N)/N^3).
\]
These are fixed-degree polynomial test statements on the actual variables. No exact finite-scale Gaussian-chaos decomposition, infinite Hermite-series interchange, or positive fourth-deficit gap is claimed. The first formula is new to the addendum; the second is the already proved sharper CA10.

`cluster_spatial006` was notified to bind its complete initial review to the original prefix and to audit this added section separately. The addendum remains pending that focused nonauthor review.
