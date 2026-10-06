# Mesoscopic separation of the complete surplus source

Research date: 2026-10-06 UTC. Ising unit 3.3.2, batch 14, radial branch. Every native conclusion below concerns the prescribed infinite-volume free, zero-field, critical nearest-neighbor Ising state on \(\mathbb Z^3\), at all sufficiently large real observation widths. The complete ordered label list, the two integer currents, and the selected surplus index remain part of the probability space. Distinct occurrences can occupy the same site throughout the proof.

The new ingredient is a positive-coefficient deletion estimate for two chosen occurrences in the complete surplus series. Its first term is a covariance factor times the actual smaller-list surplus. Summing that term retains and cancels the surplus normalizer. Applying only the crude bound by the square of the list length would lose this cancellation.

The previously reviewed four-label crossed-pair estimate is an input mechanism and a consistency check, not a new four-label discovery. The result below extends the separation control to every even source order simultaneously, including the full exponentially weighted source cloud.

## 1. Native statement and normalization

Write
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=E(w_N\cdot\sigma)^2,\qquad
f_N=V_N^{-1/2}w_N,\qquad
B_N=-\kappa_4(f_N\cdot\sigma)>0.
\tag{CS1}
\]
Let \(\mathcal R_{N,z}\), \(z>0\), be the complete selected-surplus probability constructed in the retained even Taylor proof. Its record is
\[
\omega=(m,p_1,\ldots,p_m,n_0,n_1,I),
\]
where \(m\ge4\) is even. Only the current source boundary reduces the list modulo two. Put
\[
Q_N(\omega)=\sum_{j=1}^m |p_j|^2/N^2,
\quad
L_R(\omega)=\sum_{i\ne j}
\mathbf1_{\{\|p_i-p_j\|_\infty\le R\}},
\quad
\mathcal C_R=\{L_R>0\}.
\tag{CS2}
\]
The sum defining \(L_R\) is over ordered distinct indices. Thus a repeated pair at one site contributes two. The radius \(R\ge0\) is real, with floors implicit in lattice sets.

For every fixed \(Z<\infty\), \(Z>0\), and every fixed \(\theta\ge0\), there is \(C_{Z,\theta}<\infty\) such that
\[
\boxed{
E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}L_R\right]
\le C_{Z,\theta}
\left[
z^2\frac{\chi_R}{\chi_N}
+\frac{(1+R)^3}{N^3B_N}
\right],
\qquad N\ge N_0,\quad0<z\le Z.
}
\tag{CS3}
\]
Here \(\chi_R=\sum_{\|x\|_\infty\le R}G(x)\) and \(G(x)=E\sigma_0\sigma_x\). The constant is independent of \(N,z,R,B_N\). The estimate is useful when the right side is small; it remains a valid upper bound for larger \(R\).

The native inequalities
\[
\chi_N/N^{4/3}\longrightarrow\infty,\qquad
N^{3/4}\log(2+N)B_N\longrightarrow\infty,\qquad
\chi_R\le C(1+R)^2
\tag{CS4}
\]
then give, for every fixed \(0\le\alpha<2/3\),
\[
\boxed{
\int_{N_0}^{\infty}
\sup_{0<z\le Z}
E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4};\mathcal C_{N^\alpha}\right]
\frac{dN}{N}<\infty .
}
\tag{CS5}
\]
At the endpoint \(\alpha=2/3\), the same weighted expectation tends to zero, uniformly for \(0<z\le Z\), without a proved logarithmic-integrability rate. No lower bound on pair distances proportional to \(N\), unique scaled shape law, or non-Gaussian limiting defect is asserted.

The logarithmic endpoint
\[
R_N=\frac{N^{2/3}}{\log(2+N)^\gamma},\qquad \gamma>1/2,
\tag{CS5a}
\]
also has the integrability property (CS5), with \(N^\alpha\) replaced by \(R_N\). An adaptive version, retaining the actual two native normalizers, is
\[
R_N=
\min\left\{
\frac{\sqrt{\chi_N}}{\log(2+N)^\gamma},
\frac{N B_N^{1/3}}{\log(2+N)^\delta}
\right\},
\qquad \gamma>1/2,\quad\delta>1/3.
\tag{CS5b}
\]
It tends to infinity and has the same weighted logarithmic-integrability property. These are sufficient scales, with no claim of optimality.

