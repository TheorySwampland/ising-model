# Marked current curvature and an original Gram score payment on triangle block graphs

Ising 3.3.5, 2026-10-12 UTC. Author candidate **MCC-author-v1**. Author of the coordinate-curvature and gluing argument: /root/advance_actual_average. Root requested preservation of the original component/Gram law, identified the value of the resulting full-gradient fee, and supplied the integrated finite-time argument in Section 10 and its likelihood lower corollary. Those are author-side contributions. No independent review of this candidate is claimed.

## 1. Result and precise scope

For every finite ferromagnetic graph assembled from single vertices, edges and triangles by gluing at single vertices, the original likelihood-weighted root-component average of **every nonnegative increasing set mark** is concave as a function of each individual spin's posterior mean, with the other physical fields held fixed. The field may have arbitrary real signs. This is a coordinate curvature theorem, proved directly below; it is not obtained by differentiating the older triangle-block comparison with the zero-field endpoint.

The theorem pays the marked deletion-score square after the original component average. Pairing only afterwards with the unchanged original current Gram factor gives a same-output score payment that retains the exact pair normalizer. Combined with the already proved TG/DC fee on this graph class, it yields
\[
 \frac{E_{P_t}\|\nabla_z\mathfrak A(O_t)\|_{\rm HS}^2}{T_0}
 \le 2\sqrt{d(\rho)\mathcal L(t)}\le12,\qquad
 d(\rho)=6+12\rho+18\rho^2\le36.
 \tag{MCC1}
\]
Here \(\mathfrak A_k(z)=2f_kE_{Q_k}[R_C(\sqrt q\,z)^2B_C]\) uses the **fixed zero-field deletion matrix**. All original ordered observer labels, including repeated labels, are included. The time \(t\) is any finite nonnegative time; the constant 12 is not an \(O(t)\) estimate.

There are also the actual finite-time bounds
\[
 \frac{E\|\mathfrak A(O_t)-\mathfrak A(0)\|_{\rm HS}^2}{T_0}
 \le \frac t2\sqrt{d(\rho)}\le3t,\qquad
 \frac{E\int_0^t\|\nabla_z\mathfrak A(O_s)\|_{\rm HS}^2\,ds}{T_0}
 \le \frac t2\sqrt{d(\rho)}\le3t.
 \tag{MCC2}
\]
The first is continuity for this fixed-matrix likelihood tensor, and the second is an integrated gradient estimate.

These statements do not bound the moving deletion covariance \(\nabla_zd_C\), do not prove MC9, and do not identify \(\mathfrak A\) with the actual posterior fourth tensor. A graph with a larger positive-coupling two-connected block is outside the proved class. In particular the original three-dimensional scaling-limit problem and its uniform actual relative fourth-tensor upper remain **OPEN**.

## 2. Original finite component law

Let \(\mathcal G=(V,E,J)\) be a finite loopless ferromagnetic graph, with finite \(J_e\ge0\). Parallel edges, if present, can first be combined by adding their couplings: convolution of their factorial current weights preserves both parity and the union-component vertex sets. On every induced set \(D\), use
\[
 Z_D(h)=2^{-|D|}\sum_{\sigma_D}
 \exp\left(\sum_{e\subset D}J_e\sigma_e+\sum_{j\in D}h_j\sigma_j\right),
 \quad Z_\varnothing=1,\quad
 \zeta_D(h)=Z_D(h)/Z_D(0).
 \tag{MCC3}
\]
A subdomain field is restricted to that subdomain. Write \(G_{xr}=E_0\sigma_x\sigma_r\), with \(G_{rr}=1\).

For marked endpoints \(x,r\), let \(W_{xr}(C)\) be the original weight of two currents on the induced graph \(C\), with source sets \((\{x\}\triangle\{r\},\varnothing)\), whose complete union is connected on every vertex of \(C\). Both marked endpoints remain in \(C\), even when \(x=r\) cancels the parity source. Current weights are \(\prod_eJ_e^{n_e}/n_e!\), and \(W_{rr}(\{r\})=1\). Put
\[
 \widehat Q_{xr}(C)
 =W_{xr}(C)\frac{Z_{V\setminus C}(0)^2}{Z_V(0)^2},
 \qquad
 R_C(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
 \tag{MCC4}
\]
The inherited original RP finite covariance identity, also written as TG3, is
\[
 \sum_C\widehat Q_{xr}(C)=G_{xr},\qquad
 \sum_C\widehat Q_{xr}(C)R_C(h)^2
       =\operatorname{Cov}_h(\sigma_x,\sigma_r).
 \tag{MCC5}
\]
For \(G_{xr}>0\), let \(Q_{xr}=\widehat Q_{xr}/G_{xr}\). If \(G_{xr}=0\), every raw coefficient vanishes, and no normalized endpoint channel is formed. Formula MCC5 retains the original exterior partition squared and holds at arbitrary finite signed fields. In particular it also proves the nonnegativity of each spin covariance that is used below.

A mark \(\phi\) is a fixed nonnegative increasing function of the component vertex set: \(C\subset C'\) implies \(\phi(C)\le\phi(C')\). It may be defined on all subsets of \(V\); only those containing the marked endpoints have weight. Define
\[
 \begin{split}
 U_{xr}^{\phi}(h)&=E_{Q_{xr}}[R_C(h)^2\phi(C)],\\
 m_i(h)&=E_h\sigma_i,\qquad
 m_i^C(h)=\widetilde E_{V\setminus C,h}\sigma_i,\qquad
 \delta_i^C=m_i-m_i^C,\qquad I_i^C=\mathbf1_{\{i\in C\}},\\
 \mathcal G_{xr,i}^{\phi}(h)
 &=E_{Q_{xr}}\!\left[R_C^2\phi(C)
                 \{I_i^C-(\delta_i^C)^2\}\right].
 \end{split}
 \tag{MCC6}
\]
The deleted mean is extended by zero on \(C\). Neither \(Q_{xr}\) nor \(\phi\) is changed when differentiating the field.

