# Root-mass FK moments and the current attachment budget

Canonical adoption, batch 94: this complete frozen author proof is preserved below with only this two-line navigation insertion. Raw Git blob af86b2154aa82f2ad08d19b68794f02130b36c3c; exact original bytes and freeze are in [the intake](../input/fk-root-attachment-intake/frozen-manuscripts.json). See [the paired document](review-root-mass-fk-moments-and-current-attachment.md) and [source/role audit](../input/fk-root-attachment-source-audit.md).

Unit Ising 3.3.3. Author: current_six_degree_continuation. New conditional interface, not a positive-floor theorem. Root supplied task selection and source navigation, with no new proof steps. This manuscript is a new object; all earlier author and review objects remain unchanged.

The original critical three-dimensional problem remains open. The proved additions below are a moment bound in the actual root-mass-biased FK law, its event comparison, and a remaining-domain expression for the attachment cost of the known current-to-FK coupling. Neither a same-scale FK confinement bound nor a positive native or retained-field lower bound is proved. “Palm” here means the explicit mass bias in FRA2, not an IIC conditioning.

## 1. Laws, a rooted moment estimate, and its zero branches

Start on any finite zero-field ferromagnetic Ising graph with free boundary and couplings \(J_e\ge0\). Let \(G(x,y)=\langle\sigma_x\sigma_y\rangle\), let \(\phi\) be its physical FK law with edge parameters \(1-e^{-2J_e}\), and use the Edwards–Sokal coupling with independent fair colors for all FK components. Fix a physical root \(o\) and a nonnegative source \(w\). Write
\[
 X=\sum_xw_x\sigma_x,\qquad V=\langle X^2\rangle,\qquad
 F_o=\langle\sigma_oX\rangle,\qquad W_o=\sum_{x\in K(o)}w_x .
 \tag{FRA1}
\]
Then \(E_\phi W_o=F_o\). If \(F_o=0\), \(W_o=0\) almost surely and all unnormalized inequalities below have zero left side; a probability mass bias is not defined. Assume \(F_o>0\), hence \(V>0\), when writing
\[
 d\nu_w^o=\frac{W_o}{F_o}\,d\phi .
 \tag{FRA2}
\]

For every integer \(k\ge1\),
\[
 E_\phi W_o^{\,2k-1}
 \le \langle\sigma_oX^{2k-1}\rangle
 \le (2k-1)!!\,F_oV^{k-1}.
 \tag{FRA3}
\]
To prove the first inequality, condition on the full FK configuration and write \(X=W_o\varepsilon_o+Y\), where \(Y\) is the sum of the other independently colored, nonnegative cluster masses. In the expansion of \(E_{\rm colors}[\varepsilon_oX^{2k-1}]\), the surviving terms have odd powers of \(W_o\varepsilon_o\) and even powers of \(Y\); each is nonnegative. The term with no \(Y\) is \(W_o^{2k-1}\).

For the second inequality use the ordinary first-root pairing inequality [DL7] on the formal even list consisting of \(o\) and \(2k-1\) source labels, then iterate on the remaining list. Each Gaussian matching pairs \(o\) with one source label. After the nonnegative source sums its contribution is \(F_oV^{k-1}\); there are \((2k-1)!!\) such matchings. Repeated physical labels, including a source label equal to \(o\), are retained as formal positions. This is an ordinary moment inequality, not a general higher-cumulant sign or a spectator differentiation rule.

In particular, for every integer \(n\ge0\),
\[
 E_{\nu_w^o}(W_o^2/V)^n\le(2n+1)!!,\qquad
 E_{\nu_w^o}e^{sW_o^2/V}\le(1-2s)^{-3/2}\quad(0\le s<1/2).
 \tag{FRA4}
\]
The second assertion follows by the nonnegative power series and
\(\sum_{n\ge0}(2n+1)!!s^n/n!=(1-2s)^{-3/2}\). It gives uniform integrability of the normalized *mass* \(W_o/\sqrt V\) in this mass-biased law, without any assertion about the cluster diameter.

FRA1–4 also hold in the original infinite critical cubic state, first for fixed finite sources by free-box passage, and then for every fixed nonnegative summable source by monotone source truncation. Indeed all source sums are bounded by \(\|w\|_1\); the finitely supported spin moments converge; Edwards–Sokal identities pass to the critical state, in which there is no infinite FK cluster. In the second passage \(F_o,V\) are the actual infinite-state quantities. This includes a fixed full Gaussian source, but does not identify \(\nu_w^o\) with a two-endpoint Gaussian current law.

## 2. An event comparison and the exact remaining arm condition

