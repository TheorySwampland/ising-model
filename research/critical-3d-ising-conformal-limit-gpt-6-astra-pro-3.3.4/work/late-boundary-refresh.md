# Late boundary refresh: the gluing norm, selected plane contacts, and remaining interfaces

The new weighted-norm and two-component overlap deductions in §§4–5 passed a [non-author root review](review-late-boundary-refresh.md); its source-reading scope is explicit.

Date: 2026-10-07, batch 8. This is a finite follow-up screen before integration, not a replacement for the present unit's main proofs. The new peer work gives an exact and useful norm for microscopic-plane prediction, a rigorous obstruction to truncating its positive surface expansion, and a stronger contact-count theorem on selected actual critical scales. It does not supply the fixed physical-time connection input of [even-port-transfer.md](even-port-transfer.md), nor the general-region inequality left open in [boundary-quadratic.md](boundary-quadratic.md).

Sections 4–5 below give additional exact comparisons with our existing interfaces. They identify the surviving boundary weight and quantify why many plane contacts are not yet a joining estimate. No new strictly positive normalized four-point amplitude is established.

## 1. Immutable sources and the scope actually checked

All four files below were read in full through the GitHub plugin at the fixed head [db4d44703309c9d88a38273b44e4dd55c9b21060](https://github.com/TheorySwampland/ising-model/tree/db4d44703309c9d88a38273b44e4dd55c9b21060). They belong to unit 3.3.3 and were read only.

| File | Git blob | Scope of this reading |
| --- | --- | --- |
| [markov-boundary-gluing.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/markov-boundary-gluing.md) | 499fd5cf5f0b9a1518b6e23476145b1e9da40543 | Entire manuscript, SG1–SG24, including SG4a–SG4b and SG23a |
| [review-markov-boundary-gluing.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-markov-boundary-gluing.md) | 3a51fc122d979405c38e1844faec4422a7373882 | Entire review; its own certification excludes SG15–SG23a and refers those to another review |
| [square-root-plane-contacts.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md) | 77a199ed444beac95363118679e9e1748b455c94 | Entire manuscript, SQ1–SQ19, bounded/unbounded amplitude split and volume order |
| [review-square-root-plane-contacts.md](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-square-root-plane-contacts.md) | 5d845ba5555fd2cf83a6674e034d99c01c8c61fc | Entire review, including its reproduced Hardy argument and global-event passage |

The displayed new calculations were independently reconstructed here: the squared half-partition density; the regression Gram formula and fixed-volume-limit order; the full-current parity mixture; the disjoint-plaquette conditional orbit bound; the positive truncation identities; the harmonic-average/limsup implication; both amplitude cases; the plane shell and moment estimates; and their deterministic-mixture quantifiers. Sections 4–5 are deductions made here from those exact formulas.

This reading is not a new certification of every earlier primary theorem in their dependency chains. In particular:

- The square-root contact theorem uses the actual lower bound \(\mathcal B_R\ge c\log(2+R)\). The full Hardy calculation is reproduced in the new review and was checked here, conditional on its stated native Duminil-Copin–Panis inequality. The separate primary-paper derivation and its off-axis spectral repair were not reopened in this refresh.
- The one/two-hit identities are the sourced-plus-vacuum identities cited to ADC Proposition A.3, consistent with the current identities already used in our earlier work. Their primary finite proof was not newly reopened here.
- Passing a contact event involving the complete infinite component uses almost-sure finiteness of the fixed-source total component at this critical state. The new review identifies ADC §3.2, footnote 3. That primary finiteness result was not independently re-audited here. The finite-volume moment argument and the passage conditional on this finiteness input were checked.

Thus the new peer contact theorem is accurately reported with its accepted source chain, while this unit's fresh independent verification is the stated finite calculation and conditional deduction. Local current convergence alone is not substituted for the last finiteness input.

## 2. What the new gluing norm says exactly

The finite geometry is a genuine reflection-symmetric free box
\(\Gamma=H\cup B\cup\theta H\), separated by the vertex plane \(B\), with no \(H\)--\(\theta H\) edges. The homogeneous coupling is fixed \(0<\beta<\infty\), and \(t=\tanh\beta\). The reference measures \(\mu_H^0,\mu_B^0\) are the induced free zero-field laws, excluding normal bonds. For a positive-coefficient magnetic source \(X\) in \(H\),
\[
 V(b)=E_H^0\prod_{z\in B}(1+t b_z\sigma_{z^\uparrow}),\qquad
 U_X(b)=E_H^0\!\left[X\prod_{z\in B}
                         (1+t b_z\sigma_{z^\uparrow})\right].
 \tag{2.1}
\]
\(V\) has even Walsh degree, \(U_X\) odd Walsh degree, and all their coefficients are nonnegative. \(V(b)>0\) pointwise. These facts do not make their Walsh values or a difference of polynomials nonnegative.

Put \(Z=\|V\|_{L^2(\mu_B^0)}^2\). Reflection gives the exact actual plane density and conditional mean
\[
 d\mu_B=V^2\,d\mu_B^0/Z,\qquad m_X=U_X/V.
 \tag{2.2}
\]
For every real plane function \(P\),
\[
 \boxed{\quad E_\Gamma|m_X-P|^2
      =\|U_X-PV\|_{L^2(\mu_B^0)}^2/Z.\quad}
 \tag{2.3}
\]
The quotient has disappeared from this quadratic norm because the original plane marginal contains precisely \(V^2\). It has not been ignored or bounded pointwise. Multiplication by \(V\) maps the actual regression space of \(P\)'s into the space of \(PV\)'s.

If \(P=\sum_Ap_Ab_A\), the coefficients of \(PV\) are the XOR convolution
\((p*v)_S=\sum_Ap_Av_{S\triangle A}\). The reference Gram form is
\[
 \langle F,G\rangle_0=\sum_{S,T}f_Sg_T\,g_B(S\triangle T).
 \tag{2.4}
\]
Its entries are nonnegative and its full finite Walsh matrix is positive definite, because \(\mu_B^0\) has full support. This does not remove the signed cancellations in \(U_X-PV\).

For fixed mesh \(a\) and a fixed finite polynomial space in finitely many plane statistics, the outer-volume regression limit exists. Indeed choose a basis \(P_1,\ldots,P_d\) independent as spin functions on the fixed finite support. The defect is
\[
 E_\Gamma[XX^-]-b_\Gamma^{\mathsf T}G_\Gamma^{-1}b_\Gamma,
 \quad
 (b_\Gamma)_i=E_\Gamma[XP_i],\quad
 (G_\Gamma)_{ij}=E_\Gamma[P_iP_j].
 \tag{2.5}
\]
All entries have free-volume limits, and finite energy keeps the limiting finite Gram matrix strictly positive definite. This proves only the fixed-\((a,M)\) outer-volume passage.

The desired strong approximation remains the expressly unproved statement
\[
 \lim_{M\to\infty}\limsup_{a\downarrow0}
       D_{a,M}^{\infty}=0.
 \tag{2.6}
\]
The peer's candidate variables
\(X_a=c\,a^{3-\Delta}\sum f_+(ax)\sigma_x\) and
\(T_a(h)=c\,a^{2-\Delta}\sum h(az)\sigma_{(0,z)}\)
use prospective \(c>0,\ 1/2<\Delta<1\); those parameters are not established as the model's normalization or exponent. Neither a joint bulk/trace limit nor a uniform Gram inverse as \(a,M\) vary follows from (2.5). An argument against a hypothetical Gaussian branch must retain that same branch in the mesh limit and separately justify its trace passage.

## 3. Two different contact or source-count statements

### 3.1 Extensive crossing parity in the positive norm expansion

The positive expansion of \(\|U_X\|_0^2\) is exactly the crossing-parity law of the **single-current** mixture
\[
 \mathbb Q_X=\sum_{x,y\in H}
       \frac{w_xw_yG_\Gamma(x,\theta y)}
            {E_\Gamma[XX^-]}\,\mu_{\{x,\theta y\}}^\Gamma.
 \tag{3.1}
\]
Its normal-bond odd subsets are \(S,T\) on the two sides of the plane. There is no independent vacuum current in (3.1). The full integer current is kept; its parity marginal is obtained by summing exactly the even and odd counts.

In a two-layer patch of side \(2R+1\), the peer chooses
\(m_R=R(2R+1)\) vertex-disjoint normal plaquettes. Conditional on an orbit of their parity toggles, the toggles are independent and both values have probability at least
\(\epsilon_\beta=t^4/(1+t^4)\). Each plaquette contributes an odd upward bond with conditional probability at least \(\epsilon_\beta\). Exponential Markov gives, uniformly in **every feasible source set**,
\[
 \mu_A^\Gamma\{|S|<\epsilon_\beta m_R/2\}
       \le e^{-\epsilon_\beta m_R/8}.
 \tag{3.2}
\]
This is valid on every such patch at every fixed positive coupling; it is not a selected-critical-scale theorem.

If \(U_X^{\le K}\) retains only Walsh source orders at most \(K<\epsilon_\beta m_R/2\), positivity and (3.1) yield
\[
 \frac{\|U_X^{\le K}\|_0^2}{\|U_X\|_0^2}
       =\mathbb Q_X(|S|\le K,|T|\le K)
       \le e^{-\epsilon_\beta m_R/8},
\]
\[
 \frac{\|U_X-U_X^{\le K}\|_0^2}{\|U_X\|_0^2}
       \ge1-2e^{-\epsilon_\beta m_R/8}.
 \tag{3.3}
\]
The same holds for \(V\). This rules out a low-order **positive coefficient truncation**, even below a fixed positive fraction of area. It is not a lower bound for optimal approximation by \(PV\): even low-degree \(P\) retains the entire extensive \(V\), and its signed cancellations are precisely absent from the truncation argument. The denominator in (3.3) is \(\|U_X\|_0^2\), not \(Z\); their ratio is \(E_\Gamma[XX^-]\).

### 3.2 Many contacts of one augmented marked component, on selected scales

The square-root theorem has a different law and different statistic. Let
\[
 A_R^\pm=\pm3Re_1+\Lambda_R,\qquad
 \Pi_R=\{0\}\times[-R,R]^2.
\]
Under \(\mu_{\{x,y\}}\otimes\mu_\varnothing\), with
\(x\in A_R^+\), \(y\in A_R^-\), let \(C_x\) be the complete component of \(x\) in the sum, and \(M_R=|C_x\cap\Pi_R|\). The theorem gives a deterministic unbounded sequence \(R_j\) and fixed \(c_1,c_2>0\) such that
\[
 \Pr(M_{R_j}\ge c_1\sqrt{R_j})\ge c_2
 \tag{3.4}
\]
uniformly in those endpoints and in their deterministic probability mixtures. In particular the mixture proportional to \(w_x^+w_y^-G(x-y)\) is allowed, with its positive source-pair denominator retained. Weights chosen from the sampled currents are not covered.

Here is the checked scale mechanism. The actual bubble input
\(\mathcal B_R\ge c_H\log(2+R)\), and the shell estimate
\[
 \mathcal B_R\le26\sum_{r\le R}
     \frac{[(r+1)^{3/2}q(r)]^2}{r+1},
 \qquad q(r)=G(re_1),
 \tag{3.5}
\]
force \(\limsup (r+1)^{3/2}q(r)\ge\sqrt{c_H/26}\). If this amplitude is unbounded, choose records. If bounded, choose arbitrarily large points with amplitude at least half that lower bound and use the finite ratio of its global supremum to that threshold. Both cases provide one finite constant \(C_{\rm rec}\) and \(n_j\to\infty\) such that, with \(h_j=q(n_j)\),
\[
 q(r)\le C_{\rm rec}h_j
       \left(\frac{n_j+1}{r+1}\right)^{3/2}
 \quad(0\le r\le n_j),\qquad
 h_j\ge c(n_j+1)^{-3/2}.
 \tag{3.6}
\]
Set \(R_j=\lfloor n_j/16\rfloor\). The two-dimensional sum is bounded by \(C(R_j+1)^2h_j\); all endpoint-plane legs and the endpoint denominator are comparable to \(h_j\). The one/two-hit formulas then give
\[
 E M_{R_j}\asymp(R_j+1)^2h_j,\qquad
 E M_{R_j}^2\le C[(R_j+1)^2h_j]^2.
 \tag{3.7}
\]
Paley–Zygmund and the last part of (3.6) prove (3.4). Repeated plane markers are included in the second moment.

This does **not** give all sufficiently large radii, a bounded-ratio sequence, probability tending to one, or \(M_{R_j}/\sqrt{R_j}\to\infty\). The earlier companion theorem used only the susceptibility lower bound and obtained \(R_j^{1/3}\) on a possibly different record sequence; it is not retroactively strengthened under its old premises.

The contacts in (3.4) are vertex visits of one source-plus-vacuum total component. They are not necessarily odd normal bonds, sources left by a conditioning procedure, or vertices of an unaugmented single-current component. A record containing all these contacts cannot be approximated in total variation by records of cardinality \(o(\sqrt{R_j})\), but a selective first-entry record or integration over contacts is not ruled out.

## 4. Exact comparison with our boundary-quadratic gap

### 4.1 The denominator cancellation is specific to the actual reflection

For a general finite zero-field graph \(D\cup B\cup O\), with no \(D\)--\(O\) edge, use the induced zero-field laws and define the positive half-partition factors without normalizing their boundary exponentials:
\[
 V_D(b)=E_D^0e^{J_{DB}(\sigma_D,b)},\qquad
 V_O(b)=E_O^0e^{J_{OB}(\sigma_O,b)},\qquad
 U_X(b)=E_D^0[Xe^{J_{DB}(\sigma_D,b)}].
 \tag{4.1}
\]
Here \(J_{DB}\) denotes the sum of the actual cut-bond interactions. All internal \(B\) interactions are retained in \(\mu_B^0\). Put
\(Z_{DO}=E_B^0[V_DV_O]\). Direct integration gives
\[
 d\mu_B=V_DV_O\,d\mu_B^0/Z_{DO},\qquad
 m_X=U_X/V_D,
\]
and therefore the exact general formula
\[
 \boxed{\quad
 E|m_X-P|^2
   =\frac1{Z_{DO}}E_B^0
      \left[(U_X-PV_D)^2\frac{V_O}{V_D}\right].
 \quad}
 \tag{4.2}
\]
The proof is substitution and cancellation of one, rather than two, factors \(V_D\). In a genuine reflection geometry \(V_O=V_D\), giving (2.3) after the harmless normal-bond constants are removed. In a general region the weight \(V_O/V_D\) remains. Replacing it by one would change the actual boundary law.

Thus the new gluing norm does not remove the partition tilt in our earlier general-region replica comparison. An exact reformulation is available, but a scale-uniform inequality for the weighted norm still needs proof. In particular, the reference weight
\[
 d\omega=(V_O/V_D)\,d\mu_B^0
 \tag{4.3}
\]
is positive but is not automatically a ferromagnetic spin measure. Its Walsh Gram entries are not certified entrywise nonnegative by the original GKS inequalities.

### 4.2 The even response becomes a specific Gram inequality

For nonnegative magnetic sources \(M_1,M_2\) in \(D\), define \(U_i\) as in (4.1), and
\(U_{12}=E_D^0[M_1M_2e^{J_{DB}}]\). Let
\[
 C=E[M_1M_2],\quad
 r_i=E[(E[M_i\mid B])^2],\quad
 R=E(E[M_1\mid B]E[M_2\mid B]),\quad
 Q=\operatorname{Var}(E[M_1M_2\mid B]).
\]
The common weighted norm of (4.3) gives the exact identities
\[
 r_i=\frac{\|U_i\|_\omega^2}{Z_{DO}},\quad
 R=\frac{\langle U_1,U_2\rangle_\omega}{Z_{DO}},\quad
 Q=\frac{\|U_{12}-CV_D\|_\omega^2}{Z_{DO}}.
 \tag{4.4}
\]
Consequently the old general quadratic candidate is precisely
\[
 \boxed{\quad
 Z_{DO}\|U_{12}-CV_D\|_\omega^2
 \ \stackrel{?}{\le}\
 \|U_1\|_\omega^2\|U_2\|_\omega^2
       +\langle U_1,U_2\rangle_\omega^2.
 \quad}
 \tag{4.5}
\]
No arbitrary-region proof of (4.5) follows from positivity of the norm.

In the reflected box, \(\omega=\mu_B^0\) and \(Z_{DO}=Z\), up to the common harmless conventions for cut-bond constants. Conditional independence identifies \(Q\) with the covariance between \(M_1M_2\) and its reflected copy. Ordinary original-model Lebowitz therefore proves (4.5) there, exactly as already established in [even-response.md, §§5–6](even-response.md). This is not a new strict bound. Using \(V,U_1,U_2,U_{12}\) consistently with the normal-bond product convention (2.1), the exact formula is
\[
 \boxed{\quad
 Z^2[-\kappa_4(M_1,M_2,\theta M_1,\theta M_2)]
 =\|U_1\|_0^2\|U_2\|_0^2
   +\langle U_1,U_2\rangle_0^2
   -Z\|U_{12}-CV\|_0^2.
 \quad}
 \tag{4.6}
\]
To verify the last identity, reflection gives
\(r_i=E[M_i\theta M_i]\), \(R=E[M_1\theta M_2]\), and
\(Q=E[M_1M_2\theta M_1\theta M_2]-C^2\); subtract the three Wick terms. Equation (4.6) is the precise signed gluing gap whose nonvanishing would matter to our four-point route.

The positive-coefficient truncation theorem in §3.1 estimates neither the last signed residual in (4.6) nor its strict gap below the first two terms. It also does not prove the stronger general candidate \(Q\le\operatorname{Var}(m_1m_2)\): the latter involves \(U_1U_2/V_D\) in this norm, so the nonlinear denominator reappears. The previously proved special graph classes remain valid, and the previous arbitrary-region gap remains open.

## 5. Why the plane-contact theorem does not yet replace the two-port heat input

Our exact thermal connection kernel in [even-port-transfer.md, §§2–3](even-port-transfer.md) uses two independent pair currents with far marks distributed by
\[
 \pi_x(a)=w_aG_{ax}/F_x,\qquad \pi_y(b)=w_bG_{by}/F_y.
\]
Its heat root weight is proportional to \(P_{N,t}(x,y)u_xu_y\). The source-plus-vacuum law of (3.4), and the single-current gluing law (3.1), are different from this product experiment. Neither can be substituted without an identity or a correctly directed comparison.

Many contacts also fail to guarantee overlap even before removing the vacuum augmentation. Here is an exact first-moment check using the newly proved selected-scale envelope. Take **two independent** experiments of type (3.4), with arbitrary fixed endpoints in the prescribed opposite blocks, and write their contact sets as \(D_1,D_2\subset\Pi_R\). On the selected radii, the one-hit formula and leg comparability give, uniformly in \(z\in\Pi_R\),
\[
 \Pr(z\in D_i)\asymp h_j.
\]
Independence of the experiments, not independence within a component, implies
\[
 \boxed{\quad
 E|D_1\cap D_2|
   =\sum_{z\in\Pi_R}\Pr(z\in D_1)\Pr(z\in D_2)
   \asymp R^2h_j^2.
 \quad}
 \tag{5.1}
\]
The same statement holds after independent deterministic endpoint mixtures, because the single-point constants are uniform.

The new amplitude bound is only \(h_j\ge cR^{-3/2}\); inserted into (5.1), it supplies a lower bound of order \(R^{-1}\), not a nonvanishing one. Indeed the scalar profile \(h_j\asymp R^{-3/2}\) is compatible with the bubble/envelope inequalities used in this deduction. This is a statement about the strength of those scalar inputs, not a claim that the actual model has that profile. If some selected sequence had \(Rh_j\to0\), (5.1) and Markov would even give \(\Pr(D_1\cap D_2\ne\varnothing)\to0\) for these independent experiments. The present theorem does not rule out that amplitude alternative.

A simple finite-set calibration expresses the same counting issue: two independent uniform subsets of size \(\lfloor\sqrt R\rfloor\) in a set of exactly \((2R+1)^2\) points each have many points, but their mean overlap is \(O(R^{-1})\). This is not a current-model counterexample; equation (5.1) already records the actual normalization that a current overlap proof must control.

Even a positive intersection probability for two independently vacuum-augmented components would leave an additional comparison. Our [scale-transfer.md, §4](scale-transfer.md) has an exact chain example in which augmentation raises the meeting probability by the unbounded factor \(1+L(1-\tanh^2\beta)\) over the physical two-current connection probability. That example forbids an unrestricted reverse comparison across general ferromagnetic graphs, not an estimate proved specifically for the target cubic model.

Finally, the local two-root IIC comparison in even-port-transfer remains restricted to \(s_N=o(N)\). Its fixed-time heat mass obeys
\[
 B_{N,t}(s_N)\le
 C(s_N+1)^3/(N^3t^{3/2})\longrightarrow0,\qquad t>0\ \text{fixed}.
 \tag{5.2}
\]
The selected contact theorem describes a genuinely macroscopic component, so it is not itself confined by (5.2). What is missing is its connection to the correct two-pair source law and a positive joining witness at that physical scale. Contact cardinality alone supplies no such connection. Restricting conclusions to its selected scales would be legitimate for constructing at least one non-Gaussian tangent **if** a strict four-point gap were obtained there; none is obtained by the present conversion.

## 6. Concrete next use and closure of this refresh

The most direct boundary continuation is to work with the signed residual in (4.6), or the actual regression residual \(U_X-PV\), retaining the full \(V\) factor and its Gram norm. A useful estimate would have to control cancellations or normalized operator norms for a specified fixed family of smooth predictors, then justify the required mesh/degree order. Low-source-order truncation of \(U_X\) or \(V\) has now been explicitly excluded as a shortcut. Total tangential momentum regularity also leaves high relative momenta untouched, as the peer's cubic Fourier identity shows.

For the two-port route, the relevant next object remains a finite-window joining witness under the original \(\pi_x\pi_y\) and fixed-time heat law. Equation (5.1) suggests what a contact-based approach must add: enough normalized two-component occupation/overlap control, a second moment for that same law, and an augmentation comparison if augmentation is used. A selective first-entry or integrated boundary record may be worth developing, but the new theorems neither construct it nor bound its source insertion norm. In particular, a record of every plane contact is incompatible with the small-source theorem's cardinality range on the selected scales.

No new actual strict lower bound is being integrated from this refresh. The useful additions are the exact zero-field norm, its rigorously identified positive-truncation failure, the selected-scale square-root contact theorem with its correct current law, and the explicit weighted-norm and overlap calculations (4.2)–(5.1). They sharpen the next problem while leaving the original non-Gaussian, pure-power, unique conformal-limit target open.
