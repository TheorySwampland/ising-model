# Microscopic separation in the actual complete Gaussian source record

**Ising 3.3.9; 2026-10-12 UTC. New author candidate, awaiting complete designated nonauthor review.** Author: /root/repeated_sector_bounds. Root proposed the bounded parity-resampling surgery, the deformed-Gaussian contraction and the contact-component scope; root also independently reconstructed the two Wick pairing coefficients after the initial calculation was sent. These are formation contributions, not independent review. The complete derivation and the additional component-relabeling count were written and checked by the present author.

Two complementary estimates concern the unchanged original magnetic-response Palm law. First, complete records with a pair of sources within a growing lattice distance \(h_N=\lfloor\lambda_N^{1/6}\rfloor\) have vanishing contact mass, uniformly on bounded fields, with an \(O_U(u^2/\sqrt{\lambda_N})\) error. This controls every pair in the complete record. Second, a support-preserving finite-path surgery gives the sharper \(N^{-3}\) starting scale for near pairs involving the marked root, and an explicit logarithmic separation for all source pairs in its contact component.

Neither argument gives a positive contact amplitude or source separation proportional to \(N\). The original non-Gaussian conformal-limit problem remains **OPEN**. The frozen RSC manuscript and its accepted review are unchanged.

## 1. The actual law and the two separation questions

Use the prescribed infinite critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\), with every physical coupling equal to the same \(\beta_c>0\). For each fixed real \(N\ge1\) and \(u>0\), retain
\[
w_x=e^{-|x|_2^2/(2N^2)},\quad
M_N=\sum_xw_x\sigma_x,\quad V_N=EM_N^2,\quad
a=u/\sqrt{V_N},\quad L_N(u)=Ee^{aM_N},
\]
\[
W_{j,N}=\sum_xw_x^j,\quad
\lambda_N=V_N/W_{2,N},\quad
F_N(r)=\sum_yw_yG(r,y),\qquad G(r,y)=E\sigma_r\sigma_y .
\tag{SSS1}
\]
Here \(\lambda_N\) is CPG/RSC's variance divided by the source-square sum. The complete Gaussian source is never changed in a conclusion.

