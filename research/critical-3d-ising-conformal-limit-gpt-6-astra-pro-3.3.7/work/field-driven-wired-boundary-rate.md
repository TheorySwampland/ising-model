# A field-driven wired boundary rate on the original critical lattice

Unit **Ising 3.3.7**, batch **040**, 2026-10-13 UTC. Author candidate **v1**.
Mathematical contributors: **/root**, **/root/peer032**, and **/root/audit033**. A complete new noncontributor review is **pending**.
The original three-dimensional critical nearest-neighbor non-Gaussian full conformal scaling-limit problem remains **OPEN**.

## 1. The general interface and its scope

This note proves a conditional boundary theorem whose only additional model hypothesis is an upper power bound on the original infinite-volume magnetization in a positive uniform field. The finite comparison retains the backbone kernel in the **same finite free graph and the same original uniform field**. A shell sum and a field-only dyadic induction then remove the subcritical susceptibility hypothesis used in [RWB037](renormalized-wired-boundary-rate.md).

The backbone expansion, its last-edge current argument, and its mass estimate come from **Aizenman–Fernández (AF)** and **Panis**. The parallel-ghost comparison comes from the finite-boundary method of **van Engelenburg–Garban–Panis–Severo (EGPS)**. We spell out the first-hit restriction because a backbone may revisit a physical vertex: cutting before its last departure from an exit vertex does not automatically produce a path counted by \(K\). The proof below cuts after the first exit and then uses an aggregate odd/even current comparison.

There is an important prior-result distinction. The original unit already proved a **stronger boundary rate in the conditional covariance window** by a sharper near-critical length estimate and a temperature/field induction. Its magnetic-mass note already uses the \(M(u)/u\) backbone mass and random-shell method. Neither of the two complete notes read for this comparison states the general field-only finite comparison and induction proved here. This manuscript does not claim a new backbone expansion, a new mass estimate, or the strongest rate in the repository. Section 7 states the exact comparison and the bounded source record.

Every unordered physical nearest-neighbor edge is counted once. In a finite vertex set \(V\), with physical edges \(E\), coefficients \(J_e\ge0\), and fields \(h_x\), write
\[
 \langle F\rangle_{V,J,\mathbf h}
 =\frac{\sum_{\sigma\in\{\pm1\}^{V}}F(\sigma)
   \exp\{\sum_{xy\in E}J_{xy}\sigma_x\sigma_y+
                         \sum_{x\in V}h_x\sigma_x\}}
 {\sum_{\sigma\in\{\pm1\}^{V}}
   \exp\{\sum_{xy\in E}J_{xy}\sigma_x\sigma_y+
                         \sum_{x\in V}h_x\sigma_x\}} .
 \tag{FWB1}
\]
All fields in this note are coefficients in the exponent. Thus a convention using a physical field \(h\) with exponent \(\beta h\sum_x\sigma_x\) corresponds to \(u=\beta h\) here.

For real \(R\ge0\), let \(\Omega_R=[-R,R]^3\cap\mathbb Z^3\), \(M_R^+(u)=\langle\sigma_0\rangle_{\Omega_R,\beta_c,u}^{+}\), and \(a_R=M_R^+(0)\). The plus law has the additional field
\(b_x=\beta_c\deg_{\Omega_R^c}(x)\), retaining every original edge crossing the boundary. Let \(M(u)=\langle\sigma_0\rangle_{\beta_c,u}^{\mathrm f}\) be the original infinite free magnetization, and let \(\mu\) denote the original infinite free zero-field critical state. Free exhaustion and ferromagnetic comparison are used only for physical spin means; no infinite-volume backbone event is needed.

**Hypothesis FWB-H.** For some \(0<e<1\), \(0<C_m<\infty\), and \(u_0>0\),
\[
                 M(u)\le C_m u^e\qquad(0<u\le u_0).
 \tag{FWB2}
\]
The original model and its field convention are fixed. Neither a subcritical susceptibility exponent nor a Gaussian scaling hypothesis is part of FWB-H.

**Theorem FWB-A.** Under FWB-H there is \(C<\infty\), depending only on these inputs and the original model, such that
\[
 \boxed{\quad
 a_R\le C R^{-p}\quad\hbox{for every real }R\ge1,
 \qquad p=\frac e{1-e},\qquad r=\frac1{1-e},\qquad er=p.
 \quad}
 \tag{FWB3}
\]
The constants below are selected without a circular dependence on the induction base. The statement is conditional; it does not assert that the original model satisfies FWB-H at a specified exponent.

## 2. Finite current weights and the retained kernel

