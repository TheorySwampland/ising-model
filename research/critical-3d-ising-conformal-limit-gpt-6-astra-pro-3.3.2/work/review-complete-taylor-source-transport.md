# Independent review of complete Taylor source transport

Research date: 2026-10-07. Unit: Ising 3.3.2, batch 19. Reviewer: the independent new-unit/finite-tilt branch, distinct from the CT corollary author. No other unit was modified and no numerical spin or current computation was run.

**Verdict: pass for CT1–CT7 at the stated scope.** The fixed-cardinality GO5 theorem does imply qualitative transport of the complete original positive Gaussian Taylor law, including its ordered labels, exterior total integer counts and original root-marked port partition. The cutoff order and compact-positive-tilt uniformity are correct. The result does not provide a quantitative all-order inverse-logarithmic rate, an integrable macroscopic radial forcing, or HI43's differently colored signed exterior remainder.

## 1. Exact text and reading scope

The reviewed main text is [complete-taylor-source-transport.md](complete-taylor-source-transport.md), 20086 bytes, SHA256

`f1818c78a314597cbb386aaf2f06f9abd41511dfdce6a3bc3db15e7bbbad737f`, git blob `8f52c29be9ef00bdf634bb3d78fb57a28c0dfa95`.

The complete main text was first read in its scratch predecessor, SHA256 `3798edf7ba87c83f3fc70b636e0b7cf66f3a91fb785454ae84439f90c84b7589`. A final direct byte diff verified the repository changes: the title and introductory provenance paragraph were updated; Section 5.2 now states the intended range \(0<\zeta<1/54\) explicitly; and the adoption paragraph records the already preserved peer parent, completed independent review, and the response uses explained below. All CT1–CT7 formulas and their proofs otherwise agree. These final text changes were read and accepted in this review.

For the transfer, the reviewer independently read the precise GO5 statement and its finite mixture, inverse tilt, marked-partition recovery, uniform exterior input and exponent budget in peer 3.3.3's `work/growing-odd-source-factorization.md`, especially GO5 and GO9–GO25. Its fixed remote commit is `4a7eb47e3617168dc00c4e2498d2d0b64eee5a16`, blob `2268ef099a200e597928b4e40fbc6f11e1f01a4e`, SHA256 `351d8203e20c1d994167ffa371bb26b4c07ebaa91f49b7584ec927d4a4bea3cb`. The theorem uses the same original critical free state and full integer counts. This transfer review does not re-certify every older theorem in that peer proof's ancestry or every historical claim in its status file.

The own-unit source law and passages were checked against `positive-tilt-source-multiplicity.md`, PT1–PT11, PT18–PT25 and Section 7, SHA256 `a3cca94383093eebf8fc0308091cedce42eeac18183f5f65251fa8bc97e9c6e9`. The earlier occurrence and near-root budgets in `full-taylor-local-current-limit.md`, TC8–TC14, were also read, together with their retained independent review. That author's unchanged SHA256 is `22a0bf5372e1d7fbfb4003f0c7d75ceb2a1554f02bdbc61434291fc6373a349a`. These earlier budgets are dependencies rather than newly discovered source-order bounds.

For the claimed HI43 boundary and limited outer-tail reuse, the actual retained-color definitions HI19–HI31 and the distinct-scale remainder HI37–HI43 in `higher-annular-insertion.md` were read directly. Its SHA256 is `05eaf7ffb0337ecf20378995376558c5a357cc4e668c2649f2d5f71c8b41aba1`.

## 2. CT1 and the order tail keep the original odd normalizer

At one fixed real source scale, write \(X_N=M_{f_N}\), \(\operatorname{Var}_0X_N=1\), \(\ell_u=(Gf_N)_u>0\), and \(H_u(z)=E[\sigma_u\sinh(zX_N)]\). The complete odd-list probability is

\[
\frac{z^m}{m!H_u(z)}\prod_{j=1}^mf_N(p_j)\,
g_{\{u\}\triangle\{p_1\}\triangle\cdots\triangle\{p_m\}},
\qquad m\ge1\text{ odd}.
\]

This is exactly PT5. The denominator is the odd marked series \(H_u\), not the even MGF. Conditional on the complete ordered list, the current law is the original independent vacuum and parity-reduced source current. All occurrence marks remain recorded even when their parity cancels.

For \(m=2\ell+1\), the distinguished-spin pairing gives

\[
E[\sigma_uX_N^{2\ell+1}]\le(2\ell+1)!!\,\ell_u,
\qquad H_u(z)\ge z\ell_u.
\]

Thus the individual order mass is bounded by

\[
\frac{(z^2/2)^\ell}{\ell!}.
\]

