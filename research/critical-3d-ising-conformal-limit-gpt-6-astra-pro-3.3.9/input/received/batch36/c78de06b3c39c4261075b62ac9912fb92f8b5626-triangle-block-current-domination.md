# Original current-component domination on triangle block graphs

Ising 3.3.5. Author candidate TG-author-v1, 2026-10-12 UTC. Author: review_sixth_curvature. This is a new scratch exploration, not an independent review. Root suggested retaining the original component/Gram law and requested the precise gluing cases; root's discussion is author-side guidance, not an independent mathematical vote.

## 1. Result and boundary

For a finite ferromagnetic Ising graph assembled from single vertices, edges and triangles by identifying single vertices, the **original** source-plus-vacuum complete root component has the following all-real-field comparison: its nonnegative likelihood-weighted mass on every increasing component event is at most its zero-field mass. The comparison is for a subprobability measure; normalizing it arbitrarily would change the statement.

This gives, on this graph class, the original fixed-deletion-matrix comparison \(U_k(h)\le U_k(0)\) entrywise, the original common-output Gram likelihood bound \(\mathcal L(t)\le1\) for every finite \(t\ge0\), and propagation of the already paid DC zero-field Gram fees. All sources, all ordered tensor entries, the original \(Q_k,\Pi_0\), and the joint normalizer \(N_{CD}(t)\) are retained.

The principal new steps are a root-escape inequality valid on **every** finite ferromagnetic graph, a complete triangle check, and closure of the full component comparison under gluing at one vertex. There is no replacement by a latent tree or another current law. An arbitrary block with four or more vertices remains outside the proved class. This does not settle the original three-dimensional posterior fourth-tensor bound, its complete-record or scale-uniform passage, or the original non-Gaussian conformal scaling-limit problem.

## 2. Precise current law and inherited identity

Let \(\mathcal G=(V,E,J)\) be a finite loopless graph with finite \(J_e\ge0\). Zero couplings are allowed. For any induced set \(A\subset V\), use the original normalized partition
\[
 Z_A(h)=2^{-|A|}\sum_{\sigma_A}
  \exp\left\{\sum_{e\subset A}J_e\sigma_e+\sum_{i\in A}h_i\sigma_i\right\},
 \qquad Z_\varnothing=1,\qquad
 \zeta_A(h)=Z_A(h)/Z_A(0).
 \tag{TG1}
\]
Fields in a subdomain are restricted to that subdomain. Write \(G_{xk}=\langle\sigma_x\sigma_k\rangle_0\), including \(G_{kk}=1\).

For \(x,k\in V\), \(W_{xk}(C)\) is the total original weight of two currents on the induced graph \(C\), with source sets \((\{x\}\triangle\{k\},\varnothing)\), whose union is connected on every vertex of \(C\). Both marked endpoints belong to \(C\). Current weights are \(\prod_e J_e^{n_e}/n_e!\); \(0^0=1\), and positive current on a zero-coupling edge has zero weight. When \(x=k\), the parity source cancels but the root is still marked. In particular, \(W_{kk}(\{k\})=1\).

The unnormalized endpoint law and the likelihood factor are
\[
 \widehat Q_{xk}(C)
 =W_{xk}(C)\frac{Z_{V\setminus C}(0)^2}{Z_V(0)^2},
 \qquad
 R_C^{\mathcal G}(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
 \tag{TG2}
\]
The original component decomposition, read in RP §§1–2 (from its stated NL source), is
\[
 \sum_C\widehat Q_{xk}(C)=G_{xk},\qquad
 \sum_C\widehat Q_{xk}(C)R_C^{\mathcal G}(h)^2
       =\operatorname{Cov}_{\mathcal G,h}(\sigma_x,\sigma_k).
 \tag{TG3}
\]
This is the inherited finite polarized covariance identity, not a new stochastic-domination premise. It uses the complete union component, including the double-vacuum channel. Its exterior partition is squared. Every coefficient in TG2 is nonnegative, and TG3 holds at arbitrary finite signed real fields.

If \(G_{xk}>0\), put \(Q_{xk}=\widehat Q_{xk}/G_{xk}\). Otherwise all coefficients \(\widehat Q_{xk}\) vanish, and no endpoint probability law or division is formed. A nonnegative source mixture below automatically gives zero weight to those channels.

Define property \(\mathsf D(\mathcal G)\) to mean: for every endpoint pair with \(G_{xk}>0\), every real field \(h\), and every nonnegative increasing function \(\phi\) of the component vertex set,
\[
 \sum_C Q_{xk}(C)R_C^{\mathcal G}(h)^2\phi(C)
       \le \sum_C Q_{xk}(C)\phi(C).
 \tag{TG4}
\]
Increasing means \(C\subset C'\Rightarrow\phi(C)\le\phi(C')\). One can define \(\phi\) on all vertex subsets; only subsets containing the marked endpoints are used. On a finite set, it is equivalent to check all increasing events, by the finite layer-cake expansion. The left measure in TG4 has mass \(\operatorname{Cov}_h(\sigma_x,\sigma_k)/G_{xk}\), not generally one.

