# Local current limits for the complete Gaussian Taylor source

Research date: 2026-10-06. Ising 3.3.2. The model throughout is the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). This note connects the newly inspected fixed-odd-source colored theorem to the complete positive Taylor source used in the radial investigation. It also obtains a stronger, quantitative vacuum comparison for the even Taylor source by averaging the component exchange before estimating source geometry.

The new conclusions concern the source current itself, on a fixed local count window, and in the even case its complete rooted component record. They do not assume regular variation or convergence of the spin field. The pre-existing all-real-scale projection theorem for every fixed local spin observable was already unconditional in [local-odd-field-projection.md](local-odd-field-projection.md) and [even-and-all-local-projection.md](even-and-all-local-projection.md). This note does not reannounce that theorem or its coefficient as new. The pointwise positive-tilt spin statement below is a consequence of the new full-source current comparison.

## 1. Exact source law and native input

Let

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\left\langle\left(\sum_xw_N(x)\sigma_x\right)^2\right\rangle,\qquad
f_N=V_N^{-1/2}w_N,\qquad Y_N=f_N\cdot\sigma.
\tag{TC1}
\]

All widths \(N\) are positive real numbers. Set

\[
\ell_N(x)=(G*f_N)(x),\quad
\mu_N(x)=f_N(x)\ell_N(x),\quad
M_N(z)=\langle e^{zY_N}\rangle,\quad
H_{N,v}(z)=\langle\sigma_v\sinh(zY_N)\rangle,\quad
m_{N,v}(z)=H_{N,v}(z)/M_N(z).
\tag{TC2}
\]

Thus \(\sum_x\mu_N(x)=1\), and \(m_{N,v}(z)\) is the actual magnetization in the summable field \(zf_N\).

For an ordered occurrence list \(\mathbf p=(p_1,\ldots,p_m)\), let \(P(\mathbf p)=\triangle_i\{p_i\}\). Current sources use this parity set, whereas every occurrence count below uses all indices, including repeated sites. Write \(g_A=\langle\sigma_A\rangle\), \(g_\varnothing=1\), and \(\mu_A^{\rm cur}\) for the critical free current with finite even source set \(A\). To match the inspected colored theorem, put the sourced current first. This is only a declared color order.

The complete rooted odd law is

\[
\mathcal Q_{N,v}^z(m,\mathbf p)
=\frac{z^m\prod_i f_N(p_i)\,g_{\{v\}\triangle P(\mathbf p)}}
 {m!\,H_{N,v}(z)},\qquad m\ge1\text{ odd},
\tag{TC3}
\]

followed by independent currents
\((n_{\rm s},n_0)\sim\mu_{\{v\}\triangle P(\mathbf p)}^{\rm cur}\otimes\mu_\varnothing^{\rm cur}\).
The complete unrooted even law is

\[
\mathcal E_N^z(m,\mathbf p)
=\frac{z^m\prod_i f_N(p_i)\,g_{P(\mathbf p)}}{m!\,M_N(z)},
\qquad m\ge0\text{ even},
\tag{TC4}
\]

followed by
\((n_{\rm s},n_0)\sim\mu_{P(\mathbf p)}^{\rm cur}\otimes\mu_\varnothing^{\rm cur}\).
The \(m=0\) term remains present. Both are exactly the previously constructed ensembles, with their actual source partitions. There is no conditioning on large source separation in their definitions.

The retained native estimates are

\[
\begin{gathered}
V_N\asymp N^3\chi_{\lfloor N\rfloor},\qquad
\sup_x\ell_N(x)\le C V_N^{-1/2}\chi_{\lfloor N\rfloor},\\
\inf_{|v|_\infty\le AN}\ell_N(v)
 \ge c_A V_N^{-1/2}\chi_{\lfloor N\rfloor},\qquad
\chi_r:=\sum_{|x|_\infty\le r}G(x),\\
\chi_r\le C(1+r)^2,\qquad
\chi_r/r^{4/3}\longrightarrow\infty .
\end{gathered}
\tag{TC5}
\]

The first line and macroscopic-root lower bound are recorded and proved in the Gaussian profile/Taylor notes; see [full-taylor-vacuum-response.md](full-taylor-vacuum-response.md), (TA24), and the sources there. The susceptibility growth is the separately retained actual-model input, with its complete adoption proof in [review-susceptibility-growth-adoption.md](review-susceptibility-growth-adoption.md); it is not a regular-variation assumption. The simple consequences used below are

