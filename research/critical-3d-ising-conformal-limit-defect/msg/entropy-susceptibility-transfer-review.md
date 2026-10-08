# Independent entropy susceptibility transfer review

Research date: 2026-10-08. Read the complete actual [source theorem](entropy-susceptibility-transfer.md), equations (1)–(25), and independently reconstructed its concentration-to-square-moment argument, conditional exponential estimate, actual entropy transport, constants, and endpoint windows. Result: approved without mathematical correction. The accepted weighted row concentration, plane/slab matching-law fluctuation, and original endpoint entropy theorem are used at their stated interfaces; their completed proofs were not rerun.

## Actual source and weighted concentration

The source is finite at every fixed integer \(N\), and its actual defining amplitude \(s\in[0,1]\) keeps every physical coupling critically dominated. Its centered version has \(|\mathsf X|\le4\beta m\), with \(m=2N+1\). The accepted variance lower bound gives \(\mathcal V\ge v_0m=2\beta^2\operatorname{sech}^2(6\beta)m>0\), while its covariance row sum gives \(\mathcal V\le C_Em\). Thus all normalizations in (3)–(4) are valid, including for infinite observation sigma-fields.

For physical coefficients \(d_i=2\beta\) on the block, the weighted Hilbert–Schmidt square is at most \(16\beta^2b^2q^2m\). The two endpoint labels and exact finite harmonic row sum give operator norm at most \(4\beta b\mathfrak h_N\). This checks (5) and its use of the accepted canonical concentration bound (6). That bound applies to a finite score in the original canonical signed background; it does not require the entire source direction itself to remain admissible under arbitrary tilts.

The chosen tail parameter in (7) makes each of \(H(d)\sqrt t\) and \(r(d)t\) at most \(x/2\), so their sum is at most \(x\). On the support range \(x\le4\beta m\),

\[
\frac{x}{8\beta b\mathfrak h_N}
\ge\frac{x^2}{32\beta^2bm\mathfrak h_N}
\ge\frac{x^2}{C_{\rm sq}m\mathfrak h_N}.
\]

The quadratic branch also dominates that last exponent because \(\mathfrak h_N\ge1\). The comparison \(C_{\rm sq}=64\beta^2b^2q^2\ge32\beta^2b\) is valid for \(b\ge1\) and the stated \(q\). Outside the support range the event is empty. Hence the global square tail in (7) is proved for every threshold, rather than inferred incorrectly from an unbounded Bernstein variable.

For the nonnegative normalized square \(Y\), integrating \(P(Y>y)\le2e^{-y}\) gives
\(\mathbb E e^{Y/2}\le1+(1/2)\int_0^\infty2e^{-y/2}dy=3\).
This verifies the exact coefficient and bound in (8).

## Conditional exponential estimate

The conditional variance identity (9) is exact after centering the full source by its unconditional mean. Its upper bound by \(\mu(\mathsf X^2\mid\mathscr O)\) is pointwise. With

\[
\lambda_N=\frac{v_0}{4C_{\rm sq}\mathfrak h_N},
\qquad
\frac{2\lambda_N}{\mathcal V}
\le\frac1{2C_{\rm sq}m\mathfrak h_N},
\]

conditional Jensen and (8) prove the stated bound on \(Pe^{2\lambda_NU/\mathcal V}\). Since \(U\ge0\), \(|U/\mathcal V-1|\le U/\mathcal V+1\), giving exactly (11).

The estimate \(e^y-1\le ye^y\), followed by Cauchy–Schwarz in the **matching** observation law \(P\), yields

\[
\log Pe^{\lambda_N|Z|}
\le\lambda_N\|Z\|_2(Pe^{2\lambda_N|Z|})^{1/2}
\le\sqrt3e^{\lambda_N}\lambda_N\omega.
\]

This checks every step and coefficient in (12). In particular its exponential remainder is \(O(\lambda_N\omega)\), not an uncancelled constant. That small remainder is essential for the later transported convergence.

Entropy variational duality applied to \(\lambda_N|Z|\) proves (13) with coefficient \(4C_{\rm sq}\mathfrak h_N/v_0\). If the comparison density vanishes on a set of positive base mass, the Jensen proof still holds: its exponential expectation under \(Q\) integrates over the support of that density and is at most the full \(Pe^F\). Every observable is bounded for the fixed finite source, so no extra integrability hypothesis is hidden. Throughout, the transported function is the conditional variance defined in the original \(s\)-law.

## Interior amplitude refinement

For \(s\in[\delta,1-\delta]\), the real source tilt with parameter \(a\in[-\delta,\delta]\) is an actual admissible amplitude \(s+a\). The physical covariance row bound controls the centered log-moment second derivative by \(C_Em\) on both sides of zero, proving (14).

