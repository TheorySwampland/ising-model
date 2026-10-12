# Fifth deletion trace and the fourth-tensor deficit under the original rooted current law

Ising 3.3.1; sole author of the new argument: /root/peer_audit_c. This is a new finite author candidate, with zero independent review votes at author freeze. QTM/QFM and the completed FEC dependency retain their own authors, reviews and exact scopes. The original three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN.

The complete fourth deletion trace contains more than its positive fifth-occupation term. This note pays all its other potentially negative terms except one explicitly retained, occupation-weighted trace of the eighth deletion tensor. An exact repeated-spin calculation reduces that remaining trace to a deficit of ordinary fourth tensors. The resulting fifth-moment estimate is conditional on the expectation of that particular deficit; no uniform bound for it is claimed.

There are two unconditional new finite estimates below: an original-root mixed response bound (FTD8), and the complete pointwise deletion-jet lower bound (FTD23). Together with the already completed finite FEC right budget, they give FTD27. None changes the original source prior, rates, complete integer currents, or root normalization.

## 1. Finite law, matrices and the actual remaining quantity

Let \(\Lambda\) be any finite loopless graph with free boundary, zero external field and finite ferromagnetic pair couplings \(J_e\ge0\). Keep the original source, covariance and finite rates:
\[
 X=\sum_x w_x\sigma_x,\quad w_x\ge0,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad
 q_i\ge0,\quad q_iF_i\le w_i,\quad
 A=\sqrt QG\sqrt Q,\quad \|A\|_{\rm op}\le1.
 \tag{FTD1}
\]
There is no bound on \(\sum_iq_i\). Fix a physical root \(k\) with \(F_k>0\), allowing \(q_k=0\). Under the original law \(Q_k\), choose \(x\) with probability \(w_xG_{xk}/F_k\), then take two independent complete integer currents with boundaries \((x\triangle k,\varnothing)\). Their complete positive-support root component is \(C\). Equivalently, with the old internal connected two-current weight \(W_{xk}(C)\),
\[
 Q_k(C)=\frac1{F_k}\sum_x w_xW_{xk}(C)
       \left[\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)}\right]^2,
 \qquad S=S_C=\sum_{i\in C}q_i.
 \tag{FTD2}
\]
Here \(Z_U\) is the spin partition function divided by \(2^{|U|}\). In particular, the vacuum channel \(x=k\), even positive edges, internal branches, and repeated physical labels are retained. Zero source sectors are handled in the unnormalized identity, without division by a zero sector partition.

Write \(s_i=\sqrt{q_i}\sigma_i\), and let bars denote the zero-field free model on \(\Lambda\setminus C\), with all deleted observables extended by zero. Put
\[
 \bar A_{ij}=\widetilde E_0s_is_j,\quad B=A-\bar A,\quad
 \tau=\operatorname{tr}B^2,\quad
 P_{abcd}=-\kappa_4(s_a,s_b,s_c,s_d),\quad
 D=P-\bar P,\quad E_{ab}=\sum_jD_{abjj}.
 \tag{FTD3}
\]
The letter \(E\) without expectation brackets in a tensor expression is this two-index matrix. All tensor sums are ordered, including all physical coincidences. The old fourth and repeated-spin identities give
\[
 0\le\bar A\le A,\quad 0\le B\le A\quad\hbox{entrywise},\quad
 B_{ii}=q_i\mathbf1_C(i),\quad \operatorname{tr}B=S,
 \quad E=2(A^2-\bar A^2)\ge0\quad\hbox{entrywise}.
 \tag{FTD4}
\]
Both \(A,\bar A\) are positive semidefinite; \(B\) and \(E\) need not be. Symmetry and entrywise comparison imply \(\|\bar A\|_{\rm op},\|B\|_{\rm op}\le1\): for a real vector first take coordinatewise absolute values and compare its quadratic form with that of \(A\). This does not assert a positive-semidefinite deletion order.

## 2. The exact old response and new mixed payment

For physical fields \(h_i=\sqrt{q_i}z_i\), use exactly the old normalized squared deletion ratio \(H_C(z)\) and mean difference \(d_C(z)\). Explicitly,
\[
 H_C(z)=\left[
 \frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}
      {Z_{\Lambda\setminus C}(0)/Z_\Lambda(0)}\right]^2,
 \qquad d_{C,i}(z)=E_hs_i-\widetilde E_hs_i.
