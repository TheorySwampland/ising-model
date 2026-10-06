# Review of the single-field connected response

Date: 2026-10-06. This is an independent mathematical review of [posterior-connected-response.md](posterior-connected-response.md), equations (1)–(8), including source contraction, repeated labels, the actual Gaussian channel, and the scope of the monotonicity counterexample. No numerical enumeration or commit was made.

**Verdict: pass.** The single-field bound holds on arbitrary finite zero-field pair-ferromagnetic graphs, including graphs with loops and hidden spins. Its extension to the critical free-state marginal with fixed finite source support is justified. The star example disproves unrestricted annealed monotonicity at finite Gaussian precision. Neither result resolves the simultaneous weak plane record or the spatial compactness criterion SC.

## Single-field identity and sign

Write \(t=\tanh h\), \(D=-U_4(x,i,j,v)\), and \(B=G(x,v)G(i,v)G(j,v)\ge0\). Zero-field spin-flip symmetry gives the normalized likelihood \(1+t\sigma_v\), unchanged pair moments, and single-spin means \(tG(\cdot,v)\). Direct cumulant expansion gives

\[
\kappa_{h\delta_v}(\sigma_x,\sigma_i,\sigma_j)
=-tD+2t^3B.
\]

For \(t\ge0\), the note correctly applies GHS to nonnegative fields and obtains a nonpositive third cumulant. The cited [Ding–Song–Sun Remark 1.4](https://arxiv.org/html/2107.09243v3#S1) confirms the relevant positive-field covariance monotonicity consequence. A negative single field is then handled by global spin flip; no GHS sign for an arbitrary mixture of positive and negative fields is assumed.

The inherited [pinned-GHS identity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/pinned-ghs-macroscopic-defect.md) supplies the equivalent check \(D\ge2B\): condition on \(\sigma_v=+1\), expand its third cumulant, and use the nonnegative fields induced at the neighbors of \(v\). Hence \(D-2t^2B\ge0\) and

\[
|\kappa_{h\delta_v}(\sigma_x,\sigma_i,\sigma_j)|
=|t|(D-2t^2B)\le |t|D.
\]

Repeated labels cause no sign exception. For example, a repeated spin in a third cumulant gives \(-2m_a\operatorname{Cov}(\sigma_a,\sigma_b)\), and a pinned argument is constant. The zero-field fourth identity \(U_4(a,a,b,c)=-2G(a,b)G(a,c)\) also handles every repeated-label pattern directly.

## Triangle estimate and source contraction

The minimum-pair estimate follows by bounding the probability in the [random-current identity, equation (3.11)](https://arxiv.org/html/1912.07973v4#S3.SS2), for each of the three pairings. It gives

\[
D\le2\min\{G(x,i)G(j,v),\ G(x,j)G(i,v),\ G(x,v)G(i,j)\}.
\]

Set \(P=G(x,i)G(x,j)G(i,j)\). GKS applied to \(\sigma_x\sigma_v\) and \(\sigma_i\sigma_v\), and to the two corresponding permutations, gives \(B^2\le P\). The product of the three entries in the minimum is \(PB\le P^{3/2}\). Their minimum is therefore at most \(P^{1/2}\). This proves the note's coefficient \(2|t|\). If \(P=0\), one entry of the minimum is already zero, so no division or continuity assumption is necessary.

For \(U=\sum_xb_x\sigma_x\), multilinearity, the triangle inequality, and weighted Cauchy–Schwarz give exactly

\[
\left(\sum_x|b_x|\sqrt{G(x,i)G(x,j)}\right)^2
\le\left(\sum_x|b_x|G(x,i)\right)
\left(\sum_x|b_x|G(x,j)\right)=F_iF_j.
\]

Thus equation (2) is valid for signed source coefficients without changing the original source. All labels, including \(v=x,i,j\), zero couplings, and \(h=0\), are covered. Fixed-support free-box passage uses convergence of finitely many bounded spin moments and does not require a volume-uniform rate. The separated-source plane normalization \(F_iF_j=O(a^p)\) is consistent with the preceding cavity note.

## Actual Gaussian channel

For \(Y=\sqrt{s}\sigma_v+Z\), the posterior field is \(H=\sqrt{s}Y\) and \(m_s=\tanh H\). In the equivalent observation process \(X_t=t\sigma_v+B_t\), scalar filtering gives \(dm_t=(1-m_t^2)dI_t\) and \(m_0=0\). Itô's identity proves

\[
\mathbb E m_s^2=\int_0^s\mathbb E(1-m_t^2)^2\,dt\le s.
\]

Consequently equation (6) is averaged under the true correlated-spin observation law, with constant \(4s\). It is not an independent-field or Gaussian-reference average. Its proof requires that this is the sole observation. An exterior record produces a different, generally asymmetric prior; neither the unchanged pair moments nor the likelihood \(1+t\sigma_v\) remains available there. The note correctly declines to sum separate single-channel experiments as a bound on one common posterior filtration.

## Finite-precision star counterexample

The filtering covariance equation gives

\[
dC_{Ui}=T_{Uij}\,dI_j-C_{Uj}C_{ij}\,ds_j.
\]

Applying Itô's formula to its square proves equation (7), including the drift coefficient \(2\). All spin observables here are bounded, so taking expectations is justified.

The star calculation and its finite-precision passage can be checked without interchanging a derivative and a singular observation limit. Choose \(0<a,b,\rho<1\), with \(\rho^2>1/3\). Observe only leaf \(k\) at precision \(S\), and define

\[
R_S=\tanh(S\sigma_k+\sqrt S Z).
\]

Before adding the hub channel, the hub mean is exactly \(m=\rho R_S\). Conditional independence of the two unobserved leaf branches yields the same covariance and cumulant formulas as in the note, now with \(v=1-\rho^2R_S^2\). Therefore the actual finite-\(S\) right derivative at \(s_j=0\) is

\[
\left.\frac{\partial}{\partial s_j}\mathbb E C_{Ui}^2\right|_{s_j=0}
=2a^2b^2\,\mathbb E\left[(1-\rho^2R_S^2)^2(3\rho^2R_S^2-1)\right].
\]

Using the same \((\sigma_k,Z)\) for all \(S\), one has \(R_S^2\to1\) almost surely. Bounded convergence sends this expression to the strictly positive value in equation (8). Hence it is positive for all sufficiently large finite \(S\), establishing a genuine Gaussian-observation counterexample with finite Ising couplings.

This construction has a large observation precision: with only channel \(k\) active, the observation covariance operator has norm \(S\). It does not refute a monotonicity estimate restricted to small operator norm, a collective weak-plane estimate, or SC. The note states those restrictions correctly. No substantive correction is required.
