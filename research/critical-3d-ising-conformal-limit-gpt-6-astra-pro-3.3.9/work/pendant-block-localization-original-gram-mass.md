# Terminal-local cyclic-block costs in the original common-output Gram mass

Ising **3.3.9**, 2026-10-12 UTC. Candidate **PLM-author-v1**. Sole new mathematical author: **/root/repeated_sector_bounds**. Root assigned the original actual first-mass problem and its preservation requirements; it supplied no formula, proof step or repair. During formation it received a status notice, not this manuscript. No complete nonauthor review has been designated or completed at this author freeze.

For a paid connected core with arbitrarily many single-vertex attached general graphs, the original actual Gram mass and its first two component-mass moments have constants independent of the number of attachments. The cost depends on a uniform cost of one attachment and on the finite number of source/root/matrix/mass labels. Every original source coordinate and every positive observation rate remains. The result is after the original current and Gram averages under one common actual output.

The exact current gluing and centered vacuum identity are old TG19–TG27, explicitly reused in BGL9–BGL11. BGL supplied the finite general-graph atom cost. The addition here is to remove unlabelled pendant pieces exactly before applying those costs, prove that the fixed deleted two-point kernel has the required locality, and perform the full original Gram and mass sums with this localization. This is not a new general increasing-component domination theorem. General critical cubic boxes and the original moving signed tensor remain unpaid.

## 1. Finite original experiment and permitted decomposition

Let the positive-coupling support of the finite loopless zero-field free Ising graph \(\mathcal G=(V,E,J)\) be connected, with finite \(J_e>0\) on its support. Zero-coupling edges may be erased, since their currents are identically zero. A singleton graph is allowed. Write
\[
 V=V_\circ\ \dot\cup\ \coprod_{b\in\mathcal B}W_b,\qquad
 H_b=\mathcal G[W_b\cup\{v_b\}],\quad v_b\in V_\circ .
 \tag{PLM1}
\]
The induced core \(\mathcal G_\circ=\mathcal G[V_\circ]\) is nonempty and connected. The \(W_b\) are disjoint. Every edge from \(W_b\) to its complement ends at its one attachment vertex \(v_b\), and every \(H_b\) is connected. Different pieces may share their attachment vertex; their interiors and edges do not intersect. The core and pieces can have arbitrary finite couplings and cycles.

For any induced domain \(A\), use the normalized spin partition \(Z_A(h)=2^{-|A|}\sum_{\sigma_A}e^{\sum_{e\subset A}J_e\sigma_e+h\cdot\sigma_A}\), \(Z_\varnothing=1\), and \(\zeta_A(h)=Z_A(h)/Z_A(0)\). The original endpoint law is
\[
 Q^{\mathcal G}_{xk}(C)=
 \frac{W_{xk}^{\mathcal G}(C)Z_{V\setminus C}(0)^2}
 {G^{\mathcal G}_{xk}Z_V(0)^2},\qquad
 R_C^{\mathcal G}(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)} .
 \tag{PLM2}
\]
Here \(W_{xk}(C)\) sums the complete integer current pair with source boundaries \(\{x\}\triangle\{k\}\) and \(\varnothing\), whose union root component is all of \(C\). Both physical endpoints are retained when parity cancels. In particular the repeated-root singleton has its usual positive weight. Exterior vacuum partitions are squared; positive even currents are not removed. Connectedness gives \(G_{xk}>0\).

