# Review of complete-plane susceptibility fluctuation

Review date: 2026-10-08. **PASS for the complete core (1)–(37).** The `tilted_slab_gluing` reviewer read the complete actual [source note](plane-susceptibility-fluctuation.md), including the normalized bulk-cancellation addition, and independently reconstructed all new constants, analytic estimates, conditional identities, and limit passages. No mathematical or editorial correction was needed. The accepted outward-reference covariance, score moment, canonical stability, lower variance, and outgoing mixed-law Rényi theorems were used as inputs; their old proofs were not rerun.

## Polynomial and complex estimate

The centered polynomial bound (12) has the correct constant. Taking the even part does not increase the real interval supremum. Writing it as \(R(x^2)\), the endpoint derivative estimate of degree \(n=\lfloor m/2\rfloor\) gives \(2n^2/r^2\) on \([0,r^2]\), and the further factor two from \(P''(0)=2R'(0)\) gives \(4n^2/r^2\le m^2/r^2\). The Chebyshev cardinal derivative signs make their absolute sum \(T_n'(1)=n^2\), so the same proof works for complex coefficients by the triangle inequality. Degree zero in the even variable is harmless.

For the Taylor cutoff, the remainder on radius \(\rho/2\) is at most \(M2^{-m}\le a\); the retained polynomial has interval norm at most \(2a\). Since \(m\ge2\), its second derivative is unchanged. Applying the polynomial bound at radius \(\rho/2\) gives exactly \(8am^2/\rho^2\), as in (13).

In the application, the real cross-half covariance is at most \(a_N=8b^2\log(2N)\). Centering both half scores at the real part of the complex parameter gives real variances at most \(A_*N\). The centered complex phase normalization is bounded below by \(15/16\): its quadratic error is at most \(\rho^2A_*/2=1/16\). Cauchy–Schwarz therefore gives the two factors in (16), whose total coefficient \(16/15+(16/15)^2\) is below three. Thus \(M_N=3A_*N\) is valid. The comparison \(a_N\le M_N\) follows from \(\log(2N)\le2N\) and \(3q^2>2\).

All these complex measures are finite-volume auxiliary measures. Nonvanishing on the closed disk provides the neighborhood needed by the Taylor argument; no complex infinite-volume state is invoked.

## Fourth cumulant and projected moment

The second derivative in a unit real row direction is the actual normalized fourth cumulant in (17). It defines a symmetric real quadratic form. Its unit quadratic bound \(R_N\) is an operator-norm bound, so polarization controls two independently normalized directions with the same constant. The two half-row indicator vectors have norm \(\sqrt N\), giving the factor \(N\), rather than \(N^2\), in (18). Multiplication by \((2\beta)^4\) gives exactly \(Q_N\).

The conditional mean \(g\) has squared \(L^2\) norm at most \(d_*z_N\). The imported raw score moment bound, multiplied by \(2\beta\sqrt N\), gives its squared \(L^{p_N}\) norm at most \(W_N\). The interpolation parameter obeys
\(1/4=\vartheta_N/2+(1-\vartheta_N)/p_N\), so \(\|g\|_4^2\le(d_*z_N)^{\vartheta_N}W_N^{1-\vartheta_N}=G_N\), with no missing square or source normalization.

The growth estimate in (23) also checks. One has \(W_N=O(Np_N^2)\), \(p_N-2\ge2z_N+2\), and \(\vartheta_N=1/2-1/(p_N-2)\). The residual factor \((W_N/(d_*z_N))^{1/(p_N-2)}\) is uniformly bounded. Hence \(G_N=O(\sqrt N(1+z_N)^{3/2})\); the same order holds for \(V_N\) because \(R_N=O((1+z_N)^3)\).

## Physical conditional identity

In a finite reflection-symmetric free box, fixing the whole central plane makes the two open half-box systems independent, and reflection identifies their conditional moments. With the half scores centered in the actual law, this gives \(c_N=\mu(g^2)\ge0\) and the bound in (20). The centered fourth-cumulant formula gives
\(\operatorname{Var}(h_2)=\operatorname{cum}(H_+,H_+,H_-,H_-)+2c_N^2\), proving (21) with the stated sign and coefficient.

The source decompositions are exact:
\(U_{\rm fin}=2(h_2-g^2)\) and \(\operatorname{Var}B_N=2v_H+K_N^0\).
The central-to-half covariance occurs four times in \(K_N^0\); its bound is \((2\pi^2/3)d_*\), matching \(K_N^{\rm bd}\). The remaining cross-half term is bounded by \(2d_*z_N\). Therefore (26) is a bound relative to the deterministic unconditional variance, not an assertion that the conditional variance has that mean.

