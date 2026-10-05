# From captured FK variance to a reconstructed field law

Research date: 2026-10-06. Read live main: `9d916cffadb75cded6729d98f71c064f3c6ef470`. Original obligations investigated: O2 and O3. Only the existing pro unit is writable. This is a finite transport and approximation theorem, not a construction of the critical CFT or a new positive critical defect.

The preceding fragment bracket controls one fourth-moment functional. Here the same missing-variance budget controls the WHOLE reconstructed source field, all fixed mixed moments, and a local negative-Sobolev distance. Independent recoloring of certified fragments is sufficient; no complete cluster boundary has to be found. The source-biased inheritance construction is inherited from `source-martingale-deletion-coupling.md`, Sections 2--3, and is reconstructed rather than credited as new. The new application concerns fragments of the actual two-replica geometry, not a free deleted Ising model. Coefficientwise coloring comparisons provide stronger all-order moment errors than a bare Wasserstein estimate. An independent fourth-moment bracket needs no overlap colors once the fragment connectivity has been observed.

## 1. Geometry, missing variance, and the reconstructed law

Work first on a finite zero-field ferromagnetic Ising graph, with arbitrary finite nonnegative edge couplings. Retain hidden vertices and parallel edges. Let sigma,tau be independent original replicas and eta_i=sigma_i tau_i. Use the colored-FK representation from `fk-fragment-variance-brackets.md`: given eta, take independent free FK-Ising configurations at doubled couplings in its two color domains. Write Gcal for the complete eta/bond geometry. Conditional on Gcal, sigma is obtained by independent fair signs on the full bond components C; tau=eta sigma. These bond connectivities have probability G_ij, not G_ij squared.

Fix w_i>=0, not all zero, put M_w=sum_i w_i sigma_i and v=E M_w^2. For full components and certified fragments define

\[
 a_C=\sum_{i\in C}w_i,\quad b_D=\sum_{i\in D}w_i,\quad
 S=\sum_C a_C^2,\quad Q=\sum_D b_D^2,\quad R=S-Q.
 \tag{1}
\]

The fragments D are disjoint, each lies in a true full component, and some vertices may be uncovered. Their selection may depend on Gcal and independent algorithmic randomness, but NOT on the remaining fair sigma colors. In particular observed overlaps and colored open bonds are allowed. Merely equal overlap colors do not certify connectivity.

All expectations are in the ORIGINAL geometric marginal. The old coloring/Wick argument gives

\[
 ES=v,\quad 0\le R\le S,\quad
 \varepsilon:=ER/v=1-EQ/v\in[0,1],\quad
 E(S/v)^j\le(2j-1)!!\quad(j\ge1).
 \tag{2}
\]

Given only the fragment collection and its overlap colors, assign a NEW independent fair sign zeta_D to each fragment. Set sigmahat_i=zeta_D on D, sigmahat_i=0 on uncovered vertices, and tauhat_i=eta_i zeta_D on D (zero otherwise). This specifies a probability kernel from the observed fragments to an approximate pair field. It need not be an Ising measure, and the approximate replicas need not be independent. The sampled fragment geometry must not be replaced by that of a new finite free-boundary model.

## 2. One coupling controls every dominated probe

**Theorem 1.** There is one coupling of the original pair and the reconstructed pair, depending on w and the fragmentation but not on the probe, such that for every complex h with |h_i|<=w_i,

\[
 \boxed{E|M_h(\sigma)-M_h(\widehat\sigma)|^2\le\varepsilon v,
 \qquad E|M_h(\tau)-M_h(\widehat\tau)|^2\le\varepsilon v.}
 \tag{3}
\]

For h=w the first mean-square error equals epsilon v, and the original positive source has a martingale relation to the reconstructed source. This is not asserted to be an optimal Wasserstein coupling or a coordinatewise vector martingale.

Proof. Sample Gcal, the fragmentation and all new fragment signs. In each full C with a_C>0, independently choose a child fragment D with probability b_D/a_C, or the fresh option with probability a_0/a_C, where a_0 is the uncovered source mass of C. In a child case assign its zeta_D as the full-component sigma sign; in the fresh case use a new fair sign. If a_C=0 always use a fresh fair sign. Disjoint full components use disjoint child signs, so their assigned signs remain independent fair signs conditional on Gcal and the fragmentation. Thus the ORIGINAL pair marginal is exact. The fragment marginal is exactly the independent recoloring kernel just defined. Conditional on Gcal and every zeta_D,

