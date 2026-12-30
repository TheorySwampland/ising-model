# Spatial field clipping and its critical response budget

Ising 3.3.9, batch 11. Author: `patch_response`. Source intake: `3f4424e14234e47fa5fc8c49252d5959a7e515cd`; published baseline: `ef5a180ba073b5acfea3b8acfe3cb65e88d3256d`.

The new result concerns an explicitly delimited class of **actual magnetic-response comparisons**. Each observation site may choose its own field threshold; the excess source is estimated using a covariance row. This gives a computable improvement over the common maximum-field comparator. The complete optimization using zero-field covariances, however, has a quantitative lower budget. For a fixed original compact source it returns exactly the linear upper bound throughout an explicitly proved small-field window. A version arbitrarily close to this equality holds for every fixed nonnegative Schwartz source, including the full Gaussian source, uniformly over all actual finite free patches retaining a fixed fraction of its original variance. Replacing the zero-field covariance by the actual positive-field covariance can improve the bound by at most a specified actual susceptibility loss.

These are bounds on a class of upper estimates. They do not assert that the actual magnetization is linear in that window. No positive fourth amplitude, bounded normalized first zero or solution of the complete conformal-limit problem is obtained.

## 1. Fields, states and the comparison class

The original state is the zero-field infinite free nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). Write

\[
 G(x-y)=\langle\sigma_x\sigma_y\rangle_c,\qquad
 m(q)=\langle\sigma_0\rangle_{\beta_c,q},\quad q\ge0.
 \tag{MW1}
\]

Here q is the coefficient of the spin in the Gibbs exponent. The inherited critical-continuity input gives \(m(0)=0\). The actual curve m is increasing and concave. We use finite pair-Ising GKS/FKG and GHS in their nonnegative-field domain, as in [real-response, Section 2](real-response.md), and the actual homogeneous comparison in [MS10.13](magnetic-scale-10.md). No covariance monotonicity under a change of couplings at positive field is used.

First take a finite ferromagnetic pair-Ising graph F, in zero field, with nonnegative source weights w, not all zero. Set

\[
 X=\sum_xw_x\sigma_x,\quad W=\sum_xw_x,\quad
 A\ge\max_xw_x>0,\quad
 G^F_{xy}=\langle\sigma_x\sigma_y\rangle_{F,0},\quad
 v=\langle X^2\rangle_{F,0}>0.
 \tag{MW2}
\]

Assume its uniform-field means satisfy \(\langle\sigma_x\rangle_{F,q}\le m(q)\) at every source site and every \(q\ge0\), where m has the preceding monotonicity and concavity properties. In applications F is an actual finite free subgraph of the original lattice, and GKS supplies this assumption. The abstract finite result also applies to any separately verified common envelope.

Let \(\Gamma^F_q(x,y)=\operatorname{Cov}_{F,q}(\sigma_x,\sigma_y)\), where q is a uniform field on **all vertices of this same graph**. Define

\[
 v_F(q)=\sum_{x,y}w_xw_y\Gamma^F_q(x,y),\qquad
 M_F(h)=\frac{d}{dh}\log\langle e^{hX}\rangle_{F,0}.
 \tag{MW3}
\]

The source field in \(M_F\) is \(hw_x\), whereas \(v_F(q)\) uses the uniform field q. In particular \(v_F(0)=v\). FKG and GHS give, entry by entry,

\[
 0\le\Gamma^F_{q_2}(x,y)\le\Gamma^F_{q_1}(x,y)
 \le G^F_{xy}\quad(0\le q_1\le q_2).
 \tag{MW4}
\]

For every source site x choose a deterministic \(s_x\in[0,A]\). The choice may depend on F and h. Put

\[
 \begin{aligned}
 U_F^0(h;s)
 &=\sum_xw_x\left[m(hs_x)
       +h\sum_yG^F_{xy}(w_y-s_x)_+\right],\\
 U_F^+(h;s)
 &=\sum_xw_x\left[m(hs_x)
       +h\sum_y\Gamma^F_{hs_x}(x,y)(w_y-s_x)_+\right],\\
 \mathcal U_F^0(h)&=\inf_sU_F^0(h;s),\qquad
 \mathcal U_F^+(h)=\inf_sU_F^+(h;s).
 \end{aligned}
 \tag{MW5}
\]

