# Independent review of the reflection-stress half-derivative interface

Date: 2026-10-09. Reviewer: /root/weyl_contact. Reviewed the complete 474-line [reflection-stress-gap.md](reflection-stress-gap.md), after the author confirmed that its proof and checks were ready. No changes were made to the author file. The review concentrates on the actual Ising Hilbert-space transfer, the constants and range assertion in the half-derivative theorem, the finite-cycle sharpness, and the Ising near-degeneracy example.

## Verdict

The main results R9–R21 and the obstruction/sharpness formulas R24–R41 are correct within their stated hypotheses. The passage from finite free transverse strips to the target free infinite-volume state preserves the bounded insertion operator and the form estimates; it does not assume an unproved infinite-plane Markov property. The auxiliary Ising strip and cycle examples are correctly limited to refuting a general inference from reflection oddness. They are not counterexamples to the original three-dimensional critical Ising conjecture.

No correctness changes are required for these claims. This review derives the formulas independently; no author enumeration was repeated in the absence of a new numerical doubt.

## 1. The actual finite-strip representation

For a finite free transverse cross-section, the unnormalized transfer matrix factors as

$$
\mathsf T=D\left[\bigotimes_z
\begin{pmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{pmatrix}
\right]D,
$$

where D is diagonal and strictly positive. The two one-spin eigenvalues are 2cosh β and 2sinh β, hence both are positive at β>0. After division by its Perron eigenvalue, T is a positive self-adjoint contraction with a strictly positive normalized Perron vector ψ.

The free normal endpoints give strictly positive boundary vectors. Since the transfer has a unique largest eigenvalue, taking those endpoints to infinity gives the stationary reversible chain
π_s=ψ_s² and P(s,t)=T(s,t)ψ_t/ψ_s.
This is the finite-strip free Gibbs limit, not a choice of a magnetic or symmetry-broken boundary state.

For a positive-half-space cylinder A, conditioning on the central layer s gives the Hilbert vector f_s=ψ_s E(A|s_0=s). The past and future paths are conditionally independent given s_0, including any shared endpoint spins. Therefore E[(ΘA)B] is exactly the Euclidean inner product of the two vectors. A unit normal translation acts as T on these vectors.

For a real slab F on layers 0 through ℓ, the entire exterior contribution can similarly be conditioned on its two endpoint layers. Path reversal of the stationary reversible chain, combined with F's midpoint oddness, gives
v(t,s)=−v(s,t).
The insertion matrix is T^ℓ(s,t)v(s,t), precisely R8; there is no missing endpoint normalization or transfer factor. Since its entries are dominated in absolute value by M T^ℓ(s,t),

$$
|f^*Wg|\le M\,|f|^T T^\ell|g|
\le M\|f\|\|g\|.
$$

Thus W is bounded by M and skew-adjoint, including for external packets using both slab boundary layers.

## 2. Why the strip limit is the required free state

For every finite spin monomial, the zero-field ferromagnetic GKS inequality makes its free-boundary expectation monotone under adding vertices and nonnegative couplings; odd monomials stay zero. One may add previously absent spins at zero coupling and then increase the required bonds, which makes this comparison direct.

The increasing family of free rectangular boxes is cofinal with the cubic free boxes in the original definition. Consequently the iterated limit, first in normal length at fixed transverse section and then in the transverse section, gives the same monomial expectations as the prescribed three-dimensional free state. Every fixed local observable has a finite Walsh expansion, so the convergence extends to the finite products appearing in the form estimates even when their coefficients have signs.

In particular each Hilbert norm, each form (f,(I−T^ℓ)f), and each slab matrix element between fixed local packets is a finite combination of those limiting correlations. The bounds use only M, ℓ, and those forms. They therefore pass to the prescribed state before any completion.

The uniform M bound annihilates either OS null space argument: a vector with zero limiting norm has zero pairing against W applied to every local packet. It consequently defines a bounded operator on the quotient and its completion. The same finite-strip contraction and self-adjoint identities give the actual normal transfer T there. No infinite-dimensional conditional Markov kernel has been postulated. This correctly handles the main support/quotient issue raised by the theorem's formulation.

## 3. The half-derivative constants and actual range

In the finite stationary chain set h=f/ψ, k=g/ψ and
p(s,t)=ψ_sT^ℓ(s,t)ψ_t.
Using the symmetric p and antisymmetric v gives

$$
(f,Wg)=\frac12\sum_{s,t}p(s,t)v(s,t)
[\overline h_sk_t-\overline h_tk_s].
$$

Split the square bracket as
(\overline h_s−\overline h_t)k_t+
\overline h_t(k_t−k_s).
Each of the two Cauchy–Schwarz estimates uses

$$
\sum p|h_s-h_t|^2=2(f,(I-T^\ell)f),\qquad
\sum p|k_t|^2=\|g\|^2.
$$

The prefactor is therefore M/√2, exactly R9. Positivity gives
I−T^ℓ≤ℓ(I−T), yielding R10. The result is a sum of two exterior half-derivative norms and supplies no energy-difference factor between the two states.

If g=Ω, k=1, only the difference in h remains. Conditional Jensen gives
Σpv²≤E F², and hence

$$
|(f,W\Omega)|^2
\le \frac{E F^2}{2}(f,(I-T^\ell)f).
$$

This proves the R14 coefficient. It also implies the functional
(I−T^ℓ)^{1/2}f↦(f,WΩ)
is well-defined and bounded on the actual range. Extending this functional continuously to the range closure and applying Riesz produces a Hilbert vector q whose image under the self-adjoint square root is WΩ. Thus R15 asserts actual membership in the range, correctly; it is stronger than merely orthogonality to the kernel. Choosing q orthogonal to the kernel gives the displayed norm bound.

For the true-gap bound, maximization of (1−λ)λ^{2m} gives λ=2m/(2m+1). Thus the formula for c_m in R17 is correct. The upper estimate by (2em)^{-1/2} follows from (1+1/(2m))^{2m+1}≥e. Applying this spectral norm on the two legs gives R18–R19.

Finally W*=-W and T≥0 imply
E[F\,τ_{(\ell+n)e_0}F]=−(WΩ,T^nWΩ)≤0.
Using WΩ=(I−T)^{1/2}q and its norm budget yields R21. Endpoint contact at n=0 is included in the product of the transfer insertions; it need not be removed.

## 4. Finite-cycle saturation

Let θ=2π/N. For the displayed cosine edge observable,

$$
(W\psi)_s=\frac1{4\sqrt N}
[\cos(\theta s+\theta/2)-\cos(\theta s-\theta/2)]
=-\frac{\sin(\theta/2)}{2\sqrt N}\sin(\theta s).
$$

The sine vector has transfer eigenvalue cos²(θ/2), and its squared sum is N/2. Therefore
||u||²=δ_N/8.
The two directed neighbor contributions to E v² each have average cosine square 1/2 and transition probability 1/4, giving E v²=1/4. It follows that
||(I−T)^{-1/2}u||²=1/8=E v²/2,
so R14's constant is saturated, not merely matched in an asymptotic order.

For α>1/2 the inverse-α norm is δ_N^{1/2−α}/√8 and diverges as asserted. The lazy cycle transfer has nonnegative eigenvalues, including a possible zero eigenvalue when N is even; strict positive definiteness is not needed for this abstract sharpness example. Its stationary path measure is reflection positive by the central-state conditional argument and by positivity of the mid-edge transfer form.

For a constant oriented edge observable, W=(S−S*)/4 has magnitude |sin θ|/2=√[δ_N(1−δ_N)] on the first Fourier modes, and WΩ=0. This verifies the separate claim about generally invisible vacuum vectors.

## 5. A genuine local Ising near-degeneracy obstruction

In the two-rail Ising strip, the odd basis g_A and g_B separates the aligned and antialigned layer configurations. The corresponding odd transfer eigenvalues are the diagonal-minus-opposite entries:

$$
\lambda_A=\frac{e^{J}(e^{2K}-e^{-2K})}{\lambda_0},
\qquad
\lambda_B=\frac{e^{-J}(e^{2K}-e^{-2K})}{\lambda_0}.
$$

This independently gives R31. Each aligned-to-antialigned transfer weight is 1/λ_0. The F entries in that cross block are

$$
\frac1{\lambda_0}
\begin{pmatrix}-2&2\\2&-2\end{pmatrix},
$$

in rows ++,-- and columns +-, -+. Contracting the two normalized odd basis vectors gives −4/λ_0, with reverse matrix element +4/λ_0. Hence R32 is correct.

At J=0 the two transfer eigenvalues coincide and the W block is nonzero. Every commutator [T,Q] vanishes within a fixed eigenvalue block, so no Q exists. At J>0 their difference is 4sinh(2K)sinh J/λ_0, and dividing R32 by this gap gives

$$
Q_{AB}=-\frac1{\sinh(2K)\sinh J}.
$$

The resulting norm lower bound R34 is valid with strictly positive longitudinal and transverse couplings. It tests uniformity as J approaches zero; it is not a claim about a fixed isotropic three-dimensional coupling. Replacing T by −log T retains the exact J=0 obstruction and gives odd-sector energy difference of absolute value 2J.

The even sums e_A and e_B are killed by the same displayed cross block. Thus WΩ=0 for the Ising vacuum. At J=0, λ_0=4cosh²K and the odd transfer eigenvalue is t=tanh K. The actual spin packet vectors are √2 g_A and √2 g_B, giving
−2(1−t²)t^{m+n},
exactly R36. The generally nonzero mixed insertion is therefore accessible by genuine local spin sources despite the zero vacuum insertion.

## 6. Remaining limitations are preserved

The spectral criterion R37 for a full (I−T) primitive is the inverse-square spectral moment, while R14 gives only the inverse-first moment. The finite-dimensional commutator criterion R39 follows by projecting onto equal eigenvalue blocks, and R40 constructs the off-diagonal solution when that obstruction vanishes. Orthogonality of those blocks gives the stated minimal Hilbert–Schmidt norm R41.

None of these range or block constructions makes the primitive a local spin observable or bounds its support/coefficients. The Ising example shows why such a step requires an additional hypothesis. The application to the special-conformal stress shell also explicitly requires an actual slab reflection property, correct placement of both external packets outside the slab, and control of any scale-dependent width or packet norm.

With both physical gaps fixed, the number of normal lattice steps is of order a^{-1}, and R18 gives only an O(a^{1/2}) single-insertion bound when M, ℓ, and both packet norms are uniformly bounded. Summing a dimension-three stress source has O(a^{-3}) lattice centers, so this cannot by itself prove its shell projection small. The manuscript retains precisely that unresolved quantitative gap and does not import a conformal dimension bound to fill it.
