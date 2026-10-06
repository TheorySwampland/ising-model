# Direct component deletion and a Binder-relative vacuum response

Research date: 2026-10-06. This note belongs to the independent Ising 3.3.2 unit. It proves an unconditional native bound for the complete Taylor vacuum response by a squared convolution sum. A separately established Gaussian regular-variation estimate makes that bound integrable relative to the actual fourth-order non-Gaussian defect. All finite source normalizers, repeated labels, and the order of limits are retained.

The deterministic-window result in the earlier batch-12 TA and BD manuscripts remains valid. The estimate here additionally averages the deleted-component boundary sum before imposing a spatial cutoff. This removes the window loss for this particular response. It does not prove regular variation, a fixed pure-power amplitude, a persistent non-Gaussian anchor, or the original macroscopic signed radial equation.

## 1. Native notation and statement

Throughout the infinite-volume conclusions, \(G(x-y)=E(\sigma_x\sigma_y)\) is the prescribed zero-field, free-box, critical nearest-neighbor Ising correlation on the complete lattice \(\mathbb Z^3\). Set \(J=\beta_c\), \(t=\tanh J>0\), and \(g=G(e_i)\ge t\). Translation and cubic symmetry make \(g\) independent of the chosen nearest-neighbor direction. For every real \(N\ge1\), define

\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
V_N=E(w_N\cdot\sigma)^2,\quad
f_N=w_N/\sqrt{V_N},\quad Y_N=f_N\cdot\sigma,
\]
\[
\ell_N=G*f_N,\quad
\mu_N(x)=f_N(x)\ell_N(x),\quad
q_N(x)=|x|^2/N^2,\quad
k_N=\sum_x\mu_N(x)q_N(x).
\tag{GD1}
\]

The retained Gaussian facts are \(\mu_N(1)=1\) and \(0\le k_N\le3\). In particular \(\sum_x(1+q_N(x))\mu_N(x)\le4\). Put

\[
T_N=\sum_yG(y)^2\ell_N(y)^2,\qquad
B_N=3-EY_N^4>0.
\tag{GD2}
\]

The complete root-\(v\) odd Taylor law \(\mathcal Q_v^z\), \(z>0\), is exactly TA14. Its ordered list \(P=(p_1,\ldots,p_m)\) has weight

\[
\frac{z^m\prod_j f_N(p_j)\,
g_{\{v\}\triangle\operatorname{par}P}}
{m!H_v(z)},\qquad
H_v(z)=E[\sigma_v\sinh(zY_N)],\quad m\text{ odd}.
\tag{GD3}
\]

Conditional on the list, the two currents have sources \(0\) and
\(\{v\}\triangle\operatorname{par}P\). Repeated source occurrences remain distinct marks. Augmentation replaces only the independent vacuum current by a current with sources \(\{u,v\}\), where \(u\sim v\), and leaves the whole list/sourced-current pair law unchanged. Let \(\bar\alpha_{u\leftarrow v}\) be the increase in the expected root component's label count.

The unconditional estimate proved below is

\[
\boxed{
0\le\bar\alpha_{u\leftarrow v}(N,z)
\le C_Jz^2(G^2*\ell_N^2)(v)
\le C_Jz^2T_N,\qquad
C_J=g^{-2}(1+6t^{-2}).
}
\tag{GD4}
\]

The last convolution is in the observation-root position; the Gaussian source remains centered at zero. The estimate holds for every root \(v\), every neighboring direction, and every \(z>0\). It uses no variance regular-variation hypothesis.

For the even surplus measure, let
\[
\mathscr S_x=\sum_{\text{label occurrences at }x}(c_C-2),
\qquad \pi_x=zf_N(x)m_x(z),
\]
where \(c_C\) is the number of labels in that even component and
\(m_x(z)=E_{zf_N}\sigma_x\). For \(e_x=\{x,x+e_i\}\), define
\[
\zeta_N^i(x;z)=\operatorname{Cov}_{\mathcal E_N^z}
(\Psi^0_{e_x},\mathscr S_x),\qquad
\mathfrak c_N^i(x;z)=\operatorname{Cov}_{\mathcal E_N^z}
(n_0(e_x),\mathscr S_x),
\]
\[
\Psi_e^0=t^{\,1-2(n_0(e)\bmod2)},\qquad
\|\lambda\|_{1+q_N}=\sum_x(1+q_N(x))|\lambda(x)|.
\tag{GD5}
\]