The projected score is \(A_0+2g\), with \(|A_0|\le4\beta\). Minkowski in \(L^4\), followed by squaring, gives exactly \((4\beta+2\sqrt{G_N})^2\) in (27). This additional term is retained in \(T_N\).

## Canonical complete-plane passage

The finite-observation variance decomposition (28) is essential and correct. For \(D\) inside the finite plane,

\[
\operatorname{Var}(B_N\mid\sigma_D)
=\mu(U_{\rm fin}\mid\sigma_D)
+\operatorname{Var}(\ell_{\rm fin}\mid\sigma_D).
\]

The first term, after subtracting the same unconditional variance, contracts in \(L^2\). The second is bounded in \(L^2\) by \(\|\ell_{\rm fin}\|_4^2\). Thus (26)–(27) yield (29) with exactly the advertised \(T_N\), uniformly in the size of \(D\).

At fixed finite observation and source, local canonical convergence passes the finitely many atom probabilities and conditional moments; finite energy keeps their denominators positive. Only then are the finite observed sets increased to the whole plane. Bounded-source martingale convergence passes the conditional first and second moments and their squares in \(L^2\), identifying the actual conditional variance. This proves the first inequality in (3). Centering by its actual mean can only decrease the \(L^2\) norm, proving the second. The proof never passes a finite-box halfspace factorization directly to an infinite plane.

The same reasoning covers finite transverse strips. The factorization is used only in finite symmetric free boxes, and the constants remain independent of width and admissible reflected background.

## Mixed-law transport and normalized cancellation

Equation (30) uses the centered susceptibility in its matching law \(P_u\) and the actual density \(dQ/dP_u\). Cauchy–Schwarz therefore gives the stated \(T_N\sqrt{\chi^2(Q\Vert P_u)}\). For the physical midpoint mixed law \(Q_{u,t}\), the imported outgoing comparison is precisely \(D_2(Q_{u,t}\Vert P_u)\le L_N(t-u)^2\). Hence (32) has the correct orientation and retains the susceptibility computed at amplitude \(u\). The other outgoing direction covers the separate endpoint-\(t\) susceptibility. The bounded-window expansion gives (33), with its stated dependence on the window constant.

The raw conditional-innovation variance lower bound is \((c_*/2)\sum_i v_i^2\). Substituting \(v_i=2\beta\) on \(2N+1\) sites gives \(v_N^{\min}=2\beta^2c_*(2N+1)\), exactly (34). Dividing the first norm in (3) by the actual unconditional variance proves (35).

For (36), the function is centered against that deterministic variance, so the correct direct bound uses \(\|dQ/dP_u\|_2\), rather than the centered density norm. The resulting factor is \(e^{D_2/2}\le e^{L_Nd^2/2}\). Its width-dependent part is \((2N)^{4\beta^2K^2d^2}\). Combined with \(T_N/v_N^{\min}=O(N^{-1/2}(1+\log(2N))^{3/2})\), this gives exactly (37) and the sufficient fixed-amplitude threshold \(8\beta^2K^2d^2<1\). The uniform gap version has exponent at most \(-\varepsilon/2\), as claimed.

## Scope verdict

All equations (1)–(37), constants, canonical identifications, and stated transport directions pass. The proof controls an averaged fluctuation of the complete-plane conditional susceptibility and its expectation under an actual mixed observation law. It does not replace that law by the opposite uniform endpoint, estimate the missing inverse density, or imply the unresolved endpoint entropy bound. This audit covers the frozen core through (37), not any later slab extension. Only this independent review note was written; no canonical file, navigation file, numerical scan, or commit was changed.

## Canonical actual-file review

**PASS.** After the written source review preceded promotion, the complete [canonical plane theorem](../work/plane-susceptibility-fluctuation.md) was read in full and compared with the source. All thirty-seven equations, analytic and interpolation constants, physical conditional identities, finite-observation and canonical passages, legitimate mixed-law directions, normalized cancellation, and scope remain unchanged. The differences are dependency paths and source, review, and author-promotion attribution.

No mathematical or editorial correction to the actual canonical file was needed. This is the independent reviewer's complete canonical audit, separate from the author's promotion-equivalence check. The slab extension has its own [independent review](slab-susceptibility-fluctuation-review.md).
