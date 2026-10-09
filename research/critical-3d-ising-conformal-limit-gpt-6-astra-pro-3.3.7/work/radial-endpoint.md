# A uniform local effective interaction at the radial Ising endpoint

Unit **Ising 3.3.7**, batch **007**. Date **2026-10-09 UTC**. Author: **radial_endpoint007**. Complete manuscript for nonauthor review. The original non-Gaussian conformal-limit problem remains **OPEN**.

The fixed-graph Laplace calculation GC41 identified a first range-two correction to the hard radial endpoint. Its error was not uniform in the containing volume. This note proves a different estimate: the **local log-odds** of the sign marginal agree with the explicit effective Ising interaction through order \(t^{-1}\), with an \(O(t^{-2})\) error uniform in every finite containing graph and every complete sign pattern. The proof uses one-site radial integration by parts and bounded-degree moment estimates; it does not expand a partition function with an error proportional to an unbounded total volume.

At the actual nearest-neighbor critical couplings, this improves the fixed-cylinder return estimate from \(C|\Lambda|t^{-1/2}\) to \(C|\Lambda|t^{-1}\). Its order is locally sharp: a distance-two spin changes a one-site log-odds by \(2\beta_c^2/t+O(t^{-2})\) in an axial example. Bounded diagonal tuning and an order-\(t^{-1}\) change of nearest-neighbor couplings cannot remove this dependence. An actual finite-support softening of the original critical state also realizes the correction as a genuine local response, with its temperature component and lattice-Laplacian-square component separated exactly.

## 1. The radial family and uniform statement

Let \(V\) be any finite set and \(K_{xy}=K_{yx}\in\mathbb R\), \(K_{xx}=0\), with
\[
 \sup_x\sum_y|K_{xy}|\le B,
 \qquad |d_x|\le D.
\]
The entries are deterministic and may depend on \(t\); only these bounds will be used. For sufficiently large \(t\), depending on \(B,D\) only, define on \((0,\infty)^V\)
\[
 d\pi_{t,K,d}(r)=Z_{t,K,d}^{-1}
 \prod_x r_x^t
 \exp\left[-\frac12\sum_x(t+d_x)r_x^2
                 +\sum_{\{x,y\}}K_{xy}r_xr_y\right]dr.
 \tag{RE1}
\]
All edge sums are over unordered pairs. For example, \(t\ge T:=4(B+D+1)\) suffices for all estimates below after enlarging constants. Then \(q_x=t+d_x\ge t/2\), and the quadratic form is bounded below by \((t-D-B)|r|^2\). Thus every finite polynomial moment exists, and all normalized derivatives in individual edge coefficients used below are legitimate. No lower bound on an original unpinned Gaussian spectral gap is required.

Write
\[
 \delta_x=r_x-1,\qquad s_x=\sum_yK_{xy}.
\]
For every fixed \(1\le p<\infty\), constants below depend only on \(p,B,D\). They are independent of \(V,t,K,d\) within the stated class. The following expansions hold:
\[
 \begin{split}
 &\|r_x\|_p\le C_p,\qquad \|\delta_x\|_p\le C_p t^{-1/2},\\
 &E\delta_x=\frac{1-2d_x+2s_x}{4t}+O(t^{-2}),\\
 &E\delta_x^2=\frac1{2t}+O(t^{-2}),\qquad E\delta_x^3=O(t^{-2}),\\
 &E[\delta_x\delta_y]=O(t^{-2})\quad(x\ne y).
 \end{split}
 \tag{RE2}
\]
In particular, for every distinct pair, whether or not it is an edge,
\[
 \boxed{
 E[r_xr_y]
 =1+\frac{1-d_x-d_y+s_x+s_y}{2t}+O(t^{-2}).}
 \tag{RE3}
\]
All the \(O\)-constants in RE2–RE3 are uniform in a **complete sign conditioning** of the applications below. Signed intermediate \(K\) are deliberately included because they occur while changing a spin.

### 1.1 Mode-centered one-dimensional moment bounds

