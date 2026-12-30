# Independent review of the outgoing bond and source-conversion theorem

Date: 2026-10-07, research batch 8. Reviewer: reflection branch, not the author of [bond-source-limit.md](bond-source-limit.md).

The complete main proof, equations (B1)–(B29), passes independent reconstruction. There is no unresolved mathematical correction within its stated scope. This review also reconstructs the imported Dirichlet-to-point bridge, rather than treating a peer review as sufficient evidence.

Inspected main-proof identity before replacing its pending-review status: 22,871 bytes; SHA-256 00882401eb866be61d9e9c74fdf9fdc9fd632da1b673f3d78509aef0b0b3558e; Git blob 546d6e9bec7ec015f0f7372abe3761549688b59e. These identify the mathematical version reviewed, not a later status-only edit.

## 1. Exact source scope

The model is the specified infinite-volume, free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\). All kernels, conditional variances, and source normalizers in this review belong to that state.

The full actual HQ theorem and axial supplement have already been independently reconstructed in [hq-audit.md](hq-audit.md). The fixed source pin is ebb004c0d9f62e2e27cd89c79249941493201241, with HQ main blob b40f98171767a6d13992d307873b901de4184b8b and review blob 25723314cc9e57e100a8c8f8433086dcbe091f7b. In particular the contact coefficient is unique for the actual covariance, and the estimate covers arbitrary finite signed double sources.

For the present review, the following were fetched and completely read at the same commit:

- [dirichlet-fusion-transfer.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md), equations (DF1)–(DF29);
- [review-dirichlet-fusion-transfer.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-dirichlet-fusion-transfer.md).

That older peer main proof correctly retains HQ as conditional under its own historical source availability. The new independent HQ audit discharges this premise for the present use. It does not change the fact that its outgoing-source derivative bridge was left open there.

## 2. Reconstruction of the Dirichlet-to-point input

For the symmetric \(K_i\), every native reflection acts by a component permutation at the reflected anchor, with no component-dependent anchor correction. Thus reflection and translation preserve the coefficient Dirichlet energy. All active endpoints strictly on one side guarantee disjoint reflected anchor supports. HQ then gives

\[
0\le\|Q(h)\|_\theta^2\le C\mathcal E(h).
\]

The contact remainder is not assumed positive. Actual RP supplies positivity of this separated form.

For a separation \(R\), the three normals consisting of a signed maximizing coordinate and that coordinate plus each remaining signed coordinate are a unimodular integer basis. Each has projection at least \(R\). The enlarged boxes and one-site endpoint shifts retain a uniform positive gap. In each normal's own OS space, reflect the low source and shift the high source inward by a number of normal steps comparable to \(R\). This gives a true positive-transfer matrix element with both sides still strictly positive. The spectral factor
\(\sup_{0\le\lambda\le1}\lambda^n(1-\lambda)^q\le C_qR^{-q}\)
therefore yields a bilinear pure-difference bound with costs
\(\mathcal E(h)^{1/2}\mathcal E(g)^{1/2}\).

The cutoff/filter step is legitimate. Let
\(B_R=R^{-2}I+L\), with \(L\) the ordinary lattice Laplacian. Although \(B_R^{-1/2}u\) is nonlocal, the actual profile sent into HQ and RP is
\(\psi_jB_R^{-1/2}u\), which has finite support from its cutoff. The product rule gives

\[
\mathcal E(\psi_jB_R^{-1/2}u)^{1/2}
\le C_jR^{-j}\|u\|_2.
\]

The cutoff-gradient factor \(R^{-1}\) is exactly canceled by
\(\|B_R^{-1/2}\|\le R\). No assertion of positive-half support is made for the uncut filtered vector.

For the cutoff covariance \(K\), this proves ordinary operator estimates for
\(\widetilde K=B_R^{-1/2}KB_R^{-1/2}\):

\[
\|\nabla_v^q\widetilde K\|
+\|\widetilde K(\nabla_v^*)^q\|\le C_qR^{-q}.
\]

Pure \(2s\)-th differences give bounds on \(A_{R,s}\widetilde K\) and
\(\widetilde KA_{R,s}\). The ordinary three-lines argument for
\(A_{R,s}^z\widetilde K A_{R,s}^{1-z}\)
then gives a uniform bound with half a smoothing factor on each side. Only scalar Fourier filters on the same ordinary space commute; transfers from different OS spaces are never multiplied.

