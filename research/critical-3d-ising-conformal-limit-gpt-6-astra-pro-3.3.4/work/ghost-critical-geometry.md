# Finite-field Palm laws, a positive sixth-order split, and native short bridges

Date: 2026-10-07 UTC, research batch 11. Author: ghost_geometry11. **Status: candidate; non-author review pending.** The original three-dimensional non-Gaussian conformal-limit problem is not solved.

The main new finite identity separates the sixth magnetic cumulant into two nonnegative geometric terms:
\[
\boxed{\quad
\kappa_6(M_w)
=15V^3 E_Q J^2+\frac{45}{2}\mathcal A_3,
\qquad
J=\frac{V-V_{H\setminus K}}V .
\quad}
\tag{GG1}
\]
Here \(Q\) is the original sourced-plus-vacuum complete-component law, and \(\mathcal A_3\) is the complete positive six-ghost-leg activity from [GI](green-interaction-transfer.md). Lee–Yang then gives
\[
E_QJ^2\le \frac8{3\sqrt6}\delta^{3/2},
\qquad
\frac{\mathcal A_3}{V^3}\le\frac{16}{9\sqrt6}\delta^{3/2},
\qquad
\delta=\frac{-\kappa_4(M_w)}{2V^2}.
\tag{GG2}
\]
This controls actual variance losses and a higher positive ghost sector more strongly than the older first-moment bound. It does not supply a positive critical lower bound for \(\delta\).

A second result identifies the exact two-leg Palm law at a finite magnetic field, including its complete exterior partition factors. A third gives an adaptive short-bridge certificate by exposing an independent Bernoulli part of the original positive-even edge counts. Its remaining geometric input concerns the original source parities and is not supplied by augmented component mass.

## 1. Finite graph, source, and complete components

Let \(H\) be a finite free zero-field ferromagnetic Ising graph, with finite \(k_e\ge0\). Fix real \(w_x\ge0\), not all zero. Every induced graph \(A\) keeps the same internal couplings and restricted source. Write
\[
M_A=\sum_{x\in A}w_x\sigma_x,\quad
V_A=E_A M_A^2,\quad
D_A=-\kappa_{4,A}(M_A),\quad
\phi_A(h)=E_Ae^{hM_A}.
\tag{GG3}
\]
Put \(V=V_H>0\), \(D=D_H>0\), and let \(Z_A\) be the zero-source current partition with the spin factor \(2^{|A|}\) removed. Set \(\phi_\varnothing=Z_\varnothing=1\), \(V_\varnothing=D_\varnothing=0\). Positivity of the fourth kernel and the fully repeated contributions give \(D\ge2\sum_xw_x^4>0\).

The ordered pair law is \(p_H(a,b)=w_aw_bG_H(a,b)/V\). Given its pair, the original law \(Q=Q_{w,H}\) samples independent currents with boundaries \(a\triangle b,\varnothing\), and retains the complete union component \(K\) of the marked vertex \(a\). A repeated pair retains its marked vertex although its parity source is empty. With the internal connected activity \(c_w(K)\),
\[
Q(K)=\frac{c_w(K)Z_{H\setminus K}^2}{VZ_H^2}.
\tag{GG4}
\]
All unused components in the exterior are summed. No additional vacuum current is added to a lower bound.

In the actual two-vacuum-current ghost experiment, the ghost edge \(xg\) has coupling \(hw_x\). Its partition divided by \(Z_H^2\) is \(\phi_H(h)^2\). Remove the ghost and keep the complete internal union components. The activity \(a_r(K)\) includes exactly \(2r\) ghost legs, with both current colors, all internal integer counts, and all ghost factorials retained. The proven identities from GI are
\[
a_1(K)=c_w(K),\qquad
\mathcal A_r=\sum_Ka_r(K)\frac{Z_{H\setminus K}^2}{Z_H^2},
\qquad
\mathcal A_1=V,\quad \mathcal A_2=D/6.
\tag{GG5}
\]
In particular \(\mathcal A_3\ge0\). Define the four-leg Palm probability
\[
Q_4(K)=
\frac{a_2(K)Z_{H\setminus K}^2}{Z_H^2\mathcal A_2}.
\tag{GG6}
\]
This is a different probability from \(Q\). Its normalization already contains the fourth amplitude.

## 2. Exact finite-field two-leg Palm identity

