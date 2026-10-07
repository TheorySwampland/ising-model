# Independent review of the centered endpoint compression

Research date: 2026-10-07 UTC. Reviewer: current_batch17, independently of the root derivation and the flow branch's preliminary reconstruction. Repository checkpoint: 24ec79bc14b0d014a86616548f0d9550ccb45df8. All repository files and the reviewed root draft were read only. This review does not claim a solution of the fixed-power, full-sequence critical Ising target.

## 1. Reviewed text and verdict

The complete initial draft of batch17-root-centered-endpoint-contraction.md was read, all 242 lines, including AC1–AC21. Its inspected identity was:

* Bytes: 13830.
* SHA256: 57338e0cbcb7281e9e279b87da25079aeb935adcc06295f7648f59f71f127341.
* Git blob: cee0f418864ffa184e45ad1f0eed206a9ae0b52c.

The mathematical claims pass independent reconstruction. In particular, the constant \(1/2\), the completed \(L^2\) domain, fixed-Gaussian-scale strictness, exact Gaussian centering, fourth-defect derivative coefficient, and finite periodic calibration are correct. The restriction to an orthogonal compression is essential and is retained.

The initial review requested two small additions: explaining why a deleted zero-correlation pair channel contributes zero to the unrestricted cumulant sum, and recording the positive block on \(\mathbb R1\oplus\mathcal H_f\). Root added both and renamed its projected forcing from \(b_N\) to \(g_N\). The complete revised text was then read again and passes; section 10 records its exact identity. No mathematical defect in either inspected version was identified.

## 2. Pair normalization, repeated marks and zero channels

With \(f\ge0\) and \(\langle M_f^2\rangle=1\), the ordered probability
\[
\pi(a,b)=f_af_bG_{ab}
\]
has exactly mass one. Its marginal \(\nu(a)=f_a(Gf)_a\) also has mass one. The diagonal \(a=b\) is present. It is not permissible to replace this marginal by a normalized copy of \(f\), \(f^2\), or a counting measure.

For the finite current kernel, the normalizer is \(2G_{ab}G_{cd}\), with the two currents having sources \(\{a\}\triangle\{b\}\) and \(\{c\}\triangle\{d\}\). There is no extra independent vacuum. Repeated occurrences are literal spin labels even when a parity source cancels. For example,
\[
D(a,a,c,d)=2G_{ac}G_{ad},\qquad
D(a,a,c,c)=2G_{ac}^2.
\]
The latter gives the two-vacuum connectivity probability \(G_{ac}^2\), rather than a forced contact between distinct diagonal pairs. When two source pairs share an endpoint, the same repeated-label formula gives contact probability one.

A finite ferromagnet can have \(G_{ab}=0\). With finite nonnegative couplings, this happens precisely when \(a,b\) lie in different connected components of the graph of strictly positive couplings. Indeed, one positive path gives a strictly positive two-point function by deleting the other edges and using GKS; disconnected positive-coupling components are independent and have zero spin means. If \(a,b\) are in different such components, every \(D(a,b,c,d)\) vanishes: its four occurrences can be partitioned into nonempty independent groups. Thus excluding the zero-\(G\) channel before division and then writing the unrestricted four-source sum in AC12 loses no term. The same statement holds if \(G_{cd}=0\).

For the critical homogeneous cubic state, \(G_{ab}>0\) follows already from a finite nearest-neighbor path and passage of the two-point function. No critical power asymptotic is needed.

The bounded spin-ratio definition of \(p\) suffices for the infinite operator. Its symmetry, \(0\le p\le1\), and \(\pi\)'s unit mass give
\[
\|P\|_{\rm HS}^2\le\iint p\,d\pi\,d\pi=\delta\le1.
\]
This directly establishes a bounded self-adjoint compact operator on the countable probability space. No convergence of an infinite current contact event is being used to construct this operator.

## 3. The completed endpoint domain

For a finite-support real \(r\), set \(Y=M_{fr}\) and
\[
A=\sum_a\nu(a)r(a)^2,\qquad
B=\langle Y^2\rangle,\qquad
C=\langle XY\rangle.
\]
A direct pair expansion yields
\[
A-B=\frac12\sum_{a,b}\pi(a,b)(r(a)-r(b))^2,\qquad
\|Jr\|_\pi^2=2(A+B),\qquad E_\pi Jr=2C.
\]
Covariance positivity gives \(B\ge0\); hence \(0\le B\le A\). In particular,
\[
2\|r\|_\nu^2\le\|Jr\|_\pi^2\le4\|r\|_\nu^2.
\]
This establishes injectivity on \(L^2(\nu)\) equivalence classes, closed range, and a bounded inverse on that range. The centered domain is closed because \(r\mapsto E_\nu r\) is continuous.