The superscript + in this notation refers to the nonnegative uniform field in the covariance, not to plus boundary conditions.

**Proposition 1: actual response and its covariance cost.** For every \(h\ge0\),

\[
 0\le M_F(h)\le\mathcal U_F^+(h)
       \le\mathcal U_F^0(h)\le\min\{hv,Wm(Ah)\},
 \tag{MW6}
\]

and

\[
 0\le\mathcal U_F^0(h)-\mathcal U_F^+(h)
   \le h\{v-v_F(Ah)\}.
 \tag{MW7}
\]

**Proof.** For a fixed observation site x, increase its entire field vector from hw to
\(hs_x\mathbf1+h(w-s_x)_+\). This is a coordinatewise increase. Integrate the actual mean at x along the nonnegative second summand. GHS bounds each covariance in this integral by its value at the starting uniform field \(hs_x\), and the starting mean is at most \(m(hs_x)\). Multiplying by \(w_x\) and summing proves the first two upper comparisons. Equation (MW4) gives the next. Taking all thresholds zero gives hv; taking all thresholds A gives \(Wm(Ah)\).

For each threshold vector the difference of the two upper estimates is exactly

\[
 h\sum_{x,y}w_x(w_y-s_x)_+
       [G^F_{xy}-\Gamma^F_{hs_x}(x,y)].
 \tag{MW8}
\]

It is nonnegative and, by \(s_x\le A\) and \((w_y-s_x)_+\le w_y\), at most \(h[v-v_F(Ah)]\). The same uniform bound survives both infima. This argument estimates actual derivatives before taking limits; it does not differentiate an ordered pressure inequality. \(\square\)

The zero-field class in (MW5) also contains the best comparison obtained by choosing, separately for each x, an arbitrary nonnegative background field bounded above by \(hs_x\), bounding its mean by \(m(hs_x)\), and estimating the remaining positive field by \(G^F\). At fixed \(s_x\), raising that background to the constant \(hs_x\) minimizes the positive excess. Thus its best residual is exactly \(h(w-s_x)_+\). Taking convex averages of these valid upper bounds cannot beat the sitewise infimum. This statement does not include other nonlinear estimates, mixed-sign backgrounds, or a threshold depending on the sampled spin configuration.

## 2. The finite optimization is explicit

Let \(\mathcal L=\{0,A\}\cup\{w_y:w_y>0\}\), with repetitions removed. Then

\[
 \mathcal U_F^0(h)
 =\sum_xw_x\min_{s\in\mathcal L}
       \left[m(hs)+h\sum_yG^F_{xy}(w_y-s)_+\right].
 \tag{MW9}
\]

Between two consecutive source levels the second summand is affine in s, whereas the first is concave. Its minimum on that interval is therefore at an endpoint. The separate choices for different x give (MW9). This finite-level restriction is proved for \(\mathcal U^0\); it is not asserted for \(\mathcal U^+\), whose covariance changes with s.

For instance, if all positive weights equal A and \(K=\{x:w_x>0\}\), write \(T_x=\sum_{y\in K}G^F_{xy}\). In this case there are only two relevant endpoints:

\[
 \mathcal U_F^0(h)
 =A\sum_{x\in K}\min\{hA T_x,m(Ah)\}.
 \tag{MW10}
\]

Spatial variation of the rows can improve the common maximum-field estimate. There is no additional interior-threshold advantage for this constant-weight source.

The old Lee–Yang lower-response argument in [MS10.11–MS10.15](magnetic-scale-10.md) can use any strictly sublinear upper value \(0<U<hv\) obtained in (MW6). If \(\delta_F=(3v^2-\langle X^4\rangle)/(2v^2)\), and \(\rho_{1,F}\) is the first zero in the source's **own** variance normalization, it gives

\[
 \delta_F\ge\frac{3(vh-U)}{v h^2 U},\qquad
 \rho_{1,F}^2\le\frac{v h^2 U}{vh-U}.
 \tag{MW11}
\]

These two Lee–Yang implications are inherited, not a new zero theorem. The new finite input is the spatially optimized actual upper estimate and the budget for it below. A numerical value substituted for m or a covariance must be a proved bound in the needed direction.

