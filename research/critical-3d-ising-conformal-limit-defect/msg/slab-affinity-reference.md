# Quadratic slab affinity review

Research date: 2026-10-08. Baseline: `b444987a37356be98330f050861fc3360ba8e2fd`. The complete [finite-amplitude extension](slab-affinity-extension.md), all equations (1)–(33), was independently read and reconstructed. The proposed theorem passes:

\[
-\log\mathcal A(P_{N,h,s},P_{N,h,t})
\le C_{\mathcal A}(t-s)^2[h+\log(2N)]
\]

for every admissible pair \(s,t\in[0,1]\), integer \(N\ge1\), and \(0\le h<N\). This is an unrestricted complete physical slab affinity bound. The finite transfer and physical source comparison provides the large-distance control; the previously proved Fisher bound is used only after canonical passage, in the small-distance case and to absorb a uniform remainder.

## Transfer and endpoint check

Equations (1)–(9) have the correct source normalization and transfer endpoints. With \(T_\theta=M_\theta T_0M_\theta\), the vector is \(a_\theta(k)=T_\theta^kM_\theta\psi_0\). Its squared norm represents the source on exactly \(2k+1\) slices, with the factor \(\lambda_0^{-2k}\). Omitting the last \(M_\theta\) would lose the two endpoint half-weights; the written definition includes it.

Taking geometric means of the two actual slab path weights gives the central matrix \(T_{(s+t)/2}\) entrywise and the boundary vector \(\sqrt{a_s(n)a_t(n)}\). This proves the exact finite-strip identity (7), including its denominator.

The preliminary bound (8) was also checked against [its written transfer proof](slab-affinity-swap-extension.md). Componentwise positivity gives

\[
\lambda_0e^{-2\beta\theta}a_\theta(k)
\le a_\theta(k+1)
\le\lambda_0e^{2\beta\theta}a_\theta(k).
\]

For positive unit vectors \(a,b\), Hölder gives
\(\langle a,b\rangle\le\langle a^{3/2},b^{1/2}\rangle^{2/3}\), proving the normalized form of (9). If \(s\le t\), the central kernel comparison costs \(e^{-2\beta(t-s)h}\), and the four norm ratios cost \(e^{-(6\beta s+2\beta t)h}\). Their product is \(e^{-4\beta(s+t)h}\). Thus the constants in (8), (9), and the later large-amplitude case are correct.

## Actual length response

Equations (10)–(13) use ordinary finite-source partition functions. The second length difference is

\[
\Delta^2F_\theta(\ell)
=F_\theta(\ell+2)-2F_\theta(\ell+1)+F_\theta(\ell).
\]

Starting with \(\theta\) on \(1,\ldots,\ell\), add amplitudes independently at positions \(0\) and \(\ell+1\). The singly extended partition functions coincide by translation invariance of the original strip law. Integrating their mixed energy covariance therefore gives precisely this second difference. The two probes have separation \(\ell+1\), so its absolute value is at most \(D\theta^2/(\ell+1)^2\). Every intermediate coupling remains admissible.

Absolute summability makes the first differences converge. Their Cesàro limit is the finite-width pressure, and hence their limit is \(p(\theta)\). Summing the tail proves (12), with the stated denominator \(\ell\), and summing \(q\) consecutive first differences proves both bounds in (13). A sign for the second difference is not required.

The finite-width pressure is smooth and convex. For \(\ell\ge1\), the ordinary transfer formula is

\[
F_\theta(\ell)
=-(\ell-1)\log\lambda_0
+\log\langle M_\theta\psi_0,
T_\theta^{\ell-1}M_\theta\psi_0\rangle.
\]

