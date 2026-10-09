# Unicycle source reduction and actual posterior budgets

2026-10-09 UTC. Unit Ising 3.3.5. Development cache 30; adoption pending. Author: scale_review24 (/root/scale_review24). Author-side contribution: tree28_median_audit (/root/scale_review24/tree28_median_audit) supplied the bridge reduction for every quartet, including repetitions, and the exact nonnegative difference proving the zero-field deletion comparison in Section 7. These are author contributions, not independent review. Root directed the cyclic follow-up and required preservation of the original source, rates, variance and observation experiment; root authored the directly adopted TP theorem.

The original three-dimensional non-Gaussian conformal full scaling-limit problem remains OPEN. This manuscript proves an actual-output fourth-square budget on any finite ferromagnetic unicycle with arbitrary hanging trees, provided observations occupy at most three cycle-root components. The constant is independent of cycle length and closing strength. A separate zero-field initial-tensor comparison holds without this observation restriction. A four-root example obstructs an exact binary latent-tree representation; it is not a counterexample to the actual budget.

## 1. Original finite model and the result

Let \(\mathsf H\) be a finite connected simple graph with exactly one cycle \(C\), of length \(m\ge3\), with finite ferromagnetic couplings and zero initial fields. Write
\[
 r_e=\tanh J_e\in[0,1),\qquad
 \lambda=\prod_{e\in C}r_e<1,\qquad
 G_{\mathsf H}(x,y)=E_{\mathsf H,0}[\sigma_x\sigma_y].
 \tag{UR1}
\]
After removing the cycle edges, let \(T_v\) be the rooted tree containing the cycle vertex \(v\). The sets \(T_v\), \(v\in C\), partition the physical vertices.

Fix finite deterministic coefficients \(w_x,q_x\ge0\). For the entire original graph set
\[
 X_w=\sum_xw_x\sigma_x,\quad
 F_x=E_0[X_w\sigma_x],\quad V_w=E_0X_w^2,\qquad
 q_xF_x\le w_x\quad\hbox{for every }x.
 \tag{UR2}
\]
All expectations with subscript zero use the zero-field prior. Let \(O=\{x:q_x>0\}\), and use exactly one coordinate per observed physical spin:
\[
 s_x=\sqrt{q_x}\sigma_x,\qquad
 Y_x(u)=\sqrt u\,s_x+Z_x,\qquad u\ge0,\quad x\in O,
 \tag{UR3}
\]
where the noises are independent standard Gaussians, independent of the spins. Its actual posterior fields are \(h_x=\sqrt{u q_x}\,Y_x(u)\) on \(O\), and zero elsewhere. Zero-rate noise coordinates may equivalently be kept.

For every deterministic \(0\le a\le w\), define
\[
 \begin{split}
 \mathcal T_{\mathsf H,q}(h;a)
   &=\sum_{i,j,k}q_iq_jq_k
      |\kappa_{4,\mathsf H,h}(X_a,\sigma_i,\sigma_j,\sigma_k)|^2,\\
 J_{3,\mathsf H}(w,q)
   &=\frac{\mathcal T_{\mathsf H,q}(0;w)}{6V_w},\\
 \mathcal Q_{4,\mathsf H}(a;u\mid w,q)
   &=\frac{E\,\mathcal T_{\mathsf H,q}(h(Y(u));a)}{6V_w}
       \quad(V_w>0).
 \end{split}
 \tag{UR4}
\]
The sum includes every ordered triple and every repeated occurrence. Changing \(a\) changes only the source observable. It does not change the prior, rates or output law.

The set of active cycle roots is
\[
 \mathcal A=\{v\in C:T_v\cap O\ne\varnothing\}.
 \tag{UR5}
\]

**Actual-budget theorem.** If \(|\mathcal A|\le3\), then for every finite \(u\ge0\) and every deterministic \(0\le a\le w\),
\[
 \boxed{\quad
 E\,\mathcal T_{\mathsf H,q}(h(Y(u));a)
 \le (1+6\sqrt u)^2\mathcal T_{\mathsf H,q}(0;w).
 \quad}
 \tag{UR6}
\]
For \(V_w>0\), division by the original \(6V_w\) gives
\(\mathcal Q_{4,\mathsf H}(a;u\mid w,q)
 \le(1+6\sqrt u)^2J_{3,\mathsf H}(w,q)\).
No spectral restriction is required for UR6. It is uniform in the cycle length, all finite couplings, the number and shape of hanging trees, the weights, and the adapted rates.

If any cycle edge has \(r_e=0\), deleting that edge already gives the identical tree law, and UR6 holds for every observation set, without the restriction \(|\mathcal A|\le3\). Zero bridge couplings are allowed throughout. An empty observation set gives a zero tensor directly.

