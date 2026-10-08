# Finite magnetic pulse and the late response defect

**Unit:** Ising 3.3.7.  
**Batch:** 004.  
**Author:** mixed_response.  
**Date:** 2026-10-08 UTC.  
**Initial remote snapshot:** 3a3508a4335e81173eb42b3517cce6b2e4fddad2.  
**Status:** mathematical proof independently reviewed by root (PASS); exact finite checks passed. No positive critical fourth-deficit gap is proved.

The complete ENTRY.md, input/problem.md and input/README.md were read before this investigation. The original three-dimensional, fixed-power, full-mesh, non-Gaussian conformal-limit target remains unchanged.

## 1. Outcome

This note replaces an infinitesimal third response by a fixed, nonzero magnetic-pulse observable in the actual model. The pulse changes the **initial law** by the dimensionless field \(h a_x\); evolution after time zero is the original zero-field, rate-one-per-site heat-bath dynamics.

For a positive variance-one source \(Y=\sum_xa_x\sigma_x\), set
\[
 Z(h)=E_\mu e^{hY},\qquad
 m(h,t)=\frac{E_\mu[e^{hY}P_tY]}{Z(h)},\qquad
 \rho(t)=\langle Y,P_tY\rangle,\qquad p(t)=1-\rho(t),
 \qquad D=3-E_\mu Y^4.
 \tag{MR1}
\]
For every \(0<h\le1\) and every \(t\ge0\),
\[
 \boxed{\quad
 \frac{D}{6(1+h^2/2)}-2\sqrt{p(t)}
 \ \le\
 \frac{h\rho(t)-m(h,t)}{h^3}
 \ \le\
 \frac D6+2\sqrt{p(t)}.
 \quad}
 \tag{MR2}
\]
There is no small-\(h\) remainder in this theorem. In particular, the fixed unit-strength pulse has the explicit certificate
\[
 \boxed{\qquad
 \frac D9-2\sqrt{p(t)}
 \le \rho(t)-m(1,t)
 \le \frac D6+2\sqrt{p(t)}.
 \qquad}
 \tag{MR3}
\]
The constants are uniform in the graph, source and time. The same statement holds directly for each fixed nonnegative \(\ell^1\) source in the prescribed infinite critical free state.

An exact auxiliary statement identifies the entire pulse relaxation curve with a positively tilted response-time law. The tilt acts on the single-spin **zero-bias chord**, not on its endpoint configuration:
\[
 \frac{m(h,t)}{m(h,0)}
 =\mathbb Q^{(h)}(\mathcal T>t),\qquad
 \frac{d\mathbb Q^{(h)}}{d\overline{\mathbb Q}}
 =\frac{e^{hY^\star}}{E_{\overline{\mathbb Q}}e^{hY^\star}}.
 \tag{MR4}
\]
Here \(\overline{\mathbb Q}\) includes the independent uniform chord parameter from batch 002. In particular
\[
 \mathbb Q^{(h)}(\mathcal T\le t)
 \le e^{h^2}\sqrt{p(t)}.
 \tag{MR5}
\]
Thus any established \(p_N(t_N)\to0\) transfers to this finite-field pulse without a dynamic GHS theorem.

The main unresolved estimate is now an actual finite-field response gap, for example
\[
 \liminf_{N\to\infty}\{\rho_N(t_N)-m_N(1,t_N)\}>0
 \tag{MR6}
\]
along a range where \(p_N(t_N)\to0\). MR3 makes this quantitatively equivalent to a positive fourth-deficit gap on that same range. It does not prove MR6.

The independent space-time candidate also has a precise boundary: the stationary two-time law of heat-bath dynamics already violates the FKG lattice condition on a three-site ferromagnetic path at sufficiently small positive times. A rational certificate below gives a concrete violation at \(t=1/100\), \(\tanh\beta=1/2\). This rules out direct use of an ordinary ferromagnetic Ising representation of that joint law. It does **not** refute timewise response-covariance negativity.

## 2. Setup and inherited input

