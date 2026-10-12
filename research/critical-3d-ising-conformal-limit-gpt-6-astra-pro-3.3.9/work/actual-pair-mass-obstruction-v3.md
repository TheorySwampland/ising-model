# Actual pair likelihood mass: fixed-pair density comparisons and an explicit implementation of the KH obstruction

Ising **3.3.9**. Author candidate **APM-author-v3**, 2026-10-12 UTC. Mathematical author: `/root/repeated_sector_bounds`. This attribution/source revision has not yet received the final designated complete nonauthor review. Root requested investigation of the original general-graph actual Gram mass, then requested a reviewable account of the finite star obstruction; root supplied no formulas or proof steps for this candidate. The source-occupation agent has received result summaries but has not participated in this derivation. The same designated reviewer `/root/overlap_subdivision_review` is continuing one review across the recorded versions; no additional review vote is created.

## 1. Conclusion and the distinction that it requires

**Prior-result boundary.** Peer Ising 3.3.5 already proved the single-star likelihood factor and the weakly connected positive-source star-family obstruction in KH5–9 and its Section 6, in `mass-truncation-kernel-obstruction.md`. The present author independently derived the formulas below and froze v1/v2 before first finding and reading KH; that formation history is not a novelty claim. This revision attributes the mechanism and family principle to KH. It retains the two fixed-pair quantitative density comparisons and the present explicit implementation: constant full source, one time-independent parameter sequence, strict spectral margin, and an exact original current probability. The detailed comparison with the actually read old text is recorded in §8; no global priority assertion is made.

There is an explicit sequence of finite connected ferromagnetic **trees**, with strictly positive full sources and strictly positive rates, satisfying

\[
 w_i=1,\qquad q_iF_i\le w_i,\qquad
 \|\sqrt QG\sqrt Q\|_{\rm op}\le\frac{17}{30}<1,
 \tag{APM1}
\]

and a pair \(C_m=D_m\) in the positive support of the **original** current Gram law, such that

\[
 q(C_m)=\frac1{4m}\longrightarrow0,
 \qquad
 \mathfrak Z_{C_m,C_m}(t)
 :=E_{\rm actual}[R_{C_m}(h)^4]\longrightarrow\infty
 \quad\text{for every fixed }t>0.
 \tag{APM2}
\]

All observations in this expectation use one original Ising sample and one common actual output. The exact density denominator is the inverse **third** power; it is retained in every comparison below. The source is not concentrated at a fixed mark or deleted at any physical vertex. The pair has positive original \(Q_k\otimes Q_k\) weight and positive original Gram weight at every finite \(m\).

This disproves a volume-independent bound for **every individual pair**, even at an arbitrarily small fixed positive time. In particular, no bound by \(\exp\{c t[q(C)+q(D)]\}\), or by any function of \(q(C)+q(D)\) locally bounded near zero, can hold uniformly for all original pairs under APM1.

It does **not** disprove the requested original Gram-average bound

\[
 \mathcal L(t)=E_{\Pi_0}\mathfrak Z_{C,D}(t)\le C_0.
 \tag{APM3}
\]

Indeed, the independently reviewed peer forest theorem gives \(\mathcal L(t)\le1\) on every member of this very sequence, for every finite time. Thus the example identifies a real obstruction to one proposed *termwise payment*, while retaining the distinction between that payment and the actual averaged problem. General finite graphs, the moving posterior Hessian, the full actual fourth tensor, and the original three-dimensional non-Gaussian conformal scaling limit remain **OPEN** here.

## 2. The original finite laws and normalization

Let \(\mu\) be the zero-field Ising law on a finite loopless graph \(V\), with finite \(J_e\ge0\), and fix the full nonnegative source \(w_i\ge0\). Set

\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 e^{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i},
 \quad \zeta_U(h)=Z_U(h)/Z_U(0),\quad
 X=\sum_iw_i\sigma_i,
 \quad G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw.
\]

For any deletion set \(C\),