Fix a finite physical graph \(G=(V,E)\), a root \(0\in V\), and \(u>0\). Add one vertex \(g\), fix \(\sigma_g=1\), and give every edge \(xg\) coefficient \(u\). For this augmented graph \(H\), put
\[
 w_H(n)=\prod_{f\in E(H)}\frac{J_f^{n_f}}{n_f!},\qquad
 \partial n=\{v\in V\cup\{g\}:\sum_{f\ni v}n_f\ \hbox{is odd}\},
 \qquad Z_H^A=\sum_{\partial n=A}w_H(n).
 \tag{FWB4}
\]
Here \(J_{xg}=u\). Source parity includes \(g\). The spin partition sum is \(2^{|V|}Z_H^\varnothing\); for distinct \(x,y\), the two-spin correlation is \(Z_H^{\{x,y\}}/Z_H^\varnothing\), and a magnetization is \(Z_H^{\{x,g\}}/Z_H^\varnothing\). Repeated labels cancel by parity, so \(\langle\sigma_x^2\rangle=Z_H^\varnothing/Z_H^\varnothing=1\). These conventions fix the normalization throughout.

Fix an order on the physical edges and put every physical edge before every ghost edge. From a current source, follow the earliest not-yet-explored odd edge; when taking a step, mark that edge and the earlier incident edges as explored. Stop at the first other source or at \(g\). A path is consistent if it never takes an edge previously explored. It need not be self-avoiding in vertices. Write \(\bar\gamma\) for its explored edge set.

For a genuine source-to-source backbone \(\gamma\), its normalized weight is
\[
 \rho_H(\gamma)
 =\left(\prod_{f\in\gamma}\tanh J_f\right)
  \left(\prod_{f\in\bar\gamma}\cosh J_f\right)
       \frac{Z_{H\setminus\bar\gamma}^{\varnothing}}
            {Z_H^\varnothing}.
 \tag{FWB5}
\]
Deleting edges keeps the vertex set fixed. This formula follows by requiring odd current on the taken edges, even current on the other explored edges, and summing the remaining sourceless current. It is AF Proposition 4.4 / Panis Proposition 3.7 at the stated ordering. When we factor a path below, we explicitly identify a legal first-hit cut and the residual source set; we do not assert a stopped-path identity for an arbitrary piece ending at a previously visited vertex.

For \(0,x\in S\subseteq V\), define
\[
 K_{G,J,u}^{S}(0,x)
   =\sum_{\substack{\gamma:0\to x\\
          \gamma\text{ stops at its first visit to }x\\
          \gamma\subset S}}\rho_H(\gamma),\qquad
 K_{G,J,u}^{S}(0,0)=1.
 \tag{FWB6}
\]
The paths in this sum are physical; they avoid \(g\). For \(x\notin S\) set the kernel to zero. Drop the superscript when \(S=V\). This is the first part of the full two-source backbone expansion, with the exploration rooted at 0. In particular,
\[
                 0\le K_{G,J,u}^{S}(0,x)\le K_{G,J,u}(0,x).
 \tag{FWB7}
\]
This inequality just restricts paths in the **same current law**. No monotonicity of \(K\) with respect to physical volume will be used.

We will also add a second, labeled, parallel edge from each \(x\) to the **same** ghost \(g\), of coefficient \(b_x\ge0\). Put the old \(u\)-edge before the added \(b_x\)-edge, with all physical edges still earlier. If a fixed legal path \(\gamma\) has no added edge in \(\bar\gamma\), its weight decreases when these added fields are increased. Indeed, on interpolating their coefficients as \(t b_x\), FWB5 gives
\[
 \frac{d}{dt}\log\rho_{H(t)}(\gamma)
 =\sum_x b_x\left(
     \langle\sigma_x\rangle_{H(t)\setminus\bar\gamma}
     -\langle\sigma_x\rangle_{H(t)}\right)\le0 .
 \tag{FWB8}
\]
The prefactors in FWB5 are independent of \(t\); the derivative of a log partition function is the physical spin mean. GKS bounds the mean after deleting nonnegative couplings and fields by the original one. The argument applies where the path weight is positive and extends to zero coefficients by finite-volume continuity. Thus such a path's weight in the graph with added fields is bounded by its weight in the original graph with field \(u\). This pays the needed special case of AF/Panis fixed-backbone deletion monotonicity directly.

## 3. A restricted last-edge inequality with the correct stopping rule