## 3. Exact coordinate curvature, on any finite graph

Fix \(i\) and \(h_{V\setminus\{i\}}\). Summation over \(\sigma_i\) writes
\(Z_V(h)=\alpha\cosh(h_i+\eta)\), with \(\alpha>0,\eta\) independent of \(h_i\), and \(m=m_i(h)=\tanh(h_i+\eta)\).

If \(i\in C\), the exterior partition is independent of \(h_i\), so \(R_C(h)^2\) is a nonnegative constant times \(1-m^2\). If \(i\notin C\), write the exterior partition as \(\alpha_C\cosh(h_i+\eta_C)\). Then
\[
 R_C(h)=K_C\{\cosh(\eta_C-\eta)+m\sinh(\eta_C-\eta)\},
 \qquad K_C>0,
 \tag{MCC7}
\]
where all displayed coefficients are independent of \(h_i\). Thus \(U_{xr}^{\phi}\) is exactly a quadratic \(a+bm+cm^2\), without a field or time Taylor expansion.

The derivatives \(\partial_i\log R_C=-\delta_i^C\) and
\(\partial_i\delta_i^C=I_i^C-m_i^2+(m_i^C)^2\) give
\[
 \begin{split}
 (\partial_i^2+2m_i\partial_i)R_C^2
   &=-2R_C^2\{I_i^C-(\delta_i^C)^2\},\\
 (\partial_i^2+2m_i\partial_i)U_{xr}^{\phi}
   &=-2\mathcal G_{xr,i}^{\phi},\\
 \mathcal G_{xr,i}^{\phi}
   &=-\tfrac12(1-m_i^2)^2
          \frac{d^2U_{xr}^{\phi}}{dm_i^2}
    =-(1-m_i^2)^2c .
 \end{split}
 \tag{MCC8}
\]
The last identity uses
\(\partial_i=(1-m_i^2)d/dm_i\). These formulas hold on every finite graph, for every fixed mark.

Call \(\mathsf C(\mathcal G)\) the assertion that \(\mathcal G_{xr,i}^{\phi}(h)\ge0\) for every positive endpoint channel, every nonnegative increasing \(\phi\), every coordinate, and every finite real field. By MCC8 it is precisely concavity in that coordinate's mean. It is not a claim of concavity in \(h_i\).

Two elementary cases will be useful. For the constant mark, MCC5 and conditioning on \(\sigma_i\) give
\[
 \mathcal G_{xr,i}^{1}
 =\frac{\operatorname{Cov}_h(\sigma_x,\sigma_i)
        \operatorname{Cov}_h(\sigma_r,\sigma_i)}{G_{xr}}
 \ge0.
 \tag{MCC9}
\]
Indeed, the full mean of each spin is affine in \(m_i\), since its two means conditional on \(\sigma_i=\pm1\) do not depend on \(h_i\). The averaged conditional covariance term is affine, while the covariance of the two conditional means is a constant multiple of \(1-m_i^2\). Its quadratic coefficient is the negative product of the two affine slopes, and \(\operatorname{Cov}_h(\sigma_a,\sigma_i)\) is that slope times \(1-m_i^2\). This proves MCC9 including coincident endpoints. If every component in a selected event contains \(i\), its contribution to \(\mathcal G\) is simply its nonnegative tilted mass times \(1-m_i^2\).

A singleton therefore has \(\mathsf C\). On an edge, a repeated root has only its singleton and the full edge component. A nonnegative increasing mark is a nonnegative constant plus a nonnegative multiple of the event that the other vertex is included. MCC9 and the preceding inclusion observation pay the two parts. For distinct endpoints the only component is the full edge. Thus every edge has \(\mathsf C\), including zero couplings after omission of zero channels.

## 4. Analytic verification on a triangle

Let the vertices be \(r,i,b\), where \(r\) is the marked root and \(i\ne r\) is the updated coordinate. Put
\[
 u=J_{ri},\quad v=J_{ib},\quad w=J_{rb},\qquad
 s_a=\sinh a,\quad c_a=\cosh a .
\]
If the updated coordinate is the root instead, every component contains it and positivity is immediate. With the present labels, the possible rooted sets are
\[
 C_0=\{r\},\quad C_1=\{r,i\},\quad C_2=\{r,b\},\quad C_3=V.
\]
A missing source endpoint gives zero weight, not another support set.

There are exactly five nonempty increasing events on this four-set partially ordered set. Only \(C_3\), and the event \(\{C_1,C_3\}\), contain \(i\) throughout and are already paid. The event \(\{C_1,C_2,C_3\}\) is the event \(\{C_2,C_3\}\) plus the nonnegative \(C_1\) contribution. The event of all sets is paid by MCC9. It remains to prove positivity for
\(\{C_2,C_3\}\), the event that the component contains \(b\).