\[
 R_C(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
 \tag{APM4}
\]

This finite positive ratio is well-defined whether or not that particular set has current-component weight. The theorem APM2 will use only a positive-weight set in the original connected target graph. Auxiliary comparisons below sometimes evaluate APM4 for a set without component weight in an auxiliary graph; they do not form a replacement component probability or Gram law for it.

With the prescribed rates \(q_i\ge0\) and \(Q=\operatorname{diag}(q_i)\), the actual channel at time \(t\ge0\) is

\[
 Y_i=\sqrt{tq_i}\sigma_i+Z_i,\qquad
 h_i=\sqrt{tq_i}Y_i=tq_i\sigma_i+\sqrt{tq_i}Z_i,
 \tag{APM5}
\]

where \(Z_i\) are independent standard Gaussians independent of the one original spin sample. To compare a rate with zero, it is convenient to retain all finite coordinates: a zero-rate coordinate is independent pure noise and cancels from all density quotients. This full-space embedding does not change the experiment on its actual positive-rate coordinates.

Write \(p_q\) for the actual density of \(Y\), and \(p^0_{C,q}\) for the density on that same output space with spin law \(\mu_{V\setminus C}\), signals outside \(C\) unchanged, and signal zero on \(C\). If \(M_C=q(C)\), the exact quotient is

\[
 \boxed{
 \mathfrak Z^\mu_{C,D}(t;q)
 =e^{-t(M_C+M_D)}
  \int\frac{(p^0_{C,q})^2(p^0_{D,q})^2}{p_q^3}\,dy.
 }
 \tag{APM6}
\]

For example, \(p_q=\varphi_Ve^{-t\sum_iq_i/2}\zeta_V(h)\) and
\(p^0_{C,q}=\varphi_Ve^{-t(\sum_iq_i-M_C)/2}\zeta_{V\setminus C}(h)\), so the powers and the exponential in APM6 follow directly. This is the inherited RP/GL/ALB actual pair identity, restated to specify the law, not a new identity claimed by this note. It is not an annealed replica partition or a product of separate outputs for the two components.

For completeness the original component and Gram laws are as follows. Let \(W_{xk}(C)\) be the sum of two-current weights on the induced graph \(C\), with sources \((\{x\}\triangle\{k\},\varnothing)\), whose **complete union** is connected on \(C\) and contains both marked endpoints. When \(x=k\), the parity source cancels but the physical marked root remains. For \(F_k>0\),

\[
 Q_k(C)=\frac{\sum_xw_xW_{xk}(C)}{F_k}
       \frac{Z_{V\setminus C}(0)^2}{Z_V(0)^2}.
 \tag{APM7}
\]

This is the original probability law inherited from RP. No endpoint weight is changed with the field. Put

\[
 A=\sqrt QG\sqrt Q,\qquad
 B_C=\sqrt Q[G-\widetilde G_{V\setminus C}]\sqrt Q,
 \quad f_k=\sqrt{q_k}F_k,
 \quad g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}.
\]

The zero-field induced correlations are extended by zero on deleted vertices. Each \(B_C\) is symmetric and entrywise nonnegative; it is not assumed PSD. With all ordered indices and all repetitions included,

\[
 T_0=\sum_{kij}\kappa_{4,0}(X,\sqrt{q_k}\sigma_k,
          \sqrt{q_i}\sigma_i,\sqrt{q_j}\sigma_j)^2
    =4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{APM8}
\]

Only active roots \(f_k>0\) occur in this normalized law. An active pair has \(g_k(C,D)\ge q_k^2>0\); an active root therefore implies \(T_0>0\). A raw zero channel is never normalized. Every finite graph in the announced sequence has all sources and all rates positive, so no such degeneracy occurs in its target Gram law.

## 3. Two exact comparison lemmas for a fixed pair

The next two lemmas are elementary comparisons of the *original normalized actual density quotient*. They are not assertions about a new posterior component law, and they do not compare the Gram normalizers of different models.

### 3.1 Observations on a commonly deleted set

Let \(E\subset C\cap D\). Keep the finite spin model, source and all rates outside \(E\), and let \(\bar q\) agree with \(q\) outside \(E\) and equal zero on \(E\). This is an explicitly named auxiliary channel used only in the following inequality:

\[
 \boxed{
 \mathfrak Z^\mu_{C,D}(t;q)
 \ge e^{-2tq(E)}\mathfrak Z^\mu_{C,D}(t;\bar q).
 }
 \tag{APM9}
\]

**Proof.** Write the actual output as \((y_E,y_R)\), \(R=V\setminus E\). Its marginal \(p_R(y_R)\) does not depend on the rates on \(E\), and
\(p_q(y)=p_R(y_R)p_q(y_E\mid y_R)\). Since every vertex of \(E\) is deleted in both numerators,

\[
 p^0_{C,q}(y)=\varphi_E(y_E)p^0_{C,R}(y_R),\qquad
 p^0_{D,q}(y)=\varphi_E(y_E)p^0_{D,R}(y_R).
\]

For every \(y_R\), conditional Jensen applied to \(u\mapsto u^{-3}\) gives

\[
 \int\frac{\varphi_E(y_E)^4}{p_q(y_E\mid y_R)^3}\,dy_E
 =E_{\varphi_E}\left[
  \left(\frac{p_q(y_E\mid y_R)}{\varphi_E(y_E)}\right)^{-3}\right]
 \ge1,
 \tag{APM10}
\]

because the likelihood ratio in parentheses has \(\varphi_E\)-mean one. All densities are strictly positive, and the finite-spin Gaussian integrals are finite. Substituting into APM6 leaves exactly the exterior quotient for \(\bar q\); its exponential differs by \(e^{-2tq(E)}\). This proves APM9. No auxiliary \(\Pi_0\), no normalized root at a zero rate, and no factorization of the two actual outputs is used.

### 3.2 An interaction change removed from both exterior laws

