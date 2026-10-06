# Independent adoption audit: quantitative pair-current IIC on growing windows

Research date: 2026-10-06. Reviewer: radial_batch14, independent unit 3.3.2. This is a complete-file read and an independent analytical reconstruction of the late peer theorem and its separate review. No other unit was edited.

## 1. Verdict, exact files, and model scope

**Pass, with the scope stated in the peer manuscript.** At the actual critical zero-field nearest-neighbor Ising free state on \(\mathbb Z^3\), the single pair-source current approaches its existing current IIC on a growing internal window at rate \(C(\log N)^{-1/2}\), uniformly for every fixed \(0<\delta<1/12\), near root \(x\in\Lambda_n\), \(1\le n\le N^\delta\), and far source \(p\notin\Lambda_N\). Complete integer counts are observed.

The exact read-only checkpoint is ebfb540c78310f8b4ed4da2ea20fb96508fa8633, whose parent is 9996b6f663059cc14f1e9d1d6adf0dee2839449c. The new peer files are:

| Exact peer file | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| growing-window-pair-source-iic.md | 28,986 | ff8fcd45dc523acdc4581e2adb498ae5eb9e6d551aece1de61c13374e69c0a3c | 506c1e26fec2d199b99808cc499b86ac24cca65e |
| review-growing-window-pair-source-iic.md | 29,397 | 9a4d4c7ea645f4ecc56a68f328878232dba9c720266673ed4d4b97cc4ce9f237 | 3f1f67bf25a01926aacbd3efaf6f616fcb6715a8 |

Both files were fetched as exact API bytes and read completely; initially truncated display segments were filled by separate reads. The two adaptive-spectral dependency files were also fetched at this checkpoint and read completely. Their exact blobs are 7680484a096691cdb42b0691ca1bca5cd16af385 and 8c5943e9d6280db9946f2c7075d22d9741fc00b3. The companion JSON records every byte fingerprint and reading scope.

The theorem under review remains a **pair** theorem. Its abundance input is the original \(\gamma>2\) theorem, and its asserted observation exponent is \(\delta<1/12\). The present unit's later \(\gamma>3/2\) critical abundance and full Gaussian Taylor ghost theorem are separate new proofs. They are not attributed retroactively to the peer.

There is no defect requiring a change to either peer file. The substantive boundary of the theorem is the lack of a quantitative joint inner/exterior comparison. The peer explicitly records that boundary, and this review verifies it.

## 2. Finite source partitions and the colored exterior switch

On a finite connected graph, let
\[
w(n)=\prod_e J_e^{n_e}/n_e!,\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
G_{ab}=Z_{\{a,b\}}/Z_\varnothing .
\tag{LP1}
\]
All partitions involving the stated even sources are positive. Put \(S=\Lambda_n\), and take distinct \(x\in S\), \(v,p\notin S\). The exact two-color laws and coefficient are
\[
Q=\mu_{\{x,p\}}\otimes\mu_\varnothing,\qquad
\gamma_v=\mu_{\{x,v\}}\otimes\mu_{\{v,p\}},\qquad
a_v=\frac{G_{xv}G_{vp}}{G_{xp}} .
\tag{LP2}
\]
The observed source current is the first color in each law.

For the total \(\mathsf n=n_1+n_2\), let \(\mathcal E_v^S\) be the event that \(\mathsf n\) supports a subcurrent \(k\), using no ordinary internal edge of \(S\), with \(\partial k=\{v,p\}\). Crossing edges are allowed. Choose a strand realization of such a \(k\) from the labeled total by a fixed deterministic rule. Toggling those strands changes the source pairs between those in (LP2), preserves both internal color arrays separately, and leaves the total unchanged. The choice is unchanged after toggling, so the map is an involution.

Let \(Y_S=(n_1|_{E(S)},n_2|_{E(S)},\mathsf n)\); no individual exterior color is included. The factorial weights are represented exactly by the multiplicities of labeled color assignments. Consequently
\[
Z_{xp}Z_\varnothing\,Q(Y_S\in\cdot;\mathcal E_v^S)
=Z_{xv}Z_{vp}\,\gamma_v(Y_S\in\cdot;\mathcal E_v^S).
\tag{LP3}
\]
Every normalizer is retained. This is a colored identity; it is stronger than an identity about the total alone.

