# Four single-lower cycle endpoints and an original-product threshold

Ising 3.3.6. New finite author result by /root/peer_survey_early, with /root participating in development and supplying the endpoint direction. This manuscript is not an independent review of GC and has not yet received a separate nonauthor review at its author freeze. All calculations below are analytic.

**Result.** With the actual original-J cycle data fixed, the GC coefficient function is nonnegative on the relaxed segment \((r,1,1,1)\) as soon as \(r\ge z_{P,01}z_{P,10}\). Since the native tight lower endpoint is at least this original product, all four endpoints with exactly one lower coordinate are nonnegative. The proof below reconstructs the physical covariance identity, gives an explicit positive decomposition, and states the zero-product extension. The eleven endpoint signs with at least two lower coordinates remain open.

## 1. Exact intake and the physical covariance

The entire 504-LF / 29869-byte GC manuscript was read, including GC1–32 and its formation/scope statements:

- general-cycle-coefficient-investigation/general-cycle-coefficient-reduction.md, SHA256 **dfa5eb57dec7aeec49fe36c55574faa1cb4eb5d10e4806e281af46421a71d0fa**, Git blob **b96831fec114fca8f87fddf6f0f1248185eccf6a**.
- Root's entire 110-LF / 6136-byte all-upper development was also read: cyclic-coefficient-followup/all-upper-endpoint-development.md, SHA256 **7003e459a771d49989d3122e493e3bea61de2d14fd1ace51d928b1e6716b9c87**, Git blob **9d0dd7da13419126ab4ee8d6516606fa36da442d**.

At this manuscript's intake, GC was an author-frozen input under separate review, not an accepted independent vote supplied to this development. Its elementary finite-cycle identity is reconstructed here before use. No GKS inequality or other external correlation theorem is needed for this manuscript. No deeper source was read recursively during the CE task.