## 3. An exact lower budget for the entire zero-field class

For a finite source support K set

\[
 T_F=\max_{x\in K}\sum_{y\in K}G^F_{xy},\qquad
 \kappa_F=\frac{v}{A W T_F}\in(0,1].
 \tag{MW12}
\]

**Proposition 2.** At every \(h\ge0\),

\[
 \boxed{\quad
 \min\{hv,\kappa_F Wm(Ah)\}
 \le\mathcal U_F^0(h)
 \le\min\{hv,Wm(Ah)\}.
 \quad}
 \tag{MW13}
\]

In particular, if \(h>0\) and

\[
 \frac{m(Ah)}{Ah}\ge T_F,
 \quad\hbox{then}\quad \mathcal U_F^0(h)=hv.
 \tag{MW14}
\]

**Proof.** Put \(Q_s=\sum_xw_xs_x\) and
\(R_s=\sum_{x,y}w_xG^F_{xy}\min(w_y,s_x)\). Then

\[
 U_F^0(h;s)=I_s+h(v-R_s),\qquad
 I_s=\sum_xw_xm(hs_x)\ge\frac{m(Ah)}A Q_s,
 \quad R_s\le T_F Q_s.
 \tag{MW15}
\]

The bound for \(I_s\) is precisely concavity and \(m(0)=0\). Also \(0\le R_s\le v\). For \(Q_s\le v/T_F\), minimize the affine lower bound
\(hv+Q_s[m(Ah)/A-hT_F]\) on that interval. For \(Q_s\ge v/T_F\), the intercept alone is at least \(v m(Ah)/(A T_F)\). The two cases give (MW13); (MW14) follows using the threshold-zero upper bound. \(\square\)

Thus the optimization cannot turn an arbitrarily large homogeneous comparator into a small nonlinear-response certificate when \(\kappa_F\) stays bounded below. The conclusion concerns this comparison class, not the value of \(M_F\), and it permits improvements of constants when the two terms in (MW13) are comparable.

## 4. Original compact probes and all genuine retained patches

Fix nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\). For every sufficiently large real N define

\[
 w_N(x)=f(x/N),\quad A_N=\max_xw_N(x),\quad
 W_N=\sum_xw_N(x),\quad
 V_N=\sum_{x,y}w_N(x)w_N(y)G(x-y),\quad
 \chi_N=\sum_{|z|_\infty\le\lfloor N\rfloor}G(z).
 \tag{MW16}
\]

Here \(V_N\) belongs to the original infinite free state. A finite patch S means its actual induced nearest-neighbor graph at \(\beta_c\), with ordinary free boundary and restricted weights \(w_N\mathbf1_S\). Its own variance is \(v_{S,N}\). The discussion also applies to the full original law, denoted by S=\(\infty\), with \(v_{\infty,N}=V_N\).

Let \(K_N=\{w_N>0\}\) and

\[
 T_N=\max_{x\in K_N}\sum_{y\in K_N}G(x-y),\qquad
 \kappa_N=\frac{V_N}{A_NW_NT_N}.
 \tag{MW17}
\]

The established original-source comparisons give

\[
 A_N\asymp_f1,\quad W_N\asymp_fN^3,\quad
 V_N\asymp_fN^3\chi_N,\quad T_N\le C_f\chi_N,
 \qquad\kappa_N\ge c_f>0.
 \tag{MW18}
\]

The last row bound follows because \(K_N\) lies in a fixed multiple of \(\Lambda_N\), and from fixed-ratio susceptibility comparison. An elementary proof sufficient for both (MW18) and the Schwartz extension is given in Section 5.

For every S, use the common cap \(A_N\) in (MW5). Zero-field GKS gives \(G^S\le G\), so the proof of (MW15), now using \(T_N\), yields the uniform comparison

\[
 \mathcal U_{S,N}^0(h)
 \ge v_{S,N}\min\left\{h,\frac{m(A_Nh)}{A_NT_N}\right\}.
 \tag{MW19}
\]

This holds for every nonzero patch, without a retention assumption. If \(v_{S,N}\ge\eta V_N\), it implies

