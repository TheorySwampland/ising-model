# Original plane-leaf flux: bounded source costs in records and counts

Ising 3.3.1. Author: /root/peer_audit_a. 2026-10-12 UTC.
This is a new author manuscript, awaiting complete independent noncontributor review. Root assigned the original PS16 challenger and received a progress description; it supplied no formula, parameter, proof or repair. The author's earlier RL/IC/PS work and SV review remain separate roles.

**Result.** In the original two-current experiment, adding an occupied plane leaf to a complete positive-edge component has an exact bulk probability ratio with the full exterior weight. The ordered plane-source law has an additional, explicitly summed mark term. Its total birth-weighted cost on every actual parent record is bounded by a constant depending only on beta. Consequently the original unnormalized dense numerator pays an \(O_\beta(1)\) local log-likelihood cost, uniformly in the source scale, plane patch and spatial record cutoff.

The same calculation gives exact nearest-count flux identities under the original bulk and unconditioned plane laws. It also pays the numerator-weighted elementary plane-mark correction after count averaging. These do not pay PS16. Their remaining count-likelihood variation contains conditional geometry rates and possible gaps in the permitted leaf moves. Neither a rate comparison nor an entropy inequality controlling that remainder is claimed. No new reference distribution, current cutoff, endpoint transport, half-space gluing assertion or physical exploration rule is introduced.

## 1. Original measures and finite record refinement

Retain [PS](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/original-plane-fine-entropy-polynomial-localization.md), PS1–4 and PS15–17: the critical free cubic nearest-neighbor model, fixed \(L\ge8\), an original selected integer radius \(R\), the opposite nonnegative bulk profiles \(u_R,v_R\), and the original plane patch \(\Pi=\{0\}\times[-LR,LR]^2\). Put \(p=1_\Pi\), \(K_\Pi=|\Pi|\), \(C_{uv}=\mathbb E M_{u_R}M_{v_R}>0\), and \(V_p=\mathbb E M_p^2\). In particular,
\(u_R(z)=v_R(z)=0\) for every \(z\in\Pi\). This last property is essential to the bulk leaf identity.

Under \(Q_{uv}\), ordered marks \(a,b\) have their original weights \(u_R(a)v_R(b)G(a,b)/C_{uv}\), followed by independent full currents of boundaries \((a\triangle b,\varnothing)\). Under \(Q_p\), the ordered plane marks, every diagonal marked root and the normalizer \(V_p\) are retained. For their complete marked component \(S\), including its entire zero-current edge boundary, refine by
\(F=\{e\in E(S):n_1(e)+n_2(e)>0\}\), as in [SV](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ordinary-spin-potentials-on-the-actual-current-support.md), SV2–6. The second current is still the original vacuum current. All integer magnitudes are summed exactly when forming this refinement.

Write \(\omega=(S,F)\), \(P=S\cap\Pi\), and \(M=|P|\). The formulas for atoms below concern finite connected \(S,F\). Every test rate will be zero outside a finite retained family, so its expectation always uses the whole original law. In particular, no exhaustion or renormalization of the plane reference is needed for the finite-cutoff assertions.

For finite integer \(N\), let
\[
 \chi_N(\omega)=1_{\{M>0\}}1_{\mathsf D(S)}1_{\{S\subset\Lambda_N\}},
 \qquad
 \nu_N(d\omega)=\chi_N(\omega)\,Q_{uv}(d\omega),
 \qquad
 \mu_N(k)=\nu_N(M=k),\quad q_k=Q_p(M=k).
 \tag{PLF1}
\]
Here \(\mathsf D\) is the unchanged LB induced-graph dense test, not a test of degrees in \(F\). The mass \(m_N=\sum_k\mu_N(k)\) is at most one and is never divided out. The reference \(q\) is the original probability on \(1,\ldots,K_\Pi\). Every CB compact bin and the full overflow bin remain in the target.