Both measures are nonnegative, and
\[
\boxed{
\|\zeta_N^i(\cdot;z)\|_{1+q_N}
+\|\mathfrak c_N^i(\cdot;z)\|_{1+q_N}
\le C_J' z^4 T_N.
}
\tag{GD6}
\]

The edge in GD5 varies with \(x\). This is not a covariance between total surplus and one fixed edge.

## 2. A deterministic deleted-component estimate

First work on a finite induced cubic subgraph \(\mathcal G\), with every retained edge having coupling \(J>0\), and containing the edge \(e=\{u,v\}\). Its free correlation is \(G_{\mathcal G}(a,b)\), and put \(g_{\mathcal G}=G_{\mathcal G}(u,v)\ge t\). Other connected components, if any, are harmless. Let \(S\subset\mathcal G\) avoid \(u,v\), and let \(\mathcal B=\mathcal G\setminus S\) be the induced complement. Its graph still contains the positive edge \(uv\).

The mixed-domain switching proof BD3–BD7 applies even if the rest of \(\mathcal B\) is disconnected. It gives

\[
0\le 1-\frac{G_{\mathcal B}(u,v)}{g_{\mathcal G}}
\le \frac1{g_{\mathcal G}}
\sum_{x\in\partial_{\mathcal G}\mathcal B}
G_{\mathcal G}(v,x)G_{\mathcal B}(u,x),
\tag{GD7}
\]

where the boundary consists of vertices of \(\mathcal B\) adjacent to \(S\). In that proof a current with sources \(uv\) on \(\mathcal G\) is paired with a vacuum on \(\mathcal B\); switching is confined to the common domain, and a failed common-domain connection has a first exit. Neither outside source partitions nor their normalizers are discarded.

GKS domain monotonicity and the two finite spin-product GKS inequalities give

\[
G_{\mathcal B}(u,x)\le G_{\mathcal G}(u,x)
\le g_{\mathcal G}^{-1}G_{\mathcal G}(v,x),
\]
\[
G_{\mathcal G}(v,x)\le t^{-1}G_{\mathcal G}(v,y)
\quad\text{whenever }x\sim y.
\tag{GD8}
\]

For the second comparison on the first line, use
\(G_{\mathcal G}(v,x)\ge
G_{\mathcal G}(u,v)G_{\mathcal G}(u,x)\);
for the second line, use
\(G_{\mathcal G}(v,y)\ge
G_{\mathcal G}(v,x)G_{\mathcal G}(x,y)\) and
\(G_{\mathcal G}(x,y)\ge t\). Coinciding vertices are permitted in these GKS products.

Each boundary vertex has a neighbor in \(S\). Replace its summand by the sum over all such neighbors, and then reverse the boundary-edge sum. A vertex in \(S\) has at most six neighbors. Consequently

\[
\boxed{
1-\frac{G_{\mathcal G\setminus S}(u,v)}{g_{\mathcal G}}
\le \frac6{g_{\mathcal G}^2t^2}
\sum_{y\in S}G_{\mathcal G}(v,y)^2.
}
\tag{GD9}
\]

No shape, radius, or source-free-inside condition has been imposed on \(S\). The estimate remains true when its right side exceeds one.

## 3. Average first over the complete source law

For a fixed even sourced boundary \(A\), take
\(Q=\mu_0^{\mathcal G}\otimes\mu_A^{\mathcal G}\).
Let \(C_y\) be a total-current component and
\[
L_v=\sum_j\mathbf1_{\{p_j\in C_v\}},\qquad
M_y=\sum_j\mathbf1_{\{p_j\in C_y,\ v\notin C_y\}}.
\tag{GD10}
\]

The exact TA3–TA5 component factorization, with the full inside and outside source partitions, says
\[
\alpha=E_QM_u+\sum_j\Gamma_j,\qquad
\Gamma_j=\sum_{\substack{S\ni p_j\\S\cap\{u,v\}=\varnothing}}
Q(C_{p_j}=S)
\left(1-\frac{G_{\mathcal G\setminus S}(u,v)}
{g_{\mathcal G}}\right).
\tag{GD11}
\]

