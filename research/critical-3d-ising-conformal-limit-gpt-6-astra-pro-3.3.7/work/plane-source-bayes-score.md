# The actual plane source likelihood and its bounded Bayes budget

Unit **Ising 3.3.7**, batch **027**, 2026-10-12 UTC. Author candidate **v2**.
Mathematical contributors: **/root/audit_response** and **root / Lacia**.
A complete new noncontributor review is pending. The original problem remains **OPEN**.

## 1. Object, result, and prior ownership

This manuscript concerns the **actual singly q-sourced physical fold**, observed through the entire microscopic reflection plane. Its plane likelihood is the normalized conditional variance of a positive upper source. The source identity is already contained in [FCS4–5 and FCS20](folded-cluster-source-law.md); the reflection conditional product is the original [IF](information-flow.md) input, also used in [CC14](conditional-cumulant.md). These identities are retained with their actual normalizations.

The quantitative step here completes the finite signed-field comparison of [WC12–14](weak-channel.md) through arbitrary finite plane pins and then the whole plane. It gives a pointwise upper bound on this particular likelihood, and a finite-energy lower bound. Standard Bayes optimization and elementary divergence inequalities then become explicit original-model statements. Neither Bayes theory nor the underlying Ding–Song–Sun inequality is claimed as a new general theorem.

Under H2 alone, the upper bound is uniform along the fixed positive-source scaling family. Under H2 plus the extra Gaussian bulk branch G, the old **PK33 / CC31 full-plane conditional-variance concentration** already supplies the difficult convergence input. We apply that existing theorem to this source likelihood; we do not rename or weaken it to a fixed smooth-observer result. Its implication covers every mesh-dependent bounded plane observer. No positive response floor, proof of H2, or exclusion of G is obtained.

Section 9 adds a uniform criterion that does not assume H2 or G: among all finite positive upper sources in this same original state with bounded variance ratio, a vanishing fourth-order deficit of the **single positive envelope \(U+\theta U\)** forces the full-plane likelihood to approach one. The source-to-Gaussian comparison is the already proved CDG application of CP/WI; the conditional-kernel rigidity is also prior. The new conclusion is their uniform normalized-source Bayes consequence. It supplies no explicit modulus and no actual lower response bound.

## 2. One physical source and its exact plane law

Use the specified nearest-neighbor, unit-coupling, zero-field critical free state \(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). Write
\[
 H=\{x_1>0\},\quad P=\{x_1=0\},\quad
 \theta(x_1,z)=(-x_1,z),\quad
 \mathcal B=\sigma(\sigma_i:i\in P),\quad \pi=\mu|_{\mathcal B}.
\]
For a nonzero, finitely supported \(w:H\to[0,\infty)\), set
\[
 U=\sum_{x\in H}w_x\sigma_x,\qquad
 Q=\frac{U-\theta U}{2},\qquad
 V=E_\mu U^2,\quad C=E_\mu U\,\theta U,\quad
 m=E_\mu(U\mid\mathcal B),\quad v=\operatorname{Var}_\mu(U\mid\mathcal B).
 \tag{PSB1}
\]
Reflection conditional iid across the entire plane, with the plane counted once, gives
\[
 C=E_\pi m^2,\qquad E_\pi v=V-C,\qquad
 E_\mu(Q^2\mid\mathcal B)=\frac v2,\qquad
 2z:=2E_\mu Q^2=E_\pi v .
 \tag{PSB2}
\]
These follow by expanding the square and using the equal conditional means and conditional independence of \(U,\theta U\). Section 3 proves \(E_\pi v>0\), so the following densities are well defined:
\[
 d\mu_w=\frac{Q^2}{z}\,d\mu,\qquad
 \pi_w=\mu_w|_{\mathcal B},\qquad
 \boxed{\quad R=\frac{d\pi_w}{d\pi}
          =\frac{E_\mu(Q^2\mid\mathcal B)}z
          =\frac{v}{2z},\qquad E_\pi R=1.\quad}
 \tag{PSB3}
\]
The first law is a full physical spin tilt. Its plane marginal is the observation of interest, not an independent two-replica prior.

Here is the precise connection with FCS's complete source component. Under the actual folded geometry
\(\mathbb B(dD,d\eta^q,d\eta^t)=\rho(dD)\phi_D^q(d\eta^q)\phi_D^t(d\eta^t)\), put \(W_K=\sum_{x\in K}w_x\) and \(M_w=\sum_{K\in\mathcal C_q}W_K^2\). Original fair q-component colors give \(E(Q^2\mid D,\eta^q,\eta^t)=M_w\); their colors are conditionally independent of the t colors, which carry the plane spins. Consequently, for every bounded plane \(F\),
\[
 \frac{E_\mu[Q^2F]}z
 =E_{\widehat{\mathbb B}_w,\ \text{original t colors}}F,\qquad
 d\widehat{\mathbb B}_w(D,\eta^q,\eta^t,x,y)
 =\frac{w_xw_y}{z}\mathbf1_{\{x,y\in D,\ x\leftrightarrow y\}}\,
       d\mathbb B .
 \tag{PSB4}
\]
Summing the ordered marks produces \(M_w/z\), not a per-configuration replacement of \(z\). This is exactly the retained-sector marginal in FCS4–5. It does not say that fair q colors remain the conditional q-color law after the full \(Q^2\) spin tilt. The bound on \(R\) below is a bound on a **plane marginal**, not on \(A_w(D)/z\), \(M_w/z\), or the full spin density \(Q^2/z\).