Set \(x_j=e^{2h_j}\), and use the exact three-spin polynomial
\[
 P(x)=2^{-3}\sum_{\sigma}
 e^{u\sigma_r\sigma_i+v\sigma_i\sigma_b+w\sigma_r\sigma_b}
 \prod_{\sigma_j=+1}x_j=A+x_iB,\qquad
 Z_V(h)=e^{-h_r-h_i-h_b}P(x).
 \tag{MCC10}
\]
Here \(A,B>0\) depend only on \(x_r,x_b\). The exterior of \(C_2\) is the isolated spin \(i\). Substitution of its mean \((x_i-1)/(x_i+1)\) and of
\(m_i=(x_iB-A)/(A+x_iB)\) in MCC6 gives the exact common-denominator expression
\[
 \mathcal G_{xr,i}^{\,\mathbf1_{\{b\in C\}}}(h)
 =\frac{4x_i^2x_rx_b}{G_{xr}P(x)^4}
   \left[
     W_{xr}(V)AB
       -\frac{W_{xr}(\{r,b\})}{4}(B-A)^2
   \right].
 \tag{MCC11}
\]
This calculation uses
\(Q_{xr}(C)R_C^2=W_{xr}(C)Z_{V\setminus C}(h)^2/
 [G_{xr}Z_V(h)^2]\); no zero-field or posterior denominator is discarded.

The ratio \(B/A\) is an average of
\(e^{2(u\sigma_r+v\sigma_b)}\) under the positive weights defining \(A\). Consequently
\[
 e^{-2(u+v)}\le B/A\le e^{2(u+v)},\qquad
 \frac{(B-A)^2}{4AB}
 =\sinh^2\!\left(\tfrac12\log(B/A)\right)
 \le\sinh^2(u+v).
 \tag{MCC12}
\]
It is therefore enough to verify
\(W_{xr}(V)\ge W_{xr}(\{r,b\})\sinh^2(u+v)\).

If \(x=i\), the smaller set misses the endpoint, so its weight is zero. For the repeated endpoint \(x=r\), the complete-current weights are
\[
 \begin{split}
 W_{rr}(\{r,b\})&=s_w^2,\\
 W_{rr}(V)
 &=s_u^2s_v^2+s_u^2s_w^2+s_v^2s_w^2
    +2s_u^2s_v^2s_w^2
    +2s_uc_us_vc_vs_wc_w .
 \end{split}
 \tag{MCC13}
\]
For clarity, the normalized zero-field partition is
\(Z_V(0)=c_uc_vc_w+s_us_vs_w\). Decomposing two vacuum currents by the component of \(r\) gives
\(W_{rr}(V)=Z_V(0)^2-1-s_u^2-s_v^2-s_w^2\), which expands to MCC13. Thus
\[
 W_{rr}(V)-s_w^2\sinh^2(u+v)
 =s_u^2s_v^2+2s_uc_us_vc_vs_we^{-w}\ge0.
 \tag{MCC14}
\]
For the remaining endpoint \(x=b\),
\[
 \begin{split}
 W_{br}(\{r,b\})&=s_wc_w,\\
 W_{br}(V)
 &=s_wc_w(s_u^2+s_v^2+2s_u^2s_v^2)
   +s_uc_us_vc_v(c_w^2+s_w^2),\\
 W_{br}(V)-s_wc_w\sinh^2(u+v)
 &=s_uc_us_vc_v e^{-2w}\ge0.
 \end{split}
 \tag{MCC15}
\]
Here the total source-plus-vacuum weight is
\(Z_V(0)(s_us_vc_w+c_uc_vs_w)\); subtracting the smaller component's weight gives the middle line.

Equations MCC11–15 pay the remaining increasing event for every nonnegative finite coupling. All five upsets are now paid. Finite layer-cake decomposition proves \(\mathsf C\) for every nonnegative increasing mark on the triangle. No division by an edge coupling is made, so zero-coupling limits are included directly. A zero endpoint correlation is handled in the raw form specified after MCC5.

## 5. Exact one-vertex current and field factorization

Let two graphs \(\mathcal G_A,\mathcal G_B\) meet only at a vertex \(v\), with no other cross edge. Suppose both have \(\mathsf C\). We prove \(\mathsf C\) for their union \(\mathcal G\).

The original current laws have the following factorization. If \(x,r\in V_A\), take independent \(C_A\sim Q^A_{xr}\) and \(C_B\sim Q^B_{vv}\). The global component is \(C_A\) when \(v\notin C_A\), and \(C_A\cup C_B\) when \(v\in C_A\). If the two endpoints are strictly on opposite sides, take independent
\(C_A\sim Q^A_{xv}\), \(C_B\sim Q^B_{vr}\), and take their union. In this case both local components contain \(v\).

These are precisely the original zero-field current restrictions. For same-side sources, every vertex in \(V_B\setminus\{v\}\) has even current parity; parity of the total number of odd vertices forces even parity at \(v\) in that part as well. For opposite-side sources, the restrictions have sources \(\{x,v\}\) and \(\{v,r\}\). The second current is vacuum in either part. Product edge weights then factor. Zero-field summation over the shared spin gives
\[
 Z_{\mathcal G}(0)=Z_A(0)Z_B(0),\qquad
 G^{\mathcal G}_{xr}=
 \begin{cases}
 G^A_{xr},&x,r\in V_A,\\
 G^A_{xv}G^B_{vr},&x\in V_A\setminus\{v\},\quad
                    r\in V_B\setminus\{v\}.
 \end{cases}
 \tag{MCC16}
\]
If the global channel is positive, each local non-vacuum channel used in its case is positive. An endpoint equal to \(v\), including the repeated pair \(v,v\), belongs to the same-side case after choosing a side.

