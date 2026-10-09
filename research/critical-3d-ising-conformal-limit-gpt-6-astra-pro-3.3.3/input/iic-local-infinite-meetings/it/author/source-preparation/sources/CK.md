# Critical current kernels and the IIC exterior disintegration

Unit **Ising 3.3.3**. Candidate CK-v1. Sole author: root / Lacia. Original non-Gaussian conformal-limit problem: **OPEN**.

## 1. Result and inherited inputs

UC constructs the unique zero-field free spin law \(\mu_H\) on every vertex/edge subgraph \(H\) of the actual nearest-neighbor critical Ising model on \(\mathbb Z^3\). Retained edges have coupling \(\beta_c\), with bare strength one; holes have no wired or ghost boundary. Its main quantitative input is
\[
 \|\mu_H|_B-\mu^f_{H\cap\Lambda_L}|_B\|_{\rm TV}
 \le\epsilon_L(B):=\sum_{v\in B}m_L(v)\longrightarrow0
 \quad(B\text{ fixed},\ B\subset\Lambda_L),
 \tag{CK1}
\]
uniformly over every \(H\). Spins on deleted coordinates are zero. Total variation is the supremum over events. Critical plus-magnetization continuity, not a continuum limit theorem, pays \(\epsilon_L(B)\to0\).

FE15–16 already express a finite-edge current marginal and its first moment in finite spin expectations. We apply those exact old formulas together with CK1 to construct free current kernels on arbitrary infinite deletions, with uniform local TV in the vacuum sector. We then prove a specific **actual-current** conditional law: under the original double-current IIC, conditionally on its entire infinite root component, the two exterior integer currents are independent free vacuum currents on the induced complement. No spin replica is conditioned in this statement.

Throughout, “free current law” means the limit of finite free boxes, specified below. No uniqueness among all possible infinite current Gibbs measures or arbitrary conditions at infinity is asserted. No general current FKG inequality is used.

## 2. A current law on every admissible retained graph

Let \(E_0\) be all nearest-neighbor lattice edges and put \(J_e(H)=\beta_c\mathbf1_{\{e\in E(H)\}}\). All currents are represented on the common countable product \(\mathbb N^{E_0}\), with zero on omitted edges. Fix a finite even parity source set \(A\). Physical repeated mark slots, when present, are reduced only for this parity set. Write
\[
 d_H(A)=\mu_H(\sigma_A),\qquad
 \mathscr H_A=\{H:d_H(A)>0\}.
 \tag{CK2}
\]
The zero-extension convention excludes graphs that delete a point of \(A\). The empty sector has \(d_H(\varnothing)=1\) for every \(H\); nonempty sectors need the actual positive denominator. UC makes \(d_H(A)\) continuous on the mask space, so \(\mathscr H_A\) is open.

For a finite \(F\subset E_0\), \(k\in\mathbb N^F\), let \(\partial k\) be the parity boundary and
\[
 a_H^F(k)=\prod_{e\in F}\frac{J_e(H)^{k_e}}{k_e!},
 \qquad
 T_{H,F}(\sigma)=\exp\!\left[-\sum_{e\in F}J_e(H)\sigma_{e^-}\sigma_{e^+}\right].
 \tag{CK3}
\]
Use \(0^0=1\); any positive count on an omitted edge has weight zero. Define, for \(H\in\mathscr H_A\),
\[
 p_{H,F}^A(k)=
 \frac{a_H^F(k)}{d_H(A)}
 \mu_H\!\left(\sigma_{A\triangle\partial k}T_{H,F}\right).
 \tag{CK4}
\]
This is FE15's old formula. Indeed fixing the counts on \(F\) leaves parity source \(A\triangle\partial k\) in the remaining current sum; removing the \(F\)-interactions in the normalized finite spin sum gives CK4. The number of isolated auxiliary vertices cancels from the normalized spin partition function. This argument uses a finite interaction change, never an infinite partition-function quotient.

