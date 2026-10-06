# Recovering relative variances from fourth moments

Written 2026-10-06. Status: a new quantitative deduction for the prescribed critical lattice family, and a conditional full-sequence theorem. The required convergence and non-Gaussian anchor have not been proved. No fixed pure-power amplitude or Möbius covariance is asserted.

The starting observation was independently proposed during the full-sequence investigation: a non-Gaussian source can fix the relative amplitudes that are lost when every scalar source is separately standardized. This note proves that observation directly with finite-lattice moment inequalities and the sliding infrared estimate. It does not import arbitrary-tangent radiality or a separate theorem asserting clustering of every tangent.

## 1. Model and notation

Use the critical free nearest-neighbor Ising state on Z³ in [the fixed problem](../input/problem.md). Write G(x)=E[σ₀σₓ] and χ_N=Σ_{|x|∞≤N}G(x), with real radii interpreted by the displayed cutoff. Fix a nonnegative compact smooth reference ψ that equals one on [-2,2]³. Put

\[
S_a(f)=\sum_x\sigma_xf(ax),\qquad V_a(f)=\mathbb E S_a(f)^2,
\qquad X_a(f)=\frac{S_a(f)}{\sqrt{V_a(\psi)}}.
\]

For a nonzero nonnegative compact smooth test f, define its standardized fourth deficit

\[
\mathcal B_a(f)=3-\frac{\mathbb E S_a(f)^4}{V_a(f)^2}.
\tag{1.1}
\]

All assertions involving this quotient are on the tail a≤a_f on which the source meets the lattice. The Ising pairing inequality and Cauchy–Schwarz give

\[
0\le\mathcal B_a(f)\le2.
\tag{1.2}
\]