Fix \(S\subseteq V\) containing 0 and a physical edge \(f=xy\), with \(x\in S\) and \(y\notin S\). Let \(\mathcal A_f\) be the source-\(\{0,y\}\) current event that the exploration from 0 first leaves \(S\) by taking \(xy\), at which point it stops at \(y\). Equivalently, its full source-to-source path lies in \(S\) until its final step \(xy\). Define its total normalized weight
\[
 T_f=\sum_{\substack{\alpha:0\to y\\
          \alpha\text{ first leaves }S\text{ through }xy}}
                  \rho_H(\alpha).
 \quad\hbox{Then}\quad
 \boxed{\ T_f\le\tanh J_{xy}\,K_{G,J,u}^{S}(0,x).\ }
 \tag{FWB9}
\]
The prefix before the final \(xy\) may already have visited \(x\). The proof does not identify that prefix term by term with FWB6.

On \(\mathcal A_f\), \(n_f\) is odd. Remove the entire current count on \(f\), writing \(\widehat n=n|_{H\setminus\{f\}}\). Its source set becomes
\[
 \partial\widehat n
       =\{0,y\}\mathbin{\triangle}\{x,y\}
       =\{0\}\mathbin{\triangle}\{x\}.
 \tag{FWB10}
\]
Suppose first \(x\ne0\). Before the first visit to \(x\), neither endpoint \(x\) nor \(y\) of \(f\) has been visited. Changing its current count therefore leaves every exploration choice before that first visit unchanged. This initial exploration stays in \(S\), avoids \(g\), and reaches \(x\). Let \(\mathcal F_f\) be this first-hit event for source-\(\{0,x\}\) currents on \(H\setminus\{f\}\). The image of \(\mathcal A_f\) is contained in \(\mathcal F_f\); all later excursions are now summed freely.

Writing \(W_{H\setminus\{f\}}^{\{0,x\}}(\mathcal F_f)\) for the corresponding unnormalized current sum, sum the odd counts on \(f\), replace them by even counts, and keep the original denominator unchanged:
\[
 \begin{split}
 Z_H^\varnothing T_f
 &\le \sinh J_f\,
       W_{H\setminus\{f\}}^{\{0,x\}}(\mathcal F_f)\\
 &=\tanh J_f\,\cosh J_f\,
       W_{H\setminus\{f\}}^{\{0,x\}}(\mathcal F_f)\\
 &\le \tanh J_f\,Z_H^\varnothing K_{G,J,u}^{S}(0,x).
 \end{split}
 \tag{FWB11}
\]
For the last step, adding any even count on \(f\) preserves both the sources and the first-hit event. Drop the restriction that \(n_f\) be even. The resulting sum is exactly the source-\(\{0,x\}\) current sum whose first path remains in \(S\), namely \(Z_H^\varnothing K^S(0,x)\).

If \(x=0\), FWB10 has empty source set. Drop the residual event altogether; its sum is bounded by \(Z_{H\setminus\{f\}}^\varnothing\). Multiplication by \(\cosh J_f\) gives the even-on-\(f\) part of \(Z_H^\varnothing\), hence at most the full vacuum sum. The same bound follows with \(K^S(0,0)=1\). If \(J_f=0\), the left side is zero and the assertion follows directly.

This is the restricted form of AF Proposition 4.6's last-edge odd/even argument. The restriction is stable under the current change **up to the first visit to \(x\)**, which is all that is needed. It absorbs revisits of \(x\) in the residual current sum rather than treating a loop-containing prefix as a first-hit path.

## 4. The same-graph positive-field boundary comparison

Let \(b_x\ge0\) vanish on \(S\). Write \(m_{G,u}(z)=\langle\sigma_z\rangle_{G,J,u}\) and \(m_{G,u+b}(z)=\langle\sigma_z\rangle_{G,J,u+b}\). Set
\[
 \partial_G^{\rm ext}S
   =\{y\in V\setminus S:\exists x\in S,\ xy\in E\},\qquad
 \Psi_{G,J,u}(S)
   =\sum_{\substack{xy\in E\\x\in S,\ y\notin S}}
                  J_{xy}K_{G,J,u}^{S}(0,x).
 \tag{FWB12}
\]
All sums are finite. If the external boundary is empty, interpret the right side below as zero.

**Proposition FWB-B.** At this finite-graph scope,
\[
 \boxed{\quad
 0\le m_{G,u+b}(0)-m_{G,u}(0)
 \le\Psi_{G,J,u}(S)
          \max_{y\in\partial_G^{\rm ext}S}m_{G,u+b}(y).
 \quad}
 \tag{FWB13}
\]
In particular, the kernel is not evaluated in \(S\), at zero field, or after a thermodynamic limit.

Use the old and added parallel ghost edges of Section 2. Summing their two current counts at a vertex gives
\[
          \sum_{i+j=k}\frac{u^i b_x^j}{i!\,j!}
                      =\frac{(u+b_x)^k}{k!}.
 \tag{FWB14}
\]
Thus this augmented graph represents exactly the field \(u+b\), in both source and vacuum sums. It has one fixed ghost spin, not two independently summed ghost spins, and introduces no factor of two.