\[
 \mathcal U_{S,N}^0(h)
 \ge\eta\min\{hV_N,\kappa_NW_Nm(A_Nh)\}.
 \tag{MW20}
\]

For the full law, (MW13) with the original finite covariance submatrix is valid as well. The proof of the actual upper bound is obtained in enclosing free graphs and passed to the original state with the source fixed. Uniform-field covariances in \(\mathcal U^+\) pass by the same fixed-source limit. This does not identify \(\Gamma^S_q\) with the infinite covariance at q or order those two positive-field covariances by changing the graph.

The original small-field lower estimate

\[
 m(q)\ge c_0 q^{1/3}\qquad(0<q\le q_0)
 \tag{MW21}
\]

then proves a concrete window: there are \(a_f>0\) and \(N_f\) such that, simultaneously for all real \(N\ge N_f\), all such S and

\[
 0\le h\le a_f\chi_N^{-3/2},
 \qquad \mathcal U_{S,N}^0(h)=h v_{S,N}.
 \tag{MW22}
\]

Indeed, (MW21) gives \(m(A_Nh)/(A_Nh)\ge c_0(A_Nh)^{-2/3}\). Choose \(a_f\) so this exceeds the upper bound for \(T_N\); \(A_Nh\le q_0\) follows for large N from \(\chi_N\to\infty\). This proves (MW22) including h=0 by continuity.

Equation (MW21) is classical. Its present source is Duminil-Copin–Tassion, [arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050v3), Proposition 2.3 and Section 2.6. Only a small-positive-field lower bound is used. The actual source read and the printed large-field/coefficient issues are recorded in the [handoff](../msg/magnetic-window.md). The earlier [336 MC14–MC16](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch16-magnetic-crossover-boundary.md) already used this lower bound to obstruct the homogeneous comparator. The new statement (MW22) applies to the full site-dependent clipping optimization on the original source and its actual free patches.

If \(t=h\sqrt{V_N}\) is the original variance-normalized probe parameter, the window width is

\[
 a_f\sqrt{V_N}\chi_N^{-3/2}
 \asymp_f\frac{N^{3/2}}{\chi_N}.
 \tag{MW23}
\]

This is a proved window for the comparison, not a new upper modulus for m. Its width need not remain bounded below.

## 5. Nonnegative Schwartz probes and a uniform tail budget

This section removes compact support. It requires no susceptibility exponent, reflection estimate or vacuum-current domain theorem.

For an integer \(r\ge1\), put \(Q=\Lambda_r\) and
\(a_r(z)=|Q\cap(Q+z)|/|Q|\). Then \(a_r\ge1/8\) on \(\Lambda_r\), vanishes outside \(\Lambda_{2r}\), and is at most one. By stationarity and Cauchy–Schwarz,

\[
 \sum_z a_r(z)G(x-z)
 =\frac1{|Q|}\left\langle
       \sum_{u\in Q}\sigma_u\sum_{v\in Q+x}\sigma_v
   \right\rangle_c
 \le\sum_z a_r(z)G(z)\le\chi_{2r}.
 \tag{MW24}
\]

Consequently

\[
 \sup_x\sum_{y\in\Lambda_r}G(x-y)\le8\chi_{2r},
 \qquad
 \chi_R\le C(1+R/r)^3\chi_r\quad(R\ge r\ge1).
 \tag{MW25}
\]

For the second assertion cover the larger cube by \(O((1+R/r)^3)\) translates of \(\Lambda_{\lfloor r/2\rfloor}\) and apply the first assertion. For r=1 use \(G(z)\le G(0)=1\). Floors alter only the numerical constant. This proves the fixed-ratio comparison used above.

Now let f be any fixed nonzero nonnegative Schwartz function, with \(w_N,A_N,W_N,V_N\) as in (MW16), and \(n=\lfloor N\rfloor\), \(N\ge2\). For each p>3, Schwartz decay and dyadic annuli give

\[
 \begin{aligned}
 \sup_x\sum_yG(x-y)w_N(y)&\le C_f\chi_N,\\
 \tau_K(N):=\sup_x\sum_{|y|_\infty>Kn}G(x-y)w_N(y)
       &\le C_{f,p}K^{3-p}\chi_N\quad(K\ge2).
 \end{aligned}
 \tag{MW26}
\]

