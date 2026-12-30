# Short-source switching and the original Gaussian return error

Ising 3.3.3. Author: transport_review. Written 2026-10-09 UTC. This is a new analytic manuscript awaiting complete nonauthor review. Root requested the research problem but supplied no step of the short-source switch or its reflected-screen application. Earlier frozen packets are unchanged. No mathematical program was executed.

The conclusion is an absolute return-error bound for the original pair-source-plus-vacuum currents, averaged with the original Gaussian endpoint law: it is at most \(C/L\), uniformly in the Gaussian width, when the tested offset lies in the inner half of the return box. The proof uses ordinary switching and the already established free-graph reflected screen. Combined with Panis's local current IIC limit, it identifies the one-point connectivity of the three-dimensional double-current IIC. It does not establish one-endedness, a macroscopic intersection lower bound, a positive Binder amplitude, a field scaling limit, or conformality.

## 1. Original law and the event

Throughout the application, \(G(x,y)=G(y-x)\) is the covariance of the critical zero-field nearest-neighbor free Ising state on \(\mathbb Z^3\). Every present lattice edge has coupling \(\beta_c>0\). Let
\[
 w_R(a)=e^{-|a|_2^2/(2R^2)},\qquad
 V_R=\sum_{a,b}w_R(a)w_R(b)G(a,b),\qquad
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G(a,b)}{V_R}.
 \tag{AR1}
\]
Here \(R>0\) is real and \(V_R>0\). Given the ordered physical marks \(a,b\), the two currents have the independent laws \(P^{ab,\varnothing}=P^{ab}\otimes P^\varnothing\). The source notation means symmetric difference: if \(a=b\), the first parity source is empty, but the physical root \(a\) is retained.

For an integer \(L\ge1\), write \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\). An internal connection uses only edges with both endpoints in the displayed vertex set. For \(y\in\Lambda_L\), set
\[
 E_{a,y,L}=\{a\leftrightarrow a+y,\quad
                     a\not\leftrightarrow_{a+\Lambda_L}a+y\},\qquad
 {\cal R}_{R,L}(y)=\sum_{a,b}\pi_R(a,b)P^{ab,\varnothing}(E_{a,y,L}).
 \tag{AR2}
\]
Connections in AR2 use the positive support of the total integer current. The event says that no internal witness exists although a global witness exists. It does not require all connecting paths to stay in the box. If \(y=0\), its probability is zero by the length-zero path convention.

## 2. The finite short-source transfer

First work on a finite connected graph with positive finite ferromagnetic edge couplings. Put \(Z_H^A=\sum_{\partial n=A}\prod_e J_e^{n_e}/n_e!\), \(g_H(A)=Z_H^A/Z_H^\varnothing\), and \(G_H(u,v)=g_H(uv)\). Let \(a,b,c\) be any three physical marks and let \(D\) contain \(a,c\). Define
\(\epsilon_{H,D}(a,c)=P_H^{ac}(a\not\leftrightarrow_D c)\).

For every bounded total-current function \(F\), the ordinary switching lemma, with source sets \(ac\) and \(bc\), gives
\[
 G_H(a,c)G_H(b,c)\,E_H^{ac,bc}F(n_1+n_2)
 =
 G_H(a,b)\,E_H^{ab,\varnothing}
       [F(n_1+n_2)\mathbf1_{\{a\leftrightarrow c\}}].
 \tag{AR3}
\]
Indeed \((ac)\triangle(bc)=ab\). In a finite total current of source \(ab\), the switching feasibility condition for \(bc\) is precisely \(a\leftrightarrow c\): when \(a\ne b\), \(a\) and \(b\) already belong to the same component. The formula also holds when \(a=b\), \(b=c\), or \(a=c\). For \(b=c\), the switched source is empty and the indicator is certain; for \(a=c\), the indicator is certain by convention. If all three coincide, both sides are identical vacuum products. Thus no pendant-clone argument or removal of diagonal physical marks is being used.

Take \(F=\mathbf1_{\{a\not\leftrightarrow_D c\}}\), a function of the total support. Under the left law, the first current alone has sources \(ac\). If that first current supplies an internal path, the total does also. Independence of its two colors therefore yields
\[
 \begin{split}
 &G_H(a,b)P_H^{ab,\varnothing}
       (a\leftrightarrow c,\ a\not\leftrightarrow_D c)\\
 &\qquad=G_H(a,c)G_H(b,c)
             P_H^{ac,bc}(a\not\leftrightarrow_D c)\\
 &\qquad\le G_H(a,c)G_H(b,c)\epsilon_{H,D}(a,c).
 \end{split}
 \tag{AR4}
\]
The scalar prefactor \(G_H(a,c)G_H(b,c)/G_H(a,b)\) is at most one by GKS applied to the spin products \(\sigma_a\sigma_c\) and \(\sigma_b\sigma_c\). This optional bound is not used to discard a source normalizer in the later Gaussian calculation. AR3 is the old switching mechanism; AR4 is its present application to this return event.