\]
QTM/QFM give the two finite identities under the unchanged law:
\[
 E_{Q_k}H_C(z)=\frac{\operatorname{Cov}_h(X,\sigma_k)}{F_k},
 \qquad
 F_kE_{Q_k}\{H_C(z)(S-\|d_C(z)\|^2)\}
 =\Phi_k(z):=\sum_m\operatorname{Cov}_h(\sigma_k,s_m)
                         \operatorname{Cov}_h(X,s_m).
 \tag{FTD5}
\]
No field-dependent law or source normalization is introduced. Set \(\widehat H(z)=H_C(iz)\), \(g(z)=d_C(iz)/i\), and \(\Delta=\sum_i\partial_i^2\), as notation for finite Taylor jets only. Let
\[
 f_i=\sqrt{q_i}F_i,\qquad v_i=\sqrt{q_i}G_{ki},\qquad
 \theta_p=\frac{v^{\mathsf T}A^pf}{F_k}\le1\quad(p\in\mathbb Z_{\ge0}).
 \tag{FTD6}
\]
The bound follows from \(Af\le f\) and \(v^{\mathsf T}f\le F_k\), preserving the unweighted physical root. Define \(U_{2r}=(-1)^{r-1}\kappa_{2r}\). This signed notation asserts no general higher-order positivity.

Differentiating the first identity in FTD5 twice and taking one trace gives, entrywise,
\[
 E_{Q_k}\{2E_{ij}+4SB_{ij}+8(B^2)_{ij}\}
 =\frac1{F_k}\sum_\ell U_6(X,\sigma_k,s_i,s_j,s_\ell,s_\ell).
 \tag{FTD7}
\]
Indeed \((\partial_i\partial_j\Delta\widehat H)(0)=2E_{ij}+4SB_{ij}+8(B^2)_{ij}\), by the degree-four derivative of the same ratio. All terms on its left are entrywise nonnegative.

The constant-square identity at \(s_\ell,s_\ell\) writes the summand on the right as
\[
 2\{f_\ell P(\sigma_k,s_i,s_j,s_\ell)
     +v_\ell P(X,s_i,s_j,s_\ell)
     +A_{i\ell}P(X,\sigma_k,s_j,s_\ell)
     +A_{j\ell}P(X,\sigma_k,s_i,s_\ell)\}.
\]
For the first two fourth tensors choose \(s_i,s_j\) as the distinguished pair; for the other two choose \(X,\sigma_k\). The old bound is the sum of the two cross pairings. After contraction against \((A^p)_{ij}\), each of the resulting eight products sums to \(v^{\mathsf T}A^{p+1}f\). The factor two makes sixteen. Discarding the other nonnegative terms in FTD7 therefore proves, for every integer \(p\ge0\),
\[
 \boxed{\quad E_{Q_k}[S\operatorname{tr}(BA^p)]
       \le4\theta_{p+1}\le4.\quad}
 \tag{FTD8}
\]
This is an expectation under the original complete root law, not a componentwise inequality. The old second-derivative response also gives \(E_{Q_k}\operatorname{tr}(BA^p)\le\theta_p\).

Two additional costs can be retained from the complete QFM third trace. Its positive terms include \(8\|D\|_{\rm HS}^2+12\|E\|_{\rm HS}^2\); its only potentially negative terms are \(12V+96J\), with \(V\ge-8\operatorname{tr}(BA^3)\) and \(J\ge-2\tau\). The complete right budget is \(1504\theta_3\). Thus
\[
 E_{Q_k}[8\|D\|^2+12\|E\|^2]
 \le1600\theta_3+192E_{Q_k}\tau\le1984,
 \qquad E_{Q_k}(\|D\|^2+\|E\|^2)\le248.
 \tag{FTD9}
\]
Here \(E_{Q_k}\tau\le2\) follows from the old exact identity \(E_{Q_k}(S^2+\tau)=2\theta_1\). QTM21 additionally gives \(E_{Q_k}(S\tau)\le7/2\). Consequently the actual nonnegative cost
\[
 \begin{split}
 \mathfrak C_C&=S\tau+S\operatorname{tr}(BA^3)+\tau
             +\|D\|^2+\|E\|^2+\operatorname{tr}(BA^4),\\
 E_{Q_k}\mathfrak C_C&\le\frac72+4+2+248+1
                     =\frac{517}{2}<259
 \end{split}
 \tag{FTD10}
\]
is uniformly paid across the entire finite class. Keeping positive terms of an old proof is not a new review of that proof or a transfer to a different source mixture.