To verify the second estimate, on the annulus with radii \(2^jKn,2^{j+1}Kn\), the weight is at most \(C_{f,p}(2^jK)^{-p}\), because \(N/n\le2\). Equations (MW25) bound its unweighted row sum, uniformly in x, by \(C(2^jK)^3\chi_N\). The resulting geometric series converges for p>3. The first assertion follows by adding the core cube.

Also \(W_N\asymp_fN^3\), \(A_N\asymp_f1\), and

\[
 c_fN^3\chi_N\le V_N\le C_fN^3\chi_N.
 \tag{MW27}
\]

The upper bound follows from (MW26). For the lower bound choose a fixed cube on which f is at least a positive constant. For every displacement in a smaller cube of radius \(c_fN\), at least \(c'_fN^3\) ordered source pairs lie inside that plateau. Positivity gives \(V_N\ge c''_fN^3\chi_{c_fN}\), and (MW25) compares this to \(\chi_N\). This proof treats all sufficiently large real N.

Fix \(\eta\in(0,1]\) and \(\epsilon\in(0,1)\). By (MW26)–(MW27), choose a single K, depending only on f, \(\eta\) and \(\epsilon\), such that

\[
 W_N\tau_K(N)\le\epsilon\eta V_N
 \quad\hbox{for every sufficiently large real }N.
 \tag{MW28}
\]

Let
\(T_{K,N}=\sup_x\sum_{y\in\Lambda_{Kn}}G(x-y)\le C_K\chi_N\).
For any actual finite free patch S, and any thresholds in \([0,A_N]\), the removed linear covariance satisfies

\[
 R_s^S=\sum_{x,y\in S}w_N(x)G^S_{xy}\min(w_N(y),s_x)
 \le T_{K,N}Q_s+\epsilon\eta V_N.
 \tag{MW29}
\]

Indeed, inside the core use \(\min(w_N(y),s_x)\le s_x\) and zero-field \(G^S\le G\). Outside use \(\min(w_N(y),s_x)\le w_N(y)\), (MW28), and \(\sum_{x\in S}w_N(x)\le W_N\). This proof also works for the full original law.

Repeating the two cases in (MW15) with \(v\) replaced by \(v_{S,N}-\epsilon\eta V_N\) proves, whenever \(v_{S,N}\ge\eta V_N\),

\[
 \mathcal U_{S,N}^0(h)
 \ge(1-\epsilon)v_{S,N}
       \min\left\{h,\frac{m(A_Nh)}{A_NT_{K,N}}\right\}.
 \tag{MW30}
\]

The full-law infimum over countably many thresholds is legitimate: each upper summand is dominated by \(w_N(x)[1+hW_N]\), and the source is absolutely summable at fixed N. For the response comparison, first fix N and truncate the source in finite outer free graphs. The deterministic omitted source norm tends to zero; bounded tilted expectations converge. Uniform-field comparison covariances are passed at each fixed field. Absolute summability then permits the source sums above. No growing-source limit precedes these fixed-source passages.

Combining (MW30) with (MW21) gives the Schwartz counterpart of (MW22): for some \(a_{f,\eta,\epsilon}>0\), uniformly in every retained finite patch and in the full law,

\[
 0\le h\le a_{f,\eta,\epsilon}\chi_N^{-3/2}
 \quad\Longrightarrow\quad
 (1-\epsilon)h v_{S,N}
 \le\mathcal U_{S,N}^0(h)\le h v_{S,N}.
 \tag{MW31}
\]

The constants are independent of S and N. In particular this includes the exact full Gaussian profile \(f(x)=e^{-|x|^2/2}\); it does not replace that profile by an N-dependent compact cutoff.

## 6. What remains necessary at a fixed normalized field

Suppose some fixed \(t_0>0\), \(\eta>0\), and \(\gamma\in(0,1)\) allow the clipping class to prove, on a set of sufficiently large real scales,

\[
 h_N=\frac{t_0}{\sqrt{V_N}},\qquad
 v_{S_N,N}\ge\eta V_N,\qquad
 \mathcal U_{S_N,N}^0(h_N)\le\gamma h_N v_{S_N,N}.
 \tag{MW32}
\]

For compact probes use (MW19). For Schwartz probes choose \(\epsilon=(1-\gamma)/2\) in (MW30), so that \(1-\epsilon>\gamma\). In either case the h branch of the minimum is impossible, and therefore

\[
 m(A_Nh_N)\le C_{f,\eta,\gamma}h_N\chi_N.
 \tag{MW33}
\]

For large N the field tends to zero. Equations (MW21), (MW27) and \(A_N\asymp_f1\) imply

\[
 \boxed{\qquad \chi_N\ge c_{f,\eta,\gamma,t_0}N^{3/2}
 \quad\hbox{at every scale where (MW32) holds.}\qquad}
 \tag{MW34}
\]

Explicitly, (MW33) first gives \(\chi_N\ge c h_N^{-2/3}=c t_0^{-2/3}V_N^{1/3}\). Cubing and using \(V_N\ge c_fN^3\chi_N\) gives (MW34). The root target \(\mathcal U^0\le(\eta/2)h_NV_N\) is covered by \(\gamma=1/2\). An eventual certificate on all real scales would require this susceptibility lower bound on all those scales; a limsup or a positive-density scale set does not supply it.

The \(N^{3/2}\) necessary exponent for the homogeneous comparator was already established in 336 MC14–MC16. The new content of (MW34) is its stability under the specified spatial optimization and under full Schwartz tails and genuine retained patches. No sequence violating (MW34) is asserted to exist for the original model, and (MW34) is not a sufficient amplitude input.

## 7. A genuine covariance improvement has its own cost

Inside the compact-source window (MW22), the positive-field version in (MW7) gives

\[
 \mathcal U_{S,N}^+(h)\ge h\,v_{S,N}(A_Nh).
 \tag{MW35}
\]

Inside the Schwartz window (MW31), it gives

\[
 \mathcal U_{S,N}^+(h)
 \ge h\{v_{S,N}(A_Nh)-\epsilon v_{S,N}\}.
 \tag{MW36}
\]

Thus a value \(\mathcal U^+\le\gamma h v_{S,N}\) in that window requires the actual uniform-field source variance to lose at least the fraction \(1-\epsilon-\gamma\); take \(\epsilon=0\) in the compact case. Equations (MW7)–(MW8) quantify the possible gain at every field, including outside this window.

This identifies a concrete remaining spatial quantity, with its field and graph fixed. An estimate of \(\Gamma^S_{A_Nh}\) must concern that actual free patch. Replacing it by the infinite positive-field covariance through an unproved coupling order would invalidate the comparison. A variance loss under a uniform field by itself is only a necessary budget here; it is not identified with the nonlinear response to the finite source tilt and is not alone a sufficient fourth-amplitude certificate.

## 8. Source decisions and continuation

The two new peer manuscripts and the entire paired 332 review were read at the pinned intake. Their byte identities, exact read scopes and primary-source checks are in [the handoff](../msg/magnetic-window.md). The 332 construction demonstrates that a common continuous, concave, analytic/Stieltjes envelope, completely flat source responses and divergent row bubbles can coexist with Gaussian normalization on changing finite Curie–Weiss block graphs. Its actual finite construction is respected, and is not treated as a counterexample on the fixed original lattice. It is a reason to test spatial information, not a premise of the present proof.

The 336 variance-defined magnetic radius calls an earlier original-current theorem for its upper radius bound. That ancestor was not re-audited or adopted here. Equations (MW24)–(MW31) use the actual stationary covariance and an explicit tail budget instead. The prior local plus-boundary method in [real-response](real-response.md) and [finite-response-certificate](finite-response-certificate.md) remains a different comparison class; (MW13) does not bound all such boundary methods.

No new numerical experiment or repetition of an old probe was needed. The useful next input is either an original quantitative magnetic upper bound at a variance-normalized field, a spatial response estimate outside the specified clipping class, or an independently controlled positive-field covariance reduction that makes (MW5) strictly small. Pure-power normalization, full real-mesh field and Schwartz mixed-moment convergence, a non-Gaussian amplitude, OS/clustering and full Möbius covariance remain open.
