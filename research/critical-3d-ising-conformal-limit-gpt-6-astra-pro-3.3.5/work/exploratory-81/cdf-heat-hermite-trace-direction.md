# Original future-weighted HS: heat/Hermite and trace direction

**Ising 3.3.5; 2026-10-13 UTC. Working note, not a frozen or reviewed batch.**
CDF independently derived the heat/Hermite rewriting below from accepted
BSR76/DTH78. Root subsequently supplied the zero-field trace direction and
the fourth-tensor trace identity. No SLP forming SB/theta/Taylor manuscript
was read or used. No positive-time closure or independent vote is claimed.

## 1. Exact heat rewriting preserves the future weight

For each supported original pair C,D restrict only after BSR21a–c's exact
factor cancellation to its root's source component. Let Q=Σq on that block,
ζ=ζ_V, K=R_C²R_D² and
\[
 F_{CD}=\zeta K=\zeta_{V\setminus C}^{\,2}
                  \zeta_{V\setminus D}^{\,2}/\zeta^3,\qquad
 J_E=\|\Delta_E\|_{HS}^2,\quad
 P_s f(z)=E[f(z+\sqrt{s}Z)].
\]
The original output path density relative to Brownian motion through time t
is e^(−tQ/2)ζ(B_t), because |s|²=Q for every spin configuration.
The Markov property of that Brownian reference, without changing the original
experiment, therefore gives exactly for 0≤v≤t
\[
 \mathcal H(t,v)=E_{\Pi_0}\!\left[
 e^{-tQ/2}P_v\{(J_C+J_D)P_{t-v}F_{CD}\}(0)\right].
 \tag{H1}
\]
Removing J gives Ubar(t). Every original current probability and the one
Gram factor remain in Π0; F retains the inverse third partition power.
No Q-sum upper-bound fee has been charged.

Since Δζ=Qζ, the genuine original output semigroup is
\[
 S_s f=\frac{e^{-sQ/2}}{\zeta}P_s(\zeta f),\qquad
 L=\tfrac12\Delta+\nabla\log\zeta\cdot\nabla .
\]
Thus H1 also equals E_Π[S_v{(J_C+J_D)S_(t−v)K}(0)].
This is the original Markov output, not a Girsanov drift called a new Ising law.
The v=0, v=t and t=0 identities require no limiting normalization.

## 2. Exact positive chaos expansion, and its unpaid coefficients

For v>0 put φ=√(P_(t−v)F_CD) and Ψ_E=φΔ_E. Finite-model Gaussian
integrability and integration by parts identify the Hermite coefficients;
completeness and Parseval give
\[
 \mathcal H(t,v)=E_{\Pi_0}\!\left[e^{-tQ/2}
 \sum_{E=C,D}\sum_{n\ge0}\frac{v^n}{n!}
       \|(P_v\nabla^n\Psi_E)(0)\|_{HS}^2\right].
 \tag{H2}
\]
The denominator Ubar(t) has the same expression with the E-sum and Ψ_E
replaced by φ. Tensor derivatives in H2 are ordered, explaining 1/n!.
Global spin flip makes φ and Ψ even, so odd n terms vanish.
These are smoothed weighted derivatives, not the initial DTH deletion tensors.
For each finite model the functions and derivatives have at most
exponential-linear growth, so this is an L² expansion, not a Taylor claim.

Even at diagonal t=v, where φ=√F, the unsmoothed initial jet contains
\[
 \partial_{ab}\Psi_C(0)=
 -\mathscr D_C^{(4)}(\cdot,\cdot,a,b)
 +(\tfrac12A_{ab}-B_C(a,b)-B_D(a,b))B_C .
 \tag{H3}
\]
A termwise triangle estimate incurs an ambient tr(A²) factor, which has no
dimension-free payment from the operator cap alone. The exact scalar
denominator carries the same background, so this is an obstruction to that
estimate, not a counterexample to H/Ubar control. Likewise DH12's available
envelope inserted into even a bare Wick-jet square majorant has terms
v^(2r)(4r+4)!/[(2r)!2^(2r+2)a^(4r+4)], whose successive ratio grows as
16v²r²/a⁴. That envelope does not sum at positive v. Actual H2 coefficients
have not been shown to grow that way; replacing them by bare jets is invalid.

## 3. Traces can be collapsed before taking norms

Let C^(2r)=(-1)^(r−1)κ_(2r), for the full or deleted spin system, and
D^(2r)=C_full^(2r)−C_comp^(2r). For r≥2, |I|=2r−2, the spin identity
Δlogζ=Q−|μ|² and the labelled product rule at zero imply
\[
 \operatorname{Tr}C^{(2r)}(I)=
 \sum_{\substack{S\subset I\\|S|\ {\rm odd}}}\sum_\ell
 C^{(|S|+1)}(\ell,I_S)\,
 C^{(2r-1-|S|)}(\ell,I_{S^c}).
 \tag{H4}
\]
Both factors have smaller even order. Subtracting the two systems expands
each product difference as D_low C_full + C_comp D_other. All physical
coincidences remain labelled. This is an exact zero-field recurrence;
no novelty over old cumulant equations or uniform norm bound is asserted.

In particular TrD4=2(A²−A_C²), and hence
||TrD4||HS≤4ρ_*||B_C||HS, without deletion PSD. At the next level, direct
label counting in H4 yields
\[
 \operatorname{Tr}^2D6=
 8(A^3-A_C^3)+4\{A:D4+B_C:C_{\rm comp}^{(4)}\},
 \tag{H5}
\]
where colon contracts the two displayed matrix indices.
The first term has HS norm at most 24ρ_*²||B_C||HS by telescoping the cubes.
The remaining two marked contractions are the first explicit unpaid target:
DTH's bare HS moments plus the covariance operator cap do not yet bound
them uniformly. No PSD of fixed-index D4 slices has been established here.

A useful next step is to control these marked contractions and iterate H4
before estimating the heat-smoothed coefficients in H2. Formal expansions
of P_v by repeated traces require a separate summability argument. If that
argument and a relative coefficient-energy estimate against φ were proved,
they would address the actual future-weighted HS fee; neither is proved here.
All work was hand mathematics. No mathematical program, simulation, frozen
edit, repository edit or remote write was used. Original critical3D: OPEN.
