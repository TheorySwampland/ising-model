# Independent review: complete even Taylor current records

## 0. Decision and read scope

**TC18–TC22 and the even-source part of Theorem 2 pass independent review.** The source current, its actual Taylor partition function, the complete integer record, parity cancellation, first boundary entrance, and the order of critical limits are all retained correctly.

Reviewed manuscript: `batch13-source-full-taylor-local-current-limit.md`, 23,470 bytes, SHA256 `22a0bf5372e1d7fbfb4003f0c7d75ceb2a1554f02bdbc61434291fc6373a349a` (local Git blob `4df75189d3c1f3ebea6ffb2520d8ae84b747236a`). I read the entire manuscript, TC1–TC27. This is a focused independent audit of the new even-source mechanism, not a second certification of the peer odd-source theorem underlying TC7. I checked the arithmetic and normalization of the Taylor averaging in TC8–TC17, but did not independently reconstruct the complete odd-source/IIC mixing package in this review.

The finite proof below can be verified without the odd-source peer comparison, without regular variation, and without the strict susceptibility lower growth. It needs the retained native Gaussian upper estimates, ordinary switching, finite-source critical current existence and absence of infinite two-current components. For the response inequality there is also a short independent route through the already audited finite DSS theorem, included in Section 2.

The conclusions supply actual quantitative local information. They do not control the list's macroscopic radial observable or the effective-exponent primitive required for fixed pure-power normalization.

## 1. Exact occurrence insertion, including cancelled labels

Work first on a finite connected zero-field ferromagnet with positive finite edge couplings and \(f\ge0\). Let \(Y=\sum_xf_x\sigma_x\),
\[
 \ell_y=\langle\sigma_yY\rangle,\qquad
 M(z)=\langle e^{zY}\rangle,\qquad
 H_y(z)=\langle\sigma_y\sinh(zY)\rangle,\qquad
 m_y(z)=H_y(z)/M(z).
\]
The complete even Taylor law has an even ordered list \(\mathbf p=(p_1,\ldots,p_m)\) with probability
\[
 \frac{z^m\prod_i f_{p_i}\,g_A}{m!\,M(z)},\qquad
 A=\triangle_i\{p_i\},
 \tag{ER1}
\]
then independent currents \((n_{\rm s},n_0)\) with source sets \((A,\varnothing)\). The \(m=0\) term is present. The list is finite almost surely, even when its sites range over a countable lattice, because the displayed probabilities sum to one.

For any occurrence index \(i\) and observation vertex \(y\), switching yields the **unnormalized** identity
\[
 g_A\,Q^{A,\varnothing}(y\leftrightarrow p_i)
   =G(y,p_i)\,g_{A\triangle\{y\}\triangle\{p_i\}}.
 \tag{ER2}
\]
To see its scope, transfer the pair \(\{y,p_i\}\) to the second current. The latter then connects the two vertices, so the switching indicator on that side is identically one. This works even if \(p_i\notin A\) because other occurrences cancelled it. When \(p_i=y\), the toggled pair is empty and both sides are \(g_A\). The identity is not restricted to distinct remote sources.

Let \(C_y\) be the total-current component of \(y\), and
\(c_y=\sum_{i=1}^m1_{\{p_i\in C_y\}}\). A connected component has an even number of parity sources, so its number of list occurrences is even as well. Sum (ER2) against (ER1) and select the occurrence index:
\[
\begin{aligned}
 \mathbb E_{\mathcal E^z}c_y
 &=\frac1{M(z)}
   \sum_{\substack{m\ge2\\m\ {\rm even}}}
   \frac{z^m}{m!}
   \sum_{\mathbf p}\prod_i f_{p_i}
   \sum_{i=1}^mG(y,p_i)g_{A\triangle\{y\}\triangle\{p_i\}}\\
 &=\frac{z\ell_y}{M(z)}
   \sum_{\substack{q\ge1\\q\ {\rm odd}}}
   \frac{z^q}{q!}
   \sum_{p_1,\ldots,p_q}\prod_j f_{p_j}
   g_{\{y\}\triangle\triangle_j\{p_j\}}\\
 &=z\ell_y\,m_y(z).
 \tag{ER3}
\end{aligned}
\]
The selected index produces \(m/m!=1/(m-1)!\). There is one factor \(z\ell_y\) and the remaining series is \(H_y(z)\). In particular there is no extra \(M\), no omitted \(M\), and no conditioning on the list having positive order.