Let \(\widetilde\mu\) be another finite model on the same vertices, obtained by adding an interaction \(V(\sigma)\), so
\(d\widetilde\mu/d\mu=e^V/E_\mu e^V\). Suppose the induced deleted laws on \(V\setminus C\) and \(V\setminus D\) are unchanged. For example, this holds when every added pair edge has both endpoints in \(C\cap D\). Let
\(\Omega=\max V-\min V\). Keep exactly the same observation rates in the two channels. Then

\[
 e^{-\Omega}\le\frac{d\widetilde\mu}{d\mu}\le e^\Omega,
 \quad
 e^{-\Omega}\le\frac{\widetilde p_q(y)}{p_q(y)}\le e^\Omega,
\]
\[
 \boxed{
 e^{-3\Omega}\mathfrak Z^\mu_{C,D}(t;q)
 \le\mathfrak Z^{\widetilde\mu}_{C,D}(t;q)
 \le e^{3\Omega}\mathfrak Z^\mu_{C,D}(t;q).
 }
 \tag{APM11}
\]

The output inequalities follow by averaging the prior density-ratio bounds against the common Gaussian kernel. The two numerator densities in APM6 are identical by hypothesis; the denominator is its third power. This proves APM11 without dropping a normalizer. For added ferromagnetic edges of total coupling
\(H=\sum_e\Delta J_e\), \(\Omega\le2H\), so the factors may be replaced by \(e^{\pm6H}\). In particular the constant here is six, not a product of separately bounded factors that would obscure the common denominator.

This lemma is a paid finite perturbation comparison for a fixed pair. It gives no comparison between the original \(Q_k,\Pi_0,T_0\) of the two models; those quantities must not be silently carried through this inequality.

## 4. The exact three-vertex star mass: the KH mechanism

Take a center \(0\) and two leaves \(1,2\). Both edge parameters are
\(\theta=\tanh J=1/2\). There is no leaf-leaf edge. Set
\(w_0=w_1=w_2=1\), fix leaf rates \(q_1=q_2=1/4\), and first use the auxiliary center rate \(q_0=0\). Put \(C=D=\{0\}\).

The zero-field leaf correlation is \(G_{12}=\theta^2=1/4\). Since the induced two-leaf model is independent,

\[
 \zeta_V(0,h_1,h_2)
 =\cosh h_1\cosh h_2
    \left(1+\frac14\tanh h_1\tanh h_2\right),
 \qquad
 \zeta_{V\setminus C}(h)=\cosh h_1\cosh h_2,
\]
\[
 R_C(0,h_1,h_2)
 =\left(1+\frac14\tanh h_1\tanh h_2\right)^{-1}.
 \tag{APM12}
\]

Here and below the center with zero observation rate is an auxiliary channel for a well-defined pair likelihood, not an active Gram root used at zero rate. All target members constructed in §5 have positive center rates.

Set \(v=t/4\). Under the actual channel, the two magnitudes \(a_i=|h_i|\) are independent folded \(N(v,v)\) random variables, independent of the original spin sample. Conditional on \(a_i\) and \(\sigma_i\), their signs \(\varepsilon_i\) obey
\(P(\varepsilon_i\mid a_i,\sigma_i)=(1+\varepsilon_i\sigma_i\tanh a_i)/2\).
Consequently, with

\[
 b=\frac14\tanh a_1\tanh a_2,
\]

the actual joint sign law and the conditional pair mass are

\[
 P(\varepsilon_1,\varepsilon_2\mid a_1,a_2)
    =\frac14(1+b\varepsilon_1\varepsilon_2),
\]
\[
 \boxed{
 E_{\rm actual}[R_C^4\mid a_1,a_2]
  =\frac12[(1+b)^{-3}+(1-b)^{-3}]
  =\frac{1+3b^2}{(1-b^2)^3}.
 }
 \tag{APM13}
\]

The power three comes from the actual sign-density factor multiplying the fourth power of the likelihood. Replacing the signs by fair independent signs would give a different quantity. Likewise, the magnitudes in this formula have the original product folded \(N(v,v)\) law before any pair normalization; no \(N_{CD}\)-tilted amplitude law has been substituted.

Define the explicit scalar

\[
 z(t)=E_{a_1,a_2\ {\rm independent}\ |N(t/4,t/4)|}
       \frac{1+3b^2}{(1-b^2)^3}.
 \tag{APM14}
\]

For every finite \(t>0\), \(0<b<1/4\) almost surely, so

\[
 1<z(t)\le\frac{4864}{3375}<\infty.
 \tag{APM15}
\]

The upper constant is the value of the increasing rational function at \(b=1/4\). Strict positivity of the gap follows on a set of full measure; no quadrature or numerical estimate of that gap is needed. At \(t=0\), \(z(0)=1\).

### 4.1 Actual continuity and positive-rate roots

Let the center rate be \(\epsilon>0\). APM9 gives the stronger useful estimate