Isolation of the actual surplus-selected occurrence admits a larger range. If
\[
L_R^I=\sum_{j\ne I}\mathbf1_{\{\|p_I-p_j\|_\infty\le R\}},
\]
then
\[
E_{\mathcal R_{N,z}}\left[e^{\theta m+Q_N/4}L_R^I\right]
\le C_{Z,\theta}\frac{(1+R)^3}{N^3B_N}.
\tag{CS5c}
\]
Consequently its weighted failure event has a finite logarithmic integral for every \(R=N^\alpha\), \(0\le\alpha<3/4\). This is a complete positive-tilt result for the selected occurrence, distinct from separation of every pair in (CS3).

## 2. Finite coefficient with all occurrences retained

Begin on a finite connected ferromagnetic graph with strictly positive finite couplings and zero field. Write \(g_P=\langle\prod_{i\in P}\sigma_{p_i}\rangle\) for an occurrence list, \(G_{xy}=\langle\sigma_x\sigma_y\rangle\), and \(A(P)=\triangle_i\{p_i\}\). Let \(c_i\) be the number of occurrences in the component of \(p_i\) in \(n_0+n_1\), where the two currents have laws \(\mu_\varnothing\otimes\mu_{A(P)}\). Define
\[
K_m(P)=g_P E_{\mu_\varnothing\otimes\mu_{A(P)}}
\sum_{i=1}^m(c_i-2)\ge0.
\tag{CS6}
\]
Set \(K_0=0\). Every marked component has an even number of occurrences, so \(K_2=0\), including a twofold repeated label.

The ordinary ordered-pair switching identity, including coincident sites, gives
\[
\boxed{
K_m(P)=
\sum_{i\ne j}G_{p_i p_j}\,g_{P\setminus\{i,j\}}
-m g_P.
}
\tag{CS7}
\]
Indeed \(g_PE(c_i-1)=\sum_{j\ne i}G_{p_ip_j}g_{P\setminus\{i,j\}}\). Summing in \(i\) and subtracting \(mg_P\) proves (CS7). Removal notation always removes indices from the list; it never removes every occurrence of a vertex.

The same switching calculation gives the one-mark pairing inequality
\[
g_{(u,C)}
\le\sum_{j\in C}G_{u p_j}\,g_{C\setminus\{j\}}
\tag{CS8}
\]
when \(C\) has odd length. The component containing the distinguished occurrence \(u\) has at least one other occurrence. Sum the corresponding connection indicators and use ordinary pair switching. This argument directly includes all repetitions.

For an even list \(C\), GKS and two applications of (CS8) imply
\[
\boxed{
0\le g_{(x,y,C)}-G_{xy}g_C
\le\sum_{\substack{a,b\in C\\a\ne b}}
G_{x p_a}G_{y p_b}\,g_{C\setminus\{a,b\}}.
}
\tag{CS9}
\]
For the upper bound, apply (CS8) at \(x\), separate its \(y\)-partner term \(G_{xy}g_C\), and then pair the distinguished \(y\) in every other term. GKS gives the lower bound because it is the covariance of two even spin products. If \(x=y\), the covariance is zero and the same upper bound remains true. Shared sites between \(x,y\) and \(C\), or repetitions within \(C\), cause no change in either argument.

## 3. Delete one chosen pair before summing the series

Let \(P=(x,y,B)\), where the remaining ordered list \(B\) has even length \(r=m-2\). Separate the ordered pairs in (CS7) according to their indices. This gives the exact identity
\[
\begin{split}
K_m(x,y,B)-G_{xy}K_r(B)
={}&-m\,[g_{(x,y,B)}-G_{xy}g_B]\\
&+2\sum_{a\in B}
\left[
G_{x p_a}g_{(y,B\setminus\{a\})}
+G_{y p_a}g_{(x,B\setminus\{a\})}
\right]\\
&+\sum_{\substack{a,b\in B\\a\ne b}}
G_{p_a p_b}
\left[
g_{(x,y,B\setminus\{a,b\})}
-G_{xy}g_{B\setminus\{a,b\}}
\right].
\end{split}
\tag{CS10}
\]
The coefficient of \(G_{xy}g_B\) is correct because the chosen ordered pair contributes \(2G_{xy}g_B\), while the difference between \(m\) and \(r\) is two.

