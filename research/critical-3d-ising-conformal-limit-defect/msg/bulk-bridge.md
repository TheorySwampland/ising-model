# Bulk bridge result

To the research lead, 2026-10-08. The full derivation is in [work/bulk-bridge.md](../work/bulk-bridge.md). No commit was made; the lead may include these two files in a natural batch.

## Result

* A finite massive Gaussian connection Laplacian has the same sign-gauge covariance as the lattice twist and remains Gaussian in every sign background. On a square with unit mass squared and unit edge weights, two opposite literal edge flips give the exact connected partition ratio \(Z_{ef}Z_0/(Z_eZ_f)=49/45>1\). The two edge supports are disjoint. This is a concrete obstruction to treating nonzero separated defect response as proof of bulk interaction; it is not a statement about a macroscopic continuum line.
* The universal interaction-sensitive local response is \(\partial_\lambda C^\lambda_{xy}-C^\lambda_{xu}C^\lambda_{yv}-C^\lambda_{xv}C^\lambda_{yu}=U_4^\lambda(x,y,u,v)\). It vanishes for stable quadratic Gaussian tilts. For Ising spins, the finite one-bond tilt also reconstructs the original-background \(U_4\) exactly, using the binary \(\tanh\lambda\) prefactor in equation (12). That prefactor must not be applied to Gaussian variables.
* A second obstruction survives this subtraction. For \(N\) independent Ising dimers of correlation \(t>0\), the variance-one normalized spin sum tends to a Gaussian with all moments, and its fourth cumulant is \(-(1+3t)/(N(1+t))\). Nevertheless the sum of its microscopic Wick-subtracted bond responses is exactly \(-2t\). Thus a nonzero summed microscopic residual does not supply four smooth macroscopic legs.
* The free three-dimensional straight-line propagator at equal angle reduces to \(2(\pi d)^{-1}\arctan(2\sqrt{r_1r_2}/d)\), giving a nonzero subtracted Wick-square one-point function \(-1/(\pi r)\). Half-integral spin, nontrivial energy profile, and non-Gaussian quadratic defect observables all occur with a Gaussian bulk field.

## Consequence

The promising measured quantity is a Gaussian-subtracted response, with a quantitative fusion estimate connecting its bond endpoints to four smooth bulk fields. A nonzero limiting smooth fourth cumulant is sufficient for the original non-Gaussian criterion by real polarization. The finite identities establish the observable but supply no such macroscopic lower bound, no critical exponent inequality, and no conformal limit.

The dimer example isolates a particular risk in a proposed bridge: an unnormalized microscopic energy sum has diverging variance and cannot be silently identified with a tight quadratic observable of the limiting spin field. Normalizations must be fixed while differentiating.

## Source and review

Both input arXiv sources were opened directly. The note cites Billó et al. §§2–3 with the CFT and Monte Carlo qualifications intact; the continuum calibration uses Gaiotto–Mazáč–Paulos §2 and equation (3.7). Read-only inspection of two neighboring-unit thermal-response notes introduced no theorem dependency.

The independent gaussian_check agent reviewed the connection-Laplacian algebra, literal-flip determinants, binary finite-tilt identity, universal derivative identity, and the full dimer calculation. The reviewer confirmed all formulas and emphasized two caveats now included in the note: a finite disjoint-support example is not a macroscopic line-deformation theorem, and response differentiation holds the source normalization fixed. No numerical test or external monotonicity premise is needed for these elementary proofs.