\[
 \mathfrak Z^{\rm star}_{\{0\},\{0\}}(t;
                   \epsilon,1/4,1/4)
 \ge e^{-2t\epsilon}z(t).
 \tag{APM16}
\]

Thus the zero-rate computation already produces a strict mass greater than one at sufficiently small **positive** center rate for every fixed \(t>0\).

The actual continuity at \(\epsilon=0\) can also be verified directly. With
\(u_i=\tanh h_i\), exact star expansion gives

\[
 \frac{\zeta_V(h)}{\zeta_{\{1,2\}}(h)}
 =\cosh h_0\left(1+\frac14u_1u_2\right)
   +\frac12\sinh h_0(u_1+u_2).
\]

For \(A_*=1+u_1u_2/4\) and \(B_*=(u_1+u_2)/2\),

\[
 A_*^2-B_*^2=(1-u_1^2/4)(1-u_2^2/4)\ge(3/4)^2,
 \qquad A_*>|B_*|.
\]

Minimization over the real number \(h_0\) therefore gives
\(\zeta_V(h)/\zeta_{\{1,2\}}(h)\ge3/4\), or \(R_C(h)^4\le(4/3)^4\), at every real field. Couple all channels with the same spin sample and Gaussian noises. Then
\(h_0(\epsilon)=t\epsilon\sigma_0+\sqrt{t\epsilon}Z_0\to0\) almost surely, while the two leaf fields remain unchanged. Finite-partition continuity and the displayed bound prove

\[
 \lim_{\epsilon\downarrow0}
 \mathfrak Z^{\rm star}_{\{0\},\{0\}}(t;
                   \epsilon,1/4,1/4)=z(t).
 \tag{APM17}
\]

No normalized root Gram measure at \(\epsilon=0\) is passed through this limit. For every \(\epsilon>0\), the full-source original singleton mass is
\(Q_0(\{0\})=(1-\theta^2)^2/F_0=9/32>0\), with \(F_0=2\), and the root is active. The same missing-cost effect is thus already present inside a genuine positive-rate original pair.

## 5. A completely explicit connected sequence

For each integer \(m\ge1\), take centers \(c_1,\ldots,c_m\), with two leaves \(\ell_{r,+},\ell_{r,-}\) attached to each \(c_r\). Give each of these \(2m\) leaf edges the coupling \(\operatorname{arctanh}(1/2)\). Join consecutive centers into a chain with coupling

\[
 \kappa_m=\frac1{16m^2},\qquad
 a_m=\tanh\kappa_m\in(0,1/16].
\]

For \(m=1\) the chain has no edges. The target graph is connected and is a tree. Fix, on all its \(3m\) vertices,

\[
 w_i=1,\qquad
 q_{\ell_{r,\pm}}=\frac14,\qquad
 q_{c_r}=\epsilon_m=\frac1{4m^2},\qquad
 k=c_1,\qquad C_m=D_m=\{c_1,\ldots,c_m\}.
 \tag{APM18}
\]

All source entries and rates are strictly positive; all target couplings are finite and positive. The rates are not probability weights:
\(\sum_iq_i=m/2+1/(4m)\to\infty\). On the selected component, however, \(M_{C_m}=1/(4m)\).

### 5.1 Adaptation and a strict uniform spectral margin

The zero-field correlation on a tree is the product of the edge \(\tanh J\) parameters on the unique path. Write
\(S_r=\sum_{s=1}^m a_m^{|r-s|}\). Then

\[
 F_{c_r}=2S_r,\qquad
 F_{\ell_{r,\pm}}=\frac34+S_r,
 \qquad
 S_r\le\frac{1+a_m}{1-a_m}\le\frac{17}{15}.
 \tag{APM19}
\]

For example, the leaf's own three-vertex block contributes \(1+1/2+1/4=7/4\); every other block contributes \(a_m^{|r-s|}\). Thus

\[
 q_{c_r}F_{c_r}\le\frac{17}{30m^2}\le\frac{17}{30},
 \qquad
 q_{\ell_{r,\pm}}F_{\ell_{r,\pm}}
       \le\frac{113}{240}<\frac{17}{30}.
 \tag{APM20}
\]

This proves the adaptation \(q_iF_i\le w_i=1\). It also proves the spectral claim directly. Set \(v_i=1/\sqrt{q_i}>0\). For the symmetric entrywise nonnegative matrix \(A=\sqrt QG\sqrt Q\),
\((Av)_i/v_i=q_iF_i\le17/30\). The weighted Schur estimate gives \(\|A\|_{\rm op}\le17/30\): expand the quadratic form and use
\(2|x_ix_j|\le(v_j/v_i)x_i^2+(v_i/v_j)x_j^2\), then sum against \(A_{ij}\). No probabilistic normalization of \(q\), volume bound, or hidden reduction of the observation set is used.

### 5.2 Original current support and original Gram support