The source-\(\{0,g\}\) backbone stops on its first visit to \(g\). Split its total magnetization weight according to whether its terminal ghost edge is old or added. A path of the old class has no added edge in its explored set: physical steps test only physical edges, and the final old edge precedes the added edge. FWB8 bounds each such weight by its original-\(u\) weight. Summing gives
\[
 m_{G,u+b}(0)-m_{G,u}(0)
 \le\sum_{\substack{\gamma:0\to g\\
                   \text{terminal ghost edge added}}}
                      \rho_{\rm aug}(\gamma).
 \tag{FWB15}
\]
Nonnegativity of the left side follows from field monotonicity.

Every positive-weight path on the right must leave \(S\) physically before using its added terminal edge, since \(b\) vanishes on \(S\). Stop just after its first exit edge \(xy\), and denote this initial path by \(\alpha:0\to y\). The vertex \(y\) has not previously been visited: it lies outside \(S\), while all preceding vertices lie inside. Hence \(\alpha\) is a genuine source-\(\{0,y\}\) path. Its explored set contains only physical edges, so every old and added ghost edge is retained in the residual graph.

Summing the compatible suffixes, and then enlarging to all residual source-\(\{y,g\}\) backbones, yields
\[
 \sum_{\substack{\gamma\text{ in FWB15}\\
                  \text{with initial path }\alpha}}
           \rho_{\rm aug}(\gamma)
 \le \rho_{\rm aug}(\alpha)\,
       \langle\sigma_y\rangle_{{\rm aug}\setminus\bar\alpha}
 \le \rho_{\rm aug}(\alpha)\,m_{G,u+b}(y).
 \tag{FWB16}
\]
To check the first step directly, the explored odd/even constraints of \(\alpha\) change sources \(\{0,g\}\) to \(\{y,g\}\). Their weight factors leave the residual magnetization, with its own vacuum normalization, multiplied by FWB5 for \(\alpha\). The second step restores deleted physical edges by GKS. The field is still the original vector \(u+b\); no new plus boundary is installed around the erased edges.

FWB8 also gives \(\rho_{\rm aug}(\alpha)\le\rho_H(\alpha)\). First group these legal first-exit paths by their final edge and then apply FWB9:
\[
 \begin{split}
 m_{G,u+b}(0)-m_{G,u}(0)
 &\le\sum_{\substack{xy\in E\\x\in S,\ y\notin S}}
                m_{G,u+b}(y)\,T_{xy}\\
 &\le\sum_{\substack{xy\in E\\x\in S,\ y\notin S}}
        m_{G,u+b}(y)\tanh J_{xy}\,K_{G,J,u}^{S}(0,x)\\
 &\le\Psi_{G,J,u}(S)
              \max_{y\in\partial_G^{\rm ext}S}m_{G,u+b}(y).
 \end{split}
 \tag{FWB17}
\]
The last step uses \(\tanh J_{xy}\le J_{xy}\). This proves FWB-B.

For the original plus box \(G=\Omega_n\), the increment is exactly \(b_x=\beta_c\deg_{\Omega_n^c}(x)\). If \(n=2m\) and \(S\subseteq\Omega_{m-1}\), it vanishes on \(S\), and every edge exiting \(S\) remains physical inside \(\Omega_n\), with coefficient \(\beta_c\). No factor \(\beta_c\) is dropped in this specialization.

## 5. The finite backbone mass bound, with an immediate-ghost subfamily

We use the dimension-independent content of Panis Proposition 3.9, not the higher-dimensional mass-scaling theorems. In dimension three, for every finite free physical graph \(G\subset\mathbb Z^3\), coefficients \(0\le J_e\le\beta_c\), and \(0<u\le1\),
\[
                \sum_{y\in V}K_{G,J,u}(0,y)
                        \le128\,\frac{M(u)}u .
 \tag{FWB18}
\]
Here is a direct proof of the needed upper bound, keeping the ghost-last stopping convention explicit.

For every first-hit physical path \(\gamma:0\to y\) counted by \(K(0,y)\), append the single step \(yg\) immediately on arrival at \(y\). It is legal because \(\bar\gamma\) has no ghost edge. For \(y=0\), take the empty initial path of weight one. These extended paths form a disjoint subfamily of the full source-\(\{0,g\}\) backbone expansion. Therefore
\[
 m_{G,u}(0)\ge
    \sum_{y\in V}\sum_{\gamma:0\to y}
          \rho_H(\gamma)\,
          \rho_{H\setminus\bar\gamma}(yg).
 \tag{FWB19}
\]
An arbitrary magnetization backbone may revisit its last physical vertex before going to the ghost. Such paths are not asserted to belong to this subfamily; the inequality is sufficient.

