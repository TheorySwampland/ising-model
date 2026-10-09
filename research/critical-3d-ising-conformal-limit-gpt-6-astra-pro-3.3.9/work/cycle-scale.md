# Source-scale cycle density and a forest fluctuation compression

Unit: Ising 3.3.9. Batch 08. Author: cycle_scale. Date: 2026-10-09 UTC.
Read-only research intake: 3b9e1c32f0f16780ef15d6362e03fcaba241851e.
Status: complete draft for independent review.

## Result

Deleting edges of the original cubic graph until each connected component has only a bounded number of independent cycles cannot retain a positive fraction of the critical source variance. More strongly, any such deletion graph retaining a fixed positive fraction must still have order \(N^3\) independent cycles in every fixed macroscopic window strictly enclosing the prescribed source.

The principal estimate is a finite, source-weighted compression. Let \(H\) be a finite free ferromagnetic graph, let \(S\) be any vertex set for which \(F=H\setminus S\) is a forest, and let \(w\ge0\). Set
\[
a_s=w_s+\sum_{\substack{u\in F\\us\in E(H)}}
        \tanh J_{us}\sum_{x\in F}w_xG_F(u,x),\qquad s\in S.
\tag{CS1}
\]
The forest in this definition has its actual retained edges, zero field and free boundary. Its two-point function is the product of \(\tanh J_e\) on the unique path, or zero between different forest components. No wired or pinned two-point function is inserted into CS1.

Write \(M_w=\sum_{x\in H}w_x\sigma_x\), \(L_S=\sum_{s\in S}a_s\sigma_s\), and let \(\operatorname{Var}_{H,\mathbf b}\) use any finite real site-field vector \(\mathbf b\). Then
\[
\boxed{\quad
\operatorname{Var}_{H,\mathbf b}(M_w)
\le V_F(w)+\operatorname{Var}_{H,\mathbf b}(L_S).
\quad}
\tag{CS2}
\]
This holds at arbitrary real fields, including mixed signs. The term \(V_F(w)\) is still the zero-field free-forest variance. In particular,
\[
\boxed{\quad
V_H(w)\le V_F(w)+
       \sum_{s,t\in S}a_sa_tG_H(s,t).
\quad}
\tag{CS3}
\]
The proof uses exact one-dimensional contractions along a tree path, followed by finite FKG on the actual marginal of \(\sigma_S\). It does not assume that a general Ising graph's covariance at mixed-sign fields is bounded by its zero-field covariance.

The same argument gives an independent approximation at the original magnetic scale: conditional on the feedback spins, the remaining source fluctuation has normalized variance \(O_f(\chi_{\lceil N\rceil}^{-1})\). Thus the macroscopic retained magnetization is approximated by the generally nonlinear function \(E_H[M_w\mid\sigma_S]\), with a uniform real-pressure error and a locally uniform complex-generating-function error proved below. This observable has no asserted Lee--Yang property.

For the original fixed nonzero nonnegative compact smooth source \(w_N(x)=f(x/N)\), \(N\) real, and original infinite critical free variance \(V_N\), define
\[
q_{N,H}=\frac{V_H(w_N|_H)}{V_N},\qquad
\mathcal A_{N,H}(S)=\sum_{s\in S}a_s.
\]
Here \(H\) may be any finite nearest-neighbor subgraph of \(\mathbb Z^3\), with arbitrary outer size and retained couplings \(0\le J_e\le\beta_c\). In the literal edge-deletion case each retained positive coupling equals \(\beta_c\). If the graph does not contain the whole source support, its source is explicitly the displayed restriction; the original target remains \(f\).

For all sufficiently large real \(N\), uniformly in this entire class of \(H,S\),
\[
\boxed{\quad
0\le q_{N,H}\le
C_f\left\{\chi_{\lceil N\rceil}^{-1}
                 +\frac{\mathcal A_{N,H}(S)}{N^3}\right\},
\qquad
a_s\le C_f,\quad
\mathcal A_{N,H}(S)\le C_f|S|.
\quad}
\tag{CS4}
\]
The weighted form is essential: distant, source-free loops cannot compensate for a lack of loops near the source merely by increasing a global vertex or cycle count.