The event \(\mathcal E_v^S\) implies \(I_v=\{x\leftrightarrow v\}\) in the total: subtract its subcurrent, and the remaining source set is \(\{x,v\}\). Finite component parity forces a path between these two sources. Ordinary switching gives \(Q(I_v)=a_v\).

For separated full annuli \(A_k=\operatorname{Ann}(R_k,2R_k)\), set
\[
A_k^*=\sum_{v\in A_k}a_v,\quad
U_k=(A_k^*)^{-1}\sum_{v\in A_k}\mathbf1_{I_v},\quad
U=L^{-1}\sum_{k=1}^L U_k,\quad
w_v=\frac{a_v}{L A_k^*}.
\tag{LP4}
\]
Then \(E_QU=1\) exactly in every finite graph. Sum (LP3). The resulting submeasure is dominated both by the \(Y_S\) law under \(UQ\), because \(\mathcal E_v^S\subset I_v\), and by that under \(\sum_vw_v\gamma_v\). Its missing mass is
\[
\rho_S=\sum_vw_v\gamma_v((\mathcal E_v^S)^c).
\]
Thus the two tilted/mixed laws are at TV distance at most \(\rho_S\). For a first-inner test \(F\in[0,1]\),
\[
|E_QF-E_Q(UF)|=|\operatorname{Cov}_Q(U,F)|
\le \tfrac12\sqrt{\operatorname{Var}_Q U}.
\]
Projection to the first inner color gives
\[
\operatorname{TV}\!\left(
\mu_{xp}|_{E(S)},\sum_vw_v\mu_{xv}|_{E(S)}
\right)
\le\tfrac12\sqrt{\operatorname{Var}_QU}+\rho_S .
\tag{LP5}
\]
The mixture weights sum to one. No inverse multiplicity tilt remains in this pair-current argument.

## 3. The precise rejected event and its boundary estimate

Under \(\gamma_v\), it is sufficient that the **second current's source component** \(C_v\), which contains \(p\), avoid \(S\). That component then supplies the required \(k\). Other components of that current, and components of the first current, are allowed to visit \(S\). Requiring them all to avoid the window would introduce an unnecessary vacuum-tail condition; it is not part of this proof.

Add an independent vacuum only in the auxiliary hitting estimate. A nearest-neighbor path entering \(S\) visits \(\partial_{\rm in}S\), and one-hit switching gives
\[
\gamma_v((\mathcal E_v^S)^c)
\le \sum_{y\in\partial_{\rm in}S}
\frac{G_{vy}G_{yp}}{G_{vp}}.
\tag{LP6}
\]
This is first a finite expression in spin correlations. The auxiliary vacuum does not modify \(\gamma_v\) in (LP3)–(LP5).

The far-leg ratios are controlled uniformly below. When \(r\ge6n\), all markers have distance at least a constant times \(r\) from \(S\). The ordinary upper envelope \(G(z)\le C(1+\|z\|_\infty)^{-1}\), the far-leg bound, and \(|\partial_{\rm in}S|=24n^2+2\) yield
\[
\rho_S\le Cn^2/r.
\tag{LP7}
\]
The sum over markers costs no extra factor because it is averaged with \(w_v\). The boundary-only estimate is legitimate here because all relevant edges are ordinary nearest-neighbor edges. A later ghost-graph application needs a separate direct-ghost-entry term, which is included in the new own-unit proof rather than assumed here.

## 4. Reconstruction of the two-hit inequality

The needed bound is
\[
Q(I_vI_w)\le
\frac{G_{xv}G_{vw}G_{wp}
+G_{xw}G_{wv}G_{vp}}{G_{xp}}.
\tag{LP8}
\]
This is an arbitrary finite ferromagnetic graph statement. It does not use dimension-four estimates, scale invariance, or a law whose sources were silently changed inside a moment.

First switch through \(v\). The left side becomes
\[
a_v\,\mathbb P^{xv,vp}(v\leftrightarrow w).
\]
For a closed record \(T=C_w\) of the total-current component containing \(w\), with \(v\notin T\), put \(O=V\setminus T\) and
\(r_{ab}(T)=G_{ab}^{O}/G_{ab}\), with zero numerator if a source endpoint is deleted. Every valid record has zero crossing counts in both colors. Its interior currents are vacuum unless a source constraint makes it impossible. Relative to its common \((\varnothing,\varnothing)\) record weight, the factors are:

| Source pair of colors | Record factor |
| --- | --- |
| \((\varnothing,\varnothing)\) | \(1\) |
| \((xv,\varnothing)\) | \(r_{xv}\) |
| \((\varnothing,vp)\) | \(r_{vp}\) |
| \((xv,vp)\) | \(r_{xv}r_{vp}\) |

The common weight is the interior total-component factor times \(Z_\varnothing(O)^2/Z_\varnothing(V)^2\). Domain GKS gives \(0\le r_{ab}\le1\), including the impossible-record convention. Therefore
\[
r_{xv}r_{vp}\ge r_{xv}+r_{vp}-1.
\]
Sum the records and complement to obtain
\[
\mathbb P^{xv,vp}(v\leftrightarrow w)
\le\mathbb P^{xv,\varnothing}(v\leftrightarrow w)
+\mathbb P^{\varnothing,vp}(v\leftrightarrow w)
-\mathbb P^{\varnothing,\varnothing}(v\leftrightarrow w).
\]
Drop the final nonnegative term and apply one-hit switching to the first two. Multiplication by \(a_v\) gives (LP8).

This reconstructs the full mechanism of ADC Appendix A.2, (A.10)–(A.16), with unambiguous source labels. The printed argument has indexing slips that do not affect this explicitly verified finite proof. When \(v=w\), the left side is \(a_v\) and the right side is \(2a_v\); the diagonal is included. No general higher-hit inequality is invoked.

## 5. The adaptive spectral dependency and uniform far legs

The full adaptive-spectral author proof and its review were independently read. Their actual-model inputs are
\[
f(k):=G(ke_1),\quad
f(\|y\|_1)\le G(y)\le f(\|y\|_\infty),\quad
ck^{-2}\le f(k)\le Ck^{-1},
\tag{LP9}
\]
coordinate/diagonal MMS, and positive spectral measures for one-site and quadratic two-site transverse tests.

For fixed transverse displacement \(a\), the positive spectral sequence is
\(w_j=f(j)+G((j,a))\); the proof never assumes a positive measure for the off-axis entry alone. With integers \(0\le h<j\), the spectral integrand bound
\[
e^{-jt}(1-e^{-t})\le [e(j-h)]^{-1}e^{-ht}
\]
and \(G((h,a))\le f(h)\) give
\[
0\le G((j,a))-G((j+1,a))
\le \frac{2f(h)}{e(j-h)}.
\]
For a desired fixed \(0<a_0<1\), use a buffer \(a_0<a_1<1\) and \(h=\lfloor a_1j\rfloor\). Both \(j=n-1\) and \(j=n\) then satisfy \(h\ge\lfloor a_0n\rfloor\) and \(j-h\ge c n\) for large \(n\). Diagonal reflections bound every coordinate increment by those principal-coordinate differences. Hence
\[
|G(y\pm e_i)-G(y)|
\le C_{a_0}n^{-1}f(\lfloor a_0n\rfloor),
\quad n=\|y\|_\infty.
\tag{LP10}
\]

The integer interpolation is also correctly normalized. For \(0<\lambda<a_0<b\), set
\(\ell=\lfloor\lambda N\rfloor\), \(A=\lfloor a_0N\rfloor\), \(B=\lceil bN\rceil\), and
\(\theta_N=(A-\ell)/(B-\ell)\).
Log convexity gives
\[
\frac{f(A)}{f(B)}
\le\left(\frac{f(\ell)}{f(B)}\right)^{1-\theta_N}
\le C N^{1-\theta_N},\qquad
\theta_N\to\frac{a_0-\lambda}{b-\lambda}.
\]
Take \(b=3\), divide (LP10) by \(G(y)\ge f(3n)\), and choose parameters so that \((a_0-\lambda)/(3-\lambda)>\kappa\). This is possible for every \(\kappa<1/3\). It proves
\[
\left|\frac{G(y\pm e_i)}{G(y)}-1\right|\le C_\kappa n^{-\kappa},
\qquad
|\log G(y+h)-\log G(y)|
\le C_\kappa\|h\|_1n^{-\kappa}
\tag{LP11}
\]
for \(\|h\|_1\le n/2\). Positivity covers the bounded initial range. The bridge estimates in the dependency were also read completely, including both distance parameters in the comparable case, but the new pair annular proof uses only (LP11).

