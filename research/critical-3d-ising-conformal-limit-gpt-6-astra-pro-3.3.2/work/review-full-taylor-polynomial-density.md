# Independent review of the complete odd Taylor local-density theorem

Research date: 2026-10-06 UTC. Reviewer: amplitude branch, Ising unit 3.3.2, batch 14.

**Verdict: PASS for the stated actual-model local comparison and its conditional interfaces.** The complete positive Taylor sum gives the claimed polynomial upper density, and the reverse Simon–Lieb argument gives the lower density. The original unconditioned law has the stated singular part. The growing-window chi-square implication retains an unproved quantitative mixing hypothesis; the centered first-order spatial and radial conclusions remain open.

The accepted target is the complete 13-section manuscript supplied as batch14-source-full-taylor-polynomial-density.md:

| Quantity | Accepted value |
| --- | --- |
| Bytes | 29,769 |
| SHA-256 | c6f15e69ce5b1f6c8fc27b29f92fce7526007f81877889f415c3a912cbb8aa00 |
| Git blob | b628692f78ca15aa7b67753495a3cf01c1c6665f |

All equations D1–D22, L1–L16 and B1–B12 were read and reconstructed. The first consolidated version omitted the fixed mixing exponent's dependence in three constants. This review identified that omission; the author changed precisely the mixing constants in B3, B5 and B12 to \(C_{Z,\kappa}\) and appended the correction history. Those changes were read back. The density constants, Taylor-order moment constants and mathematical inequalities were unchanged. The previously supplied upper and lower derivations were also read completely but are not the accepted final authority.

## 1. Model, observation space, and native inputs

The state is always the prescribed zero-field, critical, infinite-volume free nearest-neighbor Ising state on \(\mathbb Z^3\). With
\[
f_N=V_N^{-1/2}e^{-|x|^2/(2N^2)},\qquad
\ell_N=G*f_N,\qquad
H_u(z)=E[\sigma_u\sinh(zf_N\cdot\sigma)],
\]
the variance is one, and \(H_u(z)\ge z\ell_N(u)>0\) for every \(z>0\). There is no current or source-order normalization other than the one displayed in D2. Every source occurrence remains in the ordered list; only its current boundary is reduced modulo two.

The observation window is \(W=u+\Lambda_R\), \(R\ge1\) integer. Its internal edges include every edge incident to the center \(u\). The event \(\mathsf F_d\), \(d\ge R\), excludes every occurrence in \(u+\Lambda_d\), including occurrences which would cancel in parity. Conditional on an exact far list, the source color has boundary \(\{u\}\triangle P\), and the other color is an independent vacuum current. This independence is valid here because the list restriction does not inspect the currents. It is not an assertion about a surplus-biased two-current law.

The needed native Gaussian bounds are
\[
V_N\asymp N^3\chi_N,\qquad
\sup_x(Gw_N)(x)\le C\chi_N,\qquad
\ell_N(u)\ge c_A V_N^{-1/2}\chi_N
\quad(|u|_\infty\le AN).
\]
The shell proof, Gaussian Fourier positivity, and macroscopic-root lower bound were checked in the precise source portions recorded below. They imply
\[
\frac{\sup_x\ell_N(x)}{\ell_N(u)}\le C_A,\qquad
L_N:=\sup_x\ell_N(x)\le C\sqrt{\chi_N/N^3}\le CN^{-1/2}.
\]
The box susceptibility is a sum of the same infinite-state covariance, not a finite-box susceptibility. The retained all-sequence inequalities \(\chi_N\le CN^2\) and \(\chi_N/N^{4/3}\to\infty\) have the critical free-state hypotheses required here. No susceptibility exponent, regular variation, or non-Gaussian limiting anchor is assumed.

## 2. Reconstruction of the finite-cube input

The peer finite-cube manuscript and its independent review were read in full. Its reflection comparison does not import a theorem for a nonsymmetric domain without proof. At a site plane, the right cap reflects into the left side. Freeze the unmatched left current and the paired total strand counts. Color assignments on each pair of reflected edges carry the same common weight after including their binomial multiplicity. A right-side source must connect to the plane within the right support, so its folded paired component meets the plane. Toggle one deterministically selected strand on a folded path to the first plane vertex. This preserves the paired total and unmatched current, moves the source from \(x\) to \(\theta x\), and is an involution. The source-collision case \(a=\theta x\) gives an empty output boundary and is covered by the same raw identity.