## 3. Finite signed fields, hard pins, and the full-plane bound

The primary input is Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Theorem 1.1 and Corollary 1.3. On a finite graph with nonnegative pair couplings, a field enters as \(\sum_xh_x\sigma_x\). For every finite **real signed** field,
\[
 0\le \operatorname{Cov}_{\mu_\Lambda^h}(\sigma_x,\sigma_y)
       \le E_{\mu_\Lambda^0}\sigma_x\sigma_y .
 \tag{PSB5}
\]
The lower bound is finite-graph FKG: arbitrary linear fields preserve the ferromagnetic lattice condition. The upper bound follows by differentiating their Theorem 1.1 at a nonnegative one-site perturbation of the arbitrary signed base field. This input is valid at \(\beta_c\), without a high-temperature restriction. It does not assert monotonicity as an arbitrary signed field is multiplied by a scalar.

For a fixed finite-support \(h\) in the infinite original state, define \(d\mu^h=e^{h\cdot\sigma}d\mu/E_\mu e^{h\cdot\sigma}\). For every cylinder \(A\), free exhaustion gives
\[
 E_{\mu_\Lambda^h}A
 =\frac{E_{\mu_\Lambda}[Ae^{h\cdot\sigma}]}
        {E_{\mu_\Lambda}e^{h\cdot\sigma}}
 \longrightarrow E_{\mu^h}A,\qquad
 0\le\operatorname{Cov}_{\mu^h}(\sigma_x,\sigma_y)\le G(x,y),
 \quad G(x,y)=E_\mu\sigma_x\sigma_y .
 \tag{PSB6}
\]
The functions in the ratio are bounded cylinders and the limiting denominator is positive. This is WC13–14, with the needed passage reproduced. The same passage preserves FKG for bounded increasing cylinder functions.

Fix a finite \(A\subset P\) and a pattern \(\tau\in\{-1,1\}^A\), and put \(B_\tau=\{\sigma_A=\tau\}\). One-site finite energy and sequential conditioning imply
\(\mu(B_\tau)\ge\epsilon_\beta^{|A|}>0\), where
\(\epsilon_\beta=(1+e^{12\beta_c})^{-1}\).
Indeed the conditional probability of either sign given the full complement is at least \(\epsilon_\beta\); taking conditional expectations gives the same bound given any previously fixed finite coordinates.

For \(K>0\) and \(h_i=K\tau_i\mathbf1_{\{i\in A\}}\), the tilt is constant on \(B_\tau\), while outside it loses at least \(2K\) in its exponent. Thus
\[
 \mu^{K\tau}(\,\cdot\mid B_\tau)=\mu(\,\cdot\mid B_\tau),\qquad
 \left\|\mu^{K\tau}-\mu(\,\cdot\mid B_\tau)\right\|_{\rm TV}
 =\mu^{K\tau}(B_\tau^c)
 \le\frac{e^{-2K}}{\mu(B_\tau)} .
 \tag{PSB7}
\]
The equality follows by separating the mixture into its disjoint \(B_\tau\) and \(B_\tau^c\) parts. For this fixed pattern, let \(K\to\infty\) in PSB6. Bounded spin moments converge in total variation, proving
\[
 0\le\operatorname{Cov}_\mu(\sigma_x,\sigma_y\mid\sigma_A=\tau)
       \le G(x,y).
 \tag{PSB8}
\]
FKG for increasing cylinder functions passes by the same argument. There is no construction of a nonsummable infinite signed-field state.

Now choose finite \(A_N\uparrow P\) and \(\mathcal B_N=\sigma(\sigma_i:i\in A_N)\). The bounded conditional first and second spin moments converge almost surely to the corresponding \(\mathcal B\)-conditional moments. Since the lattice pairs are countable, a common full-\(\pi\)-measure set carries
\[
 \boxed{\quad
 0\le\operatorname{Cov}_\mu(\sigma_x,\sigma_y\mid\mathcal B)
          \le G(x,y)\quad(x,y\in H).
 \quad}
 \tag{PSB9}
\]
For full conditional FKG, apply the same argument to pairs in a countable family of rational-valued increasing cylinder functions, then approximate an arbitrary increasing function uniformly on its finite spin cube. Their products are also bounded cylinders. This gives the conditional FKG statement on one common set; no countability claim about all arbitrary measurable increasing functions is needed here.

