# A physical folded source cluster and its exact exterior law

Unit **Ising 3.3.7**, batch **019**, 2026-10-12 UTC. Author candidate **v1**.
Mathematical contributors: **/root/audit_response** and **root / Lacia**.
A complete new noncontributor review is pending. The original problem remains **OPEN**.

## 1. What this manuscript identifies

The object is the original zero-field, unit-nearest-neighbor critical free state \(\mu\) on \(\mathbb Z^3\). The physical reflection is \(\theta(x_1,z)=(-x_1,z)\), with upper half \(H=\{x_1>0\}\) and plane \(P=\{x_1=0\}\). Retain the actual variables and law from [CC](conditional-cumulant.md), [FE](folded-boundary-exhaustion.md), and [FSC](folded-sector-completion.md):
\[
 q_x=(\sigma_x-\sigma_{\theta x})/2,\qquad
 r_x=(\sigma_x+\sigma_{\theta x})/2\ (x\in H),\qquad
 r_i=\sigma_i\ (i\in P),\qquad D=\{x:q_x\ne0\},\quad \rho=\operatorname{Law}_\mu(D).
 \tag{FCS1}
\]
FSC identifies, for \(\rho\)-almost every \(D\), the independent conditional sign kernels on \(D\) and \((H\setminus D)\cup P\), their canonical free FK laws, and fair signs on all complete finite FK components. Denote those edge kernels by \(\phi_D^q,\phi_D^t\). Their exponent couplings are \(2\beta_c\) on upper q edges and upper/upper-to-plane t edges, and \(\beta_c\) on plane-to-plane t edges. Inactive vertices and edges are absent.

The main result below is an exact source-biased law of a **complete q FK component** and its actual exterior spin law. That exterior is obtained by deleting the component and its physical reflection and then inserting explicitly specified **ferromagnetic reflection edges**. The once-counted plane is retained. Averaging this law gives the original plane response; it does not give a positive macroscopic response.

The underlying complete-cluster conditioning and boundary-compensation method is already present in the base unit's [Ginibre cluster deletion](../../critical-3d-ising-conformal-limit/work/ginibre-cluster-deletion.md), (3)–(16), for two independent original replicas. Its methods and source-law cautions are credited. Here the prior is the single physical reflection law \(\rho\), the plane belongs to the agreement sector only, and the infinite law is the one now identified by FSC. It is not the independent-replica prior of that source or of 3.3.6 CCS/CFK.

## 2. The source law, including repeated marks

First take a finite symmetric free induced box \(\Lambda=H_\Lambda\sqcup P_\Lambda\sqcup\theta H_\Lambda\), at the actual coefficient \(\beta=\beta_c\). Let
\[
 \mathbb B_\Lambda(dD,d\eta^q,d\eta^t)
 =\rho_\Lambda(dD)\phi^q_D(d\eta^q)\phi^t_D(d\eta^t).
\]
All components, including isolated active vertices, are retained. The q and t signs are independent fair component signs conditional on this geometry. Take nonzero finite nonnegative upper coefficients \(w_x\), and write
\[
 U_w=\sum_{x\in H_\Lambda}w_x\sigma_x,\qquad
 Q_w=\sum_xw_xq_x=(U_w-\theta U_w)/2,\qquad
 z_w=E_{\mu_\Lambda}Q_w^2>0,\qquad
 W_C=\sum_{x\in C}w_x .
 \tag{FCS2}
\]
At a fixed finite source all random variables here are bounded. Positivity of \(z_w\) follows from finite spin support and a nonzero coefficient; the same statement in the infinite original state follows from the finite-energy support of every finite spin marginal.

Put
\[
 M_w(\eta^q)=\sum_{C\in\mathcal C_q(\eta^q)}W_C^2,\qquad
 A_w(D)=E_{\phi_D^q}M_w
       =E_{\nu_D^q}Q_w^2,\qquad E_{\mathbb B_\Lambda}M_w=E_{\rho_\Lambda}A_w=z_w .
 \tag{FCS3}
\]
The first identity is the conditional second moment of the independent fair component signs. Define a probability law retaining ordered marks \(x,y\) by
\[
 \boxed{\quad
 d\widehat{\mathbb B}_{\Lambda,w}(D,\eta^q,\eta^t,x,y)
 =\frac{w_xw_y}{z_w}
   \mathbf1_{\{x,y\in D,\ x\leftrightarrow y\ {\rm in}\ \eta^q\}}\,
       \mathbb B_\Lambda(dD,d\eta^q,d\eta^t).
 \quad}
 \tag{FCS4}
\]
Summing the marks gives \(M_w/z_w\), so its total mass is one. There is no per-configuration replacement of the global denominator \(z_w\). Equivalently first tilt the geometry by \(M_w/z_w\), then choose its marked component with weights \(W_C^2/M_w\), then choose its two ordered marks with weights \(w_xw_y/W_C^2\). Only positive-mass cases are divided; any arbitrary kernel on a zero-mass case is immaterial.