Put \(H_1=H\setminus\bar\gamma\). Let \(R_y\) be the physical edges incident to \(y\) that **remain in \(H_1\)**, and put \(H_2=H_1\setminus(R_y\cup\{yg\})\). The one-step explored set in \(H_1\) is precisely \(R_y\cup\{yg\}\). Thus
\[
 \rho_{H_1}(yg)
 =\tanh u\left(\prod_{f\in R_y}\cosh J_f\right)\cosh u\,
                   \frac{Z_{H_2}^\varnothing}{Z_{H_1}^\varnothing}.
 \tag{FWB20}
\]
No already-erased incoming edge is included again in this product.

In the spin law on \(H_2\), \(y\) is isolated and has zero field. Its spin is an independent fair sign. Since the vertex set is unchanged, the ratio of current vacuum partition functions is the ratio of spin partition functions. Consequently,
\[
 \begin{split}
 \frac{Z_{H_1}^\varnothing}{Z_{H_2}^\varnothing}
 &=\left\langle
     \exp\{u\sigma_y+\sum_{yz\in R_y}J_{yz}\sigma_y\sigma_z\}
                         \right\rangle_{H_2}\\
 &\le e^{\sum_{f\in R_y}J_f}\cosh u .
 \end{split}
 \tag{FWB21}
\]
Each \(\cosh J_f\,e^{-J_f}\ge1/2\). Since \(|R_y|\le6\), FWB20–21 imply
\[
                     \rho_{H_1}(yg)\ge2^{-6}\tanh u.
 \tag{FWB22}
\]
It follows that
\[
 \sum_yK_{G,J,u}(0,y)
 \le\frac{64\,m_{G,u}(0)}{\tanh u}
 \le128\,\frac{M(u)}u\qquad(0<u\le1).
 \tag{FWB23}
\]
Indeed \(e^{2u}\ge1+2u\) gives \(\tanh u\ge u/(1+u)\ge u/2\) in this range. GKS, insertion of any missing physical edges, and finite free exhaustion give \(m_{G,u}(0)\le M(u)\) when \(J_e\le\beta_c\). These are comparisons of physical spin means. The same proof in dimension \(d\) gives \(2^{2d+1}\); it applies in dimension three and assumes no high-dimensional magnetization estimate.

## 6. The shell choice and complete field-only induction

Let \(n=2m\) be an even positive integer. Throughout this section the kernel is computed in the single original finite graph \(G=\Omega_n\), with every physical coefficient \(\beta_c\) and uniform field \(u\). For \(j=0,\ldots,m-1\), use \(S_j=\Omega_j\). By FWB7 and positivity,
\[
 \begin{split}
 \sum_{j=0}^{m-1}\Psi_{\Omega_n,\beta_c,u}(S_j)
 &\le6\beta_c
       \sum_{|x|_\infty\le m-1}K_{\Omega_n,\beta_c,u}(0,x)\\
 &\le6\beta_c\sum_{x\in\Omega_n}K_{\Omega_n,\beta_c,u}(0,x)
 \le768\beta_c\,\frac{M(u)}u .
 \end{split}
 \tag{FWB24}
\]
A fixed inner endpoint \(x\) of an outgoing edge occurs only for \(j=|x|_\infty\). At that radius there are at most six such edges. This counts \(x=0,j=0\) as well. Hence one of these deterministic shells satisfies
\[
 \min_{0\le j<m}\Psi_{\Omega_n,\beta_c,u}(\Omega_j)
               \le\frac{1536\beta_c}{n}\frac{M(u)}u
                         \qquad(0<u\le1).
 \tag{FWB25}
\]
The chosen radius may depend on \(n,u\) and the physical graph. We need a witness only for this one finite graph. The original unit's mass argument instead uses a common probability distribution over radii whose expected flux is uniformly small for every deleted-edge graph. The present graph-dependent witness does not replace that distinct uniformity statement.

Now assume FWB-H. Select the constants in the following order:
\[
 \begin{gathered}
 u_*=\min\{u_0,1\},\qquad \theta=2^{-p-2},\\
 K\ge\max\{2C_m,\,2^p u_*^{-e}\},\\
 A\ge1\quad\hbox{so large that}\quad
           1536\beta_c C_m A^{e-1}\le\theta .
 \end{gathered}
 \tag{FWB26}
\]
This is possible because \(e-1<0\). Choose \(N_0\) to be the smallest dyadic positive integer at least \((A/u_*)^{1/r}\). Since \(A/u_*\ge1\),
\[
 N_0\le2(A/u_*)^{1/r},\qquad
 N_0^p\le2^p A^e u_*^{-e}\le K A^e .
 \tag{FWB27}
\]
For every dyadic positive integer \(n\), define \(u_n=A n^{-r}\). All dyadic base scales \(n\le N_0\) obey
\[
                  M_n^+(u_n)\le1\le K A^e n^{-p}.
 \tag{FWB28}
\]
The field bound is not invoked at these possibly large fields.