Let \(W_F(x,y)\) be the exact unnormalized activity with total positive edges precisely \(F\), and let \(A_{uv}(F)\) and \(A_p(F)\) be its original ordered source sums. Set \(A_{wp}(F)=\sum_{y\in P}W_F(w,y)\) for \(w\in P\). In a genuine finite free outer graph \(H\),
\[
 \mathsf P_H(\omega)=\frac{A_{uv}(F)}{C_{uv,H}}e_H(S),\qquad
 \mathsf Q_H(\omega)=\frac{A_p(F)}{V_{p,H}}e_H(S),\qquad
 e_H(S)=\frac{Z_{H\setminus S}^{\,2}}{Z_H^2}.
 \tag{PLF2}
\]
Here \(Z\) is the vacuum-current partition, equal to the normalized-spin partition. Edges in \(E(S)\setminus F\) and all crossing edges have both counts zero; both exterior currents remain arbitrary vacuum currents. Formula PLF2 is the adopted SV6/LM component identity. At each fixed record it passes to the original state with its own source normalizer. Write \(\mathsf P(\omega),\mathsf Q(\omega),e(S)\) for those limits.

## 2. Exact leaf activities with the two original currents

For \(w\in P\) and \(z\in\Pi\setminus S\) with \(z\sim w\), define the insertion
\(\omega^{wz}=(S\cup\{z\},F\cup\{\{w,z\}\})\).
All other edges from \(z\) to old vertices, if present in the induced cubic graph, have count zero. Thus \(z\) is a leaf of the positive graph \(F\cup\{wz\}\); it need not be an induced-graph leaf. This distinction also preserves the original definition of \(\mathsf D\).

Put \(h=\sinh\beta\) and \(r=\coth\beta\). For \(a,b\in S\),
\[
 W_{F\cup\{wz\}}(a,b)=h^2W_F(a,b),\quad
 W_{F\cup\{wz\}}(z,b)=h^2r\,W_F(w,b),\quad
 W_{F\cup\{wz\}}(z,z)=h^2W_F(w,w).
 \tag{PLF3}
\]
These are the bridge factors already visible in CS9, applied to an arbitrary connected occupied-edge graph. Here is a direct full-current proof. If neither or both endpoint marks are at the new leaf, both current counts on its edge are even and their sum must be positive. Their summed weight is
\(\cosh^2\beta-1=\sinh^2\beta\). If exactly one mark is at the leaf, the first current is odd and the vacuum current is even on that edge; the weight is \(\sinh\beta\cosh\beta\). Deleting this edge moves that one source bit to \(w\). The remaining positive support must be exactly the connected graph \(F\). Every even or odd magnitude is included, and there is no omitted allocation or partition factor. The diagonal new root becomes the diagonal marked root at \(w\).

The bulk profiles vanish at \(z\), whereas the original plane source includes it. Therefore PLF3 gives
\[
 \begin{split}
 A_{uv}(F\cup\{wz\})&=h^2 A_{uv}(F),\\
 A_p(F\cup\{wz\})&=h^2A_p(F)(1+d_w(F)),\\
 d_w(F)&=\frac{2rA_{wp}(F)+W_F(w,w)}{A_p(F)}\ge0 .
 \end{split}
 \tag{PLF4}
\]
The factor two is for the two ordered pairs with exactly one new mark. The \(z,z\) term is present. The full plane source \(p=1_\Pi\), \(V_p\) and \(C_{uv}\) have not changed between the two records.

Connected positive-coupling activities with marked even sources are positive, so \(A_p(F)>0\) when \(P\ne\varnothing\). Positivity and the exact row sum give
\[
 \sum_{w\in P}A_{wp}(F)=A_p(F),\qquad
 \sum_{w\in P}W_F(w,w)\le A_p(F),\qquad
 \sum_{w\in P}d_w(F)\le2r+1 .
 \tag{PLF5}
\]
The first equality uses every ordered plane pair. This aggregate mark identity, rather than a lower bound on individual profile coefficients or a favorable endpoint covariance sign, will pay the local source cost.

## 3. The exterior ratio is kept inside the original probability