## 3. Paying the short-current tail with the old reflected screen

We use the old FE11 free-graph screen, credited there to the plain unit's reflected-current proof. For \(D=a+\Lambda_L\), let \(\theta_{j,L}^{a}\), \(1\le j\le6\), reflect in the six external planes with the corresponding coordinate \(a_i\pm(L+1)\). Every finite induced free outer graph \(H\) containing \(D\) and its external vertex boundary obeys
\[
 G_H(a,c)P_H^{ac,\varnothing}
       (C_a(n_1+n_2)\not\subset D)
 \le 2\sum_{j=1}^6G(a,\theta_{j,L}^{a}c).
 \tag{AR5}
\]
The right side is the actual infinite homogeneous critical covariance; the source \(c\) is in \(D\). This is a component-escape estimate for the short pair \(ac\), not an application of a macroscopic escape estimate to the distant original mark \(b\).

In a finite graph, a current with sources \(ac\), \(a\ne c\), contains an \(a\)-to-\(c\) path. If it has no such path internal to \(D\), its component of \(a\) exits \(D\). Adjoining an independent vacuum only for this inequality can only enlarge that component. Thus
\[
 G_H(a,c)\epsilon_{H,D}(a,c)
 \le 2\sum_{j=1}^6G(a,\theta_{j,L}^{a}c).
 \tag{AR6}
\]
For \(a=c\), the left side is zero and the inequality still holds. The auxiliary vacuum used to bound this single-current marginal is not added to either total in AR3 or AR4. In particular the proof invokes no screen for a union of three independent currents.

Hold \(a,b,c,D\) fixed and exhaust \(\mathbb Z^3\) by finite free boxes. FE4 supplies convergence in total variation of the complete two-current components meeting the fixed marks, separately for sources \((ab,\varnothing)\) and \((ac,bc)\). This passes the nonlocal event on the first line of AR4. The other event in AR3 is a local total-current event after switching; single-color internal connectivity is also local, and finite-count convergence passes \(\epsilon_{H,D}\). All spin normalizers converge to their positive critical values. The far mark \(b\) is fixed at this passage; no source-uniform exhaustion theorem is asserted.

By translation invariance, let
\[
 \epsilon_L(y)=P^{0y}(0\not\leftrightarrow_{\Lambda_L}y),\qquad
 S_L(y)=\sum_{j=1}^6G(0,\theta_{j,L}^{0}y).
 \tag{AR7}
\]
The resulting infinite-law estimates are
\[
 \begin{split}
 P^{ab,\varnothing}(E_{a,y,L})
 &\le \frac{G(y)G(a+y,b)}{G(a,b)}\,\epsilon_L(y),\\
 G(y)\epsilon_L(y)&\le 2S_L(y).
 \end{split}
 \tag{AR8}
\]
Only the first line contains the far endpoint. When \(L\ge2|y|_\infty+2\), every reflected distance is at least of order \(L\). The original pointwise infrared bound therefore gives \(S_L(y)\le C/L\), with one model constant for all these \(y,L\). In particular \(\epsilon_L(y)\to0\) for each fixed \(y\); no pointwise improvement over the infrared power is needed.

## 4. Original Gaussian averaging and the order of limits

More generally, let \(w\ge0\), \(w\in\ell^1(\mathbb Z^3)\), be nonzero and use its original endpoint law \(\pi_w(a,b)=w_aw_bG(a,b)/V(w)\). Our shift convention is \((\tau_yw)(z)=w(z-y)\). Define
\[
 K_w(y)=\sum_{a,b}w_aw_bG(a+y,b).
 \tag{AR9}
\]
Covariance Cauchy--Schwarz and translation invariance give
\[
 0\le K_w(y)\le
 \sqrt{V(\tau_yw)V(w)}=V(w).
 \tag{AR10}
\]
All these sums converge absolutely; no inverse covariance or unsigned replacement of a signed source is involved. Multiplying AR8 by the original \(\pi_w\) cancels only the factor \(G(a,b)\) already present in that law. Tonelli gives
\[
 \boxed{\quad
 {\cal R}_{w,L}(y)
 \le G(y)\epsilon_L(y)\frac{K_w(y)}{V(w)}
 \le 2S_L(y)\le\frac{C}{L},
 \qquad L\ge2|y|_\infty+2 .
 \quad}
 \tag{AR11}
\]
In particular AR11 holds for AR1 at every real \(R>0\), with the same constant. It is stronger than the ordered-limit question:
\[
 \lim_{L\to\infty}\sup_{R>0}{\cal R}_{R,L}(y)=0
 \quad\hbox{for each fixed }y.
 \tag{AR12}
\]
The full Gaussian law is retained. One valid construction first passes every fixed ordered source pair to its original infinite law and then sums the nonnegative \(\ell^1\) coefficients. Equivalently, at fixed \(R\), restrict \(w_R\) unchanged to free boxes. The normalizers converge by domination by \(w_R(a)w_R(b)\), and finite endpoint truncation plus FE4 passes the complete marked mixture. Its discarded unnormalized mass is bounded by the tail of \(\sum_{a,b}w_R(a)w_R(b)\). This is the already established summable-mixture passage recalled by CT from ID, not a new exhaustion theorem. Only after this fixed-\(R\) construction is any scale limit taken.

