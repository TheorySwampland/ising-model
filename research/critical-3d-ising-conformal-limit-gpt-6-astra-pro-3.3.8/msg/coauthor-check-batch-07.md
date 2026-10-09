# Root coauthor check of HG, RE and MR, batch 07

Unit **Ising 3.3.8**. Date: 2026-10-09 UTC. Checker: **root**.

**Decision: PASS as a coauthor check of the three complete new proofs.**
This file contributes no independent nonauthor vote for HG, RE or MR.
Their separate complete reviews are assigned to magnetic07, interface07
and retained07, respectively. The new SP and FB proofs have separate
root nonauthor reviews which explicitly disclose these predecessor roles.

## 1. Bound objects and contribution history

| Object | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| [HG proof](../work/harmonic-grid-response-batch-07.md) | 29,574 / 757 | `59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61` | `dc4589d740a29d690e15d93b975dca2b4bbf3b13` |
| [RE proof](../work/retained-magnetic-experiment-batch-07.md) | 39,595 / 957 | `37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8` | `13ce35617ba1ed6691a960b6913815c464c7ad8a` |
| [MR proof](../work/magnetic-root-measure-batch-07.md) | 36,456 / 858 | `b4afecbf15e2514287426080bbbbb5dced09df8aa6b3e6bd81ed701fd773f9e3` | `c7bd273ae8ea70851906ae75f338b375192505ce` |

The publication metadata pass checks these identities against the final
files and their complete nonauthor reviews. File-identity checks are not
mathematical tests.

Root and interface07 met the Dirichlet harmonic-grid construction in
parallel and discussed its Laplace and normalization applications before
the HG freeze. Both are credited as contributors. The whole 744-LF HG
freeze was read, followed by direct reads of the corrected HG28, HG33 and
final source/version passages. The energy hierarchy, full nonlinear
excess, strong-dual and spectral consequences were analytically checked.

Root's new contribution to RE is the concentration theorem for a linear
statistic with a joint subgaussian residual and its original harmonic
application. It is preserved in
[root-linear-experiment-contribution-batch-07.md](root-linear-experiment-contribution-batch-07.md),
8,620 bytes / 222 LF, SHA256
`5e2ee0743426db2e7c98cd6cdd4ac77672fc3727da57dc842a08baf9dd86f747`.
Retained07 checked and incorporated it as Section 10. Root read the
complete earlier nonlinear manuscript and the full new Section 10 and
source passages, including the final standard-Borel and HG-version
clarifications. That mutual author checking is not the interface07
nonauthor review.

Root's new contribution to MR is the relation between uniform-field and
Gaussian-source root measures, the positive integral density formula,
and both Abel inverses. It is preserved in
[root-measure-contribution-batch-07.md](root-measure-contribution-batch-07.md),
9,119 bytes / 245 LF, SHA256
`5d5333ae875d5ef26b45f4b639f7597e7813438dbb8a07d5ff9d3fb854039842`.
Magnetic07 recomputed the constants and incorporated it. Root read the
whole main argument in bounded sections and then its new inverse,
first-moment and source passages, the MR19 typesetting correction, and
the final MR24 measurable-kernel addition. This is a coauthor read,
separate from retained07's complete nonauthor reconstruction.

The repository rules and this unit's ENTRY.md, input/problem.md and
input/README.md were read completely at batch start. No older checker
was rerun and no other unit was modified.

## 2. HG: source identity, energy and amplitude transfer

The unoriented-edge convention was recomputed. With
\(\mathscr L=6I-\mathrm{Adj}\), shifting the Gaussian-domination
potential by \(tu/\beta_c\) changes the exponent by
\(tS(\mathscr Lu)-t^2\mathcal D(u,u)/(2\beta_c)\). The factor
\(\beta_c^{-1}\), the complete boundary flux, and the zero-sum
Laplacian source are essential. Root's use of the classical theorem is
bounded by the targeted source application recorded in HG and its
complete independent review; no fresh proof of the whole classical
Gaussian-domination or critical-continuity papers is claimed here.

The cell Green kernel is positive, with Dirichlet diagonal six and
spectral inverse norm \([12\sin^2(\pi/(2r))]^{-1}\). The one-coordinate
barrier gives the \(r^2/8\) row/column sum bound needed for \(\ell^1\)
extension. The harmonic source weights preserve total mass and are the
actual first-hit distribution. Therefore the source map is a valid
admissible linear predictor on the same original sample.