Define the positive birth weight
\[
 b(\omega,w,z)=h^2\frac{e(S\cup\{z\})}{e(S)},\qquad
 h^2\operatorname{sech}^2(6\beta)\le b(\omega,w,z)\le h^2 .
 \tag{PLF6}
\]
Both the ratio and its bounds have a finite-volume meaning before passage. Set \(D=H\setminus S\). Then
\[
 \frac{e_H(S\cup\{z\})}{e_H(S)}
 =\left(\frac{Z_{D\setminus\{z\}}}{Z_D}\right)^2,\qquad
 \frac{Z_D}{Z_{D\setminus\{z\}}}
 =\mathbb E_{D\setminus\{z\}}
       \cosh\!\left(\beta\sum_{\substack{y\in D\\y\sim z}}\sigma_y\right).
\]
The last integrand lies between \(1\) and \(\cosh(6\beta)\), including an isolated \(z\). The normalized-spin convention supplies no factor two. Extra zero edges from \(z\) to \(S\) and the newly closed exterior edges are accounted for by these actual deleted-set partitions.

For completeness, each \(e_H(S)\) has a positive limit without dividing infinite partitions: \(Z_{H\setminus S}/Z_H\) is the expectation in the original finite spin law of the bounded local observable that cancels all interactions touching \(S\). It is at least \(\exp[-\beta|E_{\rm touch}(S)|]>0\). The prescribed critical free-state limit therefore defines \(e(S)>0\), and the bounded finite-volume ratio above passes. No graph with an independent fresh outside rule is used.

Combining PLF2, PLF4 and PLF6 gives the exact original atom relations
\[
 \mathsf P(\omega^{wz})=\mathsf P(\omega)b(\omega,w,z),\qquad
 \mathsf Q(\omega^{wz})
   =\mathsf Q(\omega)b(\omega,w,z)(1+d_w(F)).
 \tag{PLF7}
\]
They also hold in finite \(H\) with the displayed finite-volume factors. The source-pair covariance cancels only through its own original current normalization in PLF2; \(V_p\) has not replaced \(C_{uv}\).

On positive bulk atoms put
\(\lambda(\omega)=(V_p/C_{uv})A_{uv}(F)/A_p(F)\), the original refined likelihood. The first equality in PLF4 shows that a leaf incidence cannot take a zero bulk activity to a positive one. Wherever its bulk activity is positive,
\[
 \frac{\lambda(\omega)}{\lambda(\omega^{wz})}=1+d_w(F),
 \qquad
 \log\frac{\lambda(\omega)}{\lambda(\omega^{wz})}
       =\log(1+d_w(F))\ge0 .
 \tag{PLF8}
\]
The exterior ratio is necessary for PLF7 and cancels from this likelihood ratio only after being retained in both original source laws.

## 4. Dense and spatial gates: an exact incidence sum

A reverse deletion is allowed for a plane vertex \(z\) of positive-edge degree one whose unique neighbor \(w\) also lies in \(\Pi\). Deleting \(z\) and its edge leaves a connected nonempty parent with positive plane contact. This is precisely the inverse of the insertion above. If several different vertices can be deleted, they index different incidences; none is identified or counted twice. For a two-vertex plane edge, the two possible deletions have different singleton parents. Such plane records may have zero bulk activity, which causes no problem.

Keep only incidences whose two records pass the *original* gate:
\[
 a_N(\omega,w,z)=\chi_N(\omega)\chi_N(\omega^{wz}),\quad
 B_N(\omega)=\sum_{w,z}a_N b,\quad
 E_N(\omega)=\sum_{w,z}a_N b\,d_w,\quad
 D_N(\omega)=\sum_{\text{reverse deletions }z}
                      a_N(\omega^-_z,w,z).
 \tag{PLF9}
\]
The insertion sums have exactly the indices in Section 2. This is a deterministic restriction of a test sum, not a conditioning of \(Q_p\) or \(\nu_N\). Both original measures are still evaluated on every record, with these rates equal to zero outside \(\chi_N=1\). In particular the new induced neighbors of \(z\) are included when evaluating \(\mathsf D(S\cup\{z\})\); density is not assumed preserved by leaf insertion.

There are at most four plane neighbors per \(w\). PLF5–6 give, with
\(\kappa_\beta=4h^2(2r+1)\),
\[
 0\le B_N\le4h^2K_\Pi,\qquad
 0\le D_N\le K_\Pi,\qquad
 0\le E_N(\omega)\le\kappa_\beta\,\chi_N(\omega).
 \tag{PLF10}
\]
The last estimate is pointwise on every original record and includes all permitted parent shapes. No probability of a typical leaf configuration is assumed.

