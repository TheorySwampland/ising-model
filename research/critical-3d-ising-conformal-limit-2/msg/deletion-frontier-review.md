# Review of the deletion frontier

Date: 2026-10-07. Reviewer: Lacia. Workspace baseline: `ba4389f4a6f4f85a30cb3032da7c597db3e0a01c`. **Verdict: the three prioritized proofs pass within their stated scope.** Within these pinned proofs, the strongest new iteration consequence is a logarithmically growing sequence of genuine source-current deletions with vanishing cumulative loss on a vanishing-defect branch. No positive source-scale response, positive limiting fourth defect, or Gaussian exclusion follows.

Subsequent same-day result: the independently reviewed [annealed defect contraction](annealed-defect-deletion.md) improves the factor-four update to factor one and the cumulative loss budget to \(2m\delta\), without deterministic fourth-cumulant monotonicity. The logarithmic horizon below describes the audited peer proof, while the new theorem permits \(m_N\delta_N\to0\). Its accepted packing has the separate high-success condition \(k_N^2\delta_N\to0\).

The peer unit was read only. The complete three manuscripts and their self-reviews were read, with separate audits of replica normalization, the boundary screen, and transport constraints. The current files match the following commit objects:

| Proof | Commit | Blob |
| --- | --- | --- |
| [Replica deletion](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/replica-deletion-iteration.md) | `874d79e46dae54191e2227a9a500a8901da04b24` | `1f86ff555e55b3428ede262d2fde9a10c2028ce3` |
| [Two-source stability](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/two-source-deletion-stability.md) | `24ec79bc14b0d014a86616548f0d9550ccb45df8` | `1359fc64341c374f7cca4f5a8858e208b87eabfa` |
| [Boundary screen](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/screened-deletion-response.md) | `62d02f30e66973ca54c4914bea6a494c4d6db4e5` | `40f45841803330e05faa715bf47a154973f7d300` |

Throughout this review, \(Q_w\) means the original source-weighted **full component of one sourced current and one vacuum current**. It does not mean the bare odd component. All source marks, repeated marks, original surviving couplings, and source normalizers are retained.

## Replica identity and iteration