Use a nonzero full source \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), \(F_k=\sum_xw_xG_{xk}>0\), and fixed finite \(q_i\ge0\). Define
\[
 \begin{gathered}
 a_{kx}=\frac{w_xG_{xk}}{F_k},\qquad Q_k=\sum_xa_{kx}Q_{xk},\qquad
 f_k=\sqrt{q_k}F_k,\qquad s_i=\sqrt{q_i}\sigma_i,\\
 \mathsf b_{ij}^{\mathcal G}(C)=G^{\mathcal G}_{ij}
      -G^{V\setminus C}_{ij},\qquad
 B_C(i,j)=\sqrt{q_iq_j}\,\mathsf b_{ij}^{\mathcal G}(C),\\
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 T_0=4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \end{gathered}
 \tag{PLM3}
\]
Deleted correlations are zero-extended, all sums are ordered, and all coincidences remain. The equality with the complete original fourth-cumulant squared norm is the inherited RP/TG/BGL identity. For each active root \(q_k>0\), the original support has \(g_k(C,D)\ge q_k^2>0\), so \(T_0>0\) if \(I=\{q_i>0\}\) is nonempty. If \(I\) is empty, only the raw zero tensor is asserted and no normalized \(\Pi_0\) is formed. Below \(I\ne\varnothing\).

Put \(M_C=\sum_{i\in C}q_i\), \(\mathcal M_0=\mathcal L\), and, for integers \(r\ge0\),
\[
 \begin{split}
 \mathcal M_r(h)&=E_{\Pi_0}
       [R_C^{\mathcal G}(h)^2R_D^{\mathcal G}(h)^2(M_C+M_D)^r],\\
 \mathcal M_r(t)&=E_{P_t}\mathcal M_r(\sqrt q\,O_t),\qquad
 O_t=t s+B_t^{\rm raw},\\
 p_t(z)&=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_V(\sqrt q\,z),\qquad
 p^0_{C,t}(z)=\varphi_t(z)e^{-t(q_\Sigma-M_C)/2}
                  \zeta_{V\setminus C}(\sqrt q\,z),\\
 E_{P_t}R_C^2R_D^2&=e^{-t(M_C+M_D)}
       \int (p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}\,dz
       \quad(t>0),\qquad q_\Sigma=\sum_{i\in I}q_i .
 \end{split}
 \tag{PLM4}
\]
There is one original spin and one common actual output. Deleted coordinates keep their pure noise. No rate is changed in the proof, and \(q_\Sigma\) is not bounded or set to one. At zero use \(O_0=0\), \(R_C=1\), and the exact initial \(\mathcal M_r(0)=E_{\Pi_0}(M_C+M_D)^r\).

## 2. Exact removal of an unlabelled attached piece

Suppose first \(\mathcal G=\mathcal G_1\cup H\), with intersection exactly \(\{v\}\), and both endpoints \(x,k\) in \(\mathcal G_1\). In the original normalized current pair the restrictions to the two edge sets are independent. Their marked component sets \(C_1,C_H\) have laws \(Q^1_{xk}\) and \(Q^H_{vv}\). This is the TG19 parity/product-weight identity. The global component is \(C_1\) if \(v\notin C_1\), and \(C_1\cup C_H\) otherwise.