On a tree, in the endpoint channel \((x,k)\), the first current has odd parity exactly on the unique path \([x,k]\); all other first-current parities, and all second-current parities, are even. The path is forced into the complete union. Every off-path edge belongs to that union independently with probability \((\tanh J_e)^2\). This is the full source-plus-vacuum tree law used in GL14, including the case of a repeated endpoint with an empty forced path.

For the exact component \(C_m\), its source endpoint must be one of the centers. For \(x=c_j\), the path from \(c_1\) has \(j-1\) forced center edges. The other \(m-j\) center edges must be vacuum-open, and all \(2m\) leaf edges must be vacuum-closed. Mixing with the **original** endpoint weights \(G_{xc_1}/F_{c_1}\), with \(w_x=1\), gives

\[
 \boxed{
 Q_{c_1}(C_m)
 =\frac{(3/4)^{2m}}{F_{c_1}}
       \sum_{j=1}^m a_m^{\,2m-j-1}>0.
 }
 \tag{APM21}
\]

For \(m=1\) the single power has exponent zero and this is the previously computed singleton probability \(9/32\). The repeated-endpoint term \(j=1\) is present at every \(m\); no source occurrence or root has disappeared by parity cancellation.

Deleting every center leaves independent isolated leaves. For each leaf pair in the same block, the original correlation is still \(1/4\), independent of the chain couplings, whereas the deleted correlation is zero. Hence

\[
 B_{C_m}(\ell_{r,+},\ell_{r,-})
 =B_{C_m}(\ell_{r,-},\ell_{r,+})=\frac1{16},
\]
\[
 \boxed{
 g_{c_1}(C_m,C_m)=\|B_{C_m}\|_{\rm HS}^2
       \ge\frac{m}{128}.
 }
 \tag{APM22}
\]

Both ordered off-diagonal entries contribute. In addition \(f_{c_1}^2=\epsilon_mF_{c_1}^2>0\), and APM8 ensures finite \(T_0>0\). Therefore
\(\Pi_0(c_1,C_m,C_m)=4f_{c_1}^2Q_{c_1}(C_m)^2g_{c_1}(C_m,C_m)/T_0>0\). This is the actual original Gram atom, not a fixed mark outside its support.

### 5.3 The actual pair mass grows exponentially

As an auxiliary comparison only, first remove the \(m-1\) center-chain interactions. This yields a product of \(m\) three-vertex star spin laws on the same vertex and observation space. Keep all target rates for the moment. Both deleted induced laws for \(C_m=D_m\) consist of the same isolated leaves before and after this change. The interaction added back is
\(V(\sigma)=\kappa_m\sum_{r=1}^{m-1}\sigma_{c_r}\sigma_{c_{r+1}}\), with
\(H_m=(m-1)\kappa_m\le1/(16m)\). APM11 therefore gives

\[
 \mathfrak Z^{\rm target}_{C_m,C_m}(t;q)
 \ge e^{-6H_m}
       \mathfrak Z^{\rm product\ stars}_{C_m,C_m}(t;q).
\]

Now apply APM9 with \(E=C_m\) in the product-star comparison. At zero auxiliary center rates, the exact actual output density is a product over the star blocks, and the common-output quotient in APM6 factors accordingly. Each factor is **the single-output pair mass** \(z(t)\) of APM14. Thus

\[
 \mathfrak Z^{\rm product\ stars}_{C_m,C_m}(t;q)
 \ge e^{-2tM_{C_m}}z(t)^m.
\]

This product factorization uses independent spin blocks in the explicitly named auxiliary graph; it does not give independent outputs to \(C_m\) and \(D_m\). The set \(C_m\) need not have current-component support in that disconnected auxiliary graph, and no \(Q_k\) or \(\Pi_0\) is formed for that set there. Its support and normalization were already verified in the original connected target graph in APM21–22.

Combining the inequalities proves the announced quantitative lower bound:

\[
 \boxed{
 \mathfrak Z^{\rm target}_{C_m,C_m}(t;q)
 \ge \exp\!\left[-\frac{3/8+t/2}{m}\right]z(t)^m
 \longrightarrow\infty\quad(t>0\text{ fixed}).
 }
 \tag{APM23}
\]

All parameters in APM18 are explicit and independent of the chosen positive time. No limiting coupling equal to infinity, vanishing source entry, numerical choice of a continuity threshold, or limiting normalized Gram atom is used.

## 6. Relation to the already proved generator and curvature

The peer GL note already contains the fixed-pair actual innovation identity GL7. With \(d_C\) the weighted full-minus-deleted posterior mean and \(S_{CD}=R_C^2R_D^2\), it is

\[
 dS_{CD}=-2S_{CD}(d_C+d_D)\cdot d\mathcal W
 +S_{CD}\bigl(\|d_C\|^2+\|d_D\|^2+4d_C\cdot d_D
                 -M_C-M_D\bigr)dt.
\]

The Brownian motion is the actual observation innovation, not the raw independent noise. GL12 explicitly states the original Gram-average initial derivatives, and its proof computes the fixed-pair quadratic variations before averaging. In the present notation its direct fixed-pair specialization is