To check the infinite completion explicitly, take finite-support truncations \(r_k\to r\) in \(L^2(\nu)\). Applying \(B\le A\) to \(r_k-r_l\) shows
\[
\|M_{fr_k}-M_{fr_l}\|_{L^2({\rm spin})}^2
\le\|r_k-r_l\|_\nu^2.
\]
Their spin-\(L^2\) limit defines \(Y\) even if \(fr\notin\ell^1\). The finite identities then converge. The pair sum for \(B\) is also absolutely integrable by Cauchy–Schwarz under \(\pi\).

At this fixed source, \(f\in\ell^1\) makes \(X\) bounded by \(\|f\|_1\). Therefore
\[
\|X(Y_k-Y)\|_2\le\|f\|_1\|Y_k-Y\|_2\to0,
\]
and \(\langle X^2Y_k^2\rangle=\|XY_k\|_2^2\to\|XY\|_2^2\). Polarization handles two different probes. This is precisely enough to extend the cumulant identity. It requires neither a fourth moment of the unbounded limit \(Y\) nor a scale-uniform bound on \(\|f_N\|_1\).

For finite-spin statements on the infinite lattice, first use finite-source free exhaustion. Nonnegative source truncation then passes \(f\) in \(\ell^1\), and the \(r_k\) completion is taken last. Every step is controlled by a bounded-spin moment or the displayed \(L^2\) estimate. No derivative through an unbounded Gibbs field is required.

## 4. The imported positivity has the right signed scope

The primary input was checked at [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3). Theorem 1.1 permits arbitrary signed background fields and nonnegative symmetric increments; Corollary 1.3 is covariance domination by zero field. Its complete theorem proof, including the two-variable induction and Lemma 2.1, and both proofs of that corollary were freshly read. Lemma 2.1 uses one common scalar comparison for two nonnegative conditioning coefficients; it is not an arbitrary-field Loewner inequality.

For fixed finite marked \(a,b\) and a signed direction \(h\), finite partition analyticity makes \(t\mapsto\operatorname{Cov}_{th}(\sigma_a,\sigma_b)\) attain its maximum at zero. Its second derivative is \(-D(e_a,e_b,h,h)\). Contracting the fixed marks against \(f_af_b\ge0\) proves \(D(f,f,h,h)\ge0\). Repeated marks use repeated derivatives without a distinctness assumption.

The retrieved HTML's elementary base-case comparison contains a cos/cosh slip. The needed inequality follows directly from \(|g-h|\le g+h\) for \(g,h\ge0\) and monotonicity of cosh. The subsequent induction and rational-inequality proof are unaffected.

The own-unit matrix proof's section 1 was read separately. The AC manuscript properly treats this positivity as retained prior work. The new content under review is the centered upper bound and its consequences.

## 5. Exact half-contraction and sharpness

Cancellation of the two pair denominators gives four equal terms from the two endpoint sums:
\[
\langle Jr,PJs\rangle_\pi=2D(f,f,fr,fs).
\]
For the diagonal probe the ordinary zero-mean cumulant formula is
\[
D(f,f,fr,fr)=B+2C^2-\langle X^2Y^2\rangle.
\]
The centering is exactly \(C=E_\nu r=0\). Consequently
\[
\begin{aligned}
\frac12\|Jr\|_\pi^2-\langle Jr,PJr\rangle_\pi
&=(A+B)-2\bigl(B-\langle X^2Y^2\rangle\bigr)\\
&=(A-B)+2\langle X^2Y^2\rangle\ge0.
\end{aligned}
\]
Both terms are genuine nonnegative quantities in the original spin state. The lower quadratic bound follows from section 4. Since \(Q\) is orthogonal and \(Jr\in\mathcal H\), the quadratic form of \(QP|_{\mathcal H}\) is exactly that of \(P\) on \(\mathcal H\). Thus
\[
0\le T\le\frac12 I
\]
is valid without an invariance claim for the uncompressed operator.

The inverse bound follows from the norm-convergent geometric series. With the first \(m\) terms indexed \(j=0,\ldots,m-1\), its remaining norm is at most
\[
\sum_{j=m}^\infty2^{-j}\|g\|=2^{1-m}\|g\|.
\]
This agrees with AC17.

