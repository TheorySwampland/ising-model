# Independent review of bounded profiles and retained smooth sufficiency

Adopted in Ising 3.3.3, batch 49. The full 323-LF nonauthor review and its original 558-LF author were read back by root. Three navigation targets below are redirected to the adopted author and preserved source/readback archives; no proof text or formula is changed. [Exact adoption record](../input/native-and-retained/frozen-manuscripts.json) and [coordinating audit](review-native-and-retained-profile-chain.md).

2026-10-08 UTC. Unit **Ising 3.3.3**. Reviewer: **/root/review_native_initial_cost**. This is a complete nonauthor review of an already frozen manuscript. I did not supply its proof seed, formulate its statements, write its draft, or participate in its pre-freeze repairs. The coordinator and the retained-profile continuation author retain the contributions declared in their manuscript. My earlier independent NI review is a different task and is not a claim of authorship of RP or its inputs.

**Verdict: accept RP1–RP45 as stated. No mandatory mathematical repair found.** Every numbered step and the unnumbered ordered-law and compatible-limit passages were independently reconstructed. Acceptance is conditional on the original Gaussian-source Binder defect tending to zero on a subsequence of the same actual SQ list. The full Gaussian/erasure profile theorem covers every fixed finite strength bound; the original one-pass retained rule with threshold one half covers only the declared range \(\alpha L\le1/4\). The microscopic separating-plane CP17, complete-boundary recovery, positive fourth amplitude and the original conformal-limit problem remain open.

The two substantive profile additions are justified: the hard boundary uses a weak-\(L^2\) kernel estimate to control translated slivers, and the finite retained coordinates are compared after fixed Gaussian noise using the original mask law. Neither conclusion is obtained by renaming a bulk record or by assuming independent retained flags.

## 1. Frozen object, complete reads and immutable bindings

The reviewed author is [bounded-profile-retained-smooth-sufficiency.md](bounded-profile-retained-smooth-sufficiency.md).

| Object | Bytes | LF | SHA256 | Git blob |
| --- | ---: | ---: | --- | --- |
| Complete RP author | 36,414 | 558 | 2f0604d093f86114e962b06eb7d7f20fdaaff30e2bea7918876920442b5f7929 | 490207d1849086f50e55cef649216a51f28a1294 |
| Author source manifest | 12,477 | 179 | 85c0cf419f72a3e72e558f792a57c3a9c680c25eda4706580e3453a0b3043bd7 | 81ba0ac290b3586a96280ec8cab69561debb11bd |

The complete author and its complete manifest/freeze were actually read. The author was first read in full, then its delicate proof ranges were reread after the source reconstruction. All exact identities were independently recomputed from the local bytes; none changed.

The following are the actual proof-reading scopes of this reviewer, not inherited descriptions of somebody else's reading.

| Source | Bytes / LF | Actual read in this review chain |
| --- | ---: | --- |
| FA, complete finite-strength output density | 14,699 / 236 | Fresh complete author; FA1–FA22, finite density lemma, actual-model application and complete-record passage |
| SA, finite-strength smooth sufficiency | 24,252 / 330 | Fresh complete author, including all strength and source qualifications |
| SA review | 23,847 / 211 | Fresh complete review; its common-measurability paragraph was reread after a display elision |
| LP, latent posterior weak comparison | 19,928 / 325 | Fresh complete author and all its original range qualifications |
| LG, Lipschitz channel comparison | 15,570 / 204 | Complete actual reading by this same reviewer in the immediately preceding NI task; retained reading and fresh exact-byte verification here |
| LC, common smooth linear record | 18,144 / 296 | Fresh complete author, including width comparison, interpolation, noise and provenance |
| CR, covariance-row pruning | 22,312 / 418 | Fresh complete published author, including the repaired within-\(T\) pin scope and adoption |
| BL, conditional-law pruning | 14,411 / 207 | Fresh complete published author, including all BL1–BL16 and adoption |
| BL review | 15,805 / 134 | Fresh complete published review; a standalone reread filled the earlier combined-output elision |
| GLM, Gaussian likelihood moment budget | 14,786 / 248 | Complete actual reading by this same reviewer in the preceding NI task; retained reading and fresh entire-byte verification here |
| CP, conditional-boundary projection continuity | 17,943 / 264 | Fresh complete immutable peer author, CP1–CP17 and adoption |

