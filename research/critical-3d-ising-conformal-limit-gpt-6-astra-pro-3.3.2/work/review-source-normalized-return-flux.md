# Late inspection: source-normalized return flux and overlap with the annular-tail supplement

Research date: 2026-10-06. Ising 3.3.2, thirteenth batch. This addendum records the separately requested late checkpoint
\(\mathtt{c882646881acb955432c44993722077877b489c8}\), whose parent is the e9 checkpoint used by the four-file inspection. It does not substitute later versions for the four e9 inputs.

The complete peer author note and complete peer review were read, with exact local Git-object verification:

| Source at c882 | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| [source-normalized-return-flux.md](https://github.com/TheorySwampland/ising-model/blob/c882646881acb955432c44993722077877b489c8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-normalized-return-flux.md) | 19,440 | \(\mathtt{9b34dd1fa00137e1210e3dd0ef1dc438a76767c7}\) | \(\mathtt{b0ee67e80a59355e88e45967faa373f678f315f2b318b93e3bfacb62227fc93c}\) |
| [review-source-normalized-return-flux.md](https://github.com/TheorySwampland/ising-model/blob/c882646881acb955432c44993722077877b489c8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-source-normalized-return-flux.md) | 24,899 | \(\mathtt{ef4fb5daf008301c04c9655e4d35780c35d85119}\) | \(\mathtt{547dee781b9f8c5b15c0fb184419a3b9540cc93b8dd14beca1ff8e22610e28d7}\) |

The finite arbitrary-source theorem and both correctly normalized near-pair interfaces pass this reconstruction. The local review discloses that its author supplied the leaf-domain argument during development. It is a useful separate full-document check, not a reason to treat the theorem as an external authority.

The standard one-hit boundary estimate in the peer author's (18) is the same mechanism as (AT1) of [annular-current-tail.md](annular-current-tail.md), with an outer boundary instead of an inner boundary. The supplement has been amended to acknowledge this overlap. Its additional content is the susceptibility majorant and the conditional connection from this unit's Gaussian regular variation to the e9 quadratic comparison. The broad source-flux theorem below is adopted from the inspected peer proof; it is not claimed as a new result of this addendum.

## 1. Finite source statement and admissible degeneracies

Let \(\Gamma=(V,E)\) be finite, with free boundary, zero field and finite \(J_e\ge0\). Write \(Z_A\) for the full current partition sum, \(g_A=Z_A/Z_0\), and \(G_{xy}=g_{\{x\}\triangle\{y\}}\). Let \(A\) be even and \(g_A>0\), \(a\in S\subset V\), and finite \(B\subset V\setminus S\). With \(P=A\triangle\{a\}\), the theorem is
\[
 Q_\Gamma^{A,0}(a\leftrightarrow B)
 \le\frac1{g_A^\Gamma}
 \sum_{\substack{u\in S,\ v\notin S\\uv\in E}}
 \tanh J_{uv}\,G^{\Gamma[S]}_{au}\,
 g_{P\triangle\{v\}}^\Gamma.
\tag{LF1}
\]
No condition \(a\in A\) is needed. Sources of \(A\) in \(B\) are also allowed. Symmetric differences give the actual second source sets
\[
 A\triangle\{a,z\}=P\triangle\{z\},\qquad
 (P\triangle\{z\})\triangle\{v,z\}=P\triangle\{v\}.
\tag{LF2}
\]
If \(v=z\), the second switch is an empty path and its first current is vacuum. Intermediate source partition sums can be zero; the proof then uses their unnormalized sums, with zero contribution. The only final division is by the strictly positive given \(g_A^\Gamma\). Zero-coupling exit edges contribute zero. Neither connectivity of all of \(\Gamma\) nor positive coupling on every edge is required.

## 2. Complete backbone weight and unused-edge monotonicity

Fix a deterministic edge order. The odd-edge exploration follows the earliest unexplored odd edge until it first reaches its target. Its trail is edge self-avoiding but need not be vertex self-avoiding. For a consistent complete trail \(\delta:a\to v\), let \(K(\delta)\) be the traversed and tested-even edges, and let \(H=\Gamma\setminus K(\delta)\) keep the same vertex set. Summing all explored multiplicities gives
\[
 P_\delta=\prod_{e\in\delta}\sinh J_e
 \prod_{e\in K(\delta)\setminus\delta}\cosh J_e,\qquad
 r_\Gamma(\delta)
 =P_\delta\,\frac{Z_0(H)}{Z_0(\Gamma)}.
\tag{LF3}
\]
This equals \(G_{av}^\Gamma\) times the complete-backbone probability in \(\mu_\Gamma^{av}\). The remaining unexamined source set is empty. Since these are current partition sums, no spin-volume factor appears.

For an edge unused by the trail, differentiate where its weight is positive:
\[
 \partial_{J_e}\log r_\Gamma(\delta)
 =
 \begin{cases}
 G_H(e)-G_\Gamma(e),&e\notin K(\delta),\\
 \tanh J_e-G_\Gamma(e),&e\in K(\delta)\setminus\delta.
 \end{cases}
\tag{LF4}
\]
Both quantities are nonpositive by GKS, in the second case by retaining only the single edge. Decreasing unused couplings to zero therefore increases the backbone weight. An unused tested edge has \(\cosh0=1\); deleting it from the inherited ordering leaves the chosen trail unchanged. An unused untested edge did not affect any earlier exploration decision. This verifies that the limiting formula is the backbone weight on the smaller graph, including at zero couplings by continuity.

Now stop the original backbone at its first exit \(uv\) from \(S\). Its endpoint \(v\notin S\) was never visited earlier, so the entire prefix \(\delta:a\to v\) is a complete first-target backbone. The departure vertex \(u\) may have been visited earlier; no cut at \(u\) is used.

Retain only \(\Gamma[S]\) and \(uv\), leaving all other vertices isolated. Every deleted edge is unused by the prefix. Summing (LF4) over the allowable exit prefixes gives
\[
 \sum_{\delta:\,\mathrm{first\ exit}\ uv}r_\Gamma(\delta)
 \le G_{av}^{\Gamma[S]\cup\{uv\}}
 =\tanh J_{uv}\,G_{au}^{\Gamma[S]}.
\tag{LF5}
\]
The equality follows by integrating the leaf spin at \(v\); its partition factor cancels in the normalized correlation on \(S\). This is why the leaf argument avoids the revisited-departure problem.

## 3. First source switch and the stopped current

Order \(B=\{z_1,\ldots,z_m\}\), and let \(E_\Gamma(\ell;x)\) mean that \(x\) connects to no \(z_j\) with \(j>\ell\). Partition the root-hit event by its largest connected index. Finite labeled-strand switching gives
\[
 g_A^\Gamma Q_\Gamma^{A,0}(a\leftrightarrow B)
 =\sum_{\ell=1}^mG_{az_\ell}^\Gamma
 g_{P\triangle\{z_\ell\}}^\Gamma
 Q_\Gamma^{az_\ell,P\triangle\{z_\ell\}}(E_\Gamma(\ell;a)).
\tag{LF6}
\]
The first current on the right forces its \(a,z_\ell\) connection.

Explore only that first current until its first exit \(\delta:a\to v\). Since every target \(z_\ell\) is outside \(S\), the fixed prefix and deleted graph \(H\) do not depend on which target is considered. The positive explored trail connects \(a\) to \(v\) in the original total current. Hence a forbidden \(H\)-restricted path from \(v\) would give a forbidden original path from \(a\), and
\[
 \{\delta\}\cap E_\Gamma(\ell;a)
 \subset\{\delta\}\cap E_H(\ell;v).
\tag{LF7}
\]
This is an inclusion; deleting edges may remove connections.

After replacing the event by the right side, it no longer depends on explored first-current multiplicities. Their sum is \(P_\delta\). The residual first current has sources \(v\triangle z_\ell\) on \(H\). Its raw factor is
\[
 \frac{P_\delta Z_{v z_\ell}(H)}{Z_{a z_\ell}(\Gamma)}.
\]
Multiplying by \(G_{a z_\ell}^\Gamma\), and using (LF3), turns this into \(r_\Gamma(\delta)G_{v z_\ell}^{H}\). The second current remains on the full \(\Gamma\), with all remaining sources \(P\triangle\{z_\ell\}\).

This last point covers the near-pair case \(A=ab\) with \(b\in S\): \(b\) belongs to the untouched second color, and is not a stopping target of the first backbone. Visiting it inside \(S\) creates no additional stopping term.

## 4. Mixed-domain switch, exact normalization, and last-hit probability

For the fixed prefix, switch \(v,z_\ell\) using only common edges in \(H\). A labeled path in the total restricted to \(H\) can be toggled without changing any second-color count outside \(H\). The exact unnormalized identity is
\[
\begin{split}
 &Z_{v z_\ell}(H)Z_{P\triangle\{z_\ell\}}(\Gamma)
 Q_{H,\Gamma}^{v z_\ell,P\triangle\{z_\ell\}}(E_H(\ell;v))\\
 &\quad=
 Z_0(H)Z_{P\triangle\{v\}}(\Gamma)
 Q_{H,\Gamma}^{0,P\triangle\{v\}}
 (v\leftrightarrow z_\ell\text{ in }H,\ E_H(\ell;v)).
\end{split}
\tag{LF8}
\]
The connection must be in the *sum* of the two currents restricted to \(H\). It cannot be changed to first-color connectivity, or to unrestricted connectivity on \(\Gamma\). This is the inverse switch's exact compatibility event.

After division by \(Z_0(H)Z_0(\Gamma)\), the right law no longer depends on \(\ell\). The last-hit events are disjoint and their sum is the probability of hitting \(B\) in the \(H\)-restricted total. That probability is at most one, not identically one. Therefore the entire target sum at this prefix is at most \(g_{P\triangle\{v\}}^\Gamma\). Summing the prefixes and applying (LF5) proves (LF1).

This reconstruction keeps the two graph normalizers, the original additional sources, the restricted connectivity and the target collisions. No arbitrary-source FKG statement, removal of a sourced current from a union event, or third current is required.

## 5. Three related conclusions and their exact denominators

For \(A=ab\), (LF1) gives
\[
 Q_\Gamma^{ab,0}(a\leftrightarrow B)
 \le\frac1{G_{ab}^\Gamma}
 \sum_{\substack{u\in S,v\notin S\\uv\in E}}\tanh J_{uv}
 G^{\Gamma[S]}_{au}G^\Gamma_{vb},
\tag{LF9}
\]
also when \(b\in S\). For \(A=\varnothing\), it recovers the earlier vacuum return-flux theorem. If \(A\cap S=\{a\}\), the source component of \(a\) must contain another source, so taking \(B=A\setminus\{a\}\) gives the stated multipoint Simon–Lieb-type spin inequality after multiplying by \(g_A\).

In the actual critical nearest-neighbor state, fix \(a,b,M,N,S\) before free-box exhaustion. The single-current event \(C_a\not\subset\Lambda_N\) and the corresponding double-current boundary hit are cylinders: stop a path at its first visit to \(\partial\Lambda_{N+1}\). The stopped path lies in \(\Lambda_{N+1}\). Thus
\[
 \mu^{ab}(C_a\not\subset\Lambda_N)
 \le\frac1{G_{ab}}
 \sum_{u\in S,v\notin S,\ u\sim v}
 t_c\,G^S_{au}G_{vb}.
\tag{LF10}
\]
The right side is a finite spin-correlation expression. No infinite backbone or random deleted domain is passed through exhaustion.

For each fixed \(N\), minimize over the finite collection \(a\in S\subset\Lambda_N\):
\[
 \mathcal F_{ab}(N)=
 \min_{a\in S\subset\Lambda_N}
 \sum_{u\in S,v\notin S,\ u\sim v}t_c\,G^S_{au}G_{vb}.
\]
Then take the finite maximum over the source pairs. The quadratic theorem's outer factor becomes
\[
 \frac{\rho_M(N)}{g_*(M)}
 \le\frac1{g_*(M)}
 \max_{a\ne b\in\Lambda_M}\frac{\mathcal F_{ab}(N)}{G_{ab}}
 \le\frac{\max_{a\ne b}\mathcal F_{ab}(N)}{g_*(M)^2}.
\tag{LF11}
\]
There is no union factor counting pairs. One inverse \(g_*\) comes from the sourced hit probability and the other from the existing quadratic comparison.

A separate finite coupling adds an independent current with the *same pair sources*. Ordinary switching gives
\[
 \mu^{ab}_\Gamma(\mathcal H_T)
 \le Q_\Gamma^{ab,ab}(\mathcal H_T)
 =\frac{Q_\Gamma^{0,0}(a\leftrightarrow b,\mathcal H_T)}
 {(G_{ab}^\Gamma)^2}
 \le\frac{Q_\Gamma^{0,0}(\mathcal H_T)}{(G_{ab}^\Gamma)^2}.
\tag{LF12}
\]
For the boundary target, pass the final inequality using its two cylinder events; there is no need to pass the intermediate unrestricted \(a\leftrightarrow b\) condition. First hitting a radius around \(a\), and translation invariance, then give
\[
 \frac{\rho_M(N)}{g_*(M)}
 \le\frac{\tau_{00}(N+1-M)}{g_*(M)^3}.
\tag{LF13}
\]
The third inverse factor distinguishes this route from (LF11). It is not removed by any normalization.

## 6. Directly inspected primary proofs and their limits

The following primary sections were opened and read directly for this late inspection.

In [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), mixed-domain switching (5.5)–(5.6), Definition 5.6, the backbone formulas (5.13)–(5.18), the full Lemma 5.7 proof, the stopped-prefix calculation (5.48)–(5.58), and the complete Lemma 6.1 proof were inspected. The finite combinatorial content needed here is also reconstructed in (LF3)–(LF8).

The v2 display corrections are substantive bookkeeping points:

- In the stopped-prefix formula (5.53), the remaining source is \(vb_\ell\), as follows from the preceding raw sum; the displayed \(xb_\ell\) is not a new source.
- The final equality in (6.8) is an upper bound: the last-hit sum in (6.9) need not equal one.
- The second graph in that fixed finite-graph calculation remains the original \(G\), rather than changing to \(\mathbb Z^d\) mid-proof.
- The exit-prefix sum in (6.10) must retain the first-exit restriction to \(S\). The leaf argument (LF5) proves the needed bound without cutting at a possibly revisited departure vertex.

The dimensional boundary was checked directly: Lemma 2.17 assumes \(d\ge4\), and the use in (6.11)–(6.15) keeps that hypothesis. Theorem 1.12 is a conditional \(d=3\) lower bound assuming existence of the two-point exponent. The following paragraph states the polynomial upper FK one-arm problem as open in this version. No high-dimensional domain-selection estimate is used here. This is a version-specific input statement, not a fresh exhaustive survey of all possible one-arm estimates.

In [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the pointwise infrared bound (5.37), Corollary 5.8 and its complete proof (5.39)–(5.43) were reread. The lower bound uses the Simon boundary sum: a sum smaller than the exponential threshold would force a finite correlation length by iteration. At criticality \(\xi=\infty\); MMS then converts the boundary average into \(G(x)\ge c(1+|x|)^{-2}\) in dimension three. Hence \(g_*(M)\ge c(1+M)^{-2}\), with a source-window-dependent lower bound. No actual pure-power two-point asymptotic is inferred.

Earlier peer vacuum-return reviews and their old variational claims are not independently reannounced here. The fresh proof needed for the general source theorem is completely given above. No full proof of the \(d\ge4\) domain-selection theorem, or of every reference cited in these primary papers, was required or claimed.

## 7. The overlap decision and the remaining research target

The peer author's (18) follows by adding a vacuum current and applying the elementary one-hit identity:
\[
 \mu^{ab}(C_a\not\subset\Lambda_N)
 \le\frac1{G_{ab}}
 \sum_{z\in\partial\Lambda_{N+1}}G_{az}G_{zb}.
\tag{LF14}
\]
The annular-tail supplement uses the same switching identity after first hitting the inner boundary. These are variants of an established primary identity, not two independent new tail discoveries.

The supplement's additional susceptibility comparison is
\[
 \frac{\rho_M(N)}{g_*(M)}
 \le\frac{C}{g_*(M)^2}\left(\frac{\chi_N}{N^2}\right)^2.
\tag{LF15}
\]
It combines (LF14), or the inner-boundary version, with MMS and shell cardinality. Under the explicitly conditional all-real Gaussian regular variation of this unit, its twelfth-batch two-point comparison yields a decaying growing-window outer error. With \(M=N^\varepsilon\), \(0<\varepsilon<(p-1)/p\), and \(m\asymp M^{1/\gamma}\), \(\gamma>2\), the e9 quadratic theorem then gives the \(O(1/\log N)\) comparison in (AT10). Neither late peer manuscript states this particular Gaussian-RV-to-quadratic combination. It is retained as a conditional connection, not an unconditional new exponent.

The broader flux (LF11) keeps \(G^S_{au}\) where the elementary boundary bound uses a full-space first leg. That is a real additional variational possibility. It remains a target: suitable domains with uniformly sublinear \(\varphi_a(S)\) would produce a new rate, but neither the finite-source identity nor the \(d\ge4\) primary domain theorem establishes such domains in the actual three-dimensional state.

The old deterministic defect \(1-G_{ab}^W/G_{ab}\) controls an internal connection in a mixed-domain current and an exterior minorization. It is not a source-cluster escape probability. For example, attach a positively coupled leaf outside the single edge \(W=\{ab\}\). Integrating the leaf leaves \(G_{ab}\) unchanged, so the defect is zero, while the \(ab\)-current's even leaf count is positive with probability \(1-1/\cosh J_{a v}>0\). The source component can therefore leave \(W\) while \(a,b\) remain internally connected. This finite example verifies the event distinction only; it is not a critical-lattice counterexample to a stronger theorem.

The original macroscopic radial problem remains unaffected by the attribution update. The \(1/\log N\) majorant is not log-scale integrable, and fixed-window current laws do not yet control the full marked Taylor radial observable. All old units and files were kept read-only. No mathematical executable was run; hash computation verified source provenance only.