For \(L_S=\sum_i1_{\{p_i\in S\}}\), direct selection without a connectivity indicator gives
\[
 \mathbb E_{\mathcal E^z}L_S
 =\frac z{M(z)}\sum_{y\in S}f_yH_y(z)
 =z\sum_{y\in S}f_y m_y(z).
 \tag{ER4}
\]
These prove TC19's identity and TC20 exactly. All summands after switching are nonnegative, so the later infinite source sums admit Tonelli.

## 2. Independent response bound and the clipping factor

The manuscript bounds \(m_y(z)\) by \(z\ell_y\) using the retained rooted occupation identity. That derivation is compatible with the constants above. There is a separate short proof useful for this audit.

DSS Corollary 1.3 on a finite ferromagnet gives
\[
 \operatorname{Cov}_{tf}(\sigma_y,\sigma_x)\le G(y,x).
\]
The theorem applies to every real field \(tf\); here \(t\ge0\). Differentiate the magnetization and use \(f_x\ge0\):
\[
 \frac d{dt}\langle\sigma_y\rangle_{tf}
 =\sum_x f_x\operatorname{Cov}_{tf}(\sigma_y,\sigma_x)
 \le\sum_x f_xG(y,x)=\ell_y.
\]
At zero field the magnetization is zero. Therefore, for every finite \(z\ge0\),
\[
 0\le m_y(z)\le z\ell_y.
 \tag{ER5}
\]
This uses only a scalar covariance bound in a nonnegative weighted direction, not a bond comparison or an unproved matrix order at nonzero fields. Combining with (ER3)–(ER4),
\[
 \mathbb E c_y\le z^2\ell_y^2,\qquad
 \mathbb E L_S\le z^2\sum_{y\in S}f_y\ell_y.
 \tag{ER6}
\]
The same bounds follow in the prescribed critical field after the fixed-\(f,z\) limit. No small-\(z\) assumption is present.

Let \(C_A\) be the union of total-current components meeting the parity source set \(A\), with \(C_\varnothing=\varnothing\). Every such component contains at least two distinct parity sources, hence at least two occurrences. Thus, pathwise,
\[
 1_{\{y\in C_A\}}\le\frac12c_y.
 \tag{ER7}
\]
If a component contains only even-multiplicity marked sites and no parity source, \(c_y\) may be positive although \(y\notin C_A\); the inequality remains valid. The argument never identifies \(c_y\) with the number of parity sources.

## 3. Complete integer-record coupling

For a finite observation set \(S\), let \(\mathcal R_S(n)\) contain all single-current components meeting \(S\), every internal integer edge count, and every zero edge incident to those components. Isolated observation vertices are components and remain in the record.

Fix a deterministic occurrence list, hence a fixed even \(A\), and a pair \((n_{\rm s},n_0)\) with law \(Q^{A,\varnothing}\). Define \(T_A\) to swap the two colors on every edge outside \(C_A\), leaving inside edges unchanged. Crossing edges are zero in **both** colors because \(C_A\) is a union of components of their sum.

The map preserves:

1. The first source set \(A\), because every source lies inside \(C_A\).
2. The second source set \(\varnothing\), because both exterior currents are sourceless and there is no crossing current.
3. The product of integer-current weights, edge by edge, including factorials and all positive multiplicities.
4. The total current and therefore \(C_A\) itself.