For \(1\le k<K_\Pi\), define the unnormalized count fluxes
\(b_k^\nu=\int_{\{M=k\}}B_N\,d\nu_N\),
\(d_{k+1}^\nu=\int_{\{M=k+1\}}D_N\,d\nu_N\), and similarly
\(b_k^q,d_{k+1}^q\) with the whole \(Q_p\). Let
\(e_k^q=\int_{\{M=k\}}E_N\,dQ_p\).
Pairing each insertion with its unique reverse deletion in PLF7 gives
\[
 \boxed{\quad
 b_k^\nu=d_{k+1}^\nu,\qquad
 d_{k+1}^q=b_k^q+e_k^q,\qquad
 0\le\sum_k e_k^q\le\kappa_\beta Q_p(\chi_N=1)\le\kappa_\beta .
 \quad}
 \tag{PLF11}
\]
Indeed \(\nu_N(\omega)a_Nb=\nu_N(\omega^{wz})a_N\), whereas
\(\mathsf Q(\omega^{wz})a_N=\mathsf Q(\omega)a_Nb(1+d_w)\).
No division by \(m_N\), a dense plane mass, a count probability, or a gate-success probability occurs in this proof.

For any function \(\varphi\) on the full finite count alphabet, write
\(\Delta^+\varphi(k)=\varphi(k+1)-\varphi(k)\) and
\(\Delta^-\varphi(k)=\varphi(k-1)-\varphi(k)\), using them only where the corresponding rate is nonzero. Equivalently,
\[
 \begin{split}
 \int [B_N\Delta^+\varphi(M)+D_N\Delta^-\varphi(M)]\,d\nu_N&=0,\\
 \mathbb E_{Q_p}[B_N\Delta^+\varphi(M)+D_N\Delta^-\varphi(M)]
    &=-\mathbb E_{Q_p}[E_N\Delta^+\varphi(M)] .
 \end{split}
 \tag{PLF12}
\]
At count one there is no permitted deletion and at \(K_\Pi\) no insertion, so these identities have no missing endpoint terms. They include indicators of any original compact or overflow bin. For \(\varphi(k)=k\), the plane mean death-minus-birth flux is precisely \(\mathbb E_{Q_p}E_N\le\kappa_\beta\), while the bulk mean is zero.

The gate restriction matters. If \(\mathcal L_0\varphi\) denotes the same birth and unit-death expression without the two-end restriction, then original bulk incidence pairing instead yields
\[
 \int \chi_N\mathcal L_0\varphi\,dQ_{uv}
 =\sum_{\omega,w,z}\mathsf P(\omega)b(\omega,w,z)
       [\chi_N(\omega)-\chi_N(\omega^{wz})]
          \Delta^+\varphi(M(\omega)).
 \tag{PLF13}
\]
Only incidences adjacent to the finite retained family enter this right side. It is not asserted small. PLF11–12 use \(a_N\) and therefore have no dropped gate-boundary term. A test-sum restriction does not imply that these remaining moves connect or cover the retained records.

## 5. A paid original local log-likelihood cost

Define the nonnegative cost under the original unnormalized numerator,
\[
 \mathcal F_N=
 \int\nu_N(d\omega)\sum_{w,z}a_N(\omega,w,z)b(\omega,w,z)
        \log\frac{\lambda(\omega)}{\lambda(\omega^{wz})}.
 \tag{PLF14}
\]
Zero bulk atoms contribute zero. On every nonzero summand both original gate values are one and both likelihoods are positive. The ratio is therefore also the ratio of the two gated refined densities \(d\nu_N/dQ_p\). No infinite logarithm is formed at a discarded record.

Using PLF8, \(\log(1+x)\le x\) and PLF10 gives the actual payment
\[
 \boxed{\quad
 0\le\mathcal F_N
   =\int\nu_N(d\omega)\sum_{w,z}a_N b\log(1+d_w)
   \le\int E_N\,d\nu_N
   \le\kappa_\beta m_N
   \le\kappa_\beta .
 \quad}
 \tag{PLF15}
\]
This bound sums over every retained original component and every permitted occupied-leaf incidence, with the actual exterior ratio \(b\). It is not a graph-uniform comparison substituted for an original expectation. No sampled profile coefficient is bounded away from zero, and no original source prior is changed.