The following external input is used with its exact dimension and state: Aizenman–Duminil-Copin, [1912.07973v4, Theorem 5.6](https://arxiv.org/abs/1912.07973), gives, at β_c in d=3,

\[
\frac{\chi_L}{L^2}\le C\frac{\chi_N}{N^2}\qquad(L\ge N\ge1).
\tag{1.3}
\]

Only this auxiliary estimate from that paper is used; its main four-dimensional Gaussian theorem is not a three-dimensional input. MMS, nonnegative even spin correlations, GKS2, and the four-point pairing bound are also used. The relevant statements and the strong S′ compactness input are recorded in [the source audit](source-audit.md). The proofs below make the additional deductions explicit.

## 2. Uniform bounds for translated probes

For every fixed nonzero nonnegative compact smooth f there are positive constants c_f,C_f such that, for all sufficiently small a,

\[
c_f\le\mathbb E X_a(f)^2\le C_f.
\tag{2.1}
\]

The same constants, enlarged if necessary, work for all physical translations of f. Indeed, f is bounded below on a small physical cube. On fine lattices that cube contains an integer cube with sidelength comparable to a⁻¹. Covariance positivity lower-bounds V_a(f) by a fixed multiple of the variance of that cube sum. A fixed number of lattice translates of such a cube cover the support of ψ. The triangle inequality in L² and exact lattice stationarity upper-bound V_a(ψ) by a constant times the same cube variance. This proves the lower bound. Interchanging the roles of the test supports gives the upper bound. The number and size of covering cubes depend on the fixed shapes, not on their translated positions.

Let τ_R f(u)=f(u−R e₁). Rounding R/a to an integer gives, by exact lattice stationarity,

\[
S_a(\tau_R f)\ \stackrel{\mathrm{law}}=\ S_a(f(\cdot+\delta e_1)),
\qquad |\delta|\le a/2.
\]

A fixed compact smooth envelope bounds |f(·+δe₁)−f| by C_f a times that envelope. Covariance positivity and (2.1) then give a normalized L² error O(a). Consequently

\[
\left|\mathbb E X_a(\tau_R f)^2-\mathbb E X_a(f)^2\right|\le C_f a,
\tag{2.2}
\]

uniformly in R. This explicitly handles real meshes; physical translations are not silently identified with exact lattice symmetries.

For fixed nonnegative h,f with compact supports, there are constants C and R₀ such that

\[
0\le\mathbb E[X_a(h)X_a(\tau_R f)]\le\frac C R
\qquad(R\ge R_0)
\tag{2.3}
\]

for all sufficiently small a, uniformly in R. Here is a direct proof. Let N=a⁻¹. There are O(N³) lattice sites in each support, and their distance is at least RN/2 after enlarging R₀. MMS bounds the cross covariance sum by C N⁶ q(⌊RN/2⌋), where q(n)=G(ne₁). For an integer L, summing G(x)≥q(L) over |x|∞≤L/3 gives

\[
q(L)\le C\frac{\chi_L}{L^3}.
\]

The reference variance satisfies V_a(ψ)≥c N³χ_{⌊N⌋}: take x,z in the box of radius ⌊N⌋, so that x and x+z lie in the plateau. Applying (1.3), with harmless integer roundings, now gives

\[
\frac{N^6q(\lfloor RN/2\rfloor)}{V_a(\psi)}
\le C\frac{N^3}{\chi_{\lfloor N\rfloor}}
\frac{\chi_{\lfloor RN/2\rfloor}}{(RN)^3}
\le\frac C R.
\]

No critical exponent, limiting covariance, or rotation symmetry was assumed.

## 3. An exact two-source fourth-moment inequality

Let A and B be any two nonnegative linear combinations of spins, in a common finite free zero-field ferromagnetic Ising state or its infinite free limit. More generally, the lemma holds whenever the nonnegativity, GKS2, and pairing inequalities displayed below hold. The variables themselves can take either sign. Set

\[
H=\mathbb EA^2>0,\quad F=\mathbb EB^2>0,\quad c=\mathbb EAB\ge0,
\quad r=F/H,\quad x=c/H.
\]

Let b_A=3−EA⁴/H² and b_B=3−EB⁴/F². For q≥0,

\[
\boxed{
\mathcal B(A+qB)
=\frac{b_A+b_Bq^4r^2+\varepsilon}{(1+2qx+q^2r)^2},
\qquad
0\le\varepsilon\le12qx+12q^2x^2+12q^3rx.
}
\tag{3.1}
\]

For completeness, positivity and pairing give

\[
-3Hc\le\mathbb EA^3B-3Hc\le0,
\qquad
-3Fc\le\mathbb EAB^3-3Fc\le0.
\]

GKS2, expanded with nonnegative coefficients, gives EA²B²≥HF; pairing gives EA²B²≤HF+2c². Thus

\[
-2c^2\le\mathbb EA^2B^2-HF-2c^2\le0.
\]

Expanding the fourth cumulant of A+qB gives κ₄(A)+q⁴κ₄(B), plus respectively 4q,6q²,4q³ times these three mixed cumulants. Dividing the negative of that identity by H² proves (3.1), including its constants. Repeated lattice sites and overlapping supports are allowed.

If c=0, the right side is exactly

\[
b_0(q)=\frac{b_A+b_Bq^4r^2}{(1+q^2r)^2}.
\tag{3.2}
\]

There is no assertion of independence: the formula follows from the moment inequalities at c=0.

Suppose b_A≥b_*>0, r≤M, and 0<q≤1. Equation (3.1) yields

\[
|\mathcal B(A+qB)-b_0(q)|
\le C_M(qx+q^2x^2).
\tag{3.3}
\]

To see the denominator estimate directly, put D=1+q²r and E=2qx. The added numerator is at most 12qxD+12q²x². The original numerator b_A+b_Bq⁴r² is at most 2D². Comparing (D+E)⁻² with D⁻² bounds the remaining difference by 8qx/D+8q²x²/D². These bounds prove (3.3).

The variance information is the q² coefficient. Indeed,

\[
\frac{b_A-b_0(q)}{2b_Aq^2}-r
=-\frac{\frac{3b_A+b_B}{2b_A}q^2r^2+q^4r^3}{(1+q^2r)^2}.
\tag{3.4}
\]

Combining (3.3)–(3.4),

\[
\boxed{
\left|\frac{b_A-\mathcal B(A+qB)}{2b_Aq^2}-r\right|
\le C_{b_*,M}\left(q^2+\frac{x}{q}+x^2\right).
}
\tag{3.5}
\]

The assumption b_A>0 is essential to this reconstruction: standardizing Gaussian scalar marginals discards all information about their relative variances.

## 4. A quantitative lattice reconstruction formula

Fix a nonzero nonnegative compact smooth anchor h. Suppose, on the scales being considered,

\[
\mathcal B_a(h)\ge b_*>0.
\tag{4.1}
\]

For another fixed nonzero nonnegative compact smooth f and an integer m≥1, define

\[
f^{h,m}=h+m^{-1}\tau_{m^3}f,
\qquad
D_a^f(m)=\frac{m^2}{2\mathcal B_a(h)}
\left[\mathcal B_a(h)-\mathcal B_a(f^{h,m})\right].
\tag{4.2}
\]

For all sufficiently large m and sufficiently small a satisfying (4.1),

\[
\boxed{
\left|D_a^f(m)-\frac{V_a(f)}{V_a(h)}\right|
\le C_{f,h,b_*}\left(m^{-2}+a\right).
}
\tag{4.3}
\]

The constants and the small-a threshold can be chosen independently of m. Apply (3.5) to A=X_a(h), B=X_a(τ_{m³}f), q=m⁻¹. Equations (2.1) and (2.3) give r≤M and x≤C/m³, so each error term is O(m⁻²) or smaller. Equation (2.2), divided by the lower bound for EX_a(h)², replaces the translated variance by V_a(f)/V_a(h) with an O(a) error. This proves (4.3).

This formula is a statement at finite lattice spacing. It retains the original Ising measure, and all the tests in (4.2) have nonnegative coefficients. No infinite-volume boundary change or signed-source Lee–Yang theorem is involved.

### Consequence: relative variance limits from normalized fourth moments

Assume

\[
\mathcal B_a(h)\longrightarrow b_h>0,
\]

and, for the fixed f, assume \(\mathcal B_a(f^{h,m})\) has a limit for every sufficiently large fixed integer m. Then V_a(f)/V_a(h) has a finite strictly positive limit r_f. Moreover,

\[
\left|\lim_{a\downarrow0}D_a^f(m)-r_f\right|\le C m^{-2}.
\tag{4.4}
\]

Indeed, D_a^f(m) has a limit for each fixed m. The relative variances lie in a fixed positive compact interval by (2.1). Equation (4.3) bounds their limsup minus liminf by 2C/m². Sending m to infinity proves convergence and then (4.4). The order is explicit: first a↓0 at each fixed probe, then m→∞. Uniform convergence in a growing physical observation window has not been assumed.

It is unnecessary here to assume convergence of \(\mathcal B_a(f)\) itself; its uniform bound (1.2) suffices for the reconstruction error.

## 5. Full field convergence from standardized source shapes

Choose a countable family \(\mathcal C\) of nonnegative compact smooth tests containing ψ, closed under nonnegative rational sums and translations by integer multiples of e₁, whose real span is dense in the real Schwartz space. Such a family is obtained by taking a countable dense rational subspace of real-valued compact smooth tests, writing each generator as the difference of two nonnegative compact smooth tests, adjoining ψ and all the required translates, and closing under those countable operations.

Assume:

1. For every nonzero f∈\(\mathcal C\), the separately standardized scalar law S_a(f)/√V_a(f) converges along all a↓0.
2. For at least one h∈\(\mathcal C\), that scalar limit is non-Gaussian.

Then the full variance-normalized field X_a converges in the strong Schwartz dual S′(R³), all its mixed Schwartz moments converge, and its limit is non-Gaussian.

**Proof.** The scalar Lee–Yang theorem in [Lee–Yang coordinates](lee-yang-coordinates.md) and its uniform moment bounds give convergence of all standardized fourth moments. A non-Gaussian limit in this class has b_h>0: its fourth deficit is three times the sum of the squared limiting normalized inverse-square zero masses, and it vanishes exactly for the Gaussian limit. Since h+m⁻¹τ_{m³}f belongs to \(\mathcal C\), Section 4 determines V_a(f)/V_a(h) for every f in the family. Taking f=ψ and dividing identifies every V_a(f)/V_a(ψ).

The standardized scalar law limits now give the non-standardized scalar moment limits of X_a(f) for every f∈\(\mathcal C\). The polarization identity for moments uses only sums of these nonnegative tests, so it determines all mixed moments in their real span. The one-test covariance estimate and Ising pairing bounds extend them to all Schwartz tests. Tightness and exponential-moment determinacy identify a single limiting field law, exactly as proved in the positive-cone part of the Lee–Yang coordinate theorem. The h evaluation has positive limiting variance and its standardized non-Gaussian law, so the field is non-Gaussian. □

By the scalar zero-coordinate theorem, assumption 1 can equivalently be stated as convergence of every fixed ordered normalized Lee–Yang root mass for each f∈\(\mathcal C\). The second assumption says that one of these limiting root masses is nonzero. The tail estimates in that theorem control the omitted high-index roots; they do not prove convergence of the remaining low roots.

This removes the independent relative-variance-convergence hypothesis from the earlier full-field criterion when a non-Gaussian anchor is available. The mechanism uses the actual lattice's decaying cross covariances and fourth-moment inequalities, rather than an assumed conformal field.

## 6. What this would imply for normalization

Under the hypotheses of Section 5, normalized field convergence also forces regular variation. Here is the direct argument. Define ψ_λ(x)=ψ(x/λ), for λ>0. Then

\[
\frac{V_{a/\lambda}(\psi)}{V_a(\psi)}
=\mathbb E X_a(\psi_\lambda)^2
\longrightarrow R(\lambda)>0.
\tag{6.1}
\]

The lower bound (2.1) ensures strict positivity. The common Schwartz covariance control makes R continuous in λ. Factoring the variance ratio at an intermediate mesh proves R(λμ)=R(λ)R(μ), so R(λ)=λ^{2κ} for some real κ. Thus V_{1/N}(ψ)=N^{2κ}L(N), with L slowly varying, and the full normalized limit has the corresponding dilation law. This uses neither radiality of a covariance tangent nor a special conformal transformation.

The fixed pure-power field still requires

\[
N^{-2\kappa}V_{1/N}(\psi)\longrightarrow A\in(0,\infty).
\tag{6.2}
\]

Equivalently, with t=log N and k_ψ(t)=½∂_t log V_{e^{-t}}(ψ), the signed integral ∫(k_ψ−κ)dt must converge to a finite real number. This amplitude condition is not supplied by Section 5 or by regular variation. The strict target range for Δ=3−κ and the remaining OS/conformal assertions must also retain their own proofs; no endpoint exclusion is silently imported here.

At present, standardized source-shape convergence and the positive anchor are still missing for the exact model. The new theorem makes them a common route to full normalized-law convergence, non-Gaussianity, relative covariance uniqueness, and regular variation. It leaves the fixed amplitude visible as a separate obstruction.
