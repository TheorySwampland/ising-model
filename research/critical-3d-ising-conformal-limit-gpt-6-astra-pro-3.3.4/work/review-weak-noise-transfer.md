# Independent review: microscopic weak-noise transfer

Date: 2026-10-07, batch 10. Reviewer: even-spectral branch, not the author of WT.

**Verdict: PASS for WT1–WT34 within the manuscript's separate finite, actual block-normalized, and conditional Riesz scopes. No mathematical correction is required.** The entire frozen manuscript, its finite checker and its result were read. Every new displayed identity, the constants \(32\) and \(480\), the covariance normalization, the common-space operator limit, and the order of limits were reconstructed. The original critical positive amplitude remains unproved.

## 1. Frozen object and source boundary

The reviewed [weak-noise-transfer.md](weak-noise-transfer.md) object is:

| Object | Bytes / lines | SHA-256 | Git blob |
| --- | --- | --- | --- |
| Main manuscript | 26,447 / 398 | e8da2410e18804a66c8ed8b34aa81681e44a9d67c406b06d1faa129b5823c714 | 87ac8278bf21c58b1af79a0cf390358810353cc0 |
| [weak_noise_transfer.py](../check/weak_noise_transfer.py) | 8,950 / 207 | 7e24fc3f25b6f9969c1a61f24af485edea8bc990137b3f8f33bfe9bcae9107db | 38a63e4cc268d2855b04869c977bb44aa8f0d148 |
| [weak-noise-transfer-result.json](../check/weak-noise-transfer-result.json) | 4,023 / 122 | b01b307d565df3bd148ae3f3afec94a26569d7b5b8aedb079d0d9256ec269e05 | a9fedc5714c10fc599c8c6428e70acb1f2c7e551 |