Drop the nonpositive first line by GKS. In the second line, apply (CS8) to its distinguished \(y\) or \(x\). Exchange the two dummy chosen indices in the latter sum. Both terms together give four times the same ordered double sum. Apply (CS9) to each covariance in the third line. Therefore
\[
\boxed{
\begin{split}
K_m(x,y,B)\le{}&
G_{xy}K_r(B)
+4\sum_{\substack{a,b\in B\\a\ne b}}
G_{x p_a}G_{y p_b}\,g_{B\setminus\{a,b\}}\\
&+\sum_{\substack{a,b,c,d\in B\\
a,b,c,d\ {\rm all\ distinct}}}
G_{p_a p_b}G_{x p_c}G_{y p_d}\,
g_{B\setminus\{a,b,c,d\}}.
\end{split}
}
\tag{CS11}
\]
Every term on the right is nonnegative. The last sum is empty for \(r<4\). The proof concerns distinct indices in every selection, so the displayed graph covariances can still have repeated sites.

The retained term \(G_{xy}K_r(B)\) is essential. It describes the bound for a chosen pair which can be removed while surplus remains among the other occurrences. Replacing it by \(G_{xy}r^2g_B\) would introduce an avoidable inverse Binder factor in the first term of (CS3).

For \(m=4\), \(K_2=0\) and the last line vanishes. Equation (CS11) reduces to the earlier crossed-pair four-point estimate, with the correct total-surplus coefficient four.

## 4. Complete Taylor summation with the true variance

For any nonzero nonnegative source \(f\) on the finite graph, put
\[
v_f=\langle(f\cdot\sigma)^2\rangle,\quad
\ell_x=(Gf)_x,\quad
M_f(z)=\langle e^{zf\cdot\sigma}\rangle,
\]
\[
D_f(z)=z^2v_f-zM_f'(z)/M_f(z),\qquad
W_f(z)=M_f(z)D_f(z).
\tag{CS12}
\]
Its selected-surplus law \(\mathcal R_{f,z}\) has total unnormalized mass
\[
W_f(z)
=\sum_{\substack{m\ge4\\m\ {\rm even}}}
\frac{z^m}{m!}\sum_P\left(\prod_{i=1}^mf_{p_i}\right)K_m(P).
\tag{CS13}
\]
For an arbitrary symmetric nonnegative kernel \(b(x,y)\), define
\[
L_b(P)=\sum_{i\ne j}b(p_i,p_j),\quad
A_b(f)=\sum_{x,y}b(x,y)f_xf_yG_{xy},\quad
C_b(f)=\sum_{x,y}b(x,y)f_xf_y\ell_x\ell_y.
\tag{CS14}
\]
For the near-pair result take \(b(x,y)=\mathbf1_{\{\|x-y\|_\infty\le R\}}\). Bounded kernels suffice on finite graphs; the nonnegative generalization follows by monotone truncation.

Select the ordered pair counted in \(L_b\). Permutation symmetry of \(K_m\) makes all \(m(m-1)\) choices identical after summing the list. Their factorial factor is
\[
\frac{m(m-1)}{m!}=\frac1{r!},\qquad r=m-2.
\]
Multiply (CS11) by the remaining source weights and sum the even \(r\)-series.

* The first term gives \(G_{xy}W_f(z)\), since the \(r=0,2\) surplus coefficients vanish.
* The ordered double selection gives \(z^2\ell_x\ell_yM_f(z)\), because \(r(r-1)/r!=1/(r-2)!\).
* The ordered quadruple selection gives \(z^4v_f\ell_x\ell_yM_f(z)\), because \(r(r-1)(r-2)(r-3)/r!=1/(r-4)!\). Both ends of the \(G_{p_ap_b}\) factor are summed with their source weights, producing the actual variance \(v_f\).