## 3. The complete fourth deletion jet

Let \(\delta_{2r}=U_{2r}-\bar U_{2r}\), so \(\delta_2=B\), \(\delta_4=D\). For a formal vector \(z\), abbreviate
\[
 \begin{gathered}
 b=B[z^2],\quad d=D[z^4],\quad e=\delta_6[z^6],\quad t=\delta_8[z^8],\\
 a=Bz,\quad p_u=D_{uabc}z_az_bz_c,\quad
 r_u=\delta_{6,uabcde}z_az_bz_cz_dz_e,\quad
 u_v=\delta_{8,vabcdefg}z_az_bz_cz_dz_ez_fz_g.
 \end{gathered}
\]
Repeated indices in this display are summed. These temporary polynomial letters are not new source weights. The finite logarithmic and mean jets are
\[
 \log\widehat H=b+\frac d{12}+\frac e{360}+\frac t{20160}+O(z^{10}),
 \qquad
 g=a+\frac p6+\frac r{120}+\frac u{5040}+O(z^9).
 \tag{FTD11}
\]
The coefficient \(2/(2r)!\) in the first line is the derivative of the squared ratio; the second line has \(1/(2r-1)!\). No infinite series or common analytic radius is used.

Write \(\mathfrak W\) for the finite Gaussian Wick functional on polynomials in the formal coordinates, with covariance the identity. Equivalently it is the sum over labelled pairings; on degree eight there are \(7\cdot5\cdot3=105\) pairings. It is used only for finite polynomial algebra, not as a physical observation channel. For a homogeneous degree-eight polynomial, \(\Delta^4p(0)=384\mathfrak W(p)\). Multiplying the finite jets in FTD11 gives all fourteen degree-eight monomials:
\[
 \begin{split}
 \mathcal P_8={}&S\left(\frac{b^4}{24}+\frac{b^2d}{24}
                    +\frac{d^2}{288}+\frac{be}{360}
                    +\frac{t}{20160}\right)\\
 &+\frac{b^3|a|^2}{6}+\frac{bd|a|^2}{12}
                    +\frac{e|a|^2}{360}\\
 &+\frac{b^2\langle a,p\rangle}{6}
                    +\frac{d\langle a,p\rangle}{36}\\
 &+\frac{b\langle a,r\rangle}{60}+\frac{b\|p\|^2}{36}
                    +\frac{\langle a,u\rangle}{2520}
                    +\frac{\langle p,r\rangle}{360},\\
 \mathcal J_C&:=\Delta^4\{\widehat H(S+\textstyle\sum_i g_i^2)\}(0)
             =384\mathfrak W(\mathcal P_8).
 \end{split}
 \tag{FTD12}
\]
In particular, \(S\mathfrak W(d^2)\ge0\) because a square has nonnegative expectation under the finite Wick functional. Every pairing of the two pure-\(B\) monomials is nonnegative by entrywise nonnegativity. The pairing making four separate loops in \(b^4\) alone contributes \(S^4\). Finally every pairing of the symmetric \(\delta_8\) has the same trace. Hence the three parts just singled out contribute at least
\[
 16S^5+2S T_8(C),\qquad
 T_8(C)=\sum_{i,j,\ell,m}\delta_{8,iijj\ell\ell mm}.
 \tag{FTD13}
\]
This statement retains the sign of \(T_8\). It does not discard it.

## 4. All the other possible negative contractions

We now prove a uniform pointwise bound for the other ten monomials in FTD12. A Wick pairing represents a closed tensor-index multigraph with exactly five internal edges. Four edges are the Gaussian pairs; the fifth is the \(S\) loop or the dot-product contraction between two mean factors. This is not the physical Ising graph. Initial vertices are differences \(B,D,\delta_6,\delta_8\). The \(S\) factor is always a separate \(B\) loop.

### 4.1 Exact high-degree reduction and difference marks

