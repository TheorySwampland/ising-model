# A quantitative current IIC limit for the complete Gaussian Taylor source

Research date: 2026-10-06. Independent unit 3.3.2, batch 14. The model is the prescribed critical zero-field nearest-neighbor Ising free state on \(\mathbb Z^3\). This is a new author proof. Earlier source and density manuscripts remain unchanged.

The complete odd Taylor source is represented by a pair current on a graph with one additional vertex. A restricted color exchange compares it to an annular mixture. A second exchange removes the extra couplings from the mixture while preserving the observed ordinary current. Both exchanges keep their exact source partitions and every integer strand. Sliding infrared control at the selected regular annuli makes the perturbation of the two-hit calculation of order \(M/N\).

**Theorem 1.** For every fixed \(A,Z<\infty\) and \(0<\delta<1/3\), there are \(C,N_0<\infty\) such that, for real \(N\ge N_0\),
\[
\sup_{\substack{\|x\|_\infty\le AN,\ 0<z\le Z\\
1\le n\le\lfloor N^\delta\rfloor}}
\operatorname{TV}\!\left(
\mathsf Q_{N,x}^{z}|_{E(x+\Lambda_n)},\
\mu_{x\infty}|_{E(x+\Lambda_n)}
\right)
\le C(\log N)^{-1/2}.
\tag{GA1}
\]
The law \(\mathsf Q_{N,x}^{z}\) is the actual complete odd Taylor first-current law defined below, and \(\mu_{x\infty}\) is the existing critical current IIC. Every restriction retains complete integer counts. The parameter \(z\) may stay fixed or depend on \(N\). An independent ordinary vacuum current can be attached on both sides.

The exponent range uses the separate critical regular-annulus theorem, RA1, with \(\gamma>3/2\). Its complete author proof and independent source-branch review have been read and checked; both are recorded in the source ledger. Using only the previously published \(\gamma>2\) regular-scale input would already give (GA1) for every \(\delta<1/4\). No endpoint assertion is made.

## 1. The full source and the native inputs

Write \(G(a-b)=\langle\sigma_a\sigma_b\rangle\), and put
\[
\begin{gathered}
w_N(y)=e^{-|y|^2/(2N^2)},\quad
V_N=\left\langle\left(\sum_yw_N(y)\sigma_y\right)^2\right\rangle,\quad
f_N=V_N^{-1/2}w_N,\quad Y_N=\sum_yf_N(y)\sigma_y,\\
\ell_N(y)=(Gf_N)(y),\quad
M_N(z)=\langle\cosh(zY_N)\rangle,\quad
H_{N,y}(z)=\langle\sigma_y\sinh(zY_N)\rangle .
\end{gathered}
\tag{GA2}
\]
Thus \(\langle Y_N^2\rangle=1\). An ordered occurrence list is \(\mathbf p=(p_1,\ldots,p_m)\); its parity set is \(P(\mathbf p)\). The actual joint source-list and first-current law is
\[
\frac{z^m\prod_{i=1}^m f_N(p_i)\,
g_{\{x\}\triangle P(\mathbf p)}}{m!\,H_{N,x}(z)}
\,\mu_{\{x\}\triangle P(\mathbf p)}(dn_{\mathrm s}),
\qquad m\ge1\text{ odd}.
\tag{GA3}
\]
Its marginal in \(n_{\mathrm s}\) is \(\mathsf Q_{N,x}^{z}\). Repeated occurrences remain in the list and in the factorial. The fixed source law \(\mu_A\) has raw weight \(\prod_e J_e^{n_e}/n_e!\), source set \(\partial n=A\), and exact normalizer \(Z_A\).

The retained native estimates are
\[
\begin{gathered}
V_N\asymp N^3\chi_N,\quad
\sup_y\ell_N(y)\le C V_N^{-1/2}\chi_N,\quad
\ell_N(y)\ge c_A V_N^{-1/2}\chi_N
\quad(\|y\|_\infty\le AN),\\
cN\le\chi_N\le CN^2,\qquad
\frac{\chi_T}{T^2}\le C_{\rm sl}\frac{\chi_R}{R^2}
\quad(T\ge R\ge1),\qquad
\varrho_N:=\chi_N/N^3\le C/N .
\end{gathered}
\tag{GA4}
\]
Here \(\chi_N=\sum_{\|y\|_\infty\le\lfloor N\rfloor}G(y)\); floors alter fixed constants only. Sliding infrared has one all-ratio constant. The Gaussian bounds are the complete PT26–PT29a proof in positive-tilt-source-multiplicity. The stronger retained \(\chi_R\ge cR^{4/3}\) is used by the separate critical abundance lemma, not by the probabilistic estimates below.