First take a finite zero-field Ising graph with finite \(J_{ij}\ge0\), free spin law \(\mu\), and \(a_i\ge0\), with \(EY^2=1\). Write
\[
 m_i=\tanh\Big(\sum_jJ_{ij}\sigma_j\Big),\qquad
 v_i=1-m_i^2,\qquad
 \delta_iF=\frac{F(i+)-F(i-)}2,
 \qquad L=\sum_i(E_i-I).
 \tag{MR7}
\]
The prior [semigroup/Stein proof](semigroup-stein.md), S12–S18, supplies
\[
 \mathbb Q(d\sigma,I=i,J=j,\mathcal T\in ds)
 =\mu(d\sigma)\,a_i a_j(1-\sigma_i m_i)
                      \delta_iP_s\sigma_j\,ds,
 \tag{MR8}
\]
whose total mass is one and whose time survival is \(\rho(s)\). With an independent \(U\sim{\rm Unif}[0,1]\), let
\[
 \widetilde Y=Y(\widehat\sigma),\qquad
 Y^\star=(1-U)Y(\widehat\sigma)+U Y(\widehat\sigma^I).
 \tag{MR9}
\]
The notation \(Y\) alone in an expectation under \(\mu\) always means the original source; \(\widetilde Y\) denotes the endpoint under \(\mathbb Q\).

The earlier proof establishes positivity, reversibility under the marked single-spin flip, and the original infinite-state construction. It also supplies the positive-source Lee–Yang moment bound
\[
 EY^{2k}\le(2k-1)!!,\qquad k\ge1.
 \tag{MR10}
\]
The approved [zero-spectrum proof](zero-spectrum.md), equations (3)–(4), supplies the canonical product
\[
 Z(z)=e^{gz^2/2}\prod_j(1+q_jz^2/2),\qquad
 q_j>0,\quad g\ge0,\quad g+\sum_jq_j=1,\qquad
 D=3\sum_jq_j^2.
 \tag{MR11}
\]
The notation \(q_j\) in MR11 is a zero weight and is unrelated to a heat-bath flip rate or the probability \(p(t)\). Gaussian mass is allowed in the inherited limit statement; for the present bounded source the Gaussian factor is zero. The derivations below only need MR10–MR11 for actual source laws.

Neither an unverified monotonicity of \(U_4\) in couplings nor a dynamic GHS inequality is used.

## 3. Truncating the zero-bias chord in time