A vertex of degree at least six in a closed five-edge graph has a self-loop: without one it would need at least six distinct incident edges. At such a loop use the exact old repeated-spin identity
\[
 U_{2r}(s_j,s_j,L)
 =\sum_{I\subseteq L,\ |I|\ {\rm odd}}
       U_{|I|+1}(s_j,I)U_{2r-|I|-1}(s_j,L\setminus I),
 \qquad
 UV-\bar U\bar V=(U-\bar U)V+\bar U(V-\bar V).
 \tag{FTD14}
\]
The loop becomes the edge joining the two new vertices. Therefore every split preserves each original connected component and preserves at least one difference mark in it. No ordinary unmarked cycle can detach. All coefficients in this equality expansion are positive; no inequality is multiplied by an unknown-sign higher tensor.

There is at most one initial vertex above degree four. A sixth vertex has eight odd allocations and at most two difference terms each, hence at most sixteen branches. An eighth vertex has thirty-two allocations and at most two difference terms each. Its branch has at most one sixth vertex; therefore at most \(64\cdot16=1024\) final branches suffice. The same bound covers an ordinary high tensor produced during the difference expansion. All final degrees are two or four; there are at most two fourth vertices, and all ordinary fourth tensors \(P,\bar P\) are entrywise nonnegative.

For clarity, the only possible terminal configurations with two fourth vertices, apart from the already nonnegative \(Sd^2\) term, originate as follows. The monomials \(d\langle a,p\rangle\) and \(b\|p\|^2\) have two \(D\)'s and a \(B\). The reduction of \(\langle a,u\rangle\) can give one \(D\), one ordinary fourth tensor and the original \(B\), all in a single connected component. The reduction of \(\langle p,r\rangle\) can give either two \(D\)'s and an ordinary second matrix, or one \(D\), an ordinary fourth tensor and a \(B\); again the original dot-product component stays connected. These are exhaustive from the fourteen displayed monomials. In particular, one \(D\) and one ordinary fourth tensor in a four-edge component with a detached \(B\) loop occurs only in the excluded \(St\) term; it is not silently estimated below.

### 4.2 One fourth difference

If a lone \(D\) has a self-loop, its relevant entry is
\[
 D_{abjj}=2(A_{aj}A_{bj}-\bar A_{aj}\bar A_{bj})\ge0.
 \tag{FTD15}
\]
Its entire contraction with entrywise nonnegative remaining factors is nonnegative. If there is no such loop and no other fourth vertex, its connected component consists of two returning paths through degree-two vertices; it uses at least four edges. Choose a cross pairing between these two paths in the fixed-pair bound for \(\bar P\). Since \(D=P-\bar P\), this gives a lower bound minus twice a single matrix cycle containing every edge of the component. It never creates a detached ordinary trace.

Any such negative component among the nonretained monomials contains at least one \(B\). To see the only possible exception, a component with just one original difference mark must initially be a single higher difference with all its arguments traced. A fourth or sixth such component has only two or three edges and cannot contain the present loop-free fourth vertex after reduction. The only four-edge possibility is the fully traced \(\delta_8\) already retained in \(St\). Components with multiple original marks retain another difference, which here must be a \(B\).

For a component with \(m\) edges and one \(B\), entrywise enlargement of all other second matrices gives a cycle bounded by \(\operatorname{tr}(BA^{m-1})\). With at least two \(B\)'s the cycle is at most \(\tau\): cut at two of them and use \(|\operatorname{tr}(BM BN)|\le\|BM\|_{\rm HS}\|BN\|_{\rm HS}\le\tau\), as all intervening matrix products are contractions. Here \(m=4\) or \(5\). In the four-edge case the only remaining edge forms a separate \(B\) loop, by the component mark property. Thus the possible negative costs are at most
\[
 2S\operatorname{tr}(BA^3),\quad 2S\tau,
 \quad 2\operatorname{tr}(BA^4),\quad 2\tau.
 \tag{FTD16}
\]

### 4.3 Two fourth vertices: all connected five-edge cases

If the remaining second vertex is a detached loop, it must be a \(B\) loop. The two fourth tensors are both \(D\) by the explicit origin list above. Their four-edge connected contractions are \(\|D\|^2\) or \(\|E\|^2\); disconnected fully traced factors are also nonnegative by FTD15. This case has no negative cost.

