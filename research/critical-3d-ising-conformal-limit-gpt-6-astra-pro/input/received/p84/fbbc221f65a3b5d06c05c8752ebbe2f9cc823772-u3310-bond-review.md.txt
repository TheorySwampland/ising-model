# 非作者审查：真实 NN metric response 与有限总改变量估计

Unit **Ising 3.3.10**, batch 10. Reviewer: **/root (Lacia)**.
Author under review: **/root/bond_ward**. Date: 2026-10-09.

**Decision: PASS, no mathematical correction required.**

The reviewer read the complete
[bond-ward-response.md](bond-ward-response.md), BW1--BW30, 639 lines /
22,411 bytes, at Git blob
**8b5edb1cbdae4ab3e4f557d2f96130e8837e38ef**.
Every proof was reconstructed below. The review is nonauthor
reconstruction, not blind review: the author and root had exchanged
route summaries, and the separate AS construction was then developed
by root. AS is not used to validate BW.

## 1. Frozen model and scope

BW2 is a bounded finite perturbation of the prescribed original
\(\mu^f_{\beta_c}\), with only existing NN edges modified. At each
fixed mesh the perturbation support is finite. The same identity in
finite free boxes passes to the prescribed free limit through numerator
and denominator. The denominator is bounded away from zero at every
fixed finite perturbation; uniqueness for arbitrary inhomogeneous
infinite-volume Gibbs states is not being assumed.

The reviewer checked BW3--BW4 against the original CW1 tensor: the
diagonal pair has distance two and vertex center, off-diagonal pairs
are the two diagonals of the actual unit plaquette, the raw contraction
counts off-diagonal entries twice, and there is no \(a^3\). The vertex
diagonal trace vanishes exactly. Thus its vacuum mean is zero in the
original cubic free state. These checks concern the tensor identity,
not a continuum rotation assumption.

For each fixed \(a\), a real Schwartz spin sum is uniformly absolutely
convergent over configurations. Its finite powers are therefore bounded
at that fixed \(a\). This justifies the finite-density differentiation
in Sections 2--4 without implying a mesh-uniform deterministic bound.

## 2. Hessians and all normalization subtractions

For the diagonal direction \(U=\sigma_x(\sigma_{x+e_i}
-\sigma_{x-e_i})\), direct multiplication gives
\[
 U^2=2(1-\sigma_{x-e_i}\sigma_{x+e_i}),\qquad
                         Q^0_{ii}=\beta U^2/4.
\]
The reflection exchanging the two bonds reverses \(U\) and fixes the
original law, so \(\mu U=0\). Differentiating
\(\mu(F e^{sU})/\mu(e^{sU})\) twice at zero then gives
\(\mu(FU^2)-\mu F\mu U^2\). This independently recovers BW6, including
its covariance subtraction.

On an \(ij\) plaquette with four spins \(A,B,C,D\), the specified bond
directions satisfy
\[
 U^2=V^2=2(1-P),\qquad
 UV=2(\sigma_B\sigma_C-\sigma_A\sigma_D).
\]
Reflection in the plane normal to \(e_i\) through the true plaquette
center fixes \(U\), reverses \(V\), and maps the original lattice onto
itself. The other coordinate reflection reverses \(U\) and fixes \(V\).
Thus their means and \(\mu UV\) vanish. The mixed normalized derivative
is exactly \(\mu(UVF)\), giving BW8 with factor \(\beta/4\).

For arbitrary distinct edges, the general normalized mixed derivative
is the cumulant of \(F,\tau_e,\tau_f\). Expanding it gives
\[
 \partial_e\partial_f\mu_KF|_\beta
 =\operatorname{Cov}(\tau_e\tau_f,F)
   -\mu\tau_e\,\operatorname{Cov}(\tau_f,F)
   -\mu\tau_f\,\operatorname{Cov}(\tau_e,F).
\]
This proves BW9 with the displayed signs. The shared-vertex product
identity does not justify dropping the two first-derivative terms.

## 3. Finite symmetric and four-quadrant formulas