\[
\sup_x\mu_N(x)\le CN^{-3},\qquad
\sup_x\ell_N(x)^2\le C\chi_{\lfloor N\rfloor}/N^3\le C/N .
\tag{TC6}
\]

The inspected peer input is [local-odd-cluster-source-channel.md at e9edc94](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-odd-cluster-source-channel.md), especially its complete colored proof and equation (28). Its Git blob is \(41eafa7271c43aad16f3ea91eda8871e404ea3f0\). For every fixed observation radius \(n\), odd distinct remote source cardinality \(k\), and \(0<\kappa<1/3\), it gives, for \(n+1\le R<d\),

\[
\begin{aligned}
&\operatorname{TV}\!\left(
\mu_{\{0\}\cup P}^{\rm cur}|_{E(\Lambda_n)},
\mu_{0\infty}^{\rm cur}|_{E(\Lambda_n)}\right)\\
&\quad\le C_\kappa R^2\binom{k}{2}(d-R)^{-\kappa}
+C_\kappa k n^2\binom{k-1}{2}(d-n)^{-\kappa}
+k\,\mathfrak c_n(R)+\eta_n(d),
\qquad P\cap\Lambda_d=\varnothing.
\end{aligned}
\tag{TC7}
\]

The constants in the explicit terms do not hide another dependence on \(k\). The functions \(\mathfrak c_n(R)\) and \(\eta_n(d)\) are respectively the single pair-current inner/outer mixing coefficient and its local IIC TV error. They tend to zero as their argument tends to infinity with \(n\) fixed. These are qualitative three-dimensional moduli from Panis v1, Theorem 2.4 and Theorem 3.1; no polynomial rate is assigned to them. The colored proof retains the remote even-source spectator and an inverse exterior multiplicity. Its source-count cost in (TC7) is polynomial and will be averaged exactly.

## 2. Uniform occurrence moments and near-root occurrences

Everything in this section first holds on a finite connected graph with \(f\ge0\), \(\langle(f\cdot\sigma)^2\rangle\le1\), and \(\ell_v=(Gf)(v)>0\). Ordinary recursive pairing, including coincident labels, gives

\[
0\le\langle\sigma_vY^{2j+1}\rangle
 \le(2j+1)!!\,\ell_v,\qquad H_v(z)\ge z\ell_v,
\qquad M(z)\le e^{z^2/2}.
\tag{TC8}
\]

This is the coefficientwise pairing proof already retained in [positive-tilt-source-multiplicity.md](positive-tilt-source-multiplicity.md), (PT8)–(PT10). Consequently

\[
\mathcal Q_v^z(m=2j+1)
 \le\frac{(z^2/2)^j}{j!}.
\tag{TC9}
\]

For every fixed integer \(r\ge0\) and \(Z<\infty\),

\[
\sup_{0<z\le Z}\mathbb E_{\mathcal Q_v^z}m^r
 \le \sum_{j\ge0}(2j+1)^r\frac{(Z^2/2)^j}{j!}
 =:C_{r,Z}<\infty.
\tag{TC10}
\]

These bounds are uniform in the root, graph and nonnegative source with variance at most one. In particular all the \(k,k^2,k^3\) coefficients in (TC7) can be averaged. It is not necessary to declare the source cardinality uniformly bounded or to take a source-order cutoff before every estimate.

For a vertex set \(S\), let \(L_S(\mathbf p)=\sum_i\mathbf1_{\{p_i\in S\}}\), counting occurrences. Selecting one index in (TC3) gives the exact identity

\[
\mathbb E_{\mathcal Q_v^z}L_S
=\frac z{H_v(z)}\sum_{y\in S}f_y
 \langle\sigma_v\sigma_y\cosh(zY)\rangle .
\tag{TC11}
\]

The \(m/m!=1/(m-1)!\) cancellation leaves the even series in the numerator. In particular this is not the even-ensemble intensity \(zf_ym_y\).

An independent coefficientwise estimate makes its normalization transparent. In a pairing of \(\sigma_v,\sigma_y\) and \(2j\) copies of \(Y\), either the two distinguished spins pair together, or each pairs with a copy of \(Y\). The respective multiplicities are \((2j-1)!!\) and \(2j(2j-1)!!\). Thus

\[
\langle\sigma_v\sigma_yY^{2j}\rangle
\le(2j-1)!!\,[G(v-y)+2j\,\ell_v\ell_y],
\tag{TC12}
\]

where \(j=0\) means just \(G(v-y)\). Summing this series and using (TC8) yields

