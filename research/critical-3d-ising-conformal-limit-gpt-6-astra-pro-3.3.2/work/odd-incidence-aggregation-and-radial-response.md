# Odd source aggregation in the original magnetic current law

**Unit:** Ising 3.3.2. **Author:** /root/batch93_current. **Historical formation label:** 99; a publication number is not assigned by this manuscript. **Date:** 2026-10-09 UTC. **Status at author freeze:** complete analytic candidate for one separate full nonauthor review. The original three-dimensional critical Ising non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Actual weighted quantity and result

Retain the original nearest-neighbor coupling \(\beta_c\), the specified zero-field infinite free state \(\mu_0\), and its full Gaussian source at every real \(R\ge1\):
\[
 \begin{split}
 w_R(x)&=e^{-|x|_2^2/(2R^2)},&
 X_R&=\sum_xw_R(x)\sigma_x,&
 W_R&=\sum_xw_R(x),\\
 S_R&=\sum_xw_R(x)^2,&
 C_R&=E_{\mu_0}X_R^2,&
 \delta_R&=\frac{3C_R^2-E_{\mu_0}X_R^4}{2C_R^2}\in[0,1],\\
 F_R(a)&=\log E_{\mu_0}e^{aX_R},&
 K_R(u)&=F_R(u/\sqrt{C_R}),&
 b_x&=a w_R(x),\qquad a=u/\sqrt{C_R}.
 \end{split} \tag{OIA1}
\]
All fields are exponent fields. At fixed \(R,a>0\), the spin law is precisely the summable-field tilt \(e^{aX_R-F_R(a)}\mu_0\). Its one-site mean is \(m_b(x)\), and \(F'_R(a)=\sum_xw_R(x)m_b(x)>0\).

Section 5 constructs the actual infinite physical-current laws \(\mathbb R_b^B\) as local limits of the finite free laws at this fixed source, for every fixed finite physical source \(B\). For odd \(B\) their augmented source contains the ghost as well. No new independent current is substituted. For a physical integer current \(n\), keep **all** edges with \(n_e>0\), including positive even edges. Let \(C_x(n)\) be the resulting physical component of \(x\), including \(x\), and put
\[
 A(n)=\partial_E n,\qquad A_x(n)=A(n)\triangle\{x\}.
\]
The construction makes \(A\), and hence \(A_x\), finite almost surely. Components may be infinite; no parity assertion for each infinite component will be used.

The exact response-weighted single-source experiment is
\[
 \mathsf Q_{R,u}(dn,x)
 =\frac{w_R(x)m_b(x)}{F'_R(a)}\,\mathbb R_b^{\{x\}}(dn).
 \tag{OIA2}
\]
It first chooses the root with its actual magnetization weight and then uses that root's actual one-source physical current. Define its multiple-odd-site event and probability by
\[
 \mathcal H_x(n)=\{|A_x(n)\cap C_x(n)|\ge2\},\qquad
 q_R(u)=\mathsf Q_{R,u}(\mathcal H_x).
 \tag{OIA3}
\]
In a finite graph the count in OIA3 is odd and positive, so this event means at least three odd ghost sites on the source component. The threshold two in the infinite definition is intentional: it preserves the finite-witness event without asserting component parity after an infinite-volume limit.

The main actual-law estimate is, for **every** real \(R\ge1\) and \(u>0\),
\[
 \boxed{\quad
 0\le q_R(u)\le
 1-\frac{uK_R''(u)}{K_R'(u)}
 \le\frac{2\delta_Ru^2}{3}
             \left(1+\frac{\delta_Ru^2}{3}\right).
 \quad} \tag{OIA4}
\]
Its complete field-integral form has no removed small-amplitude interval:
\[
 \boxed{\quad
 \int_0^U q_R(u)\,\frac{du}{u}
 \le-\log\frac{K_R'(U)}{U}
 \le\log\left(1+\frac{\delta_RU^2}{3}\right),
 \qquad U>0.
 \quad} \tag{OIA5}
\]
The integral from zero is the nonnegative improper integral. The prior, source denominator, field weight and sampled physical current in OIA2 remain present in OIA4--OIA5. These are not conclusions from unweighted total variation of odd point marginals.

There is a related estimate for the actual **vacuum physical** current. Define
\[
 \begin{split}
 r_x&=\frac{b_x}{\tanh b_x},&
 N_4(n)&=\sum_{x\in A(n)}
       1_{\{|A(n)\cap C_x(n)|\ge4\}},\\
 \mathcal B_R(u)&=
 E_{\mathbb R_b^\varnothing}
 \sum_{x\in A(n)}r_x
       1_{\{|A(n)\cap C_x(n)|\ge4\}}.
 \end{split} \tag{OIA6}
\]
Then
\[
 \boxed{\quad
 E_{\mathbb R_b^\varnothing}N_4
 \le\mathcal B_R(u)
 \le uK_R'(u)-u^2K_R''(u)
 \le\frac23\delta_Ru^4,\qquad
 \int_0^U\mathcal B_R(u)\,\frac{du}{u}
 \le\frac{\delta_RU^4}{6}.
 \quad} \tag{OIA7}
\]
The \(r_x\) in this formula is an exact source-switch weight. In particular the bound is stronger than discarding it or replacing the physical current by a source-point comparison process.

These estimates pay an explicit source- and field-integral-weighted aggregation **upper** bound. A positive lower bound on one of these actual probabilities or integrals is still missing. Neither OIA4 nor OIA7 bounds the earlier FIR full-\(\chi\) remainder or proves the homogeneous response threshold in GFR.

## 2. Finite identities with the original source normalizers

Work first on an arbitrary nonempty finite free graph \(H=(V,E)\), with finite nonnegative pair couplings \(J_e\), positive coefficients \(w_x\), and fields \(b_x=a w_x>0\). For the eventual application \(w_x=w_R(x)\le1\), but the finite identities do not need that upper bound. Put \(X_H=\sum_{x\in V}w_x\sigma_x\), \(F_H(a)=\log E_{H,0}e^{aX_H}\), \(t_x=\tanh b_x\), and write \(G_b(B)=E_{H,b}\sigma_B\). Source products use symmetric difference.

The already reviewed ROH18 physical marginal is
\[
 \mathbb R_b^B(n)=
 \frac{w_J(n)\prod_{z\in\partial_E n\triangle B}t_z}{Q_B(b)},
 \qquad
 w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
 \qquad
 \frac{Q_B(b)}{Q_\varnothing(b)}=G_b(B).
 \tag{OIA8}
\]
For odd \(B\), the augmented boundary is \(B\cup\{g\}\); this is why the displayed physical formula is admissible. Strict positivity of the fields gives
\(G_b(B)\ge\prod_{x\in B}\tanh b_x>0\), including the empty product, by finite GKS. Thus all source normalizers used below are positive even on disconnected graphs.

For \(A=\partial_E n\), changing only the source at \(x\) gives the exact density identity
\[
 m_b(x)\,\mathbb R_b^{\{x\}}(dn)
 =t_x^{\,1-2\,1_{\{x\in A\}}}
                \mathbb R_b^\varnothing(dn).
 \tag{OIA9}
\]
Changing from \(\{x\}\) to \(B_{xy}=\{x\}\triangle\{y\}\) likewise gives
\[
 G_b(x,y)\,\mathbb R_b^{B_{xy}}(dn)
 =m_b(x)t_y^{\,1-2\,1_{\{y\in A_x\}}}
                  \mathbb R_b^{\{x\}}(dn).
 \tag{OIA10}
\]
These identities include \(x=y\), when \(B_{xy}=\varnothing\). They change a density on the **same** integer-current configuration; they do not recolor, erase a path, or assert equality of different normalized source laws.

Taking total masses in OIA9, multiplying by \(b_x\), and summing gives a useful exact normalization:
\[
 \begin{split}
 aF_H'(a)&=
 E_{\mathbb R_b^\varnothing}\sum_{x\in A}r_x
 +\sum_{x\in V} b_xt_x\,
                   \mathbb R_b^\varnothing(x\notin A),\\
 m_b(x)&=t_x\mathbb R_b^\varnothing(x\notin A)
           +t_x^{-1}\mathbb R_b^\varnothing(x\in A),
 \qquad r_x=b_x/t_x\ge1.
 \end{split} \tag{OIA11}
\]
In particular, \(p_x:=\mathbb R_b^\varnothing(x\in A)\le b_xm_b(x)\le b_x\) and
\(\mu_H:=E|A|\le aF_H'(a)\). No division by \(\mu_H\) is required here; \(\mu_H\) can vanish on a graph with no positive interactions.

## 3. Summing the covariance row and retaining the even-ghost factor

Write \(\Gamma_b(x,y)=\operatorname{Cov}_{H,b}(\sigma_x,\sigma_y)\). For a second physical current sampled under \(\mathbb R_b^{B_{xy}}\), let \(C_x\) denote its own physical component. Dropping only the nonnegative \(p_z^\varnothing/2\) part of the exponent in ROH21 gives
\[
 \Gamma_b(x,y)\le
 G_b(x,y)E_{\mathbb R_b^{B_{xy}}}
 \left[
 1_{\{(\partial_E n\triangle B_{xy})\cap C_x=\varnothing\}}
 \,\psi_b(C_x)\right],
 \qquad
 \psi_b(C)=\prod_{z\in C}\operatorname{sech}^2 b_z .
 \tag{OIA12}
\]
Its finite switching ancestor is P339 SFR6/SFR10, with both integrated even ghost copies. The regional count-void improvement of ROH is not needed for the present inequality. The factor \(\psi_b\) is retained exactly, even when its total quadratic cost would be small.

Under \(\mathbb R_b^{\{x\}}\), the number \(|A_x\cap C_x|\) is odd and positive. Indeed every support component of a finite physical current has an even number of vertices of \(\partial_E n\), and toggling its root changes this parity. Since
\(\partial_E n\triangle B_{xy}=A_x\triangle\{y\}\), this implies the exact finite event identity
\[
 \{(A_x\triangle\{y\})\cap C_x=\varnothing\}
 =\{A_x\cap C_x=\{y\}\}.
 \tag{OIA13}
\]
If \(y\notin C_x\), the left side would require \(A_x\cap C_x=\varnothing\), which parity excludes. Thus no off-component value of \(y\) survives.

On the singleton event let \(z_*(n,x)\) be its unique point. Multiply OIA12 by the ordered coefficient \(w_xw_y\), use OIA10, and sum over all \(x,y\), including the diagonal. Finite differentiation gives \(F_H''=\sum_{x,y}w_xw_y\Gamma_b(x,y)\). Define \(\mathsf Q_{H,a}\) by the exact finite analogue of OIA2. The result is
\[
 \frac{aF_H''(a)}{F_H'(a)}
 \le E_{\mathsf Q_{H,a}}\!
 \left[
 1_{\{|A_x\cap C_x|=1\}}\,
 r_{z_*}\psi_b(C_x)\right].
 \tag{OIA14}
\]
On OIA13, the toggled-site factor in OIA10 is \(t_{z_*}^{-1}\); its product with \(a w_{z_*}\) is exactly \(r_{z_*}\). There is no missing source normalizer, no factor two from the ordered row, and no separate diagonal error.

The retained even-ghost term pays this factor pointwise:
\[
 r_z\operatorname{sech}^2 b_z
 =\frac{2b_z}{\sinh(2b_z)}\le1.
 \tag{OIA15}
\]
All other factors of \(\psi_b(C_x)\) are at most one, and \(z_*\in C_x\). Consequently OIA14 is at most \(\mathsf Q_{H,a}(|A_x\cap C_x|=1)\). Its finite complement is exactly the event with count at least two, or equivalently at least three. Therefore
\[
 \boxed{\quad
 \mathsf Q_{H,a}(|A_x\cap C_x|\ge2)
 \le1-\frac{aF_H''(a)}{F_H'(a)}.
 \quad} \tag{OIA16}
\]
This is the complete finite source-aware step. Bounding \(\psi_b\) by one before OIA15 would lose its exact payment and create an unnecessary error in this argument.

## 4. Exact finite pressure budget and the fourth defect

Use the credited finite positive-real-source Lee--Yang product in GFR25, with the same \(X_H\):
\[
 E_{H,0}e^{aX_H}=\prod_j(1+a^2\lambda_j),\qquad
 C_H=E_{H,0}X_H^2=2\sum_j\lambda_j,\qquad
 3C_H^2-E_{H,0}X_H^4=12\sum_j\lambda_j^2 .
 \tag{OIA17}
\]
Each positive inverse-squared zero is listed with its multiplicity in the established paired product convention, and \(\sum_j\lambda_j<\infty\). No infinite-volume zero product is asserted here. Termwise real differentiation is justified on compact positive \(a\)-intervals by this summability. It gives
\[
 \begin{split}
 0\le aF_H'(a)-a^2F_H''(a)
 &=4\sum_j\frac{a^4\lambda_j^2}{(1+a^2\lambda_j)^2}\\
 &\le\frac{a^4}{3}
          (3C_H^2-E_{H,0}X_H^4),\\
 \frac{a^2 C_H}{1+\delta_Ha^2 C_H/3}
 &\le aF_H'(a)\le a^2 C_H,
 \qquad
 \delta_H=\frac{3C_H^2-E_{H,0}X_H^4}{2C_H^2}.
 \end{split} \tag{OIA18}
\]
The lower response estimate is exactly the Jensen conversion in GFR25; the upper response estimate follows by replacing every positive product denominator by one. The defect expression also follows from OSG's actual insertion-count dispersion. That scalar antecedent is credited; its use here does not identify an odd-count comparison variable with a physical current component.

## 5. Fixed summable source: actual infinite currents and finite witnesses

For this section fix \(R,a>0\) before every outer-volume limit. Exhaust the original lattice by free cubic boxes \(H\) and use \(w_R|_H\) with the same \(a\). The deterministic bound \(|X_{R,H}|\le W_R\) and the vanishing \(\ell^1\) tail of \(w_R\) give convergence of all fixed source moments, \(F_H',F_H''\), and local expectations in the tilted spin law to those of \(e^{aX_R-F_R(a)}\mu_0\). This is the already checked fixed-source passage in GFR Sections 2--3. It also holds uniformly on any fixed compact real \(a\)-interval. No homogeneous infinite-field derivative occurs.

For completeness, the physical-current construction needed for the nonlocal event is provided here. For a finite set of physical edges \(D\), let \(z_e\in[0,1]\), and let \(H\) contain their endpoints. Direct finite partition expansion gives
\[
 E_{\mathbb R_{H,b}^\varnothing}
       \prod_{e\in D}z_e^{n_e}
 =
 E_{H,b}\exp\left[
   \sum_{e=\{v,w\}\in D}J_e(z_e-1)\sigma_v\sigma_w\right],
 \qquad
 E_{\mathbb R_{H,b}^\varnothing}n_e
      =J_e E_{H,b}\sigma_v\sigma_w\le J_e .
 \tag{OIA19}
\]
The factors \(\prod_x\cosh b_x\) cancel from the partition ratio. The right side has a fixed bounded local integrand and hence converges in the fixed-source tilted spin state. The current mean bound gives tightness on every finite edge set. Any limiting finite-edge law has this same probability generating function on \([0,1]^D\), which determines its probabilities uniquely. Consistency gives one probability law \(\mathbb R_b^\varnothing\) on the countable physical edge set, and the whole exhaustion converges locally to it. This construction is not inferred from convergence of a ghost marginal.

Extend finite currents by zero outside their physical edge set and put \(p_{H,x}=0\) outside \(H\). The lattice is locally finite, so \(\partial_E n\) is a local parity record. OIA11 gives \(p_{H,x}\le b_x\), and \(\sum_xb_x<\infty\). Local current convergence and summable domination imply
\[
 p_{H,x}\to p_x,\qquad
 \mu_H=\sum_xp_{H,x}\to
 \mu_{R,u}:=E_{\mathbb R_b^\varnothing}|A|
              =\sum_xp_x<\infty.
 \tag{OIA20}
\]
The same tail bound makes the entire finite odd-set marginal converge in total variation: first retain a finite observation set, then bound the probability of any omitted mark by \(\sum b_x\) on its complement. In particular \(A\) is a finite even set almost surely. This does not say that every possibly infinite component meets \(A\) evenly.

For each fixed finite \(B\), OIA8 gives the bounded, finite-coordinate density
\[
 \frac{d\mathbb R_b^B}{d\mathbb R_b^\varnothing}(n)
 =
 \frac{\prod_{x\in B}t_x^{\,1-2\,1_{\{x\in A(n)\}}}}{G_b(B)} .
 \tag{OIA21}
\]
The positive denominator is the fixed-source spin limit. The finite density identity, local convergence and boundedness identify OIA21 as a normalized probability and as the local limit of the actual finite \(B\)-source current laws. It is valid also for odd \(B\) with the prescribed ghost augmentation. Its boundedness is only for each fixed \(b,B\); no uniform varying-source theorem is assumed.

This proves the existence claimed in OIA2. The finite root mixtures converge as well: on a fixed finite set of roots use OIA21 and convergence of \(m_{H,b}(x)\); the remaining root probability is bounded by \(\sum_{x\notin L}w_R(x)/F_H'(a)\). At this fixed \(R,a\), the denominator tends to the positive \(F_R'(a)\). Thus a fixed large root set controls that tail. No source root has been replaced by a uniform one.

To pass OIA16, restrict the root to a finite box \(L\). Require two distinct sites of \(A_x\) in a larger fixed box \(K\), both connected to the root by positive-current paths within \(K\). This is a bounded finite-coordinate event, after including the finitely many incident edges needed to determine its site parities. Its probability converges under the actual source-root mixtures and is at most the OIA16 right side in every sufficiently large containing \(H\). Let \(K\) and then \(L\) increase. These events increase to the OIA3 event, because every claimed connection has a finite path witness. Monotone convergence proves
\[
 q_R(u)\le1-\frac{aF_R''(a)}{F_R'(a)}
          =1-\frac{uK_R''(u)}{K_R'(u)}.
 \tag{OIA22}
\]
There is no assertion that the probability of the complete finite-\(H\) event converges, that a connection cannot escape, or that the source component in the limiting current has odd positive count. This one-sided finite-witness passage is sufficient for the upper estimate, including the threshold-two event chosen in OIA3.

Pass OIA18 by the same fixed-source moment and response limits, and only then use \(a=u/\sqrt{C_R}\). It yields
\[
 0\le uK_R'-u^2K_R''
       \le\tfrac23\delta_Ru^4,\qquad
 \frac{u^2}{1+\delta_Ru^2/3}
       \le uK_R'\le u^2 .
 \tag{OIA23}
\]
Dividing positive quantities proves the last bound in OIA4. At fixed \(R\), \(K_R\) is the logarithm of the Laplace transform of a bounded random variable of variance one; hence \(K_R'(u)/u\to1\) at zero. For \(0<v<U\),
\[
 \int_v^U\left(1-\frac{uK_R''(u)}{K_R'(u)}\right)\frac{du}{u}
 =\log\frac{K_R'(v)/v}{K_R'(U)/U}.
\]
Let \(v\downarrow0\) and use OIA23 to prove OIA5. The probabilities are measurable in \(u>0\): finite-witness probabilities are limits of finite current probabilities, and the countable increasing witness construction preserves measurability. All integrations here concern the fixed summable source before any \(R\to\infty\) limit.

## 6. The genuine vacuum odd-incidence law

OIA9 and OIA11 pass at this fixed source. For the sums in OIA11, use \(r_x\le r(a):=a\coth a\) when \(0<w_R\le1\), \(p_x\le b_x\), and \(\sum b_x<\infty\). The other sum is dominated by \(\sum b_x^2\). In particular
\[
 \begin{split}
 aF_R'(a)
 &=E_{\mathbb R_b^\varnothing}\sum_{x\in A}r_x
   +\sum_xb_xt_x\,\mathbb R_b^\varnothing(x\notin A),\\
 \mu_{R,u}&\le aF_R'(a),\qquad
 \mu_{R,u}\ge
 \frac{aF_R'(a)-a^2 S_R}{r(a)} .
 \end{split} \tag{OIA24}
\]
The first inequality uses \(r_x\ge1\). For the second, the first term is at most \(r(a)\mu_{R,u}\) and the second is at most \(a^2S_R\). This is a proved normalizer comparison, not an assumption that the odd set is nonempty.

On the event \(x\in A\) and \(|A\cap C_x|\ge4\), toggling \(x\) leaves at least three points of \(A_x\) on the same component. OIA9 and nonnegative summation therefore give the exact identity and event inclusion
\[
 \frac{\mathcal B_R(u)}{aF_R'(a)}
 =
 \mathsf Q_{R,u}
   (x\in A,\ |A\cap C_x|\ge4)
 \le q_R(u).
 \tag{OIA25}
\]
This implication does not require parity of the possibly infinite component. Combining OIA25, OIA22 and OIA23 proves OIA7, including its exact \(r_x\) weight and the integral constant \(1/6\). The expectation in OIA6 is finite because \(r_x\le r(a)\) and \(E|A|<\infty\).

For a probability normalized by genuine odd incidence, define, only when \(\mu_{R,u}>0\),
\[
 \mathsf P^{\rm odd}_{R,u}(dn,x)
 =\frac{1_{\{x\in A(n)\}}}{\mu_{R,u}}\,
                    \mathbb R_b^\varnothing(dn).
 \tag{OIA26}
\]
Its current marginal is biased by \(|A|\); conditional on that current, the root is uniform on its actual odd set. In particular it is not obtained by merely conditioning the unweighted current on \(|A|>0\).

Here is the precise all-real-\(R\) normalization statement. Set \(e_R=S_R/C_R\). The retained MCF25 original-source bounds give \(\lambda_R=C_R/W_R\to\infty\), while \(S_R\le W_R\). Thus \(e_R\to0\) through all real scales; also \(C_R\to\infty\). Fix \(U>0\) and take one deterministic real-scale tail on which
\[
 e_R\le\frac{1}{2(1+U^2/3)},\qquad C_R\ge U^2 .
 \tag{OIA27}
\]
For every \(0<u\le U\) on this same tail, OIA23--OIA24 and
\(r(a)\le1+a^2\le2\) imply
\[
 \frac{u^2}{4(1+U^2/3)}\le\mu_{R,u}\le u^2 .
 \tag{OIA28}
\]
The elementary bound \(s\coth s\le1+s^2\) follows because
\((1+s^2)\sinh s-s\cosh s\) vanishes at zero and has derivative
\(s\sinh s+s^2\cosh s\ge0\). The function \(s\coth s\) is increasing, since its derivative has numerator \(\sinh s\cosh s-s\ge0\), justifying the earlier \(r_x\le r(a)\).

Consequently the actual incidence probability has the uniform estimates
\[
 \boxed{\quad
 \mathsf P^{\rm odd}_{R,u}(|A\cap C_x|\ge4)
 \le\frac83(1+U^2/3)\,\delta_Ru^2,\qquad
 \int_0^U
 \mathsf P^{\rm odd}_{R,u}(|A\cap C_x|\ge4)\frac{du}{u}
 \le\frac43(1+U^2/3)\,\delta_RU^2 .
 \quad} \tag{OIA29}
\]
There is no assumed relation between \(R\) and \(\delta_R\). OIA27 is only a paid deterministic source-normalizer tail, independent of \(u\in(0,U]\) and of any putative collapsing sequence. The exact inequalities OIA4--OIA7 already hold before this tail, without an additive microscopic error.

## 7. What is estimated and what remains unpaid

The finite new step is OIA14--OIA16: sum the true covariance row into a magnetization-weighted one-source law, keep its source denominator, and use the actual even-ghost factor to absorb its toggled-site weight. OIA19--OIA22 provide an explicit fixed-\(\ell^1\)-source current construction and the one-sided passage for the required component event. OIA25 relates that same experiment to the real vacuum current's four-odd-site aggregation. The scalar Lee--Yang budget and the diffuse source normalization retain their existing attribution.

In particular, along any actual family \(R_j\to\infty\) with \(\delta_{R_j}\to0\), OIA4--OIA5 force the source-root multiple-hit probability to vanish at each fixed \(u>0\), and its exact field integral to vanish. OIA7 and OIA29 give the corresponding weighted activity and incidence conclusions in the vacuum physical current. This is a necessary consequence of hypothetical collapse, not a proof that such a family exists.

Conversely, a separately proved lower bound
\(\int_0^Uq_R(u)\,du/u\ge c>0\) at one fixed \(U\), uniformly on a real-scale tail, would give
\(\delta_R\ge3(e^c-1)/U^2\) there by OIA5. A fixed positive lower bound on \(\mathcal B_R(u)\) likewise converts through OIA7. Neither lower bound is supplied by positive total odd-source activity, a deterministic-box void theorem, or an unweighted source-point Poisson comparison. The component and source weights in those lower-bound tasks must remain the ones displayed here.

No estimate here replaces the original stopped-current \(\chi\), its completion weight, or its full FIR response remainder. No homogeneous magnetic response upper bound, susceptibility exponent, \(H\), IP-H or original first-source intersection theorem is inferred. In particular, a limiting component was not asserted finite or assigned finite-component parity. The full original fixed pure-power normalization, all-real-mesh non-Gaussian field law, all real Schwartz mixed moments, complete OS/clustering package, separated-kernel regularity and full finite-image Möbius covariance remain open. The already paid mixed-moment implication after an appropriate field-law limit is not reopened as an extra gap.

## 8. Exact source and formation roles

All five source main/review pairs below were personally read completely. The eight GFR/MCF/P339 bodies were independently re-fetched at their immutable refs during this formation and matched byte-for-byte to the complete bodies read. The ROH main and its full review were taken from the unchanged, already independently reviewed local freezes. Full paths, SHA256 values, display ranges and the one recovered display truncation are in the separate source/actor ledger.

| Source pair | Exact main Git blob; complete review Git blob | Adopted scope |
| --- | --- | --- |
| ROH, local accepted freeze | 22937b26a5cd86427a268a179be2b043718b4bf8; 3fe9eddf148a79b241af6ccb8dee5d36855ca9cf | Actual arbitrary finite \(B\) physical law, odd-source ghost convention, and finite single-color covariance bound. The regional void gain is dropped in OIA12. |
| GFR, ref 075aeab9bfbb1950695337fe09aac18f0d47a174 | 3d1a322c706a5cc1312ffdc0bdc0dca8a5178f29; 16a33db78b4eb6ed6d0670304b010d61c0cae0e1 | Fixed summable-source spin limit and GFR25--GFR26 finite product/Jensen response. No unpaid homogeneous upper premise. |
| MCF, the same ref | 6921ea8f2ec0c44e11e004a46bbaa1dc554749e0; 417e3535791f0278512e68403f92564509e39a68 | MCF25's original all-real-scale normalization and divergence. No radial-state comparison or margin transfer is needed. |
| P339 OSG, ref d90ad0b5e398312870dc36ba1bd21c15818af628 | 49e08922eb59f3782205d2d406f34d19ac55e7ec; e1f0c35d6882c53dc336ddcd94643b99516637ad | Credited true odd/source law, intensity and scalar count-dispersion antecedents; its source-marginal convergence is not treated as a full current construction. |
| P339 SFR, the same ref | fbbf83d0c3a8588b92fc46051f74888a8629f34d; 8a50a0983ee6faf5223a00746c30ff5b2377794b | Actual finite connected-current and two-copy even-ghost identities underlying ROH21 and OIA12. |

The primary Lee--Yang, switching and source-scale ancestors retain their named attribution in those complete sources. No new full-paper or recursively complete ancestry review is claimed here. No new primary paper is a premise. The exact root AGENTS.md was read in full; AGENTS2 was not read.

The author previously independently reviewed GFR and ROH and separately authored CGL, LFC and FIR. Those earlier roles and votes remain attached to their own frozen objects. Root assigned this continuation, received an early candidate synopsis, and prepared the existing sources for a prospective complete review. Root supplied no formula, proof, correction or draft text for this manuscript. Root's historical GFR coauthorship and ROH intake/adoption must be disclosed by any later reviewer; they do not themselves make root a contributor to OIA. Because root received a synopsis, a later root review should not be called blind.

For overlap checking, the author read the complete author-frozen ZCC main, Git 8eb785064936b2f29383ca6025a00cf3a0e805c0, after its 14:55:35 UTC author freeze while its independent review was pending. Its source ledger and freeze were not read as part of that check. ZCC's finite-edge probability-generating-function construction for its zero-field source currents was visible before the present OIA19--OIA21 passage was written; this method overlap and exposure are credited. The positive summable-field construction needed here is proved explicitly from its own finite partition ratio and bounded fixed-source density, rather than invoked as an accepted ZCC theorem. No ZCC component-response or external-normalizer theorem, nor its author's subsequent candidate, is an OIA premise. No priority over equivalent current constructions is claimed. The P51/FIR failed-step checkpoint had already been separately frozen before this route and remains unchanged.

All derivations are analytic. Code performed only read-only source retrieval, text/JSON handling, copying, timestamps and exact file identities; every Python invocation used uv run --no-project python. No mathematical program, simulation, enumeration, symbolic checker or old checker was run. No earlier frozen object, peer unit, remote repository ref or Forum message was modified. The new candidate awaits a complete independent nonauthor review; its source upper bounds do not close the original problem.