The source profile also satisfies
\[
\left|\log\frac{H_{N,y}(z)}{H_{N,v}(z)}\right|
\le C_{A,Z}\frac{\|y-v\|_1}{N}
\tag{GA5}
\]
when both roots are in a fixed macroscopic region, \(\|y-v\|_1\le N\), and \(0<z\le Z\). Its precise deduction is useful: let \(m_y=H_{N,y}/M_N\) and \(\rho_y=m_y/(z\ell_N(y))\). PR4 and PR14 give \(e^{-Z^2/2}\le\rho_y\le1\) and \(|\rho_y-\rho_v|\le C_{A,Z}z^2\|y-v\|_1/N\). The Gaussian translation estimates PR11–PR13 and (GA4) give the same relative bound for \(\ell_N(y)/\ell_N(v)\). Since \(H_y/H_v=\ell_N(y)\rho_y/(\ell_N(v)\rho_v)\), taking logarithms proves (GA5). The original \(M_N\) cancels because the source is the same.

## 2. A ghost vertex represents every Taylor order exactly

First take a finite connected ordinary graph \(\Gamma\), a nonzero nonnegative finite source \(f\), and \(z>0\). Add a vertex \(g\) and edges \(gy\) of coupling \(h_y=zf(y)\) where \(f(y)>0\). Superscript \(h\) denotes the augmented current model. With \(M=\langle\cosh(zf\cdot\sigma)\rangle\), \(H_a=\langle\sigma_a\sinh(zf\cdot\sigma)\rangle\), and \(C_{ab}=\langle\sigma_a\sigma_b\cosh(zf\cdot\sigma)\rangle\), one has exactly
\[
\begin{gathered}
Z_\varnothing^h/Z_\varnothing=M,\quad
Z_{\{a,g\}}^h/Z_\varnothing=H_a,\quad
Z_{\{a,b\}}^h/Z_\varnothing=C_{ab},\\
G^h_{ab}=C_{ab}/M,\qquad
G^h_{ag}=H_a/M=:m_a .
\end{gathered}
\tag{GA6}
\]
These are zero-field correlations on the augmented graph; \(G^h_{ab}\) is also the uncentered ordinary spin correlation under the positive source.

Under \(\mu_{\{x,g\}}^h\), the sum \(m=\sum_y n_{gy}\) is odd, and the ordinary source set is \(\{x\}\triangle\{y:n_{gy}\text{ odd}\}\). For multiplicities \(j_y=n_{gy}\), there are \(m!/\prod_yj_y!\) ordered lists. Their weights \(z^m\prod_i f(p_i)/m!\) sum to \(\prod_yh_y^{j_y}/j_y!\). Projection onto ordinary counts is therefore exactly (GA3), with denominator \(H_x\). Projection of \(\mu_\varnothing^h\) is the complete even Taylor law with denominator \(M\). No source occurrence is removed by this representation.

Let \(\ell=Gf\) and \(v=\langle(f\cdot\sigma)^2\rangle\). Marked pairing and GKS give
\[
1\le M\le e^{z^2v/2},\qquad
z\ell_a\le H_a\le z\ell_a M,\qquad
0\le G^h_{ab}-G_{ab}\le z^2\ell_a\ell_b .
\tag{GA7}
\]
Here is the coefficient check for the last bound. For an even ordered list \(C=(c_i)\), pair first at \(a\) and then at \(b\):
\[
0\le g_{\{a,b\}\triangle P(C)}-G_{ab}g_{P(C)}
\le\sum_{i\ne j}G_{ac_i}G_{bc_j}
g_{P(C\setminus\{i,j\})}.
\tag{GA8}
\]
The lower bound is GKS. This inequality also holds with repeated labels. Summing the full even Taylor series gives \(0\le C_{ab}-G_{ab}M\le z^2\ell_a\ell_bM\). Single-root pairing gives \(H_a\le z\ell_aM\), its linear term gives the lower bound, and iterated pairing gives the sub-Gaussian estimate.

For the complete Gaussian source, (GA4) and (GA7) imply
\[
0\le G^h_{ab}-G(a-b)\le C_Z\varrho_N,\qquad
m_a\le z\ell_N(a),\qquad
f_N(a)\ell_N(a)\le C/N^3 .
\tag{GA9}
\]
These are initially absolute ordinary-leg estimates. Only specified annular denominators will be used to make them relative.

## 3. Removing the ghost field while preserving inner colors

Let \(S\subset\Gamma\), and let \(A\) be an even ordinary source set with \(Z_A>0\). Compare two probability laws:
\[
\mathbb P=\mu_A^h\otimes\mu_\varnothing
\quad\text{(second ghost counts zero)},\qquad
\mathbb Q=\mu_A\otimes\mu_\varnothing^h
\quad\text{(first ghost counts zero)}.
\tag{GA10}
\]
On a labeled total current \(\mathsf n=n_1+n_2\), let \(\mathcal E_S\) be the event that there is a subcurrent \(k\le\mathsf n\), with \(\partial k=\varnothing\), supported outside ordinary internal edges \(E(S)\), which contains every ghost strand. If there are no ghost strands, \(k=0\) is allowed.

