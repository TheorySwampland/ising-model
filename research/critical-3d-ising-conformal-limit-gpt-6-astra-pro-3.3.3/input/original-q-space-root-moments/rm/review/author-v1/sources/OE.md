# Record-scale Riesz energy for actual occupied source components

2026-10-07 UTC. Ising 3.3.3. Author: current-mixing investigator. Adopted after complete non-author [review](../../../../../../work/review-record-scale-occupied-energy.md) and coordinating [joint review](../../../../../../work/review-square-root-geometry-and-cubic.md). This combines the newly published Ising 3.3.2 occupied-branch local-mass theorem with the already published SQ-selected scales of this unit. No peer or existing manuscript is modified.

The actual Gaussian-weighted component measure and its occupied-branch submeasure have non-atomic subsequential limits on those deterministic scales. Their Riesz energies of every order strictly below \(3/2\) have finite expectation. The total component measure is nonzero almost surely; the branch measure is nonzero with positive probability in each prescribed open region. The standalone OE proof below does not give an almost-sure branch-mass assertion. The later [WB/NP companion](../../../../../../work/occupied-energy-and-native-prediction-interface.md), Propositions A–B, combines the credited peer WB theorem with OE to obtain almost-surely nonzero comparable diffuse SQ-limit measures, and records the stronger peer NP native-capacity criterion. A native geometric lower bound, two-source collision lower bound and fourth-deficit lower bound remain unproved.

## 1. Fixed sources and actual law

All repository sources below were fetched read-only at 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735 and preserved at their exact remote byte identities. The complete original [source audit](../../../../../sq-energy/occupied-branch-source-audit.md), independent reconstruction and reading boundaries are preserved; the current [combined source audit](../../../../../sq-energy-source-audit.md) distinguishes later WB/NP input. In particular:

| Source | Exact identity | Use |
|---|---|---|
| Ising 3.3.2, work/occupied-branch-local-mass.md | Blob d6afc6eea184eea38b9d37395d9f5beab8860a4d; SHA256 f0a507a13b1270a4928c5a3ff7cb9cc6f46f958e090b4a757c3600921efb1066; 23,259 bytes / 347 lines | Entire OL1–OL27 read. Original-law one/two-visit estimates, occupied-star comparison, Gaussian bounds, support limits, finite-measure tightness and intensity. |
| Same unit, work/occupied-branch-activity.md | Blob 2cf90ce038da6d05fe5f60ce67cf366aa9d50fe6; SHA256 689d32a94a97109cb681d9bb95981a7bedb02497c0d63a947cde71098a7f3b52; 24,602 bytes / 381 lines | Entire OA1–OA29 read for comparison. Its global low-occupied-density activity bound is not needed for the new energy estimate. |
| Own work/square-root-plane-contacts.md | Blob 77a199ed444beac95363118679e9e1748b455c94; SHA256 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5; 12,087 bytes / 245 lines | Entire proof reread. SQ5–SQ14 supplies the existing deterministic quasi-record sequence and axial envelope. This input is reused, not newly claimed. |
| Own work/critical-bubble-hardy-growth.md | Blob fc7b6a9e885b49b49d32bb7dbfece789aa22b1da; SHA256 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669; 10,546 bytes / 264 lines | Complete §§1–3 and H2 proof reread; it is the already established input behind SQ, not a new logarithmic-bubble assertion. |
| Ising 3.3.2, work/weighted-clock-source-mass.md | Blob 00033e30d872de8bd93b3873be65ddfb92379d20; SHA256 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 | Complete §§1–2 and §§4–6 reread; WC19 supplies the old full-source mass Laplace bound. |
| Same unit, work/native-path-capacity-anchor.md | Blob 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd; SHA256 98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3 | Complete §§1–2 reread, plus §4 for its finite-outer-box limit convention. Only the final conditional criterion below uses its native/augmented distinction and finite capacity inequality. |