Only integer site planes are used. An odd transverse coordinate is moved to one, then joined to the axis face center by at most two edges. Consequently, within the original free cube,
\[
\max_{x\in\partial\Lambda_r}G^{\Lambda_r}(0,x)
\le t^{-2}G^{\Lambda_r}(0,re_1),\qquad t=\tanh\beta_c.
\]
The correctly normalized critical criterion is
\[
t\sum_{(b,c)\in\partial_E S}G^S(0,b)\ge1.
\]
If it failed, the native two-point Simon–Lieb inequality, translated and iterated, would give exponential full-space decay, contradicting the retained critical lower bound. A cube has exactly \(6(2r+1)^2\) oriented cut edges, one for each outward direction. Thus
\[
G^{\Lambda_r}(0,re_1)\ge\frac{t}{6(2r+1)^2}.
\]

For the punctured-bond graph \(H_W=\mathbb Z^3\setminus E(W)\), the complete-cube chain uses one outward edge and at most eight axis connections from each boundary point to a common hub. Every whole cube in that chain stays outside the hole because an unchanged anchor coordinate has absolute value at least \(R+1\) throughout it. Joining two such chains by GKS gives
\[
G^{H_W}(v,v')\ge\kappa_R
=\frac{t^{18}}{6^{16}(4R+5)^{32}}
\ge cR^{-32}
\quad(v,v'\in u+\partial\Lambda_R).
\]
The construction already lies in a finite ambient cube of radius \(5R+5\), so its passage to the selected defect free state needs no inhomogeneous IIC theorem.

The peer response proof consequently supplies, for every odd \(U\subset T\subset u+\partial\Lambda_R\),
\[
\lambda_H(U)\ge c_0R^{-1}\kappa_R^{(|U|+1)/2},
\qquad
\lambda_H(T)\ge g^H_{T\setminus U}\lambda_H(U).
\]
Every residual even moment here is positive in the connected exterior component. These are the precise inputs to D9. The older \(C_kR^{20k+17}\) statement retains its fixed-\(k\) quantifier. No uniform bound for its unspecified \(C_k\) is used in the new Taylor summation.

## 3. Raw defect normalization and complete internal counts

Work first in a finite ambient graph with the same vertex set before and after deleting \(E(W)\); isolated interior vertices remain. For raw current partition sums,
\[
a_W=\frac{Z_\varnothing(H_W)}{Z_\varnothing(\Gamma)}
=E_\Gamma\exp\!\left(-\beta_c\sum_{e\in E(W)}\sigma_{e^-}\sigma_{e^+}\right).
\]
The equal vertex sets make the usual spin-volume factors cancel. For a far source list, partition factorization at the exterior parity record \(T\) gives
\[
\Pr(T\mid\mathbf p)
=Z^W_{\{u\}\triangle T}\,a_W\,
\frac{g^H_{P(\mathbf p)\triangle T}}{g_{\{u\}\triangle P(\mathbf p)}}.
\]
Multiplying by the exact D2 list weight cancels only the last source denominator. Summing the whole positive odd series therefore gives
\[
q^{\rm far}(T)
=Z^W_{\{u\}\triangle T}a_W
\frac{E_H[\sigma_T\sinh(zY_g)]}{H_u(z)},
\qquad
g=f_N\mathbf1_{(u+\Lambda_d)^c}.
\]
Its mass is
\[
p=\frac{E[\sigma_u\sinh(zY_g)]}{H_u(z)}.
\]
The numerator in this expression is in the full state. It is not a defect-state magnetization substituted for the full source denominator.

The bulk odd-response construction, with fixed \(R\) before escape, gives
\[
\pi(T)=Z^W_{\{u\}\triangle T}a_W\lambda_H(T).
\]
Given \(T\), both internal laws have the identical full-count kernel
\(\mu^W_{\{u\}\triangle T}\). Since
\(T=\{u\}\triangle\partial n_{\rm in}\), the kernels have disjoint parity supports. Hence the Radon–Nikodym derivative on all internal integer counts is exactly
\[
F(T):=\frac{dq^{\rm far}}{d\pi}
=\frac{E_H[\sigma_T\sinh(zY_g)]}{H_u(z)\lambda_H(T)}.
\tag{RV1}
\]
All odd records have positive IIC mass by the response lower bound and positivity of the internal partition. The raw factor \(Z^W_{\{u\}\triangle T}a_W\) cancels only in RV1. This proves D8–D12 on the stated observation space, with no density of a full infinite exterior law.

## 4. Coefficientwise partial pairing and its factorial

Fix a distinct odd boundary set \(T\) and keep all \(m\) odd Taylor occurrence indices. Apply the one-mark pairing recurrence to an unpaired Taylor occurrence until none remain. Do not expand the residual \(T\)-moment. A repeated physical site causes no failure of the recurrence: pairing the chosen occurrence with another at the same site supplies a term equal to the original moment; all other terms are nonnegative. When the chosen site is unique, ordinary finite-current switching supplies the recurrence directly.

At a terminal term, precisely \(j\) distinct boundary marks form a subset \(U\subset T\) paired with Taylor occurrences; the other \(m-j=2q\) occurrences pair internally. Here \(j\) is odd. For fixed \(U\), the number of indexed pairings is
\[
\binom mj j!(m-j-1)!!
=\frac{m!}{2^q q!}.
\]
Every such partial matching is produced exactly once by choosing the next remaining Taylor index deterministically. The factor \(m!\) cancels the ordered Taylor factorial. Summing occurrence positions supplies
\(\prod_{v\in U}\ell_g^H(v)\,(v_g^H)^q\). Summing \(q\ge0\) proves coefficientwise, and therefore pointwise for \(z\ge0\),
\[
E_H[\sigma_T\sinh(zY_g)]
\le e^{z^2v_g^H/2}
\sum_{\substack{U\subset T\\|U|\ {\rm odd}}}
z^{|U|}\prod_{v\in U}\ell_g^H(v)\,g^H_{T\setminus U}.
\tag{RV2}
\]
There is no residual source-cardinality factorial.

In the application, \(v_g^H\le1\) and \(\ell_g^H(v)\le L_N\). Divide RV2 by the denominator in RV1. For each \(U\), first cancel \(g^H_{T\setminus U}\) by the product lower bound for \(\lambda_H(T)\), then use the lower bound for \(\lambda_H(U)\). Since \(H_u(z)\ge z\ell_N(u)\), this gives
\[
F(T)\le
\frac{CRe^{z^2/2}\kappa_R^{-1/2}}{z\ell_N(u)}
\sum_{\substack{j\le s\\j\ {\rm odd}}}
\binom sj(zL_N\kappa_R^{-1/2})^j,\qquad s=|T|.
\]
For \(x\ge0\),
\(\sum_{j\ {\rm odd}}\binom sjx^j\le sx e^{sx}\).
The factor \(z\) cancels, uniformly even as \(z\downarrow0\). Using
\(s\le s_R=24R^2+2\), one obtains precisely D4:
\[
F\le
Ce^{z^2/2}R s_R\kappa_R^{-1}
\frac{L_N}{\ell_N(u)}
\exp(zL_Ns_R\kappa_R^{-1/2}).
\]
The two powers are \(Rs_R\kappa_R^{-1}=O(R^{35})\) and
\(s_R\kappa_R^{-1/2}=O(R^{18})\). D5 then proves D6. Since
\(R^{18}N^{-1/2}\) is bounded at \(R\le bN^{1/36}\), the announced polynomial upper density follows without any Binder factor.

## 5. Reverse Simon–Lieb at finite test-source distance

The reverse step is valid with its displayed orientation. In a finite ambient graph, put the root \(p\notin W\) in the separating exterior \(\Gamma\setminus W\), and the target \(u\) inside \(W\). Native Simon–Lieb gives
\[
G^\Gamma(u,p)
\le\sum_{\rm cut}tG^{\Gamma\setminus W}(c,p)G^\Gamma(u,b).
\]
Attach only the retained leaf edge \(bc\) to the exterior graph. The leaf correlation is exactly \(tG^{\Gamma\setminus W}(c,p)\), and that graph is contained in \(H_\Gamma\). Domain monotonicity therefore bounds this factor above by \(G^{H_\Gamma}(b,p)\). This proves L2 with no comparison between an Ising free boundary and a Gaussian Dirichlet boundary.

Exhaust the free ambient graph with \(W,p\) fixed. With
\[
A_R=\sum_{\rm cut}G(u,b)\le CR,
\]
the resulting finite sum gives
\[
G(u,p)\le A_R\max_{b\in\partial W}G^H(b,p).
\]
The punctured-hole bound and GKS imply, for every boundary \(v\),
\[
G^H(v,p)\ge
\kappa_R\max_{b\in\partial W}G^H(b,p)
\ge\frac{\kappa_R}{A_R}G(u,p).
\tag{RV3}
\]
No escaping-source limit has been taken in RV3; it is valid for every \(p\notin W\), including a vertex adjacent to the cut. Its positive sum against \(g(p)\) proves L5.

The ordinary pairing recurrence rooted at a single escaping \(p\) gives
\[
g^H_{T\cup\{p\}}
\le\sum_{v\in T}G^H(v,p)g^H_{T\setminus\{v\}}.
\]
At fixed \(R,T\), divide by the full-space \(G(u,p)\) and pass to escape. Domain monotonicity and the fixed-root bulk ratio give \(c_H(v)\le1\). Thus
\[
\lambda_H(T)\le\sum_{v\in T}g^H_{T\setminus\{v\}}.
\]
Keep the positive linear Taylor coefficient and apply GKS for each possible \(v\in T\). The largest residual moment is at least the displayed average, yielding
\[
E_H[\sigma_T\sinh(zY_g)]
\ge\frac{z}{|T|}\min_{v\in T}\ell_g^H(v)\,\lambda_H(T).
\]
Finally \(H_u(z)\le z\ell_N(u)e^{z^2/2}\), by the full rooted pairing bound. Together with RV3 this proves the exact L11 lower bound
\[
F\ge e^{-z^2/2}\frac{\kappa_R}{A_Rs_R}
\frac{(Gg)(u)}{\ell_N(u)}
\ge c_ZR^{-35}\rho^{\rm lin}_{N,u;d}.
\]
Both the escape order and the finite-source-distance comparison have been retained.

## 6. Near occurrences, conditioning, and singularity

For completeness, the near-occurrence estimate has a direct complete-series check. Let \(B=u+\Lambda_d\), \(Y_B=\sum_{x\in B}f_N(x)\sigma_x\), and \(\ell_B(u)=E[\sigma_uY_B]\). The full rooted law gives
\[
E_{\mathcal Q}\#\{i:p_i\in B\}
=\frac{z}{H_u(z)}E[\sigma_uY_B\cosh(zY_N)].
\]
Pair the root either with the marked \(Y_B\) or with one of the other Taylor occurrences. Summing the two indexed Gaussian pairing classes yields
\[
E_{\mathcal Q}\#\{i:p_i\in B\}
\le e^{z^2/2}
\left[\frac{\ell_B(u)}{\ell_N(u)}
 +z^2E(Y_BY_N)\right].
\]
The first term is at most \(C_A\chi_d/\chi_N\), and the second at most \(C(1+d)^3/N^3\), by the native Gaussian convolution bounds. The probability of any near occurrence is at most its number, proving D18 with the original full-source normalizer.

Thus \(\delta=1-p\) controls exactly the discarded positive marginal. The repaired probability
\[
\widetilde q=q^{\rm far}+\delta\pi
\]
satisfies \(\operatorname{TV}(q,\widetilde q)\le\delta\) and
\(d\widetilde q/d\pi=F+\delta\le K+1\). The conditional law has density \(F/p\), and its estimates must retain that \(p^{-1}\).

For \(d=R\le bN^{1/36}\), both \(\delta\) and \(1-\rho^{\rm lin}\) tend to zero uniformly in the stated macroscopic roots and bounded positive tilts. Upper and lower densities therefore give L14 for both repaired and conditioned laws. If \(cR^{-35}\le L\le CR^{35}\), then
\[
D(L\pi\Vert\pi)\le\log(CR^{35}),\qquad
D(\pi\Vert L\pi)\le\log(c^{-1}R^{35}),
\]
and
\[
\chi^2(L\pi\Vert\pi)\le\sup L-1,\qquad
\chi^2(\pi\Vert L\pi)\le(\inf L)^{-1}-1.
\]
These prove the stated two entropy orientations and both chi-square costs; they are upper bounds, not convergence claims.

The singularity assertion for the original law is strict at every fixed \(N,z>0\): the list \(m=1,p_1=u\) has mass \(zf_N(u)/H_u(z)>0\) and makes the source current sourceless. Its root parity is even, whereas the IIC root parity is odd. All six incident edges are observed because \(R\ge1\). The claimed lower mass \(c_{A,Z}/\chi_N\) follows from the same Gaussian and rooted pairing estimates. This does not assert a positive limiting singular mass.

## 7. Mixing-budget averaging and chi-square constants

The fixed-source colored theorem was read in full, including the restricted exterior switch, common positive submeasure, inverse multiplicity recovery, and conditioning on the independent remote even-source spectator. Its quantitative error has coefficients
\[
C_\kappa L^2\binom{k}{2}(d-L)^{-\kappa},\quad
C_\kappa kR^2\binom{k-1}{2}(d-R)^{-\kappa},\quad
k\mathfrak c_R(L),\quad\eta_R(d).
\]
The complete rooted law satisfies
\[
\Pr(m=2j+1)\le\frac{(z^2/2)^j}{j!},
\]
so every fixed polynomial in \(m\), and hence every displayed polynomial in \(k\le m\), has a bounded expectation for \(0<z\le Z\).

The absence of an additional near-list error in B3 is exact. As signed measures,
\[
\widetilde q-\pi
=\sum_{\mathbf p\in\mathsf F_d}
\Pr(\mathbf p)\,[\mu_{\mathbf p}|_{E(W)}-\pi].
\]
The coefficients sum to \(p\), because the missing \(1-p\) mass was placed on \(\pi\). Convexity of TV permits direct subprobability averaging, with neither division by \(p\) nor an added \(\delta\). The inherited constant is \(C_{Z,\kappa}\), as corrected in the final manuscript.

For B5, \(0\le F\le K\), \(E_\pi F=p\), and
\(d\widetilde q/d\pi-1=F-p\). The two centered parts have equal mean
\(\operatorname{TV}(\widetilde q,\pi)\). Hence
\[
\operatorname{Var}_\pi F\le p(K-p),\qquad
\operatorname{Var}_\pi F
\le(K-p)E(F-p)_++pE(F-p)_-
=K\operatorname{TV}(\widetilde q,\pi).
\]
This checks the constant \(K\), with TV defined as the supremum over events. Substitution of \(F/p\) also proves both factors in B6: TV scales by \(p\), and chi-square by \(p^2\).

At \(R=N^\alpha,L=N^{\kappa/8},d=N^{1/2}\), the density is \(O(R^{35})\). Multiplying the two explicit geometric errors gives powers
\[
35\alpha-\kappa/4,\qquad 37\alpha-\kappa/2.
\]
Both are negative under \(0<\alpha<\kappa/140\), and this range lies inside \(R\le bN^{1/36}\). The near probability tends to zero because \(\chi_{N^{1/2}}/\chi_N\to0\). The remaining sufficient condition
\[
R^{35}\big[\mathfrak c_R(L)+\eta_R(d)\big]\to0
\]
is correctly left unproved. Qualitative fixed-\(R\) mixing does not imply it.

## 8. Centered score and the first-order remainder

The boundary-parity source-martingale proof was read in full. Its full-exterior likelihood includes crossing edges and depends only on their boundary parity record. For neighboring \(u,w\), the internal conditional score is
\[
\mathcal H_W(T)
=\frac{Z^W_{\{w\}\triangle T}}{Z^W_{\{u\}\triangle T}}-1.
\]
Under the IIC it has mean zero. Since its range is
\([t-1,t^{-1}-1]\), the equality of its positive and negative means gives
\[
E_\pi\mathcal H_W^2\le(t^{-1}-t)d_{u,w}(W).
\]
This centered constant was checked directly from the exterior Radon–Nikodym identity. The IIC input is qualitative in dimension three and supplies no growing-window rate.

On the far part only, the common conditional internal kernel yields
\(E[\Psi_e-1\mid T,\mathsf F_d]=\mathcal H_W(T)\).
On the whole actual Taylor law, the bounded parity source toggle gives
\[
E_{\mathcal Q}(\Psi_e-1)=H_w(z)/H_u(z)-1.
\]
Splitting the near part and centering the far density therefore gives exactly
\[
\frac{H_w(z)}{H_u(z)}-1
=\langle\mathcal H_W,F-p\rangle_\pi+\varepsilon_{\rm near},
\qquad
|\varepsilon_{\rm near}|\le(t^{-1}-1)\delta.
\]
This is B11, with no conditional-kernel assertion for near lists carrying additional interior sources. Cauchy–Schwarz and the preceding chi-square estimate prove B12.

The claimed first-order negligibility of the near term is valid. For \(d=R\le bN^{1/36}\),
\[
N\delta
\le C\frac{NR^2}{\chi_N}
 +C\frac{(1+R)^3}{N^2}\longrightarrow0.
\]
The first term is \(O(N^{-5/18})\) already from \(\chi_N\ge cN^{4/3}\); the retained strict refinement is more than enough. The second is \(O(N^{-23/12})\). This calculation does not estimate the remaining signed boundary pairing after multiplication by \(N\), nor the product in B12 after multiplication by \(N^2\).

## 9. Limit order and exact scope

The argument begins with finite graphs and finite source support. At fixed finite source sets, use the prescribed critical free-current limit. The finite defect responses are constructed at fixed \(R\) by the bulk fixed-support odd functional, with escape after free exhaustion. The defect is not assigned an independent IIC theorem.

At fixed \(N,u,z\), truncate the Gaussian profile in \(\ell^1\) without changing its amplitude. Its spin sum converges uniformly in configurations. All Taylor coefficients used for the upper and lower bounds are nonnegative; pairing bounds their total series. Pointwise list probabilities have total limiting mass one, giving TV convergence of their countable mixtures. Only afterward are \(N,R,d\) varied. No uniform free-box mixing assertion or convergence with an increasing source cardinality is substituted for this order.

The established result is a local full-count density comparison after an explicitly specified source restriction or repair. It can include an independent vacuum color. It does not compare full source geometry, full infinite current configurations, or their components with an IIC product. It does not transfer the result through an unbounded connectivity-dependent surplus weight. Those are different measures and need the separate marked-local argument.

## 10. Source fingerprints and read depth

All source files were checked at root's checkpoint
9996b6f663059cc14f1e9d1d6adf0dee2839449c. The own-unit files have their unchanged 838bf2522e1695c77efdb9f81b54dd37334822e6 bytes. Exact absolute paths, bytes, SHA-256 values, Git blobs and read scopes are in the companion batch14-amplitude-density-review-sources.json. Its metadata-only script verified all eleven source blobs against the supplied Git-tree or exact peer-copy metadata.

The six peer sources have prefix
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/:

| File | Git blob | Read scope |
| --- | --- | --- |
| finite-cube-reflection-polynomial-density.md | 08c2cbf173a99bbccb694732d1fc05f3263b3185 | Complete |
| review-finite-cube-reflection-polynomial-density.md | f07dec79f9218e337363986d0840648258cda2a6 | Complete |
| radius-cost-local-source-density.md | f8353024ce6de28b683d16422696dc0a975d862f | Complete |
| source-normalized-return-flux.md | 9b34dd1fa00137e1210e3dd0ef1dc438a76767c7 | Complete |
| local-odd-cluster-source-channel.md | 41eafa7271c43aad16f3ea91eda8871e404ea3f0 | Complete |
| boundary-parity-source-martingale.md | 9e490b0739ab81c9761d60d259597fdbc3e36411 | Complete |

The own-unit sources have prefix
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/:

| File | Git blob | Read scope |
| --- | --- | --- |
| full-taylor-local-current-limit.md | 4df75189d3c1f3ebea6ffb2520d8ae84b747236a | Complete |
| positive-tilt-source-multiplicity.md | 61db9d730820f9b51ea61623ea0a2c796170acb7 | Section 7 complete, including PT27–PT29a |
| positive-tilt-radial-response.md | b86671f0a7d0681870606e3a19af40c890f6781e | Sections 1–3 complete, through PR14 |
| review-susceptibility-growth-adoption.md | 22771a99697143861cf82558d14db4f56ecc305f | Complete |
| review-source-normalized-return-flux.md | 90ddf7623b9ddcbbd7ab8c863dbcb7eefab7971a | Complete |

The native primary hypotheses are retained through those precisely scoped proofs. This reviewer does not claim a fresh complete rereading of every primary paper. The source branch separately records its targeted primary reopenings. No dimension-four rate or inhomogeneous IIC statement was imported.

This review used complete analytical reconstruction. No mathematical checker, finite-current truncation or numerical experiment was run. Only scratch review/provenance files were written; canonical unit files and all other units were unchanged.