There is no assertion that the finite-box Gaussian average satisfies AR11 uniformly for all roots near that box's boundary. The proof first uses an outer graph containing the translated return box for each fixed pair, then passes to the homogeneous infinite law. No omitted boundary roots or a changed finite-box normalization are hidden in the argument.

## 5. Consequence for the local current IIC limit in dimension three

Let \(\mathsf I=P^{0\infty,\varnothing}\) be the current measure constructed by Panis's Theorem 3.1, and \(E_L(y)=\{0\leftrightarrow_{\Lambda_L}y\}\). We use only that theorem's direction-independent convergence for fixed local events. No nonlocal event is passed through it.

Under AR1 the displacement \(d=b-a\) has probability
\[
 q_R(d)=\frac{G(d)\sum_a w_R(a)w_R(a+d)}{V_R}.
 \tag{AR13}
\]
For each fixed \(K\), Gaussian Cauchy--Schwarz, CT4 and critical susceptibility divergence give
\(q_R(\Lambda_K)\le C\chi_K/\lambda_R\to0\), where
\(\chi_K=\sum_{d\in\Lambda_K}G(d)\) and \(\lambda_R=\sum_dw_R(d)G(d)\to\infty\). For an explicit old sufficient input, Simon's critical lower bound \(G(d)\ge c/(1+|d|_\infty)^2\), recalled in Duminil-Copin--Panis v2 (1.7), gives \(\lambda_R\ge c'R\) by summing lattice shells up to \(R\).
Thus the relative local current law is the mixture
\(\sum_dq_R(d)P^{0d,\varnothing}\), and Panis's theorem implies
\[
 \sum_{a,b}\pi_R(a,b)P^{ab,\varnothing}
       (a\leftrightarrow_{a+\Lambda_L}a+y)
 \longrightarrow \mathsf I(E_L(y))
 \quad\text{for each fixed }L,y.
 \tag{AR14}
\]
To justify the uniformity actually used, fix a local event and an error tolerance. The direction-independent limit provides a \(K\) outside which all the corresponding probabilities differ from the IIC value by that tolerance. The contribution from \(\Lambda_K\) is at most \(q_R(\Lambda_K)\). This does not give an estimate for a growing observation window.

The ordinary global switching identity gives exactly
\[
 \sum_{a,b}\pi_R(a,b)P^{ab,\varnothing}(a\leftrightarrow a+y)
 =G(y)\frac{K_{w_R}(y)}{V_R}\longrightarrow G(y).
 \tag{AR15}
\]
Here the last limit has an elementary Gaussian proof independent of any far-endpoint relative-gradient estimate. Translation invariance and symmetry give
\(V(w_R-\tau_yw_R)=2(V_R-K_{w_R}(y))\).
For \(R\ge\max(1,|y|_2)\), differentiating the continuous Gaussian along the segment from \(z\) to \(z+y\) gives
\(\lvert w_R(z+y)-w_R(z)\rvert\le C|y|_2R^{-1}w_{2R}(z)\).
For example, \(|z+sy|^2\ge |z|^2/2-|y|^2\) and the bounded function \(r e^{-r^2/4}\) prove that bound. Entrywise positivity and GW4 then yield
\[
 0\le1-\frac{K_{w_R}(y)}{V_R}
 \le C\frac{|y|_2^2}{R^2}\frac{V_{2R}}{V_R}
 \le C'\frac{|y|_2^2}{R^2}.
 \tag{AR16}
\]
Subtract AR14 from AR15, apply AR11, and then let \(L\to\infty\). Every finite connecting path is contained in some \(\Lambda_L\), so monotone convergence under \(\mathsf I\) gives
\[
 \boxed{\quad
 \mathsf I(0\leftrightarrow y)=G(y),\qquad
 0\le G(y)-\mathsf I(E_L(y))
       \le2S_L(y)\le C/L
 \quad(L\ge2|y|_\infty+2).
 \quad}
 \tag{AR17}
\]
The \(R\)-limit exists along all real \(R\to\infty\), hence along the original SQ family without a further subsequence. The limits were not interchanged: AR14 is local at fixed \(L\); AR11 supplies the independent uniform remainder; only then is \(L\) increased. The identity concerns the double-current IIC's one-point connectivity. No assertion about the number of its ends is made.