If \(\operatorname{supp}f\subset[-s,s]^3\), choose any fixed \(L>s\), and let
\[
B_N=\Lambda_{\lceil LN\rceil},\qquad
r_{\mathrm{loc}}(N,H)=
|E(H[B_N])|-|V(H[B_N])|+c(H[B_N]).
\]
The last quantity is the sum of the cycle ranks of the positive-coupling components; zero edges are removed, and the empty graph has rank zero. The notation \(H[B_N]\) means the induced subgraph of the already retained graph \(H\), not restoration of missing cubic bonds. Then
\[
\boxed{\quad
q_{N,H}\le C_f\left\{\chi_{\lceil N\rceil}^{-1}
+\frac{r_{\mathrm{loc}}(N,H)}{N^3}
+\mathcal T_\tau\!\left(
          \left\lfloor\tfrac12(L-s)N\right\rfloor\right)\right\},
\quad
\mathcal T_\tau(\ell)=
\sum_{\|z\|_1>\ell}\tau^{\|z\|_1},\quad
\tau=\tanh\beta_c<1 .
\quad}
\tag{CS5}
\]
Thus \(\mathcal T_\tau(\ell)\le C_\tau(\ell+1)^2\tau^\ell\). Since the already established original critical susceptibility diverges, a fixed \(q_{N,H}\ge q_0>0\) forces
\[
r_{\mathrm{loc}}(N,H)\ge c_{f,q_0}N^3
\tag{CS6}
\]
on every sufficiently large scale where that retention occurs. The cutoff may depend on \(L-s\). No fixed critical exponent or regular-scale subsequence is used.

This is a necessary geometric condition for the finite-graph route. It provides no positive fourth amplitude in a dense-cycle graph and no assertion that extensive cycle rank is sufficient. It does explain why the preceding uniform unicyclic current-overlap theorem cannot be turned into an original source-scale amplitude simply by deleting most cycles.

## 1. Finite tree contraction at arbitrary real fields

All graphs in the finite proof are finite and simple; zero couplings may be deleted. Site fields are arbitrary finite real numbers. On a tree, integrate the branches off an oriented path. If a path edge has coupling \(J\), the conditional expectation of the next spin given the previous one has the form
\[
E(\sigma_{\mathrm{next}}\mid\sigma_{\mathrm{prev}})
 =\tanh(b+J\sigma_{\mathrm{prev}})
 =A+B\sigma_{\mathrm{prev}},
\]
\[
0\le B=
\frac{\tanh(b+J)-\tanh(b-J)}2
=\frac{\sinh(2J)}{\cosh(2b)+\cosh(2J)}
\le\tanh J.
\tag{CS7}
\]
The effective field \(b\) is real and incorporates all remaining branches on that side; it need not be nonnegative. The path spins form an inhomogeneous Markov chain, so iteration gives
\[
0\le\operatorname{Cov}_{T,\mathbf b}(\sigma_x,\sigma_y)
=\operatorname{Var}_{T,\mathbf b}(\sigma_x)
       \prod_{e\in[x,y]}B_e
\le\prod_{e\in[x,y]}\tanh J_e=G_{T,0}(x,y).
\tag{CS8}
\]
For \(x=y\) the empty product is one and the assertion is the spin variance bound. Different tree components are independent. Thus, for a nonnegative source,
\[
\operatorname{Var}_{F,\mathbf b}\left(\sum_{x\in F}w_x\sigma_x\right)
\le V_F(w).
\tag{CS9}
\]
For signed weights the corresponding valid upper bound is \(V_F(|w|)\). The nonnegative convention is maintained in the rest of this manuscript.

There is also a uniform pin sensitivity. Attach a new leaf \(\lambda\) to \(u\in F\) with coupling \(J_{\lambda u}\), keep any other real fields and fixed boundary values, and compare conditional means when \(\sigma_\lambda=+1\) and \(-1\). The same path Markov calculation, starting at the leaf, gives
\[
\left|
E(\sigma_x\mid\sigma_\lambda=+1)
-E(\sigma_x\mid\sigma_\lambda=-1)
\right|
\le2\tanh J_{\lambda u}\,G_F(u,x).
\tag{CS10}
\]
The right side is zero if \(u,x\) are in different forest components. One may first give the added leaf any finite real field, for which both conditioning events have positive probability. That field cancels from the two conditional laws. This proves CS10 without an infinite-field limit.