Condition on every radius except \(r_x\). Its conditional potential is
\[
 V_h(r)=\frac q2r^2-hr-t\log r,
 \quad q=t+d_x,
 \quad h=h_x:=\sum_yK_{xy}r_y.
\]
It has a unique mode \(r_0>0\), with \(V'_h(r_0)=0\), and \(V''_h(r)\ge q\). Since \(V'_h(1)=d_x-h\), monotonicity gives
\[
 |r_0-1|\le q^{-1}|d_x-h|.
 \tag{RE4}
\]
For each integer \(k\ge1\), integration by parts with \((r-r_0)^{2k-1}\) gives
\[
 qE_h|R-r_0|^{2k}
 \le E_h[(R-r_0)^{2k-1}V'_h(R)]
 =(2k-1)E_h|R-r_0|^{2k-2}.
\]
The inequality uses the pointwise bound
\((r-r_0)V'_h(r)\ge q(r-r_0)^2\). Boundary terms vanish: \(r^t\to0\) at zero for \(t>0\), and the Gaussian tail controls infinity. Induction proves
\[
 E_h|R-r_0|^{2k}\le(2k-1)!!\,q^{-k}.
 \tag{RE5}
\]
This estimate is uniform even when the conditional field \(h\) is large or negative.

For an even \(p\), put \(M_p=\max_x\|r_x\|_p\), finite before any uniform estimate. RE4–RE5 and conditional Minkowski give
\[
 M_p\le1+C_pq_{\min}^{-1/2}
              +q_{\min}^{-1}(D+BM_p).
\]
Here \(B/q_{\min}\le1/2\). Solving bounds \(M_p\) uniformly; repeating the same estimate for \(r_x-1\) proves the first line of RE2. General fixed \(p\) follows by increasing to an even integer. In particular \(\|h_x\|_p\le BM_p\) is uniform. None of these arguments conditions on a typical sign pattern or discards a rare set.

### 1.2 A conditional mean estimate and three polynomial identities

For the same one-site law, integration by parts gives \(E_hV'_h(R)=0\) and \(\operatorname{Cov}_h(R,V'_h(R))=1\). The two-copy covariance identity and \(V''_h\ge q\) imply
\[
 \operatorname{Var}_hR\le q^{-1},
 \qquad \frac{d}{dh}E_hR=\operatorname{Var}_hR\le q^{-1}.
 \tag{RE6}
\]
Only integrability of \(V'_h\) and \(RV'_h\) is needed. It holds for the positive \(t\) used here; no square-integrability of \(1/R\) is assumed.

Let \(\bar\delta_x=E[\delta_x\mid(r_y)_{y\ne x}]\), and use bars similarly for other conditional moments. The conditional integration-by-parts identity with test \(r\) is exactly
\[
 2q_x\bar\delta_x
 =1-d_x+h_x+h_x\bar\delta_x-q_x\overline{\delta_x^2}.
 \tag{RE7}
\]
Conditional Jensen and the already proved fourth moments give
\[
 \|h_x\bar\delta_x\|_2
 \le\|h_x\delta_x\|_2
 \le\|h_x\|_4\|\delta_x\|_4=O(t^{-1/2}),
 \qquad
 \|\overline{\delta_x^2}\|_2\le\|\delta_x\|_4^2=O(t^{-1}).
\]
Divide RE7 by \(2q_x\). It follows that
\[
 \|\bar\delta_x\|_2=O(t^{-1}),
 \qquad m_x:=E\delta_x=O(t^{-1}).
 \tag{RE8}
\]

Write \(v_x=E\delta_x^2\), \(w_x=E\delta_x^3\), and \(z_x=E\delta_x^4\). The tests \(r\), \(r(r-1)\), and \(r(r-1)^2\), respectively, yield the following **exact** unconditional identities:
\[
 \begin{split}
 2q_xm_x&=1-d_x+Eh_x+E(h_x\delta_x)-q_xv_x,\\
 1+2m_x&=d_xm_x+2q_xv_x+q_xw_x
                         -E(h_x\delta_x)-E(h_x\delta_x^2),\\
 2m_x+3v_x&=d_xv_x+2q_xw_x+q_xz_x
                         -E(h_x\delta_x^2)-E(h_x\delta_x^3).
 \end{split}
 \tag{RE9}
\]
These involve only nonnegative powers of radii; they create no inverse-moment remainder near zero.

The rough second moments and RE8 imply
\[
 E(h_x\delta_x)
 =s_xm_x+\sum_yK_{xy}E(\delta_y\delta_x)=O(t^{-1}).
\]
Also \(E|h_x\delta_x^2|=O(t^{-1})\), \(E|h_x\delta_x^3|=O(t^{-3/2})\), and \(z_x=O(t^{-2})\), by Hölder and the fourth moments. The last line of RE9 therefore gives \(w_x=O(t^{-2})\). The second then gives \(v_x=(2t)^{-1}+O(t^{-2})\). Finally,
\(Eh_x=s_x+\sum_yK_{xy}m_y=s_x+O(t^{-1})\), so the first line gives
\[
 m_x=\frac{1-2d_x+2s_x}{4t}+O(t^{-2}).
\]
This proves all the one-site expansions in RE2.

### 1.3 Distinct-site products

For the one-dimensional conditional family, set
\(a_x(h)=E_h(R-1)\). When \(h=s_x\), both \(h\) and \(d_x\) are uniformly bounded. RE4–RE5 give \(E_{s_x}(R-1)^2=O(t^{-1})\), and RE7, now with constant field \(s_x\), gives
\[
 a_x(s_x)=O(t^{-1}).
\]
The denominator \(2q_x-s_x\) in this last step is bounded below by a fixed multiple of \(t\). By RE6,
\[
 \|a_x(h_x)-a_x(s_x)\|_2
 \le q_x^{-1}\|h_x-s_x\|_2
 \le q_x^{-1}\sum_y|K_{xy}|\|\delta_y\|_2
 =O(t^{-3/2}).
 \tag{RE10}
\]
For \(y\ne x\), \(\delta_y\) is measurable in the conditioning. Hence
\[
 E(\delta_x\delta_y)
 =a_x(s_x)m_y
   +E[(a_x(h_x)-a_x(s_x))\delta_y]=O(t^{-2}).
\]
Together with the means, this proves RE3. Notice the use of a deterministic center \(s_x\) in the conditional mean: a crude product of the two \(L^2\) radius errors would give only \(O(t^{-1})\), which would lose the leading effective interaction.

## 2. A local primitive for the radial edge response

Define
\[
 \mathcal A(K,d)=\frac14\sum_x
       [s_x^2+(1-2d_x)s_x],\qquad s_x=\sum_yK_{xy}.
 \tag{RE11}
\]
Its edge derivative is exactly
\[
 \partial_{K_{xy}}\mathcal A
 =\frac{1-d_x-d_y+s_x+s_y}{2}.
\]
Differentiating the finite radial partition function gives
\(\partial_{K_{xy}}\log Z_{t,K,d}=E[r_xr_y]\). Let \(K,K'\) have the same edge set and both satisfy the row bound, and keep \(d\) fixed along their straight interpolation. The row bound also holds on the interpolation. Integrating RE3 proves
\[
 \boxed{
 \left|\log\frac{Z_{t,K',d}}{Z_{t,K,d}}
       -\sum_{\{x,y\}}(K'_{xy}-K_{xy})
       -\frac{\mathcal A(K',d)-\mathcal A(K,d)}t\right|
 \le \frac{C_{B,D}}{t^2}
               \sum_{\{x,y\}}|K'_{xy}-K_{xy}|.}
 \tag{RE12}
\]
This is the central uniform estimate. It pays for the **edges actually changed**, even when the containing graph is much larger. It does not assert an absolute expansion of \(\log Z\) with a volume-independent error.

## 3. Uniform sign kernels and the explicit effective Ising law

Let now \(J_{xy}=J_{yx}\ge0\), \(J_{xx}=0\), \(\sup_x\sum_yJ_{xy}\le B\). Consider the finite continuous-spin law
\[
 d\nu_{t,V}(\phi)\propto
 \prod_x|\phi_x|^t
 \exp\left[-\frac12\sum_x(t+d_x)\phi_x^2
                       +\sum_{\{x,y\}}J_{xy}\phi_x\phi_y\right]d\phi.
 \tag{RE13}
\]
It is defined for all sufficiently large \(t\), regardless of whether its unpinned quadratic form is positive. Write \(P_{t,V}\) for its sign marginal. For a full sign pattern \(\sigma\), set
\[
 K^\sigma_{xy}=J_{xy}\sigma_x\sigma_y,
 \quad E_x(\sigma)=\sum_yJ_{xy}\sigma_x\sigma_y,
 \quad \mathcal E(\sigma)=\sum_{\{x,y\}}J_{xy}\sigma_x\sigma_y,
\]
and
\[
 A_d(\sigma)=\frac14\sum_x
       [E_x(\sigma)^2+(1-2d_x)E_x(\sigma)].
 \tag{RE14}
\]
Its effective sign law is
\[
 P^{\mathrm{eff}}_{t,V}(\sigma)
 \propto\exp[\mathcal E(\sigma)+t^{-1}A_d(\sigma)].
 \tag{RE15}
\]
If \(\sigma,\sigma'\) differ only on \(S\subset V\), the total changed absolute edge weight is at most \(2B|S|\). Orthant integration and RE12 therefore give
\[
 \boxed{
 \left|\log\frac{P_{t,V}(\sigma')}{P_{t,V}(\sigma)}
       -\log\frac{P^{\mathrm{eff}}_{t,V}(\sigma')}
                       {P^{\mathrm{eff}}_{t,V}(\sigma)}\right|
       \le C_{B,D}|S|t^{-2}.}
 \tag{RE16}
\]
For a single spin, this is an \(O(t^{-2})\) log-odds error, uniformly in the **entire** conditioning configuration.

For every \(\Lambda\subset V\) and every sign pattern \(\eta\) on \(V\setminus\Lambda\), both conditional laws are positive on the same finite cube and satisfy
\[
 \boxed{
 \|P_{t,V}(\sigma_\Lambda\in\cdot\mid\eta)
       -P^{\mathrm{eff}}_{t,V}(\sigma_\Lambda\in\cdot\mid\eta)
       \|_{\rm TV}
 \le \min\{1,C_{B,D}|\Lambda|t^{-2}\}.}
 \tag{RE17}
\]
Here TV is the supremum over events. Indeed, RE16 bounds the oscillation of the conditional log density ratio by \(C|\Lambda|t^{-2}\). If positive laws \(p,q\) have log ratio \(F\), interpolate \(q_s\propto qe^{sF}\). For every event \(C\),
\[
 |\partial_s q_s(C)|
 =|\operatorname{Cov}_{q_s}(\mathbf1_C,F)|
 \le\tfrac14\operatorname{osc}F.
\]
Integration proves the stated bound, with an inessential improvement of the constant. No mixing estimate for either spin law enters this comparison.

Expanding RE14 shows that the effective energy is a pair interaction, up to a constant. Every original edge \(\{x,y\}\) has coefficient
\[
 J_{xy}+\frac{J_{xy}(1-d_x-d_y)}{2t},
\]
and every distinct neighbor pair \(y,z\) of \(x\) has an additional coefficient
\[
 \frac{J_{xy}J_{xz}}{2t}.
 \tag{RE18}
\]
On a graph with triangles these contributions can share a pair and must be added. For sufficiently large \(t\), all resulting coefficients are nonnegative. This finite effective law is not being declared critical or unique in infinite volume.

## 4. A stronger return estimate at the original critical couplings

Take an arbitrary finite containing set \(H\subset\mathbb Z^3\),
\[
 J_{xy}=\beta_c\mathbf1_{\{x,y\}\subset H,\ x\sim y},
 \qquad d_x=6\beta_c.
 \tag{RE19}
\]
Then RE13 is exactly the unmodified GC23/GC31 radial family. For every fixed finite \(K\subset\Lambda_R\), every \(H\supset\Lambda_{R+1}\), and every \(t\ge1\),
\[
 \boxed{
 \|P_{t,H}|_K-\mu_{\beta_c}^{\rm f}|_K\|_{\rm TV}
 \le C_{\beta_c}\frac{|\Lambda_R|}{t}
       +\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R}.}
 \tag{RE20}
\]
The same conclusion holds for the corrected PT path, with its actual containing-set-dependent diagonal
\[
 d_{H,x}(t)=6\beta_c+
     (G_H(x,x)^{-1}-1)\frac{t}{1+t},
 \quad G_H=[\beta_c(L_{\rm lat})_{HH}]^{-1}.
 \tag{RE21}
\]

**Proof.** First take \(t\ge T\). In RE11,
\[
 |\partial_{K_{xy}}\mathcal A|
 \le(1+2D+2B)/2.
\]
Use RE12 while changing signs in \(\Lambda_R\), and omit its first-order primitive instead of retaining it. The oscillation of the log density ratio between the conditional sign law and the **exact original** Ising kernel in \(\Lambda_R\) is at most \(C|\Lambda_R|/t\). Thus their conditional TV distance is at most that amount, for every outer sign pattern. Containment of \(\Lambda_{R+1}\) ensures that every original edge touching \(\Lambda_R\) is present. There is no containing-volume factor.

Average over the outer signs under \(P_{t,H}\). The resulting mixture of exact \(\beta_c\) kernels, and the restriction of \(\mu_{\beta_c}^{\rm f}\), are each bracketed by the finite plus and minus kernels. A common monotone coupling and the union bound on \(K\) bound their TV difference by
\(\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R}\), exactly as in the complete proof of GC35. This uses critical plus-magnetization continuity only when \(R\) is subsequently sent to infinity; it assumes no quantitative rate and no uniqueness at a shifted temperature. The result for \(1\le t<T\) follows by increasing \(C_{\beta_c}\), since TV is at most one.

For RE21, the killed Green bounds already proved and reviewed in PT give
\[
 (6\beta_c)^{-1}\le G_H(x,x)\le g_\infty<\infty.
\]
Consequently \(|d_{H,x}(t)|\le D_{\beta_c}\) uniformly in all \(H,x,t\). Apply the same radial theorem at each fixed \(t,H\); no intermediate-volume consistency is needed. The conditional sign edges are unchanged. For bounded small \(t\) the PT family exists by its established positivity argument, so the trivial-TV extension again applies. \(\square\)

The first term in RE20 is \(O(R^3/t)\), improving the former \(O(R^3/\sqrt t)\). Every fixed cylinder still converges under an arbitrary joint exhausting \(H\) and diverging \(t\): fix \(K,R\), send \(t\) to infinity, and then send \(R\) to infinity. If \(K\) grows, the displayed boundary sum must be paid as well. For an unboundedly normalized source observable, TV must additionally be multiplied by the observable's size; for example a source \(X=\sum_{x\in K}b_x\sigma_x\) satisfies
\[
 |E_pX^m-E_qX^m|
 \le2\Big(\sum_{x\in K}|b_x|\Big)^m\|p-q\|_{\rm TV}.
 \tag{RE22}
\]
Thus the improved exponent of \(t\) does not justify exchanging the hard endpoint with the original field scaling limit or all mixed moments.

## 5. The range-two term cannot be tuned away inside nearest-neighbor kernels

For the unmodified actual couplings, the effective energy in RE15 is, modulo a constant,
\[
 \begin{split}
 \mathcal E^{\rm eff}_{H,t}(\sigma)
 ={}&\sum_{\{x,y\}\subset H,\ x\sim y}
       \left[\beta_c+
             \frac{\beta_c(1-12\beta_c)}{2t}\right]\sigma_x\sigma_y\\
 &+\frac{\beta_c^2}{2t}
     \sum_{x\in H}\ 
       \sum_{\{y,z\}\subset N_H(x)}\sigma_y\sigma_z.
 \end{split}
 \tag{RE23}
\]
The inner sum uses **distinct unordered** neighbor pairs. An axial pair at displacement \(2e_i\) has one common neighbor; a face-diagonal pair at displacement \(e_i\pm e_j\), \(i\ne j\), has two when the relevant vertices are present.

More generally, allow any bounded diagonal \(d_{H,x}(t)\), and nearest-neighbor couplings
\[
 J_{xy}(t)=\beta_c+O(t^{-1})
 \quad(x\sim y),
 \tag{RE24}
\]
uniformly in edges and containing sets. They are positive for sufficiently large \(t\). The leading distance-two coefficient remains
\(\beta_c^2 c_H(x,z)/(2t)\), where \(c_H(x,z)\) is the number of common neighbors. Diagonal tuning changes only the nearest-neighbor coefficient in RE18, while changing either factor in \(J_{xy}J_{yz}/(2t)\) under RE24 costs \(O(t^{-2})\).

To make this obstruction independent of a formal energy representation, let
\[
 L_{t,H,x}(\eta)
 =\log\frac{P_{t,H}(\sigma_x=+1\mid\eta)}
                   {P_{t,H}(\sigma_x=-1\mid\eta)}.
\]
Choose \(z\) at distance two from \(x\), with \(c_H(x,z)\ge1\), and fix all spins except \(x,z\). Let \(\eta^+\), \(\eta^-\) differ only by \(\eta_z=+1\), \(-1\). The uniform one-spin instance of RE16 yields
\[
 \boxed{
 L_{t,H,x}(\eta^+)-L_{t,H,x}(\eta^-)
 =\frac{2\beta_c^2c_H(x,z)}{t}+O(t^{-2}).}
 \tag{RE25}
\]
All boundary signs in this assertion are arbitrary. In particular, the two patterns agree on all nearest neighbors of \(x\).

The log-odds of **any** nearest-neighbor specification at \(x\), with arbitrary fixed nearest-neighbor couplings and a site field, are equal on these two patterns. Therefore its maximum log-odds error on them is at least
\[
 \frac{\beta_c^2c_H(x,z)}t-Ct^{-2}.
 \tag{RE26}
\]
This also gives a positive \(c/t\) lower bound on the maximum one-site TV error. Indeed the two actual log-odds in RE25 stay in a uniformly bounded interval, by RE16 and the bounded row sums of the effective interaction. The logistic map \(u\mapsto e^u/(1+e^u)\) has derivative bounded below on that interval. The two actual conditional probabilities differ by at least \(c/t\); any single nearest-neighbor conditional probability has at least half that difference as an error on one of the two patterns.

Thus the \(t^{-1}\) local discrepancy from a nearest-neighbor model is a real generated interaction, even after the allowed tuning. RE26 is a statement about a uniformly conditioned local specification; it does not claim a matching lower bound for an unconditional critical cylinder marginal, where averaging can cancel effects.

## 6. Exact temperature and lattice-Laplacian-square components

Let \(A_H\) be the nearest-neighbor adjacency matrix of an induced finite \(H\), and use the retained-diagonal operator
\[
 L_H=6I-A_H.
\]
This is the same principal lattice Laplacian as in GC31; boundary sites retain diagonal six. Let \(\mathcal E_{\beta_c,H}=\beta_c\sum_{\{x,y\}\subset H,\ x\sim y}\sigma_x\sigma_y\). With \(d=6\beta_c\), the first correction RE14 satisfies the **exact identity**
\[
 \boxed{
 A_d(\sigma)
 =-9\beta_c^2|H|
    +\tfrac12\mathcal E_{\beta_c,H}(\sigma)
    +\frac{\beta_c^2}{4}\|L_H\sigma\|_2^2.}
 \tag{RE27}
\]
Indeed,
\[
 A_d=\frac{\beta_c^2}{4}\sigma^TA_H^2\sigma
        +\frac{\beta_c(1-12\beta_c)}4\sigma^TA_H\sigma,
\]
and substituting \(A_H=6I-L_H\), with \(\sigma^T\sigma=|H|\), proves RE27. This computation remains valid at the boundary; replacing \(L_H\) by the graph-degree Laplacian would change the identity.

For finitely supported real weights \(\lambda_x\) on the full lattice, define
\[
 A_\lambda(\sigma)=\frac14\sum_x\lambda_x
       [E_x^2+(1-12\beta_c)E_x],\qquad
 E_x=\beta_c\sigma_x\sum_{y\sim x}\sigma_y.
\]
The same pointwise algebra yields
\[
 \boxed{
 A_\lambda
 =-9\beta_c^2\sum_x\lambda_x
  +\frac{\beta_c}{4}\sum_{\{x,y\}:x\sim y}
                    (\lambda_x+\lambda_y)\sigma_x\sigma_y
  +\frac{\beta_c^2}{4}\sum_x\lambda_x(L_{\rm lat}\sigma)_x^2.}
 \tag{RE28}
\]
Every sum here is finite. This isolates a real spatially varying nearest-neighbor energy insertion and a remaining range-two insertion. It is not an irrelevance theorem for the latter. At the microscopic critical state, \(L_{\rm lat}\sigma\) is a bounded but rough local observable, and its square can mix with lower-dimensional operators. A formal count of continuum derivatives cannot remove its critical response. The independently proved conditional contrast RE25 directly prevents removing the whole correction by temperature tuning alone.

## 7. An actual local response of the prescribed critical state

The finite-support endpoint tangent can be realized without defining a whole infinite-volume positive-pinning path. Fix a finite set \(S\) and positive weights \(\lambda_x\), \(x\in S\). Keep all radii outside \(S\) exactly one and soften only radii in \(S\). Put \(\varepsilon=t^{-1}>0\) and \(T_x=(\varepsilon\lambda_x)^{-1}\). For a full sign configuration set
\[
 W_{\varepsilon,S,\lambda}(\sigma)
 =e^{-\mathcal E_S(\sigma)}
   \frac{\displaystyle
       \int_{(0,\infty)^S}
        \prod_{x\in S}r_x^{T_x}
        e^{-\frac12\sum_{x\in S}(T_x+6\beta_c)r_x^2}
        e^{\mathcal E_S(r\sigma)}\,dr}
        {\displaystyle
         \prod_{x\in S}\int_0^\infty
              r^{T_x}e^{-(T_x+6\beta_c)r^2/2}\,dr}.
 \tag{RE29}
\]
Here \(r_y=1\) outside \(S\), and \(\mathcal E_S\) sums exactly those original nearest-neighbor edges with at least one endpoint in \(S\), each once. Thus \(W\) is a positive bounded cylinder function of \(\sigma_{S\cup\partial S}\) for every sufficiently small \(\varepsilon\). Define the genuine probability perturbation of the **prescribed original state** by
\[
 d\mu_{\varepsilon,S,\lambda}
 =\frac{W_{\varepsilon,S,\lambda}}
        {E_{\mu_{\beta_c}^{\rm f}}W_{\varepsilon,S,\lambda}}
       \,d\mu_{\beta_c}^{\rm f}.
 \tag{RE30}
\]
This construction changes only the finite local energy experiment; it does not presume existence or criticality of a globally softened state.

The finite-dimensional first Laplace correction, with Hessian entries \(-2/\lambda_x\), gives
\[
 W_{\varepsilon,S,\lambda}(\sigma)
 =1+\varepsilon A_\lambda(\sigma)+o(\varepsilon),
 \tag{RE31}
\]
uniformly over the finitely many relevant sign patterns. Here \(\lambda\) is extended by zero outside \(S\). To check the coefficient explicitly, the one-variable radial operator is
\(\lambda_x(g''_x(1)+g'_x(1))/4\), plus a sign-independent multiple of \(g(1)\). For the numerator, \(g'_x/g=E_x-6\beta_c\) and \(g''_{xx}/g=(E_x-6\beta_c)^2-6\beta_c\). Subtract the denominator's correction, obtained by setting \(E_x=0\). The result is \(\lambda_x[E_x^2+(1-12\beta_c)E_x]/4\). Distinct-coordinate first cross terms vanish by Gaussian oddness. The local Gaussian domination and the compact-complement/large-radius estimates in the actual fixed-dimensional GC41 proof justify the \(o(\varepsilon)\) remainder for this fixed \(S,\lambda\). No uniformity as \(S\) grows is asserted in RE31; that is separate from the uniform equal-pinning kernel theorem RE17.

For every \(\mu_{\beta_c}^{\rm f}\)-integrable observable \(F\), the bounded finite-cylinder remainder gives the exact right derivative
\[
 \boxed{
 \left.\frac d{d\varepsilon}E_{\mu_{\varepsilon,S,\lambda}}F
                  \right|_{0+}
 =\operatorname{Cov}_{\mu_{\beta_c}^{\rm f}}(F,A_\lambda).}
 \tag{RE32}
\]
It applies, in particular, to every fixed real absolutely summable spin source \(X=\sum b_x\sigma_x\) and its polynomial moments. With \(V=EX^2>0\), \(M_4=EX^4\), and \(D=3-M_4/V^2\), the corresponding normalized fourth-deficit response is
\[
 \boxed{
 D'_{0+}
 =-\frac{\operatorname{Cov}(X^4,A_\lambda)}{V^2}
       +\frac{2M_4}{V^3}\operatorname{Cov}(X^2,A_\lambda).}
 \tag{RE33}
\]
All expectations in RE32–RE33 are under the original critical Ising state. The source need not be positive. RE28 identifies exactly which original energy and range-two insertions enter. The two covariance terms in RE33 have no established sign after this combination and normalization. In particular this finite-support response is not the positive Gaussian-start derivative GC25/PT8.

## 8. What the estimate permits, and retained failures

1. **Completed uniform step.** RE12 controls changed-edge partition ratios, RE16–RE17 control all conditioned local sign kernels through first order with \(t^{-2}\) error, and RE20 improves the return to the original critical state to \(t^{-1}\) with the boundary sum explicit.
2. **A locally sharp obstruction.** RE25–RE26 exclude an \(o(t^{-1})\) uniform approximation by any nearest-neighbor specification under bounded diagonal tuning and order-\(t^{-1}\) nearest-neighbor coupling changes. The unchanged range-two coefficient is the obstruction. Allowing an explicit range-two counterterm would leave this class and would require its own positivity, endpoint, and critical-tuning analysis.
3. **No uncontrolled global Laplace expansion.** Integrating RE12 over every edge would incur a total edge-weight cost proportional to volume. The useful result integrates only edges changed by a local sign modification. Neither a bounded local error nor positivity of the effective couplings proves whole-volume critical response convergence.
4. **No automatic critical interpolation.** The effective finite law is ferromagnetic for sufficiently large \(t\), but its thermal displacement and critical surface have not been identified. RE20 compares finite exact original kernels and uses the original critical plus/minus boundary estimate. It does not assume uniqueness at another temperature or at the effective range-two interaction.
5. **No derivative-counting shortcut.** The lattice-Laplacian square in RE27–RE28 remains an actual microscopic operator with unresolved critical mixing. Its conditional dependence at distance two survives the exact algebra.
6. **Next quantitative interface.** A useful continuation would control the signed, normalized original-state response RE33 for growing positive source profiles and an appropriate spatial choice of \(\lambda\), or tune and control the range-two effective critical deformation. The endpoint approximation must still pay \(|\Lambda|/t\), the critical boundary sum, and source-moment norms. This note proves none of the missing positive non-Gaussian amplitude, fixed pure-power normalization, full real-mesh field and moment convergence, OS/clustering, or Möbius covariance required by the complete target.

## 9. Sources, actual reading, and verification boundary

The repository guide, this unit's complete ENTRY.md, input/problem.md, and input/README.md were read. AGENTS2 was not read. Other units and shared files were not modified.

The actual [GC manuscript](gaussian-cluster.md), GC23–GC44, and its complete [independent review](../msg/gaussian-cluster-review.md) were read. They supply the exact radial family, the existing fixed-volume endpoint coefficient and its limitation, and the already reviewed critical local-return interface. The actual [PT manuscript](pinning-tangent.md) and its complete [independent review](../msg/pinning-tangent-review.md) were read for the corrected diagonal and its uniform containing-set bound. The opening through the full IF1–IF3 argument in [information-flow.md](information-flow.md) was read for the exact use of critical plus-magnetization continuity. Its adopted primary provenance remains Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3). The primary opening definitions C1–C4, Theorem 1.2, and Corollaries 1.4–1.5 were freshly read to match the model and critical-continuity statement. The previously approved full proof was not repeated; no new rate or different-state theorem is imported. The IF half-space and Ding–Song–Sun conclusions are not premises of this note.

The new uniform moment, primitive, and conditional-kernel proofs above are elementary derivations given in full. No Brascamp–Lieb, Dobrushin, cluster-expansion, or global mixing theorem is cited in their place. RE31 deliberately retains fixed finite support and uses the actually read finite-dimensional GC41 proof. A new [exact coefficient checker](../check/radial_endpoint.py), with its [saved output](../check/radial_endpoint.json), checks the polynomial integration-by-parts identities, the changed-edge primitive, the weighted lattice-Laplacian identity including boundary sites, and the conditional distance-two contrast in finite examples. These are coefficient checks, not a numerical proof of uniformity or criticality. No old checker was run. Independent review and frozen file identities are to be recorded in the [handoff](../msg/radial-endpoint.md) and the separate nonauthor review.