For dyadic \(n\ge2N_0\), \(u_n\le u_*\), so FWB25 and FWB2 supply \(S_n=\Omega_j\subseteq\Omega_{n/2-1}\) such that
\[
 \Psi_{\Omega_n,\beta_c,u_n}(S_n)
 \le1536\beta_c C_m\,n^{-1}u_n^{e-1}
 =1536\beta_c C_m A^{e-1}\le\theta .
 \tag{FWB29}
\]
We used \(r(1-e)=1\). This is the complete small-flux input. There is no temperature interpolation or susceptibility estimate.

Write \(m=n/2\). Every \(y\in\partial_{\Omega_n}^{\rm ext}S_n\) lies in \(\Omega_m\). The translated box \(y+\Omega_m\) lies in \(\Omega_n\), so plus-boundary domain comparison and translation invariance give
\[
 \max_{y\in\partial_{\Omega_n}^{\rm ext}S_n}
       \langle\sigma_y\rangle_{\Omega_n,\beta_c,u_n}^{+}
       \le M_m^+(u_n)\le M_m^+(u_m).
 \tag{FWB30}
\]
The first comparison conditions the exterior of the smaller box to its maximal spin configuration; it retains the same original coefficients and field. The second uses \(u_n\le u_m\). By FWB13 and the physical free-volume comparison,
\[
                  M_n^+(u_n)
            \le M(u_n)+\theta M_m^+(u_m).
 \tag{FWB31}
\]
Apply the induction hypothesis at \(m\):
\[
 \begin{split}
 M_n^+(u_n)
 &\le C_m A^e n^{-p}
            +\theta K A^e(n/2)^{-p}\\
 &= (C_m+\theta2^p K)A^e n^{-p}
 \le \frac34 K A^e n^{-p}
 \le K A^e n^{-p}.
 \end{split}
 \tag{FWB32}
\]
Here \(C_m\le K/2\) and \(\theta2^p=1/4\). The induction holds at every dyadic scale, including all bases already paid by FWB28.

For real \(R\ge1\), choose the largest dyadic \(n\le R\), so \(n\le R<2n\). Zero-field plus magnetization decreases as its box grows, and increases when a positive field is added. Therefore
\[
 a_R\le a_n\le M_n^+(u_n)
            \le K A^e n^{-p}
            \le2^p K A^e R^{-p}.
 \tag{FWB33}
\]
Real-radius boxes mean their lattice intersections, so this covers every real \(R\ge1\). Theorem FWB-A is proved.

## 7. The H2 application and the stronger existing conditional rate

For clarity, the original H2 premise is the all-real-mesh covariance limit with fixed \(c>0\), \(1/2<\Delta<1\), and all real Schwartz functions \(f,g\):
\[
 \Phi_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x,\qquad
 \mu[\Phi_a(f)\Phi_a(g)]
       \longrightarrow
       \iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy
                      \quad(a\downarrow0).
 \tag{FWB34}
\]
[BS010](boundary-screening.md), especially BS7–8 and BS16, already obtains the all-direction lattice envelope from this premise. Alternatively, the envelope may be assumed directly. In the strict window \(9/14<\Delta<3/4\), [CWR021](conditional-wired-boundary-rate.md), Sections 4–5, proves
\[
 G_{\beta_c}(x)\le C(1+|x|)^{-2\Delta}
 \quad\Longrightarrow\quad
 M(u)\le C_m u^{e_\Delta},\qquad
 e_\Delta=\frac{14\Delta-9}{18\Delta-9}\in(0,1/3).
 \tag{FWB35}
\]
The field power is inherited from CWR's already proved original-model AF argument; it is not inferred here from GKS. We use only this field conclusion of CWR, not its separate susceptibility conclusion.

**Corollary FWB-C.** Under that envelope, and hence under H2 in the same strict window, for every real \(R\ge1\),
\[
 \boxed{\quad
 a_R\le C_\Delta R^{-p_\Delta},\qquad
 p_\Delta=\frac{14\Delta-9}{4\Delta},\qquad
 r_\Delta=\frac{18\Delta-9}{4\Delta}.
 \quad}
 \tag{FWB36}
\]
This follows from \(1-e_\Delta=4\Delta/(18\Delta-9)\). It asserts no positive power when \(\Delta\le9/14\) and contains no endpoint statement at \(\Delta=3/4\).