\[
\mathbb E_{\mathcal Q_v^z}L_S
\le e^{z^2/2}
\left[\frac{\sum_{y\in S}f_yG(v-y)}{\ell_v}
      +z^2\sum_{y\in S}f_y\ell_y\right].
\tag{TC13}
\]

For the Gaussian source, \(|v|_\infty\le AN\), and \(1\le d\le N\), equations (TC5)–(TC6) give

\[
\boxed{
\mathcal Q_{N,v}^z\{\exists i:p_i\in v+\Lambda_d\}
\le\mathbb E_{\mathcal Q_{N,v}^z}L_{v+\Lambda_d}
\le C_{A,Z}\left[
 \frac{\chi_{\lfloor d\rfloor}}{\chi_{\lfloor N\rfloor}}
 +\frac{(1+d)^3}{N^3}\right].
}
\tag{TC14}
\]

Indeed \(f_N\le V_N^{-1/2}\), so the first numerator in (TC13) is at most \(V_N^{-1/2}\chi_{\lfloor d\rfloor}\); the root lower bound in (TC5) cancels precisely that factor. The second sum is bounded by the volume of the window times \(\sup\mu_N\). Both labels at the root and even-multiplicity nearby labels are included. A list is discarded as near if any occurrence is near, even if its parity cancels.

## 3. The complete odd source current has the local IIC limit

For \(D\subset\mathbb Z^3\), identify a count configuration on edges of \(v+D\) with its translation to \(D\). Denote this translation of the source current by \(\tau_{-v}n_{\rm s}\).

**Theorem 1.** For every fixed \(A,Z<\infty\) and integer \(n\ge1\),

\[
\boxed{
\sup_{\substack{|v|_\infty\le AN\\0<z\le Z}}
\operatorname{TV}\!\left(
\operatorname{Law}_{\mathcal Q_{N,v}^z}
((\tau_{-v}n_{\rm s})|_{E(\Lambda_n)}),
\mu_{0\infty}^{\rm cur}|_{E(\Lambda_n)}
\right)\longrightarrow0 .
}
\tag{TC15}
\]

All local integer counts are retained. The result applies to the full list law, without conditioning on its order or geometry.

**Proof.** Choose \(d>2n\) and \(n+1\le R\le d/2\). On the near-list event in (TC14), bound the TV error by one. On its complement, reduce the translated occurrence list modulo two solely to identify the current source set. Its surviving set \(P\) is a nonempty odd set, because \(m\) is odd; it lies outside \(\Lambda_d\), and \(k=|P|\le m\). The root is absent from \(P\). Conditional on this exact list, the source current has exactly the law in (TC7). Translation invariance of the critical state identifies its local IIC limit with \(\mu_{0\infty}^{\rm cur}\).

The convexity inequality for TV permits averaging the conditional estimate. Apply (TC10) to every polynomial in \(k\), without changing the list weights. This gives

\[
\begin{aligned}
\text{left side of (TC15)}
\le C_{A,Z,n,\kappa}\bigg[
&\frac{\chi_{\lfloor d\rfloor}}{\chi_{\lfloor N\rfloor}}
+\frac{(1+d)^3}{N^3}
+R^2(d-R)^{-\kappa}\\
&+(d-n)^{-\kappa}
+\mathfrak c_n(R)+\eta_n(d)\bigg].
\end{aligned}
\tag{TC16}
\]

There is no division by a probability of the far-list event. Its contribution is integrated as a subprobability measure. Its loss was already paid by (TC14).

Take \(d_N=\lfloor\sqrt N\rfloor\) and \(R_N=\lfloor d_N^{\kappa/4}\rfloor\), enlarging the onset of \(N\) so that both windows are admissible. The susceptibility bounds imply \(\chi_{d_N}/\chi_{\lfloor N\rfloor}=o(N^{-1/3})\). The remaining explicit terms are bounded by a constant times \(N^{-\kappa/4}\). Therefore a convenient complete bound is

\[
\text{left side of (TC15)}
\le C_{A,Z,n,\kappa}\left[
N^{-1/3}+N^{-\kappa/4}
+\mathfrak c_n(\lfloor d_N^{\kappa/4}\rfloor)
+\eta_n(d_N)\right]
\longrightarrow0.
\tag{TC17}
\]

Only the first two terms have displayed power rates. The complete bound is still qualitative because of the last two terms. This proves the theorem. \(\square\)

