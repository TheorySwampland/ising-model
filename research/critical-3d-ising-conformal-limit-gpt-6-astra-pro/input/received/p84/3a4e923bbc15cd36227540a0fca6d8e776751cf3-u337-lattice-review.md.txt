# Lattice Ward review

**Unit:** Ising 3.3.7. **Batch:** 005.  
**Reviewer:** effective_memory, a non-author of lattice-ward.md.  
**Date:** 2026-10-09 UTC.  
**Disposition:** **PASS** for the original-state and algebraic statements LW1–LW35, with the scope boundaries below.

## 1. Reviewed version and independence

The final reviewed manuscript is work/lattice-ward.md, 23,661 bytes, SHA256
b7f4ce9fd884c37f6df0d2bd09548b72aaeaaa3dcd3a456ecdcbd5c26a183dc3.

The initially frozen version was 23,639 bytes, SHA256
f08c21f4cc5491b528630d43b4012613115bead8977633d465c09eb15616ec54.
The sole requested change was the source label “Definitions 3.1--3.3” to “Definition 3.1, Remark 3.2, Definition 3.3” for Hongler–Kytölä–Viklund. Reversing that exact replacement in the final bytes recovers the initial hash. No mathematical claim or proof changed.

The reviewer reconstructed the score correction, all translation-orbit eliminations, the periodic witness, the conditional-variance constant, the characteristic-function argument, and the target-normalization Ward error. The complete new checker and saved output were read statically:

- check/lattice_ward.py: 6,042 bytes, SHA256 3f6a0e7033b34dcd88304a76eaf5b17a1c8bb07b071ca78ce73988597225ee05.
- check/lattice_ward.json: 1,711 bytes, SHA256 e5c5e635dcf296a24e5bc17449811c7ff99f1f712e785d6ab2409b93d0e541be.

No checker was rerun: the finite algebra and the saved one-run scope agreed, and no discrepancy required a second execution. The analytic proofs, not the finite-rank sample, are the basis of this disposition.

**Method discussion disclosure.** Before review, lattice_ward and the reviewer independently formed similar conditionally centered central limit arguments and exchanged the generic score/Stein structure, local-average mechanism, and an exponential-integrability observation. Root subsequently supplied the stronger parity/Hoeffding simplification used in both manuscripts. These discussions are disclosed; this is not represented as a blind review of the generic CLT method. The reviewer did not author the corrected Ward score, the affine translation-orbit obstruction, the Ward-specific coercivity calculation, the pure-power contact estimate, or the manuscript. Those arguments were independently reconstructed during this audit. The common CLT proof was also checked in full for its distinct Ward coefficients, and is not accepted merely by analogy with the reviewer's force manuscript.

## 2. Exact score and contact convention

LW3 follows from the two-point conditional law at one site. Multiplication by \(A_j(x)\), which does not depend on \(\sigma_x\), is legitimate. The correction
\[
 s_x=(\sigma_x-m_x)/(1-m_x^2)
       =\sigma_x/(1+\sigma_xm_x)
\]
is exact for both values of \(\sigma_x\). It removes the conditional factor \(v_x\), giving
\(E[\rho_j(x)F]=E[A_j(x)\delta_xF]\).
The raw \(f_xA_j(x)\) has a different contact and cannot be substituted.

For a product of pairwise distinct inserted spins, \(\delta_x\) selects at most the one matching spin. This proves LW6 without a continuum differentiation assumption. If a shifted neighbor equals another insertion, the spin square equals one; the formula correctly retains those lattice contacts.

All score variables are bounded at a fixed finite \(\beta\), since \(v_x\ge v_*>0\). Their means are zero, including in a non-translation-invariant Gibbs state for the specified interaction, because the one-site conditional identity remains valid.

## 3. Translation quotient and global affine obstruction

The orbit criterion LW8 is an exact statement about the finite Boolean polynomial algebra. Necessity follows by translating each monomial of a current. For sufficiency, subtract one representative in each occupied orbit; a nearest-neighbor path writes every translation difference as a finite sum of coordinate differences. Negative path steps are handled by
\(\tau_{-e_i}-I=-\tau_{-e_i}(\tau_{e_i}-I)\).
The empty orbit correctly forces a constant coefficient to vanish.

The geometry LW9 was checked separately: closed stars centered at distance one share only the two centers; at distance two they share at most two intermediate sites; at greater distance they are disjoint.

The score expansion LW12 follows by writing
\[
 s_0=\frac{\sigma_0}{2}
       [1+e^{-2\beta\sigma_0\sum_{u\in N}\sigma_u}]
\]
and expanding each factor \(C(1-t\sigma_0\sigma_u)\). Thus even subsets of neighbors carry a central spin and odd subsets do not. The degree-seven coefficient is \(k_6>0\), the centered degree-five coefficients are \(k_4>0\), and the open five-neighbor coefficients are \(-k_5\).