Hiding both marks and q edges gives the actual set tilt
\[
 \rho_{\Lambda,w}(dD)=\frac{A_w(D)}{z_w}\rho_\Lambda(dD).
 \tag{FCS5}
\]
It also is the \(D\)-marginal of the original positive spin density \(Q_w^2/z_w\). The analogous equality holds when t spins or t edges are retained, because q signs are independent of that sector conditional on \(D\). FCS4 does **not** claim that the original fair q-sign kernel remains the conditional sign kernel of the full \(Q_w^2\)-tilted spin law. Q signs have been integrated out for this construction.

The induced mark prior is
\[
 \widehat p_{\Lambda,w}(x,y)
 =\frac{w_xw_y}{z_w}\,E_{\mu_\Lambda}q_xq_y
 =\frac{w_xw_y}{2z_w}
       [G_\Lambda(x,y)-G_\Lambda(x,\theta y)] .
 \tag{FCS6}
\]
This nonnegative kernel is fixed by the physical fold. It is not the ordinary \(w_xw_yG_\Lambda(x,y)/\operatorname{Var}U_w\) current prior. For \(x=y\), the bracket equals \(1-G_\Lambda(x,\theta x)\), and q activity is still required. A repeated mark is not assigned probability one of being q active.

For further normalization detail let \(Z_q^{xy}(D)\) be the q spin partition sum with insertion \(s_xs_y\), zero if a required vertex is absent, and equal to \(Z_q(D)\) for \(x=y\in D\). CC's exact physical partition identity gives
\[
 \widehat{\mathbb B}_{\Lambda,w}(D,x,y)
 =\frac{w_xw_y Z_q^{xy}(D)Z_t((H_\Lambda\setminus D)\cup P_\Lambda)}
        {Z_\Lambda z_w}.
 \tag{FCS7}
\]
Thus the cancellation is exactly of the single \(Z_q(D)\) in its conditional two-point function. Neither \(Z_\Lambda\), the plane weights, nor \(z_w\) is squared.

A finite-current version further records what would be lost by replacing this law with a hard-path tilt. With
\[
 {\cal Z}_{q,D}^{S}=\sum_{\partial n=S}\prod_{e\in E(D)}
                       \frac{(2\beta)^{n_e}}{n_e!},
 \qquad Z_q^{xy}(D)=\mathbf1_{\{x,y\in D\}}\,
                  2^{|D|}{\cal Z}_{q,D}^{x\triangle y},
\]
FCS7 lifts to the nonnegative finite law
\[
 \frac{w_xw_y\,2^{|D|}Z_t((H_\Lambda\setminus D)\cup P_\Lambda)}
      {Z_\Lambda z_w}
 \mathbf1_{\{x,y\in D,\ \partial n=x\triangle y,\ \operatorname{supp}n\subset E(D)\}}
 \prod_e\frac{(2\beta)^{n_e}}{n_e!}.
 \tag{FCS8}
\]
This is an auxiliary single q-source current, not the original two-current NS record. Conditional on its full \(n,x,y\), \(D\) is weighted by \(2^{|D|}Z_t(S_D)\) on sets containing all incident vertices and marks. Relative to \(\rho_\Lambda\), this retains a factor \(1/{\cal Z}_{q,D}^{\varnothing}\). It is therefore not simply \(\rho_\Lambda\) conditioned to contain an arbitrarily chosen positive path. No infinite-volume current construction is imported from FCS8.

## 3. Conditioning a complete q component

Fix a nonempty \(C\subset H_\Lambda\). The event
\[
 E_C=\{C\text{ is a complete active q FK component}\}
 \tag{FCS9}
\]
requires q activity at every vertex of \(C\), internal connectedness, and closure of every outgoing eligible q edge. For an anchor \(x\in C\), it is exactly \(\{x\in D,\ C_q(x)=C\}\). Consider only positive-probability \(C\); its induced upper graph is connected. Let
\[
 \begin{split}
 \Lambda_C&=\Lambda\setminus(C\cup\theta C),&
 h_C(y)&=\beta\,\#\{x\in C:x\sim y\},\quad y\in H_\Lambda\setminus C,\\
 H_C^{\rm bd}&=\sum_{y\in H_\Lambda\setminus C}h_C(y),&
 p_q&=1-e^{-4\beta},\\
 a_C&=2e^{2\beta|E_H(C)|}
       \mathbf P_{p_q}^{E_H(C)}
           (\text{the internal graph on }C\text{ is connected}) .
 \end{split}
 \tag{FCS10}
\]
The Bernoulli probability is a sum over all connected spanning edge sets on the induced \(C\), with their actual independent opening/closure probabilities. It equals one for a singleton. It is not the probability of one selected path.

Let \(\nu_{\Lambda,C}^{h}\) be the zero-field ferromagnetic spin law on the physical graph \(\Lambda_C\), retaining all its original edges at \(\beta\) and adding an edge between \(y\) and \(\theta y\) with exponent coefficient \(h_C(y)\) at each listed upper boundary vertex. Write \(Z_{\Lambda_C}^{h}\) for its partition function. The reflection edges connect the two open halves; no half-space conditional-iid assertion is made for this modified exterior.