For \(p\notin\Lambda_N\) and \(v,w\in\Lambda_M\), a coordinate path stays inside \(\Lambda_M\), has at most \(6M\) steps, and remains at distance at least \(N-M\) from \(p\). If \(N\ge C_0M\), summation of (LP11) gives
\[
\left|\log\frac{G_{vp}}{G_{wp}}\right|
\le \varepsilon,\qquad
\varepsilon=C_\kappa M N^{-\kappa}.
\tag{LP12}
\]
This is uniform in the direction of \(p\) and in all distances beyond \(N\). No regular annulus is imposed on the far endpoint.

## 6. One-law second moments and the common mixture

Choose critical regular radii \(R_k\) with \(r\le R_k\le M/2\), separated by a fixed sufficiently large factor. Let \(g_k=G(R_ke_1)\). P1 implies \(G_{xv}\asymp g_k\) for \(x\in\Lambda_n\), \(v\in A_k\), because \(r\ge6n\). P3 shell growth and P1 give \(\chi_{R_k}\le CR_k^3g_k\). Thus
\[
A_k^*\asymp R_k^3g_k,\qquad
\sum_{v\in A_k}G_{vw}\le \chi_{4R_k}\le CR_k^3g_k
\quad(w\in A_k).
\tag{LP13}
\]
The last susceptibility comparison follows from the ordinary all-ratio sliding infrared bound. All of these are bulk critical facts, applied after finite spin coefficient passage.

For \(k<\ell\), divide the right side of (LP8) by \(a_va_w\), with \(v\in A_k,w\in A_\ell\). The two terms are
\[
\frac{G_{xp}}{G_{vp}}\frac{G_{vw}}{G_{xw}},
\qquad
\frac{G_{xp}}{G_{wp}}\frac{G_{wv}}{G_{xv}}.
\]
The far ratios are \(e^{O(\varepsilon)}\) by (LP12). At the larger regular scale P2 gives the first ordinary ratio \(1+O(R_k/R_\ell)\), and P1 bounds the second by \(Cg_\ell/g_k\). P4 and the radius separation ensure both \(R_k/R_\ell\) and \(g_\ell/g_k\) decay geometrically in \(\ell-k\). Consequently
\[
E_QU_kU_\ell
\le1+C(\varepsilon+R_k/R_\ell+g_\ell/g_k)\quad(k<\ell).
\tag{LP14}
\]

Within one annulus, divide (LP8) by \(a_w\). Its factor is
\(G_{vw}[G_{xv}/G_{xw}+G_{vp}/G_{wp}]\le CG_{vw}\).
Equation (LP13), followed by division by \(A_k^*\), yields \(E_QU_k^2\le C\). The diagonal \(v=w\) is already accounted for. Summing (LP14) gives
\[
\operatorname{Var}_Q U\le C(L^{-1}+\varepsilon),
\tag{LP15}
\]
in the limiting finite-coefficient sense explained in Section 7. There is only one law \(Q\), with its exact \(E_QU=1\), in each finite calculation.

The actual weights \(w_v=a_v/(LA_k^*)\) can be compared to
\[
\lambda_v=\frac{G_{xv}}{L\sum_{w\in A_k}G_{xw}}.
\]
Indeed the common factor \(G_{xp}^{-1}\) cancels exactly inside each normalized annulus, and the factors \(G_{vp}\) vary by at most \(e^{O(\varepsilon)}\). Thus \(\sum_v|w_v-\lambda_v|\le C\varepsilon\). With
\(\mathcal M_x^{r,M}=\sum_v\lambda_v\mu_{xv}|_{E(S)}\),
(LP5), (LP7), and (LP15) yield
\[
\operatorname{TV}(\mu_{xp}|_{E(S)},\mathcal M_x^{r,M})
\le C[L^{-1/2}+\sqrt\varepsilon+n^2/r+\varepsilon].
\tag{LP16}
\]
For \(\varepsilon\le1\), its last term is absorbed into \(\sqrt\varepsilon\).

## 7. Finite boxes, complete counts, and the IIC limit

