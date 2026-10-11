# Magnetic information in an actual separator record

Written 2026-10-12. This note gives an original-state information theorem, without a power-law or Gaussian-limit premise. A deterministic network occupying a vanishing fraction of a source box suffices to reconstruct an increasing family of its magnetic perturbations. On a putative vanishing-fourth-defect branch, that physical record must also retain a quantitative amount of magnetic information. Neither statement bounds the record's nonlinear zero-field response by a plus mean of bounded size, and neither proves a non-Gaussian scaling limit.

The predecessor's [Markov gluing norm](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/markov-boundary-gluing.md) concerns approximation of a microscopic plane predictor by fixed smooth observations. Its missing approximation is not supplied here: the separator below has a growing number of microscopic spins and surfaces. The current unit's [actual boundary comparison](boundary-response.md) supplies the related conditional-MGF framework and its obstructions. The additional result here is an explicit full-law reconstruction kernel, two entropy estimates for the observed physical experiment, and a conditional-mean tail window.

## Exact record and conditional budget

Start with a finite zero-field ferromagnetic Ising law \(P\), or with the specified infinite-volume critical free state and a finite source. Let
\[
M=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
V=E_PM^2>0,\qquad X=M/\sqrt V,
\qquad \delta=\frac{3-E_PX^4}{2}.
\tag{1}
\]
Choose pairwise disjoint finite interior domains \(D_1,\ldots,D_k\), with no edge joining distinct interiors. A finite observed set \(S\) contains all their exterior neighboring vertices and every source vertex outside their union. Write \(\mathcal F=\sigma(\sigma_x:x\in S)\). Conditional on \(\mathcal F\), the interior laws are independent Ising measures on their original induced graphs; their boundary fields can have arbitrary signs. The source outside the interiors is observed exactly.

Define
\[
M_i=\sum_{x\in D_i}w_x\sigma_x,\qquad
B=\frac1V\sum_i E_{D_i}^{\rm f}M_i^2,\qquad
Y=E_P[X\mid\mathcal F].
\tag{2}
\]
The free measures in \(B\) are zero-field measures on those induced domains at the original coupling. No random conditional covariance has been replaced by an independent spin law.

