# A sharp relative eighth-cumulant energy and the original initial Gram fees

**Unit:** Ising 3.3.5. **Development:** 55. **Date:** 2026-10-11 UTC.
**Authors:** /root and /root/relative_flow_oct11. Both supplied substantive hand derivations; their checks are author checks, not independent review votes. This new manuscript awaits a separate complete nonauthor review. It does not modify any earlier frozen manuscript or establish the original three-dimensional conformal-limit conjunction.

**Input-adoption hold:** During this manuscript's authoring, the nonauthor reviewer supplied a counterexample to the printed unrestricted edge-pair version of Proposition 2 in the consulted CJN source; /root hand-checked that objection. This is not a counterexample to Theorem 1. A complete replacement proof for the inputs used here has not been supplied. This manuscript therefore states its new eighth-order and Gram conclusions **conditional on both H4Mon and H6Mon below**, including the monotonicity dependence inherited from SE. Prior review records remain historical records; they do not settle this newly examined source issue. The complete conditional hand algebra is preserved for review.

For a finite zero-field ferromagnetic pair Ising model satisfying those inputs, keep its full nonnegative source, its original observation rates, and the adaptation \(q_iF_i\le\alpha w_i\). The complete ordered source tensors obey
\[
 \boxed{\quad
 \|\kappa_{8,0}(X_w,s^{\otimes7})\|_{\rm HS}^2
 \le136^2\alpha^4
       \|\kappa_{4,0}(X_w,s^{\otimes3})\|_{\rm HS}^2,
 \qquad 136^2=18496 .
 \quad}                                                       \tag{E8-1}
\]
The constant is sharp: one spin attains equality. The norm on the left has **seven free ordered observation indices**. It is not a repeated-diagonal norm.

The same original bound holds for every deterministic physical source \(X_\eta\), \(0\le\eta\le w\), on the left, with the original \(w,q,F,\alpha,T_0\) on the right. The result also pays all three initial Gram quantities left open by the eighth-cumulant author note. At each fixed real scale it passes to the original critical free state, original Gaussian source, and complete zero-field tensor. None of these statements supplies a relative budget at a fixed positive observation strength.

## 1. Fixed finite experiment and exact inputs

Let \(\Lambda\) be finite, with finite nonnegative pair couplings and no external field. Missing pairs have coupling zero. Retain
\[
 X_w=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\qquad
 G_{xy}=E_0\sigma_x\sigma_y,\qquad
 F_i=E_0(X_w\sigma_i),\qquad V=E_0X_w^2,
\]
\[
 q_i\ge0,\qquad q_iF_i\le\alpha w_i,\qquad \alpha\ge0 .       \tag{E8-2}
\]
Unobserved sites have rate zero. All physical source sites remain in \(X_w\), including unobserved sites. We never differentiate or recalibrate the outside weights \(w,q,F\) when differentiating a coupling.

On the source-active set \(I_*:=\{i:q_i>0,F_i>0\}\), put
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad f_i=\sqrt{q_i}F_i,
 \qquad A_{ij}=\sqrt{q_iq_j}G_{ij},\qquad
 \rho=\|A\|_{\rm op}\le\alpha .                              \tag{E8-3}
\]
The last bound is the old Schur calculation \(Af\le\alpha f\) with the positive vector \(f\). All matrix and tensor indices below range over \(I_*\). A rate-zero coordinate vanishes only by its scaling. A component with \(F_i=0\) is independent of the positive-source components, so every cumulant with one source \(X_\eta\), \(0\le\eta\le w\), and a slot in that component vanishes. The original observation record is retained. If \(I_*\) is empty, every source tensor considered here is zero and all unnormalized conclusions are immediate.

Define the symmetric observation tensors
\[
 \begin{split}
 a_{ijk}&=-\kappa_{4,0}(X_w,s_i,s_j,s_k),\qquad
 P_{ijkl}=-\kappa_{4,0}(s_i,s_j,s_k,s_l),\\
 H_{ijklm}&=\kappa_{6,0}(X_w,s_i,s_j,s_k,s_l,s_m),\qquad
 Q_{ijklmn}=\kappa_{6,0}(s_i,s_j,s_k,s_l,s_m,s_n),\\
 K_{i_1\ldots i_7}&=-\kappa_{8,0}(X_w,s_{i_1},\ldots,s_{i_7}),
 \qquad T_0=\|a\|_{\rm HS}^2,\qquad h=\|H\|_{\rm HS}.
 \end{split}                                                  \tag{E8-4}
\]
All sums use ordered occurrence labels and include every physical collision. The letter \(h\) in this manuscript denotes the scalar norm \(\|H\|\), not an external field.