The Dirichlet point-test integral has numerator
\((R^{-2}+\lambda_L(p))|e^{ip\cdot w}-1|^{2m}\).
After the unimodular torus substitution and rescaling, its bound is

\[
CR^{-5-2m}
\int_{\mathbb R^3}
\frac{(1+|\xi|^2)|\xi|^{2m}}{1+c|\xi|^{2s}}\,d\xi.
\]

The required strict condition is \(2s>2m+5\). Thus \(s\ge3\) at order zero, and \(s=\max(m,n)+3\) is valid for the double-endpoint bound. Products of prescribed difference multipliers obey the same numerator bound, so this argument genuinely extends the stated repeated-direction estimates to fixed mixed lists.

At the second end of a \(Q\)-bond covariance, centered Lebowitz removes the internal pairing. Every remaining pair crosses the reflection plane, giving squared OS norm \(CR^{-2}\). Combining its norm \(CR^{-1}\) with the single Dirichlet point cost \(R^{-5/2-m}\) gives \(R^{-7/2-m}\). A nearest-neighbor bond at that end satisfies all three common separating geometries once \(R\) is large. No assertion about arbitrary unrelated two-spin endpoints is used.

This proves the precise inputs in (B5), with all fixed difference orders and the appropriate endpoint separation.

## 3. The new full-bond difference lemma

Lemma 1 does not use HQ. For each of the same three native normals, the reflected low bond and inward-shifted high bond both remain at normal distance \(cR\) from the plane. Their two endpoints cost only a fixed microscopic distance. A reflected bond can change orientation and anchor, but remains one actual nearest-neighbor bond; the proof works on the complete cylinder-function OS space and does not require the component to be reflection invariant.

Each centered bond has squared OS norm \(CR^{-2}\) by Lebowitz and the infrared bound. The product of its two norms is \(CR^{-2}\). Moving the low endpoint outward inserts a power of \(T_v-I\), giving

\[
|\nabla_{-v}^q\operatorname{Cov}(\bar B_i(a),\bar B_j(y))|
\le C_qR^{-2-q}.
\]

The bound is uniform in the low box. Fixed inward differences are outward differences at fixed translates, with the threshold increased after the difference list is fixed.

For the cutoff function \(f(a)\), its support has \(O(R^3)\) sites. The discrete product rule consequently gives

\[
\|f\|_2\le CR^{-1/2},\qquad
\|\nabla_{v_\ell}^s f\|_2\le C_sR^{-1/2-s},\qquad
\|A_{R,s}^{1/2}f\|_2\le C_sR^{-1/2}.
\]

The ordinary point-test integral now has no Dirichlet numerator, and is

\[
CR^{-3-2m}\int_{\mathbb R^3}
\frac{|\xi|^{2m}}{1+c|\xi|^{2s}}\,d\xi .
\]

Its condition is \(2s>3+2m\), so \(s=m+2\) works. Unimodularity excludes additional common zeros on the torus, and any fixed lattice direction is an integer combination of the basis directions. Therefore its difference multiplier is bounded by \(C|q|\) on the entire principal torus cube, not just near zero.

Pairing the point cost \(R^{-3/2-m}\) with \(R^{-1/2}\) gives \(R^{-2-m}\). All requested samples lie where the cutoff is one. Translation invariance transfers the other endpoint's differences to this same fixed list, proving the full mixed version (B6). This proof has the correct three-dimensional point-integral threshold and does not posit a joint native transfer.

## 4. Outgoing signs, decay, and integrated contact

With \(\nabla_{-e_i}B_i(x)=B_i(x-e_i)-B_i(x)\), the exact sign is

\[
\bar B_i=K_i-\tfrac12\nabla_{-e_i}\bar B_i,\qquad
D_i=Q_i-\tfrac12\sum_\ell\Pi_{i\ell}
\nabla_{-e_\ell}\bar B_\ell.
\]

This confirms (B12). The four covariance contributions have orders
\(r^{-5},r^{-9/2},r^{-9/2},r^{-4}\).
The last term uses one difference at each end of the full-bond kernel. The mixed terms use translation invariance to place their difference on the \(Q\) end of (B5). Adding any fixed mixed list preserves the additional inverse powers, proving (B13). No \(r^{-5}\) outgoing claim is made.

The \(Q\)-\(B\) kernel is absolutely summable because \(7/2>3\), so its total first-difference sum is zero. A full-bond double difference is summable by (B6), but its once-differentiated ancestor need not be summable. The proof correctly handles this by a finite cube: telescope one difference, leaving \(O(R^2)\) boundary sites and a first-difference kernel \(O(R^{-3})\). The boundary flux is \(O(R^{-1})\), hence tends to zero. This proves equality of the two integrated covariance matrices in (B14).