Two independent spins, \(f=(1,1)/\sqrt2\), \(r=(1,-1)\), have \(A=B=1\) and \(XY=0\). Their endpoint norm squared is four and the contact quadratic form is two. The ratio is \(1/2\), so the finite-ferromagnet constant is sharp. Independent spins are allowed by the stated nonnegative-coupling class.

## 6. Strictness at every fixed critical Gaussian source

For every fixed \(N\), the Gaussian weights are strictly positive at all sites, and the critical two-point function is strictly positive for every pair. Hence every \(\pi(a,b)>0\). If \(A-B=0\), the nonnegative countable sum in section 3 forces \(r(a)=r(b)\) for all pairs. A centered constant is zero.

A nonzero vector in \(\mathcal H\) therefore makes \(A-B>0\), so equality at \(1/2\) is impossible in the quadratic bound. The compressed operator remains compact because it is the composition of \(P\) with bounded restriction and projection. A nonzero compact positive self-adjoint operator attains its norm on an eigenvector. Thus its norm is strictly less than \(1/2\) at every fixed \(N\); the zero-operator case is immediate.

This argument supplies no quantitative gap independent of \(N\). It would be incorrect to replace the sequence of strict inequalities by a single stricter uniform constant without an additional estimate.

## 7. Gaussian score and the derivative coefficient

At \(\tau=\log N\), direct source differentiation gives
\[
\partial_\tau w_N(a)=q_N(a)w_N(a),\qquad q_N(a)=|a|^2/N^2.
\]
The actual variance obeys
\[
\partial_\tau V_N=2\sum_a q_N(a)w_N(a)(Gw_N)_a.
\]
Thus \(k_N=\tfrac12\partial_\tau\log V_N=E_{\nu_N}q_N\), and
\[
a_N=q_N-k_N,\qquad
\partial_\tau f_N=a_Nf_N,\qquad
\partial_\tau\pi_N=(J a_N)\pi_N.
\]
This verifies every factor in AC18–AC19. Gaussian absolute summability on compact positive-\(N\) intervals justifies the differentiations at every real scale.

For membership, \(\nu_N(a)\le f_N(a)\|f_N\|_1\), so every fixed radial polynomial is square-integrable. The asserted uniform score norm also follows from the retained broadening estimate:
\[
E_{\nu_N}q_N^j
=\frac{\langle M_{q_N^jw_N}M_{w_N}\rangle}{V_N}
\le C_j\sqrt{\frac{V_{\sqrt2N}}{V_N}}\le C_j'.
\]
The pointwise majorant is \(q_N^jw_N\le C_jw_{\sqrt2N}\); covariance Cauchy–Schwarz and entrywise nonnegativity justify the displayed comparison. The required fixed-factor variance comparison was verified in the targeted Gaussian source sections listed in section 9. The compact interval \(1\le N\le N_0\) is handled by continuity. Therefore
\[
\|s_N\|_\pi^2\le4\|a_N\|_{\nu_N}^2
=4\operatorname{Var}_{\nu_N}(q_N)
\]
is uniformly bounded.