Otherwise the degrees of a connected component are \((4,4,2)\). The second vertex \(M\) has no self-loop. The degree equations leave exactly three topologies: neither fourth vertex has a loop (four paths between them, one subdivided by \(M\)); one fourth vertex has a loop (two cross edges, and an \(M\)-return path at the other vertex); or both have a loop (a triangle of their partial traces and \(M\)). This list follows by assigning the two half-edges of \(M\) either one to each fourth vertex or both to the same one. It includes parallel edges and all physical coincidences.

First take two \(D\)'s. In the no-loop case the value is a quadratic form of \(M\) on one index of \(D\). For \(M=A\) or \(\bar A\), it is nonnegative by positive semidefiniteness. For \(M=B\), it is at least \(-\|D\|^2\), since \(\|B\|_{\rm op}\le1\). With loops at both fourth vertices, all entries of the partial matrix \(E\) and of \(M\) are nonnegative, so the contraction is nonnegative.

With exactly one loop the value is
\[
 \langle E,D_M\rangle,\qquad
 (D_M)_{ab}=\sum_{c,d}D_{abcd}M_{cd}.
\]
For an ordinary \(M\le A\), the cross fixed-pair bound gives
\[
 \langle E,D_M\rangle
 \ge-2\operatorname{tr}(E\bar A M\bar A)
 \ge-2\operatorname{tr}(EA^3)
 \ge-8\operatorname{tr}(BA^4).
 \tag{FTD17}
\]
The last step uses the entrywise bound \(E=2(A^2-\bar A^2)=2(AB+B\bar A)\le2(AB+BA)\), and cyclicity of the finite trace. It does not require \(E\) to be positive semidefinite. For \(M=B\), the Hilbert–Schmidt bound instead gives
\[
 \langle E,D_B\rangle
 \ge-2\|E\|_{\rm HS}\|\bar A B\bar A\|_{\rm HS}
 \ge-\|E\|_{\rm HS}^2-\tau.
 \tag{FTD18}
\]

Next take one \(D\) and one ordinary fourth tensor \(P_*\), with covariance \(A_*=A\) or \(\bar A\). The origin list shows that the second vertex is necessarily \(B\), and the entire graph is connected. If \(D\) has a loop, all remaining factors are entrywise nonnegative. If only \(P_*\) has a loop, its partial trace is \(2A_*^2\); the same cross bound gives a lower bound
\[
 -4\operatorname{tr}(A_*^2\bar A B\bar A)
 \ge-4\operatorname{tr}(BA^4).
 \tag{FTD19}
\]
If neither fourth vertex has a loop, the value is \(\langle D,B\cdot P_*\rangle\), where \(B\) acts on one index. Two different fixed-pair bounds on the product of the two ordinary fourth tensors imply
\[
 \begin{split}
 \|B\cdot P_*\|_{\rm HS}^2
 &=\sum_{e,f}(B^2)_{ef}\sum_{b,c,d}(P_*)_{ebcd}(P_*)_{fbcd}\\
 &\le4\sum_{e,f}(B^2)_{ef}(A_*^4)_{ef}
 \le4\operatorname{tr}(B^2A^4)\le4\tau.
 \end{split}
 \tag{FTD20}
\]
For the middle contraction, use \((P_*)_{ebcd}\le2(A_*)_{eb}(A_*)_{cd}\) and \((P_*)_{fbcd}\le2(A_*)_{fc}(A_*)_{bd}\); summing \(b,c,d\) gives \(4(A_*^4)_{ef}\). The last inequality uses the positive-semidefinite matrices \(B^2,A^4\) and \(\|A^4\|_{\rm op}\le1\), not positivity of \(B\). Cauchy–Schwarz then yields
\[
 \langle D,B\cdot P_*\rangle\ge-2\|D\|\sqrt\tau
                                  \ge-\|D\|^2-\tau.
 \tag{FTD21}
\]
Ordinary fourth tensors without any \(D\) have no negative entries. If a disconnected graph has two fourth vertices in separate components, any negative loop-free \(D\) component would already use four edges, leaving too few for the other fourth vertex; thus the foregoing list also covers all possible negative disconnected cases.