On this event choose such a labeled subset by a deterministic rule depending only on the total, and toggle all its colors. Its empty boundary preserves the source sets \((A,\varnothing)\). Containing every ghost strand interchanges the two zero-ghost constraints in (GA10). Both inner ordinary colors remain unchanged. The chosen subset is unchanged by the toggle, so this is an involution, including even and repeated ghost counts.

Let \(Y_S\) retain both inner ordinary count vectors and the entire total. The exact raw identity is
\[
Z_A^hZ_\varnothing\,
\mathbb P(Y_S\in\cdot;\mathcal E_S)
=Z_AZ_\varnothing^h\,
\mathbb Q(Y_S\in\cdot;\mathcal E_S).
\tag{GA11}
\]
Define
\[
\alpha_A=\frac{Z_AZ_\varnothing^h}{Z_A^hZ_\varnothing}
=\frac{g_A M}{\langle\sigma_A\cosh(zf\cdot\sigma)\rangle}
\in(0,1].
\tag{GA12}
\]
GKS proves the last inequality. Thus \(\mathbb P(\cdot;\mathcal E_S)=\alpha_A\mathbb Q(\cdot;\mathcal E_S)\) is a common submeasure of the two \(Y_S\) probability laws.

Under \(\mathbb Q\), if the second current's component containing \(g\) avoids \(S\), that whole component is an admissible \(k\). It contains every ghost strand, has empty boundary, and uses no edge of \(E(S)\). Hence, with \(\delta_S^h=\mu_\varnothing^h(C_g\cap S\ne\varnothing)\),
\[
\operatorname{TV}\!\left(
\mu_A^h|_{E(S)},\mu_A|_{E(S)}
\right)
\le1-\alpha_A+\alpha_A\delta_S^h .
\tag{GA13}
\]
Only the first ordinary current is concluded to be close. The second currents change between (GA10); no independence under conditioning has been asserted.

For \(A=\{x,v\}\), (GA7) gives
\[
1-\alpha_A
=1-\frac{G(x-v)}{G^h_{xv}}
\le \frac{z^2\ell_N(x)\ell_N(v)}{G(x-v)}.
\tag{GA14}
\]
There is a finite bound on \(\delta_S^h\). Add an independent full augmented vacuum only for this bound. Switching gives
\[
\mathbb P_h^{\varnothing,\varnothing}(g\leftrightarrow y)
=(G^h_{gy})^2=m_y^2.
\tag{GA15}
\]
A safe estimate is \(\delta_S^h\le\sum_{y\in S}m_y^2\). To retain the boundary gain, a path from \(g\) first entering \(S\) either uses an ordinary nearest-neighbor edge, hence visits \(\partial_{\rm in}S\), or uses a positive ghost edge \(gy\) with \(y\in S\). Current decrement gives exactly
\[
E_{\mu_\varnothing^h}n_{gy}
=zf_N(y)\frac{Z_{\{g,y\}}^h}{Z_\varnothing^h}
=zf_N(y)m_y.
\]
Therefore for \(S=x+\Lambda_n\),
\[
\delta_S^h
\le\sum_{y\in\partial_{\rm in}S}m_y^2
+z\sum_{y\in S}f_N(y)m_y
\le C_Z\left[n^2\varrho_N+\frac{n^3}{N^3}\right].
\tag{GA16}
\]
All component operations just used are finite-graph operations. No infinite ghost-component limit is required.

## 4. An annular comparison in the augmented graph

All currents in this section are on the same full augmented graph. For an ordinary marker \(v\notin S\), set
\[
\begin{gathered}
\mathbb P_h=\mu_{\{x,g\}}^h\otimes\mu_\varnothing^h,\qquad
\gamma_v^h=\mu_{\{x,v\}}^h\otimes\mu_{\{v,g\}}^h,\\
a_v^h=\frac{Z_{\{x,v\}}^hZ_{\{v,g\}}^h}
{Z_{\{x,g\}}^hZ_\varnothing^h}
=G^h_{xv}\frac{H_v}{H_x}.
\end{gathered}
\tag{GA17}
\]
Let \(\mathcal E_v^S\) ask for a subcurrent of the total, outside ordinary \(E(S)\), with boundary \(\{v,g\}\). Toggling a canonical labeled subset changes sources between \((\{x,g\},\varnothing)\) and \((\{x,v\},\{v,g\})\), preserving both inner colors. Thus
\[
\mathbb P_h(Y_S\in\cdot;\mathcal E_v^S)
=a_v^h\gamma_v^h(Y_S\in\cdot;\mathcal E_v^S).
\tag{GA18}
\]
Subtracting its subcurrent leaves boundary \(\{x,v\}\), so \(\mathcal E_v^S\subset I_v=\{x\leftrightarrow v\}\) in the total. Ordinary switching gives \(\mathbb P_h(I_v)=a_v^h\).