## 2. Conditioning on a feedback set

Fix \(S\) with \(F=H\setminus S\) a forest. Conditional on \(\sigma_S=\eta\), the actual law on \(F\) has the same retained forest interactions and the real fields
\[
b_u+\sum_{\substack{s\in S\\us\in E(H)}}J_{us}\eta_s .
\tag{CS11}
\]
It is therefore covered by CS9 for every \(\eta\). Let
\[
g_{\mathbf b}(\eta)=E_{H,\mathbf b}(M_w\mid\sigma_S=\eta).
\]
For any two configurations differing only at \(s\in S\),
\[
|g_{\mathbf b}(\eta^{s,+})-g_{\mathbf b}(\eta^{s,-})|
\le2a_s .
\tag{CS12}
\]
Indeed the direct source at \(s\) changes by \(2w_s\). In the forest, temporarily replace the occurrences of this same boundary pin on its incident edges by separate fixed leaf spins. Both endpoint assignments, with all those leaves equal, are the original conditional laws. Change the separate leaves one at a time. Each intermediate model is the same forest with real fields and fixed leaves, so CS10 applies independently of the other assignments. Multiply by \(w_x\), sum over \(x\in F\), and then sum over the incident edges. This gives exactly CS1 and CS12. The intermediate leaf models are only a proof of sensitivity; their laws are not used as a replacement for the actual marginal on \(S\).

Put \(\ell(\eta)=\sum_{s\in S}a_s\eta_s\). Inequality CS12 says that both \(\ell+g_{\mathbf b}\) and \(\ell-g_{\mathbf b}\) are coordinatewise nondecreasing. The finite ferromagnetic Ising measure at arbitrary real fields satisfies FKG, and its marginal on \(S\) inherits positive association. Therefore
\[
0\le\operatorname{Cov}_{H,\mathbf b}
       (\ell-g_{\mathbf b},\ell+g_{\mathbf b})
=\operatorname{Var}_{H,\mathbf b}(\ell)
       -\operatorname{Var}_{H,\mathbf b}(g_{\mathbf b}).
\tag{CS13}
\]
No equality of the two covariances with the first and second arguments reversed is missing: they cancel exactly by symmetry of covariance.

The variance decomposition and CS9 now give
\[
\begin{split}
\operatorname{Var}_{H,\mathbf b}(M_w)
&=E_{H,\mathbf b}\operatorname{Var}(M_w\mid\sigma_S)
       +\operatorname{Var}_{H,\mathbf b}(g_{\mathbf b})\\
&\le V_F(w)+\operatorname{Var}_{H,\mathbf b}(\ell),
\end{split}
\]
proving CS2. At zero field every spin mean is zero and CS3 follows. For \(S=\varnothing\) this is the forest estimate, with an empty second term. For \(S=V(H)\), \(F\) is empty and \(a=w\), so CS2 is equality. A zero source gives zero throughout.

One can also keep the full real-pressure form. At zero field, \(g_0\) is odd under \(\eta\mapsto-\eta\), and CS12 gives \(|g_0(\eta)|\le A\), where \(A=\sum_s a_s\): compare \(\eta\) to \(-\eta\) by changing coordinates successively. Conditional forest susceptibility along any additional real source field is bounded by \(V_F(w)\), by CS9. Twice integrating that bound at fixed \(\eta\) gives
\[
\log E_H(e^{hM_w}\mid\sigma_S=\eta)
\le h g_0(\eta)+\tfrac12h^2V_F(w).
\]
Since \(g_0\) has a symmetric law,
\[
\boxed{\quad
\log E_H e^{hM_w}
\le\tfrac12h^2V_F(w)+\log E_H e^{h g_0(\sigma_S)}
\le\tfrac12h^2V_F(w)+\log\cosh(hA),
\qquad h\in\mathbb R .
\quad}
\tag{CS14}
\]
This is an actual Gibbs-pressure bound. It does not tilt a frozen zero-field FK partition, nor provide a lower nonlinear response.

