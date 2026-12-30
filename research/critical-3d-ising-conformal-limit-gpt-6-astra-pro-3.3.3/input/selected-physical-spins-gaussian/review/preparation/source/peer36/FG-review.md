# Full nonparticipant review of FK fourth geometry

Unit: Ising 3.3.6. Date: 2026-10-09. Reviewer: research coordinator. Developer: query-bridge contributor. Verdict: **PASS** for (FG1)–(FG25), including the actual critical conditional kernel, complete conditional moments, adaptive edge-history scope and fixed nonnegative summable-source passage.

Reviewed mathematical freeze of [fk-fourth-geometry.md](../../../candidate/received/sources/peer336/work/fk-fourth-geometry.md): SHA256 ba51db997a3e01aac685328df4f37085cabd308bfe070385fee7317f9d56178f. The accompanying development note at review start has SHA256 c5fef5243d9db1ccbb7cdef1b896162840e67cbaa3b197fa38de9d9fef9f8b56.

The reviewer read the entire frozen manuscript and independently reconstructed the calculations and the infinite-volume argument. The reviewer did not develop this route. Earlier development of the finite boundary-disagreement coupling and current/FK input is disclosed in those already reviewed manuscripts; those inherited inputs do not constitute development of the new fourth geometry. The separate weak allocation-observation project began after this mathematical freeze and is not a proof premise here.

## 1. Exact observation and source normalization

The proof retains the prescribed pair source \(\pi(x,y)=w_xw_yG_J(x,y)/C\), its integer-current experiment, and its independently reviewed augmentation. It only uses the marked-output identity
\[
\mathcal Q(dx,dy,dq,d\Omega)
=\frac{w_xw_y}{C}\mathbf1_{\{x\leftrightarrow y\text{ in }\Omega\}}
\mathcal B(dq,d\Omega).
\]
The pair-current normalizer has already canceled in this identity; inserting another factor of \(G_J\) would be incorrect. Zero-mass pairs need no conditional current law, while diagonal marks are retained. Summing both ordered marks gives \(\rho\), and forcing the actual marked sign gives \(\rho_\pm\). Each density has mean one.

The observed cluster in (FG10) is the complete containing FK component \(D_*\), not the original current component. Against the base law its selection weight is \(W_D^2/C\), so multiplying by \(W_D^2/C\) and summing \(D\) gives \(E_{\mathcal B}H\). No reverse current/FK containment is used.

## 2. Independent reconstruction of all fourth coefficients

For independent fair signs \(\varepsilon_i\), the coefficient of a fourfold repeated index in the Gaussian pairing expression is three; the actual sign fourth moment is one. Subtracting twice that diagonal gives
\[
E(a\cdot\varepsilon)^2(b\cdot\varepsilon)^2
=\|a\|_2^2\|b\|_2^2+2(a\cdot b)^2
-2\sum_i a_i^2b_i^2.
\]
With \(a_D=W_D\), \(b_D=q_DW_D\), this yields \(C^2(\rho^2+2\widehat r^2-2H)\). The pure fourth moment is \(C^2(3\rho^2-2H)\). Moreover
\[
P^2Q^2=\frac{X^4+Y^4-2X^2Y^2}{16},
\]
so its conditional expectation is \(C^2(\rho^2-\widehat r^2)/4\). All factors in (FG6) are correct.

The original replicas have \(EX^2Y^2=C^2\), \(EX^4/C^2=3-2\delta\), and \(E\rho=1\). Writing \(V=\operatorname{Var}\rho\), \(R=E\widehat r^2\), \(h=EH\), the two independent identities are
\[
3V-2h=-2\delta,\qquad V+2R-2h=0.
\]
They imply exactly
\[
\delta=R-V=h-\frac32V,\qquad h=R+\frac12V.
\]
Global color reversal makes \(\rho\) even and \(\widehat r\) odd, so their covariance is zero. It follows that \(\operatorname{Var}\rho_\pm=V+R=\delta+2V\). Thus (FG7)–(FG11), including the direction of the missing upper comparison on \(h\), are accepted. Positivity of \(H\) alone cannot remove the negative variance contribution.

## 3. Conditional variance and the sector payment

At fixed full allocation, the two color FK sectors are independent. Let \(A=S_+\), \(B=S_-\). Then \(\rho=(A+B)/C\), \(\widehat r=(A-B)/C\), and \(\operatorname{Cov}(A,B\mid q)=0\). Therefore both conditional variances equal
\[
v(q)=\frac{\operatorname{Var}(A\mid q)+\operatorname{Var}(B\mid q)}{C^2}.
\]
The two \(L^2\) projection decompositions add \(Ev\) to their respective allocation quantities, proving (FG12)–(FG13). There is no hidden factor four from \(\rho_\pm=2S_\pm/C\).

For either sector, conditioning its component signs gives \(E(P_\pm^4\mid q,\Omega)=3S_\pm^2-2T_\pm\). Subtracting this averaged fourth moment from \(3[E(S_\pm\mid q)]^2\) gives
\[
\Delta_\pm=2E(T_\pm\mid q)-3\operatorname{Var}(S_\pm\mid q).
\]
Summing and dividing by \(C^2\) gives precisely \(D_{\rm sect}=2E(H\mid q)-3v\). Its average is
\[
2h-3Ev=2\delta+3V-3Ev
=2\delta+3\operatorname{Var}m.
\]
The inherited nonnegative-source fourth-deficit inequality supplies sector nonnegativity. Its critical conditional use is justified separately in the next section; it is not inferred from averaged nonnegativity.

## 4. Actual critical conditional kernel

