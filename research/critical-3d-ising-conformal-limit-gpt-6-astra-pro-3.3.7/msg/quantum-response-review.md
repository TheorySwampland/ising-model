# Independent review: quantum slow modes and positive-source response

**Unit:** Ising 3.3.7, batch 003.  
**Reviewer:** information_flow; **author:** modular_geometry.  
**Reviewed file:** [quantum-response.md](../work/quantum-response.md).  
**Final reviewed SHA256:** `04fc450c678c432c773824eea489eee00881c71e48eaefc1518edcc8b6efda52`.  
**Disposition:** PASS for the finite marked-operator theorem, pendant-path spectral attenuation, critical finite-free-core application, and the stated application of the credited observable-filter estimate. There is no claim of a uniform slow spectral mass for the prescribed full-lattice growing source, or of the original conformal-limit conclusion.

The reviewer read the complete manuscript and the complete checker and saved results. The substantive finite arguments were reconstructed independently. The last manuscript change, after this reconstruction, corrects the all-positive-source extension of (QR25): its first term has coefficient four. This correction was inspected in the final file and resolves the only requested change. No author manuscript or checker was edited by the reviewer, and successful computational checks were not rerun.

## Marked Perron theorem and noncircular identification of the gap

The recalled operator (QR11) agrees with the exact derivative intertwining independently approved in batch 002. Finite couplings imply that every unmarked spin can change with positive rate at a fixed mark. A strictly positive edge coupling makes the corresponding mark-changing coefficient strictly positive in every environment. Thus connectivity of the positive-coupling graph gives irreducibility on the entire marked state space, rather than merely on the image of the scalar gradient. The one-vertex case is the scalar matrix \(-1\).

For this finite irreducible Metzler matrix, its semigroup is strictly positive for positive time. The Perron eigenvalue is consequently algebraically simple and strictly dominant in real part; the stated Perron asymptotic is justified. Every nonconstant scalar eigenfunction has a nonzero gradient, so intertwining gives \(s\ge-\lambda_1\).

The reverse inequality does not assume marked-space stability or scalar gap simplicity. With \(M=\sum_i\sigma_i\), one has \(\delta M=\mathbf1\) and

\[
e^{t\mathcal A}\mathbf1=\delta P_tM.
\]

The scalar reversible spectral theorem already gives decay at rate \(\lambda_1\). Pairing with a strictly positive left Perron vector bounds a nonzero multiple of \(e^{st}\) by a constant times \(e^{-\lambda_1t}\), proving \(s\le-\lambda_1\). All norms and the gradient map are bounded in these finite-dimensional spaces. This establishes (QR13) without using the desired conclusion.

The scalar spectral limit of \(e^{\lambda_1t}P_tM\) has a strictly positive gradient by the marked Perron limit. It is therefore nonzero. Injectivity of the gradient on centered functions then forces the scalar gap eigenspace to be one dimensional. Oddness follows from the odd initial function and spin-flip symmetry. A coupling-preserving automorphism preserves gradient positivity, excluding the negative choice of normalized eigenfunction. Finally,

\[
\lambda_1\langle\sigma_i,\psi\rangle
=\mathcal E(\sigma_i,\psi)
=E[(1-m_i^2)\delta_i\psi]>0
\]

checks both the normalization and strict positivity of every source coefficient. The positive gap atom is therefore valid for every nonzero nonnegative linear source on each connected finite graph. None of these arguments produces a graph-uniform lower bound on that atom.

## Endpoint recurrence controls the whole low-rate spectral interval

The interior and endpoint equations use the correct distinct conditional coefficients: \(\gamma/2\) for each neighbor at a degree-two path site, but \(u=\tanh\beta\) at the free endpoint. Self-adjointness applied to each spin gives the recurrence for every eigenfunction, independently of its parity and of the core geometry.

Writing \(s=1-\lambda\), the characteristic root satisfies

\[
sq=\frac\gamma2(1+q^2),\qquad
u=\frac\gamma2(1+u^2).
\]

For \(0\le\lambda\le\omega<1-\gamma\), this implies \(u\le q\le q(\omega)<1\). The endpoint parameter

\[
\kappa=\frac{s-u/q}{s-uq}
\]

has nonnegative numerator because \(sq\ge u\), positive denominator, and denominator minus numerator \(u(1/q-q)>0\). Hence \(0\le\kappa<1\). Solving the two-boundary recurrence gives

\[
b_n=q^n\frac{1-\kappa}{1-\kappa q^{2n}}b_0,
\qquad
\left|b_n\right|\le q(\omega)^n|b_0|.
\]

This also covers \(n=1\), when there is no interior equation, and gives zero endpoint coefficient whenever the attachment coefficient vanishes. The formal \(\lambda=0\) calibration reduces to \(u^n\).

