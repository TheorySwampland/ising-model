# The input budget for critical three-dimensional free-domain flux

Written 2026-10-06. This note identifies sufficient bulk and boundary inputs for the previously proved source-current tail bound, and checks the direction and scale of several available estimates. It proves a squared susceptibility budget for that tail. It does not prove sublinear critical free-domain flux, a positive anomalous exponent, or a new moving-window rate.

All statements concern the nearest-neighbor ferromagnetic Ising model on \(\mathbb Z^3\), with coupling \(\beta\), zero field, and free boundary conditions. Write \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\), use the maximum norm, and absorb harmless integer roundings in constants. Let

\[
G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta,\qquad
G=G_{\beta_c},\qquad t_\beta=\tanh\beta,\qquad t_c=\tanh\beta_c,
\]

\[
q(R)=G(R\mathbf e_1),\qquad
\chi_R=\sum_{x\in\Lambda_R}G(x),\qquad
B_R=\sum_{x\in\Lambda_R}G(x)^2,\qquad
h_R=\frac{\chi_R}{R^2}.
\tag{1}
\]

For a finite vertex domain \(S\) and \(a\in S\), define the oriented cut sum

\[
\varphi_{\beta,a}(S)
=t_\beta\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
G^S_\beta(a,u),\qquad
\varphi_a(S)=\varphi_{\beta_c,a}(S).
\tag{2}
\]

Each crossing edge is counted once, with its inside endpoint first. This \(t_\beta\)-prefactor must be distinguished from the \(\beta\)-prefactor in Duminil-Copin–Panis's definition of the sharp length in Section 4 below.

The critical inputs used throughout are GKS domain monotonicity, the MMS comparisons

\[
q(|x|_1)\le G(x)\le q(|x|_\infty),
\]

and the established bounds \(c(1+|x|)^{-2}\le G(x)\le C(1+|x|)^{-1}\). In particular \(h_R\le C\) and \(B_R\le CR\). None of these assertions supplies \(h_R\to0\).

## 1. The source-normalized target and its squared bulk budget

Use the positive integer-current support, and let \(\mu^{ab}\) denote the free infinite-volume current with sources \(\{a,b\}\). For \(M\ge1\) and distinct \(a,b\in\Lambda_M\), set

\[
\rho_M(N)=\max_{\substack{a,b\in\Lambda_M\\a\ne b}}
\mu^{ab}(C_a\not\subset\Lambda_N),\qquad
g_*(M)=\min_{\substack{a,b\in\Lambda_M\\a\ne b}}G(a-b).
\tag{3}
\]

The already proved source-normalized-return-flux.md, (13)–(15), gives

\[
\frac{\rho_M(N)}{g_*(M)}
\le
\frac{1}{g_*(M)}
\max_{\substack{a,b\in\Lambda_M\\a\ne b}}
\frac{\mathcal F_{ab}(N)}{G(a-b)},
\]

\[
\mathcal F_{ab}(N)
=\min_{a\in S\subset\Lambda_N}
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
t_cG^S(a,u)G(v-b).
\tag{4}
\]

Suppose \(N\ge8M+16\), and a domain \(S_a\), possibly depending on \(a\), satisfies

\[
\Lambda_{\lfloor N/2\rfloor}\subset S_a
\subset\Lambda_{\lfloor3N/4\rfloor}.
\]

MMS controls the outside leg of (4) by \(q(cN)\). The inner cube \(\Lambda_{\lfloor cN/3\rfloor}\) has order \(N^3\) points \(z\) with \(|z|_1\le cN\), so

\[
q(cN)\le \frac{C\chi_{\lfloor cN/3\rfloor}}{N^3}
\le\frac{Ch_N}{N}.
\]

Consequently, writing \(\Phi_N=\max_{a\in\Lambda_M}\varphi_a(S_a)/N\),

\[
\boxed{\quad
\frac{\rho_M(N)}{g_*(M)}
\le\frac{C h_N\Phi_N}{g_*(M)^2}.
\quad}
\tag{5}
\]