For \(x\in H\), \(\mathcal B\) is contained in the sigma-field of the complement of \(x\). The original one-site DLR law therefore gives, by conditional total variance,
\[
 \begin{split}
 \operatorname{Var}_\mu(\sigma_x\mid\mathcal B)
 &\ge E_\mu\!\left[
       \operatorname{sech}^2\!\left(\beta_c\sum_{y\sim x}\sigma_y\right)
       \,\middle|\,\mathcal B\right]\\
 &\ge \nu_\beta,\qquad \nu_\beta=\operatorname{sech}^2(6\beta_c)>0 .
 \end{split}
 \tag{PSB10}
\]
Positive coefficients permit summing PSB9, while conditional FKG makes the off-diagonal terms nonnegative for the lower estimate. Hence
\[
 \boxed{\quad
 \nu_\beta\sum_xw_x^2\le v\le
       \sum_{x,y}w_xw_yG(x,y)=V .
 \quad}
 \tag{PSB11}
\]
In particular \(2z=Ev>0\). Define
\[
 \ell=\frac{\nu_\beta\sum_xw_x^2}{2z},\qquad
 \kappa=\frac V{2z}.
 \quad\text{Then}\quad
 \boxed{\quad 0<\ell\le R\le\kappa<\infty,\qquad
                   \ell\le1\le\kappa.\quad}
 \tag{PSB12}
\]
This summation uses \(w\ge0\). Entrywise PSB9 is not a Loewner comparison for arbitrary signed bulk sources. The distinct signed-source Loewner **plane-pair response** theorem in [PO](plane-response-order.md) has different indices and does not license such a replacement.

The common sets above may also include the countably many conditional reflection identities for spin pairs and their images under global spin flip. On that set they imply all displayed conditional identities simultaneously for every finite coefficient vector. Flip symmetry permits versions with \(v(-\tau)=v(\tau)\) and \(R(-\tau)=R(\tau)\). None of this exchanges \(N\to\infty\) with a mesh limit.

## 4. All moments and exponential budgets

The normalization \(ER=1\), together with PSB12, gives for every real \(p\ge1\)
\[
 E_\pi R^p\le\kappa^{p-1}.
 \tag{PSB13}
\]
Convexity puts \(e^{tr}\), \(0\le r\le\kappa\), below its endpoint chord. Consequently the exact interval budget is
\[
 \boxed{\quad
 E_\pi e^{tR}\le
       1+\frac{e^{t\kappa}-1}{\kappa}
       \qquad(t\in\mathbb R).
 \quad}
 \tag{PSB14}
\]
These are pointwise-density consequences, so no moment-determining argument or exponential-series interchange is required.

The weaker Wick budget considered during formation is also valid. Conditional Jensen and \(v\le E(U^2\mid\mathcal B)\), followed by the positive-source pairing inequality [BS29](boundary-screening.md), give for integers \(p\ge1\)
\[
 E R^p\le\frac{E U^{2p}}{(2z)^p}
       \le(2p-1)!!\,\kappa^p,\qquad
 E e^{tR}\le(1-2\kappa t)^{-1/2}
       \quad(0\le t<(2\kappa)^{-1}).
 \tag{PSB15}
\]
The last step follows by Tonelli and the Gaussian even-moment series. Repeated physical labels are allowed in BS29. This inherited bound is recorded to fix its constants, but PSB13–14 are the stronger budget used below. No pointwise inequality comparing an absolute spin sum with a positive-coefficient signed spin sum is used.

## 5. Optimal response and finite plane windows

For any \(\mathcal B\)-measurable \(0\le W\le1\), write \(d=\|\pi_w-\pi\|_{\rm TV}\). Directly from PSB3,
\[
 \boxed{\quad
 d=\frac12E_\pi|R-1|
   =\sup_{0\le W\le1}\{E_\mu W-E_{\pi_w}W\}
   =\sup_{0\le W\le1}|E_\mu W-E_{\pi_w}W|.
 \quad}
 \tag{PSB16}
\]
Indeed the difference is \(E_\pi[(1-R)W]\); its maximum is \(E(1-R)_+\), attained by \(W_*=\mathbf1_{\{R<1\}}\). The mean-zero identity \(E(R-1)=0\) identifies both positive parts with half the absolute mean. The optimizer can therefore be chosen global-spin-flip even. It need not be local, spin-monotone, or a nonnegative-coefficient even polynomial. In particular, FCS21's separately nonnegative complete-component deletion and reflection-repair terms are not inherited for this Bayes optimizer.

For the original response normalization of FCS20,
\[
 B_W:=-\operatorname{Cov}_\pi(v,W)
      =2z\,[E_\mu W-E_{\pi_w}W],\qquad
 \sup_{0\le W\le1}B_W=2z\,d .
 \tag{PSB17}
\]
This algebra holds for every bounded plane \(W\). CC's sign result for its specified positive even observables is an additional statement about that class, not a claim that \(B_W\ge0\) for all bounded \(W\).

For the same exhaustion \(\mathcal B_N\uparrow\mathcal B\), the restricted likelihood is exactly
\[
 r_N=\frac{d(\pi_w|_{\mathcal B_N})}{d(\pi|_{\mathcal B_N})}
     =E_\pi(R\mid\mathcal B_N),\qquad
 \ell\le r_N\le\kappa .
 \tag{PSB18}
\]
This follows by testing against any bounded \(\mathcal B_N\)-measurable function. Conditional Jensen and the martingale limit give
\[
 d_N:=\frac12E|r_N-1|\uparrow d,\qquad
 r_N\longrightarrow R\text{ in every fixed finite }L^p(\pi).
 \tag{PSB19}
\]
For completeness, finite-coordinate functions are dense in \(L^p(\pi)\) because their algebra generates \(\mathcal B\). Approximate \(R\) by a function \(F\) measurable in one finite window. For larger \(N\), conditional contraction gives \(\|r_N-R\|_p\le2\|F-R\|_p\). This proves the norm convergence; bounded martingale convergence supplies the almost sure version. The finite-window optimum is \(\mathbf1_{\{r_N<1\}}\), again even.