The external input used below is the original Ding–Song–Sun theorem, at finite real fields:
\[
 m_i(u+b)-m_i(u-b)\le m_i(b)-m_i(-b)
 \quad(b\ge0),\qquad
 \operatorname{Cov}_{u}(\sigma_x,\sigma_k)\le G_{xk}.
 \tag{TG5}
\]
These are respectively Theorem 1.1 and Corollary 1.3 of the [official arXiv:2107.09243v3 text](https://arxiv.org/html/2107.09243v3). They apply to each induced finite ferromagnetic graph. They do not assert monotonicity as a general signed field is scaled.

## 3. A root-escape comparison on an arbitrary graph

Fix a marked root \(v\), let \(D=V\setminus\{v\}\), write \(u=h|_D\), and set \(b_i=J_{vi}\ge0\) (zero for a nonedge). Define
\[
 L(u)=\log Z_D(u),\quad
 \Delta_b(u)=L(u+b)+L(u-b)-2L(u),\quad
 \lambda(u)=\tfrac12\log\frac{Z_D(u+b)}{Z_D(u-b)}.
 \tag{TG6}
\]
For \(D=\varnothing\), the empty sums give \(\Delta_b=\lambda=0\). Convexity of \(L\), and then TG5 integrated along the nonnegative direction \(b\), give
\[
 \begin{split}
 0\le\Delta_b(u)
 &=\int_0^1\sum_{i\in D}b_i
       [m_i(u+s b)-m_i(u-s b)]\,ds\\
 &\le\int_0^1\sum_{i\in D}b_i
       [m_i(s b)-m_i(-s b)]\,ds
 =\Delta_b(0).
 \end{split}
 \tag{TG7}
\]
This integrates the full DSS field-increment theorem. The scalar bound on one covariance alone is not substituted for it.

Put \(\alpha(u)=\sqrt{Z_D(u+b)Z_D(u-b)}\). Summing the root spin exactly yields
\[
 Z_V(h)=\alpha(u)\cosh(h_v+\lambda(u)),\qquad
 \operatorname{Var}_h(\sigma_v)=\operatorname{sech}^2(h_v+\lambda(u)).
 \tag{TG8}
\]
For the repeated endpoint \(x=k=v\), the exact singleton coefficient is
\[
 Q_{vv}(\{v\})=\frac{Z_D(0)^2}{Z_V(0)^2},\qquad
 Q_{vv}(\{v\})R_{\{v\}}(h)^2=\frac{Z_D(u)^2}{Z_V(h)^2}.
 \tag{TG9}
\]
Subtracting TG9 from the total mass TG3 and using TG8 gives the **full root-escape mass**
\[
 \boxed{
 \sum_{C\ne\{v\}}Q_{vv}(C)R_C(h)^2
 =\operatorname{sech}^2(h_v+\lambda(u))
       [1-e^{-\Delta_b(u)}]
 \le 1-e^{-\Delta_b(0)}
 =Q_{vv}(C\ne\{v\}).
 }
 \tag{TG10}
\]
At zero field, \(\lambda(0)=0\) by spin flip. Both factors in the middle are nonnegative; TG7 bounds the bracket and \(\operatorname{sech}^2\le1\) bounds the other factor. TG10 is valid on every finite ferromagnetic graph, with arbitrary field on every vertex and without a source/rate assumption. It is one increasing event, not a proof of TG4 on every graph.

We will also use the elementary full-component inequality
\[
 R_V(h)^2=\zeta_V(h)^{-2}\le1.
 \tag{TG11}
\]
Indeed, \(E_0[h\cdot\sigma]=0\), so Jensen gives \(\zeta_V(h)=E_0e^{h\cdot\sigma}\ge1\). This holds for mixed signs and needs neither domain monotonicity of \(\zeta\) nor a sign restriction on \(h\).

## 4. Complete verification on a triangle

Take vertices \(0,1,2\), allowing any of its couplings to be zero, and put
\[
 a=\tanh J_{01},\quad b=\tanh J_{02},\quad c=\tanh J_{12},
 \quad d=1+abc.
 \tag{TG12}
\]
Thus \(0\le a,b,c<1\), \(d>0\), and
\[
 Z_V(0)=\cosh J_{01}\cosh J_{02}\cosh J_{12}\,d,\qquad
 G_{01}=\frac{a+bc}{d}.
 \tag{TG13}
\]
These follow by the finite high-temperature expansion: the even subgraphs are the empty set and the full triangle; the two \((0,1)\)-source subgraphs are the edge \(01\) and the path \(02,21\).

### 4.1 Distinct endpoints

For endpoints \(0,1\), every possible component is either \(\{0,1\}\) or \(V\). On this two-point inclusion chain, the only nonempty increasing events are \(\{V\}\) and the entire support. TG11 proves the first comparison; TG3 and the covariance part of TG5 prove the second. The same argument applies to the other distinct pairs. A zero endpoint correlation gives a zero raw channel, not an undefined probability used in the proof.

### 4.2 Repeated endpoint and both neighbour events

For root \(0\), abbreviate
\[
 p_0=Q_{00}(\{0\}),\quad
 p_{01}=Q_{00}(\{0,1\}),\quad
 p_{02}=Q_{00}(\{0,2\}),\quad
 p_V=Q_{00}(V).
 \tag{TG14}
\]
The complete-component definition directly gives
\[
 \begin{split}
 p_0&=\frac{(1-a^2)(1-b^2)}{d^2},\\
 p_{01}&=\frac{a^2(1-b^2)(1-c^2)}{d^2},\qquad
 p_{02}=\frac{b^2(1-a^2)(1-c^2)}{d^2},\\
 p_V&=\frac{a^2b^2+a^2c^2+b^2c^2+2abc-a^2b^2c^2}{d^2}.
 \end{split}
 \tag{TG15}
\]
For example, two vacuum currents on the edge \(01\), with nonempty union, have total weight \(\cosh^2J_{01}-1=\sinh^2J_{01}\). The singleton root has weight one and exterior partition \(\cosh J_{12}\). These yield the first three entries. The final entry is \(1-p_0-p_{01}-p_{02}\), with the numerator in TG15 obtained by expansion. No single-current odd-cluster law is used.

Let \(v_{01}=\widehat Q_{01}(\{0,1\})\) and \(v_V=\widehat Q_{01}(V)\). The source-plus-vacuum current weight on the edge is \(\sinh J_{01}\cosh J_{01}\), hence
\[
 v_{01}=\frac{a(1-b^2)(1-c^2)}{d^2},\qquad
 v_V=\frac{bc(1+a^2)+a(b^2+c^2)}{d^2},\qquad
 p_{01}=a v_{01}.
 \tag{TG16}
\]
The expression for \(v_V\) is \(G_{01}-v_{01}\), using TG13. All of these are raw coefficients even when \(G_{01}=0\).

The remaining full-component coefficient has the exact nonnegative difference
\[
 \beta_{01}:=p_V-a v_V
       =\frac{bc(1-a^2)(a+bc)}{d^2}\ge0.
 \tag{TG17}
\]
The original likelihood factor for a given vertex set is the same in the repeated- and distinct-endpoint channels. Consequently TG3, TG16 and TG17 give
\[
 \begin{split}
 \sum_{C:\,1\in C}Q_{00}(C)R_C(h)^2
 &=a\,\operatorname{Cov}_h(\sigma_0,\sigma_1)
       +\beta_{01}\zeta_V(h)^{-2}\\
 &\le aG_{01}+\beta_{01}
 =Q_{00}(1\in C).
 \end{split}
 \tag{TG18}
\]
Every coefficient multiplied into an inequality is nonnegative. Interchanging \(1\) and \(2\) proves the event \(2\in C\), with \(a\leftrightarrow b\). No division by \(a,b,c\) is made.

### 4.3 Exhaustion of all increasing events

On the four possible root sets \(\{0\},\{0,1\},\{0,2\},V\), the nonempty upsets are exactly:

| Increasing event | Proven comparison |
|---|---|
| Only \(C=V\) | TG11 |
| \(1\in C\) | TG18 |
| \(2\in C\) | TG18 with \(1,2\) exchanged |
| \(C\ne\{0\}\) | TG10 |
| All root sets | TG3 and \(\operatorname{Var}_h\sigma_0\le1\) |

Thus every nonnegative increasing mark satisfies TG4 for repeated root \(0\). Relabeling gives the other roots. This exhausts all endpoints and proves \(\mathsf D(\mathcal G)\) for every triangle with nonnegative finite couplings, including zero couplings. A single edge is handled by the same two-set argument (for distinct endpoints only the full set occurs); a single vertex has mass \(\operatorname{sech}^2h\le1\). These are the base graphs for gluing.

## 5. Current factorization at a single shared vertex

Let \(\mathcal G_1,\mathcal G_2\) have vertex sets \(V_1,V_2\), intersection exactly \(\{v\}\), and disjoint edge sets. Their union is \(\mathcal G\); no other cross edge is present. All couplings are the given original couplings.

For a current with global sources both in \(V_1\), its restriction to \(\mathcal G_2\) is sourceless. To see this, every vertex of \(V_2\setminus\{v\}\) has even incident parity, and the number of odd vertices of a finite current is even, forcing even parity also at \(v\) within that part. The restriction to \(\mathcal G_1\) therefore has exactly the original global source set. If \(x\in V_1\setminus\{v\}\) and \(k\in V_2\setminus\{v\}\), the two restrictions have source sets \(\{x,v\}\) and \(\{v,k\}\). The second, vacuum current restricts to a vacuum current in either case. Product edge weights then factor exactly, including zero-weight configurations.

It follows that
\[
 Z_{\mathcal G}(0)=Z_{\mathcal G_1}(0)Z_{\mathcal G_2}(0),\qquad
 G^{\mathcal G}_{xk}=
 \begin{cases}
 G^{\mathcal G_1}_{xk},&x,k\in V_1,\\
 G^{\mathcal G_1}_{xv}G^{\mathcal G_2}_{vk},
       &x\in V_1\setminus\{v\},\ k\in V_2\setminus\{v\}.
 \end{cases}
 \tag{TG19}
\]
This also follows by conditioning the shared spin at zero field. The normalized **current restrictions** are independent:

* If both endpoints lie in \(V_1\), take \(C_1\sim Q^{1}_{xk}\), \(C_2\sim Q^{2}_{vv}\) independently. The global component is \(C_1\) when \(v\notin C_1\), and \(C_1\cup C_2\) when \(v\in C_1\).
* If the endpoints are strictly on opposite sides, take \(C_1\sim Q^{1}_{xv}\), \(C_2\sim Q^{2}_{vk}\) independently. Both contain \(v\), and the global component is their union.

Only positive endpoint correlations are normalized. If the global endpoint correlation is positive, every local non-vacuum endpoint correlation used in its case is positive by TG19. A source endpoint equal to \(v\), including the repeated pair \(v,v\), is covered by the first case after choosing the side containing the other endpoint. Repeated endpoints away from \(v\) are also in the first case.

## 6. Exact field bookkeeping for the gluing

For \(j=1,2\), put \(D_j=V_j\setminus\{v\}\), \(u_j=h|_{D_j}\), and \(b^{j}_i=J_{vi}\) for edges in that part. Define
\[
 \alpha_j=\sqrt{Z_{D_j}(u_j+b^j)Z_{D_j}(u_j-b^j)},\quad
 \lambda_j=\tfrac12\log\frac{Z_{D_j}(u_j+b^j)}
                                {Z_{D_j}(u_j-b^j)},\quad
 \alpha_j^0=Z_{D_j}(b^j)=Z_{\mathcal G_j}(0).
 \tag{TG20}
\]
For a local root field \(\eta\), exact summation gives
\[
 Z_{\mathcal G_j}(u_j,\eta)=\alpha_j\cosh(\eta+\lambda_j).
 \tag{TG21}
\]
Introduce the **auxiliary centered local field**
\[
 h_j^*|_{D_j}=u_j,\qquad h_j^*(v)=-\lambda_j.
 \quad\text{Then}\quad
 Z_{\mathcal G_j}(h_j^*)=\alpha_j,\qquad
 m_v^{\mathcal G_j}(h_j^*)=0.
 \tag{TG22}
\]
These fields are a proof device in a statement quantified over all real fields. They do not change the original global field, signal, source, rates or output law. The exact factors below eliminate them from the global expression. In particular, a nonzero auxiliary field at an unobserved root is not interpreted as actual Gaussian information at a zero-rate coordinate.

Writing \(H=h_v\), the actual global partition is
\[
 Z_{\mathcal G}(h)=\alpha_1\alpha_2
             \cosh(H+\lambda_1+\lambda_2),\qquad
 \zeta_{\mathcal G}(h)=
 \frac{\alpha_1\alpha_2}{\alpha_1^0\alpha_2^0}
             \cosh(H+\lambda_1+\lambda_2).
 \tag{TG23}
\]
All shared-spin factors are in this formula; the convention \(2^{-|V|}\) produces no extra factor of two.

## 7. Gluing with both endpoints on one side

Suppose \(x,k\in V_1\). Integrating the other part induces the field \(h_1'\) on \(\mathcal G_1\), equal to \(u_1\) off \(v\) and to \(H+\lambda_2\) at \(v\). Thus
\[
 Z_{\mathcal G}(h)=\alpha_2 Z_{\mathcal G_1}(h_1'),\qquad
 \zeta_{\mathcal G}(h)=
       (\alpha_2/\alpha_2^0)\zeta_{\mathcal G_1}(h_1').
 \tag{TG24}
\]
If \(v\notin C_1\), the other part remains attached in the complement too. The same factor \(\alpha_2/\alpha_2^0\) cancels, giving
\[
 R_{C_1}^{\mathcal G}(h)^2
       =R_{C_1}^{\mathcal G_1}(h_1')^2.
 \tag{TG25}
\]
If \(v\in C_1\) and \(C_2\ni v\), both complements are disjoint and their partitions factor. Because the removed vertex \(v\) has no field left in either complement,
\[
 \begin{split}
 R_{C_1\cup C_2}^{\mathcal G}(h)^2
 &=R_{C_1}^{\mathcal G_1}(h_1')^2
   \left(\frac{\alpha_2^0}{\alpha_2}\right)^2
   \zeta_{V_2\setminus C_2}(u_2)^2\\
 &=R_{C_1}^{\mathcal G_1}(h_1')^2
   R_{C_2}^{\mathcal G_2}(h_2^*)^2.
 \end{split}
 \tag{TG26}
\]
The local repeated-root measure
\[
 \theta_2(C_2)=Q^2_{vv}(C_2)R_{C_2}^{\mathcal G_2}(h_2^*)^2
 \quad\text{satisfies}\quad
 \sum_{C_2}\theta_2(C_2)
       =\operatorname{Var}_{\mathcal G_2,h_2^*}(\sigma_v)=1
 \tag{TG27}
\]
by TG3 and TG22. If \(\mathsf D(\mathcal G_2)\) holds, \(\theta_2\) is a probability measure dominated by \(Q^2_{vv}\) on increasing marks. The mass-one conclusion is specific to this auxiliary centered **vacuum** channel. It is not a statement that the original global pair likelihood has mass one.

For a nonnegative increasing global mark \(\phi\), define
\[
 \Psi_0(C_1)=
 \begin{cases}
 \phi(C_1),&v\notin C_1,\\
 E_{Q^2_{vv}}\phi(C_1\cup C_2),&v\in C_1.
 \end{cases}
 \tag{TG28}
\]
This function is nonnegative and increasing in \(C_1\). This includes the case where enlarging \(C_1\) first introduces \(v\): the union on the second line contains the smaller first-line set. At a fixed \(C_1\ni v\), TG27 and \(\mathsf D(\mathcal G_2)\) bound the same expectation with \(\theta_2\) by its \(Q^2_{vv}\) value. TG25–26 and current factorization therefore give
\[
 \begin{split}
 E_{Q^{\mathcal G}_{xk}}[R_C^{\mathcal G}(h)^2\phi(C)]
 &\le E_{Q^1_{xk}}
       [R_{C_1}^{\mathcal G_1}(h_1')^2\Psi_0(C_1)]\\
 &\le E_{Q^1_{xk}}\Psi_0(C_1)
 =E_{Q^{\mathcal G}_{xk}}\phi(C).
 \end{split}
 \tag{TG29}
\]
The second inequality uses \(\mathsf D(\mathcal G_1)\). No global or \(Q^1_{xk}\) likelihood mass was divided out.

## 8. Gluing with endpoints on opposite sides

Let \(x\in V_1\setminus\{v\}\) and \(k\in V_2\setminus\{v\}\). Both local components contain \(v\), so TG23 and the two disjoint complement partitions give
\[
 R_{C_1\cup C_2}^{\mathcal G}(h)^2
 =\operatorname{sech}^2(H+\lambda_1+\lambda_2)
    R_{C_1}^{\mathcal G_1}(h_1^*)^2
    R_{C_2}^{\mathcal G_2}(h_2^*)^2.
 \tag{TG30}
\]
Together with the second current-factorization case this is the complete global measure, including its global \(\operatorname{sech}^2\) factor.

The two local measures \(Q^1_{xv}R_1^2\) and \(Q^2_{vk}R_2^2\) are subprobability measures under TG3/TG5; they are **not** asserted to have mass one at the centered root fields. If both graphs satisfy \(\mathsf D\), integrate the nonnegative separately increasing mark \(\phi(C_1\cup C_2)\) first in one local submeasure and then in the other. TG4 at each step and \(\operatorname{sech}^2\le1\) give
\[
 E_{Q^{\mathcal G}_{xk}}[R_C^{\mathcal G}(h)^2\phi(C)]
 \le E_{Q^1_{xv}\otimes Q^2_{vk}}\phi(C_1\cup C_2)
 =E_{Q^{\mathcal G}_{xk}}\phi(C).
 \tag{TG31}
\]
Thus \(\mathsf D(\mathcal G_1)\) and \(\mathsf D(\mathcal G_2)\) imply \(\mathsf D(\mathcal G)\), for every endpoint placement. Equations TG25–27 and TG30 specify why both the effective-field cancellation and the distinction between vacuum and distinct-endpoint masses are necessary.

## 9. Graph class and restoration of the original source

Induction using §§4–8 proves \(\mathsf D\) on every finite graph obtained by successive one-vertex gluings of vertices, edges and triangles. This is the class of graphs whose nontrivial blocks are edges or triangles, equivalently finite cactus graphs all of whose cycles have length three, with isolated vertices allowed. The number of triangles, the degrees at articulation points, and the finite coupling strengths have no bound here. A triangle with any number of leaf edges is included.

Disjoint unions cause no additional difficulty. For endpoints in one connected component, all other graph components cancel between numerator and denominator of \(R_C\), and their vacuum currents have already summed out of the root-component law. Endpoint correlations across disconnected components vanish. Thus the property holds for arbitrary disjoint unions of the proved graphs as well. Zero edges can simply be retained in a chosen gluing presentation or removed; all displayed formulas remain valid.

Return to the original finite source \(X=\sum_xw_x\sigma_x\), \(w_x\ge0\), without omitting any nonzero coefficient. Set \(F_k=\sum_xw_xG_{xk}\). At each \(F_k>0\), the original RP/GL law is exactly
\[
 Q_k(C)=\sum_{x:\,G_{xk}>0}
      \frac{w_xG_{xk}}{F_k}\,Q_{xk}(C).
 \tag{TG32}
\]
The weights are the original zero-field weights and sum to one. The repeated endpoint \(x=k\) is present with weight \(w_k/F_k\); it was explicitly covered in the proof. Applying TG4 in each channel and summing gives
\[
 E_{Q_k}[R_C(h)^2\phi(C)]\le E_{Q_k}\phi(C)
 \quad\text{on the proved graph class.}
 \tag{TG33}
\]
No field-dependent endpoint mixture, recentered source, or replacement of the full \(F_k\) is used. If \(F_k=0\), every nonnegative raw source coefficient is zero and the channel is omitted without a ratio.

## 10. Fixed original deletion matrices and the original Gram law

Take the original nonnegative rates \(q_i\), put \(s_i=\sqrt{q_i}\sigma_i\), and define
\[
 A_{ij}=\sqrt{q_iq_j}G_{ij},\quad
 B_C(i,j)=\sqrt{q_iq_j}
   [G_{ij}-G^{V\setminus C}_{ij}],\quad
 f_k=\sqrt{q_k}F_k,\quad
 U_k(h)=E_{Q_k}[R_C(h)^2B_C].
 \tag{TG34}
\]
Deleted correlations are extended by zero outside their domain. Each entry of \(B_C\) is nonnegative and increasing in \(C\), by the zero-field ferromagnetic domain comparison used in RP/GL. This is an **entrywise** fact, not positive-semidefiniteness of \(B_C\). Applying TG33 entry by entry proves
\[
 0\le U_k(h)\le U_k(0)\ \text{entrywise},\qquad
 \|U_k(h)\|_{\rm HS}^2\le\|U_k(0)\|_{\rm HS}^2.
 \tag{TG35}
\]
Every matrix entry is included, including both ordered off-diagonal entries and all repeated labels.

The original zero-field tensor and Gram law are
\[
 \begin{split}
 T_0&=\sum_{i,j,k}\kappa_{4,0}(X,s_i,s_j,s_k)^2
       =4\sum_k f_k^2\|U_k(0)\|_{\rm HS}^2,\\
 g_k(C,D)&=\langle B_C,B_D\rangle_{\rm HS},\\
 \Pi_0(k,C,D)&=\frac{4f_k^2}{T_0}
       Q_k(C)Q_k(D)g_k(C,D).
 \end{split}
 \tag{TG36}
\]
All sums are ordered and include coincidences. These are the current Gram \(Q_k,\Pi_0\) and \(g_k\) of RP/GL, not a different source Gram operator. An active root has \(q_kF_k^2>0\), whence \(q_k>0\) and \(g_k(C,D)\ge q_k^2>0\) on its support. If there are no active roots, the original tensor channel is zero and no normalized \(\Pi_0\) or \(\mathcal L\) is formed.

At each fixed real field, use two independent components only inside the original \(Q_k\otimes Q_k\) average. TG35 gives
\[
 E_{\Pi_0}[R_C(h)^2R_D(h)^2]
 =\frac4{T_0}\sum_k f_k^2\|U_k(h)\|_{\rm HS}^2
 \le1.
 \tag{TG37}
\]
This retains the mean inside the square. It neither replaces it by \(E_{Q_k}\|B_C\|^2\), nor applies a PSD spectral comparison to individual \(B_CB_D\).

More generally, let \(\Phi_k(C,D)\ge0\) on active pairs and suppose
\(\Psi_k(C,D)=g_k(C,D)\Phi_k(C,D)\) is separately increasing in \(C,D\). Applying TG33 successively to \(\Psi_k\) yields
\[
 E_{\Pi_0}[R_C(h)^2R_D(h)^2\Phi_k(C,D)]
       \le E_{\Pi_0}\Phi_k(C,D).
 \tag{TG38}
\]
It is enough, but not necessary, that \(\Phi_k\) itself be separately increasing. The formulation using \(g_k\Phi_k\) is needed for the DC matrix-power fees below, whose displayed ratios need not themselves be monotone.

## 11. Actual common-output likelihood and positive-time fees

Use the one actual experiment
\[
 Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i,\qquad
 h_i(t,Y)=\sqrt{tq_i}Y_i,\qquad t\ge0,
 \tag{TG39}
\]
with the same original Ising sample and independent standard Gaussian noises. Coordinates with \(q_i=0\) have physical field zero. The all-real-field result is now applied to precisely this field; the auxiliary root fields of §6 have already been eliminated by the exact identities.

Let \(P_t\) be this actual output law on the observed coordinates. With the original same-space deleted likelihoods \(p_{C,t}^0\) of RP/AC/GL and \(M_C=q(C)\), retain
\[
 \begin{split}
 N_{CD}(t)
 &=E_{P_t}[R_C(h(t,Y))^2R_D(h(t,Y))^2]\\
 &=e^{-t(M_C+M_D)}
   \int\frac{[p_{C,t}^0(y)]^2[p_{D,t}^0(y)]^2}{p_t(y)^3}\,dy,
 \qquad
 \mathcal L(t)=E_{\Pi_0}N_{CD}(t).
 \end{split}
 \tag{TG40}
\]
The denominator is the third power of the actual density. There is one shared output \(Y\), not independent outputs for \(C\) and \(D\). Averaging TG37–38 under this same \(P_t\) gives, for every finite \(t\ge0\),
\[
 \boxed{\quad
 \mathcal L(t)\le1,\qquad
 E_{\Pi_0}[N_{CD}(t)\Phi_k(C,D)]\le E_{\Pi_0}\Phi_k(C,D).
 \quad}
 \tag{TG41}
\]
The second statement has the exact hypothesis of TG38. Finite sums of nonnegative terms permit the exchange with the actual expectation. In particular, no componentwise bound \(N_{CD}\le1\) has been used or asserted; the comparison is after the original Gram average.

For the following numerical constants only, impose the original adaptation \(q_iF_i\le w_i\) and \(\rho=\|A\|_{\rm op}\le1\), with the same \(q,w,F\). Set
\[
 \tau_C=\|B_C\|_{\rm HS}^2,\quad
 K_2(C,D)=\frac{\langle B_C^2,B_D\rangle_{\rm HS}}{g_k(C,D)},\quad
 K_3(C,D)=\frac{\langle B_C^3,B_D\rangle_{\rm HS}}{g_k(C,D)}.
 \tag{TG42}
\]
The already proved DC5–7 zero-field fees have constants
\[
 c(\rho)=2+4\rho+8\rho^2,\qquad
 d(\rho)=6+12\rho+18\rho^2.
 \tag{TG43}
\]
They propagate here because the Gram-weighted function for the first fee is
\[
 g_k(M_C^2+\tau_C)
    +3M_C\langle B_C^2,B_D\rangle_{\rm HS}
    +4\langle B_C^3,B_D\rangle_{\rm HS},
 \tag{TG44}
\]
which is nonnegative and separately increasing. This follows term by term from the nonnegative increasing entries of \(B_C,B_D\), from \(M_C=\sum_{i\in C}q_i\), and from the ordinary entrywise sums defining matrix products. It does not use \(B_C\succeq0\).

The same argument covers the two simpler separately increasing fees. Thus the exact actual normalizer obeys
\[
 \begin{split}
 E_{\Pi_0}\!\left[N_{CD}(t)
   \{M_C^2+\tau_C+3M_CK_2(C,D)+4K_3(C,D)\}\right]
       &\le c(\rho)\le14,\\
 E_{\Pi_0}\!\left[N_{CD}(t)(\tau_C+\tau_D)\right]
       &\le2c(\rho)\le28,\\
 E_{\Pi_0}\!\left[N_{CD}(t)
       \{(M_C+M_D)^2+\tau_C+\tau_D\}\right]
       &\le d(\rho)\le36.
 \end{split}
 \tag{TG45}
\]
Each left side is one expectation of the entire displayed product. The first line also holds with \(C,D\) exchanged. These are positive-time propagations of existing initial constants, not new proofs of DC's zero-field constants.

For completeness, AC17's already proved contraction now has a paid right side on this class. Use \(z(t)=\sqrt t\,Y(t)\), so \(h_i=\sqrt{q_i}z_i\), and set
\[
 v_k(z)=E_{Q_k}[R_C(\sqrt q\,z)^2B_Cd_C(\sqrt q\,z)],
 \qquad
 \mathfrak A_{kij}(z)=2f_kU_k(\sqrt q\,z)_{ij},
 \qquad
 (\operatorname{div}\mathfrak A)_{ki}
       =\sum_j\partial_{z_j}\mathfrak A_{kij}.
\]
Here \(d_C\) is the weighted mean difference defined in TG46 below. For \(0<t\rho<1/4\), AC17 and AC19, with the unchanged actual expectation, imply
\[
 \frac4{T_0}\sum_k f_k^2E_{P_t}\|v_k(z(t))\|_2^2
       \le\frac{t\rho^2}{1-4t\rho},\qquad
 \frac{E_{P_t}\|\operatorname{div}\mathfrak A(z(t))\|_{\rm HS}^2}{T_0}
       \le\frac{4t\rho^2}{1-4t\rho}.
\]
Their value at \(t=0\) is zero. These are corollaries of AC's contraction after both original component sums, not another termwise spectral estimate. The AC full-gradient estimate still contains its trace fee; these contracted consequences do not remove that fee.

## 12. What has and has not been paid

The theorem pays fixed original \(B_C\) likelihood mass and the indicated initial Gram fees at every time on the edge/triangle block class. It keeps arbitrary full nonnegative source weights and arbitrary nonnegative fixed rates; only the numerical DC consequences invoke adaptation and \(\rho\le1\). In an original lattice application, \(w_i=e^{-|i|^2/(2R^2)}\), \(q_i=w_i/\lambda_R\), the original \(\lambda_R\), and the full source would remain unchanged. No replacement calibration is introduced here.

The actual posterior tensor still involves the moving matrix
\[
 H_C(h)=\operatorname{Cov}_h(s,s)
   -\operatorname{Cov}_{V\setminus C,h}(s,s)
   -2d_C(h)d_C(h)^{\mathsf T},
 \qquad d_C=E_hs-E_{V\setminus C,h}s,
 \tag{TG46}
\]
inside \(E_{Q_k}[R_C^2H_C]\), as in RP1–2/AC21. The proof of TG35 concerns the fixed zero-field \(B_C\). It does not replace TG46 by \(B_C\), prove the full tensor is monotone, or prove that \(\mathcal L(t)\) is monotone. A bound by its initial value is not a derivative sign.

The all-real-field component property on a general four-vertex or larger two-connected block remains unproved here. Scalar DSS on every induced domain does not by itself supply a termwise marked comparison in this argument. TG7 gives one additional integrated consequence; the triangle has sufficiently few upsets for TG10, TG11 and TG18 to exhaust them. For a larger block, that exhaustion is absent. There is no inferred stochastic domination from numerical evidence.

No infinite nonlocal current-component passage, complete-record limit, time/scale exchange, or uniform-in-\(R\) posterior remainder is included. A theorem on the indicated finite cyclic graphs is not a theorem on general cubic-lattice boxes. The original conformal scaling-limit question remains open.

## 13. Sources, diagnostics and author status

Mathematical inputs actually read for this exploration are the full own-unit RP, GL, DC, AC-v2 and MC notes, and the official DSS Theorem 1.1/Corollary 1.3 with their model definition. The [companion source ledger](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/triangle-block-current-domination-source.json) records exact local bytes, their canonical blob metadata, and actual reading ranges. RP, GL and DC cache files have exactly one extra terminal LF relative to their canonical Git blobs; AC-v2 and MC match their canonical blobs exactly. No different-unit file was changed.

The prior forest GL comparison is background and a consistency check; the proof above gives its edge base and a new original-current one-vertex closure directly. No latent-tree source reduction is a premise. No assertion is made about having read or independently reviewed the other agent's new cyclic-hub candidate.

For a possible general route, the author also inspected Aizenman's arXiv:2509.02850v3 Appendix C, then the public Springer correction preview and the author's Princeton correction abstract (DOI 10.1007/s11040-026-09583-x). The abstract identifies an omitted mixed-sign factor in the original argument. That appendix is not a premise here; the correction's complete formulas were not accessible in the inspected public text. The original DSS paper is the explicit external premise in TG5.

Two finite floating-point diagnostic scripts were run before the proof was found. They recovered complete component weights by the finite partition recursion, using strictly positive source vectors and the original common-normalizer rates. The 3/4-vertex run reported 19,440 fields with no increasing-event or fixed-\(B\)-entry violation candidate; the 5/6-vertex run reported 7,680 further fields with none (all upsets at five vertices, principal upsets at six). These are route-selection observations only, not exhaustive graph/field checks or mathematical certificates. The exact stdout and script identities are retained in the diagnostic record. Broad scanning then stopped. Every inequality in TG7–45 is proved analytically from its stated premises.

This is an author candidate requiring a separate complete nonauthor review before adoption. Root's discussion, the author's own derivation/readback, and earlier reviews authored by this agent do not supply that review. No frozen earlier note, repository file, other unit, or remote ref was edited.