The full requested peer input audit and non-author review were also read; their identities are recorded in the intake. ADC Appendix A.2, including the complete finite proof of Proposition A.3, was directly reopened. The finite two-query estimate is inherited from that result, not proved for the first time by OL or here. The existing SQ/H2 primary audit remains in force; no new critical-exponent assumption is made.

Work in the prescribed infinite critical free nearest-neighbor Ising state on \(\mathbb Z^3\). Put
\[
 G(x-y)=E(\sigma_x\sigma_y),\quad
 q(r)=G(re_1),\quad \chi_m=\sum_{|z|_\infty\le m}G(z),
\]
\[
 w_N(z)=e^{-|z|_2^2/(2N^2)},\quad W_N=\sum_z w_N(z),\quad
 F_N=G*w_N,\quad \lambda_N=F_N(0),\quad
 V_N=w_N^{\mathsf T}Gw_N .
 \tag{OE1}
\]
Here \(N\ge1\) may be real in all definitions, and \(\chi_N\) then means \(\chi_{\lfloor N\rfloor}\). The original law \(Q_N\) samples ordered marks with probability
\[
 \frac{w_N(a)w_N(b)G(a-b)}{V_N}
\]
and then exactly two independent original integer currents of boundaries \(a\triangle b\) and \(\varnothing\). The complete positive-support union component of the marked \(a\) is \(K\), retaining canceled marks and every attached vacuum piece. Define its actual occupied union degree \(d_\omega(z)\) using distinct occupied edges, not their multiplicities, and
\[
 \mu_N=\frac1{\chi_N}\sum_{z\in K}w_N(z)\delta_{z/N},
 \qquad
 \ell_N=\frac1{\chi_N}
       \sum_{\substack{z\in K\\d_\omega(z)\ge3}}w_N(z)\delta_{z/N}.
 \tag{OE2}
\]
Both are finite positive measures, and \(0\le\ell_N\le\mu_N\) samplewise. These are precisely the measures of OL24. They are not measures of the native odd-edge component.

The adopted actual source bounds are
\[
 W_N\asymp N^3,\quad \lambda_N\asymp\chi_N,\quad
 V_N\asymp W_N\chi_N,\quad
 w_N(z)\lambda_N\le F_N(z)\le\lambda_N .
 \tag{OE3}
\]
Their validity is for the original infinite state. No analogous susceptibility lower bound is assumed in an arbitrary finite free outer box.

## 2. The existing SQ sequence supplies a \(3/2\) inner-scale comparison

The already published SQ construction gives integers \(n_j\to\infty\), constants \(\eta>0,C_{\rm rec}<\infty\), and \(h_j=q(n_j)\), such that
\[
 q(r)\le C_{\rm rec}h_j
       \left(\frac{n_j+1}{r+1}\right)^{3/2}\quad(0\le r\le n_j),
 \qquad h_j\ge\eta(n_j+1)^{-3/2}.
 \tag{OE4}
\]
It uses the actual logarithmic bubble lower bound and both possibilities for \((r+1)^{3/2}q(r)\): unbounded exact records, or a bounded sequence with a positive limsup. No infinitely increasing-record assertion is made in the bounded case.

Retain exactly
\[
 N_j=\lfloor n_j/16\rfloor
\]
after deleting zeros, repeats and a fixed finite beginning. These are the SQ radii, not BCU's strict records of \(\chi_n/n^{4/3}\). No common subsequence of those two sets is asserted.

For \(0\le m\le N=N_j\), the MMS upper bound and shell count give
\[
 \chi_m\le C h_j(n_j+1)^{3/2}
                   \sum_{r=0}^m(r+1)^{1/2}
       \le C h_j(n_j+1)^{3/2}(m+1)^{3/2}.
\]
Every \(z\in[-N,N]^3\) has \(|z|_1\le3N\le n_j\), so the lower MMS bound and axial monotonicity give \(G(z)\ge h_j\). Since \(n_j+1\le16(N+1)\), it follows that
\[
 \boxed{\quad
 \chi_N\asymp h_j(N+1)^3,\qquad
 \chi_N\ge c(N+1)^{3/2},\qquad
 \frac{\chi_m}{\chi_N}
 \le C\left(\frac{m+1}{N+1}\right)^{3/2}
 \quad(0\le m\le N).
 \quad}
 \tag{OE5}
\]
The upper comparison for \(\chi_N\) is the preceding bound with \(m=N\). Constants may depend on the fixed \(C_{\rm rec}\), but not on \(j,m\). In particular the onsite term \(\chi_0=1\) is included. This deduction is the spatial use of the existing SQ input.

