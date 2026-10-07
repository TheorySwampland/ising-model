# Independent proof review: raw log-MGF convexity and the original Gaussian balance

Date: 2026-10-07. Reviewer: peer-unit audit branch, independent of the author. Final target: [lattice-deficit-dissipation.md](lattice-deficit-dissipation.md), complete Sections 1–8 including RD39–RD41, 20820 bytes, SHA-256 `94d27c565723c273fc88eea486ecb7509765f03f3d60a38d638967d6c0fc8bb5`, Git blob `787a49a5d5a88e361ecab75806f2f246ed63573f`.

The complete scratch derivation was independently read at SHA-256 `f35a5a62637fce75fc05f8e2af631fbe0cea7242046e91bec544fc99debebf3a`. A subsequent exact diff against the final unit manuscript found one change: its introductory provenance paragraph now identifies research batch 19, the published batch-18 parent, and the two review links. That changed paragraph was read. Every definition, proof, equation RD1–RD41, source-domain statement and limitation is byte-identical to the reviewed mathematical body. The present review is bound to the final unit-file identity above; it does not certify unseen future edits.

## Decision and scope

The raw-functional convexity, integer-source convolution contraction, exact translation Bregman dissipation, normalized heat equation, original Gaussian source residual, endpoint score domain, and Binder-relative error bound are correct under the specified actual source and positive-field Loewner hypotheses. No correction was requested.

The manuscript accurately states that the scalar Gaussian evolution, nonnegative continuous-center dissipation, competing normalization term, and fourth-order raw-source contraction already exist in this unit. Its new representation does not prove convergence of the normalized law or remove the opposite normalization term. The claimed relative-integrability improvement does not assert that the old absolute exponentially small error was insufficient: the text explicitly acknowledges that retained native Binder lower bounds already make that older error relatively integrable too.

## Source reading and independent reconstruction

The complete new manuscript was read. The independently checked finite-tilt endpoint manuscript was reread after its general-path \(L^2(\nu)\) domain repair. In the present review, `work/uniform-real-tilt-cumulant-control.md`, Sections 1–3 (UC1–UC15), was read with its proof of UC11 and exact Gaussian convolution comparison. `work/gaussian-law-flow-gradient-energy.md`, Sections 1–5, was read with the continuous-center Fourier suppression, variance correction, flow, and fourth-defect coefficient. Relevant whole sections of `work/deterministic-scale-interface.md` were read to check prior normalization and Cauchy-boundary claims.

The positive-field Loewner theorem was independently reconstructed during the accompanying finite-tilt review from the DSS signed-field Hessian and the two-pin Schur calculation. The current review adopts that same proved finite quadratic-form input and its fixed-source free-volume passage. The arbitrary signed-field entrywise comparison is not silently converted into Loewner order.

The manuscript supplies a complete one-paragraph proof of the sampled-Gaussian variance ratio RD25, so this review directly rederived it, rather than relying on a citation label in `vacuum-cycle-localization.md`. Its alias-complete positive Fourier transform satisfies \(\widehat w_{\beta N}\le\beta^3\widehat w_N\) term by term; squaring and integrating against the actual positive covariance spectral measure gives the stated bound. A fresh complete reading of every historical manuscript listed in Section 1 is not claimed here.

## RD1–RD11: convexity and the exact translation factor

At a fixed \(\ell^1\) source, the spin sum and every first and second source derivative are bounded. Differentiation therefore gives the exact Hessian \(G-C_h\), with the actual field-dependent mean removed. Its positivity for \(h\ge0\) proves convexity along the positive cone, and nonnegativity follows from the zero value and derivative at the origin. No assertion of global convexity at arbitrary signed fields is needed.

Integer stationarity preserves both the raw quadratic form and log MGF. Jensen yields the source-convolution inequality. For a countable mixture, moving omitted mass to translation zero produces finite probability mixtures which converge in \(\ell^1\); continuity supplies the passage. This averages deterministic source profiles in one original law and does not form an annealed mixture of field laws.

The critical factor in RD8 was checked explicitly. Translation invariance of the functional and its derivative gives

\[
\mathsf B(\tau_{-e}h,h)=\mathsf B(h,\tau_eh).
\]

