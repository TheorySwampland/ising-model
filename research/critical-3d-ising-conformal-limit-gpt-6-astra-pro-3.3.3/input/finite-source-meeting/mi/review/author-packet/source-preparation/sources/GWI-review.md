# Independent review: growing-window pair-source IIC convergence

Reviewed 2026-10-06 by the source-multiplicity investigator. This is a complete mathematical review of the frozen [growing-window-pair-source-iic.md](../../../../../../../work/growing-window-pair-source-iic.md), after the targeted collaborative checks disclosed in its final section. The author is the reflected-multipoint investigator. The review reconstructs the finite identities and the limiting argument; it does not use another investigator's acceptance as evidence.

## 1. Fixed object, verdict, and exact scope

The reviewed author object is:

| Field | Frozen value |
| --- | --- |
| File | work/growing-window-pair-source-iic.md |
| Bytes | 28,986 |
| Lines | 646 |
| SHA256 | ff8fcd45dc523acdc4581e2adb498ae5eb9e6d551aece1de61c13374e69c0a3c |
| Git blob | 506c1e26fec2d199b99808cc499b86ac24cca65e |

**Verdict: accepted for the stated actual critical three-dimensional conclusions. No author revision is required.** In the prescribed critical free nearest-neighbor Ising model on \(\mathbb Z^3\), the proof establishes, for every fixed \(0<\delta<1/12\),

\[
\sup_{\substack{1\le n\le\lfloor N^\delta\rfloor\\
x\in\Lambda_n,\ p\notin\Lambda_N}}
\operatorname{TV}\bigl(
\mu_{xp}|_{E(\Lambda_n)},\mu_{x\infty}|_{E(\Lambda_n)}
\bigr)
\le C_\delta(\log N)^{-1/2}
\tag{R1}
\]

for sufficiently large \(N\). The observation is the complete integer count vector of the first, sourced current on the internal edges of the window. The source law has exactly one near endpoint and one far endpoint.

For root \(0\), the already proved local density bound implies, with \(n=\max\{1,\lfloor(\log N)^\zeta\rfloor\}\) and \(0<\zeta<1/74\),

\[
\sup_{p\notin\Lambda_N}
\chi^2\bigl(
\mu_{0p}|_{E(\Lambda_n)}
\ \Vert\ \mu_{0\infty}|_{E(\Lambda_n)}
\bigr)
\le C_\zeta(\log N)^{37\zeta-1/2}\longrightarrow0.
\tag{R2}
\]

These conclusions are uniform in the location and direction of the far endpoint. They give no rate for the joint inner/outer mixing modulus used with several odd remote sources, and no mesh-first-order signed response estimate. The proof also makes no global likelihood comparison between the finite-source current and the IIC.

The author's discussion before equation (40) is correct when its varying auxiliary outer scale is made explicit: for a second endpoint \(q\to\infty\), take \(N_q=\lfloor\|q\|_\infty/2\rfloor\). Section 8 below spells out this step. It is an expansion of the stated limiting argument, rather than a change to the frozen author object.

## 2. Inputs and their applicability

The relative estimate used throughout is the proved bulk result in [adaptive-spectral-regularity.md](../../../../../../../work/adaptive-spectral-regularity.md), equations (10)–(11): for every fixed \(0<\kappa<1/3\), a unit displacement at distance \(D\) changes \(G\) by relative \(O_\kappa(D^{-\kappa})\). Its already reviewed scope is the actual critical free nearest-neighbor model, without a pure-power hypothesis.

For \(v,w\in\Lambda_M\) and \(p\notin\Lambda_N\), choose a coordinate path from \(v\) to \(w\) lying in \(\Lambda_M\). It has at most \(6M\) edges, and each displacement from \(p\) has norm at least \(N-M\). For \(N\ge C_0M\), the single-step relative errors are small and may be converted to logarithmic errors and summed. Thus

\[
\left|\log\frac{G_{vp}}{G_{wp}}\right|
\le C_\kappa MN^{-\kappa}=:\epsilon.
\tag{R3}
\]

This verifies author equation (6) without assuming that an arbitrary \(v-w\) satisfies a Euclidean or \(\ell^1\) restriction with the same numerical constant. It also verifies uniformity when \(p\) is much farther than \(N\). Only full-space correlations enter this estimate.