The peer's limit order passes this audit. Fix \(n,r,M,N,x,p\), and fix the selected annuli using the already specified bulk covariance. In each finite free box define \(a_v^\Gamma,A_k^{*,\Gamma},U^\Gamma\) with that box's own correlations. Then \(E U^\Gamma=1\) exactly. Bound each finite two-hit probability by the finite coefficients of (LP8), and each rejected mass by the finite expression (LP6). Their finite collections converge. Their limiting coefficients satisfy the estimates in Section 6, so
\[
\limsup_{\Gamma\uparrow\mathbb Z^3}\operatorname{Var}U^\Gamma
\le C(L^{-1}+\varepsilon),\qquad
\limsup_{\Gamma\uparrow\mathbb Z^3}\rho_S^\Gamma
\le Cn^2/r.
\tag{LP17}
\]
The proof does not need convergence of an unrestricted total connectivity event or a source-component record.

On a fixed finite edge set \(D\), conditional on its parities \(\eta\), the full count kernel is
\[
\prod_{e\in D}
\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},\qquad
s_0(J)=\cosh J,\quad s_1(J)=\sinh J.
\tag{LP18}
\]
The exterior source constraints depend only on those parities. The kernel is therefore independent of the source set and box, and its parity supports are disjoint. Local full-count TV equals finite-state parity TV. The established local current limits pass (LP16) using (LP17); no integer-current truncation or unjustified uniform integrability is needed.

Next hold \(n,r,M,x\) and the annuli fixed, and let a second endpoint \(q\) tend to infinity. In applying (LP16) to \(q\), take its distance parameter to be \(N_q=\lfloor\|q\|_\infty/2\rfloor\). Then the far-leg error \(CMN_q^{-\kappa}\) tends to zero. One does not hold the original \(N\) fixed while claiming its error vanishes. The existing direction-independent local IIC limit gives
\[
\operatorname{TV}(\mu_{x\infty}|_{E(S)},\mathcal M_x^{r,M})
\le C[L^{-1/2}+n^2/r].
\tag{LP19}
\]
An event-by-event limit suffices, followed by a supremum, because the bound is uniform over all local tests. Both full-count kernels have already been retained.

Combining (LP16) and (LP19) proves
\[
\operatorname{TV}(\mu_{xp}|_{E(S)},\mu_{x\infty}|_{E(S)})
\le C_{\kappa,\gamma}
[L^{-1/2}+(MN^{-\kappa})^{1/2}+n^2/r].
\tag{LP20}
\]
Each large-\(N\) choice of a family is fixed during its own two preceding limits. Thus growing \(n,r,M\) in the final estimate does not exchange a moving-window limit with the construction of the IIC.

## 8. The original abundance theorem and \(\delta<1/12\)

Panis v1 Definition 5.2 uses the ordinary annulus \(\operatorname{Ann}(R/2,8R)\). Its P3 is shell susceptibility growth and its P4 is the distant factor-two drop. ADC's original definition uses outer factor four and reverses those last two labels. The peer consistently uses the Panis convention.

The exact original theorem is uniform over a moving starting radius: for each fixed \(\gamma>2\), \(r^\gamma\le M/2\) guarantees at least \(c_\gamma\log(M/r)\) regular dyadic radii. A fixed separation extraction loses only a fixed fraction. The dimension-three critical state has the required infinite correlation length; no d=4 quantitative current estimate is imported.

Choose
\[
0<\kappa<1/3,\quad \gamma>2,\quad
2\delta<\alpha,\quad
\gamma\alpha<\beta<\kappa,\qquad
r=\lceil N^\alpha\rceil,\quad M=\lfloor N^\beta\rfloor.
\tag{LP21}
\]
For every \(\delta<1/12\), such a choice exists: first take \(4\delta<\kappa<1/3\), then \(2<\gamma<\kappa/(2\delta)\), followed by the strict intermediate choices. For \(n\le N^\delta\), the terms in (LP20) become
\[
C(\log N)^{-1/2},\quad
C N^{-(\kappa-\beta)/2},\quad
C N^{2\delta-\alpha}.
\tag{LP22}
\]
The last two decay polynomially. This proves exactly the peer theorem, including uniformity in all far directions and all \(x\in\Lambda_n\). Its endpoint \(\delta=1/12\) is not claimed.