The four-mark spin ratio \(p\) is independent of \(N\), so differentiating its two integrating probability measures gives
\[
\delta_N'
=\iint p(A,B)\bigl(s_N(A)+s_N(B)\bigr)\,d\pi_N(A)d\pi_N(B)
=2\langle s_N,P_N1\rangle_{\pi_N}.
\]
Projection leaves this pairing unchanged. An independent cumulant check gives \(\delta_N'=\tfrac12\cdot4D(a_Nf_N,f_N,f_N,f_N)\); the endpoint cancellation gives the same expression. The coefficient two is correct.

The announced addition follows from positivity on the full additive space, since \(1=J(1/2)\). On the orthogonal sum \(\mathbb R1\oplus\mathcal H\), the compressed block is
\[
\begin{pmatrix}\delta&g^*\\g&T\end{pmatrix}\succeq0,\qquad g=QP1.
\]
For every \(v\in\mathcal H\), scalar discriminant positivity gives
\[
|\langle v,g\rangle|^2\le\delta\langle v,Tv\rangle.
\]
This includes \(\delta=0\), when \(g=0\). Consequently
\[
\|g\|^2\le\delta/2,\qquad
|\delta_N'|^2\le4\delta_N\langle s_N,T_Ns_N\rangle
\le2\delta_N\|s_N\|^2.
\]
These additional checks are valid but are not an integrable drift estimate.

## 8. The finite calibration and the inference boundary

For two independent spins and \(f_\theta=(\cos\theta,\sin\theta)\), \(\pi_\theta\) is supported on the two diagonal pairs with masses \(c^2,s^2\). The kernel operator there is multiplication by \(c^2,s^2\). The centered additive line is generated by the pair values \(2(-s/c,c/s)\). Direct calculation gives
\[
\|Jr_\theta\|_\pi^2=4,\qquad
\langle Jr_\theta,P_\theta Jr_\theta\rangle=8c^2s^2,
\]
so the compressed eigenvalue is \(2c^2s^2\). Also
\[
\delta_\theta=c^4+s^4,\qquad
\frac{d\delta_\theta}{d\theta}=-\sin4\theta.
\]
At \(\theta=\pi/8\), these are a compressed norm \(1/4\) and derivative \(-1\), exactly as stated.

The path \(\theta(\tau)=\pi/8+\epsilon\sin\tau\), \(0<\epsilon<\pi/8\), stays in a compact subinterval of \((0,\pi/2)\). Its positive source and actual derivative scores remain smooth and bounded. The resulting fourth defect is a nonconstant periodic function. This demonstrates that a uniformly bounded centered compression, by itself, does not force convergence along an arbitrary source path.

The comparison uses a finite model and a different source path. It is correctly not asserted as a critical Gaussian counterexample. The unresolved task is identifying a controlled forcing or signed primitive for the actual Gaussian scale evolution.

The spectator-order distinction also passes review. The physical pair contact operator corresponds to the two-occurrence spectator sector. That sector has its original mass \(z^2/(2M_N(z))\), and the inverse-component observable there has the factor \(2/3\). Every higher even sector remains in the complete MGF equation. Neither these factors nor higher sectors can be absorbed into the contact operator without a new identity.

Variance-normalized pair probabilities are unchanged by scalar multiplication of an unnormalized profile. The operator conclusion cannot alone identify a fixed pure-power variance amplitude. No uniqueness of the full continuum field or Möbius covariance is inferred.

## 9. Exact reading scope

The source ledger records file fingerprints and the following scopes:

* Root AC draft: complete 242-line initial text and complete 267-line final revised text.
* Own fourth-cumulant-matrix-and-field-comparison.md: lines 1–65, containing section 1 and the beginning of section 2; complete cited Hessian argument, not a new full-file read.
* Own positive-tilt-radial-response.md: lines 1–150 and 189–239; complete sections 1–3, exact radial centering and the relevant section 5 moment argument.
* Own positive-tilt-source-multiplicity.md: lines 358–465; complete actual critical scale budget and Gaussian shell/Fourier comparison, including PT26–PT29a.
* Companion batch17-flow-native-dipole-translation.md: lines 118–237 and 327–394; complete repeated-label/contact normalization, first nonzero spectator sector, additive identity and its signed positivity interface. The entire native negative-direction manuscript was not rereviewed.
* Ding–Song–Sun v3: finite-model hypotheses, Theorem 1.1, Corollary 1.3, complete section 2 proof including Lemma 2.1, and both section 3 proofs of Corollary 1.3; retrieved parsed lines 48–84 and 115–286. No fresh proof audit of its unrelated high-temperature applications is claimed.

The broader targeted search for Gaussian score statements was a discovery search and returned truncated output; only the explicitly retrieved complete sections above support this review. No mathematical script or numerical approximation was used for this audit.

## 10. Final revised-file check

The complete revised AC manuscript, all 267 lines, was read after root announced the additions. Its final inspected identity is:

* Bytes: 15381.
* SHA256: fb0ebd6c5e0e203b9edfb0b34a38b75129bb2ab24df0530653a17d3b54abe165.
* Git blob: 61f3afa17da55f46c885f0ef7d8f4f7d5dcc5995.

The new zero-channel paragraph correctly uses independence of positive-coupling components. The forcing is consistently \(g_N=Q_{f_N}P_{f_N}1\). AC20a is the positive compression on the orthogonal sum \(\mathbb R1\oplus\mathcal H_{f_N}\), and AC20b follows with exactly the constants independently derived in section 7. The statement about the speed of \(\sqrt{\delta_N}\) is valid: wherever \(\delta_N>0\),
\[
\left|\partial_\tau\sqrt{\delta_N}\right|
\le\|s_N\|/\sqrt2.
\]
This is a pointwise speed bound, not finite variation over the whole infinite scale interval. The final scope text retains this distinction.

Final verdict: PASS for AC1–AC21, including new AC20a–AC20b, under the manuscript's exact finite-ferromagnet and infinite \(\ell^1\)-source hypotheses. All displayed domain, normalization, constant, compactness and inference checks are complete for this byte identity.