The earlier reviewed [SE50](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/restart-2026-10-11-2224/exact/batch50-sixth-cumulant-relative-energy.checkpoint.md) supplies the original root identity and fixed-matching fourth bound. Its physical sixth-sign and sixth-energy arguments use H4Mon. With that explicit premise retained, the previously derived inputs are
\[
 a,P,H,Q\ge0\quad\hbox{entrywise},\qquad
 h^2\le(28\alpha^2+36\rho^2)T_0\le64\alpha^2T_0 .             \tag{E8-5}
\]
For any matching of four labelled occurrences, its fixed-matching bound is
\[
 P_{ijkl}\le2A_{ij}A_{kl}.                                    \tag{E8-6}
\]
It follows from the same root formula and entrywise deletion comparison as SE29; permutation gives every matching. Repetitions are included, and a zero matching covariance is its zero unnormalized current channel. Expanding the physical source first gives, in particular,
\[
 a_{ijk}\le2f_iA_{jk}.                                        \tag{E8-7}
\]

The two explicit monotonicity premises are:

- **H4Mon:** \(-\partial_J\kappa_4\ge0\) for every finite zero-field ferromagnetic pair model and every labelled physical pin tuple, including repetitions.
- **H6Mon:** \(\partial_J\kappa_6\ge0\) under those same quantifiers.

They are the \(k=2,3\) cases stated in Camia--Jiang--Newman, [Theorem 1, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2). H4Mon was already used by SE and EB; H6Mon is new to this route. Both are retained as premises subject to the hold above. They include the induced models and zero-coupling additions used in the proof. No mixed-field extension is asserted. The paper's unqualified zero-coupling sentence in Remark 1 is not used for colliding pins. The eighth sign below follows from the original root decomposition under these premises.

## 2. Zero-field fourth frames and source contractions

Write \(P(v)_{ijk}=\sum_lP_{lijk}v_l\), and similarly \(Q(v)\). Since the physical source represented by \(\sum_i f_is_i\) has coefficients \(q_iF_i\le\alpha w_i\), the signs in E8-5 give
\[
 0\le P(f)\le\alpha a,\qquad
 0\le Q(f)\le\alpha H,
\]
\[
 0\le Q(Af)\le\alpha Q(f),\qquad
 0\le P(A^m f)\le\alpha^{m+1}a\quad(m\ge0).                  \tag{E8-8}
\]
Only the original source is adapted. These auxiliary contractions do not replace the source or the original variance.

Two different fourth-tensor frames are useful. First flatten \(P\) as one input and three outputs. In its Gram matrix use different fixed matchings in the two copies:
\[
 \begin{split}
 \sum_{bcd}P_{ibcd}P_{jbcd}
 &\le4\sum_{bcd}A_{ib}A_{cd}A_{jc}A_{bd}\\
 &=4(A^4)_{ij} .
 \end{split}                                                  \tag{E8-9}
\]
The inequality is entrywise. For any signed input \(v\), bound the quadratic form by its absolute-value vector and use the operator norm of \(A^4\). This proves
\[
 \|P_{1|3}\|_{\ell^2\to\ell^2(I_*^3)}\le2\rho^2 .           \tag{E8-10}
\]
This is a new **zero-field** consequence of E8-6; it is not an improvement of the old all-real-field FF frame.

For the balanced flattening with rows \((i,j)\) and columns \((k,l)\), choose the cross matching in E8-6:
\[
 0\le P_{ij,kl}\le2A_{ik}A_{jl} .
\]
The same absolute-value argument with \(A\otimes A\) gives
\[
 \|P_{2|2}\|_{\ell^2(I_*^2)\to\ell^2(I_*^2)}\le2\rho^2 .     \tag{E8-11}
\]
No positivity in the Loewner order is asserted for this flattening; its operator norm suffices.

The two frame bounds E8-9--11 use the original fixed-matching random-current estimate and covariance Schur bound only. They do not require either H4Mon or H6Mon and remain valid independently of the source-adoption hold.