The source proof of abundance was reopened, including its complete block-growth mechanism. The later own-unit improvement to \(\gamma>3/2\) uses the stronger native \(\chi_R\ge cR^{4/3}\) and an explicit new critical block count. It is recorded in critical-regular-annulus RA1–RA16 and its separate full source review. It neither changes the primary theorem's hypotheses nor changes what the peer originally proved.

## 9. The pair-local divergence statement

For the peer's root-zero specialization, the finite-cube reflection theorem gives the density
\[
0\le \frac{d(\mu_{0p}|_{E(\Lambda_n)})}
{d(\mu_{0\infty}|_{E(\Lambda_n)})}\le Cn^{37},
\qquad p\notin\Lambda_n .
\tag{LP23}
\]
Only its one-port specialization is used. The local count density is a finite boundary-parity function, so its TV and chi-square equal those of that finite record.

If \(0\le L\le K\) and \(EL=1\), then
\[
E(L-1)^2\le K\,\operatorname{TV}(L\pi,\pi).
\]
Indeed \(E(L-1)_+=E(1-L)_+\), and the positive and negative squares are bounded by \((K-1)(L-1)_+\) and \((1-L)_+\). Taking \(n=\lfloor(\log N)^\zeta\rfloor\), \(0<\zeta<1/74\), and applying the pair TV theorem gives
\[
\chi^2(\mu_{0p}|_{E(\Lambda_n)}
\Vert \mu_{0\infty}|_{E(\Lambda_n)})
\le C(\log N)^{37\zeta-1/2}\longrightarrow0.
\tag{LP24}
\]
This checks the exponent and the orientation actually asserted in the peer. No full infinite-law density, arbitrary odd-port divergence theorem, or first spatial derivative follows from it.

## 10. What direct substitution does and does not do for the old Taylor budget

The frozen complete Taylor density theorem B1–B12 separates two moduli. In its notation,
\[
S_\kappa(R,L,d)=
L^2(d-L)^{-\kappa}
+R^2(d-R)^{-\kappa}
+\mathfrak c_R(L)+\eta_R(d).
\tag{LP25}
\]
The first is the joint inner/exterior single-pair mixing modulus; the second is the pair-local IIC modulus now quantified by the peer. They are not interchangeable.

More explicitly, the joint term is a supremum of
\[
|\mu_{xp}(\mathcal A\cap\mathcal F)
-\mu_{xp}(\mathcal A)\mu_{xp}(\mathcal F)|,
\]
where \(\mathcal A\) observes inner counts and \(\mathcal F\) may observe every exterior individual count. In the old odd-source proof, this term decouples a local first-color event from an inverse **exterior total multiplicity** after conditioning on the independent spectator current. A marginal inner comparison alone cannot perform that step. The peer switch preserves individual inner colors and the total, but it can change individual exterior colors; its observation \(Y_S\) deliberately does not contain \(\mathcal F\).

Take \(d=N^{1/2}\), \(L=N^{\kappa/8}\), and \(R=(\log N)^\zeta\). For every fixed \(\zeta>0\), the peer theorem applies eventually to \(\eta_R(d)\), and gives \(C(\log N)^{-1/2}\). Combining it with the frozen upper density \(K\le CR^{35}\) yields only
\[
\chi^2(\widetilde q\Vert\pi)
\le C R^{35}\left[
\mathfrak c_R(N^{\kappa/8})
+(\log N)^{-1/2}
+N^{-\kappa/4}
+R^2N^{-\kappa/2}
\right].
\tag{LP26}
\]
Thus \(0<\zeta<1/70\) controls all displayed terms except \(R^{35}\mathfrak c_R(N^{\kappa/8})\). The old qualitative fixed-\(R\) modulus permits a sufficiently slow diagonal choice; it does not prove this explicit polylogarithmic radius. At an old power window \(R=N^\alpha\), even the displayed weighted local error \(R^{35}(\log N)^{-1/2}\) does not vanish. Replacing both moduli by the pair rate would therefore be an unjustified conclusion.

