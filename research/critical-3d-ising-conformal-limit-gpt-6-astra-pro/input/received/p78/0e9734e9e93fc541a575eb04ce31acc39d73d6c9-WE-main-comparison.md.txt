# Finite wheel elimination, conditional native covariance and an overlap gate obstruction

**WE-v1; Ising 3.3.6; 2026-10-12 UTC. Sole mathematical developer: /root/noncollision_response_review. Root supplied direction and integration, with zero independent votes. This complete candidate requires a new whole nonauthor review. Current WE independent votes: 0.**

This manuscript concerns a complete finite original free zero-field ferromagnetic graph for which a stated sequence of marginalizations can actually be verified. It proves a conditional completely positive covariance tower, applies it to a concrete class of wheel attachments using the now accepted AW source, and gives an exact negative covariance after a gate on the realized overlap colors. The original full three-dimensional critical Ising CFT and its macroscopic response problem remain OPEN.

The general at-most-three-terminal trace and its full internal-record covariance increment are existing TI results, based on NQ's actual replica law. General two-port substitution and ordinary series/parallel formulas are not new principal claims. The current contribution is the explicit finite conditional composition, the complete-graph wheel application, and the retained-overlap weight obstruction. The old 157-LF pending checkpoint is preserved in formation/WE-checkpoint.md. AW's whole review and actual author reception have since been completed; their exact records are adopted separately, without modifying the old checkpoint or assigning its review history to WE.

## 1. Actual finite objects and the meaning of complete positivity