Define two vectors and one matrix, all entrywise nonnegative:
\[
 v_k=\sum_{ij}A_{ij}a_{ijk},\qquad
 p_k=\sum_{ijl}P_{kijl}a_{ijl},\qquad
 M_{eg}=\sum_{df}A_{df}P_{defg}.                               \tag{E8-12}
\]
Equations E8-7, E8-6 and E8-8 give
\[
 v\le2A^2f\le2\alpha^2f,\qquad
 M\le2A^3,
\]
\[
 \langle v,p\rangle\le2\alpha^3T_0,\qquad
 \|p\|^2\le4\rho^4T_0.                                      \tag{E8-13}
\]
For example, \(v_k\le2\sum_{ij}A_{ij}f_iA_{jk}=2(A^2f)_k\). Also \(M_{eg}\le2\sum_{df}A_{df}A_{de}A_{fg}=2(A^3)_{eg}\), while \(\langle f,p\rangle=\langle P(f),a\rangle\le\alpha T_0\). These contractions do not introduce \(\operatorname{Tr}A^2\) or a count of observations.

## 3. The mixed sixth fee \(\langle Q,a\otimes a\rangle\)

Let
\[
 I_6:=\sum_{abcdef}Q_{abcdef}a_{abc}a_{def}.                   \tag{E8-14}
\]
Apply SE's eight-term fourth-coupling cut to \(Q\), with coupling pair \((c,f)\) and remaining labelled occurrences \((a,b,d,e)\). A repeated pair uses the repeated-spin equality. The eight terms divide into four internal terms and four cross terms with respect to the two factors \(a_{abc}\), \(a_{def}\).

An internal representative is
\[
 \sum_{abcdef}a_{abc}a_{def}A_{ca}P_{fbde}
   =\langle v,p\rangle\le2\alpha^3T_0 .                       \tag{E8-15}
\]
The other three are obtained by the within-triple symmetries and interchange of the triples.

A cross representative is
\[
 \sum_{abcdef}a_{abc}a_{def}A_{fa}P_{cbde}.
\]
Use the matching \(P_{cbde}\le2A_{cd}A_{be}\). The resulting contraction is twice the quadratic form of \(A\otimes A\otimes A\) on \(a\), after permuting a triple, and is at most \(2\rho^3T_0\). Equivalently this is the norm bound for one covariance slot and the balanced frame E8-11. Consequently
\[
 \boxed{\quad I_6\le8(\alpha^3+\rho^3)T_0
                       \le16\alpha^3T_0 .\quad}               \tag{E8-16}
\]
This is the mixed fee produced by the full eighth-order calculation. A pure sixth one-input frame alone would not pay it.

## 4. Sixth deletion monotonicity and the eighth sign

Fix an active root \(k\) and the original source-plus-vacuum current component law \(\mathbb Q_k\) from SE8--9. First choose the source endpoint \(x\) with weight \(w_xG_{xk}/F_k\), use currents with sources \((\{x\}\mathbin\triangle\{k\},\varnothing)\), and retain the component \(C\) of the marked root. An endpoint equal to the root remains marked.

Use the same normalized full and induced-complement field tilts as in SE. Deleted coordinates of the complement observables are extended by zero. In scaled field coordinates \(z\), set
\[
 B_C=\operatorname{Cov}_0(s)-\operatorname{Cov}_{C^c,0}(s),
\]
\[
 D_C^{(4)}=\kappa_{4,C^c,0}(s^{\otimes4})
                         -\kappa_{4,0}(s^{\otimes4}),
 \qquad
 D_C^{(6)}=\kappa_{6,0}(s^{\otimes6})
                         -\kappa_{6,C^c,0}(s^{\otimes6}).       \tag{E8-17}
\]
The old root comparison and H4Mon give \(B_C,D_C^{(4)}\ge0\) entrywise. The premise H6Mon now gives
\[
 D_C^{(6)}\ge0\quad\hbox{entrywise}.                          \tag{E8-18}
\]
Indeed, if every pin survives, lower every coupling incident to \(C\) to zero, retaining the full finite vertex set during the interpolation. The marginal on \(C^c\) at the endpoint is its induced zero-field model. Sixth-cumulant coupling monotonicity applies throughout. If any pin is deleted, its zero-extended complement argument is zero and the old physical sixth sign gives E8-18. This also covers all six pins at one deleted site; an isolated spin's sixth cumulant is not set to zero. Missing edges are added at zero coupling, using the right derivative. Finite partition analyticity supplies the endpoint continuity. No self-loop derivative is introduced.