On each positive component record, apply GD9. Since every summand is nonnegative, summing over records, occurrences, and vertices in either order is valid. For each \(y\),
\[
\sum_j\sum_{\substack{S\ni p_j,y\\S\cap\{u,v\}=\varnothing}}
Q(C_{p_j}=S)
\le E_Q M_y.
\]
The inequality only removes the restriction that the nonroot component avoid \(u\). Thus
\[
\alpha\le E_QM_u+
\frac6{g_{\mathcal G}^2t^2}
\sum_yG_{\mathcal G}(v,y)^2E_QM_y.
\tag{GD12}
\]

This step counts every label occurrence, including repeated sites. It does not divide by a component probability or replace the root by an exterior hit observable.

Now choose the actual complete odd Taylor list law, with any finite nonnegative source \(f\), and average GD12 with precisely its root-\(v\) weights. The retained twice-switched bound PT13–PT15 gives, for every observation point \(y\),
\[
E_{\mathcal Q_v^z}M_y\le z^2\ell_y^2,\qquad
\ell_y=\sum_pG_{\mathcal G}(y,p)f(p).
\tag{GD13}
\]

For clarity, the finite fixed-list bound before averaging is
\[
g_{\{v\}\triangle\operatorname{par}P}
Q(y\leftrightarrow p_j,\ y\not\leftrightarrow v)
\le
\sum_{\ell\ne j}
G_{\mathcal G}(y,p_j)G_{\mathcal G}(y,p_\ell)
g_{\{v\}\triangle\operatorname{par}(P\setminus\{j,\ell\})}.
\]
The two indices are distinct even if their sites coincide. Their sum supplies
\(m(m-1)/m!=1/(m-2)!\). After the two selected source factors are summed, the remaining odd list is exactly \(H_v(z)\); it cancels the denominator in GD3. This proves GD13 with \(z^2\ell_y^2\), with no rare-source denominator and no extra Taylor exponential factor. At \(y=v\), the left side is zero and the bound is immediate. At an internal repeated label, the zero-length path is included. Variance normalization is immaterial to this particular factorial cancellation; it is only a convenient choice of \(f\).

The term \(y=u\) in the convolution contains
\(G_{\mathcal G}(v,u)^2\ell_u^2=g_{\mathcal G}^2\ell_u^2\).
Hence GD12–GD13 imply the finite inequality

\[
\boxed{
\bar\alpha_{u\leftarrow v}
\le g_{\mathcal G}^{-2}(1+6t^{-2})z^2
\sum_yG_{\mathcal G}(v,y)^2\ell_y^2.
}
\tag{GD14}
\]

All complete list weights are the old root-\(v\) weights. The vacuum current remains independent of their list/sourced-current pair. No connection covariance has been averaged with separately changed list normalizers.

## 4. Infinite-volume passage and the convolution maximum

At a fixed real \(N\), first restrict \(f_N\) to finite spatial support and work in a finite free outer cube. Use the actual finite source in GD14, then remove the outer cube for each fixed finite list. The required fixed-source current passage and finite-component localization are exactly those already justified in TA and its independent review. For the left side, the odd list factorial bounds control \(L_v\le m\), while the augmented expectation can also be passed by the bounded-score identity
\[
\operatorname{Cov}(\Psi_e^0,K_v)
=g\bar\alpha_{u\leftarrow v}-tEM_u.
\tag{GD15}
\]

The complete source cutoff is removed only after this fixed-list passage, using the TA marked pairing bounds and the Gaussian \(\ell^1\) tails. Alternatively one can first normalize each finite source by its finite variance; these variances converge to \(V_N\), giving the same limit. Finite correlations increase to \(G\), so for the direct unrenormalized choice \(f_N\) their \(\ell_y\)'s are bounded by the infinite \(G*f_N\). The boundary constants satisfy \(g_{\mathcal G}^{-2}\to g^{-2}\). The right side of GD14 is therefore dominated by the displayed infinite nonnegative convolution.