Summing the tail proves CT2 uniformly over roots and \(0<z\le Z\). The bounds need not sum to one; they are only a summable majorant. They also imply every fixed polynomial moment and, in particular, uniform integrability of the occurrence count. No quantitative source-count theorem has yet been averaged at this step.

## 3. CT3: repeated labels are removed only on a controlled error event

Let \(C(\mathbf p)=\sum_{i<j}\mathbf1_{p_i=p_j}\). Fix an unordered pair of occurrence indices before summing. On its diagonal, the two source marks cancel because \(\sigma_x^2=1\), but their two source weights remain \(f_N(x)^2\). Removing this pair leaves an odd ordered list. The coefficient identity is

\[
\frac{\binom m2}{m!}=\frac1{2(m-2)!}.
\]

Hence the remaining complete odd series is exactly the original \(H_u(z)\), and

\[
E C(\mathbf p)=\frac{z^2}{2}\sum_xf_N(x)^2.
\]

This includes triple and higher multiplicities with the correct pair count. It also includes coincidences of a repeated label with the root. There is no rare source-ratio denominator after the cancellation.

The native Gaussian sum and variance comparison give

\[
\sum_xf_N(x)^2\le C/\chi_N\le CN^{-4/3}.
\]

Markov's inequality therefore gives the stated repeat-event cost. A label coinciding with the root without a second equal occurrence is handled by the separate near-window event, since both compared roots lie in that window.

This exclusion is necessary for the stated marked-partition transfer. Reducing a repeated list modulo two identifies its current source sector but generally loses canceled original marks. On the good set the map from the original ordered indices to the peer's distinct port set is a bijection; outside it the original indexed partition is retained and its probability is charged to the error. The final laws in CT7 have not permanently discarded repeated marks.

## 4. CT4–CT5: the two-distinguished-factor pairing is correct

