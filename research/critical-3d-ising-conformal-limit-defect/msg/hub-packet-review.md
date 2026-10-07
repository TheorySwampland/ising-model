# Hub packet review

Review date: 2026-10-08. Independent targeted audit of [hub-current-bound.md](hub-current-bound.md), covering its finite arbitrary-hub inequality, positive source-mass budget, and strengthened critical envelope ceiling. These are the hub inputs of [packet-amplification-budget.md](../work/packet-amplification-budget.md).

**Verdict: passed.** The finite seed and the normalized \(O(a)\) ceiling are valid. No correction to the final strengthened argument is required.

The final canonical [packet-amplification-budget.md](../work/packet-amplification-budget.md) was then inspected specifically at (2)–(9) and (13a)–(17). Its positive-field proof summary correctly delegates the raw-moment coefficient identity to the complete replica proof. Its common-scale MMS comparison, six-pair contraction, variance normalization, unconditional standardized bound, and conditional absolute conclusion reproduce the passed argument without enlarging its scope. The already reviewed source-root proof and response-seed reduction were not audited again.

## Finite inequality

The Hadamard transform is orthogonal and maps the sixteen local replica states to the eight axis points and eight corners with coordinate product \(-1\). Its local monomial integral vanishes unless all four exponent parities agree; the all-even integral is nonnegative, while the all-odd integral is negative. Ferromagnetic couplings and arbitrary nonnegative site fields give nonnegative expansion coefficients. An insertion using each transformed coordinate once makes the total degree of each non-field coordinate odd, so every nonzero integrated term has an odd number of all-odd vertices. This proves the required nonpositive transformed expectation. Coincident marked sites cause no change to this parity argument.

The raw-moment coefficient identity was checked independently without rerunning the author's enumeration. If the field coordinate \(\alpha\) is placed at source \(i\), replica independence and orthogonality give

\[
E[\alpha_{x_i}\beta_{x_j}\gamma_{x_k}\delta_{x_\ell}]
=\frac14\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})
+m_i\kappa_3(\sigma_{x_j},\sigma_{x_k},\sigma_{x_\ell}).
\]

Averaging over the location of \(\alpha\) cancels all raw \(3+1\) and \(2+1+1\) partitions. The remaining expression is exactly one quarter of the raw fourth Wick difference plus twice the product of the means, as displayed in equation (6) of the audited note. This confirms both the coefficient and the distinction from the centered fourth cumulant at nonzero field.

A single field \(t\) at the hub leaves all even moments of the original zero-field model unchanged and gives \(m_i=\tanh(t)G(x_i,z)\). Taking \(t\to\infty\) proves

\[
-U_4(x_1,x_2,x_3,x_4)\ge2\prod_iG(x_i,z)
\]

for every hub, including a source site. The proof applies to finite zero-field ferromagnets; it asserts no corresponding signed-background inequality. Fixed-source bounds pass through free boxes using finite-spin moments. A finite hub maximum may be passed first, followed by increasing finite hub sets, so the infinite-lattice supremum needs no infinite-current argument.

## Geometric normalization

Choose a common integer \(R\asymp a^{-1}\) small enough that every fixed nonzero nonnegative test has a positive lower bound on a translated \(Q_R\). Their pairwise support separation is at least \(\delta R\). At most one source point of a tuple can be within \(\delta R/3\) of a hub.

The strengthened MMS step is correct. Set \(r=\lfloor\min\{1,\delta/10\}R\rfloor\). For sufficiently large \(R\), one has \(r\asymp R\), \(r\le R\), and \(3r\le\delta R/3\). For \(\|v\|_\infty\ge\delta R/3\), every \(y\in Q_r\) obeys

\[
G(y)\ge G(\|y\|_1e_1)\ge G(3re_1)
\ge G(\|v\|_\infty e_1)\ge G(v).
\]

Consequently \(G(v)\le C_\delta\chi_R/R^3\), with the susceptibility taken in the original infinite critical state. Apply this to two far legs; GKS bounds the product of the remaining two hub legs by their mutual covariance. Summing over the six possible remaining pairs removes the dependence of that choice on the hub. The tuple sum gives exactly

\[
\mathcal H_a^*
\le C\frac{\chi_R^2}{R^6}
\sum_{i<\ell}W_{a,j}W_{a,k}C_{a,i\ell},
\qquad \{j,k\}=\{1,2,3,4\}\setminus\{i,\ell\}.
\]

The same common scale gives \(W_{a,j}\le C_jb_aR^3\) and \(V_{a,j}\ge c_jb_a^2R^3\chi_R\). The latter follows by restricting both variance sums to the positive cube and using its overlap multiplicity, which is at least \((R+1)^3\) for displacements in \(Q_R\). Covariance Cauchy–Schwarz then proves

\[
\frac{\mathcal H_a^*}{\sqrt{V_{a,1}V_{a,2}V_{a,3}V_{a,4}}}
\le C\frac{\chi_R}{R^3}
\le\frac CR\le Ca.
\]

All factors of \(b_a\) cancel. The final inequality uses the infrared upper bound \(\chi_R\le CR^2\). No susceptibility lower estimate or critical exponent is needed. The earlier valid \(R/\chi_R\) estimate and its susceptibility-growth substitution are superseded here by this stronger conclusion.

## Budget and scope

The envelope is the exact supremum of positive hub combinations whose hub coefficients sum to at most the original source mass at each tuple. This pointwise constraint is essential; packet normalization or repeated refinement does not supply an extra volume factor. The envelope upper bound applies after arbitrary deterministic tuple-dependent hub selection. It upper-bounds that lower-certificate class, not the actual fourth deficit. An absolute vanishing conclusion requires bounded original probe variances, as stated.

The optional finite-tree calculation in equations (15)–(19) was also checked analytically: every core hub has product \(Q/2\), the true two-current connection probability is \(p^L\), the independently vacuum-augmented component intersection probability is \(p^L[1+L(1-p)]\), and the mean core overlap is \((L+1)p^L\). Thus the claimed occupation and bubble-divisor obstructions have the stated finite-graph scope.

No numerical test was needed or rerun. The already audited primary MMS and infrared inputs were retained without another source search. No main proof file was edited by this reviewer; no commit was made.