That convolution is finite at each fixed \(N\). The retained native infrared bound is
\(G(x)\le C/(1+|x|)\). The elementary Gaussian convolution estimate, or a split into source points within and outside half of \(|y|\), gives
\(\ell_N(y)\le C_N/(1+|y|)\).
Thus the far summands in GD2 are at most \(C_N(1+|y|)^{-4}\), which is summable in dimension three. This justifies the domination above and proves the first inequality in GD4. Constants in this finiteness observation may depend on the fixed \(N\); no unconditional decay of \(T_N\) is asserted here.

For the root-uniform bound, use positive definiteness on \(\mathbb Z^3\). The correlation \(G\) has a finite positive spectral measure. The lattice Gaussian \(f_N\) has a strictly positive Fourier transform by its full Poisson formula. Consequently
\(\ell_N=G*f_N\) is positive definite: its spectral measure is that of \(G\), multiplied by the nonnegative Fourier transform of \(f_N\). Schur multiplication shows that \(G^2\) and \(\ell_N^2\) are positive definite. All these functions are pointwise nonnegative.

Do not directly multiply Fourier distributions for a possibly nonsummable \(G^2\). For \(R>0\), instead put
\[
A_R(x)=G(x)^2e^{-|x|^2/R^2},\qquad
C_R(x)=\ell_N(x)^2e^{-|x|^2/R^2}.
\tag{GD16}
\]
Both are summable positive-definite functions, so their Fourier transforms are nonnegative continuous functions. Their convolution has nonnegative Fourier transform and therefore
\[
0\le(A_R*C_R)(v)\le(A_R*C_R)(0).
\]
Let \(R\to\infty\). Each term of both nonnegative sums increases. Monotone convergence, and the already proved finiteness at zero, give
\[
\boxed{
(G^2*\ell_N^2)(v)\le
(G^2*\ell_N^2)(0)=T_N.
}
\tag{GD17}
\]
Evenness of \(G\) identifies the value at zero. This completes GD4 without a forbidden exchange of nonsummable Fourier factors.

## 5. Parity, count, and the even Palm response

For the complete odd law, the exact identities already proved in TA9 and VC4 are
\[
0\le\operatorname{Cov}_{\mathcal Q_v^z}(\Psi_e^0,K_v)
=g\bar\alpha_{u\leftarrow v}-tEM_u
\le g\bar\alpha_{u\leftarrow v},
\]
\[
0\le\operatorname{Cov}_{\mathcal Q_v^z}(n_0(e),K_v)
=Jg\bar\alpha_{u\leftarrow v}.
\tag{GD18}
\]
Their mixture form is valid because the conditional vacuum means are always \(g\) and \(Jg\), independent of the source list. The nonnegativity of the first line uses the full component identity TA9, not the upper bound alone.

In the even ensemble, remove one chosen occurrence at \(x\). Its source parity is restored by making \(x\) the root, so the remaining current boundary is unchanged. Its root label count is \(K_x=c_C-1\), whereas the surplus contribution was \(c_C-2=K_x-1\). The constant disappears after subtracting the vacuum mean. The exact Palm factor is
\(\pi_x=zf_N(x)m_x(z)\). Therefore
\[
\zeta_N^i(x;z)=
\pi_x\operatorname{Cov}_{\mathcal Q_x^z}
(\Psi^0_{e_x},K_x),\qquad
\mathfrak c_N^i(x;z)=
Jg\pi_x\bar\alpha_{x+e_i\leftarrow x}.
\tag{GD19}
\]
This is the full source average, rather than a Palm replacement of \(\pi_x\) by \(\mu_N(x)\).

The positive-field bound \(m_x(z)\le z\ell_N(x)\) gives
\(\pi_x\le z^2\mu_N(x)\). Apply GD4 and GD18–GD19:
\[
0\le\zeta_N^i(x;z)\le gC_J z^4\mu_N(x)T_N,\qquad
0\le\mathfrak c_N^i(x;z)\le JgC_J z^4\mu_N(x)T_N.
\tag{GD20}
\]
Summing with \(1+q_N\) proves GD6. The passage for the count observable uses the uniform vacuum exponential count moments VC9 and the odd/even list moment bounds already proved there. It is not justified merely by boundedness of the parity score. Weighted spatial tails use the same Gaussian marked pairing budget as VC8.

