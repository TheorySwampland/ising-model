# Boundary covariance mass across finite cuts of the actual root hole

Ising 3.3.1; FCB-v1 author candidate, 2026-10-12 UTC. Sole new-proof author: `/root/peer_audit_c`. Root assigned the unpaid NB10 interface and the unchanged-law scope, but supplied no formula or proof step below. This candidate has no independent noncontributor verdict. It does not modify the frozen NB manuscript or its completed review.

The new result is a lower bound for the actual fixed-cut far boundary-pair integral by a weighted product of two explicit, original-temperature boundary covariance quantities on cut-deleted domains. The finite-cut closing likelihood is paid in the true conditional exterior law. A direct same-color version gives a sufficient lower bound for the original full-pool mixed response. No positive lower bound for the resulting actual weighted covariance product is proved. The original non-Gaussian conformal-limit obligations remain OPEN.

## 1. The experiment and the quantity left by NB

Keep BCR1–5 exactly, in the prescribed infinite-volume free zero-field nearest-neighbor critical Ising state on Z^3. At each fixed real Gaussian scale R>=1, let
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 \lambda_R=(G*w_R)(0),\quad V_R=\mu(M_{w_R}^2),\quad
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R.
 \tag{FC1}
\]
The original law P_R draws two independent ordered pairs (a,b) and (x,y) from this same prior, with the original sourced-plus-vacuum integer currents of sources (a triangle b, empty). Physical coincident labels are retained. K is the entire finite raw union component of a, including its marked-singleton convention. It contains b. The full conditioning field retains K, both internal integer arrays, every double-zero boundary answer and all four original marks. By BCR5, the exterior H_K is genuinely double vacuum only after this complete conditioning.

The original NS ordinary completion, proper exclusion, queried magnitudes, true answered decrements, cap, guard, late and retained masks are unchanged. Use only BCR3's j=j^chi or j^min, with its already permitted restrictions and 0<=j<=B. In particular, j^chi=sum d_k gamma_k chi_k and j^min=sum d_k gamma_k chi_k omega_k retain their original answered losses and integrated prefix rates; they are not an arbitrary replacement mask. Set
\[
 Z_\Lambda=j\frac{W_E}{\lambda_R}
 1_{\{W_E\le\Lambda\lambda_R\}},\qquad 0<\Lambda\le\infty.
 \tag{FC2}
\]
This is unnormalized and measurable in the complete root field. No target prior, current source, source normalizer or pool is changed below. All comparison laws occur only inside the conditional physical exterior integral.

Write B_H for the actual joint colored-graph exterior law obtained from two vacuum currents and their original completion. Equivalently, by CFK, draw independent original-temperature spins sigma,tau on H; on an edge where both spins are aligned, open a coin with parameter 1-exp(-4J). Here J=beta_c in the critical application. Given (q=sigma tau,Omega), the first-spin signs are independent fair signs on the complete Omega components. The root attachment parameter remains p_1=1-exp(-2 beta_c), and the original parity-padding parameter remains p_D=tanh^2 beta_c.