The primary regular-scale input was independently read in [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Definition 5.2 and Theorem 5.3. At \(\beta_c\), it applies in \(d=3\) for fixed \(\gamma>2\) and \(r^\gamma\le M/2\). Panis's numbering is P1 comparability, P2 relative gradient, P3 susceptibility growth, and P4 separated-scale decay; the last two numbers differ from ADC's numbering. Panis Theorem 3.1 supplies the direction-independent current IIC limit in every \(d\ge3\). Its one-endedness proposition is not used.

The one-hit and two-hit current formulas were independently read with the complete finite proof in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Appendix A.2, Proposition A.3, equations (A.10)–(A.16). The second-moment calculation was compared with Proposition 6.6, equations (6.24)–(6.30). The finite two-hit mechanism has no dimension-four hypothesis. The author correctly rederives its use on full annuli with the retained error \(\epsilon\), rather than substituting those annuli into a theorem about far-endpoint-dependent admissible sets.

No quantitative three-dimensional crossing theorem, higher-hit extension, finite-box MMS estimate, or finite-box relative-gradient estimate is imported into this argument.

## 3. Exact finite switching on the correct colored observation

Fix a finite graph with positive required source partitions, \(x\in S\), and distinct \(x,z,p\), with \(z,p\notin S\). In this section all \(Z\)'s and \(G\)'s belong to that one graph. Write

\[
Q=\mu_{xp}\otimes\mu_0,\qquad
\gamma_z=\mu_{xz}\otimes\mu_{zp},\qquad
a_z=\frac{Z_{xz}Z_{zp}}{Z_{xp}Z_0}
=\frac{G_{xz}G_{zp}}{G_{xp}}.
\tag{R4}
\]

For \(\mathsf N=n_1+n_2\), let \(\mathcal E_z^S\) be the existence of a subcurrent \(k\le\mathsf N\) with source set \(zp\) and zero counts on \(E(S)\). Crossing edges remain available. The observation

\[
Y_S=\bigl(n_1|_{E(S)},\,n_2|_{E(S)},\,\mathsf N\bigr)
\tag{R5}
\]

retains each local color separately, and only the total outside the internal edge set. It is not the full colored configuration space.

To check the raw identity, fix each total count \(\mathsf N_e\) and label its strands \(1,\ldots,\mathsf N_e\). Each assignment of those strands to two colors has common weight

\[
\prod_e\frac{J_e^{\mathsf N_e}}{\mathsf N_e!}.
\]

For a fixed pair of integer color counts, there are \(\prod_e\binom{\mathsf N_e}{n_{1,e}}\) such assignments; multiplication gives precisely \(w(n_1)w(n_2)\). Thus there is no missing binomial, factorial, or normalization factor.

On \(\mathcal E_z^S\), fix a feasible strand subset by a deterministic ordering depending only on the labeled total. Toggle the colors of that subset. Its boundary is \(zp\), so the first color's boundary changes from \(xp\) to \(xz\), and the second's from \(0\) to \(zp\). The selected subset and all total counts are unchanged by the map, making it an involution. No internal strand is toggled, so both local integer count vectors in (R5) are unchanged. The shared source \(z\) in the target pair of colors causes no exception.

Consequently, for every bounded function of (R5),

\[
E_Q[\mathbf1_{\mathcal E_z^S}F(Y_S)]
=a_zE_{\gamma_z}[\mathbf1_{\mathcal E_z^S}F(Y_S)].
\tag{R6}
\]

This is author equation (9) after division by \(Z_{xp}Z_0\). It proves preservation of the complete inner colors, rather than merely preservation of the total or its positive support.

Both total source sets are \(xp\). On \(\mathcal E_z^S\), the nonnegative current \(\mathsf N-k\) has boundary \(xz\), and hence contains an \(x\)-to-\(z\) path in the finite graph. Thus \(\mathcal E_z^S\subset I_z:=\{x\leftrightarrow z\}\). Unrestricted switching gives \(Q(I_z)=a_z\). Under \(\gamma_z\), the second color's \(zp\) source component supplies \(k\) whenever that component avoids \(S\). Therefore

\[
\gamma_z((\mathcal E_z^S)^c)
\le\mu_{zp}(C_z\cap S\ne\varnothing).
\tag{R7}
\]

This sufficient event imposes no condition on vacuum components that meet \(S\), and no condition on how far the first color wanders. The observation space and the weaker failure event are consistent with one another.

## 4. Common submeasure, missing mass, and local comparison

Take disjoint marker sets \(\mathcal A_1,\ldots,\mathcal A_L\). Define every random variable below under the same \(Q\) in (R4):

\[
A_k=\sum_{z\in\mathcal A_k}a_z,\qquad
U_k=\frac1{A_k}\sum_{z\in\mathcal A_k}\mathbf1_{I_z},
\qquad U=\frac1L\sum_kU_k.
\]

All \(A_k>0\), and \(E_QU_k=E_QU=1\). Thus \(UQ\) is a probability measure. The weights \(w_z=a_z/(LA_k)\), for \(z\in\mathcal A_k\), also sum to one. On \(Y_S\), define \(\lambda=\sum_z w_z\gamma_z\).

Equation (R6) gives the common submeasure

\[
\zeta(dY_S)
=\sum_{k,z\in\mathcal A_k}\frac{Q(\mathbf1_{\mathcal E_z^S}\,dY_S)}{LA_k}
=\sum_{k,z\in\mathcal A_k}w_z
\gamma_z(\mathbf1_{\mathcal E_z^S}\,dY_S).
\tag{R8}
\]

The left side is dominated by \(UQ\), because \(\mathcal E_z^S\subset I_z\); the right side is dominated by \(\lambda\). The two probabilities therefore have the same missing mass

\[
\rho=1-\zeta(1)
=\sum_z w_z\gamma_z((\mathcal E_z^S)^c),
\qquad
\operatorname{TV}(UQ|_{Y_S},\lambda|_{Y_S})\le\rho.
\tag{R9}
\]

This is a comparison of pushforwards to (R5). Writing it on the full colored exterior would be false in general, but the author does not do so.

If \(0\le F\le1\) reads only the first color on \(E(S)\), then \(\lambda(F)=\sum_z w_z\mu_{xz}(F)\). No color is swapped at this projection. Since \(\operatorname{Var}F\le1/4\),

\[
|E_QUF-E_QF|
=|\operatorname{Cov}_Q(U,F)|
\le\frac12\sqrt{\operatorname{Var}_QU}.
\]

Taking the supremum over \(F\) proves exactly author equation (18):

\[
\operatorname{TV}\left(
\mu_{xp}|_{E(S)},\,\sum_z w_z\mu_{xz}|_{E(S)}
\right)
\le\frac12\sqrt{\operatorname{Var}_QU}+\rho.
\tag{R10}
\]

For \(S=\Lambda_n\) in the nearest-neighbor lattice, a path from a marker outside \(\Lambda_r\) that enters \(S\) must hit its inner vertex boundary \(B_n=\partial\Lambda_n\). Add an independent vacuum current only to bound the single source-current event in (R7). Ordinary switching yields, still in the finite graph,

\[
\mu_{zp}(C_z\cap\Lambda_n\ne\varnothing)
\le\sum_{y\in B_n}
\frac{G_{zy}G_{yp}}{G_{zp}}.
\tag{R11}
\]

The auxiliary current in (R11) has not been added to the target total in (R5)–(R10). After passing the finite spin coefficients to the bulk, (R3) bounds \(G_{yp}/G_{zp}\) uniformly, while the infrared bound gives \(G_{zy}\le C/(r-n)\). Since \(|B_n|=24n^2+2\) and \(\sum_z w_z=1\), the resulting bound is \(\limsup_\Gamma\rho^\Gamma\le Cn^2/r\). There is no extra factor for the number of markers, and no reciprocal \(g_*(M)\) is required. The denominator \(G_{zp}\) has been retained until the far-leg ratio estimate is applied.

## 5. Independent reconstruction of the finite two-hit input

For different markers \(z,z'\), switching the first hit gives

\[
Q^{xp,0}(I_zI_{z'})
=a_zQ^{xz,zp}(z\leftrightarrow z').
\tag{R12}
\]

The source \(z\) is shared between the two target colors. This is the reason the closed-component calculation below works with source-free interiors on every compatible record.

Let \(T=C_{z'}\) be a full component of the two-color total, and restrict to \(z\notin T\). Put \(O=\Gamma\setminus T\). Let \(H_T\) be the complete inside weight of two vacuum currents on \(T\) whose union has \(T\) as the component of \(z'\). For a singleton \(T\), this definition includes the empty inside current. Every crossing count is zero. On compatible records, the three raw factorizations are

\[
\begin{aligned}
Q^{0,0}(C_{z'}=T)
&=H_T\frac{Z_0(O)^2}{Z_0(\Gamma)^2},\\
Q^{0,zp}(C_{z'}=T)
&=H_T\frac{Z_0(O)Z_{zp}(O)}
{Z_0(\Gamma)Z_{zp}(\Gamma)},\\
Q^{xz,zp}(C_{z'}=T)
&=H_T\frac{Z_{xz}(O)Z_{zp}(O)}
{Z_{xz}(\Gamma)Z_{zp}(\Gamma)}.
\end{aligned}
\tag{R13}
\]

The middle probability vanishes when \(p\in T\): its second color would otherwise have a single source in a closed component. The last vanishes if \(x\in T\) or \(p\in T\), by the same argument for the appropriate color. In particular no claim that a current with arbitrary sources has a vacuum component interior is needed; the common source \(z\notin T\) enforces it here.

Define \(r_{ab}(T)=G_{ab}^{O}/G_{ab}^{\Gamma}\) when both endpoints remain in \(O\), and define it to be zero for the deleted-source cases just described. Then (R13) gives

\[
Q^{0,zp}(C_{z'}=T)=r_{zp}(T)Q^{0,0}(C_{z'}=T),
\quad
Q^{xz,zp}(C_{z'}=T)=r_{xz}(T)Q^{0,zp}(C_{z'}=T).
\tag{R14}
\]

Zero partition factors cause no division difficulty in the multiplicative formulas. GKS domain monotonicity gives \(0\le r_{ab}(T)\le1\). Subtract the probabilities that \(z'\) avoids \(z\) to get

\[
\begin{aligned}
&Q^{xz,zp}(z\leftrightarrow z')-Q^{0,zp}(z\leftrightarrow z')\\
&\quad=\sum_{T\ni z',\,z\notin T}
Q^{0,zp}(C_{z'}=T)(1-r_{xz}(T))\\
&\quad\le\sum_{T\ni z',\,z\notin T}
Q^{0,0}(C_{z'}=T)(1-r_{xz}(T))\\
&\quad=Q^{xz,0}(z\leftrightarrow z')-Q^{0,0}(z\leftrightarrow z').
\end{aligned}
\tag{R15}
\]

This proves author equations (23)–(24), including the terms \(x\in T\), where the loss factor is one. There is no FKG assertion for current support. The raw reconstruction also resolves the stray variable names in the displayed primary proof without relying on them.

Apply the one-hit identity to the two positive pair-current probabilities in (R15), discard the subtracted nonnegative vacuum probability, and multiply by \(a_z\). One obtains

\[
Q^{xp,0}(I_zI_{z'})
\le B(z,z')
:=\frac{G_{xz}G_{zz'}G_{z'p}
+G_{xz'}G_{z'z}G_{zp}}{G_{xp}}.
\tag{R16}
\]

For \(z=z'\), the left side is \(a_z\), while this right side is \(2a_z\) with \(G_{zz}=1\). The repeated-marker bound is therefore valid and is not excluded from the diagonal sum. No higher-hit inequality is used.

## 6. Full annuli and variance under one law

Choose separated regular dyadic radii \(r\le R_1<\cdots<R_L\le M/2\), with \(R_{k+1}\ge C_{\mathrm{sep}}R_k\), and take the full annuli \(\mathcal A_k=\operatorname{Ann}(R_k,2R_k)\). These sets are independent of \(p\) and may be used for every \(x\in\Lambda_n\). Write \(g_k=G(0,R_ke_1)\). Because \(r\ge6n\), the displacements \(z-x\) stay inside the relevant regularity interval, so P1 and (R3) give

\[
a_z=G_{xz}e^{O(\epsilon)},\qquad
A_k\asymp R_k^3g_k.
\tag{R17}
\]

For bookkeeping, use the author's pure-spin quantity \(b_{kl}=(A_kA_l)^{-1}\sum_{z\in\mathcal A_k,z'\in\mathcal A_l}B(z,z')\). Its finite-graph version bounds \(E_{Q^\Gamma}(U_k^\Gamma U_l^\Gamma)\), and it converges to this bulk expression at fixed marker sets. Thus the following applications of regularity need only hold in the critical full space.

For \(k<l\), dividing (R16) by \(a_za_{z'}\) produces exactly

\[
\frac{G_{xp}}{G_{zp}}\frac{G_{zz'}}{G_{xz'}}
+\frac{G_{xp}}{G_{z'p}}\frac{G_{zz'}}{G_{xz}}.
\tag{R18}
\]

The first far ratio is \(e^{O(\epsilon)}\). P2 at the outer regular scale compares the displacements \(z'-z\) and \(z'-x\), both in \(\operatorname{Ann}(R_l/2,8R_l)\), and bounds the other ratio by \(1+CR_k/R_l\). The second term has bounded far ratio, and P1 bounds its remaining ratio by \(Cg_l/g_k\). Weighted summation gives

\[
b_{kl}\le1+C\left(\epsilon+\frac{R_k}{R_l}+\frac{g_l}{g_k}\right).
\tag{R19}
\]

Choose \(C_{\mathrm{sep}}\) larger than the P4 separation constant. P4 at \(R_k\), using \(R_ke_1\in\Lambda_{R_k}\), gives \(g_{k+1}\le g_k/2\). Iteration is in the retained list of regular scales. It follows that

\[
\sum_{k<l}g_l/g_k\le L,\qquad
\sum_{k<l}R_k/R_l\le CL.
\tag{R20}
\]

Neither geometric sum treats every intermediate dyadic scale as regular.

For \(z,z'\) in the same annulus, a useful direct division is

\[
\frac{B(z,z')}{a_{z'}}
=G_{zz'}\left(\frac{G_{xz}}{G_{xz'}}
+\frac{G_{zp}}{G_{z'p}}\right)
\le CG_{zz'}.
\tag{R21}
\]

This incorporates the repeated-marker case. The difference \(z-z'\) lies in \(\Lambda_{4R_k}\). P3 bounds \(\chi_{R_k}\) by a constant times the susceptibility in \(\operatorname{Ann}(R_k,2R_k)\), and P1 bounds that shell and the added shell out to \(4R_k\). Hence

\[
\sum_{z\in\mathcal A_k}G_{zz'}
\le\chi_{4R_k}
\le CR_k^3g_k\le C'A_k,
\qquad b_{kk}\le C.
\tag{R22}
\]

Every sum is finite. In particular the estimate near \(z=z'\) uses the full susceptibility and is not an unjustified pointwise regularity estimate at zero.

Now expand \(E_{Q^\Gamma}[(U^\Gamma)^2]\), with all hits under that same \(Q^\Gamma=\mu_{xp}^\Gamma\otimes\mu_0^\Gamma\). Since \(E_{Q^\Gamma}U^\Gamma=1\) exactly, (R19)–(R22) and convergence of the finite spin coefficients give

\[
\limsup_{\Gamma\uparrow\mathbb Z^3}
\operatorname{Var}_{Q^\Gamma}U^\Gamma
\le C(L^{-1}+\epsilon).
\tag{R23}
\]

The off-diagonal constant contributes \(L(L-1)/L^2\), each geometric sum contributes \(O(L^{-1})\), and the \(\epsilon\) terms contribute \(O(\epsilon)\). This verifies the author's one-law second-moment calculation. No independence between hits or between scales, and no fourth moment, is asserted.

## 7. A mixture independent of the far endpoint

In the bulk, the weights from the finite identity tend to

\[
w_z=\frac{G_{xz}G_{zp}}
{L\sum_{v\in\mathcal A_k}G_{xv}G_{vp}},
\qquad z\in\mathcal A_k.
\tag{R24}
\]

The factor \(G_{xp}^{-1}\) cancels between \(a_z\) and \(A_k\), rather than being bounded separately. Define

\[
v_z=\frac{G_{xz}}{L\sum_{v\in\mathcal A_k}G_{xv}},
\qquad
\mathcal M_x^{r,M}=\sum_z v_z\,\mu_{xz}|_{E(\Lambda_n)}.
\tag{R25}
\]

Then \(w_z/v_z\) is \(G_{zp}\) divided by its average over \(\mathcal A_k\) with weights proportional to \(G_{xv}\). Equation (R3) bounds that ratio by \(e^{O(\epsilon)}\) uniformly. Therefore \(\operatorname{TV}(w,v)\le C\epsilon\). Applying the probability kernel \(z\mapsto\mu_{xz}|_{E(\Lambda_n)}\) cannot increase this variation.

After the finite-volume passage specified next, (R10), (R11), (R23), and (R24)–(R25) give

\[
\operatorname{TV}(\mu_{xp}|_{E(\Lambda_n)},\mathcal M_x^{r,M})
\le C\left[L^{-1/2}+\epsilon^{1/2}
+\frac{n^2}{r}+\epsilon\right].
\tag{R26}
\]

The mixture in (R25) depends on \(x\), the selected regular scales, and the internal observation. It does not depend on \(p\), its direction, or the relative spin normalization \(G_{xp}\). The construction uses full annuli precisely to ensure this common comparison target.

## 8. Finite volume, full counts, and the auxiliary IIC limit

For a given \(N\), first fix \(n,r,M,x,p\) and all marker sets. The scales are chosen using bulk regularity. Exhaust by finite free boxes \(\Gamma\), and define every \(a_z^\Gamma,A_k^\Gamma,U^\Gamma,w_z^\Gamma\) from the spin correlations of that same box. This preserves the exact mean-one and common-submeasure identities before any limit.

Use the finite two-hit bound to dominate moments by \(b_{kl}^\Gamma\). Use (R11) to dominate each missing component event by a finite sum of spin ratios. All sets involved in those dominating sums are fixed and finite, all full-space limiting denominators are positive, and all their spin coefficients converge. Thus (R23) and \(\limsup_\Gamma\rho^\Gamma\le Cn^2/r\) follow without convergence of the global current hit events. No interchange of a supremum over remote endpoints with the finite-volume limit is needed: fix the endpoint, obtain a bound with a uniform constant, and only afterwards take the supremum.

For completeness, the author's equation (39a) gives an exact way to keep all integer counts through this passage. If \(D\) is a fixed finite edge set and \(\eta\in\{0,1\}^D\), the outside source constraint depends on the counts on \(D\) only through \(\partial\eta\). Conditional on \(\eta\), their law is

\[
K_\eta(n_D)=
\prod_{e\in D}
\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},
\qquad
s_0(J)=\cosh J,\quad s_1(J)=\sinh J.
\tag{R27}
\]

The outside partition is constant over every count configuration with this fixed parity and cancels in the conditional law. The kernel is independent of the sources and of the surrounding volume. It may be defined for every parity even when that parity has zero probability in a particular law, since \(J_e>0\) on the observed lattice edges.

For parity laws \(\pi,\pi'\), the mixtures \(\sum_\eta\pi(\eta)K_\eta\) and \(\sum_\eta\pi'(\eta)K_\eta\) have disjoint supports between different \(\eta\)'s. Consequently their full-count TV is exactly the finite-parity TV, rather than merely bounded by it. The existing local current limits give convergence of this finite parity vector; (R27) transfers it to full-count TV. The IIC inherits the same kernel by this argument. This justifies the local finite-volume passage, the finite marker mixture, and the later IIC passage without a count cutoff, truncation error, or unproved uniform integrability claim.

After the first exhaustion, hold \(n,r,M,x\) and the same regular annuli fixed and take a different endpoint \(q\to\infty\). To interpret the author's equation (40) explicitly, set

\[
N_q=\lfloor\|q\|_\infty/2\rfloor,\qquad
\epsilon_q=C_\kappa M N_q^{-\kappa}.
\]

Eventually all geometric assumptions hold, \(q\notin\Lambda_{N_q}\), and \(\epsilon_q\to0\). Apply (R26) with this varying outer radius and the fixed mixture (R25). Panis's existing local limit, with (R27), then gives

\[
\operatorname{TV}(\mu_{x\infty}|_{E(\Lambda_n)},\mathcal M_x^{r,M})
\le C(L^{-1/2}+n^2/r).
\tag{R28}
\]

This does not regard \(C_\kappa MN^{-\kappa}\) for a fixed \(N\) as tending to zero. It reapplies the estimate at the auxiliary distance \(N_q\). The direction-independent IIC limit identifies the same measure for every sequence of \(q\)'s. Because the bound is independent of the internal test event, one may also pass event by event and take the TV supremum afterwards.

Combining (R26) with (R28), and absorbing \(\epsilon\) into \(\sqrt\epsilon\), proves the author's intermediate bound

\[
\sup_{\substack{x\in\Lambda_n\\p\notin\Lambda_N}}
\operatorname{TV}(\mu_{xp}|_{E(\Lambda_n)},\mu_{x\infty}|_{E(\Lambda_n)})
\le C_{\kappa,\gamma}
\left[L^{-1/2}+(MN^{-\kappa})^{1/2}+\frac{n^2}{r}\right].
\tag{R29}
\]

The parameters are held fixed during each of the two limits, and may then be chosen anew as functions of \(N\). Uniformity in a growing set of possible \(x\)'s comes from the preceding uniform inequalities; it is not an assumed growing-window version of Panis's qualitative theorem.

## 9. Scale selection and the endpoint \(1/12\)

Panis Theorem 5.3 applies to the interval from \(r\) to \(M/2\) when \(r^\gamma\le M/2\), for a fixed \(\gamma>2\). It supplies at least \(c_\gamma\log(M/r)\) regular dyadic radii. Thin the list by one residue class of dyadic indices modulo a sufficiently large fixed integer. This retains a fixed fraction, ensures the separation required for P2 and P4 above, and gives \(L\ge c'_\gamma\log(M/r)\). No independence or extra density hypothesis for the retained scales is needed.

For every \(0<\delta<1/12\), choose \(4\delta<\kappa<1/3\), then \(2<\gamma<\kappa/(2\delta)\), then

\[
2\delta<\alpha<\kappa/\gamma,\qquad
\gamma\alpha<\beta<\kappa.
\tag{R30}
\]

With \(r=\lceil N^\alpha\rceil\), \(M=\lfloor N^\beta\rfloor\), and \(1\le n\le N^\delta\), the strict inequalities imply \(r\ge6n\), \(M\ge2r\), \(N\ge C_0M\), \(r^\gamma\le M/2\), and \(MN^{-\kappa}\to0\) for all sufficiently large \(N\). Rounding causes only harmless fixed factors. Equation (R29) then has the three terms

\[
O((\log N)^{-1/2}),\qquad
O(N^{-(\kappa-\beta)/2}),\qquad
O(N^{2\delta-\alpha}).
\tag{R31}
\]

The last two decay polynomially, uniformly over every \(n\le N^\delta\). This proves (R1). The requirement is \(\delta<\kappa/(2\gamma)\), whose accessible supremum with \(\kappa<1/3\) and \(\gamma>2\) is \(1/12\). The author correctly keeps both inequalities strict and does not claim the endpoint.

The only use of the infinite IIC theorem in this quantitative conclusion was its fixed-window limit, taken after the finite comparison had supplied (R26). There is therefore no circular use of the growing-window claim.

## 10. The local density and the logarithmic \(\chi^2\) window

The density input in [finite-cube-reflection-polynomial-density.md](../../../../../../../work/finite-cube-reflection-polynomial-density.md), equations (26)–(29), was checked at its final pinned object. Its author proof and this reviewer's separate [complete review](../../../../../../../work/review-finite-cube-reflection-polynomial-density.md) are already frozen. Only its exact local statement is needed here, with \(k=1\), \(u=0\), and \(W=\Lambda_n\):

\[
0\le L=\frac{d(\mu_{0p}|_{E(W)})}
{d(\mu_{0\infty}|_{E(W)})}
\le K_1(n)=Cn^{20+17}=Cn^{37},
\quad E_{\mu_{0\infty}}L=1.
\tag{R32}
\]

This is a density on the complete internal current. It follows from the common conditional kernel given the odd boundary record \(T_W\), and the recovery \(T_W=\{0\}\triangle\partial n_{\mathrm{in}}\). Thus the local count and boundary-record TV and \(\chi^2\) distances agree. No density on the entire infinite colored current is asserted.

For any such density \(L\le K\), let \(X=L-1\). Then \(EX_+=EX_-=\operatorname{TV}\), \(X_-\le1\), and \(X_+\le K-1\). Consequently

\[
\chi^2=EX^2
\le (K-1)EX_++EX_-
=K\operatorname{TV}.
\tag{R33}
\]

This checks the factor under the author's convention \(\operatorname{TV}=\sup_{0\le F\le1}|\mu F-\nu F|\). In particular there is no missing factor two.

For \(n=\max\{1,\lfloor(\log N)^\zeta\rfloor\}\), any fixed positive \(\delta<1/12\) eventually has \(n\le N^\delta\). Combining (R1), (R32), and (R33) gives (R2), with exponent \(37\zeta-1/2<0\) precisely when \(\zeta<1/74\). The direction of divergence is finite-source relative to IIC. The author does not assert the reverse \(\chi^2\) bound, nor this conclusion for arbitrary moving roots or for several remote odd sources.

## 11. Remaining constraints are retained correctly

The finite switching identity preserves two inner colors and all total counts, but not each individual exterior color. Its success event only provides an exterior \(zp\) subcurrent that vanishes on the inner edge set. This is sufficient for (R10) and is not sufficient for arbitrary simultaneous inner and exterior color observations. The manuscript therefore has no quantitative bound for the old joint modulus \(\mathfrak c_n(R)\).

I directly checked author equation (51) against equation (28) of local-odd-cluster-source-channel.md. The two explicit rejection terms, the factor \(k\mathfrak c_n(R)\), and the pair-local term \(\eta_1(n,N)\) match:

\[
\eta_k(n,N)\le
C_\kappa R^2\binom{k}{2}(N-R)^{-\kappa}
+C_\kappa k n^2\binom{k-1}{2}(N-n)^{-\kappa}
+k\mathfrak c_n(R)+\eta_1(n,N).
\tag{R34}
\]

For \(k>1\), the joint term is required because a local first-color event is observed under a nonconstant inverse exterior multiplicity tilt. A rate for its unweighted marginal law does not bound that covariance. The new quantitative input replaces only the last term in (R34).

The argument also does not estimate the separate source-component return probability in the exterior annular comparison. Its absence from the inner-only bound is explained by the weaker switching success event, not by a new estimate on that return event.

Finally, the boundary-parity response identity contains a product of an IIC exterior score variance and a local density fluctuation. The logarithmic convergence in (R1)–(R2), without the required scale-dependent score budget and signed asymptotics, does not make this product small after division by the mesh squared. The scope statements about first derivatives, Ward identities, and conformal covariance are accurate.

## 12. Dependency pins, provenance, and completed verification

The central repository dependency objects inspected for this review are:

| Dependency | SHA256 | Use in this review |
| --- | --- | --- |
| adaptive-spectral-regularity.md | 3c101f452617fae515af5e563d0fab9644ecd86e3ce06bf9c389274329fee60d | Exact bulk relative-gradient theorem and displacement condition |
| local-odd-cluster-source-channel.md | d471cd3cdd87995d01569e0925fd86a5050f2f981064b744377c7fbdf4aa187c | Earlier restricted colored observation and the retained odd-source budget |
| finite-cube-reflection-polynomial-density.md | c48a86760f64fcbbb3665d8a6b24c196fdd825c22cd2726ccdac0f853a106f03 | Complete local \(k=1\) density and divergence bound |

The final density author object has Git blob 08c2cbf173a99bbccb694732d1fc05f3263b3185 and publication commit 9996b6f663059cc14f1e9d1d6adf0dee2839449c. Its cap-reflection and exterior-domain geometry were not re-enumerated or presented here as a new independent proof; the exact consequence used in (R32) was read and checked against the previous complete review.

The present reviewer participated before author freeze in targeted checks of the restricted switch, the common submeasure, the far-leg geometry, the full-annulus two-hit calculation, the scale inequalities, and the parity-conditioned count kernel. Those contributions were communicated to the author and parent. The complete frozen manuscript was then read in full and independently reconstructed in this review. Parent and author comments prompted explicit bookkeeping, including \(N_q\) in §8; their review labels were not substituted for the displayed verifications.

The finite formulas, source and partition normalizers, repeated-marker terms, and limit order have all been checked analytically. No mathematical checker, count truncation, numerical sample, graph enumeration, or additional probabilistic simulation was run. Only this review file was created; the frozen author and all earlier proof, review, index, checker, and report files were left unchanged. The accepted results are (R1) and (R2), with the single-port and local-observation restrictions stated above.