**Theorem FCS-A (exact finite exterior).** The original exterior physical spins, conditional on \(E_C\), have law \(\nu_{\Lambda,C}^{h}\), and
\[
 \boxed{\quad
 \mathbb B_\Lambda(E_C)
   =\frac{a_C e^{-H_C^{\rm bd}} Z_{\Lambda_C}^{h}}{Z_\Lambda}.
 \quad}
 \tag{FCS11}
\]
Further conditioning on a compatible pair of marked vertices in \(C\), the complete internal q edge set, or its common q sign leaves this exterior law unchanged. A selector using additional exterior data is not covered by that statement.

**Proof.** The finite ES construction can equivalently be sampled by drawing the original physical spins and then opening eligible active same-sign q edges with probability \(p_q\); t edges have their own correct probabilities. Conditional on a connected q component \(C\), all its q signs equal one common \(\varepsilon\), so \(\sigma_x=\varepsilon,\ \sigma_{\theta x}=-\varepsilon\) for \(x\in C\). Internal physical energies contribute \(e^{2\beta|E_H(C)|}\); summing its two signs and all connected internal q edge sets gives precisely \(a_C\).

For a crossing upper edge \(xy\), \(x\in C,y\notin C\), first suppose \(y\) is q active. If \(q_y=\varepsilon\), its physical Boltzmann factor is \(e^{2\beta}\) and its required q closure contributes \(1-p_q=e^{-4\beta}\). If \(q_y=-\varepsilon\), the Boltzmann factor is \(e^{-2\beta}\) and it is automatically closed. In both cases the combined factor is \(e^{-2\beta}\). If \(y\) is t active, the crossing physical interaction vanishes and there is no eligible q edge, giving factor one. Consequently the entire upper crossing boundary contributes
\[
 \exp\!\left[-2\sum_y h_C(y)\mathbf1_{\{y\in D\}}\right]
 =e^{-H_C^{\rm bd}}
   \exp\!\left[\sum_yh_C(y)\sigma_y\sigma_{\theta y}\right].
 \tag{FCS12}
\]
This factor is independent of \(\varepsilon\).

When \(x\in C\) neighbors a plane vertex \(i\), its two original physical edges have total exponent
\(\beta(\sigma_x+\sigma_{\theta x})\sigma_i=0\).
There is no q edge to the plane. Such edges introduce neither an extra \(h_C(i)\) nor a plane magnetic field. All retained plane-to-plane edges still occur once.

The remaining weight is exactly the original physical exponent on \(\Lambda_C\) times the positive reflection-edge factor in FCS12. Summing it gives \(Z_{\Lambda_C}^{h}\), proving the conditional law and its event probability. Fixing an internal connected edge set merely replaces its Bernoulli sum in \(a_C\) by its particular probability; fixing \(\varepsilon\) removes the factor two. Marks in \(C\) add only their deterministic weights. None changes the exterior factor. \(\square\)

One may also check the partition cancellation directly. Conditional on \(D\supset C\), its q component probability is
\[
 \phi_D^q(E_C)
 =\frac{a_C e^{-2\beta|\partial_D C|} Z_q(D\setminus C)}{Z_q(D)}.
 \tag{FCS13}
\]
Multiplication by CC's \(Z_q(D)Z_t(S_D)/Z_\Lambda\) leaves the folded partition on \(H_\Lambda\setminus C\), with the membership penalty \(e^{-2\sum_y h_C(y)\mathbf1_{\{y\in D\}}}\), which is FCS12. This retains the free partition factors of every remaining isolated sign.

After a path is selected from the complete marked component by any fixed measurable rule using its internal edges and marks, the exterior **conditional on the full \(C\)** is still FCS-A. If only the path is retained, it is a mixture of these exterior laws over possible full \(C\), with the original selector probabilities. The exact \((D,x,y,\gamma)\) density is
\[
 \frac{w_xw_y}{z_w}\rho_\Lambda(dD)\,
  \phi_D^q\{x\leftrightarrow y,\ \Gamma_{x,y}(\eta^q)=\gamma\}.
 \tag{FCS14}
\]
It contains its full path-selection likelihood; it is not a constant times \(\mathbf1_{\{\gamma\subset D\}}\rho_\Lambda(dD)\). A repeated pair has its complete marked component and may use a length-zero path.

## 4. The critical infinite law and the order of limits

This section pays the passage for the specified original \(\mu\). FSC's proved full-measure set is used; no claim about arbitrary deterministic \(D\) is needed.

First, the reverse ES conditional-edge kernel used in the preceding proof remains valid for each of FSC's unique sector states. To see this for a fixed good \(D\), take its finite free induced graphs. For any finite edge set and any spin cylinder, finite ES says that, conditional on the endpoint spins, those edges are independent with opening probabilities \(p_e\mathbf1_{\{s_i=s_j\}}\). Each resulting joint cylinder probability is an expectation of a fixed bounded spin cylinder function. Unique free-spin convergence passes it to \(\nu_D^q\) or \(\nu_D^t\). Finite complete-root-component passage, already paid in FSC, identifies this joint limit with its fair-component-sign construction. A monotone class over spin cylinders therefore gives the reverse product edge kernel conditional on the whole sector spin field.

