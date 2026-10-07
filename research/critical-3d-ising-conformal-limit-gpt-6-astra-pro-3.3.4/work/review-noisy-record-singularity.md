# Independent review of the noisy-record singularity calibration

Date: 2026-10-07, batch 10. Reviewer: root, not the author of NS. **Verdict: PASS for NS1–NS10.** The entire [noisy-record-singularity.md](noisy-record-singularity.md) was read and its operator, Gaussian and separating-event arguments independently reconstructed. No required mathematical edit was found.

## 1. Frozen object and precise scope

The reviewed candidate has 8,323 bytes, 102 newline characters, SHA-256 `326eb9ef4c681635dc9518ca63e08cceafa83ca6b562a857325fe1cb863b6b61`, Git blob `3f15102529d4061ce1fbdd1fee5863d74f6a8038`.

Its signal is a deliberately chosen Gaussian linear family whose covariance is the compactly weighted planar Riesz operator. The theorem compares that full Gaussian signal-plus-white-noise record with pure white noise. It does not assert singularity of either actual Ising observation experiment, construct an Ising posterior, or deduce anything about the Gaussianity of a critical magnetic limit.

No Gaussian-measure equivalence theorem is imported. The proof below verifies directly the one sufficient singularity criterion needed here. Basic Hilbert-space compact spectral decomposition, Gaussian integration and the first Borel–Cantelli lemma are the only general functional-analytic/probabilistic tools.

## 2. Bounded positive compact covariance, without a Hilbert–Schmidt shortcut

Work in the real Hilbert space \(L^2(E,dx)\), \(E=\{\rho>0\}\), so the kernel-basis products in NS use real orthonormal bases. The set \(E\) is bounded and open. Since \(p<2\),
\[
\sup_x\int_E|x-y|^{-p}\,dy<\infty.
\]
Multiplication by bounded \(\sqrt\rho\) and Schur's test prove boundedness. Symmetry proves self-adjointness.

The Gaussian mixture in NS2 has the correct Gamma factor. For any signed \(f\), the absolute double integral against \(\sqrt{\rho(x)}|f(x)|\sqrt{\rho(y)}|f(y)|\) is finite by the same Schur bound. Thus Fubini may be used before taking the positive Gaussian-kernel quadratic form. This gives positivity without requiring the singular kernel to be square integrable.

Removing a strip \(|x-y|<\varepsilon\) costs at most
\(C\varepsilon^{2-p}\) in both Schur row and column integrals. The retained kernel is bounded on a set of finite measure, hence is Hilbert–Schmidt. Its operator-norm convergence to \(K\) proves compactness.

For the opposite assertion, choose a positive-weight ball and a smaller inner ball. For each inner \(x\), integration over small \(y-x\) gives
\[
\int_0^\varepsilon r^{1-2p}\,dr=\infty
\]
precisely when \(p\ge1\), logarithmically at the endpoint. Hence the actual locally integrable kernel is not in \(L^2(E\times E)\).

The manuscript correctly justifies why this also rules out a Hilbert–Schmidt operator. If \(K\) were Hilbert–Schmidt, the kernels
\[
L_m(x,y)=\sum_{j\le m}(Kf_j)(x)f_j(y)
\]
would be Cauchy in \(L^2\), because orthogonality in the \(y\)-variable makes their squared difference equal to the corresponding sum of \(\|Kf_j\|^2\). The limit represents \(K\): its integral operator agrees on basis vectors and then on all of \(L^2\) by boundedness. Product compact smooth tests identify this limit with the given kernel as a locally integrable distribution, hence almost everywhere. This contradicts the divergence just proved. A non-square-integrable expression is not merely being assumed to imply a non-Hilbert–Schmidt operator.

Compact positivity therefore gives positive eigenvalues \(\lambda_j\to0\) with \(\sum_j\lambda_j^2=\infty\). A possible zero eigenspace has no effect. The non-Hilbert–Schmidt condition also guarantees infinitely many positive eigenvalues.

## 3. The generalized record and its measurable coordinates

The displayed series for \(T(f)\) converges in mean square, since
\[
\sum_j\lambda_j|\langle f,e_j\rangle|^2
=\langle f,Kf\rangle\le\|K\|\|f\|^2.
\]
An independent basis construction defines the white isonormal family. Neither is asserted to be a random vector with finite \(L^2(E)\) norm; that would be inappropriate for white noise.