Using \(h_N\le C\) recovers the one-leg infrared budget of the preceding note. Keeping \(h_N\) is useful when bulk decay is also improved.

There is a direct bound that needs no choice of domain:

\[
\boxed{\quad
\frac{\rho_M(N)}{g_*(M)}
\le\frac{C h_N^2}{g_*(M)^2}
\le C(1+M)^4h_N^2,
\qquad
\frac{\rho_M(N)}{g_*(M)}
\le\frac{C B_N}{N\,g_*(M)^2}.
\quad}
\tag{6}
\]

**Proof.** First work on a finite graph containing \(\Lambda_{N+1}\). Add an independent vacuum current. A path of the original source current leaving \(\Lambda_N\) hits \(\partial\Lambda_{N+1}\), so switching at each possible hit gives

\[
\mu_\Gamma^{ab}(C_a\not\subset\Lambda_N)
\le
\sum_{z\in\partial\Lambda_{N+1}}
Q_\Gamma^{ab,0}(a\leftrightarrow z)
=
\frac{1}{G^\Gamma(a,b)}
\sum_{z\in\partial\Lambda_{N+1}}
G^\Gamma(a,z)G^\Gamma(z,b).
\tag{7}
\]

Pass this finite inequality through free exhaustion. Its left side is a cylinder event: stop the first exiting path at \(\partial\Lambda_{N+1}\). Its right side is a finite sum of spin moments. This passage does not require taking a limit of an unrestricted connection event.

Both distances \(|z-a|\) and \(|z-b|\) are at least \(N+1-M\). Put \(r=\lfloor3N/4\rfloor\). MMS and the order \(N^2\) surface cardinality give

\[
\sum_{z\in\partial\Lambda_{N+1}}G(a-z)G(z-b)
\le CN^2q(r)^2.
\]

Every point in \(\Lambda_{\lfloor r/3\rfloor}\) has correlation at least \(q(r)\). Therefore

\[
q(r)\le \frac{C\chi_N}{N^3},\qquad
q(r)^2\le \frac{CB_N}{N^3}.
\tag{8}
\]

Substitute either inequality in (7), take the maximum over pairs, and divide by \(g_*(M)\). The critical lower bound gives \(g_*(M)\ge c(1+M)^{-2}\). There is no factor counting pairs or near roots: the estimate is applied before taking their maximum. This proves (6).

Thus \(h_N\to0\) would control the tail for fixed \(M\), and for any growing \(M\) with \((1+M)^2h_N\to0\) and \(N\ge8M+16\). For example, the additional estimate \(\chi_N\le CN^{2-\varepsilon}\), \(0<\varepsilon<2\), would give \(C(1+M)^4N^{-2\varepsilon}\), allowing \(M=o(N^{\varepsilon/2})\). These are conditional scale consequences. Fixed-\(M\) qualitative tail convergence was already available by a different argument; (6) does not establish the required decay of \(h_N\).

## 2. The critical finite-size criterion has the lower direction

For every finite \(S\ni a\),

\[
\boxed{\varphi_a(S)\ge1.}
\tag{9}
\]

**Proof.** Translate to \(a=0\). If \(\varphi_0(S)=\theta<1\), the already proved pair Simon–Lieb inequality yields

\[
G(y)\le
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
t_cG^S(0,u)G(y-v),\qquad y\notin S.
\]

Choose an integer \(L\) bounding the maximum norm of every outside endpoint \(v\) in this finite cut. For \(H(r)=\sup_{|y|\ge r}G(y)\), this gives \(H(r)\le\theta H(r-L)\) whenever \(r>L\). Iteration and \(G\le1\) imply exponential decay of \(G\), contrary to \(G(R\mathbf e_1)\ge c(1+R)^{-2}\) at criticality. This proves (9).

The assertion is compatible with constant, sublinear, or linear upper bounds on \(\varphi_a(S)\). It does not supply any of them. In particular, the critical finite-size criterion cannot be used with its inequality reversed. Duminil-Copin–Panis also use this lower direction in their reflected-domain argument, with their own prefactor and threshold.