The outside chosen pair contributes \(z^2f_xf_yb(x,y)\). Combining the three terms proves
\[
\boxed{
W_f(z)E_{\mathcal R_{f,z}}L_b
\le z^2 A_b(f)W_f(z)
+z^4(4+z^2v_f)M_f(z)C_b(f).
}
\tag{CS15}
\]
Consequently
\[
\boxed{
E_{\mathcal R_{f,z}}L_b
\le z^2 A_b(f)
+\frac{z^4(4+z^2v_f)}{D_f(z)}C_b(f).
}
\tag{CS16}
\]
There is no current partition or surviving source variance omitted in these formulas. In particular the coefficient \(v_f\) is retained when the source is enlarged later.

## 5. Infinite-state passage and Gaussian bound

For every fixed finite occurrence list, (CS7)--(CS11) are inequalities of finite spin correlations, with positive current coefficients characterized by (CS6). They pass through finite free boxes to the prescribed critical state. The retained complete Taylor construction supplies the corresponding two-current law at each fixed list, with finite marked components, before any source-scale limit.

At each fixed real \(N,z\), truncate a summable positive source in space without changing its amplitude. The positive sums in (CS13) and the left side of (CS15) increase as the cutoff grows. The expressions \(M_f,W_f,v_f,A_b,C_b\) converge whenever the right side is finite: the spin sums converge uniformly in configuration under \(\ell^1\) truncation, and the positive covariance sums converge by Tonelli. Thus (CS15)--(CS16) pass by monotone convergence. Finiteness of the right side proves the required integrability of \(L_b\); such integrability is not assumed to justify its own limit.

For \(f_N\), let
\[
g_N=V_N^{-1/2}w_{\sqrt2N},\qquad
\mu_u(x)=u_x(Gu)_x.
\tag{CS17}
\]
The same amplitude \(V_N^{-1/2}\) occurs in \(g_N\). The retained Gaussian convolution argument gives a fixed \(D\ge1\) with
\[
v_{g_N}\le D^2,\qquad
B_{g_N}:=-\kappa_4(g_N\cdot\sigma)\le D^4B_N.
\tag{CS18}
\]
Both \(u=f_N\) and \(u=g_N\) satisfy
\[
\boxed{
A_R(u)\le C\frac{\chi_R}{\chi_N},
\qquad
C_R(u)\le C\frac{(1+R)^3}{N^3}.
}
\tag{CS19}
\]
Here is a complete deduction. Write \(u=b_Nw_{cN}\), with fixed \(c=1\) or \(c=\sqrt2\). At every displacement \(d\), square completion and a shifted lattice Gaussian sum give
\[
\sum_xu_xu_{x+d}\le Cb_N^2N^3.
\]
Since \(V_N\asymp N^3\chi_N\), summing this against \(G(d)\mathbf1_{\{\|d\|_\infty\le R\}}\) proves the first bound.

The Gaussian covariance convolution has its maximum at zero. Indeed the nonnegative spectral measure of \(G\) and the strictly positive Fourier series of \(w_{cN}\) give
\[
0\le(Gw_{cN})(x)
\le(Gw_{cN})(0)\le C_c\chi_N.
\]
The last inequality follows by Gaussian dyadic shells and the retained all-ratio bound \(\chi_L/L^2\le C\chi_K/K^2\), for \(L\ge K\). Thus
\[
0\le\mu_u(x)\le Cb_N^2\chi_N\le CN^{-3},
\qquad
\sum_x\mu_u(x)=v_u\le C.
\]
It follows that
\[
C_R(u)=\sum_x\mu_u(x)\sum_{\|y-x\|_\infty\le R}\mu_u(y)
\le C(1+R)^3N^{-3}.
\]
This proves (CS19) uniformly over real widths and every real \(R\ge0\), including repeated-label radius zero.

For the original variance-one source, the scalar Lee--Yang product yields
\[
\frac{z^4B_N}{6(1+z^2/2)}
\le D_{f_N}(z)\le\frac{z^4B_N}{6}.
\tag{CS20}
\]
Substitute (CS19)--(CS20) into (CS16):
\[
E_{\mathcal R_{N,z}}L_R
\le C z^2\frac{\chi_R}{\chi_N}
+6C(4+z^2)(1+z^2/2)
\frac{(1+R)^3}{N^3B_N}.
\tag{CS21}
\]
The leading close-pair term carries no inverse Binder factor.