It follows that the full physical coupled law \(\mathbb B\), including its signs when needed, may equivalently be drawn from the original \(\mu\), followed by independent eligible-edge coins in each sector. Every finite spin/edge/membership cylinder is consequently the limit of the corresponding coupled free boxes. In particular \(E_C\) is a finite cylinder for every fixed finite \(C\): internal connectedness, its finitely many required active sites, and closure of its finitely many outgoing q edges suffice. All these claims concern actual edge events, not global connection inferred from local convergence.

Let \(\nu_C^0\) be the free spin law on \(\mathbb Z^3\setminus(C\cup\theta C)\) at the original coefficient. It is unique. One direct verification avoids an additional random-domain theorem: removing the finitely many edges incident to \(C\cup\theta C\) is a bounded local change of the original exponent. For any bounded finite interaction change \(F\), the transformation \(\lambda\mapsto e^F\lambda/\lambda(e^F)\) is a bijection between the two sets of Gibbs states, with inverse using \(-F\); the DLR kernels verify this by cancelling the factors outside each finite conditional volume. The original critical zero-field state is unique by the ADS input already used in FE. Its finite modification is therefore unique; the isolated deleted spins can be integrated out. The same finite-tilt argument after adding the finitely many reflection edges proves that
\[
 \nu_C^{h}(d\sigma)=
 \frac{\exp(\sum_yh_C(y)\sigma_y\sigma_{\theta y})}
      {\nu_C^0\exp(\sum_yh_C(y)\sigma_y\sigma_{\theta y})}\,
 \nu_C^0(d\sigma)
 \tag{FCS15}
\]
is the unique modified exterior law. Finite free boxes with these fixed changes converge to it.

For each fixed finite \(C\), take free boxes containing \(C\) and all its neighbors. The event probability is positive in the limit: choose q-active common signs on \(C\), a connected internal opening, and close its finite outgoing edges; finite-energy physical marginals and finite nondegenerate coin probabilities give a positive probability. Finite cylinder convergence passes the conditional exterior cylinder probabilities in FCS11. Their limit, just identified by FCS15, proves the **actual**
\[
 \operatorname{Law}(\sigma|_{(C\cup\theta C)^c}\mid E_C)=\nu_C^h .
 \tag{FCS16}
\]
Thus the finite event-probability formula in FCS11 has its original-state limit through the finite partition ratios. There is no infinite partition function \(Z_\mu\) in this assertion.

For a fixed finite nonzero \(w\), define the coupled law \(\mathbb B\), \(M_w,A_w,z_w\) and FCS4 directly in that original infinite state. FSC says every active q component is finite almost surely. Hence
\[
 \boxed{\quad
 \pi_w(C)=\frac{W_C^2}{z_w}\,\mathbb B(E_C),
 \qquad C\subset H\text{ finite nonempty},\qquad
 \sum_C\pi_w(C)=1.
 \quad}
 \tag{FCS17}
\]
The sum is over a countable set of components; it retains all source coincidences. Conditional on this marked complete \(C\), its exterior law is FCS16. There is no size or position cutoff in the identity.

For explicit compatibility with finite-source outer exhaustion, the probabilities \(\pi_{\Lambda,w}(C)\) converge to FCS17 for each fixed \(C\), by the preceding cylinder passage and \(z_{\Lambda,w}\to z_w>0\). The limiting atom masses sum to one. On the countable set of finite \(C\), pointwise convergence of all atom probabilities to a probability law implies total-variation convergence: choose finitely many limiting atoms with mass at least \(1-\epsilon\), pass them, and bound the complementary masses. This is the required complete-component passage under the actual source law. If extra fixed spin/edge cylinders are retained, apply the same finite-atom argument to their joint probabilities. No uniform diameter bound was assumed.

Nonnegative summable sources can then be restored at **each fixed physical scale**. If \(w^A=w\mathbf1_A\), \(W=\sum w_x\), \(W_A=\sum_Aw_x\), positivity and the correlation bound by one give
\[
 0\le z_w-z_{w^A}\le W^2-W_A^2,\qquad
 0\le M_w-M_{w^A}\le W^2-W_A^2.
 \tag{FCS18}
\]
Choose a fixed finite \(A_0\) with
\(c_0=\sum_{x\in A_0}w_x^2E_\mu q_x^2>0\); then \(z_{w^A}\ge c_0\) for \(A\supset A_0\).
On the marked space FCS4, conditioning both marks to lie in \(A\) gives exactly the \(w^A\) law, and
\[
 \|\widehat{\mathbb B}_w-\widehat{\mathbb B}_{w^A}\|_{\rm TV}
 =1-\frac{z_{w^A}}{z_w}
 \le\frac{W^2-W_A^2}{c_0}\longrightarrow0 .
 \tag{FCS19}
\]
Appending or hiding the complete marked component cannot increase this distance. The factor \(E q_x^2\) in \(c_0\) is necessary; q activity is not automatic. For sufficiently large finite boxes a positive fraction of this same \(c_0\) is a valid denominator, so the usual fixed-source/outer-volume/truncation three-term argument applies as well.