### 4.4 A finite explicit constant

Each terminal contraction not retained in FTD13 is now at least \(-8\mathfrak C_C\). All expansions in §4.1 were exact equalities before these terminal inequalities. There are at most fourteen monomials, each coefficient after the factor 384 is at most 384, at most 105 Wick pairings per monomial, and at most 1024 final equality branches. Thus the deliberately coarse fixed choice
\[
 K=10^{12}>384\cdot14\cdot105\cdot1024\cdot8
 \tag{FTD22}
\]
suffices. The count is a finite upper bound from the displayed labelled allocations and degree cases, not a computer enumeration. Combining it with the positive parts and the exactly retained \(St\) term proves the complete pointwise estimate
\[
 \boxed{\quad
 \mathcal J_C\ge16S_C^5+2S_CT_8(C)-K\mathfrak C_C.
 \quad}
 \tag{FTD23}
\]
It applies to each actual component of every model in FTD1. The signed jet itself is not asserted to be pointwise nonnegative.

## 5. The retained trace is an exact fourth-tensor deficit

For one ordinary zero-field domain define
\[
 \mathcal P(A,P)=\sum_{i,j,\ell,m}A_{ij}A_{\ell m}P_{ij\ell m},
 \qquad \Psi(A,P)=6\mathcal P(A,P)+\|P\|_{\rm HS}^2.
\]
The constant-square identity FTD14 gives the exact fully traced eighth cumulant
\[
 \sum_{i,j,\ell,m}U_8(s_i,s_i,s_j,s_j,s_\ell,s_\ell,s_m,s_m)
 =144\operatorname{tr}A^4+48\mathcal P(A,P)+8\|P\|^2
 =144\operatorname{tr}A^4+8\Psi(A,P).
 \tag{FTD24}
\]
Here is the labelled calculation. Split at the first repeated pair \(s_i,s_i\). The \(1+5\) and \(5+1\) allocations give twelve copies, after ordered summation, of \(A_{ij}U_6(s_i,s_j,s_\ell,s_\ell,s_m,s_m)\). The old exact repeated sixth identity gives \(8\operatorname{tr}A^4+4\mathcal P(A,P)\) for each copy. Among the twenty \(3+3\) allocations, eight select one occurrence from each of the other three pairs and give \(\|P\|^2\). The other twelve have multiplicities \((2,1,0)\); each gives \(4\operatorname{tr}A^4\), using \(P_{abjj}=2A_{aj}A_{bj}\). Thus the cycle coefficient is \(12\cdot8+12\cdot4=144\), with the other two coefficients as displayed. This argument keeps all physical collisions and works unchanged for zero-extended deleted observables.

Subtracting the two ordinary-domain formulas yields
\[
 T_8(C)=144\operatorname{tr}(A^4-\bar A_C^4)
             +8\{\Psi(A,P)-\Psi(\bar A_C,\bar P_C)\}.
 \tag{FTD25}
\]
The cycle difference is nonnegative by entrywise comparison. No sign is assumed for the difference of \(\Psi\). The exact actual quantity left in the original law is
\[
 \mathcal W_k:=E_{Q_k}\!\left[
 S_C\{\Psi(\bar A_C,\bar P_C)-\Psi(A,P)\}_+\right].
 \tag{FTD26}
\]
This definition does not modify the law, select a favorable component, or replace the original two current priors. It is a finite expectation for every finite model.

The completed FEC finite theorem gives \(E_{Q_k}\mathcal J_C=\Delta^4\Phi_k(0)/F_k\le73368\theta_4\). Combining FTD10, FTD23 and FTD25, and using \((T_8)_-\le8\{\Psi(\bar A,\bar P)-\Psi(A,P)\}_+\), proves
\[
 \boxed{\quad
 E_{Q_k}S_C^5\le
 \frac{73368\theta_4+K E_{Q_k}\mathfrak C_C}{16}+\mathcal W_k
 \le C_*+\mathcal W_k,
 \qquad C_*:=\frac{73368+259K}{16}.
 \quad}
 \tag{FTD27}
\]
This is a conditional uniform fifth-moment estimate with one precisely specified remaining deficit. All other costs in the complete fourth trace have been paid under the same original \(Q_k\).

## 6. What is paid, and what remains