Parity reduction in this argument is a statement about the conditional current law. It does not identify \(k\) with the root-label multiplicity \(K_v\), and it does not remove occurrences from any surplus or radial observable. No joint law of the distant label geometry is asserted to converge.

The vacuum color is independent of the list and the source color in (TC3). Consequently the local two-color law converges to \(\mu_{0\infty}^{\rm cur}\otimes\mu_\varnothing^{\rm cur}\) on the same fixed window. This is a local count statement, not convergence of entire IIC component records.

## 4. An exact even-source occupation identity

Let \(C_y\) be the component of \(y\) in the positive support of \(n_{\rm s}+n_0\), and define its occurrence count in the even ensemble by

\[
c_y=\sum_{i=1}^m\mathbf1_{\{p_i\in C_y\}}.
\]

Every \(c_y\) is even, including when some labels cancel in the parity set. For an arbitrary observation vertex \(y\), ordinary pair switching gives at a fixed list

\[
g_{P(\mathbf p)}
Q^{P(\mathbf p),\varnothing}(y\leftrightarrow p_i)
=G(y-p_i)\,
g_{P(\mathbf p)\triangle\{y\}\triangle\{p_i\}}.
\tag{TC18}
\]

If \(p_i=y\), both sides are \(g_{P(\mathbf p)}\); no source denominator is lost. Sum (TC18) over all occurrence indices and over the complete even law (TC4). The selected occurrence supplies \(z\ell_N(y)\). Removing it leaves the odd marked series \(H_{N,y}(z)\). Thus

\[
\boxed{
\mathbb E_{\mathcal E_N^z}c_y
=z\,\ell_N(y)\frac{H_{N,y}(z)}{M_N(z)}
=z\ell_N(y)m_{N,y}(z)
\le z^2\ell_N(y)^2 .
}
\tag{TC19}
\]

The last inequality is the retained exact rooted identity \(\Omega_y=z\ell_y/m_y\ge1\), (PT7)–(PT9). This derivation uses one selected index, not the ordered-pair count of (ES5). It retains the even ensemble's actual \(M_N(z)\) normalizer.

The companion label intensity is the previously proved (ES6),

\[
\mathbb E_{\mathcal E_N^z}L_S
=z\sum_{y\in S}f_N(y)m_{N,y}(z)
\le z^2\sum_{y\in S}\mu_N(y).
\tag{TC20}
\]

Both (TC19) and (TC20) hold before and after the prescribed fixed-source limit. Their summands are nonnegative.

## 5. Complete even-source records approach the vacuum

For a current \(n\) and finite vertex set \(S\), let \(\mathcal R_S(n)\) record every single-current support component meeting \(S\), all of its integer edge counts, and all incident zero edges. In the critical finite-source laws these components are almost surely finite. The observation includes more than the internal counts of \(S\).

At a fixed even list, write \(A=P(\mathbf p)\) and let \(C_A\) be the union of all total-current components meeting the parity source set \(A\). If \(A=\varnothing\), use \(C_A=\varnothing\). The finite source-cluster exchange from [multiple-remote-source-records.md at e9edc94](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/multiple-remote-source-records.md), Section 3, gives a coupling of a current with law \(\mu_A^{\rm cur}\) and one with law \(\mu_\varnothing^{\rm cur}\), whose complete \(S\)-records agree whenever \(C_A\cap S=\varnothing\).

For completeness, swap the two colors outside \(C_A\). Both exterior source sets are empty, all crossing counts are zero in both colors, and the product weight and total current are unchanged. This involution preserves \(Q^{A,\varnothing}\). Couple the original vacuum current to the transformed sourced current. On \(C_A\cap S=\varnothing\), every component from \(S\) lies outside \(C_A\), so the two records agree exactly. The exchange is justified in the critical law by fixing finite source-component records before exhaustion; no infinite-strand operation is required.

A component meeting \(A\) contains at least two parity sources and hence at least two occurrences. Therefore \(\mathbf1_{\{y\in C_A\}}\le c_y/2\). Average the coupling inequality over the actual list distribution and use (TC19):

\[
\boxed{
\operatorname{TV}\!\left(
\operatorname{Law}_{\mathcal E_N^z}\mathcal R_S(n_{\rm s}),
\operatorname{Law}_{\mu_\varnothing^{\rm cur}}\mathcal R_S
\right)
\le\frac z2\sum_{y\in S}\ell_N(y)m_{N,y}(z)
\le\frac{z^2}{2}\sum_{y\in S}\ell_N(y)^2 .
}
\tag{TC21}
\]