\[
 E[M_w(\sigma)\mid Gcal,\mathcal D,(\zeta_D)]
       =\sum_D b_D\zeta_D=M_w(\widehat\sigma).
 \tag{4}
\]

This proves the equality in (3) by conditional orthogonality and (2).

For completeness, let p_D=b_D/a_C inside a_C>0 and p_D=0 for a_C=0. Set p_i=0 at uncovered vertices. The conditional error covariance for i,j in the SAME full C is

\[
 e_{ij}=1+1_{\{i,j\text{ in the same retained fragment}\}}-p_i-p_j;
 \tag{5}
\]

it is zero across distinct full components. The indicator is zero if either vertex is uncovered, even on the diagonal. Hence 0<=e_ij<=2, and sum_ij w_i e_ij w_j=R. Averaging gives an entrywise nonnegative error covariance bounded by 2G_ij. Taking absolute values proves (3) for all h simultaneously. Multiplication by eta_i eta_j does not change e_ij on a full component, because its eta is constant, proving the tau assertion. No assertion that G-Ghat is positive semidefinite is required. QED.

For the normalized positive sources themselves, comparison of their second moments gives the complementary bound

\[
 \boxed{(1-\sqrt{1-\varepsilon})^2
 <= W_2^2(\mathcal L(M_w/\sqrt v),\mathcal L(\widehat M_w/\sqrt v))
 <=\varepsilon.}
 \tag{3a}
\]

The lower bound follows from Cauchy--Schwarz in any coupling, since the two variances are 1 and 1-epsilon. Thus epsilon tending to zero is NECESSARY AND SUFFICIENT for scalar W2 convergence of this reconstruction. This does not assert the particular inheritance coupling is optimal.

For r fixed probes, the squared Euclidean Wasserstein distance of their normalized vectors is at most r epsilon (at most 2r epsilon for both replicas). For probes bounded by B_j w, replace r by sum B_j squared. Coupling all probes at once does not bound the expectation of the supremum over an arbitrary coefficient box.

A distribution-space version is immediate. Put the finitely many sites at arbitrary locations x_i of the unit d-torus and define

\[
 \Phi=v^{-1/2}\sum_iw_i\sigma_i\delta_{x_i},\qquad
 \widehat\Phi=v^{-1/2}\sum_iw_i\widehat\sigma_i\delta_{x_i}.
\]

For every s>d/2, applying (3) to each Fourier mode and summing nonnegative terms yields

\[
 \boxed{E\|\Phi-\widehat\Phi\|_{H^{-s}}^2
 \le\varepsilon\sum_{k\in\mathbb Z^d}(1+4\pi^2|k|^2)^{-s}.}
 \tag{6}
\]

This is a compactly localized weighted-field estimate. No global Schwartz-tail or pure-power normalization theorem is inferred.

## 3. All mixed moments: an almost-linear error in epsilon

The following argument compares marginal moments and does not depend on the chosen inheritance coupling. Let

\[
 A_j=(2j-1)!!,\qquad
 \Theta_k(e)=\inf_{p\in\mathbb Z,\ p\ge k}
       A_p^{(k-1)/(p-1)}e^{(p-k)/(p-1)}\quad(k\ge2),
 \qquad\Theta_k(0)=0.
 \tag{7}
\]

At e=1 the zero powers have their usual value one. Theta_2 is precisely the previous Psi modulus.

**Theorem 2.** For any 2k probes h_1,...,h_(2k) with |h_(j,i)|<=B_j w_i, choosing sigma OR tau separately in each factor, the difference between original and reconstructed mixed moments satisfies

\[
 \boxed{v^{-k}\left|E\prod_{j=1}^{2k}M_{h_j}(\sigma\text{ or }\tau)
       -E\prod_{j=1}^{2k}M_{h_j}(\widehat\sigma\text{ or }\widehat\tau)\right|
 \le\Big(\prod_jB_j\Big)kA_k\Theta_k(\varepsilon).}
 \tag{8}
\]

At k=1 the bound is exactly (product B_j) epsilon. Odd total-degree mixed moments vanish in both laws. For each fixed k,