For a finite cube \(B\), put \(Y_B=M_{f_N\mathbf1_B}\) and \(L_B=\#\{j:p_j\in B\}\). Selecting one occurrence gives

\[
E L_B=\frac z{H_u(z)}\sum_{\ell\ge0}\frac{z^{2\ell}}{(2\ell)!}
E[\sigma_uY_BX_N^{2\ell}].
\]

There are two pairing classes. Pairing \(\sigma_u\) to \(Y_B\) gives \((2\ell-1)!!\,(Gf_{N,B})_u\). Pairing \(\sigma_u\) to an \(X_N\) and then \(Y_B\) to another \(X_N\) gives

\[
2\ell(2\ell-1)!!\,\ell_u\langle f_{N,B},Gf_N\rangle.
\]

At \(\ell=0\), only the first class occurs, with \((-1)!!=1\). Using \((2\ell-1)!!/(2\ell)!=1/(2^\ell\ell!)\), the two series sum to

\[
\frac{ze^{z^2/2}}{H_u(z)}
\left[(Gf_{N,B})_u+z^2\ell_u\langle f_{N,B},Gf_N\rangle\right].
\]

The lower bound \(H_u\ge z\ell_u\) proves CT4. This is the earlier TC11–TC13 near-occurrence calculation applied to the present common exclusion window.

If \(|u|\le AN\), retaining a radius-\(N\) cube around \(u\) in the convolution gives \(\ell_u\ge c_A b_N\chi_N\). The Gaussian is bounded below there by an \(A\)-dependent fixed multiple of \(b_N\). If \(u\) lies in the inner half of a radius-\(R\) cube \(B\), then \(B\subset u+\Lambda_{CR}\), so

\[
(Gf_{N,B})_u\le b_N\chi_{CR}\le Cb_NR^2.
\]

The second term has a different normalization:

\[
\langle f_{N,B},Gf_N\rangle
\le C R^3 b_N^2\chi_N\le C R^3/N^3,
\]

using the global convolution upper bound PT29a and \(V_N\asymp N^3\chi_N\). These two calculations prove CT5. The volume term does not carry an extra susceptibility factor. Roots in \(x_0+\Lambda_h\), \(|x_0|\le AN\), remain in a fixed enlarged macroscopic ball, and \(h\ll R\) places them in the inner half of the common exclusion cube. Thus the estimate is uniform at both roots.

## 5. Fixed-cardinality GO5 and the CT7 mixture proof

Fix an integer cutoff \(K\ge1\) first. The GO5 constants and thresholds are replaced by their maxima over the finitely many positive odd \(k\le K\). Its exponent \(b\) can be chosen from GO24 depending on \(a\), independently of \(k\). In particular no hidden source-count-dependent observation window is being compared.

Choose \(0<r<2/3\), \(0<a<1/36\), \(0<\zeta<ra\), and use outer radius \(R=N^r\), near-root radius \(h=N^\zeta\), exterior buffer \(s=R^b\). Then \(h<R^a\) with a strict exponent gap. GO5 applies after translating the **zero-field current geometry** by \(x_0\). The Gaussian weights stay centered at the original source center and are identical in the two Taylor laws; they are not re-centered separately at the two roots.

On the same good-list set for both roots, all labels are distinct and outside \(x_0+\Lambda_R\), and \(m\le K\). Hence GO5 gives, uniformly over every such full list,

\[
g_{\{v\}\cup P}/g_{\{u\}\cup P}=1+O_{K,a}(1/\log R),
\]

and the same bound for the conditional exterior-total/marked-partition TV. Its uniformity over all far-port positions includes arbitrarily large diameters, so summation over the countably infinite good-list set is legitimate.

For precision, denote the common list weight excluding the root correlation by \(w(\mathbf p)\), and put \(r(\mathbf p)=g_{vP}/g_{uP}\). The two conditional-good list laws have density ratio

\[
\frac{r(\mathbf p)}{E_{\mathcal Q_u(\cdot\mid\mathrm{good})}r}.
\]

Their full odd normalizers \(H_u,H_v\) cancel only **after** this conditioning. If \(|r-1|\le\delta<1\), normalized tilting gives TV at most \(\delta/(1-\delta)\). This is valid on a countable list space, since the weights sum to one and have common support. Add the common-index conditional-current TV, then restore each law's bad-list mass. CT2, CT3 and CT5 give exactly the CT6 budget and therefore CT7, with the two order tails and the polynomial losses stated there.

The exponent interval is nonempty precisely at the displayed strict range \(\zeta<1/54\): \((2/3)(1/36)=1/54\). For the concrete example \(r=3/5\), \(a=1/50\), \(b=7/50\), \(\zeta=1/100\), one has \(\zeta<ra=3/250\), and the peer's \(\nu=3/20\), \(\kappa=3/10\) give \(a<\nu b\), \(b<\kappa/2\). The near-source power is \(2r-4/3=-2/15\). Rounding is harmless after the fixed exponent gaps and all finitely many GO5 thresholds are satisfied.

## 6. Limits, observation spaces and tilt uniformity

At fixed \(K\), every displayed non-tail error tends to zero as \(N\to\infty\). Then \(T_Z(K)\to0\). This proves a qualitative vanishing modulus uniformly over \(0<z\le Z\), the macroscopic center bound, and the stated near-root window. No constant involving the random, unbounded source degree is silently replaced by a uniform one. An unspecified diagonal cutoff also gives an unspecified vanishing modulus; it does not give \(C_Z/\log N\).

The uniformity includes arbitrarily small positive tilts because the lower odd normalizer \(z\ell_u\) cancels the only potentially singular factor. At \(z=0\), the limiting one-label law has the separate continuous interpretation in PT Section 6. CT7 as printed concerns positive real tilts; no TV assertion for complex tilts is made.

The output record is the actual ordered occurrence list, exterior **total** integer counts on all edges outside \(E(W)\), including boundary-crossing edges, and the root-marked partition with a common abstract root label. It is not a record of the exterior source color separately. The fixed-list current passage precedes the countable Taylor sum and the large-scale limit. The existing fixed-scale summable-source passage retains the original normalization and justifies that mixture in TV. Nothing here sets a truncated finite-box source variance equal to its infinite-state value before taking the limit.

## 7. What CT7 really supplies for the Gaussian response

There is a useful genuine response consequence, although it gives no stronger macroscopic rate. Under the full rooted Taylor law let \(K_u\) be the original number of occurrence marks in the root component. It is a function of the indexed marked partition and satisfies \(1\le K_u\le m\). The order majorant gives

\[
\sup_{N,u,0<z\le Z}E[m\mathbf1_{m>J}]
\le\sum_{\ell:\,2\ell+1>J}
(2\ell+1)\frac{(Z^2/2)^\ell}{\ell!}\longrightarrow0.
\]

Thus applying CT7 first to a bounded truncation of \(K_u\), then sending the truncation to infinity, proves

\[
\Omega_{N,u}(z)-\Omega_{N,v}(z)=o(1)
\]

uniformly on the same small root windows and bounded positive tilts. By the exact PT7 identity,

\[
\Omega_{N,u}(z)=\frac{z(Gf_N)_u}{m_{N,u}(z)}\ge1,
\qquad
d_{N,z}(u)=A_{N,z}1(u)=1-\Omega_{N,u}(z)^{-1}.
\]

Therefore the actual response row also has qualitative small-window transport. It would be wrong to substitute \(E(1/K_u)\) for \(1/EK_u\); no such substitution is needed here.

Nor is an arbitrary new local/exterior joint theorem necessary for every local score covariance. For a fixed edge \(e=\{u,v\}\subset E(W)\), PT21–PT23 provide an exact Radon–Nikodym transport: tilt by the bounded local source-color parity score \(\Psi_e/r_z\), then resample that edge's opposite-parity count. This preserves the labels and all exterior total counts. Consequently, for any common \(0\le F\le1\) depending only on that preserved label/exterior-total record,

\[
\frac{\operatorname{Cov}_{\mathcal Q_u}(\Psi_e,F)}{r_z}
=E_{\mathcal Q_v}F-E_{\mathcal Q_u}F.
\]

CT7 bounds this particular covariance by its exterior marginal TV. The wired statistic \(\widehat K_W\) is also a common function of the preserved record; its unbounded expectation follows by the same occurrence-tail truncation. This does not assert independence of arbitrary local and exterior records, and a function of the original full marked partition need not itself be preserved by the edge resampling.

The precise remaining forcing difficulty is quantitative and macroscopic. The original equation is

\[
\partial_{\log N}L_{f_N}(z)
=-z^2\langle a_N,d_{N,z}\rangle_{\nu_N},\qquad
a_N(u)=|u|^2/N^2-\nu_N(|u|^2/N^2).
\]

It samples roots across diameter \(O(N)\). Chaining windows of diameter \(h=N^\zeta\) incurs order \(N^{1-\zeta}\) steps. Even a hypothetical all-order \(C_Z/\log N\) version of CT7 would not give a vanishing macroscopic oscillation under this chaining, and \(1/\log N\) is itself not integrable in \(dN/N\). A direct chaining argument would need a local error \(o(N^{\zeta-1})\) merely for macroscopic flatness, and stronger controlled errors or a signed cancellation for the logarithmic-scale primitive. CT7 supplies neither. It also compares two roots at one fixed source scale, without identifying the changing-source laws or their signed radial pairing across scales.

The existing positive-field Gaussian profile estimate already gives \(|\Omega_{N,v}-\Omega_{N,u}|\le C_{A,Z}z^2|u-v|/N\), and PT23 then has the old integrable adjacent-score budget. These allow an order-one macroscopic profile variation; the new full marked-exterior theorem is additional information, not a stronger bound on that radial forcing.

## 8. HI43 has a different joint law and a different required rate

The main text's Section 7 correctly places a joint-law obstruction here, rather than treating every local score covariance as inaccessible. HI43 tests a centered signed fourth remainder against a retained **first-color** exterior function \(F(m)\), uniformly over each finite count projection before a prescribed free-exhaustion upper limit. Its exact gains HI19 and HI27 keep a \(bp\)-source color and an independent vacuum, then inspect several target components in their common total. The gain contains

\[
H_q(C_1,\ldots,C_q)=
\sum_{J\subseteq\{1,\ldots,q\}}(-1)^{|J|}
G_{ab}^{\Gamma\setminus\cup_{j\in J}C_j}/G_{ab}^{\Gamma}.
\]

GO5 and CT7 observe a total-current exterior and a port-connectivity partition. They do not retain the exterior color allocation tested by \(F\), the complete vertex sets of all the target components, or the coupled multi-hole deleted correlations in this alternating sum. The exact local one-edge RN identity in Section 7 above does not identify this multi-target retained-color signed measure. GO3's separate local source-color marginal cannot be joined to GO5's exterior total/partition marginal by declaring independence.

The missing estimate is the actual uniform \(C/L^2\) variation bound on \(\mathscr R_{x,4}^{\Gamma}\), including the chain-mass corrections and all retained-color gains in HI40. A fixed number of Taylor or port marks does not supply this extra inverse logarithm or the missing signed joint response. The finite negative record in HI30 remains compatible with the positive transport theorem; it is not a counterexample to CT7.

The limited outer-tail improvement claimed in the main text is correct. HI23 gives \(C_r B_x^{r-1}\rho_M(N)\) after the fixed-parameter passage, with \(B_x\le CM^2\). The peer's rooted bound \(\rho_M(N)\le CM^2/N\), rather than the old larger-event \(CM^3/N\), yields \(C_rM^{2r}/N\), and hence \(CM^8/N\) at \(r=4\). It leaves the signed interior measure and the \(L^{-2}\) requirement unchanged.

## 9. Adoption conclusion

CT1–CT7 preserve the original odd partition, every occurrence mark, and the full stated exterior observation. The fixed-count constants, good-set conditioning, bad-set restoration, and compact-positive-tilt limit order are sound. The theorem can be adopted as a complete-Taylor qualitative transport consequence of the concurrent peer input. Its useful root-multiplicity and particular local-score consequences are compatible with the existing response identities. The macroscopic signed forcing, persistent non-Gaussian defect, fixed pure-power normalization, full spin-field convergence and conformal covariance remain open.