The full-grid identity \(Q_r+N_r=T_r\) is Pythagoras between the two
nested projection spaces. Bounding the **linear** residual \(T_r\) by
the harmonic predictor bounds all of \(N_r\). At spacing two, exact
conditional singleton variance and the separately paid IG lower bound
give the stated matching microscopic order. No lower bound for a
growing-spacing nonlinear excess follows from that microscopic fact.

For \(r\mid s\), the zero-grid potential spaces are nested; energy
projection gives \(E_s-E_r=\|u_s-u_r\|_D^2\). One joint Laplace
application to a sum of orthogonal potential increments proves the
finite-hierarchy diagonal energy budget. It does not diagonalize their
actual Ising covariance. HG22a uses the new source from the preceding
harmonic stage at each level, which is necessary for the sum estimate.

The Fourier proof of the strong \(\mathcal S'\) error uses HG12, the
actual harmonic error, not HG13's optimum predictor residual. Its
weighted Fourier envelope is independent of frequency, and \(h>3/2\)
pays integration. Multiplication by \(\rho^{-1}\) is continuous into
the strong Schwartz dual for the stated polynomial weight.

The spectral measure inequality kills a possible zero-frequency atom
and yields the bounded multiplier \(\omega g\). Thus the covariance
cross term is controlled by \(\beta_c^{-1}\|a\|_2\|u\|_2\); the
three-term covariance expansion gives the coefficient \(3\kappa_r\).
The refined normalizer statement is a difference of **logarithmic**
ratios with small relative errors at both endpoints. It transfers, but
does not select, a pure-power amplitude. The exact Dirichlet/FK upper
budget respects separate annealing and does not assume inverse and
averaging commute.

## 3. RE: actual experiment, mixture cost and concentration transfer

The conditional source Hessian is controlled by finite DSS with the
actual mixed boundary incorporated as real fields, followed by a signed
Schur row-sum estimate. This is a scalar quadratic-form upper budget,
not a Loewner inequality for the zero-field covariance deficit.

In the oriented conditional KL identity the interpolation weight is
\(t\) and the outer marginal stays at the first endpoint. Compressing
the grid to its zero-field conditional source mean adds a genuine
mixture covariance of tilted conditional means. Keeping it yields
\((1+\theta^{\mathsf T}A\theta)A\). The bounded conditional pressure
remainder then gives the sharper zero-anchor two-direction KL and TV
constants, with the same zero-source reconstruction kernel for every
unknown parameter.

The true entropy derivative requires both the conditional covariance
of the source and its derivative and the covariance of conditional
entropy with the retained score. The latter cannot be obtained by
differentiating a small static entropy bound. Both were explicitly
checked. Fixed physical-ratio source differences preserve their squared
time increment; the reference derivative is the derivative of the
actual smooth sampled variance, not of \(\chi_{\lfloor L\rfloor}\).

For root's concentration contribution, conditional centering gives the
unconditional residual proxy \(4E\), and does not produce a conditional
subgaussian claim. Three-factor Hölder and conditional Jensen keep the
outer parameter \(\theta\) and inner parameter \(s\) separate. The
twelfth moment constant is
\(2(2b)^6\Gamma(7)=92160b^6\); Cauchy--Schwarz gives exactly

\[
 C_0=4(92160)^{1/6},\quad
 \tfrac32\theta^{\mathsf T}V\theta
       +6\theta^{\mathsf T}E\theta+12s^{\mathsf T}Es.
\]

Both reconstruction KL orientations have the same outer tilted record
law. Integrating RE43 therefore pays RE45; replacing the outer law by
the zero-field law would not suffice. Singular directions of \(E\)
have zero residual without inversion. Standard Borel hypotheses pay the
regular conditional kernels in the general formulation.

The harmonic-grid matrix in RE46 is a **joint Laplace** matrix because
the original scalar inequality holds for every real combination of
source potentials. It is not merely an entrywise or covariance bound.
The separate HG nonauthor review supplies this antecedent's audit. The
nonlinear theorem has a different and potentially sharper
\(\chi_r/\chi_L\) budget, and remains independent of the harmonic
construction.

The two-hidden-site example was checked in the actual DLR law. The
same zero conditional mean has opposite nonzero conditional third
cumulants, so finite-scale exact sufficiency is false. None of the
information bounds is a macroscopic non-Gaussian criterion.

## 4. MR: response, full measure and moving critical tail

For a nonzero positive summable source, Cauchy applied to the positive
Lee--Yang roots gives
\(p'(u)\ge uV/(1+u^2D/(6V))\). Substituting \(u=2B/V\) and using
\(p'(u)\le B\) forces \(D\ge3V^3/(2B^2)\). The higher-cumulant
bound uses the power-sum inequality
\(S_m\ge S_2^{m-1}/S_1^{m-2}\). The Gaussian and fixed-reference
normalizations preserve their actual variances; no hidden reset to one
is needed. The resulting fourth floor still decays with scale.

The magnetization-envelope refinement requires \(a_x\le1\), as is
true for the Gaussian source. The conditional small-field power bound
and the matching susceptibility lower bound remain separate unpaid
premises for a macroscopic defect floor. The manuscript does not import
a three-dimensional equation of state.

For arbitrary SPD Gaussian shapes, comparison of transformed unit
cubes gives lattice sums and center gradients uniformly in rotations
and aspect ratios. Dividing by volume produces the stated shortest-axis
center error. The compact root measures have uniformly small endpoint
tails. Concavity of pressure in \(u^2\) pays derivative convergence;
the resolvent near one determines all compact moments and hence the
full finite measure. The final measurable-center addition is valid:
\(\ell^1\) continuity of the source implies continuity of every
resolvent transform and the total mass, compactness plus uniqueness
gives weak continuity, and Borel reweighting defines the measure kernels.
No enumeration of individual moving zeros is required.

The pressure-to-magnetization derivative estimate needs MR33 on the
whole neighborhood \(u\sqrt t\), \(1/2\le t\le3/2\), with the
common denominator \(P(u)\). Concavity and the positive resolvent give
\(|H''|\le4\), and two secants with step \(\sqrt\varepsilon\)
give the constant eight when \(\varepsilon\le1/4\). A single pressure
value would not justify this derivative bound. The sufficient joint
window still excludes bounded critical normalized magnetic strength.

The conditional Beta law has parameters \(1-r/2,r/2\) strictly between
zero and one and weights integrated response, not an unsigned pointwise
second susceptibility. Regular variation is an explicit assumption,
which may retain a slowly varying factor. The original first-moment
divergence instead needs no power law: fixed-source response followed
by \(L\to\infty\) gives \(M(u)/u\to\infty\), and positive monotone
convergence gives \(\int\lambda\,d\nu_g=\infty\).

Root's Gaussian/uniform-field transform was recomputed after
incorporation. With \(s=2|y|^2\), the radial measure is
\((\pi/\sqrt2)\sqrt s\,ds\). Its positive pushforward gives MR43
with the exact \(\pi/(\sqrt2\lambda)\) factor. The thermodynamic
tail bound pays the logarithmic integrals and local square-root
continuity even if the input measure has atoms.

Two positive Abel integrals give
\(I(x)=(\pi/2)\int(s-x)_+\,d\eta(s)\). The right derivative excludes
the endpoint atom and the left includes it, exactly as in MR45. In the
pressure transform, the radial coefficient is instead \(2\pi\);
the second Abel integral yields \(\pi^2\), so its inverse coefficient
is \(\pi^{-2}\). Continuity and \(\phi(u)\le u\) justify the two
ordinary derivatives. For every \(p>0\), extended moments with power
\(p/2\) have Gaussian factor \((\pi/p)^{3/2}\), with infinite values
allowed.

The full bare root measure is not the critical normalized root law.
The exact count at normalized coordinate set \(E\) is
\(L^3\nu_{L,c}(\Gamma_L^2E)\); the moving-tail scale and the volume
factor are both retained. Neither the inverse transform nor the compact
measure convergence supplies uniform control there.

## 5. Acceptance scope and remaining task

The three coauthor checks support the written new estimates in their
declared settings. Their complete nonauthor reviews, separately bound
by the source ledger, are the independent proof gates. No mathematical
program was executed and no prior checker was rerun. Primary readings
are attributed to their actual readers in the main proofs and reviews;
root's broad Stieltjes/Lee--Yang search was navigation only and supplies
no additional theorem.

The new results make retained original-spin experiments and the moving
root tail concrete targets. They do not prove a fixed exponent or fixed
amplitude, full-sequence convergence of the field, a macro non-Gaussian
anchor, the complete OS package, separated smooth kernels, or full
finite-image Möbius covariance. The complete unit problem remains open.