Perron theory identifies \(p(\theta)=\log(\lambda_\theta/\lambda_0)\). Differentiating the finite matrix eigenvalue gives \(p'(\theta)\) as the homogeneous strip mean of \(E_0\). This requires no derivative after a transverse-width limit.

## Central source and its physical interpretation

For \(h\ge1\), the source in (14) has half-weight at each boundary and full weight at every strict interior slice. Its weights lie in \([0,1]\) and sum to \(2h\). The absolute covariance row bound gives

\[
\operatorname{Var}(H_c)
\le C_E\sum_i w_i\le2C_Eh,
\]

uniformly along every central interpolation used later. The explicit convention \(H_c=0\) for \(h=0\) is necessary and is present in the written note.

For a central position \(i\), the exterior covariance row has sum at most \((N-i)^{-1}+(N+i)^{-1}\le2/n\). Raising the exterior amplitude from zero to \(b\), and summing against the total central weight \(2h\), gives the mean error \(4Dbh/n\) in (16). Finite exterior sets are handled first. Their local limit is the unique homogeneous finite-width transfer state. Neither allocation ordering nor an infinite-width mean derivative is needed.

The auxiliary law \(Q_b^{(a)}\) is an actual central exponential tilt of \(P_{N,h,b}\). For \(h\ge1\), its strict central interior has amplitude \(a\), its two central boundary slices have amplitude \((a+b)/2\), and its exterior sources retain amplitude \(b\). Its boundary vectors are therefore \(a_b(n)\) and its central kernel is \(T_a^{2h}\), exactly as used in (17). For \(h=0\), the correct interpretation is \(Q_b^{(a)}=P_{N,0,b}\), with an empty central source and transfer power. The written note now explicitly distinguishes this degenerate case from the two-distinct-boundary description; that clarification was checked after incorporation.

## Anchor and pressure cancellation

The anchor calculation (17)–(25) passes. Self-adjointness gives

\[
\langle u,T_a^{2h}u\rangle=\|T_a^hu\|_2^2,
\qquad
\langle T_a^hu,a_a(n-h)\rangle
=\langle u,a_a(n)\rangle.
\]

Cauchy–Schwarz and the positive-vector Hölder inequality then give (18) with the factor \(\mathcal A_n^3\). The condition \(h\le N/3\) ensures \(n\ge2h\) and all anchor indices are nonnegative.

To verify the free-energy combination directly, put \(q_\theta(k)=\log\|a_\theta(k)\|_2\). The transfer relation is

\[
q_\theta(k)=k\log\lambda_0+\tfrac12F_\theta(2k+1).
\]

Before including the central tilt normalization, the logarithmic norm combination is

\[
2q_a(n-h)+q_a(n+h)-3q_a(n)
+q_b(n+h)-q_b(n).
\]

All coefficients of \(\log\lambda_0\) cancel. Including half the central log normalization gives exactly (20), with lengths \(L-2h,L,L+2h\), where \(L=2n+1\). These are genuine physical contiguous-source partition functions, including the mixed central source in \(F_b^{(a)}\).

The centered central log moment is at most \(C_Eh(a-b)^2\). The extra factor one half from the affinity normalization makes its contribution \(C_Ehd^2/2\), as written in (21)–(22). The uncentered mean term must be retained. Replacing it by \(2hp'(b)\) contributes an error at most \(2Dbdh/n\le2Dh/n\).

The three length increment errors are bounded by

\[
\frac{2Da^2h}{L-2h}
+\frac{D(a^2+b^2)h}{L}
\le\frac{2Dh}{L-2h}+\frac{2Dh}{L}.
\]

Together these give exactly \(R_{N,h}\) in (23). Since \(n\ge2h\), one has \(L-2h\ge n+1\) and \(L\ge2n\). Hence

\[
R_{N,h}\le5Dh/n\le5D/2.
\]

The remaining pressure expression is

\[
h[p(b)-p(a)-(b-a)p'(b)].
\]

Convexity makes it nonpositive for either ordering of \(a,b\). Thus the cancellation is valid without choosing the smaller endpoint as anchor. This proves the sign and every constant in (22)–(25). When \(h=0\), the empty central source makes the remainder zero and the plane case verifies the displayed bound directly; the length-increment lemma for positive \(q\) need not be invoked with \(q=0\).

## Rényi composition

For \(0<d\le1/3\), one orientation has \(2a-b\in[0,1]\). Failure of both choices would give \(2\min(s,t)-\max(s,t)<0\) and \(2\max(s,t)-\min(s,t)>1\), and therefore \(3d>1\). The orientation used in (26) is consequently available even when an endpoint is zero or one.

The doubled central tilt has interior amplitude \(2a-b\) and boundary amplitude \(a\). The entire interpolation is admissible. If \(f(u)=\log\mu_{N,b}e^{uH_c}\), then

\[
D_2(Q_b^{(a)}\Vert P_{N,h,b})
=f(2u)-2f(u)+f(0),\qquad u=a-b.
\]

Its double integral of \(f''\) has total weight \(u^2\), for either sign of \(u\). The bound \(f''\le2C_Eh\) therefore gives \(2C_Ehd^2\). Since \(H_c\) is slab measurable, this is the actual observed density calculation. Separate loose estimates of the two log moments would give a worse constant; the written proof uses the correct second difference.

The general composition inequality (27) is also correct. For densities \(p,q,r\), Hölder with exponents \(2,4,4\) gives

\[
\begin{aligned}
\mathcal A(q,r)
&=\int(\sqrt{pr})^{1/2}(q^2/p)^{1/4}r^{1/4}\\
&\le\mathcal A(p,r)^{1/2}
\left(\int q^2/p\right)^{1/4}.
\end{aligned}
\]

Squaring gives (27), equivalently

\[
-\log\mathcal A(p,r)
\le-2\log\mathcal A(q,r)+\tfrac12D_2(q\Vert p).
\]

With \(p=P_{N,h,b}\), \(q=Q_b^{(a)}\), and \(r=P_{N,h,a}\), this yields the coefficient \(2C_Ehd^2\), the factor \(6\Phi_n\), and the remainder \(2R_{N,h}\) in (28). The plane estimate \(\Phi_n\le L_nd^2/2\) then gives exactly the second line of (28).

## Limit and case check

The finite-width bound (28) uses only the width-independent signed energy constants and plane affinity estimate. Data processing passes it first to each finite set of observed spins. Local convergence passes its finite source tilts and probabilities; increasing the observed set then passes affinity by the likelihood martingale argument. The complete canonical inequality is therefore obtained before the canonical Fisher bound is used. There is no implicit assertion of uniform finite-width fourth moments or of Markov factorization across an infinite physical plane.

All final cases pass:

* If \(x=W_{N,h}d^2\le4\), the Fisher consequence gives affinity at least \(1-x/8\ge1/2\). The scalar inequality \(-\log(1-y)\le2y\) on \([0,1/2]\) gives the bound \(x/4\) in (29).
* If \(x>4\), then \(5D\le(5D/4)x\). Together with the first case, this proves the convenient common bound (30), including its coefficient \((1+5D)/4\).
* If \(d>1/3\) and \(h\le N/3\), then \(4\beta(s+t)h\le8\beta h\le72\beta hd^2\). Thus (8) gives (31).
* If \(h>N/3\), the full-source midpoint gap is at most \(C_E(2N+1)d^2/8\). Affinity increases under observation, and \(2N+1\le6h+1\), proving (32).

The cases cover every stated \(N,h,s,t\). At \(d=0\), both laws coincide. At \(h=0\), the existing complete-plane theorem already provides the required bound, and the empty-source conventions above agree with it. Since \(L_n=O(\log(2N))\) and \(W_{N,h}=O(h+\log(2N))\), the resulting constant in (4) is independent of all four task parameters.

The explicit unit-amplitude formula (33) follows from the preliminary bound with \((s,t)=(0,1)\). Its exponential thickness factor, constant prefactor, and power \(12\beta^2K_{\rm IR}^2\) all check. The scope is accurate: the lower bound remains a decaying polynomial for fixed slab thickness, so it does not establish a positive limiting overlap of the complete translated line states or a uniform Perron overlap. No improved relative-entropy window follows from this argument alone.

## Review result

All (1)–(33), the pressure cancellation, physical admissibility, Rényi orientation, constants, canonical passage, and final case split pass. The earlier requested \(h=0\) source convention and the \(h\ge1\) qualification for the two distinct central boundary amplitudes are both incorporated and confirmed. No mathematical correction remains.

Only this independent review file was written. No previous proof check, numerical or symbolic script, navigation edit, canonical promotion, or commit was performed.

## Canonical equivalence check

The promoted [canonical slab affinity theorem](../work/slab-affinity-response.md) was subsequently read in full and compared with the reviewed handoff. All 33 numbered equations and the mathematical proof are unchanged. The theorem status, introductory and concluding status prose, and relative links are adjusted appropriately for the canonical destination. The explicit empty-source convention at \(h=0\), its auxiliary law, and the doubled central tilt interpretation are present.

The scoped backlink in [the tilted slab Fisher theorem](../work/tilted-slab-response.md) was also checked. It now records the unrestricted quadratic affinity result while retaining the unresolved positive entire-line overlap, Perron overlap, vector inverse-gap moment, and the factor \(N\) in the relative-entropy window. The backlink does not silently strengthen an entropy or infinite-line claim.

The canonical mathematical review passes with no remaining correction. This equivalence check changed only the present review, including two typographical corrections in its own explanatory prose.

## Uniform-width interface review

The new [uniform score moment corollary](../work/signed-spatial-third-response.md#uniform-score-moment), equations (13a)–(13c), and the final actual-file addenda were read independently. The addenda are [tilted-slab-response.md, (37)–(38)](../work/tilted-slab-response.md#uniform-finite-width-refinement) and [slab-affinity-response.md, (34)–(36)](../work/slab-affinity-response.md#uniform-width-and-exterior-swap). Their interfaces pass without a correction. This review uses the already audited outward variance estimate (13) as an input and does not repeat its proof.

In the moment corollary, \(E_i\) is the raw spin product. For a finite coefficient vector \(d\), writing \(v=d/\|d\|_2\) converts a Laplace parameter \(\lambda\) into the real coupling increment \(x=\lambda\|d\|_2\). Thus (13) bounds the centered log moment's second derivative by \(A_*\|d\|_2^2\) whenever \(|\lambda|\|d\|_2\le\rho\). The normalization identity \(A_*\rho^2/2=1/16\) is correct. Applying both signs of the Laplace bound and then \(u^4\le24e^u\) gives the published fourth-moment constant \(48e^{1/16}\rho^{-4}\|d\|_2^4\).

The slab notation uses the scaled energy \(E_i=2\beta\alpha_{q_i}\). Hence its block source has coefficient vector \(d_i=2\beta\) on \(n\) selected bonds, and \(\|d\|_2^4=(2\beta)^4n^2\). This gives exactly

\[
M_*=48e^{1/16}(2\beta/\rho)^4
\]

in (37). The published constant is used consistently; no sharper alternative constant is substituted at this interface. The centered moment is in the actual signed background, including the short inhomogeneous reference profile. Because the bound is uniform in finite free volume, a fixed finite block passes to a strip with the same constant. This passage needs no infinite state at an enhanced line coupling.

Insert this moment bound into the existing finite-strip boundary variance estimate (23). For \(h\le n\), its correction is at most

\[
\sqrt{De^D}\,\theta\frac{h}{n+1}
\sqrt{M_*}\,n
\le\widehat C_B\theta h,
\qquad \widehat C_B=\sqrt{De^DM_*}.
\]

Thus the old variance expansion and physical cross-covariance estimates now give \(I_{N,h}^{\rm strip}(\theta)\le\widehat W_{N,h}\) directly. The hat is necessary: the new constant replaces the earlier canonical fourth-moment constant only in the corresponding newly defined bound. The full-source variance still handles \(h>N/2\). The result is uniform in \(N,h,\theta\) and transverse width, proving (38); the canonical bound follows through the same finite-observation passage.

Consequently the small-distance versus large-distance split in the affinity theorem can now be performed on each strip, with \(x=\widehat W_{N,h}d^2\). This proves affinity (34) in its inherited regime \(d\le1/3\), \(h\le N/3\). The larger-amplitude and thicker-slab cases already had uniform physical bounds and are unchanged. Together they establish the unrestricted quadratic logarithmic affinity estimate with a width-independent constant before the canonical limit. This is a genuine consequence of the new moment corollary, rather than a retroactive assumption in the original proof.

For the exterior model, \(Q_{s,t}\) uses the full central source at amplitude \((s+t)/2\); it is correctly distinguished from the half-weighted central-change law \(Q_b^{(a)}\). Its finite-strip factorization is

\[
\mathcal A(P_s,P_t)=e^{-\Xi(s,t)}
\mathcal A(Q_{s,t},Q_{t,s}),
\qquad
\Xi(s,t)=\tfrac12[F(s,s)+F(t,t)]-F(s,t).
\]

The established mixed physical covariance bound has constant

\[
\mathcal L_{N,h}
=\tfrac14C_E(2h+1)
+D[1+\log(N+h)+\log(2n)]
=O(h+\log(2N)).
\]

Reflection and the rectangle integral give \(|\Xi(s,t)|\le\mathcal L_{N,h}d^2/2\). The sign in the final conversion is therefore exactly

\[
-\log\mathcal A(Q_{s,t},Q_{t,s})
=-\log\mathcal A(P_s,P_t)-\Xi(s,t).
\]

Bounding \(-\Xi\) by \(|\Xi|\) proves (36), with no assumption that the mixed partition exponent has a particular sign. The uniform finite-width actual affinity bound is precisely the additional input needed for this conclusion.

Finally, the canonical exterior-swap inequality follows by applying data processing to finite observed sets, passing the bounded mixed source tilts through local convergence, and exhausting the slab. The exact factorization (35) remains a finite-width statement. No equality across an infinite physical boundary is inferred. At \(h=0\), the finite-strip swap factor is one, consistent with the bound. The new result does not improve the stated relative-entropy window or establish positive entire-line overlap.

All new constants, energy normalizations, inequality directions, parameter regimes, limit claims, and section links pass. Only this review file was updated; no earlier proof or numerical check was rerun, and no canonical file, navigation file, or commit was changed by this interface review.
