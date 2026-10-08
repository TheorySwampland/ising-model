# Boundary covariance minimum and unrestricted two-port even response

Date: 2026-10-08 UTC, batch 12. Author: even12. **Status: complete candidate proof, awaiting independent non-author review.** This note works first on an arbitrary finite zero-field two-body ferromagnetic Ising graph. It removes the three-degree elimination restriction from the two-port comparison in [boundary-quadratic.md](boundary-quadratic.md). It also gives a uniform bound for the covariance loss under an arbitrary mixed boundary.

The comparison established here is entrywise:
\[
 \boxed{\quad
 \operatorname{Cov}_{+}(\sigma_x,\sigma_y)
 \le \operatorname{Cov}_{\tau}(\sigma_x,\sigma_y)
 \le G_D^{\,0}(x,y).
 \quad} \tag{BC1}
\]
The lower comparison is proved below using the actual conditional law, the Percus agreement allocation, and a decreasing FK compatibility ratio. The upper comparison is the already cited Ding--Song--Sun theorem. In particular, this is not an application of GHS along a mixed-sign field ray.

No claim of global novelty is made. The allocation and its FKG mechanism are classical; their precise attribution is recorded in §9. The new work within this unit is the explicit mixed/all-positive comparison and its consequence for the previously unresolved two-port interface. No nonvanishing critical fourth amplitude or complete scaling limit is proved.

## 1. Finite model, pins and the exact target

Let \(V=D\sqcup B\) be finite. All edge couplings \(J_{ij}\) are finite and nonnegative; zero couplings, disconnected graphs and edges with both endpoints in \(B\) are allowed. Given a sign configuration \(\tau\in\{-1,1\}^B\), pin the boundary spins to \(\tau\), leave the spins in \(D\) free, and use no other external field. Write \(\mu^\tau\) for the resulting probability law on \(D\), and \(+\) for the all-positive configuration on the same \(B\). Internal edges and every boundary coupling remain the same in the two laws.

Let \(x,y\in D\), including \(x=y\). The main finite claim is
\[
 \operatorname{Cov}_{\mu^\tau}(\sigma_x,\sigma_y)
 \ge \operatorname{Cov}_{\mu^+}(\sigma_x,\sigma_y).
 \tag{BC2}
\]
If a queried point is pinned, the covariance is zero in both laws, so the extension to \(x,y\in V\) is immediate.

The comparison does not require reflection symmetry, planarity, bounded degree, a limit of coupling constants or a special elimination order.

## 2. Agreement allocation under two replicas with the same fixed boundary