The proof rules out an affine multiplier on **any** finite support, not merely the radius-two source basis used by the checker:

1. The odd part of \(s_0A\) is \(b\,s_0\). Its closed-star degree-seven orbit has nonzero coefficient unless \(b=0\).
2. Each exterior \(c_z\), \(z\notin S\), yields \(S\cup\{z\}\), a degree-eight set. If two such supports were translates, their containing seven-point stars would overlap in at least six sites; LW9 forces the same center and then the same exceptional point. Hence no cancellation is possible and every exterior coefficient vanishes.
3. Once only \(c_0\) and six neighbor coefficients remain, the six-site supports are exactly \(N\) and \(S\setminus\{u\}\). The coefficients in LW13–LW14 were recomputed by separating multiplication of the degree-seven and degree-five score terms. No other degree can contribute to degree six.
4. Two translates of these six-site sets again force coincident containing stars. Hence each displayed coefficient is its own orbit sum. The equations give \(B_*=tc_0\), then \((t^2-1)c_u=0\), all \(c_u=0\), and finally \(c_0=0\).

The assumptions \(0<\beta<\infty\) are used precisely: \(k_6>0\) and \(t^2<1\). The result does not assert the same obstruction at \(\beta=0\) or an infinite coupling.

Every function of finitely many Ising spins is a finite Walsh polynomial, so allowing arbitrary nonlinear local current formulas does not evade the theorem. Finite energy makes an almost-sure identity between these fixed local functions pointwise, because every finite pattern has positive Gibbs probability.

The periodic three-spin witness was also derived directly. The six active centers have transverse signed counts \(-1,2,-1\) at sums \(0,2,4\), respectively. Their longitudinal sums vanish. Thus the total is
\(-[1-e^{-4\beta}]^2/2\), as stated. A sufficiently large periodic volume can be used for any proposed finite current range.

## 4. Contact covariance and strict positive intensity

LW16 uses conditional orthogonality, not independence: \(\rho_k(y)\) is measurable without \(\sigma_x\) when \(x\notin S_y\). Diagonal conditional variance is \(E[A_j(x)^2/v_x]\); Cauchy–Schwarz and the seven-point overlap yield the stated \(\ell^2\) upper bound.

The lower bound LW19 was checked with its complete constant. On \(A_j(x)\ne0\), the two longitudinal spins are opposite, so the four-neighbor reduction LW20 is an exact polynomial identity. The highest transverse coefficient in \(\cosh^2(\beta\sum_R\sigma)\) is
\(b_4=\sinh^4(2\beta)/2\).

After conditioning all odd spins, an odd center has precisely two relevant degree-five even-spin products, each with coefficient of magnitude \(|h_x|b_4/2\). The sine part has degree at most four. Centering the independent even spins cannot change these highest-degree coefficients. Another odd center cannot produce either five-site support, because two open stars share at most two sites. Contributions centered on even sites are at most linear in the even-spin variables.

Conditional Bessel gives \(b_4^2v_*^5/2\) times the odd-center coefficient square sum. Repeat by conditioning on all even spins and average the two bounds. This gives
\[
 b_4^2v_*^5/4
   =\sinh^8(2\beta)v_*^5/16=\kappa_\rho,
\]
exactly the constant in LW19. No assumption about critical exponents, long-range mixing, or finite-volume gaps enters this proof.

For the critical free state, axis reflection changes the corresponding vector component sign and kills off-diagonal integrated covariance; coordinate permutations identify the diagonal intensities. Large-box indicators and the vanishing fraction of boundary pairs transfer the upper and lower bounds to \(\lambda_\rho\). This establishes nondegeneracy of the claimed contact Gaussian.

## 5. Central limit and slow-source separation

The qualitative weighted averaging proof LW23 needs only tail triviality, bounded local observables, bounded absolute weight sum, and vanishing maximum weight. Its near/far covariance split is valid for signed weights and for the finite list of local factors in \(\Gamma_h\).

In LW24–LW26, the Ward Stein coefficient is
\(\sum h_x^jh_y^kA_j(x)\delta_x\rho_k(y)\).
It is a signed coefficient from the conditional identity; it is not presumed to be the pointwise heat-bath carré du champ of a Ward observable with itself. Its mean is \(EX_h^2\), and its local weighted fluctuation tends to zero. The chord remainder has the stated cubic coefficient bound via the norm of the seven-site adjacency operator.

For the exponential test, this yields
\(\partial_sEe^{isX_h}=-sV Ee^{isX_h}+o(1)\),
locally uniformly in \(s\), when \(EX_h^2\to V\). Integrating from zero proves Gaussian convergence; this is not an invocation of a conditional-centering theorem with unchecked hypotheses.

The parity UI argument also fits these coefficients. Each \(K_x=\sum h_x^jA_j(x)/v_x\) depends only on the opposite parity. On conditioning that parity, the remaining centered \(f_xK_x\) are independent and have interval lengths at most \(2b_x/v_*\). Hoeffding followed by unconditional Cauchy–Schwarz gives exactly LW27. This justifies all finite mixed-moment convergence statements.