The \(Q\)-\(Q\) covariance is summable by its \(r^{-5}\) bound, so its Fourier transform is continuous. It equals the actual multiplier almost everywhere. HQ identifies its zero-frequency value uniquely as \(\kappa\Pi\). No value is arbitrarily assigned to an exceptional fiber.

## 5. Covariance rates: why ordinary Cauchy–Schwarz is insufficient

HQ gives the symmetric covariance error \(O(N^{-2})\) after normalization. For compact smooth profiles, the cell-centered quadrature error in the contact sum has this order as well.

The exact physical-edge remainder coefficients in (B18) have sizes \(N^{-1}\) and \(N^{-2}\), respectively, and occupy \(O(N^3)\) edges. Their \(\ell^2\) norms are \(O(N^{1/2})\) and \(O(N^{-1/2})\). The full-bond absolute covariance row sum restricted to their fixed physical box is \(O(N)\), giving ordinary variances \(O(N^2)\) and \(O(1)\).

The stronger mixed estimate uses the summable \(Q\)-\(B\) kernel:

\[
|\operatorname{Cov}(Q(a),\bar B(b))|
\le C\|a\|_2\|b\|_2.
\]

With \(\|g_N\|_2=O(N^{3/2})\), it gives unnormalized cross errors \(O(N^2)\) for outgoing and \(O(N)\) for midpoint sources. Ordinary Cauchy–Schwarz with the entire symmetric field would indeed lose a half power. The two-remainder covariances are bounded by their variances. Division by \(N^3\) proves all three rates in (B16):

\[
\mathrm{sym}:O(N^{-2}),\qquad
\mathrm{mid}:O(N^{-2}),\qquad
\mathrm{out}:O(N^{-1}).
\]

The midpoint components are evaluated at their respective edge centers; the proof does not assume their sum at one outgoing anchor vanishes. All observables are centered. The finite bipartite variance bound independently gives the same positive \(\kappa\) as HQ.

The theorem is stated for large integer \(N\), which is correct. The displayed estimates and quadrature also work for every sufficiently large real \(N\); no step uses integrality of the source scale. This is an optional strengthening, not a missing hypothesis in the stated result.

## 6. Exact compensated outgoing sources

For \(Hq=((\partial_1-\partial_2)q,(\partial_2-\partial_0)q,
(\partial_0-\partial_1)q)\), both \(\sum_iH_iq=0\) and
\(\sum_i\partial_iH_iq=0\) follow by commutativity.
The manuscript correctly labels these as vector-source conditions, not tensor transversality.

The finite-shift construction uses \(A_i=(I+T_i)/2\),
\(q_N(x)=q((x-s/2)/N)\), and cyclic differences \(h_{i,N}=N(T_j-T_k)q_N\). Since all shifts commute,

\[
\sum_i h_{i,N}=0,\qquad
\sum_i A_i h_{i,N}=0.
\]

Collecting the coefficient of a physical outgoing edge in
\(\sum h_iK_i\) gives exactly \(A_i h_i\). Thus (B26) is an exact local coefficient identity, with no inverse filter or changed probability measure.

For cyclic \(i,j,k\), the two samples in \(h_{i,N}\) are at
\(x-e_i/2\pm(e_j-e_k)/2\). Their centered difference yields

\[
h_{i,N}(x)=H_iq((x-e_i/2)/N)+O(N^{-2}).
\]

Averaging its two opposite \(e_i/2\) shifts then yields
\(f_{i,N}(x)=H_iq(x/N)+O(N^{-2})\).
This verifies the intentional common half-diagonal translation. Without it a first-order profile shift would remain. The derivative estimates and \(\mathcal E(h_N)=O(N)\) follow from the same uniform Taylor bounds and fixed support envelope.

HQ and shifted quadrature give the compensated sources' \(O(N^{-2})\) normalized covariance error and \(O(N)\) squared OS norm. For the uncorrected outgoing profile \(Hq(x/N)\), the coefficient error has norm \(O(N^{-1/2})\) and ordinary variance \(O(1)\). The summable mixed kernel gives its cross covariance with \(Q(h_N)\) as \(O(N)\). These are exactly sufficient to preserve both asserted bounds.