Let \(E_h\) be the spin law tilted by \(e^{hM_H}/\phi_H(h)\), and set
\[
m(h)=E_hM_H,\qquad \chi(h)=\operatorname{Var}_h(M_H).
\]
The augmented zero-field current partition is \(Z_{H,h}=Z_H\phi_H(h)\). The finite switching lemma on that augmented graph gives, for \(a,b\in H\) with positive source partition \(G_{H,h}(a,b)>0\),
\[
\operatorname{Cov}_h(\sigma_a,\sigma_b)
=
G_{H,h}(a,b)\,
P_{H,h}^{a\triangle b,\varnothing}(a\not\leftrightarrow g).
\tag{GG7}
\]
If \(G_{H,h}(a,b)=0\), the corresponding unnormalized switching identity has both sides zero and no normalized source-current law is defined. Indeed, switching sources \(a\triangle g\) and \(b\triangle g\) gives the complementary \(a\leftrightarrow g\) event. For \(a=b\), this reads \(1-(E_h\sigma_a)^2=P_{H,h}^{\varnothing,\varnothing}(a\not\leftrightarrow g)\); the marked vertex is essential.

On the event in GG7, the complete component \(K\) of \(a\) contains \(b\), has no positive ghost count, and has zero crossing counts in both colors. Its internal weight is the original \(c_{a,b}(K)\), while its exterior retains the field on every remaining source vertex. Contracting with \(w_aw_b\) therefore proves
\[
\boxed{\quad
\chi(h)=
\sum_K c_w(K)
\frac{Z_{H\setminus K}^2\phi_{H\setminus K}(h)^2}
     {Z_H^2\phi_H(h)^2},
\qquad
\chi(h)\phi_H(h)^2
=V E_Q\phi_{H\setminus K}(h)^2 .
\quad}
\tag{GG8}
\]
The source weights remain those of \(M_H\), not finite-field endpoint means. The sum includes repeated endpoint pairs.

Let \(C_{2r}\) count internal components with exactly \(2r\) ghost legs in the actual ghost experiment. Marking one such component in the positive partition expansion gives
\[
E_h^{\rm ghost}C_{2r}
=h^{2r}\sum_K a_r(K)
\frac{Z_{H\setminus K}^2\phi_{H\setminus K}(h)^2}
     {Z_H^2\phi_H(h)^2}.
\tag{GG9}
\]
Consequently
\[
\boxed{E_h^{\rm ghost}C_2=h^2\chi(h).}
\tag{GG10}
\]
For \(h>0\), the Palm law obtained by size-biasing the record by \(C_2\) and choosing one of its two-leg components uniformly has density
\[
\frac{dQ_h}{dQ}(K)=\frac{V}{\chi(h)}\,r_h(K),
\qquad
r_h(K)=\frac{\phi_{H\setminus K}(h)^2}{\phi_H(h)^2}.
\tag{GG11}
\]
It is not the unweighted law of a component selected from a record conditioned merely on \(C_2>0\). At \(h=0\), \(C_2=0\) almost surely, so there is no actual size-biased sampling; the density formula has the continuous extension \(Q_0=Q\), and any \(h=0\) use of \(Q_h\) below refers only to this extension.

Put \(t=Vh^2\). GKS and nonnegative source coefficients give \(1\le\phi_{H\setminus K}(h)\le\phi_H(h)\). The ordinary Gaussian pairing bound gives \(\phi_H(h)^2\le e^t\). Hence
\[
e^{-t}\le r_h(K)\le1,\qquad
e^{-t}\le\frac{\chi(h)}V\le1,\qquad
e^{-t}\le\frac{dQ_h}{dQ}\le e^t.
\tag{GG12}
\]
These are finite, dimension-independent inequalities. They give no concentration of the density near one without further information.

The total ghost leg count has mean \(2hm(h)\), obtained by logarithmically differentiating the full current partition in \(h\). Thus
\[
\boxed{\quad
E_h^{\rm ghost}\sum_{r\ge2}rC_{2r}
=hm(h)-h^2\chi(h).
\quad}
\tag{GG13}
\]
This identity counts half-legs in crowded components; it is not the crowding probability.

## 3. Two exact sixth-order identities

For the first identity, expand GG8 through \(h^4\). With \(\kappa_6=\kappa_6(M_H)\),
\[
\begin{aligned}
\phi_H(h)^2&=1+Vh^2+(V^2/2-D/12)h^4+O(h^6),\\
\chi(h)&=V-Dh^2/2+\kappa_6h^4/24+O(h^6).
\end{aligned}
\tag{GG14}
\]
All expansions are finite-graph analytic identities. The \(h^2\) coefficient first yields
\[
E_QJ=\delta.
\tag{GG15}
\]
The \(h^4\) coefficient then gives
\[
\boxed{\quad
\kappa_6
=12V^3E_QJ^2+2V(D-E_QD_{H\setminus K}).
\quad}
\tag{GG16}
\]