Summing the squared coefficient estimate over an orthonormal basis of every eigenspace in \((0,\omega]\), followed by Parseval at the attachment spin, bounds the complete spectral mass by \(q(\omega)^{2n}\). The proof does not substitute a selected eigenpair for the full spectral interval. The high-rate contribution to the survival function is at most \(e^{-\omega t}\). This establishes the claimed survival bound without assuming gap simplicity or a positive eigenfunction in this part of the argument.

## Critical finite core and constants

The chosen box and positive-coordinate pendant path form an induced nearest-neighbor cubic subgraph with exactly one attachment edge. Summing over the path contributes \((2\cosh\beta)^n\), independent of the attachment spin, so the core marginal is exactly the finite free-box Ising measure. For the core magnetization, the numerator of the Rayleigh quotient is at most the number of core sites. This is a direct variational test; it does not require gap monotonicity under enlarging a graph.

The added shell argument uses the critical finite-set criterion \(\varphi_{\beta_c}(S)\ge1\). In a radius-\(s\) cube each boundary site occurs in at most six crossing edges. Consequently its boundary correlation sum is at least \(1/(6u_c)\). Finite-volume GKS transfers that estimate into a containing free cube, and distinct radii occupy disjoint shells. Thus (QR24a) follows wholly in finite free volume; a plus-state susceptibility limit is not being substituted.

At least one eighth of the core sites admit a contained centered cube of radius \(\lfloor R/2\rfloor\). For \(R\ge2\), this radius is at least \(R/3\). Summing the preceding correlation lower bound yields

\[
\frac{\operatorname{Var}(M_{B_R})}{|B_R|}
\ge\frac{R}{144u_c},
\qquad
\lambda_1(\Gamma_{R,n})\le\frac{144u_c}{R},
\]

uniformly in the pendant length. Substitution at the reciprocal gap gives exactly the second exponential and its constant in (QR25). Choosing \(n_R=R\) makes both displayed terms exponentially small in \(R\).

For the extension with coefficients strictly positive everywhere, the projection-norm bound is \(2q(\omega)^n\); its square is \(4q(\omega)^{2n}\). Variance normalization can only improve that bound because the raw variance is at least one. The final version correctly changes the first term of (QR25) to this coefficient-four bound and retains only the vanishing conclusion. These are sources concentrated at a thin-path endpoint on shaped finite graphs, not the prescribed Gaussian bulk source in the infinite full lattice.

## Inherited estimate, verification evidence and scope

The author explicitly credits the pinned unit-2 observable-filter proof, including its infinite-state setting. The present review checks the application from the stated (QR5), not a second independent audit of that external proof. Taking \(m=\lceil\sqrt{1+t}\rceil\) bounds \(1+t/m^2\) by two, giving (QR6) after the already-approved positive response-law identity. Combining the previously proved Gaussian-source coefficient bound gives (QR7). At each fixed \(m,t,N\), the Gaussian coefficients are in \(\ell^1\), so finite-source truncation gives uniform and hence \(L^2\) convergence, and the semigroup contraction allows the stated passage. No finite-box mixing limit or finite propagation assertion for the continuous-time semigroup enters this passage.

Likewise, the quantum-gap and monotone-eigenfunction primary literature had already been inspected by root and the author. This review does not claim to repeat those literature audits. It checks the distinction between a global finite-torus gap and source spectral weight, the rate-one heat-bath convention, the exact Hamiltonian conjugation, and the elementary three-color repair stated in the manuscript. The general polynomial-filter estimate and the qualitative literature antecedents are not presented as newly discovered theorems here.

The checker and JSON provide supporting finite examples, not proofs in place of the preceding arguments. They contain rational recurrence checks for 144 choices, numerical Perron/gradient identities on a star and cube, and pendant-cube spectral and marginal checks. The recurrence equations are checked with exact rational arithmetic; the root comparison uses floating-point tolerance, with its exact inequality proved in the manuscript. Numerical eigenpair and marginal residuals are consistent with the claims. No new execution was necessary for this review.

Checker SHA256: `03cf1619c3403cfb175755c0f30c3b5e8a077cfabe54736f229483b14626e77f`.  
Saved-result SHA256: `bcfdb6c201334c2c6fa1c5334885191cf274db77680a8cefdca6790f7cb25cad`.

The surviving research question is a quantitative slow spectral mass for the actual full-lattice growing probe, and then a mechanism connecting it to a nonvanishing fourth-moment deficit. Strict overlap on each finite graph and susceptibility-ratio bounds alone do not establish either statement. All source laws in these deductions use variance normalization; they do not identify the fixed pure-power normalization, uniqueness, conformal covariance or non-Gaussianity required by the original unit.