The order is: fix the source and a particular finite \(C\); take the original outer free-volume limit and identify its exterior; use the countable complete-\(C\) probability law; if necessary restore an \(\ell^1\) source at that fixed scale; only then vary the physical mesh. Qualitative finite-component convergence in this order supplies no source-uniform cluster-tail rate.

## 5. Exact original response and the two opposing terms

Let \(W\) be any fixed bounded plane observable. In applications it is a finite nonnegative linear combination of even plane monomials, in particular
\[
 T_\ell=\sum_{i\in P}\ell_i\sigma_i,\qquad
 W=T_\ell^2,\quad \ell_i\ge0,\qquad z_\ell=E_\mu T_\ell^2 .
\]
Let \(v_w=\operatorname{Var}_\mu(U_w\mid\mathcal B)\), with \(\mathcal B\) the full microscopic plane. CC14 identifies \(E[Q_w^2\mid\mathcal B]=v_w/2\). FSC's conditional sector product gives \(H_W(D)=\nu_D^t(W)\) and
\[
 \begin{split}
 B_W&:=-\operatorname{Cov}_{\mu|_{\mathcal B}}(v_w,W)
      =-2\operatorname{Cov}_{\rho}(A_w,H_W),\\
 E_{\rho_w}H_W
 &=\sum_C\pi_w(C)\nu_C^h(W),\\
 \boxed{\quad
 B_W=2z_w\left[E_\mu W-\sum_C\pi_w(C)\nu_C^h(W)\right].
 \quad}
 \end{split}
 \tag{FCS20}
\]
The second equality follows by summing the complete marked-component law before the conditional exterior identity. In particular it does not condition on an arbitrarily selected path. At fixed source and \(W\), boundedness justifies every sum. This identity holds for arbitrary bounded \(W\); the nonnegative sign of \(B_W\) uses CC for the specified nonnegative even coefficients.

For this last class of \(W\), free-domain GKS and positive-edge GKS give two separately nonnegative quantities
\[
 d_W(C)=E_\mu W-\nu_C^0(W)\ge0,\qquad
 c_W(C)=\nu_C^h(W)-\nu_C^0(W)\ge0.
 \tag{FCS21}
\]
Thus
\[
 \boxed{\quad
 \frac{B_W}{2z_w}
    =E_{\pi_w}d_W(C)-E_{\pi_w}c_W(C).
 \quad}
 \tag{FCS22}
\]
These are respectively the effect of deleting \(C\cup\theta C\) and the compensation supplied by the actual reflection edges. The total response is nonnegative by CC, but no inequality \(d_W(C)\ge c_W(C)\) is asserted for each \(C\). Restricting the sum to a geometric good event is not automatically a lower bound. Simply dropping the second nonnegative average gives an **upper** bound.

The compensation has an exact finite-dimensional interpolation at every fixed \(C\):
\[
 c_W(C)=\int_0^1\sum_y h_C(y)\,
       \operatorname{Cov}_{\nu_C^{s h}}
          (W,\sigma_y\sigma_{\theta y})\,ds .
 \tag{FCS23}
\]
Only finitely many \(y\) appear. The integrand is nonnegative for this \(W\) by GKS. For \(W=T_\ell^2\), the ordinary zero-field Lebowitz upper bound, summed over its plane pair coefficients, and reflection symmetry yield
\[
 0\le c_{T_\ell^2}(C)
 \le2\sum_yh_C(y)\int_0^1
       \left(\sum_{i\in P}\ell_i
              \nu_C^{s h}(\sigma_i\sigma_y)\right)^2ds .
 \tag{FCS24}
\]
Indeed each pair covariance is at most its two crossing pairings; reflection identifies their two boundary-source convolutions. Repeated plane labels cause no difficulty, since their covariance is zero and the upper bound remains nonnegative. Crucially these are the actual **hole-plus-reflection-edge** correlations. They cannot be replaced above by homogeneous critical \(G\) using domain deletion alone: the added reflection edges are not in that homogeneous nearest-neighbor graph.

One concrete way a geometric estimate could pay the missing response, for \(W=T_\ell^2\), would be to show on one specified scale family
\[
 E_{\pi_w}d_W(C)\ge\delta z_\ell,\qquad
 E_{\pi_w}c_W(C)\le(1-\epsilon)E_{\pi_w}d_W(C)
 \quad(\delta,\epsilon>0\text{ fixed}).
 \tag{FCS25}
\]
FCS22 would then give \(B_W\ge2z_wz_\ell\delta\epsilon\). Neither estimate in FCS25 is proved here. Their separate geometric content is the deletion effect **and its actual compensation budget**, under the marked law FCS17. This is an interface for future estimates, not a general macroscopic-floor theorem.