The comparison to our own RWB037 is
\[
 p_\Delta^{037}
     =\frac{14\Delta-9}{2(3-2\Delta)},\qquad
 \frac{p_\Delta}{p_\Delta^{037}}
     =\frac{3-2\Delta}{2\Delta}>1,\qquad
                     0<p_\Delta<\frac12<\Delta .
 \tag{FWB37}
\]
Thus FWB-C strictly improves the exponent of own 037 without a logarithmic loss. This is not the strongest existing consequence of the same covariance hypothesis.

At the fixed public main commit ecc41f912480a80a4c0854db777fcfdfccc799b3, the original unit's complete [boundary-magnetization-bound.md](../../critical-3d-ising-conformal-limit/work/boundary-magnetization-bound.md) proves, in this same strict envelope window,
\[
 a_R\le C_\Delta R^{-s_\Delta^{\rm prior}},\qquad
 s_\Delta^{\rm prior}=\frac{14\Delta-9}{5-4\Delta}
                  >\frac{14\Delta-9}{4\Delta}=p_\Delta .
 \tag{FWB38}
\]
For the strict inequality, \(5-4\Delta<4\Delta\) because \(\Delta>9/14>5/8\). That note also treats \(\Delta=3/4\) with \(R^{-3/4}(\log R)^2\), which this corollary does not reproduce or strengthen.

Its stronger input to the boundary induction is the near-critical sharp-length estimate
\[
 L(\beta_c-t)\le C t^{-\nu_\Delta^*},
 \qquad \nu_\Delta^*=\frac{5-4\Delta}{4\Delta},
 \qquad
 s_\Delta^{\rm prior}
       =\frac{e_\Delta}{\nu_\Delta^*(1-e_\Delta)}.
 \tag{FWB39}
\]
The complete prior proof obtains this from a local susceptibility interpolation in Duminil-Copin–Panis (DCP), arXiv:2404.05700v2, proof equation (1.19), and then uses EGPS's temperature/field induction. DCP's operative statement is for \(d\ge3\), \(\beta\le\beta_c\), and scales between a fixed lower cutoff and \(L(\beta)\); it is not a high-dimensional-only premise. The prior work therefore uses more information than the sole magnetic hypothesis FWB-H.

The original unit's complete [magnetic-mass-bound.md](../../critical-3d-ising-conformal-limit/work/magnetic-mass-bound.md) already proves a baseline magnetic comparison length \(O(M(u)/u)\), using Panis's mass estimate and a common random-shell distribution uniformly over deleted physical-edge graphs. This is methodological ancestry of Section 6. It also develops stronger conditional magnetic lengths by subcritical integration. The two complete prior notes read here do not state FWB13 or the direct field-only dyadic theorem FWB3. This is a bounded comparison to identified complete objects, not a repository-wide novelty claim.

The original boundary note has blob c44fe1735b63f28e6693ce17f4bf76cee4900906, introduced at commit 0796c9b24b3cb349db36d8885095b95ba7ba49e9. The mass note has blob 90f9073d0b1fc2120bb4194af3d61e743d6074bb, introduced at d12f247d2f90b6d288773694ec0b26545e841c66. The current fixed-head blobs equal those introduction blobs. Their embedded Review paragraphs and the original unit's research ledger record independent proof/source checks and acceptance. We actually read those records, not their underlying historical review sessions; they are not additional votes on this manuscript.

## 8. What the new interface does and does not pay

For an application with an already proved error bound \(A_a a_{R(a)}\), the conditional corollary gives the sufficient estimate
\[
 A_a\le C a^{-\Delta},\quad R(a)\ge a^{-b}
 \quad\Longrightarrow\quad
 A_a a_{R(a)}\le C a^{b p_\Delta-\Delta}.
 \tag{FWB40}
\]
It tends to zero when \(b>\Delta/p_\Delta>1\). The exact-model error inequality remains that application's premise. Failure of this sufficient estimate is not a lower bound on the actual error. A lattice buffer of order \(a^{-1}\), corresponding to a fixed macroscopic distance, is still unpaid by FWB-C.

The original finite GHS comparison in RWB32 remains
\[
 M(u)\le M_R^+(u)
      \le a_R+C u R^{d_\Delta},\qquad
                     d_\Delta=3-2\Delta>1.
 \tag{FWB41}
\]
For completeness, the derivative in \(u\) is the sum of covariances in the finite plus law. GHS bounds those covariances by the original zero-field finite-free correlations; the envelope and free-domain monotonicity bound their sum by \(C R^{3-2\Delta}\). The initial mean is the actual \(a_R\). This uses no planar estimate and no change in the original state.

