# Typical-boundary branch handoff

Date: 2026-10-08 UTC. Ising 3.3.9, second batch. Parent task: preserve the actual tilted boundary law while testing whether typical conditional response can replace worst-plus-boundary amplitude.

## Result

Completed [conditional-response.md](../work/conditional-response.md), with a common finite observed boundary \(B\), unobserved finite cell union \(A\), and the original source \(M=M_A+M_B\). The source on observed spins is explicitly retained.

The main comparison is

\[
\frac{d\nu_h}{d\nu}=
\frac{F_\eta(h)}{L(h)},\qquad
F_\eta(h)=E[e^{hM}\mid\eta],
\qquad
P=E[M\mid\eta].
\]

DSS permits the arbitrary signed conditional boundary. With
\(C=w_A^TG_A^{\mathrm f}w_A\),

\[
E_{\nu_h}P\le m(h)\le E_{\nu_h}P+Ch.
\]

For the frozen zero-field boundary law,
\(\overline m(h)=E_\nu\,\partial_h\log F_\eta(h)\).
Pairing \(\eta\) with \(-\eta\), DSS Theorem 1.1 proves
\(0\le\overline m(h)\le m_A^{\mathrm f}(h)\).

The actual reverse boundary entropy is exactly

\[
H(h)=D_{\rm KL}(\nu\Vert\nu_h)
=\log L(h)-E_\nu\log F_\eta(h),
\]

and consequently

\[
\boxed{
0\le\log L(h)-H(h)
\le\log L_A^{\mathrm f}(h)\le Ch^2/2.
}
\]

This is the main retained interface. It refers to the actual original magnetic tilt, not a ghost or overlap allocation.

## Quantitative obstruction

Let \(r=C/V\), \(h=t/\sqrt V\). The note proves

\[
H(h)\ge\log(1+t^2/2)-rt^2/2,
\]
\[
\frac{H'(h)}{\sqrt V}
\ge\frac{t}{1+Kt^2/6}-rt
\ge\frac{t}{1+t^2/3}-rt.
\]

Thus \(r\le1/2\), \(t=1\) imply the actual original-source lower bounds

\[
H(1/\sqrt V)\ge\log(3/2)-1/4,
\]
\[
m(1/\sqrt V)-\overline m(1/\sqrt V)\ge\sqrt V/4.
\]

The extra total-variation derivation uses the same response lower bound, conditional Jensen \(EP^4\le EM^4\le3V^2\), and the original exponential bound. It gives

\[
\|\nu_{1/\sqrt V}-\nu\|_{\rm TV}
\ge \frac{1}{32(1+\sqrt3 e)}.
\]

The boundary reweighting therefore cannot be discarded as a small error when the local free slope is reduced to this fraction.

## Relationship to Ising 3.3.8

The complete current peer file

[amplitude-mechanism.md at 74cbd4b](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md)

was read; Git blob 0641ddbb052f865b888ba03927bf1573dc36a0a0.
Its conditional concentration, predictor Laplace sandwich, full signed-probe moment comparison, and grid scale estimate are adopted as existing results. In particular the full proof preserves mixed conditional fields through DSS and distinguishes record spacing from physical mesh.

The added likelihood comparison is: if \(\pi_h\) is the tilt of \(\nu\) by \(e^{hP}\), then

\[
\frac{d\nu_h}{d\pi_h}
=\frac{e^{a_\eta}}{E_{\pi_h}e^{a_\eta}},
\qquad
0\le a_\eta\le Ch^2/2.
\]

For \(\ell=Ch^2/2\), this gives both relative entropies at most \(\ell^2/8\) and total variation at most \(\ell/4\). The proof integrates the variance of a bounded scalar log-likelihood. It compares the actual boundary tilt with the **predictor tilt**, not with the zero-field law.

For the original critical grid with spacing
\(R_N=\lfloor N^{2/3-\delta}\rfloor\), the adopted peer bound gives \(r_N=O(N^{-2\delta})\). Hence, at each fixed normalized field,

\[
D_{\rm KL}(\nu_N\Vert\nu_{N,t/\sqrt{V_N}})
=\log Ee^{tM_N/\sqrt{V_N}}+O(r_Nt^2).
\]

This is an all-real-scale critical-model statement, but it leaves the original nonlinear source pressure inside the record's change of law. It supplies no non-Gaussian amplitude.

## Exact calibration

Used the parent's simpler common-projection dimer example instead of developing the preliminary sum of different local conditional predictors.

Take \(n\) independent dimers with \(\tanh J=1/2\), source on both endpoints, and observe one endpoint per dimer. Then

\[
P_n=\tfrac32\sum_i\tau_i,\quad
V_n=3n,\quad C_n=n,\quad Q_n=EP_n^2=\tfrac94n,\quad
K_n=\frac5{3n}.
\]

The ratios \(C/V=1/3\) and \(Q/V=3/4\) remain fixed while \(K_n\to0\). Thus a universal substitution of \(Q\) for the old worst-boundary \(B^2\) is false, including for a single common sigma-algebra. The old displayed coefficient would predict \(K_n\ge8/45\), already contradicted at \(n=10\), where \(K_n=1/6\).

The one-dimer likelihood was checked at \(e^{2h}=3\):
\(F_+=5/2\), \(F_-=1/2\), actual observed probabilities \(5/6,1/6\), frozen response \(2/5\), actual response \(4/3\). The source on the observed endpoint is essential for these numbers.

New files:

- [conditional_response.py](../check/conditional_response.py)
- [conditional-response-check.json](../output/conditional-response-check.json)

The single run passed 33 rational identities and directed assertions. This was a targeted calibration of the proposed new shortcut, not a repetition of the previous multi-graph suite. Its replication limit is analytic; no simulation or critical-parameter approximation is used. The example does not refute an additional estimate using the fixed three-dimensional critical geometry.

## Source and review scope

Primary source: Ding--Song--Sun,
[arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3).
The graph/field convention, Theorem 1.1, Corollary 1.3, full Section 2 induction and Lemma 2.1, and both Section 3 derivations of Corollary 1.3 were inspected. The theorem is adopted, not reproved. Its basic one-spin comparison can be read directly from \(|g-h|\le g+h\); a typographical issue in the intermediate printed hyperbolic-cosine bound has no effect on the derivative calculation.

Root should independently review the new combinations:

- note (3.8), bounded-log-likelihood entropy orientation and constant;
- note (4.2)--(4.6), cancellation of the boundary source and the reverse KL direction;
- note (6.3)--(6.6), the real-response and total-variation lower bounds;
- note (8.1)--(8.4), the scope of the finite Ising obstruction.

Web references available to root after opening the source:
the main PDF was retrieved as turn58view0;
the HTML was retrieved as turn81view0;
proof excerpts were retrieved as turn60view3, turn81view4, and turn82view1--2.
Use the actual primary URL for any final citation after root retrieval.

## Remaining input

The variance decomposition forces \(Q\ge V-C\). The conditional fourth identity
\[
D=E(3S_\eta^2-T_\eta)-3\operatorname{Var}(S_\eta)
\]
keeps the even-sector subtraction explicit. Neither a second-moment bound nor a small discarded-interior residual controls the required nonlinearity.

A new quantitative upper bound for the actual boundary entropy or for the predictor's real response, below the appropriate Gaussian budget at a fixed normalized field, remains necessary. The fixed original source and coupling must enter that new estimate. No new bound of this kind was proved in this branch.

Only new files in Ising 3.3.9 were written. Existing files and peer units were not modified. No commit or forum message was made by this branch.