The activity exchange behind the second term can be written explicitly. Expanding over two disjoint complete components and exchanging them gives
\[
E_QD_{H\setminus K}
=
D\,E_{Q_4}\frac{V_{H\setminus K}}V .
\tag{GG17}
\]
For example, both sides divided by six equal
\[
\frac1{VZ_H^2}
\sum_{K,L\ {\rm disjoint}}
a_1(K)a_2(L) Z_{H\setminus(K\cup L)}^2.
\]
The roles of \(K,L\) in the second expression are interchanged as appropriate. Thus GG16 also reads
\[
\boxed{\quad
\kappa_6=12V^3E_QJ^2+2VD\,E_{Q_4}J.
\quad}
\tag{GG18}
\]
Both terms are nonnegative. This proof needs only \(V_{H\setminus K}\le V\), not pointwise monotonicity of \(D\).

To obtain the stronger split GG1, retain the exact six-leg coefficient of the entire ghost gas. Let \(T_3\) be the original accepted three-component mass from GI. Its probability definition includes the factors \(v_1v_2\), with \(v_i=V_{H\setminus(K_1\cup\cdots\cup K_i)}/V\). The one-step identity in the first remainder gives
\[
T_3=E_Q\left(\frac{V_{H\setminus K}}V\right)^2
-\frac{E_QD_{H\setminus K}}{2V^2}.
\tag{GG19}
\]
The full six-leg coefficient and the all-two-leg coefficient are respectively
\[
C_3=[h^6]\phi_H(h)^2
=\frac{V^3}{6}-\frac{VD}{12}+\frac{\kappa_6}{360},
\qquad
B_3=\frac{V^3T_3}{6}.
\tag{GG20}
\]
There are exactly two kinds of omitted positive configuration at this order: one six-leg component, or one four-leg and one two-leg component. The latter has no extra factorial because its two component types differ. Its total weight is \(VE_QD_{H\setminus K}/6\). Therefore
\[
C_3-B_3=\mathcal A_3+\frac V6 E_QD_{H\setminus K}.
\tag{GG21}
\]
Substitute GG19, \(E_QJ=\delta\), and GG16 into GG21. Straight coefficient collection gives
\[
\boxed{
\begin{aligned}
\kappa_6&=15V^3E_QJ^2+\frac{45}{2}\mathcal A_3,\\
D-E_QD_{H\setminus K}
&=\frac32V^2E_QJ^2+\frac{45}{4V}\mathcal A_3 .
\end{aligned}}
\tag{GG22}
\]
For a single spin with source weight \(w\), \(J=1\), \(\kappa_6=16w^6\), and \(\mathcal A_3=2w^6/45\). Both coefficients are therefore consistent with the exact \(\cosh^2(hw)\) expansion.

The six-leg identity is a same-source global statement. It neither bounds an arbitrary retained current union nor assumes the withdrawn higher-order actual-spectator inequality discussed in [the Gaussian detection repair](gaussian-detection-repair.md).

## 4. Lee–Yang and the small-jump consequences

For completeness, the finite positive-source product used here includes arbitrary real weights and zero weights. The multivariate Lee–Yang theorem applied to fields \(zw_x\), initially with every weight positive, places all zeros of \(\phi_H(z)\) on the imaginary axis. Replace zero weights by \(w_x+\varepsilon\) and use locally uniform convergence and Hurwitz on each half-plane; \(\phi_H\) is not identically zero since \(\phi_H(0)=1\).