The comparison with the same conditional mean can be sharpened to a two-sided statement. Conditional Jensen supplies the other direction, while conditional variance decomposition gives
\[
\boxed{\quad
E_H(M_w-g_0(\sigma_S))^2\le V_F(w),\qquad
0\le\log E_He^{hM_w}-\log E_He^{h g_0(\sigma_S)}
\le\tfrac12h^2V_F(w).
\quad}
\tag{CS14a}
\]
The function \(g_0\) is kept fixed, and both expectations use the same zero-field marginal of \(\sigma_S\). More explicitly, at each fixed \(\eta\) the conditional centered variable \(M_w-g_0(\eta)\) has mean zero and susceptibility bounded by \(V_F(w)\) at every additional real source field, by CS9. Its conditional moment-generating function therefore lies between one and \(\exp(h^2V_F(w)/2)\). Multiplication by \(\exp(hg_0(\eta))\) and integration proves the pressure bracket. It is not an integration under an independently chosen law of boundary spins.

## 3. Cubic embedding and an exponentially local source weight

From this section onward \(H\) is a finite nearest-neighbor subgraph of \(\mathbb Z^3\) with \(0\le J_e\le\beta_c\). The finite constant \(\tau=\tanh\beta_c\) belongs to \((0,1)\); no numerical value of \(\beta_c\) is used. Let
\[
k(z)=\tau^{\|z\|_1},\qquad
K_\tau=\sum_{z\in\mathbb Z^3}k(z)
=\left(\frac{1+\tau}{1-\tau}\right)^3.
\tag{CS15}
\]
Every forest path has at least the ambient \(\ell^1\) distance. Consequently
\[
G_F(x,y)\le k(x-y),\qquad
V_F(w)\le K_\tau\sum_xw_x^2 .
\tag{CS16}
\]
The latter follows by \(2w_xw_y\le w_x^2+w_y^2\), or the convolution norm bound.

Extend \(w\) by zero off \(H\). Since a cubic vertex has at most six neighbors, CS1 and the triangle inequality give the pointwise envelope
\[
\boxed{\quad
0\le a_s\le7(k*w)(s),\qquad s\in S.
\quad}
\tag{CS17}
\]
For an incident edge \(su\), its contribution from \(x\) is at most
\(\tau^{1+\|u-x\|_1}w_x\le\tau^{\|s-x\|_1}w_x\).
The extra unit in the constant covers \(w_s\), and the sum over at most six incident edges covers the remaining terms. Thus
\[
\|a\mathbf1_S\|_\infty\le7K_\tau\|w\|_\infty,\qquad
\sum_s a_s\le7K_\tau\sum_xw_x,\qquad
\sum_s a_s^2\le49K_\tau^2\sum_xw_x^2 .
\tag{CS18}
\]
These estimates do not require \(S\) or the outer graph to lie in a source-scale box.

For any finite set \(D\) containing the support of \(w\), write
\(D^{+\ell}=\{s:\operatorname{dist}_1(s,D)\le\ell\}\).
Then
\[
\boxed{\quad
\sum_{s\in S}a_s
\le7K_\tau\|w\|_\infty\,|S\cap D^{+\ell}|
+7\left(\sum_xw_x\right)\mathcal T_\tau(\ell).
\quad}
\tag{CS19}
\]
The outside contribution follows by reversing the nonnegative sum in CS17: for each source site \(x\in D\), every \(s\notin D^{+\ell}\) obeys \(\|s-x\|_1>\ell\). The \(\ell^1\) shell has \(O((j+1)^2)\) vertices at distance \(j\), which proves the displayed exponential tail after summation. This remains valid when \(S\) contains every vertex outside a chosen window, regardless of the number of those vertices.

## 4. Whole-space row control and the original variance scale

Only already adopted exact-model second-order inputs are used here:
\[
V_N\asymp_f N^3\chi_n,\qquad
\chi_m/m^2\le C_{\mathrm{IR}}\chi_n/n^2
\quad(m\ge n\ge1),\qquad n=\lceil N\rceil .
\tag{CS20}
\]
These are [boundary-scale.md](boundary-scale.md), BS16 and BS18, for the prescribed infinite critical free state and each fixed nonzero nonnegative \(f\in C_c^\infty\). They are valid on all sufficiently large real \(N\). Critical \(\chi_n\to\infty\) is an already established input of [magnetic-scale.md](magnetic-scale.md), equation (5); no new lower exponent is required below.