## 6. Exponential order and cloud weight

The full record coefficient, including its two currents and selected index, is unchanged when every source weight is multiplied by the same positive location factor. Consequently, with \(s=e^\theta z\),
\[
E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}L_R\right]
=\frac{W_{g_N}(s)E_{\mathcal R_{g_N,s}}L_R}
{W_{f_N}(z)}.
\tag{CS22}
\]
This identity follows from nonnegative complete-record sums; it does not assert independence of order, cloud geometry, or current components.

Apply the unnormalized inequality (CS15) to \(g_N,s\). The right side of (CS22) is at most
\[
s^2 A_R(g_N)\frac{W_{g_N}(s)}{W_{f_N}(z)}
+s^4(4+s^2v_{g_N})M_{g_N}(s)
\frac{C_R(g_N)}{W_{f_N}(z)}.
\tag{CS23}
\]
The retained scalar estimates, with each source's true variance, are
\[
W_u(t)\le e^{v_ut^2/2}\frac{t^4B_u}{6},
\qquad
W_{f_N}(z)\ge\frac{z^4B_N}{6(1+z^2/2)}.
\tag{CS24}
\]
Equations (CS18) and (CS24) give
\[
\frac{W_{g_N}(e^\theta z)}{W_{f_N}(z)}
\le D^4e^{4\theta}(1+Z^2/2)
\exp(D^2e^{2\theta}Z^2/2).
\]
Hence the first term of (CS23) is bounded by \(C_{Z,\theta}z^2A_R(g_N)\). The second is at most \(C_{Z,\theta}C_R(g_N)/B_N\), because \(s^4/z^4=e^{4\theta}\), \(v_{g_N}\le D^2\), and \(M_{g_N}(s)\le e^{D^2s^2/2}\). Substitution of (CS19) proves (CS3).

This calculation is uniform as \(z\downarrow0\). At zero tilt the four-label endpoint has
\[
E_{\mathcal R_{N,0}}\left[e^{4\theta+Q_N/4}L_R\right]
\le C_\theta\frac{(1+R)^3}{N^3B_N}.
\tag{CS25}
\]
It follows either directly from (CS11) at \(m=4\), or from (CS22) by its positive quartic coefficient. The first term in (CS3) represents higher-order pair decoration and disappears at this endpoint.

## 7. Mesoscopic separation and a summable radial replacement

Since \(L_R\ge2\) on \(\mathcal C_R\), its weighted event probability is bounded by half of (CS3). For large \(N\), (CS4) gives the explicit integrable majorant
\[
\sup_{0<z\le Z}
E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4};\mathcal C_{N^\alpha}\right]
\le C_{Z,\theta,\alpha}
\left[
N^{2\alpha-4/3}
+N^{3\alpha-9/4}\log(2+N)
\right],
\qquad 0\le\alpha<2/3.
\tag{CS26}
\]
For \(\alpha=0\) the same powers absorb \(1+R\). Both exponents are strictly negative in the displayed range, proving (CS5). The strict ratios in (CS4) actually give little-o versions of the displayed terms; no quantitative rate for those little-o factors is used.

At \(\alpha=2/3\),
\[
\chi_{N^{2/3}}/\chi_N
\le C N^{4/3}/\chi_N\longrightarrow0,
\]
and the second term is at most \(CN^{-1/4}\log(2+N)\). This proves weighted vanishing at the endpoint. The first term need not have an integrable majorant from the current source theorem, so (CS5) is not extended to that endpoint.

For (CS5a), the same calculation gives the majorant
\[
C_{Z,\theta,\gamma}
\left[
\log(2+N)^{-2\gamma}
+N^{-1/4}\log(2+N)^{1-3\gamma}
\right].
\tag{CS26a}
\]
The first term is integrable against \(dN/N\) when \(2\gamma>1\); the second has a negative power of \(N\). This proves the logarithmic endpoint without assuming a rate for either strict ratio in (CS4).

