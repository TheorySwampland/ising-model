# Independent review of the even residual certificate

Date: 2026-10-07, batch 10. Reviewer: green_interaction, not the author of the ER manuscript. **Verdict: ER1–ER25 pass complete independent mathematical review.** No required mathematical correction was found.

The reviewed [candidate](even-residual-certificate.md) has 529 lines, 26,441 bytes, SHA-256 `4ec836cc318ca86e9265707316895389415e58132492947c53ca075d845194d0`, Git blob `c3cf3fc9bc0a06153e00c557beb0471b2df83daf`. Every line was read. The finite conditional concentration argument, the two residual geometries, all displayed asymptotic powers, and the nonlinear OS transfer were reconstructed rather than accepted from their statements.

The conclusions have the declared scope. They prove concentration bounds in the actual zero-field free critical state, escape of specified raw physical representatives, and a bounded nonlinear reflection transfer at the contact normalization. They do not prove square uniform integrability, improve the fifth-power spectral bound to sixth power, rule out every physical representative of an OS vector, or provide a nonzero separated even-to-spin response.

## 1. Source adoption and the review boundary

The four peer ES/GR objects in the candidate's source table are explicitly fixed at commit `034ce36d67131b45cf5e7a38ae7e2df74ee69a1e`. Their full prior-source reading and blob verification are the ER author's recorded work. This review does not reclassify those four complete source texts, their finite programs, or the historical HQ/DF chain as independently reread in full by this reviewer.

For the new argument, the actual interfaces were independently checked against the own-unit text:

| Interface | Direct check in this review |
| --- | --- |
| CL13–CL15 | Finite conditional block decomposition, local dependence of each conditional mean, and deterministic coefficient oscillations |
| CL23–CL26 | Conditional covariance in ordinary \(L^2\), finite Taylor-product remainder, and its norm/rate distinction |
| CL35 | Exact equality of positive-gap OS classes after the local conditional projection |
| CL38–CL38a | Geometry of the second translated family and the residual-law qualification |
| H13 in [hq-audit.md](hq-audit.md) | Finite physical-edge coefficient variance bound, with \(s=\operatorname{sech}^2(6\beta_c)\) and constant \(s^2\) |
| ER2 and the inherited B interface | The actual trace-free symmetric-bond point decay, used only on the original state |

The normal inverse convergence used in ER14 is also reproved directly from the displayed actual covariance estimate. The claims about unchanged joint spectral measures and the GR Schur residual use the abstract common-Hilbert-space interface stated in the candidate: equal OS vectors in that same representation have equal matrix spectral measures. No separate proof of the historical joint spectral construction is claimed here. No new numerical checker was needed for these analytic steps.

## 2. The finite conditional concentration lemma

For separated two-site blocks, no Hamiltonian edge or observable nearest-neighbor edge joins two interiors. Conditional on their finite exterior, finite-set DLR therefore makes the block laws independent, and collecting source edges touching a block gives exactly
\[
P_b=c_b\sigma_x\sigma_y+a_b\sigma_x+b_b\sigma_y+\text{constant}.
\]
There are actually at most eleven distinct lattice Hamiltonian edges touching an adjacent pair; the manuscript's bound of twelve is a valid conservative bound. The energy oscillation between four internal states is at most \(24\beta_c\). Thus the conditional density relative to the uniform four-state law is at least \(\eta=e^{-24\beta_c}\).

For any conditional mean subtraction, the variance is the infimum over constant centers. Applying the density lower bound before taking that infimum, and using orthogonality of \(st,s,t\) under the uniform law, gives
\[
\operatorname{Var}(P_b\mid\text{exterior})
\ge\eta(c_b^2+a_b^2+b_b^2)\ge\eta c_b^2.
\]
No independence of the two spins inside a block is assumed. Their interaction and all exterior fields remain in the four-state conditional law.

