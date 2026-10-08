# Concentrated reflected-source obstruction review

Research date: 2026-10-08. Status: **PASS**.

This is an independent actual-file review of [Concentrated reflected-source transport obstruction](concentrated-half-source-obstruction.md), including every equation (1)–(34), the paragraph making the endpoint parameters exactly \(0\) and \(1\), and the stated scope. The reviewed source before its completed-review footer has SHA-256 `474d71375880875dc6a62ac40e919e51e4e1f4b53206b960ceceb455ffef5213`. No correction is required. The review used analytic reconstruction, without numerical scans or old proof reruns; the source, canonical material, navigation, and commit state were not changed by the reviewer.

## Construction

Equations (1)–(2) and (8)–(11) define a positive finite model and its actual exponential tilts. The conditional weight at fixed \(X=x\) factors between the two hidden halves, so conditional independence and reflection hold before and after a diagonal tilt. Summing an active half gives \(A_\theta\sqrt{q_0(x)}\), summing the inactive state gives \(\sqrt w\sqrt{q_1(x)}\), and the independent signs give \(\cosh^M\theta\). Consequently the displayed formulas for \(P_\theta,Q_{s,t},Z\), and \(F\) are exact, including the baseline normalizer \(Z(0,0)\).

For all sufficiently large \(n\), \(a\ge1\), \(w\le1\), \(an\le M\), and \(M\le2a^3n\). Thus the source bound \(|B|\le4M\) is valid. The overlap satisfies \(0<\kappa\le1\) by Cauchy–Schwarz.

Given both activity states, the observed weight is proportional to \(q_0,q_1\), or \(\sqrt{q_0q_1}\). The one-site conditional probability under \(q_1\) is a posterior mixture of \(1/4\) and \(3/4\); its odds therefore lie in \([1/3,3]\). The square-root weight has odds in \([1/\sqrt3,\sqrt3]\), and \(q_0\) has odds one. Averaging conditional probabilities retains \([1/4,3/4]\), including under partial observation. This verifies precisely the stated observed-spin finite-energy property. Both \(q_0\) and \(q_1\) are invariant under global observed-spin reversal.

## Scalar bound

Write \(\pi(\theta)=e^{a\theta}/(n-1+e^{a\theta})\). Direct differentiation gives

\[
f'=an\pi,\qquad f''=a^2n\pi(1-\pi),\qquad
f'''=a^3n\pi(1-\pi)(1-2\pi).
\]

These identities verify (12). In particular, for \(\theta\ge0\), putting \(z=(e^{a\theta}-1)/n\) gives \(f'/a=(nz+1)/(1+z)\le f+1\). For \(\theta<0\), \(A_\theta\ge1/4\) and even \(f'\le a\), so the source's weaker \(2a\) bound is safe.

The three-state exponential-family calculation gives (13) and (18) exactly. Since \(K\in[0,2]\), \(\operatorname{Var}K\le1\) and \(|\mathbb E(K-\mathbb EK)^3|\le2\operatorname{Var}K\). The deficit estimate (14) follows by dividing \(2bA_\theta+4w\) by \(Z(\theta,\theta)\ge A_\theta^2\). For nonnegative parameters this yields

\[
L''\le a^2(n/2+12)\le4a^2n,
\]

while for negative parameters \(L''\le a^2n/2+4a^2\le4a^2n\). The two sign blocks add \(2M\operatorname{sech}^2\theta\). Because \(a^2n\le M\), the global real curvature bound (15) follows with the displayed constant \(6M\).

Taylor's formula therefore gives (16) for every real baseline and every real increment. Integrating against \(G\sim N(0,1)\) with \(t=G/\sqrt{12M}\) gives \(\mathbb E e^{G^2/4}=\sqrt2\), proving exactly (3). The sign contribution alone gives the lower variance bound in (17).

In (18), the first term is bounded by \(a^3n/2\). For nonnegative parameters, the other terms are bounded by \(Ca^3\) using (14) and the bounded functions \((v+1)^je^{-v}\), \(j=2,3\). For negative parameters, the displayed bounds on \(f',f'',f'''\) give \(Ca^3n\). The third derivative of the sign contribution is bounded by \(4M\). Thus the global extensive third-response statement is valid because \(a^3n\le M\).

## Mixed identity

The numerator of \(F_{st}\) is exactly

\[
A_s'A_t'\bigl[Z(s,t)-(A_s+b)(A_t+b)\bigr]
=A_s'A_t'(w-b^2).
\]

As \(b^2=w\kappa^2\), this verifies (19). The bounds \(f'e^{-f}\le a\) for nonnegative parameters and \(f'e^{-f}\le8a\) for negative parameters give both constants in (20). Conditional independence makes \(F_{st}(\theta,\theta)\) the variance of the one-half conditional mean; the observed score is twice that centered mean. Hence the Fisher identity and (5) hold.