\[
 \mathfrak Z_{CD}(0)=1,\quad
 \mathfrak Z'_{CD}(0)=-(M_C+M_D),\quad
 \mathfrak Z''_{CD}(0)
 =(M_C+M_D)^2+\tau_C+\tau_D+4g_k(C,D),
 \quad \tau_C=\|B_C\|_{\rm HS}^2.
 \tag{APM24}
\]

APM24 is recorded as an inherited calculation, **not** a new generator or second-derivative theorem. MC2–3 likewise already give the quotient generator and the full Gram mass balance. GL13 pays a zero-time averaged second derivative, not a uniform positive-time remainder.

For the auxiliary single star with zero center rate, \(M_C=0\) but \(\tau_C=1/128\), so the already proved finite calculation is consistent with
\(z(t)=1+(3/128)t^2+o(t^2)\) at zero. The explicit integral APM14 and the complete positive-rate growing family do more than a formal second-order indication: they prove the obstruction at **every** fixed positive time. The relevant missing effect can be the change in correlations among observed vertices of the complement, even when the deleted vertices carry almost no observation rate. APM22 exhibits that covariance cost growing linearly while \(M_{C_m}\to0\).

No bound of \(\mathfrak Z_{CD}\) in terms of \(\tau_C,\tau_D\), their exponential moments under the original Gram law, or a signed mass-curl remainder is proved here. In particular, this note does not infer that occupation moments by themselves are useless; it rules out a specific way of turning them into a per-pair mass bound.

## 7. Why the example is compatible with the original averaged bound

Each target graph is a finite tree. Peer GL18–19, with its reviewed TG/FC extension and adoption scope, gives the original fieldwise comparison

\[
 E_{Q_k}[R_C(h)^2\phi(C)]\le E_{Q_k}\phi(C)
\]

for every nonnegative increasing component mark on a forest. Applying it to the original fixed deletion matrices and performing the original double component sum under the same field yields

\[
 E_{\Pi_0}[R_C(h)^2R_D(h)^2]\le1,
 \qquad \mathcal L(t)\le1.
 \tag{APM25}
\]

The second inequality uses the actual output and holds for every finite time. This is an inherited theorem on the stated graph class, not newly proved in APM and not assumed on general graphs. The target pair in APM23 can have large mass because its original Gram weight is small; the complete original average retains that weight. Positivity alone does not make the pair a typical one.

The FC peer commit inspected during v1 formation, `19160e9dede421565ba20ad4490b228bbfda5ea0`, proves the same component domination and fixed-mark actual Gram payment for blocks that are edges, triangles, or chordless four-cycles glued at single vertices. Its complete review and actual author reception have been read. It does not pay arbitrary two-connected blocks, general three-dimensional boxes, moving \(H_C\), or the full actual fourth tensor. The commit title is not used to expand its theorem.

Thus the general target APM3 under APM1 remains neither proved nor refuted by this manuscript. A usable proof must keep enough original component/Gram structure to handle the complement-correlation contribution; a locally bounded cost depending only on \(q(C)+q(D)\) cannot first be assigned to each pair.

## 8. Sources, actual reading, computation, and freeze scope

The actual original model, component, tensor, Gram and density interfaces are inherited from peer unit **Ising 3.3.5**, with the following immutable identities. The units have equal standing; the adoption is based on the stated hypotheses, proofs and review scopes. This manuscript does not add an independent review vote to any peer result.