Evenness gives \(\phi_H(z)=F(z^2)\). The bound \(|\phi_H(z)|\le e^{|z|\sum w_x}\) makes \(F\) entire of order at most \(1/2\). Its genus-zero Hadamard product therefore has no nonconstant exponential factor:
\[
\phi_H(z)=\prod_j(1+b_jz^2),\quad b_j>0,\quad \sum_jb_j<\infty.
\tag{GG23}
\]
This is the bounded-source specialization of the primary Newman–Wu product; it is also reconstructed in the existing own repair. Comparison of logarithmic coefficients gives
\[
V=2\sum_jb_j,\qquad D=12\sum_jb_j^2,\qquad
\kappa_6=240\sum_jb_j^3
\le240(D/12)^{3/2}.
\tag{GG24}
\]
Combining GG18, GG22 and GG24 proves
\[
\boxed{
\begin{aligned}
E_QJ^2&\le \frac8{3\sqrt6}\delta^{3/2},\\
E_{Q_4}J&\le \min\{1,\tfrac{10}{\sqrt6}\sqrt\delta\},\\
\mathcal A_3/V^3&\le \frac{16}{9\sqrt6}\delta^{3/2}.
\end{aligned}}
\tag{GG25}
\]
In particular,
\[
Q(J\ge u)\le
\min\{1,\tfrac8{3\sqrt6}\delta^{3/2}u^{-2}\},
\qquad
Q_4(J\ge u)\le
\min\{1,\tfrac{10}{\sqrt6}\sqrt\delta\,u^{-1}\}.
\tag{GG26}
\]
These probabilities are under different, explicitly specified laws.

The exponent \(3/2\) for \(E_QJ^2\) cannot be uniformly improved in the class of finite graphs and nonnegative sources used here. Take independent spins, normalized source variances \(r_i=w_i^2\) summing to one, one \(r_0=1/n\), and \(n^4\) equal remaining \(r_i=(1-1/n)/n^4\). Then
\[
\delta=\sum_i r_i^2\sim n^{-2},\qquad
E_QJ^2=\sum_i r_i^3\sim n^{-3}\sim\delta^{3/2}.
\tag{GG27}
\]
The source, graph and dimension in this calibration differ from the prescribed critical full-Gaussian model.

For another usable formulation, GG25 gives
\[
\delta\ge\frac3{50}\bigl(E_{Q_4}J\bigr)^2.
\tag{GG28}
\]
A macroscopic covariance-loss lower bound under the actual four-leg Palm law would therefore force nonzero fourth amplitude. Neither the mere occurrence of a four-leg component nor its source normalization proves that lower bound.

## 5. Transferring actual source mass to finite field