The affinity and both outgoing Rényi identities in (6) follow by substituting the positive densities in (11). The rectangle identity

\[
-2\log\mathcal A(P_s,P_t)
=\int_s^t\int_s^t F_{st}(u,v)\,du\,dv
\]

gives the claimed \(|t-s|^2\) bound for \(s,t\in[0,1]\).

Equation (21) is the exact second derivative in one half-parameter. For \(s\ge0\),

\[
1-R_s=\frac{bA_t+w}{Z(s,t)}
\le\frac{b+4w}{A_s},
\]

and for \(s<0\), \(f'\le2a\). Together with the sign variance these give a global \(CM\) Hessian bound. Scaling by \(\sqrt M\) therefore gives the claimed bound for \(\Gamma\), while \(0\le\Gamma_{st}\le64/M\).

Reflection and conditional independence give \(\mathbb E W_s^2=e^{\Gamma(s,s)}\) and \(\mathbb E W_s=e^{\Gamma(s,0)}\). Also

\[
\Delta(s)=\int_0^s\int_0^s\Gamma_{st}(u,v)\,du\,dv
\in[0,64s^2/M].
\]

This remains true for negative \(s\), because both integral orientations reverse. Equation (22), including its uniformity in every real baseline and on every fixed interval of normalized exponential parameters, follows exactly.

## Matching moment

The active conditional probability is \(r_\theta\). Its within-active mean and variance are \(f'\) and \(f''\), so the mixture variance is exactly (23). Conditional independence and total variance then give (24), with the last term \(4(f')^2\operatorname{Var}z_\theta\).

For every real \(p\ge2\), the identity \(g_\theta^2z_\theta^p=wq_1z_\theta^{p-2}\) proves (25) directly. Centering \(h_\theta-f''\) costs a factor two in its \(L^p\) norm, and the prefactor \(2h_\theta\) costs another factor two. Bounding \(\operatorname{Var}z_\theta\le P_\theta z_\theta^2\) then gives exactly (26).