For any measurable FK event \(A\), put
\[
 a(A)=\frac{\sqrt V}{F_o}\phi(A).
 \tag{FRA5}
\]
Splitting \(W_o\) at \(L\sqrt V\), using FRA4 with \(s=1/4\), gives
\[
 \nu_w^o(A)\le
 L\,a(A)+2\sqrt2\,e^{-L^2/4}\quad(L>0).
 \tag{FRA6}
\]
The high-mass contribution is \(\nu_w^o(W_o>L\sqrt V)\). No independence between \(A\) and \(W_o\) is used. Hölder and FRA3 with \(k=2\) give the alternative
\[
 \nu_w^o(A)\le 3^{1/3}a(A)^{2/3}.
 \tag{FRA7}
\]
One may take the minimum of these bounds and \(1\). When \(a=0\), absolute continuity gives \(\nu(A)=0\). For \(0<a\le1\), taking \(L=2\sqrt{\log(2\sqrt2/a)}\) in FRA6 yields \(a[1+2\sqrt{\log(2\sqrt2/a)}]\).

Now fix the original zero-field nearest-neighbor cubic model at \(\beta_c\). Let \(B_R=\{x:|x|_\infty\le R\}\) for integer \(R\ge1\), and use
\[
 W_R=|K(0)\cap B_R|,\quad \chi_R=E_\phi W_R=\sum_{y\in B_R}G(0,y),\quad
 V_R^{\rm box}=\left\langle\left(\sum_{B_R}\sigma_x\right)^2\right\rangle,\quad
 d\nu_R=W_R\,d\phi/\chi_R .
 \tag{FRA8}
\]
For integer \(T\ge R\), let \(A_T=\{K(0)\not\subset B_T\}\) and
\(a_R(T)=\sqrt{V_R^{\rm box}}\,\phi(A_T)/\chi_R\).
Equations FRA6–7 compare the exact [CM14] loss
\(\mathcal E(R,T)=\chi_R\nu_R(A_T)\) with the ordinary physical FK arm probability.

Set \(\eta_0=\tfrac12-2\sqrt2e^{-4}>0\). The **conditional** implication
\[
 a_R(T)\le\tfrac18
 \quad\Longrightarrow\quad
 \nu_R(K(0)\subset B_T)\ge\eta_0,\qquad
 m_r\ge\frac{\eta_0}{8}\chi_R\quad(r\ge4T+2)
 \tag{FRA9}
\]
uses \(L=4\) and then the already proved [CM15]. Here \(m_r\) is the actual grid conditional-variance density of CM; its notation does not mean the native current component of this unit. This supplies no lower bound for CM's separate nonnegative remainder \(g_r\).

For comparison with spatial scales, the all-scale susceptibility inequality in [QT4] gives
\[
 V_R^{\rm box}\asymp R^3\chi_R .
 \tag{FRA10}
\]
For the upper bound, the number of pairs with displacement \(z\) is at most \(|B_R|\), and \(\chi_{2R}\le C\chi_R\). For the lower bound, each displacement \(z\in B_R\) has at least \((R+1)^3\) pairs in \(B_R\). Consequently a sufficiently small bound
\(\phi(A_{cR})\le\epsilon\sqrt{\chi_R/R^3}\), with integer rounding, would suffice for FRA9. This is a remaining hypothesis, not an established arm estimate. FRA10 uses the stated all-scale part of QT, not its SQ-only plane assertions.

The former crude estimate \(\mathcal E(R,T)\le|B_R|\phi(A_T)\) loses the mass-bias moment information. FRA6 is a stronger conditional interface. Neither this improvement nor the uniform mass exponential moment pays the arm probability at \(T=cR\).

## 3. IIC convergence: fixed windows do not settle moving windows

The exact mixture identity is
\[
 \nu_R(E)=\sum_{y\in B_R}\frac{G(0,y)}{\chi_R}
                 \phi(E\mid0\leftrightarrow y).
 \tag{FRA11}
\]
The \(y=0\) term has weight \(1/\chi_R\), and its conditional law is the unconditioned \(\phi\).

By [Panis-v2, Theorem 1.1], for every fixed cylinder event \(E\), the conditional law in FRA11 tends to the FK IIC law \(\phi^\infty(E)\), uniformly outside a sufficiently large finite endpoint box. Since \(\chi_R\to\infty\), the total mixture weight in any fixed endpoint box tends to zero. Splitting the sum proves
\[
 \nu_R(E)\longrightarrow\phi^\infty(E).
 \tag{FRA12}
\]
For each fixed integer \(T\), \(A_T\) is a cylinder event: the first exiting path is determined by edges in \(B_T\) and its boundary edges. The IIC has an infinite root cluster almost surely, so \(\nu_R(A_T)\to1\).

This is not an obstruction to FRA9 with \(T=\lfloor cR\rfloor\). The latter observer grows with \(R\); FRA12 is not uniform over that family. In particular, the qualitative three-dimensional mixing in [Panis-v2, Theorem 2.5] supplies no fixed ratio between its inner and outer windows. No moving-window conclusion is extracted from it here.

