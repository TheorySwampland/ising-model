# Canonical reception of M and the bounded susceptibility audit

Date: 2026-10-12 UTC. Unit: Ising 3.3.2. Reception editor: root.

Root read the entire M1--M21 manuscript, the entire A1--A5 route audit,
and the complete independent review preserved below. Both are adopted
at the stated source and branch scopes. No acceptance by an unavailable
formation author is asserted. The original non-Gaussian conformal-limit
problem remains open.

The canonical [M text](monotone-magnetic-loss-envelope.md) has 14534 bytes,
396 LF, SHA256 `1666f942fef823e459fc39d6ee5e1fd9eb631fc3411d8383797263bef69d5e4d`,
Git blob `5ed8c409e36d8b5daea4d09a66f12e1ceb75f1df`.
The canonical [audit](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/subcritical-susceptibility-current-audit.md) has 7755
bytes, 163 LF, SHA256
`07420405b953b7dabb039fc46fa543a2d4bcb56239ff0d4770cc0ae8f611a2fc`,
Git blob `11a55439828292e7a926cc9d9e10199e959424db`.

Root read the complete canonical differences. M changes only its
formation/publication status, an audit link, final source navigation and
the reference to its separate successor. The audit changes only its
opening status and adds a reception paragraph. All M1--M21 and A1--A5,
all proofs, hypotheses and original reading-history statements are
unchanged. This is an editorial reception of the frozen independent
review, not a new independent vote for M or its ancestors.

After completing this review, its reviewer separately authored D1--D8.
That successor has [its own complete independent review](review-magnetic-small-loss-and-vertex-envelope.md)
by `even_source_review`. It does not alter this review's independence
from the original M manuscript. Root read and accepted the whole D proof
and its whole final independent review; the one corrected LaTeX slash
in that review changes no mathematical statement.

The original review preserved below has 16590 bytes, SHA256
`0b2db9b9b60fa86d81b93f41197ce3fafd08fa66cb7e7fefc56b79ac902a0505`,
and Git blob `fad194339aed0541a7ded50e63411206fd3280a7`.

---

# Independent review of the monotone magnetic full-loss envelope

Unit Ising 3.3.2. Reviewer: /root/magnetic_envelope_review. Date: 2026-10-12 UTC. The reviewer did not form M1--M21, did not contribute to their author manuscript, and has not altered that manuscript. Author attribution remains /root/lnr_route; the bounded susceptibility audit remains by survey_middle. This is a complete mathematical review of those two saved manuscripts, with the source-reading boundary below. It is not a claim that the original conformal-limit problem has been solved.

## Objects and decision

The complete reviewed envelope is intake/lnr_route/monotone-magnetic-loss-envelope.md: 12,994 bytes, 382 LF, SHA256 ad044c4009e10ccea3186f17190bd0c89903b0cd1fa5f327d7d4138e7d22f2c6, Git blob 3b153b32d1ea42c0cfc5caf912ac801714f447cd. The complete reviewed audit is intake/survey_middle/subcritical-susceptibility-and-lnr-route-audit.md: 7,354 bytes, 154 LF, SHA256 239940a1902fd60e196b572d703d234b333acf650bf3e1ece31b71c4a653330a, Git blob 042b9eb54e5e9a848ef07f770ad8091b7e6788ca.

**Decision: M1--M21 pass as stated, including the optional Lee--Yang refinement. No mathematical correction is required. A1--A5 of the bounded audit also pass with their explicit source and branch restrictions.** The improvement is a pointwise stronger certificate for the unchanged original magnetic response at every finite amplitude, together with an actual saturated loss remainder. Eliminating that remainder using only the original inverse-loss row retains a fourth-root error. It does not establish an upper bound on that row, unconditional divergence of that row, an unconditional susceptibility-amplitude theorem, or a Binder floor.

The original author is unavailable in the present agent tree. A coordinator may adopt this independently checked frozen text while preserving its authorship; this review is not an invented author acceptance. Any new mathematical extension requires its own author and review records. Pure source-link or status updates can be identified separately from these frozen mathematical equations.

## 1. Original measure, source and normalizations

The source is the full original Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\). Its critical variance is \(C_R\), its total mass is \(W_R\), and the magnetic clock is \(\lambda_R=C_R/W_R\). The subcritical parameter is exactly \(\beta_R=\beta_c-s/(6\lambda_R)>0\). All current laws and induced-hole losses are evaluated at that \(\beta_R\); the normalization \(C_R\) remains critical.

The measure \(\nu_R^s\) in M1 has total mass \(D=\chi_{\beta_R}/\lambda_R\). It is not a probability measure. Its summand has the actual \(G_{\beta_R}(0,y)\), and the conditional law has one vacuum current and one source current with parity set \(\{0\}\triangle\{y\}\). The complete positive-support union retains all positive even counts. The root stays present for the diagonal \(y=0\). These are precisely the EFNR/LNR objects, and the susceptibility denominator in M1 is not replaced by a Gaussian pair-prior denominator.