Substituting FWB36 and choosing \(R\) of order \(u^{-1/(d_\Delta+p_\Delta)}\) gives only
\[
 M(u)\le C u^{p_\Delta/(d_\Delta+p_\Delta)},\qquad
 \frac{p_\Delta}{d_\Delta+p_\Delta}
 =\frac{e_\Delta}{d_\Delta(1-e_\Delta)+e_\Delta}
                              <e_\Delta.
 \tag{FWB42}
\]
The strict inequality follows from \(d_\Delta>1\). This feedback does not improve the field hypothesis already supplied by CWR.

The stronger field exponent that would pay the pressure argument at the prescribed spin normalization is
\[
 q_*=\frac{\Delta}{3-\Delta},\qquad
 q_*-e_\Delta
 =\frac{(3-4\Delta)(9-8\Delta)}
        {(3-\Delta)(18\Delta-9)}>0.
 \tag{FWB43}
\]
RWB35–36 gives the complete finite-source/Portmanteau argument for Gaussian exclusion under that additional bound. With only \(e_\Delta\), the mesh factor in the analogous log-mgf estimate has exponent
\[
 (3-\Delta)(1+e_\Delta)-3
 =(3-\Delta)e_\Delta-\Delta
 =-\frac{(3-4\Delta)(9-8\Delta)}{18\Delta-9}<0.
 \tag{FWB44}
\]
It therefore supplies no uniform subquadratic limiting pressure bound. Neither this calculation nor the stronger prior boundary rate in the strict window closes the original non-Gaussianity question.

## 9. Primary sources, ownership and the remaining problem

The primary references are used at the following precise scopes.

- **AF**, [On the critical behavior of the magnetization in high-dimensional Ising models](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), Section 4, especially Definitions 4.3/4.5 and Propositions 4.4/4.6. Its first-hit endpoint convention and odd/even last-edge proof are used in Sections 2–3. AF's original ordering puts ghost edges first; the present ghost-last ordering follows Panis. No arbitrary terminal revisit is silently identified with a \(K\)-path.
- **Panis**, [Mass scaling of the near-critical Ising model in dimensions \(d\ge4\), arXiv:2608.24868v1](https://arxiv.org/html/2608.24868v1), Sections 3.1–3.3, especially the source/field conventions, Definitions 3.4–3.5, Proposition 3.7, and the dimension-independent Proposition 3.9 (3.21). Section 5 proves the needed \(2^{2d+1}\) bound using only an immediate-ghost subfamily and the remaining incident physical edges. Remark 4.2 explicitly warns that the required general volume monotonicity of \(K\) is unavailable; this proof does not use it. The \(d\ge4\) magnetization, susceptibility and mass-scaling results are not premises.
- **EGPS**, [One-arm exponents of the high-dimensional Ising model, arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1), Section 5.2, especially the parallel-ghost field comparison in Lemma 5.8 and the finite plus/free mechanism in Lemma 5.10. Section 4 retains the original uniform field in the prefix law instead of deleting to the zero-field \(S\) correlation. The present induction changes only the uniform field, so it does not invoke EGPS Section 3.2.2's temperature derivative or its high-dimensional small-flux theorem.
- **DCP**, [New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1 and Theorems 1.2–1.3, including the full proof of 1.3 and equation (1.19), only to check the stronger prior unit's actual source scope. That near-critical theorem is not a premise of FWB-A.
- **Own BS010 / CWR021 / RWB037** and the two pinned original-unit notes are referenced at the exact uses in Sections 7–8. Their earlier reviews retain their original object-specific scopes. None substitutes for a complete new review of this manuscript.

Root proposed the field-only interface and its parameter arrangement. Peer032 contributed the prior Panis shell screening and the hand checks of the restricted last-edge argument and immediate-ghost mass proof. Audit033 supplied the same-graph comparison, the first-hit repair, the complete manuscript and the bounded original-unit/source comparison. These are formation contributions, not independent review votes. No forming manuscript from batch 039 is used.

All new reasoning is hand mathematics. No numerical, symbolic, enumeration, mathematical-test or formal-proof program was run. The companion handoff records the actual actor-specific source domains, frozen-object identities and the pending review state; text retrieval or an archived assertion of another person's visual check is not our own pixel inspection.

The result is a reusable original-model **upper** boundary interface under an unproved magnetic input. It does not establish H2, identify an actual exponent, force a positive normalized deletion-minus-compensation response, or exclude a Gaussian candidate. Fixed pure-power normalization, full all-real-mesh and all-Schwartz mixed-moment convergence, non-Gaussianity, the full OS requirements and complete Möbius covariance remain parts of the **OPEN** original problem.