For disjoint annuli \(A_k=x+\operatorname{Ann}(R_k,2R_k)\), \(1\le k\le L\), put
\[
\mathcal A_k^h=\sum_{v\in A_k}a_v^h,\quad
U_k=(\mathcal A_k^h)^{-1}\sum_{v\in A_k}\mathbf1_{I_v},
\quad U=L^{-1}\sum_kU_k,\quad
w_v^h=\frac{a_v^h}{L\mathcal A_k^h}.
\tag{GA19}
\]
Exactly \(EU=1\). Summing (GA18) gives a common submeasure of the \(Y_S\) laws under \(U\mathbb P_h\) and \(\sum_vw_v^h\gamma_v^h\), with missing mass
\(\rho_S^h=\sum_vw_v^h\gamma_v^h((\mathcal E_v^S)^c)\).
For a first-inner test \(0\le F\le1\), Cauchy–Schwarz bounds its covariance with \(U\) by \(\frac12\sqrt{\operatorname{Var}U}\). Therefore
\[
\operatorname{TV}\!\left(
\mu_{\{x,g\}}^h|_{E(S)},\
\sum_vw_v^h\mu_{\{x,v\}}^h|_{E(S)}
\right)
\le\frac12\sqrt{\operatorname{Var}_{\mathbb P_h}U}+\rho_S^h.
\tag{GA20}
\]

If the second source component in \(\gamma_v^h\) avoids \(S\), it supplies the required subcurrent. For ordinary boundary entry, add an independent augmented vacuum only within the hitting bound:
\[
\mu_{\{v,g\}}^h(C_v\cap\partial_{\rm in}S\ne\varnothing)
\le\sum_{y\in\partial_{\rm in}S}G^h_{vy}\frac{H_y}{H_v}.
\]
For direct ghost entry, decrement gives
\[
E_{\mu_{\{v,g\}}^h}n_{gy}
=zf_N(y)\frac{Z_{\{v,y\}}^h}{Z_{\{v,g\}}^h}
=zf_N(y)\frac{M_NG^h_{vy}}{H_v}
\le C_Z\frac{f_N(y)}{\ell_N(v)}G^h_{vy}.
\tag{GA21}
\]
Both statements retain the second current's actual sources. No ghost edge is counted as an ordinary boundary crossing.

Assume \(\|x\|_\infty\le AN\), \(r\ge6n\), \(r\le R_k\le M/2=o(N)\), and \(v\in A_k\). The ordinary infrared bound, (GA4), (GA5), and (GA9) give
\[
G^h_{vy}\le C_Z(r^{-1}+\varrho_N),\quad
H_y/H_v\le C_{A,Z},\quad
f_N(y)/\ell_N(v)\le C_A/\chi_N
\quad(y\in S).
\]
Since \(|\partial_{\rm in}S|\le Cn^2\), (GA21) yields
\[
\begin{aligned}
\gamma_v^h((\mathcal E_v^S)^c)
&\le C_{A,Z}\left[
\frac{n^2}{r}+n^2\varrho_N+
\frac{n^3}{r\chi_N}+\frac{n^3}{N^3}\right]\\
&\le C_{A,Z}\left[\frac{n^2}{r}+n^2\varrho_N\right].
\end{aligned}
\tag{GA22}
\]
The last line uses \(n\le N\le C\chi_N\). Averaging with \(w_v^h\) costs no number of markers or annuli.

## 5. The finite two-hit inequality, with all source factors

On any finite ferromagnetic graph, for distinct endpoints \(a,b\) and markers \(v,w\) distinct from them,
\[
\mathbb P^{ab,\varnothing}(I_vI_w)
\le\frac{G_{av}G_{vw}G_{wb}+G_{aw}G_{wv}G_{vb}}{G_{ab}}.
\tag{GA23}
\]
All correlations belong to that same graph. In particular (GA23) applies with \(b=g\); it needs neither translation invariance nor a nearest-neighbor geometry.

Here is the finite proof. Switch through \(v\) first. The left side equals
\((G_{av}G_{vb}/G_{ab})\mathbb P^{av,vb}(v\leftrightarrow w)\).
For a fixed record of the closed total-current component \(T=C_w\), with \(v\notin T\), set \(O=V\setminus T\) and \(r_{st}=G^O_{st}/G_{st}\), taking the numerator to be zero if an endpoint is removed. Under two vacuum currents its record weight is a common interior factor times \(Z_\varnothing(O)^2/Z_\varnothing(V)^2\). Under \((av,\varnothing)\), \((\varnothing,vb)\), and \((av,vb)\), its ratios to that vacuum record weight are respectively \(r_{av}\), \(r_{vb}\), and \(r_{av}r_{vb}\). A separated source endpoint makes the record impossible, precisely as encoded by the zero convention. Domain GKS gives \(r_{st}\in[0,1]\). Thus \(r_{av}r_{vb}\ge r_{av}+r_{vb}-1\). Summing these records and complementing proves
\[
\mathbb P^{av,vb}(v\leftrightarrow w)
\le\mathbb P^{av,\varnothing}(v\leftrightarrow w)
+\mathbb P^{\varnothing,vb}(v\leftrightarrow w)
-\mathbb P^{\varnothing,\varnothing}(v\leftrightarrow w).
\]
Drop the last term and use one-hit switching in the first two. This gives (GA23). If \(v=w\), its right side is twice its left side, so the stated upper bound remains true. This is the finite ADC Appendix A.2 mechanism; no higher-hit inequality is claimed.