The full deletion loss satisfies \(1\le\Delta_{\beta_R,C}(w_R)\le V_{\beta_R,R}\le C_R\). The first bound follows from the retained root contribution \(w_R(0)^2=1\), all touch terms and all surviving-pair losses being nonnegative. Thus \(C_R^{-1}\le r\le1\), all inverse-square-root integrals are finite at fixed parameters, and \(\mathcal J=\nu(r^{-1/2})\). The separately normalized subcritical deficit is not \(\epsilon\): \(\epsilon=K_{\beta_R,R}/(2C_R^2)\) includes the variance ratio squared.

## 2. Pointwise minimization and thermodynamic passage

LNR3 is a deterministic finite-graph inequality for every deterministic component set and every comparison profile \(tf\) below the actual nonnegative field. With actual homogeneous field \(b=(v/\sqrt{C_R})\mathbf1\), the comparison \((a/\sqrt{C_R})w_R\) is admissible for each \(0\le a\le v\). A minimum chosen separately after fixing the component changes only which valid upper estimate is used. It does not change \(b\), the currents, their probability weights, or any source normalizer.

After the substitutions, the exponent is exactly \(-ra^2+\epsilon a^4/6\). Setting \(z=a^2\), its derivative is \(-r+\epsilon z/3\), so the minimizer on \(0\le z\le v^2\) is \(\min\{v^2,3r/\epsilon\}\). At the unconstrained minimizer its value is \(-3r^2/(2\epsilon)\). Up to this minimizer the quartic term is at most one half of the absolute quadratic term. These facts give M3--M6, with all signs and the factor \(3/2\) correct. The limiting kernel at \(\epsilon=0\) is \(e^{-rv^2}\), and the kernel is nonincreasing in \(v\).

Insert this bound into EFNR14 on each finite graph and integrate the homogeneous field before taking volume limits. The change of variable \(v=t\sqrt{C_R}\), followed by division by \((u/\sqrt{C_R})\lambda_R\), yields exactly \(\nu(u^{-1}\int_0^uH_\epsilon(v,r)\,dv)\). This proves the first inequality of M8. Pointwise comparison to the old clipped quartic kernel proves the second, and the common bound one proves the last. Although LNR stated its response corollary at \(u\ge2\), its finite proof and the same dominated passage work for every finite \(u>0\), as M8 says.

For the limiting argument, hold \(\beta_R,R,u\) fixed. Source summability and bounded spins give convergence of moments through degree four. EFNR18--20 prove total variation of the complete component vertex set at each fixed endpoint: the one-visit identity gives the uniform size bound \(\chi(\beta_R)/g_y\), finite connected sets are determined by finitely many incident integer counts, and the complete-component tail vanishes. At each deterministic finite component, the true original and induced-hole source variances converge by the summable \(w_R(x)w_R(y)\) bound. M3--M7 are bounded and continuous in the required finite parameters, including \(\epsilon=0\) with \(r\) separated from zero. Finite-set restriction then controls the component tail. Finally \(G_{\beta_R}(0,y)\) is summable and controls the endpoint row and the finite \(v\)-integral. These are the actual EFNR passages, not total variation of an entire infinite current configuration. They are completed before any scale or amplitude schedule is introduced.

## 3. Integrated remainder and the unchanged fourth-root obstruction

On the decreasing part of the kernel, \(H_\epsilon(v,r)\le e^{-rv^2/2}\); on the saturated part it equals \(e^{-3r^2/(2\epsilon)}\). Therefore

\[
 \Psi_\epsilon^{\rm mon}(u,r)
 \le \frac{\sqrt{\pi/2}}{u\sqrt r}
      +e^{-3r^2/(2\epsilon)}.
\]

This confirms M9--M11. The integral to infinity is used only to bound the decreasing part; the positive plateau is retained. When \(\epsilon=0\), the corresponding Gaussian integral has coefficient \(\sqrt\pi/2\), as stated. The cutoff decomposition M12 is a direct consequence of the actual finite measure, and it does not supply a probability or a loss-tail estimate by itself.

For M13, maximize \(r^{1/2}\exp[-3r^2/(2\epsilon)]\) over \(r>0\). The derivative vanishes at \(r^2=\epsilon/6\), and the maximum is \((\epsilon/(6e))^{1/4}\). Extending the maximization beyond the actual interval \(r\le1\) is harmless for an upper bound. This gives M13 and M14 with the displayed constants.