Chernoff optimization at \(a=\min\{x/(C_Em),\delta\}\) gives the quadratic exponent below its threshold and at least \(\delta x/2\) above it. The negative-tail argument uses the corresponding negative tilt. The deterministic bound \(|\mathsf X|\le4\beta m\) converts the latter branch to an exponent at least \(\delta x^2/(8\beta m)\). Thus

\[
C_\delta=\max\{2C_E,8\beta/\delta\}
\]

in (15) is sufficient. The same tail integration and conditional calculation then prove (16), including \(\lambda_\delta=v_0/(4C_\delta)\) and both constants.

Only the baseline defining \(U\) needs this interior margin for one transport direction. The text correctly requires both defining endpoint amplitudes to be interior when applying the refined estimate in both directions. Saturated amplitudes are still covered by (13), with its logarithmic factor.

## Complete observation and thickness

The plane theorem's bound is on \(\|U_{N,s}-\mathcal V_{N,s}\|_2\), so division by the deterministic \(\mathcal V_{N,s}\ge v_0m\) gives exactly (17). No mean conditional/unconditional variance equality is assumed. Applying (13) with the actual endpoint observation \(Q=P_t\) is legitimate because the underlying change is a bounded finite-source tilt; these observed laws are equivalent. This proves (1) and its interior version for the original \(U_{N,s}\), and exchanging the endpoints handles the other function.

The same reasoning with the accepted slab constant gives (18)–(19). It also applies to finite observed subsets through their stated matching-law fluctuation bounds. There is no transfer of a finite-plane conditional-independence identity to an infinite boundary in this argument.

Under \(h\le\gamma\log m\), \(\gamma<1/(8\beta)\), the accepted slab fluctuation constant contributes \(e^{4\beta h}\sqrt m[1+\log m]^{3/2}\), while its remaining Fisher and score terms have at most this size. Division by \(v_0m\) gives (21). Its exponent \(-1/2+4\beta\gamma\) is strictly negative. Thus the matching-law error vanishes uniformly in that integer-thickness regime, independently of which comparison density is used.

## Actual endpoint entropy window

Equation (22) uses the original accepted \(W_{N,h}\), with \(\varepsilon_{\rm inf}=W_{N,h}d^2\) and \(A=2C_Emd^2\). Its conditions \(d\le1/3\) and \(\varepsilon_{\rm inf}\le1/(4e)\), coefficients \(8,5,4\), and directed-entropy sum are copied in the correct normalization. Each actual directed entropy in (19) is bounded by this sum. The zero-separation case is correctly separated.

For the stated thickness regime, \(W_{N,h}=O(\log m)\). Let \(L=\log m\). Condition (23) implies

\[
\varepsilon_{\rm inf}=O(d^2L)=o(m^{-1/2}),
\qquad
\varepsilon_{\rm inf}A L=O(md^4L^2)\longrightarrow0.
\]

The logarithmic term also vanishes after the extra factor \(L\): once \(\varepsilon_{\rm inf}\le m^{-1/2}<e^{-1}\), monotonicity of \(x\log(1/x)\) on that interval gives

\[
L\varepsilon_{\rm inf}\log(1/\varepsilon_{\rm inf})
\le\frac{L^2}{2\sqrt m}\longrightarrow0.
\]

The remaining terms are smaller, and all smallness conditions in (22) eventually hold. Consequently \(\mathfrak h_N\mathcal J_{N,h}\to0\). Together with (21), this proves both absolute transported conclusions (24), uniformly over saturated as well as interior amplitudes. Uniformity over all smaller amplitude differences follows from the same estimates; within the required small interval the entropy remainder \(\varepsilon[8+4\log(1/(4\varepsilon))]\) is increasing, and its additional amplitude term is nonnegative and increasing.

With a fixed interior margin in both defining baselines, the entropy coefficient is constant. Under (25), the accepted earlier entropy bound tends to zero: \(\varepsilon_{\rm inf}A=O(md^4L)\to0\), \(\varepsilon_{\rm inf}\to0\), and its logarithmic term tends to zero. Thus (16) proves (24) in the full earlier entropy-continuity window. The plane rates \(o(N^{-1/4}(\log N)^{-1/2})\) and \(o((N\log N)^{-1/4})\) agree with (23) and (25), respectively.

## Verdict and scope

All twenty-five equations, constants, canonical domains, and limiting statements pass without correction. The result controls the absolute normalized susceptibility error computed under one actual endpoint and integrated under the other actual endpoint. It improves the susceptibility-transport amplitude window relative to the separate density-moment argument; it does not improve the endpoint entropy theorem itself. Its absolute unnormalized error need not be logarithmic, and fixed-strength endpoint transport, complete-slab logarithmic entropy, and the full bulk conformal problem remain unresolved.

Only this independent review note was written. No source, canonical file, navigation file, old proof, numerical scan, or commit was changed.