For completeness, the previously proved difference identity remains
\[
\mathfrak c_N^i-J\zeta_N^i
=Jt\pi_xE_{\mathcal Q_x^z}M_{x+e_i}\ge0,
\qquad
\|\mathfrak c_N^i-J\zeta_N^i\|_{1+q_N}\le Cz^4/N.
\tag{GD21}
\]
The relative integrability of this difference was already unconditional by VC11–VC13. GD20 now estimates the common part as well, through \(T_N\); its relative integrability will require the explicit additional hypothesis below.

## 6. Relative integrability under Gaussian regular variation

Assume, for every fixed \(\lambda>0\),
\[
\frac{V_{\lambda N}}{V_N}\longrightarrow\lambda^{3+\alpha},
\qquad \frac32\le\alpha<2.
\tag{GD22}
\]
If an exponent \(\alpha>1\) exists, the separately proved GM theorem forces
\(\alpha\ge3/2\). Existence is not assumed outside this section.
Set
\[
p=3-\alpha\in(1,3/2],\qquad
H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},\qquad L(N)=H_N/N^\alpha.
\]
The SC proof and independent GP native-path deduction establish
\[
B_N\ge cN^{1-p}L(N),
\tag{GD23}
\]
and, for \(1<p<3/2\),
\[
\frac{T_N}{B_N}\le C N^{2-2p}L(N)^2.
\tag{GD24}
\]
At \(p=3/2\), they establish
\[
\frac{T_N}{B_N}\le
CN^{-1}\left[1+\sum_{1\le j\le\lceil2N\rceil}
\frac{L(j)^2}{j}+L(N)^2\right].
\tag{GD25}
\]
The endpoint sum cannot in general be replaced by \(L(N)^2\log N\).

The SC proof obtains \(G(x)\asymp(1+|x|)^{-p}L(1+|x|)\) from the Gaussian radial mass limit and MMS, then controls the full Gaussian convolution with its actual variance. It proves two-sided comparison, not a pointwise or angular amplitude limit. The GP1 theorem is GD23 in the present notation: the native path energy \(\sum_jq(j)\) is finite when \(\alpha<2\), and a fixed radial annulus carries at least \(cH_N\) mass. The original native source-distance formula then gives \(B_N\ge cH_N/N^2\), with both experiments using \(V_N\). This route does not require the new lower pointwise comparison.

Every slowly varying factor above is subpower. GD24–GD25 therefore give
\[
\int_{N_0}^{\infty}\frac{T_N}{B_N}\frac{dN}{N}<\infty.
\tag{GD26}
\]
Here and below \(N_0\) is a sufficiently large fixed real width. The integrals are over all real widths.

The exact scalar surplus mass \(\mathscr D_N(z)\) satisfies the retained same-scale comparison
\[
\frac{z^4 B_N}{6(1+z^2/2)}
\le\mathscr D_N(z)\le\frac{z^4B_N}{6}.
\tag{GD27}
\]
It holds for the complete Gaussian source and follows from the Lee–Yang masses
\(B_N=3\sum_jp_j^2\),
\(\mathscr D_N(z)=(z^4/2)\sum_jp_j^2/(1+p_jz^2/2)\),
and \(p_j\le1\). It is not just a small-\(z\) asymptotic.

Combining GD6 and GD26–GD27 proves, for every fixed \(Z<\infty\),
\[
\boxed{
\int_{N_0}^{\infty}\sup_{0<z\le Z}
\frac{\|\zeta_N^i(\cdot;z)\|_{1+q_N}
+\|\mathfrak c_N^i(\cdot;z)\|_{1+q_N}}
{\mathscr D_N(z)}\,\frac{dN}{N}<\infty.
}
\tag{GD28}
\]
The same statement holds with denominator \(z^4B_N\). This conditional conclusion concerns each positive response individually, strengthening the previously unconditional relative statement for their difference.