| Source and local read-only cache | Canonical Git blob | Actual reading and use |
|---|---|---|
| `peer_alb_reference/actual-magnitude-leaf-bridge.md` | `3f4efc6588e650fe86d9045d9a61c4f114cc09f0` | Complete 493 LF; actual folded amplitudes, conditional signs, original \(P^{-3}\), unchanged \(Q_k,\Pi_0\) |
| `peer_alb_reference/review-actual-magnitude-leaf-bridge.md` | `d5297b8af1d29678f74aa3f7d76c14fdbf9846ad` | Complete 297 LF; the one complete ALB review and its exact scope |
| `peer_alb_reference/batch46-alb-author-acceptance.md` | `cde7a61ce498c955576af8161b2184b99620b412` | Complete 58 LF; actual peer author reception, not another vote |
| `peer_alb_upstream/root-pair-posterior-budget.md` | `016dbf0d0bddadbda6910aa0f24852657732f497` | Complete 266 canonical LF; original component/Gram, full-source and raw-zero conventions; the stated NL/NW ancestry remains inherited |
| `peer_alb_upstream/actual-pair-score-contraction-v2.md` | `2f6aa32af5e703565a1f52d4289a52457f8b2341` | Complete 431 LF; actual normalized pair and common-output interface; its newer conditional estimates are not premises of APM9–23 |
| `peer_alb_upstream/gram-likelihood-forest-payment.md` | `3fbd1217a482f7cbcdcbcf95e5a30b98ee68906b` | Complete 330 canonical LF, §§2–3 read again; GL7/12 already paid, tree current law, original forest Gram result |
| `peer_alb_upstream/mass-curl-likelihood-interface.md` | `e821fff6a3d7b041b8aca91b6af6fc36631125f3` | Complete 408 LF; de-duplication and exact remaining general-graph boundary; MC9 is not adopted |
| `peer_fc47_reference/triangle-block-current-domination.md` | `c78de06b3c39c4261075b62ac9912fb92f8b5626` | Complete 528 LF; original tree base and single-articulation proof, exact scope of inherited domination |
| `peer_fc47_reference/review-triangle-block-current-domination.md` | `a70062c8a71ffdd5423cc40f41e757cea98fe0d1` | Complete 369 LF; complete review scope and general-graph exclusion |
| `peer_fc47_reference/triangle-block-current-domination-author-acceptance.md` | `d524dab52a41c6dd1f224439e7ca64d0388da799` | Complete 56 LF; actual reception of that review |
| `peer_fc47_reference/four-cycle-current-domination.md` | `738ebd9e701914d40cd3644722b098d3dcb59938` | Complete 604 LF; newest peer payment is a specified block class, not all graphs |
| `peer_fc47_reference/review-four-cycle-current-domination.md` | `e17b7608d4da2af7170850af3b74830ac402157a` | Complete 442 LF; complete mathematical review and all stated boundaries |
| `peer_fc47_reference/four-cycle-current-domination-author-acceptance.md` | `b2c6d51523d0da6a7b392de757c76bdd17dfdd17` | Complete 64 LF; actual author reception |
| peer_joint_upstream/mass-truncation-kernel-obstruction.md | 1ef076b7b482cf292b887e88fffdd1e751031a5e | Complete 319 LF, first read after APM v1/v2 freeze; KH5–6 star factor, KH8 product amplification, §6 positive-source supported weak connection and fixed-finite-size continuity; prior attribution |
| peer_joint_upstream/review-mass-truncation-kernel-obstruction.md | f44854206ebcdcbe1ef02c1edf994aeb90433892 | Complete 166 LF; the one complete nonauthor KH review, exact finite-pair scope and no full-Gram conclusion |
| peer_joint_upstream/kh-author-source.json | e225e9c9c644283f4a2cb0bec1629df8b4586d2f | Complete 193 LF, exact embedded original; substantive authors and local author-side checks, preserved pending history |
| peer_joint_upstream/kh-author-freeze.json | 0298586fc6595571ccda1b85eae8d94b13bff1c3 | Complete 69 LF, exact embedded original; subsequent pre-review freeze and completed author readback |
| peer_joint_upstream/kh-review-source.json | 0fbff641742ee25075db70514a998f1148e2b259 | Complete 323 LF, exact embedded original; complete KH review identity, role and claim map |
| peer_joint_upstream/kh-batch34-report-author-freeze.json | bc1a83b0209830590d5a46ea1a044c7f58dbfae7 | Complete 266 LF, exact embedded original; peer root, a substantive KH coauthor, records reading the entire 1070-LF main/source/freeze/review/review-source package and adopts its precise scope in the natural-batch report |

All local cache paths in this table are relative to `/workspace/scratch/8adc72944d9b/`. The ALB source commit is `11224d58b3d1d1daa37a2b10122e0019422e4188`; the newest FC objects were fetched read-only at the immutable `19160e9dede421565ba20ad4490b228bbfda5ea0`. The exact source blobs in the table were recomputed from their cached UTF-8 bytes. Except for the exact KH records expressly listed here, the peer source/freeze ledgers, old RP/GL reviews, and every ancestor paper have not thereby been independently re-audited in full. In particular the explicit old finite-current interfaces remain inherited premises.

### Post-freeze KH attribution intake and exact comparison

The KH main and complete review were obtained by their exact blobs and checked against fixed peer commit 604f48fa9ea582e9ca6f7bfa635d894f74d118e9. The four KH JSON bodies in the table are extracted unchanged from input/batch34-source.json, canonical blob 21aef2d3521c87682b8c4abb9ebc2148ce7e355a, at /records/kh_author_source/body, /records/kh_author_freeze/body, /records/kh_review_source/body, and /records/report_author_freeze/body. Only the needed record bodies and declared wrapper/adoption fields were read; no complete rereading of that large batch wrapper or every old packaging ancestor is claimed. “Development 42” in KH is a development identifier; its canonical adoption is natural batch 34.

No separately named KH author-acceptance document was located in this bounded intake. The actually read evidence of substantive-coauthor reception is the whole report_author_freeze record: it explicitly binds all five mathematical package bodies, records the peer root coauthor's full reading of the complete review and source, and adopts all KH1–10 with their stated limits. This is that historical author's recorded reading/adoption, not a new receipt written on the old author's behalf, not a fresh reading claim for the other substantive coauthor, and not an additional independent vote. The historical pre-review wording in the older KH source/freeze remains unchanged.