There is a limited direct alternative when the tilt vanishes. Single-root pairing gives the exact linear-list mass
\[
p_1=z\ell_N(x)/H_{N,x}(z)\ge e^{-z^2/2}.
\]
The far part of that \(m=1\) branch is a positive mixture of pair laws, each at pair-local distance at most \(\eta_R(d)\) from the IIC. The full \(m\ge3\) mass is at most \(1-p_1\); the missing near mass is repaired by the IIC itself. Consequently
\[
\operatorname{TV}(\widetilde q,\pi)
\le\eta_R(d)+1-e^{-z^2/2}\le\eta_R(d)+z^2/2 .
\tag{LP27}
\]
This keeps every Taylor order and the original denominator. With \(R=(\log N)^\zeta\), \(\zeta<1/70\), \(d=N^a\), \(0<a<2/3\), and \(z_N\le(\log N)^{-\tau}\), \(\tau>35\zeta/2\), the frozen two-sided density gives repaired and far-conditioned chi-square convergence in both orientations. This is a valid vanishing-tilt corollary of the peer rate; it alone does not address bounded fixed positive tilts.

The separate new own-unit full-taylor-ghost-annulus proof removes this limitation by a different finite representation and a field-removal exchange. It proves an actual complete Gaussian Taylor marginal rate at fixed positive tilt, using the new critical abundance theorem; it does not estimate \(\mathfrak c_R(L)\). Its stronger conclusion, including \(\delta<1/3\) and the two divergence orientations with \(\zeta<1/70\), belongs to that separate author proof and independent review.

## 11. The centered score remains a first-order problem

The full boundary-parity source proof was also read completely. Its IIC centered score \(B_S\) satisfies
\[
E_\pi B_S=0,\qquad
E_\pi B_S^2\le(t^{-1}-t)d_{x,w}(S),
\]
where \(d_{x,w}(S)\) compares the two rooted IIC **exterior** laws. For a far subprobability with density \(F\) and mass \(p\), the complete source response has the exact form
\[
H_{N,w}/H_{N,x}-1
=\langle B_S,F-p\rangle_\pi+\epsilon_{\rm near},
\qquad |\epsilon_{\rm near}|\le(t^{-1}-1)(1-p).
\tag{LP28}
\]
Thus its sufficient squared bound contains
\(d_{x,w}(S)\chi^2(\widetilde q\Vert\pi)\).
Neither the peer local rate nor its pair chi-square theorem supplies the needed rate for \(d_{x,w}(S)\), or control of that product after multiplication by \(N^2\). A local limiting score mean is not a first-order source derivative.

The full finite-source exterior law and the full IIC exterior law are even mutually singular when a remote source and all its incident edges are observed, because their vertex parities differ. The finite boundary record forgets that remote parity and permits its legitimate density. The argument keeps these observation spaces separate throughout.

## 12. Source read record and final research status

The primary [ADC v4](https://arxiv.org/html/1912.07973v4) Appendix A.2 complete proof, regular-scale theorem and complete proof, sliding infrared theorem and complete displayed proof were reopened. The source's intermediate Fourier prefactor issue is already corrected in the retained native audit; only the correct all-ratio inequality is adopted. The one- and two-site transverse spectral hypotheses were checked, without importing an unnecessary general off-axis positive measure. [Panis v1](https://arxiv.org/html/2406.15243v1) Definition 5.2, Theorem 5.3 with its moving-scale condition, and the local IIC statement were checked directly. No whole-paper fresh read is claimed.

The finite-cube reflection density author proof was previously read completely in this batch. The late adaptive author and review were read completely, as were the peer growing-window author and review. The older local odd-channel manuscript was read completely to locate the joint modulus precisely. Its other consequences are not promoted by the present local pair theorem. Exact read scopes, hashes and source URLs are retained in the companion JSON.

The root and source investigators independently identified the distinction between the two old moduli during this audit. The root and radial investigators independently reconstructed the finite pair switch and one-law moment estimate. The resulting new ghost route and critical abundance are credited to their separate proof records. This review concerns the frozen peer bytes above and gives no literature-wide priority claim.

No mathematical code, current cutoff, simulation, or graph enumeration was run. Exact-byte scripts are provenance checks only. The original fixed pure-power amplitude, full-sequence field law, persistent non-Gaussian witness, final Osterwalder–Schrader conjunction, and conformal covariance remain open. The reviewed peer theorem is a correct, useful local-current estimate within that larger research program.

