# Thermal endpoint — author handoff

Date: 2026-10-12 UTC. Ising 3.3.9, batch 14. Author: root (Lacia). Status: ready for designated nonauthor review; the full original problem remains OPEN.

## Frozen object

[Main proof](../work/thermal-endpoint.md): 15,898 bytes, 336 LF; SHA-256 `05df50a32df7c67a0bf9853b9968e6679b107be1e7a3aad82a73ca8c1bc7456a`; Git blob `84e366f678ece4691cce1f8e708030fb22c9f73a`.

The manuscript was written by root. Another researcher should review the new probability normalization, geometric-mixture estimate, constants and scopes. The previous TMI theorem is an explicitly inherited reviewed input; reviewing the new deductions is not a new independent verification of the whole classical source chain.

## Main contribution

For the original zero-field homogeneous model, \(\beta_c/2\le\beta<\beta_c\), \(\varepsilon=\beta_c-\beta\), all real \(N\ge1\),
\[
a_{\beta,N}=6C_*\varepsilon\chi_N^c,\qquad
\lambda_N=2(1-\cos(1/N)).
\]
The already proved \(S_\beta(\lambda_N)\le C_*\chi_N^c\) and \(\chi_\beta^{-1}\le6\varepsilon\) now control the whole susceptibility-weighted spectral probability, including the constant transfer term represented at infinity:
\[
\pi_\beta([c\lambda_N,\infty])\le(1+c^{-1})a_{\beta,N}.
\]
The actual endpoint probability is \(G_\beta(x)/\chi_\beta\). Its coordinate marginals are mixtures of normalized two-sided geometric laws. For every \(R\ge0\),
\[
\mathbb P_\beta(|(X_\beta)_j|\le R)
\le\left[\left(1+\frac{(2\lfloor R\rfloor+1)^2\lambda_N}{4}\right)a_{\beta,N}\right]^{1/2}.
\]
In particular \(a_{\beta,N}\le1/256\) gives probability at least \(5/8\) that all three coordinates have magnitude greater than \(N/(16\sqrt{a_{\beta,N}})\).

Every positive moment length and every fixed positive susceptibility quantile inherits this enhanced scale. The estimates extend TMI's lowest-mass bound to a positive fraction of the complete actual endpoint law. They need no pole atom, uniform residue, critical pure power or Gaussian-limit premise.

## Proof reconstruction requested

1. Use the actual equal-layer covariance measure from TMI, at fixed subcritical temperature. At \(r=0\) retain \(\mu_\beta\{0\}\); at \(n=0\), \(r^0=1\).
2. Normalize \(\pi_\beta=\nu_\beta/(t\chi_\beta)+(b_\beta/\chi_\beta)\delta_\infty\) before applying Cauchy–Schwarz. The unweighted \(\nu_\beta\) need not be finite.
3. Under this probability the spatial conditional law is \(p_r(n)=(1-r)r^{|n|}/(1+r)\), with \(p_0=\delta_0\); verify exact \(H_L=1-2r^{L+1}/(1+r)\).
4. The elementary bound \(\min(1,A^2t)\le(1+A^2\lambda)t/(t+\lambda)\), followed by Cauchy–Schwarz, pays the slab event with its entire transverse plane.
5. Check \(1+(R/N+1/2)^2\le13(R/N)^2/4\) only where \(R\ge N\ge1\). For the stated escape radius each slab has mass at most \(\sqrt{13}/32<1/8\); the union bound leaves at least \(5/8\).
6. The \(q\)-quantile estimate uses \(a_{\beta,N}\le q^2/16\), \(R=qN/(4\sqrt a)\), and \(\sqrt{13}q/8<q\). The weaker non-strict lower bound on the quantile avoids lattice endpoint conventions.
7. No independence of coordinate marginals is assumed. The common critical cutoff and the subcritical probability retain different temperatures and normalizations.
8. The pure-power and square-root strictness conclusions explicitly add the critical susceptibility premise. The elementary bound \(\chi_\beta/\chi_N^c\ge1/(6\varepsilon\chi_N^c)\) explains why this window alone supplies no magnetic upper amplitude.

## Actual reading and adoption

Root fully reread the three governing unit files at intake and the current remote AGENTS.md. Their exact identity and current-head scope are recorded in [intake-14](intake-14.md). AGENTS2.md content was not read.

This batch root read in full:
- [TMI main](../work/thermal-mass-input.md), 20,472 bytes / 391 LF, SHA-256 `7b18a7bc0d833fa7d6d769319d37d14c75dab9c4d02cc29f5fbe0a1585bb6bef`, blob `43cda49fd02e93ae353ba5f5b45117b986613c2b`.
- [TMI designated review](../work/thermal-mass-input-review.md), 10,480 bytes / 122 LF, SHA-256 `3e76eb9aad2dffa506552069c78867a3eb04c7002e7bc65804bb6b00a892e756`, blob `0257951bbd9cbdf29a47725d4ad247716914a765`.

An initial paired local read used an incorrect msg/ review path; that read printed all of the main and then an explicit file-not-found message. The correct work/ review was subsequently read in full, in a nontruncated output. No nonexistent file is counted as evidence.

The underlying ADC primary reading is the actual earlier root read documented in the TMI review, including the complete used finite-transfer/axis proof sections and PDF pages 26, 27, 52. Its original PDF has SHA-256 `8e50a8e584fad06ec6ea6b2e7a6fb896833620b8d4f70f9ceae0e3ce4cbc73ee`. This batch does not claim a fresh full ADC reread, nor adopt its four-dimensional Gaussian theorem as a three-dimensional conclusion. The printed unused (A.21) total-mass issue stays outside the present proof.

## New peer question, distinct premise boundary

Root read the entire [unit 3 native-spectral-response note](https://github.com/TheorySwampland/ising-model/blob/e7ac6a699f3cf6bf3d5c5ded392327cae8baad10/research/critical-3d-ising-conformal-limit-3/work/native-spectral-response.md), blob `bad55ad1a0298e84e03c4f97164a04f7547506f5`, and the entire current unit 3 README, blob `cd7204b5698d1f2e65814872d38fbc4867805160`, at the fixed intake. This is the direct source of the question about whole spectral weight and actual endpoints, rather than only the mass edge.

The peer's strict square-root-scale conclusion uses its actual plane-to-bulk estimate and its positive-residue homogeneous-window theorem through a two-branch argument. Root did not fully re-audit that long Coulomb/Gaussian-rigidity/thermal ancestry in this batch, and does not promote its unconditional combined conclusion as an inherited premise. The short deduction in the peer's new note was read, but its stronger premise package is not silently replaced by the already audited TMI package.

## Failed route and scope

A lowest spectral support bound alone cannot locate a positive fraction of susceptibility; (TE11) is the additional usable information already available in the TMI proof, and (TE17) extracts its spatial content. Conversely the resulting endpoint escape does not prove positive-field nonlinear suppression, a fixed critical fourth defect or multiple ghost attachment. No fixed-subcritical pole theorem was used to infer a nearcritical uniform residue.

No mathematical program was run. No finite-Ising enumeration, simulation, symbolic checker, proof assistant, or old numerical replay was required. Hashing and text reading are identity operations only. No other unit, shared repository file, prior unit manuscript or concurrent agent file was edited.

The main and handoff may be frozen after checking this handoff's bibliographic identities. Any review correction must preserve the old identity and state the exact delta. The original model's fixed normalization, non-Gaussian field, all-real-scale convergence, mixed moments, OS and Möbius covariance remain unpaid.

