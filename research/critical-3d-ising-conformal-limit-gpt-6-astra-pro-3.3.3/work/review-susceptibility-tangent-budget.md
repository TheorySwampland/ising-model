# Independent review of the susceptibility tangent budget

Reviewed 2026-10-06 by the root researcher. Complete reviewed note:
[susceptibility-tangent-budget.md](susceptibility-tangent-budget.md),
SHA-256 `f402206c5d69162d104eb40242e3f39ac7826f40f72243b542ed34699ea21858`.

**Verdict: passed.** The older original unit owns the adopted strict susceptibility
growth argument and its reference-normalizer consequence. The current note
correctly extends its normalization budget to any positive scalar normalization
that is already tight on a fixed positive plateau probe, and substitutes that
budget in the independently proved Ward errors. It establishes no new
susceptibility exponent, tangent existence, or vanishing Ward response.

## 1. Adopted old proofs and primary scope

The root fetched and read both complete original-unit files at
`21bffd256553e5c1d07b0ba5a71c80418b238a84`:

* `work/susceptibility-bound.md`, blob
  `4e52753101323f8d104c95965d2e9829aebdff97`;
* `work/susceptibility-growth-refinement.md`, blob
  `291f4e8547cb2201c2b0be9a8de993ea032d4d8b`.

These paths are under the read-only
`research/critical-3d-ising-conformal-limit/` prefix. The links in the main
note fix both complete sources. No peer file was edited.