## 3. A sufficient input that already works for ordinary cubes

For a cube \(\Lambda_R\),

\[
\varphi_0(\Lambda_R)
\le CR^2q(R)
\le\frac{C\chi_{\lfloor R/3\rfloor}}{R}.
\tag{10}
\]

The first inequality uses GKS and MMS on its \(6(2R+1)^2\) cut edges. The second follows by summing \(G(z)\ge q(R)\) over \(|z|_\infty\le\lfloor R/3\rfloor\), where \(|z|_1\le R\).

This bound is uniform for roots staying a fixed proportion away from the boundary. More precisely, if \(R=\lfloor5N/8\rfloor\) and \(|a|\le N/8\), then \(|u-a|\ge cN\) for every boundary vertex \(u\), and

\[
\boxed{\quad
\sup_{a\in\Lambda_{\lfloor N/8\rfloor}}
\frac{\varphi_a(\Lambda_{\lfloor5N/8\rfloor})}{N}
\le Ch_N.
\quad}
\tag{11}
\]

This is a single domain containing \(\Lambda_{\lfloor N/2\rfloor}\) and lying inside \(\Lambda_{\lfloor3N/4\rfloor}\). There is no \(M^2\) root-transfer loss in (11). Its proof applies MMS directly to \(G(u-a)\), and compares \(q(cN)\) with a bulk susceptibility centered at the origin by translation invariance.

For these critical correlations, the following three strict forms of the infrared budget are equivalent:

\[
\boxed{\quad
\chi_R=o(R^2)
\quad\Longleftrightarrow\quad
Rq(R)\longrightarrow0
\quad\Longleftrightarrow\quad
B_R=o(R).
\quad}
\tag{12}
\]

Indeed, the inner-cube comparisons used in (8) give

\[
Rq(R)\le C\frac{\chi_R}{R^2},\qquad
[Rq(R)]^2\le C\frac{B_R}{R}.
\]

Conversely, MMS and shell cardinalities give

\[
\chi_R\le C+C\sum_{r=1}^Rr^2q(r),\qquad
B_R\le C+C\sum_{r=1}^Rr^2q(r)^2.
\]

If \(rq(r)\to0\), split each sum at a fixed large radius. The remaining terms are at most \(\varepsilon r\) and \(\varepsilon^2\), respectively. Dividing by \(R^2\) and \(R\), then sending \(R\) to infinity and \(\varepsilon\) to zero, proves both conclusions.

Any condition in (12) implies the requested sublinear flux through (11), and yields the squared source-tail budget (6). It is a sufficient bulk input, not a necessary condition for sublinear free-domain flux: free boundaries might provide an additional gain even if the full-space susceptibility does not satisfy (12).

The presently used infrared estimates only give boundedness of \(\chi_R/R^2\) and \(B_R/R\). Duminil-Copin–Panis's critical bubble-divergence theorem provides a lower bound on \(B_R\), not \(B_R=o(R)\). The numerical profile \(q(R)\) of order \(R^{-1}\), \(\chi_R\) of order \(R^2\), and \(B_R\) of order \(R\) illustrates the remaining room in these estimates. This is a check of the inequalities' strength, not a construction or assertion about the actual critical Ising two-point function.

## 4. What a subcritical parameter shift actually costs

Let \(\delta=\beta_c-\beta>0\), with \(\beta\ge\beta_c/2\). The finite-volume zero-field Lebowitz inequality gives, for \(a,u\in\Lambda_R\),

\[
0\le
\frac{d}{d\beta}G^{\Lambda_R}_\beta(a,u)
\le
\sum_{\{x,y\}\in E(\Lambda_R)}
\left[
G^{\Lambda_R}_\beta(a,x)G^{\Lambda_R}_\beta(u,y)
+G^{\Lambda_R}_\beta(a,y)G^{\Lambda_R}_\beta(u,x)
\right].
\tag{13}
\]