Both record laws are placed on the same countable dense collection of tests. To recover an eigenvector coordinate, choose approximants with summable squared \(L^2\) errors. Under either bounded covariance, Chebyshev's inequality and Borel–Cantelli give almost-sure convergence along these approximants. Defining the coordinate by that measurable limit, with any value on the common exceptional set, produces the same measurable map under both laws. A countable union handles every eigenvector at once.

Smooth compact functions are dense in \(L^2(E)\). Their weighted-space inverse images divide by \(\sqrt\rho\), which is smooth and positive on each individual compact support. No lower bound for \(\rho\) at the boundary of its support is needed. This verifies that the chosen measurable subrecord can be recovered from the admissible smooth testing family.

On its eigenvector coordinates, the normalized signal-plus-noise record has independent centered Gaussian coordinates with variances \(1+\alpha\lambda_j\), while the white record has variance one. Independence follows from joint Gaussianity and diagonal covariance. A separating event for this subrecord suffices for the full countably tested record.

## 4. Affinity, constants and the separating event

For centered one-dimensional Gaussian laws of variances \(1\) and \(1+s\), direct integration gives affinity
\[
h(s)=\left(\frac{2\sqrt{1+s}}{2+s}\right)^{1/2}.
\]
Differentiating its logarithm gives
\[
-\frac{d}{ds}\log h(s)
=\frac{s}{8(1+s/2)(1+s)}.
\]
For \(0\le s\le1\), the denominator is at most \(24\), so integration from zero yields \(-\log h(s)\ge s^2/48\). This checks the factor, sign and endpoint in NS8.

Every fixed \(\alpha>0\) has \(\alpha\lambda_j\le1\) eventually. Consequently the product affinities \(H_m\) tend to zero, because their negative logarithms dominate a divergent tail of \(\alpha^2\sum_j\lambda_j^2/48\).

Let \(A_m=\{q_m\ge p_m\}\). The errors are correctly oriented: this event favors the signal law \(Q\), so the white error is \(P(A_m)\) and the signal error is \(Q(A_m^c)\). Their sum equals \(\int\min(p_m,q_m)\), bounded above by the affinity. Choose \(m_k\) with \(H_{m_k}\le2^{-k}\). The first Borel–Cantelli lemma gives \(P(\limsup A_{m_k})=0\) and \(Q(\liminf A_{m_k})=1\). Since \(\liminf A\subset\limsup A\), the single event \(\liminf A_{m_k}\) has probabilities zero and one. No independence of these events or unproved infinite-product equivalence criterion is needed.

Thus the two full record laws are mutually singular for every fixed positive strength. This is compatible with a small operator norm \(\|\alpha K\|\), convergence of every fixed finite coordinate collection after the same normalization, and the regular bounded resolvent used in WT.

## 5. What is excluded and what remains available

A full signal-record density relative to white noise cannot exist in this calibration. In particular, its finite-coordinate likelihood ratios cannot converge in \(L^1(P)\) to a full-record density. Such an \(L^1\) limit would identify the full law on every cylinder and then on the generated sigma algebra, contradicting the separating event.

The conclusion excludes a proof step that assumes this absolute continuity or a full-record likelihood expansion without further conditions. It does not exclude differentiation of one prediction functional, estimates involving finitely many tested moments, the microscopic finite-record Bayes identities in WT, or a full posterior argument based on a different method. It also does not show that the Bernoulli and Gaussian observations in SO are mutually singular with one another.

The range \(1\le p<2\) has two separate dimensional reasons: \(p<2\) makes the planar kernel locally integrable and the Schur operator compact by truncation; \(p\ge1\) makes its square nonintegrable. For \(0<p<1\), this proof supplies no singularity statement. For \(p\ge2\), it does not define the same unrenormalized operator. No two-dimensional topological current argument is invoked.

The proof is analytic and self-contained at these stated inputs. Additional numerical checks would not verify its infinite-mode conclusion and were not added. NS1–NS10 are approved as a bounded failure record for a full-record likelihood method, with the actual Ising information problem left open.