The following whole-space row argument was supplied independently by this batch's multi_terminal branch and reconstructed here. It improves the source-window qualification in FS32 of [field-scale-07.md](field-scale-07.md). Let \(B=\Lambda_r\), \(r\ge1\) integer. For all \(y\),
\[
\mathbf1_B(y)\le(r+1)^{-3}(\mathbf1_B*\mathbf1_B)(y).
\]
Inside \(B\), each of the three interval overlaps has at least \(r+1\) sites; outside, only the nonnegative right side is relevant. If \(G\) is the original translation-invariant two-point function, positivity and Cauchy--Schwarz give
\[
\begin{split}
\sum_{y\in B}G(z-y)
&\le(r+1)^{-3}\sum_{u,v\in B}G(z-u-v)\\
&=(r+1)^{-3}\operatorname{Cov}(M_B,M_{z+B})\\
&\le(r+1)^{-3}\operatorname{Var}(M_B)
\le8\chi_{2r}.
\end{split}
\tag{CS21}
\]
The equality uses the symmetry of \(B\); all block variables are finite local observables in the specified state. Translation invariance follows, as usual, by the cofinal free-volume prescription. Taking \(r\) a fixed multiple of \(\lceil N\rceil\) enclosing the source, and using the fixed-ratio consequence of CS20, proves
\[
\boxed{\quad
\sup_{z\in\mathbb Z^3}
F_N^\infty(z):=
\sup_z\sum_xf(x/N)G(z-x)
\le C_f\chi_n .
\quad}
\tag{CS22}
\]
There is no restriction on the position of \(z\).

For \(H\) as in the result, extend the retained source \(w=w_N|_H\) by zero. Ordinary ferromagnetic comparison, first inside finite free boxes and then by fixed-source exhaustion, gives \(G_H(s,t)\le G(s-t)\) and \(v_H\le V_N\). Combining CS17, CS22 and the summability of \(k\),
\[
\sup_z\sum_{s\in S}a_sG(z-s)
\le7\sup_z (k*F_N^\infty)(z)
\le C_f\chi_n .
\tag{CS23}
\]
Thus CS3 and CS16 imply
\[
v_H\le C_fN^3+C_f\chi_n\mathcal A_{N,H}(S).
\tag{CS24}
\]
The elementary bound \(\sum_x w_N(x)^2\le C_fN^3\) uses compact support and boundedness and holds for all real \(N\ge1\). Dividing by the lower variance in CS20 proves CS4. Source restriction and vanishing source components cause no change: a zero retained source has \(q=0\), and no own-variance normalization is taken.

There is also a scale approximation which does not require the retained variance to be small. Put
\[
X=M_{w_N|_H}/\sqrt{V_N},\qquad
Y=g_0(\sigma_S)/\sqrt{V_N}.
\]
Equations CS14a, CS16 and CS20 give, uniformly in the finite outer graph and feedback set,
\[
\boxed{\quad
E_H(X-Y)^2\le C_f/\chi_n,\qquad
0\le\log E_He^{tX}-\log E_He^{tY}
\le C_f t^2/\chi_n,\qquad t\in\mathbb R .
\quad}
\tag{CS24a}
\]
The finite positive-source Gaussian bound gives \(Ee^{uX}\le e^{q_{N,H}u^2/2}\), and conditional Jensen gives the same bound for \(Y=E(X\mid\sigma_S)\). For \(z\in\mathbb C\), the integral formula for the difference of exponentials, Cauchy--Schwarz, and Hölder then give
\[
\begin{split}
|Ee^{zX}-Ee^{zY}|
&\le |z|\,\|X-Y\|_2
 \int_0^1
 \left(Ee^{2\operatorname{Re}z\,(\theta X+(1-\theta)Y)}\right)^{1/2}
 d\theta\\
&\le |z|\,\|X-Y\|_2
                  e^{q_{N,H}(\operatorname{Re}z)^2}.
\end{split}
\]
Since \(q_{N,H}\le1\), this proves
\[
\boxed{\quad
|Ee^{zX}-Ee^{zY}|
\le\frac{C_f|z|e^{(\operatorname{Re}z)^2}}{\sqrt{\chi_n}}.
\quad}
\tag{CS24b}
\]
This approximates the source fluctuation by a nonlinear observable of the actual feedback-spin marginal. It does not identify \(Y\) with a linear magnetic source, establish any Lee--Yang theorem for \(Y\), or replace the actual field-dependent conditional mean in CS31 by \(g_0\). The pressure bracket alone is not differentiated to assert a response bracket.