\[
 \Theta_k(e)\le \mathrm e\,e\,[2(k+1)(1+\log(1/e))]^{k-1},
 \quad 0<e<=1.
 \tag{9}
\]

The constants do not depend on graph size or fragment count. No high-order cumulant sign beyond the positive-source upper-Wick moment bound is imported.

Proof of the conditional comparison. At fixed complete geometry, a product of sigma coordinates has expectation one exactly when every full component has even multiplicity, zero otherwise. The reconstructed product additionally requires all labels covered and even multiplicity in each fragment. Thus its indicator is at most the full indicator. Inserted tau coordinates only multiply both indicators by specified eta signs. Expanding arbitrary signed probes and taking absolute values therefore bounds every difference by the difference of the POSITIVE-envelope 2k moments. Repeated labels and all ordered tuples are included.

It remains to bound this latter difference. Write Rademacher MGFs as products of cosh(weight z), viewed as formal power series with nonnegative coefficients. Build the full components from the retained fragments by adding each missing vertex as a singleton, then merging only pieces in the same full component. Adding weight b changes the MGF by cosh(bz)-1, coefficientwise bounded by (b^2 z^2/2)cosh(bz). Merging weights a,b changes it by

\[
 \cosh((a+b)z)-\cosh(az)\cosh(bz)=\sinh(az)\sinh(bz)
 \preceq ab z^2\cosh((a+b)z).
\]

Here preceq means coefficientwise, not a probability order. Every intermediate remaining product is coefficientwise bounded by exp(S z^2/2), since its quadratic mass is at most the final S. Its change in quadratic mass is b^2 in the addition case and 2ab in the merge case. Their sum is exactly R. Taking coefficient z^(2k) and multiplying by (2k)! proves

\[
 0<=m_{2k}^{full}-m_{2k}^{frag}
       <=kA_k S^{k-1}R.                                \tag{10}
\]

This is an upper bound, not an identity except at k=1. For p>=k, R<=S and Holder give

\[
 E[S^{k-1}R]/v^k
 <=(ER/v)^{(p-k)/(p-1)}[E(S/v)^p]^{(k-1)/(p-1)}.
\]

At p=k use S^(k-1)R<=S^k directly. Equation (2) then proves (8). For (9), with L=log(1/e), choose p=1+ceil((k-1)max{1,L}). Then p>=k, L(k-1)/(p-1)<=1, p<=(k+1)(1+L), and A_p<=(2p)^(p-1). Substitution proves (9). QED.

Consequently epsilon_N->0 transfers ALL fixed mixed moments, not just weak convergence, from original to reconstructed normalized local fields and conversely. This does not prove either sequence has a limit, nor justify a number of probes or a moment order growing with N without further estimates.

## 4. A defect bracket using only uncolored fragment masses

Let T_D=sum_D b_D^4. Conditional independent recoloring gives

\[
 \widehat v=E\widehat M^2=EQ=(1-\varepsilon)v,\qquad
 E\widehat M^4=E[3Q^2-2T_D].
 \tag{11}
\]

The fragment weights and connectivities suffice here; their overlap colors need not be retained once the fragments are certified. Define the ORIGINAL-normalization upper functional

\[
 U_{rec}=\frac{3v^2-E[3Q^2-2T_D]}{2v^2}.
 \tag{12}
\]

By the k=2 conditional moment comparison,

\[
 \boxed{\max\{0,U_{rec}-3\Psi(\varepsilon)\}
          <=\delta<=\min\{1,U_{rec}\}.}                \tag{13}
\]

Indeed 0<=m4full-m4frag<=6SR. The factor 3 in (13) differs from the previous factor 4 because the upper functional is different. Neither upper functional is claimed pointwise superior. The new lower endpoint requires only the fragment fourth-coloring polynomial and the actual source v, not arbitrary posterior signs.

The reconstructed law need not be a ferromagnet. Two independent unit-weight spins have v=2 and delta=1/2. Independently of their geometry, retain BOTH singleton fragments with probability 1/2 and no fragments otherwise. Then epsilon=1/2, vhat=1, E Mhat^4=4, so its SELF-normalized defect is -1/2, whereas Urec=1 is a valid upper bound for the original delta. This guards against replacing v by vhat in (12), asserting an Ising sign for the reconstructed cumulant, or treating the recoloring as the free Ising law on a deleted graph.