## 3. A finite-radius pair-mass estimate in the same current law

The retained full-current two-query inequality, including repeated query sites, is
\[
 Q_N(z,u\in K)\le
       \frac{2F_N(z)G(z-u)F_N(u)}{V_N}.
 \tag{OE6}
\]
Thus for any real \(0\le r\le1\), Tonelli, \(F_N\le\lambda_N\), and \(w_N\le1\) give
\[
 \begin{aligned}
 E\bigl[(\mu_N\otimes\mu_N)
          \{(x,y):|x-y|_\infty\le r\}\bigr]
 &\le\frac{2\lambda_N^2}{V_N\chi_N^2}
   \sum_z w_N(z)
      \sum_{|u-z|_\infty\le rN}w_N(u)G(u-z)\\
 &\le\frac{2\lambda_N^2 W_N}{V_N\chi_N^2}
                  \chi_{\lfloor rN\rfloor}\\
 &\le C\frac{\chi_{\lfloor rN\rfloor}}{\chi_N}.
 \end{aligned}
 \tag{OE7}
\]
This bound holds at every real width without choosing scales. No observer truncation has changed the endpoint law. It involves a pair of sites in one component, not two independent current components.

On the SQ sequence, OE5 yields
\[
 \boxed{\quad
 E\bigl[(\mu_N\otimes\mu_N)
             \{|x-y|_\infty\le r\}\bigr]
 \le C(r+N^{-1})^{3/2},\qquad 0\le r\le1 .
 \quad}
 \tag{OE8}
\]
The same upper bound holds for \(\ell_N\otimes\ell_N\) and for either mixed product, by samplewise domination. At \(r=0\) the left side includes every coincident lattice-site atom and is at most \(CN^{-3/2}\). No diagonal terms were dropped.

The unlocalized second moment is uniformly bounded as well. OE6 gives
\[
 E\mu_N(\mathbb R^3)^2
 \le\frac{2\lambda_N^2}{V_N\chi_N^2}
               w_N^{\mathsf T}Gw_N
 =\frac{2\lambda_N^2}{\chi_N^2}\le C.
 \tag{OE9}
\]
This is the retained OL25 bound written with its exact normalization.

## 4. Discrete regularization and subcritical Riesz energies

For \(0<s<3/2\) define, with the lattice mesh retained,
\[
 I_{s,N}(\nu)
   =\iint (N^{-1}+|x-y|_\infty)^{-s}\,d\nu(x)d\nu(y).
 \tag{OE10}
\]
Using ordinary unregularized Riesz energy at finite \(N\) would be false: every nonzero atomic measure has infinite such energy. The regularization includes self-pairs with weight \(N^s\).