The actual individual rooted total-connection covariance is also covered locally. TA33–TA34 give, for \(|u|,|v|\le AN\), \(u\sim v\),
\[
\frac{\bar\delta_u(N,z)}{\bar q_u(N,z)}
=\Omega_v(N,z)-\Omega_u(N,z)+\bar\alpha_{u\leftarrow v}(N,z),
\qquad
|\Omega_v-\Omega_u|\le C_{A,Z}z^2/N.
\]
Thus
\[
\boxed{
\sup_{\substack{|u|,|v|\le AN,\ u\sim v\\0<z\le Z}}
\frac{|\bar\delta_u(N,z)|}{\bar q_u(N,z)z^2B_N}
\le C_{A,Z}\left[\frac1{NB_N}+\frac{T_N}{B_N}\right]
\in L^1(dN/N).
}
\tag{GD29}
\]
The first term is already integrable unconditionally by
\(N^{3/4}\log(2+N)B_N\to\infty\); the second uses GD22. No sign for the individual \(\bar\delta_u\) is inferred.

## 7. Exact remaining scale obstruction

For a two-sided pure-power covariance envelope in the actual state,
\(G(x)\asymp(1+|x|)^{-p}\), \(1<p\le3/2\), the SC calculation and the retained native path bound give
\[
\frac{T_N}{B_N}\le
\begin{cases}
CN^{-2(p-1)},&1<p<3/2,\\
CN^{-1}\log(2+N),&p=3/2.
\end{cases}
\tag{GD30}
\]
The original fixed Gaussian amplitude, if established together with its exponent, is sufficient for the corresponding SC upper rates. In the original notation \(p=2\Delta_\sigma\), and the allowed conditional range is \(1/2<\Delta_\sigma\le3/4\).

Even the common-response bound in GD30 does not survive a direct absolute sum over order \(N\) successive roots: its resulting majorant is \(N^{3-2p}\), or \(\log N\) at \(p=3/2\). These bounds do not tend to zero. This calculation identifies a limitation of that transport estimate; it is not a lower bound proving that actual macroscopic cancellation fails.

More fundamentally, the actual scale equation still reads
\[
\partial_{\log N}\log M_N(z)
=-\nu_{N,z}(q_N-k_N),\qquad
\nu_{N,z}(x)=z^2\mu_N(x)(1-\rho_{N,z}(x)).
\tag{GD31}
\]
Neither \(\zeta_N^i\) nor \(\mathfrak c_N^i\) is identified with this signed radial quantity. GD28 does not supply a scale derivative for the original field law. A relation retaining its centering and macroscopic cancellations is still needed before local response integrability can be used for full-sequence convergence.

Likewise, regular variation leaves
\[
\frac12\log\frac{V_N/N^{3+\alpha}}{V_{N_0}/N_0^{3+\alpha}}
=\int_{N_0}^{N}\left(k_r-\frac{3+\alpha}{2}\right)\frac{dr}{r}
\tag{GD32}
\]
without a proven finite limit. Its convergence to a finite real number is the fixed finite nonzero amplitude requirement. GD4–GD30 prove neither this convergence nor a positive limiting Binder anchor. The original non-Gaussian conformal scaling-limit problem remains open.

## 8. Proof and review provenance

The finite deletion kernel GD7 is BD3–BD7 of free-boundary-source-response.md, with its complete independent review. GD11 and GD15 are TA3–TA9 of full-taylor-vacuum-response.md. The exact marked normalizer in GD13 is independently spelled out in positive-tilt-source-multiplicity.md, PT13–PT15. The whole-list and count passages, Palm identities, and the already unconditional relative remainder are retained in vacuum-count-response.md and its review. The square-convolution estimates SC1–SC17 and the independent native-path deduction GP1–GP19 are separate full proofs, not premises inferred from examples.

The root read the complete SC and GP manuscripts and reconstructed the finite deletion, full-source sum, cutoff positive-definiteness argument, and Palm combination above. The source branch independently checked the deleted-domain bound, all-label PT cancellation, and the positive-definite maximum. The amplitude branch was asked for a final independent audit of the complete GD manuscript, particularly GD19 and GD27–GD32. The archived reviews record their actual final conclusions rather than treating this request as a completed review.

No checker, simulation, or new primary probabilistic limit theorem is used in this deduction. All files in other research units remain read-only and equal-status sources.