For \(\xi_b=P_b-E[P_b\mid\text{exterior}]\), the bound
\( |\xi_b|\le d_b=2\sum_{e:\,e\cap b\ne\varnothing}|c_e|\)
is valid because each bond product has range of length two. Two independent conditional copies satisfy \(|\xi_b-\xi_b'|\le2D\), where \(D=\max d_b\). Hence the cosine estimate is used only in its valid range when \(|s|\le(2D)^{-1}\):
\[
|\varphi_b(s)|^2
\le1-\tfrac14s^2 E(\xi_b-\xi_b')^2
=1-\tfrac12s^2\operatorname{Var}\xi_b
\le e^{-s^2\operatorname{Var}\xi_b/2}.
\]
The square root supplies the factor \(1/4\) in ER5, and conditional independence supplies the sum of variances. This checks both the factor of two and the use of the deterministic lower budget \(V_0=\eta\sum_b c_b^2\).

The Fourier identity in ER6 is correctly normalized:
\[
L\int_{-1/L}^{1/L}(1-L|s|)e^{isx}\,ds
=\left(\frac{\sin(x/(2L))}{x/(2L)}\right)^2.
\]
It equals one at zero and is at least one half on \(|x|\le L\). The choice \(L=\max(r,2D)\) places the entire Fourier support inside the ER5 range, even for radius \(r=0\). Multiplying the interval indicator by this nonnegative kernel and integrating the Gaussian characteristic bound gives
\[
P(|F-u|\le r\mid\text{exterior})
\le C\frac{L}{\sqrt{V_0}}
\le C\frac{r+D}{\sqrt{V_0}}.
\]
The conditional center contributes only a phase. Consequently the same bound holds when the exterior term is an arbitrary exterior-measurable random variable, not necessarily a bond polynomial. This last extension is used legitimately for both residuals and for the absolutely summable Abel source.

## 3. The first residual retains a quantitative contact fluctuation

The second CL family is the translate of the first by \(4e_1\). Their second-coordinate residues differ by at least three. Thus no first-block neighbor belongs to a second-block interior, and no source edge touches both interiors. Conditional means of first-block contributions depend only on their nearest exterior neighbors. Those means are therefore measurable outside the entire second family.

This proves the exact decomposition ER8: after the first conditional projection, every second-block touching-edge polynomial remains present with its original coefficient. It is not inferred merely from limiting Gaussian-factor independence. Conditioning on the second-family exterior is consequently an admissible use of ER7.

The internal coefficient of a second-family edge is correctly collected as
\[
g_{N,i}(b)=\tfrac12N^{-3/2}
\{(\Pi h)_i(b/N)+(\Pi h)_i((b+e_i)/N)\}.
\]
For each orientation, the sublattice spacing is twelve. Summing its square and then the three orientations gives the limit
\(12^{-3}\|\Pi h\|_2^2\).
The cutoff \(|12z|_\infty\le N^2\) begins to remove terms only at physical distance comparable to \(N\), where the Schwartz tail is negligible. The source has infinitely many nonzero coefficients for general Schwartz \(h\), but their absolute sum is finite at fixed \(N\); the omitted exterior source is therefore a well-defined exterior-measurable term. Only finitely many conditioned blocks are used.

Every edge coefficient is at most \(C_hN^{-3/2}\), and only a fixed number of source edges touches each block. Thus \(D_N\le C_hN^{-3/2}\), while the conditional variance budget is bounded below by a positive constant for large \(N\). ER7 proves ER11 uniformly over interval centers and all real \(N\) beyond a test-dependent threshold.

For the raw field, an interval of radius \(K\) becomes radius \(KN^{-3/2}\) for the contact-normalized field. Substitution into ER11 yields ER12 with \(C_h(K+1)N^{-3/2}\), uniformly over deterministic centers. This is a direct probability estimate. It does not rely on convergence of second moments, and does not confuse divergent ordinary variance with failure of tightness at the normalized scale.

The same estimate implies bounded densities for subsequential normalized one-dimensional laws: apply the uniform interval estimate to open intervals and use weak convergence before shrinking their lengths. It supplies no tail uniform-integrability statement. At a positive reflection gap, multiplying the exact CL35 identity by \(N^{3/2}\) preserves the raw OS class; the interval estimate provides no lower bound for that class's norm.

## 4. Normal partial sums and their physical escape

The identity \(q_t=T^{t-1}q\) is used in one native OS space. Reflection sends a time \(t\) seed to time \(-t\); ER2 therefore gives the squared norm of a translated seed of order \((n+1)^{-5}\), and its norm of order \((n+1)^{-5/2}\). Multiplication by \(n+1\) and summation gives an absolutely convergent series with tail \(O((M+1)^{-1/2})\), proving ER14. This argument concerns the OS completion throughout.

For ordinary covariance, let \(L=M+1\) and \(S_0=\sum_{t=1}^Lt^2\). The overlap at lag \(0\le r<L\) is
\(S_r=\sum_{t=1}^{L-r}t(t+r)\).
Its difference from \(S_0\) is bounded by \(CrL^2\). For \(r\ge L\), \(S_r=0\) and the same upper bound holds. Since \(\sum_r|r||c_r|<\infty\), summing over signed lags gives
\[
\operatorname{Var}A_M=v_{\rm line}S_0+O(L^2).
\]
Each \(tq_t\) has four different physical tangential edges of coefficient magnitude \(t/2\), and edges at different times are distinct. The physical squared coefficient sum is exactly \(S_0\). H13 therefore gives the lower bound \(s^2S_0\). Dividing the preceding asymptotic by \(S_0\asymp L^3\) proves \(v_{\rm line}\ge s^2>0\), including its claimed constant. No three-dimensional contact coefficient is substituted for this line sum.

The restriction defining \(S_L^+\) keeps all conditional blocks in time at least two. Their nearest-neighbor boundary lies in time at least one, so the conditional source is a genuine finite cylinder in the strict positive-half algebra. This makes ER17 legitimate; an unrestricted block at time one would not have this guarantee.

For the additional blocks at time \(12m+6\), the first-family normal residues are \(0,1,4,8\) modulo twelve. The minimum normal separation is two, sufficient to eliminate edges between the two interiors and to prevent first-family conditional means from using any additional-block spin. Additional blocks themselves are twelve normal steps apart. Their internal source coefficient is exactly \((12m+6)/2\), so the summed squared coefficient is at least \(cL^3\), while the largest touching-edge oscillation is \(CL\). ER7 gives
\[
\sup_uP(|Z_M-u|\le K)
\le C(KL^{-3/2}+L^{-1/2})
\]
for both the original physical source and its displayed legal conditional residual. The finite-cutoff index set contains all required active first blocks at large \(L\). Thus these specified representatives escape bounded intervals even though their common OS vectors converge.

For the Abel source, the ordinary coefficient sum is finite at each \(z<1\), hence the source is bounded as a random variable. Using only finitely many additional blocks up to \(L=\lfloor(1-z)^{-1}\rfloor\), one has \(z^{t-1}\ge c>0\) in that range for \(z\) sufficiently near one. The lower variance and upper oscillation budgets remain \(cL^3\) and \(CL\), proving ER19. All remaining absolutely summable terms are exterior measurable for these selected blocks.

The displayed ordinary covariance asymptotic also checks independently. The zero-lag coefficient sum is
\[
\sum_{t\ge1}t^2z^{2(t-1)}=\frac{1+z^2}{(1-z^2)^3}.
\]
At fixed lag \(r\ge0\), the ratio of overlap to this sum is
\(z^r[1+r(1-z^2)/(1+z^2)]\), tends to one, and is at most one by Cauchy–Schwarz. Dominated convergence against \(\sum|c_r|\) gives the claimed factor \(v_{\rm line}/[4(1-z)^3]\). None of this excludes other ordinary representatives of the completed OS vector.

## 5. Exact local projection and the reflection algebra

For a finite \(D\subset\{t\ge2\}\) and a cylinder \(F\) in time at least one, finite-set DLR expresses \(P_DF\) using only the original exterior support and nearest neighbors of \(D\). These remain in the same positive-half algebra. For every positive-half \(H\), its reflection is measurable outside \(D\). Conditional orthogonality yields
\[
E[(\theta\overline H)(F-P_DF)]=0.
\]
Taking \(H=F-P_DF\) proves exact OS nullity, not just small ordinary covariance. Legal overlapping compositions preserve the class one step at a time. Consequently all reflection Gram entries and all responses to an unchanged positive-half vector are exactly preserved, and so is any optimized expression built from that same Gram and response vector.

Equal vectors in one Hilbert representation also give equal matrix spectral measures for the same commuting operators, hence the same Schur residual. This does not transfer a new source to a different native plane or change the spectral construction. The candidate correctly excludes conditioning the boundary-adjacent seed on its own time-one sites, and observes that the resulting exterior function need not remain a linear nearest-neighbor bond source with the required coefficient budget.

The nonlinear warning is essential: the exact equality is for the conditional expectation of \(f(F)\), not for \(f(P_DF)\). ER23 is reviewed separately below and does not rely on commuting these two operations.

## 6. Conditional characteristic functions in ordinary \(L^2\)

For a fixed real combination \(\sum_j t_jh_j\), CL15 gives deterministic bounds on the sums of block third absolute moments and squared block variances:
\[
C_hN^{-3/2}|t|^3,
\qquad C_hN^{-3}|t|^4.
\]
The finite products of conditional characteristic factors and of Gaussian factors have individual modulus at most one. Telescoping their difference therefore costs the sum of those deterministic remainders, without an exponential growth factor. CL23 gives an ordinary \(L^2\) conditional-variance error \(C_hN^{-1/2}|t|^2\). Since both variances are nonnegative, the map \(x\mapsto e^{-x/2}\) is Lipschitz with constant one half on the relevant range. Combining these facts proves exactly
\[
\|\varphi_N(t)-e^{-t^{\mathsf T}Ct/2}\|_2
\le C_h(N^{-1/2}|t|^2+N^{-3/2}|t|^3+N^{-3}|t|^4).
\]
This is a legitimate \(L^2\) strengthening of the earlier \(L^1\) display; it is not obtained by reversing a norm inequality. No residual moment beyond the already available construction is invoked, and \(C\) may be singular.

For compact tests with positive physical gap, all active blocks and their nearest neighbors lie in the strict positive half for sufficiently large real \(N\). The many inactive blocks in the common CL sigma-field do not add dependence: the local conditional-mean identity makes the conditional function equal to conditioning on the finite active family alone. Thus ER20 applies to the exact factorization
\[
E[e^{it\cdot\mathbf Q_N}\mid\mathcal F_N]
=e^{it\cdot\mathbf M_N}\varphi_N(t).
\]
The factor \(e^{it\cdot\mathbf M_N}\) has modulus one. Replacing the other factor by its deterministic Gaussian approximation costs the displayed ordinary \(L^2\) error, and ordinary Cauchy–Schwarz bounds the OS seminorm by that \(L^2\) norm. Multiplying by \(e^{t^{\mathsf T}Ct/2}\) proves ER23 with its exact deterministic factor. Centering each observable can at most double the error because expectations obey the same bound and the constant vector has norm one.

For a finite complex Fourier measure of compact support, both the direct Gaussian multiplier and its specified inverse are bounded. Integrating in total variation norm proves ER24 with the stated weighted error integral. Fixed support and finite total variation make that integral \(O(N^{-1/2})\). No inverse heat operator on an unrestricted function space is defined.

Finally, each bounded Fourier observable has a uniform OS norm bounded by its deterministic supremum. Expanding a Gram-entry difference and using OS Cauchy–Schwarz gives the entrywise rate. Pairing the error against any uniformly bounded OS vector gives ER25. This transfers an existing response and cannot produce a positive response from an upper error estimate alone.

The bandwidth restriction is enforced: raw-source exponentials would replace \(t\) by \(N^{3/2}t\), making both the Gaussian multiplier and the Taylor errors uncontrolled by this estimate. Real exponential tilts also lose the modulus-one argument and require further residual exponential-moment information. The candidate does not claim either extension.

## 7. Assessment of the research consequence

The probability estimates add information beyond covariance divergence: the explicit raw first residual and inverse-source representatives leave every bounded interval. Their ordinary contact fluctuations can coexist with exact equality of OS classes, because local conditional innovations are reflection-null at a positive gap. The finite Fourier transfer is a useful nonlinear extension of that exact linear statement, with a deterministic error and unchanged actual state.

None of the three mechanisms supplies the missing tail estimate, a sixth-power spectral bound, a legal small-coefficient approximation, or a positive non-Gaussian detector. The distinction between ordinary probability, conditional innovation, positive-half OS completion and the prescribed spin scaling limit is consistently retained. ER1–ER25 are approved for adoption with their stated source and scope limitations.
