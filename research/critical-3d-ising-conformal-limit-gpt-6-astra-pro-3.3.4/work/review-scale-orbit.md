# Independent review of the scale orbit

Date: 2026-10-07. Reviewer: root branch, independently of the author. Reviewed [scale-orbit.md](scale-orbit.md) in full.

**Verdict: pass after two quantifier clarifications.** The actual box norm is recoverable from the field law; one field subsequence determines its entire fixed-ratio orbit without further extraction. The resulting normalization relation has a changing base law. Covariance uniqueness is an additional hypothesis, and pure-power amplitude convergence is a further independent hypothesis.

## 1. Elementary norm and shell control

For \(N\ge M\), the termwise inequality
\((N-a)_+\ge(N/M)(M-a)_+\) is correct both for \(a<M\) and for \(a\ge M\). Multiplying in the \(d\) coordinates and summing against \(G\ge0\) gives
\(\Gamma_N/\Gamma_M\ge(N/M)^{d/2}\).

The upper bound for noninteger scale ratios uses an integer covering and nesting. It does not infer monotonicity of all box-average variances from integer tiling. The displacement overlap and \(\Gamma_{2N}\le2^d\Gamma_N\) give
\[
4^{-d}N^d\chi_N\le\Gamma_N^2\le N^d\chi_N,
\quad
\max_{x\in Q_N}\sum_{y\in Q_N}G(y-x)
\le4^d\Gamma_N^2/N^d.
\]
In the difference \(Q_N^2\setminus Q_M^2\), at least one endpoint lies in the shell. Counting the two choices bounds the variance difference by twice the shell cardinality times the last endpoint bound. This proves the uniform near-ratio continuity. For \(s,t\) in a compact subset of \((0,\infty)\), the norm ratios are uniformly bounded above and away from zero, so their squared-difference estimate gives the stated \(C(|s-t|+L^{-1})\) modulus.

A shell spin sum itself has squared \(L^2\) norm of order at most its volume fraction. This is distinct from the \(O(|N-M|/L)\) change of the norm ratio; the proof uses the correct squared quantities.

## 2. Recovering the sharp box from a distributional limit

The indicators \(q_t\) are not Schwartz tests. The manuscript appropriately uses a smooth boundary approximation whose exceptional set has
\(O(\epsilon L^d+L^{d-1})\) lattice points. Enclose it in a translate of a box of side comparable to \(L\); the endpoint estimate yields normalized squared \(L^2\) error \(C(\epsilon+L^{-1})\).

For two smooth approximants, pass their second moments along the field-law subsequence before removing the smoothing. This defines a canonical \(L^2(P)\) box variable, independent of the approximant. Uniform bounds for the approximate box variables justify the convergence of their variances by the triangle inequality for \(L^2\) norms.

The exact lattice count for \([0,t)^d\) is \(\lceil tL\rceil^d\). The manuscript uses this ceiling, then removes its at-most-one difference from the floor by shell continuity. Thus
\[
\Gamma_{\lfloor tL_j\rfloor}/\Gamma_{L_j}
\to r_P(t)=\sqrt{\mathbb E_P X(q_t)^2}
\]
for every \(t>0\). A finite-net argument with the common modulus makes this convergence locally uniform. No countable diagonal extraction remains hidden.

## 3. Field topology, joint orbit, and the base point

On the oscillator Hilbert scale \(E=H^{-6}\), dilation of Schwartz functions has a locally uniform \(H^6\) bound. Expanding \(H^6\) and applying the Hermite ladder identities controls all monomials \(x^\alpha\partial^\beta\) of total degree at most twelve. Duality gives locally bounded operators \(D_t\) on \(E\). Strong continuity on a dense finite-Hermite family and the common bound prove joint continuity in \((t,u)\).

The precise lattice identity is
\[
\Psi_N=(\Gamma_L/\Gamma_N)D_{N/L}\Psi_L.
\]
Its direction was independently checked by evaluating a test: \(D_{N/L}\Psi_L(f)=\Gamma_L^{-1}\sum_x\sigma_x f(x/N)\). It produces the claimed joint vector at any finite list of ratios. All entries use the same limiting field, not independent copies. Varying tests from rounding converge in Schwartz space, and the uniform higher moments justify the mixed-moment passage.

The set of all subsequential field laws is a nonempty compact subset of \(\mathcal P(E)\) by the previously proved uniform tightness. Smooth covariance convergence and the common shell approximation make \(r_P(t)\) continuous in both variables. The resulting maps \(R_t\) are continuous and preserve this compact set.