The fixed peer [weighted-clock theorem](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-clock-source-mass.md), together with its [review](https://github.com/TheorySwampland/ising-model/blob/047b2744f581ba861fe41424c559588792a20d72/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-weighted-clock-source-mass.md), was read in full. Its finite source-mass proof was reconstructed. Put
\[
W=\sum_xw_x,\qquad S=V/W,\qquad s_w(K)=\sum_{x\in K}w_x.
\]
It gives
\[
Q(s_w(K)\le\varepsilon S)\le
q_\varepsilon:=\varepsilon e^{1-\varepsilon},
\quad 0<\varepsilon\le1.
\tag{GG29}
\]
One finite proof uses independent clocks with rate \(w_x\) to clear the complete components of one double-vacuum record. Its normalized surviving variance \(y(u)\) equals \(E_Qe^{-us_w(K)}\), while its generator and weighted Cauchy give \(y'\le-(V/W)y^2\). Thus \(y(u)\le(1+uS)^{-1}\), and optimized exponential Markov yields GG29. This separate clock experiment is not identified with the actual source deletion history.

GG11–GG12 now give the new finite-field transfer
\[
Q_h(s_w(K)\le\varepsilon S)\le e^t q_\varepsilon .
\tag{GG30}
\]
Thus a two-leg Palm component retains a positive lower source-mass quantile at the same \(S\) scale for every fixed \(t\), without a small-defect assumption.

One can also locate two large two-leg components in the actual ghost experiment. Let \(C_{\rm good}\) count its two-leg components with \(s_w(K)>\varepsilon S\). Marking \(m\) ordered two-leg components gives the accepted submeasure from GI multiplied by the exterior ratio \(r_h\) for their union; hence
\[
E(C_2)_m\le t^m,\qquad
E(C_{\rm good})_2
\ge e^{-t}t^2(1-\delta-2q_\varepsilon)_+ .
\tag{GG31}
\]
For the lower bound, the accepted two-component mass is \(1-\delta\), and each of its marginals is bounded by \(Q\), so the two bad-mass events cost at most \(2q_\varepsilon\). No independence of complete components is used. Since
\[
(C_2)_2^2=(C_2)_4+4(C_2)_3+2(C_2)_2,
\]
Cauchy–Schwarz proves
\[
\boxed{
P_h^{\rm ghost}(C_{\rm good}\ge2)
\ge
\frac{e^{-2t}t^2(1-\delta-2q_\varepsilon)_+^2}
     {t^2+4t+2}.
}
\tag{GG32}
\]
For example, any fixed \(t>0\), \(\delta\le1/4\), and \(\varepsilon=1/(16e)\) give a positive bound depending only on \(t\).

These two components are disjoint by their definition. Their existence does not make the experiment crowded. The \(W_m^2\) interaction remains in their joint law.

For the original source \(w_N(x)=e^{-|x|^2/(2N^2)}\), the retained Gaussian comparisons give \(W_N\asymp N^3\), \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\), so \(S_N\asymp\chi_{\lfloor N\rfloor}\). GG30–GG32 therefore describe susceptibility-scale masses, which are much smaller than a fixed fraction of the total source. No lower mass bound for a first-current native component has been proved.

## 6. An adaptive bridge inside the two original sourced currents

This second method uses the physical two-current ensemble directly. Draw two independent ordered pairs \((a,b),(c,d)\) with the original \(p_H\), and two independent currents \(n^1,n^2\) with boundaries \(a\triangle b,c\triangle d\). The physical switching identity gives
\[
\delta=P(a\leftrightarrow c\text{ in }\operatorname{supp}(n^1+n^2)).
\tag{GG33}
\]
Repeated pairs remain marked. This ensemble has no added vacuum currents.

Condition each current on its complete edge parity vector \(\zeta^i_e=n^i_e\bmod2\). That vector has the original high-temperature weight
\[
P(\zeta^i)\ \propto\
\mathbf1_{\partial\zeta^i=A_i}\prod_e(\tanh k_e)^{\zeta^i_e}.
\]
Conditional on it, edge counts are independent Poisson weights conditioned on the prescribed parities. Thus the union support has the exact representation
\[
\operatorname{supp}(n^1+n^2)
\ \stackrel{\rm law}=\ O\cup\mathcal B,\qquad
O=\{e:\zeta^1_e=1\text{ or }\zeta^2_e=1\},
\quad
P(e\in\mathcal B)=p_e=\tanh^2k_e.
\tag{GG34}
\]
The Bernoulli edges are independent of both parity vectors. On an edge whose two parities are even, the probability both counts vanish is \(\operatorname{sech}^2k_e=1-p_e\); on an odd edge the auxiliary Bernoulli variable is irrelevant.

Split \(\mathcal B=\mathcal B_0\cup\mathcal B_1\) using independent Bernoulli probabilities
\[
p_{0,e}=p_e/2,\qquad q_e=p_e/(2-p_e).
\tag{GG35}
\]
Then \((1-p_{0,e})(1-q_e)=1-p_e\). Expose the base graph \(B=O\cup\mathcal B_0\), its marks, and all the parity vectors. The reserved \(\mathcal B_1\) remains independent. This is a decomposition of the original support law, not a current at a different temperature: the parity distribution has not changed.

If \(a,c\) are already in the same base component, their physical connection is certain. Otherwise choose, measurably from the exposed base, any family of edge-disjoint paths joining the two marked base components. Suppose every path has length at most \(L\), and its candidate edges have \(q_e\ge q_*>0\). Let \(m(B)\) be the number chosen. Opening the reserved edges of any one path joins the two marked components, and the path-opening events are conditionally independent. Therefore
\[
\boxed{
\delta\ge
P(a\leftrightarrow c\text{ in }B)
+
E\!\left[
\mathbf1_{\{a\not\leftrightarrow c\text{ in }B\}}
\{1-(1-q_*^L)^{m(B)}\}
\right].
}
\tag{GG36}
\]
The paths may be selected adaptively using the entire exposed base, including its existing even edges and unmarked components. There is no count of the possible selected paths in the bound. This resolves the particular witness-selection loss described after AT28: independence is supplied by an explicit unexposed part of the original multiplicities.

For a uniform positive-coupling graph, let \(d(B)\) be the ordinary graph distance between its two marked base components, with \(d=0\) when they coincide and \(d=\infty\) when no underlying path exists. Choosing a shortest path gives
\[
\delta\ge E[q_*^{d(B)}],
\qquad q_*^0=1,\quad q_*^\infty=0.
\tag{GG37}
\]
Consequently a uniform positive probability of bounded \(d(B)\), or of enough edge-disjoint short bridges in GG36, would give a positive critical deficit. Along a hypothetical \(\delta_N\to0\), the original-base distance must escape every fixed finite bound in probability.

The geometric input is still missing in dimension three. The weighted-clock estimate GG29 concerns a complete sourced-plus-vacuum component; it does not give source mass or short bridges in this base. Removing part of the even padding may disconnect unmarked parity components attached along long chains. Its law is not an Ising law at a reduced coupling, so a theorem for that different model cannot be inserted.

## 7. Original-source limits, unsuccessful deductions, and continuation

All identities up to this point are finite-graph identities or inequalities. For each fixed real \(N\), restrict the complete original Gaussian source only to a finite free outer box \(H\). Its \(\ell^1\) norm is finite independently of \(H\), so all magnetic moments, MGFs and their fixed-order derivatives converge under free exhaustion. In particular \(V_{N,H},D_{N,H},\kappa_{6,N,H}\) converge. Hence GG25 gives the direct ordered statements
\[
\limsup_{H\uparrow\mathbb Z^3}E_{Q_{N,H}}J_{N,H}^2
\le\frac8{3\sqrt6}\delta_N^{3/2},\qquad
\limsup_H E_{Q_{4,N,H}}J_{N,H}
\le\min\{1,\tfrac{10}{\sqrt6}\sqrt{\delta_N}\}.
\tag{GG38}
\]
For every fixed \(N\), \(D_N>0\), so the four-leg normalization is legitimate. Finite-field bounds use \(h_{N,H}=\sqrt{t/V_{N,H}}\), which converges at fixed \(N\). Their finite expectations and probabilities have the stated limsup or liminf bounds without requiring a separately constructed infinite ghost partition or infinite adaptive deletion chain. Critical scale limits are taken only after this outer exhaustion.

Two routes investigated here stop at specific gaps:

* The finite-field Palm law is uniformly comparable to the zero-field law, and two susceptibility-mass components occur with positive probability under small deficit. Their masses and disjointness do not force a three-dimensional intersection. The quartic Palm loss in GG28 requires an actual covariance-loss lower estimate, rather than a lower bound on component size alone.
* Independent positive-even padding makes adaptive bridges legitimate, but gives no lower probability for the base-geometry event itself. Arbitrary macroscopic pairs in three dimensions can be joined by disjoint paths. Neither this support observation nor a walk analogy proves a typical native-geometry estimate.

A tempting use of conditional variance also has the wrong direction for the desired capacity lower bound. Conditioning on spins of a removed set induces fields in the complement; even when a covariance-maximization inequality bounds the conditional variance above by the free-complement variance, it gives
\[
\operatorname{Var}(E[M_H\mid\sigma_K])\ge V-V_{H\setminus K},
\]
which is an upper comparison for the deletion loss, not the needed lower comparison by a linear prediction capacity. That attempted shortcut is not used.

The peer macroscopic-spread manuscript and review were also read at the fixed batch checkpoint. Their conclusion concerns a fourth-defect-normalized endpoint law and a positive density of scales; its amplitude is divided out. Its full-diagonal exclusion suggests testing a conditional covariance-loss lower bound for large four-leg components, but no such implication is adopted here, and its historical native-capacity proof chain was not freshly audited.

No pure power, all-real-mesh uniqueness, non-Gaussian lower amplitude, smooth separated hierarchy or special conformal transformation law follows from this batch.

## 8. Verification and provenance

The new [finite checker](../check/ghost_critical_geometry.py) verifies the field-Palm identity against direct tilted spin sums, both sixth-order decompositions, and the original-support parity/padding reconstruction. Current counts are summed exactly into zero, positive-even and odd states; ghost Taylor coefficients through six legs retain their factorials. Its output is [ghost-critical-geometry-result.json](../check/ghost-critical-geometry-result.json). Finite calibration is not a critical-scale estimate.

Primary sources directly reopened in this reading are Aizenman–Duminil-Copin, [arXiv:1912.07973v4, §3.1–3.2](https://arxiv.org/html/1912.07973v4), for the finite current weights and switching identities, and Newman–Wu, [arXiv:1708.08820v3, §1 and Proposition 13](https://arxiv.org/html/1708.08820v3), for arbitrary nonnegative weighted Ising sources and the zero product. The field Palm, sixth-order split and adaptive reserved-padding statements are proved above, not quoted from those papers.

All four peer files were read at [047b2744f581ba861fe41424c559588792a20d72](https://github.com/TheorySwampland/ising-model/tree/047b2744f581ba861fe41424c559588792a20d72). The weighted-clock finite proof is an attributed input with a reconstruction in §5; its full infinite-component screen and historical dependencies are not re-audited here. The macroscopic-spread pair is used only for the continuation boundary in §7. Exact file identities and reading scopes are recorded in the batch source record. Existing GI, AT and the Lee–Yang repair remain immutable.