For reference, nonnegativity of \(A_w,H_W\) already gives \(B_W\le2z_wE_\mu W\) when its sign is known. A useful signed-source matrix version follows from the same fold. For a finite vector of arbitrary real upper sources, let \(K=E\operatorname{Cov}(\mathbf U\mid\mathcal B)=2E\,\mathbf Q\mathbf Q^{\mathsf T}\). For a plane pair \(e=\{i,j\}\), write \(g_e=E\sigma_i\sigma_j\) and \(B_e=-\operatorname{Cov}(\operatorname{Cov}(\mathbf U\mid\mathcal B),\sigma_i\sigma_j)\). The [PO](plane-response-order.md) signed-source sign and \(E[\mathbf Q\mathbf Q^{\mathsf T}\mid D]\succeq0,\ \nu_D^t(\sigma_i\sigma_j)\ge0\) give
\[
 0\preceq B_e\preceq g_eK .
 \tag{FCS26}
\]
This is a direct finite-fold/GKS refinement of PO's upper estimate, passed at fixed source, not a new sign method. The indices of its Loewner order are source indices. No Loewner sign for arbitrary higher even plane monomials or for a matrix indexed by plane vertices is inferred.

## 6. The full set tilt, and a different monotone coupling

The global source tilt FCS5 is stochastically above \(\rho\): \(A_w\) is increasing in \(D\) for nonnegative \(w\), including its diagonal activity terms, and \(\rho\) is FKG. For a bounded increasing cylinder \(F\),
\[
 E_{\rho_w}F-E_\rho F=\operatorname{Cov}_\rho(A_w,F)/z_w\ge0.
 \tag{FCS27}
\]
In the infinite law the association is passed by increasing finite-free-domain approximants to \(A_w\), or by the bounded original spin source identity and free boxes. This is a statement about the whole \(A_w\) tilt. Conditioning one particular complete component \(C\) gives FCS12's penalty favoring agreement at its exterior boundary; it is not the same stochastic comparison.

For completeness there is a coupled interpretation of the response that retains its exact two source weights. In a finite box one can couple \(D^0\sim\rho_\Lambda\) and \(D^1\sim\rho_{\Lambda,w}\) with \(D^0\subseteq D^1\). A direct construction uses common heat-bath updates. The original set law has increasing one-bit conditional probabilities by its positive lattice condition. At any allowed source-tilted conditioning, multiplying the two bit weights by the increasing \(A_w\) raises that conditional probability. Thus, for ordered past configurations, the source chain's probability is at least the original chain's. Start the original chain empty and the source chain full; common uniforms preserve order. The source support is the upward set meeting the support of \(w\), because its diagonal terms are positive there, so that chain is irreducible on its support. The finite stationary limit gives the claimed coupling, including zero values of \(A_w\).

Conditional on these sets, couple their t FK configurations so that \(\eta^{t,1}\subseteq\eta^{t,0}\), with inactive edges embedded as closed. The smaller agreement domain has fewer ferromagnetic edges. The finite FK single-edge conditional probabilities \(p_e\) or \(p_e/[p_e+2(1-p_e)]\) are ordered under adding edges and connections; common uniforms and the finite stationary limit give the required conditional coupling. It has the two genuine free FK marginals.

At a fixed finite source, coupled free boxes have subsequential limits on the compact countable edge/membership product. Their two marginal laws are fixed: for every bounded t-edge/membership cylinder \(F\),
\[
 E_{\rho_{\Lambda,w}\phi_D^t}F
 =\frac{E_{\mu_\Lambda,\ {\rm t\ edge\ coins}}[Q_w^2F]}{z_{\Lambda,w}},
 \tag{FCS28}
\]
whose numerator is a finite spin/edge cylinder expectation. It converges to its original counterpart. FSC and the reverse ES kernel identify that counterpart as \(\rho_w\phi_D^t\). The other marginal converges without the source density. Closedness of the coordinatewise orders preserves \(D^0\subset D^1,\ \eta^{t,1}\subset\eta^{t,0}\) in the limit. Thus no measurable infinite-domain coupling is presumed without its finite construction.

Call any such joint coupling \(\Pi_w\). For a nonzero finite nonnegative plane source \(\ell\), its connection-marked probability measure is
\[
 d\widehat\Pi_{w,\ell}
   =\frac{\ell_i\ell_j}{z_\ell}
       \mathbf1_{\{i\leftrightarrow j\ {\rm in}\ \eta^{t,0}\}}
           \Pi_w(dD^0,dD^1,d\eta^{t,0},d\eta^{t,1}),
 \quad\text{summed over ordered }i,j\in P .
 \tag{FCS29}
\]
Its total mass is one because the first t marginal is the original one. The two sums of connection probabilities give the exact identity
\[
 \boxed{\quad
 \widehat\Pi_{w,\ell}
     (i\not\leftrightarrow j\ {\rm in}\ \eta^{t,1})
    =\frac{B_{T_\ell^2}}{2z_wz_\ell}.
 \quad}
 \tag{FCS30}
\]
Repeated plane marks never disconnect. The nonnegative summable extensions are taken at fixed scale. For summable \(w\), take a weak subsequential limit of the couplings for \(w^A\). FCS19 makes their second marginal converge in total variation to \(\rho_w\phi_D^t\), their first marginal is fixed, and the coordinatewise order is closed, giving a coupling with the required marginals. Its connection-probability difference then follows directly from those marginals and the order; no continuity of a growing connection event is invoked. For summable \(\ell\), nonnegative summation and its finite \(\ell^1\) norm justify FCS29–30 by Tonelli and truncation. This analytical coupling supplies no extra observation to the original plane experiment. Its geometry is not asserted to be that of a native current exploration; after the second marking the \(D^1\) marginal has the additional weight prescribed by FCS29 and is not silently reset to \(\rho_w\).

