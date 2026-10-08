# Review of the actual-source parity cut obstruction

Review date: 2026-10-08. **PASS for the complete actual source (1)–(11).** The `contact_skeptic` reviewer read [parity-cut-transfer-obstruction.md](parity-cut-transfer-obstruction.md) in full and independently reconstructed its graph reduction, four-source normalization, marked parity identity, coupling derivatives, exact cut excess, entropy bounds, and marked-mixture distinction. This reviewer did not participate in developing the construction or formulas. No mathematical correction was needed.

The accepted inputs were checked at their stated interfaces: the finite Gram kernel and source normalization in [the common-parity construction](../work/charged-cut-parity-response.md#common-parity-kernel), and the finite parity moment identity in [the parity response theorem](../work/parity-response-control.md#parity-moment-and-bond-comparison). Only their general finite ferromagnetic statements are used. In particular, the cubic bounded-degree constant in the latter theorem's separate bond-response comparison is not imported. No old proof, numerical scan, or verifier was rerun.

## Graph and actual source

The graph is simple, with distinct intermediate vertices and four distinct pendant marks. Its hub degrees are exactly \(m+1\) and \(m+3\). The boundary of \(\{x_1,u\}\) contains precisely the \(m\) edges \(uw_j\), so (1) is an actual separating cut. Four pendant edges and one complete two-edge hub path form a six-edge tree connecting all marks. The asserted distance to a cut endpoint is at most two.

Summing a degree-two intermediate spin gives \(2\cosh^2J(1+t^2uv)\). The factor \(1+t^2uv\) is proportional to \(e^{a uv}\), with \(a=\operatorname{artanh}(t^2)>0\). The pendant spin sums are constants independent of the hubs. Thus the hub correlation is exactly \(\rho_m=\tanh(ma)\), as in (2).

Conditional independence of the leaves given the hubs gives every correlation in (3). Each of the three pairings of the four distinct marks contributes \(t^4\rho_m\), whereas the four-spin moment itself is \(t^4\rho_m\). Zero-field spin-flip symmetry removes the odd moments. Consequently the fourth cumulant is \(-2t^4\rho_m\), and multiplication by the positive source-weight product proves (4). The clock mean is therefore the actual normalized deficit \(c_m=D_m/(2A)=t^4\rho_m\), rather than a separately chosen comparison normalization.

## Marked parity moment

For the one marked tuple, the accepted Gram formula gives an actual nonnegative density \(P_q/c_m\) with \(0\le P_q\le1\) and \(\pi_mP_q=c_m>0\). This construction is valid on the finite graph despite its growing degrees.

The sum of four clock angles is an integer multiple of \(\pi/2\). At each such angle, \(\cos x\cos(2x)=\cos x\). Hence \(F_qh_S=F_q\) pointwise. The accepted moment identity then gives

\[
\mathbb E_{\mu_m}p_S
=\frac{q_S^2}{c_m}\langle F_qh_S\rangle_{\rm clk}
=q_S^2.
\]

The vacuum value is \(q_S^4\) by independence of four replicas. Substitution of \(q_S=t^4\rho_m\) proves (5), including the strictly positive limiting excess \(t^8(1-t^8)\). The same finite Ginibre interface supplies domination of all Walsh moments. The argument does not replace that structure by an arbitrary measure with one favorable moment.

## Cut derivative and asymptotic

When only \(uw_j\) has coupling \(k\), its two-edge path contributes effective coupling \(\operatorname{artanh}(t\tanh k)\). The remaining paths contribute \((m-1)a\), and the four source arms remain unchanged. This gives the stated \(A_m(k)\) and \(c_m(k)\).

Writing \(z=\tanh k\), direct differentiation yields

\[
A_m'(k)=\frac{t(1-z^2)}{1-t^2z^2},\qquad
A_m''(k)=-\frac{2tz(1-t^2)(1-z^2)}{(1-t^2z^2)^2}.
\]

At \(k=J\), these are \(b\) and \(-2b^2\). Differentiating \(t^4\tanh A_m(k)\) proves both normalized derivatives in (6), with the factor \(1+\rho_m\) retained. Conditional on the hubs, \(\sigma_u\sigma_{w_j}\) has mean \(\tanh(2J)\) when the hubs agree and zero when they disagree. Since \(\tanh(2J)=2b\), (7) follows.

The physical clock interaction is \(2k g_e\), so its first and second derivatives are \(c_m'=2\operatorname{Cov}(F_q,g_e)\) and \(c_m''=4\operatorname{cum}(F_q,g_e,g_e)\). Moreover \(\langle g_e\rangle=G_e\) and \(g_e^2=(1+h_e)/2\). Expanding the third cumulant therefore gives exactly

\[
4\operatorname{cum}(F_q,g_e,g_e)
=2\operatorname{Cov}(F_q,h_e)-4G_ec_m'.
\]

This verifies (8), including both factors in the conversion to \(Q_e/c_m\). Its substitution gives

\[
\frac{Q_e}{c_m}
=b^2(1+\rho_m)\frac{1-\rho_m^2}{\rho_m}.
\]

Multiplication by the actual parity prefactor \(G_e^2=b^2(1+\rho_m)^2\) proves (9). All cut edges have the same excess by symmetry. Finally, \((1+\rho_m)^3\to8\), \(1-\rho_m^2\sim4e^{-2ma}\), and \(\rho_m\to1\), proving the coefficient \(32b^4\) in the summed asymptotic. Since \(a>0\) is fixed, multiplication by any fixed polynomial in \(m\) still gives a limit of zero.

## Entropy and marked mixture

For a character bounded in absolute value by one, its expectation difference is at most twice total variation in the stated convention. Pinsker's inequality then gives the lower bound in (10) with coefficient \(1/2\). The upper density bound \(d\mu_m/d\pi_m\le1/c_m\) gives \(D(\mu_m\Vert\pi_m)\le\log(1/c_m)\). Because \(m\ge1\), \(\rho_m\ge\tanh a=t^2\), and therefore \(c_m\ge t^6\). This proves the final uniform upper bound \(6\log(1/t)\). The strictly positive limiting moment excess supplies the entropy lower bound away from zero. Neither argument requires reverse entropy or strict positivity of the source density at every parity configuration.

In (11), the normalization is \(\bar c=\sum_q\omega(q)c_q\), with \(c_q=\pi P_q\). Summing the joint law over parity gives the source-biased tuple marginal \(\omega(q)c_q/\bar c\); division by that marginal gives \(\mu_q\) conditionally on the tuple. Thus the identity for \(p_{S_q}\) is conditional on its own mark. The unaugmented parity mixture has no corresponding identity for every fixed marked character. The source explicitly preserves this distinction and uses just one tuple in its counterexample.

## Scope and verdict

The marked excess and forward source entropy remain of constant order at fixed \(J>0\), while the separating-cut sum decays exponentially in its cardinality. Consequently a universal comparison bounding either of those quantities by a fixed polynomial in cut size times this cut sum fails in the stated finite-graph class. The constant-length source tree and bounded source-to-cut distances do not repair that particular comparison.

This is not a counterexample in a graph family of bounded degree, the nearest-neighbor cubic lattice, the original smooth macroscopic source arrangement, or a class satisfying its critical propagator estimates. Choosing the numerical coupling \(J=\beta_c\) changes none of those geometric limitations. A sum over every edge of a full connecting source tree also includes the pendant arms omitted from the cut, so no obstruction to that different sum is proved. These exclusions are stated explicitly in the source.

All eleven numbered formulas and their stated conclusions pass. Only this new review file was written; no source, canonical theorem, navigation file, test, old verifier, or commit was changed.