With \(J_N=E(r_N-1)^2\) and \(J=E(R-1)^2\), conditional orthogonality yields the exact residual
\[
 J-J_N=E(R-r_N)^2,\qquad
 0\le d-d_N\le\frac12E|R-r_N|.
 \tag{PSB20}
\]
Also \(E r_N\log r_N\uparrow E R\log R\), by conditional Jensen and bounded convergence on \([\ell,\kappa]\). Every statement in this paragraph fixes the source first. There is no estimate uniform over growing sources on how large a window must be; convergence of \(\|r_{N(a),a}-R_a\|_p\) for an arbitrary growing schedule does not follow merely from this fixed-source martingale theorem.

## 6. Divergences, interval constants, and the reverse-entropy fee

The likelihood makes the usual divergences explicit:
\[
 \begin{split}
 J&=\chi^2(\pi_w\|\pi)=E(R-1)^2
      =\frac{\operatorname{Var}_\pi(v)}{(2z)^2},\\
 \mathcal H&=D(\pi_w\|\pi)=E[R\log R]
      =E[R\log R-R+1],\\
 \check{\mathcal H}&=D(\pi\|\pi_w)=E[-\log R].
 \end{split}
 \tag{PSB21}
\]
All are finite for a fixed source by PSB12. Let \(X=R-1\). Its positive and negative parts both have expectation \(d\), with \(X_+\le\kappa-1\) and \(X_-\le1-\ell\). Cauchy–Schwarz and the two interval endpoints give
\[
 \boxed{\quad
 4d^2\le J\le(\kappa-\ell)d,\qquad
 J\le(\kappa-1)(1-\ell)\le\kappa-1 .
 \quad}
 \tag{PSB22}
\]
For the last bound, expand \(E[(R-\ell)(\kappa-R)]\ge0\) and use \(ER=1\). More generally, for real \(p>1\),
\[
 E|R-1|^p
 \le\big[(\kappa-1)^{p-1}+(1-\ell)^{p-1}\big]\,d,
 \qquad E|R-1|=2d.
 \tag{PSB23}
\]
Forward entropy satisfies
\[
 \boxed{\quad
 2d^2\le\mathcal H\le\min\{J,\log\kappa\}.
 \quad}
 \tag{PSB24}
\]
The upper bounds follow from \(\log r\le r-1\), and from \(R\log R\le R\log\kappa\) followed by \(ER=1\). Here is an elementary proof of the lower bound. If \(d>0\), choose \(A=\{R>1\}\), set \(q=\pi(A)\in(0,1)\), \(p=\pi_w(A)=q+d\), and apply conditional Jensen on \(A,A^c\):
\[
 \mathcal H\ge
 p\log\frac pq+(1-p)\log\frac{1-p}{1-q}
 \ge2(p-q)^2=2d^2.
 \tag{PSB25}
\]
For fixed \(q\), the middle expression has value and first derivative zero at \(p=q\), and second derivative \(1/[p(1-p)]\ge4\). Integration proves the inequality, with endpoint limits if needed. If \(d=0\), \(R=1\) almost surely. Thus no separate unverified entropy comparison is imported.

For any family of these source laws with \(\sup\kappa\le K<\infty\), the preceding inequalities imply
\[
 \boxed{\quad
 d\to0\ \Longleftrightarrow\ J\to0\
 \Longleftrightarrow\ \mathcal H\to0\
 \Longleftrightarrow\ \|R-1\|_{L^p}\to0
 \text{ for every fixed finite }p\ge1.
 \quad}
 \tag{PSB26}
\]
In fact convergence of any one such \(L^p\) norm implies \(d\to0\), and PSB23 then gives all the others. Quantitatively \(J/K\le d\le\sqrt J/2\). For a source family with \(z\) bounded above and bounded away from zero, a nonvanishing optimal bounded plane response is equivalent to a nonvanishing normalized fluctuation of the conditional variance. This proves an equivalence of diagnostics, not that either has a positive floor.

Reverse entropy requires care. If \(0<\ell<1\), convexity puts \(-\log r\), \(\ell\le r\le1\), below the chord between its endpoints. On \(r>1\) it is nonpositive. Hence
\[
 2d^2\le\check{\mathcal H}
 \le \frac{-\log\ell}{1-\ell}\,d .
 \tag{PSB27}
\]
For the lower bound, apply the binary proof of PSB25 with the two measures interchanged; PSB12 pays mutual absolute continuity and integrability. For \(\ell=1\), \(R=1\) and all divergences vanish. A uniform positive lower bound on \(\ell\) would include reverse entropy in the vanishing equivalence. The scaling application below supplies a decaying lower bound instead. PSB26 therefore deliberately contains **forward** entropy only; it does not claim reverse entropy convergence from qualitative total variation convergence.

## 7. H2 alone gives a uniform upper budget on the actual plane