Adding the two directed Bregman divergences yields the pairing of the gradient difference with \(\tau_eh-h\). Integrating that gradient difference gives one Hessian integral over \([0,1]\). The two individual \((1-t)\) remainders therefore combine into weight one, with no additional factor two. Summing the three coordinate pairs gives exactly \(D\mathcal F(h)[\Delta_dh]=-\mathscr D(h)\) for the rate-one-per-neighbor generator. Every interpolating field is nonnegative, while the tested finite difference may be signed; those are precisely the legitimate Loewner quantifiers.

The lattice generator is bounded on \(\ell^1\), so its positive convolution semigroup path permits the usual Banach-space chain rule. This proves RD11 in the infinite stationary law after the finite covariance comparison has passed to that law; finite free boxes themselves are never assumed translation invariant.

## RD12–RD22: normalization and the true Gaussian residual

For a stationary covariance, expanding \(\operatorname{Var}(M_{\tau_e g-g})\) and pairing opposite shifts gives

\[
\langle g,G\Delta_dg\rangle=-\sum_i\operatorname{Var}(M_{\delta_i g}).
\]

The positive diagonal and nonnegative correlations make \(v_s>0\) for every nonzero nonnegative heat source. Its derivative and the derivative of \(g_s/\sqrt{v_s}\) give the exact coefficient \(\lambda_s=-\tfrac12\partial_s\log v_s\). Inserting this into the raw chain rule creates the term \(\lambda_sD_s(z)\), with positive sign. The subtraction \(-\mathscr D\) remains nonnegative dissipation with opposite sign. Thus raw decrease does not imply normalized decrease.

For the actual sampled Gaussian, \(\partial_\tau f_N=N^2\Delta_cf_N+c_Nf_N\) is an exact source identity. The distinction between continuous and lattice Laplacians gives \(E_N=N^2(\Delta_c-\Delta_d)f_N\). Differentiating the original variance one gives

\[
0=-\lambda_N+c_N+\langle f_N,GE_N\rangle.
\]

Accordingly the plus sign in RD20 is correct, and the residual must be \(r_N=E_N-\langle f_N,GE_N\rangle f_N\). With this exact subtraction, \(r_N\) is orthogonal to the original Gaussian field and RD22 is an identity at every actual real scale. Replacing \(\lambda_N\) by \(c_N\) without the residual correction would change the normalized path; the manuscript does not do so.

## RD23–RD28: Gaussian envelopes and the Hilbert domain

The fourth-order Taylor remainder coefficient in RD24 is \(1/6\), since the two one-sided order-four integral remainders are added. At a constant fourth derivative this produces the usual central-difference error coefficient \(1/12\). The fourth Gaussian derivative carries exactly \(b_NN^{-4}H_4\), so multiplication by \(N^2\) gives an \(N^{-2}\) source envelope. A fixed width increase above one absorbs both a bounded spatial shift and the quartic polynomial, uniformly for \(N\ge1\).

The covariance envelope and RD25 then give \(\|M_{E_N}\|_2\le CN^{-2}\) and \(|\langle f_N,GE_N\rangle|\le CN^{-2}\), and the same narrow envelope controls the centered \(r_N\).

The endpoint domain needs more than \(r_N\in\ell^1\). The manuscript proves the stronger requirement correctly: choosing \(1<\alpha<\sqrt2\) gives

\[
\frac{w_{\alpha N}^2}{w_N}=w_{\beta N},\qquad
\beta^2=\frac{\alpha^2}{2-\alpha^2}.
\]

Thus the actual \(L^2(\nu_N)\) norm of \(r_N/f_N\) is bounded by \(CN^{-4}\sqrt{V_{\beta N}/V_N}\) after squaring. This proves RD27 with the original endpoint marginal. The example \(\alpha=5/4\) gives \(\beta=5/\sqrt7\), as stated. An envelope only at \(\sqrt2N\) would remove Gaussian decay from the squared-over-original source and is insufficient to make this argument; the strict narrower choice resolves that point.

## RD29–RD37: legitimate use of UC11 and all powers of the error

The finite-tilt form in RD29 is the original covariance loss averaged from zero to the real tilt. Its constant row and scalar mass are the actual magnetization response and \(q_N(z)=D_N(z)/z^2\). The retained scalar Lee–Yang formula gives \(q_N(z)\le z^2B_N/6\), with the fourth defect defined by the original variance-one source.