Consequently \(T_A\) is an involution preserving \(Q^{A,\varnothing}\). Write \(T_A(n_{\rm s},n_0)=(n_{\rm s}',n_0')\). Couple the **original** vacuum \(n_0\), whose marginal is \(\mu_\varnothing^{\rm cur}\), with \(n_{\rm s}'\), whose marginal is \(\mu_A^{\rm cur}\).

If \(C_A\cap S=\varnothing\), every single-current component meeting \(S\) lies outside \(C_A\). There, \(n_{\rm s}'=n_0\) at every edge. Neither current can cross the common zero boundary into \(C_A\). Their component vertex sets, all internal integer counts, and all incident zeros therefore agree. This proves
\[
 \operatorname{TV}\!\left(
 \mathcal L_{\mu_A^{\rm cur}}\mathcal R_S,
 \mathcal L_{\mu_\varnothing^{\rm cur}}\mathcal R_S\right)
 \le Q^{A,\varnothing}(C_A\cap S\ne\varnothing).
 \tag{ER8}
\]
When \(A=\varnothing\), this is the ordinary swap of two independent vacuum currents, and the left side is zero. No separate exception or renormalization is needed.

The preceding proof is valid for arbitrary \(S\), including \(S\cap A\ne\varnothing\): the good event is then empty and the bound can be trivial. The original peer theorem states its useful separated case; averaging does not require separation because the coupling proof itself is valid without it.

Average the listwise couplings using the **unchanged** list weights (ER1). The original vacuum marginal is identical for every list, so its mixture remains exactly \(\mu_\varnothing^{\rm cur}\). The coupling inequality, union bound, (ER7), and (ER3) give
\[
 \operatorname{TV}\!\left(
 \mathcal L_{\mathcal E^z}\mathcal R_S(n_{\rm s}),
 \mathcal L_{\mu_\varnothing^{\rm cur}}\mathcal R_S\right)
 \le\frac z2\sum_{y\in S}\ell_y m_y(z)
 \le\frac{z^2}{2}\sum_{y\in S}\ell_y^2.
 \tag{ER9}
\]
This is TC21, with the factor \(1/2\) verified. The source list is not observed by \(\mathcal R_S\). Adding it to the observation would invalidate the claimed vacuum comparison.

## 4. First boundary entrance

Let \(W=v+\Lambda_r\) be a nearest-neighbor lattice box. If \(C_A\) meets \(W\), either \(A\cap W\ne\varnothing\), or a total-current path from an outside parity source reaches \(W\) through its inner vertex boundary. Hence
\[
 \{C_A\cap W\ne\varnothing\}
 \subset
 \{L_W\ge1\}\ \cup\
 \bigcup_{y\in\partial_{\rm in}W}\{y\in C_A\}.
 \tag{ER10}
\]
The first event is paid by **occurrences**, so repeated nearby labels are still counted. If a parity source is inside the box, that event is already paid; one must not assume every path begins outside. Conversely, in the remaining case a first entrance necessarily exists. This is the exact condition needed for the boundary rather than volume term.

Combine (ER4), (ER7), and (ER3):
\[
 \operatorname{TV}\le
 z\sum_{y\in W} f_y m_y(z)
 +\frac z2\sum_{y\in\partial_{\rm in}W}\ell_y m_y(z)
 \le z^2\sum_{y\in W}f_y\ell_y
       +\frac{z^2}{2}\sum_{y\in\partial_{\rm in}W}\ell_y^2.
 \tag{ER11}
\]
The constant multiplying the first term is one, and the second has the same one-half as (ER9). No bound on the mutual source distances is involved.

For the Gaussian \(f_N=V_N^{-1/2}w_N\), the retained real-scale estimates give
\[
 \sup_y f_N(y)\ell_N(y)\le CN^{-3},\qquad
 \sup_y\ell_N(y)^2\le C\chi_{\lfloor N\rfloor}/N^3.
\]
The lattice box has at most \(C(1+r)^3\) vertices and \(C(1+r)^2\) inner-boundary vertices. Thus (ER11) is precisely
\[
 \operatorname{TV}\le
 Cz^2\left[\frac{(1+r)^3}{N^3}
       +\frac{(1+r)^2\chi_{\lfloor N\rfloor}}{N^3}\right].
 \tag{ER12}
\]
Its constants are uniform in the center \(v\), in real \(N\) sufficiently large, and in \(1\le r\le N\). The Gaussian has not been translated when the observation window is translated; the uniform supremum bounds justify every center.

Since \(\chi_{\lfloor N\rfloor}\le CN^2\), a fixed \(r\) gives \(C_rz^2/N\), and \(r_N=o(\sqrt N)\) makes (ER12) tend to zero for bounded \(z\). The first term then also vanishes. At \(z=0\), the law is exactly the two-vacuum ensemble, so all estimates extend continuously and trivially to zero.

The use of \(\chi_N/N^{4/3}\to\infty\) is unnecessary in this even argument. That stronger input is used on the odd near-root term, not to derive (ER12).

## 5. Critical passage and countable source mixtures

The required primary input is stated explicitly in ADC v4, Section 3.2, footnote 3: for fixed finite source sets \(A,B\), the free-current laws arise as weak limits of finite free boxes, and their two-current union has no infinite positive-current path for \(\beta\le\beta_c\). The critical case uses continuity of the transition. This statement applies to the prescribed nearest-neighbor model in dimension three; it is separate from that paper's four-dimensional triviality theorem.

I freshly inspected that statement and its location, the finite switching formula (3.6) and infinite formula (3.10), and the peer's complete Section 3 source-record passage. I do not claim to have newly reproved the underlying critical continuity theorem in this focused review.

Here is why this precise input suffices for the exchange rather than a formal infinite swap. At a fixed finite \(A\), \(C_A\) is almost surely a finite union of finite total-current components. For each candidate finite vertex set \(C\), the event \(C_A=C\) is a cylinder event: \(A\subset C\), every total-current component inside \(C\) meets \(A\), and all crossing counts vanish. The finite involution identity, restricted to \(C_A=C\) and tested against a bounded cylinder function, involves finitely many edges after \(C\) is fixed. It passes through free-box exhaustion. Sum the resulting identities over all finite \(C\); their total critical probability is one. The identity for cylinder functions extends to the full current sigma field, proving that the infinite critical map preserves \(Q^{A,\varnothing}\). This also explains why no operation on an infinite strand is required.

A single current is a subgraph of the two-current union, so every single-current component in the observation is finite almost surely. The complete record \(\mathcal R_S\) is measurable and countably valued for fixed finite \(S\), and (ER8) follows directly from the constructed critical coupling. One need not claim that ordinary weak convergence alone controls an arbitrary nonlocal record.

For the complete Gaussian source, first define the critical current law of each fixed list. At fixed \(N,z\), \(f_N\in\ell^1\). Truncating \(f_N\) in \(\ell^1\), while keeping its original normalization \(V_N^{-1/2}\), makes \(Y_N\) converge uniformly as a function of the spins. Hence its exponential and sinh expectations converge, including the positive normalizers. The even partition has \(M_N(z)\ge1\); when \(z>0\), the odd rooted partition has the explicitly retained positive lower bound \(z\ell_N(v)\).

The list weights are on a countable disjoint union of finite ordered lists. They converge pointwise to probabilities whose total mass is one, so they converge in total variation. Mixtures of the fixed-list critical current kernels therefore converge in total variation. The identities (ER3)–(ER4) can also be passed directly by nonnegative series and Tonelli. The response upper bound keeps their expectations finite at every fixed \(N,z\). Thus the complete source sum is justified before the limit \(N\to\infty\), and no rare-event denominator is bounded by a scale-independent constant.

The precise adopted chain is therefore: finite identities; fixed finite-source critical current theorem; finite \(C_A\)-record passage; critical listwise couplings; countable full Taylor mixture; real-scale Gaussian estimates. It does not interchange an infinite random hole with outer-box limits.

## 6. Other portions of the manuscript checked at their proper scope

The following checks concern algebra or consequences; they do not replace the separate peer audit of TC7.

- In TC8–TC10 the coefficient bound for order \(2j+1\) is correct:
  \((2j+1)!!/(2j+1)!=1/(2^j j!)\). Dividing \(H_v(z)\) only by \(z\ell_v\) yields a Poisson-type upper series, not a normalized equality. It supplies every fixed occurrence moment uniformly on \(0<z\le Z\).
- TC11 is a one-occurrence selection under the odd law and has \(H_v\) in the denominator; it is different from (ER4). The two distinguished-spin pairing classes in TC12 have multiplicities \((2j-1)!!\) and \(2j(2j-1)!!\), including \(j=0\) separately. The summed bound TC13 and Gaussian near-list estimate TC14 follow.
- Conditional on an exact far odd occurrence list, parity reduction leaves a nonempty odd remote set of size \(k\le m\). The polynomial \(k\)-cost in TC7 can be averaged using TC10. There is no conditional-probability renormalization of the far-list event. Given TC7, the displayed choices \(d_N=\lfloor\sqrt N\rfloor\) and \(R_N=\lfloor d_N^{\kappa/4}\rfloor\) give the stated explicit powers. The two Panis moduli remain qualitative.
- The local source-toggle score TC23 is the finite parity-sector ratio. Toggling a fixed edge join changes the source parity by its boundary, and the product \(t_e^{1-2(n_e\bmod2)}\) is bounded for a fixed join at \(\beta_c>0\). This proves TC24 and its even analogue with the exact \(H_v\) or \(M\) denominator. TC26 therefore follows from (ER9). Growing joins would require separate score bounds.
- The conditional even/odd Poisson-sector formula in TC27 controls every fixed local count exponential uniformly in source and volume. With the bound at twice the requested exponent it supplies uniform integrability, so local TV convergence extends to fixed polynomial or exponentially bounded local count tests. It does not supply moments of component size or of the full source geometry.

## 7. What is gained and what remains unproved

The new even-source estimate is a native, all-real-scale, quantitative comparison for complete single-current records attached to a fixed observation window, and even to windows with radius \(o(\sqrt N)\). The source law includes all Taylor orders and all repeated labels. Its rate follows after averaging the exact insertion identity, so it does not inherit a qualitative IIC mixing modulus.

It remains a local observation theorem. The full source label record and the macroscopic component surplus are not part of the vacuum observation. In particular a small error in (ER12) does not control the radial expectation
\(\nu_{N,z}(q_N-k_N)\), whose geometry lives at scale \(N\) and whose marks are unbounded and nonlocal. The bound cannot be multiplied by an unproved macroscopic replacement coefficient.

Likewise complete single-current records do not automatically compare the complete components formed after adding further independent currents: extra currents may cross a zero boundary used in a single-current comparison. Fixed local two-color count vectors can instead be compared by taking a product with an independent common vacuum law, since that observation is local. No enlarged component-record conclusion is implicit.

Accordingly this audit approves TC18–TC22, the even-source part of Theorem 2, its fixed even-spin consequence TC26, and the relevant local count integrability consequence. Fixed pure-power amplitude, full-sequence spin-law uniqueness and persistent non-Gaussianity are not established by these estimates.

### References and provenance

- Audited own draft: `full-taylor-local-current-limit.md`, SHA256 shown in Section 0, TC1–TC27 read completely; focused independent adoption TC18–TC22.
- Peer `multiple-remote-source-records.md`, local blob `f39f109fa6aa50c2a3b8025eeff7e31d53ff47cf`, read completely. Its finite exchange and fixed finite-record passage were independently reconstructed above.
- Peer `annealed-domain-mixing.md`, Sections 1–3 read including the critical finite-cluster passage; no rate from its later unrelated sections is needed.
- Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 3.1 Lemma 3.3 and Section 3.2 footnote 3, equations (3.6), (3.10). These are the finite switching and fixed-source critical ingredients.
- Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, with Theorem 1.1 and Lemma 2.1 fully audited in the companion cycle-cut review. Used here only for the independent derivation (ER5).
- Own retained Gaussian/susceptibility comparison proofs, read completely earlier in this batch. Only their native uniform upper bounds are needed for the even theorem.