Fix \(c>0\), \(\tfrac12<\Delta<1\), and nonzero \(f\ge0\) in \(C_c^\infty(H_{\mathbb R})\), where \(H_{\mathbb R}=\{u_1>0\}\). At each real mesh \(a>0\), let
\[
 w_{a,x}=ca^{3-\Delta}f(ax),\qquad
 \Phi_a(g)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}g(ax)\sigma_x,\qquad U_a=\Phi_a(f).
 \quad\text{Assume H2:}\quad
 E_\mu\Phi_a(g)\Phi_a(h)\longrightarrow
 \mathcal Q(g,h)=\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv
 \tag{PSB28}
\]
for every fixed pair of real compact smooth bulk tests, along all real \(a\downarrow0\). There is no extra \(c^2\) in \(\mathcal Q\): H2 already fixes the normalization \(c\). The source is finite at each mesh, and a ball on which \(f>0\) contains a lattice sample for every sufficiently small real \(a\).

Put
\[
 V_*=\mathcal Q(f,f),\qquad C_*=\mathcal Q(f,\theta f),\qquad
 A_*=V_*-C_*
 =\iint f(u)f(v)
    \big[|u-v|^{-2\Delta}-|u-\theta v|^{-2\Delta}\big]\,du\,dv>0.
 \tag{PSB29}
\]
Finiteness follows from \(2\Delta<3\) and the compact support with a positive plane gap. For upper \(u,v\), \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\); the bracket is strictly positive off the diagonal. A positive source ball proves strict positivity of the integral. H2 and exact reflection give
\[
 V_a\to V_*,\qquad C_a\to C_*,\qquad
 2z_a=V_a-C_a\to A_*,\qquad
 \kappa_a=\frac{V_a}{2z_a}\to\kappa_*=\frac{V_*}{A_*}<\infty.
 \tag{PSB30}
\]
Ordinary compact Riemann sums also give the precise microscopic lower-budget scale
\[
 \frac{\ell_a}{a^{3-2\Delta}}
 \longrightarrow
       \frac{\nu_\beta c^2\int f(u)^2\,du}{A_*}>0 .
 \tag{PSB31}
\]
Indeed \(\sum_xw_{a,x}^2=c^2a^{3-2\Delta}[a^3\sum_xf(ax)^2]\). This is a one-site diagonal estimate; no uniform positive lower likelihood bound is asserted.

For a fixed \(K>\kappa_*\), choose \(a_0>0\) so that \(\kappa_a\le K\) for \(0<a\le a_0\). Then, on the actual full-plane space,
\[
 0<R_a\le K,\qquad
 E_\pi R_a^p\le K^{p-1}\ (p\ge1),\qquad
 E_\pi e^{tR_a}\le1+\frac{e^{tK}-1}{K}\ (t\in\mathbb R).
 \tag{PSB32}
\]
Thus H2 pays all the upper budgets without G or a pointwise two-point envelope \(E_\Delta\). Conversely PSB27 and PSB31 give only
\(\check{\mathcal H}_a\le[(3-2\Delta)\log(1/a)+O(1)]d_a\).
A condition such as \(d_a\log(1/a)\to0\) would pay reverse entropy convergence; no such rate is proved here.

## 8. The old Gaussian-branch input and its exact consequence

In addition to H2, let **G** be PK's hypothesis: every fixed finite Schwartz bulk vector converges along all real meshes to a centered Gaussian vector with covariance \(\mathcal Q\). The hard input used here is exactly [PK33](positive-kernel.md), restated in [CC31](conditional-cumulant.md):
\[
 v_a=\operatorname{Var}_\mu(U_a\mid\mathcal B)
       \longrightarrow A_* \quad\text{in every fixed finite }L^p(\pi).
 \tag{PSB33}
\]
It is already a statement about the complete microscopic plane, under H2 plus G. It has no extra \(E_\Delta\), plane-trace convergence, arbitrary-kernel premise, conditional infinite divisibility, or four-replica Gaussian hypothesis.

The source audit underlying this use reads the entire PK proof and its complete existing review. Briefly, the actual conditional probability measures \(\mathsf M_a=\operatorname{Law}(U_a\mid\mathcal B)\) satisfy \(E[\mathsf M_a\otimes\mathsf M_a]=\operatorname{Law}(U_a,\theta U_a)\), not merely a formal matrix identity. G gives the joint Gaussian bulk limit. Tightness of the random probability measures follows from their tight averaged marginals. The positive conditional-kernel rigidity proved in PK, with its credited Zheng–Zhou/Hardy input, identifies every subsequential kernel as \(N(M,V_*-C_*)\) with Gaussian random mean \(M\). Positive-source Wick bounds and H2 supply the exponential tails needed to pass conditional moments; their deterministic variance limit then upgrades to all finite \(L^p\). The arbitrary-sequence argument in PK gives all real meshes. This summary identifies the adopted old proof mechanism; it is not a second newly authored rigidity theorem.

Combining PSB30 and PSB33 gives
\[
 \boxed{\quad
 R_a\to1\text{ in all fixed finite }L^p(\pi),\qquad
 d_a\to0,\quad J_a\to0,\quad\mathcal H_a\to0,\qquad
 \sup_{0\le W_a\le1}
    |E_\mu W_a-E_{\pi_{w_a}}W_a|=d_a\to0 .
 \quad}
 \tag{PSB34}
\]
The supremum at each mesh is over all full-plane measurable functions, including arbitrary mesh-dependent choices. This is stronger than testing only a fixed finite smooth smear vector, and is inherited from the full-plane concentration already paid in PK/CC. It does not give \(\|R_a-1\|_\infty\to0\), any mesh rate, or the reverse-entropy rate in Section 7.