The exact paths, SHA256 values, Git blobs, reader-specific scopes and immutable bindings are in [source-identities.json](../input/native-and-retained/source-identities.json). I freshly used the GitHub plugin, read-only, to compare all five published source files to their full local UTF-8 texts and all six frozen originals to their complete selected entries in the immutable publication archives. Every comparison passed. FA, SA, its review, LP and LG are in the [batch 48 frozen archive](https://github.com/TheorySwampland/ising-model/blob/c7f82e98998e746694a57f32825fd048e83ed7c9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/finite-strength-general-targets/frozen-manuscripts.json); LC is in the [batch 47 frozen archive](https://github.com/TheorySwampland/ising-model/blob/561dbe52d6dd327cafa08ad3bc5c60cc03de6fd6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/density-and-records/frozen-manuscripts.json). The archive containers were parsed to select and compare these objects. This is not a claim to have mathematically read every unrelated archived object. Full transport evidence is in [remote-readback.json](../input/native-and-retained/remote-readbacks.json).

The [original DSS theorem](https://arxiv.org/html/2107.09243v3), its finite setup, Theorem 1.1 and Corollary 1.3 were directly read in the preceding NI task by this same reviewer. Arbitrary signed common pins and an infinite perturbation at one unpinned site were reconstructed there. I retain that exact source scope; I do not claim a fresh reading of the complete DSS induction, the complete historical SQ/FO chain, or CR's separate 510-LF review. No withdrawn alternative Appendix C argument is used. FA's inherited tensor and critical bounds are explicit accepted inputs, whose uses in FA and RP were reconstructed. The SA review's disclosed upstream LC/LP authorship is preserved rather than hidden by an undifferentiated review label.

## 2. RP1–RP12: one original model, two stated strength ranges

The reference is the prescribed critical nearest-neighbor, zero-field free Ising state. \(w,W,\lambda,V,\delta_R\) retain their original Gaussian-source definitions. In particular, \(\delta_R\) is never recalibrated to the profile or a strip. The actual covariance is translation invariant, nonnegative entrywise and positive semidefinite. The Fourier positive-definiteness calculation from LC gives \(0\le G*w\le\lambda\), the exact width inequality, and \(V\asymp W\lambda\). GLM supplies the stated same-SQ kernel and both square budgets. Those inputs give RP2–RP3 without assuming a power law or a continuum covariance.

The profile \(r=r_0\mathbf1_\Omega\) is fixed while \(R\) varies, \(0\le r_0\le L\), and \(\Omega\) has finitely many fixed affine boundary planes. The set \(\{r_0>0\}\cap\Omega\) is open and nonempty. This gives positive continuous Gaussian mass; it also gives active lattice points for all sufficiently large scales. Isolated smaller scales with no active sites are harmless zero-record cases. \(\nu_R=r\mu_R\) is a finite measure, not a probability measure.

For the signed target profiles, positivity of covariance entries gives
\[
E|A_R^a|^2\le \|\varphi_a\|_\infty^2,\qquad
E|A_R|^2\le B_0.
\]
The Euclidean Lipschitz envelope used later is
\[
b_i=V^{-1/2}\Big(\sum_a(v_i^a)^2\Big)^{1/2}
\le \sqrt{B_0}\,w_i/\sqrt V .
\]
This avoids an unnecessary extra dimension factor. There is no assumption that the targets are supported where observations occur.

For each active site, the exact rational calibration has
\[
E[Y_i^E\mid\sigma]=\sqrt{s_i}\sigma_i,\qquad
\operatorname{Var}(Y_i^E\mid\sigma)=1.
\]
Indeed the conditional second moment is \(1+s_i\), while its mean square is \(s_i\). Independent conditional noises give the common record covariance \(C=I+\sqrt S G\sqrt S\), including its diagonal. Zero reveals are distinguishable from nonzero spin reveals, so the full erasure record is exactly \((B,\sigma_B)\). Since \(\sum_i\pi_i<\infty\) at fixed \(R,\alpha\), \(B\) is almost surely finite. No countable Gaussian record is assumed to be an \(\ell^2\)-valued random vector.

The compact support of each \(h\) makes RP7 a finite sum at fixed \(R\). RP10 uses the very same coefficients as the full erasure coordinate. Thus the retained/noisy coordinate is measurable from \((T,\sigma_T)\) plus independent noise. Adjoining that independent noise leaves the full posterior unchanged and proves RP12. These genuine sigma-field inclusions make the differences in RP8 and RP11 nonnegative.

RP8 and RP11 have different hypotheses for a mathematical reason: the complete-channel comparison needs eventual small individual probabilities and a fixed finite macroscopic norm; the original row-pruning rule needs a positive row margin. The latter is supplied by \(\alpha_0L\le1/4\) with threshold \(1/2\). I find no extension to all finite strengths for that same retained rule in the proof, and none is claimed.

## 3. RP13–RP15: the hard-boundary estimate retains the correct endpoint

Fix a center \(i\). For \(t\ge1\), the condition \(k_R(i,j)>t\) restricts \(j\) to \(1+|i-j|_\infty<Rt^{-2/3}\). If the right side is less than one the set is empty. Otherwise the lattice count is at most \(CR^3t^{-2}\), including the central atom. Each \(\mu_R\) atom is at most \(CR^{-3}\). This proves the uniform tail bound \(Ct^{-2}\), including centers outside the weighted bulk.

For a set of mass \(m\), split layer cake at \(\tau\ge1\):
\[
\sum_{j\in E}\mu_R(j)k_R(i,j)
\le m\tau+\int_\tau^\infty Ct^{-2}\,dt
=m\tau+C/\tau.
\]
Choose \(\tau\) of order \(m^{-1/2}\), enlarging constants near \(m=1\). The result is \(C\sqrt m\); \(m=0\) is immediate. This is exactly the weak-\(L^2\) endpoint needed by RP14. It does not replace GLM's logarithmic strong square norm by a uniform one.

For \(\ell\ne0\), \(u=|\ell|_\infty/R\le1\), crossing the boundary of the finite intersection crosses at least one of its defining planes. The changed sites lie in finitely many continuum slabs of thickness \(C_\Omega u\). Cover sites by cells of side \(1/R\). Their union lies in slabs enlarged by \(C/R\), and the weight at the cell's lattice anchor is bounded by a constant times a wider Gaussian on the cell. Division by \(W\asymp R^3\) changes the sum to a bounded continuous Gaussian integral. Integration in the normal direction bounds each slab's mass by its thickness, uniformly in its offset and orientation. This treats irrational normals as well as coordinate planes. Since nonzero lattice shifts have \(u\ge1/R\), RP15 follows. The zero shift is separately zero.

Multiplying the RP14 estimate by the RP3 kernel prefactor gives
\[
\lambda^{-1}\sum_{j\in E_\ell}w_jG(i,j)
\le C\sqrt{\mu_R(E_\ell)}
\le C_\Omega\sqrt u.
\]
This is the required uniform boundary-sliver contribution. It is stronger than a bare small-measure assertion and uses the actual spatial kernel.

## 4. RP16–RP21: weighted spectral approximation and spatial compactness

On the active weighted space, the quadratic form of \(\mathsf T_r\) is a positive multiple of the original covariance form at the coefficients \(w_ir_ih_i\). Its kernel is symmetric with respect to \(\nu_R\). The row estimate from \(G*w\le\lambda\) gives both the \(\ell^\infty\) bound \(L\) and the weighted Schur \(L^2\) norm bound \(L\). Therefore \(U_rh=\sqrt{\nu_R}h\) is a unitary identification with \(\ell^2(I_R)\) and
\[
\sqrt S G\sqrt S=\alpha U_r\mathsf T_rU_r^{-1}.
\]
Zero-profile coordinates have already been omitted, so no division by zero occurs here.

For translations, a useful exact splitting of the shifted source is
\[
\begin{aligned}
w_{j+\ell}r_{j+\ell}h_{j+\ell}-w_jr_jh_j
={}&w_jr_j(h_{j+\ell}-h_j)\\
&+w_jh_{j+\ell}(r_{j+\ell}-r_j)\\
&+(w_{j+\ell}-w_j)r_{j+\ell}h_{j+\ell}.
\end{aligned}
\]
The first term costs \(L[h]_{R,1/2}\sqrt u\). The smooth part of the second costs \(C\operatorname{Lip}(r_0)\|h\|_\infty u\); its hard part is bounded by the preceding sliver estimate. The Gaussian derivative inequality costs \(Cu\,w_{\sqrt2R}\) in the third term. LC's Fourier identity gives \(\lambda_{\sqrt2R}\le2^{3/2}\lambda_R\), so its convolution costs \(CL\|h\|_\infty u\). For \(u>1\), the two output sup norms suffice. This proves RP18 with no derivative estimate on \(G\).

The initial functions \(\mathsf T_0\varphi_{a,R}\) have uniform scaled Lipschitz bounds by LC's translated-source argument. Boundedness and those bounds imply the required one-half Hölder bounds. For each fixed integer \(n\), repeated RP18 bounds \(\mathsf T_r^n\mathsf T_0\varphi_{a,R}\); constants may depend on \(n\), which remains fixed.

For the spectral step put \(x=2t/L-1\). On \(0\le t\le L\),
\[
(1+\alpha t)^{-1}=(1-q_\alpha)(1+q_\alpha x)^{-1},
\qquad q_\alpha=\frac{\alpha L}{2+\alpha L}.
\]
The remainder of the finite geometric polynomial is at most \(q_\alpha^{N+1}\), because \((1-q_\alpha)/|1+q_\alpha x|\le1\). Thus RP20 is a genuine weighted \(L^2\) spectral estimate, uniform for \(0<\alpha\le M\), since \(q_M<1\). There is no claim that the exact resolvent has a positive kernel or a uniformly bounded \(\ell^\infty\) inverse at large strength.

For each fixed \(N\), the polynomial coefficients are bounded uniformly in that strength interval. Its spatial family is consequently bounded and one-half Hölder. Multilinear interpolation preserves that modulus: below a lattice spacing, the gradient bound \(CR^{1/2}\) times a displacement \(t\le1/R\) is at most \(C\sqrt t\); above a lattice spacing, the lattice modulus controls nearby grid points. Uniform Gaussian tails and \(\nu_R\le L\mu_R\) control the complement of a fixed cube. A smooth partition on that cube approximates every interpolated function uniformly there, with bounded coefficients.

Choosing \(N\) first, then the cube, then a finite smooth partition yields arbitrarily small \(L^2(\nu_R)\) errors. Enumerating these finite sets for successive accuracies and finitely many targets proves RP21. The resulting family can depend on the fixed \(M,r,\varphi_a\), but not on \(R,\alpha,F\) or a subsequently selected Binder-vanishing subsequence.

## 5. RP22–RP26: exact regression, null profiles and fixed-noise cost

The Gaussian regression parameters are also the linear projection parameters of the actual experiment, because the actual joint covariance of \((A_R,Y)\) is the same. Since \(C\ge I\), its inverse is bounded; the Schur residual \(H^{lat}\) is positive semidefinite, including degenerate target cases. All linear statistics are defined as \(L^2\) limits of finite sums.

Directly substituting the definitions gives
\[
C^{-1}B_a^{lat}
=\sqrt\alpha\sqrt{W\lambda/V}\ U_r
(I+\alpha\mathsf T_r)^{-1}\mathsf T_0\varphi_{a,R}.
\]
Both the factor \(W\) and the original normalization \(V\) are necessary; RP23 has them correctly. Genuine covariance Cauchy–Schwarz gives
\[
B_a^{lat}(B_a^{lat})^\top
\preceq E|A_R^a|^2\,A.
\]
Taking the rank-one norm, then \(C^{-1}\le I\), gives \(E|m|^2\le\alpha LB_0\). This is not an entrywise-to-Loewner inference. Using \(C\le(1+ML)I\), the RP21 coefficient error becomes the RP24 prediction error in either matched covariance law.

The Riemann sum in RP25 converges because the compactly supported integrand is bounded and its only discontinuities lie on finitely many planes. Dependencies must be removed in \(L^2(r\gamma_3)\), not in unweighted \(L^2\). If a smooth linear combination has zero weighted norm, it vanishes almost everywhere on the open set \(\{r_0>0\}\cap\Omega\). Continuity then forces pointwise vanishing throughout that open set, hence at every active lattice point for every \(R\). Deleting such a dependence loses exactly zero record information, including where \(r\) has zeros. A greedy independent enumeration preserves the increasing approximation spans.

For each fixed remaining \(J\), the limiting Gram matrix is strictly positive definite, so \(\Gamma_{R,J}\ge c_JI\) eventually. The optimal finite predictor's coefficient matrix \(D_J\) obeys
\[
c_J\|D_J\|_{HS}^2
\le E|D_JZ^{\bullet,J}|^2
\le\alpha LB_0.
\]
Adding independent \(\epsilon\eta_J\) to that trial costs exactly \(\epsilon^2\|D_J\|_{HS}^2\); its cross term is zero. Reoptimization only improves it. This proves RP26. The bound is for each fixed \(J\); no lower eigenvalue uniform in \(J\) is used.

## 6. RP27–RP30: one actual bulk degradation, then posterior comparison

On a positive compact strength interval \([a,M]\), start with the original all-site bulk channel of strength \(4L\alpha\). Its precision is positive on every site, including where the observation profile vanishes. The target coefficient matrix satisfies
\[
\|D\|_{HS}^2
=\frac{\lambda}{\alpha V}
 \sum_{i,a}\frac{(v_i^a)^2}{w_i}
\le\frac{B_0}{c_0\alpha}.
\]
For the displayed operator \(\mathcal L\), its first output contributes at most \(I/4\) to \(\mathcal L^*\mathcal L\). Choose \(\theta>0\) with \(\theta^2B_0/(c_0a)\le3L\); its target output contributes at most \(3I/4\). Thus \(I-\mathcal L\mathcal L^*\) is a positive covariance for an independent complementary Gaussian family.

Applied to the original bulk signal, the two means are exactly \(\sqrt S\sigma\) and \(\theta A_R\). The total conditional noise covariance is \(I\), so the noises in the profile and noisy-target outputs are independent standard Gaussians, independent of the spins. This remains true if all target support lies in the zero set of the profile. There is no division by \(r\), no altered Ising prior and no DSS application to a nonlocal target likelihood.

The added target rows are square summable. Their finite partial sums are Cauchy under the actual strong law and under its matched Gaussian law, since both have the same bounded covariance. They are therefore Cauchy under their average measure. A common almost surely convergent subsequence defines the same measurable map under both laws. The same reasoning supplies versions of the finite vector of complete regression means. This avoids an unsupported large-strength equivalence-of-measures assumption.

I independently checked FA's actual role here. With \(g=\sqrt\nu\), projection \(f\) onto Gaussian polynomial degree at most \(m\) gives
\[
\|g-f\|_2^2\le I/[4(m+1)].
\]
Writing \(a=\|f\|_2^2=\langle g,f\rangle\), the low-degree moment defect controls \(\int(\nu-1)f^2\), while Gaussian hypercontractivity bounds \(\|f\|_4^2\le3^m a\). Consequently
\[
\|gf-1\|_2^2\le\|g-f\|_2^2+3^m\Delta,\qquad
\|\nu\gamma-\gamma\|_{TV}
\le\|g-f\|_2+\tfrac12 3^{m/2}\sqrt\Delta .
\]
The finite Fisher cancellation and the inherited Binder-sensitive fixed-degree tensor estimates yield FA's uniform bounded-strength TV conclusion by taking \(R\) first and polynomial degree second. Finite-coordinate TV bounds extend to the full countable law using density of cylinder tests in \(L^1((p+Q)/2)\). No full-record \(\chi^2\) or small relative entropy at large strength is being inferred.

Thus FA22 applies at the required bound \(4LM<\infty\). Data processing through the common degradation gives the joint profile/noisy-target TV error \(\tau_R\to0\). Its reference covariance is exactly the actual \(C,\theta B^{lat},I+\theta^2K_R\). Its latent conditional Gaussian therefore has mean \(m(Y)\) and covariance \(H^{lat}\) from RP22.

At fixed frequency \(t\), multiply the noisy-target characteristic function by \(\exp(|t|^2/(2\theta^2))\). Comparing the complex-weighted \(Y\)-marginal measures controls the conditional characteristic functions in \(L^1(p)\). Replacing the reference marginal by the actual marginal costs the extra marginal-TV term. Both conditional characteristic functions have modulus at most one, so squaring costs a factor at most two. This gives exactly RP28's \(4(\exp(|t|^2/(2\theta^2))+1)\tau_R\).

For the entire BL class, a cutoff and finite Fejér approximation on a fixed box give one finite frequency set, globally bounded approximants and uniform coefficient bounds. The actual target tail costs \(B_0/K^2\). The reference latent has the same second moment under its own marginal; evaluating its conditional tail under the actual marginal adds at most \(\tau_R\). Taking the scale limit before increasing the box or frequencies gives RP29, including the expectation of the random BL supremum. This posterior step alone is uniform over arbitrary arrays \(0\le r_i\le L\); spatial regularity enters separately through RP21.

For each \(F\), convolution with the same full \(N(0,H^{lat})\) is bounded by one and one-Lipschitz in its mean. Evaluating that function at the noisy finite linear predictor gives an admissible trial. The full-to-finite projection error is bounded by twice the posterior BL error plus twice the mean-prediction error. After adjoining the independent noise to the full sigma-field, orthogonal projection gives RP30. Keeping the full \(H^{lat}\), rather than substituting an unjustified finite-record covariance, is essential and is done correctly.

## 7. RP31–RP35: actual erasures and uniform finite noisy energies

The diagonal-inclusive square sum gives
\[
\beta_*:=\sup_i\sum_j\pi_jG(i,j)^2
\le C\alpha L\min\{R/\lambda,\lambda(1+\log R)/W\}
\le C\alpha Lb_R.
\]
The last inequality uses the geometric mean of the two bounds and \(W\asymp R^3\). Since \(G(i,i)=1\), it also bounds \(\pi_*\). The weighted covariance operator norm is at most \(\alpha L\).

LG's finite mechanism allows arbitrary previous local Gaussian fields and signed pins. The normalized half jump for \(F(A_R)\) is bounded by \(A_i^b=\sum_xb_xG(x,i)\). This follows by ordered coupling of the spins before taking absolute source coefficients. Conditional binary revelation has the exact affine-regression form and never divides a covariance by an uncontrolled conditional variance. The one-channel Gaussian and erasure budgets can consequently be telescoped over original independent channels. For fixed \(M\), \(s_*\le ML/\lambda\le1\) eventually; this is the small individual-probability condition needed by LG, even if \(\alpha L\) is large. Together with \(\sum_i\pi_i(A_i^b)^2\le\alpha LB_0\), it proves RP32. A small macroscopic operator norm is not being smuggled into this step.

Revealing from the empty record gives directly, without Binder vanishing,
\[
0\le\mathcal P_{Y^\bullet}(F)-(EF(A_R))^2
\le\sum_i s_i(A_i^b)^2\le\alpha LB_0.
\]
This is RP33 and deals with arbitrarily small \(\alpha\). The full-to-finite losses are bounded by the same quantity because every finite record is a coarsening.

For a fixed test list, the Gaussian signal/noise decomposition is exact. For erasures, conditional on all spins,
\[
\operatorname{Var}((1+s_i)B_i-s_i)=s_i.
\]
Multiplying by the coefficient in RP34 makes the summed noise covariance exactly \(\Gamma_{R,J}\), with no asymptotic replacement of \(\pi_i\). On \([a,M]\), every fixed linear combination has maximal summand bounded by
\[
C_{J,h}\sqrt{\lambda/(aW)}\max\{1,ML/\lambda\}\longrightarrow0 .
\]
Its total conditional variance is uniformly bounded and deterministic. Taylor expansion of the characteristic function has error at most a constant times the maximal jump times total variance; the logarithmic product remainder is bounded by maximal single variance times total variance. Hence conditional characteristic functions converge uniformly in the spins to those of \(N(0,\Gamma_J)\). This proves stable convergence independent of any jointly converging spin-signal vector.

Along any sequence of strengths in \([a,M]\), extract \(\alpha_R\to\alpha_*\) and a weak limit of the target and finite spin signals using their bounded second moments. Both Gaussian and erasure finite joint laws then converge to \((A,\sqrt{\alpha_*}S+N_J)\). At fixed \(\epsilon>0\), CP12 applies: the Gaussian-convolved observation density and bounded-target numerator converge locally uniformly, the limiting density has a positive minimum on each compact set, and the integrand is bounded by a constant times the observation density. Tightness handles the tails.

To make the statement uniform in \(F\), use a finite BL net on \(\{|A|\le K\}\). Its squared target error is bounded by \(e^2+4B_0/K^2\), and each posterior energy changes by at most twice that target \(L^2\) error's square root. First use the finite net at the scale limit, then enlarge \(K\) and decrease \(e\). A contradicting strength sequence would admit the extraction just proved, so uniformity in \(\alpha\in[a,M]\) follows. This establishes RP35.

Adding and subtracting the full and finite Gaussian energies combines RP32, RP30 and RP35. At fixed \(J,\epsilon\), take \(R\); then remove \(\epsilon\); then let \(J\) increase. Finally let \(a\downarrow0\), using RP33 and the fact that the test family was chosen independently of \(a\). This proves RP8 exactly as stated. There is no uniform deconvolution at \(\alpha=0\) and no cubic-strength normalization.

## 8. RP36–RP39: the original dependent retained mask

For threshold \(q=1/2\), the original row mean is at most \(\alpha L\le1/4\); its variance is at most \(C\alpha Lb_R\). The margin \(\gamma=q-\sup_i m_i\) is therefore at least \(1/4\). It is distinct from the Binder defect.

Each row omits its own flag. Thus \(B_i\) is independent of \(Q_i\) and
\[
P(i\in D)=\pi_iP(Q_i>q)
\le\pi_i v_i/(q-m_i)^2.
\]
For a fixed mask, reveal deleted spins after retained spins and sum orthogonal binary martingale increments with slopes bounded by \(A_i^b\). The original geometry is independent of all spins, so
\[
E[F(A_R)\mid B,\sigma_T]
=E[F(A_R)\mid T,\sigma_T].
\]
Averaging the preceding deletion probabilities and using the rank-one budget proves RP37 with the exact nested-energy identity. This does not pretend the retained flags are independent.

CR also controls the actual retained marginal: normalized DSS bounds its influence entries by the original \(G_{ij}\), and the symmetric retained row bound gives both rows and columns at most \(1/2\). Spin flip and telescoping between opposite patterns then give conditional spin probabilities in \([1/4,3/4]\). The probability interval continues to hold after further pins within \(T\). Hidden external pins need not preserve it, and the RP text retains this repaired scope.

Subtracting the full and retained coordinates gives the exact deleted linear sum with deterministic coefficients \(a_i\). Rational calibration gives
\[
\sum_i\pi_i a_i(h)^2
=\sum_i\mu_R(i)r_i(1+s_i)h(i/R)^2,
\]
which is at most \(CL\|h\|_\infty^2\) in this strength range. No new inclusion probability for the retained set appears.

For completeness I independently rederived the finite CR16 input used here. At fixed mask, symmetry and \(2|a_ia_j|\le a_i^2+a_j^2\) give
\[
E_\sigma\Big(\sum_{i\in D}a_i\sigma_i\Big)^2
\le\sum_i a_i^2B_i\mathbf1_{\{Q_i>q\}}(1+Q_i).
\]
Writing \(m_i=EQ_i\), \(v_i=\operatorname{Var}Q_i\), Chebyshev and
\(x\mathbf1_{\{x>d\}}\le x^2/d\) give
\[
E[(1+Q_i)\mathbf1_{\{Q_i>q\}}]
\le v_i\left[\frac{1+m_i}{(q-m_i)^2}
+\frac1{q-m_i}\right]
=\frac{(1+q)v_i}{(q-m_i)^2}.
\]
Independence of its own flag then gives RP39, namely \(C\alpha L^2b_R\|h\|_\infty^2\) for a fixed coordinate and \(C_{J,h,L}\alpha b_R\) for the finite vector. This avoids any maximum-row moment or growing-window union bound.

## 9. RP40–RP44: fixed noise supplies the missing coordinate-to-energy step

For two coupled finite coordinate vectors \(Z,Z'\), condition on their joint value and the common target. The total variation of their \(\epsilon\)-Gaussian translates is bounded by \(C|Z-Z'|/\epsilon\): differentiate the Gaussian along the segment and integrate its directional absolute derivative. That derivative has \(L^1\) norm \(\epsilon^{-1}E|N(0,1)|\), independent of the coordinate dimension. Averaging gives RP40 for the joint target/observation laws.

For \(|F|\le1\), completing the square gives the exact variational formula
\[
E|E[F(A)\mid Z]|^2
=\sup_{|g|\le1}E[2F(A)g(Z)-g(Z)^2].
\]
The supremum is over measurable \(g\), and the conditional mean attains it. The integrand has absolute value at most three, so a TV perturbation \(t\) changes the energy by at most \(6t\). This is uniform over bounded measurable \(F\), not just individual continuous tests.

Combining these two facts with the actual RP39 coupling and Cauchy–Schwarz gives RP42, uniformly for all \(0<\alpha\le\alpha_0\), with error \(C_{J,h,L}\epsilon^{-1}\sqrt{\alpha_0b_R}\). It vanishes because \(J,\epsilon\) are fixed while \(R\) tends to infinity. No Binder condition or lower strength bound is needed for this finite-coordinate comparison.

The decomposition in RP43 has exactly the right two terms: the complete-to-finite original erasure loss from RP8 and the full-finite-to-retained-finite energy difference from RP42. RP12 supplies nonnegativity of their sum. This proves RP11 in the stipulated limit order. RP37 separately controls full-to-retained loss; it was not misused to prove retained-to-finite sufficiency.

Dropping the noise only increases a fixed finite record's energy, so the noiseless consequence RP44 follows. That consequence alone is not a noiseless TV statement. The fixed-\(\epsilon\) result is the one used for weak-limit continuity; the proof does not use a moving-noise TV estimate or infer convergence of arbitrary growing-complexity records.

## 10. Ordered outer limits, nonnested windows and CP measurability

The finite inequalities are first proved with finite target and observation supports in finite free outer boxes. Their mask rule uses the fixed infinite covariance as a deterministic majorant throughout. Entrywise finite/infinite covariance comparison is used at absolute coefficient vectors to bound positive source variances and operator norms; it is not replaced by a false Loewner monotonicity statement.

At fixed finite supports, free-box limits give convergence of all spin atoms; finite energy keeps limiting conditioning atoms positive. Fixed finite Gaussian mixtures have positive local densities and uniform Gaussian tails, so their posterior energies also pass. The normalization and mask calibration remain the prescribed infinite-state ones. Translation invariance is used after this outer limit, not attributed to finite free boxes.

At fixed \(R\), target source tails are deterministically summable. Removing them uniformly in the spin configuration is legitimate for every bounded Lipschitz target; conditional expectation is an \(L^2\) contraction. Only then are observation windows enlarged. Full Gaussian and full erasure observations form increasing sigma-fields and have the ordinary martingale projection limit.

The retained windows need not be nested, so that martingale argument cannot simply be copied. The manuscript supplies the correct different argument. Construct one full original Bernoulli family. Its selected set \(B\) is almost surely finite at this fixed \(R,\alpha\), so \(B\cap I_n=B\) eventually, outcome by outcome. The window row rule then agrees with the full rule, hence \(T_n=T\) eventually. Since the geometry is spin independent, each retained posterior is the same deterministic spin-conditional function for its realized finite set \(t\). There are countably many such finite sets, so versions can be chosen simultaneously; once \(T_n=T\), these posterior values are exactly equal. Bounded convergence passes their energies. Fixed compact test records have a deterministic bound at fixed \(R,\alpha\), so their eventual equality passes their second moments. This proves the infinite-mask use of RP37–RP39 without monotonicity of the retained sigma-fields or a uniform exhaustion rate in \(R\).

For a fixed positive strength or a convergent strength sequence in a positive compact interval, bounded second moments permit joint subsequence extraction of the target and countably many spin signals. The conditional characteristic-function calculation identifies every finite coordinate law with the appropriate consistent Gaussian noise, independent of the entire limiting spin-signal vector. A countable product extraction and its finite-dimensional consistency give a genuine countable limiting record. RP39 identifies its retained finite coordinates with those same limits. Arbitrary \(\alpha_R\to0\) is handled only by the separate posterior-energy bound, not by a claimed stable Gaussian-noise limit.

I checked the complete peer CP text, including CP12–CP14 and CP17. For a fixed finite \(J\), RP's coordinate is a function of the actual retained record, and after adding independent noise it is a function of the enlarged record with unchanged full posterior. Therefore the energy difference equals the squared projection residual CP13. CP12 gives the finite-noise limiting energy. As \(\epsilon\downarrow0\), the Markov contraction upper bound and weak-limit lower semicontinuity identify it with the noiseless finite limiting-record energy. Increasing \(J\) then gives the countable-record posterior by \(L^2\) martingale convergence.

Together with RP11, these facts identify the full retained posterior energy with the posterior energy given the chosen countable limiting record for each fixed BL target. They also supply CP's approximation by fixed bounded continuous decoder functions. All needed measurability and noise enlargement are present. This conclusion concerns that selected profile experiment and its selected joint subsequential limit; it does not produce a unique continuum field or a separating-boundary Markov theorem.

## 11. RP45 and the exact remaining research boundary

For the intended original plane experiment with fixed smooth compact nonnegative profile \(\rho\), expressing its precision in bulk Gaussian units requires the displayed factor
\[
r_R(0,z/R)=
\frac{\lambda_R^{bulk}}{\lambda_R^{plane}}\,
\frac{\rho(z/R)}{\exp(-|z|^2/(2R^2))}.
\]
The actual plane infrared Schur bound gives \(\lambda_R^{plane}\le C_\rho R\), while the original SQ bulk bound gives \(\lambda_R^{bulk}\ge cR^{3/2}\). A fixed positive profile patch contains lattice points at large \(R\), where the remaining ratio is bounded below by a positive constant. Hence the necessary profile height is at least \(c_\rho\sqrt R\). Its support is also a microscopic plane rather than the fixed positive-volume profile set. RP45 is therefore an actual quantitative failure of RP's hypotheses for that plane calibration, not a counterexample to a possible plane theorem.

A fixed strip of positive macroscopic width is covered with its own fixed constants. Nothing here permits the width to be \(1/R\), profile heights to grow, or strength bounds to diverge during the scale limit. Likewise a geometrically separating strip's sparse retained spins do not inherit the finite Ising domain Markov property of the complete separating spins. The complete-boundary-to-original-sparse term in CP10 remains separate from the two terms controlled here.

No sequence with \(\delta_R\to0\) has been constructed. RP proves a conditional information-interface theorem and does not settle whether the critical fourth amplitude stays positive. It does not give fixed-power normalization, all-mesh uniqueness in \(\mathcal S'\), all Schwartz mixed-moment convergence, or full Möbius covariance.

## 12. Complete coverage and disposition

| Author steps | Independently checked content | Disposition |
| --- | --- | --- |
| RP1–RP5 | Original Gaussian normalization, same-SQ inputs, profile class, positive weighted measure and signed target envelope | Pass with stated inherited critical inputs |
| RP6–RP12 | Exact channel calibration, full record identities, two strength ranges and genuine noisy coarsenings | Pass |
| RP13–RP15 | Weak-\(L^2\) distribution estimate, layer cake and arbitrary-plane lattice slivers | Pass |
| RP16–RP21 | Weighted positive operator, translated-source Hölder bound, finite spectral polynomial and fixed smooth family | Pass |
| RP22–RP26 | Actual common regression, full Schur residual, weighted Gram dependence deletion and fixed finite noise | Pass |
| RP27–RP30 | Zero-profile-safe two-output degradation, common countable versions, full bounded-strength TV input, BL posterior and trial | Pass |
| RP31–RP35 | Diagonal-inclusive original channel budgets, small-strength endpoint, stable erasure noise and uniform finite noised energies | Pass |
| RP36–RP39 | Original row margin, target deletion, within-retained pin scope and exact deleted-coordinate second moment | Pass |
| RP40–RP44 | Joint Gaussian-smoothed TV, bounded-target variational energy, exact composition and noiseless consequence | Pass |
| RP45 | Quantitative distinction from the original microscopic plane calibration | Pass |
| Unnumbered outer/limit sections | Finite box then source then observation limits; eventual original-mask agreement; compatible coordinates and CP12–CP14 | Pass |

No author, source, repository or peer file was edited. Only this new review directory was written. Analytic reconstruction is the verification method; no finite numerical test is substituted for an infinite-state or uniform-limit argument. The adjacent freeze records exact final bytes, LF counts, SHA256 and Git blob identities of this review, its complete source manifest and remote binding record. Publication remains the coordinator's action.