A fixed positive lower bound for the lost-connection probability in FCS30 would suffice. Its expectation does not depend on the choice of valid monotone coupling, but no such bound has been proved. FCS30 alone rewrites the missing amplitude. The more specific FCS11–24 expose the actual conditional exterior and its compensation, which a source-cluster or path argument must control.

## 7. Source costs and the geometry already paid by two-point input

State the extra scale assumptions explicitly. Let
\[
 G(x,y)\le C(1+|x-y|)^{-2\Delta},\qquad \tfrac12<\Delta<1
 \tag{FCS31}
\]
be the unit's conditional envelope \(E_\Delta\). Take fixed nonzero nonnegative \(f\in C_c^\infty(H_{\mathbb R})\), at positive distance from the plane, and \(h\in C_c^\infty(P_{\mathbb R})\), with
\(w_{a,x}=ca^{3-\Delta}f(ax)\), \(\ell_{a,i}=ca^{2-\Delta}h(ai)\).
H2 is the separately unproved full-real-mesh two-point limit at these fixed \(c,\Delta\), as stated in PK4; BS3 pays the plane covariance from H2. Then
\[
 z_{w_a}\longrightarrow z_-=\tfrac12[Q(f,f)-Q(f,\theta f)]>0,\qquad
 z_{\ell_a}\longrightarrow z_P=Q_P(h,h)>0 .
 \tag{FCS32}
\]
Strict positivity of the first integral follows because both points are in the open upper half and
\(|x-y|<|x-\theta y|\); its positive kernel is integrable under the stated range. The plane integral is finite and positive because \(2\Delta<2\).

The envelope and the already proved WC signed-source exponential bound give uniform moments of all fixed orders for \(Q_{w_a}\), and the plane version gives the same for \(T_{\ell_a}\). Equivalently use the absolute-coefficient covariance envelope and the finite ferromagnetic moment bounds. Conditional Jensen therefore supplies, for every fixed finite \(p\ge1\),
\[
 \sup_{a\ {\rm small}}\left\{
 E_\rho(A_{w_a}/z_{w_a})^p+
 E_{\mathbb B}(M_{w_a}/z_{w_a})^p+
 E_\rho(H_{T_{\ell_a}^2}/z_{\ell_a})^p\right\}<\infty .
 \tag{FCS33}
\]
For example \(M_w=E[Q_w^2\mid D,\eta^q,\eta^t]\), after independent q signs have been added; Jensen bounds its \(p\)-th moment by \(E|Q_w|^{2p}\). This is a bound for the stated hidden-sign geometric density. It is not a density estimate for a full integer-current record or for an arbitrary additional selector. Under these hypotheses the source bias has a uniform finite \(L^p\) cost; it need not have small variance or small entropy.

The actual marked q component also has a macroscopic-diameter consequence, without a one-arm theorem. From FCS6, \(0\le E q_xq_y\le G(x,y)/2\), the finite support of \(f\), and the lattice shell sum,
\[
 \widehat{\mathbb B}_{w_a}\{|a(x-y)|\le\epsilon\}
 \le C_{f,c,\Delta}(\epsilon+a)^{3-2\Delta}/z_{w_a}.
 \tag{FCS34}
\]
Indeed the unnormalized sum is at most
\(C a^{6-2\Delta}a^{-3}(1+\epsilon/a)^{3-2\Delta}\).
This includes the repeated-mark diagonal and remains valid when \(\epsilon<a\). Since the two marks lie in their complete q component, FCS34 implies
\[
 \pi_{w_a}\{a\,\operatorname{diam}C\le\epsilon\}
 \le C(\epsilon+a)^{3-2\Delta}/z_{w_a}.
 \tag{FCS35}
\]
Thus under H2, source-weighted small-diameter clusters have arbitrarily small mass as first \(a\to0\) and then \(\epsilon\to0\). Any nearest-neighbor path connecting the two marks has at least \(\epsilon/a\) edges off the event in FCS34. This is a statement about the actual source-weighted complete component, not an unweighted fixed-root cluster.

Similarly the original plane connection-mark law in FCS29 has
\[
 \widehat\Pi_{w_a,\ell_a}\{|a(i-j)|\le\epsilon\}
 \le C_{h,c,\Delta}(\epsilon+a)^{2-2\Delta}/z_{\ell_a}.
 \tag{FCS36}
\]
Its mark marginal is fixed by the first original t graph, so this estimate is independent of the choice of \(\Pi_w\). It follows by the two-dimensional shell sum of \(G(i,j)\). Neither estimate controls the probability that a q-source-induced allocation change destroys this plane connection. Macroscopic diameter by itself is not a barrier or a capacity lower bound in three dimensions. Forcing a prescribed long path by successive finite-energy lower bounds would retain a factor exponentially small in its length; those bounds do not assert that the actual path event is exponentially rare, and they do not give a macroscopic floor.