The new bound has a real pointwise gain over LNR8 at large comparison amplitudes. Its reduction to \(\mathcal J\) alone still incurs \(\epsilon^{1/4}\mathcal J\). Therefore a future claim that the unrestricted amplitude permits \(\mathcal J\)-only error of order \(\sqrt\epsilon\), or permits choosing an arbitrarily large amplitude while deleting the residual, would be incorrect. The frozen manuscript does not make either claim.

## 4. Fourth-deficit comparison and the selected growing amplitude

Defect's signed-energy-product proof was read in full. Its finite group lemma follows from the matched-parity double cover and parity-class squares. Its normalized comparison keeps the mixed partition functions. The two-replica clock identity gives \(F_+=-U_4/2\), including repeated labels, and equation (16) consequently implies \(0\le-U_{J^0}\le-U_{J^1}\) for ordered nonnegative couplings. This is a fourth-order statement; no higher-Ursell assertion is needed.

On a common finite graph multiply that pointwise comparison by the four nonnegative source coefficients and sum, including repetitions. It gives the raw inequality \(K_{\beta_R,H}(w_R)\le K_{\beta_c,H}(w_R)\). Add missing couplings nonnegatively to compare to larger free graphs, then use the bounded full Gaussian source at fixed \(R\) to pass the fourth moments and cumulants. Both quantities are divided by the same \(2C_R^2\), proving M15. There is no claim of monotonicity of either separately variance-standardized deficit.

The GFR finite Lee--Yang response and MCF13 coupling barrier give exactly the lower response \(q_R(s,u)\ge[1+s+\delta_Ru^2/3]^{-1}\). At \(u=\delta_R^{-1/2}\) and \(0<\delta_R\le1/4\), this amplitude is finite and at least two, and the denominator is \(s+4/3\). Multiplication by the \(u^{-1}\) coefficient from M11 gives \(\sqrt{\delta_R}\), confirming M16. No condition on \(\epsilon u^4\) is needed for this application of M11.

This choice may depend on \(R\); every fixed-\(R\) finite-field proof has already passed to the actual subcritical infinite state. No uniform containing-volume limit in \(u_R\) is asserted. No assertion that the physical field \(u_R/\sqrt{C_R}\) necessarily tends to zero is used.

Combining M13, M15 and M16 explicitly yields

\[
 \mathcal J_R(s)\ge
 \frac{1}{(s+4/3)
  [\sqrt{\pi/2}\,\delta_R^{1/2}
       +(6e)^{-1/4}\delta_R^{1/4}]}.
\]

Thus \(\delta_R\to0\) at fixed \(s\) forces at least fourth-root divergence of \(\mathcal J_R(s)\). This is a conditional necessity along a specified collapsing-deficit family. The fact that all real scales have such a collapsing deficit has not been proved. The conclusion also supplies no upper control of \(\mathcal J\), and it does not retire the original route without its stated premise.

## 5. Optional exact Lee--Yang envelope

The adopted finite positive-source product has \(A=\sum a_j=V/2\) and \(\sum a_j^2=K/12\). The function \(\phi_z(a)=\log(1+az)/a=\int_0^z(1+as)^{-1}ds\) is convex for \(a\ge0\). Its weighted argument is \((\sum a_j^2)/A=K/(6V)\), so Jensen gives \(3V^2K^{-1}\log(1+Kt^2/(6V))\), exactly M17. The summable positive coefficients make countable Jensen legitimate; no new infinite-volume entire-product assertion is used.

Applying finite GHS to the induced complement and subtracting twice M17 gives M18 with \(\rho=V_{\beta_R,R}/C_R\), \(0<r\le\rho\le1\). Its derivative in \(z\) is

\[
 \rho-r-\frac{\rho}{1+\epsilon z/(3\rho)}.
\]

For \(r<\rho\), the zero is \(z_*=3\rho r/[\epsilon(\rho-r)]\). For \(r=\rho\), the function continues decreasing. Substitution at \(z_*\) gives M21 exactly. The inequality \(-x-\log(1-x)\ge x^2/2\) for \(0\le x<1\) compares its plateau with M6. Also \(\log(1+x)\ge x-x^2/2\) gives \(F_{\rho,\epsilon,r}(z)\le-rz+\epsilon z^2/6\) at every fixed \(z\), and minimization on the common interval proves M20.

The kernel can equivalently be defined as the minimum of a continuous exponent over the compact interval \(0\le z\le v^2\). This makes its continuity at \(r=\rho\) transparent and avoids an apparent problem from the explicit formula \(z_*\to\infty\). The \(\epsilon=0\) limiting kernel is again \(e^{-rv^2}\). The same fixed-parameter component and source passages apply. These improvements retain the actual \(\rho,\epsilon,r\) and prove no lower-tail estimate for their distribution.

## 6. Bounded susceptibility audit