The old exact identity, with \(R_C(z)\) the ratio of normalized complement and full tilts, is
\[
 \operatorname{Cov}_{z}(X_w,s_k)=f_kE_{\mathbb Q_k}R_C(z)^2 .   \tag{E8-19}
\]
At zero, the second, fourth and sixth derivatives of \(\log R_C^2\) are \(-2B_C,2D_C^{(4)},-2D_C^{(6)}\), respectively. Odd derivatives vanish. Six labelled derivatives of E8-19 therefore give
\[
 \begin{split}
 K_{k,i_1\ldots i_6}
 ={}&2f_kE_{\mathbb Q_k}D_C^{(6)}\\
 &+4f_kE_{\mathbb Q_k}
       \sum_{\pi\in\mathcal P_{2,4}}B_C\otimes_\pi D_C^{(4)}\\
 &+8f_kE_{\mathbb Q_k}
       \sum_{\pi\in\mathcal P_{2,2,2}}B_C\otimes_\pi B_C\otimes_\pi B_C .
 \end{split}                                                  \tag{E8-20}
\]
Both partition families have 15 members. Tensor placements are labelled even when physical indices coincide. Equations E8-18--20 prove \(K\ge0\) entrywise. Applied first to an individual physical source, the same argument proves the physical eighth sign used for source comparison later. Neither \(B_C\succeq0\) nor a mixed-field eighth sign is used.

## 5. The complete coupling cut for \(K\)

For distinct physical sites \(u,v\) and six labelled fixed odd linear observables \(Y_1,\ldots,Y_6\), finite differentiation of the log partition gives
\[
 \begin{split}
 \partial_{J_{uv}}\kappa_6(Y_1,\ldots,Y_6)
 ={}&\kappa_8(Y_1,\ldots,Y_6,\sigma_u,\sigma_v)\\
 &+\sum_{r=1}^6\left[
     G(Y_r,u)\kappa_6(Y_{\widehat r},\sigma_v)
    +G(Y_r,v)\kappa_6(Y_{\widehat r},\sigma_u)\right]\\
 &+\sum_{\substack{S\subset[6]\\|S|=3}}
       \kappa_4(Y_S,\sigma_u)\kappa_4(Y_{S^c},\sigma_v).
 \end{split}                                                  \tag{E8-21}
\]
Here \(G(Y,u)=\operatorname{Cov}_0(Y,\sigma_u)\). The product rule for \(\partial_{J_{uv}}\log Z=\partial_u\partial_v\log Z+(\partial_u\log Z)(\partial_v\log Z)\) leaves the twelve \(1+5\) terms and twenty \(3+3\) terms at zero field. Nonnegative physical coefficients and the \(k=3\) input make the left side nonnegative. For \(u=v\), differentiate \(\partial_u^2\log Z+ (\partial_u\log Z)^2=1\) in the six labelled fields instead. The left side then vanishes and the resulting bound is an equality. Other collisions do not affect this accounting.

Apply E8-21 with pair \((a,b)\) and remaining occurrences \((X_w,s_c,s_d,s_e,s_f,s_g)\). Let \(R=(c,d,e,f,g)\) be this five-element **labelled list**, so deleting an occurrence does not delete other equal physical indices. Multiplying by \(\sqrt{q_aq_b}\) gives
\[
 \begin{split}
 K_{abcdefg}\le{}&f_aQ_{bcdefg}+f_bQ_{acdefg}\\
 &+\sum_{r\in R}
       \left[A_{ar}H_{b,R\setminus r}
             +A_{br}H_{a,R\setminus r}\right]\\
 &+\sum_{\substack{S\subset R\\|S|=2}}
       \left[a_{a,S}P_{b,R\setminus S}
             +a_{b,S}P_{a,R\setminus S}\right].
 \end{split}                                                  \tag{E8-22}
\]
There are 2, 10 and 20 terms in the three lines. Every term is nonnegative. Define three complete contractions
\[
 T_f=\sum_{abcdefg}K_{abcdefg}f_aQ_{bcdefg},\quad
 T_A=\sum_{abcdefg}K_{abcdefg}A_{ab}H_{cdefg},
\]
\[
 T_P=\sum_{abcdefg}K_{abcdefg}a_{abc}P_{defg}.                  \tag{E8-23}
\]
Multiply E8-22 by \(K\), sum and use its seven-slot symmetry. The covariance and fourth factors on the right can be relabelled within that full sum, giving
\[
 \|K\|^2\le2T_f+10T_A+20T_P .                                \tag{E8-24}
\]
The next three sections pay these contractions by choosing the next coupling pair from the weight already present. Squaring E8-22 directly would introduce uncontrolled pure full-HS factors and is not the argument.

## 6. The full physical-source cut in \(T_f\)