For (CS5b), both entries in the minimum diverge by (CS4), so \(R_N\to\infty\). At large \(N\), \((1+R_N)^j\le C_jR_N^j\), and the two estimates in (CS3) are bounded respectively by
\[
C_Z\log(2+N)^{-2\gamma},
\qquad C\log(2+N)^{-3\delta}.
\tag{CS26b}
\]
Their logarithmic integrals are finite under the displayed strict inequalities. The radius is also eventually below \(N\), by \(\chi_N\le CN^2\), \(B_N\le2\), and the logarithmic denominators. Thus this is a mesoscopic separation scale determined by the actual susceptibility and Binder quantities, with neither replaced by a conjectural power.

Every fixed polynomial in \(m,Q_N\), including
\[
q_N(p_I)=|p_I|^2/N^2,\qquad
T_N=Q_N-k_Nm,\qquad 0\le k_N\le3,
\]
is bounded by a constant times \(e^{\theta m+Q_N/4}\) for a suitable fixed \(\theta>0\). Therefore its contribution on a close-pair record is logarithmically integrable in the same range. This is a use of the new complete-list separation estimate, not a new dissipation identity for the score \(T_N\).

There is also a normalized full-record comparison. Let
\[
\mathcal R^{\mathrm{sep},\alpha}_{N,z}
=\mathcal R_{N,z}(\,\cdot\,\mid\mathcal C_{N^\alpha}^{\,c}).
\]
For large \(N\), uniformly in \(0<z\le Z\), the conditioning event has probability at least \(1/2\). If \(H_N=e^{\theta m+Q_N/4}\), the exact positive/negative variation decomposition is
\[
\int H_N\,|d\mathcal R_{N,z}
-d\mathcal R^{\mathrm{sep},\alpha}_{N,z}|
=E_{\mathcal R_{N,z}}[H_N;\mathcal C_{N^\alpha}]
+\frac{P_{\mathcal R_{N,z}}(\mathcal C_{N^\alpha})}
{1-P_{\mathcal R_{N,z}}(\mathcal C_{N^\alpha})}
E_{\mathcal R_{N,z}}[H_N;\mathcal C_{N^\alpha}^{\,c}].
\tag{CS27}
\]
The old complete-cloud exponential bound makes the final expectation uniformly finite. Thus the entire right side has the same integrable majorant (CS26). The conditioning keeps both current records and every label; its normalizer is explicitly present in (CS27).

In the exact native flow
\[
\partial_{\log N}\log M_N(z)
=-D_{f_N}(z)
\left[E_{\mathcal R_{N,z}}q_N(p_I)-k_N\right],
\tag{CS28}
\]
one may consequently replace \(E_{\mathcal R_{N,z}}q_N(p_I)\) by \(E_{\mathcal R^{\mathrm{sep},\alpha}_{N,z}}q_N(p_I)\), at a cost \(e_{N,z}\) with
\[
\int^\infty\sup_{0<z\le Z}|e_{N,z}|\,\frac{dN}{N}<\infty,
\qquad0\le\alpha<2/3.
\tag{CS29}
\]
Indeed (CS27) controls the radial expectation difference and \(D_{f_N}(z)\le z^4B_N/6\le Z^4/3\). More precisely the error is at most
\[
C_Zz^4
\left[
B_Nz^2\frac{\chi_{N^\alpha}}{\chi_N}
+N^{3\alpha-3}
\right].
\]
The statement replaces an integrand. It does not differentiate the moving conditioning event or assert that the conditioned law satisfies the original scale equation.

The same normalized record comparison and radial replacement hold for (CS5a) and (CS5b), because (CS27) uses only their proved weighted bad-event integral and not a derivative of their radii.

At the four-label endpoint alone, (CS25) and (CS4) yield the corresponding weighted integrable separation for every \(\alpha<3/4\). This is an application of the already known four-label mechanism and the retained Binder rate. The new complete positive-tilt theorem has the separate power range \(\alpha<2/3\), together with (CS5a)--(CS5b).

### Conditional exclusion of continuum collisions