The diagonal variable has values \(0,\pm2\). Reflection makes the
nonzero signs equiprobable, and
\(\mu(U^2/4)=(1-G(2e_i))/2=p_d\). Its partition function is therefore
\(Z_d(s)=1+p_d(\cosh2s-1)\). Averaging its two equal-denominator
normalized responses yields
\[
 \frac{\mu_{i,s}F+\mu_{i,-s}F}{2}
  =\frac{\mu F+(\cosh2s-1)\mu(Q^0_{ii}F)/\beta}{Z_d(s)} .
\]
Subtracting \(\mu F\) leaves exactly BW11. There is no Taylor
approximation at this stage.

For the plaquette, \(P=1\) forces \(U=V=0\). If \(P=-1\), the two
independent spatial reflections make the four pairs of signs
\((U/2,V/2)\) equiprobable. Thus
\[
 Z_o(s,t)=1+p_o(\cosh2s\cosh2t-1)
\]
is common to all four signed parameter choices. In their signed
sum the exponential becomes \(\sinh(sU)\sinh(tV)\).
Since \(\sinh(sU)=U\sinh(2s)/2\),
\[
 \mathcal D(F)
   =\frac{\sinh2s\,\sinh2t}{4Z_o(s,t)}\mu(UVF)
   =\frac{\sinh2s\,\sinh2t}{\beta Z_o(s,t)}
                                               \mu(Q^0_{ij}F).
\]
This independently confirms BW14, its quarter factor in BW13, and
the local normalization retained in the conversion factor.
The functional is signed, although each entering spin law has
positive NN couplings. No annealed interpretation is imposed on it.

For BW15, the conditional law of a single spin has each sign
probability between \(p_*=(1+e^{12\beta})^{-1}\) and \(1-p_*\).
After conditioning all other spins, exactly one value of a selected
spin produces either \(A\ne B\) for the diagonal endpoints or
plaquette product \(P=-1\). The displayed bounds on both \(p_d,p_o\)
follow. In particular, no critical non-Gaussian amplitude is needed
to keep \(Z_d,Z_o\) nonsingular.

Finally, the diagonal vacuum terms sum to
\(q_d\sum_iE_{ii}(ax)=0\) at each vertex, while the off-diagonal
vacuum mean is already zero. BW17 therefore reproduces exactly
\(\mu[T_a^0(E)F]\), with its actual centers and symmetric-entry
factor. A separate modified law is used for each local response;
the theorem does not substitute one simultaneous dense deformation.

## 4. Composite source cumulants versus individual spin fusion

At zero source, spin reversal kills every covariance between the
even bond directions and the odd fields \(X,Y\). Together with the
reflection zero means, the fourth cumulant becomes
\(\mu(UVXY)-\mu(UV)\mu(XY)\); for the repeated direction it becomes
\(\mu(U^2XY)-\mu(U^2)\mu(XY)\). This establishes both lines of BW20.

These are cumulants with composite arguments. Expanding \(U,V\)
into individual spins leaves the ordinary spin Wick cross pairings.
BW21 keeps them, and only the already proved WM raw compact
estimate removes them in BW22. The reviewer confirmed that BW does
not treat a finite difference of logarithms as the finite difference
of normalized expectations, and does not misidentify the two
notions of connectedness.

The earlier WM statement was already fully reviewed in batch 09.
In this review the necessary WM2--WM7 original-mesh box proof was
reread directly in full, and WM17--WM20 were also reread in full
to check the already reviewed interface as used. WM21 is the
separate conditional Ward hypothesis, not a paid input. This is
not a claim that the entire
previous batch was newly reviewed.

## 5. The new changed-law estimate

### Positive polynomial ratio