Expand \(X_w=\sum_xw_x\sigma_x\) before applying E8-21 to the pair \((x,a)\). Include every physical \(x\), including unobserved ones. The \(x=a\) contribution is the repeated-spin equality. With \(L=(b,c,d,e,f,g)\), the result is
\[
 K_{a,L}\le
 \sum_{r\in L}\left[f_rQ_{a,L\setminus r}
                     +A_{ar}H_{L\setminus r}\right]
 +\sum_{\substack{S\subset L\\|S|=3}}
       a_S P_{a,L\setminus S}.                               \tag{E8-25}
\]
There is no observation rate for the physical source index \(x\). All outside rates remain the original rates.

Multiply by \(f_aQ_L\) and sum. Each of the first six terms is \(\|Q(f)\|^2\le\alpha^2h^2\); each of the next six is \(\langle H,Q(Af)\rangle\le\alpha^2h^2\). A representative of the twenty final terms is
\[
 \sum_{L}Q_L a_{bcd}P(f)_{efg}\le\alpha I_6 .
\]
It follows that
\[
 \begin{split}
 T_f&\le12\alpha^2h^2+20\alpha I_6\\
 &\le12\alpha^2h^2+160\alpha(\alpha^3+\rho^3)T_0\\
 &\le1088\alpha^4T_0 .
 \end{split}                                                  \tag{E8-26}
\]
The last line uses \(h\le8\alpha\sqrt{T_0}\), \(\rho\le\alpha\). No new adaptation for a contracted source is assumed.

## 7. The covariance-weighted cut in \(T_A\)

Use E8-22 with its pair \((a,b)\) exactly matching \(A_{ab}\) in \(T_A\). The two \(fQ\) terms are \(\langle H,Q(Af)\rangle\). Each of the ten covariance terms is the quadratic form of \(A^2\) on one slot of \(H\), after a permutation, and is at most \(\rho^2h^2\).

For a fourth-product representative, the five-index tensor contracted against \(H\) is
\[
 Z_{cdefg}:=\sum_{ab}A_{ab}a_{acd}P_{befg}.                   \tag{E8-27}
\]
First apply \(A\) to the indicated slot of \(a\); then apply the one-input frame \(P_{1|3}\) to that slot. Thus
\[
 \|Z\|\le2\rho^3\sqrt{T_0},\qquad
 \langle H,Z\rangle\le2\rho^3h\sqrt{T_0}.                    \tag{E8-28}
\]
All twenty terms have this bound. Therefore
\[
 \begin{split}
 T_A&\le(2\alpha^2+10\rho^2)h^2
                       +40\rho^3h\sqrt{T_0}\\
 &\le1088\alpha^4T_0 .
 \end{split}                                                  \tag{E8-29}
\]
Only a one-input fourth frame has been used here. The two covariance factors in its separate covariance terms meet on a summed index; no covariance trace is substituted.

## 8. The fourth-weighted cut in \(T_P\)

In E8-22 now choose the coupling pair \((d,e)\), the two indicated legs inside the weight \(P_{defg}\). The remaining occurrences are \((X_w,s_a,s_b,s_c,s_f,s_g)\). We record all three groups of the resulting 32 terms.

### 8.1. Two \(fQ\) terms

Contract the \(f_d\) leg first against the weight \(P_{defg}\). This gives \(P(f)_{efg}\le\alpha a_{efg}\). Hence each of the two terms is at most \(\alpha I_6\), and their sum is at most
\[
 16\alpha(\alpha^3+\rho^3)T_0 .                              \tag{E8-30}
\]

### 8.2. Ten \(AH\) terms: six cross terms and four internal terms

When the remaining covariance leg is one of \((a,b,c)\), there are six terms. A representative is
\[
 \sum_{abcdefg}a_{abc}P_{defg}A_{da}H_{ebcfg}.                 \tag{E8-31}
\]
The same composition \(P_{1|3}\circ A\) as in E8-27 acts on \(a\), so each is at most \(2\rho^3h\sqrt{T_0}\). Their total is at most \(12\rho^3h\sqrt{T_0}\).