For this paragraph only, add both hypotheses
\[
\frac{V_{\lambda N}}{V_N}\longrightarrow\lambda^{3+a}
\quad\text{for every fixed }\lambda>0,\qquad a>0,
\quad\text{and}\quad
\inf_{N\ge N_1}B_N\ge b_*>0.
\tag{CS30}
\]
The exact Gaussian square completion gives \(H_N\sim V_N/(\pi^{3/2}N^3)\), where \(H_N=\sum_xG(x)e^{-|x|^2/(4N^2)}\). The retained Gaussian-shell comparison \(H_N\asymp\chi_N\), with constants independent of \(N\), then implies for every fixed \(\varepsilon>0\)
\[
\limsup_{N\to\infty}\frac{\chi_{\varepsilon N}}{\chi_N}
\le C\varepsilon^a.
\]
No exact box-susceptibility ratio limit is being asserted from Gaussian regular variation. Apply (CS3) at \(R=\varepsilon N\):
\[
\limsup_{N\to\infty}\sup_{0<z\le Z}
E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4};\mathcal C_{\varepsilon N}\right]
\le C_{Z,\theta}\left[
Z^2\varepsilon^a+\varepsilon^3/b_*
\right].
\tag{CS31}
\]
The right side tends to zero as \(\varepsilon\downarrow0\).

The old order/cloud exponential bound makes the ordered scaled source cloud \((m,p_1/N,\ldots,p_m/N,I)\) tight on the disjoint union of its finite-dimensional spaces. Every subsequential cloud limit under (CS30) has pairwise distinct positions almost surely: for each positive \(\varepsilon\), the event that some pair distance is strictly less than \(\varepsilon\) is open on this disjoint union, so Portmanteau and (CS31) bound its limiting probability; then decrease \(\varepsilon\) to zero. This statement concerns the projected cloud only. It does not construct a limiting rescaled current record, give a unique cloud law, or establish either hypothesis of (CS30). The principal theorem (CS3)--(CS29) uses neither hypothesis.

## 8. Stronger isolation of the actual surplus-selected occurrence

The pair-decoration term in (CS3) is unnecessary when the chosen close pair must contain the actual selected index. To see this, retain the individual coefficient
\[
K_{m,i}(P)
=g_P E_{\mu_\varnothing\otimes\mu_{A(P)}}(c_i-2)\ge0,
\qquad K_m=\sum_iK_{m,i}.
\tag{CS32}
\]
For \(P=(x,y,B)\) with the selected index at \(x\), ordered-pair switching gives
\[
K_{m,1}(x,y,B)
=G_{xy}g_B+
\sum_{a\in B}G_{x p_a}g_{(y,B\setminus\{a\})}
-g_{(x,y,B)}.
\]
The GKS inequality \(g_{(x,y,B)}\ge G_{xy}g_B\), followed by (CS8), yields
\[
\boxed{
K_{m,1}(x,y,B)
\le
\sum_{\substack{a,b\in B\\a\ne b}}
G_{x p_a}G_{y p_b}\,g_{B\setminus\{a,b\}}.
}
\tag{CS33}
\]
The right side is zero for the two-label sector. Repeated sites cause no change. This inequality holds for the original selected surplus coefficient, without replacing the selected current component by an independent one.

For \(L_b^I=\sum_{j\ne I}b(p_I,p_j)\), the complete-record numerator sums \(\sum_iK_{m,i}\sum_{j\ne i}b(p_i,p_j)\). Select the ordered pair \((i,j)\) before summing, giving \(m(m-1)/m!=1/(m-2)!\). Apply (CS33). The ordered double sum over the remaining labels contributes \(z^2\ell_x\ell_yM_f(z)\), exactly as in Section 4. Hence
\[
\boxed{
W_f(z)E_{\mathcal R_{f,z}}L_b^I
\le z^4M_f(z)C_b(f),
\qquad
E_{\mathcal R_{f,z}}L_b^I
\le\frac{z^4C_b(f)}{D_f(z)}.
}
\tag{CS34}
\]
There is no \(A_b(f)\) term because the selected occurrence itself has been included among the two removed indices. The proof sums every value of the actual selected index and never chooses a fresh uniformly distributed label.

Changing the complete source to \(g_N=b_Nw_{\sqrt2N}\) and the tilt to \(s=e^\theta z\) gives
\[
E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}L_R^I\right]
\le
\frac{s^4M_{g_N}(s)C_R(g_N)}{W_{f_N}(z)}.
\tag{CS35}
\]
Equations (CS18), (CS19) and (CS24) prove (CS5c). Unlike \(L_R\), the variable \(L_R^I\) can equal one, so its failure event is bounded by its first moment without a factor \(1/2\).