Coincident marks cause no problem; the inequality includes those cases. For example, it is also the zero-field three-port instance of Theorem 2 in [exact-singleton-product-transport.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/exact-singleton-product-transport.md), after subtracting \(G_\beta^{\Lambda_R}(a,u)G_\beta^{\Lambda_R}(x,y)\).

GKS bounds every factor by its critical full-space counterpart. Apply Cauchy–Schwarz to the oriented-edge sum in (13). Each vertex has at most six neighbors, and the translates \(\Lambda_R-a\) and \(\Lambda_R-u\) lie in \(\Lambda_{2R}\). Consequently,

\[
\frac{d}{d\beta}G^{\Lambda_R}_\beta(a,u)\le6B_{2R}.
\tag{14}
\]

Differentiating both \(t_\beta\) and the correlations in (2), using the order \(R^2\) cut size, and using the ordinary infrared bound only for the \(t_\beta\)-derivative term yields

\[
\boxed{\quad
\frac{\varphi_{\beta_c,0}(\Lambda_R)}{R}
\le
\frac{\varphi_{\beta,0}(\Lambda_R)}{R}
+C\delta\bigl(1+R B_{2R}\bigr).
\quad}
\tag{15}
\]

The same estimate holds uniformly for \(|a|\le cR\), with a fixed \(c<1\). This retains the bubble budget before replacing it by \(B_{2R}\le CR\). That replacement gives the weaker error \(C\delta R^2\) for \(R\ge1\).

