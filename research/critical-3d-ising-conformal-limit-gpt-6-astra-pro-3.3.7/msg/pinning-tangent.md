# Covariance-stationary pinning handoff

Unit **Ising 3.3.7**. Batch **006**. Date **2026-10-09 UTC**. Author **root**. Complete proof frozen for a full nonauthor review by **cluster_spatial006**. The original full target remains **OPEN**.

## Frozen subject and provenance

- [work/pinning-tangent.md](../work/pinning-tangent.md): **14,055 bytes**.
- SHA256: `dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d`.
- Git blob: `0aebed24f4781c728dfd04c6624f2f73cac81c59`.
- Formula range: **PT1–PT12**.

The supplement was derived by root while synthesizing the four completed batch-006 manuscripts. GC Section 10.3 had identified a nonzero quadratic component of the weak-pinning perturbation and left its tuning unspecified. The new calculation addresses exactly its first-order component while preserving the original-coupling hard endpoint. Root had already co-developed GC35, and therefore does not supply an independent review vote for GC or for this supplement. The assigned PT reviewer did not participate in this derivation. An earlier narrow consultation on GC's Hilbert-space tightness proof is unrelated to PT's radial calculation.

No old manuscript, existing checker, other unit, shared file or remote ref was changed. There is no new numerical checker: the proposed assertions are finite Gaussian algebra and explicit uniform one-site estimates.

## New precise mechanism

On a finite ferromagnetic Gaussian graph, let \(G=(D-J)^{-1}\), \(g_x=G(x,x)>0\), and define
\[
 a_x=g_x^{-1}-1,\qquad
 \tau_x(t)=t+a_xt/(1+t)
          =t(t+g_x^{-1})/(1+t)\ge0.
\]
The new density is
\[
 d\widetilde\nu_t\propto
 e^{-\phi^T(D-J)\phi/2}
 \prod_x|\phi_x|^t e^{-\tau_x(t)\phi_x^2/2}\,d\phi.
\]
Here \(\tau_x(t)\) is deterministic and is explicitly distinguished from AC's amplitude score.

At \(t=0\), its logarithmic tangent is
\(U_0=\sum_x[\log|\phi_x|-\phi_x^2/(2g_x)]\).
The identity \(E[H_2(Z)\log|Z|]=1\) and \(E[H_2(Z)Z^2/2]=1\), followed by Gaussian regression, show that \(U_0\) is orthogonal to **all** second Gaussian polynomials. Thus every entry of the covariance matrix has zero derivative at zero. This is stronger than canceling only one source variance, and is an exact finite-volume identity.

The fourth Hermite coefficient remains \(E[H_4(Z)\log|Z|]=-2\). Therefore every repeated or distinct four-point cumulant derivative is
\[
 -2\sum_x G(u,x)G(v,x)G(w,x)G(z,x)/g_x^2.
\]
For every nonzero real source \(b\), the normalized deficit derivative is strictly positive and equals GC25, while its variance derivative is zero.

The added correction \(a_xt/(1+t)\) is bounded in \(t\). Its radial value at radius one is independent of the signs, so finite Laplace concentration still gives the exact same-\(J\) Ising endpoint. A naive correction proportional to \(t/g_x\) for the entire path would change the pinning radius to \(\sqrt{g_x}\); the bounded choice deliberately avoids this.

## Original-model uniform endpoint

For actual critical nearest-neighbor \(J=\beta_c\) in a finite free set \(H\), take \(D=6\beta_cI\) and use \(g_{H,x}=G_H(x,x)\) from that same finite Gaussian box. The Gaussian killed-walk bounds give
\[
 (6\beta_c)^{-1}\le g_{H,x}\le g_\infty<\infty.
\]
Thus all correction coefficients are bounded uniformly in \(H,x\). For \(t\ge1\), the conditional radial quadratic coefficient satisfies
\[
 q_x(t)-6\beta_c\ge t/2,
 \qquad |q_x(t)-t|\le C_{\beta_c}.
\]
The exact one-site variance bound \(\operatorname{Var}_hR\le1/q_x\), the Lipschitz mean bound and the zero-field second moment yield a uniform radial \(L^2\) error \(C_{\beta_c}t^{-1/2}\). The original GC35 kernel comparison then gives PT10 with the same fixed-\(K,R\) quantifiers. The correction's finite-volume dependence is explicit. No consistency of the intermediate positive-\(t\) laws across boxes is assumed.

## Actual dependencies and review focus

Root fully read [gaussian-cluster.md](../work/gaussian-cluster.md), including its source and failure sections, before this derivation. Its relevant concrete interfaces are GC1, GC23–GC40 and Section 10.3. The current GC20 event-only correction does not affect any of these premises; GC's original and revised identities are preserved in its separate handoff. The PT reader should check the actual finite density, Gaussian regression, finite Laplace proof and conditional radius argument rather than relying on the handoff alone.

The transient Gaussian Green bound in three dimensions is the explicit killed-walk and Fourier calculation in GC31–GC32. The limiting critical Ising plus-magnetization input is the previously approved [information-flow.md](../work/information-flow.md), IF3, also used in GC35. No new quantitative mixing or boundary-decay theorem is imported.

Requested independent checks:

1. Normalizability for every \(t\ge0\) and differentiability in a neighborhood of zero; covariance stationarity for distinct as well as repeated vertices.
2. The fourth cumulant derivative and its Gaussian Wick normalization; strict positivity only for a nonzero contracted source, not every four-point tuple in a disconnected graph.
3. The sign-independent bounded correction in the finite hard-endpoint Laplace limit, including large-radius domination.
4. The \(q_{\min}\) argument for radial moments, uniformity in the original containing volume and preservation of every outer-layer edge.
5. The precise local limit order; the difference between an outer limit of finite derivatives and a derivative of an unconstructed infinite-volume path.

## Limits and next estimate

This path is **not proved critical at any positive \(t\)**. Covariance stationarity is only at first order at zero. There is no claim of covariance matching along the path, no uniform growing-source endpoint estimate, no full mesh Ising law convergence and no positive Ising deficit gap. The full signed response integral still needs control.

For the original Gaussian source, the outer-volume limit of the finite derivatives remains \(C_{1/2}N(1+o(1))\) at all real large \(N\), exactly as in GC33–GC34. This is useful because it now coexists with vanishing two-point tangent and an unchanged original Ising hard endpoint. It does not make the growing-source integral positive or provide a critical mass flow beyond first order.

The next substantive estimate is higher-order critical tuning together with a scale-uniform integrated four-point response bound. Merely repeating the exact first derivative, or treating bounded endpoint corrections as a criticality theorem, would not advance that task.