For each sufficiently large \(L\), CK4 with the finite spin law is the actual finite free current marginal on \(H\cap\Lambda_L\): its denominator tends to \(d_H(A)>0\), so it is eventually positive. The numerator is a bounded fixed-spin cylinder. Thus its pointwise limit is CK4 and is nonnegative. For each configuration of the retained spins, absolute convergence gives
\[
 \sum_{k\in\mathbb N^F}
 a_H^F(k)\,\sigma_{\partial k}T_{H,F}=1.
 \tag{CK5}
\]
For omitted edges only \(k_e=0\) contributes; for retained edges the exponential series cancels \(T_{H,F}\). Multiplying by \(\sigma_A\), taking \(\mu_H\) and dividing by \(d_H(A)\) proves \(\sum_kp_{H,F}^A(k)=1\). Summing only the counts on added edges proves consistency when \(F\) changes. Hence CK4 defines a probability law \(Q_H^A\) on the entire countable current product.

In this calculation \(\sigma_A\sigma_{\partial k}=\sigma_{A\triangle\partial k}\) on every nonzero-weight term because all corresponding coordinates are retained. No algebra with a deleted spin squared being one is needed. Positivity comes from the finite current measures, not from applying GKS to the signed reweighting in CK4.

For any retained \(v\), its finite incident star eventually lies inside every outer box. Finite-star TV convergence below therefore gives \(\partial n=A\) at every vertex \(Q_H^A\)-almost surely. Countably many such probability-one statements can be intersected. An odd total finite source has no finite free current normalization and is not constructed by this procedure; in particular \(Q_H^{\{0\}}\) is not an alternative construction of an IIC.

## 3. Uniform local TV and the source denominator

Fix \(F\), let \(B_F\) be its endpoints, \(m=|F|\), and \(K_F=e^{2\beta_cm}\). For \(B_F\subset\Lambda_L\), CK1 and the expectation-TV inequality give
\[
 \sum_k a_H^F(k)
 \left|\mu_H(\sigma_{\partial k}T_{H,F})
 -\mu^f_{H\cap\Lambda_L}(\sigma_{\partial k}T_{H,F})\right|
 \le2K_F\epsilon_L(B_F).
\]
Here \(\|T_{H,F}\|_\infty\le e^{\beta_cm}\) and \(\sum_ka_H^F(k)\le e^{\beta_cm}\), uniformly over masks. Taking half the displayed \(\ell^1\) difference gives the vacuum estimate
\[
 \boxed{\quad
 \|Q_H^\varnothing|_F-Q_{H\cap\Lambda_L}^\varnothing|_F\|_{\rm TV}
 \le K_F\epsilon_L(B_F).
 \quad}
 \tag{CK6}
\]
This is uniform over all finite and infinite subgraphs; it is only a fixed-\(F\) estimate. \(F=\varnothing\) is interpreted as the trivial one-point marginal.

For a nonempty admissible \(A\), take \(A\cup B_F\subset\Lambda_L\) and require \(d_{H\cap\Lambda_L}(A)>0\). With \(d=d_H(A)\), subtraction of the normalized versions of CK4 yields
\[
 \|Q_H^A|_F-Q_{H\cap\Lambda_L}^A|_F\|_{\rm TV}
 \le
 \frac{K_F\epsilon_L(A\cup B_F)+\epsilon_L(A)}{d_H(A)}.
 \tag{CK7}
\]
To check the denominator term explicitly, write the difference as
\(a(k)[N_H(k)-N_L(k)]/d+a(k)N_L(k)(1/d-1/d_L)\).
The first sum costs \(2K_F\epsilon_L(A\cup B_F)/d\). Each \(a(k)N_L(k)\) is nonnegative and their sum is \(d_L\), so half the second sum is \(|d-d_L|/(2d)\le\epsilon_L(A)/d\). No inverse power of a vanishing \(d_L\) is silently dropped. On \(d_H(A)\ge\alpha>0\), CK1 ensures \(d_L\ge\alpha/2\) once \(2\epsilon_L(A)\le\alpha/2\), uniformly over these graphs.