The sharp length in [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1, is

\[
L(\beta)=\inf\left\{k\ge1:\ \exists\, T\ni0,\ 
\operatorname{diam}(T)\le2k,\ 
\beta\sum_{\substack{x\in T,\ y\notin T\\x\sim y}}
G^T_\beta(0,x)<\tfrac12\right\}.
\tag{16}
\]

It uses the \(\beta\)-prefactor, not (2). Its estimate (1.11), including the proof in footnote 3, applies in dimension three and gives

\[
G_\beta(x)\le
\frac{C}{|x|\wedge L(\beta)}
\exp\!\left(-c\frac{|x|}{L(\beta)}\right),\qquad x\ne0.
\tag{17}
\]

In particular,

\[
\frac{\varphi_{\beta,0}(\Lambda_R)}{R}
\le
C\max\!\left(1,\frac{R}{L(\beta)}\right)
\exp\!\left(-c\frac{R}{L(\beta)}\right).
\tag{18}
\]

For \(R\ge L(\beta)\), the prefactor is \(R/L(\beta)\); retaining it avoids replacing (17) by an unjustified \(R^{-1}\) prefactor outside the sharp length.

A lower bound on \(L(\beta)\), sufficient for the following budget check, does not require the dimension-\(d\ge4\) correlation-length exponent theorem. In the subcritical region, (17) permits summation and differentiation on compact parameter intervals. Summing the Lebowitz inequality over the second marked point gives

\[
\chi'(\beta)\le6\chi(\beta)^2,\qquad
\chi(\beta)=\sum_xG_\beta(x).
\tag{19}
\]

Here the oriented-edge sum is bounded by \(\sum_{x,y:\,x\sim y}G_\beta(x)\sum_zG_\beta(z-y)=6\chi(\beta)^2\). The free correlations increase to their critical free limits as \(\beta\uparrow\beta_c\); this also follows by commuting the suprema over finite domains and subcritical parameters. The critical polynomial lower bound implies \(\chi(\beta)\uparrow\infty\). Integrating (19) for \(1/\chi(\beta)\) therefore yields

\[
\chi(\beta)\ge\frac{1}{6(\beta_c-\beta)}.
\]

On the other hand, summing (17) inside and outside \(\Lambda_{L(\beta)}\) gives \(\chi(\beta)\le CL(\beta)^2\): the inner sum is \(O(L^2)\), and the outer sum is \(L^{-1}\sum_{r>L}O(r^2)e^{-cr/L}=O(L^2)\). Thus

\[
L(\beta)\ge c\delta^{-1/2}.
\tag{20}
\]

Suppose one tries to prove sublinear critical cube flux using only (18) and the infrared-majorized version \(C\delta R^2\) of the error in (15). Making that displayed continuity error vanish requires \(\delta R^2\to0\). But (20) then gives

\[
\frac{R}{L(\beta)}\le C R\sqrt{\delta}\longrightarrow0,
\]

whereas making the displayed subcritical bound (18) vanish requires \(R/L(\beta)\to\infty\). These requirements cannot hold simultaneously.

This is a limitation of those particular upper bounds. It does not assert that the actual continuity error is of order \(\delta R^2\), that the critical flux cannot decay, or that all parameter-shift arguments fail. Equation (15) displays the finer quantity \(\delta R B_{2R}\); an improved estimate or a different argument would have to be assessed at that level. In particular, the additional strict bubble input in (12) already proves sublinear cube flux directly.

## 5. Fixed roots, growing roots, and translations of a general domain

The direct cube estimate (11) already covers all roots in a macroscopic inner box. A different issue arises if a future argument supplies a gain only for \(\varphi_0(S_N)\) in some non-cubical domain \(\Lambda_{N/2}\subset S_N\subset\Lambda_{3N/4}\).

GKS in that same domain gives

\[
G^{S_N}(0,u)\ge G^{S_N}(0,a)G^{S_N}(a,u),
\qquad
\varphi_a(S_N)\le
\frac{\varphi_0(S_N)}{G^{S_N}(0,a)}.
\tag{21}
\]

For each fixed \(a\), the denominator tends to \(G(a)>0\), so a sublinear bound at 0 transfers to any fixed finite collection of roots.

For a growing root window, a quantitative version retains the denominator. The mixed-domain switch gives
\[
1-\frac{G^{S_N}(0,a)}{G(a)}
=Q_{\mathbb Z^3,S_N}^{0a,0}
\bigl(0\not\leftrightarrow a\text{ inside }S_N\bigr).
\]
Failure of this internal total-current connection forces the first current's source component to leave \(S_N\). Applying the already proved source-normalized flux bound, first in finite volume and then through free exhaustion, yields

\[
0\le G(a)-G^{S_N}(0,a)
\le
\sum_{\substack{u\in S_N,\ v\notin S_N\\u\sim v}}
t_cG^{S_N}(0,u)G(v-a)
\le\frac{C}{N}\varphi_0(S_N)
\tag{22}
\]

uniformly for \(|a|\le M\le N/8\). The case \(a=0\) is immediate without a source normalization.

If \(\varphi_0(S_N)\le N\varepsilon_N\) and \((1+M)^2\varepsilon_N\) is sufficiently small, (22) and \(G(a)\ge c(1+M)^{-2}\) imply

\[
G^{S_N}(0,a)\ge c'(1+M)^{-2},\qquad
\varphi_a(S_N)\le C(1+M)^2N\varepsilon_N.
\tag{23}
\]

This \(M^2\) loss is the cost of this general-domain transfer argument. It is absent from (11).

It is also avoidable in the variational tail bound when each root may use a translated domain. If \(S_N\) is known for the root 0, then \(a+S_N\) has exactly the same flux at \(a\). For \(|a|,|b|\le N/8\), these translated domains lie inside \(\Lambda_N\), and their outside cut vertices stay a distance comparable to \(N\) from \(b\). They therefore remain admissible for (4), without the factor in (23). A translated domain need not contain the entire original \(\Lambda_{N/2}\); this observation concerns the less restrictive variational problem (4), not a claim that all translates satisfy the original common-domain containment requirement.

## 6. Scope of the folded-domain and near-pair deficit inputs

The reflected random domain in Duminil-Copin–Panis, v2, Lemmas 2.3–2.5 is contained in \(\Lambda_{n-1}\). Its fixed-root containment probability tends to one. That is not a statement that it contains \(\Lambda_{n/2}\). The pointwise reflected-hit identity and the three-dimensional infrared bound give only
\[
\mathbb P(\Lambda_M\not\subset\mathcal S_n)
\le \frac{C(1+M)^3}{n-M},
\qquad M\le n/2,
\]
by a union bound. This is useful for \(M=o(n^{1/3})\), but provides no macroscopic-inner-box containment bound.

The positive first-moment sum in that argument is bounded, before dimension-specific simplification, by
\[
Cq(n/4)\left[
\chi_n+n^{d-2}\sum_{k\le n}(k+2)q(k)
\right].
\]
In dimension three, the available infrared majorants make this \(O(n)\), rather than \(o(n)\). The good-domain theorem in van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), Lemma 2.17 and its proof in Section 5.5, assumes \(d\ge4\); it cannot be imported as a three-dimensional conclusion.