The sharp-box relation under dilation gives
\[
r_P(st)=r_P(t)r_{R_tP}(s).
\]
Replacing the second factor by \(r_P(s)\) would require an additional invariance statement. The manuscript retains the changing base point and obtains the group law and inverses correctly.

## 4. Conditional exponent conclusions

ADC v4 Theorem 5.6 and Corollary 5.8 were checked against the original scope. They provide
\[
cL\le\chi_L\le CL^2,\quad
cL^4\le\Gamma_L^2\le CL^5,\quad
\Gamma_N/\Gamma_M\le C(N/M)^{5/2}.
\]
These are conservative source inputs; no unreviewed stronger peer susceptibility result is silently used.

At one fixed law under all normalized dilations, continuity gives \(r_P(t)=t^h\). The relative bounds valid for all \(t\ge1\) give only \(3/2\le h\le5/2\). The global absolute lower bound for \(\Gamma_L\) cannot be divided by the same lower bound at the denominator.

If every limiting covariance agrees, all \(r_P\)'s agree. The cocycle then becomes a continuous multiplicative function, and the uniqueness of every subsequential ratio limit proves full-sequence regular variation. In this stronger setting, iterating an eventual fixed-integer-ratio estimate from one large starting scale is legitimate. Comparison with the absolute \(L^2\) lower and \(L^{5/2}\) upper bounds gives \(2\le h\le5/2\). The manuscript correctly leaves both strict endpoints open.

The remaining factor \(\ell(L)=\Gamma_L/L^h\) is only slowly varying. Ratio convergence does not imply \(\ell(L)\to\gamma\in(0,\infty)\).

## 5. Realizable phase and amplitude obstructions

The Gaussian covariance is a positive mixture of the kernels \(e^{-s^2|x-y|^2}\); positivity of the weights establishes positive definiteness and pointwise nonnegativity. Normalizing \(G(0)=1\) is possible. Gaussian marginal tails and a summable lattice union bound give polynomial sample growth, sufficient to define the Schwartz sums.

For the periodic mixing weight, the change of variable \(v=s|x|\) gives the complex coefficient
\[
A_\omega=\int_0^\infty v^{p-1+i\omega}e^{-v^2}\,dv.
\]
The cube factor \(I_\omega\) is finite because \(p<3\). Their product is nonzero for a sufficiently small positive \(\omega\), by continuity at zero. The positive lower bound \(1-\epsilon\) on the original mixture weight ensures a uniformly positive normalization function \(B\).

The near-diagonal Riemann-sum error is bounded by
\(C\delta^{3-p}+CL^{p-3}\); this follows by summing the covariance envelope over displacement shells. It justifies the singular continuum kernel and the covariance convergence for each fixed phase. Every phase is reached by integer scales, for example the rounded exponential sequence inserted during review. Distinct phases have distinct normalized kernels because the constant, cosine and sine radial components are linearly independent. Hence the normalized dilation action has a genuine nonconstant circular orbit in this different Gaussian model.

For the slowly oscillating positive weight, \(a(v/L)/a(1/L)\to1\) for each fixed \(v>0\), with uniform positive upper and lower bounds. Dominated convergence and the same diagonal control give full normalized Gaussian-field convergence while \(\Gamma_L/L^{3-p/2}\) continues to oscillate. This is a probability-model example, not merely a free scalar normalizer. Neither Gaussian construction is presented as a nearest-neighbor Ising model or as having all of its native reflection/current structure.

The final scalar example has logarithmic slopes \(3/2\) on the sparse long intervals and \(9/4\) elsewhere. Since their accumulated length is \(O(\sqrt s)\), its global growth still lies between \(L^2\) and \(L^{5/2}\) eventually. At their centers, every fixed ratio stays inside a long flat-slope interval, giving the \(t^{3/2}\) local ratio. Its stated scope is only the displayed scalar estimates.

## 6. Changes made by review

Two phrases were corrected without altering the mathematics:

- “compact group-action space” was expressed unambiguously as a group action on a compact space; the acting positive-real group is not compact.
- The periodic example's moment convergence was restricted to each fixed-phase subsequence. An arbitrary oscillating-phase subsequence need not converge.

An explicit rounded exponential sequence was added to verify realizability of every phase. No unresolved proof objection remains after these clarifications. No numerical test is claimed to establish any of the missing target inputs.