When the remaining leg is \(f\) or \(g\), there are four terms. For instance,
\[
 \sum_{abcdefg}a_{abc}P_{defg}A_{df}H_{eabcg}
 \le2\sum_{abceg}a_{abc}H_{abceg}(A^3)_{eg},                  \tag{E8-32}
\]
by E8-13. To pay the latter sum, apply SE's eight-term cut to \(H_{abceg}\) along the same weighted pair \((e,g)\). Its two source-covariance terms and six ordinary covariance terms give
\[
 \begin{split}
 \sum_{abceg}a_{abc}H_{abceg}(A^3)_{eg}
 &\le2\langle a,P(A^3f)\rangle
              +6\langle a,A_1^4a\rangle\\
 &\le(2\alpha^4+6\rho^4)T_0.
 \end{split}                                                  \tag{E8-33}
\]
Here \(A_1^4\) acts on one of the three symmetric slots. Each internal term in E8-32 is therefore at most \((4\alpha^4+12\rho^4)T_0\), and the four terms cost \((16\alpha^4+48\rho^4)T_0\).

### 8.3. Twenty fourth-product terms: all three possible networks

The fourth factor containing the physical source chooses two observation occurrences from \((a,b,c,f,g)\); the factors can also exchange \(d,e\). Let \(r\) count the number chosen from \((a,b,c)\). The possibilities \(r=0,1,2\) have respectively 2, 12 and 6 labelled terms. They have the following representatives.

For \(r=0\),
\[
 \sum_{abcdefg}a_{abc}P_{defg}a_{dfg}P_{eabc}
       =\|p\|^2\le4\rho^4T_0 .                               \tag{E8-34}
\]

For \(r=2\), consider
\[
 \sum_{abcdefg}a_{abc}P_{defg}a_{dab}P_{ecfg}.                 \tag{E8-35}
\]
Set
\[
 R_{cd}=\sum_{ab}a_{abc}a_{abd},\qquad
 N_{cd}=\sum_{efg}P_{cefg}P_{defg}.
\]
These are Gram matrices, \(R\succeq0\), \(\operatorname{Tr}R=T_0\), and E8-10 gives \(0\preceq N\preceq4\rho^4 I\). The contraction E8-35 is \(\operatorname{Tr}(RN)\le4\rho^4T_0\). This Loewner assertion is about a genuine Gram matrix, not about a deletion covariance matrix.

For \(r=1\), the representative is
\[
 \sum_{abcdefg}a_{abc}P_{defg}a_{daf}P_{ebcg}.                 \tag{E8-36}
\]
Regard \(a\) as the matrix with rows \(a\) and columns \((b,c)\), and \(P\) as its balanced matrix with rows \((b,c)\) and columns \((e,g)\). After renaming \((d,f)\) in the second copy, E8-36 is the squared HS norm of this matrix product. It is at most
\(\|P_{2|2}\|^2\|a\|^2\le4\rho^4T_0\).

Every one of the twenty terms is thus at most \(4\rho^4T_0\). Their combined contribution is
\[
 80\rho^4T_0 .                                               \tag{E8-37}
\]
This explicit 2/12/6 division is needed: the balanced frame pays the middle network, whereas the one-input Gram frame pays the other two. A bound for one flattening is not substituted for the other.

Combining E8-30--37 gives
\[
 \begin{split}
 T_P\le{}&[32\alpha^4+16\alpha\rho^3+128\rho^4]T_0
                      +12\rho^3h\sqrt{T_0}\\
 \le{}&272\alpha^4T_0 .
 \end{split}                                                  \tag{E8-38}
\]

## 9. The sharp complete norm, source cube and zero cases

Inserting E8-26, E8-29 and E8-38 into E8-24 proves
\[
 \|K\|^2\le[2\cdot1088+10\cdot1088+20\cdot272]\alpha^4T_0
              =18496\alpha^4T_0 .                            \tag{E8-39}
\]
For checking the coefficients before \(\rho\le\alpha\) is imposed, the same calculation gives
\[
 \begin{split}
 \|K\|^2\le{}&(44\alpha^2+100\rho^2)h^2
             +640\rho^3h\sqrt{T_0}\\
 &+[960\alpha^4+640\alpha\rho^3+2560\rho^4]T_0 .
 \end{split}                                                  \tag{E8-40}
\]
This preserves the full seventh-index sum and contains no additive variance term.

For one spin take \(X_w=w\sigma\), \(w>0\), and \(s=\sqrt q\sigma\), \(q>0\), with \(\alpha=\rho=q\). The repeated-spin identity gives \(\kappa_2(\sigma)=1\), \(\kappa_4(\sigma)=-2\), \(\kappa_6(\sigma)=16\), and
\[
 \kappa_8(\sigma)
 =-2\cdot6\cdot1\cdot16-20\cdot(-2)^2=-272 .                 \tag{E8-41}
\]
Thus \(a=2wq^{3/2}\), \(K=272wq^{7/2}\), and
\(\|K\|^2/T_0=136^2q^4\). This proves sharpness in the stated finite adapted class. It does not assert saturation in the critical lattice model.