The argument holds for every finite \(N\), without an integer-current cap. In particular, after constructing the original critical law at fixed \(R,L\), take PS's deterministic \(N_R\asymp R^4\). On a stipulated collapse branch with its same \(J_R=\log(1/\delta_R)\to\infty\),
\[
               \mathcal F_{N_R}/J_R\longrightarrow0
                     \quad\text{at each fixed }L .
 \tag{PLF16}
\]
This is a sublogarithmic payment for PLF14 only. It is not a sublogarithmic bound on the count or within-bin KL.

## 6. What remains after true count averaging

Count averaging preserves a bounded elementary source correction. Its remaining conditional geometry terms can be displayed exactly. Let
\[
 \begin{array}{ll}
 \overline B^\nu_k=b_k^\nu/\mu_N(k),&
 \overline D^\nu_k=d_k^\nu/\mu_N(k),\\
 \overline B^q_k=\mathbb E_{Q_p}[B_N\mid M=k],&
 \overline D^q_k=\mathbb E_{Q_p}[D_N\mid M=k],\qquad
 \overline E^q_k=\mathbb E_{Q_p}[E_N\mid M=k].
 \end{array}
 \tag{PLF17}
\]
The first row is used only when \(\mu_N(k)>0\); these conditional means do not renormalize any outer measure. The second row uses the full original \(Q_p\), including records where the rates vanish. It is not a dense- or box-conditioned reference.

For each \(k\) with \(b_k^\nu>0\), both adjacent numerator masses and every denominator below are positive. Dividing the two *already proved* flux identities gives
\[
 \boxed{\quad
 \frac{\ell_N(k+1)}{\ell_N(k)}
 =\frac{\overline B^\nu_k\,\overline D^q_{k+1}}
        {\overline D^\nu_{k+1}
           (\overline B^q_k+\overline E^q_k)},
 \qquad
 \ell_N(k)=\frac{\mu_N(k)}{q_k}.
 \quad}
 \tag{PLF18}
\]
Thus the elementary source-mark factor has a bounded actual incidence cost, but the original conditional geometry remains on both sides of PLF18. Positive neighboring count masses alone do not imply \(b_k^\nu>0\): the occupied positive-edge graph may have no eligible leaf move after the original two-end gate is applied.

There is a useful elementary bound even after this projection. PLF5 gives \(d_w\le2r+1\), and hence \(E_N\le(2r+1)B_N\) on every record. Integrating with the same original plane weights proves
\[
 0\le e_k^q\le(2r+1)b_k^q,\qquad
 0\le\frac{\overline E^q_k}{\overline B^q_k}
       =\frac{e_k^q}{b_k^q}\le2r+1
           \quad\text{when }b_k^q>0 .
 \tag{PLF19}
\]
Let \(I_N=\{1\le k<K_\Pi:b_k^\nu>0\}\). The elementary plane-mark contribution in the logarithm of PLF18 is therefore paid with the original count weights:
\[
 \boxed{\quad
 \mathcal G_N:=
   \sum_{k\in I_N}\mu_N(k)
        \log\!\left(1+\frac{e_k^q}{b_k^q}\right),
 \qquad
 0\le\mathcal G_N\le m_N\log(2r+2).
 \quad}
 \tag{PLF20}
\]
There is no division by the mass of \(I_N\). On the same collapse branch, \(\mathcal G_{N_R}/J_R\to0\) as well. This count cost is proved directly by PLF19; it is not obtained by identifying the differently weighted averages in PLF14 and PLF20.

