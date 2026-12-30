# Large native boundary potential does not force a prediction floor on finite trees

2026-10-08 UTC. Unit Ising 3.3.2. Author-side finite calibration by occupied_proof_review with substantive input from the coordinating investigator. The investigator developed the simultaneous boundary-potential, adaptive-capacity and full-prediction comparison below; the coordinator independently supplied the exact tree innovation calculation and the MRCA-depth formula, which are incorporated and rederived here. No independent review of this new comparison is claimed. The canonical links the [complete nonauthor review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-tree-potential-information-calibration.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The complete binary-tree, leaf-source example at tanh(beta)^2=1/2 is already in this unit's NT18--NT20. Its bounded native leaf mass and diverging augmented leaf mass are old inputs, explicitly reconstructed below. The present calculation adds an exact comparison of the OLD unit2 accessible-boundary potential, the OLD positive boundary capacity, and the best full nonlinear prediction of the unchanged source from the original native component. It is not a new critical-lattice obstruction or a new native-mass theorem.

## 1. Original finite law and the four quantities being compared

Fix an integer b>=2 and an integer L>=1. Let H_L be the complete rooted b-ary tree of depth L. Its N=b^L leaves form I_L. Every present edge has the same finite positive coupling beta, with t=tanh(beta)=b^{-1/2}. Put c=(b-1)/b. The source is f=1 on I_L and zero elsewhere. Write X=sum_{u in I_L} sigma_u for the zero-field free Ising source observable, and define
\[
 \chi=1+cL,\qquad F_v=\langle X\sigma_v\rangle,\qquad V=\langle X^2\rangle=N\chi .
 \tag{TB1}
\]
The symbol chi here is the LEAF source potential. It is not being identified with the centered box susceptibility of the critical cubic model.

The original native experiment chooses ordered physical marks (a,b') in I_L with probability G(a,b')/V, then samples a current with source boundary a triangle b'. Let S be the marked component of its odd-edge support, with the physical root retained on a=b'. The prime on b' distinguishes this mark from the branching integer b. This is one sourced current. An independent vacuum current will be used only when explicitly discussing its corresponding augmentation; it is not added to the native observation.

For a deterministic native set S, sample a fresh zero-field spin field on H_L, independent of the current record. Its full hard prediction energy is
\[
 \mathscr P(S)=
 E_\sigma\!\left[\left(E_\sigma[X\mid\sigma_S]\right)^2\right],
 \qquad J_{\rm nat}(0)=E_{\rm native}\mathscr P(S).
 \tag{TB2}
\]
The current marks and integer counts are independent of this fresh spin field. Retaining them with S therefore does not create additional spin observations.

Set D=H_L\setminus S and use the inherited free covariance G_D, extended by zero across missing vertices. The accessible-boundary potential of unit2 is
\[
 \mathscr J(S)=\sum_{u\in I_L\setminus S}
 \sum_{\substack{x\in D,\ y\in S\\x\sim y}}
       t\,G_D(u,x)G_{H_L}(u,y).
 \tag{TB3}
\]
Its summands for u in S are set to zero. This notation distinguishes the CURRENT boundary potential from the SPIN prediction energy in TB2.

For Gamma_S={x in D:x adjacent to S}, retain the original restricted source and put F_D(x)=sum_{u in I_L\cap D}G_D(x,u). The positive boundary capacity of the unit2 boundary-interaction theorem and the positive native spin capacity are, respectively,
\[
 \begin{split}
 \mathscr C_D(S)&=\sup_{\substack{a\ge0,\ {\rm supp}\,a\subseteq\Gamma_S\\a\ne0}}
       \frac{(a\cdot F_D)^2}{a^{\mathsf T}G_Da},\\
 \mathscr C^+_{\rm nat}(S)&=\sup_{\substack{d\ge0,\ {\rm supp}\,d\subseteq S\\d\ne0}}
       \frac{(d\cdot F)^2}{d^{\mathsf T}G_{H_L}d}.
 \end{split}
 \tag{TB4}
\]
An empty boundary capacity is zero. These are different kernels on different observed sets; no replacement of G_D by G_H is made.

## 2. Tree correlations and the original distribution of the native path

On a tree, the zero-field spin field can be constructed from an independent fair root sign and independent edge signs with mean t. Therefore G(x,y)=t^{dist(x,y)}. A vertex v at depth j has b^{L-j} descendant source leaves, whose contribution to F_v is b^{(L-j)/2}. Each of its j ancestors contributes c times that same amount through its other child subtrees. Consequently
\[
 F_v=b^{(L-j)/2}(1+cj).
 \tag{TB5}
\]
For a leaf this is chi. Summing over leaves gives TB1.

A tree has no nonempty even parity subgraph. Thus the first current's odd support is exactly the unique a--b' path when the marks differ and is empty when they agree. The marked native component S is that path, or the singleton {a}. Integer even padding on other edges does not change this native set.

For distinct marks let k be the depth of their most recent common ancestor, and let h=L-k, so 0<=k<=L-1 and h>=1. Fixing a, there are (b-1)b^{L-k-1}=c b^h possible b' with this k. Each has G(a,b')=b^{-h}. The original endpoint law therefore gives exactly
\[
 P_{\rm native}(k=j)=\frac c\chi\quad(0\le j<L),
 \qquad P_{\rm native}(a=b')=\frac1\chi .
 \tag{TB6}
\]
No fourth-defect conditioning, surviving-domain source bias or uniform-endpoint substitution has been used.

The old NT18--NT19 calibration follows immediately:
\[
 |S\cap I_L|=2-1_{\{a=b'\}},\qquad
 E_{\rm native}|S\cap I_L|=2-\frac1\chi,\qquad
 E_{Q_f^{\rm aug}}|K\cap I_L|=\chi .
 \tag{TB7}
\]
Here Q_f^{aug} uses the same original source-pair mixture and one independent vacuum current. The last equality is the old exact augmented visit identity sum_u F_u^2/V. It is recalled for provenance, not claimed as a new contribution.

## 3. Exact boundary potential and its original-law positive quantile

Every component of D meets the connected path S at exactly one edge, unless it is empty. For u in such a component, only that edge (x,y) contributes to TB3: all other G_D(u,x') vanish. Tree paths give t G_D(u,x)=G_H(u,y), where y is the closest vertex of S. Thus
\[
 J_u(S)=G_H(u,\pi_Su)^2\quad(u\notin S).
 \tag{TB8}
\]
This example has NO multiple-crossing overcount for an individual root.

There is also a direct actual-current interpretation. Conditional on the first odd path, both currents are even on every edge outside it. Their union occupies those edges independently with probability t^2. The odd path itself is forced occupied. Hence the conditional probability that an outside leaf joins its corresponding augmented component is exactly TB8. The even-current multiplicities have been integrated, not truncated. This verifies directly, in this finite model, the original exterior law behind the unit2 boundary-potential formula.

For distinct endpoints, the two arms contain 2(h-1) internal nonancestor path vertices. Each has side child subtrees contributing c to the sum of squared distances in TB8. The most recent common ancestor has b-2 off-path child subtrees, contributing (b-2)/b. Its k strict ancestors contribute c sum_{r=1}^k b^{-r}=b^{-1}(1-b^{-k}). For repeated endpoints, all other leaves contribute c sum_{r=1}^L b^{-r}. It follows that
\[
 \begin{split}
 \mathscr J(S)&=2ch-c-b^{-(k+1)}
       &&\text{if }a\ne b',\\
 \mathscr J(\{a\})&=b^{-1}(1-b^{-L})
       &&\text{if }a=b'.
 \end{split}
 \tag{TB9}
\]
The boundary case L=1,b=2 with distinct marks has D empty and gives zero, as it should.

Averaging TB9 with TB6, or subtracting the exact native leaf occupation in TB7 from the conditional augmentation identity, gives
\[
 E_{\rm native}\mathscr J(S)=\chi-2+\chi^{-1}
       =\frac{(\chi-1)^2}{\chi}.
 \tag{TB10}
\]
For chi>=4, the distinct-mark event k<=floor(L/2) has probability at least (chi-1)/(2chi)>=3/8. On this event h>=L/2 and TB9 gives mathscr J>=cL-1=chi-2>=chi/2. Thus
\[
 P_{\rm native}\{\mathscr J(S)\ge\chi/2\}\ge3/8
 \quad(\chi\ge4),\qquad 0\le\mathscr J(S)\le2\chi.
 \tag{TB11}
\]
These are simultaneous, explicit statements in the same original native law. They are not lower bounds imported from a different current experiment.

## 4. Exact full nonlinear prediction: positive linear prediction already attains it

Because S is a connected subtree, each component of H_L\setminus S attaches at a unique path vertex. The Markov property and the independent edge-sign construction imply
E[sigma_u|sigma_S]=t^{dist(u,S)}sigma_{\pi_Su} for u outside S. The formula is sigma_u on S. Therefore E[X|sigma_S] is a linear combination of the spins on S with NONNEGATIVE coefficients. It is the full conditional expectation, not an ansatz. In particular
\[
 \mathscr P(S)=\mathscr C^+_{\rm nat}(S).
 \tag{TB12}
\]
Indeed the conditional expectation is itself an admissible nonnegative spin combination, and its covariance with X equals its own variance. Conversely every linear trial is bounded by the full conditional-expectation projection. Arbitrary nonlinear functions of the observed spins cannot improve that projection.

For distinct marks, orient the path from its most recent common ancestor at depth k. The ancestor spin has variance one. At any later path vertex v at depth j, define the innovation epsilon_v=sigma_v-t sigma_parent. The innovations are mutually orthogonal, orthogonal to the ancestor spin, and each has variance 1-t^2=c. These statements follow by conditional expectation along either arm and by independence of the two arms given the ancestor sign.

TB5 gives Cov(X,epsilon_v)=c b^{(L-j)/2}. The ancestor covariance is F_k=b^{h/2}(1+ck). Squaring and dividing by the innovation variances, with TWO arms for every j=k+1,...,L, gives
\[
 \begin{split}
 \mathscr P(S)
 &=b^h(1+ck)^2+2c\sum_{j=k+1}^L b^{L-j}\\
 &=b^h\left[(1+ck)^2+\frac2b(1-b^{-h})\right]
       &&(a\ne b'),\\
 \mathscr P(\{a\})&=\chi^2&&(a=b').
 \end{split}
 \tag{TB13}
\]
The first line also verifies the coefficient 2/b and the physical repeated-mark branch separately.

Combining TB6 and TB13 yields the exact normalized mean
\[
 \frac{J_{\rm nat}(0)}V
 =\frac1N+\frac c{\chi^2}
     \sum_{k=0}^{L-1}b^{-k}\left[(1+ck)^2+\frac2b\right]
       -\frac{2cL}{bN\chi^2}.
 \tag{TB14}
\]
The elementary geometric sums sum r^k=1/(1-r), sum k r^k=r/(1-r)^2 and sum k^2r^k=r(1+r)/(1-r)^3, with r=1/b and c=1-r, give
\[
 \lim_{L\to\infty}\chi^2\frac{J_{\rm nat}(0)}V
       =1+\frac5b+\frac1{b^2}.
 \tag{TB15}
\]
In particular this limit is 15/4 for b=2.

The failure is not carried solely by rare bad records. For distinct marks, TB13/V is at most
chi^{-1} sup_{k>=0} b^{-k}[(1+ck)^2+2/b]. For repeated marks it is chi/N, and sup_{L>=1}chi^2/b^L is finite. Consequently there is a finite C_b such that mathscr P(S)/V<=C_b/chi on EVERY native record. Thus the positive-probability potential event in TB11 still has vanishing normalized optimal prediction.

## 5. The old deleted-boundary capacity also vanishes in relative mean

There is exactly one boundary vertex of D in each nonempty component of D. Distinct boundary vertices therefore have zero G_D covariance, while diagonal entries are one. Optimization in TB4 is explicit:
mathscr C_D=sum_{x in Gamma_S}F_D(x)^2, attained by the nonnegative coefficient vector F_D|Gamma_S when it is nonzero.

For distinct marks, the side components on the two arms contribute 2(b^{h-1}-1); the other child components at the common ancestor contribute (b-2)b^{h-1}. If k>0, the one upward component contributes b c^2 k^2 b^h. This last formula follows because its coefficient in the conditional mean at the common ancestor is c k b^{h/2}, equal to t F_D at that component's boundary vertex. It is zero when k=0. For a repeated leaf, the single boundary potential is F_D=(chi-1)/t. Hence
\[
 \begin{split}
 \mathscr C_D(S)&=b^h(1+b c^2k^2)-2&&(a\ne b'),\\
 \mathscr C_D(\{a\})&=b(\chi-1)^2&&(a=b').
 \end{split}
 \tag{TB16}
\]
All formulas include an empty D and zero remaining source without a division by zero.

Its normalized original-law mean and limit are
\[
 \begin{split}
 \frac{E_{\rm native}\mathscr C_D}{V}
 &=\frac{b(\chi-1)^2-2cL}{N\chi^2}
       +\frac c{\chi^2}\sum_{k=0}^{L-1}b^{-k}(1+b c^2k^2),\\
 \lim_{L\to\infty}\chi^2
       \frac{E_{\rm native}\mathscr C_D}{V}
 &=2+\frac1b .
 \end{split}
 \tag{TB17}
\]
On this tree one also has mathscr P(S)>=t^2 mathscr C_D(S): each outside component contributes the nonnegative coefficient t F_D at its attachment spin, and all spin covariances on S are nonnegative. The source spins already in S add further nonnegative terms. This verifies compatibility with a boundary-to-prediction comparison in this special case. It does NOT disprove or prove any corresponding deterministic comparison on arbitrary ferromagnetic graphs.

The point of TB17 is different: even exact optimization of the old positive boundary quotient does not turn the positive mean and quantile in TB10--TB11 into a constant fraction of V in this family. The missing denominator/energy budget is real.

## 6. What is ruled out, and what is not

There is no universal implication, over finite bounded-degree zero-field ferromagnetic graphs with arbitrary nonnegative sources, from a same-law boundary-potential mean of order chi or its fixed chi-level positive quantile to a positive lower bound for J_nat(0)/V. The b=2 family already has maximum degree three, one fixed finite coupling, the exact original native source mixture, and no per-root accessible-edge overcount. Its strongest nonlinear predictor equals its positive-cone predictor and nevertheless has relative mean asymptotic to (15/4)/chi^2. Adaptive positive coefficients cannot evade an upper bound on the full nonlinear projection itself.

This is a scope diagnostic for a proposed general inference. It is NOT a counterexample to any statement whose hypotheses include the prescribed critical cubic state and a fixed Euclidean Schwartz source. These trees have exponentially many vertices in their depth, a leaf-only source, and a different fixed coupling. Their chi is a leaf susceptibility. The earlier NT20 forest estimate specifically prevents transporting the same divergent augmented-mass mechanism to degree-at-most-six forests with all couplings at most the cubic critical coupling. No stochastic domination of random cubic supports by this deterministic tree model is available or used.

The unit2 boundary-interaction theorem already contains record-adaptive positive boundary charges, and mixed-current-contact already permits record-measurable nonnegative contact weights chosen before the exterior current is drawn. Their actual kernels and normalizers cannot be replaced by a native hard-pinning experiment. The peer331 NB mean/bubble theorem already contains the source-preserving deterministic-observer-to-capacity contraction. Neither its mean-square estimate nor GN's persistence of an already positive initial gain is a new theorem of this note.

A stronger original critical lower bound may still follow from a cubic-specific control of the actual boundary-energy quotient, a native positive-capacity event, or a suitable nonlinear statistic. The present finite calculation does not supply it. In particular it does not rule out the utility of the domain-potential quantile when supplemented by genuinely new spatial or energy information.

## 7. Exact sources and actual reading boundary

The following source comparison was conducted at actual main pin 859a3c951396457ab5c9139b4f4fe0d29161fcdc. Unit2 paths below have prefix research/critical-3d-ising-conformal-limit-2/msg/. Peer331 paths have prefix research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/. Exact content hashes, not the units' labels or review verdicts, identify the adopted statements.

| Source | Actual Git blob | UTF-8 B / literal LF | SHA-256 | Actual reading used here |
| --- | --- | --- | --- | --- |
| unit2 native-domain-potential.md | eb473d130546c496df8bacb2c8ccfed45e88476e | 14666 / 366 | e7f7748458c50c5b90e4a89d1d1c6b1fbec8c58db1ac5349687b66cd08ec6123 | Entire main freshly read in the immediately preceding GN/capacity intake; current-pin fetch is byte-identical, not a claimed second fresh full read |
| unit2 native-domain-potential-review.md | d95d8e860a66897e6a878182b2fb6ef36435f62e | 6660 / 102 | cad7b489718b2c1df7d16cee80a76a2062e7325aff20661d42003884e07d56b7 | Entire review freshly read in that preceding intake; current-pin refetch verified identical; no borrowing of its deeper source reading |
| unit2 native-boundary-interaction.md | ab4210d3928a979c96f6174f0ededa88b94774b9 | 19247 / 482 | 34c37aae2d253c5a1a7801610833fb25257740e3da87508a2339e141e41c5d61 | Entire main freshly read and its finite source transfer, positive capacity and power-law scope reconstructed |
| unit2 native-boundary-interaction-review.md | 79d168666042595b9e526080d880684a4eee8b59 | 12006 / 218 | c3c780fa17827ad20bd7949f2a0922deb298fff24a075bb37ebec27d10779f37 | Entire review freshly read |
| unit2 mixed-current-contact.md | 3d3d78e0292c020fef2e77a063e6c2e2f2015a7e | 14112 / 343 | 5b7452dbcac64739efcbe956a1e01ccd6523f8ae322ecf4ca490aabecba23ff1 | Entire main freshly read, including the mixed-domain sign law and record-adaptive contact bounds |
| unit2 mixed-current-contact-review.md | 29f9824c603b8f29f10b80f8d7d7bec256d35adb | 9050 / 136 | 8087e061a40508310404f4e80c8f2153261ae3e107909453b857cfabde7e3448 | Entire review freshly read |
| unit2 native-augmented-collision.md | 2054dd3117b45bc616415c53e01df5fb7f92c416 | 17077 / 368 | f85d153fc9622c73d73d17e35b404aa174f3ecf817cd85b04b685847df0818f6 | Entire main freshly read; its stronger old mass and boundary certificates retained as existing results |
| unit2 native-augmented-collision-review.md | a9eca392f58a6ee406c7b53e5e84b0dc76cb2ebf | 9648 / 109 | c255098f09939ef2947306eb502b5e6a8f359b9f3d05deb7ef3cd38314358764 | Entire review freshly read |
| unit2 native-hole-adoption-review.md | 83506651a62488df3758f683333d27d3b926173e | 8255 / 71 | a5f8f4fc48d9423069e42b8995c64dacc4f98c9b6de09a2d0909013a9158cf91 | Entire adoption review freshly read; its peer main and checker were not reread or rerun for this note |
| peer331 native-mean-bubble-bridge.md | f0797b11651fb04ea370486565a62f087bd3ea19 | 12758 / 307 | 2666e3efcc6ec5f020ce95a26d53697ad1b32e8e24cfdd303c2f047d97a932d3 | Entire main freshly read in preceding intake; current-pin exact refetch unchanged |
| own NT canonical | 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 | 26488 / 255 | 36e8995c65b361241a4d6db18e98ffc9e1712a75f4f1ed8cd8a80b8421e8210e | Retained earlier complete nonauthor NT/LC review; Section 7, lines 195--233 freshly reread here |

NT's exact own path is [work/native-thermal-response-and-even-remainder.md](https://github.com/TheorySwampland/ising-model/blob/e87484bac0ec99b5c2d19e7c5beff3a3bcb2e15f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-thermal-response-and-even-remainder.md). This task fetched that path at its actual research publication e87484bac0ec99b5c2d19e7c5beff3a3bcb2e15f and at the current comparison pin; both exact bodies equal the retained canonical object in the table. The coordinating investigator previously reported full publication readback, followed by handoff db2ca936bd1c4db06ae130e504f8628938e8a9a6. This note does not claim to have independently reread that entire publication batch.

The current peer331 single-stop-prediction-budget.md, actual 53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5,19713B/278LF,SHA-256 b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9, was freshly read in full for scope comparison. Its exact one-pair augmented stopping identity and positive-cone active-port certificate are not substituted for the native S in this note. The new exchangeable-source-shadow-bound, ns-sequential-stopping-retention and review-p21-stopping-interfaces texts were fetched, but not read or adopted here. No proof is imported from their names or from a fetched diff. The newest peer333 local-thermal-and-vacancy-response text was not read for this calculation.

The finite identities TB1--TB17 are proved explicitly here from the actual tree model. There was no enumeration, simulation, fitted asymptotic, new numerical test or external theorem lookup. The investigators are contributors to this note and cannot supply its nonauthor review. Existing NT, ND and every other frozen manuscript remain unchanged. This draft is memory-only; no repository path, other unit, remote object, commit, ref or Forum was written while preparing it. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as c1a46a468a20f9f96c4ef10c03df72afc7503fdc and fully read back at 2026-10-08 15:27:03 UTC. Its separately actual complete raw-review prefix is 2c392b9a637e7b2b4ef660a8550f4e156a37f397, 31301 B /147 LF, SHA-256 8c9772bc2d09520a1e78da80c6a3013b5c756e15dfddb1ab7cf7409db7603254, read back at 2026-10-08 15:47:07 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