In the residual chain rule the zero-field term vanishes by \(\operatorname{Cov}_0(X_N,M_{r_N})=0\). Therefore

\[
\epsilon_N(z)=-zE_{zf_N}M_{r_N}
=z^2\langle r_N/f_N,A_{N,|z|}1\rangle_{\nu_N}.
\]

Spin flip makes this identity even in \(z\); no sign of the residual is presumed.

For UC11 the positive tilt source remains \(f_N\), and the signed tested source is \(N^2r_N\). The broadened envelope \(u_N=C_0b_Nw_{\sqrt2N}\) dominates both, with a fixed factor \(C_0\) which is retained to fourth power in the defect bound. The prior positive-cone Gaussian convolution comparison gives \(\mathfrak q(u_N)^4\le CB_N\). UC11 consequently bounds the covariance loss of \(M_{r_N}\) by \(CN^{-4}t^2B_N\), since the tested source was multiplied by \(N^2\). Averaging over \(0\le t\le z\) yields \(CN^{-4}z^2B_N\) for the residual endpoint quadratic form.

Positive-semidefinite Cauchy–Schwarz then multiplies this bound by \(z^2B_N/6\) for the constant direction and by the outside \(z^4\) from the residual response. The resulting squared bound is \(CN^{-4}|z|^8B_N^2\), giving exactly \(CN^{-2}|z|^4B_N\) after the square root. The endpoint-domain calculation above legitimizes this operator pairing. All constants are independent of scale and the real tilt; the scalar Lee–Yang and UC11 estimates used here hold on the whole real axis.

At each finite Gaussian scale, nonnegative four-point defect entries and the diagonal contribution give \(B_N\ge2\sum_uf_N(u)^4>0\). Dividing by \(|z|^4B_N\) therefore requires no limiting lower bound. Integration of \(N^{-2}=e^{-2\tau}\) yields \(C/(2N_0^2)\), which verifies RD37 and its tilt supremum.

## RD39–RD41: the added logarithmic deficit interface

The addition was separately reread after the author reported stable updated bytes. With \(x_j=a_jz^2\), the Gaussian factor cancels to give \(H=\sum_j[x_j-\log(1+x_j)]\) and \(D=2\sum_jx_j^2/(1+x_j)\). The pointwise lower comparison \(2H\le D\) follows from \(\log(1+x)\ge x/(1+x)\). For the upper comparison, the derivative of \(4[x-\log(1+x)]-2x^2/(1+x)\) equals \(2x^2/(1+x)^2\ge0\). Thus the full ratio lies in \([2,4]\), with no missing factor.

Integrating \(t/(1+t)\) and replacing its denominator by \(1+x\) gives \(x-\log(1+x)\ge x^2/[2(1+x)]\). The identity \(\sum a_j^2=B/12\) and \(a_j\le\sqrt{B/12}\) then give RD40 with the exact denominator 24. Because the actual variance-one source has \(B\le2\) and strictly positive finite-scale diagonal defect, dividing RD34 by RD40 yields \(|\eta_N(z)|\le C_ZN^{-2}\) uniformly on \(0<|z|\le Z\). This verifies the log-deficit derivative and its integrable error without assuming a positive limiting \(B\). The two principal terms remain uncontrolled in their difference, as the text explicitly states.

## Remaining mathematical boundary

The old continuous-center equation divided by its actual MGF has exactly the sign and normalization stated in RD38. Its earlier error is absolute and exponentially small; the new source residual is polynomially small with an explicit factor of the actual fourth defect. The manuscript does not turn this improvement into convergence.

In both representations the order-one normalization compensation and positive dissipation still have to cancel in a controlled manner over a remote logarithmic-scale interval. Their difference has no proved sign, absolute integrability, or tail-Cauchy estimate. The new error bound can remove only the explicit discretization residual from that question. Neither raw convolution contraction nor an invertible static endpoint response proves a fixed power amplitude, a positive limiting Binder defect, uniqueness for the full determining field family, or special conformal covariance.

All constants and calibration steps in this review were checked analytically. No finite numerical check is used as evidence for any macroscopic critical claim. Approval applies to the stated convexity/dissipation/source-interface theorem with its explicit open normalization balance.