The primary input is [Ding–Song–Sun, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3#S1), read here with its arbitrary-field and boundary-condition scope. Its entrywise bound says that each conditional covariance is at most the corresponding zero-field free covariance. Contraction uses \(w_xw_y\ge0\); no Loewner-order assertion for arbitrary signed vectors is inferred.

For every observed boundary value \(\eta\), let
\[
K_\eta(t)=\log E_P[e^{tX}\mid\mathcal F=\eta].
\tag{3}
\]
Independence of the interiors and the DSS bound, applied also after adding \(t w/\sqrt V\), give
\[
0\le K_\eta''(t)\le B
\quad(t\in\mathbb R),\qquad
K_\eta'(0)=Y(\eta).
\tag{4}
\]
Consequently
\[
0\le K_\eta(t)-tY(\eta)\le \tfrac12Bt^2.
\tag{5}
\]
The proof remains valid in the infinite state: the DLR conditional law in the finite interiors is the same finite Gibbs kernel, and the exterior source is \(\mathcal F\)-measurable. The unobserved exterior has no additional source and no direct edge into the interiors after \(S\) is fixed.

## A common reconstruction kernel

For the actual physical magnetic perturbation, put
\[
\frac{dP_t}{dP}=e^{tX-K(t)},\qquad
K(t)=\log E_Pe^{tX}.
\tag{6}
\]
Let \(P_t^{\mathcal F}\) be the observed-spin marginal. Use the single parameter-independent kernel
\[
\mathsf K(\eta,d\sigma)=P(d\sigma\mid\mathcal F=\eta),
\qquad
\widehat P_t=P_t^{\mathcal F}\mathsf K.
\tag{7}
\]
Thus the reconstruction keeps the actual observed spin law and fills in the rest using the original zero-field conditional law. It is exact at \(t=0\).

At each \(\eta\), the conditional relative entropies are
\[
\begin{aligned}
D(P_t(\cdot\mid\eta)\Vert P(\cdot\mid\eta))
&=tK_\eta'(t)-K_\eta(t),\\
D(P(\cdot\mid\eta)\Vert P_t(\cdot\mid\eta))
&=K_\eta(t)-tK_\eta'(0).
\end{aligned}
\tag{8}
\]
Both lie in \([0,Bt^2/2]\), by integrating (4) between zero and \(t\). Since \(P_t\) and \(\widehat P_t\) have the same observed marginal, the entropy chain rule proves
\[
\boxed{\quad
D(P_t\Vert\widehat P_t)\le\tfrac12Bt^2,\qquad
D(\widehat P_t\Vert P_t)\le\tfrac12Bt^2,\qquad
\|P_t-\widehat P_t\|_{\rm TV}\le\tfrac12|t|\sqrt B.
\quad}
\tag{9}
\]
The TV convention is \(\sup_A|P(A)-Q(A)|\). Pinsker's inequality gives its displayed constant. The inequalities concern full configuration laws, not only the source marginal. They hold simultaneously for the whole parameter family using the same kernel \(\mathsf K\). In particular the full experiment is recoverable from its separator with error at most \(T\sqrt B/2\) on \(|t|\le T\).

The same reconstruction conclusion holds for a fixed finite family of signed sources: bound the absolute value of their linear combination by one nonnegative envelope and use its free-domain variance budget. If the parameter vector has \(\ell^1\) norm at most \(T\), (9) holds with that envelope's \(B T^2/2\). This signed-source extension concerns conditional variance and reconstruction only; the Lee–Yang scalar statements below use a nonnegative source.

### Compression to the nonlinear predictor

Even the single original-law predictor \(Y\) is an approximately sufficient statistic for this one-source magnetic experiment. This statement retains its full nonlinear dependence on the microscopic record. Put
\[
\mathsf K_Y(y,d\sigma)=P(d\sigma\mid Y=y),\qquad
\widetilde P_t=P_t^Y\mathsf K_Y.
\tag{9a}
\]
Because \(Y\) is \(\mathcal F\)-measurable, averaging (5) conditional on \(Y\) gives
\[
1\le M_y(t):=E[e^{t(X-Y)}\mid Y=y]\le e^{Bt^2/2}.
\tag{9b}
\]
The lower bound is Jensen, since \(E[X\mid Y]=Y\). Conditional on \(Y=y\), the density of the tilted law relative to the original law is \(e^{t(X-y)}/M_y(t)\). Direct integration of its square, and of the inverse density against the original conditional law, yields
\[
\boxed{\begin{aligned}
\chi^2(P_t\Vert\widetilde P_t)&\le e^{2Bt^2}-1,\\
\chi^2(\widetilde P_t\Vert P_t)&\le e^{Bt^2}-1,\\
D(P_t\Vert\widetilde P_t)&\le2Bt^2,\qquad
D(\widetilde P_t\Vert P_t)\le\tfrac12Bt^2.
\end{aligned}}
\tag{9c}
\]
For the first two bounds the conditional expressions are respectively \(M_y(2t)/M_y(t)^2-1\) and \(M_y(t)M_y(-t)-1\). The two reconstructed laws share the \(P_t^Y\) marginal, so these uniform conditional bounds integrate directly. The forward entropy bound follows from \(D\le\log(1+\chi^2)\); the reverse bound is directly \(\log M_y(t)\le Bt^2/2\). In particular
\[
\|P_t-\widetilde P_t\|_{\rm TV}
\le\tfrac12\sqrt{e^{2Bt^2}-1}.
\tag{9d}
\]
Thus \(BT^2\to0\) permits uniform reconstruction on \(|t|\le T\) from one nonlinear scalar statistic, using one parameter-independent zero-field kernel. This says nothing about approximating \(Y\) by a fixed smooth trace test or by a bounded-degree polynomial of continuum observations.

## How much information the record must retain

The bounded positive source has the weighted Lee–Yang product. At variance one it implies, for every real \(t\),
\[
\tfrac12t^2-\tfrac1{12}\delta t^4\le K(t)\le\tfrac12t^2,
\qquad
1-\delta t^2\le K''(t)\le1.
\tag{10}
\]
For the derivative bound, write \(K(t)=g t^2/2+\sum_j\log(1+r_jt^2)\), with \(g+2\sum r_j=1\) and \(\sum r_j^2=\delta/6\). The elementary inequality
\[
\frac{1-u}{(1+u)^2}\ge1-3u\qquad(u\ge0)
\tag{11}
\]
gives the lower second derivative. Finite partial sums followed by locally uniform convergence justify differentiation. The corresponding product and fixed-source passage are already recorded in [the block note](current-route.md#lee–yang-conversion). A possibly negative lower bound in (10) is harmless.

Integrating (10) gives
\[
\tfrac12t^2-\tfrac14\delta t^4
\le D(P_t\Vert P)\le\tfrac12t^2,\qquad
\tfrac12t^2-\tfrac1{12}\delta t^4
\le D(P\Vert P_t)\le\tfrac12t^2.
\tag{12}
\]
For negative \(t\), spin-flip symmetry gives the same bounds. Applying the entropy chain rule to \(P_t,P\) and to \(P,P_t\), and using the conditional bound (8), proves
\[
\boxed{\begin{aligned}
\tfrac12(1-B)t^2-\tfrac14\delta t^4
&\le D(P_t^{\mathcal F}\Vert P^{\mathcal F})\le\tfrac12t^2,\\
\tfrac12(1-B)t^2-\tfrac1{12}\delta t^4
&\le D(P^{\mathcal F}\Vert P_t^{\mathcal F})\le\tfrac12t^2.
\end{aligned}}
\tag{13}
\]
The lower bounds may be replaced by their positive parts. If \(B_N\to0\) and \(\delta_Nt_N^2\to0\), both observed entropies equal \((1+o(1))t_N^2/2\) for \(t_N\ne0\). This conclusion needs no convergence theorem for conditional expectations or for entropy under a weak field limit.

The physical marginal likelihood is, exactly,
\[
\frac{dP_t^{\mathcal F}}{dP^{\mathcal F}}(\eta)
=e^{K_\eta(t)-K(t)}.
\tag{14}
\]
Let \(b=1-B>0\), \(t>0\), and suppose \(\delta t^2\le3b/2\). The event
\[
E_t=\{Y>bt/4\}
\tag{15}
\]
then distinguishes the two actual separator laws:
\[
P^{\mathcal F}(E_t)\le e^{-b^2t^2/32},\qquad
P_t^{\mathcal F}(E_t^c)\le e^{-bt^2/8}.
\tag{16}
\]
Indeed conditional Jensen and the upper MGF in (10) give \(Ee^{sY}\le e^{s^2/2}\), proving the first inequality by Chernoff. On \(E_t^c\), (5), (10), and (14) give a likelihood at most
\[
\exp\{t(bt/4)+Bt^2/2-t^2/2+\delta t^4/12\}
\le e^{-bt^2/8}.
\tag{17}
\]
Thus when \(b\) is bounded below and \(t\to\infty\) in the stated window, even this finite microscopic boundary record distinguishes the magnetic tilt with error tending to zero. This is stronger than an entropy-divergence statement alone.

There is also an original-law lower-tail requirement for the actual predictor, rather than its largest plus-boundary value. Integrating (5) and using (10) gives
\[
\log Ee^{tY}\ge\tfrac12bt^2-\tfrac1{12}\delta t^4.
\tag{18}
\]
For
\[
t^2\ge8\log2/b,\qquad \delta t^2\le3b,
\tag{19}
\]
Paley–Zygmund applied to \(e^{tY}\) implies
\[
\boxed{\quad P(Y\ge bt/8)\ge\tfrac14e^{-2t^2}.\quad}
\tag{20}
\]
To check the constants, (18) gives \(Ee^{tY}\ge e^{bt^2/4}\), so half its mean has log at least \(bt^2/8\). Jensen and (10) give \(Ee^{2tY}\le e^{2t^2}\). The Paley–Zygmund ratio is at least \(e^{(b/2-2)t^2}/4\), which implies (20). Spin-flip symmetry gives the corresponding negative tail. These events can be exponentially rare; (20) is not a positive probability of a predictor of order \(\delta^{-1/2}\).

## A vanishing-density record at every critical scale

Return to the actual critical free state on \(\mathbb Z^3\). Suppose
\[
\operatorname{supp}w_N\subset\Lambda_N,\qquad
0\le w_{N,x}\le a_0,\qquad W_N\ge\kappa N^3.
\tag{21}
\]
The previously established source comparison is \(V_N\asymp N^3\chi_N\), where \(\chi_N\) is the infinite-state spatial susceptibility. Its proof and the sliding infrared input are in [the block scale section](current-route.md#critical-block-scale).

Tile a box containing \(\Lambda_N\) by cubes of side comparable to \(r\), with one-spin-thick separating walls, and observe the walls and outer neighbors. Every interior component has diameter at most \(Cr\), and source outside the interiors is observed. The wall set \(S_{N,r}\) can be chosen with
\[
|S_{N,r}|\le C(N^3/r+N^2),\qquad
B_{N,r}\le C\chi_{Cr}/\chi_N.
\tag{22}
\]
The second estimate follows by bounding every free correlation row in an interior cube by the original infinite-state \(\chi_{Cr}\), then using the bounded source weights and \(V_N\asymp N^3\chi_N\). No spins on the walls are removed from the magnetic source; they enter the observed part of \(X_N\).

Let \(T_N\ge1\) be any deterministic family such that
\[
T_N^2=o(\chi_N).
\tag{23}
\]
Since \(\chi_N\to\infty\), one can choose \(r_N\to\infty\), \(r_N\le\sqrt N\), sufficiently slowly that
\[
\chi_{Cr_N}\le\sqrt{\chi_N/T_N^2}.
\tag{24}
\]
Every fixed \(r\) eventually satisfies this inequality, so the maximum allowed integer radius is a valid choice. Equations (22)–(24) give
\[
\frac{|S_{N,r_N}|}{N^3}\longrightarrow0,\qquad
B_{N,r_N}T_N^2\longrightarrow0.
\tag{25}
\]
Combining with (9) proves the unconditional original-model statement
\[
\boxed{\quad
\sup_{|t|\le T_N}
\|P_{N,t}-P_{N,t}^{S_{N,r_N}}\mathsf K_N\|_{\rm TV}
\longrightarrow0,
\qquad
\mathsf K_N=P(\cdot\mid\sigma_{S_{N,r_N}}).
\quad}
\tag{26}
\]
Both full-law reconstruction entropies tend to zero uniformly as well. This is a theorem about deterministic spatial observation and the exact Gibbs conditional kernel. It does not require a critical exponent, a two-sided power envelope, a numerical rate of continuity, or a Gaussian premise.

Equations (9a)–(9d) give the same vanishing reconstruction error after compressing the whole observed configuration to \(Y_N=E[X_N\mid\sigma_{S_{N,r_N}}]\). Its definition is fixed by the original measure and source before the magnetic parameter varies. Its complexity and mesh dependence remain unrestricted.

If \(\delta_N\to0\), choose additionally \(T_N\to\infty\) with \(\delta_NT_N^2\to0\). Such a choice is possible simultaneously with (23). The reconstructed family then contains increasingly distinguishable positive magnetic sources by (16), and both observed entropies have the leading value in (13). Thus a vanishing fraction of microscopic spins can retain almost all of this entire increasing source experiment. It cannot be treated as a negligible continuum record merely because its volume fraction vanishes.

## What this pays and what it does not

The original boundary exponential response in (18) remains essential. On a Gaussian candidate it must have unbounded support and the quantitative lower-tail window (20), even though \(E Y^2\le1\). An estimate using only \(E|Y|\) cannot rule this out, consistently with the exact sparse-packet example in the companion boundary note.

The observation set in (26) consists of more and more microscopic surfaces. It is not a fixed finite family of smooth plane traces, and the reconstruction kernel is the original microscopic Gibbs kernel, not a demonstrated local continuum kernel. Hence (26) does not establish a domain Markov property for the limiting field or exclude a generalized Gaussian covariance.

No positive limiting fourth defect, fixed pure-power normalization, full field-law uniqueness, or conformal Ward cancellation is proved here. The remaining useful target is a restriction on the physical nonlinear predictor or its finite-field MGF that conflicts with (18) on the proposed Gaussian branch. The DSS variance upper bound by itself gives (18) rather than that missing restriction.