## 4. What the known current-to-FK coupling must still pay

Use the usual absolute current weights
\(w_J(n)=\prod_eJ_e^{n_e}/n_e!\), and normalize
\(\mathbf P_G^A(n)=1_{\{\partial n=A\}}w_J(n)/Z_G^A\).
For a source pair the set is \(A=\{o\}\triangle\{y\}\); coincident physical marks give the vacuum law, while the physical root \(o\) is retained.

The known coupling [Panis-v2, Proposition 2.6] adds independent Bernoulli edges with probabilities \(1-e^{-J_e}\) to the positive support of one current \(n\sim\mathbf P_G^A\). Its union has free physical FK law conditioned on every component meeting \(A\) evenly. For a pair this is \(\phi_G(\,\cdot\mid o\leftrightarrow y)\).

For completeness its normalization is reconstructed here. For an edge closed in the union, the current is zero and its Bernoulli edge is closed, giving weight \(e^{-J_e}\). For an open edge, the sum over even current counts is
\(\cosh J_e-e^{-J_e}=\sinh J_e\), and the sum over odd counts is also \(\sinh J_e\). For a fixed open graph \(\eta\), compatible parity assignments number
\(2^{|E(\eta)|-|V(G)|+k(\eta)}\), or zero if the component-source compatibility fails. Multiplying the edge weights thus leaves, up to a graph-dependent constant,
\[
 2^{k(\eta)}\prod_{e\in E(\eta)}(e^{2J_e}-1)\,
   1_{\{\eta\text{ is compatible with }A\}} .
 \tag{FRA13}
\]
Normalization is therefore exactly the asserted FK conditioning. Edges with \(J_e=0\) are deleted or treated by continuity. This is a verification and reuse of the existing coupling, not a claim to a new coupling theorem.

Return to uniform cubic coupling \(J_e=\beta_c\). In the actual experiment of FRA11, first choose \(y\in B_R\) with probability \(G(0,y)/\chi_R\), then draw \(n\sim\mathbf P^{\{0\}\triangle\{y\}}\). Let \(C\) be the **complete positive-support component of 0 in this single current**. It is not an odd-support component or a component of a sourced-plus-vacuum sum.

Conditional on \(C\) and its full internal integer-current record, all boundary current edges are zero, and the exterior current has the independent vacuum law on the induced complement \(C^c\). This follows by factoring the absolute current weights and source constraint. Applying FRA13 in that complement makes the exterior union an independent free FK configuration \(\omega\sim\phi^0_{C^c,\beta_c}\). The still independent boundary Bernoulli edges have closing probability \(e^{-\beta_c}\).

For \(C\subset B_T\), define
\[
 N_T(C,\omega)=
 \sum_{\substack{\{u,v\}\text{ cubic edge}\\u\in C,\ v\notin C}}
 1_{\{K_{C^c,\omega}(v)\cap B_T^c\ne\varnothing\}} .
 \tag{FRA14}
\]
Boundary edges are counted with their multiplicity; distinct edges incident to one exterior FK cluster contribute separately. If \(v\notin B_T\), its indicator is already one. The entire root FK component stays in \(B_T\) exactly when every boundary edge leading to an exterior component that reaches \(B_T^c\) is closed. Thus
\[
 \mathbb P_{\mathrm{coup},y}(K_{\rm FK}(0)\subset B_T\mid C,\text{internal current})
 =E_{\phi^0_{C^c,\beta_c}}e^{-\beta_cN_T(C,\omega)}
 \quad(C\subset B_T),
 \tag{FRA15}
\]
where the left side is under the fixed-pair current/Bernoulli coupling, not an FK conditioning on an independently sampled set. It is zero if \(C\not\subset B_T\).

Let \(\mathbb P_R\) denote the precise joint experiment \(y,n,C,\omega\) just specified. Define \(N_T=+\infty\) off \(\{C\subset B_T\}\). Integrating FRA15 gives the original-law identity
\[
 \boxed{\quad
 \nu_R(K(0)\subset B_T)
 =E_{\mathbb P_R}\big[1_{\{C\subset B_T\}}e^{-\beta_cN_T(C,\omega)}\big].
 \quad}
 \tag{FRA16}
\]
No change of endpoint weights or conditional current kernel has been made.

For fixed \(R,T\), FRA16 passes from free outer boxes to the actual infinite critical experiment. There are finitely many vertex sets \(C\subset B_T\); the event that \(C\) is the complete current component uses only its internal and boundary edges. For a fixed such \(C\), deciding each indicator in FRA14 requires only the exterior edges up to first exit from \(B_T\), a finite set. Finite-source current convergence and free FK convergence on the fixed induced complement therefore pass each term. The endpoint sum is finite, and \(G_\Lambda(0,y)/\chi_{\Lambda,R}\to G(0,y)/\chi_R\). Internal integer counts can be summed before passing; finite-coordinate count laws converge in total variation on their countable state space. There is no assertion of total variation convergence of whole infinite currents.