For \(W=T_{\ell_a}^2\), FCS20 can finally be written without a lost normalization:
\[
 \frac{B_W}{2z_{w_a}z_{\ell_a}}
 =1-E_\rho\left[
       \frac{A_{w_a}}{z_{w_a}}
       \frac{H_W}{z_{\ell_a}}\right]\in[0,1].
 \tag{FCS37}
\]
H2 pays the two positive means and FCS33 pays fixed density moments. The additionally unproved Gaussian branch G, together with BS4/PK's joint fixed bulk/trace passage, forces this expression to tend to zero: the antisymmetric bulk source \(Q_{w_a}\) has zero covariance with every plane trace and its joint Gaussian limit is independent of that trace, so \(\operatorname{Cov}(Q_{w_a}^2,T_{\ell_a}^2)\to0\). Moment passage uses the just stated uniform bounds. FCS35–36 are compatible with this conditional conclusion. A positive limit of FCS37 would require a new estimate such as FCS25 or a genuinely positive lost-connection bound.

Nothing here passes \(q_xr_x=0\) to a product of limiting distributions. Fixed Schwartz-moment convergence does not control restriction of a four-point function to the collision diagonal. The base [replica product theorem](../../critical-3d-ising-conformal-limit/work/replica-overlap-channel.md), (6)–(11), separately pays an ultraviolet \(L^2\) estimate and an exact microscopic four-point factorization for **independent replicas**. Physical q and r share \(\rho\); conditional independence given \(\rho\) does not provide that factorization after averaging. A diagonal-product route must supply its own uniform collision passage and its connection to the plane response.

## 8. Provenance, formation, and what remains

Direct proof inputs and actual reading boundaries are:

| Source | Actual identity and use |
| --- | --- |
| Own CC | work/conditional-cumulant.md, blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**; complete physical fold, set FKG, domain monotonicity and CC14/response interface read |
| Own FE / FSC | FE final blob **472d046e9bea742c81ca75decdf775766e6328f4** and FSC author blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**; both complete manuscripts previously read and separately fully reviewed by this author when a noncontributor; those reviews do not certify this new work |
| Own PO / WC / PK / BS | PO's signed-source pair sign; WC's fixed-source signed exponential and covariance envelopes; PK H2+G fixed-source rigidity and BS plane/bulk covariance interfaces, in the ranges explicitly used above. PK §2's H2/G and §9's joint-trace interface, and BS Theorems BS3/BS4 with their displayed proofs, were also read back for this candidate; no new complete review of these old manuscripts is claimed here |
| Base Ginibre cluster deletion | research/critical-3d-ising-conformal-limit/work/ginibre-cluster-deletion.md, actual read pin **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43**, blob **2574a8efa2b436e03170db8c77f6f404bdc45112**; complete body including (3)–(18) and original limiting scope read; its independent-replica boundary-compensation method is credited |
| 3.3.6 CCS / CFK | current-color-source.md, blob **bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8**, and current-fk-completion.md, blob **bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a**, actual read pin **9921f2377e06a65dd0df670765f5842311d1b6fe**; CCS source/allocation formulas and CFK §§1–5,9–11 read across the 017 and current task; no complete review of CFK §§6–8 claimed |
| Base diagonal / cluster records | replica-overlap-channel.md **4331b39bcadfe518bbada51e61d73064946ab0dc**, product passage (4)–(11) read; fk-gaussian-dust.md **a08867f3490cbea9a4d9c63a0f64b661a1d2ddf8** and continuum-overlap-information.md **3ad3b37795724d92bef32e9f603bcb6565dcf3b5**, both complete bodies read at a9c725e… for boundary comparisons, not adopted as original-fold floor theorems |
| P67 bounded check | At **bbe91a15e2cef7d7dc3643922538419f075dacd1**, 3.3.1 CB **2bdc8b2dad1dab4f9ec4a8edcd968011fae6c03b** and GBC **29123ea31b2d11b2735fa828ce52adc270bd9c78** read completely; LQE **66fce095d153322a2138df7c2fc145131e003760** §§1–2 theorem and §5 read, not its whole proof. Their source costs and vanishing small-cut certificates supply no positive premise here |

The new source-law argument was formed by audit_response after FSC's review was complete. Root requested the actual source/cluster interface and checked the crossing-edge factors and the non-pointwise compensation boundary; root is a contributor. Scale supplied only existing source paths and read ranges before this candidate. No other agent's future review is recorded as already performed.

FCS11–24 identify a concrete original conditional exterior, including its complete-event normalizer, and expose the exact repair term opposing geometric deletion. FCS33–36 retain actual source costs and show that fixed-root finiteness does not mean source-weighted microscopic diameter. The bounded P67 intake prevents treating another small-cut covariance certificate as a fresh positive mechanism. These are advances in the exact response interface, not payment of its positive asymptotic amplitude.

The original fixed pure-power all-real-mesh non-Gaussian field, all required Schwartz moments, full OS/clustering and Möbius/SCT covariance remain unproved. No statement here refutes that original conjunction. Only this new author manuscript and its handoff are written. No mathematical program, simulation, enumeration, CAS, formal checker or old test was run; no peer, original input, rule file or frozen earlier manuscript was modified.