The family is nonzero for every nonzero compact bump: equality of all three directional derivatives would force constancy along the two-dimensional plane perpendicular to \((1,1,1)\), incompatible with compact support.

## 7. Empty simultaneous cancellation and final scope

For the three conditions in (B29), Fourier transformation gives rows
\(1\), \(ip_i\), and \(-p_i^2\). Their determinant is a nonzero constant times

\[
(p_0-p_1)(p_0-p_2)(p_1-p_2).
\]

It is invertible off three planes. For a compact smooth vector, continuity makes its Fourier transform zero everywhere; for \(L^2\) vectors the exceptional planes have zero measure. Thus the first-derivative-compensated family cannot at the same time be a nonzero trace-free Hessian-orthogonal family. This is a precise obstruction, not an assumed Ward identity.

The note proves actual covariance decay, summability, source conversion, and a nonzero family of outgoing profiles with an improved upper reflection budget. It supplies neither a nonzero OS vector nor a positive mixed response for that family. It gives no critical exponent, fixed-power amplitude, Gaussian bond law, non-Gaussian spin limit, or special-conformal identity. These limitations are stated correctly.

No numerical experiment is needed for this audit. Every coefficient identity was independently recomputed, while the critical decay bounds were reviewed analytically through their actual RP, spectral, cutoff, and Fourier steps.

## 8. Final supplement review and updated proof identity

After the complete review above, the author made three identified changes: Theorem 2 now states all sufficiently large real \(N\); (B23a) records the fixed actual low-energy spectral budgets; and the final paragraph removes an unexecuted optional-check placeholder. These additions have been independently read and pass. The original hash near the start of this review remains a stage record and does not identify this expanded version.

The real-\(N\) strengthening is valid: source sampling, fixed-support Taylor bounds, lattice summation estimates, and shifted quadrature do not require integral \(N\). The lattice sites and shifts remain integer; the real source scale does not change any coefficient identity.

For (B23a), the two seeds are precisely the local scalar fields \(K_1-K_2\) and \(B_1-B_2\), centered at time one. Their bonds are tangential, so both belong to the same actual positive-time cylinder algebra. The fixed measures are the joint positive spectral measures of the actual transfer \(T=e^{-E}\) and tangential translations. No measure is selected anew at each observation scale.

For one nonzero nonnegative compact smooth profile at positive time gap, its transform is

\[
F_N(E,p)=\sum_{t,z}h(t/N,z/N)e^{-(t-1)E}e^{ip\cdot z}.
\]

On \(E\le c_1/N\), the Laplace factors have a positive uniform lower bound because the time support is \(O(N)\). Choose \(c_1\) sufficiently small for the bounded tangential support; then the real parts of all phases are bounded below by a positive constant on \(|p|\le c_1/N\). The Riemann sum of \(h\) is at least \(cN^3\) for all sufficiently large real \(N\). Therefore \(|F_N|^2\ge c'N^6\) on that entire rectangle. Positivity of the spectral measure and the \(O(N)\), respectively \(O(N^2)\), squared OS bounds give

\[
\mu_{\rm sym}\{E\le c_1/N,\ |p|\le c_1/N\}\le CN^{-5},
\qquad
\mu_{\rm out}\{E\le c_1/N,\ |p|\le c_1/N\}\le CN^{-4}.
\]

Taking \(N=c_1/\epsilon\) handles all sufficiently small positive \(\epsilon\); the finite total seed mass handles the remaining interval up to one. The \(T=0\), or \(E=\infty\), part never enters these rectangles. This proves the stated two powers without a finite-lattice spectral-cone assumption. The sixth-power criterion for an all-scale bounded macroscopic squared norm remains separate and unproved.

The numerical-check placeholder was removed without losing a proof dependency: the complete arguments and exact coefficient identity are analytic. The updated review-status link is the only edit made to the main proof by this reviewer.

Exact identities for the two final stages are:

| Stage | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| Expanded mathematical proof, before the review-status edit | 24,220 | c7e7367979e1031c21baf9f8fa9d0727119196597357375dd31352c482d423cd | e3222da21e31afa27139e878e2128775b29194ed |
| Same proof, after replacing pending status by the passed-review link | 24,317 | 0a792c7fe54ed2f75b515f3917754717a01aae55e85dc3414cdc422e8c00b6fc | b8e7e4b9bc294fa1e0ec56ccbea4bb8d33601277 |

These hashes refer to the main proof, whose status link contains no hash of this review. Appending this record therefore does not change either recorded main-proof identity.
