# Unit-segment physical boundary contraction

Research date: 2026-10-08. This note supplies an exact intertwiner between the auxiliary segment transfer and the physical spin-slice transfer. It removes every factor exponential in segment length from the **unnormalized** conditional boundary source. It also identifies precisely the spectral measure required for separation decay. The polynomial-separation estimate now uses the uniform signed-energy product theorem: a one-sided unit-strength block of length \(L\) has physical-slab forward entropy \(O(L^2/D^2)\) at distance \(D\). This decay is not a consequence of transfer contraction alone.

## Finite-strip identity

Use a finite free transverse strip invariant under the compensated reflection in [the unit-shift construction](../work/line-shift.md). Its transverse weights satisfy \(D_1=D_0Q\), where \(Q=e^{2\beta\sigma_e}\), and its two auxiliary transfers have the same Perron eigenvalue \(\Lambda\):

\[
P_i=\Lambda^{-1}B^{1/2}D_iB^{1/2},\qquad
P_1=UP_0U,\qquad P_0\chi=\chi,\quad \|\chi\|=1.
\tag{1}
\]

Both \(P_i\) are positive self-adjoint contractions. Write the physical-slice transfer and its normalized Perron vector as

\[
\widehat K=\Lambda^{-1}D_0^{1/2}BD_0^{1/2},\qquad
\widehat K\psi=\psi,\qquad \|\psi\|=1.
\tag{2}
\]

The following operator has norm one, regardless of strip width:

\[
\boxed{\quad
C=\Lambda^{-1/2}D_0^{1/2}B^{1/2},\qquad
C^*C=P_0,\quad CC^*=\widehat K,\quad
C\chi=\psi,\quad C^*\psi=\chi.
\quad}
\tag{3}
\]

In addition,

\[
\widehat K C=CP_0,\qquad
C^*QC=P_1,\qquad
\widehat KQC=CP_1.
\tag{4}
\]

These follow by direct multiplication, using commutation of the two diagonal matrices \(D_0,Q\). In particular, no inverse of a Perron amplitude and no width-dependent similarity norm occurs.

Let \(X_k\) denote the stationary physical-slice Markov chain, with stationary law \(\pi(s)=\psi(s)^2\). For integers \(D,L\ge1\), set

\[
F_{D,L}=\prod_{k=D}^{D+L-1}Q(X_k),\qquad
g_{D,L}(s)=\mathbb E[F_{D,L}\mid X_0=s],\qquad
u_L=P_1^L\chi.
\tag{5}
\]

The ground-state transform maps \(f\in L^2(\pi)\) to the vector \(\psi f\). In that representation, the Markov formula and (4) give the exact identity

\[
\boxed{\quad
\psi g_{D,L}
=\widehat K^{D-1}(\widehat KQ)^L\psi
=CP_0^{D-1}P_1^L\chi.
\quad}
\tag{6}
\]

The powers are ordered as displayed. The source starts at distance \(D\), not \(D+1\). With \(H_{L,W}=\langle\chi,P_1^L\chi\rangle\), one consequently has

\[
\mathbb E g_{D,L}=H_{L,W},\qquad
\mathbb E g_{D,L}^2
=\langle u_L,P_0^{2D-1}u_L\rangle
\le\|u_L\|^2=H_{2L,W}\le1.
\tag{7}
\]

This is uniform in distance, length, and transverse width. It is stronger than a local-interface estimate with a fixed multiplicative constant.

## Centered source spectrum

Let \(\Pi_0=|\chi\rangle\langle\chi|\). Positivity of \(P_0\) gives

\[
\boxed{\quad
\operatorname{Var}(g_{D,L})
=\langle u_L,(P_0^{2D-1}-\Pi_0)u_L\rangle
\le H_{2L,W}-H_{L,W}^2.
\quad}
\tag{8}
\]

Equivalently, the positive measure

\[
\rho_{L,W}(E)=
\langle (I-\Pi_0)u_L,\mathbf1_E(P_0)(I-\Pi_0)u_L\rangle
\tag{9}
\]

satisfies

\[
\operatorname{Var}(g_{D,L})
=\int\lambda^{2D-1}\,d\rho_{L,W}(\lambda),\qquad
\rho_{L,W}([0,1])=H_{2L,W}-H_{L,W}^2.
\tag{10}
\]

The physical marginal tilted by this **one-sided** source has density \(g_{D,L}/H_{L,W}\). Thus its exact chi-squared divergence is

\[
\chi^2(P^{\mathrm{one}}_{D,L}\mid P_0)
=H_{L,W}^{-2}\int\lambda^{2D-1}\,d\rho_{L,W}(\lambda).
\tag{11}
\]

The measure in (9) uses the original transfer \(P_0\), acting on the length-dependent vector \(P_1^L\chi\). It is neither the segment measure of \(\chi\) under \(P_1\), nor the local energy measure of \(Q-\mathbb EQ\) under the physical transfer. The base-state inverse-square local energy covariance does not, by itself, give a near-one bound for (9). The uniform estimate along all admissible coupling interpolations supplies that additional input below. Likewise, (8) retains the potentially small divisor \(H_{L,W}^2\) after likelihood normalization. A strip spectral gap cannot be silently made uniform in width.

All integer moments of (9) have an actual finite-source interpretation:

\[
\int\lambda^n\,d\rho_{L,W}(\lambda)
=\mathbb E_W(F_{1,L}F_{L+n+1,L})-H_{L,W}^2,
\qquad n\ge0.
\tag{12}
\]

There are \(n\) unflipped slices between the two blocks; at \(n=0\) the union is the single block of length \(2L\). Fixed-source strip convergence, compactness, and uniqueness of a measure from its moments give a positive limiting measure \(\rho_L\) in the actual critical state, with moments equal to the infinite-volume right side of (12). This does not assert an infinite-volume operator representation (9) or an exact infinite-plane identity (11).

For (7)–(8) as bounds for conditioning on the complete infinite physical plane, first observe a finite subset of that plane. Conditional expectation is an \(L^2\) contraction, and the relevant joint probabilities converge at fixed source support. Exhausting the plane and using bounded-source conditional-expectation martingale convergence then preserves the bounds. No infinite-slice Markov representation is required.

## Actual separation input

Apply the [signed-energy product theorem, (18)](../work/signed-energy-product.md) to both blocks in (12). Every simultaneous interpolation flips a coupling within \([-\beta_c,\beta_c]\). For each cross-block edge pair, all endpoint separations are at least \(n+1\). The two crossing products are therefore bounded in sum by \(2K_{\rm IR}^2/(n+1)^2\). The two source derivatives each contribute \(2\beta\), and there are \(L^2\) edge pairs. Integrating the mixed logarithmic-partition derivative over the unit square gives

\[
0\le
\log\frac{\mathbb E(F_{1,L}F_{L+n+1,L})}{H_L^2}
\le\frac{8\beta^2K_{\rm IR}^2L^2}{(n+1)^2}.
\tag{13}
\]

The lower bound also follows directly from (12). At the physical reflection separation \(n=2D-1\), this yields

\[
\boxed{\quad
\chi^2(P^{\mathrm{one}}_{D,L}\mid P_0)
\le e^{\eta}-1,\qquad
\operatorname{Ent}(P^{\mathrm{one}}_{D,L}\mid P_0)
\le\eta,\qquad
\eta=\frac{2\beta^2K_{\rm IR}^2L^2}{D^2}.
\quad}
\tag{14}
\]

For the entropy bound, use \(\operatorname{Ent}(Q\mid P)\le\log\mathbb E_P[(dQ/dP)^2]\). Equation (14) is an actual unit-strength result and tends to zero whenever \(D/L\to\infty\). Its decay comes from (13), not from assuming a gap or identifying two distinct spectral measures. The same one-sided bound holds for observing any whole slab whose nearest boundary is distance \(D\) from the source: the finite-strip conditional source depends only on that boundary, after which the same finite-observation limit applies. The signed-energy estimate is uniform on the finite free approximants and in the canonical limit; no prescribed-boundary covariance estimate is assumed.

For completeness, (13) also gives an explicit low-energy bound for the new normalized source measure. With \(0<\varepsilon\le1/2\), choose \(n=\lfloor\varepsilon^{-1}\rfloor\) in (12). Since \((1-\varepsilon)^n\ge1/4\) and \(n+1>\varepsilon^{-1}\),

\[
\boxed{\quad
H_L^{-2}\rho_L([1-\varepsilon,1])
\le4\left(e^{8\beta^2K_{\rm IR}^2L^2\varepsilon^2}-1\right).
\quad}
\tag{15}
\]

In particular this is \(O(L^2\varepsilon^2)\) when \(L\varepsilon\) is small, and \(\rho_L\) has no atom at one for each fixed \(L\). This estimate concerns the nonlinear finite-block source, with its actual partition normalization retained.

## Reciprocal-source limitation

Reapplying the one-sided reflection argument after a one-sided tilt is invalid: that background is no longer invariant under the observation-plane reflection. For equal reflected blocks about a single plane in a finite transverse strip, let \(g=g_{D,L}\), \(H=\mathbb Eg\), and \(Z=\mathbb Eg^2\). The paired-source physical-slice density and affinity are exactly

\[
R=\frac{g^2}{Z},\qquad
\mathcal A=\frac{H}{\sqrt Z}
=\exp\left[-\frac12\log\frac Z{H^2}\right].
\tag{16}
\]

Reversing both blocks in this reflection-invariant modified state replaces the conditional half-source by \(1/g\) and reproduces the same affinity. It does not bound \(\mathbb E R^2\) or \(\mathbb E R^{-1}\), which require fourth or reciprocal moments absent from (7). Thus this reciprocal construction does not improve both entropy directions to the \(D\gg L\) regime. The general affinity-plus-bounded-log-likelihood argument gives an additional factor \(L\), making the symmetric-entropy bound \(O(L^3/D^2)\) when \(L/D\to0\), and hence gives the sufficient regime \(D\gg L^{3/2}\) for two exterior blocks.

The original operator construction and finite-strip scope passed an independent written audit. After the signed-energy product upgrade, a separate review of the revised written section passed the constants in (13)–(15), the finite-free and canonical limit scope, the forward-entropy regime \(D\gg L\), and the two-sided entropy regime \(D\gg L^{3/2}\), with no required correction. The unchanged intertwiner algebra was not rerun. No numerical experiment, width-uniform gap, or new endpoint-pressure differentiation is used.