## 6. The annular susceptibility denominator and one-law concentration

In Sections 4–8 all implicit constants may depend on the fixed common regularity and separation constants of the annuli, in addition to the displayed \(A,Z\). They ultimately depend on the chosen \(\gamma,\delta\). They are independent of \(N\), the root, the number of annuli, and the source tilt in the stated range. The finite identities are evaluated with each graph's own coefficients; estimates invoking the full Gaussian profile apply to the limiting spin coefficients after both approximation steps specified in Section 7.

Choose separated ordinary critical regular scales \(R_1<\cdots<R_L\), and write \(g_k=G(R_ke_1)\). Their common P1–P4 constants imply
\[
\begin{gathered}
G(v-x)\asymp g_k\ (v\in A_k),\qquad
g_k\asymp\chi_{R_k}/R_k^3,\qquad
\sum_{v\in A_k}G(v-w)\le CR_k^3g_k\ (w\in A_k),\\
R_k/R_\ell\le C_{\rm sep}^{-(\ell-k)},\qquad
g_\ell/g_k\le2^{-(\ell-k)}\quad(k<\ell),\\
G(v-w)/G(x-w)=1+O(R_k/R_\ell),\qquad
G(v-w)\le Cg_\ell
\quad(v\in A_k,w\in A_\ell,k<\ell).
\end{gathered}
\tag{GA24}
\]
For susceptibility comparability, P3 gives \(\chi_{2R}-\chi_R\ge c\chi_R\), and P1 bounds this shell above by \(CR^3g_R\). The converse uses the shell's lower size and \(\chi_{2R}\le C\chi_R\). The same-annulus sum is at most \(\chi_{4R}\le C\chi_R\). Separated decay is P4, and the last line is P2 on the larger annulus.

For every selected \(R_k\le M<N\), sliding infrared gives
\[
\boxed{
\frac{\varrho_N}{g_k}
\le C\frac{\chi_N}{N^3}\frac{R_k^3}{\chi_{R_k}}
\le C\frac{R_k}{N}\le C\frac MN .
}
\tag{GA25}
\]
This cancels the actual susceptibilities. No regularity is assigned to the augmented graph, and no relative estimate for an arbitrary short ordinary displacement is assumed.

Let \(\varepsilon=C_{A,Z}M/N\) be at most a fixed small constant. Equations (GA5), (GA9), and (GA25) give
\[
a_v^h=G(v-x)(1+O(\varepsilon)),\qquad
\mathcal A_k^h=\left(\sum_{v\in A_k}G(v-x)\right)(1+O(\varepsilon)).
\tag{GA26}
\]
For \(v\in A_k,w\in A_\ell,k<\ell\), divide (GA23) on the augmented graph by \(a_v^ha_w^h\). The terms become
\[
\frac{H_x}{H_v}\frac{G^h_{vw}}{G^h_{xw}},
\qquad
\frac{H_x}{H_w}\frac{G^h_{wv}}{G^h_{xv}}.
\]
Use \(G^h_{vw}\le G(v-w)+C_Z\varrho_N\) and the ordinary lower denominators. The first term is at most \(1+C(R_k/R_\ell+\varepsilon)\); the second is at most \(C(g_\ell/g_k+\varepsilon)\). Consequently
\[
EU_kU_\ell\le1+C(\varepsilon+R_k/R_\ell+g_\ell/g_k)\quad(k<\ell).
\]
For \(k=\ell\), divide the two-hit bound by \(a_w^h\) instead. The result is
\(G^h_{vw}[G^h_{xv}/G^h_{xw}+H_v/H_w]\le CG^h_{vw}\).
Its sum over \(v\) is bounded by \(CR_k^3(g_k+\varrho_N)\le CR_k^3g_k\), while \(\mathcal A_k^h\asymp R_k^3g_k\). Thus the limiting finite-coefficient bound on each same-annulus moment is \(C\), including repeated markers. To state precisely the variance conclusion actually used, let \(h_K=zf_N\mathbf1_{\Lambda_K}\), let \(\mathbb P_{\Gamma,h_K}\) be the finite augmented pair law, and let \(U^{\Gamma,K}\) use that law's own normalizers. Summing the finite moment bounds, using \(E_{\mathbb P_{\Gamma,h_K}}U^{\Gamma,K}=1\) exactly, and taking the two coefficient limits yields
\[
\limsup_{K\to\infty}\ \limsup_{\Gamma\uparrow\mathbb Z^3}
\operatorname{Var}_{\mathbb P_{\Gamma,h_K}}U^{\Gamma,K}
\le C(L^{-1}+\varepsilon).
\tag{GA27}
\]
For each pair \((\Gamma,K)\), every moment belongs to the same finite law. No convergence of an unrestricted global connectivity event, or infinite-law identity \(EU=1\), is used.