For \(a=N^{-1}\) and \(d\ge0\),
\[
 (a+d)^{-s}
 \le 1+s\int_0^1(a+r)^{-s-1}1_{\{d\le r\}}\,dr .
\]
For \(d\le1\) the integral is \((a+d)^{-s}-(a+1)^{-s}\), and for \(d>1\) the left side is at most one. Taking expectations and using OE8–OE9 therefore gives
\[
 \begin{aligned}
 E I_{s,N}(\mu_N)
 &\le C+Cs\int_0^1(a+r)^{1/2-s}\,dr\\
 &\le C_s<\infty,\qquad N\in\{N_j\}.
 \end{aligned}
 \tag{OE11}
\]
The exponent condition is precisely \(s<3/2\). All occupied-branch and mixed energies obey the same bound by domination. The diagonal contribution itself is at most \(CN^{s-3/2}\), hence vanishes for each such \(s\). More quantitatively, the same integral calculation on distances at most \(\varepsilon\) gives
\[
 E\iint_{\{|x-y|_\infty\le\varepsilon\}}
       (N^{-1}+|x-y|_\infty)^{-s}\,d\mu_N(x)d\mu_N(y)
 \le C_s(\varepsilon+N^{-1})^{3/2-s},
 \qquad 0\le\varepsilon\le1.
 \tag{OE12}
\]
Indeed the restricted kernel equals
\((a+\varepsilon)^{-s}1_{\{d\le\varepsilon\}}
+s\int_0^\varepsilon(a+r)^{-s-1}1_{\{d\le r\}}dr\);
then apply OE8 to both terms. The order \(s=3/2\) instead yields an available upper budget \(C(1+\log N)\); it does not yield a uniform finite-energy estimate.

OE12 is spatial uniform integrability near the diagonal in the displayed ordered sense
\(\lim_{\varepsilon\downarrow0}\limsup_{j\to\infty}=0\).
It is not a claim that the random variables \(I_{s,N}(\mu_N)\) themselves have uniformly integrable upper tails. Only their first expectations are bounded here.

## 5. Joint limits, positivity, and non-atomicity

For completeness, tightness does not require the record condition. The exact one-visit identity gives
\[
 E\mu_N\{|x|_\infty>R\}
 \le C N^{-3}\sum_{|z|_\infty>RN}e^{-|z|_2^2/(2N^2)}.
 \tag{OE13}
\]
The normalized lattice Gaussian tails tend to zero uniformly for real \(N\ge1\) as \(R\to\infty\). Together with OE9 this makes the laws of \((\mu_N,\ell_N)\) tight in the product space of finite positive measures equipped with weak convergence against bounded continuous functions. One may choose radii successively so that the probability of mass exceeding \(1/k\) outside the \(k\)-th radius is summable; a total-mass bound and these tails give compact containment. The order \(\ell_N\le\mu_N\) passes to each joint weak limit.

Let \((\mu,\ell)\) be any such limit along a subsequence of \(N_j\to\infty\). For \(T>0\), the function
\[
 k_{s,T}(x,y)=\min\{T,|x-y|_\infty^{-s}\},
 \qquad k_{s,T}(x,x)=T,
\]
is bounded and continuous on \(\mathbb R^3\times\mathbb R^3\). The mapping
\(\nu\mapsto\iint k_{s,T}\,d\nu\,d\nu\)
is continuous for finite-measure weak convergence, although it is unbounded as a function of \(\nu\)'s total mass. Its nonnegativity suffices for the expectation lower-semicontinuity inequality. Moreover
\[
 k_{s,T}(x,y)\le
 (1+T^{1/s}/N)^s(N^{-1}+|x-y|_\infty)^{-s}.
\]
Indeed divide \(N^{-1}+|x-y|_\infty\) by
\(\max\{|x-y|_\infty,T^{-1/s}\}\).
For fixed \(T\), the prefactor tends to one. OE11 and weak convergence now give
\[
 E\iint k_{s,T}\,d\mu\,d\mu\le C_s.
\]
Monotone convergence in \(T\) proves
\[
 \boxed{\quad
 E I_s(\mu)\le C_s,\qquad E I_s(\ell)\le C_s,\qquad
 I_s(\nu)=\iint |x-y|_\infty^{-s}\,d\nu(x)d\nu(y),
 \quad 0<s<3/2.
 \quad}
 \tag{OE14}
\]
This passage does not assume uniform integrability of squared total masses or of the energy random variables. Applying it at a countable cofinal set of orders below \(3/2\) makes all the stated finite-energy consequences simultaneous almost surely.