For \(\theta\ge0\), \(f''+(f')^2\le2a^2(f+1)^2\), and

\[
\sup_{v\ge0}(v+1)^2e^{-2v/p}\le p^2.
\]

The two terms of (26) are therefore at most \(8p^2a^{2-2/p}\) and \(4\). Since \(a\ge1\) and \(p\ge2\), their sum is at most the displayed \(12p^2a^{2-2/p}\) in (4), uniformly in both \(n\) and \(p\).

For the score, \(\|z_\theta-P_\theta z_\theta\|_{2p}\le2\|z_\theta\|_{2p}\) proves (27) with its constant \(16\). The conditional variance tower identity in the source is exact, and

\[
\|\operatorname{Var}(\ell_\theta\mid\mathscr D)\|_p
\le\|\ell_\theta\|_{2p}^2.
\]

Conditional contraction thus gives \(12+16=28\) for every observed sub-sigma-field, which is stronger than the asserted subset version. The comparison with \(p^2M^{1-1/p}(1+\log M)^{3/p}\) follows from \(M\ge a^2\). All norms here retain the matching law \(P_\theta\).

## Endpoint failure

On \(T=3n/4\), the two product likelihoods are \(q_+/q_0=e^{n\delta}\) and \(q_-/q_0=e^{n\delta}3^{-n/2}\), verifying (28). The value \(h_n\) in (29) is exactly

\[
\log\left(\sqrt w\sqrt{q_1(x)/q_0(x)}\right)
\quad\text{on }C_n.
\]

Thus \(A_{u_n}\sqrt{q_0}=\sqrt w\sqrt{q_1}\) on this class: the conditional posterior is exactly \(r_{u_n}=z_{u_n}=1/2\), with no approximation. Inverting \(f\) gives (30); \(h_n/n\to\delta/2>0\), so \(u_n\to1/2\) and \(f'(u_n)/(an)\to\rho>0\). The factor \(2r(1-r)=1/2\) then gives (31).

For \(n\) divisible by four, the binomial mode is exactly \(3n/4\). Chebyshev places at least \(13/16\) of its mass in \(|T-3n/4|<\sqrt n\), which contains at most \(3\sqrt n\) integers. The modal atom is at least \(13/(48\sqrt n)\ge1/(4\sqrt n)\). Together with \(Z(0,0)\le4\), this gives both constants in (32). Multiplying (31) and (32), then using \(V_{u_n}\le6M\), yields

\[
P_0\frac{U_{u_n}}{V_{u_n}}
\ge\frac{\rho^2n^{3/2}}{1536M}
\ge\frac{\rho^2\sqrt n}{3072a^3},
\]

exactly (33). Since \(a=2\log n\), the lower bound diverges. The stated divergence of the absolute deviation and every fixed higher absolute moment follows from the triangle inequality and Jensen.

The rescaling \(\widetilde H_\pm=u_nH_\pm\) makes the endpoint parameters exactly \(0\) and \(1\). It multiplies the source variance and matching susceptibility by \(u_n^2\), the third response by \(u_n^3\), and the mixed derivative by \(u_n^2\) after parameter substitution. Since eventually \(1/4\le u_n\le1\), all asserted upper bounds persist, the variance lower bound loses at most a factor \(16\), and the susceptibility ratio is unchanged. The normalized conditional-exponential estimate also persists by substituting \(u_ns\) in (22).

For (34), the Bernoulli exponential bound gives \(q_0(E_n)\le2e^{-n/32}\) and \(q_1(E_n)\ge1-e^{-n/32}\). Thus \(P_0(E_n)\ge1/(8a^2)\) for \(n\ge64\). The three terms in the expansion of \(g_{u_n}^2\) give the stated \(P_{u_n}(E_n)\le5e^{-\gamma n}\). Binary data processing gives

\[
D(P_0\Vert P_{u_n})
\ge P_0(E_n)\log\frac1{P_{u_n}(E_n)}-\log2
\ge\frac{\gamma n-\log5}{8a^2}-\log2
\]

for all sufficiently large \(n\). The lower bound is of scale \(n/(\log n)^2\asymp M/(\log M)^5\), which exceeds every fixed multiple of \(\log M\). The square-root midpoint identity has the displayed plus sign on \(\log\mathcal A\); (6) bounds that term below by \(-u_n^2/2\), so the reverse mixed entropy also diverges. This proves both assertions in (7).

## Scope

The obstruction retains exactly the listed scalar and matching-law properties. The inactive posterior \(z_\theta\), rather than the active posterior, is the quantity controlled by (25). The independent fair signs create extensive source variance and concentration while canceling from the observed laws; this is consistent with the small matching susceptibility fluctuation and the opposite-law blow-up.

The finite-energy statement concerns observed spins. It does not impose a uniform finite-energy bound on the hidden activity bits. The scalar and two-half derivative bounds do not provide signed spatial covariance control for arbitrary independent physical coupling profiles, and the matching estimate after conditioning on an observed sub-sigma-field is not a uniform estimate in every pinned conditional ensemble. The source states these limits appropriately, including its growing activity coefficients and lack of a cubic finite-range realization. The note therefore establishes an obstruction to using only the retained inputs for fixed-endpoint transport, without claiming an obstruction for the actual cubic-lattice target.

## Footer audit

The completed-review footer was checked on 2026-10-08. The final source has SHA-256 `18d4fdd1fc462713a7f7ff626a606f6a866ec2fa1a7620e2bfb72fa062ce6680`. Replacing only its final review-status paragraph with the previously reviewed pending-status paragraph reproduces the original SHA-256 exactly. Thus the mathematical body, including every equation and the fixed-endpoint rescaling, is byte-for-byte unchanged. The new footer correctly links this PASS review and records the reported author and coordinator read-throughs. This metadata-only follow-up requires no proof rerun; the PASS verdict is unchanged.

## Endpoint theorem pointer audit

Review date: 2026-10-08. **PASS for the final saved opening pointer** in [the canonical endpoint theorem](../work/endpoint-susceptibility-transfer.md). The `conditional_color_lift` reviewer, who authored neither this pointer nor either obstruction proof, read its exact final wording and the two linked sources' statement and scope passages. Both relative links resolve to the intended supporting notes.

The concentrated-source clause agrees with its statement (3)–(7) and scope: it retains the listed scalar concentration, extensive variance, matching moments, and reflected identities, while the **opposite fixed endpoint expectation** of the normalized susceptibility diverges. That precise wording asserts expectation blow-up, not divergence in probability. Its noncubic construction and absent arbitrary-profile physical spatial comparison are explicitly retained.

The cubic-ladder clause agrees with that source's statement, (9), (13), and scope: both transport signs occur, deleting the correction strictly underestimates entropy on the stated ferromagnetic interval, and all omitted cubic couplings are zero. The pointer's final sentence correctly limits both obstructions to the methods they test; neither is presented as a counterexample to the prescribed full critical cubic target or to an argument using additional spatial information.

This audit checks only the new pointer's wording, destinations, and attribution against the completed source statements and scope. It reruns no proof or numerical check. Only this section was appended to the existing review; no other file was changed.