Let A(K)=partial_out K, and let D_partial be the finite collection of complete exterior Omega components meeting A(K). For an integer r>=0 set K^{+r}=K+([-r,r]^3 intersect Z^3), and put
\[
 f_{K,r}(z)=w_R(z)1_{\{z\notin K^{+r}\}},\qquad
 b_D=\sum_{z\in D}f_{K,r}(z).
 \tag{FC3}
\]
Thus b_D uses only the remote part of the original analytical source. It does not change either original prior. If b_D>0, the whole component D leaves K^{+r}; b_D<=W_D. For t>=0 define
\[
 \widetilde{\mathcal U}_R^\Lambda(t;r)=
 E_{P_R}\!\left[\frac{Z_\Lambda}{V_R}
 E_{B_{H_K}^{\Omega}}
 \sum_{D<D'\in D_\partial}b_Db_{D'}
 1_{\{c_\Omega(D,D')\le t\}}\right].
 \tag{FC4}
\]
The cut c_Omega is exactly BCO8: the number of H_K edges across a finite union of complete exterior components separating the pair. It counts no edge to K. Pointwise,
\(\widetilde{\mathcal U}_R^\Lambda(t;r)\le
\mathcal U_{R,\mathrm{far}}^\Lambda(t;r)\le\mathcal U_R^\Lambda(t)\).
Section 5 pays the loss in FC4 using the existing NB moment budget.

## 2. Closing a finite geometric cut under the true exterior law

First let H be finite and free at constant J>0. Choose a finite vertex set S in H and write T=H minus S,
\[
 \Gamma=\partial_H S,\quad c=|\Gamma|,\quad
 H^\circ=H\setminus\Gamma=H[S]\sqcup H[T],\qquad
 A_\Gamma=E_{\mu_{H^\circ}}
 \exp\!\left(J\sum_{uv\in\Gamma}\sigma_u\sigma_v\right).
 \tag{FC5}
\]
The symbol Gamma denotes these comparison edges, not the queried-edge set of the original NS record. The ordinary spin law on H^circ is the product of the free laws on the two sides. Flipping sigma on the entire side S preserves this law and changes the sign of the finite sum in FC5. Consequently
\[
 1\le A_\Gamma
 =E_{\mu_{H^\circ}}\cosh\!\left(J\sum_\Gamma\sigma_u\sigma_v\right)
 \le\cosh(Jc).
 \tag{FC6}
\]

For every nonnegative measurable F(q,omega) on the graph without Gamma, the exact, unnormalized closed-cut identity is
\[
 E_{B_H}\!\left[1_{\{\Omega\cap\Gamma=\varnothing\}}F(q,\Omega)\right]
 =A_\Gamma^{-2}
 E_{B_{H^\circ}}\!\left[
 F(q,\Omega)e^{-2J N_=^\Gamma(q)}\right],\qquad
 N_=^\Gamma(q)=\#\{uv\in\Gamma:q_u=q_v\}.
 \tag{FC7}
\]
This is a subprobability identity, with no division by the probability of closing Gamma. It does not assert that the conditional closed-cut law equals B_(H^circ).

To verify FC7, first retain both spin configurations and every noncut coin. Their double-spin density relative to the cut-deleted law is exp(J sum_Gamma(sigma_u sigma_v+tau_u tau_v))/A_Gamma^2. The probability of a closed cut coin is exp(-4J) when both spin pairs align and one otherwise. Multiplication gives exp(-2J) when q_u=q_v, including the case where both spin pairs are antialigned, and gives one when q_u differs from q_v. These are exactly BCO4's closed-edge factors. They no longer depend on the first-spin signs after q is fixed. Integrating those signs and all noncut coins proves FC7.

If F depends only on omega, flip tau on the whole disconnected side S in B_(H^circ). This preserves omega, the measure and F, while changing the sign of sum_Gamma q_u q_v. Averaging the two equal integrals gives
\[
 E_{B_H}\!\left[1_{\{\Omega\cap\Gamma=\varnothing\}}F(\Omega)\right]
 =\frac{e^{-Jc}}{A_\Gamma^2}
 E_{B_{H^\circ}}\!\left[
 F(\Omega)\cosh\!\left(J\sum_\Gamma q_uq_v\right)\right]
 \ge k_J(c)E_{B_{H^\circ}}F(\Omega),
 \quad k_J(c)=\frac{e^{-Jc}}{\cosh^2(Jc)}.
 \tag{FC8}
\]
Only a global flip of an entire disconnected side is used. Colors of different components within a side are not assumed independent. The function k_J is decreasing, and k_J(0)=1.

The same statements hold on the actual fixed critical hole H=Z^3 minus K with finite S. Then T is another fixed finite-hole graph. In FC5 the normalizer is the expectation of a bounded finite-edge spin tilt, not an infinite partition-function quotient. Fixed free exhaustions, the finite-cut local construction and the complete-component passage in BCR section 9 give FC7–8. Section 6 supplies the order when K is random.

## 3. A boundary covariance lower bound for one-sided connection mass

For either side L=S or T, let A_L=A(K) intersect L. This is finite. Let G_L be the original-temperature, zero-field free spin covariance on that actual induced side, and let f be any nonnegative summable source on L. Define the exact one-sided boundary-hit mass
\[
 T_L(A_L;f)=
 \sum_{z\in L}f_z
 P_{B_L}(C_\Omega(z)\cap A_L\ne\varnothing).
 \tag{FC9}
\]
This is an annealed one-arm quantity in the correct colored graph. It is not an ordinary FK union probability imported by name. Its lower bound below uses only ordinary spin two-point functions on L.

If A_L is nonempty, let G_L[A_L,A_L] be its covariance matrix, write g_(z,A_L)=(G_L(z,u))_(u in A_L), and put
\[
 \begin{split}
 h_{L,A_L}(z)
 &=g_{z,A_L}\,G_L[A_L,A_L]^{-1}g_{A_L,z}\\
 &=\sup_{a\in\mathbb R^{A_L},\ a\ne0}
 \frac{(\sum_{u\in A_L}a_uG_L(z,u))^2}
 {\sum_{u,v\in A_L}a_ua_vG_L(u,v)},\\
 C_L(A_L;f)&=\sum_{z\in L}f_z h_{L,A_L}(z).
 \end{split}
 \tag{FC10}
\]
For an empty A_L define h=C=0. All couplings are finite and the degree is bounded, so every spin configuration on a fixed finite A_L has positive marginal probability. Its covariance matrix is therefore strictly positive definite. The definition can equivalently use the displayed supremum. These quantities are linear projection strengths of the individual spins onto the boundary-spin span; no Gaussian model for the spins is assumed.

For completeness, let H_z be the event that the complete component of z meets A_L, and let X_a=sum_(u in A_L) a_u sigma_u. By CFK's independent first-spin component signs,
\(E[\sigma_zX_a;H_z^c]=0\): on the complement the sign of the component of z is independent of every sign in X_a and is centered. Hence
\[
 \left(\sum_{u\in A_L}a_uG_L(z,u)\right)^2
 =\big(E[\sigma_zX_a1_{H_z}]\big)^2
 \le P(H_z)E X_a^2.
 \]
Take the supremum in FC10. This proves, including z in A_L and disconnected sectors,
\[
 0\le h_{L,A_L}(z)\le P(H_z)\le1,
 \qquad 0\le C_L(A_L;f)\le T_L(A_L;f)\le\sum_{z\in L}f_z.
 \tag{FC11}
\]
The coefficients a can have either sign; the Cauchy argument uses the nonnegative random variable X_a^2, so no sign assumption on covariance inverses is needed. Infinite source sums pass by Tonelli. In particular the entries in FC10 are those of S and T, not whole-lattice entries substituted using an unavailable lower domain comparison.

## 4. The original fixed-cut far lower bound and the direct response bound

Fix a complete K and any finite S subset H_K with |partial_(H_K) S|<=t. All choices in this paragraph are made in the conditional calculation, using the fixed geometry K; the observer receives none of them. Put T=H_K minus S and use f=f_(K,r) on each side.

On the event that Gamma is closed, every complete exterior component lies wholly in S or wholly in T. Thus S is a legal finite union in BCO8. Every cross-side pair of components that touches A(K) has cut at most c<=t. The product of the two remote boundary-hit masses is exactly its unordered cross-side sum; there is no factor two, since each cross pair has a unique S side. Under B_(H^circ) these two random masses are independent. FC8 therefore gives the conditional bounds
\[
 \begin{split}
 E_{B_{H_K}^{\Omega}}
 \sum_{D<D'\in D_\partial}b_Db_{D'}1_{\{c_\Omega(D,D')\le t\}}
 &\ge k_J(t)T_S(A_S;f)T_T(A_T;f)\\
 &\ge k_J(t)C_S(A_S;f)C_T(A_T;f).
 \end{split}
 \tag{FC12}
\]
In particular both complete components contributing on the right leave K^{+r}; using only b_D has not confused contact with whole-component containment.

There is also a direct color payment. On B_(H^circ), flipping every q in S preserves the two side graphs and exchanges same-color and different-color cross-pair sums. Therefore the expected same-color cross sum is exactly one half of T_S T_T. Applying FC7 with this colored nonnegative sum and the pointwise lower factor exp(-2Jc), then using FC6, gives
\[
 E_{B_{H_K}}
 \sum_{\substack{D<D'\in D_\partial\\q_D=q_{D'}}}b_Db_{D'}
 \ge a_J(t)T_ST_T
 \ge a_J(t)C_SC_T,
 \qquad a_J(t)=\frac{e^{-2Jt}}{2\cosh^2(Jt)}.
 \tag{FC13}
\]
Here only the contribution with Gamma closed was used on the left. The factor one half comes from a single independent side flip, not independent colors of all exterior components. Keeping the colored factor inside FC7 is necessary; FC8 alone is an uncolored comparison.

Define the following explicit quantity of the actual root geometry:
\[
 D_{R,t,r}(K)=\frac1{V_R}
 \sup_{\substack{S\subset H_K\ {\rm finite}\\|\partial_{H_K}S|\le t}}
 C_S(A(K)\cap S;f_{K,r})
 C_{H_K\setminus S}(A(K)\setminus S;f_{K,r}).
 \tag{FC14}
\]
The empty set gives value zero. The family of finite S is countable and each value is finite. For each fixed K the supremum is an ordinary number determined by the original-temperature covariances of these actual domains. No maximizing random cut is handed to a predictor. Taking the supremum in a pointwise conditional inequality is legitimate even when the supremum is not attained. Also D<=W_R^2/(4V_R), since the two sources have disjoint supports and each C is at most its source mass.

Multiply FC12–13 by the unchanged nonnegative Z_Lambda/V_R and disintegrate over the complete root data. The resulting original-law lower bounds are
\[
 \boxed{
 \mathcal U_{R,\mathrm{far}}^\Lambda(t;r)
 \ge\widetilde{\mathcal U}_R^\Lambda(t;r)
 \ge k_{\beta_c}(t)E_{P_R}[Z_\Lambda D_{R,t,r}(K)],
 \qquad
 \Xi_R^\Lambda\ge a_{\beta_c}(t)E_{P_R}[Z_\Lambda D_{R,t,r}(K)].
 }
 \tag{FC15}
\]
For the specified BCR3 selectors, its existing genuine-padding theorem and root-attachment comparison now give
\[
 \boxed{
 \mathcal J_R^\Lambda
 \ge p_D^2p_1^2a_{\beta_c}(t)
 E_{P_R}[Z_\Lambda D_{R,t,r}(K)].
 }
 \tag{FC16}
\]
All quantities here have the original normalizers. In particular J is BCR23's full-kernel mixed pool response divided by lambda_R V_R W_E and multiplied by the original j and pool gate. FC16 is a sufficient response inequality, not a lower bound for a different observer. At zero selected weight every side is zero; no normalized selected measure or positive-mass division has been introduced. Both formulas hold for Lambda=infinity and arbitrary deterministic Lambda_R.

## 5. What is paid, and why finitely many anchors cannot make this certificate positive

The remote-part replacement in FC4 has an explicit cost. Set l_D=W_D-b_D and A_r=W_(K^{+r}). For each realized exterior graph,
\[
 \begin{split}
 0\le\sum_{D<D',\ D,D'\in D_\partial}(W_DW_{D'}-b_Db_{D'})
 1_{\{c_\Omega(D,D')\le t\}}
 &\le\left(\sum_{D\in D_\partial}l_D\right)
       \left(\sum_{D\in D_\partial}W_D\right)\\
 &\le A_r\sum_{D\in D_\partial}W_D.
 \end{split}
 \tag{FC17}
\]
The first inequality follows by expanding W_D=b_D+l_D; the ordered product on the right includes every cross term and possibly additional nonnegative terms. This applies also when neither full component is contained near K.

The conditional Cauchy calculation in NB7–8 bounds exactly the integral of the final expression in FC17. Therefore its already paid constants give
\[
 \boxed{
 0\le\mathcal U_R^\Lambda(t)-
       \widetilde{\mathcal U}_R^\Lambda(t;r)
 \le\eta_{R,r},\quad
 \eta_{R,r}=\frac{2c_pB}{p_1}(2r+1)^3
 315^{1/8}\sqrt{\theta_R},
 }
 \tag{FC18}
\]
where c_p=sqrt(2)/p_D and theta_R=(105 sqrt(3))^(1/6)(2q_R)^(1/3), q_R=lambda_R^2/V_R. The translated root-mass and original physical-density moments remain NB's contributions. The new pointwise use in FC17 pays removal of the near *part* of every pair mass, beyond the whole-contained-cluster sector in NB10.

Thus if (2r_R+1)^3 q_R^(1/6) tends to zero, the original total fixed-cut mass, NB10's far integral and FC4's remote-source integral have the same positive-liminf criterion on the same specified family and gates. This does not make the smaller deterministic-cut covariance lower certificate in FC14 necessary for their positivity. Under the optional existing q_R<=C/R, r_R=o(R^(1/18)) is sufficient. No new growth rate is asserted.

There is a useful scale check specific to the proposed lower mechanism. For any finite anchor set A in either actual side L, CFK gives P(z connected to u)=G_L(z,u). The union bound, ordinary ferromagnetic domain monotonicity and the original homogeneous Gaussian convolution bound give
\[
 T_L(A;f_{K,r})
 \le\sum_{u\in A}\sum_{z\in L}w_R(z)G_L(z,u)
 \le |A|\lambda_R.
 \tag{FC19}
\]
No lower comparison G_L>=cG is used. Consequently C_SC_T/V_R<=|A_S||A_T|q_R. If one restricts the proposed cut certificates to at most M_R boundary-anchor products, meaning |A_S||A_T|<=M_R for every admitted S, their analogue D^(M) satisfies
\[
 E_{P_R}[Z_\Lambda D^{(M)}_{R,t,r}(K)]
 \le c_pB M_R q_R.
 \tag{FC20}
\]
Here E Z_Lambda<=B E(W_E/lambda_R)<=c_pB is the old actual pool second-moment budget. The same bound applies if the boundary projection uses subsets of those sizes. A fixed number of anchors therefore yields a vanishing lower certificate. This excludes that particular proposed shortcut inside the actual law; it is not a counterexample or an upper bound for the full response. The full boundary sets in FC14 have no fixed size cap.

## 6. Critical construction, measurability and the unpaid factor

First fix the physical marks, a supported finite complete K, its two internal integer arrays and double-zero boundary. BCR5 identifies the genuine exterior on this full field; the selector and pool are then fixed. For each fixed finite S, the additional cut Gamma is finite. Its two-spin normalizer FC5 is a bounded positive local tilt. The finite graph calculation passes through genuine free outer volumes at fixed K and S. The S side is finite; the T side is a fixed finite-hole free state. The old complete-component construction identifies the physical graph and independent first-spin signs on both sides. No uniqueness statement for arbitrary infinite random domains and no infinite partition sum are used.

At each fixed R, w_R is summable and all side masses are bounded by W_R. The covariance inverse in FC10 is a finite positive-definite matrix; its fixed-domain limit follows from fixed spin correlations and strict positivity. Nonnegative source sums can then be restored by Tonelli. One may equally apply the hit-event proof directly on the already constructed fixed-hole kernel. All finite S form a countable family; take their inequalities simultaneously before the supremum in FC14.

Restore the supported complete root data and both full original ordered priors at that fixed R. Z_Lambda<=BW_R/lambda_R and D<=W_R^2/(4V_R) give a fixed-R integrable bound. Internal integers and the second current remain in this disintegration, even though the conditional integrand depends only on K. The actual critical selector is evaluated in its original constructed law, not obtained by asserting continuity of finite-volume cap or guard equalities. Only after these operations may the prescribed R-family, gates and finite r_R vary. FC15–16 themselves require no collapse assumption or interchange of a growing window with an outer-volume limit.

The precise unproved lower input delivered by this attempt is
\[
 \liminf_{R\in\mathscr R}
 E_{P_R}\!\left[
 j\frac{W_E}{\lambda_R}
 1_{\{W_E\le\Lambda_R\lambda_R\}}
 D_{R,t,r_R}(K)\right]>0
 \quad\hbox{for some fixed finite }t.
 \tag{FC21}
\]
It concerns ordinary-temperature covariance matrices on two complementary domains of the *actual* raw-root hole, with the complete original selected weight. Positivity of E j, a global selected second-moment floor, a large unweighted root, or a whole-lattice susceptibility bound alone does not establish FC21. No source-normalizer or allocation-cost fee has been identified with it. Fixed t pays the finite closing and color constants but does not guarantee either side's boundary covariance mass or their correlation with Z_Lambda.

FC21 is sufficient, not an equivalence to NB10: BCO's minimum separator can depend on the realized exterior Omega, whereas FC14 takes a supremum of conditional expectations for cuts specified before that exterior is sampled, and FC10 is an additional one-sided projection lower bound. The supremum has not been moved through the exterior expectation. These are explicit restrictions of this new certificate. A failure to pay FC21 neither disproves positive NB10 nor bounds every actual pool observation.

## 7. Source and contribution record

This is a bounded continuation, not a recursive review of the repository. The following exact local sources were read for their operative contracts; earlier complete readings are distinguished from fresh rereads. No AGENTS2 file, forum, remote mutation, numerical test or proof assistant was used.

| Source | Fixed identity | Reading and use |
| --- | --- | --- |
| Peer 3.3.3, work/boundary-cluster-pairs-in-the-actual-root-response.md | ref 7ff512d8cf5a69fa91b8282a1420848d311578e8; blob 0e24bf5a671649e37ac7e7d18f29f3251c197035 | Earlier full 365 LF and fresh operative reread. BCR1–5 original law and complete field; BCR10–23 attachments, actual moment and padding contracts; section 9 fixed-hole passage. Its FNC identity is navigation context, not a proof premise. |
| Peer 3.3.4, input/physical-fk-fees-boundary-colors-and-gate-range/bco/original-boundary-color-odds-and-cut-budget.md | ref 2938750acc8837ad139cbce76a253fb0838974cd; blob eb69bd48d821d8b898b9794ecf67932244188051 | Earlier full 328 LF; fresh cut, local likelihood and original integral reread. BCO4's edge calculation, BCO8's finite cut, BCO12–19's original definitions and scope. The original color theorem remains its author's credit. |
| Peer 3.3.6, work/current-fk-completion.md | ref 7ff512d8cf5a69fa91b8282a1420848d311578e8; blob bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a | Fresh LF 1–174; earlier full reading. Local two-spin/coin construction, F11 independent first-spin signs, fixed-component ancestry as explicitly adopted through BCR. No new read of every external primary proof is claimed. |
| Peer 3.3.3, work/gaussian-root-mass-in-the-original-current-iic.md | ref 7ff512d8cf5a69fa91b8282a1420848d311578e8; blob 6f15078051f2ec33aea6da8f1c5ada7d7790233f | Earlier full 201 LF; fresh LF 1–95. Only GM5's whole-lattice Gaussian convolution bound is used in FC19, with ordinary GKS domain monotonicity. No IIC or new deleted-domain lower comparison is imported. |
| Frozen NB author manuscript, actual-boundary-pairs-near-the-raw-root.md | 14896 bytes, 329 LF; blob 9dd6c07557c1d8ce2e30a3e06b0016d62390c54d; SHA256 035caa2c23fe76f3b3b6e8d9460a3dc210a594c1fe660e86b389c60974a64931 | Entire proof previously read as its independent noncontributor reviewer; fresh NB4–11 reread. Here NB7–9's exact moment/Cauchy payment is an adopted mathematical input. My new authorship begins only with this later continuation. Its frozen review remains one old vote on NB, not a vote on FCB. |
| Own P64 route reassessment, work/route-reassessment-after-physical-prediction.md | 11859 bytes, 119 LF; blob 9d626c770d59d44ce2c30b442a2bf972baab34c1; SHA256 2ac7ad622de1648c2ebaa14b4f6a1329574f920319d4359197bbaabc39c02992 | Fresh full reading for deduplication and route scope. No P64 Gaussian estimate or pending AR proof is used as a premise. |

The new derivations are FC5–8's cut-subprobability comparison, FC9–16's boundary projection and original weighted lower certificate, and FC17–20's specific source-part and anchor-size consequences. BCR, BCO, CFK and NB retain the credit stated above. The P64 reassessment closed marks-only/block and qualitative localization attempts; none is reopened here. No claim is made that a positive actual boundary response, P60.28's connector fee, a collapse-family intersection, a Binder floor or any O1–O5 obligation has been supplied.