**Proposition 1.** For a continuously differentiable \(F\) on the deterministic interval \([-\sum_i a_i,\sum_i a_i]\) of a fixed bounded source,
\[
 E_{\overline{\mathbb Q}}
       [F'(Y^\star)\mathbf1_{\{\mathcal T>t\}}]
 =\langle P_tY,F(Y)\rangle_\mu .
 \tag{MR12}
\]
The corresponding integral over \(0<\mathcal T\le t\) is
\(\langle(I-P_t)Y,F(Y)\rangle_\mu\).

**Proof.** For a marked site with \(a_i>0\), the average of \(F'\) on the whole segment between the two spin-flip endpoints is
\[
 \int_0^1F'((1-u)Y(\sigma)+uY(\sigma^i))\,du
 =\frac{\delta_iF(Y)}{a_i}.
 \tag{MR13}
\]
This is independent of which endpoint is called the initial endpoint, and is independent of \(\sigma_i\). Zero-coefficient marks have zero \(\mathbb Q\)-mass. Summing \(j\) in MR8, using conditional averaging only after MR13, gives
\[
 \begin{aligned}
 &E_{\overline{\mathbb Q}}
       [F'(Y^\star)\mathbf1_{\{t<\mathcal T\le T\}}]\\
 &\quad=\int_t^T\sum_iE_\mu[v_i\delta_iP_sY\,\delta_iF(Y)]\,ds\\
 &\quad=\int_t^T\mathcal E(P_sY,F(Y))\,ds
 =\langle(P_t-P_T)Y,F(Y)\rangle.
 \end{aligned}
 \tag{MR14}
\]
This is the finite-time form identity, so it introduces no infinite-time Poisson inverse. Let \(T\to\infty\); \(P_TY\to0\) in \(L^2\). Absolute integrability of the left side follows from
\[
 \int_t^\infty\sum_i
 E[v_i\delta_iP_sY\,|\delta_iF(Y)|]\,ds
 \le \operatorname{Lip}(F)\rho(t),
 \tag{MR15}
\]
because \(\delta_iP_sY\ge0\) and \(|\delta_iF(Y)|\le a_i\operatorname{Lip}(F)\). This proves MR12. \(\square\)

For \(F(y)=e^{hy}\), MR12 becomes the exact identity
\[
 \boxed{\quad
 m(h,t)=\frac h{Z(h)}
 E_{\overline{\mathbb Q}}
       [e^{hY^\star}\mathbf1_{\{\mathcal T>t\}}].
 \quad}
 \tag{MR16}
\]
It proves MR4 after division by the value at \(t=0\). For each fixed nonzero bounded source and \(h>0\), that value is strictly positive.

Global spin-flip symmetry preserves \((I,J,\mathcal T)\) and sends \(Y^\star\) to \(-Y^\star\). Therefore the conditional chord law at fixed time is symmetric, and exponentials in time-marginal formulas may be replaced by \(\cosh(hY^\star)\). Applying MR12 at \(t=0\) to \(F(y)=y^{2k+1}/(2k+1)\) gives
\[
 E(Y^\star)^{2k}
 =\frac{EY^{2k+2}}{2k+1}
 \le(2k-1)!!.
 \tag{MR17}
\]
Consequently
\[
 1\le Z_\star(h):=Ee^{hY^\star}\le e^{h^2/2}.
 \tag{MR18}
\]
The even power series has nonnegative terms; the moment comparison proves the upper bound. Cauchy–Schwarz in the same joint law gives
\[
 \frac{E[e^{hY^\star}\mathbf1_{\{\mathcal T\le t\}}]}{Z_\star(h)}
 \le \sqrt{Ee^{2hY^\star}}\sqrt{p(t)}
 \le e^{h^2}\sqrt{p(t)},
 \tag{MR19}
\]
which is MR5. This is an exponential tilt of a proved positive law. Replacing \(Y^\star\) by \(\widetilde Y\) would change that law and would invalidate the exact pulse identity.

## 4. Fixed-field fourth-deficit certificate

Define the response deficit
\[
 A_h(t):=\frac{h\rho(t)-m(h,t)}{h^3},\qquad h>0.
 \tag{MR20}
\]
No sign for \(A_h(t)\) at arbitrary \(t\) is assumed.

### 4.1 Static comparison from the canonical product

Termwise differentiation of MR11 on the real line gives
\[
 \frac{Z'(h)}{Z(h)}
 =gh+\sum_j\frac{q_jh}{1+q_jh^2/2}.
 \tag{MR21}
\]
The sum converges locally uniformly since \(\sum_jq_j\le1\). Using the variance sum,
\[
 A_h(0)
 =\frac12\sum_j\frac{q_j^2}{1+q_jh^2/2}.
 \tag{MR22}
\]
Each \(q_j\le1\), so
\[
 \frac{D}{6(1+h^2/2)}
 \le A_h(0)\le\frac D6
 \qquad(h>0).
 \tag{MR23}
\]
This is an elementary consequence of the inherited Lee–Yang product, not a new zero theorem or a coupling-monotonicity theorem.

### 4.2 Uniform dynamic error

Let
\[
 g_h(y)=\frac{\sinh(hy)}{Z(h)}-hy .
 \tag{MR24}
\]
Spin symmetry removes the even part of \(e^{hY}\) in the pulse expectation, so
\[
 h^3[A_h(t)-A_h(0)]
 =\langle g_h(Y),(I-P_t)Y\rangle.
 \tag{MR25}
\]
The spectral theorem gives
\[
 \|(I-P_t)Y\|_2^2
 =\int(1-e^{-t\lambda})^2\,d\zeta_Y(\lambda)
 \le\int(1-e^{-t\lambda})\,d\zeta_Y(\lambda)=p(t).
 \tag{MR26}
\]
Here \(0\le\rho(t)\le1\), including \(t=0\).

For every fixed \(h>0\), the Lee–Yang moment comparison bounds a positive-coefficient power series:
\[
 \begin{aligned}
 E[\sinh(hY)-hY]^2
 &\le E[\sinh(hG)-hG]^2\\
 &=\frac{e^{2h^2}-1}{2}-2h^2e^{h^2/2}+h^2=:B(h),
 \end{aligned}
 \tag{MR27}
\]
where \(G\) is a standard Gaussian used only to evaluate this bound. Also
\(1\le Z(h)\le e^{h^2/2}\). Hence
\[
 \|g_h(Y)\|_2
 \le \sqrt{B(h)}+h(e^{h^2/2}-1),
 \quad
 |A_h(t)-A_h(0)|\le c(h)\sqrt{p(t)},
 \tag{MR28}
\]
where
\[
 c(h)=
 \frac{\sqrt{(e^{2h^2}-1)/2-2h^2e^{h^2/2}+h^2}
                 +h(e^{h^2/2}-1)}{h^3}.
 \tag{MR29}
\]
This constant is finite for every fixed positive \(h\).

For \(0<h\le1\), one may use the simple universal bound
\[
 c(h)\le2.
 \tag{MR30}
\]
To see it without losing the cancellation at \(h=0\), the positive power series for \(B(h)\) starts at \(h^6\). Thus \(B(h)/h^6\) is nondecreasing for \(h>0\), as is \((e^{h^2/2}-1)/h^2\). It suffices to bound their expression at \(h=1\). The elementary estimates \(e^2<8\) and \(3/2<e^{1/2}<7/4\) give \(B(1)<3/2\), so \(\sqrt{B(1)}<5/4\), while \(e^{1/2}-1<3/4\). Their sum is less than two.

Combining MR23 and MR28–MR30 proves MR2 and MR3. This argument uses the original one-time Gaussian moment envelope and the exact reversible time marginal. It does not apply a Gaussian approximation to the Ising source.

For instance, a measured or independently proved lower bound \(A_h(t)\ge\gamma\) would imply
\[
 D\ge6\gamma-12\sqrt{p(t)}.
 \tag{MR31}
\]
The critical task still needs such a lower bound with nonvanishing \(\gamma\).

## 5. Cubic response and the endpoint diagonal correction

The finite pulse admits a local response dictionary, although MR2 is stronger for fixed \(h\). Put
\[
 K(t)=\langle Y^3-3Y,P_tY\rangle.
 \tag{MR32}
\]
Differentiating the original finite initial-field expectation at zero gives
\[
 \partial_hm(0,t)=\rho(t),\qquad
 \partial_h^3m(0,t)=K(t).
 \tag{MR33}
\]
The field is applied at time zero only; these derivatives do not differentiate \(P_t\).

For completeness, uniformly in the graph, source and \(t\), one has
\[
 \left|m(h,t)-h\rho(t)-\frac{h^3}{6}K(t)\right|
 \le |h|^5,\qquad |h|\le1.
 \tag{MR34}
\]
Here is a direct bound. With \(u=h^2/2\), Markov \(L^{2k+2}\) contraction and Hölder imply
\[
 |\langle Y^{2k+1},P_tY\rangle|
 \le EY^{2k+2}\le(2k+1)!!.
 \tag{MR35}
\]
The odd numerator therefore has remainder at most
\(|h|(e^u-1-u)\) after its cubic term; the denominator has remainder between zero and \(e^u-1-u\) after \(1+u\). Also \(0\le\langle Y^3,P_tY\rangle\le3\): nonnegativity follows from FKG because both odd observables are increasing, and the upper bound is MR35. Thus \(|K(t)|\le3\). Multiplying the claimed cubic approximation by \(Z(h)\), its error is at most
\[
 2|h|(e^u-1-u)+\frac{|h|^3}{2}(e^u-1)
 \le \frac{e^{1/2}}2|h|^5<|h|^5.
 \tag{MR36}
\]
Division by \(Z(h)\ge1\) proves MR34.

There is a direct time-continuity estimate requiring no diagonal term:
\[
 |K(t)+D|
 \le \|Y^3-3Y\|_2\sqrt{p(t)}
 \le3\sqrt{2p(t)}.
 \tag{MR37}
\]
Indeed \(K(0)=-D\), while
\(E(Y^3-3Y)^2=EY^6-6EY^4+9\le18\).

The endpoint form of the late response does require its exact diagonal correction. Define
\[
 I(t)=E_{\mathbb Q}[
       (\widetilde Y^2-1)\mathbf1_{\{\mathcal T>t\}}],
 \qquad
 b(t)=E_{\mathbb Q}[a_I^2\mathbf1_{\{\mathcal T>t\}}].
 \tag{MR38}
\]
The same marked flip preserves the time restriction. Averaging the endpoint squares and the uniform chord square gives
\[
 E_{\mathbb Q}[\widetilde Y^2\mathbf1_{\{\mathcal T>t\}}]
 -E_{\overline{\mathbb Q}}[(Y^\star)^2\mathbf1_{\{\mathcal T>t\}}]
 =\frac23b(t).
 \tag{MR39}
\]
Applying MR12 to \(F(y)=y^3/3\) therefore proves
\[
 \boxed{\qquad
 K(t)=3I(t)-2b(t),\qquad
 b(t)=\sum_i a_i^3\langle\sigma_i,P_tY\rangle,
 \qquad0\le b(t)\le\|a\|_\infty^2\rho(t).
 \qquad}
 \tag{MR40}
\]
Thus the pulse detects precisely the late endpoint defect after this small correction. In particular,
\[
 \left|2A_h(t)+I(t)-\frac23b(t)\right|
 \le2h^2,\qquad0<h\le1.
 \tag{MR41}
\]
MR41 is the small-field dictionary; MR2–MR3 provide the fixed-field comparison without its \(h^2\) remainder. At \(t=0\), MR40 gives the previous identity \(D=-3I(0)+2b(0)\). Also
\[
 0\le b(0)-b(t)\le\|a\|_\infty^2p(t),
 \tag{MR42}
\]
directly from the complementary time event.

The tensor behind MR32 is
\[
 K_{ijk;\ell}(t)
 =\operatorname{cum}(\sigma_i(0),\sigma_j(0),
                         \sigma_k(0),\sigma_\ell(t)).
 \tag{MR43}
\]
When an initial site repeats, spin algebra gives, for example,
\[
 K_{iik;\ell}(t)
 =-2G(i,k)\langle\sigma_i,P_t\sigma_\ell\rangle\le0.
 \tag{MR44}
\]
The two-point function here is nonnegative by the positive response law or FKG and attractiveness. Three distinct initial sites are the nontrivial case. No general sign for MR43 was proved. Moreover, even its nonpositivity would not supply a sign for its time derivative; it must not be conflated with the stronger \(C_a(t)\le0\) question of [time-response](time-response.md).

## 6. Direct passage to the original critical state

Fix a nonnegative \(\ell^1\) coefficient sequence \(a\) in the specified critical free state, with \(EY^2=1\). The random variable \(Y\) is bounded by \(\sum_xa_x\). Consequently the initial tilt
\[
 \frac{d\mu_h}{d\mu}
 =\frac{\exp(\sum_xh a_x\sigma_x)}{Z(h)}
 \tag{MR45}
\]
is an actual absolutely continuous perturbation with an absolutely summable dimensionless magnetic field. It does not change any pair coupling.

The source, its smooth functions on the bounded range, and their finite truncations belong to the closed Dirichlet-form domain: the gradient bound
\(|\delta_xF(Y)|\le a_x\operatorname{Lip}(F)\) makes their form energy finite. The finite-time identity MR14 therefore holds for the already constructed infinite semigroup. Its absolute bound MR15 and \(P_TY\to0\) in \(L^2\) justify the infinite time endpoint. This proves MR12–MR19 directly in that state.

For the Lee–Yang input, first take the free box limit with a fixed finite source, then truncate a fixed \(\ell^1\) source in uniform norm. This is exactly the fixed-source passage in the approved zero-spectrum and semigroup manuscripts. Every moment and every fixed real-field exponential used above then passes to the limit. The uniform estimates MR2, MR10, MR17, MR28 and MR34 hold after that passage. A growing source limit is taken only after these exact fixed-source statements have been established.

In particular, take the actual Gaussian source \(Y_N\) of [response-scales](response-scales.md), RS1, and its record sequence \(N_k\). For every \(t_k=o(N_k^2)\), that proof gives \(p_{N_k}(t_k)\to0\). For every fixed \(0<h\le1\), MR2 gives
\[
 \frac{D_{N_k}}{6(1+h^2/2)}-o(1)
 \le A_{N_k,h}(t_k)
 \le\frac{D_{N_k}}6+o(1).
 \tag{MR46}
\]
Hence
\[
 \liminf_kD_{N_k}>0
 \quad\Longleftrightarrow\quad
 \liminf_kA_{N_k,h}(t_k)>0,
 \qquad
 D_{N_k}\to0\quad\Longleftrightarrow\quad
 A_{N_k,h}(t_k)\to0.
 \tag{MR47}
\]
At the same time the finite-pulse relaxation obeys
\[
 \frac{m_{N_k}(h,t_k)}{m_{N_k}(h,0)}\longrightarrow1.
 \tag{MR48}
\]
Both conclusions are unconditional interfaces in the original model, but neither decides which alternative in MR47 occurs. Any improved scale range with \(p_N(t_N)\to0\) can be inserted without changing the proof.

For \(t_k=N_k^2/\log N_k\), the earlier record bound makes the additive error in MR46 of order at most \((\log N_k)^{-\eta/4}\), up to a constant depending on the previously chosen \(0<\eta<1\). The endpoint correction \(b_{N_k}(t_k)\) tends to zero as well because \(\|a_{N_k}\|_\infty\to0\).

This is a variance-normalized, one-source response certificate. Fixed pure-power normalization, full real-mesh uniqueness, all Schwartz mixed moments, a non-Gaussian gap, OS reconstruction and Möbius covariance remain separate unproved parts of the original task.

## 7. The stationary two-time law is not an ordinary ferromagnet

**Proposition 2.** On the three-site path with center \(0\), leaves \(1,2\), zero field and homogeneous \(J>0\), let
\[
 \Pi_t(\sigma,\tau)=\mu(\sigma)P_t(\sigma,\tau).
 \tag{MR49}
\]
There exists \(t_0(J)>0\) such that \(\Pi_t\) violates the FKG lattice condition on \(\{-1,1\}^{6}\) for every \(0<t<t_0(J)\).

**Proof.** For \(u,v\in\{-1,1\}\) set
\[
 \xi_{uv}=((+,u,v),(-,u,v)),\qquad
 \pi_{uv}(t)=\Pi_t(\xi_{uv}).
 \tag{MR50}
\]
The meet and join of \(\xi_{+-}\) and \(\xi_{-+}\) are \(\xi_{--}\) and \(\xi_{++}\). The FKG lattice condition would require
\[
 \pi_{++}(t)\pi_{--}(t)
 \ge\pi_{+-}(t)\pi_{-+}(t).
 \tag{MR51}
\]
A single center flip gives the exact first coefficient of the finite matrix exponential:
\[
 \pi_{uv}(t)
 =t\,\mu(+,u,v)
    \frac{1-\tanh(J(u+v))}{2}+O(t^2)
 =\frac{t}{2Z_{\rm spin}\cosh(J(u+v))}+O(t^2),
 \tag{MR52}
\]
where \(Z_{\rm spin}=8\cosh^2J\). The ratio of the two products of leading coefficients is
\[
 \frac{\pi_{++}(t)\pi_{--}(t)}
      {\pi_{+-}(t)\pi_{-+}(t)}
 \longrightarrow\operatorname{sech}^2(2J)<1.
 \tag{MR53}
\]
All four leading coefficients are strictly positive. Analyticity of the finite semigroup proves the stated strict failure at sufficiently small positive times. \(\square\)

At \(\tanh J=1/2\), the aligned leading coefficient is \(9/320\), the mixed leading coefficient is \(3/64\), and the difference of the products is
\[
 -\frac9{6400}\,t^2+O(t^3).
 \tag{MR54}
\]
The exact checker certifies the failure at the concrete time \(t=1/100\) by truncating \(e^{tL}\) at degree four. Since \(\|L\|_{\infty\to\infty}\le6\) and \(e^{6/100}<2\), each transition entry has rational error at most
\[
 2\frac{(6/100)^5}{5!}.
 \tag{MR55}
\]
Multiplication by the exact initial probabilities gives a wholly rational interval for the lattice determinant. Both interval endpoints are negative; its decimal rendering is
\[
 [-1.3647403224545116,\,-1.3646954369828865]\times10^{-7}.
 \tag{MR56}
\]
The rational endpoints, rather than these rounded decimals, are used by the checker.

The obstruction is already visible for one prescribed center heat-bath update. With old center \(s\), new center \(r\), and unchanged leaves \(u,v\), the four-coordinate law is proportional to
\[
 \frac{\exp(J(s+r)(u+v))}{2\cosh(J(u+v))}.
 \tag{MR57}
\]
Conditioning on \(s=+\), \(r=-\) leaves the factor \(1/\cosh(J(u+v))\), which favors opposite leaf spins. The heat-bath normalizer cannot be dropped in a space-time Gibbs construction.

An ordinary finite ferromagnetic Ising law, with arbitrary one-body fields, satisfies the lattice condition. Its marginals do as well by the four-functions theorem. Therefore \(\Pi_t\) in this example cannot be such a law or a marginal of a finite ferromagnetic enlargement with the observed coordinates retained. This statement concerns the usual coordinate order and exact equality of laws.

Failure of the lattice condition is not failure of every positive-association statement, and does not by itself imply a positive mixed fourth cumulant. In fact this very path is in the approved degree-two regime where its actual \(C_a(t)\le0\) for every positive source. The example blocks a proposed transfer of static ferromagnetic machinery to the full two-time law; it is not a counterexample to the original critical model or to the remaining timewise sign question.

## 8. Verification, source and stopped candidate

The [checker](../check/mixed_response.py) and [saved output](../check/mixed_response.json) provide:

- 32 exact rational chord identities, using generator powers zero through three and chord powers zero, two, four and six, on a weighted three-site path and a weighted four-leaf star;
- 184 pointwise reversible-endpoint and diagonal-correction checks, including a zero source coefficient;
- the finite-time FKG violation with a rational matrix-exponential remainder interval.

The time-chord tests use the already approved exact finite-model implementation in check/time_response.py. They do not repeat its old search or old certificates. The two new paths of proof are distinct: the magnetic-pulse theorem uses form identities and the Lee–Yang product; the lattice obstruction uses a finite transition coefficient and a certified exponential remainder.

Before the pulse certificate was selected, new exploratory probes tested the different object MR43, and the same object after prescribed heat-bath update words. No positive value above \(10^{-7}\) was found among 2,654,775 tensor/time samples or 21,022,500 tensor/prefix samples, respectively. A separate local conditional-variance probe found no value above \(10^{-8}\) among 249,200 pair-covariance entries. The exact graph families, source-free tensor indexing, coupling distributions, time grid and random seed are recorded in the saved output. These are floating-point scans, not proofs or exhaustive classifications. They were stopped when no analytic closure emerged. No rerun is part of the default checker.

The actual exploratory scripts are preserved as optional [mixed-tensor](../check/mixed_response_probe.py), [update-word](../check/mixed_response_word.py) and [conditional-variance](../check/mixed_response_local.py) copies. Their loop order, random draws, thresholds and numerical calculations are unchanged; only dependency paths were made relative and an optional-use docstring was added. The [archive record](../check/mixed_response_probe.json) retains the original script hashes, the exact portability edits, and a transcription of the observed terminal counts and maximum records. The original stdout was not saved as a separate log file, so the transcription is not described as a byte-for-byte log. Preparing this archive did not rerun any scan.

Primary source comparison was targeted:

- The Lee–Yang product and all-moment input are inherited with their existing scope and provenance from the approved own-unit proofs cited at MR10–MR11. This batch differentiates that product directly; it does not assume the validity of a stronger thermal monotonicity of \(U_4\).
- C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, *Correlation Inequalities on Some Partially Ordered Sets*, Commun. Math. Phys. **22**, 89–103 (1971), [primary PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf), Proposition 1, equation (2.1), and the pair-interaction specialization in Section 3. The lattice condition and its distinction from the weaker positive-association conclusion were checked directly.
- N. Ruozzi, *The Bethe Partition Function of Log-supermodular Graphical Models*, [arXiv:1202.6035v2](https://arxiv.org/pdf/1202.6035), Theorem 3.1 and Lemma 3.2. The marginal-closure statement follows from the classical four-functions theorem, which the paper explicitly attributes. Only that closure is used in Section 7.
- A targeted search for dynamic GHS, time-dependent Lebowitz and conditional-variance correlation inequalities yielded no additional theorem adopted here. The search result for T. Shirai, *A remark on monotonicity for the Glauber dynamics on finite graphs*, Proc. Japan Acad. A **86**, 33–37 (2010), DOI 10.3792/pjaa.86.33, warns against a coupling-monotonicity shortcut for magnetization from the all-plus state. Its full proof was not adopted or independently reviewed in this batch.

The finite-field estimate is the retained route. Its missing input is a strict lower gap for the finite-pulse deficit of the original growing source, on a scale range with slow unperturbed response. The proved response-time law alone is compatible with a Gaussian static limit.