One elementary attempt to finish FTD27 gives only a volume-sensitive bound. The two cross fixed-pair estimates give
\[
 0\le\mathcal P(A,P)\le2\operatorname{tr}A^4,
 \qquad \|P\|^2\le4\operatorname{tr}A^4,
 \qquad 0\le\Psi(A,P)\le16\operatorname{tr}A^4.
 \tag{FTD28}
\]
For the squared-tensor bound, multiply two different fixed-pair upper bounds; their four covariance factors form one four-edge cycle after summation. Using the old \(E_{Q_k}S_C\le1\), FTD28 gives only
\[
 \mathcal W_k\le16\operatorname{tr}A^4,
 \qquad E_{Q_k}S_C^5\le C_*+16\operatorname{tr}A^4.
 \tag{FTD29}
\]
The spectral constraint does not supply a uniform bound for this global trace across all finite models. This is the concrete failure of that coarse attempt, not a counterexample to a stronger actual-root estimate. We have not proved \(\Psi\) monotone under deletion, nor paid \(\mathcal W_k\) by a different rooted response. General Ursell coupling monotonicity, a full higher-order selected-pair inequality, or a source-independent trace bound cannot be inserted at this point.

If a later argument bounds the actual \(\mathcal W_k\) uniformly over a chosen family, FTD27 immediately supplies a uniform fifth occupation moment and hence fourth-occupation uniform integrability by \(E[S_C^4\mathbf1_{S_C>R}]\le E[S_C^5]/R\). That is an implication with its premise displayed, not a claim that the premise has been proved. The already proved unconditional payments are FTD8–10 and FTD23; FTD24–27 identify and isolate the remaining factor.

Everything here is finite volume at zero field and uses only finite jets. No infinite-current, critical, source-weighted, scale, or observation-time limit is interchanged. In particular, the scope readings of CTP/C4D do not license a new fifth-moment passage. There is no claim about a positive critical fourth deficit, non-Gaussian amplitude, pure-power normalization, full real-mesh convergence, full Schwartz mixed moments, OS/clustering, separated smooth kernels, or conformal covariance. The original conjunction remains OPEN.

## 7. Sources, formation and review boundary

The direct old law, repeated-spin and fourth-tensor inputs are QTM1–22 and QFM1–28 of Ising 3.3.9. Their exact complete main/review bytes, plus QFM's actual acceptance, were personally read by this author in the immediately preceding P70 source preparation at fixed remote ref `70b71b85b207307ffb5df0e468de5aba52c4839e`. The new proof additionally reread the operative QFM portions. The precise paths, hashes, actual reading ranges and new-step map are in `author-source-ledger.json`; old review labels do not substitute for those readings.

The FEC finite right budget is the separately formed root-authored proof `p69-five-edge-contraction/five-edge-rooted-cumulant-contraction.md`, blob `60f14d858ae60af17cd2fa183358d6675244c8f4`. Its four frozen author objects, b's three complete independent review objects, and root's actual acceptance were all personally read in full before use here. The FEC author acceptance is blob `98c36ff4203a377695d12776b4a0dee64f959004`. This author did not form, repair or review FEC and adds zero votes to it. The direct FM6 main and complete review were personally read for the preceding source preparation; the present new left proof uses no new sixth matching theorem beyond the adopted FEC dependency.

The parent assigned only the next original-root left-side goal and source scope. All formulas, constants, term classification and proofs new to this note were formed by /root/peer_audit_c. Before freeze the parent received progress/scope descriptions, not a request for mathematical repair. No other agent received the new unfinished formulas or supplied their derivation. Prior c roles, including authorship of SV/FCB/BCV and review of other later adopted finite results, confer no independent vote on this new note; none of those unrelated results is a premise here. The FEC handoff is disclosed as the completed dependency, rather than treating knowledge of it as coauthorship of this left proof.

No mathematical program, symbolic algebra, finite-model search, numerical experiment, simulation, or received checker was run for this argument. Python was used only through `uv run --offline python` for file identity, source-record and real-clock administration. Only new scratch objects for this note are written. Prior freezes, source files, canonical research, other units and remote objects remain unchanged; AGENTS2 was not read. The complete author objects will be actually read back before their real-clock freeze. A new designated noncontributor must independently read this entire frozen proof before any review is counted.