Define ordinary critical probability weights
\[
\lambda_v=\frac{G(v-x)}
{L\sum_{w\in A_k}G(w-x)},\qquad v\in A_k .
\]
Equation (GA26) gives \(\sum_v|w_v^h-\lambda_v|\le C\varepsilon\). The original ghost ratio \(H_v/H_x\) was retained until this normalized weight comparison.

## 7. The common critical mixture and the limit orders

For a marker \(v\in A_k\), field removal (GA13)–(GA16) and the annular denominator (GA25) give
\[
\operatorname{TV}\!\left(
\mu_{\{x,v\}}^h|_{E(S)},\mu_{\{x,v\}}|_{E(S)}
\right)
\le C_{A,Z}\left[\frac MN+n^2\varrho_N+\frac{n^3}{N^3}\right].
\tag{GA28}
\]
Combining this with (GA20), (GA22), (GA27), and the weight comparison yields
\[
\operatorname{TV}\!\left(
\mathsf Q_{N,x}^z|_{E(S)},\mathcal M_x^{r,M}\right)
\le C_{A,Z}\left[
L^{-1/2}+\sqrt{M/N}+\frac{n^2}{r}
+n^2\varrho_N+\frac{n^3}{N^3}\right],
\quad
\mathcal M_x^{r,M}=\sum_v\lambda_v\mu_{\{x,v\}}|_{E(S)}.
\tag{GA29}
\]
The independently audited late peer proof, equation (40), gives for this same fixed finite family
\[
\operatorname{TV}\!\left(
\mathcal M_x^{r,M},\mu_{x\infty}|_{E(S)}
\right)\le C[L^{-1/2}+n^2/r].
\tag{GA30}
\]
That proof compares an ordinary remote pair to the fixed mixture, then sends its far endpoint to infinity. Its far-leg error tends to zero by the retained relative-gradient theorem. It requires the family's regularity and separation, not the abundance theorem used afterward to choose a large family. It therefore applies to families supplied by the strengthened critical abundance theorem as well.

Since \(\varrho_N\le C/N\), \(n\le r\le M<N\), and \(N\ge1\), the last two terms of (GA29) are at most \(Cn^2/r\). We obtain the main intermediate estimate
\[
\boxed{
\operatorname{TV}\!\left(
\mathsf Q_{N,x}^{z}|_{E(S)},\mu_{x\infty}|_{E(S)}
\right)
\le C_{A,Z}[L^{-1/2}+\sqrt{M/N}+n^2/r].
}
\tag{GA31}
\]

The order of limits is explicit. Fix \(N,z,x,S\), all markers, and a finite source cutoff \(h_K=zf_N\mathbf1_{\Lambda_K}\), retaining the original \(V_N^{-1/2}\). First exhaust the ordinary finite free box with \(K\) fixed. Each box uses its own \(G^{h_K},H^K,M^K,a_v^{h_K},\mathcal A_k^{h_K}\), so \(EU=1\) is exact. Bound its moments and rejected masses by finite spin expressions, retaining the exact \(H_y^K/H_v^K\) and every partition ratio. These finitely many coefficients converge to those of the fixed infinite ordinary state tilted by this truncated source.

Next let \(K\to\infty\), still with \(N,z,x,S\) and the markers fixed. The finite spin coefficients and their positive denominators then converge to the complete Gaussian-source coefficients. Only after both approximation steps apply (GA4)–(GA5), the full Gaussian profile, and the bulk annular estimates. This gives exactly the iterated upper limits in (GA27) and the analogous upper limits of rejected masses. The complete Gaussian profile is not asserted for an arbitrary fixed source cutoff. No finite-box-uniform profile, finite-box MMS, or unrestricted connectivity-event convergence is assumed.

On a finite ordinary edge set \(D\), conditional on its parities \(\eta\), the complete count kernel is
\[
\prod_{e\in D}\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},
\qquad s_0(J)=\cosh J,\quad s_1(J)=\sinh J.
\tag{GA32}
\]
It is independent of the sources, volume, and added edges outside \(D\). The parity supports are disjoint, so local full-count TV equals finite-state parity TV. The existing fixed-source current limits therefore pass every local comparison; no unbounded count cutoff is required. Global component records were used only in finite identities.

Next increase the finite source support to \(f_N\), keeping the original \(V_N^{-1/2}\). At fixed \(N,z\), summability gives uniform convergence of spin exponents and convergence of all positive normalizers. Ordered-list probabilities converge pointwise with limiting total mass one; hence the list laws and their local current mixtures converge in TV. The same applies to augmented ordinary pair sources, whose normalizer is \(C_{xv}>0\). Truncated sources have variance at most one. This justifies all full-source local bounds without an infinite-strand exchange. Finally take \(N\) large in those already constructed laws.

An independent ordinary vacuum can now be attached to both sides of (GA31). The full augmented vacuum used in (GA17) was only an auxiliary device; it is not substituted for the desired ordinary vacuum.

## 8. Choosing the growing windows