The source-local version, obtained by putting \(D=D_N:=\{x:w_N(x)>0\}\) in CS19, is
\[
\boxed{\quad
q_{N,H}\le C_f\left\{\chi_n^{-1}
+\frac{|S\cap D_N^{+\ell}|}{N^3}
+\mathcal T_\tau(\ell)\right\},\qquad \ell\ge0\ \hbox{integer}.
\quad}
\tag{CS25}
\]
For any fixed retention \(q_0>0\), first choose a fixed lattice distance \(\ell\) making the last term smaller than \(q_0/4\), and then take \(N\) large so that the first is smaller than \(q_0/4\). Every feedback set must then contain at least \(c_{f,q_0}N^3\) vertices within that fixed distance of the actual source support, on each retained scale. This does not assume any regularity of the geometric boundary of \(\{f>0\}\).

## 5. Local cycle rank, component rank and the original norm

For a finite graph \(J\), remove its zero edges and define
\[
r(J)=|E(J)|-|V(J)|+c(J).
\tag{CS26}
\]
Isolated vertices count as components, so they contribute zero. In each component choose a spanning tree. There are precisely \(r(J)\) remaining edges. Choose one endpoint of each remaining edge and let \(S_J\) be their union. Then \(|S_J|\le r(J)\), and \(J\setminus S_J\) is a forest, since every non-tree edge has been removed. This argument is deterministic and uses no probability or source assumptions.

Applying CS4 to this feedback set gives
\[
q_{N,H}\le C_f\{\chi_n^{-1}+r(H)/N^3\}.
\tag{CS27}
\]
Counting distant cycles would make this bound weak. To obtain the genuinely local statement, let \(B_N=\Lambda_{\lceil LN\rceil}\), \(L>s\), and choose a feedback set \(S_{\mathrm{in}}\) of \(H[B_N]\) with
\(|S_{\mathrm{in}}|\le r_{\mathrm{loc}}(N,H)\). Take
\[
S=S_{\mathrm{in}}\cup(V(H)\setminus B_N).
\]
Its complement is exactly \(H[B_N]\setminus S_{\mathrm{in}}\), a forest. Vertices outside \(B_N\) are at least \((L-s)N\) in \(\ell^\infty\), hence also \(\ell^1\), distance from every source site, up to harmless integer rounding. Use CS18 for \(S_{\mathrm{in}}\) and CS17 for the remaining sum:
\[
\mathcal A_{N,H}(S)
\le C_f r_{\mathrm{loc}}(N,H)
+C_fN^3\mathcal T_\tau
       \left(\left\lfloor\tfrac12(L-s)N\right\rfloor\right)
\tag{CS28}
\]
for all sufficiently large real \(N\). CS4 proves CS5, and the two error terms tending to zero prove CS6. The construction remains valid when the outer graph is much larger than \(N\), nonrectangular, or disconnected. No source-scale and outer-volume limits are interchanged.

There is a separate useful estimate for graphs with small rank in every component. Let \(H_j\) be the positive-coupling components, \(r_j=r(H_j)\), and choose \(S_j\) as above. Apply CS3 componentwise. Since \(G_{H_j}\le1\),
\[
\sum_{s,t\in S_j}a_sa_tG_{H_j}(s,t)
\le|S_j|\sum_{s\in S_j}a_s^2
\le49K_\tau^2r_j\sum_{x\in H_j}w_x^2 .
\]
Consequently
\[
\boxed{\quad
V_H(w)\le C_\tau\sum_j(1+r_j)\sum_{x\in H_j}w_x^2,
\qquad
q_{N,H}\le\frac{C_f(1+r_*)}{\chi_n},
\quad r_*=\max_{j:\,w|_{H_j}\ne0}r_j .
\quad}
\tag{CS29}
\]
If the retained source is zero, take \(q=0\) instead of a maximum over an empty family. The first estimate does not require the original critical two-point function; it holds for every finite cubic subgraph with couplings at most \(\beta_c\).