The physical eighth sign proved in Section 4 and source linearity imply
\[
 0\le-\kappa_{8,0}(X_\eta,s^{\otimes7})
          \le-\kappa_{8,0}(X_w,s^{\otimes7})
 \quad (0\le\eta\le w)
\]
entrywise. Hence
\[
 \boxed{\quad
 \sup_{0\le\eta\le w}
    \|\kappa_{8,0}(X_\eta,s^{\otimes7})\|^2
        \le136^2\alpha^4T_0 .\quad}                           \tag{E8-42}
\]
The supremum is over deterministic sources. The original experiment, rates, normalizer and full upper source stay fixed. There is no \(\eta\)-specific adaptation.

If \(I_*\ne\varnothing\), the repeated fourth identity gives \(a_{iii}=2q_i^{3/2}F_i>0\) on an active index, so \(T_0>0\). If \(I_*\) is empty, use the unnormalized zero statements. In particular no division by \(T_0\), \(V\), \(q_i\), or \(\rho\) is needed in the proof of E8-39 or E8-42.

## 10. All three original initial Gram fees are now paid

For \(T_0>0\) retain exactly the original root law and Gram law:
\[
 g(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 d_4(C,D)=\langle D_C^{(4)},D_D^{(4)}\rangle_{\rm HS},
\]
\[
 d\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}g(C,D)\,
      d\mathbb Q_k(C)d\mathbb Q_k(D).                         \tag{E8-43}
\]
The original identity \(a_k=2f_kE_{\mathbb Q_k}B_C\) normalizes this measure. On an active root, \(g(C,D)\ge q_k^2>0\), because both complete components contain the root. The mean over the original component law is still taken before squaring.

Let \(N_6\) be the first tensor in E8-20. Denote each of its 15 individual \(2+4\) terms by \(N_{24,\pi}\), and each of its 15 individual three-pair terms by \(N_{222,\pi}\), including their respective coefficients \(4f_k\), \(8f_k\). Direct expansion of each square gives
\[
 \frac{\|N_6\|^2}{T_0}
   =E_{\Pi_0}
      \frac{\langle D_C^{(6)},D_D^{(6)}\rangle_{\rm HS}}{g(C,D)},
\]
\[
 \frac{\|N_{24,\pi}\|^2}{T_0}=4E_{\Pi_0}d_4(C,D),\qquad
 \frac{\|N_{222,\pi}\|^2}{T_0}=16E_{\Pi_0}g(C,D)^2 .          \tag{E8-44}
\]
Every tensor here is entrywise nonnegative by E8-18--20. Therefore the squared norm of their sum is at least the sum of their squared norms. We retain all 15 terms of each family and obtain the joint bound
\[
 \boxed{\quad
 E_{\Pi_0}\frac{\langle D_C^{(6)},D_D^{(6)}\rangle}{g}
       +60E_{\Pi_0}d_4+240E_{\Pi_0}g^2
       \le136^2\alpha^4 .\quad}                              \tag{E8-45}
\]
All three integrands are now nonnegative. Each term separately is bounded by the right side, with the displayed coefficients retained. This pays the three specific fees in EB20--21: the deletion-sixth fee, the deletion-fourth fee with one extra Gram factor, and the second Gram moment. It is a bound in the unchanged **initial** law \(\Pi_0\); it is not a posterior-law or positive-time claim. It does not replace \((E_{\mathbb Q}D)^2\) by \(E_{\mathbb Q}D^2\), use rootwise Jensen, or assume any individual \(B_C\) is PSD.

This section is a finite-model current-law statement. The ordinary tensor limit in the next section does not construct a countable current law or pass E8-45 to an unconstructed infinite \(\Pi_0\).

## 11. Original critical free-state tensors at every fixed real scale

For this passage assume H4Mon and H6Mon for each finite model used below, including its required deletion and zero-coupling comparisons. For each fixed real \(R\ge1\), keep the original critical free state on \(\mathbb Z^3\) and
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
 \quad \lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R,
 \quad V_R=E_0X_R^2 .                                       \tag{E8-46}
\]
SE23--25 record the already established convolution maximum and the genuine free-box passage for this original calibration: \(q_iF_i\le w_R(i)\), \(\sum_xw_R(x)<\infty\), \(\lambda_R\ge1\), and \(\sum_iq_i<\infty\).