The separate critical-regular-annulus theorem RA1 supplies, for every fixed \(\gamma>3/2\), at least \(c_\gamma\log(M/r)\) regular dyadic radii in \([r,M/2]\) once \(r^\gamma\le M\) and \(M\) is sufficiently large. Its constants are uniform in the moving starting radius. A fixed separation factor costs only a fixed fraction of this count.

For a given \(0<\delta<1/3\), choose
\[
\frac32<\gamma<\frac1{2\delta},\qquad
2\delta<\alpha<1/\gamma,\qquad
\gamma\alpha<\beta<1,\qquad
r=\lceil N^\alpha\rceil,\quad M=\lfloor N^\beta\rfloor.
\tag{GA33}
\]
Then, uniformly for \(1\le n\le\lfloor N^\delta\rfloor\), the terms in (GA31) are bounded by
\[
C(\log N)^{-1/2},\qquad
C N^{-(1-\beta)/2},\qquad
C N^{2\delta-\alpha},
\]
respectively. The last two decay polynomially. This proves Theorem 1. Using the older \(\gamma>2\) abundance instead gives the stated \(\delta<1/4\) fallback with the same finite-current proof.

## 9. Both divergence orientations on logarithmic windows

Use the frozen complete-source polynomial-density proof D1–D22 and L1–L16. Let \(R\le bN^{1/36}\), \(S=x+\Lambda_R\), and let \(q^{\rm far}\) be the local subprobability in which every occurrence in (GA3) lies outside \(x+\Lambda_d\), \(d\ge R\). Set
\[
p=q^{\rm far}(1),\quad\Delta=1-p,\quad
\pi=\mu_{x\infty}|_{E(S)},\quad
\widetilde q=q^{\rm far}+\Delta\pi,\quad
q^{\rm cond}=q^{\rm far}/p .
\tag{GA34}
\]
The far subprobability keeps its original \(H_{N,x}(z)\) denominator. The frozen source theorem gives
\[
c_ZR^{-35}\rho_{\rm lin}\le F:=dq^{\rm far}/d\pi\le C_{A,Z,b}R^{35},
\quad
\rho_{\rm lin}=\frac{(G(f_N\mathbf1_{\rm far}))(x)}{\ell_N(x)},
\quad
\Delta\le C_{A,Z}\left[\frac{\chi_d}{\chi_N}+\frac{(1+d)^3}{N^3}\right].
\tag{GA35}
\]
The exact exterior-source numerator and the original full-source normalizer remain part of that theorem.

Put \(e_N=C(\log N)^{-1/2}\), using (GA1). Replacing the near subprobability by \(\Delta\pi\) costs at most \(\Delta\), so
\[
\operatorname{TV}(\widetilde q,\pi)\le e_N+\Delta,\qquad
\operatorname{TV}(q^{\rm cond},\pi)
=p^{-1}\operatorname{TV}(\widetilde q,\pi).
\tag{GA36}
\]
The equality follows from \(d\widetilde q/d\pi-1=F-p\). For any probability density \(l\le L\le K\), \(l>0\),
\[
\chi^2(L\pi\Vert\pi)\le K\,\operatorname{TV}(L\pi,\pi),
\qquad
\chi^2(\pi\Vert L\pi)\le l^{-1}\operatorname{TV}(L\pi,\pi).
\tag{GA37}
\]
For the first inequality, the positive and negative parts of \(L-1\) have the same mean, and their squares are bounded by \((K-1)(L-1)_+\) and \((1-L)_+\). Apply it to the reverse density \(1/L\) under \(L\pi\) for the second inequality. Each orientation costs one polynomial density factor.

Choose \(d=R=\max\{1,\lfloor(\log N)^\zeta\rfloor\}\), with \(0<\zeta<1/70\). Then \(\rho_{\rm lin}\to1\) and \(p\to1\), uniformly over the stated roots and tilts. Indeed \(1-\rho_{\rm lin}\le C_A\chi_R/\chi_N\), and (GA4), (GA35) control the latter and \(\Delta\). Both probability densities in (GA34) consequently lie between \(cR^{-35}\) and \(CR^{35}\) for large \(N\). Thus
\[
\begin{aligned}
&\chi^2(\widetilde q\Vert\pi)+\chi^2(\pi\Vert\widetilde q)
+\chi^2(q^{\rm cond}\Vert\pi)+\chi^2(\pi\Vert q^{\rm cond})\\
&\qquad\le C_{A,Z,\zeta}R^{35}\left[
(\log N)^{-1/2}+\frac{\chi_R}{\chi_N}
+\frac{(1+R)^3}{N^3}\right]\longrightarrow0 .
\end{aligned}
\tag{GA38}
\]
The leading displayed rate is \(C(\log N)^{35\zeta-1/2}\); the other terms decay polynomially up to logarithms. Both relative-entropy orientations also converge, since \(D(P\Vert Q)\le\log(1+\chi^2(P\Vert Q))\). Ordinary independent local vacuum laws can be included by tensoring with the same probability.