In particular, the entire class covered by the preceding unicyclic overlap theorem, including arbitrarily many disconnected unicyclic components and arbitrary attached trees, has
\[
q_{N,H}\le C_f/\chi_n\longrightarrow0.
\tag{CS30}
\]
The number of graph components does not appear. Graphs with growing component rank are covered quantitatively by CS29, while CS5 imposes the stronger extensive local rank condition on any putative positive-retention sequence.

## 6. Actual magnetic response and failure of a low-cycle certificate

The finite-field statement CS2 itself gives, in the actual source tilt \(h w\),
\[
\boxed{\quad
\frac{d^2}{dh^2}\log E_H e^{hM_w}
\le V_F(w)+
 \sum_{s,t\in S}a_sa_t
       \operatorname{Cov}_{H,h w}(\sigma_s,\sigma_t),
\qquad h\in\mathbb R .
\quad}
\tag{CS31}
\]
The coefficients \(a_s\) are those of the fixed, zero-field forest in CS1, and do not change as the physical field changes. This is a covariance of the actual marginal on the feedback set at the actual source field. It must not be replaced by independent spins, a frozen FK partition, or a zero-field zero-order claim.

Keep the original variance \(V_N\), and define the finite retained source in that normalization:
\[
\widetilde X_{N,H}=M_{w_N|_H}/\sqrt{V_N},\qquad
\widetilde L_{N,H}(z)=E_H e^{z\widetilde X_{N,H}},\qquad
\widetilde m_{N,H}(t)=\frac{d}{dt}\log\widetilde L_{N,H}(t).
\]
At a real normalized field \(t\), the site coefficient is exactly
\(t f(x/N)/\sqrt{V_N}\) on \(H\); it is not the retained graph's own-variance normalization. Finite GHS, or the already adopted positive-source Lee--Yang product, gives
\[
0\le\widetilde m_{N,H}(t)\le q_{N,H}t,\qquad
0\le\widetilde m'_{N,H}(t)\le q_{N,H}
\quad(t\ge0),
\]
\[
\boxed{\quad
|\widetilde L_{N,H}(z)-1|
\le e^{q_{N,H}|z|^2/2}-1,\qquad z\in\mathbb C .
\quad}
\tag{CS32}
\]
For the last inequality, spin symmetry removes odd terms, the absolute value of the remaining series is at most \(\widetilde L_{N,H}(|z|)-1\), and the real Gaussian upper bound has variance \(q_{N,H}\). Thus whenever the proved geometric bounds force \(q_{N,H}\to0\), this retained law collapses to zero in the original normalization, and its entire generating functions converge locally uniformly to one.

For a nonzero retained source, let \(K_H=-\kappa_4(M_w)/v_H^2\) use its own variance and let \(\rho_{1,H}>0\) be its first raw magnetic zero. The established finite positive-source bounds give \(0\le K_H\le2\), and the Lee--Yang inverse-square sum in the original normalization is \(q_{N,H}/2\). Hence
\[
\boxed{\quad
0\le\frac{-\kappa_4(M_w)}{V_N^2}
=q_{N,H}^{\,2}K_H\le2q_{N,H}^{\,2},
\qquad
\sqrt{V_N}\,\rho_{1,H}\ge\sqrt{2/q_{N,H}} .
\quad}
\tag{CS33}
\]
The zero-source case has generating function one, no zeros, and vanishing raw fourth deficit. CS33 places a direct restriction on certificates transferred by [fourth-order-transfer.md](fourth-order-transfer.md): a low-cycle retained graph may have a positive fourth deficit in its own normalization, but its available unnormalized deficit divided by the original \(V_N^2\) tends to zero. The statement bounds the actual retained graph deficit in that original normalization. It does not upper-bound the original graph deficit.

In particular a uniform positive transferred fourth certificate, or a bounded first zero in the original normalization, must satisfy the local cycle requirement CS6. A zero bound in the retained graph's own normalization still requires the explicitly displayed variance retention.