For \(W=H\setminus\{v\}\), put \(u=h|_W\), \(b_i=J_{vi}\) on \(W\), and
\[
 \lambda_H(u)=\frac12\log\frac{Z_W(u+b)}{Z_W(u-b)},\qquad
 h_1'=h|_{V_1}+\lambda_H(u)e_v,\qquad
 h_H^*|_W=u,\quad h_H^*(v)=-\lambda_H(u).
 \tag{PLM5}
\]
Exact root-spin summation centers the \(H\)-root under \(h_H^*\). TG25–TG27, or equivalently the displayed BGL10 identities and the original polarized covariance identity, give
\[
 \begin{gathered}
 (R_{C_1}^{\mathcal G}(h))^2=(R_{C_1}^{1}(h_1'))^2
       \quad(v\notin C_1),\\
 (R_{C_1\cup C_H}^{\mathcal G}(h))^2
       =(R_{C_1}^{1}(h_1'))^2(R_{C_H}^{H}(h_H^*))^2
       \quad(v\in C_1),\\
 E_{Q^H_{vv}}(R_{C_H}^{H}(h_H^*))^2
       =\operatorname{Var}_{H,h_H^*}(\sigma_v)=1.
 \end{gathered}
 \tag{PLM6}
\]
These equations include both squared exterior partitions and the shared-spin normalization. They do not require any increasing-mark domination theorem on \(H\). The last equality is specific to this centered repeated-root vacuum channel; it is not a normalization of the original global channel.

Consequently, for every real function \(\psi\) of the retained set \(C\cap V_1\),
\[
 \boxed{\quad
 E_{Q_{xk}^{\mathcal G}}[(R_C^{\mathcal G}(h))^2\psi(C\cap V_1)]
 =E_{Q_{xk}^{1}}[(R_{C_1}^{1}(h_1'))^2\psi(C_1)] .
 \quad}
 \tag{PLM7}
\]
Indeed \(\psi(C_1)\) is constant during the \(C_H\)-sum in both cases of PLM6; the no-hit case sums the original \(Q^H_{vv}\) mass one, and the hit case uses the last equality of PLM6. All sets are finite. At zero field \(\lambda_H(0)=0\); the same current restriction yields the unweighted pushforward \(C\cap V_1\sim Q^1_{xk}\). No statement identifying the complete discarded currents is needed.

The fixed zero-field deletion kernel also localizes. For every subset \(C\subseteq V\) and \(i,j\in V_1\),
\[
 G^{\mathcal G}_{ij}=G^1_{ij},\qquad
 G^{V\setminus C}_{ij}=G^{V_1\setminus(C\cap V_1)}_{ij},\qquad
 \mathsf b_{ij}^{\mathcal G}(C)=\mathsf b_{ij}^{1}(C\cap V_1).
 \tag{PLM8}
\]
If an index is deleted, both sides of the middle equality have the zero-extension value. Otherwise, when \(v\) survives, the surviving portion of \(H\) has only that one retained spin as boundary. Its zero-field spin sum conditioned on \(\sigma_v=+1\) or \(-1\) is the same by flipping every remaining \(W\)-spin; this constant cancels from normalized retained correlations. When \(v\) is deleted, the remaining part of \(H\) is disconnected and cancels instead. This proves PLM8 even when the induced surviving part of \(H\) is disconnected, and for arbitrary \(C\), not only supported current components.

PLM7 is an immediate specialization of the old TG identities. PLM8 is the elementary zero-field single-attachment cancellation needed for its fixed deletion mark. The use below does not assume either identity for a multiply attached piece or for a moving nonzero-field deletion covariance.

## 3. Costs determined by the actual finite labels

For a graph \(K\), use BGL's property \(\mathsf D_c(K)\):
\[
 E_{Q^K_{xk}}[(R_C^K(h))^2\phi(C)]
       \le c\,E_{Q^K_{xk}}\phi(C)
 \quad\text{for every finite real field and nonnegative increasing }\phi .
 \tag{PLM9}
\]
Assume known constants \(c_\circ\ge1,d_b\ge1\) such that
\(\mathsf D_{c_\circ}(\mathcal G_\circ)\) and \(\mathsf D_{d_b}(H_b)\) hold. These are original endpoint comparisons. BGL5–BGL7 always supply \(d_b=\max_{x,k\in H_b}Q^{H_b}_{xk}(H_b)^{-1}<\infty\). Smaller already paid costs may be used: edges and triangle assemblies have the old TG cost one; BGL8 multiplies costs at a single vertex. No optimality of an assigned cost is asserted.

For a finite set of labelled vertices \(S\subseteq V\), define
\[
 \mathcal B(S)=\{b:W_b\cap S\ne\varnothing\},\qquad
 U(S)=V_\circ\cup\bigcup_{b\in\mathcal B(S)}W_b,\qquad
 \omega(S)=\prod_{b\in\mathcal B(S)}d_b .
 \tag{PLM10}
\]
The interiors \(W_b\) are disjoint, so \(|\mathcal B(S)|\le|S|\). Attachment vertices belong to the core and alone do not incur their pendant costs. Removing all unselected pieces one by one in PLM7 induces the deterministic field
\[
 h^{U(S)}_i=h_i+
 \mathbf1_{\{i\in V_\circ\}}
       \sum_{\substack{b\notin\mathcal B(S)\\v_b=i}}\lambda_{H_b}(h|_{W_b}) .
 \tag{PLM11}
\]
Each summand depends only on its removed interior field, so pieces sharing an attachment cause no ambiguity. The retained graph has \(\mathsf D_{c_\circ\omega(S)}\) by BGL8. Every source or test label in \(S\) remains. The field in PLM11 is a deterministic algebraic function of the full original field; no actual observation law on \(U(S)\) is introduced.

For an ordered list \(\mathbf p=(p_1,\ldots,p_m)\), with repetitions allowed and with the empty product equal to one, set
\[
 u_{xk}^{ij}(\mathbf p;h)
 =E_{Q^{\mathcal G}_{xk}}\left[
       (R_C^{\mathcal G}(h))^2\mathsf b_{ij}^{\mathcal G}(C)
                      \prod_{a=1}^m\mathbf1_{\{p_a\in C\}}\right],
 \qquad S_{xk}^{ij}(\mathbf p)=\{x,k,i,j,p_1,\ldots,p_m\}.
 \tag{PLM12}
\]
All these quantities are nonnegative. The fixed kernel is increasing under deletion by the inherited zero-field ferromagnetic domain comparison. The product of its nonnegative entries and the pin indicators is likewise increasing.

Apply PLM7 and PLM8 to the complement of \(U(S_{xk}^{ij}(\mathbf p))\), then PLM9 on that retained graph, then the zero-field unweighted restriction in PLM7. This proves
\[
 \boxed{\quad
 u_{xk}^{ij}(\mathbf p;h)
 \le c_\circ\,\omega(S_{xk}^{ij}(\mathbf p))\,
                  u_{xk}^{ij}(\mathbf p;0).
 \quad}
 \tag{PLM13}
\]
The source endpoint \(x\) is included even when \(q_x=0\). Repeated endpoints \(x=k\), diagonal matrix indices \(i=j\), and repeated pins are included. If the zero-field right-hand mark is zero, the same comparison proves its tilted value is zero; no quotient by a mark expectation is formed.

Restore the full original source by defining \(u_k^{ij}(\mathbf p;h)=\sum_xa_{kx}u_{xk}^{ij}(\mathbf p;h)\). Then
\[
 u_k^{ij}(\mathbf p;h)
 \le c_\circ\sum_xa_{kx}\omega(S_{xk}^{ij}(\mathbf p))
                      u_{xk}^{ij}(\mathbf p;0).
 \tag{PLM14}
\]
The endpoint weights are the original \(a_{kx}=w_xG_{xk}/F_k\). The retained set can depend on \(x\); no new source vector, local \(F_k\), or field-dependent mixture is used.

## 4. Full original Gram and mass sums

For \(r\ge0\), let \(\boldsymbol\ell=(\ell_1,\ldots,\ell_r)\in V^r\), with the singleton empty list for \(r=0\). At split \(m\in\{0,\ldots,r\}\), put \(\boldsymbol\ell^-=(\ell_1,\ldots,\ell_m)\), \(\boldsymbol\ell^+=(\ell_{m+1},\ldots,\ell_r)\). Expanding the one Gram factor, the ordinary binomial, and both powers of component mass gives the exact identity
\[
 \mathcal M_r(h)=\frac4{T_0}\sum_k f_k^2\sum_{i,j}q_iq_j
 \sum_{m=0}^r\binom rm
 \sum_{\boldsymbol\ell\in V^r}\left(\prod_{a=1}^r q_{\ell_a}\right)
 u_k^{ij}(\boldsymbol\ell^-;h)
 u_k^{ij}(\boldsymbol\ell^+;h).
 \tag{PLM15}
\]
Both current means in each product use the same fixed global \(h\). This is an expansion of the original \(Q_k\otimes Q_k\), not a factorization of the two actual outputs. The kernel factor \(q_iq_j\) comes from the two \(\sqrt{q_iq_j}\) matrix entries. Ordered pin sums retain coincidences; zero rates simply give zero coefficients.

The terminal-local fee, still using the original source weights and complete initial tensor denominator, is
\[
 \begin{split}
 \mathcal K_r={}&\frac4{T_0}\sum_k f_k^2\sum_{i,j}q_iq_j
 \sum_{m=0}^r\binom rm
 \sum_{\boldsymbol\ell\in V^r}\left(\prod_{a=1}^r q_{\ell_a}\right)
 \sum_{x,y}a_{kx}a_{ky}\\
 &\ \cdot\omega(S_{xk}^{ij}(\boldsymbol\ell^-))
          \omega(S_{yk}^{ij}(\boldsymbol\ell^+))
 u_{xk}^{ij}(\boldsymbol\ell^-;0)
 u_{yk}^{ij}(\boldsymbol\ell^+;0).
 \end{split}
 \tag{PLM16}
\]
Every summand is nonnegative. Setting both \(\omega\)'s to one gives exactly \(E_{\Pi_0}(M_C+M_D)^r\), not an unnormalized replacement. Applying PLM14 to both factors of PLM15 proves, for every finite real \(h\) and every finite \(t\ge0\),
\[
 \boxed{\quad
 \mathcal M_r(h)\le c_\circ^2\mathcal K_r,\qquad
 \mathcal M_r(t)\le c_\circ^2\mathcal K_r .
 \quad}
 \tag{PLM17}
\]
The second inequality integrates the first under precisely PLM4. Thus the same actual \(P_t^{-3}\) and original \(\Pi_0,T_0\) are retained. There is no \(\sup_{C,D}\) or single-pair bound.

This fee is always at most the old all-piece product fee:
\[
 E_{\Pi_0}(M_C+M_D)^r\le\mathcal K_r
 \le\left(\prod_{b\in\mathcal B}d_b\right)^2
             E_{\Pi_0}(M_C+M_D)^r .
 \tag{PLM18}
\]
More usefully, let \(d_*=\max(\{1\}\cup\{d_b:b\in\mathcal B\})\), so \(d_*=1\) when no pendant piece is present. The two sets in each summand of PLM16 have cardinalities at most \(m+4\) and \(r-m+4\). Hence their cost product is at most \(d_*^{r+8}\), independently of \(|\mathcal B|\), and
\[
 \boxed{\quad
 \mathcal M_r(t)\le c_\circ^2d_*^{r+8}
                  E_{\Pi_0}(M_C+M_D)^r,\qquad r=0,1,\ldots .
 \quad}
 \tag{PLM19}
\]
The exponent eight counts two original source endpoints separately and the shared root and two matrix labels on each side. It is a safe bound, not a claim of sharpness. Repeated labels or labels in the core only reduce the actual fee. This proof does not pay arbitrary nonnegative increasing marks of all pendant vertices with one uniform constant.

For numerical first and second moments assume the original adaptation \(q_iF_i\le w_i\). Connectedness gives \(f_i>0\) on \(I\), and \(Af\le f\) for \(A_{ij}=\sqrt{q_iq_j}G_{ij}\); the symmetric Schur bound gives \(\rho=\|A\|_{\rm op}\le1\). The original initial inequalities \(E_{\Pi_0}(M_C+M_D)\le2(\rho+1)\) and \(E_{\Pi_0}(M_C+M_D)^2\le6+12\rho+18\rho^2\) are the previously paid GL22/DC7 bounds, used at exactly the scope recalled in BGL17. Therefore PLM19 yields
\[
 \boxed{\begin{split}
 \mathcal L(t)&\le c_\circ^2d_*^8,\\
 \mathcal M_1(t)&\le 2(\rho+1)c_\circ^2d_*^9
                         \le4c_\circ^2d_*^9,\\
 \mathcal M_2(t)&\le(6+12\rho+18\rho^2)c_\circ^2d_*^{10}
                         \le36c_\circ^2d_*^{10},\\
 E_{\Pi_0}E_{P_t}[R_C^2R_D^2\{1+(M_C+M_D)^2\}]
                   &\le37c_\circ^2d_*^{10}.
 \end{split}}
 \tag{PLM20}
\]
These hold for every finite observation strength. The adaptation is invoked on the unchanged full graph, not on a separately retuned retained experiment. Higher initial moments in PLM19 are explicit inputs; no new all-order initial moment theorem or linear exponential-mass bound is asserted.

## 5. An unbounded number of cyclic pieces at the original lattice parameters

Here is an induced nearest-neighbor subgraph of \(\mathbb Z^3\) with maximum degree three. For \(n\ge1\), its core is the spine
\[
 V_{\circ,n}=\{(j,0,0):0\le j\le5n\}.
 \tag{PLM21}
\]
For every \(b=1,\ldots,n\), attach the vertex \((5b,1,0)\) and the six ladder vertices
\[
 L_b=\{(5b+a,y,0):a\in\{0,1,2\},\ y\in\{2,3\}\}.
 \tag{PLM22}
\]
Take all induced nearest-neighbor edges, with the same original positive finite critical coupling \(\beta_c\). Each ladder has two squares sharing an edge. Its two-edge path to the spine meets the spine only at \(v_b=(5b,0,0)\). The spacing five prevents edges between distinct interiors. The graph has \(12n+1\) vertices, \(14n\) edges, and \(2n\) independent cycles; no maximum-degree growth is used.

The spine is a TG cost-one graph. A pendant piece is the isolated six-vertex ladder \(L\) joined to two cost-one edges at single vertices, so BGL8 allows the same cost \(d=c(L)\) for every piece. The ladder itself is a general block: its two squares share an edge and are not a one-vertex gluing of paid squares. BGL7 gives
\[
 1<d=c(L)\le e^{14\beta_c}b_\beta^{-5},\qquad
 b_\beta=\min(1,\beta_c,\beta_c^2/2)>0 .
 \tag{PLM23}
\]
Strict \(d>1\) follows because the repeated-root vacuum pair has a positive proper singleton atom on this non-singleton connected finite graph, so its full-component probability is below one. Only finiteness and the displayed upper bound are needed.

For every real \(R\ge1\), keep every source and observer with the exact original Gaussian prescription
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 \lambda_R=\sum_{z\in\mathbb Z^3}w_R(z)G_{\rm crit}(0,z),\qquad
 q_R(x)=w_R(x)/\lambda_R\quad(x\in\Gamma_n).
 \tag{PLM24}
\]
All these finite source and observation weights are strictly positive. The inherited homogeneous GM5 convolution ceiling, used in the exact BGL19 argument, and free-domain comparison give
\[
 F_{R,i}^{\Gamma_n}
 \le\sum_{x\in\mathbb Z^3}w_R(x)G_{\rm crit}(i,x)
 \le\lambda_R,\qquad q_R(i)F_{R,i}^{\Gamma_n}\le w_R(i).
 \tag{PLM25}
\]
This uses the original infinite critical \(G_{\rm crit}\) and \(\lambda_R\). There is no finite-graph Fourier equality or substitution of a finite susceptibility. The existing convolution theorem is an explicit inherited input, not a new infinite-volume passage.

Apply PLM20 with \(c_\circ=1,d_*=d\):
\[
 \boxed{\quad
 \sup_{n\ge1,\ R\ge1,\ t\ge0}\mathcal L_{n,R}(t)\le d^8,\qquad
 \sup_{n,R,t}\mathcal M_{1,n,R}(t)\le4d^9,\qquad
 \sup_{n,R,t}\mathcal M_{2,n,R}(t)\le36d^{10}.
 \quad}
 \tag{PLM26}
\]
Each supremum over time means all finite times, and each expectation retains that model's full original \(T_0,\Pi_0,Q_k,F,q_R,P_t\). The combined \(1+M^2\) budget is at most \(37d^{10}\). The old assigned all-piece product would be \(d^n\); PLM26 pays the actual root-summed budget independently of \(n\). This comparison of sufficient bounds is not a lower bound on an optimal domination constant or an assertion that an actual budget diverges.

The family has increasingly many genuine general cyclic blocks and strictly positive rates on every original vertex. It does not exhaust three-dimensional space. Its single-attachment structure is the exact hypothesis being used, not a property of critical cubic boxes.

## 6. Attribution, bounded source checking, and the original remaining interface

The operative direct old sources are BGL's complete main and complete review, its separately located actual author acceptance at fixed public main ff3f2b2d59344d9cc18027323e35af73d6f611d8, and the original TG main, full review and actual author acceptance at their matching frozen bytes. The companion author-freeze gives exact local paths, public blobs and this author's actual read ranges. BGL/TG ancestry is not re-reviewed or assigned new votes here.

The unmarked current identity, centered vacuum mass one, and single-vertex field/current factorizations are TG's existing results. BGL supplies the finite full-component atom and quantitative gluing. The zero-field first/second moment constants and homogeneous Gaussian convolution remain the same imported GL/DC/GM results used by BGL; their ancestors are not claimed freshly fully read. The present proof never uses a new positive association claim for component sets or a PSD claim for \(B_C\).

For bounded overlap checking, the public CHU and LSN main bodies were read completely; CHD was read at its full statement and final original-weight/scope sections. Their complete review/reception chains were not newly read, and none is a premise of PLM. CHU concerns the old cactus full-tensor theorem for one triangle with many leaves, including the failure of deletion transport under a latent representation; LSN concerns one deleted leaf's actual matrix norm. Neither scope is this finite-label original Gram comparison for arbitrarily many general pendant pieces. The old TCP statement and boundary were reread: TCP requires zero original observation rates on eliminated vertices, whereas PLM eliminates only a pointwise current sum for a particular labelled mark and keeps all original observation fields. No latent physical law or full-source projection from TCP/CA is being substituted. This is a comparison within the read sources, not a global priority claim.

PLM16 remains a verifiable finer fee when individual pendant costs vary. PLM20 pays it when the core cost and the maximum one-piece cost are bounded, even with arbitrarily many pieces. It supplies no uniform low-cost core or single-attachment representation for original growing cubic boxes; their overlapping plaquettes cannot be declared independent pendant pieces. It also does not turn a large sufficient fee into a counterexample to the actual budget.

The original signed moving contraction is still
\[
 E_{\Pi_0}E_{P_t}\left[
 \frac{R_C^2R_D^2}{g_k(C,D)}
 \left\langle\Delta_C-2d_Cd_C^{\mathsf T},
              \Delta_D-2d_Dd_D^{\mathsf T}\right\rangle_{\rm HS}\right],
 \qquad
 \Delta_C=\operatorname{Cov}_h(s)-\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s),
 \quad d_C=E_hs-\widetilde E_{V\setminus C,h}s .
 \tag{PLM27}
\]
This is the retained BGL22/RP interface, with one initial \(g\), its inverse in the kernel, and both signs and all cross terms. At nonzero fields, deleting part of an omitted piece changes its induced field at the attachment, so the moving \(\Delta_C,d_C\) do not satisfy PLM8 merely from their retained set. PLM's positive fixed-kernel expansion is not applied to PLM27. Neither a prescribed-time moving-Hessian bound, general MC9/signed cumulative payment, likelihood monotonicity, nor the original three-dimensional positive amplitude follows.

All derivations here were analytic. Tools performed only read-only source retrieval, text searches, new scratch writing and administrative identity checks; no mathematical program, enumeration, simulation or numerical test was run. All earlier frozen objects, other units, repository/stage/remote and shared files are untouched, and AGENTS2's body was not read. The original fixed normalization, all-real scaling parameters, all real Schwartz tests, non-Gaussianity, OS/cluster and full conformal requirements remain unchanged and **OPEN**. This complete author candidate needs a separately designated complete nonauthor review before adoption.