Take genuine free boxes \(\Lambda_n\uparrow\mathbb Z^3\) and observation sets \(I_n\subseteq\Lambda_n\) increasing to the full lattice. Use the physical source \(X_{R,n}=\sum_{x\in\Lambda_n}w_R(x)\sigma_x\), including its unobserved part, and the original \(q_{R,i}\) in every box. The free-state correlation comparison gives \(q_iF_i^{(n)}\le w_R(i)\), so E8-39 applies with \(\alpha=1\); no box-dependent \(\lambda\) is introduced.

For each fixed tuple, its one-source eighth cumulant converges to that for the full \(X_R\). Indeed finite-spin cylinder convergence handles each fixed source site, and the finite moment-partition formula bounds an eighth spin cumulant by the finite constant \(\sum_{\pi\in\mathcal P_8}(|\pi|-1)!\). Multiplication by the summable \(w_R(x)\) permits source-tail dominated convergence. This is a symbolic finite partition identity, not a program or enumeration.

The fourth-square sum converges by the existing dominator
\(16W_R^2q_iq_jq_k\), with \(W_R=\sum_xw_R(x)\). Extend finite tensors by zero outside their observation sets and apply Fatou to the nonnegative complete eighth-square sum. This gives
\[
 \boxed{\quad
 T_{8,R}:=\sum_{i_1,\ldots,i_7}
     q_{R,i_1}\cdots q_{R,i_7}
     \kappa_{8,0}(X_R,\sigma_{i_1},\ldots,\sigma_{i_7})^2
       \le136^2 T_{4,R},\qquad R\ge1 .\quad}                  \tag{E8-47}
\]
Here \(T_{4,R}=6V_RJ_3(R)\) is unchanged, so \(T_{8,R}/(6V_R)\le136^2J_3(R)\). For each deterministic \(0\le\eta\le w_R\), the same argument with \(\eta\) restricted to the boxes and E8-42 gives the same bound for \(X_\eta\) on the left. The source, rate and variance on the right remain the original ones.

The constants are independent of \(R\). The argument asserts neither a uniform-in-\(R\) convergence rate nor any exchange of time derivatives with infinite observation limits.

## 12. What changed and what is still unproved

The prior EB note paid only a repeated eighth diagonal, and left three full-tensor Gram fees unpaid. Under H4Mon and H6Mon, this development proves the sixth deletion sign and uses two successive coupling cuts adapted to each contraction. The zero-field fourth frames, the mixed sixth fee, and the complete 2/10/20 and 2/12/6 accounting give the sharp full eighth relative bound. Its physical sign simultaneously provides the original source-cube comparison. Under those same explicit inputs, Equation E8-45 pays the three initial Gram fees with their actual mean-before-square law. The source-adoption hold prevents an unconditional adoption claim at this stage. The zero-field fourth frames themselves do not depend on those two premises.

The new theorem is zero-field. At positive time the original Gaussian observations produce mixed posterior fields. Neither the new sixth deletion sign nor the zero-field eighth sign and frame estimates have been proved there. A relative bound at a prescribed fixed \(T>0\) for the original PM moving-source cumulative budget is still missing; this manuscript supplies no corresponding fixed-strength response upper bound. No finite extra Taylor coefficient, higher power of \(T\), or additive \(VT^m\) remainder is presented as a solution of that problem. No all-order growth or convergence theorem is claimed.

In particular the original macroscopic fourth amplitude, full real-mesh scaling-limit existence and uniqueness, fixed pure-power normalization, all moment convergence, OS requirements, and full Möbius covariance remain unproved by this development. The original research target stays **OPEN**.

### Sources and author-reading scope

The accompanying source record gives exact identities and bounded readings. The essential older proof is the completely read SE50 manuscript, especially SE8--20, SE23--25 and the fixed-matching argument preceding SE29. Its dependence on H4Mon is expressly retained. The former EB note supplies the already written root-six-derivative identity and the exact fee normalization; Sections 4 and 10 above spell out and check the needed identities afresh. FW54 and its independent review were read for the research frontier, not used for an all-field frame in this proof. The proposed new input is H6Mon. Reading the CJN mathematical HTML body did not independently certify its full proof. The nonauthor source objection and both premise holds are retained in the source record; no earlier unit receives a new independent vote here.

All derivations were by hand. Code was confined to text, UTF8, paths, hashes and source-record metadata; no mathematical program, symbolic computation, enumeration, simulation, numerical experiment or legacy mathematical test was run. Only the two authorized new author files in this isolated own-unit directory are written by /root/relative_flow_oct11. Earlier frozen files, other units, root instructions and Git references remain outside this author's write scope.