Let a finite simple cycle have original finite nonnegative strengths \(J_e\), distinct roots i,j, and the two arcs P,Q. Put \(u_e=\tanh J_e\), \(t_e=\tanh(2J_e)=2u_e/(1+u_e^2)\). Two independent original free zero-field replicas determine \(\eta=\sigma\sigma'\), \(D=\{\eta=-1\}\), and
\[
 K=1_{\{i,j\in D\}}\langle s_i s_j\rangle^f_{G[D],2J,0}
  +1_{\{i,j\in D^c\}}\langle s_i s_j\rangle^f_{G[D^c],2J,0}.
 \tag{CE1}
\]
The induced sector model uses twice these same original strengths. A missing or disconnected root pair contributes zero. For two even vertex sets A,B, choose edge sets T,U with boundaries A,B, and put \(Y=\sigma_A\sigma'_B\), \(R=T\triangle U\).

Indeed, at fixed overlap, substituting \(\sigma'_x=\eta_x\sigma_x\) in the pair Boltzmann weight gives \(\exp\{\sum_{xy}J_{xy}\sigma_x\sigma_y(1+\eta_x\eta_y)\}\). Cross-sector interactions vanish and each same-sector interaction is exactly \(2J_{xy}\). The two free zero-field sectors are independent. It follows that \(E(\sigma_i\sigma_j\mid\eta)=K\), including different root colors by sector spin-flip symmetry. In particular \(EK\) is the original root correlation, with no new overlap law.

Write \(p=u_P,\ q=u_Q,\ a_*=t_P,\ b_*=t_Q,\ D_0=(1+pq)^2,\ g=(p+q)/(1+pq)\). For each F=P,Q set
\[
 x_F=u_{T\cap F},\quad\bar x_F=u_{F\setminus T},\quad
 y_F=u_{U\cap F},\quad\bar y_F=u_{F\setminus U},
 \quad \alpha_F=x_Fy_F+\bar x_F\bar y_F,\quad
 \beta_F=x_F\bar y_F+\bar x_Fy_F,
\]
\[
 c_F=\prod_{e\in F}(1+u_e^2)/2,\qquad
 N=(x_Px_Q+\bar x_P\bar x_Q)(y_Py_Q+\bar y_P\bar y_Q).
 \tag{CE2}
\]
Empty products are one. Independently distributed original bond signs of means \(u_e\), conditioned in each replica on cycle parity +1, together with an independent fair root spin, represent the original spin law. Even characters depend only on the bond signs. Each replica parity normalizer is \((1+pq)/2\); projecting the original product on arc P gives \(EK=g\). The four double-parity projection terms leave denominator \(D_0\). If \(I_F\) means all overlap bonds of arc F are +1, the one-edge projection factors are \((1+u_e^2)/2\) for equal T/U parity and \(u_e\) otherwise. Consequently
\[
 D_0E(I_PY)=c_P\{t_{R\cap P}\alpha_Q+t_{P\setminus R}\beta_Q\},
 \quad
 D_0E(I_QY)=c_Q\{t_{R\cap Q}\alpha_P+t_{Q\setminus R}\beta_P\},
\]
\[
 D_0E(I_EY)=2c_Pc_Q(t_R+t_{E\setminus R}),\qquad
 D_0EY=N,\quad EK=g.
 \tag{CE3}
\]
In the all-cycle expression, the two equal replica parity flips each give \(c_Pc_Qt_R\), and the two unequal flips each give \(c_Pc_Qt_{E\setminus R}\), explaining the factor 2. Proper connected cycle sectors are paths, while the all-cycle sector has root correlation \((a_*+b_*)/(1+a_*b_*)\). Thus
\[
 K=a_*I_P+b_*I_Q-\frac{a_*b_*(a_*+b_*)}{1+a_*b_*}I_E.
 \tag{CE4}
\]
Put \(r=t_{R\cap P},s=t_{P\setminus R},v=t_{R\cap Q},w=t_{Q\setminus R}\), so \(a_*=rs,b_*=vw\). Using \(a_*c_P=p,b_*c_Q=q\), CE3–4 give exactly
\[
 \mathcal F(r,s,v,w):=D_0\operatorname{Cov}(K,Y)
 =p(r\alpha_Q+s\beta_Q)+q(v\alpha_P+w\beta_P)
 -2pq\frac{(rs+vw)(rv+sw)}{1+rsvw}-gN.
 \tag{CE5}
\]
This verifies the actual GC7 normalization and sign at the physical coordinates. At relaxed coordinates it defines an algebraic function with the original data held fixed; it is not a newly chosen probability law.
Write \(H(r,s,v,w)=(rs+vw)(rv+sw)/(1+rsvw)\) for the quotient in CE5.

## 2. The single-lower face and a weaker sufficient threshold

For type bits \(\alpha,\beta\in\{0,1\}\), let \(z_{F,\alpha\beta}=\prod_{\{e\in F:(1_T(e),1_U(e))=(\alpha,\beta)\}}u_e\), including the empty product one. The eight type products determine all original quantities in CE2 and CE5. The four tight lower values are
\[
 \ell_r=\phi(z_{P,01})\phi(z_{P,10}),\quad
 \ell_s=\phi(z_{P,00})\phi(z_{P,11}),\quad
 \ell_v=\phi(z_{Q,01})\phi(z_{Q,10}),\quad
 \ell_w=\phi(z_{Q,00})\phi(z_{Q,11}),\qquad
 \phi(u)=\frac{2u}{1+u^2}.
\]
For \(\varepsilon\in\{0,1\}^4\), define \(\Phi_\varepsilon(\boldsymbol z)=\mathcal F_{\boldsymbol z}(\boldsymbol t_\varepsilon)\), choosing coordinate \(\ell_j\) when \(\varepsilon_j=0\) and coordinate 1 otherwise. These are continuous rational functions on \([0,1]^8\): their only additional denominators are \(1+z^2\), and CE5's denominators are at least one. This definition does not assume their signs.

First assume the eight original type products are positive. Set \(L_{F,\alpha\beta}=-\log z_{F,\alpha\beta}\ge0\), and
\[
 x=L_{P,00}-L_{P,11},\quad y=L_{P,01}-L_{P,10},\quad
 x'=L_{Q,00}-L_{Q,11},\quad y'=L_{Q,01}-L_{Q,10}.
 \tag{CE6}
\]
Direct multiplication gives \(\alpha_P=2p\cosh x,\beta_P=2p\cosh y\), their Q analogues, and \(N=2pq\{\cosh(x+x')+\cosh(y+y')\}\). Since \(H(r,1,1,1)=r+1\), CE5 divided by \(2pq>0\) is
\[
 F_r=\cosh x+\cosh y+\cosh y'-1
       +r(\cosh x'-1)
       -g\{\cosh(x+x')+\cosh(y+y')\}.
 \tag{CE7}
\]
Equivalently \(F_r=F_\uparrow-(1-r)(\cosh x'-1)\), as root proposed. The old all-upper inequality alone does not pay the subtracted term.

Define
\[
 a=|x|,\quad b=|y|,\quad c=|x'|,\quad d=|y'|,
 \quad \mathsf B=L_{P,01}+L_{P,10},\quad k=e^{-\mathsf B},\quad \ell=e^{-b}.
 \tag{CE8}
\]
Then \(0<k\le\ell\le1\). The other original group totals dominate a,c,d. Hence \(p\le e^{-a}k\), \(q\le e^{-c-d}\). The original correlation g is separately nondecreasing in p,q, since \(\partial_pg=(1-q^2)/(1+pq)^2\ge0\), with the analogous q derivative. Replacing signed sums by the corresponding sums of absolute values increases their coshes and can only lower CE7. Compressing the other three group totals to a,c,d increases g and also lowers it. Finally, whenever \(r\ge k\), replacing r by k lowers its nonnegative multiplier \(\cosh c-1\). It therefore suffices to prove
\[
 G(a,b,c,d;k):=\cosh a+\cosh b+\cosh d-1+k(\cosh c-1)
 -\frac{ke^{-a}+e^{-c-d}}{1+ke^{-a-c-d}}
       \{\cosh(a+c)+\cosh(b+d)\}\ge0
 \tag{CE9}
\]
for \(a,b,c,d\ge0\) and \(0<k\le e^{-b}\). The next section proves precisely this statement.

## 3. An explicit positive decomposition

Put \(h=e^{-a},z=e^{-c},t=e^{-d},q_0=zt\), all in (0,1], and \(E_0=\cosh(b+d)\). Let \(G_0=G(0,b,c,d;k)\). Directly expanding the terms containing a gives
\[
 (1+hkq_0)G
 =h(1+kq_0)G_0
       +A(h^{-1}-h)+B_0(1-h)+E\,h(1-h),
 \tag{CE10}
\]
\[
 A=\frac{1-t}{2},\qquad E=\frac{kz(1-t)}{2},
\]
\[
 B_0=(1-z)(\cosh b-k)
   +\frac{1-t}{2}
       \left\{\frac{1-t}{t}+z[\ell(1+t)-k]\right\}\ge0.
 \tag{CE11}
\]
Every term in CE11 is nonnegative because \(k\le\ell=e^{-b}\). To verify CE10 without a sign shortcut, write \(T=\cosh b+\cosh d-1+k(\cosh c-1)\). Before collecting relative to \(h=1\), its right side is
\[
 A/h+B_0+
 h\left\{\frac{1-q_0e^{-c}}2+k(q_0T-E_0)\right\}
 -E h^2.
\]
Here \(B_0=T-q_0E_0-k(e^c-q_0)/2\), which reduces to CE11. Thus no unknown sign of the h coefficient is used. It remains to prove \(G_0\ge0\).

Let \(M=\cosh b+\cosh d-k\). Multiplying by the positive denominator gives a concave quadratic in z:
\[
 P(z):=(1+kzt)G_0
 =P_0+zt(kM-E_0)-\frac t2(1-k^2)z^2
 =(1-z)P_0+zP_1+\frac t2(1-k^2)z(1-z).
 \tag{CE12}
\]
Its two endpoint values have the following exact nonnegative forms:
\[
 2tP_0
  =1-\frac{k}{\ell}
      +t(\ell^{-1}-k)+t(\ell-k)(1-kt)\ge0,
 \tag{CE13}
\]
\[
 P_1=(1+E_0)\frac{(\ell-k)(1-t^2)}{1+\ell t}\ge0.
 \tag{CE14}
\]
For CE13, \(P_0=M-kE_0-\tfrac t2(1-k^2)\), and expanding the two coshes gives the displayed factorization. For CE14, at c=0 use the exact identity
\[
 \cosh b+\cosh d
   =\frac{\ell+t}{1+\ell t}\{1+\cosh(b+d)\}.
\]
The difference of its numerator after multiplying by \(1+kt\) and that for \((k+t)\{1+\cosh(b+d)\}\) is \((\ell-k)(1-t^2)/(1+\ell t)\) times the same positive factor. CE12–14 imply \(G_0\ge0\). CE10–11 then imply CE9. All zero coefficients and the cases a,b,c,d=0 are included; only positive exponential variables have been divided by.

## 4. Consequence for the tight endpoints, symmetries and scope

The single-lower r endpoint has
\[
 r_{\min}=\phi(z_{P,01})\phi(z_{P,10}),\qquad
 \phi(u)=\frac{2u}{1+u^2}\ge u\quad (0\le u\le1).
 \tag{CE15}
\]
Thus \(r_{\min}\ge z_{P,01}z_{P,10}=k\). Every actual native product on that group is also at least k because \(t_e\ge u_e\), although CE7 concerns a relaxed segment with the other three coordinates upper. CE7–14 prove nonnegativity of the entire segment \((r,1,1,1)\) for \(k\le r\le1\), with the eight original products fixed. They prove in particular
\[
 \Phi_{(0,1,1,1)}(\boldsymbol z)\ge0.
 \tag{CE16}
\]
The four endpoint conclusions extend to zero original products by continuity of the original rational CE5 and the endpoint functions just defined. The whole-segment claim also extends: for a boundary tuple and any \(r\ge k\), approximate the tuple by positive ones and set \(r_n=\max\{r,k_n\}\le1\), so \(r_n\to r\). At that boundary do not divide by pq or take divergent logarithms.

Two exact relabelings transfer CE16. Exchanging the two arcs sends \((r,s,v,w)\) to \((v,w,r,s)\), exchanges p,q and the P/Q character data, and leaves CE5 unchanged. Replacing U by \(E\setminus U\) represents the same even vertex set B and the same original character (cycle parity is +1). It exchanges \(\alpha_F,\beta_F\), sends \((r,s,v,w)\) to \((s,r,w,v)\), and leaves N and g unchanged. These two transformations act transitively on the four coordinates and preserve the corresponding original two-type thresholds. Therefore all four endpoints with exactly one lower coordinate are nonnegative:
\[
 \Phi_{(0,1,1,1)},\quad
 \Phi_{(1,0,1,1)},\quad
 \Phi_{(1,1,0,1)},\quad
 \Phi_{(1,1,1,0)}\ \ge0
 \quad\text{on }[0,1]^8.
 \tag{CE17}
\]
This is four additional signs beyond the all-upper author result. It does not assert signs of the eleven endpoints with at least two lower coordinates, or the unrestricted-cycle coefficient property. At an endpoint the function is the limit of physical finite-cycle coefficient numerators via the unchanged GC construction; no probability was attached to the relaxed parameters themselves. Even a future strictly negative coefficient would require a further complete physical multiplier argument before it constituted an arbitrary-exterior baseline counterexample.

## 5. Formation, source depths and preservation

The original all-upper proof is explicitly credited to root. Root also proposed investigating CE7 and the tight lower threshold; the weaker-threshold reduction and CE10–14 positive decomposition were developed analytically by the present author. Root subsequently read the complete checkpoint and participated in development checking. The GC authors and these root checks are not independent CE reviews. A separate nonauthor review must bind this final body.

The preserved first checkpoint is cycle-endpoint-followup/checkpoint-01.md, **168 LF / 9935 bytes**, SHA256 **dc0035bccd77bd289fb988c10745d537008d55f77e2057cd5e1c57ca2bda7a3a**. It contains CE1–17's proof and was completely read back. Before the present first author freeze, this full manuscript added an explicit theorem statement, the finite conditional-energy justification, endpoint definitions, the fair-root-spin and all-cycle parity explanation, the whole-segment zero-product extension and this formation section. These are author-stage additions; no prior frozen body is revised and no review is claimed for the checkpoint.

The two exact retained sources and their origins are bound in the companion ledger and manifest. Both main bodies were read completely: GC LF1–250 and LF251–504; the all-upper original LF1–110. The copies match their original files byte-for-byte. No independent GC report, deeper SQ/BG source, primary GKS proof, infinite-state source, newly published repository version or remote file was needed or freshly read for this argument. The finite duplication, parity projection and hyperbolic identities used here are given directly above. The existing GC realization discussion supplies the interpretation of endpoint values as limits of physical finite coefficient numerators; its necessity construction is not needed to prove CE17's signs.

The present author previously authored the AD/SQ/BG/TH results and independently reviewed several other unit proofs, including PN. These earlier roles supply no independent CE vote and no extra mathematical input here. No mathematical program, symbolic checker, enumeration, parameter scan, simulation, fit or Actions job was used. uv was used solely for exact file copying, byte/LF/CR counts, hashes and metadata. Only the new cycle-endpoint-followup/ files were written for this development. GC/BG/TH/PN frozen inputs, all repository files, Forum and other units are unchanged. AGENTS2 was not read. The original critical cubic non-Gaussian conformal-limit objective remains **OPEN**.