Equivalently, the infinite current coupling in the cited proposition can be used. At criticality its root FK component is finite almost surely, also after any fixed pair conditioning of positive probability, so the contained current component is finite. The two arguments agree and neither permits \(R\) or \(T\) to grow during the outer-box limit.

An exact useful threshold formulation follows. For any real \(L\ge0\), with \(0\le p\le1\) and \(0<\eta\le1\),
\[
 \begin{split}
 \mathbb P_R(C\subset B_T,N_T\le L)\ge p
 &\ \Longrightarrow\ \nu_R(K(0)\subset B_T)\ge pe^{-\beta_cL},\\
 \nu_R(K(0)\subset B_T)\ge\eta
 &\ \Longrightarrow\
 \mathbb P_R(C\subset B_T,N_T\le L)\ge\eta-e^{-\beta_cL}.
 \end{split}
 \tag{FRA17}
\]
For the reverse implication one can choose \(L=\beta_c^{-1}\log(2/\eta)\), yielding a probability at least \(\eta/2\). Hence same-scale positive FK confinement is equivalent, up to fixed constants, to a bounded-attachment positive quantile in this exact joint experiment. A uniformly bounded *mean* of \(N_T\) on a positive subset would suffice by Jensen, but is not needed for this equivalence.

## 5. What the attempted spatial connection leaves unpaid

The complement in FRA14 is genuine and depends on the complete current component. Although the added boundary edges are independent Bernoulli variables, the exterior objects they can attach are critical free FK clusters. One cannot replace them by Bernoulli clusters. Current containment alone controls only the indicator in FRA16, not its exponential factor.

The available same-SQ two-point envelopes and current spatial containment do not, as used here, bound the boundary sum
\[
 E_{\phi^0_{C^c,\beta_c}}N_T(C,\omega)
 =\sum_{u\in C,\ v\notin C:\,u\sim v}
    \phi^0_{C^c,\beta_c}\big(v\leftrightarrow B_T^c\big).
 \tag{FRA18}
\]
An exterior FK cluster can acquire a long attachment without changing an already existing interior pair connection. Thus a free-box loss of pair covariance does not itself equal this escape or attachment loss. No bound for FRA18 or for the weaker positive quantile in FRA17 has been proved in this manuscript.

The two explicit sufficient routes are therefore: pay the ordinary arm estimate in FRA9, or pay the actual current/complement quantile in FRA17. Neither is presently supplied by the reviewed sources. The one-arm paper [EGPS-v2] states a conditional three-dimensional *lower* bound and records the polynomial upper-bound problem as open in that version; its lower bound cannot be used in FRA9. This is a statement about the exact version read, not an exhaustive claim about all later literature.

The scope differs from [MC12–15]: those are ordinary FK cluster-mass and magnetic-tilt bounds, whereas FRA3–7 retain the root source factor \(F_o\) and divide by it only in the actual mass-biased law. The geometric target and its grid consequence are already [CM14–17]. The coupling and fixed-cylinder IIC input are explicitly credited above. The additional conclusions here are conditional interfaces; they do not establish an original native informative lower bound, Gaussian versus true-output comparison, or the non-Gaussian conformal scaling-limit goal.

## Source keys

[CM/CMR] Unit 3.3.8, contact-mass-batch-03.md and its full review, immutable bb2ef36fde7ecc15b2195f3f01321ef53ad02a6b.
[MC/MCR] Unit 3.3.9, magnetic-cluster.md and its full review, same immutable pin; its batch-03 full review was also read.
[DL/DLR] Unit 3.3.6, allocation-directional-laplace.md and its full review, immutable ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2; only ordinary DL7 pairing is needed here.
[QT/QTR] Unit 3.3.4, sq-plane-trace-and-profile-height.md and its full review, immutable 49750f735354bbf8060266fbb64bbda159d47dee; FRA10 uses only all-scale QT4.
[Panis-v2] https://arxiv.org/html/2406.15243v2 . Theorem 1.1, current definitions and convergence, qualitative Theorem 2.5, Proposition 2.6, and the FK IIC proof in Section 3.2 were read in the bounded ranges recorded in the companion ledger.
[EGPS-v2] https://arxiv.org/html/2510.23423v2 . Theorem 1.12 and its surrounding three-dimensional scope discussion; no high-dimensional result is applied here.
The companion source-and-freeze object binds exact repository bytes and distinguishes fresh, retained, and selected-primary reading. No numerical search or peer program was run.