Let G=(V,E) be finite. Every original strength J_e is finite and nonnegative, the boundary is free and there is no external field. Parallel strengths are added and zero edges may be omitted. With normalized free counting measure, write
\[
 Z_G(J)=2^{-|V|}\sum_\sigma
       \exp\!\left(\sum_{uv\in E}J_{uv}\sigma_u\sigma_v\right),
 \qquad
 \mu_J(\sigma)=\frac{2^{-|V|}}{Z_G(J)}
       \exp\!\left(\sum_{uv\in E}J_{uv}\sigma_u\sigma_v\right).
 \tag{WE1}
\]
Two independent original samples \(\sigma,\sigma'\) give \(\eta=\sigma\sigma'\). For a fixed retained even set S, including the empty set, the native kernel and actual overlap law are
\[
 K_S^G(\eta)=E_{\mu_J\otimes\mu_J}[\sigma_S\mid\eta],
 \qquad
 \rho_G(\eta)=
 \frac{2^{-|V|}Z_{G[U]}(2J)Z_{G[V\setminus U]}(2J)}{Z_G(J)^2},
 \quad U=\{\eta=+1\}.
 \tag{WE2}
\]
The conditional law of \(\sigma\) is the product of the free induced plus and minus Ising sectors at strength 2J. This follows by substituting \(\sigma'_v=\eta_v\sigma_v\) in the two original Hamiltonians. Every finite allocation has positive probability. Each kernel is the product of its two sector moments. An odd sector or an agreement component with an odd number of marks gives zero. Finite GKS gives \(0\le K_S^G\le1\), and \(E K_S^G=g_S:=E_{\mu_J}\sigma_S\). The empty kernel is 1. These are the exact NQ definitions, not a surrogate overlap measure.

For any finite list \(\mathcal S=(S_1,\ldots,S_n)\) of even subsets of a permanent retained set, K denotes the vector of these kernels. Empty lists and repeated sets are allowed. A real matrix is called completely positive here when it has a finite nonnegative Gram representation
\[
 M=\sum_{\ell=1}^L c_\ell v_\ell v_\ell^{\mathsf T},
 \qquad c_\ell\ge0,\quad v_\ell\in[0,\infty)^n.
 \tag{WE3}
\]
In particular its entries are nonnegative. Positive semidefiniteness alone would not imply that entrywise conclusion. All representations and conditional averages below are finite; there is no closure, tail or limiting argument.

## 2. The already paid single-decoration contract

In a current finite original pair model, let I be an interior disjoint from the permanent retained vertices. Assign all edges between vertices of V\I to the retained graph exactly once. The decoration Hamiltonian contains the remaining edges, each having an endpoint in I. Let T be its positive-strength attachment vertices in V\I, and assume \(|T|\le3\). Its original trace is
\[
 F_I(s_T)=2^{-|I|}\sum_{\tau_I}\exp H_{\rm dec}(s_T,\tau_I)>0.
 \tag{WE4}
\]
An interior can have arbitrary finite topology or several components. Free global reversal makes \(F_I\) even. At zero or one terminal it is constant. At two terminals its form is \(C\exp(L_{12}s_1s_2)\), with finite \(L_{12}\ge0\). At three terminals, put \(w_0=F_I(+,+,+)\), \(w_1=F_I(-,+,+)\), \(w_2=F_I(+,-,+)\), \(w_3=F_I(+,+,-)\). The full even logarithmic expansion is
\[
 F_I(s)=\exp(c+L_{12}s_1s_2+L_{13}s_1s_3+L_{23}s_2s_3),
 \quad
 \begin{pmatrix}4L_{12}\\4L_{13}\\4L_{23}\end{pmatrix}
 =
 \begin{pmatrix}
 \log(w_0w_3/(w_1w_2))\\
 \log(w_0w_2/(w_1w_3))\\
 \log(w_0w_1/(w_2w_3))
 \end{pmatrix}.
 \tag{WE5}
\]
Conditioning the third original terminal spin to plus, spin FKG gives \(w_0w_3\ge w_1w_2\); the other two pins give the other signs. At two terminals, the same ferromagnetic inequality gives the nonnegative log ratio. All w's are strictly positive, so the resulting constants and couplings are finite, including the zero-coupling branches. The original remaining-spin marginal is exactly the free zero-field pair model obtained by adding these nonnegative strengths to the retained original edges. Native doubling occurs after this original trace.

TI's stronger statement tracks all removed original overlap records. If \(\xi=\eta|_{V\setminus I}\), \(G'\) is this original marginal graph and K' is its native vector on any fixed even list in V\I, then
\[
 E[K^G\mid\xi]=K^{G'}(\xi)=K'(\xi),
 \qquad
 R_I(\xi):=\operatorname{Cov}(K^G\mid\xi)
 \quad\hbox{is completely positive for every }\xi.
 \tag{WE6}
\]
The conditional-mean identity follows on the original pair probability space: the two restricted spins are independent with their exact marginal law, and the usual conditional-expectation tower applies. It is not obtained by tracing a decoration in a chosen doubled model.

For clarity, the full color and information argument underlying TI is restated. If T has a color occurring at least twice, choose that color. The other color has at most one attachment terminal. At each interior allocation its entire retained free sector marginal is therefore unchanged: a zero- or one-terminal unsourced decoration contributes a constant spin trace. As the chosen-color interior set increases, GKS increases every fixed even moment in that sector. The other sector remains fixed. If both colors have at most one terminal, both sector marginals are constant. This covers all terminal counts 0,1,2,3 and all their color splits.

Sector-parity zero coordinates stay zero because the marks are retained. Odd-component zeros can increase when components join, consistently with GKS. Thus every coordinate of the whole even-kernel vector is increasing in one common orientation of the interior membership bits on the fixed \(\xi\) fiber. If the chosen color is minus, all those membership coordinates are complemented together. The full complement preserves the lattice condition; no arbitrary mixture of coordinate reversals is asserted.

NQ's full pinned-allocation inequality says that the actual positive posterior on those bits is log-supermodular. Its prefix-conditioned laws have the same property. Reveal the bits in any order. At a prefix a, let \(q_\xi(a)\) be the prefix probability, \(p_j(a)\) the probability of the next oriented bit being 1, and \(d_j(a)\) the vector of the two conditional-mean differences. Prefix FKG applied to each increasing kernel and that bit gives \(d_j(a)\ge0\) componentwise; positivity gives \(0<p_j(a)<1\). Vector Doob orthogonality gives the finite formula
\[
 R_I(\xi)=
 \sum_{j,a}q_\xi(a)p_j(a)(1-p_j(a))
                  d_j(a)d_j(a)^{\mathsf T}.
 \tag{WE7}
\]
The interior posterior is not assumed to be a product measure. Empty I gives an empty sum. Empty-kernel coordinates have zero differences; repeated coordinates present no difficulty. Equations WE4–7 and this single-step proof are credited to the complete TI/NQ sources and their paired reports.

## 3. A certificate for an entire finite graph

Keep \(W=\{0,1,2,3,4\}\) throughout, and mark \(A=\{1,3\}\), \(B=\{2,4\}\). A valid certificate consists of a finite sequence of nested vertex sets and actual original pair models
\[
 U_0=V\supseteq U_1\supseteq\cdots\supseteq U_m=W,
 \qquad G_0=G,\ G_1,\ldots,G_m=G_*,
 \qquad I_j=U_{j-1}\setminus U_j,
 \quad |T_j|\le3.
 \tag{WE8}
\]
Here \(T_j\) is the positive-strength attachment set of \(I_j\) in the **current** original effective graph \(G_{j-1}\). Each step is the WE4–5 trace with every current retained-retained edge assigned once and every new nonnegative strength added. The boundary-size condition must be checked after earlier fill edges. It does not follow from a degree count in the initial graph.

Require also that the final effective graph on W has no positive13 or24 edge. Its only potentially positive edges are \(01,02,03,04,12,23,34,41\). This final-graph condition is part of the supplied certificate. Zero-step certificates, empty interiors and zero effective strengths are allowed; no theorem that every finite graph admits such a certificate is claimed.

If \(\gamma_j>0\) is the constant factor from the j-th original trace, then exactly
\[
 (\mu_{G_{j-1}})|_{U_j}=\mu_{G_j},
 \qquad Z_{G_{j-1}}=\gamma_j Z_{G_j},
 \qquad Z_G=\left(\prod_{j=1}^m\gamma_j\right)Z_{G_*}.
 \tag{WE9}
\]
Thus every original partition constant is accounted for. The two replicas remain independent after each restriction. The coarse overlap law is the actual overlap law of \(\mu_{G_*}\), not a separately normalized product of network posteriors.

On the one initial pair probability space put
\[
 \mathcal F_j=\sigma(\eta|_{U_j}),\qquad
 K_j=E[\sigma_{\mathcal S}\mid\mathcal F_j],
 \qquad R_j=\operatorname{Cov}(K_{j-1}\mid\mathcal F_j).
 \tag{WE10}
\]
Here \(\sigma_{\mathcal S}\) means the vector of the fixed original spin monomials, all supported in W. The exact restricted spin law in WE9 identifies \(K_j\) with the native vector of \(G_j\). Each \(R_j\) is given by the TI finite Gram representation for that current graph and its actual conditional overlap law.

The useful conditional composition is
\[
 \operatorname{Cov}(K_0\mid\mathcal F_m)
   =\sum_{j=1}^m E[R_j\mid\mathcal F_m]
   =:R_W(\eta_W),
 \qquad R_W(\eta_W)\ \hbox{completely positive}.
 \tag{WE11}
\]
Indeed, let \(\Delta_j=K_{j-1}-K_j\). Then \(K_0-K_m=\sum_j\Delta_j\). If j<k, \(\Delta_k\) is \(\mathcal F_j\)-measurable and \(E[\Delta_j\mid\mathcal F_j]=0\), so both ordered cross terms vanish after conditioning on \(\mathcal F_m\). The j-th diagonal term is \(E[R_j\mid\mathcal F_m]\). All averages are finite averages of nonnegative Gram matrices. Fiberwise choices of color orientation do not alter the componentwise nonnegativity of the resulting Gram vectors.

The law of total covariance now gives
\[
 \operatorname{Cov}_{\rho_G}(K_0)
  -\operatorname{Cov}_{\rho_*}(K_m)
   =E_{\rho_G}[R_W]\quad\hbox{completely positive}.
 \tag{WE12}
\]
This is a direct conditional composition of the existing TI contract along a verified finite sequence. It requires no independence between the removed records of different steps. It applies to every finite even list in W, while a nonnegative baseline covariance will below be asserted only for AW's specified opposite pairs.

A concrete static sufficient class is as follows. In the original positive-edge graph remove W. Require every remaining connected component to attach to W in a subset of an allowed wheel edge or one of the four triangles \(\{0,i,i+1\}\), with rim indices cyclically ordered. Empty and single-vertex attachments are included. Also require the original13 and24 strengths to be zero. An exterior component may have arbitrarily many vertices, arbitrary finite cycles and arbitrary finite nonnegative strengths.

Eliminate each whole component. Its attachment has size at most three, and its fill edges lie in the permitted clique inside W. Distinct components have no positive cross edge by definition, so no fill edge enters another uneliminated interior. Their attachment sets therefore remain valid in the current graphs. The final graph passes the wheel test. Several components can share W terminals, and their original effective strengths add; their overlap posteriors need not factor. This establishes the class for complete original graphs. The appearance of a wheel merely as a subgraph gives no such certificate.

## 4. Adoption of the accepted AW bound

All original moments on W agree in G and G_* by WE9. Write
\[
 m_A=g_A,\quad m_B=g_B,\quad \ell=g_{A\triangle B},
 \quad D=\ell-m_A m_B\ge0,\quad
 d=1+m_A^2+m_B^2+\ell^2,\quad
 \lambda=\frac{m_A^2+m_B^2}{d}.
 \tag{WE13}
\]
These moments use the original final strengths J_*, not doubled strengths. To make the quantitative input unambiguous, here is AW's explicit notation for the final wheel. Put \(a_i=2J^*_{0i}\) and \(b_i=2J^*_{i,i+1}\). Let F be its normalized full native partition and H the normalized native rim partition. Let h and k be the two opposite-pair moments in the native rim. Set
\(P=\cosh a_1\cosh a_3\), \(Q=\cosh a_2\cosh a_4\),
\(a=\tanh a_1\tanh a_3\), \(b=\tanh a_2\tanh a_4\),
\(M=P(1-a)\), \(N=Q(1-b)\), \(X=H(1-h)\), \(Y=H(1-k)\), and \(T_*=F+H+P+Q\).
Here the scalar b is a cone moment, distinct from the four indexed strengths b_i.

The nonnegative AW numerator certificate is
\[
 \mathcal N_{0,*}
  =[H(PQ+1)+P+Q]\left[\frac{(MN+1)XY}{H}+M+N\right]
   -[(QM+1)X+M+Q][(PN+1)Y+P+N]\ge0.
 \tag{WE14}
\]
The complete AW proof supplies this sign for every eight finite nonnegative native strengths, including H=1. Its graph-constrained partition/path floors and four-corner calculation have been fully reviewed and actually received. The exact total \(T_*\) is the actual posterior normalizer of this final original marginal: \(T_*=4Z_{G_*}(J_*)^2d>0\). It must not be replaced by the smaller substituted partition-floor total used internally in AW's numerator comparison.

Combining AW with WE12 and the actual NQ upper ceiling gives
\[
 \lambda D+\frac{d\,\mathcal N_{0,*}}{4T_*^2}
 \ \le C_*:=\operatorname{Cov}_{\rho_*}(K_A^*,K_B^*)
 \ \le C_G:=\operatorname{Cov}_{\rho_G}(K_A^G,K_B^G)
 \ \le\frac D2.
 \tag{WE15}
\]
The lower bound is now an adopted accepted-source conclusion, not a pending-AW assertion. Its hypothesis is the verified finite original-graph certificate. No product of independent local posterior normalizers is inserted.

For the last inequality, set \(Y_S=(\sigma_S+\sigma'_S)/2\). Conditional on eta, \(E[Y_S\mid\eta]=K_S\), and \(\operatorname{Cov}(Y_A,Y_B)=D/2\). If \(\eta_A\) or \(\eta_B\) is negative, the corresponding Y is zero; if both are positive, conditional GKS in the actual free native sectors gives \(\operatorname{Cov}(Y_A,Y_B\mid\eta)\ge0\). Total covariance yields the entrywise ceiling. This is not a PSD-to-entrywise inference.

There is also the exact finite strictness criterion for these two pairs:
\[
 C_G>0
 \quad\Longleftrightarrow\quad
 m_A>0,\quad m_B>0,\quad D>0.
 \tag{WE16}
\]
If all three are positive, \(\lambda D>0\) in WE15. If either pair mean is zero, its nonnegative native kernel has zero mean and vanishes. If D=0, the upper ceiling and WE15 force C_G=0. This does not classify strictness of each individual CP increment, of the numerator certificate or of arbitrary zero-edge patterns. In particular a zero \(\mathcal N_{0,*}\) need not make the actual conditional wheel covariance zero.

The source adopted here is the exact AW main SHA256 3a3b518b361b2a113ac3586d111d74f696ae526929271b9ae9c550693518ecc9, with complete paired report SHA256 db3229c58def889d808beddd880830931eec9e6a4f3abce180629c9c259317c7. AW's review ended at 21:58:42.342240 UTC; actual writing-author reception and final saved readbacks were completed and externally checked at 22:17:29.098696 UTC. The source-adoption record binds its exact report, ledger, receipt and two acceptance files. AW's one nonauthor vote adds zero WE votes. Historical NW required1/resolved1/remaining0 is unchanged.

## 5. Two-port substitution and exact zero branches

For a genuine two-port decoration with ports u,v, interior I and no retained-retained edge counted in its decoration Hamiltonian, put \(\alpha=F_I(+,+)=F_I(-,-)>0\) and \(\beta=F_I(+,-)=F_I(-,+)>0\). In that isolated decoration network,
\[
 c_{uv}=\frac{\alpha-\beta}{\alpha+\beta},
 \qquad L=\frac12\log(\alpha/\beta)
          =\operatorname{atanh}(c_{uv}),\qquad 0\le L<\infty.
 \tag{WE17}
\]
A direct original uv edge assigned to the base graph is added separately to L and is not counted twice. The interior need not be a path, a tree or a series-parallel graph. Replacing an allowed wheel edge by such a finite network, or placing several disjoint-interior networks on the same allowed port pair, is covered by the static class. The generality of this trace and its native-record CP increment is already paid by TI.

For two such networks with disjoint interiors sharing only their ports, original partition multiplication gives parallel addition. For two networks joined only at a new unmarked series vertex, first trace their interiors and then trace that vertex. Writing L_1,L_2 for the corresponding total original couplings after their own edge assignments, one obtains
\[
 L_{\rm parallel}=L_1+L_2,\qquad
 L_{\rm series}=\operatorname{atanh}(\tanh L_1\tanh L_2).
 \tag{WE18}
\]
The series trace is \(\cosh(L_1s_u+L_2s_v)\). Its positive constant is retained in the original partition identity WE9. All removed overlap bits, including the series vertex, participate in the actual information-loss tower. Shared unlisted interior vertices or interactions invalidate the displayed product trace; they must instead be grouped into a valid whole decoration and its attachment set checked.

For the decoration-only L in WE17, the exact zero statement is
\[
 L=0
 \quad\Longleftrightarrow\quad
 \text{there is no positive-strength u-to-v path in that decoration},
 \qquad
 L=0\ \Longrightarrow\ R_I(\xi)=0\ \hbox{for every }\xi.
 \tag{WE19}
\]
For the forward implication's contrapositive, isolate a positive u-to-v path. Its free correlation is the positive product of its edge tanh values. Adding the other finite nonnegative interactions raises that correlation by GKS, giving c_uv>0. Conversely, when no positive path exists, each positive-edge component of the decoration meets at most one port; free reversal makes each component's boundary trace constant, hence L=0.

At each interior overlap allocation, every induced native component is contained in one of those same original components and still meets at most one port. It contributes a constant to the entire retained sector law. Thus the whole retained native vector is independent of all those interior bits, proving the pointwise R_I=0 statement. This reasoning concerns an unsourced genuine two-port decoration. It does not use paths through an unlisted third port, and it does not identify a zero residual decoration strength with a zero total uv strength when the base graph has a direct uv edge.

A positive effective L does not make every marked covariance increment strictly positive. In series, a zero branch gives zero effective coupling; in parallel, it contributes zero. Empty interiors, all-zero strengths, disconnected pieces and zero three-port coefficients are permitted. The strict finite upper bound c_uv<1 follows from positivity of both port parities, so no infinite strength is introduced.

## 6. What the conditional tower actually permits for weights

Let \(h_i(\eta_W)\ge0\) be finite functions of the final retained overlap and \(\mathsf H=\operatorname{diag}(h_i)\). Put \(U=\mathsf H K_0\), \(U^*=\mathsf H K_m\), on the initial pair probability space. Then \(E[U\mid\mathcal F_m]=U^*\) and
\[
 \operatorname{Cov}(U)-\operatorname{Cov}(U^*)
       =E[\mathsf H R_W\mathsf H]\quad\hbox{completely positive}.
 \tag{WE20}
\]
On every fiber, a nonnegative diagonal matrix maps each nonnegative Gram vector to another such vector. This proves the claim without any posterior factorization. For a common finite \(w(\eta_W)\ge0\), the related uncentered product comparison is
\[
 E[wK_A^G K_B^G]-E[wK_A^*K_B^*]
       =E[w(R_W)_{AB}]\ge0.
 \tag{WE21}
\]
For covariance of wK_A and wK_B, WE20 uses the square w² in its conditional second-moment term, as required; WE21 is instead explicitly a single-weight uncentered product statement.

Neither result forces the weighted coarse covariance to be nonnegative. Nor does the displayed refinement automatically apply when the weight uses eliminated overlap bits. For an arbitrary such h_i, let \(\bar h_i=E[h_i\mid\mathcal F_m]\). The exact missing term is
\[
 E[h_iK_{0,i}\mid\mathcal F_m]
 =\bar h_i K_{m,i}
   +\operatorname{Cov}(h_i,K_{0,i}\mid\mathcal F_m).
 \tag{WE22}
\]
Its last term has no sign supplied here. Even if the weights are retained-measurable so that this term vanishes, the coarse weighted baseline remains a separate issue.

## 7. A genuine overlap-gate obstruction on the actual wheel

Take the actual five-site wheel with every native spoke a_i>0 and arbitrary finite nonnegative native rim strengths b_i. The rims may all be strictly positive. Define the same gate for both kernels,
\[
 w(\eta)=\mathbf1_{\{\eta_1=\eta_3=-\eta_2=-\eta_4\}}.
 \tag{WE23}
\]
It depends only on retained overlap, ignores eta_0, is invariant under global overlap reversal and is supported in \(\eta_A=\eta_B=+1\). All native rim edges are absent on this gate because adjacent rim colors differ.

If the center matches A's color, the native vector is (r,0), where \(r=\tanh a_1\tanh a_3>0\). If it matches B's color, the vector is (0,s), where \(s=\tanh a_2\tanh a_4>0\). The missing coordinate is zero because its two marked leaves are isolated native components. Let \(P=\cosh a_1\cosh a_3\), \(Q=\cosh a_2\cosh a_4\), and \(Z=Z_G(J)\) at the original half-native strengths.

There are exactly two global-reversal orbits under this gate. In one allocation the normalized native path partition is P or Q, the opposite sector has isolated leaves, and WE2 contributes \(2^{-5}/Z^2\). Combining the two members of the orbit gives its actual unconditional probability. Consequently
\[
 \begin{gathered}
 \pi_A=\frac{P}{16Z^2}>0,\qquad
 \pi_B=\frac{Q}{16Z^2}>0,\qquad P(w=1)=\pi_A+\pi_B,\\
 E[wK_A]=\pi_A r,\qquad E[wK_B]=\pi_B s,\qquad
 wK_AK_B\equiv0,\\
 \operatorname{Cov}_{\rho_G}(wK_A,wK_B)
     =-\pi_A\pi_Brs<0,\qquad
 \operatorname{Cov}_{\rho_G(\,\cdot\mid w=1)}(K_A,K_B)
     =-\frac{PQ}{(P+Q)^2}rs<0.
 \end{gathered}
 \tag{WE24}
\]
All original rim interactions remain in Z. The probabilities are not chosen independently or replaced by equal weights. The conditional denominator is positive at every allowed finite strength.

This calculation uses NQ's actual law and two path moments and does not depend on the AW sign proof. It instantiates inside the wheel the opposing-color mechanism already exposed by TI's four-terminal obstruction. The gate removes the full/rim orbits that supply AW's compensation. When all eight strengths are positive, AW's unweighted covariance is strictly positive, while WE24 is still strictly negative. This is a counterexample to an automatic inference from an unweighted wheel certificate to arbitrary nonnegative retained-overlap gates. It is consistent with WE20–21: a completely positive refinement can start from a negative weighted coarse baseline.

The timing of this gate is essential. It requires the subsequently realized overlap colors. It is not a precolor weight j in an interface where j must be chosen before those colors, and in particular it is **not a counterexample to the PMS/ATR precolor-j interface described by root**. No PMS/ATR proof or full law is adopted as a source here. Neither weighted expression in WE24 has been identified with the original physical response functional H or its selected-source/full-root-deletion law. Accordingly this is not a physical-H counterexample and not a counterexample to unweighted full native covariance.

## 8. The full critical-graph application still needs separate work

The sequential certificate and the static class are conditions on the complete original graph. An arbitrary exterior can create a positive13 or24 effective edge, an attachment with four or more terminals, or higher even interactions after tracing. Deleting that exterior has no native covariance direction supplied by the present proof. TI's actual four-terminal star shows that even the averaged covariance increment can be negative when the at-most-three-terminal condition is dropped; this is not a statement that the full ungated covariance on that star is negative.

A concrete nearest-neighbor example limits the static criterion. Retain the five sites \(W=\{0,e_1,-e_1,e_2,-e_2\}\) in the height-zero plane of a positive finite box that also contains their five translates by e_3. Those translated sites are connected outside W through the translated center. Their component attaches to all five retained sites through the vertical edges. Its attachment cannot fit in a permitted wheel edge or triangle. Hence this particular full box fails the static sufficient test. The example does not prove that every possible larger reduction sequence fails, and is not a general three-dimensional-box elimination impossibility theorem.

The unpaid interfaces are precise:

1. A valid whole-graph/exterior reduction certificate, or a separately proved original-law comparison, for the actual graph of interest.
2. A retained representation of all target spin monomials; sources involving eliminated marks are not covered merely by the present fixed-W kernel tower.
3. Any further bounds a downstream theorem requires on effective strengths, geometric lengths or graph families.
4. The correct timing, retained measurability and quantitative coarse baseline for the actual source/observer weights. WE24 addresses unrestricted realized-overlap gates, not precolor j.
5. Identification with the original physical response, including its selected-source law, full-root deletion and paid error terms.
6. A uniform critical-scale amount and the remaining non-Gaussian/conformal conclusions.

A count of raw positive plaquettes or certified local cells does not establish these interfaces. Root supplied read-only navigation to a peer GEO report during the earlier investigation; that report and its underlying proofs were not opened or adopted here. It supplies no premise or ranking.

## 9. Exact-source and review boundary

The complete operative source pairs are NQ/NQR, TI/TIR and AW/AWR, retained byte-for-byte in sources/. NQ supplies the original replica allocation and pinned membership/GKS facts; TI supplies the full arbitrary at-most-three-terminal trace and CP information-loss contract; AW supplies only its already accepted finite wheel sign and quantitative bound at the specified opposite pairs. This manuscript includes the finite composition and gate calculations explicitly. It does not treat a source's PASS label as its proof.

The current source-reading-ledger and manifest state the actual personal whole-body ranges, exact prior-reading reuse, canonical return custody, historical author/reviewer roles and deeper-primary limits. The eight formation copies preserve the old three WE files and the exact completed AW freeze/review/reception records. AW's earlier source ledger and every deeper guarded object retain their own reading boundaries. Existing pinned NQ/TI returns are reused with zero new GETs; no unobserved AW publication pin is invented.

Current WE independent votes remain 0 until a separate nonauthor reads this complete frozen candidate and its operative sources. The writing author contributes no review vote. All mathematical reasoning is hand analytic. Only this new directory is written; any Python is uv run --no-project for text/file/JSON/byte identities. No mathematical/numerical/symbolic program, enumeration, scan, simulation, CAS, received helper, Actions or AGENTS2 contents is used. The original full non-Gaussian critical three-dimensional Ising CFT, macroscopic response floor, fixed exponent, pure power, full-mesh and OS/SCT targets remain OPEN.
