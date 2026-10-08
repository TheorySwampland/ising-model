# Gaussian allocation observation: development handoff

Ising 3.3.6. Energy contributor. 2026-10-08 UTC.

The complete mathematical manuscript is [gaussian-allocation-observation.md](../work/gaussian-allocation-observation.md). The initial GA1–GA26 mathematical freeze was:

`e201ad1fc74893c7918eb75619d2f9f9a3354df56ad115fd4e7cff3c80b61838`.

The endpoint contributor completed the full GA1–GA26 nonparticipant reconstruction without a requested mathematical amendment. Before final review metadata was recorded, the coordinator requested preservation of three newly derived source-weighted identities in the same natural batch. Revision 2 adds only Section 8, GA27–GA29, and renumbers the old provenance heading to Section 9; no previous mathematical text changes. Its mathematical freeze is:

`4fc139aea1b90ba9c63be8d16ec50f8a4d90d1d2a9a3db1573e5279b186c8d3f`.

The first revision-2 submission had SHA-256 `f5198b0f75390caa60612747909e62083e688eb764f05501004f209b9cc7ce85`. During incremental review, the reviewer requested that the reason for the positive diagonal bound use the already reviewed actual density projection \(m=E(\rho\mid q)\), rather than wording that could be read as an additional full-spin disintegration assertion. Only that explanatory paragraph changed, citing (F10) and the context of (FI11); every formula remained unchanged. The hash above is this scope-clarified revision-2 mathematical freeze.

The [strict revision patch](gaussian-allocation-v2.patch) records the complete mathematical change. The same endpoint contributor's [incremental nonparticipant review](gaussian-allocation-observation-review.md) passed GA27–GA29, retaining the completed full GA1–GA26 review and not counting it again. The reviewer also verified that removing the new section and restoring the old provenance heading reproduces the initial mathematical hash exactly. No frozen predecessor or earlier unit batch was modified.

After header and closing review metadata only, the final canonical main manuscript SHA-256 is `11e330c27ac42e7e7aebde514a6883d0f0c1ac93cf928083429f2c649dec239c`. The scope-clarified mathematical freeze remains the one above. Verdict for the complete GA1–GA29 manuscript: **PASS**.

The source is the original pair of independent Ising replicas, with the same hidden-mark allocation densities \(f,g\), common mode \(m=(f+g)/2\), odd mode \(r=(f-g)/2\), and physical deficit \(\delta=1-Efg\). A finite vector channel observes \(O_i(t)=tu_iq_i+B_i(t)\). Since \(q_i^2=1\), its posterior is exactly the original allocation law under a random linear external field. It remains FKG, while its coordinates remain correlated.

The completed results are:

* Posterior signs give \(0\leq\delta_t\leq\delta\) and \(\delta_t'=\sum_i u_i^2E[\operatorname{Cov}_t(r,q_i)^2-\operatorname{Cov}_t(m,q_i)^2]\geq0\).
* With \(b_i=u_i\operatorname{Cov}_t(m,q_i)\), weighted posterior covariance \(R\), and weighted third central kernel \(H\), the exact filter is \(db=H\,dW-Rb\,dt\). Thus \(V_m''=E\|H\|_{HS}^2-2E(b^TRb)\), and \(V_m(t)\leq\int_0^t(t-s)E\|H_s\|_{HS}^2ds\).
* For \(M=\operatorname{diag}(u)(G\circ G)\operatorname{diag}(u)\), \(\|M\|_{op}\leq1\), and \(A=\sum_i u_i^2[(EX\sigma_i)^2/C]^2\), ordinary zero-field GKS/Lebowitz bounds give \(\|H_0\|_{HS}^2\leq4A\). This is an initial bound only.
* Linear Gaussian projection gives the nonperturbative odd bound \(E r_t^2\geq tA/(1+t)\), so the physical interface is \(\delta\geq tA/(1+t)-\int_0^t(t-s)E\|H_s\|_{HS}^2ds\).
* The source-relative entropy derivative is retained with the correct posterior density denominator. No constant entropy ceiling is asserted to close the physical estimate.

The exact finite obstruction uses the original ferromagnetic \(K_{64}\) graph at \(\tanh J=1/64\). Magnetization grouping produces 65 positive integer weights. Exact arithmetic proves \(g<13/100\), \(h>4/125\) for the distinct original two- and four-spin correlations, and hence

\[
\kappa_4\!\left(\sum_i\sigma_i\tau_i\right)
>395456368/390625>0.
\]

The overlap susceptibility therefore increases under sufficiently small uniform allocation field. Uniform strengths normalize the zero-field covariance operator to have largest eigenvalue one; an open set of actual Gaussian posterior fields has an eigenvalue greater than one. This rejects an almost-sure zero-field posterior-covariance domination step. It does not reject the desired averaged Hessian or even-mode inequality, and the degree-63 graph is not a cubic-critical example.

The certificate was run once in its final saved form and passed. Its files are:

| File | SHA-256 |
| --- | --- |
| [gaussian_allocation_certificate.py](../check/gaussian_allocation_certificate.py) | `6debf94a0c1dfeed341dab4f7161609aa04db76cab0c78cf595fa202bbbdb7a8` |
| [gaussian_allocation_certificate.json](../check/gaussian_allocation_certificate.json) | `2259df932d8b6d0128d9f7d2065cdd1aa8f08ffbd8c35cae8d267ed7a2a2e77b` |

This was one targeted finite certificate for a concrete proposed closure, not a graph or parameter scan. Every proof comparison uses integers or `Fraction`; decimal values are labeled display only.

Critical scope: actual critical free allocation, fixed finite observation set and fixed finite source, then fixed nonnegative \(\ell^1\) source by uniform truncation. The Gaussian Bayes/filter identities are applied directly to the actual disintegration. No quenched thermodynamic posterior limit or AF/quenched uniqueness is assumed. No uniform source-scale or observation-volume remainder is established.

The classical vector I–MMSE normalization was checked in Guo–Shamai–Verdú, arXiv:cs/0412108v1, Section II.B, Theorem 2, equation (22). The finite external-field spin-covariance theorem of Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3, was read for scope and is explicitly not applied to allocation product observables. The new manuscript supplies its own bounded-observable filtering derivations.

The contributor's mixed-covariance SDE was communicated to the query contributor before the coordinator independently supplied the same negative-PSD-drift seed. This overlap is development counted once. The Gaussian odd projection argument parallels the query contributor's separately developed BSC projection argument but does not identify the two channels or substitute for their independent reviews.

The next physical target is the averaged, source-sensitive third-kernel bound in GA20, with a separate scale-uniform lower estimate for \(A\). Both remain open. A later idea should be written separately rather than appended to this review freeze.

Revision 2 preserves the exact next-stage object. With \(Z=Uq\), base posterior covariance \(R_t\), original unforced-source posterior covariance \(R_t^m\), and \(b_t=\operatorname{Cov}_t(m,Z)\), it proves

\[
\mathbb ER_t=M-\operatorname{Cov}(\mathbb E[Z\mid\mathcal F_t])\preceq M,
\qquad H_t^m=m_t(R_t^m-R_t)+b_tb_t^T/m_t,
\]

and

\[
\mathbb E[m_tR_t^m]
=M+H_0^m-\mathbb E[m_tz_t^m(z_t^m)^T]\preceq M+H_0^m.
\]

Here every displayed expectation is under the base law and \(m_t\) is the exact observed-source density; its positive diagonal lower bound is proved. These first-moment PSD budgets remain compatible with the K64 pathwise failure. No bound on the required source-weighted Hilbert–Schmidt square is inferred from them. The coordinator separately observed the base total-covariance identity, while the contributor developed the two source-weighted formulas; these are development contributions, not an additional independent review.