For \(R_N=N^\alpha\), (CS4) gives the large-scale weighted upper bound
\[
C_{Z,\theta,\alpha}
N^{3\alpha-9/4}\log(2+N).
\tag{CS36}
\]
Its logarithmic integral is finite whenever \(\alpha<3/4\). The explicit endpoint with logarithmic adjustment
\[
R_N=\frac{N^{3/4}}{\log(2+N)^\gamma},
\qquad\gamma>2/3,
\tag{CS37}
\]
also has a finite logarithmic integral, by the majorant
\(C_{Z,\theta,\gamma}\log(2+N)^{1-3\gamma}\).
The adaptive selected-occurrence radius
\[
R_N=\frac{N B_N^{1/3}}{\log(2+N)^\delta},
\qquad\delta>1/3,
\tag{CS38}
\]
gives the majorant \(C_{Z,\theta}\log(2+N)^{-3\delta}\), with no replacement of \(B_N\) by its lower bound. It diverges and is eventually smaller than \(N\).

Condition the complete law on \(\{L_{R_N}^I=0\}\). The exact weighted variation formula (CS27), with this failure event in place of \(\mathcal C_{R_N}\), proves a logarithmically integrable comparison for every bounded full-current record test and every fixed polynomial in the source cloud and order. It also permits the radial integrand replacement (CS28)--(CS29) at the larger selected-occurrence scales (CS36)--(CS38). The two-current surplus bias is retained under that conditioning. An existing IIC theorem for an unweighted odd-root current law cannot automatically be transferred through this nonlocal bias; no such transfer is asserted.

## 9. Scope and source record

The complete series and finite-to-critical passage were read in full in the retained even Taylor surplus proof, including ES2--ES9, ES13--ES20 and the actual variance factor in ES8. Its positive coefficient is the one used in (CS6)--(CS13). The complete full-source center proof, full-list Gaussian tail proof, and uniform four-label endpoint proof were read for the underlying probability space, the exact \(W=MD\) normalizer, the wider source with unchanged amplitude, and the previously established exponential bound.

The one-mark pairing argument was checked in the source-multiplicity proof at PT8--PT10; it is reproduced from switching in (CS8). The Gaussian estimates and their Fourier proof were read at PT26--PT29a and are derived in the form needed here in (CS19). The actual Gaussian square completion and all-index Poisson representation were checked in the Gaussian radius-memory proof, Section 2. The scalar Lee--Yang bound used in (CS20), (CS24) is the retained, fully written same-source bound in the complete surplus and tail proofs. No new higher signed cumulant theorem is imported.

The complete strict weighted radial-growth proof was read, including its native Binder consequence \(N^{3/4}\log(2+N)B_N\to\infty\). The susceptibility adoption review was read completely, including the critical all-scale denominator, its two-step limiting argument and extension to real scales. These are retained source results; the present manuscript does not claim a fresh complete rereading of every upstream primary paper or the older capacity proof.

The publication-time path/spectral review from batch 9 was read completely to identify the already established four-label crossed-pair separation mechanism and preserve its attribution. The new content is (CS10)--(CS16), the complete all-order weighted bound (CS3), the selected-occurrence improvement (CS32)--(CS38), and their complete-record and radial-integrand consequences. Root independently reconstructed the deletion algebra and suggested the shorter one-mark proof of (CS9); this is development collaboration, with the final full-document review recorded separately.

All input files belong to the unchanged own-unit snapshot at 838bf2522e1695c77efdb9f81b54dd37334822e6; root's batch-14 remote read checkpoint is 9996b6f663059cc14f1e9d1d6adf0dee2839449c. Exact full-file hashes and reading depths are preserved in the companion input record. No mathematical checker or scaling simulation was run for this analytic theorem.

Mesoscopic source collisions and complete-cloud tails can now be removed from the radial primitive with a summable error. The surviving centered radial expectation on separated configurations still has no proved sign, contraction, or convergent signed primitive. The fixed pure-power normalization, persistent non-Gaussian defect, full joint field law, final OS conjunction and Möbius covariance remain open.
