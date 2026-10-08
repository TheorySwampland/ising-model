# Odd occupation for the four original profiles

Research date: 2026-10-08. Occupation of the complete collision component is bounded by a constant times its nearby total-odd occupation, with an additive \(O(\log R)\) remainder. The logarithmic enlargement of the unchanged compact thermal shell therefore contains at least \(c\log R/\tau_R\) total-odd vertices with probability \(1-O(R^{-2})\). This gains a logarithmic factor over the previous even-component transfer.

The adopted peer input is pinned to repository revision `994eb50`: only the arbitrary-target finite conditional estimate (WX16) and its deterministic weights from [self-source-weighted-odd-exploration.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/self-source-weighted-odd-exploration.md), with its [complete review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-self-source-weighted-odd-exploration.md). Its later same-profile susceptibility result is not used.

## Fixed law and exact bound

Retain the four original fixed nonzero \(f_i\in C_c^\infty(\mathbb R^3)\), nonnegative with disjoint compact supports, and
\[
w_{i,R}(x)=b_Rf_i(x/R),\qquad
M_{i,R}=\sum_xw_{i,R}(x)\sigma_x,\qquad b_R>0.
\]
Let \(K\) have the actual critical joined-component law \(\nu_R\), with its internal total current \(k=n_1+n_2\). Define
\[
\mathcal B_K=\{v\in K:v\text{ is incident to an odd-multiplicity edge}\},
\]
\[
\mathcal M_{4,R}=\langle M_{1,R}M_{2,R}M_{3,R}M_{4,R}\rangle,\quad
D_R=-\kappa(M_{1,R},M_{2,R},M_{3,R},M_{4,R})>0,\quad
q_R=\frac{D_R}{2\mathcal M_{4,R}}.
\tag{1}
\]
The odd set includes attached vacuum odd components inside \(K\). It is not a native component of one current or merely the four odd-degree marks.

For a deterministic finite nonempty \(\Omega\), let
\[
N_\Omega=|K\cap\Omega|,\qquad
J_{\Omega,\ell}=|\mathcal B_K\cap\Omega^{+\ell}|,\qquad
\Omega^{+\ell}=\{v:\operatorname{dist}_\infty(v,\Omega)\le\ell\}.
\]
With \(\rho=19/20\), every integer \(\ell\ge0\) and \(t\ge0\) satisfy
\[
\boxed{
\nu_R\!\left(
N_\Omega>121J_{\Omega,\ell}+120|\Omega|\rho^\ell+24
+4000[\log(q_R^{-1})+t]
\right)\le e^{-t}.
}
\tag{2}
\]
The mean version has no extra tail-integration remainder:
\[
\boxed{
\mathbb E_{\nu_R}N_\Omega
\le121\mathbb E_{\nu_R}J_{\Omega,\ell}
+120|\Omega|\rho^\ell+24+4000\log(q_R^{-1}).
}
\tag{3}
\]
These estimates hold at each fixed source scale, without a shape assumption on \(\Omega\).

## Conditional exploration and joining

In a finite free box \(H\), choose the ordered tuple with mass proportional to
\(\prod_iw_{i,R}(x_i)\langle\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}\rangle_H\),
normalized by the finite-box value \(\mathcal M_{4,R,H}\), then sample currents with sources \((S,\varnothing)\). This is the accepted auxiliary ensemble. Conditional on the tuple and total parity, its additional even support has the vacuum FK weight with the odd edges forced open, and each unforced edge has conditional opening probability at most \(3/16\).

These are the peer lemma's hypotheses. After the tuple is fixed, no profile coefficient remains in its conditional exploration law. Thus equality of the four profiles is unnecessary for the adopted finite estimate.