The actual CTR3 augmentation has even total count \(J\), marked first occurrence \(r=X_1\), and full physical current \(n\):
\[
\widehat Q_{N,u}(J=j,X=x,dn)
=\frac{a^j}{(j-1)!\,uL_N'(u)}
 \prod_{i=1}^jw_{x_i}\,
 G(S(x))\,P_0^{S(x)}(dn),\qquad j\ge2\ {\rm even}.
\tag{SSS2}
\]
Here \(S(x)\) is the complete tuple's parity set. Physical positive even counts remain in the support. The residual odd set is \(A=S(x)\triangle\{r\}\); with \(C_r\) the complete physical root component,
\[
H=\{|A\cap C_r|\ge3\},\qquad q_N(u)=\widehat Q_{N,u}(H).
\]
Let \(D=\{\exists i<j:X_i=X_j\}\), the complete-record collision event.

For an integer \(h\ge0\), define
\[
\begin{split}
\mathcal N_h&=\{\exists i<j\le J:|X_i-X_j|_1\le h\},\\
\mathcal N_h^C&=\{\exists i<j\le J:
 X_i,X_j\in C_r,\ |X_i-X_j|_1\le h\},\\
q_{N,h}^{\rm sep}(u)&=\widehat Q_{N,u}(H\cap\mathcal N_h^c).
\end{split}
\tag{SSS3}
\]
The first event concerns every pair, including points outside the contact component. The second concerns only pairs in that component. The first and third objects use the original complete tuple, with its original mark and current.

We use the previously read Gaussian and Wick contracts:
\[
F_N(r)\le F_N(0),\quad V_N\ge F_N(0)W_{2,N},\quad
W_{1,N}\le16N^3,\quad W_{2,N}\ge\pi^{3/2}N^3,
\]
\[
u^2\le uL_N'(u),\qquad
0\le G(S(x))\le
\sum_{\mathcal P\ {\rm pairing\ of\ the\ formal\ slots}}
 \prod_{\{i,j\}\in\mathcal P}G(x_i,x_j).
\tag{SSS4}
\]
Formal slots remain distinct even when their physical labels coincide. Also \(1\le\lambda_N\to\infty\) through all real scales, by the adopted CPG18 argument from the same Gaussian envelope and original-state critical susceptibility divergence. No new quantitative susceptibility exponent is a premise here.

## 2. A finite parity kernel with a bounded weight cost

Let \(H_0\) be a finite free pair-Ising graph, with positive couplings \(J_e\) on a fixed simple path \(P\) joining \(r\) to \(z\). Let \(S\) be any even physical source set. Write
\[
\mu_{H_0}^S(dn)=G_{H_0}(S)P_{H_0,0}^S(dn)
\]
for the undivided source-current measure; its total mass is \(G_{H_0}(S)\).

Define a Markov kernel \(K_P\) on integer currents. Outside \(P\), retain every count. On each edge \(e\in P\), independently conditional on the old parity:

- if \(n_e\) is even, resample \(n'_e\) from odd positive counts with probabilities \(J_e^{2k+1}/((2k+1)!\sinh J_e)\);
- if \(n_e\) is odd, resample \(n'_e\) from positive even counts with probabilities \(J_e^{2k}/((2k)!(\cosh J_e-1))\), \(k\ge1\).

Every path edge in \(n'\) is positive. Outside counts are unchanged, and parity flips on exactly the path:
\[
\partial n'=S\triangle\{r\}\triangle\{z\},
\qquad
{\rm supp}_+(n)\cup P\subseteq{\rm supp}_+(n').
\tag{SSS5}
\]
In fact the new support is exactly the old support union \(P\). The magnitude of the old count never appears as an unbounded density.

The resulting measure satisfies
\[
\boxed{\quad
(K_P)_*\mu_{H_0}^{S}
\le
\left(\prod_{e\in P}\coth(J_e/2)\right)
\mu_{H_0}^{S\triangle\{r\}\triangle\{z\}} .
\quad}
\tag{SSS6}
\]
This is domination of finite measures, not a statement that the normalized source laws have the same denominator.

For a direct proof, condition on outside integer counts. The map on path parity vectors is a bijection between the two source constraints. Sum the old path magnitudes at each prescribed parity. If the old parity is even and the new parity odd, its old-to-new mass ratio is \(\cosh J_e/\sinh J_e=\coth J_e\). If the old parity is odd and the new parity positive even, the ratio is \(\sinh J_e/(\cosh J_e-1)=\coth(J_e/2)\). New zero-even counts receive zero pushforward mass. The first ratio is at most the second. Multiplying these ratios proves SSS6 with the common physical vacuum partition denominator retained. All old path magnitudes were summed exactly; no boundedness assumption on \(n_e\) was imposed.

For the original common coupling set
\[
\kappa=\coth(\beta_c/2)>1.
\]
The cost is \(\kappa^{|P|}\), where \(|P|\) is the number of edges. No correlation inequality for positive-support membership is used.

## 3. Passage of that kernel to the actual infinite source law

Fix the finite source set \(S\), the finite path \(P\), and any bounded nonnegative finite-edge cylinder function of the output current. In every enclosing free graph, SSS6 holds with these same data. The actual fixed-source laws on both sides converge locally by CC §6.2, and their spin factors \(G_{H_0}(S)\) and \(G_{H_0}(S\triangle\{r\}\triangle\{z\})\) converge to the original critical state.

Applying \(K_P\) to a cylinder observable produces a bounded observable of finitely many old edge counts. The transition probabilities are fixed and independent of the enclosing graph. Local total-variation convergence on the finite integer-count set therefore passes both sides. Measure domination first holds on finite cylinder events and then on the full countable product sigma-field by the monotone-class theorem:
\[
\boxed{\quad
(K_P)_*\bigl(G(S)P_0^S\bigr)
\le \kappa^{|P|}
 G(S\triangle\{r\}\triangle\{z\})
 P_0^{S\triangle\{r\}\triangle\{z\}}.
\quad}
\tag{SSS7}
\]
The support inclusion SSS5 holds pathwise for this same kernel in the infinite law. Only finitely many counts are resampled. No full-current total-variation limit, support FKG, double-current substitution, or moving-source thermodynamic exchange is needed.

## 4. Contact preservation, and why the collision hypothesis matters

Suppose the complete occurrence tuple is distinct, its root is \(r\), and another occurrence is \(z\ne r\). Then \(r\notin A\) and \(z\in A\). Move this occurrence from \(z\) to \(r\), leave the marked root at \(r\), and apply \(K_P\) on a path joining \(r,z\). The new residual odd set and physical boundary are
\[
A'=(A\setminus\{z\})\cup\{r\},\qquad
S'=S\triangle\{r\}\triangle\{z\}.
\]
The new root component \(C'_r\) contains the old \(C_r\) and both \(r,z\), because the entire path is now positive. Hence
\[
|A'\cap C'_r|=|A\cap C'_r|\ge |A\cap C_r|.
\tag{SSS8}
\]
The equality removes one odd site \(z\) and inserts one odd site \(r\), both in the new component. Thus the actual contact survives. Other components may be merged; that only increases the count available before the one-for-one replacement.

This preservation argument cannot be used indiscriminately when \(r\in A\). A finite three-vertex path gives an exact obstruction: root the path at its middle vertex \(r\), put count one on each physical edge, and put one residual ghost occurrence at each of the three vertices \(z,r,y\). The complete record has \(r\) twice and the other two sites once. Its residual odd set has three points in the root component, so contact holds. Move the occurrence at \(z\) to \(r\), and flip the \(z-r\) edge to any positive even count. The complete physical support is preserved, but the new residual odd set is only \(\{y\}\), so contact fails. This is a finite support/parity obstruction, not a counterexample to the original limiting problem. Restriction to the actual \(D^c\) subevent avoids it.

## 5. A fixed root displacement, with no pointwise Gaussian ratio

For \(d\ne0\), choose a deterministic simple nearest-neighbor path from \(r\) to \(r+d\) of length \(|d|_1\). Let
\[
K_d=\sum_{i=2}^J1_{\{X_i=r+d\}}.
\]
Although \(K_d\le1\) on \(D^c\), retain the count in order to preserve all marking factors. The kernel and the contact preservation above give
\[
\boxed{\quad
E_{\widehat Q_{N,u}}[1_H1_{D^c}K_d]
\le\kappa^{|d|_1}
\frac{u^2e^{u^2/2}}{2W_{2,N}} .
\quad}
\tag{SSS9}
\]

Here is the source-series calculation. Select the matching residual slot in SSS2 and set its old value to \(r+d\). Its \(J-1\) possible positions change the denominator to \((J-2)!\). Write \(\ell=J-2\) and let \(T\) be the parity set of the other \(\ell\) slots. Before surgery the physical source is \(T\triangle\{r\}\triangle\{r+d\}\); afterwards it is \(T\). SSS7–SSS8, followed by dropping the old distinctness constraints, bound the expectation by
\[
\frac{\kappa^{|d|_1}a^2}{uL_N'(u)}
\sum_rw_rw_{r+d}
\sum_{\substack{\ell\ge0\\\ell\ {\rm even}}}
\frac{a^\ell}{\ell!}
\sum_{x_1,\ldots,x_\ell}\prod_iw_{x_i}\,
G(T)P_0^T\{|(T\triangle\{r\})\cap C_r|\ge3\}.
\tag{SSS10}
\]
Only the pair weight changed from the RSC root-collision computation: it is \(w_rw_{r+d}\), not \(w_r^2\). There is no division by \(w_r\) and no pointwise upper bound on \(w_{r+d}/w_r\).

The complete RSC20–RSC23 contraction can be applied to the inner sum, or reconstructed as follows. Contact implies at least two of the \(\ell\) formal slots hit \(C_r\), giving one half of their summed one-hit indicators. The undivided one-hit switching bound leaves \(G(r,x_i)G(T\triangle\{r\}\triangle\{x_i\})\). Wick pairing the distinguished \(r\) in the second correlation gives
\[
\frac{\ell(\ell-1)!!}{2}\,
F_N(r)^2V_N^{\ell/2-1},\qquad \ell\ge2\ {\rm even}.
\]
The \(\ell=0\) contact vanishes. Its full series is
\[
\sum_{k\ge1}\frac{a^{2k}}{(2k)!}
 \frac{2k(2k-1)!!}{2}V_N^{k-1}
=\frac{a^2}{2}e^{u^2/2}.
\tag{SSS11}
\]
Finally,
\[
\sum_rw_rw_{r+d}F_N(r)^2
\le F_N(0)^2\sum_rw_rw_{r+d}
\le F_N(0)^2W_{2,N},
\]
by translation in \(\ell^2\) and Cauchy–Schwarz. Together with SSS4 this proves SSS9 at the original variance and full source.

The same calculation with an extra factor \(J=\ell+2\) gives the useful counted version
\[
\boxed{\quad
E_{\widehat Q_{N,u}}[J1_H1_{D^c}K_d]
\le\kappa^{|d|_1}
\frac{u^2(u^2+4)e^{u^2/2}}{2W_{2,N}}.
\quad}
\tag{SSS12}
\]
Indeed inserting \(2k+2\) in SSS11 multiplies its sum by \(u^2+4\). At the leading \(J=4\) term this factor is four, as required.

## 6. Every near pair in the contact component

Let
\[
B_1(h)=\{d\in\mathbb Z^3:|d|_1\le h\},\qquad
v_h=|B_1(h)|,\qquad
\Sigma_\kappa(h)=\sum_{0<|d|_1\le h}\kappa^{|d|_1}.
\]
Set \(\Sigma_\kappa(0)=0\). SSS9 immediately controls a root-near source, even if that other source was in a different physical component:
\[
\widehat Q(H\cap D^c,\ \exists i>1:0<|X_i-r|_1\le h)
\le\frac{u^2e^{u^2/2}}{2W_{2,N}}\Sigma_\kappa(h).
\tag{SSS13}
\]

For all source pairs in the original root component, the exact additional cost is already paid by SSS12:
\[
\boxed{\quad
\widehat Q(H\cap D^c\cap\mathcal N_h^C)
\le
\frac{u^2(u^2+4)e^{u^2/2}}{4W_{2,N}}
\Sigma_\kappa(h).
\quad}
\tag{SSS14}
\]
To verify the relabeling, fix \(J=j\). The complete tuple/current density in SSS2 is symmetric in all \(j\) slots. On \(D^c\), its complete physical source is precisely the \(j\) distinct tuple sites. If the mark moves to another such source in \(C_r\), the component remains the same and the residual odd-source count in it remains \(|S\cap C_r|-1\). Thus \(H\) is preserved by exchanging the marked slot with a source in that component.

Count every ordered close pair of tuple slots inside \(C_r\), and divide by two for unordered pairs. For each possible first slot, exchange that slot with the mark. Its close partner becomes a residual slot near the new root. The condition that the old mark also lies in the component may then be dropped for an upper bound. Summing over the \(j\) first slots gives
\[
E[1_H1_{D^c}\,(\hbox{number of unordered close pairs in }C_r)]
\le\frac12E\left[J1_H1_{D^c}
 \sum_{0<|d|_1\le h}K_d\right].
\]
Using SSS12 proves SSS14. The factor \(J\) was not discarded and its full series has been evaluated. This argument does not move the mark to a source in an unrelated component.

Since \(\Sigma_\kappa(h)\le v_h\kappa^h\le(2h+1)^3\kappa^h\), choose any fixed
\[
0<c<3/\log\kappa,\qquad h_N^{\log}=\lfloor c\log N\rfloor .
\tag{SSS15}
\]
For every fixed \(U>0\), SSS13–SSS14 are then
\[
O_{\beta_c,c,U}\!\left(
u^2(\log N)^3N^{-3+c\log\kappa}\right)=o_U(u^2)
\quad(0<u\le U).
\tag{SSS16}
\]
Both errors integrate to \(o(1)\) against \(du/u\) on \((0,U]\). Combining this with the already accepted RSC25–RSC28 collision removal allows any positive bounded-field or integrated contact amplitude to be sought on actual complete distinct records whose source pairs **inside the contact component** are at least this logarithmic lattice distance apart. This is an additive amplitude reduction. It gives no relative cutoff for an arbitrarily rare contact without an additional lower bound for its original probability.

## 7. All pairs in the complete record: a direct Wick estimate

Near pairs outside the contact component need a different argument. They can be bounded directly in the actual SSS2 law. This does not move the mark or import a Poisson-pair reference law.

Define
\[
\chi_1(h)=\sum_{d\in B_1(h)}G(0,d),\qquad x=u^2/2.
\]
Then
\[
\boxed{\quad
0\le q_N(u)-q_{N,h}^{\rm sep}(u)
\le
\bigl[(1+x)e^x-1\bigr]\frac{\chi_1(h)}{\lambda_N}
+2x(x+2)e^x\frac{v_h}{W_{2,N}}.
\quad}
\tag{SSS17}
\]
This includes exact repetitions \(h=0\), every occurrence pair and every even \(J\ge4\). The \(J=2\) contribution has been removed before division by the normalizer, which is essential for the small-\(u\) factor.

For the proof, let \(C_h\) count unordered slot pairs at distance at most \(h\). Since \(H\subseteq\{J\ge4\}\),
\[
1_H1_{\mathcal N_h}\le1_{\{J\ge4\}}C_h.
\]
Integrate the physical current in SSS2 and use repeated-label Wick domination. For a fixed close pair of formal slots in a \(j=2k\) tuple, there are two pairing classes. If they are paired to each other, the remaining \((j-3)!!\) pairings contribute
\(A_hV_N^{k-1}\), where
\[
A_h=\sum_{|p-q|_1\le h}w_pw_qG(p,q).
\]
If they are paired to different slots, the number is
\((j-2)(j-3)(j-5)!!=(j-2)(j-3)!!\). Those contractions contribute
\(B_hV_N^{k-2}\), where
\[
B_h=\sum_{|p-q|_1\le h}w_pw_qF_N(p)F_N(q).
\]
For \(j=4\), \((-1)!!=1\); all repeated physical labels remain legitimate formal pairings.

Multiplication by the \(\binom j2\) possible close pairs and the actual factorial weight gives the coefficient
\[
\frac{\binom{2k}{2}(2k-3)!!}{(2k-1)!}
=\frac{k}{2^{k-1}(k-1)!}.
\]
Consequently
\[
E_{\widehat Q}[1_{\{J\ge4\}}C_h]
\le
\frac1{uL_N'(u)}
\sum_{k\ge2}\frac{k\,u^{2k}}{2^{k-1}(k-1)!}
\left[\frac{A_h}{V_N}
 +(2k-2)\frac{B_h}{V_N^2}\right].
\tag{SSS18}
\]
The two scalar sums, divided by \(u^2\), are respectively
\[
(1+x)e^x-1,\qquad 2x(x+2)e^x.
\tag{SSS19}
\]
The first subtraction is precisely the excluded \(k=1\), or \(J=2\), term. Since \(uL_N'(u)\ge u^2\), these are valid upper coefficients.

For each displacement, \(\sum_pw_pw_{p+d}\le W_{2,N}\). Thus
\[
A_h\le W_{2,N}\chi_1(h),\qquad
B_h\le F_N(0)^2W_{2,N}v_h.
\]
After \(V_N=\lambda_NW_{2,N}\) and \(V_N\ge F_N(0)W_{2,N}\), SSS18 proves SSS17. No source-conditioning denominator was silently canceled under a changed probability law: the only denominator throughout is the actual \(uL_N'(u)\).

For fixed \(U>0\), set \(C_U=e^{U^2/2}(2+U^2/2)\). The elementary bound
\((1+x)e^x-1\le x(2+x)e^x\) gives the useful uniform version
\[
\boxed{\quad
q_N(u)-q_{N,h}^{\rm sep}(u)
\le C_Uu^2\left[
\frac{\chi_1(h)}{\lambda_N}
+\frac{v_h}{W_{2,N}}\right],
\qquad 0<u\le U.
\quad}
\tag{SSS20}
\]
These are additive bounds in the original contact law, not relative bounds conditional on a rare contact.

## 8. An explicit growing radius without a new exponent input

Choose
\[
h_N=\lfloor\lambda_N^{1/6}\rfloor .
\tag{SSS21}
\]
Since \(\lambda_N\ge1\), \(h_N\ge1\); because \(\lambda_N\to\infty\), \(h_N\to\infty\) through all real scales. Site counting gives
\[
\chi_1(h_N)\le v_{h_N}\le(2h_N+1)^3
\le27\lambda_N^{1/2}.
\]
The complete Gaussian sum bounds also give
\[
\frac{\lambda_N}{W_{2,N}}
=\frac{V_N}{W_{2,N}^2}
\le\frac{W_{1,N}^2}{W_{2,N}^2}
\le C_G,\qquad C_G=256/\pi^3.
\]
Hence both terms in SSS20 are \(O(\lambda_N^{-1/2})\), and
\[
\boxed{\quad
0\le q_N(u)-q_{N,h_N}^{\rm sep}(u)
\le 27C_U(1+C_G)\frac{u^2}{\sqrt{\lambda_N}},
\qquad 0<u\le U.
\quad}
\tag{SSS22}
\]
In particular, this controls every pair in the complete ghost record, including those in components unrelated to the marked contact.

The radius is microscopic in the original continuum scaling: from
\(\lambda_N\le(256/\pi^{3/2})N^3\),
\[
h_N/N\le (256/\pi^{3/2})^{1/6}N^{-1/2}\longrightarrow0.
\]
No monotonicity of \(\lambda_N\) itself was needed. Its limit to infinity suffices.

The field-integrated error is explicit:
\[
\boxed{\quad
0\le\int_0^U
\bigl(q_N(u)-q_{N,h_N}^{\rm sep}(u)\bigr)\frac{du}{u}
\le \frac{27C_U(1+C_G)U^2}{2\sqrt{\lambda_N}}
\longrightarrow0.
\quad}
\tag{SSS23}
\]
All integrands are nonnegative; Tonelli and the displayed \(u^2\) factor pay the lower endpoint. Thus actual positive contact or integrated contact amplitudes can be studied on this fully separated source subevent with a vanishing additive error. For a relative statement one must additionally pay, for example,
\(q_N(u_N)\sqrt{\lambda_N}/u_N^2\to\infty\). Such a condition is not proved here.

A separately verified polynomial lower bound for the original \(\lambda_N\) could turn this variance-defined radius, or SSS20 directly, into an explicit power of \(N\). This manuscript does not adopt such a new premise. Searches in own magnetic-scale.md only located the older quantitative susceptibility ancestry; those navigation hits are not represented as a fresh proof or as an additional theorem used above.

## 9. Scope, source ownership and complete-current limits

The construction first fixes \(N,u\). SSS6 is a finite-graph factorial argument, and SSS7 is passed with a fixed finite source and path before any source/tuple sums. The kernel changes finitely many counts and preserves the full positive support, including every positive even edge. Its measure domination extends to full current events by the countable-product sigma-field argument; it does not require global weak events to be continuous.

The source series in SSS10 and SSS18 are nonnegative. Tonelli supplies the rearrangements, and the complete Wick contractions give finite upper bounds. The occurrence law at fixed \(N,u\) is the actual summable-field CC/CTR mixture, not a thermodynamic limit with a source moving simultaneously. Translation and the Gaussian \(\ell^2\) comparison are used only in the constructed homogeneous infinite state. The \(du/u\) conclusions use the proved \(u^2\) errors.

The actual fresh source reading carried into this manuscript is:

| Source | Exact identity | Read scope and use |
|---|---|---|
| Own current-center.md | Git blob ffcb3017dab219b18c9129e8966cbb0f1262a7d4, published in c94b34eed60c7b01d820b777b5ba25beab6ed14d | Complete manuscript and reception: actual CTR3 mark/count law, whole current and contact. |
| Own component-contact.md | Git blob 346c3ea2404ebf954a6e28aac260766700c41dd2 at baseline 29b5113e6cea30791a528bbb1d042bc81406edce | Complete §6 and ending scope/source: unique fixed-source laws with local integrability, finite components and summable-field mixture. |
| Own odd-source-gas.md | Git blob 49e08922eb59f3782205d2d406f34d19ac55e7ec, same baseline | Complete §§1–2 and the OSG17 repeated-label proof. Its older parity-factorial mechanism, quadratic repetition cost and Wick/Poisson-pair comparison retain their attribution. No Poisson-pair current law is used here. |
| Peer 3.3.3 gaussian-heat-scale-bridge.md | Git blob e6ef035f99f0058436c54cf3563d6a8c9a8a991e, same baseline | Complete §§1–3.2 and opening §3.3: GHSC2/GHSC4 envelope and full Gaussian sums. |
| Peer 3.3.4 original-p-two-source-gaussian-root-moments.md | Git blob 41e5d8f7738f737a0c23a4773cadcfdc95efb780 at c031a127d3637bc8b8a22c0dfd7d52843f11534f | Complete manuscript: the classical undivided one-hit switching and fixed-witness one-sided passage. No different pair prior or high-moment family imported. |
| CPG author and complete designated review | Author SHA256 934521da870c934cfd7dd45b8bf7a85978e20e9018797361e18037d6c49086b3; review SHA256 d8985f48212771da47d72144d02ff803c014e3c4b3820ef7c2d8f6bf28bd22e9 | Both complete: original normalization and CPG18's inherited original susceptibility-divergence consequence. Optional infrared extension is not used. |
| Accepted frozen RSC author manuscript | SHA256 b690d20a63704dfadb174beeae092687af3672998d384740853f909a2a36eb52 | Complete RSC1–RSC28, authored by the present agent. The one-hit and root-hit contraction are repeated above at the needed level; collision removal is credited. |
| Complete nonauthor RSC review and author reception | Review SHA256 5d4e2566b1facaabeff05864b8a1f408993bea27fe53ac56e6c65df97b33dede; reception SHA256 8c8533c582b10440a372863a8a428d738acb982dfb697fce20c953f491683ffb | Complete review read and accepted before this new freeze. That review covers RSC only, not the new SSS assertions. |

The paths above are the respective unit work files in [the same repository](https://github.com/TheorySwampland/ising-model), or the named frozen scratch manuscripts pending their own publication. There is no claim to have freshly audited all primary ancestors of the classical switching or critical susceptibility inputs. Their inherited source contracts remain explicit.

The additions are the bounded support-preserving finite-path measure comparison, its root-sensitive contact application with a deformed Gaussian pair weight, the paid \(J\)-weighted relabeling inside the actual contact component, and the direct all-count near-pair estimate for the actual response Palm record. The underlying parity-series weights, one-hit switching, Wick domination and Gaussian envelope are old credited inputs. Complete-record mark exchangeability is read directly from CTR3; no theorem for a differently rooted current prior is substituted.

The global SSS22 reduction has a variance-defined growing radius. The logarithmic SSS16 reduction is sharper in its starting \(N^{-3}\) error but pertains to the marked root/contact component after actual collision removal. Neither is a fixed macroscopic separation result. The proof does not promote an additive vanishing error to relative control for arbitrarily rare histories or contacts.

The original fixed \(c,\Delta_\sigma\), full-real-mesh unique field and all Schwartz mixed moments, positive non-Gaussian amplitude, OS/clustering, smooth separated kernels and full finite-image Möbius/SCT covariance remain unpaid. No numerical experiment, mathematical program, simulation or received checker was run. File handling and hashes are administrative only; Python, where used, runs through uv. AGENTS and own ENTRY/problem/input instructions remain the read constraints. AGENTS2 was not read. All peer files were read-only, and all earlier frozen texts remain unchanged.