If epsilon<=1/2, (8),(11) also imply for the self-normalized defect, without asserting its sign,

\[
 |\delta-\widehat\delta|<=3\Psi(\varepsilon)+9\varepsilon.
 \tag{14}
\]

Use m4hat<=m4full<=3v^2 and [(1-e)^(-2)-1]<=6e on [0,1/2]. This is a continuity estimate, not defect monotonicity.

## 5. Actual critical application and the failed shortcut

In the specified critical Z^3 free state, use the selected-free colored representation established in `overlap-buffer-saturation.md`. A finite source has finitely many nonzero-mass full components; the inheritance construction applies to them. Alternatively pass the finite pair/moment identities through a free-box limit at each fixed local fragment experiment. The all-moment budgets and estimates above are unchanged. No claim of uniqueness of every Gibbs state on a random doubled domain is needed.

For a deterministic finite buffer B, take the fragments of the actual colored bonds with both endpoints in B. Independently recolor those fragments, padding unobserved source sites by zero. One can sample this approximate field conditional ONLY on the finite observed fragment geometry; the proof's full-geometry coupling is an existence argument, not extra information required for the output kernel. It does not provide an efficient way to sample the original critical geometry.

For fixed source, the preceding result epsilon_B->0 along exhaustions gives reconstructed local-field convergence in (3),(6),(8). For a growing smooth source envelope w_N, epsilon_(B_N,w_N)->0 is still an ADDITIONAL estimate. Under that estimate, original and reconstructed local fields have exactly the same subsequential/full convergence questions and all fixed mixed-moment limits at the same normalization. Thus finite-geometry field laws can replace the original local fields once variance capture is proved. This supplies no pure-power exponent, full-limit uniqueness, positive limiting defect, or special conformal covariance on its own.

An attempted simpler variance-capture proof would expand the free induced-domain connectivity as a function of overlaps and apply GKS termwise. Its required coefficient positivity is false. On a four-cycle with tanh K=1/2, let f(eta) be the FREE doubled-domain correlation between opposite vertices 0,2 when their overlaps agree, and zero otherwise. Its Fourier coefficients at eta_1 eta_3 and eta_0 eta_1 eta_2 eta_3 are BOTH

\[
 -1024/22025<0.
 \tag{15}
\]

This is an exact coefficient obstruction, not a counterexample to a general comparison of captured connectivity with free finite-volume spin covariance. Such a comparison was neither proved nor disproved in this batch; exploratory nonviolations are not evidence for a theorem. In particular no bound for fixed-dilation buffers is claimed.

Decision: the new reconstruction closes the gap from geometric variance capture to the original FIELD LAW and mixed moments. The active unresolved task remains a native growing-source capture estimate together with an independent positive geometric deficit. More recoloring variants without one of those scale estimates are not the next target. The genuinely different challenger is native two-sourced-current meeting. All original O1--O5 remain open.

## 6. Evidence and sources

The checker uses exact integer colored-geometry weights and independent replica/Bernoulli construction, explicit enumeration of the inheritance coupling on selected partitions, and exact sign/parity sums for mixed moments including tau factors and repeated sites. All finite-order Holder tests clear rational powers. They do not replace the all-order or infinite-volume proofs. No floating signs, current cutoffs, critical-temperature fit, independent-agent review, formal certification, or literature-priority claim is made.

* Internal: `fk-fragment-variance-brackets.md`, Sections 1--4, for the captured-variance convention and critical fixed-source fragments; `source-martingale-deletion-coupling.md`, Sections 2--3, for the inherited source-biased sign inheritance mechanism; `overlap-buffer-saturation.md`, Section 5, for the selected-free critical geometry.
* D. van Engelenburg, L. Heeney and M. Lis, arXiv:2609.01362v1, Sections 3.2--3.4, https://arxiv.org/html/2609.01362v1: finite double-cluster representation and its established origin. Only the finite Ising specialization is used in Sections 1--4.
* M. Aizenman and H. Duminil-Copin, arXiv:1912.07973v4, finite upper-Wick moment comparison, https://arxiv.org/html/1912.07973v4: no four-dimensional limiting theorem is imported. The conditional coloring, coefficient comparisons and transport are proved above.