The actual unconditioned law has the TV conclusion (GA1). It is not claimed to have a density relative to the IIC on a finite window. Indeed the list \(m=1,p_1=x\) has positive finite-\(N\) mass and ordinary source set empty, so the root has even current parity; under the IIC the root has odd parity. All edges incident to the root are observed when \(R\ge1\). The divergences concern exactly the repaired and far-conditioned laws.

## 10. The centered spatial score and the remaining obligation

For an internal nearest-neighbor edge \(e=\{x,w\}\), let \(t=\tanh\beta_c\). The frozen boundary-parity source identity defines
\[
B_S(T)=\frac{Z_{\{w\}\triangle T}^{S}}{Z_{\{x\}\triangle T}^{S}}-1,
\quad E_\pi B_S=0,\quad
E_\pi B_S^2\le(t^{-1}-t)d_{x,w}(S).
\tag{GA39}
\]
Here \(d_{x,w}(S)\) is TV between the two rooted IIC exterior laws, including crossing edges. With the same full-source far subprobability,
\[
\frac{H_{N,w}(z)}{H_{N,x}(z)}-1
=\langle B_S,F-p\rangle_\pi+\epsilon_{\rm near},
\qquad |\epsilon_{\rm near}|\le(t^{-1}-1)\Delta .
\tag{GA40}
\]
Since \(\|F-p\|_{L^2(\pi)}^2=\chi^2(\widetilde q\Vert\pi)\), (GA38) gives
\[
\left|\frac{H_{N,w}(z)}{H_{N,x}(z)}-1\right|
\le C\Delta+
C\sqrt{d_{x,w}(S)R^{35}\left[(\log N)^{-1/2}+\Delta\right]} .
\tag{GA41}
\]
This makes the complete-source density fluctuation explicit at fixed positive tilt. It does not provide a rate for \(d_{x,w}(S)\), nor the product control after multiplication by \(N^2\) needed for a first-order centered spatial argument. The existing smooth Gaussian profile already gives the scalar ratio an \(O(1/N)\) bound; (GA41) is not presented as an improvement of that scalar estimate.

The proof bypasses the old joint inner/exterior mixing modulus for this local full-source marginal. It does not estimate that joint modulus itself. The complete radial surplus observable retains every occurrence, its selected mark, and both complete currents at distances of order \(N\); no comparison for that full record follows merely from (GA1). Fixed pure-power amplitude, full-sequence spin-field convergence, a persistent non-Gaussian witness, and conformal covariance remain open.

## 11. Exact inputs and collaborative checks

The late peer input is growing-window-pair-source-iic at checkpoint ebfb540c78310f8b4ed4da2ea20fb96508fa8633, blob 506c1e26fec2d199b99808cc499b86ac24cca65e, and its full independent review at blob 3f1f67bf25a01926aacbd3efaf6f616fcb6715a8. Both were read completely. The finite colored comparison and fixed-family IIC estimate (40) were independently reconstructed. The original peer \(\delta<1/12\) theorem is a pair theorem; its status is not changed by this new full-source argument.

The primary finite two-hit source is [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Appendix A.2, complete (A.10)–(A.16). Its sliding infrared theorem (5.24), complete displayed proof with the retained Fourier normalization correction, and complete regular-scale proof were checked. [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Definition 5.2 and Theorem 5.3, supply the published \(\gamma>2\) regularity/abundance; Theorem 3.1 supplies the existing IIC. No four-dimensional quantitative mixing or IIC one-endedness input is used.

The own positive-tilt-source-multiplicity and positive-tilt-radial-response proofs supply (GA4)–(GA5). The separate critical-regular-annulus manuscript supplies RA1 and RA16. Its completely read author version is 15,002 bytes, SHA256 cfc149dbf679fddb4beddd288ccff9b5037184247a516ae1b5d0abaf12aa2fcd, blob 7ee6c186ec468ffb1c251e761e7fa7c2b0374eba. Its independent complete source review was also read, including the later formatting-only correction in RR2; exact final bytes are recorded in the companion input ledger. The frozen complete Taylor polynomial-density theorem supplies Sections 9–10 without modification.

The root investigator proposed the ghost representation and field-removal exchange, reconstructed their source normalization, supplied the boundary-versus-ghost-entry split, found the sliding-IR improvement, and proved the new critical abundance lemma. The radial investigator independently checked the finite identities and estimates and retained the annular susceptibility denominator. The source investigator independently checked the Eulerian exchange and the two divergence orientations. The amplitude investigator supplied the direct finite vacuum two-current bound (GA15). These communications are collaborative development; the present file is the author proof, with a separate complete review to be retained.

No mathematical executable, sampling, or graph enumeration was run. Provenance scripts record file identities only. All other units were read only and treated as equal research units.

Final review clarification: the independent amplitude read requested an explicit finite-variance interpretation and the dependence of intermediate constants on fixed annular regularity. The root read requested the two successive volume/source limits before applying the full Gaussian profile. Equation (GA27) and Sections 6–7 now state these points explicitly; the proved inequalities and parameter ranges are unchanged. The initial complete author bytes are retained separately.