These estimates prove finite-edge TV convergence of the actual free-box laws to CK4. The old count derivative identity also holds in this kernel:
\[
 E_{Q_H^A}n_e
 =J_e(H)\frac{d_H(A\triangle\partial e)}{d_H(A)}
 \le\frac{\beta_c}{d_H(A)}.
 \tag{CK8}
\]
For a retained edge it follows either by summing CK4's absolutely convergent one-edge series or from FE16 and the same factorial majorant. For an omitted edge the mean is zero. Thus the vacuum count means are uniformly at most \(\beta_c\). On a positive-denominator set they are uniformly bounded by \(\beta_c/\alpha\). This supplies tightness on every finite set of edges and, by choosing successively larger count cutoffs with summable error probabilities, on the countable product. The constructed limit is the unique free-box limit, with no mass lost to infinite counts at a fixed edge.

## 4. Continuous and measurable current kernels

For fixed \(L,F\), the free finite graph law on \(F\) depends on only finitely many mask bits, so it is locally constant as a probability vector in \(\ell^1(\mathbb N^F)\). The uniform approximation CK6 proves that
\[
 H\longmapsto Q_H^\varnothing|_F
 \quad\text{is continuous in total variation on the whole mask space}.
 \tag{CK9}
\]
For example, if \(H,H'\) agree inside \(\Lambda_L\), their finite free references coincide and
\[
 \|Q_H^\varnothing|_F-Q_{H'}^\varnothing|_F\|_{\rm TV}
 \le2K_F\epsilon_L(B_F).
\]
The same reasoning with CK7 proves TV continuity of \(H\mapsto Q_H^A|_F\) on \(\mathscr H_A\): at any point of this open set a neighborhood has a common strictly positive lower bound on \(d_H(A)\). There is no claimed continuous normalized extension through \(d_H(A)=0\).

The consistent finite-current cylinder probabilities are therefore Borel functions of \(H\). A monotone-class argument makes \(H\mapsto Q_H^\varnothing\) a probability kernel on the entire Borel current product, and \(H\mapsto Q_H^A\) one on \(\mathscr H_A\). In particular, for every bounded finite-edge function \(b\), \(H\mapsto Q_H^\varnothing(b)\) is bounded continuous. The analogous product of any fixed number of independent vacuum kernels has this property by the tensor-product TV bound. These are kernels of fresh currents until an actual conditional-law identification is separately proved.

Let random masks \(H_s\Rightarrow H_\infty\) locally. Sampling, conditionally on each mask, two independent currents from \(Q_{H_s}^\varnothing\) passes every bounded joint mask/finite-edge cylinder to the corresponding kernel on \(H_\infty\). The count bounds CK8 justify tightness if this is stated as joint weak convergence on the full countable product. Such a sampling statement by itself says nothing about an already sampled current experiment; the next sections supply that missing step for the original IIC experiment only.

## 5. Actual exterior law at a finite original root component

At each real \(s>0\), retain precisely AR/GM's Gaussian physical-source experiment:
\[
 \pi_s(a,b)=\frac{w_s(a)w_s(b)G(a-b)}{V_s},
 \qquad
 (n_1,n_2)\mid(a,b)\sim P^{ab,\varnothing},
 \qquad w_s(x)=e^{-|x|^2/(2s^2)}.
 \tag{CK10}
\]
There are exactly two independent original currents. Let \(C_a\) be their complete positive-union component of the retained physical root \(a\). By FE, for every fixed pair it is finite and contains both physical marks; for \(a=b\) the root is still present though the parity source is empty. The countable original mixture preserves finiteness.

For precision, the following finite-component exterior fact is the ID §3 mechanism, reconstructed here in the required pair-source sector. Fix \(a,b\) and a possible finite vertex set \(C\) containing both. The event \(C_a=C\) is determined by finitely many integer edges: its internal union is connected to the root and all incident crossing counts vanish. In a finite outer free box containing \(C\) and its incident edges, the original two-current weight factors on this event into a sum of connected internal records with sources \((ab,\varnothing)\), zero crossing counts, and two independent zero-source current weights on the induced exterior. Thus, given \(C_a=C\), that finite exterior is exactly the product of two free vacuum laws.

For a \(C\) of positive limiting probability, FE local-count TV passes the conditioning event jointly with any finite exterior edge set. The positive denominator permits conditional convergence. CK6 passes the finite exterior kernels to \(Q_{\mathbb Z^3\setminus C}^\varnothing\). Therefore the original infinite experiment, conditionally on \(C_a=C\), has exterior law
\[
 \left(Q_{\mathbb Z^3\setminus C}^\varnothing\right)^{\otimes2}.
 \tag{CK11}
\]
Equality on finite-edge cylinders extends to the full exterior product sigma-field. Null component values may have arbitrary conditional versions. This argument needs no conditioning on an infinite edge-zero event and no general current FKG. It is the existing finite-record factorization, not a new finite clearing identity.

Translate the entire record by \(-a\). Write \((\widetilde n_{1,s},\widetilde n_{2,s})\) for the translated currents, \(C_s=C_a-a\), \(H_s=\mathbb Z^3\setminus C_s\), and
\[
 n^{\rm out}_{j,s}(e)=
 \widetilde n_{j,s}(e)\,
 \mathbf1_{\{e^-,e^+\notin C_s\}},\qquad j=1,2.
 \tag{CK12}
\]
Every removed or crossing edge is set to zero. The kernel in CK11 is independent of the particular internal physical pair, after this translation; the source pair changes only the component distribution. Summing the countable original marked mixture thus preserves the actual conditional law
\[
 \mathcal L\bigl(n^{\rm out}_{1,s},n^{\rm out}_{2,s}\mid C_s\bigr)
 =\left(Q_{\mathbb Z^3\setminus C_s}^\varnothing\right)^{\otimes2}.
 \tag{CK13}
\]
This is not a source-tilted replacement of \(\pi_s\). The marks that cancel at \(a=b\) remain included in the argument.

## 6. Joint local convergence with the complete component

Let \((n_1^\infty,n_2^\infty)\) have the original Panis law \(\mathsf I=P^{0\infty,\varnothing}\), and let \(C_\infty\) be its complete positive-union root component. AR13–14's proof gives local current convergence of \((\widetilde n_{1,s},\widetilde n_{2,s})\) to this pair. Although AR14 displays one connection event, its immediately preceding mixture argument applies to any fixed finite-edge count event: bounded source displacements have \(q_s(\Lambda_K)\to0\), and the direction-independent local current limit is uniform outside a fixed displacement threshold. No growing-window theorem is substituted here.

We need the **joint** statement with the complete mask, not only the two separate marginal convergences. Fix a finite edge set \(F\), a finite set \(B\) of mask coordinates, and a sufficiently large return box \(\Lambda_L\) containing \(F,B\). Under the original law, replacing \(\mathbf1_{\{y\in C_s\}}\) by \(\mathbf1_{\{0\leftrightarrow_{\Lambda_L}y\}}\) changes any bounded test of these bits and the \(F\)-counts by at most twice its supremum norm times
\[
 \sum_{y\in B}
 {\mathcal Q}_s\bigl(y\in C_s,\ 0\not\leftrightarrow_{\Lambda_L}y\bigr)
 \le |B|\,C/L.
 \tag{CK14}
\]
This is AR11 at a fixed finite set of observer sites, uniformly in \(s\). At fixed \(L\) the approximating joint test is a bounded function of a finite integer-current vector. The local current limit applies; on its countable discrete state space weak convergence gives TV convergence, or equivalently bounded-test convergence after a finite tight truncation of the counts.

Under \(\mathsf I\), the internal bits increase to the complete bits as \(L\to\infty\), since every positive connection has a finite witness. Dominated convergence then removes that last box. This proves joint convergence of complete mask bits and local integer currents, including patterns with both membership and nonmembership. Count tightness from the already known current marginal convergence, together with compactness of the mask space, gives the corresponding joint local weak statement if desired.

The exterior-erasure map in CK12 uses only the count on an edge and its two endpoint mask bits. On every finite set of edges it is continuous. Hence the actual exterior records satisfy
\[
 (C_s,n^{\rm out}_{1,s},n^{\rm out}_{2,s})
 \ \Longrightarrow_{\rm local}\
 (C_\infty,n^{\rm out}_{1,\infty},n^{\rm out}_{2,\infty}),
 \tag{CK15}
\]
where \(n^{\rm out}_{j,\infty}\) is the restriction of the **already sampled** IIC current \(n_j^\infty\) to the induced complement, zero elsewhere. This is a statement about its actual joint law, not a new coupling chosen to match marginals.

## 7. The IIC's actual conditional exterior law

UC13 gives local mask convergence, while CK9 makes the vacuum product kernel continuous on the whole mask space. Thus CK13 has a second, identified limit: for every bounded mask cylinder \(a\) and every bounded finite-edge two-current function \(b\),
\[
 \begin{split}
 E\,[a(C_s)b(n^{\rm out}_{1,s},n^{\rm out}_{2,s})]
 &=E\!\left[a(C_s)
 \left(Q_{\mathbb Z^3\setminus C_s}^\varnothing\right)^{\otimes2}(b)\right]\\
 &\longrightarrow
 E_{\mathsf I}\!\left[a(C_\infty)
 \left(Q_{\mathbb Z^3\setminus C_\infty}^\varnothing\right)^{\otimes2}(b)\right].
 \end{split}
 \tag{CK16}
\]
The same left side converges to the actual exterior expectation in CK15. Equality for the generating cylinder class, followed by a monotone-class argument in the mask and current coordinates, proves the conditional-law identity
\[
 \boxed{\quad
 \mathcal L_{\mathsf I}
 \bigl(n^{\rm out}_{1,\infty},n^{\rm out}_{2,\infty}\mid C_\infty\bigr)
 =
 \left(Q_{\mathbb Z^3\setminus C_\infty}^\varnothing\right)^{\otimes2}
 \quad\text{for the IIC mask law almost every }C_\infty.
 \quad}
 \tag{CK17}
\]
Both sides are measures on the complete exterior integer-count product. The canonical Borel kernel on the right is defined on every mask; as a conditional-law version of the actual IIC experiment its equality is, correctly, almost sure. It proves conditional independence of the two exterior currents and the exact induced free boundary along the hole.

The hole here is infinite almost surely. It is not obtained by directly conditioning ordinary full-lattice vacua to close infinitely many incident edges. Instead CK6 controls finite local current observations uniformly over all masks, and CK14 controls the complete-mask information jointly with those observations. These two separate estimates permit the two legitimate limits to identify the actual conditional law.

## 8. Scope, provenance and remaining work

The exact finite current formulas CK4/CK8 are FE15/FE16. The finite exterior factorization is the old ID/finite-weight mechanism, with its pair-source scope explicitly reconstructed. UC supplies the all-graph spin approximation; AR supplies the original source mixture and the nonlocal membership return control. The new step in this chain is the uniform arbitrary-deletion local-current kernel, its admissible fixed-source extension, and the passage of the actual IIC exterior disintegration through an infinite random hole. This bounded source comparison is not a claim of exhaustive literature priority.

The graph is always the original critical zero-field nearest-neighbor model with omitted edges and vertices. CK7 retains its spin denominator and requires \(A\) fixed. If the random hole deletes a required source or makes \(d_H(A)=0\), no normalized source law is assigned; in particular the IIC hole always contains the root and cannot support a newly inserted source there. The sourced IIC at infinity enters only through its original Panis limit.

CK6 and CK14 are fixed-local estimates. \(K_F\) grows exponentially with the number of observed edges, and no rate for \(\epsilon_L(B)\) is available here. Neither estimate is a uniform macroscopic comparison. Equality of the limiting conditional laws on the full product sigma-field does not imply full-record TV convergence of finite components to an infinite IIC component. Nor has this note proved finiteness of every vacuum-pair component on every arbitrary infinite subgraph or a summable-rate history theorem starting from such an infinite hole.

CK17 concerns integer currents conditioned on the complete root component only. It does not identify a pre-existing spin field conditioned on that current, justify an arbitrary further adaptive observation of the exterior without its own conditional analysis, or transfer proper-\(Q\) budgets to the four-independent-current meeting experiment. It supplies no payment of MI's macroscopic \(\Omega,E,\Gamma\), no original Binder or native positive amplitude, and no pure-power all-real-mesh conformal field limit.

All limits preserve the source law and collisions: finite free boxes at fixed source or fixed local edge set; fixed source width with its countable physical marked mixture; IIC source-width limit at a fixed return box, then its removal; continuous-kernel passage; finally equality of the limiting cylinder laws. There is no new SQ subsequence. No numerical, symbolic or simulation program and no received helper was executed. Author/reviewer/source roles and actual self-written uv metadata operations are separately recorded.