| Present passage | Exact older evidence and adoption decision |
|---|---|
| APM12–14 single-star actual likelihood and rational factor | KH5–6 already contain the same density-ratio mechanism and rational expression. The folded-amplitude presentation uses the already read ALB actual-sign interface. The mechanism is attributed to KH. |
| APM15–17 positive-rate star and finite continuity | KH §4 already proves a uniform real-field ratio bound and fixed-dimensional dominated continuity. Present constants and rate choices specialize the same mechanism; no new continuity principle is claimed. |
| APM9–10 commonly deleted observation comparison | KH §4 and §6 use fixed-dimensional dominated continuity as rates/couplings approach zero. Neither the full KH main nor its complete review states or proves this conditional-likelihood Jensen inequality for arbitrary \(E\subset C\cap D\). APM9–10 supply a quantitative fixed-pair comparison relative to those inspected sources; no claim of global originality is made. |
| APM11 bounded interaction perturbation | KH §6 restores the positive coupling by fixed-\(N\) continuity, with a finite Gaussian envelope. It does not supply the present two-sided \(e^{\pm3\operatorname{osc}V}\) actual-density quotient comparison at fixed rates. APM11 supplies that quantitative statement relative to the inspected KH package. |
| APM18–23 connected growing family | KH8 and §6 already supply independent-block amplification, a weakly connected star family and strictly positive original current support. The present increment is the explicit common source \(w\equiv1\), fixed leaf rates, time-independent formulas for both small parameters, the strict \(17/30\) spectral bound, and the exact original \(Q\) formula, proved using APM9–11 rather than an unspecified fixed-time continuity choice. |
| APM24–25 and averaged boundary | GL already pays the generator/initial derivatives and the forest average. KH10 already warns that a large individual kernel can have vanishing original weighted contribution. Neither warning nor the distinction between a pair and the original mean is a new principle here. |

The actual formation order is: this author's APM derivation and complete v1 freeze; the sole CR-to-literal-backslash-plus-r typographic repair in v2; then the first complete KH-main reading during the search for upstream Gram moment work; immediate disclosure to root and the designated reviewer; complete KH review/provenance intake; this v3 attribution/source revision at root's request. The v1 SHA-256 is 4aff41419d9754bbf20b91704a16e41ea6f0fca3fbf642cbb7427565612b9596; v2 is 488825a52616fbc82f118ce300f222331c9ed05f91da7f717ab2bba29721fbdd. Both original files are preserved. V3 changes attribution, source scope and this formation record only; it changes no mathematical display, hypothesis, numerical constant or proof step. The designated reviewer was informed before its final review was frozen and retains the same one-review role.

For source checking, the author directly opened the official DSS v3 model and Theorem 1.1/Corollary 1.3 at [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3); the returned initial 0–161 HTML lines were read, not the entire paper's proof. DSS is relevant to the inherited forest/component comparison, not needed for the direct algebra APM9–23. The author also inspected the official [Springer correction preview](https://link.springer.com/article/10.1007/s11040-026-09583-x), the [Princeton correction abstract](https://collaborate.princeton.edu/en/publications/correction-to-geometric-analysis-of-ising-models-part-iii/), and the [arXiv version-history page](https://arxiv.org/abs/2509.02850). The preview did not provide the complete corrected formulas, and the arXiv page still listed v3 from 2025. Neither the uncorrected Appendix C nor unseen correction formulas are a mathematical premise. No claim of having read their full proofs is made.

A bounded exact-rational exploratory program was run in this task before this proof: `actual-gram-small-graph-explore.py`, with saved stdout `actual-gram-small-graph-explore.log`. It checked 822 fixed fields on specified small graphs and sources, finding no candidate violation of the *stronger pointwise averaged* bound in that finite set. Those checks are not actual Gaussian integration, do not establish a general theorem, and play no role in APM9–23. This program use is mathematical exploration, not merely administrative hashing. No mathematical program, quadrature, symbolic checker or scan was used to prove the star integral, the explicit connected sequence, or the lower bounds in this manuscript. Administrative byte/hash checks use Python through `uv run --no-project python`.

The complete designated review is to cover all APM1–25 and their unnumbered proofs and boundaries. Relative to the actually read KH package, the incremental claims are the fixed-pair quantitative comparisons APM9–11 and the explicit constants and exact original-law implementation in APM18–23. The star likelihood mechanism, actual rational factor, small positive-rate continuity, product amplification and positive supported weak-connection principle in APM12–23 are independently rederived instances of KH and are not offered as newly discovered mechanisms. The comparison is limited to the inspected sources, not a global priority claim. APM4–8 and APM24–25 explicitly restate inherited interfaces/theorems. This candidate does not claim a new Gram-average upper bound, general likelihood counterexample, source-occupation moment theorem, moving-tensor estimate, or infinite-volume passage. Existing frozen notes, peer files, repository snapshots and remote refs are unmodified. A separate actual author reception is required after the designated full review; it must not be backfilled into these frozen bytes.