**Initial comparison without an observation restriction.** For any cycle edge \(e_*\), let \(\mathsf T=\mathsf H\setminus\{e_*\}\), retaining all physical vertices and the same remaining couplings. For every four physical occurrences, including repetitions,
\[
 0\le-\kappa_{4,\mathsf T,0}(\sigma_{v_1},\ldots,\sigma_{v_4})
 \le-\kappa_{4,\mathsf H,0}(\sigma_{v_1},\ldots,\sigma_{v_4}).
 \tag{UR7}
\]
The corresponding source tensor satisfies
\(\mathcal T_{\mathsf T,q}(0;w)\le
  \mathcal T_{\mathsf H,q}(0;w)\)
for all nonnegative \(w,q\), without adaptation. This is an unnormalized, zero-field comparison between different priors.

## 2. The precise tree input

The directly adopted theorem is TP5 in the frozen manuscript [tree-path-source-payment.md](tree-path-source-payment.md). On a finite zero-field ferromagnetic tree, including zero couplings, suppose a nonnegative source \(W\) and rates \(Q\) satisfy
\[
 Q_i\,E_0[X_W\sigma_i]\le W_i.
\]
For every deterministic subordinate source \(0\le A'\le W\), it proves
\[
 E\,\mathcal T_{\mathsf T,Q}(h(Y(u));A')
 \le(1+6\sqrt u)^2\mathcal T_{\mathsf T,Q}(0;W).
 \tag{UR8}
\]
This is the complete actual-output tensor, not a bound on a selected entry or on an initial derivative. TP5 is unnormalized and includes \(W=0\), zero rates, repeated labels and every finite \(u\). Adaptation of \(A'\) itself is not assumed.

Sections 3–5 construct an exact tree experiment to which UR8 applies. The construction preserves the physical observation law and the one-source mixed cumulants. It does not assert that a unicycle has the tree path identities in TP.

## 3. A positive linear conditional-source map

Suppose first that \(1\le|\mathcal A|\le3\), and retain the complete rooted trees
\[
 R=\bigcup_{v\in\mathcal A}T_v.
 \tag{UR9}
\]
In particular all observations lie in \(R\). Every eliminated vertex has rate zero.

For \(x\in T_v\), put
\[
 d_{xv}=\prod_{e\in[x,v]}r_e,\qquad d_{vv}=1.
\]
At zero field the conditional law of the hanging tree given \(\sigma_v\) gives
\[
 E[\sigma_x\mid\sigma_v]=d_{xv}\sigma_v,\qquad
 b_v(a)=\sum_{x\in T_v}a_xd_{xv}\ge0.
 \tag{UR10}
\]
This follows directly from the fair-root tree law with edge factors
\((1+r_e\sigma_y\sigma_z)/2\). Summing an unobserved hanging tree gives a constant independent of its root spin. Thus an inactive \(T_v\) contributes the source \(b_v(a)\sigma_v\), while the sources and all spins in active \(T_v\)'s are retained.

For two or more active roots, partition the cycle into arcs between consecutive active roots \(u,v\). The internal vertices of each such arc are unobserved. If its edge product is \(R_{uv}\), summing its internal spins gives, up to a positive spin-independent factor,
\[
 1+R_{uv}\sigma_u\sigma_v,\qquad
 J_{uv}^{\rm arc}=\operatorname{arctanh}R_{uv}.
 \tag{UR11}
\]
The arc has at least one edge, so \(R_{uv}<1\) and this effective coupling is finite. The formula follows by multiplying the edge transition kernels, whose binary regression slopes multiply.

For an internal vertex \(x\) of this arc, let \(L_x\) and \(R_x\) be the edge products from \(u\) to \(x\) and from \(x\) to \(v\), respectively. Summing the two subpaths gives
\[
 E[\sigma_x\mid\sigma_u=\varepsilon,\sigma_v=\eta]
 =\frac{L_x\varepsilon+R_x\eta}{1+L_xR_x\varepsilon\eta}
 =\alpha_x\varepsilon+\beta_x\eta,
 \tag{UR12}
\]
where
\[
 \alpha_x=\frac{L_x(1-R_x^2)}{1-L_x^2R_x^2},\qquad
 \beta_x=\frac{R_x(1-L_x^2)}{1-L_x^2R_x^2}.
 \tag{UR13}
\]
The denominator is positive. In particular
\[
 \alpha_x,\beta_x\ge0,\qquad
 \alpha_x+\beta_x=\frac{L_x+R_x}{1+L_xR_x}\le1.
 \tag{UR14}
\]
These formulas include zero products without division by a correlation. Other retained spins do not alter this conditional law once the two endpoint spins have been specified.

It follows that an original vertex \(y\in T_x\) at an inactive cycle root \(x\) contributes the coefficient vector
\[
 a_y d_{yx}(\alpha_x e_u+\beta_x e_v)
 \tag{UR15}
\]
to the two retained endpoint roots. For \(y\in R\), its contribution is simply \(a_y e_y\). Here \(e_y\) denotes the coefficient vector of the physical spin \(\sigma_y\). Summing these contributions defines a linear map \(P\), independent of the source coefficients, observation strength and output, with nonnegative entries. It is the identity on coefficient vectors supported in \(R\). Each eliminated column has sum at most one.

If there is exactly one active root \(u\), the retained graph is \(T_u\). For an inactive cycle root \(x\), let \(L_x,R_x\) be the products on the two cycle paths from \(u\) to \(x\). Then
\[
 g_{xu}=E_0[\sigma_x\sigma_u]
       =\frac{L_x+R_x}{1+L_xR_x},\qquad
 E[\sigma_x\mid\sigma_u]=g_{xu}\sigma_u,\qquad 0\le g_{xu}\le1.
 \tag{UR16}
\]
The two-path formula follows by summing the cycle edge factors; the binary conditional-mean identity also follows from global spin-flip symmetry. The entire eliminated part has a partition sum independent of \(\sigma_u\), so the retained law is precisely the zero-field law on \(T_u\). In this case define the column of \(P\) for \(y\in T_x\), \(x\ne u\), as \(d_{yx}g_{xu}e_u\). This has the same positivity and identity properties. No self-edge is introduced.

If there are exactly two active roots \(u,v\), their two cycle arcs have products \(R_1,R_2<1\). The two resulting factors combine into a single finite ferromagnetic edge:
\[
 J^{\rm eff}=\operatorname{arctanh}R_1+
            \operatorname{arctanh}R_2,\qquad
 \tanh J^{\rm eff}=\frac{R_1+R_2}{1+R_1R_2}<1.
 \tag{UR17}
\]
Together with the retained hanging trees this is a tree. The source map from UR15 already gives the conditional expectation of every original linear source on its retained spins.

## 4. Three roots: an exact binary latent star

With three active roots labeled \(1,2,3\), arc elimination gives a triangle. Let its three edge transmissions be \(p\) on \(12\), \(s\) on \(23\), and \(t\) on \(31\). They lie in \([0,1)\). If any transmission is zero, delete that zero edge and keep the other two, including any remaining zero coupling. This is already an exact tree law.

Suppose now \(p,s,t>0\). Its three pair correlations are
\[
 g_{12}=\frac{p+st}{1+pst},\qquad
 g_{23}=\frac{s+pt}{1+pst},\qquad
 g_{31}=\frac{t+ps}{1+pst}.
 \tag{UR18}
\]
Define
\[
 \eta_1=\sqrt{\frac{g_{12}g_{31}}{g_{23}}},\qquad
 \eta_2=\sqrt{\frac{g_{12}g_{23}}{g_{31}}},\qquad
 \eta_3=\sqrt{\frac{g_{31}g_{23}}{g_{12}}}.
 \tag{UR19}
\]
All denominators in this nonzero case are positive. Direct expansion gives
\[
 g_{23}-g_{12}g_{31}
 =\frac{s(1-p^2)(1-t^2)}{(1+pst)^2}>0
 \tag{UR20}
\]
and the two cyclic versions. Therefore \(0<\eta_i<1\); every new coupling \(\operatorname{arctanh}\eta_i\) is finite and nonnegative.

Add one fair binary root \(z\) and join it to the three physical roots by these transmissions. Its root marginal is
\[
 \begin{split}
 \mu_{\rm star}(\sigma_1,\sigma_2,\sigma_3)
 &=\frac1{16}\sum_{\zeta=\pm1}
      \prod_{i=1}^3(1+\eta_i\zeta\sigma_i)\\
 &=\frac18\bigl(1+g_{12}\sigma_1\sigma_2
                 +g_{23}\sigma_2\sigma_3
                 +g_{31}\sigma_3\sigma_1\bigr).
 \end{split}
 \tag{UR21}
\]
This equals the triangle law: global spin-flip symmetry makes all odd Fourier coefficients zero, and a law on three binary spins is determined by its constant and three even pair coefficients. Multiplying both sides by the same conditional laws of the retained hanging trees proves equality of the entire retained physical marginal, not just its covariance.

Give the auxiliary center exactly
\[
 q_z=0,\qquad (Pa)_z=(Pw)_z=0.
 \tag{UR22}
\]
It is not a new observation coordinate or a replacement for a physical spin. Its posterior mean need not vanish; zero observation and source coefficients do not assert that it does. Extending \(P\) by a zero center row leaves its positivity and identity-on-\(R\) properties unchanged.

We have now obtained a finite zero-field ferromagnetic tree \(\widehat{\mathsf T}\) for every nonempty \(|\mathcal A|\le3\), with the exact retained physical prior. None of these constructions invokes a limit of infinite couplings.

## 5. Original law, source payment and original variance

Let \(W=Pw\), \(A'=Pa\). In all the cases just proved,
\[
 \begin{gathered}
 (\sigma_i)_{i\in R}\ \hbox{has the same law under }
      \mathsf H\hbox{ and }\widehat{\mathsf T},\\
 E_{\mathsf H,0}[X_a\mid(\sigma_i)_{i\in R}]
       =X_{Pa},\qquad
 0\le Pa\le Pw,\qquad
 W_i\ge w_i\quad(i\in R).
 \end{gathered}
 \tag{UR23}
\]
The conditional-mean identity follows by first conditioning the inactive hanging trees on their roots and then using UR12 or UR16. It holds for arbitrary deterministic real \(a\); its order consequences use \(0\le a\le w\).

The likelihood of the original observations depends only on the retained spins. Consequently their tilt leaves the conditional law of eliminated spins given the retained ones unchanged. Equivalently, couple the retained physical spins identically under both priors and then use the same Gaussian noises. The resulting \(Y(u)\) has exactly the same law in the two experiments. Under every finite field supported in \(R\),
\[
 \kappa_{4,\mathsf H,h}(X_a,\sigma_i,\sigma_j,\sigma_k)
 =\kappa_{4,\widehat{\mathsf T},h}
       (X_{Pa},\sigma_i,\sigma_j,\sigma_k),
 \qquad i,j,k\in R.
 \tag{UR24}
\]
Indeed every moment containing one occurrence of \(X_a\) and any product of retained spins agrees after conditional expectation. The cumulant polynomial is linear in this one source occurrence. Repeated observed indices cause no change. No such identity is asserted for fields applied to eliminated vertices.

For every retained physical vertex \(i\),
\[
 \widehat G(i,j)=G_{\mathsf H}(i,j)\quad(i,j\in R),\qquad
 \widehat F_i(W)
  =E_{\widehat{\mathsf T},0}[X_W\sigma_i]
  =E_{\mathsf H,0}[X_w\sigma_i]=F_i.
 \tag{UR25}
\]
Retain the original rates on \(R\), and give the possible latent center rate zero. The original adaptation now pays for the transformed source:
\[
 q_i\widehat F_i(W)=q_iF_i\le w_i\le W_i
       \quad(i\in R),\qquad
 q_z\widehat F_z(W)=0\le W_z=0.
 \tag{UR26}
\]
There is no assumption \(q_i\widehat F_i(Pa)\le(Pa)_i\).

Only indices in \(O\subset R\) contribute to the original ordered tensor. The same is true on the transformed tree. Hence UR24 yields the exact identities
\[
 \begin{split}
 \mathcal T_{\mathsf H,q}(0;w)
   &=\mathcal T_{\widehat{\mathsf T},q}(0;W),\\
 E_{\mathsf H}\mathcal T_{\mathsf H,q}(h(Y(u));a)
   &=E_{\widehat{\mathsf T}}
       \mathcal T_{\widehat{\mathsf T},q}(h(Y(u));Pa).
 \end{split}
 \tag{UR27}
\]
The second equality uses the actual identical output law, not equality at independently sampled external fields. Apply UR8 using UR26 and \(0\le Pa\le W\). Together with UR27 this proves UR6.

The transformed source variance is generally different:
\[
 \widehat V_W
 =E_{\mathsf H,0}
      \bigl(E_{\mathsf H,0}[X_w\mid\sigma_R]\bigr)^2
 \le V_w.
 \tag{UR28}
\]
It may be zero while \(V_w>0\). We never use \(\widehat V_W\) as the normalization of the claimed original quantity. The proof first transfers the unnormalized theorem and then divides both sides by the original \(6V_w\). If \(W=0\), UR8 and UR27 give zero actual tensor directly. If \(V_w=0\), finite zero-field nonnegative-source correlations give \(V_w\ge\sum_xw_x^2\), so \(w=0\); the unnormalized statement remains the relevant one.

The zero-cycle-edge case follows by deleting an edge with zero coupling, which changes neither the prior nor any source, observation, covariance or variance. If \(O\) is empty, all weighted tensors are zero and no reduction is needed. These observations complete all degenerate cases of UR6.

## 6. Fixed terminal strength, moving sources and response

The following corollaries retain the additional response assumptions \(\rho\le1\) and strength below one. The tensor theorem UR6 has neither restriction. Work on the positive-rate observation set \(O\), and define the original quantities
\[
 A_{ij}=\sqrt{q_iq_j}\,G_{\mathsf H}(i,j),\qquad
 f_i=\sqrt{q_i}F_i,\qquad
 \rho=\|A\|_{\rm op}\le1,\qquad
 b_T=(I+TA)^{-1}f,\quad0<T<1.
 \tag{UR29}
\]
UR25 makes \(A,f,\rho,b_T\) identical in the reduced experiment. Zero-rate added or retained coordinates only add zero rows to these data.

Since \(G_{\mathsf H}\) is entrywise nonnegative, adaptation gives \(Af\le f\). The grouped Neumann series
\[
 b_T=\sum_{k\ge0}T^{2k}A^{2k}(f-TAf)\ge0
\]
converges for \(T\rho<1\), and \(f-b_T=TAb_T\ge0\). Therefore the deterministic original PM source
\[
 \begin{gathered}
 a_x(T,u)=w_x-(T-u)\sqrt{q_x}(b_T)_x
       \quad(x\in O),\qquad
 a_x(T,u)=w_x\quad(x\notin O),\\
 (1-T+u)w_x\le a_x(T,u)\le w_x,\qquad0\le u\le T
 \end{gathered}
 \tag{UR30}
\]
is allowed in UR6. Here nonnegative correlations can be seen directly from the zero-field edge expansion; no mixed-field comparison on a cycle is being assumed.

Because \(P\) is the identity on sources supported in \(R\), the effective source itself is preserved:
\[
 P a(T,u)=W-(T-u)\sum_{i\in O}(b_T)_i\sqrt{q_i}\,e_i .
 \tag{UR31}
\]
This is exactly the reduced tree's PM effective source, not a newly calibrated source or a changed observation experiment.

For explicit pathwise meaning, construct the same Brownian record
\(H_u=u s+B_u\) from the coupled observed spins and common Brownian noise. The complete observed paths have the same law under the original and reduced priors. The endpoint is sufficient in both finite experiments. The source conditional means therefore agree as processes, and in particular
\[
 \begin{split}
 M_T&=E[X_w\mid H_v:0\le v\le T],\\
 N_{\mathsf H}(T)
   &=E|M_T-b_T\cdot H_T|^2
     =N_{\widehat{\mathsf T},W}(T).
 \end{split}
 \tag{UR32}
\]
The same argument applies to each deterministic source in UR31 at its time \(u\). Thus the fixed-terminal martingale and its moving-source posterior covariances in PM7–PM9 refer to the same actual experiment after reduction.

With the unchanged original denominator, UR6 gives
\[
 \mathcal Q^{\rm eff}_{4,\mathsf H}(T,u)
 :=\frac{E\,\mathcal T_{\mathsf H,q}(h(Y(u));a(T,u))}{6V_w}
 \le(1+6\sqrt u)^2J_{3,\mathsf H}.
 \tag{UR33}
\]
Its normalized time integral satisfies
\[
 \begin{split}
 \overline{\mathcal Q}_{4,\mathsf H}(T)
 &:=\frac3{T^3}\int_0^T
      u^2\mathcal Q^{\rm eff}_{4,\mathsf H}(T,u)\,du\\
 &\le\left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,\mathsf H}.
 \end{split}
 \tag{UR34}
\]
The coefficients follow by integrating \(u^2(1+12\sqrt u+36u)\). The source changes deterministically with \(u\); the original prior, rates and Brownian observation law stay fixed.

Finally the frozen tree conversions TP29 and TP30 give, respectively,
\[
 \boxed{\begin{aligned}
 \frac{N_{\mathsf H}(T)}{T^3V_w}
 &\le\frac{e^{T^2/2}}{(1-T)^2}
       \left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,\mathsf H},
       &&0<T<1,\\
 \frac{N_{\mathsf H}(t)}{t^3V_w}
 &\le\frac{(1+6\sqrt t)^2}{(1-t)^3}J_{3,\mathsf H},
       &&0<t<1.
 \end{aligned}}
 \tag{UR35}
\]
To check the variance explicitly, when \(\widehat V_W>0\), multiply either normalized tree bound by its own \(t^3\widehat V_W\); its initial factor is
\(\widehat V_W J_{3,\widehat{\mathsf T}}=\mathcal T_{\mathsf H,q}(0;w)/6\).
Use UR32 and divide by the original \(t^3V_w\). If \(\widehat V_W=0\), \(W=0\) and \(N_{\mathsf H}=0\), so the conclusion is direct. Thus there is no substitution of \(\widehat V_W\) for \(V_w\).

These are finite-model statements. Setting additional rates to zero preserves the hypotheses and the active-root bound. No infinite-volume limit, observation exhaustion or lattice passage is used.

## 7. Every initial quartet and deletion of any cycle edge

This section does not assume \(|\mathcal A|\le3\), source adaptation, or even the presence of observations. It proves UR7 analytically for all physical occurrence patterns.

For four occurrences \(\mathbf v=(v_1,v_2,v_3,v_4)\), repetitions allowed, let \(\pi(v_j)\) be its cycle root. For a bridge \(e\notin C\), let \(n_e\) count, with multiplicity, the occurrences on the component away from the cycle after deleting \(e\). Define
\[
 H(\mathbf v)=\prod_{e\notin C}r_e^{\,\min(n_e,4-n_e)}.
 \tag{UR36}
\]
Factors with exponent zero are omitted. This convention covers \(r_e=0\) without an expression \(0^0\). Write \(K=-\kappa_4\) at zero field. The bridge reduction is
\[
 K_{\mathsf H}(\mathbf v)
 =H(\mathbf v)
     K_C\bigl(\pi(v_1),\pi(v_2),\pi(v_3),\pi(v_4)\bigr).
 \tag{UR37}
\]

Here is the proof. On deleting one bridge between endpoints \(a,b\), let \(\mu_A,\mu_B\) be the zero-field laws of its two components. Reconnecting the bridge with transmission \(r\) gives exactly
\[
 d\mu_r=d\mu_A\,d\mu_B(1+r\sigma_a\sigma_b).
 \tag{UR38}
\]
The expression is normalized because both endpoint means are zero. A moment with an odd number of occurrences in each component has one factor \(r\); with even counts in each it is unchanged.

For a four-cumulant, a \(0/4\) or \(4/0\) split therefore gives no bridge factor. A \(1/3\) or \(3/1\) split gives exactly \(r\) in the fourth moment and in each of the three paired products. In a \(2/2\) split, the fourth moment equals the within-component paired product, so these cancel. Each remaining cross-paired product has factor \(r^2\). Thus the cumulant has bridge factor \(r^{\min(n,4-n)}\).

Its coefficient can be evaluated at \(r=1\): UR38 becomes the product component law conditioned on \(\sigma_a=\sigma_b\), with the two endpoints identified. This is exactly the zero-field law of the graph with the bridge contracted and its other finite couplings unchanged. This is an algebraic coefficient identification, not an assumption that an infinite coupling belongs to the model. No division by \(r\) occurs. Contracting all bridges proves UR37; the occurrence counts across each remaining bridge are unchanged by earlier contractions. The same proof applies when the cycle has been cut into a path.

Order the four projected occurrences cyclically as \(z_1,z_2,z_3,z_4\). Let \(A,B,C,D\) be the products on the four consecutive arcs \(z_1z_2,z_2z_3,z_3z_4,z_4z_1\), respectively. Repeated positions give empty arcs of product one. If all positions coincide, use \(A=B=C=1,D=\lambda\). In all cases \(ABCD=\lambda\).

The cycle edge expansion has denominator \(1+\lambda\). For an even set of spin occurrences, its two allowed edge subsets differ by the complete cycle. It gives
\[
 \begin{array}{lll}
 G_{12}=(A+BCD)/(1+\lambda),&
 G_{34}=(C+ABD)/(1+\lambda),\\
 G_{13}=(AB+CD)/(1+\lambda),&
 G_{24}=(BC+AD)/(1+\lambda),\\
 G_{14}=(D+ABC)/(1+\lambda),&
 G_{23}=(B+ACD)/(1+\lambda),\\
 E[\sigma_{z_1}\sigma_{z_2}\sigma_{z_3}\sigma_{z_4}]
       =(AC+BD)/(1+\lambda).
 \end{array}
 \tag{UR39}
\]
Empty arcs implement repeated labels directly; the boundary of the edge subset uses occurrence parity. Taking the sum of the three pair products minus the fourth moment gives
\[
 K_C(z_1,z_2,z_3,z_4)
 =\frac{2\{BD(A^2+C^2)+AC(B^2+D^2)\}}{(1+\lambda)^2}.
 \tag{UR40}
\]
This is nonnegative. For example its repeated-root specializations are
\(K_C(a,a,a,a)=2\),
\(K_C(a,a,a,b)=2G_{ab}\),
\(K_C(a,a,b,b)=2G_{ab}^2\), and
\(K_C(a,a,b,c)=2G_{ab}G_{ac}\).
Together with UR37 the formula also covers sources and observations in the same hanging branch, rather than treating each hanging leg as disjoint.

Now fix any deleted cycle edge \(e_*\). Order the projected occurrences along the path \(C\setminus\{e_*\}\). In the corresponding cyclic notation, the closing arc \(D\) contains \(e_*\). On the cut path the fourth moment and the \(12|34\) paired product both equal \(AC\); the two other paired products both equal \(ACB^2\). Therefore
\[
 K_{\mathsf T}(\mathbf v)=2H(\mathbf v)ACB^2,\qquad
 K_{\mathsf H}(\mathbf v)=
 \frac{2H(\mathbf v)\mathcal N}{(1+ABCD)^2},
 \quad
 \mathcal N=BD(A^2+C^2)+AC(B^2+D^2).
 \tag{UR41}
\]
The decisive exact difference is
\[
 \begin{split}
 \mathcal N-ACB^2(1+ABCD)^2
 &=BD(A-C)^2\\
 &\quad+ACD(1-ACB^2)\{2B+D(1+ACB^2)\}
 \ \ge0.
 \end{split}
 \tag{UR42}
\]
One way to see the factorization is
\(\mathcal N=BD(A-C)^2+AC(B+D)^2\), followed by
\(1-(ACB^2)^2=(1-ACB^2)(1+ACB^2)\).
All arc products lie in \([0,1]\). Since \((1+ABCD)^2>0\) and \(H\ge0\), UR42 proves UR7 without dividing by a possibly vanishing correlation. A zero deleted edge gives \(D=0\) and equality.

For fixed ordered \(i,j,k\), summing UR7 over the source index with \(w_x\ge0\) gives
\[
 0\le-\kappa_{4,\mathsf T,0}(X_w,\sigma_i,\sigma_j,\sigma_k)
 \le-\kappa_{4,\mathsf H,0}(X_w,\sigma_i,\sigma_j,\sigma_k).
 \tag{UR43}
\]
Both sides are nonnegative; squaring and summing with \(q_iq_jq_k\ge0\) proves the initial tensor comparison. There is no normalization by the potentially different source variances here.

The proof uses zero initial fields at both the bridge cancellation and the cycle expansion. It proves no mixed-field entrywise ordering and no comparison of actual positive-time posterior tensor expectations after deletion. Deleting a nonzero edge changes the original observation law. Thus UR7 alone does not extend UR6 to four or more active roots.

## 8. Four active roots obstruct the exact binary-tree representation

This is a limitation of the representation used in Sections 3–5, not a negative result about an actual fourth-square budget.

Take the cycle on four physical vertices, all edge transmissions equal to \(r\in(0,1)\), with no hanging vertices. Its adjacent and opposite correlations are
\[
 g_{\rm adj}=\frac{r+r^3}{1+r^4},\qquad
 g_{\rm opp}=\frac{2r^2}{1+r^4},\qquad
 g_{\rm adj}-g_{\rm opp}
 =\frac{r(1-r)^2}{1+r^4}>0.
 \tag{UR44}
\]
Consequently its three opposite-pair products satisfy
\[
 G_{12}G_{34}=G_{14}G_{23}=g_{\rm adj}^2
 >G_{13}G_{24}=g_{\rm opp}^2.
 \tag{UR45}
\]
There is a unique smallest pair product.

In a binary Markov tree, normalized edge correlations multiply along paths. This necessity holds even with biased hidden binary spins, provided variables on the connecting paths have positive variance: binary conditional means are affine, and conditional independence at a middle vertex gives
\(\operatorname{Corr}(U,W)=
 \operatorname{Corr}(U,V)\operatorname{Corr}(V,W)\).
Iterate this identity along the path and take absolute values.

For four distinct observed vertices, prune the tree to their connecting subtree. Its four-terminal split has four arm products \(a_1,a_2,a_3,a_4\) and a central-path product \(c\), all in \([0,1]\); a star or an internal observed vertex is included by allowing empty paths. With an appropriate pairing, the three absolute pair products are
\[
 a_1a_2a_3a_4,\qquad
 a_1a_2a_3a_4c^2,\qquad
 a_1a_2a_3a_4c^2.
 \tag{UR46}
\]
Thus the two smallest must be equal. Zero correlations cannot occur on these paths in a representation of UR44. A zero-variance hidden separator would instead force independence of observed variables in different components and is also incompatible with these strictly positive correlations. Perfectly correlated edges cause no problem for the necessary condition.

UR45 violates UR46. Hence this four-cycle law is not the marginal law of a binary Markov tree on the same four physical observed spins, even after adding any number of hidden binary spins. In particular no exact zero-field ferromagnetic latent-tree reduction of the kind used above exists.

The example can be placed inside the original source-adapted response regime. Take \(w_i=1\), put \(F=1+2g_{\rm adj}+g_{\rm opp}\), and set
\[
 q_i=\frac1{4F},\qquad q_iF_i=\frac14\le w_i,\qquad
 \rho=\|qG\|_{\rm op}=\frac14.
 \tag{UR47}
\]
The covariance matrix is nonnegative and has constant row sum \(F\). The all-ones vector has eigenvalue \(F\), while
\(z^{\mathsf T}Gz\le F|z|^2\) follows by
\(2z_iz_j\le z_i^2+z_j^2\) and nonnegative entries; this proves the stated norm. All four cycle roots are actively observed.

At any \(u>0\), equality of the physical Gaussian observation law with the same positive rates would force the same zero spin means and the same pair correlations: \(EY_i=\sqrt{u q_i}\,E\sigma_i\) and
\(\operatorname{Cov}(Y_i,Y_j)=u\sqrt{q_iq_j}\,G_{ij}\) for \(i\ne j\).
Thus the obstruction also rules out an observation-law-preserving binary-tree substitution for this adapted experiment. It does not rule out a different cyclic payment argument or an estimate without an exact tree representation. No positive-time \(\mathcal Q_4\) counterexample is asserted or computed.

## 9. What has and has not been settled

The actual theorem applies to every triangle with arbitrary hanging trees and every observation set. For an arbitrary longer cycle with arbitrary hanging trees, it applies whenever positive-rate observations lie in at most three rooted components. All original sources are allowed, including sources on eliminated, unobserved vertices. The same positive map works simultaneously for every deterministic \(0\le a\le w\), and the constants contain no cycle-length or closing-factor penalty.

The unrestricted zero-field comparison UR7 applies to all single-cycle graphs in the stated finite zero-field class and all occurrence patterns. Its strength is confined to the initial tensor. The complete actual budget on a general unicycle with four or more active roots and no zero cycle edge remains unresolved by this manuscript. Graphs with several cycles, and in particular the original cubic lattice with its prescribed Gaussian source and complete observation, are outside the proved scope.

The tree theorem used here is an accepted own source at a fixed identity. The elementary arc elimination, three-spin Fourier calculation and binary-tree correlation necessity are derived explicitly here; no literature-priority claim is made for these familiar finite-model mechanisms. The contribution is their exact source-positive assembly with TP, the preservation of original normalization and PM experiment, and the complete unicycle initial-quartet comparison. No peer source has been selected on the basis of a unit label, and no newly unread ancestor theorem is counted as certified.

Even a future unrestricted cyclic budget would not prove the original fixed positive non-Gaussian amplitude, fixed scaling power, unique complete real-mesh limit or conformal covariance. The original critical three-dimensional non-Gaussian conformal full scaling limit remains OPEN.

## 10. Fixed sources, reading and author record

The direct mathematical input is the frozen TP manuscript, scratch batch29-tree-path-source-payment.md, 19896 UTF-8 bytes / 398 literal LF, SHA256 571617eafbd08c80750dae1428377a02019879ca523df2a1b1682f8cea313d8e, Git blob d57c59a75bd25a7cafaad877de2eec5f21ea85ad. In the present author task scale_review24 freshly read all LF 1–398 in full, in ranges 1–205 and 206–398, after preliminary reads of 1–70 and 156–306. Direct adoption is TP5, TP26–TP30 and their stated finite-model scope. The earlier nonauthor TP review is historical review of TP; it is not review of this new unicycle proof.

The same author freshly read the frozen PM/PP body, scratch batch25-posterior-martingale-budget.md, LF 1–328 and 661–807, by complete returned chunks. Its identity is 44596 bytes / 857 literal LF, SHA256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e, Git blob ac18ce1658750fbb4e1071f61c1de743b9381451. The current use is to specify the original finite experiment, fixed-terminal residual, effective source, calibration, and the meaning of the already adopted TP response conversions. No fresh complete-body PM reading or fresh verification of its external Poincare/innovation ancestry is claimed. The prior complete PM review belongs to an earlier task.

The TP freeze record was freshly read in full, LF 1–64, for identity and adoption scope. The root repository guide was freshly read in full, LF 1–31. No AGENTS2.md was read. TM and other earlier manuscripts were not freshly reread for this author task and are not new direct premises. No primary paper or peer body was read or newly adopted in this task. Root's separate developing CV/TP response-asymptotic combination is not a premise.

The child tree28_median_audit used the author's task message and carried out an analytic author derivation of Section 7. In this batch it read no new file or URL, collected no new file identities, wrote no file and ran no mathematical program. It explicitly confirmed this reading scope. The main author rederived the bridge cases, cycle formulas and factorized difference before incorporating them. Both contributors are authors for this new proof and cannot supply its independent review.

All mathematical reasoning here is analytic. Mathematical programs, enumeration, simulation, symbolic or numerical proof checking and legacy checker replays: zero. Tools serve only manuscript reading/writing and byte/LF/hash identity checks. Only new batch30 scratch author artifacts are written; the repository, remote, other units, prior frozen author manuscripts and prior frozen reviews remain untouched by this task.

This author body requires a new complete independent nonauthor mathematical review before adoption. Its source record and freeze bind the exact body without treating author readback, identity checks or previous reviews of TP/TM as new mathematical review votes.