More explicitly, summing the logarithm of PLF18 with \(\mu_N(k)\) over \(I_N\) gives the finite exact identity
\[
 \sum_{k\in I_N}\mu_N(k)\log\frac{\ell_N(k+1)}{\ell_N(k)}
 =\sum_{k\in I_N}\mu_N(k)
   \left[\log\frac{\overline B^\nu_k}{\overline B^q_k}
         -\log\frac{\overline D^\nu_{k+1}}{\overline D^q_{k+1}}\right]
       -\mathcal G_N .
\]
The two conditional geometry logarithms on the right have not been paid. Nor has the cost of count sectors not linked by these incidences, or accumulation over many adjacent counts inside a bin. The mean bound on \(\sum_ke_k^q\) and the elementary factor bound PLF19 do not supply these missing controls. FC's common-count mixing obstruction and SM's retained conditional covariance warn against replacing these source-dependent conditional means by equal geometry rates.

The surviving target is still, for the same bins and the same q,
\[
 \mathcal R(\mu_N)=
 \sum_{\substack{B:\mu_N(B)>0\\k\in B:\mu_N(k)>0}}
       \mu_N(k)\log\frac{\ell_N(k)}{\mu_N(B)/q_B},
 \qquad
 \mathcal R(\mu_{N_R})=o(J_R)\ \text{remains unproved}.
 \tag{PLF21}
\]
No inequality bounding PLF21 by \(\mathcal F_N\) or \(\mathcal G_N\) has been established. A useful continuation would need an original-law estimate of the conditional rate ratios and of the count sectors not linked by these incidences, or a justified entropy inequality for this precise restricted test operator. This manuscript supplies none of those missing estimates and no lower bound on actual fine-count KL.

## 7. Passage, novelty and source boundaries

At fixed \(R,L,N\), first take genuine finite outer boxes containing the source supports and the full collar of every record used in the finite test sums. PLF2–8 hold with their actual finite-volume source normalizers. Each fixed record and the bounded local partition observable then pass to the prescribed critical free state. For finite N there are only finitely many relevant vertex and positive-edge sets; integer magnitudes were already summed without truncation. The reverse incidences in PLF13 adjacent to this family are also finite. Hence all displayed equalities and finite expectations pass by finite summation, with no entropy-continuity assumption.

The plane count probabilities in PLF17–21 are nevertheless those of the whole critical \(Q_p\); they are not obtained by discarding its outside records. The exact conditional-rate identity is proved directly in that constructed law. Only afterwards is the deterministic PS cutoff chosen, followed by the original selected \(R\) limit at fixed L and then L last. No outer volume is tied to \(N_R\), R or L, and no new all-real-radius conclusion is claimed.

The leaf parity factors themselves are old CS9. SV4–6 already supply the positive-edge refinement and its full original exterior factor. The new deduction is PLF7–20: pair the actual original leaf incidences, retain their exterior ratio and both original gates, pay the summed ordered-mark defect by the exact plane row sums, and obtain the original count fluxes together with bounded record and elementary count source costs. It is not a new connected-support color-count identity.

SM's endpoint move keeps a common support and has its own common-hit and path-length costs; this calculation changes a complete record by a plane leaf and moves neither bulk endpoint. RG's count-filtered half-record gluing obstruction supplies no positive kernel used here. RL and PS already pay reference, mixture and truncation allowances; those are not repackaged as new payments. SV's order-R lower bound concerns its specified inverse-potential upper-majorant budget, not PLF14 or the actual count KL. The present constant cost does not contradict that result.

The accompanying [author-source-ledger.json](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/original-plane-leaf-flux-and-bounded-source-cost.json) identifies every adopted source and complete review, exact bytes and fixed refs, and separates this author's fresh complete readings from reused personal complete readings. The principal imports are PS for the exact target and order; SV and LM for the original positive-edge/component law; CS for the already known leaf factor and multiplicity conventions; LB/CB for the original gate and bins. FC, SM, RG and RL are de-duplication and scope inputs. Their complete corresponding reviews were read at the ledger's stated times; no review vote is inherited as a review of this candidate. No new primary-paper audit or mathematical program is claimed.

The author wrote only this new scratch work and its own provenance records. All earlier author files, reviews, acceptance records, canonical and peer files remain unchanged. Root contributed the task scope only. No unfinished colleague draft, AGENTS2, Forum, mathematical code or received helper was opened or executed. This result does not close PS16, any original NS/P60 remainder, or any O1–O5 obligation.