The two 3.3.3 WN objects were also read completely from their scratch copies and matched byte-for-byte to the Git blob identities pinned at [034ce36d67131b45cf5e7a38ae7e2df74ee69a1e](https://github.com/TheorySwampland/ising-model/commit/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e):

| Peer work file | Bytes / lines | Git blob |
| --- | --- | --- |
| [weak-noise-cubic-certificate.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/weak-noise-cubic-certificate.md) | 15,871 / 269 | 4779a0518310cbf068a56e9203aa40bf1f074f86 |
| [review-weak-noise-cubic-certificate.md](https://github.com/TheorySwampland/ising-model/blob/034ce36d67131b45cf5e7a38ae7e2df74ee69a1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-weak-noise-cubic-certificate.md) | 22,363 / 299 | e64a7ac5bb6593780138f38ecab02b46d8a2f440 |

This review reconstructs WN's finite-Hilbert-space algebra and the fixed-positive analytic detection implication. Its historical same-law trace, no-contact, Euclidean analyticity and Lee–Yang detection theorems remain attributed premises. The relevant finite Bayes argument in [boundary-observation-clock.md](boundary-observation-clock.md), BO1–BO4, and the conditional interface in [late-sparse-observation-refresh.md](late-sparse-observation-refresh.md) and [late-cubic-refresh.md](late-cubic-refresh.md) were reread. No complete historical proof chain is newly certified.

The reviewer directly reopened [Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3), including the arbitrary-sign field quantifier, and [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2, (3.11)](https://arxiv.org/html/1912.07973v4). These primary statements, rather than high-temperature mixing corollaries or all-order actual-spectator bounds, are the inputs used here. Their full paper proofs were not reopened.

## 2. WT1–WT5: the finite record has the stated complete linear space

The weighted finite space is
\[
 H=\mathbb R^I,\qquad
 \langle g,h\rangle_H=N^{-2}\sum_i\rho_i g_i h_i,\qquad \rho_i>0.
\]
Direct substitution into WT2 gives
\[
 \langle g,Ch\rangle_H
 =b^2\sum_{i,j}\rho_i\rho_jg_iG(i,j)h_j
 =E[T(g)T(h)].
\]
Thus \(C\) is positive self-adjoint in this weighted inner product even though its displayed coordinate matrix need not be symmetric in the unweighted Euclidean inner product. Similarly
\(\langle v,g\rangle_H=E[XT(g)]\). Positivity of the spin covariance supplies the required positivity; no inverse of \(C\) is needed.

At rate \(r_i=b^2N^2\rho_i>0\), the Gaussian observation likelihood has exponent
\[
 \sum_iY_i(s)\sigma_i-\frac s2\sum_i r_i\sigma_i^2.
\]
The second term is constant in the planted spins. Consequently the posterior retains the original graph and all original couplings, with the signed fields \(Y_i(s)\). The full path up to time \(s\) has the endpoint \(Y(s)\) as sufficient statistic. This is a diagonal Gaussian observation, not an altered coupling matrix or a random reveal mask.

The normalized record noise has covariance
\[
 \sum_i\frac{b^2\rho_i^2}{\alpha r_i}g_i h_i
 =\alpha^{-1}\langle g,h\rangle_H.
\]
It is independent of every spin variable. Each primitive \(Y_i(\alpha)\) can be recovered by selecting a coordinate test \(g\), since \(\rho_i,b,r_i\) are nonzero. Therefore the linear span of all \(Z_\alpha(g)\) is exactly the complete finite microscopic linear observation space. Allowing an intercept changes nothing because \(X\) and the record are centered.

The normal equation is
\[
 (C+\alpha^{-1}I)k_\alpha=v.
\]
Its covariance operator is strictly positive for every \(\alpha>0\), whether or not \(C\) is singular. Solving it proves WT5, including
\[
 k_\alpha=\alpha R_\alpha v,\qquad
 Q_\alpha=\alpha\langle v,R_\alpha v\rangle_H,\qquad
 R_\alpha=(I+\alpha C)^{-1}.
\]

## 3. WT6–WT12: the cubic score retains every correlated-noise term

Let \(\widetilde k_\alpha=\alpha v-\alpha^2Cv\). The exact resolvent identity gives
\[
 k_\alpha-\widetilde k_\alpha=\alpha^3R_\alpha C^2v.
\]
Since \(C+\alpha^{-1}I=\alpha^{-1}R_\alpha^{-1}\), its record variance is
\[
 \alpha^6\langle R_\alpha C^2v,
        (C+\alpha^{-1}I)R_\alpha C^2v\rangle_H
 =\alpha^5\langle C^2v,R_\alpha C^2v\rangle_H.
\]
This verifies WT7's power, both occurrences of \(C^2v\), and the single resolvent. It requires no Neumann-series condition.

For \(Y=T(h)\), let \(q=n/\alpha\) be the scalar noise variance and let \(\eta\) be the independent centered Gaussian noise. The exact expansion is
\[
 \mathcal C_\alpha
 =(\eta^3-3q\eta)+3Y(\eta^2-q)
   +3(Y^2-\nu)\eta+(Y^3-3\nu Y).
\]
The four terms have mutually orthogonal Gaussian degrees after conditioning on \(Y\). Their squared norms are
\[
 6q^3,\quad18\nu q^2,\quad9(m_4-\nu^2)q,\quad
 m_6-6\nu m_4+9\nu^3.
\]
This proves WT8 and \(S_\alpha\ge6n^3\alpha^{-3}>0\).

For any centered joint linear spin/noise variable \(L\),
\[
 E[L\mathcal C_\alpha]
 =\kappa_4(L,Z_\alpha(h),Z_\alpha(h),Z_\alpha(h)).
\]
All mixed Gaussian/spin cumulants vanish by independence, and the all-Gaussian fourth cumulant vanishes even when its Gaussian coordinates are correlated. The remaining spin cumulants have exactly the signs in
\[
 b_\alpha=-A+\alpha A_0-\alpha^2A_1.
\]
The cubic is generally not orthogonal to the actual linear record space. This fact is used explicitly by the checker and is not bypassed in WT10.

The score of the two-term linear predictor is \(Q_\alpha-\epsilon_\alpha^2\). Adding a scalar multiple of \(\mathcal C_\alpha\) changes it by
\(2\lambda b_\alpha-\lambda^2S_\alpha\).
The optimum \(\lambda=b_\alpha/S_\alpha\) proves WT10. The actual nonlinear conditional expectation \(m_\alpha\) has score at least this, while
\[
 E|m_\alpha-\ell_\alpha|^2=Em_\alpha^2-Q_\alpha,
\]
proving WT11.

For WT12, the finite Bayes/Itô formula gives
\[
 \frac d{ds}Em_s^2
 =E\sum_i r_i\operatorname{Cov}_{Y(s)}(X,\sigma_i)^2.
\]
Differentiating \(s\langle v,(I+sC)^{-1}v\rangle_H\) gives
\(\|(I+sC)^{-1}v\|_H^2\).
Both energies vanish at zero because \(X\) is centered. Integration proves exactly the signed integrated response formula. There is no claim that its integrand is pointwise nonnegative.

## 4. WT13–WT17: the uniform constants are valid

Assume the nonnegative source conditions and \(\|C\|\le1\). Cauchy–Schwarz gives, for any \(g\),
\[
 |\langle v,g\rangle_H|^2
 \le V\langle g,Cg\rangle_H\le V\|g\|_H^2.
\]
Hence \(\|v\|_H^2\le V\), and both
\(\operatorname{Var}T(v)\) and \(\operatorname{Var}T(Cv)\) are at most \(V\).
The entries of \(v,Cv\) are nonnegative because the spin coefficients and zero-field two-point entries are nonnegative. Also \(\nu\le n\le n_+\).

The valid positive-source moment bounds give
\(m_4\le3\nu^2\), \(m_6\le15\nu^3\), while ordinary Cauchy gives
\(m_4\ge\nu^2\).
Thus
\[
 S_0\le18\nu^3,\qquad
 S_\alpha\le(6+18+18+18)n_+^3\alpha^{-3}
 =60n_+^3\alpha^{-3}
\]
for \(0<\alpha\le1\). Every contribution has the correct scale.

GKS applied after positive-coefficient expansion gives
\(E[UY^3]\ge E[UY]EY^2\).
Together with the nonpositive fourth cumulant, this yields
\[
 0\le-\kappa_4(U,Y,Y,Y)\le2E[UY]\nu.
\]
Therefore WT15 follows from the variance bounds:
\(0\le A_0,A_1\le2\sqrt V\,n_+^{3/2}\) and
\(\epsilon_\alpha^2\le V\alpha^5\).

If \(A\ge a_0>0\) and
\[
 \alpha\le\min\{1,a_0/(32\sqrt V\,n_+^{3/2})\},
\]
then in fact \(\alpha A_0\le a_0/16\). The stated weaker conclusion
\(b_\alpha\le-a_0/2\) is valid; the term \(-\alpha^2A_1\) can only help.
Consequently
\[
 \frac{b_\alpha^2}{S_\alpha}
 \ge\frac{a_0^2\alpha^3}{240n_+^3},\qquad
 \epsilon_\alpha^2
 \le\frac{a_0^2\alpha^3}{1024n_+^3}.
\]
Finally \(1/240-1/1024>1/480\), proving WT17 with its displayed constant. These estimates are dimension-free in the size of the observed finite set.

## 5. WT18–WT21: the mixed-to-pure defect implication is legitimate

The primary DSS corollary compares the covariance at every signed field with its zero-field value. For any signed vector \(u\), the analytic scalar function
\[
 t\longmapsto\operatorname{Cov}_{tu}(\sigma_i,\sigma_j)
\]
therefore has a maximum at zero. Its second derivative there is
\(\kappa_4(\sigma_i,\sigma_j,M_u,M_u)\), proving WT18.

Contracting its first two entries against a nonnegative source \(w\) proves that the Hessian of \(D(w)=-\kappa_4(M_w)\) is positive semidefinite on the nonnegative cone:
\[
 D''(w)[u,u]=-12\kappa_4(M_w,M_w,M_u,M_u)\ge0.
\]
This is not a positive-matrix assertion for an arbitrary four-point pairing arrangement. It is the specific repeated-direction Hessian needed for convexity.

Nonnegativity and fourth homogeneity make \(q=D^{1/4}\) the gauge of the convex sublevel set \(D\le1\). Applying convexity to
\(w/q(w)\) and \(z/q(z)\) proves subadditivity when the denominators are positive; continuity handles zero values. Differentiating
\(q(Y+tX)\le q(Y)+tq(X)\) at \(t=0+\) gives
\[
 \frac{-\kappa_4(X,Y,Y,Y)}{D(Y)^{3/4}}\le D(X)^{1/4}.
\]
If \(D(Y)=0\), the polynomial \(D(Y+tX)\) has nonnegative coefficients by the finite four-current identity and is bounded by \(t^4D(X)\); its linear coefficient must vanish. This verifies WT19 in the zero case as well.

Since \(D(Y)\le2\nu^2\le2n_+^2\), cubing this upper bound proves WT20's denominator \(8n_+^6\). No withdrawn higher-cumulant estimate with an actual spectator is involved.

The reopened original-current identity has exactly the factor
\(2G(x,y)G(z,t)\) and the joining event in the sum of the two sourced currents. Positive coefficient expansion proves WT21. Repeated labels use symmetric-difference source sets; they are not discarded. Neither of the two extra vacuum currents from the augmentation route appears here.

## 6. WT22–WT28: the actual normalization and bounded arrays

The observed set is finite at fixed real \(N\), and \(\rho_z>0\) on precisely its listed sites. For sufficiently large \(N\) it is nonempty. Conjugating \(C_\infty\) by the isometry \(g\mapsto\sqrt{\rho}\,g\) gives
\[
 \lambda_N^{-1}
 \bigl(\sqrt{\rho_z}G_\infty(z,w)\sqrt{\rho_w}\bigr),
\]
so its norm is one. Its top eigenvalue is strictly positive because its diagonal contains positive \(\rho_z\).

In a finite outer box, entrywise \(G_\Lambda\le G_\infty\) does not give a Loewner comparison. The manuscript uses the correct substitute: take absolute values of the signed coefficient vector inside its quadratic form, then use the nonnegative infinite kernel and its largest eigenvalue. This proves \(\|C_\Lambda\|\le1\) in the weighted Hilbert norm. The calibration \(b_N,\lambda_N\) is fixed using the prescribed infinite state before varying the outer box.

A finite cover of the compact support of \(f(x/N)\) by translates of the side-\(\lfloor N\rfloor\) cube bounds \(EX_{N,\Lambda}^2\) by a fixed \(V_f\). Positivity lets the finite-volume covariance be bounded by the infinite one. The weight \(n_N=N^{-2}\sum\rho_zh(z/N)^2\) converges to \(\int\rho h^2>0\) by an ordinary real-scale Riemann sum. Thus the uniform finite certificate applies to all sufficiently large real \(N\).

The translation/overlap estimate was independently reconstructed. On a square \(B\) of side \(m\asymp N\) where \(\rho\ge\rho_0\),
\[
 0\le\operatorname{Cov}(S_B,\tau_{(t,u)}S_B)
 \le\operatorname{Var}S_B.
\]
Its convolution multiplicity is at least \(cm^2\) for tangential displacements of size at most \(m/2\). A fixed number of such windows covers any fixed multiple of \(N\), for arbitrary window center and normal displacement. The Rayleigh quotient using a constant vector on \(B\) gives
\(\lambda_N\ge\rho_0\operatorname{Var}S_B/|B|\).
Combining these facts proves both bounds in WT25, including
\(\chi_N\le C_\rho N\lambda_N\).

The same argument in three dimensions gives translated-window control and fixed-factor comparisons for \(\chi_N\). Its cube-overlap lower bound and the elementary upper bound imply
\[
 \Gamma_{\lfloor N\rfloor}^2\asymp N^3\chi_N .
\]
No coordinate monotonicity of \(G\), unproved power exponent, or comparison at unrelated scale ratios is needed. The translated-window bound then proves WT26 uniformly over observation anchors and outer boxes.

In particular,
\[
 |v_{N,\Lambda}(z)|^2
 \le C\frac{N^2\chi_N^2}
              {\lambda_N\Gamma_{\lfloor N\rfloor}^2}
 \le C\frac{\chi_N}{N\lambda_N}\le C.
\]
The plane row bound in WT25 then controls \(C_{N,\Lambda}v_{N,\Lambda}\) in the supremum norm. This checks WT27. The infrared bound independently gives \(\lambda_N\le C_\rho N\).

These coefficient arrays may depend on \(N\) and the finite outer graph. WT27 makes them uniformly bounded; it does not make them three fixed smooth profiles. That distinction is preserved in WT6, §6 and the later conditional branch.

WT28 is a genuine missing amplitude premise. If its ordered lower limit is positive, one first fixes \(a_0>0\), then chooses one fixed \(\alpha>0\) from WT16. Finite inequalities pass with the outer-volume limit first. WT20 then supplies a pure fourth defect for the same fixed positive \(\Gamma\)-normalized bulk test. The already available mixed-moment passage makes every corresponding actual tangent non-Gaussian. A hypothesis only on selected radii has only that selected-radius consequence.

At each fixed \(N\), all relevant sources and observed sites are finite. Their polynomial moments and the finite resolvent converge through free exhaustion. No identification of the complete infinite-dimensional posterior is needed.

## 7. WT29–WT32: a common-space operator limit, including the zero set of \(\rho\)

This is a separate branch with the unproved actual hypotheses P and R, \(1<p<2\), a fixed \(c>0\), and one chosen same-law body/trace sequence. In this branch the bulk normalization is
\(X_a=c\,a^{3-p/2}\sum_xf(ax)\sigma_x\) and the plane normalization is
\(b=c\,a^{2-p/2}\), not the spectral calibration of §6.

The finite weighted-space norm is
\(a^2\sum_z\rho(az)g(z)^2\). Mapping \(g\) to
\(\sqrt{\rho(az)}g(z)\) on each cell \(az+[0,a)^2\) is an exact isometry.
Integrating WT30 against such a step function gives
\[
 \sqrt{\rho(az)}\,c^2a^{2-p}
 \sum_w\rho(aw)G(z,w)g(w),
\]
which is precisely the embedded \(C_ag\). Extending the operator by zero on the orthogonal complement therefore gives the claimed kernel, with no missing cell-area factor.

Both kernels fit inside one fixed compact set for small \(a\). For
\(|x-y|\le\varepsilon\), the discrete Schur row integral is bounded by
\[
 C a^{2-p}
 \sum_{|z-w|\le\varepsilon/a+O(1)}
 (1+|z-w|)^{-p}
 \le C\{\varepsilon^{2-p}+a^{2-p}\}.
\]
The continuum near-diagonal row integral is \(O(\varepsilon^{2-p})\).
The same estimates hold for columns by symmetry. In particular the
\(z=w\) diagonal contributes only \(O(a^{2-p})\); this is where the plane
dimension two and \(p<2\) matter.

Off this strip, the Riesz convergence is uniform because the lattice anchors are separated by at least \(\varepsilon/2\) for small \(a\). Uniform continuity of \(\sqrt\rho\) suffices, including at every zero of \(\rho\); smoothness of its square root is not required. Kernel convergence there is uniform, so its Schur norm tends to zero. First letting \(a\to0\) and then \(\varepsilon\to0\) proves WT31 in operator norm. An \(L^2\) kernel or Hilbert–Schmidt argument would be invalid for this singularity range; the manuscript correctly uses Schur integrals.

The bulk-plane support gap removes the singularity from \(v_a\). Under P/R its rescaled covariance is a uniform Riemann sum for the stated smooth function \(v\) on the observation compact set. The embedded vectors therefore converge to \(\sqrt\rho\,v\) in ordinary \(L^2\).

The limiting identification at zeros of \(\rho\) is exact:
\[
 g\mapsto\sqrt\rho\,g:
 L^2(\rho\,dz)\longrightarrow
 \{F\in L^2(dz):F=0\text{ a.e. on }\{\rho=0\}\}
\]
is onto and isometric. Its inverse may be unbounded as a pointwise multiplier, but for every vector in the displayed range the weighted norm of \(F/\sqrt\rho\) is exactly \(\|F\|_2\). No lower bound on \(\rho\) near its support boundary is needed. The limiting operator and covariance vector vanish on the complementary subspace. The identity action of the resolvent there has zero contribution to the scalar score.

All embedded operators are positive, so \(\|(I+\alpha K_a)^{-1}\|\le1\).
For fixed \(\alpha\), the resolvent identity and WT31 give norm convergence of the resolvents. Combining this with vector convergence proves WT32. Because the finite score was already the entire microscopic linear supremum, WT32 passes that full supremum. It is not an exchange of a limit with a supremum over only fixed smooth test scores.

The outer free-volume limit precedes this comparison. The observation region remains compact in physical coordinates. No noiseless full-plane inverse or mask-dependent predictor appears in this conclusion.

## 8. WT33–WT34: three fixed tests and the exact limit order

The positive bulk gap makes \(v\) smooth everywhere on the plane.
The compactly supported function \(\rho v\) is smooth. Since
\(|z|^{-p}\) is a locally integrable tempered kernel on the plane,
derivatives of its convolution with \(\rho v\) can be transferred to
that smooth compact factor. Thus \(C_\rho v\) is smooth. A compact
smooth cutoff equal to one near \(\operatorname{supp}\rho\) gives two
fixed tests representing \(v,C_\rho v\) in \(L^2(\rho)\), independently
of \(a\) and \(\alpha\).

For each fixed strength, Gaussian independence is exact at every
finite mesh and outer volume. The deterministic finite noise Gram
matrices converge by Riemann sums. The stipulated same-law spin/trace
moment passage, with fixed positive absolute-coefficient envelopes,
therefore passes all moments up to and beyond the degrees needed for
the score. The finite cubic may use the fixed limiting \(\nu,n\) and
\(b_\alpha/S_\alpha\); it need not use the actual finite variance at
every mesh because its score is passed by joint moment convergence.

The comparison of the score with the full microscopic linear
benchmark is taken before limits. WT32 gives the latter limit, and the
polynomial moment passage gives the former. This proves WT33 with
outer volume first, then the chosen real mesh sequence.

Only after those fixed-strength limits may \(\alpha\downarrow0\).
The limiting identities give
\[
 b_\alpha=-A+O(\alpha),\qquad
 \alpha^3S_\alpha\to6n^3,\qquad
 \alpha^{-3}\epsilon_\alpha^2=O(\alpha^2),
\]
so WT34 has coefficient \(A^2/(6n^3)=A^2/(6\|h\|_{L^2(\rho)}^6)\).

WN's implication from non-Gaussianity to \(A>0\) was independently
rechecked within its stated class. A nonzero analytic nonpositive
fourth kernel can be evaluated on a nondegenerate tetrahedron and
moved by a Euclidean motion to one body point and three plane points.
Its restriction is analytic on the connected set
\((0,\infty)\times\mathbb R^2\times\operatorname{Conf}_3(\mathbb R^2)\).
It cannot vanish on the whole positive testing region. The integral is
therefore strictly negative. The no-contact premise and actual
Lee–Yang detection are essential to obtaining the initial nonzero
separated kernel. This proves a conditional implication, not actual
critical non-Gaussianity.

No diagonal schedule \(\alpha=\alpha(a)\) with the three fixed limiting
tests is proved. A covariance-profile approximation error would
contribute at order \(\alpha\) times its squared coefficient error;
without a rate it need not be negligible compared with \(\alpha^3\).
The manuscript states this limitation explicitly.

## 9. Independent finite verification

The checker was copied without edits to the separate scratch directory
\(\texttt{batch10\_wt\_review/}\) and executed with
\[
 \texttt{uv run --no-project python
 /workspace/scratch/e8e2ee1b0925/batch10\_wt\_review/weak\_noise\_transfer.py}.
\]
It returned **PASS: 3 graphs, 9 strength records, 96 exact assertions**.
The scratch result is byte-for-byte identical to the frozen original
JSON. The main manuscript, original script and original result retained
all three SHA-256 hashes in §1 after this execution. No original result
was rewritten.

The reviewer also checked the implementation. Its spin weights
\(\prod_e(1+\tanh J_e\,\sigma_x\sigma_y)\) differ from the corresponding
Ising Boltzmann weights by a common factor. All spin sums use
\(\texttt{Fraction}\). The independent microscopic Gaussian noises are
integrated analytically: odd powers vanish and each even power uses
its exact double-factorial moment. The record polynomials have the
correct noise variances \(1/(\alpha b^2N^2\rho_i)\).

The exact assertions include the complete linear score, fifth-order
loss, four-term cubic variance, correlated-noise cancellation,
nonzero linear/cubic covariance, full polynomial score, mixed-to-pure
defect, and the explicit sufficient constants. The positive matrix
row-sum test bounds the spectral radius of the nonnegative coordinate
matrix; its similarity to a positive symmetric matrix makes this the
correct weighted operator-norm bound.

This run independently reproduces the author's exact finite program.
It is not a separately designed second algorithm and is not presented
as one. The separate analytical reconstruction in §§2–8 supplies the
non-numerical review. No finite example proves a critical scale
estimate or posterior convergence.

## 10. Disposition

WT1–WT34 may be adopted with their existing scope separation.

The actual contribution is an exact full microscopic Gaussian linear
benchmark, a dimension-independent cubic gain criterion, a
mixed-to-pure fourth-defect implication, and uniformly bounded
covariance-generated arrays at the actual block normalization.
Under P/R, a separate operator-norm theorem identifies the complete
microscopic Gaussian linear benchmark with the continuum resolvent,
allowing the fixed three-test polynomial score to beat that complete
benchmark whenever its still-unproved mixed amplitude is positive.

The following remain absent and must stay explicit: a positive WT28
amplitude; the actual pure-power P/R branch or full-mesh law; a
comparison with the complete mask-dependent linear predictor in a
Bernoulli reveal experiment; complete nonlinear posterior or
sigma-field convergence; and the original non-Gaussian conformal
scaling-limit theorem. The independent-pair example correctly
calibrates why a positive microscopic interaction and a positive
linear response do not supply the needed amplitude.

No required mathematical edit was found in the frozen object.