For a fixed \(\tau\), take two independent samples \(\sigma,\sigma'\) from \(\mu^\tau\), and set
\[
 s_i=\tfrac12(\sigma_i+\sigma_i'),\qquad
 q_i=\tfrac12(\sigma_i-\sigma_i'),\qquad
 A=\{i\in D:s_i\ne0\}.
 \tag{BC3}
\]
Boundary spins belong to the agreement sector: \(s_b=\tau_b\), \(q_b=0\). On \(A\), \(s_i\in\{-1,1\}\) and \(q_i=0\); on \(D\setminus A\), the roles are exchanged.

The identity
\[
 J_{ij}(\sigma_i\sigma_j+\sigma_i'\sigma_j')
 =2J_{ij}(s_i s_j+q_iq_j)
 \tag{BC4}
\]
shows that, conditional on \(A\), the two nonzero sign systems are independent. The agreement system is the Ising graph induced on \(A\cup B\), with couplings \(2J\) and the pins \(\tau\). The disagreement system is the free zero-field Ising graph induced on \(D\setminus A\), also at couplings \(2J\).

Define the physical, unnormalized partition functions
\[
 Z_A^\tau=
 \sum_{s_A}
 \exp\!\left(2\!\!\sum_{\{i,j\}\subset A\cup B}J_{ij}s_i s_j\right),
 \qquad s_B=\tau,
\]
\[
 Z_C^0=
 \sum_{q_C}
 \exp\!\left(2\!\!\sum_{\{i,j\}\subset C}J_{ij}q_iq_j\right),
 \qquad C\subset D.
 \tag{BC5}
\]
Every original edge wholly inside \(B\) is retained in the first formula. Its energy is constant in \(A\), but can depend on \(\tau\). There are no omitted cross-color edge factors in BC5: the physical exponential form of BC4 makes those edges contribute one.

The map from the two replicas to \(A,s_A,q_{D\setminus A}\) is a bijection. Hence the allocation law is exactly
\[
 \pi^\tau(A)=
 \frac{Z_A^\tau Z_{D\setminus A}^0}
 {\sum_{C\subset D}Z_C^\tau Z_{D\setminus C}^0}.
 \tag{BC6}
\]
For the original covariance, independence of the two replicas gives
\[
 \begin{aligned}
 \operatorname{Cov}_{\mu^\tau}(\sigma_x,\sigma_y)
 &=\tfrac12 E[(\sigma_x-\sigma_x')(\sigma_y-\sigma_y')]\\
 &=E_{\pi^\tau}F_{xy}(A),\\
 F_{xy}(A)
 &=2\,\mathbf1_{\{x,y\notin A\}}\,
   G_{D\setminus A,\,2J}^{\,0}(x,y).
 \end{aligned} \tag{BC7}
\]
For \(x=y\), the correlation in BC7 equals one when the indicator is nonzero. For all \(x,y\), \(F_{xy}\) is nonnegative and decreasing in \(A\): GKS increases a free zero-field two-point function when its induced domain is enlarged.

This duplication is legitimate because the boundary is fixed during BC3--BC7. We do not duplicate an interior under its unfixed actual boundary marginal and then discard the reciprocal partition-function correction from [shared-boundary.md](shared-boundary.md).

## 3. The all-positive allocation law is FKG

Here is a direct proof of the classical partition-set inequality in the present conventions. Let \(L(A)\) be a ferromagnetic Ising partition function on the induced set \(A\), with fixed nonnegative fields \(h_i\). For \(i\notin A\), summing the new spin gives
\[
 \frac{L(A\cup\{i\})}{L(A)}
 =E_A\left[2\cosh\!\left(h_i+\sum_{j\in A}K_{ij}\sigma_j\right)\right].
 \tag{BC8}
\]
Expand the right side as
\[
 2\cosh h_i\prod_{j\in A}\cosh K_{ij}
 \left[
 \sum_{\substack{S\subset A\\ |S|\ {\rm even}}}
       \prod_{j\in S}\tanh K_{ij}\ E_A\sigma_S
 +\tanh h_i
 \sum_{\substack{S\subset A\\ |S|\ {\rm odd}}}
       \prod_{j\in S}\tanh K_{ij}\ E_A\sigma_S
 \right].
 \tag{BC9}
\]
All coefficients and spin moments in this expansion are nonnegative. Increasing \(A\) increases the old moments by GKS after adding isolated new spins and then their nonnegative couplings. It also adds nonnegative new terms and factors \(\cosh K_{ij}\ge1\). Thus the insertion ratio in BC8 is increasing in \(A\).

Increasing insertion ratios on the subset lattice imply
\[
 L(A)L(C)\le L(A\cup C)L(A\cap C).
 \tag{BC10}
\]
For example, multiply the successive insertion-ratio comparisons along any order of the elements of \(A\setminus C\), starting respectively from \(A\cap C\) and from \(C\). This proves BC10 without assuming a two-body Hamiltonian for a marginal law.

Apply this with \(K=2J\) and
\[
 h_i=2\sum_{b\in B}J_{ib}\ge0.
 \tag{BC11}
\]
The constant factor from the all-positive \(B\)--\(B\) edges cancels from BC10. Therefore \(A\mapsto Z_A^+\) is log-supermodular. The free zero-field function \(C\mapsto Z_C^0\) has the same property. Since complementation exchanges unions and intersections, \(A\mapsto Z_{D\setminus A}^0\) is log-supermodular as well.

Their product, and hence the normalized law \(\pi^+\), satisfies the FKG lattice condition. In particular, any two decreasing functions of \(A\) have nonnegative covariance under \(\pi^+\).

## 4. The mixed/all-positive partition ratio decreases with agreement

Put
\[
 R_\tau(A)=\frac{Z_A^\tau}{Z_A^+}>0.
 \tag{BC12}
\]
We prove that \(R_\tau\) is decreasing in \(A\). The distinction between actual open paths and boundary wiring is essential.

On the graph induced by \(A\cup B\), expand each doubled-coupling edge as
\[
 e^{2J_e s_i s_j}
 =e^{-2J_e}\left[1+v_e\mathbf1_{\{s_i=s_j\}}\right],
 \qquad v_e=e^{4J_e}-1.
 \tag{BC13}
\]
An edge configuration \(\omega\) is **compatible with \(\tau\)** when every connected component of its actual open-edge graph meets only boundary vertices of the same prescribed sign. An open component not meeting \(B\) has two allowable spin signs; a component meeting \(B\) has one if compatible and none otherwise.

Let \(k_0(\omega)\) denote the number of actual open components not meeting \(B\). The factors \(e^{-2J_e}\) cancel in the ratio BC12, giving
\[
 R_\tau(A)=\phi_A^+(\mathcal C_\tau),
 \qquad
 \phi_A^+(\omega)\propto
       2^{k_0(\omega)}\prod_{e:\omega_e=1}v_e.
 \tag{BC14}
\]
The law \(\phi_A^+\) is the \(q=2\) random-cluster law in which every vertex of \(B\) is wired together **for the purpose of the cluster weight**. Indeed, after that identification the total number of clusters is \(k_0+1\) when \(B\ne\varnothing\), and the extra factor two is constant. For \(B=\varnothing\), the ratio is identically one and the comparison is trivial.

The event \(\mathcal C_\tau\) in BC14 is nevertheless evaluated using **real open edges before that identification**. If both boundary signs occur, using the wired connectivity relation inside the event would incorrectly make the event impossible. Edges already lying inside \(B\) are real edges and are included in the compatibility test.

To compare \(A\subset A'\), keep the entire finite vertex set \(V\) and the same wired \(B\). Give coupling zero to edges not retained in the relevant induced graph; inactive vertices then contribute only independent constant cluster factors. Increase the retained-edge parameters from
\[
 p_e=0\quad\hbox{to}\quad p_e=1-e^{-4J_e}.
 \tag{BC15}
\]
The resulting random-cluster laws admit an increasing coupling. One direct finite proof uses the single-edge heat-bath conditional probability: it is \(p_e\) if the two endpoints are already connected using the other edges and the boundary wiring, and \(p_e/(2-p_e)\) otherwise. These quantities increase both with \(p_e\) and with the other open edges. Common update sites and common uniform random variables therefore preserve edgewise order; a stationary subsequence of the finite coupled chain supplies the desired coupling. Zero parameters are treated as permanently closed edges.

Under this coupling, \(\mathcal C_\tau\) is decreasing, since adding real edges can create an incompatible connection and cannot remove one. Consequently
\[
 \boxed{\quad R_\tau(A')\le R_\tau(A)\qquad(A\subset A').\quad}
 \tag{BC16}
\]
This proof retains the sign-dependent constant energy of \(B\)--\(B\) edges. All partition functions are strictly positive for finite couplings; the empty edge configuration also shows that the compatibility probability is positive. No division by a zero probability occurs.

For exactly two boundary vertices \(u,v\) with opposite prescribed signs, BC14 reduces to the familiar elementary form
\[
 R_{+-}(A)=
 \frac{1-G_{A\cup\{u,v\},\,2J}^{\,0}(u,v)}
      {1+G_{A\cup\{u,v\},\,2J}^{\,0}(u,v)}.
 \tag{BC17}
\]
This already gives BC16 in the two-port case directly by GKS. The real-edge FK argument is what permits arbitrarily many pins.

## 5. Covariance comparison and arbitrary real fields

BC6 and BC12 give an exact change of density:
\[
 E_{\pi^\tau}F_{xy}
 =\frac{E_{\pi^+}[R_\tau F_{xy}]}{E_{\pi^+}R_\tau}.
 \tag{BC18}
\]
Both \(R_\tau\) and \(F_{xy}\) decrease in \(A\), while \(\pi^+\) is FKG. Thus
\[
 E_{\pi^+}[R_\tau F_{xy}]
 \ge E_{\pi^+}R_\tau\ E_{\pi^+}F_{xy}.
 \tag{BC19}
\]
Combining BC7--BC19 proves BC2. It also identifies the nonnegative difference exactly:
\[
 \operatorname{Cov}_{\mu^\tau}(\sigma_x,\sigma_y)
 -\operatorname{Cov}_{\mu^+}(\sigma_x,\sigma_y)
 =\frac{\operatorname{Cov}_{\pi^+}(R_\tau,F_{xy})}
        {E_{\pi^+}R_\tau}.
 \tag{BC20}
\]
This is an ordinary conditional-model identity; it has no area-exponential change-of-boundary-law factor.

For a finite Ising graph with an arbitrary finite real field \(h_i\), attach a distinct boundary leaf \(b_i\) to each site \(i\) with coupling \(|h_i|\), and pin that leaf to \(\operatorname{sign}h_i\). At \(h_i=0\) either sign can be used. The original field-\(h\) law is exactly the induced conditional law. Making all new pins positive replaces \(h\) by \(|h|\). Hence
\[
 \boxed{\quad
 \operatorname{Cov}_{|h|}(\sigma_x,\sigma_y)
 \le \operatorname{Cov}_{h}(\sigma_x,\sigma_y)
 \le \operatorname{Cov}_{0}(\sigma_x,\sigma_y).
 \quad} \tag{BC21}
\]
The right side is DSS, Corollary 1.3. Limits to prescribed infinite fields are allowed by finite-state continuity. Every statement here is entrywise; a Loewner comparison for arbitrary signed linear combinations is not asserted.

Multiplying BC2 or BC21 by nonnegative coefficients and summing gives the same comparison for the covariance of any two nonnegative linear spin sums, including overlapping sums. No higher nonlinear observable is silently treated as a single Ising spin.

## 6. The two-port quadratic theorem no longer needs elimination

Return to a finite original zero-field ferromagnetic graph \(D\sqcup B\sqcup O\) with no \(D\)--\(O\) edge. All expectations in this section use its **actual** boundary marginal
\[
 \nu(\tau)\propto \psi_B(\tau)Z_D(\tau)Z_O(\tau).
 \tag{BC22}
\]
First suppose the internal conditional kernel depends only on two boundary spins \(U,V\). Let \(M_1,M_2\) be any nonnegative linear spin sums in \(D\), and put
\[
 m_i=E[M_i\mid U,V],\quad
 r_i=E m_i^2,\quad R=E m_1m_2,\quad
 H=E[M_1M_2\mid U,V],\quad Q=\operatorname{Var}H.
 \tag{BC23}
\]
Spin-flip symmetry and FKG give
\[
 m_i=a_iU+b_iV,\qquad a_i,b_i\ge0,
\]
\[
 H=h_0+eUV,\qquad m_1m_2=y_0+\ell UV,\qquad
 \ell=a_1b_2+a_2b_1\ge0.
 \tag{BC24}
\]
In the actual original zero-field model, GKS gives
\[
 \operatorname{Cov}(M_1M_2,UV)=e(1-(EUV)^2)\ge0.
 \tag{BC25}
\]
Finite couplings imply \(|EUV|<1\), so \(e\ge0\).

The new finite comparison BC2, summed against the two nonnegative source weights, gives
\[
 0\ge
 \operatorname{Cov}(M_1,M_2\mid U=+,V=+)
 -\operatorname{Cov}(M_1,M_2\mid U=+,V=-)
 =2(e-\ell).
 \tag{BC26}
\]
Thus \(0\le e\le\ell\), for **every internal graph**. Therefore
\[
 \boxed{\quad
 Q\le \operatorname{Var}(m_1m_2)\le r_1r_2+R^2.
 \quad} \tag{BC27}
\]
The first inequality is the exact one-dimensional even-mode comparison
\[
 Q=e^2(1-(EUV)^2),\qquad
 \operatorname{Var}(m_1m_2)=\ell^2(1-(EUV)^2).
 \tag{BC28}
\]
The second is the original zero-field Lebowitz inequality applied to the nonnegative linear combinations in BC24. The external graph can be arbitrarily complicated; it only changes the actual \(UV\) marginal used on both sides.

The extension in [boundary-quadratic.md](boundary-quadratic.md), Theorem 2, now also loses its elimination restriction: if **every internal connected component touches at most two boundary vertices**, BC27 holds for their combined nonnegative sources, regardless of the internal loops or degrees. To check this explicitly, conditional independence of distinct components and BC24 yield
\[
 m_i=\sum_{b\in B}a_{i,b}\tau_b,\quad a_{i,b}\ge0,\qquad
 H=h_0+\sum_{\{b,c\}}e_{bc}\tau_b\tau_c,
\]
\[
 m_1m_2=y_0+\sum_{\{b,c\}}\ell_{bc}\tau_b\tau_c,\qquad
 0\le e_{bc}\le\ell_{bc}.
 \tag{BC29}
\]
Components with zero or one boundary contact contribute only constant same-component pair terms; distinct-component products have the same coefficients in \(H\) and \(m_1m_2\). For two-contact components, BC26 controls every weighted pair, including repeated source sites. The actual original boundary covariance matrix
\[
 K_{\{b,c\},\{d,e\}}
 =\operatorname{Cov}(\tau_b\tau_c,\tau_d\tau_e)
\]
is entrywise nonnegative by GKS, including overlapping labels. Hence
\[
 Q=e^{\mathsf T}Ke\le
 \ell^{\mathsf T}K\ell=\operatorname{Var}(m_1m_2),
 \tag{BC30}
\]
and original Lebowitz gives the remaining bound.

The exact two-port tree determinant identity from the older note remains a stronger result for its ordered tree geometry. It is not asserted for the new unrestricted internal graphs.

## 7. A general-boundary loss budget from the maximal positive response

No two-port assumption is needed in this section. Keep BC22 and nonnegative \(M_1,M_2\). Let \(c_0\) be their covariance in the isolated free zero-field graph \(D\). Under the all-positive pinning of the actual cut boundary, write
\[
 m_i^+=E_+M_i,\qquad p=m_1^+m_2^+,\qquad
 c_+=\operatorname{Cov}_+(M_1,M_2),\qquad D_+=c_0-c_+.
 \tag{BC31}
\]
Nonnegative-field GKS and the DSS upper comparison give
\[
 0\le D_+\le p.
 \tag{BC32}
\]
Indeed \(E_+[M_1M_2]\ge c_0\), so
\(D_+=p-(E_+[M_1M_2]-c_0)\le p\).

For every actual boundary configuration \(\tau\), BC2, DSS and FKG imply
\[
 c_+\le c(\tau)\le c_0,\qquad
 |m_i(\tau)|\le m_i^+.
 \tag{BC33}
\]
Consequently the pointwise covariance loss satisfies
\[
 \boxed{\quad 0\le d(\tau):=c_0-c(\tau)\le D_+\le p.\quad} \tag{BC34}
\]
This improves the old universal range \(0\le d\le c_0\). It does not assert the false pointwise inequality \(d(\tau)\le |m_1(\tau)m_2(\tau)|\).

Using \(H(\tau)=c(\tau)+m_1(\tau)m_2(\tau)\), we also have
\[
 c_0-D_+-p\le H(\tau)\le c_0+p.
 \tag{BC35}
\]
The actual mean \(C=E H=E[M_1M_2]\) obeys \(C\ge c_0\) by adding the original exterior and its nonnegative zero-field couplings. Set \(\Delta=C-c_0\ge0\). For any variable \(H\in[a,b]\),
\(\operatorname{Var}H\le(b-EH)(EH-a)\), obtained by averaging
\((H-a)(b-H)\ge0\). Applying this to BC35 yields
\[
 \boxed{\quad
 Q\le(p-\Delta)(p+D_++\Delta)
 \le p(p+D_+)\le2(m_1^+m_2^+)^2.
 \quad} \tag{BC36}
\]
All factors in the first expression are nonnegative by BC35. The second inequality follows by subtracting \(D_+\Delta+\Delta^2\) from \(p(p+D_+)\).

Finally let \(Y=m_1m_2\), \(\delta=Ed\). The exact old loss identity is
\[
 H-C=(Y-EY)-(d-\delta).
 \tag{BC37}
\]
BC34 replaces its previous variance budget by
\[
 \boxed{\quad
 \sqrt Q\le\sqrt{\operatorname{Var}(m_1m_2)}
             +\sqrt{\delta(D_+-\delta)},
 \qquad 0\le\delta\le\min(D_+,E m_1m_2).
 \quad} \tag{BC38}
\]
The last upper bound on \(\delta\) is the exact identity
\(\delta=E m_1m_2-\Delta\). None of BC34--BC38 changes the actual boundary law.

## 8. Actual cubic application and the remaining scale problem

For any finite region of the original critical cubic model, all the preceding finite statements apply with its nearest-neighbor coupling \(J_e=\beta_c\). Keep such a region and its finite cut boundary fixed while taking the surrounding free-volume limit. Its conditional kernel is a fixed finite function of the boundary spins, so all formulas involving the actual boundary marginal pass by convergence of local correlations. Thus BC27 for a genuine two-port region, and BC34--BC38 for every finite region, hold in the specified critical free state.

The gain over the old two-port theorem is real: arbitrary high-degree and multiply connected interiors are allowed, not only graphs that eliminate to four terminals through degrees at most three. However, an ordinary large cubic region has many boundary contacts. Its conditional magnetization is generally a nonlinear odd function of that boundary, and BC29 is unavailable. BC2 therefore does **not** prove the unrestricted multi-port inequality \(Q\le r_1r_2+R^2\).

BC36 gives a quadratic bound using the maximal positive-boundary magnetizations \(m_i^+\), not using only the actual explained variances \(r_i\). The inequality \(r_i\le(m_i^+)^2\) has the direction that prevents replacing the former by the latter. An estimate of \(m_i^+\) relative to the original block normalization, or a more detailed actual-boundary comparison, is still required for a useful macroscopic transfer.

The new all-real plane bound \(\lambda_N^{\rm plane}\ge c\sqrt N\) and the selected-scale near-pair exclusion in batch 11 do not by themselves provide that maximal boundary response or a strict reflected deficit. They concern different quantities. Neither ordinary reflection positivity nor a second application of it to the negative four-point difference is supplied here; the latter difference is known not to be positive semidefinite.

In particular, this note leaves open a fixed positive normalized connected four-point amplitude for the complete original Gaussian source. It also leaves the even spectral fifth-to-sixth power improvement, a nonzero separated even-to-spin response, fixed pure-power field normalization, full-sequence convergence and full conformal covariance open.

## 9. Sources, verification and unsuccessful alternatives

### Primary sources

- J. L. Lebowitz, *GHS and other inequalities*, Communications in Mathematical Physics **35**, 87--92 (1974), DOI [10.1007/BF01646608](https://doi.org/10.1007/BF01646608). The [author archive PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf) was reached through the author's publication list and its complete six-page extracted text was read on 2026-10-08. Equations (2.6)--(2.10) contain the Percus allocation; (2.13)--(2.15) contain its FKG and partition-set supermodularity. Those mechanisms are classical inputs, reconstructed in BC3--BC11. No planar consequence is imported.
- J. Ding, J. Song and R. Sun, *A New Correlation Inequality for Ising Models with External Fields*, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3). Theorem 1.1, Corollary 1.3, Remarks 1.2 and 1.4, and Appendix A were read in this exploration. Only the entrywise zero-field upper bound of Corollary 1.3 is used here. Its warnings about mixed-field monotonicity are retained.

The finite FK expansion, cluster weights, compatibility event and increasing coupling used for BC12--BC20 are given explicitly above. A search of the selected primary texts did not identify a precise prior theorem label for BC2/BC21; that limited search is not a novelty certification.

### Repository reading and dependency boundary

The old own two-port and actual-boundary formulas are explicitly rederived where used. The even-fusion, even-response, even-residual and reflection-deficit routes were inspected to avoid repeating a conditional criterion. At the fixed remote commit
\(c371505fb782c56d8dc9994101c4b30b297c3179\), the 3.3.1 files
ordinary-fold-all-pair-transport.md and its review were read completely, as was discrete-bochner-even-gap.md. Their original-source transport and complete binary-gap scope were checked as alternative directions. They are not premises of BC2--BC38. In particular, this note does not identify the fixed-boundary independent-replica allocation with an ordinary spatial fold, and does not certify the entire historical connector or raw-degree chains.

### Verification and failed routes

The [exact finite checker](../check/boundary_covariance_minimum.py) uses rational physical weights, explicitly includes adjacent pinned boundary vertices, and tests the distinction between wired cluster weights and real-edge compatibility. It also includes a complete seven-vertex graph whose internal reduction cannot start with degree at most three. The [result](../check/boundary_covariance_minimum_result.json) reports 15,898 exact assertions: 1,216 allocation lattice conditions, 128 real-edge FK ratio identities, 512 ratio monotonicity comparisons, 128 direct replica/allocation identities, 9,728 decreasing-observable comparisons, 244 covariance identities, 244 boundary-minimum comparisons, 244 FKG ratio-covariance comparisons, three two-port quadratic and three two-port conditional-covariance comparisons, and 3,448 arbitrary-field comparisons. The universal assertions are proved in §§2--7; finite enumerations do not test the missing critical amplitude.

Before the allocation argument was found, a bounded floating exploration optimized the two-pin covariance difference on 48 graphs with six through nine vertices and sampled 2400 arbitrary-field models with three through eight vertices. Only numerical equality or the expected inequality was observed. These searches were stopped and are retained in scratch solely as exploration records; they are not evidence for the universal theorem.

The attempted effective-four-terminal route would have required a sign theorem for interactions generated by degree-four elimination. No such sign theorem was established or used. The successful proof instead keeps the original two-body models throughout the allocation. The general multi-port quadratic comparison and the macroscopic strict gain remain unproved, so this finite improvement is not presented as a resolution of the original research problem.