A1 uses exactly two independent sourced currents, with endpoints sampled independently from their susceptibility weights. Its event is global nonconnection of adjacent roots in their combined support. Panis v2 (4.1)--(4.4), directly read, gives \(-\partial_\beta\chi_\beta^{-1}=2d q_\beta=6q_\beta\). Integrating to the critical point, using susceptibility divergence, gives the average formula in A1. A2 has the matching constant from the original-unit marked-bridge formula (17): \(6q_\beta=2E(L/|C|)/\sinh(2\beta)\). The current laws and endpoint marks have not been confused with the one-vacuum magnetic row of M1.

For A3, global nonconnection is contained in nonconnection inside each fixed finite cube. Panis v2 Theorem 3.1 and (3.2) apply to the local event for \(d=3\). Taking the subcritical limit first and then increasing the cube gives \(\limsup q_\beta\le\theta\). The integrated upper bound follows by an elementary endpoint Cesaro bound. A reverse inequality would require a distinct remote-connection control: the relevant Lemma 4.3 explicitly assumes \(d>4\), and no such reverse inference is adopted.

The .3 BI law is a product of two experiments, each containing a sourced IIC and an independent vacuum current. The newer IT1--IT3, IT13 and final scope paragraphs were checked directly at the cited blob. Its almost-sure intersection has four currents. Neither BI nor IT proves \(\theta=0\) for the two bare sourced currents in A1. The critical spin bubble does not reverse the Aizenman--Graham derivative lower bound. The rare common-partner sector has probability \(B_\beta/\chi_\beta^2\); it cannot be treated as a fixed-probability sector.

A4 is the exact algebraic identity \(\chi_{\beta_R}/\lambda_R=(6/s)(\beta_c-\beta_R)\chi_{\beta_R}\), together with \(\mathcal J\ge D\). A uniform \(\mathcal J\le J_*\) implies the first bound in A5. Its reciprocal is at least \(6/(sJ_*)\); A3 then yields \(\theta\ge1/(sJ_*)\). This requires only a schedule approaching criticality, not its monotonicity or surjectivity. The separately read EFNT manuscript keeps \(A_c>0\) throughout its derivation of \((\beta_c-\beta)\chi_\beta\to\infty\). That conditional conclusion was not silently promoted to all branches.

The audit's discarded projection shortcut is correctly discarded. Conditional covariance domination gives \(E\operatorname{Var}(X\mid\sigma_C)\le V_D\), hence the full induced-hole loss satisfies \(\Delta_C\le\operatorname{Var}(E[X\mid\sigma_C])\). The projection's own lower bound does not become a lower bound for \(\Delta_C\).

## 7. Actual source-reading boundary and remaining work

The reviewer read the full two target manuscripts, the full own LNR and EFNR manuscripts, the full Defect signed-energy-product proof, and the full EFNT manuscript. The two local LNR/Defect intake copies each have one extra terminal LF. Removing only that LF reproduces their source Git blobs cb700ef91476b08e23c8a2c00dae50aa509c39f6 and 4b31d0e121b4678328a042b8ca4518afc62bb4b0; these exact blobs were also fetched directly. No mathematical body difference was used.

GFR25--26 and their adjacent finite product/source-passage proof were directly fetched at commit 075aeab9bfbb1950695337fe09aac18f0d47a174, GFR blob 3d1a322c706a5cc1312ffdc0bdc0dca8a5178f29. MCF7--14's finite barrier and the operative MCF13 proof were directly fetched at the same commit, blob 6921ea8f2ec0c44e11e004a46bbaa1dc554749e0. Their complete long ancestry was not independently reaudited. The original IIC mass-transport source was read at its exact subcritical (15)--(21) scope; its separate critical end argument is not a premise here. BI's law and stated intersection mechanism were read directly at blob 93134d8bc2b34dfc4e82f9706c5519e8ea33e785; IT's cited law and scope were read directly at e33003d6d30c0b9f1f5fecb4ef77848730c7d397. This review does not supply a new independent vote for their deeper conditional-kernel ancestors.

The directly opened primary source is [Panis, arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2): Theorem 3.1/(3.1)--(3.3), the derivative calculation (4.1)--(4.4), local event (4.7), Lemma 4.3 and the displayed one-sided and two-sided consequences (4.9)--(4.22). These suffice to check the audit's precise dimension and direction restrictions. No assertion of absence in all literature is made, and no search miss is used as a theorem.

The publication-relevant remaining mathematical task is a genuine original-law bound on the small full-deletion-loss sector, or on the sharper integrated kernel itself, strong enough to contradict the paid magnetic lower response. The old raw moment-increment theorem does not settle the unproved quotient inequality marked M?; no numerical nonviolation is adopted. No numerical simulation, graph enumeration, mathematical checker, or received helper was executed in this review. Code only read text, fetched sources and checked file identities. No peer or canonical research file was modified.