The following three files in the equal-status 3.3.2 unit were read at commit e9edc94d1622c33f8b807ad1bb9c20044298184e: free-boundary-source-response.md, direct-component-vacuum-response.md, and review-free-boundary-deficit.md. Their blobs are, respectively, c9e79b565c0bc820eb61b4c89e5240e51e3c2160, fd88ee5b36123c4db5365dfc678358af4d87024f, and fa6a477f279d615b924ca3aec0cfca8698c8c302.

The self-contained finite mixed-domain arguments in the first file, (BD3), (BD7), and (BD13), were independently checked, as were the deletion-kernel steps (GD7)–(GD9) in the second. They correctly bound a near-pair domain deficit, including \(b_R=1-G^{\Lambda_R}(u,w)/G(u-w)\le Ch_R^2\) for fixed neighboring roots. They do not turn \(b_R\) into a source-component escape probability. The remaining Taylor-averaging, scaling, and Gaussian-projection dependency chains were not independently audited in this task and are not inputs to any result above.

For the event distinction, the already recorded finite-tree example suffices: take \(W\) to be the edge \(ab\), and attach one external leaf \(v\) to \(a\), with coupling \(J_{av}>0\). Integrating out \(v\) leaves \(G(a,b)\) unchanged, so \(b_W=0\). In the \(ab\)-source current, the leaf-edge count is an independent even current, and \(\mu^{ab}(C_a\not\subset W)=1-\operatorname{sech}J_{av}>0\). This is an analytic finite-graph diagnostic, not a counterexample to a statement about the full critical lattice.

## 7. Reading scope and provenance

The source-tail input is the frozen source-normalized-return-flux.md, SHA-256 b0ee67e80a59355e88e45967faa373f678f315f2b318b93e3bfacb62227fc93c, especially (13)–(20). The old vacuum return-flux audits and the folded-domain source-weight proof were read before this calculation. Their statements remain unchanged.

For [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the inputs are the MMS comparisons in Section 5.1, the infrared bounds (5.36)–(5.37), and Corollary 5.8 with its complete proof (5.39)–(5.43). Although the paper's principal scaling theorem is four-dimensional, these specified two-point results have the dimensions needed here. The finite correlation inequality in (13) is also covered by the previously fully audited zero-field occurrence-list inequality cited there.

For [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1, (1.9)–(1.11), and footnote 3 were read in full. The proof of Theorem 1.3, (1.14)–(1.19), the bubble-divergence proof (1.34)–(1.42), and the complete reflected-current Lemmas 2.3–2.5 were also read. Theorem 1.6 assumes \(d\ge4\) and is not used for (20). For arXiv:2510.23423v2, the inspected good-domain statement is Lemma 2.17, and the full Section 5.5 proof retains its \(d\ge4\) assumption.

This author derived and checked the finite-size direction, susceptibility and bubble comparisons, root-transfer scope, and parameter-shift budget. The parent agent independently checked the sharp-length convention, suggested retaining the bubble in (14)–(15), and supplied the two-leg susceptibility improvement in (6), which this author independently verified with both source normalizers. The source-multiplicity agent separately checked the two core calculations (6) and (14)–(20), including the primary sharp-length definition and proof, before reading this draft; that targeted check is not a full-document review. The reflected-multipoint and source-multiplicity agents also flagged the missing free-halfspace comparison and the distinction between domain deficits and source escape. These contributions are disclosed for the subsequent independent review. No mathematical code, finite-graph enumeration, or checker was run.