For a finite free zero-field ferromagnet, write \(M=M_w\), \(V=EM^2\), \(D=3V^2-EM^4\), \(\delta=D/(2V^2)\), and \(T=\kappa_6(M)\). If \(K\sim Q_w\), and \(\tau,\tau'\) are independent fresh spins conditional on the same genuine deleted domain, the full difference-vector identity is
\[
 E_{Q_w}E_{H\setminus K}^{\otimes2}F(\tau-\tau')
 =E_H^{\otimes2}\!\left[
 \frac{(M(\sigma)+M(\sigma'))^2}{2V}F(\sigma-\sigma')\right].
\]
This is stronger than a covariance calculation. It identifies neither the individual deleted field nor the joint hole-and-field law. On the replica agreement set the interaction becomes \(2K_e\); the connected-current coloring rank is \(|S|-1\), giving \(B_w(S)=2^{1-|S|}C_w^{2K}(S)\). The spin/current partition conversions then cancel the factor \(4^{|S|}\) exactly. Singleton components and repeated marks satisfy the same calculation.

For \(f(t)=E e^{tM}\), the scalar consequence and its fourth Taylor coefficient are
\[
 E_Q f_{H\setminus K}(t)^2=\frac{f(t)f''(t)-f'(t)^2}{V},
\qquad
 E_QD_{H\setminus K}
 =D+6V^2E_Q\ell_K^2-\frac{T}{2V},
\quad \ell_K=1-\frac{V_{H\setminus K}}V.
\]
The minus sign and the factor \(1/2\) in the sixth term are correct. The required sign \(T\ge0\) is an ordinary scalar Lee–Yang consequence for a nonnegative weighted Ising source: the product \(f(z)=e^{Bz^2}\prod_j(1+r_jz^2)\) gives \(T=240\sum_jr_j^3\). The hypotheses and product were checked at [Newman–Wu, §1, Definition 6 and Proposition 13](https://link.springer.com/article/10.1007/s00220-019-03453-0). No sixth-order tensor sign or coupling monotonicity is imported.

Since \(E_Q\ell_K=\delta\) and \(\ell_K^2\le\ell_K\), this proves \(E_QD_{H\setminus K}\le4D\). This is an **averaged unnormalized** defect bound. It does not give a bound on each deterministic remainder or on its defect divided by its changing variance squared.

Let \(A_j\) be the actual successive remainder, with each next hole drawn from \(Q_{w|A_j,A_j}\) using that remainder's own pair law. Source extinction is absorbing. The squared-variance drift is
\[
 E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
 =D_j-E[(V_j-V_{j+1})^2\mid\mathcal F_j]\le D_j.
\]
Together with \(ED_j\le4^jD\), it yields
\[
 E\left[1-\frac{V_m}{V}\right]
 \le B_m(\delta):=\min\left\{1,\frac23(4^m-1)\delta\right\}.
\]
Thus \(m=\lfloor(1-\eta)\log(1/\delta)/\log4\rfloor\) gives \(B_m\le2\delta^\eta/3\). Applying the correct nested-FK field coupling once to the final deleted union gives squared Wasserstein error at most \(B_m\), in the original \(\sqrt V\) normalization. This replaces the formerly qualified iteration by an unconditional **logarithmic** horizon; it does not recover the older CJN-dependent condition \(m\delta\to0\).

The accepted packing is a separate subprobability experiment: inserting \(V_j/V\) at each step gives an exchangeable density \(\prod_iB_w(K_i)W_{A_m}/(V^mW_H)\). Its recurrences, \(p_2=1-\delta\), and the displayed \(p_3\) formula pass. Exchangeability and nearly correct one-component marginals do not imply independence. The compensated process \(D_j-6(V-V_j)^2\) is a supermartingale but can be negative.

## Two-source field stability

Let \(\mathcal D(a,b,c,d)=-\kappa_4(M_a,M_b,M_c,M_d)\) and \(d(a)=\mathcal D(a,a,a,a)\). The zero-field Hessian of the [Ding–Song–Sun signed-field covariance maximum, Corollary 1.3](https://arxiv.org/html/2107.09243v3) gives positive semidefinite slices \(\mathcal D(a,b,e_x,e_y)\) for \(a,b\ge0\). Three slice Cauchy–Schwarz inequalities give
\[
 \mathcal D(u,u,v,v)^2\le d(u)d(v),
 \qquad
 \mathcal D(a,b,c,d)\le[d(a)d(b)d(c)d(d)]^{1/4}
 \quad(a,b,c,d\ge0).
\]
The proof handles zero contractions before cancellation. It uses positivity of slices, not positivity of a flattened fourth-order tensor. The manuscript's one-edge counterexample to the latter has the stated negative quadratic form \(-32/25\).

Finite switching then gives the reciprocal true-deletion response
\[
 \varepsilon_{u,v}
 :=E_{Q_u}\left[1-\frac{V_v^{(K)}}{V_v}\right]
 =\frac{\mathcal D(u,u,v,v)}{2V_uV_v}
 =\varepsilon_{v,u}
 \le\sqrt{\delta_u\delta_v}.
\]
No source-domination, common support, or relative-variance hypothesis is required. The denominator is the second source's own original \(V_v\). This is a substantive extension of source-dominated probe control.

The deterministic FK sign-selector coupling used next is already present in the peer's earlier [source-martingale deletion proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-martingale-deletion-coupling.md); it should not be counted as newly established by this batch. Its two spin marginals, exact envelope cost \(V_v-V_v^{(K)}\), and entrywise nonnegative error kernel check. Applying it conditionally on \(K\) gives an original upper field independent of the hole and
\[
 W_2^2\!\left(\mathcal L_H(M_v/\sqrt{V_v}),
 E_{Q_u}\mathcal L_{H\setminus K}(M_{v|H\setminus K}/\sqrt{V_v})\right)
 \le\varepsilon_{u,v}\le\sqrt{\delta_u\delta_v}.
\]
The same coupling covers simultaneous signed or Hilbert-valued probes bounded by a deterministic nonnegative envelope, including probe choices depending on the hole. It gives neither an unrestricted adaptive-source theorem nor total variation of the spin law. Independent spins show both the sharp constant one and the failure of the TV replacement. Positive-slice and positive-cone arguments also occur in the earlier [fourth-cumulant comparison](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md); no literature-wide priority inference is needed.

## Boundary screen

For arbitrary pre-existing edge deletion \(L\), further deletion \(K\subset E(U)\), and \(x,z\notin U\), the correctly oriented estimate is
\[
 0\le G_H^L(x,z)-G_H^{L\cup K}(x,z)
 \le\sum_{u\in B_L(U)}G_H^L(x,u)G_H^L(u,z).
\]
Cutting the boundary of \(U\) encloses every further internal modification. Complete-component factorization and vacuum-partition vertex log-supermodularity give \(Q_{xz,H}(C\subset H\setminus U)\le G_{H\setminus U}(x,z)/G_H(x,z)\), here within the already \(L\)-deleted background. A boundary hitting union bound and the finite one-visit identity then prove the screen. There is no division by a possibly zero deleted correlation.

The whole-source contraction correctly retains **one** first-mark term:
\[
 V_H^L(w)-V_{H\setminus U}^L(w)
 \le\sum_{u\in U}w_uF_H^L(u)
       +\sum_{u\in B_L(U)}F_H^L(u)^2.
\]
For the actual smooth critical source this gives, with the original \(V_N\),
\[
 \frac{V_N^L-V_N^{L\cup K}}{V_N}
 \le C_f\left[\frac{(r+1)^3}{N^3}
       +\frac{(r+1)^2\chi_N}{N^3}\right]
 \le C_f\left[\frac{(r+1)^3}{N^3}+\frac{(r+1)^2}{N}\right]
\]
for a hole enclosed by a radius-\(r\) cube. This replaces a volume cost by a boundary cost and needs no critical power law. It gives no estimate relative to a potentially small weakened variance \(V_N^L\).

The far-root amplitude bound \(C(n+1)^2/(1+D)\), complete tested-prefix TV bound \(C(n+1)^2(\rho+1)/(1+D)\), and positive branch bound \(\tfrac12t^{\lceil C_0(n+2)^2\rceil}\) also pass. The favorable vacuum quotient and one-sided probability comparison remove an inverse conditioning probability in the stated prefix experiment; its conditioning probability must still be positive. Appending tested integer counts uses the same conditional kernel and preserves TV exactly. Additional nearby conditioning still has its separate denominator. Only fixed local events use [Panis, Theorem 3.1](https://arxiv.org/html/2406.15243v1#S3.SS1); growing-window finite-target convergence is not claimed.

The separate screen audit reran the existing checker read only, with bytecode writes disabled: all 2,816 pair screens, 1,016 source budgets, and the reported prefix comparisons passed. This supports the finite algebra; it is not evidence for an unproved macroscopic response. No peer file was changed.

## Constraint and next estimate

The fully read [source-conditioned transport proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-resolved-contact-transport.md) (`03a9bfc`, blob `ac0804da424816db22c3ac549c8279f7d3c612ee`), [exchangeable gap](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/exchangeable-transport-gap.md) (`ac051f4`, blob `3c884e31998fc3c058417c750cf06839396a956b`), and [wire proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/wire-transport-invariance.md) (`e51eef6`, blob `278aff2e857adf655e66267bc92c2fca0f3b842e`) constrain the next step:

* Both component marginals in the transport certificate must be fixed conditional on both ordered source pairs. With that constraint, \(\mathcal C\le\mathcal C^{\rm sym}\le\delta\le\Theta\) is valid. A Gaussian branch with fourth-moment convergence forces the certificates to vanish; their vanishing does not force Gaussianity.
* Critical Curie–Weiss has \(\delta_n\to\delta_*>0\) while \(\mathcal C_n=\mathcal C_n^{\rm sym}\asymp n^{-1/2}\). The proof retains repeated marks, the original source law, and moment convergence. Exact series substitution preserves these optimized costs. Strong-tree expansion and cubic routing extend the gap to degree-three nearest-neighbor subgraphs with changing couplings and sparse representative sources. They preserve neither the full homogeneous critical lattice nor its fixed smooth source.
* The bounded audit of the [cycle-cover](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cycle-cover-common-source.md) and [tree-decomposition](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/tree-decomposition-contact.md) arguments found no internal gap. The former controls a whole ring, not a sum of lattice plaquette budgets; the latter pays the bag size, which grows like area in three-dimensional boxes. These special-geometry estimates supply no approximation to the original model.
* The [strip likelihood obstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/likelihood-strip-obstruction.md) rejects general untruncated likelihood-moment bounds even at vanishing physical and augmented contact. Nearly correct marginals of a switched pair do not give independence.

The best next target remains a **lower estimate for the retained-source correlation response to the actual random deletion**, at the original source scale. The new two-source bound permits a deterministic second envelope at a different location or scale; a genuine deleted-field \(W_2\) gap \(\gamma>0\) would imply \(\delta_u\ge\gamma^4\). The new iteration offers a second formulation: a positive cumulative variance loss within a horizon satisfying \(4^{m_N}\delta_N\to0\) would contradict its exact upper bound. Neither positive estimate is supplied here. Arbitrary avoiding couplings, hole volume alone, and the microscopic-hole screen do not establish it.

For all three adopted statements, fix finite source scale and finite deletion count before free-volume exhaustion, then vary the source scale. Their field-law formulation uses finite-box limsup bounds or subsequential deleted laws; it does not assume uniqueness on arbitrary infinite random deleted domains. The replica identity becomes Gaussian sum/difference independence on a Gaussian tangent, so it is compatible with that branch by itself. The original non-Gaussian conformal-limit conjunction remains open.