## 6. Earlier inputs, corrected research direction, and remaining gaps

Panis's v2 Proposition 3.3 states its collection of further IIC properties in \(d\ge4\), followed by a known conditional \(d=3\) extension under \(|x|G(x)\to0\). The present argument is a separate application of ordinary switching and the repository's reflected screen to the one-point statement only. That published sufficient condition is not being reproved or claimed as new. Nor is a priority claim over all literature made. The checked Section 6 formulas are not substituted for the finite proof above; possible ambiguities in the displayed residual event and final complement formula are recorded only as reasons not to use those lines.

An initially derived checkpoint identified the ordered averaged-return limit with \(G(y)-\mathsf I(0\leftrightarrow y)\) using AR13--16. It had not paid that gap. The subsequent finite short-source transfer AR3--8 is the additional step that pays it. This actual development order is preserved in the ledger.

For comparison, replacing the published pointwise condition by \(\lambda_R/R^2\to0\) would not have weakened it. CT3 with \(R=|z|_\infty\) proves one direction. Conversely, for any \(\varepsilon>0\), the pointwise condition bounds \(G(z)\le\varepsilon/(1+|z|_\infty)\) outside a fixed cube; Gaussian summation gives \(\lambda_R/R^2\le o(1)+C\varepsilon\). Moreover GW4b gives
\(\lambda_s/s^2\le C\lambda_r/r^2\) for every \(s\ge r\ge R_0\), with a fixed model constant and threshold. Hence vanishing along any unbounded original family would force the all-real limit. Binder collapse has not been proved here to imply this condition, and AR11 does not need it.

CT9 controls complete components outside the absolute macroscopic box \(\Lambda_{MR}\); it cannot be applied with \(M=L/R<4\) to infer a fixed-root return bound. CT14--15 concern deterministic observer contractions. A query placed at the sampled source \(a\) is not such an observer: in fact the deletion covariance satisfies \(B_C(a,a+y)=G(y)\), because \(a\in C\) and the deleted covariance is extended by zero on \(C\). Thus a direct substitution of this source-adapted observer into a small deterministic bulk contraction would be invalid. This observation does not prove that no further use of the four-point identities is possible.

RM and PCC use their explicitly normalized four-source measures, different from AR1. Their large-scale weighted occupation and complete-component escape statements remain valid in their own laws; they were not used to replace the original two-current law here. This calculation supplies neither a nonvanishing overlap between two distant source components nor the dynamic source/response amplitude needed by the native capture routes.

The rate in AR11 is absolute. If \(y\) grows, a relative error would cost division by \(G(y)\). Likewise summing AR17 over many test vertices costs their count unless additional structure is proved. It is therefore not a macroscopic intersection or field-uniqueness theorem. The original non-Gaussian conformal-limit problem remains open.

## 7. Sources and review status

The exact copied sources, actually read scopes, primary URLs/returned ranges, and author-history statements are bound separately. Proof inputs are ordinary switching; FE4 and FE11 (including the original reflected screen); the original positive covariance and infrared estimate; CT4; GW4; critical susceptibility divergence; and Panis's local Theorem 3.1. CT14--15, RM, PCC, GW4b and the old source-channel notes are used only for scope/ancestry comparisons unless specified above. Reading or copying an existing review adds no new review vote. This manuscript has no independent verdict until a separately frozen nonauthor review is completed.

Local exact sources: [FE](../../../review/independent-source-preparation/sources/FE.md) and [its complete review](../../../review/independent-source-preparation/sources/FE-review.md); [CT](CT.md) and [its complete review](CT-review.md); [GW](../../../review/independent-source-preparation/sources/GW.md) and [its complete review](../../../review/independent-source-preparation/sources/GW-review.md). The versioned primary inputs are [Panis v2](https://arxiv.org/html/2406.15243v2), Lemma 2.3 and Theorem 3.1, and the old estimates (1.6)--(1.7) recalled in [Duminil-Copin--Panis v2](https://arxiv.org/html/2404.05700v2). The finite switching proof above retains all source factors explicitly.