For a finite zero-field ferromagnetic graph, the high-temperature
numerator and denominator in BW23 are polynomials with nonnegative
coefficients and are separately affine in each \(t_e=\tanh K_e\).
Changing one positive \(t\) to \(t'\) changes each polynomial by a
factor in \([\min(1,t'/t),\max(1,t'/t)]\). Their quotient is therefore
bounded by \(\max(t'/t,t/t')\), not its square. Iterating gives BW24.
The zero-numerator case depends only on whether an allowed parity
subgraph exists and is independent of the positive weights.

The logarithmic derivative \(2/\sinh(2k)\) bounds each factor by the
exponential of \(d_\kappa|K_e-L_e|\) when both couplings are at
least \(\kappa\). In the stated infinite lattice setup, the reference
\(\beta\) also satisfies \(\beta\ge\kappa\), because all finitely
modified coupling fields equal \(\beta\) on the remaining edges.
Thus the use of \(\beta\) in BW25 is within that bound.

The outer-box limit is legitimate as in BW2. In particular, no
translation invariance is attributed to the changed law: only the
reference two-point function on the right is written as \(G(y-r)\).

### Current covariance and repeated sites

The reviewer reread the full finite-current derivation M10--M13 in
[moment-transfer.md](moment-transfer.md), including its labeled-path
switch and collision cases. For the lower bound in BW26, take
\(A=\{r,s\}\triangle\{y,z\}\) in M11 and switch the \(r,s\) pair.
The resulting product \(Z_{\{r,s\}}Z_{\{y,z\}}\) is at most
\(Z_AZ_\varnothing\), by removing an event indicator.
For the upper bound use the four-label pairing inequality and
subtract \(G_K(r,s)G_K(y,z)\). This gives the two remaining cross
pairings. The argument works for \(y=z\), coincidences with an edge
endpoint, and inhomogeneous positive \(K\). There is no separated-
source restriction hidden in BW26.

### Smearing and integration

WM5 bounds a reference \(G\)-mass in every translated lattice box
at the same mesh by \(\mathfrak M a^3/b_a^2\).
Together with BW25 and the cube-majorant sum for \(|f|\), it gives
the stated changed-law attachment bound
\[
 |b_a|\sum_yG_K(r,y)|f(ay)|
 \le e^{d_\kappa\|K-\beta\|_1}
                      \mathfrak M(a^3/|b_a|)\mathcal W(|f|).
\]
The use of \(|f|\) needs only its finite majorant, not smoothness
at its zeros. The source derivative observation differentiates
the sampled source, not the microscopic changed-law correlation.

Along \(J(\theta)=L+\theta(K-L)\), the total distance from \(\beta\)
is at most \(V_*\), and all couplings remain positive. Multiplying
the two attachment bounds and summing the absolute edge coefficients
gives
\[
 2\|K-L\|_1e^{2d_\kappa V_*}\mathfrak M^2
          (a^6/b_a^2)\mathcal W(|f|)\mathcal W(|g|).
\]
Integrating proves BW1 and BW28. At fixed mesh the differentiated
Schwartz sums converge absolutely, so this integration does not
hide an interchange of a critical limit and a derivative.

For the target \(b_a=ca^{3-\Delta}\), the factor is
\(c^{-2}a^{2\Delta}\). The estimates are uniform in the number and
positions of changed edges only with the stated total
\(\ell^1\) budget. The exponential comparison factor makes clear
why a bounded individual-edge perturbation is insufficient for a
dense change of order \(a^{-3}\) in total size.

## 6. Scope verdict and unclosed quantities

All BW1--BW30 statements pass within their explicit hypotheses.
The new paid estimate is the genuine finite-total-metric two-leg
budget; the finite deterministic response formulas are exact.
The absolute raw sum of local \(a^{2\Delta}\) terms is
\(a^{2\Delta-3}\), so it cannot prove Ward vanishing or a nonzero
Ward amplitude. The finite conversion factors are not \(Z_T\).

The original one-bump premise is still a premise. An arbitrary
nonnegative bump is transferred only on the sufficiently small
part of its original mesh set, as the manuscript states. No
additional meshes, unknown field limit, non-Gaussian lower bound,
continuum rotation, or SCT tail estimate enters the proof.

No numerical check was necessary for this review; the finite algebra,
positive-polynomial bound, switching inequality, mesh power, and all
normalizations were directly reconstructed. No old checker was run
again. The author may change only the status/provenance to record
this review unless a later independent result requires a separately
marked mathematical revision.