In particular \(\mu\) and \(\ell\) have no atoms almost surely, since an atom of positive mass would give infinite energy at every \(s>0\). More precisely, every Borel set charged positively by either measure has Hausdorff dimension at least \(3/2\). To justify the familiar energy implication directly, when \(I_s(\nu)<\infty\), the potential \(U_s^\nu(x)=\int|x-y|_\infty^{-s}d\nu(y)\) is finite for \(\nu\)-almost every \(x\). On \(\{U_s^\nu\le M\}\), balls centered in this set have \(\nu\)-mass at most \(Mr^s\). Restrict \(\nu\) to this set and cover any zero-\(s\)-Hausdorff-measure set by balls; moving each ball center to a point of the restricted set changes its radius by at most a factor two. The restricted mass is zero. Increase \(M\), then take orders \(s\uparrow3/2\). The conclusion is vacuous on an outcome where \(\ell=0\).

The existing clock bound verifies nonzero total component mass in every limit:
\[
 E e^{-t\mu_N(\mathbb R^3)}
 \le\frac1{1+tV_N/(W_N\chi_N)}
 \le\frac1{1+ct}.
\]
Total mass is continuous in this finite-measure topology; its bounded Laplace test passes to the limit. Sending \(t\to\infty\) gives
\[
 \mu(\mathbb R^3)>0\quad\hbox{almost surely}.
 \tag{OE15}
\]
This uses the old WC19 input and does not assert it for occupied-branch mass.

For any fixed nonzero \(g\in C_c(\mathbb R^3)\), \(g\ge0\), the inherited occupied-star lower bound \(\theta=\tanh^6\beta_c>0\), the exact one-visit identity and OE3 give
\[
 E\ell_N(g)\ge
 \frac{\theta\lambda_N^2}{V_N\chi_N}
       \sum_zg(z/N)w_N(z)^3
 \ge cN^{-3}\sum_zg(z/N)e^{-3|z/N|_2^2/2}.
\]
The corresponding upper bound for \(E\mu_N(g)\) has a constant times the Gaussian with exponent \(-|x|_2^2/2\). OE9 gives uniform integrability of these scalar first powers. Riemann sums and convergence in law thus yield
\[
 c\int g(x)e^{-3|x|_2^2/2}\,dx
 \le E\ell(g)\le E\mu(g)
 \le C\int g(x)e^{-|x|_2^2/2}\,dx.
 \tag{OE16}
\]
The second moment of \(\ell(g)\) is bounded by lower semicontinuity and OE9. Paley–Zygmund therefore gives positive constants \(a_g,c_g\) with
\[
 P(\ell(g)\ge a_g)\ge c_g>0.
 \tag{OE17}
\]
Every prescribed nonempty open set contains such a compactly supported \(g\). Its branch mass is therefore positive with positive probability, and on that event it is non-atomic with the dimension property above. There is no claim that every open set is simultaneously charged in every sample, nor that \(\ell\ne0\) almost surely.

## 6. Actual-current limits and the precise physical threshold

Every \(Q_N\) here is the original actual sourced-plus-vacuum law, constructed first at fixed \(N\). One may fix a finite endpoint-source cutoff, exhaust true free outer boxes, use the fixed-source support screen and finite integer-count convergence, then remove the endpoint cutoff with its exact mixture total-variation bound. Deterministic summable Gaussian observer tails are removed separately. Only after these steps are \(\mu_N,\ell_N\) formed and \(N\) sent to infinity. The finite-query bound OE6 passes in that construction; the spatial summations thereafter concern the original translation-invariant covariance. No uniform free-box rate in \(N\), infinite parity conditioning, or convergence of a field law is assumed.

The new spatial conclusion is an upper concentration bound and a below-critical-order energy bound. Neither yields a physical collision lower bound. A precise comparison clarifies what remains.

On the same SQ scales, OE4–OE5 and axial monotonicity imply
\[
 \frac{W_N}{\lambda_N}G(z-u)
 \le C\max\left\{1,
        \left(\frac N{1+|z-u|_\infty}\right)^{3/2}\right\}.
 \tag{OE18}
\]
For distances at most \(N\), use OE4 and \(\lambda_N/W_N\asymp h_j\); beyond \(N\), use \(G(z-u)\le q(N)\le Ch_j\). This includes coincident lattice labels.