For a fixed-source family with \(2z_a\to A_*>0\) and \(\kappa_a\le K\), the response diagnostic can be written quantitatively as
\[
 \frac{2z_a}{K}\,
       \frac{\operatorname{Var}_\pi(v_a)}{(2z_a)^2}
 \le \sup_{0\le W\le1}B_{W,a}
 \le z_a
       \sqrt{\frac{\operatorname{Var}_\pi(v_a)}{(2z_a)^2}} .
 \tag{PSB35}
\]
A proof of a positive lower bound here under original-model inputs would exclude G through the old PK theorem. This manuscript supplies no such proof. The nontrivial magnetic-source likelihood limit of PK is consistent with PSB34: an exponential upper magnetic tilt observes the random conditional mean, while this antisymmetric square tilt observes the conditional variance.

## 9. A single positive-envelope deficit gives a uniform criterion

The class in this section consists of **all** nonzero finite nonnegative upper coefficients \(w\), always in the same original \(\mu\) and the same full-plane law \(\pi\). There is no mesh assumption, prescribed source shape, bound on source cardinality or uniform \(\ell^1\) bound. Normalize each source by its own \(2z>0\):
\[
 X=\frac U{\sqrt{2z}},\qquad Y=\frac{\theta U}{\sqrt{2z}},\qquad
 S=X+Y,\qquad
 E X^2=E Y^2=\kappa,\quad E XY=\kappa-1,\quad
 \operatorname{Var}(X\mid\mathcal B)=R .
 \tag{PSB36}
\]
In particular \(ES^2=4\kappa-2\). Define the dimensionless positive-envelope fourth deficit
\[
 b_w=-\frac{\kappa_4(U+\theta U)}{(2z)^2}
     =3(4\kappa-2)^2-E S^4\ge0,\qquad
 \Gamma_\kappa=
 \begin{pmatrix}\kappa&\kappa-1\\ \kappa-1&\kappa\end{pmatrix}.
 \tag{PSB37}
\]
Here \(\kappa_4(T)=ET^4-3(ET^2)^2\) for these centered sources. The sign follows from the positive-source Wick bound. The fourth deficit normalized by the squared variance is \(b_w/(4\kappa-2)^2\). It is not the fourth cumulant of \(U-\theta U\); the cancellation obstruction in CC33–38 for that signed source is respected.

Fix \(K>1\) and restrict to \(\kappa\le K\). Apply [CDG5, CDG11 and CDG13](coupling-downward-gaussian-transfer.md) with both coupling endpoints equal to the original \(J^*=\beta_c\), and with positive reference profile equal to the coefficients of \(S\). The coefficients of both \(X\) and \(Y\) are dominated by this same profile. Its reference variance is \(4\kappa-2\), and its quartic quantity \(K_{\rm ref}\) in CDG is exactly \(b_w\). Thus, for \(t=(t_1,t_2)\in\mathbb C^2\) and \(T=|t_1|+|t_2|\),
\[
 \boxed{\quad
 \left|E_\mu e^{t_1X+t_2Y}
       -e^{t^{\mathsf T}\Gamma_\kappa t/2}\right|
 \le e^{T^2(4K-2)/2}\frac{T^4b_w}{24}.
 \quad}
 \tag{PSB38}
\]
Transpose here has no complex conjugation. At \(T=0\) both transforms equal one. To see the exact constant, the CDG bound is \(e^{T^2(4\kappa-2)/2}(1-e^{-B_{\rm ref}(T)})\), and the credited CP integral gives \(0\le B_{\rm ref}(T)\le T^4b_w/24\). WI supplies the labeled nonnegative pairing-remainder series used in CDG. For a fixed even list of \(2j\) coordinates and any fixed \(T_0>0\), CDG13 bounds its mixed-moment discrepancy by
\((2j)!T_0^{4-2j}e^{T_0^2(4K-2)/2}b_w/24\); odd total moments vanish by spin flip. Repeated physical sites remain included. No general higher-cumulant sign is presumed.

These are fixed-source original-free-state inequalities. CDG's finite-free-exhaustion and fixed-source passage already pays their use here; the lower endpoint is the unchanged original graph. No actual conditioned half-space law is being claimed to be a zero-field lower graph.

We prove the sequential implication \(b_{w_n}\to0,\ \kappa_{w_n}\le K\Rightarrow d_{w_n}\to0\). Pass to any subsequence along which \(\kappa_{w_n}\to\kappa_0\in[1,K]\). Second moments make \((X_n,Y_n)\) tight. PSB38 at imaginary arguments identifies every subsequential characteristic function limit with that of \(N(0,\Gamma_{\kappa_0})\). Hence this two-page law converges to that Gaussian, with its actual limiting covariance.