The vacuum marginal after mixing is still exactly \(\mu_\varnothing^{\rm cur}\), because it did not depend on the source list.

There is a useful boundary improvement. If \(C_A\) meets \(W=v+\Lambda_r\), either a parity source lies in \(W\), or a path from an outside parity source first enters through \(\partial_{\rm in}W\). The first event is bounded by the probability of at least one occurrence inside \(W\), even if other occurrences there cancel. Use (TC20) for it and (TC19) for each boundary point. This proves

\[
\begin{aligned}
\operatorname{TV}\!\left(
\operatorname{Law}_{\mathcal E_N^z}\mathcal R_W(n_{\rm s}),
\operatorname{Law}_{\mu_\varnothing^{\rm cur}}\mathcal R_W
\right)
&\le z\sum_{y\in W}f_N(y)m_{N,y}(z)
 +\frac z2\sum_{y\in\partial_{\rm in}W}\ell_N(y)m_{N,y}(z)\\
&\le C z^2\left[
\frac{(1+r)^3}{N^3}
+\frac{(1+r)^2\chi_{\lfloor N\rfloor}}{N^3}
\right].
\end{aligned}
\tag{TC22}
\]

This is uniform over all \(v\in\mathbb Z^3\), \(1\le r\le N\), and \(0\le z\le Z\). No macroscopic-root lower bound is needed here. At \(z=0\) the ensemble is the pair of vacuum currents and the comparison is exact.

**Theorem 2.** The even Taylor source current has the vacuum complete rooted-record limit in every fixed translated window, with uniform bound \(C_r z^2/N\). More generally the record comparison tends to zero uniformly for \(r=r_N=o(\sqrt N)\), by (TC5) and (TC22). In particular it proves local TV convergence of the full integer count vector, uniformly in the window center and bounded real nonnegative tilts. \(\square\)

This comparison does not remove the label record. The parity source current may look vacuum locally while the unobserved occurrence list and large components still carry the nonzero global surplus \(\mathscr D_N(z)\). No assertion identifies its radial derivative with a local vacuum perturbation.

## 6. Fixed local spin consequences with explicit source toggles

Let \(F\) be a fixed real local spin-odd observable, and let \(\tau_vF\) denote its translate. Write its finite Walsh expansion \(F=\sum_{A\text{ odd}}c_A\sigma_A\). For each monomial choose a finite edge set \(H_A\) with \(\partial H_A=A\triangle\{0\}\), contained in one fixed observation window. Put

\[
\Psi_{H_A}(n)=\prod_{e\in H_A}
(\tanh\beta_c)^{\,1-2(n_e\bmod2)}.
\tag{TC23}
\]

The score is bounded above and away from zero by constants depending on this fixed join. Summing current weights at fixed parity proves \(E_{\mu_T^{\rm cur}}\Psi_{H_A}=g_{T\triangle\partial H_A}/g_T\). Applying this identity inside (TC3), including all repeated lists and their overlaps with the local monomial, gives exactly

\[
E_{\mathcal Q_{N,v}^z}\Psi_{v+H_A}(n_{\rm s})
=\frac{\langle\sigma_{v+A}\sinh(zY_N)\rangle}{H_{N,v}(z)}.
\tag{TC24}
\]

The identity uses symmetric differences and therefore also holds on the near-list event discarded only for the subsequent estimate.

The IIC expectation of this score is the previously established coefficient \(\ell(A)\). Equations (TC15) and (TC24), followed by the finite Walsh sum, prove

\[
\boxed{
\sup_{\substack{|v|_\infty\le AN\\0<z\le Z}}
\left|
\frac{\langle(\tau_vF)e^{zY_N}\rangle}
     {\langle\sigma_v e^{zY_N}\rangle}
-\ell(F)
\right|
=
\sup_{\substack{|v|_\infty\le AN\\0<z\le Z}}
\left|
\frac{\langle\tau_vF\rangle_{zf_N}}{m_{N,v}(z)}
-\ell(F)
\right|\longrightarrow0 .
}
\tag{TC25}
\]

Spin-flip symmetry identifies each numerator with its odd sinh part. Its error is bounded by a fixed finite sum of score oscillations times (TC17). This is a pointwise relative positive-field response with a moving macroscopic center and a bounded tilt interval. It is not a statement that an arbitrary current test equals a spin observable. Only the explicitly derived source-toggle scores, and their finite linear combinations, enter (TC24)–(TC25).