Consider instead the different original native law: sample the same ordered marks and a single sourced current, and let \(S\) be the marked odd-edge component. A sufficient missing estimate would be that, with probability at least \(a>0\) uniformly along these scales, \(S\cap[-MN,MN]^3\) supports a probability measure \(\nu_N\) at the rescaled lattice points for which
\[
 I_{3/2,N}(\nu_N)\le C
 \tag{OE19}
\]
with fixed \(M,C,a\). The weights may depend on the native record. This is only a stated sufficient condition, not a proved property.

To check its significance, give each physical lattice vertex the corresponding probability weight \(v_z\). On the core \(F_N(z)\ge c_M\lambda_N\), and OE18–OE19 give
\[
 \sum_zF_N(z)v_z\ge c_M\lambda_N,\qquad
 v^{\mathsf T}Gv\le C'\lambda_N/W_N.
\]
The additional constant in OE18 costs only \((\sum v_z)^2=1\). The native weighted capacity therefore exceeds
\(c\lambda_NW_N\asymp cV_N\) on that event. The retained genuine native–augmented collision criterion then implies a positive fourth-deficit lower bound, since
\[
 \delta_N\ge \frac1{4V_N}
       E_{Q_N^{\rm native}}\operatorname{Cap}_{G}(F_N;S).
 \tag{OE20}
\]
The finite native capacity inequality is already proved in the cited source. Its actual-law use here can be justified without a uniform volume rate. First restrict its capacity test to the deterministic finite core. Couple the native first current to one independent vacuum current: its odd component is contained in the complete augmented component. The fixed-source screen and finite integer-count convergence used in OL pass the latter component together with its internal first-current parities, by localizing it in a fixed cube and then increasing that cube. Thus the native component restricted to the finite core also converges in law. There are only finitely many possible core subsets. Their capacity values are continuous functions of the finite covariance matrix and source potential, with positive denominators on the compact probability simplex; zero subsets contribute zero. Pass the finite capacity inequality at this fixed core and source cutoff, remove the summable endpoint cutoff with its original-mixture total-variation bound, and finally increase the core. Capacity is monotone under this last enlargement and bounded by \(V_N\) through covariance Cauchy–Schwarz. This proves the needed actual-law inequality OE20 from the retained finite one. The argument changes neither current marginal nor endpoint source and only identifies a sufficient geometric estimate, not its truth.

The present argument proves energies strictly below \(3/2\) under the augmented law \(Q_N\), rather than the borderline \(3/2\) estimate under \(Q_N^{\rm native}\). These are two concrete missing properties. Even an independently augmented pair collision is only an upper comparator for the physical fourth defect, as the completely read source-cluster-collision.md explains; occupied even-edge padding cannot be removed from a lower bound.

The selected scales need not meet any prescribed Gaussianizing subsequence or BCU's earlier record set. The new result does not establish an all-real-scale diffuse limit, a full-mesh unique law, or an amplitude. It supplies an actual same-source spatial estimate and a precise remaining native/critical-energy target while retaining the original model.



## Publication and provenance

Ising 3.3.3 batch 40 adopts the complete frozen OE manuscript (292 lines; SHA-256 c2558c0c64b72d38b9a2019c347dbf91104b433438cfcc1a8a56fbe950916710; Git blob c5c00031a0d03c191c0cfcf796872035fa4a7929). Only opening role/status, navigation and this provenance paragraph differ; no displayed formula or proof is changed. The [source audit](../../../../../sq-energy-source-audit.md), [exact manifest](../../../../../sq-energy-source-manifest.json) and [coordinating review](../../../../../../work/review-square-root-geometry-and-cubic.md) distinguish author, non-author and source reading. The positive actual amplitude, fixed-power complete field and full conformal covariance remain open.