Here is a direct description of its deterministic weights. Put \(p'=19/100\). Let \(\mathcal W_{n+1}(v,\Omega)\) be the nearest-neighbor nonbacktracking walks of length \(n+1\) starting at \(v\) and ending in \(\Omega\). Vertex revisits are permitted. Define
\[
b_\Omega(v)=\mathbf1_\Omega(v)
+\sum_{n\ge0}(p')^n|\mathcal W_{n+1}(v,\Omega)|.
\]
The accepted bounds are
\[
0\le b_\Omega(v)\le121,\qquad
\sum_vb_\Omega(v)=121|\Omega|.
\]
For \(\theta=1/4000\), (WX16) bounds the conditional exponential of
\[
|K_{x_1}\cap\Omega|-\sum_{v\in\mathcal B_{K_{x_1}}}b_\Omega(v)
\]
by \(e^{24\theta}\), before joining.

The auxiliary probability that all four sources join is exactly \(q_{R,H}=D_{R,H}/(2\mathcal M_{4,R,H})\). Conditioning on that event gives the original endpoint-and-total-current law. Restricting the nonnegative exponential and dividing by this probability therefore gives
\[
\boxed{
\mathbb E_{\nu_{R,H}}e^{\theta Y_\Omega}
\le e^{24\theta}q_{R,H}^{-1},
\qquad
Y_\Omega=N_\Omega-\sum_{v\in\mathcal B_K}b_\Omega(v).
}
\tag{4}
\]
The original pair-current experiment has the distinct joining probability \(D_{R,H}/(2C_{12,R,H}C_{34,R,H})\). The two unconditioned ensembles are not identified, nor are their individual current colors.

## Critical passage and spatial localization

At fixed \(R,\Omega\), the internal total-current record determines \(Y_\Omega\), and
\[
-121|\Omega|\le Y_\Omega\le|\Omega|.
\tag{5}
\]
Its noncompact deterministic weight causes no integrability problem. The accepted internal-record total-variation limit passes (4), while local spin moments pass both normalizers. Hence
\[
\mathbb E_{\nu_R}e^{\theta Y_\Omega}
\le e^{24\theta}q_R^{-1},
\qquad
\mathbb E_{\nu_R}Y_\Omega
\le24+4000\log(q_R^{-1}).
\tag{6}
\]
The mean bound follows from Jensen. No infinite exterior-current law is needed.

If \(v\notin\Omega^{+\ell}\), a walk from \(v\) into \(\Omega\) has length at least \(\ell+1\). Reversing the length-\(n+1\) walks counts at most \(6\cdot5^n\) for each endpoint in \(\Omega\). Therefore
\[
\sum_{v\notin\Omega^{+\ell}}b_\Omega(v)
\le6|\Omega|\sum_{n\ge\ell}(5p')^n
=120|\Omega|\rho^\ell.
\tag{7}
\]
It follows that \(\sum_{\mathcal B_K}b_\Omega\le121J_{\Omega,\ell}+120|\Omega|\rho^\ell\). Exponential Markov and the mean part of (6) prove (2)–(3) in the actual critical law.

Only after this fixed-scale passage use the accepted mixed-profile estimate
\[
q_R^{-1}=\frac{2\mathcal M_{4,R}}{D_R}\le CR^3.
\]
For any deterministic family \(|\Omega_R|\le C_\Omega R^3\), choose
\[
\ell_R=\lceil a\log R\rceil,\qquad a>3/|\log\rho|.
\]
The tail in (7) is then \(o(1)\). For each fixed \(s>0\), (2) with \(t=s\log R\) gives
\[
\boxed{
\nu_R\!\left(
|K\cap\Omega_R|>
121|\mathcal B_K\cap\Omega_R^{+\ell_R}|+C_s\log R
\right)\le R^{-s}.
}
\tag{8}
\]
This is for a chosen deterministic family; no simultaneous assertion for adaptively selected windows is made.

## Thermal odd occupation

Use the unchanged source-excluding thermal window \(V_R\), its established softening staircase \(s_R\downarrow0\), and
\[
\tau_R=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s_R)}\downarrow0.
\]
The [charge-stopping core contact theorem](charge-stopping-core.md#cooling-and-compact-core-contact), together with \(A\subseteq K\), gives
\[
\nu_R\!\left(|K\cap V_R|\le\frac{\log R}{3\tau_R}\right)
\le CR^{-2}.
\]
Apply (8) with \(\Omega_R=V_R\) and \(s=2\). Since \(\tau_R\to0\), eventually \(C_2\log R\le\log R/(6\tau_R)\). Intersecting the two good events proves
\[
\boxed{
\nu_R\!\left(
|\mathcal B_K\cap V_R^{+\ell_R}|
>\frac{\log R}{726\tau_R}
\right)\ge1-CR^{-2}.
}
\tag{9}
\]
Thus the expectation is at least \(c\log R/\tau_R\), and this odd occupation divided by \(\log R\) diverges in probability. The logarithmic enlargement stays inside a fixed compact physical region separated from all source supports.

This improves the earlier \(c/\kappa_R\) odd-occupation bound by one logarithm: for the same staircase,
\[
\frac{\tau_R}{\kappa_R}\longrightarrow
\frac{2\beta_c}{\sinh(2\beta_c)}>0,\qquad
\kappa_R=-\log(1-s_R/\beta_c).
\]
Neither the staircase nor the probes has changed. No comparison of \(\log R/\tau_R\) with \(R\) is claimed.

## Verification and scope

The [complete transfer proof](../msg/mixed-profile-odd-occupation.md) and its [independent actual-file review](../msg/mixed-profile-odd-occupation-review.md) passed the exact normalizers, bounded critical passage, reversed-walk tail, and thermal constant \(726\). The research lead and bulk-response branch separately read and reconstructed the complete source and review. The independent reviewer and research lead also read this canonical consolidation and passed its consistency and scope. The review addendum records the clarified finite-box normalization, enlarged-shell wording, and exact peer commit and blob provenance.

The result concerns the total odd graph inside the full collision component. It supplies no native-current identification, control of long odd-component chains, source-scale tightness, or nonzero continuum fourth deficit. No same-profile susceptibility result was transferred. No navigation edit, peer-file edit, or commit was made.