Let \(\mathsf M_n=\operatorname{Law}_\mu(X_n\mid\mathcal B)\). The exact conditional iid input gives
\[
 E_\pi\mathsf M_n=\operatorname{Law}_\mu(X_n),\qquad
 E_\pi[\mathsf M_n\otimes\mathsf M_n]
       =\operatorname{Law}_\mu(X_n,Y_n).
 \tag{PSB39}
\]
Their random-measure laws are tight. For detail, choose compact intervals \(I_j\) so that uniformly in \(n\), \(E_\pi\mathsf M_n(I_j^c)\le\delta4^{-j}\), using \(EX_n^2\le K\). Markov bounds the probability that \(\mathsf M_n(I_j^c)>2^{-j}\) by \(\delta2^{-j}\). The measures satisfying all these inequalities form a uniformly tight closed subset of \(\mathcal P(\mathbb R)\): \(I_j^c\) is open and its mass is lower semicontinuous. Prokhorov compactness and the union bound therefore give the asserted random-measure tightness.

For a random-measure limit \(\mathsf M\), the bounded continuous maps
\(\eta\mapsto\widehat\eta(t_1)\widehat\eta(t_2)\) pass PSB39 to
\(E[\mathsf M\otimes\mathsf M]=N(0,\Gamma_{\kappa_0})\).
The **abstract** positive probability-kernel rigidity in PK Sections 3–4, with its credited Zheng–Zhou/Hardy proof, now gives
\(\mathsf M=N(G_0,1)\), where \(G_0\sim N(0,\kappa_0-1)\).
The case \(\kappa_0=1\) has constant mean zero and conditional variance one. We use this old abstract rigidity lemma, not the H2/G specialization PK33 as an assumption about this arbitrary source sequence.

Conditional variance is not a bounded weak-measure functional, so its passage requires a tail argument. Let \(c_L(x)=\max(-L,\min(x,L))\), \(L>0\), and
\(T_L(\eta)=\eta(c_L^2)-\eta(c_L)^2\).
This is bounded and continuous on \(\mathcal P(\mathbb R)\). The positive-source fourth-moment bound is \(EX_n^4\le3\kappa_n^2\le3K^2\). Conditional Jensen, Cauchy–Schwarz and \(|c_L(x)|\le|x|\) yield
\[
 E_\pi|R_n-T_L(\mathsf M_n)|
 \le \xi_L+2\sqrt K\,\sqrt{\xi_L},\qquad
 \xi_L=\frac{3K^2}{L^2}.
 \tag{PSB40}
\]
Indeed the conditional raw-second-moment difference has mean at most \(EX_n^2\mathbf1_{\{|X_n|>L\}}\le\xi_L\). The difference of squared conditional means has mean at most
\(\|E(X_n-c_L(X_n)\mid\mathcal B)\|_2
 \|E(X_n+c_L(X_n)\mid\mathcal B)\|_2
 \le2\sqrt K\sqrt{\xi_L}\).
The limit kernel has averaged marginal \(N(0,\kappa_0)\), so the same estimate controls its truncated variance relative to the constant one. First pass \(n\to\infty\) at fixed \(L\), then \(L\to\infty\). This proves \(R_n\Rightarrow1\), hence convergence in probability to one on the actual \(\pi\) space. PSB12 gives \(0\le R_n\le K\), upgrading it to \(L^2\) convergence. Every subsequence admits the preceding further subsequence, so
\[
 \kappa_{w_n}\le K,\quad b_{w_n}\to0
 \quad\Longrightarrow\quad
 R_{w_n}\to1\text{ in every fixed finite }L^p(\pi),\quad
 d_{w_n},J_{w_n},\mathcal H_{w_n}\to0 .
 \tag{PSB41}
\]
There is no H2 or full Gaussian-branch assumption in PSB41.

The uniform form is the genuine numerical supremum
\[
 \omega_K(\varepsilon)
 =\sup\{d_w:\ w\ge0\text{ finite and nonzero},\
                  \kappa_w\le K,\ b_w\le\varepsilon\},
 \qquad \sup\varnothing:=0,\qquad
 \boxed{\ \omega_K(\varepsilon)\downarrow0
                  \text{ as }\varepsilon\downarrow0.\ }
 \tag{PSB42}
\]
It is monotone in \(\varepsilon\) and bounded by one. If its limit were positive, choose \(\varepsilon_n\downarrow0\) and actual sources whose \(d_w\)'s exceed half a fixed positive lower bound on these suprema. Empty classes cannot occur in this selection. PSB41 contradicts that sequence. No attained supremum or measurable source maximizer is required. The same modulus gives \(J_w\le K\omega_K(b_w)\), \(\mathcal H_w\le K\omega_K(b_w)\), and the finite-\(p\) estimates of PSB23.

Equivalently, for every \(t>0\) there exists \(\varepsilon(K,t)>0\) such that
\[
 \kappa_w\le K,\quad d_w\ge t
 \quad\Longrightarrow\quad
 b_w>\varepsilon(K,t),\qquad
 \frac{-\kappa_4(U+\theta U)}{[E(U+\theta U)^2]^2}
 >\frac{\varepsilon(K,t)}{(4K-2)^2}.
 \tag{PSB43}
\]
Choose \(\varepsilon(K,t)\) with \(\omega_K(\varepsilon(K,t))<t\). This proves the statement also when the premise class is empty. A normalized conditional-variance fluctuation floor \(J_w\ge s>0\) is enough to invoke it with \(t=s/K\). H2 in Section 7 supplies a bounded \(\kappa_a\) for its fixed positive smooth source, but does not supply either floor. The modulus is qualitative: no explicit rate, new geometric capacity estimate, microscopic diagonal-product passage or original non-Gaussianity theorem has been proved.