The reviewer checked the new argument against the finite boundary coupling preceding (36) in the frozen [allocation proof](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md). The coupling compares the outer free FK model at fixed allocation with the inner free FK law after conditioning the outer edges. Exploring the upper clusters attached to the inner interface leaves identical edge draws off those clusters. Consequently, for an arbitrary bounded finite-edge observable with endpoint set \(T\), disagreement requires a vertex of \(T\) to reach the inner boundary in the upper graph. This gives (FG17), with the valid factor \(2\|F\|_\infty\).

The event used in that bound is local: a path witnessing its first boundary hit can be restricted to the inner box. This locality is needed for the first limit. At fixed inner box, \(\phi_L^q(F)\) is also a function of finitely many allocation bits. Thus every term of (FG18) passes under the prescribed outer free-box limit.

For each fixed allocation, FK domain monotonicity gives the free infinite kernel. Convergence of all-open finite edge events implies convergence of arbitrary finite patterns by inclusion–exclusion, so this step does not incorrectly assume that \(F\) is increasing. Cylinder probabilities make the kernel measurable. Actual colored-FK nonpercolation then removes the averaged boundary error as the inner box grows. Bounded convergence on the kernel term and monotone class in the allocation variable prove (FG19).

A countable determining class of edge cylinders provides one common exceptional null set for the full conditional kernel. The finite plus/minus product identities pass on rectangular cylinder events, and a second determining-class argument gives the product kernel in (FG16). This is an almost-everywhere identification in the actual critical measure. No uniqueness theorem on arbitrary deterministic agreement graphs has been inserted.

The conditional spin moments require an additional step, which the manuscript supplies. Complete typed FK components of the finitely many source roots converge jointly in total variation under the inherited completion. Each fixed finite record has a local event. A finite-record truncation therefore also permits multiplication by any bounded observation cylinder. The spin expressions for a finite source are themselves local. Testing the finite Edwards–Sokal identities and passing these limits identifies every displayed full conditional moment by monotone class.

For almost every allocation, the identified free conditional FK law has no infinite component. Its finite-source spin moments are the limits of the finite free conditional Ising moments. The nonnegative fourth-deficit inequality therefore passes pointwise to the two sectors. This justifies the critical use of \(\Delta_\pm\ge0\) and the conditional variance identity without commuting an infinite conditional disintegration with weak convergence.

## 5. Observation order and exact finite witness

For any edge-only sigma-algebra \(\mathscr A\), global reversal fixes the edges and negates \(\widehat r\). Thus the two source posterior densities both equal \(E(\rho\mid\mathscr A)\). Their deficit expression is exactly the negative variance in (FG21). This uses base expectation, not expectation under the tilted source.

On one edge, the probability of simultaneous satisfaction is \((1+t)^2/4\), and the blue coin has probability \(1-e^{-4J}=4t/(1+t)^2\). Hence the marginal opening probability is \(t\). The two values of \(\rho\) differ by \(1/(1+t)\), giving \(V=t(1-t)/(1+t)^2\). At \(t=1/2\), this is \(1/9\), while the original physical deficit is \(5/6\).

For completeness, the general fourth cluster mass in this example is
\[
h=\frac{(1-t)\,2+t\,16}{4(1+t)^2}
=\frac{1+7t}{2(1+t)^2}.
\]
At \(t=1/2\) it equals one, as stated immediately after that specialization in the manuscript. The only requested editorial clarification is to say explicitly “at this value” before the latter statement. No formula or theorem needs correction.

After the full allocation is revealed, every realized finite adaptive bit history factors into events of the two independent color graphs. A query in one color cannot change the posterior of a source observable depending on the other color. Thus the branch response product is zero on every nondegenerate history. Impossible branches are not assigned conditional values, and deterministic queries contribute zero.

The preserved conditional independence also gives \(a_tb_t=E(\rho_+\rho_-\mid\mathscr F_t)\), proving the martingale statement and constant expected deficit. Bounded fixed-source densities justify stopping and infinite-sequence limits at the stated scope. Full disclosure of a finite block factors in the same way; an arbitrary lossy mixed-color Boolean query need not. The manuscript records that restriction rather than extending the sign theorem without a proof.

## 6. Summable sources and contribution boundary

The quadratic and quartic partition sums have the deterministic uniform truncation errors displayed in (FG25). The signed quadratic error is bounded by the same unsigned quadratic tail. Once a finite retained set has positive variance, the normalizers stay bounded below. Thus all fixed-degree products converge uniformly at a fixed summable source, and conditional expectations contract their uniform errors. Original spin sums have the same fixed-source uniform convergence.

The original marked experiment is restored by its separately reviewed marked-mixture conditioning identity. This is compatible with the observation formulas but is not replaced by them. The source-free conditional product kernel needs no new source limit. Outer volume, source truncation, and subsequent physical scale variation remain distinct, in that order.

The quotient-color and edge-response companions contain independently obtained overlapping identities. Their overlap is disclosed and counted once. Neither unreviewed companion is used as a premise of this proof. This review accepts the complete fourth geometry and the carefully scoped observation-order obstructions; it does not assert a macroscopic lower bound, a uniform even-mode comparison, or a solution of the full scaling-limit problem.

No numerical test was needed. The exact small example is part of the independent algebraic reconstruction.

## Final canonical text

After review, the developer added the requested words “at this value” and the closing PASS/provenance paragraph. No equation or scope changed. The reviewer checked the final files. The canonical main manuscript has SHA256 baa67a46550faca34a948eddfaf6a7bb62f767fd0f41de4e92cdafc579005080; the final development note has SHA256 0955da0deca4bcfe363532929527c5745a6e832ffb473ffa5922eb21408e9d7a. The earlier mathematical freeze remains the reviewed mathematical version.