The root separately reopened [Duminil-Copin--Panis,
arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1,
Theorems 1.2--1.3, and the derivation (1.14)--(1.19). The reflected-current
construction and domain factorization in §2 were inspected as well; the source
agent independently read that complete Ising proof. The sharp length is infinite
at the prescribed critical point. Thus the fixed factor four in the axial
reindexing leaves every sufficiently large critical scale available. The
near-critical extension of the first peer file is not needed or adopted here.

The needed spectral gradient is justified using the positive two-site matrix
element \(w_j=q(j)+v_j\), together with coordinate monotonicity:
\[
0\le v_j-v_{j+1}\le w_j-w_{j+1}.
\]
Applying the spectral cutoff estimate to \(w\) bounds this by
\(Cj^{-1}q(\lfloor j/2\rfloor)\). On \(j\ge n/2\), the latter axial
argument is at least \(\lfloor n/4\rfloor\), and the number of increments is
the reflected coordinate distance. This is precisely the constant-form
estimate needed in (1.17). No positivity of an arbitrary off-diagonal spectral
measure is required. The positive two-site representation was already fully
reviewed in this unit's adaptive spectral proof.

The additional [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4)
Theorem 5.6 is the already independently audited all-ratio sliding estimate
\[
\chi_L/L^2\le C_{\rm IR}\chi_K/K^2,\qquad L\ge K\ge1.
\]
Its actual-model \(d>2\), nearest-neighbor and critical-continuity hypotheses
are met. Its constant is fixed before either scale varies. No Gaussian
scaling-limit conclusion is imported.

## 2. Recomputed strict-growth argument

MMS compares the infinite-state susceptibility with
\(\sum_{k\le N}(k+1)^2q(k)\), using respectively the \(\ell^1\) and
\(\ell^\infty\) shells. Both shell sizes are comparable to \((k+1)^2\).
The same comparison gives \(q(N)\le C\chi_N/N^3\).

Split \(H_N=\sum_{k\le N}(k+2)q(k)\) at \(r\). The infrared bound controls
the first part by \(Cr\), and the susceptibility sum controls the second by
\(C\chi_N/r\). Choosing the nearest allowed integer to
\(\sqrt{\chi_N}\), or using the direct bound when this exceeds \(N\), gives
\(H_N\le C\sqrt{\chi_N}\). Substitution in the DCP inequality gives
\[
cn^3\le X^2+nX^{3/2},\qquad X=\chi_{4n}.
\]
Since \(X\le Cn^2\), the quadratic term is at most a constant times the
second one. Hence \(X\ge cn^{4/3}\), with the fixed-factor floor handled by
monotonicity.

For the strict refinement fix \(K\), put \(a_K=\chi_K/K^2\), and use
sliding plus the shell bound to obtain \(q(k)\le Ca_K/(k+1)\) for
\(k\ge K\). Splitting at \(K,r\) now gives
\[
H_N\le H_K+C\left(a_Kr+\chi_N/r\right).
\]
Here \(\sqrt{\chi_N/a_K}\ge K\), since \(\chi_N\ge\chi_K\).
The same cutoff argument, including the case that it exceeds \(N\), yields
\[
H_N\le H_K+C\sqrt{a_K\chi_N}.
\]
The constants do not depend on the cutoffs.

If \(\chi_{N_j}\le MN_j^{4/3}\) on a divergent sequence, the all-ratio
sliding estimate makes \(\chi_N/N^2\to0\) on the whole sequence.
With \(K\) held fixed, \(\chi_N\to\infty\) gives
\(\limsup H_N/\sqrt{\chi_N}\le C\sqrt{a_K}\); only afterwards let
\(K\to\infty\). Thus \(H_N=o(\sqrt{\chi_N})\).
At \(n_j=\lfloor N_j/4\rfloor\), both terms in
\[
cn_j^3\le X_j^2+n_jX_jH_{4n_j},
\qquad X_j=O(n_j^{4/3}),
\]
are \(o(n_j^3)\), a contradiction. This verifies the full-scale limit
\(\chi_N/N^{4/3}\to\infty\). It assigns no rate to the unbounded factor,
and does not give an improved pointwise power lower bound.

## 3. Arbitrary positive normalization and real mesh

On a fixed positive plateau, a lattice cube of side \(L_n\asymp a_n^{-1}\)
contains at least \(cL_n^3\) ordered pairs for each displacement in the
half cube. Since the covariance and coefficients are nonnegative,
\[
\operatorname{Var}X_n(H)
\ge cd_n^2L_n^3\chi_{\lfloor L_n/2\rfloor}.
\]
This counts pairs in the infinite critical spin field. The finite lattice
cube is only a set of insertions; its covariance is not replaced by a
finite-volume Gibbs covariance.

Scalar tightness on this probe implies bounded variance: the ordinary Ising
fourth-moment inequality and Paley--Zygmund would otherwise put at least
\(1/12\) probability beyond a threshold tending to infinity. Along an
existing strong distributional tangent, this scalar tightness is automatic.
The strict susceptibility growth then yields
\[
d_n^2a_n^{-13/3}\ell_n\le C,\qquad \ell_n\to\infty,
\]
and hence \(d_n=o(a_n^{13/6})\). The proof is valid for all real meshes in
the specified sequence; no integer mesh selection or regular variation is
used.

For a nonzero centered tangent, some real Schwartz probe has positive
second moment. The independently proved moment convergence and infrared
upper variance bound give \(d_n\ge ca_n^{5/2}\). These bounds do not
choose an exponent. For a fixed nonzero power coefficient
\(d_a=c_0a^{3-\Delta}\), scalar tightness forces \(\Delta<5/6\),
including exclusion of equality. Nonzero tangents additionally require
\(\Delta\ge1/2\). These are only the coarse restrictions of the present
budget, not a claim that no sharper necessary restriction is known under
stronger hypotheses.

## 4. Ward substitutions and remaining response

Direct arithmetic verifies
\[
d_n/a_n=o(a_n^{7/6}),\qquad
d_n^2/a_n^3=o(a_n^{4/3}),\qquad
d_n^3/a_n^3=o(a_n^{7/2}).
\]
Thus the single-generator and contact configurationwise remainders are
\(o(a_n^{7/6})\).
For the exact Boolean correction the two powers are
\(o(a_n^{4/3})\) and \(o(a_n^{3/2})\), since its second denominator is
\(a_n^5\). The \(L_C\) approximation controls the complete commutator at
the slower \(o(a_n^{7/6})\) rate relative to the expression using \(X_n\)
with the continuum test operator. No speed of \(X_n\Rightarrow U\) or of
its mixed moments is asserted. The original identity retains exact
inner generators when paired with adjoint scores.

The singleton independence parameter is
\(d_na_n^{-3/2}=o(a_n^{2/3})\). This does not quantify the separate
ergodic pair self-averaging step. Likewise the smaller lattice remainder
does not make the continuum characteristic-functional derivative vanish.
There is no new dilation or special-conformal cancellation.

All claims here are analytic estimates already proved in the cited notes;
no numerical test is needed or substituted for their quantifiers.