## 10. Source and review boundaries

| Source actually used | Fixed identity and reading scope for this formation |
| --- | --- |
| [FCS](folded-cluster-source-law.md) | Blob `b27882ccca618b9bbcddd89154c21323a71d9fd4`. This author contributed its formation and had read its complete main/review. Fresh PSB reads include Sections 1–2, FCS20–24 and the normalization/moment passages. FCS3–5 and FCS20 already own the exact source and response identities. |
| [IF](information-flow.md) | Blob `aa38b75deb4bfb22ef40f08631ab311bac009acb`, read in full, 159 LF, through GitHub at `9db468e0d56076985074c8eab732cbdee21574b1`. Adopted original full-plane reflection conditional product; no uniform exhaustion rate is imported. |
| [WC](weak-channel.md) and primary DSS | WC blob `d180a5478cda0df5ca1f3f59d9f7151a3be67430`, complete Section 3 newly read. DSS v3 finite model convention, Theorem 1.1, its entire Section 2 proof, Corollary 1.3 and its proof in Section 3 were directly read as PDF text. No screenshot or full-paper visual-reading claim is made. Arbitrary finite signed fields are in scope. |
| [PK](positive-kernel.md) and [its existing complete review](review-positive-kernel.md) | Main blob `bd7ecb55c8e1e88e30d93ef7287000d8c5630828`, all 605 LF newly read; review blob `4df3db5d1e7ee2f6c1031aeff8b23b70ea9bfb45`, all 100 LF newly read at the same fixed GitHub pin. PK33 is the adopted concentration theorem. Its external rigidity sources are credited through the fully read PK proof; this author does not claim a fresh direct full reading of every underlying primary in this batch. |
| [CC](conditional-cumulant.md) | Blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`. Fresh targeted reads include the physical fold/conditional identities, CC31–33 and neighboring finite-response interfaces. Its complete-plane concentration attribution and observer distinctions are retained. |
| [BS](boundary-screening.md) | Blob `3add37a3caf73287c6cd0a1f293e3382412204d6`. Fresh actual reading of BS29–30 includes the pairing recovery, repeated-label rule, and free/summable passage. Its trace theorem is not an extra premise here. |
| [PO](plane-response-order.md), [LPR](local-plane-response.md) | PO blob `33db0e6c1e14daf113b321f090b9346ea5a8e2f7`; LPR blob `12a4cd3bc347641522f3063609d87b4e2466a55e`. Bounded scope/overlap checks, not new complete reads or new mathematical prerequisites. This author previously formed PO; its old review is not a PSB vote. |

The PK archival review is a genuine existing complete PASS report. In the author handoff `7a947e722dc3e755f18fa3c3b28b17a445163168`, and the related batch013 records actually inspected, this formation did **not** locate a record of the PK author actually reading that review and then accepting it. The review handoff `c1025eba890892628f8a320efa23c95be0a51be5` and batch adoption are not silently substituted for an author acceptance. This is a bounded provenance observation, not a claim about every repository file. The old mathematical proof and complete review were nevertheless read and checked directly for the stated input.

The additional [PK source audit 027](../msg/positive-kernel-source-audit-027.md), blob **37ef07789635a57e7b88a2f462e0ff8c6cf79e85**, was then actually read in full, 236 LF. Its precise input and archival-reception boundaries agree with those above. Its primary-source readings remain that reader's own; it is not a full PSB review or a newly assigned old PK mathematical vote.

For Section 9, [CDG023](coupling-downward-gaussian-transfer.md), blob **d79a0f9308011357501dc687887009c14515d17e**, was freshly read in full, 283 LF. Its complete 258-LF review, blob **43053ed822b7051e921174e701ebc74414f214d3**, had already been actually read and accepted by this author in batch023; the acceptance at [handoff Section 8](../msg/coupling-downward-gaussian-transfer.md), final blob **92f45d1870a1e06fdd9b242b26a2d282e6bc3b79**, was newly read back and all three identities rechecked. CP's scalar positive integral and Defect WI's all-order pairing remainder remain the original inputs credited there. This author directly read those complete source proofs during CDG formation, but does not claim a new full reading of their entire review wrappers here. CDG's prior independent vote does not certify the new normalized-source conditional-kernel argument in PSB36–43.

The current [remote-update-027](../msg/remote-update-027.md) intake supplied background about unit 3.3.6's MB source experiment. Here it was used only at the report/role-comparison level; its peer primary proof was not newly read or adopted by this author. That independent-replica source prior is not substituted for PSB3–4. Bounded text and proof comparisons in PK, CC and CDG did not locate the uniform normalized-source modulus PSB42 as an already stated result; this is not a repository-wide priority claim. General likelihood identities, classical FKG/finite energy, DSS, and old PK/CC/FCS/CDG theorems remain explicitly prior work.

The increment is the fully specified **actual whole-plane source likelihood**, its hard-pin passage and deterministic interval budget, and the resulting exact response/divergence diagnostics. All original non-Gaussianity, nonzero macroscopic response, H2, conformal covariance, and full scaling-limit existence/uniqueness requirements remain unpaid here. There is no claim about a different hidden-domain density, arbitrary signed-source variance domination, or a uniform growing observation schedule.