For a fixed even local spin observable \(E\), use joins with boundary \(A\) for its even Walsh monomials. The corresponding identity inside (TC4) is \(E_{\mathcal E_N^z}\Psi_{v+H_A}=\langle\sigma_{v+A}\rangle_{zf_N}\), while its vacuum mean is \(g_A\). Thus (TC21) also gives

\[
\sup_{v\in\mathbb Z^3}
|\langle\tau_vE\rangle_{zf_N}-\langle E\rangle|
\le C_E z^2\,\chi_{\lfloor N\rfloor}/N^3
\le C_E z^2/N .
\tag{TC26}
\]

The fixed local source-toggle constants are retained. Neither corollary has uniform constants over observables whose microscopic support grows with \(N\).

The old smeared all-local projection theorem already gives convergence of its residual field in every \(L^p\) and strong \(\mathcal S'\), independently of a spin-field limit. Equations (TC25)–(TC26) do not supply regular variation, a new spin amplitude, or a way to replace a macroscopic block by a point.

## 7. Local unbounded counts and the limit order

If \(D\) is a fixed finite edge set and \(s\ge0\), conditioning a finite current on its parity array makes its edge counts independent Poisson weights restricted to their even or odd sectors. For \(J=\beta_c\),

\[
E_{\mu_T^{\rm cur}}\exp\!\left(s\sum_{e\in D}n_e\right)
\le
\prod_{e\in D}
\max\left\{
\frac{\cosh(Je^s)}{\cosh J},
\frac{\sinh(Je^s)}{\sinh J}
\right\}
=:C_{D,s}<\infty.
\tag{TC27}
\]

The bound is independent of the source set and of the volume. It passes to every fixed-source infinite law and to its local IIC limit by bounded approximation and Fatou. It then holds for both complete Taylor mixtures. Applying it at \(2s\) makes every fixed polynomial, or every fixed observable bounded by a constant times \(e^{s\sum_Dn_e}\), uniformly integrable. Truncate that observable, use local TV convergence, and remove the truncation. Thus the local limits also preserve all fixed current-count moments, with the same stated uniformity. This does not give moments of an entire component's size or of the global radial mark.

All algebraic identities above are first finite-graph identities. For a fixed finite occurrence list, the critical free-current theorem and the finite marked-component passage are applied before large \(N\). For the infinite Gaussian source, truncate \(f_N\) in \(\ell^1\) while retaining the same \(V_N^{-1/2}\). Its truncated variance is at most one. At each fixed \(N,z,v\), spin sums converge uniformly, \(M_N,H_{N,v}\) converge to positive limits, and the countable list probabilities converge pointwise with total limiting mass one. Consequently their mixtures converge in TV. Bounds (TC9)–(TC13) and the nonnegative identities (TC19)–(TC20) justify all tail passages. The even record coupling is a per-list critical statement; averaging its probability bound uses Tonelli. Finally the large-\(N\) estimates are taken in the already defined critical, complete-source laws.

The source partitions have only been canceled in exact identities, or bounded below by the explicit \(z\ell_v\) when proving the near-root occurrence estimate. A generic rare-event denominator is never treated as a constant.

## 8. Research boundary

The mechanism newly established here is that the current-colored fixed-source comparison survives the entire Taylor sum with actual normalizers and uniform occurrence moments. Odd source current neighborhoods tend to the same IIC law for every bounded positive real tilt. Even source current records tend to the critical vacuum with the explicit bound (TC22), obtained by one exact occurrence insertion before the source geometry is discarded.

The original radial equation is still
\(\partial_{\log N}\log M_N(z)=-\nu_{N,z}(q_N-k_N)\).
It involves the occurrence list, component surplus and positions at order \(N\). Neither (TC15) nor (TC22) compares that observable with a bounded fixed-window current test. The local IIC theorem retains its qualitative moduli; its error is not asserted logarithmically integrable or valid after multiplication by \(N\). The fixed-amplitude primitive, full-sequence spin law and persistent non-Gaussian anchor remain unproved.

No mathematical executable or old checker was run for this note. The proof rests on the displayed finite identities, the retained native Gaussian estimates, and the independently inspected fixed-source colored theorem. Its primary mixing source is [Panis v1](https://arxiv.org/html/2406.15243v1#S2.SS1); the finite-source critical two-current passage is recorded at [ADC v4, Section 3.2, footnote 3](https://arxiv.org/html/1912.07973v4#S3.SS2). The accompanying peer review records the exact read depths and source objects.