For \(j=A,B\), put \(D_j=V_j\setminus\{v\}\), \(u_j=h|_{D_j}\), and let \(b^j_\ell=J_{v\ell}\) in that part. Define
\[
 \begin{split}
 \alpha_j&=\sqrt{Z_{D_j}(u_j+b^j)Z_{D_j}(u_j-b^j)},\\
 \lambda_j&=\tfrac12\log
       \frac{Z_{D_j}(u_j+b^j)}{Z_{D_j}(u_j-b^j)},\qquad
 \alpha_j^0=Z_j(0).
 \end{split}
 \tag{MCC17}
\]
An empty \(D_j\) gives \(\alpha_j=1,\lambda_j=0\). For local root field \(\eta\),
\(Z_j(u_j,\eta)=\alpha_j\cosh(\eta+\lambda_j)\).
Let \(H=h_v\), let \(h_j^*\) have off-root field \(u_j\) and root field \(-\lambda_j\), and let
\[
 \begin{split}
 h'_A|_{D_A}=u_A,\quad h'_A(v)=H+\lambda_B,\qquad
 h'_B|_{D_B}=u_B,\quad h'_B(v)=H+\lambda_A,\\
 V_v=\operatorname{Var}_{\mathcal G,h}\sigma_v
       =\operatorname{sech}^2(H+\lambda_A+\lambda_B),\\
 \zeta_{\mathcal G}(h)
   =\frac{\alpha_A\alpha_B}{\alpha_A^0\alpha_B^0}
           \cosh(H+\lambda_A+\lambda_B).
 \end{split}
 \tag{MCC18}
\]
The actual marginal on \(A\) is the local Ising model at \(h'_A\), and similarly for \(B\). The centered field \(h_j^*\) is only an algebraic auxiliary field; it has \(m_v^j(h_j^*)=0\).

The exact likelihood factors are
\[
 \begin{array}{ll}
 R_{C_A}^{\mathcal G}(h)^2
     =R_{C_A}^{A}(h'_A)^2,
   &v\notin C_A,\\[2mm]
 R_{C_A\cup C_B}^{\mathcal G}(h)^2
     =R_{C_A}^{A}(h'_A)^2R_{C_B}^{B}(h_B^*)^2,
   &v\in C_A,\ v\in C_B,\\[2mm]
 R_{C_A\cup C_B}^{\mathcal G}(h)^2
     =V_v R_{C_A}^{A}(h_A^*)^2R_{C_B}^{B}(h_B^*)^2,
   &v\in C_A,\ v\in C_B.
 \end{array}
 \tag{MCC19}
\]
For the first line, the full second part remains in the exterior; the same factor \(\alpha_B/\alpha_B^0\) cancels from the full and exterior normalized partitions. For the second and third lines, deletion of \(v\) leaves two disjoint exteriors, whose partitions multiply. Also, for every local component \(C_j\) containing \(v\),
\[
 R_{C_j}^{j}(h'_j)^2=V_vR_{C_j}^{j}(h_j^*)^2.
 \tag{MCC20}
\]
These formulas include all exterior factors; they are the finite gluing algebra of TG19–30, written here for the curvature proof.

A crucial exact normalization is
\[
 \theta_B(C_B)=Q^B_{vv}(C_B)R_{C_B}^{B}(h_B^*)^2,
 \qquad \sum_{C_B}\theta_B(C_B)=1.
 \tag{MCC21}
\]
The equality follows from MCC5 and \(m_v^B(h_B^*)=0\). It is specifically the centered **repeated-root vacuum** channel. For other endpoint pairs we will keep their centered tilted masses as they are, without normalizing them to one.

## 6. Closure of coordinate concavity under the gluing

### 6.1 Same-side endpoints and update on that side

Suppose \(x,r\in V_A\), and update \(i\in V_A\), including \(i=v\). Define the induced mark
\[
 \widetilde\phi(C_A)=
 \begin{cases}
 \phi(C_A),&v\notin C_A,\\
 \displaystyle\sum_{C_B}\theta_B(C_B)\phi(C_A\cup C_B),
       &v\in C_A .
 \end{cases}
 \tag{MCC22}
\]
It is nonnegative and increasing. In the transition from a set not containing \(v\) to a larger set containing it, every union in the second line contains the smaller set; the exact mass one in MCC21 is what preserves that comparison. The other two inclusion cases follow directly from monotonicity.

The measure \(\theta_B\) uses only the off-\(v\) fields on \(B\). It is independent of the updated field, also when \(i=v\). Original current factorization and MCC19 give
\[
 U_{\mathcal G,xr}^{\phi}(h)
       =U_{A,xr}^{\widetilde\phi}(h'_A).
 \tag{MCC23}
\]
For \(i\ne v\), only the corresponding local coordinate is varied; for \(i=v\), its effective field is shifted by the fixed \(\lambda_B\). The global and local \(m_i\) agree. Thus \(\mathsf C(A)\) proves concavity in the full \(m_i\).

### 6.2 Same-side endpoints and update on the other side

Keep \(x,r\in V_A\), but now let \(i\in V_B\setminus\{v\}\). Formula MCC22 alone cannot be differentiated with its mark held fixed, since \(\theta_B\) now varies with \(h_i\). We instead use a different exact decomposition.

Put \(\phi_A(C_A)=\phi(C_A)\). For \(C_A\ni v\), define
\[
 \mu_A^*(C_A)=Q^A_{xr}(C_A)R_{C_A}^{A}(h_A^*)^2,\qquad
 \psi_{C_A}(C_B)=\phi(C_A\cup C_B)-\phi(C_A)\ge0 .
\]
Every \(\psi_{C_A}\) is increasing. Splitting the union mark into its base and its increment, using the exact mass MCC21 for the base, and then using MCC20 for the increment gives
\[
 U_{\mathcal G,xr}^{\phi}(h)
 =U_{A,xr}^{\phi_A}(h'_A)
   +\sum_{C_A\ni v}\mu_A^*(C_A)
                 U_{B,vv}^{\psi_{C_A}}(h'_B).
 \tag{MCC24}
\]
All coefficients and marks in the second term are independent of \(h_i\). So is its effective root field \(h'_B(v)=H+\lambda_A\). The local \(B\) mean \(m_i\) is the actual global mean. Hence the second term is a nonnegative linear combination of concave quadratics in \(m_i\), by \(\mathsf C(B)\).

For the first term, \(\mathsf C(A)\) says that it is a concave quadratic in its root mean, which is the full \(m_v\); its off-root fields remain fixed. In the full binary-spin model with all fields except \(h_i\) fixed, conditioning on \(\sigma_i\) gives
\[
 m_v=a+b\,m_i,\qquad
 a=\tfrac12\{E[\sigma_v\mid\sigma_i=+1]+E[\sigma_v\mid\sigma_i=-1]\},
 \quad
 b=\tfrac12\{E[\sigma_v\mid\sigma_i=+1]-E[\sigma_v\mid\sigma_i=-1]\}.
 \tag{MCC25}
\]
Both conditional expectations are independent of \(h_i\). Composing a concave quadratic with this affine function is concave. This proves the first term's required concavity while allowing \(\lambda_B\) to vary. No effective-field chain term has been omitted or assigned a sign.

### 6.3 Opposite-side endpoints

Let \(x\in V_A\setminus\{v\}\), \(r\in V_B\setminus\{v\}\). If \(i\in V_B\setminus\{v\}\), use the centered coefficients
\(\mu_{xv,A}^*(C_A)=Q^A_{xv}(C_A)R_{C_A}^{A}(h_A^*)^2\).
Both local components contain \(v\), and MCC19–20 give
\[
 U_{\mathcal G,xr}^{\phi}(h)
 =\sum_{C_A}\mu_{xv,A}^*(C_A)\,
       U_{B,vr}^{\phi_{C_A}}(h'_B),\qquad
 \phi_{C_A}(C_B)=\phi(C_A\cup C_B).
 \tag{MCC26}
\]
The coefficients are nonnegative and independent of \(h_i\); their sum is **not** replaced by one. The marks are nonnegative and increasing. Apply \(\mathsf C(B)\). The update on \(A\setminus\{v\}\) is the same argument with the sides exchanged. If \(i=v\), every global component contains \(v\), so positivity follows directly from MCC6. This covers every endpoint and update configuration.

We have proved
\[
 \mathsf C(A)\ \&\ \mathsf C(B)\quad\Longrightarrow\quad
 \mathsf C(A\cup_{\{v\}}B).
 \tag{MCC27}
\]
There is no stochastic domination premise in this curvature closure. Induction from Section 4 and the edge/singleton bases proves \(\mathsf C\) on every finite edge/triangle block graph. Disjoint components cancel from \(R_C\); an update in another component has \(\delta_i^C=I_i^C=0\). Cross-component endpoint channels have zero raw weight. Zero couplings and arbitrary numbers or degrees of blocks are therefore included.

## 7. Full source, fixed deletion mark, and original Gram law

Keep any nonnegative full source \(X=\sum_xw_x\sigma_x\), \(F=Gw\). For \(F_k>0\), the original source-root law is exactly
\[
 Q_k(C)=\sum_{x:G_{xk}>0}\frac{w_xG_{xk}}{F_k}Q_{xk}(C).
 \tag{MCC28}
\]
The weights sum to one, are independent of the field, and retain the repeated-root channel. Applying the endpoint theorem and then this mixture gives
\(\mathcal G_{k,i}^{\phi}\ge0\) for every nonnegative increasing mark. All endpoint terms use the same full-model mean \(m_i\), so concavity is preserved by this mixture.

Choose the given nonnegative rates \(q_i\), let \(I=\{i:q_i>0\}\), and assume for the numerical fee consequences
\[
 q_iF_i\le w_i,\qquad A=\sqrt Q\,G\sqrt Q,\qquad
 \rho=\|A\|_{\rm op}\le1 .
 \tag{MCC29}
\]
Matrices use the full \(I\). A positive-coupling connected component of the graph with no positive source weight has zero source-root contribution; its partition factors cancel in the other graph components' \(R_C\), and the corresponding entries of \(B_C,d_C\) are zero. Thus source-free observations remain in the experiment without changing the application of the existing source-active DC fees. The active-block norm is at most the displayed \(\rho\).

With all complement matrices and means extended by zero, define
\[
 \begin{split}
 B_C&=A-\widetilde{\operatorname{Cov}}_{V\setminus C,0}(s),
       \qquad s_i=\sqrt{q_i}\sigma_i,\\
 M_C&=\sum_{i\in C}q_i=\operatorname{tr}B_C,\qquad
 d_C(h)_i=\sqrt{q_i}\,\delta_i^C(h),\\
 U_k(h)&=E_{Q_k}[R_C(h)^2B_C],\qquad
 f_k=\sqrt{q_k}F_k,\qquad
 \mathfrak A_k(z)=2f_kU_k(\sqrt q\,z).
 \end{split}
 \tag{MCC30}
\]
The finite zero-field ferromagnetic domain comparison makes each entry of \(B_C\) nonnegative and increasing with \(C\), as explicitly used in TG34. This is entrywise order, not positive-semidefinite order of \(B_C\). It follows, for example, by decreasing to zero the couplings touching the deleted set and using the zero-field correlation comparison; a deleted pin has zero extended correlation.

The original RP initial fourth-tensor identity is
\[
 \mathfrak A_{kij}(0)=-\kappa_{4,0}(X,s_k,s_i,s_j),\qquad
 T_0=\sum_{kij}\mathfrak A_{kij}(0)^2 .
\]
For active roots \(f_k>0\), put
\[
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{MCC31}
\]
Every supported component contains \(k\), so \(g_k(C,D)\ge q_k^2>0\). If an active root exists, \(T_0>0\) and \(\Pi_0\) is exactly the original probability measure. Otherwise the source tensor vanishes and no normalized ratio is formed. All statements below about \(\Pi_0,T_0^{-1}\) concern the nontrivial case.

## 8. A score payment after the original component and pair sums

Applying the proved curvature inequality coordinate by coordinate and multiplying by the original \(q_i\ge0\) gives, at every real field,
\[
 \boxed{\quad
 E_{Q_k}[R_C^2\phi(C)\|d_C\|^2]
 \le E_{Q_k}[R_C^2\phi(C)M_C]
 \quad}
 \tag{MCC32}
\]
for every fixed nonnegative increasing mark. This is a joint component/score inequality. It is not validly replaced by an inequality for each individual component.

Fix \(k,D\) and use the mark \(\phi(C)=g_k(C,D)\), which is nonnegative and increasing. Only after applying MCC32 do we multiply by \(Q_k(D)R_D(h)^2\) and sum over \(D\), then over the original root weights. With
\(S_{CD}(h)=R_C(h)^2R_D(h)^2\), this gives
\[
 \begin{split}
 E_{\Pi_0}[S_{CD}\|d_C\|^2]
     &\le E_{\Pi_0}[S_{CD}M_C],\\
 E_{\Pi_0}[S_{CD}\{\|d_C\|^2+\|d_D\|^2\}]
     &\le E_{\Pi_0}[S_{CD}(M_C+M_D)].
 \end{split}
 \tag{MCC33}
\]
The second line uses exchange of the two original component labels. Both components and all scores use the same field. In particular no field-dependent factor \(R_D^2\) was silently included in the fixed mark being differentiated.

We now use the **separate, already proved** TG component domination on this same graph class: a nonnegative increasing mark has tilted \(Q_k\) mass at most its zero-field mass. Applied successively to a nonnegative separately increasing pair mark, it compares the original \(Q_k\otimes Q_k\) double sum. The marks \(g_k\) and \(g_k(M_C+M_D)^2\), including \(g_k(\tau_C+\tau_D)\) with \(\tau_C=\|B_C\|_{\rm HS}^2\), are separately increasing. Therefore the inherited TG38 and DC7 payment imply pointwise
\[
 \begin{split}
 \ell(z)&:=E_{\Pi_0}S_{CD}(\sqrt q\,z)
       =\|\mathfrak A(z)\|_{\rm HS}^2/T_0\le1,\\
 E_{\Pi_0}\!\left[S_{CD}
       \{(M_C+M_D)^2+\tau_C+\tau_D\}\right]
       &\le d(\rho)=6+12\rho+18\rho^2 .
 \end{split}
 \tag{MCC34}
\]
The zero-field constants are inherited DC constants, not reproved or enlarged here. No assertion about a ratio mark being increasing is needed: its complete product with \(g_k\) is what is compared.

Cauchy–Schwarz under the positive finite measure \(S_{CD}\Pi_0\), whose mass is \(\ell(z)\), and MCC33 yield the pointwise bound
\[
 E_{\Pi_0}[S_{CD}\{\|d_C\|^2+\|d_D\|^2\}]
 \le E_{\Pi_0}[S_{CD}(M_C+M_D)]
 \le\sqrt{d(\rho)\ell(z)}\le6.
 \tag{MCC35}
\]
No pair measure has been normalized in this inequality.

Differentiation of the fixed matrix average gives
\(\partial_{z_\ell}U_k=-2E_{Q_k}[R_C^2B_C(d_C)_\ell]\).
Expanding the original component means inside the square, with all ordered labels, gives exactly
\[
 \begin{split}
 \frac{\|\nabla_z\mathfrak A(z)\|_{\rm HS}^2}{T_0}
 &=4E_{\Pi_0}[S_{CD}\langle d_C,d_D\rangle]\\
 &\le2E_{\Pi_0}[S_{CD}
                   \{\|d_C\|^2+\|d_D\|^2\}]\\
 &\le2\sqrt{d(\rho)\ell(z)}\le12.
 \end{split}
 \tag{MCC36}
\]
The first line is nonnegative because it is the displayed full square, not because every individual scalar product is nonnegative. The next line is the elementary bound \(2\langle d_C,d_D\rangle\le\|d_C\|^2+\|d_D\|^2\). No individual-pair matrix spectral comparison, Jensen replacement of the component mean square, or positive-semidefinite assertion for \(B_C\) occurs.

## 9. One actual output and its original pair normalizer

For the original experiment, let \(O_t=t s+B_t^{\rm raw}\), where the Brownian noise is independent of one original spin sample, and let \(h(t)=\sqrt q\,O_t\). On the full \(\mathbb R^I\), its density is
\[
 p_t(z)=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_V(\sqrt q\,z),
 \qquad q_\Sigma=\sum_{i\in I}q_i,\qquad t>0 .
 \tag{MCC37}
\]
For every original pair retain
\[
 N_{CD}(t)=E_{P_t}S_{CD}(h(t))>0,\qquad
 \nu_{CD,t}(dz)=\frac{p_t(z)S_{CD}(\sqrt q\,z)}{N_{CD}(t)}\,dz .
\]
The exact unnormalized density is
\[
 p_tS_{CD}
 =\varphi_t e^{-tq_\Sigma/2}
   \frac{\zeta_{V\setminus C}^{\,2}\zeta_{V\setminus D}^{\,2}}
        {\zeta_V^{\,3}}
 =e^{-t(M_C+M_D)}
      \frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3},
 \tag{MCC38}
\]
where \(p^0_{C,t}=\varphi_t e^{-t(q_\Sigma-M_C)/2}
\zeta_{V\setminus C}(\sqrt q\,z)\) is the induced-complement signal with zero signal on the deleted observed coordinates. All densities use the same full space. Finite spin sums and Gaussian tails justify every integral below.

Averaging MCC33–36 under this one actual law, and writing
\(\mathcal L(t)=E_{\Pi_0}N_{CD}(t)=E_{P_t}\ell(O_t)\), gives
\[
 \boxed{\begin{split}
 E_{\Pi_0}\!\left[N_{CD}(t)\,
 E_{\nu_{CD,t}}(\|d_C\|^2+\|d_D\|^2)\right]
 &\le E_{\Pi_0}[N_{CD}(t)(M_C+M_D)]\\
 &\le\sqrt{d(\rho)\mathcal L(t)}\le6,\\
 \frac{E_{P_t}\|\nabla_z\mathfrak A(O_t)\|_{\rm HS}^2}{T_0}
 &\le2\sqrt{d(\rho)\mathcal L(t)}\le12 .
 \end{split}}
 \tag{MCC39}
\]
For the middle comparison, apply Cauchy–Schwarz to \(S_{CD}\,dP_t\,d\Pi_0\) and use the inherited mass-square payment, or average the pointwise inequality and use concavity of the square root. This is neither a bare \(\Pi_0\) average of normalized pair expectations nor a bound on \(E_{\nu_{CD,t}}\|d_C\|^2\) for each pair. Every \(N_{CD}\) is restored. No source-column Gram law replaces \(\Pi_0\). At \(t=0\), the score and gradient are zero; no positive-density definition of \(\nu_{CD,0}\) is required.

## 10. Integrated gradient and fixed-matrix continuity

The innovation form of the actual observation is
\[
 dO_t=m^s(O_t)\,dt+dW_t,\qquad
 m^s(z)=E_{\sqrt q\,z}s .
\]
This follows from finite Bayes conditioning of the spin signal; \(W\) is the observation innovation Brownian motion, not the raw noise asserted to remain independent after conditioning. For a smooth function of \(z\), the generator is
\(\mathscr L=\tfrac12\Delta_z+m^s\cdot\nabla_z\).

The coordinate identity MCC8 gives the exact drift
\[
 d\mathfrak A(O_t)=-b(O_t)\,dt+\nabla_z\mathfrak A(O_t)\,dW_t,\qquad
 b_k(z)=2f_kE_{Q_k}[R_C^2B_C\{M_C-\|d_C\|^2\}].
 \tag{MCC40}
\]
The new curvature theorem, applied to each \(B_C(i,j)\), makes every entry of \(b\) nonnegative. The negative score-square term cannot be dropped to obtain this sign. After the sign is proved, its upper bound follows by dropping that term and applying TG to the increasing mark \(B_C(i,j)M_C\):
\[
 0\le b(z)\le b_0,\qquad
 (b_0)_k=2f_kE_{Q_k}[B_CM_C],\qquad
 0\le\mathfrak A(z)\le\mathfrak A(0)
 \quad\hbox{entrywise}.
 \tag{MCC41}
\]
The final comparison is the inherited TG fixed-matrix theorem, not a consequence of the sign of a single derivative.

Set \(\mathscr D_t=\mathfrak A(0)-\mathfrak A(O_t)\).
It is entrywise between zero and \(\mathfrak A(0)\), and
\(E\mathscr D_t=\int_0^tEb(O_s)\,ds\le t b_0\).
The pointwise gradient bound MCC36 makes the finite-dimensional martingale square integrable on every finite interval. Itô's formula and the sign of both factors in its drift give
\[
 \begin{split}
 E\|\mathscr D_t\|_{\rm HS}^2
 &=2E\int_0^t\langle\mathscr D_s,b(O_s)\rangle_{\rm HS}\,ds
   +E\int_0^t\|\nabla_z\mathfrak A(O_s)\|_{\rm HS}^2\,ds,\\
 E\|\mathscr D_t\|_{\rm HS}^2
 &\le\langle\mathfrak A(0),E\mathscr D_t\rangle_{\rm HS}
 \le t\langle\mathfrak A(0),b_0\rangle_{\rm HS}.
 \end{split}
 \tag{MCC42}
\]
The second line first uses
\((\mathscr D_t)_{kij}^2\le\mathfrak A_{kij}(0)(\mathscr D_t)_{kij}\) for every entry. It is not a matrix order.

The original component sums give
\[
 \frac{\langle\mathfrak A(0),b_0\rangle_{\rm HS}}{T_0}
 =E_{\Pi_0}M_C
 =\tfrac12E_{\Pi_0}(M_C+M_D)
 \le\tfrac12\sqrt{d(\rho)}\le3 .
 \tag{MCC43}
\]
This proves both bounds MCC2. It also gives the likelihood-only lower estimate
\[
 \max\{0,1-t\sqrt{d(\rho)}\}\le\mathcal L(t)\le1,
 \tag{MCC44}
\]
since
\(\mathcal L(t)=1-2\langle\mathfrak A(0),E\mathscr D_t\rangle/T_0
+E\|\mathscr D_t\|^2/T_0\).
No monotonicity of \(\mathcal L(t)\) in time is asserted. The integrated estimate is not a pointwise \(O(t)\) bound for the gradient at a specified time.

## 11. Exact sign update and the still positive variance term

The curvature has a finite conditional interpretation. From any old posterior field \(h\), append one physical Gaussian increment
\(\Delta h_i=v\sigma_i+\sqrt v\,Z\), with \(v=uq_i\ge0\), independent of the old record conditional on the spin. Its magnitude \(a=|\Delta h_i|\) has the same folded Gaussian law for either value of \(\sigma_i\); thus it is independent of the old record and of the entire spin configuration. For \(v>0\), conditional on \(a\), with \(\theta=\tanh a\) and \(m=m_i(h)\),
\[
 \Pr(\varepsilon=e\mid h,a)=\frac{1+e\theta m}{2},
 \qquad \varepsilon=\operatorname{sign}(\Delta h_i).
\]
This follows directly by dividing the two Gaussian densities at \(a,-a\). For \(v=0\), set \(a=\theta=0\).

Put \(\lambda=\theta^2/(1-\theta^2m^2)\). For any scalar mark the exact quadratic representation, or direct substitution of the two updated means, gives
\[
 E_\varepsilon[U^\phi(h+\varepsilon a e_i)\mid h,a]
       =U^\phi(h)-\lambda\mathcal G_i^\phi(h)
       \le U^\phi(h)
 \tag{MCC45}
\]
on the proved graph class. This is an actual sign average with its old-bias probabilities, not a uniform sign average.

For the fixed matrix mark, define
\[
 D_i=E_{Q_k}[R_C^2B_C\delta_i^C],\qquad
 \mathbf G_i=E_{Q_k}[R_C^2B_C\{I_i^C-(\delta_i^C)^2\}],\qquad
 U=U_k(h).
\]
The component ratio update is
\[
 \frac{R_C(h+\varepsilon a e_i)^2}{R_C(h)^2}
 =1-\frac{2\varepsilon\theta\delta_i^C}{1+\varepsilon\theta m}
   -\frac{\theta^2\{I_i^C-(\delta_i^C)^2\}}
          {(1+\varepsilon\theta m)^2}.
\]
Averaging this identity, and applying the elementary variance formula for its two values, gives
\[
 E_\varepsilon\|U_k(h+\varepsilon a e_i)\|_{\rm HS}^2
 =\|U-\lambda\mathbf G_i\|_{\rm HS}^2
   +4\lambda\|D_i-\lambda m\mathbf G_i\|_{\rm HS}^2 .
 \tag{MCC46}
\]
This rederives the SU identity within the present candidate. The new theorem supplies \(\mathbf G_i\ge0\) entrywise. It does not remove the positive square in MCC46 or the positive \(\lambda^2\|\mathbf G_i\|^2\) inside its first term. Thus no conditional second-moment contraction or MC9 is inferred.

## 12. Remaining moving matrix and provenance

The original actual posterior fourth tensor has the RP representation
\[
 -\kappa_{4,h}(X,s_k,s_i,s_j)
 =2f_kE_{Q_k}[R_C(h)^2(H_C(h))_{ij}],
 \qquad
 H_C(h)=\operatorname{Cov}_h(s)-\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s)
                   -2d_C(h)d_C(h)^{\mathsf T}.
 \tag{MCC47}
\]
Its first matrix difference is \(\nabla_zd_C\), generally signed. The derivative controlled in MCC36–42 is instead
\(\nabla_zE_{Q_k}[R_C^2B_C(0)]\). The paid \(g_k\)-weighted score energy does not cancel the inverse \(g_k\) in the original moving-tensor pair kernel. Neither the moving matrix nor that kernel is replaced by its initial value.

The author used RP's original finite covariance representation, the exact TG current/field factorization and its separately proved component domination, and the already paid DC mass-square constant. The new coordinate-concavity, triangle, gluing, score, gradient and integrated-time arguments have been written in full above. Core coordinate concavity needs no new external correlation theorem beyond the inherited original covariance identity. TG's external DSS input is used only through its stated, already reviewed domination theorem when propagating the old fees.

Earlier own-scratch floating-point upset/entry probes and exact-rational polynomial probes helped select the route. They are not premises of any inequality here. In particular finitely many graphs or field samples do not prove \(\mathsf C\) on a general graph; the present all-coupling triangle proof is analytic. The diagnostic files, precise source identities and actually read ranges are recorded in the separate source ledger. The unfrozen SU checkpoint is background only; its used finite update was rederived in Section 11.

No assertion from the newer C4 candidate is used. No frozen ALB, AC, MC, FCM, CHD, TG or review object is changed. This candidate adds no independent vote to any predecessor. It requires a complete nonauthor review of its own actual main/source/freeze bytes before adoption. No infinite-volume, complete-record, fixed-\(R\), or three-dimensional passage is newly proved or retracted here.