Finite-range covariance plus Riemann sums gives the variance in LW28 on all real meshes. Vector reflection symmetry supplies the independent component interpretation. The statement is explicitly at the level of every finite family of Schwartz tests; it does not claim a new spin-field law.

For LW29, the extra linear-spin derivative term is bounded by
\(\|b\|_2\|d_a\|_2\). The square chord remainder is bounded by the listed vanishing maximum-weight expression. Marginal convergence of \(Y_a\) is unnecessary for this characteristic-function factorization. The later independence statement is correctly conditional on a spin vector limit. Mixed-moment separation additionally requires the stated spin moment integrability; it is not inferred from coefficients alone.

## 6. Pure-power Ward remainder and non-tightness

The Taylor estimate LW31 is at the actual endpoint. Averaging the distance of a chord parameter from that endpoint gives a factor one, hence the remainder
\(\|D^2F\|_\infty|d_x|^2\).
The normalization calculation is
\[
 a^{-1}\,a^{6-2\Delta}\sum_x
       |g(ax)|\sum_kf_k(ax)^2
       =O(a^{2-2\Delta}),
\]
using the full real-mesh Schwartz sum. Thus the error vanishes for exactly the claimed range \(\Delta<1\), in particular throughout the target interval.

The summation-by-parts sign and factor in LW33 were checked by reindexing both neighbors. The result is \(-\Phi_a(D_j^a(gf_k))\). The derivative \(\partial_kF(U)\) is evaluated at the same actual global spin vector and so is correctly factored out of that spatial sum.

This is the local scalar pullback translation contact. The paper correctly does not add an anomalous-dimension term, trace correction, dilatation identity, or special-conformal identity.

For a nonzero \(g\), the positive-intensity CLT gives
\(a^{5/2}Q_{a,j}(g)\Rightarrow N(0,\lambda_\rho\|g\|_2^2)\).
For every fixed \(M\), the probability of \(|Q_{a,j}(g)|\le M\) tends to zero, by first enclosing the shrinking interval in a fixed \([-\varepsilon,\varepsilon]\) and then sending \(\varepsilon\downarrow0\). This is a valid proof of non-tightness. Divergence of the variance alone is not used as that proof.

## 7. Failure, source and scope check

The Boolean derivation calculation is exact: \(\sigma_x^2=1\) forces \(D\sigma_x=0\) for any ordinary real Leibniz derivation. The controlled finite-difference remainder is therefore essential.

The raw-field transverse coefficient LW35 was recomputed using
\(\tanh4\beta=2\tanh2\beta/[1+\tanh^2 2\beta]\).
Its quartic supports have unique open-star centers and therefore nonzero orbit sums. The periodic raw sum is \(\tanh4\beta-2\tanh2\beta=8a_3\).
For the two-dimensional raw field, there are only two transverse neighbors. The cubic term disappears, and the displayed pair supports cancel in translation orbits, as required. The manuscript does not transfer that observation to the corrected three-dimensional score.

The distinction between null fields and pointwise divergences is material and correct. The Ward score vanishes against observables avoiding its central spin; in the quotient that forgets contact data it is zero. Its nonzero algebraic translation orbit class does not prohibit a stress tensor defined modulo contact fields or after renormalization.

The reviewer opened the primary Hongler–Kytölä–Viklund PDF and read its Definition 3.1, Remark 3.2, Definition 3.3 and adjacent pp. 16–17 discussion, as well as the introductory null-field explanation. That source concerns a quotient by separated correlations and planar constructions. No Virasoro or continuum tensor theorem is imported. The only correction requested was the exact source label recorded in Section 1. The reviewer's own conditional-centering literature check includes the Comets–Janžura publisher metadata and Deb's Section 2 statements; these are precedents, not black-box proof inputs. The Casimir source is retained only as the author's explicitly delimited comparison and is not an adopted premise here.

The checker uses exact rational hyperbolic identities, Walsh multiplication by symmetric difference, a translation-invariant canonical set representative, and rational elimination. Its radius-two affine test has 26 columns and 1,086 orbit rows, correctly described as a calibration. The global affine theorem is proved independently of that finite matrix.

**Approved scope:** exact corrected translation contacts; the all-finite-support affine multiplier obstruction to a pointwise finite local divergence; a strictly positive Ward contact variance; auxiliary Gaussian contact scaling and slow-source independence; the \(O(a^{2-2\Delta})\) target-normalization error; and non-tightness of the proposed unrenormalized insertion.

**Not established:** an original spin scaling limit or its exponent, a non-Gaussian amplitude, a renormalized stress tensor, a trace/improvement theorem, the full OS conditions, smooth separated Schwinger functions, or full Möbius covariance. No such stronger claim is needed for PASS.