## 7. The initial cycle-space count and its limitation

The initial proposed estimate is correct but substantially weaker. In a connected finite positive-coupling graph of cycle rank \(r\), the \(\mathbb F_2\) even-subgraph space has dimension \(r\). For distinct connected vertices \(x,y\), the subgraphs with odd boundary \(\{x,y\}\) form one affine translate and number exactly \(2^r\). Every such subgraph contains an \(x\)-to-\(y\) path. The finite high-temperature expansion and its denominator at least one therefore give
\[
G_H(x,y)
=\frac{\sum_{\partial A=\{x,y\}}\prod_{e\in A}\tanh J_e}
       {\sum_{\partial A=\varnothing}\prod_{e\in A}\tanh J_e}
\le\min\{1,2^r\tau^{\|x-y\|_1}\}.
\tag{CS34}
\]
For \(x=y\), \(G=1\); for different components, \(G=0\). The rank in CS34 is the rank of the common component, because other components' expansion factors cancel.

Put \(R=\lceil r\log2/|\log\tau|\rceil\). Summing CS34 over the lattice ball of radius \(R\), then its exponentially decaying tail, gives
\[
\sum_yG_H(x,y)\le C_\tau(r+1)^3.
\tag{CS35}
\]
This answers the count's correctness question. It does not distinguish the many source-independent loops that may be far away, and discards the conditional forest structure. CS29 replaces its cubic dependence by a linear dependence for the source quadratic form, and CS4--CS6 use the original ambient covariance and the weighted feedback set to obtain the extensive local rank requirement. No inference of a positive nonlinear amplitude from \(2^r\) is made.

## 8. Source, verification and remaining gap

The repository guide and this unit's ENTRY, full problem and input README were read completely. The predecessor [cycle-response.md](cycle-response.md) was read through its finite-core and limitation sections; [field-scale-07.md](field-scale-07.md) and the finite-order and original-source transfer statements of [fourth-order-transfer.md](fourth-order-transfer.md) were read with their proofs. CS30 concerns the actual graph class of CY1, and CS33 concerns the actual variance factor in FT8 and FT24. No fourth-cumulant monotonicity theorem is needed to prove CS1--CS32.

The only original-model scale interfaces used in the main estimate are the already reviewed BS16--BS18 and the established divergence of the prescribed critical susceptibility. The full baseline susceptibility-bound manuscript was also read to check which susceptibility it controls; only its already adopted critical divergence is needed, and no additional exponent or near-critical statement is imported. Its Duminil-Copin--Panis, MMS and infrared ancestry was not newly re-audited for this proof.

The whole-space positive-block convolution argument in CS21--CS22 is credited to this batch's multi_terminal branch. The weaker route using a cardinality rearrangement from MMS was independently considered but is unnecessary to the main theorem and is not adopted as an additional input here. A targeted public search for a Simon--Lieb source produced pointers only; no new external theorem was adopted from that search. The conditional tree proof makes such an additional interface unnecessary.

All new estimates are analytic finite statements. No old checker, simulation, fitted exponent or small-volume enumeration was rerun. Important proof boundaries are retained:

* Conditioning on \(S\) creates mixed boundary fields, which are permitted by the exact tree calculation. The argument does not extend the same covariance bound to arbitrary loopy mixed-field graphs.
* The coefficients \(a_s\) retain the source and actual free forest after deleting \(S\). Their upper envelopes are comparisons, not substituted physical sources in the target model.
* The local rank excludes zero edges, includes disconnected components correctly, and is counted in the already retained graph. Arbitrarily many remote outer edges are paid by an explicit exponentially small source-distance term.
* Extensive local cycle rank is necessary, not sufficient. Dense unicyclic components still obey CS30; clustered cycles, transverse communication, source potential and genuinely collective responses require further estimates.
* No original positive fourth amplitude, fixed pure-power normalization, full real-mesh law, all Schwartz mixed moment limit, OS/clustering completion, smooth separated kernel or complete Möbius covariance follows.

The next meaningful graph reduction must preserve an extensive family of local cycles, or control a many-terminal response without reducing the source-carrying region to a low-cycle forest extension. CS2 and CS31 give a finite conditional interface in which that remaining collective fluctuation can be studied.
