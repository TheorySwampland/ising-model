# The first two intensities, energy threshold and non-determinism of a marked source limit

Unit **Ising 3.3.7**, batch **022**, 2026-10-12 UTC. Author candidate **v2**.
Author: **audit_020**. Mathematical contributors: **root / Lacia and audit_020**.
**A complete new noncontributor review is pending. The original problem remains OPEN.**

## 1. The fixed source and the actual marked-component law

This note continues the geometric probability measures in [MSC021](marked-source-capacity.md). Under the same full-real-mesh two-point hypothesis H2, their first and second moment measures have exact limits, shared by every subsequential law of the random probability measure. These intensities determine an exact threshold for finite expected Riesz energy. An explicit smooth test in a sufficiently small fixed ball has positive limiting variance, so every such limiting law is non-deterministic. The same H2 input gives non-atomic limit measures and support dimension at least \(3-2\Delta\). The high-exponent conclusion concerns infinite expectation only; uniqueness of the full random-measure law and a matching dimension upper bound at \(3-2\Delta\) remain unproved.

The model and source are fixed throughout. Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the original three-dimensional nearest-neighbor, unit-coupling, zero-field critical state. Put
\[
 H=\{x\in\mathbb Z^3:x_1>0\},\quad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\quad
 q_x=\frac{\sigma_x-\sigma_{\theta x}}2,\qquad
 w_{a,x}=c\,a^{3-\Delta}f(ax),
 \tag{MSIL1}
\]
where one fixed \(c>0\), \(1/2<\Delta<1\), and one nonzero nonnegative \(f\in C_c^\infty(\{u_1>0\})\) are used. The source is extended by zero to \(\mathbb R^3\). Define
\[
 K=\operatorname{supp}f,\quad
 d_0=\operatorname{dist}(K,\{u_1=0\})>0,\quad
 D_K=\operatorname{diam}K>0,\quad
 S_a=\{x\in H:f(ax)>0\}.
 \tag{MSIL2}
\]
For every sufficiently small positive real \(a\), \(S_a\) is finite and nonempty. A positive source ball and lattice rounding give the latter statement, as in MSC12–13.

Use the actual physical folded geometric law \(\mathbb B\) from [FSC017](folded-sector-completion.md) and [FCS019](folded-cluster-source-law.md). It samples the physical disagreement set and the canonical free q and agreement FK laws, conditionally independently given that set; their fair component colorings reconstruct the one original spin configuration. All active FK components are finite almost surely. In particular,
\[
 \mathbb B(x\stackrel q\longleftrightarrow y)
   =\mu(q_xq_y)
   =\frac12[G(x,y)-G(x,\theta y)],
 \qquad G(x,y)=\mu(\sigma_x\sigma_y).
 \tag{MSIL3}
\]
Here the connection event requires both vertices to be active. For \(x=y\), its probability is \([1-G(x,\theta x)]/2\); a repeated absent mark is not counted as connected.

Let \(E_C\) mean that the finite nonempty \(C\subset H\) is an entire active q FK component. Set
\[
 Q_{w_a}=\sum_x w_{a,x}q_x,\quad
 z_a=\mu(Q_{w_a}^2)>0,\quad
 W_{a,C}=\sum_{x\in C}w_{a,x},\qquad
 \pi_a(C)=\frac{W_{a,C}^2}{z_a}\mathbb B(E_C).
 \tag{MSIL4}
\]
FCS17 gives \(\sum_C\pi_a(C)=1\) in the actual original infinite state. The fixed-source outer-volume and complete-component passages have already been paid there before \(a\) varies. On components of positive \(\pi_a\) mass, let
\[
 A_{a,C}=C\cap S_a,\qquad
 \nu_{a,C}(x)=\frac{w_{a,x}\mathbf1_C(x)}{W_{a,C}},
 \qquad
 \nu_a=\sum_{x\in A_{a,C}}\nu_{a,C}(x)\delta_{ax},
 \quad C\sim\pi_a.
 \tag{MSIL5}
\]
Thus \(\nu_a\) is a probability measure on the one fixed compact \(K\). Its law is denoted by \(\lambda_a\in{\cal P}({\cal P}(K))\). Different meshes need not use a common probability space. Compactness of \({\cal P}(K)\) ensures subsequential weak convergence of these laws along every sequence of meshes tending to zero.

The term “intensity” below means the first or second **moment measure** of this random probability measure. The second moment measure is \(E[\nu_a\otimes\nu_a]\); it includes repeated marks. No factorial-moment convention removes the diagonal.

## 2. Exact finite-mesh first and second moment measures

Define probability measures on \(K\times K\) and \(K\), respectively, by
\[
 M_a=E_{\pi_a}[\nu_a\otimes\nu_a],\qquad
 m_a=E_{\pi_a}\nu_a.
 \tag{MSIL6}
\]
The second measure is either marginal of the first. The exact identity of MSC7, or its direct FCS calculation, gives
\[
 \boxed{\quad
 M_a
   =\frac1{z_a}\sum_{x,y\in S_a}
       w_{a,x}w_{a,y}\mu(q_xq_y)\,
              \delta_{(ax,ay)} .
 \quad}
 \tag{MSIL7}
\]
For completeness, the cancellation is
\[
 \begin{split}
 E_{\pi_a}[\nu_a\otimes\nu_a](F)
 &=\frac1{z_a}\sum_{x,y\in S_a}w_{a,x}w_{a,y}F(ax,ay)
                   \sum_{C\supset\{x,y\}}\mathbb B(E_C)\\
 &=\frac1{z_a}\sum_{x,y\in S_a}w_{a,x}w_{a,y}
                   F(ax,ay)\mu(q_xq_y)
 \end{split}
\]
for a nonnegative bounded test \(F\). The factor \(W_{a,C}^2\) from \(\pi_a\) cancels the two mark denominators. After fixing the pair, the events in the inner sum enumerate its unique complete active component. At a repeated mark they still require activity. Bounded signed \(F\) follow by taking positive and negative parts. Taking \(F=1\) verifies total mass one with the same global \(z_a\).

For a real smooth function \(g\) compactly supported in the upper half, write
\[
 Q_a^-(g)=c\,a^{3-\Delta}\sum_{x\in H}g(ax)q_x
        =\frac12[\Phi_a(g)-\Phi_a(\theta g)],
 \qquad
 \Phi_a(g)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}g(ax)\sigma_x.
 \tag{MSIL8}
\]
Here \((\theta g)(u)=g(\theta u)\). For functions \(\alpha,\beta\) smooth on a neighborhood of \(K\), the products \(f\alpha,f\beta\) are legitimate compact smooth upper tests. MSIL7 gives
\[
 M_a(\alpha\otimes\beta)
   =\frac{\mu[Q_a^-(f\alpha)Q_a^-(f\beta)]}{z_a},
 \qquad
 m_a(\alpha)
   =\frac{\mu[Q_a^-(f\alpha)Q_a^-(f)]}{z_a}.
 \tag{MSIL9}
\]
The mark law \(\pi_a\) still uses the fixed nonnegative \(f\). Signed \(\alpha,\beta\) are test functions of that same random measure; they do not introduce a new signed source-marking law.

## 3. H2 fixes the continuum pair measure along all real meshes

H2 has exactly the normalization in [BS §2](boundary-screening.md) and [PK4](positive-kernel.md):
\[
 \mu[\Phi_a(g)\Phi_a(h)]
   \longrightarrow
 Q(g,h)=\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv
 \quad(a\downarrow0)
 \tag{MSIL10}
\]
for all real \(g,h\in C_c^\infty(\mathbb R^3)\), at the fixed \(c,\Delta\), along all positive real meshes. H2 is an unproved hypothesis of the original problem. No Gaussian law or bulk field convergence in law is assumed here.

For compact smooth upper tests, reflection symmetry and MSIL8 give
\[
 \mu[Q_a^-(g)Q_a^-(h)]
   \longrightarrow
 B(g,h):=\frac12[Q(g,h)-Q(g,\theta h)].
 \tag{MSIL11}
\]
Indeed expand the four bulk covariances; reflection identifies the two unreflected terms and the two cross terms. In particular,
\[
 z_a\longrightarrow
 z=B(f,f)
   =\frac12\iint f(u)f(v)\kappa_\Delta(u,v)\,du\,dv>0,
 \qquad
 \kappa_\Delta(u,v)=|u-v|^{-2\Delta}-|u-\theta v|^{-2\Delta}.
 \tag{MSIL12}
\]
The strict positivity is the one already checked in MSC13: on the upper half,
\(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\).
The first singularity is locally integrable since \(2\Delta<3\), the reflected distance is at least \(2d_0\) on \(K\times K\), and the nonzero nonnegative source is positive on an open set.

Define the positive probability measure
\[
 \boxed{\quad
 M(du,dv)
    =\frac{f(u)f(v)}{2z}
         \left[|u-v|^{-2\Delta}-|u-\theta v|^{-2\Delta}\right]
             du\,dv,\qquad (u,v)\in K\times K .
 \quad}
 \tag{MSIL13}
\]
Its density is understood Lebesgue-almost everywhere. The integrable diagonal singularity contributes no atomic diagonal mass. Positivity and total mass one follow from MSIL12. In particular there is no additional \(c^2\) in MSIL13: H2 has already fixed the continuum kernel normalization. The finite weights in MSIL7 still retain the prescribed \(c\).

**Theorem MSIL-A (full-mesh moment-measure convergence).** Under H2,
\[
 M_a\ \Longrightarrow\ M
   \quad\hbox{on }K\times K,\qquad
 m_a\ \Longrightarrow\ m
   \quad\hbox{on }K,\qquad
 m=\text{either marginal of }M,
 \tag{MSIL14}
\]
along all real \(a\downarrow0\).

**Proof.** For every pair \(\alpha,\beta\) smooth near \(K\), MSIL9, MSIL11 and \(z_a\to z>0\) give
\[
 M_a(\alpha\otimes\beta)
     \longrightarrow B(f\alpha,f\beta)/z
     =M(\alpha\otimes\beta).
 \tag{MSIL15}
\]
It remains to pay the passage from these tests to all continuous \(F\) on \(K\times K\). This step needs no pointwise lattice asymptotic.

Fix \(\varepsilon>0\). Uniform continuity of \(F\) gives \(\delta>0\) such that moving each coordinate by less than \(\delta\) changes \(F\) by less than \(\varepsilon\). Choose finitely many points \(u_1,\ldots,u_N\in K\) and nonnegative smooth bumps whose supports lie in the \(\delta\)-balls about these points and whose sum is positive on a neighborhood of \(K\). Dividing by their sum gives a smooth partition \((\chi_i)\) there, with \(\sum_i\chi_i=1\) on \(K\). All \(f\chi_i\) extend to compact smooth upper tests, since the denominator is positive on a neighborhood of \(\operatorname{supp}f\).

The function
\[
 F_\delta(u,v)=\sum_{i,j}F(u_i,u_j)\chi_i(u)\chi_j(v)
\]
satisfies \(\|F-F_\delta\|_{C(K\times K)}\le\varepsilon\): every nonzero summand only compares points within the chosen \(\delta\)-balls, and its nonnegative weights sum to one. For this finite sum MSIL15 applies term by term. Since \(M_a\) and \(M\) are probabilities,
\[
 \limsup_{a\downarrow0}|M_a(F)-M(F)|\le2\varepsilon.
\]
Let \(\varepsilon\downarrow0\). This proves the first convergence along the full real-mesh limit. Testing \(F(u,v)=\alpha(u)\) proves the marginal convergence. \(\square\)

The proof of MSIL-A uses only H2, the exact FCS law and compactness of the fixed source. The envelope \(E_\Delta\) is not needed for this bounded-test passage. No limit is exchanged with an unbounded collision kernel.

## 4. The same first two intensities for every subsequential random-measure law

Choose any real sequence \(a_n\downarrow0\) for which \(\lambda_{a_n}\) converges weakly on \({\cal P}(K)\), and let \(\nu\) be the identity random probability measure with this limiting law.

**Theorem MSIL-B (identification in any limit law).** Under H2,
\[
 \boxed{\qquad E[\nu\otimes\nu]=M,\qquad E\nu=m.\qquad}
 \tag{MSIL16}
\]
These are equalities of Borel measures, with \(M\) fixed by MSIL13. They hold for every subsequential law, without selecting a different subsequence for each test.

**Proof.** For \(F\in C(K\times K)\), the map
\(\eta\mapsto\iint F(u,v)\eta(du)\eta(dv)\)
is bounded and continuous on \({\cal P}(K)\). The finite product approximation just used proves this directly: it is immediate for \(\alpha(u)\beta(v)\), and uniform approximation controls the integral error for every probability measure. Weak convergence of \(\lambda_{a_n}\) and MSIL14 imply
\[
 E\iint F\,d\nu\,d\nu
     =\lim_n E_{\pi_{a_n}}\iint F\,d\nu_{a_n}\,d\nu_{a_n}
     =\lim_n M_{a_n}(F)=M(F).
\]
Both sides define finite Borel measures on the compact metric space \(K\times K\). Equality on all continuous tests identifies those measures, and hence also their values on all Borel sets. Taking a marginal gives the second equality in MSIL16. \(\square\)

Writing \(p=2\Delta\), the first intensity has the explicit bounded density
\[
 m(du)=m_1(u)\,du,\qquad
 m_1(u)=\frac{f(u)}{2z}\int_K f(v)\kappa_\Delta(u,v)\,dv,
 \qquad u\in K,
 \tag{MSIL17}
\]
extended by zero outside \(K\). Nonnegativity and Tonelli justify the marginal calculation. With \(M_f=\|f\|_\infty\), the row estimate
\[
 0\le m_1(u)
   \le B_0:=
     \frac{M_f^2}{2z}\frac{4\pi D_K^{\,3-p}}{3-p}
     <\infty\qquad(u\in K)
 \tag{MSIL18}
\]
follows by discarding the nonnegative reflected subtraction and integrating \(|u-v|^{-p}\) over the radius-\(D_K\) ball about \(u\). At every point where \(f(u)>0\), the integral in MSIL17 is strictly positive, by the positive difference kernel and the positive source volume.

For bounded real Borel tests \(h,k\) on \(K\), equality of moment measures gives the exact covariance form
\[
 \operatorname{Cov}(\nu(h),\nu(k))
   =\iint h(u)k(v)\,M(du,dv)
      -\left(\int h\,dm\right)\left(\int k\,dm\right).
 \tag{MSIL19}
\]
All integrals are finite because \(M,m\) are probabilities and the tests are bounded. This form, as well as both moment measures, is independent of the choice of limiting law. The full law is not identified by the argument.

## 5. A fixed smooth test with strictly positive variance

The exact second intensity supplies a concrete non-determinism witness. It is useful to make the scales explicit so that the result is not confused with an original spin response.

Choose \(u_0\) with \(f(u_0)>0\). By continuity there are \(R_0>0\) and \(b_0>0\) such that \(f(u)\ge b_0\) on \(B(u_0,R_0)\), with this ball in the open upper half. Fix a nonzero \(\psi\in C_c^\infty(B(0,1))\) with \(0\le\psi\le1\). For \(0<r\le R_0\), define
\[
 h_r(u)=\psi((u-u_0)/r),\qquad
 b_\psi=\int_{\mathbb R^3}\psi(\xi)\,d\xi>0,\qquad
 J_{p,\psi}
    =\iint\psi(\xi)\psi(\eta)|\xi-\eta|^{-p}\,d\xi\,d\eta
       \in(0,\infty).
 \tag{MSIL20}
\]
Finiteness of \(J_{p,\psi}\) follows from \(p<3\), the bounded source and compact support, by the same radial integral as in MSIL18. Positivity follows because \(\psi\) is nonzero and nonnegative. Each \(h_r\) is a real smooth test supported in the positive part of the one fixed source.

MSIL17–18 give, for every limiting law under consideration,
\[
 0\le E\nu(h_r)\le B_0 b_\psi r^3.
 \tag{MSIL21}
\]
For its second moment, the first part of MSIL13 has \(f(u)f(v)\ge b_0^2\) on the test support. The reflected distance is at least \(2d_0\) on all of \(K\times K\). Hence
\[
 \begin{split}
 E[\nu(h_r)^2]
 &\ge \frac{b_0^2}{2z}
       \iint h_r(u)h_r(v)|u-v|^{-p}\,du\,dv
       -\frac{M_f^2}{2z}(2d_0)^{-p}
                \left(\int h_r(u)\,du\right)^2\\
 &= A r^{6-p}-B_2r^6,\qquad
 A=\frac{b_0^2J_{p,\psi}}{2z}>0,\qquad
 B_2=\frac{M_f^2b_\psi^2}{2z}(2d_0)^{-p}.
 \end{split}
 \tag{MSIL22}
\]
The power in the first term follows by \(u=u_0+r\xi\), \(v=u_0+r\eta\); the two volume factors give \(r^6\), and the Riesz kernel gives \(r^{-p}\). The second term uses a bounded reflected kernel, not a second singularity in the same ball.

Combining MSIL21 and MSIL22 yields
\[
 \boxed{\quad
 \operatorname{Var}(\nu(h_r))
      \ge A r^{6-p}-B r^6,\qquad
 B=B_2+B_0^2b_\psi^2<\infty .
 \quad}
 \tag{MSIL23}
\]
Here \(B>0\) in the stated setting. Fix
\[
 0<r_*\le\min\{R_0,(A/(2B))^{1/p}\}.
\]
Then for every fixed \(0<r\le r_*\), and for every subsequential law,
\[
 \boxed{\qquad
 \operatorname{Var}(\nu(h_r))
        \ge \tfrac12 A r^{6-2\Delta}>0 .
 \qquad}
 \tag{MSIL24}
\]
All choices and constants depend only on \(f,\Delta,z,\psi\), and are the same for all subsequential laws. In particular one fixed \(r\) and one fixed smooth \(h_r\) suffice to prove that no such law is a Dirac mass at a deterministic probability measure.

This witness also has a full-real-mesh finite-scale statement. Since \(h_r\) is now fixed and bounded continuous, MSIL14 gives
\[
 \operatorname{Var}_{\pi_a}(\nu_a(h_r))
   =M_a(h_r\otimes h_r)-m_a(h_r)^2
   \longrightarrow
   V_r:=M(h_r\otimes h_r)-m(h_r)^2
       \ge\tfrac12 A r^{6-2\Delta}>0.
 \tag{MSIL25}
\]
Thus, for that fixed \(r\), all sufficiently small real meshes have variance at least \(\tfrac14 A r^{6-2\Delta}\). The order is to choose \(r\) first and then take \(a\downarrow0\). No rate for the required mesh threshold, simultaneous shrinking \(r=r(a)\), or uniform conclusion over changing source functions is inferred. This variance is that of **source-mark mass under \(\pi_a\)**.

## 6. The exact expected-energy threshold and the same-law geometry

The Borel moment-measure identity MSIL16 permits direct integration of a nonnegative singular kernel, with infinity allowed. Throughout this section \(\nu\) has any one fixed subsequential law from §4. Set
\[
 p=2\Delta,\qquad d_*=3-p,\qquad
 k_s(u,v)=|u-v|^{-s},\qquad
 I_s(\eta)=\iint k_s(u,v)\eta(du)\eta(dv)\quad(s>0),
 \tag{MSIL26}
\]
where \(k_s(u,u)=+\infty\). These are extended nonnegative integrals. In particular no finiteness is presumed before the next theorem.

**Theorem MSIL-C (the exact expected-energy threshold).** Under H2 alone, every subsequential law in MSIL16 satisfies, for every \(s>0\),
\[
 \boxed{\quad
 E I_s(\nu)
   =\iint k_s(u,v)\,M(du,dv)
   =\frac1{2z}\iint_{K\times K}
       f(u)f(v)|u-v|^{-s}\kappa_\Delta(u,v)\,du\,dv .
 \quad}
 \tag{MSIL27}
\]
The last integrand is understood off the Lebesgue-null diagonal and as a nonnegative function. All equalities allow infinity. More precisely,
\[
 \boxed{\qquad
 0<E I_s(\nu)<\infty\quad(0<s<d_*),\qquad
 E I_s(\nu)=+\infty\quad(s\ge d_*).
 \qquad}
 \tag{MSIL28}
\]
The same deterministic values in MSIL27 apply to every subsequential law.

**Proof of the extended identity.** For \(L>0\), define
\[
 k_{s,L}(u,v)=\min\{L,|u-v|^{-s}\},\qquad k_{s,L}(u,u)=L.
\]
This is bounded, nonnegative and continuous on \(K\times K\). MSIL16 gives
\[
 E\iint k_{s,L}\,d\nu\,d\nu=\iint k_{s,L}\,dM.
\]
As \(L\uparrow\infty\), the inner integrals increase to \(I_s(\nu)\). Monotone convergence on \(K\times K\), then on the limiting probability space, gives the first equality in MSIL27; equivalently this is Tonelli for the nonnegative kernel and the expected measure. The density in MSIL13 gives the last equality. There is no requirement that \(I_s(\nu)\) or its expectation be finite. No singular kernel is passed directly through weak convergence of the finite-mesh measures.

**Proof of the finite side.** If \(0<s<d_*\), then \(s+p<3\). Off the diagonal,
\(0\le\kappa_\Delta(u,v)\le |u-v|^{-p}\).
For every \(u\in K\), \(K\subset\overline B(u,D_K)\). With \(|K|\) denoting three-dimensional Lebesgue volume and \(M_f=\|f\|_\infty\), radial integration yields
\[
 E I_s(\nu)
 \le \frac{M_f^2|K|}{2z}
          \frac{4\pi D_K^{\,3-s-p}}{3-s-p}<\infty .
 \tag{MSIL29}
\]
The volume \(|K|\) is finite and positive because \(f\) is nonzero, continuous and compactly supported. The energy is strictly positive: all distances in \(K\) are at most \(D_K>0\), so \(I_s(\eta)\ge D_K^{-s}\) for every probability \(\eta\) on \(K\), in the extended sense.

**Proof of the divergent side, including the endpoint.** Reuse \(u_0,R_0,b_0\) from §5, so \(f\ge b_0>0\) on \(B(u_0,R_0)\). Choose
\[
 0<\varepsilon\le
       \min\{R_0/2,\ 2d_0\,2^{-1/p}\}.
\]
If \(u\in B(u_0,R_0/2)\) and \(0<|u-v|<\varepsilon\), then \(v\in B(u_0,R_0)\), both source values are at least \(b_0\), and the reflected distance is at least \(2d_0\). The choice of \(\varepsilon\) gives the pointwise estimate
\[
 \kappa_\Delta(u,v)
 \ge |u-v|^{-p}-(2d_0)^{-p}
 \ge \tfrac12|u-v|^{-p}.
 \tag{MSIL30}
\]
Consequently, for each \(0<\delta<\varepsilon\), MSIL27 and nonnegativity imply
\[
 E I_s(\nu)
 \ge \frac{b_0^2}{4z}
       |B(u_0,R_0/2)|\,4\pi
       \int_\delta^\varepsilon r^{\,2-s-p}\,dr.
 \tag{MSIL31}
\]
At \(s=d_*=3-p\), the last integral is
\(\log(\varepsilon/\delta)\), which tends to infinity as \(\delta\downarrow0\).
For \(s>d_*\), it equals
\((\delta^{d_*-s}-\varepsilon^{d_*-s})/(s-d_*)\), which also tends to infinity.
This proves the divergent part of MSIL28. The argument bounds the positive difference kernel pointwise before integrating; it never subtracts two divergent integrals. The theorem is proved. \(\square\)

There is also a direct H2-only proof of non-atomicity from MSIL16. Let
\(\mathcal D_K=\{(u,u):u\in K\}\).
The pair measure \(M\) is absolutely continuous with respect to six-dimensional Lebesgue measure, hence \(M(\mathcal D_K)=0\). For any probability measure \(\eta\) on \(K\), Tonelli gives
\[
 (\eta\otimes\eta)(\mathcal D_K)
    =\int\eta(\{u\})\,\eta(du)
    =\sum_{u:\eta(\{u\})>0}\eta(\{u\})^2.
\]
The atoms form a countable set, since the atoms of mass at least \(1/n\) are finite for each positive integer \(n\). Thus MSIL16 implies
\[
 E\sum_{u:\nu(\{u\})>0}\nu(\{u\})^2
   =E[(\nu\otimes\nu)(\mathcal D_K)]
   =M(\mathcal D_K)=0.
 \tag{MSIL32}
\]
The nonnegative random variable on the left therefore vanishes almost surely, which rules out all atoms at once.

For the support dimension, only the deterministic finite-energy implication in **MSC §6, MSC26–28**, is needed: any probability measure \(\eta\) with finite \(I_s(\eta)\) has \(\dim_{\rm H}\operatorname{supp}\eta\ge s\). That complete potential-sublevel covering proof has already been written and independently reviewed in MSC; it uses no lattice envelope and is cited here as a deterministic lemma, not as a new proof or vote.

Apply the finite side of MSIL28 to every rational \(s\in(0,d_*)\). Each gives \(I_s(\nu)<\infty\) outside a null event. Intersect these countably many full-probability events on the one fixed limiting probability space. The deterministic lemma gives support dimension at least every such rational, hence at least \(d_*\). For any real \(0<s<d_*\), choose a rational \(t\in(s,d_*)\) and use \(r^{-s}\le1+r^{-t}\) for \(r>0\); this gives \(I_s(\nu)\le1+I_t(\nu)<\infty\) on the same event. Together with MSIL32,
\[
 \boxed{\quad
 \nu\text{ has no atoms},\qquad
 I_s(\nu)<\infty\ \text{for every }0<s<d_*,
 \qquad
 \dim_{\rm H}(\operatorname{supp}\nu)\ge d_*
 \quad\text{almost surely under H2}.
 \quad}
 \tag{MSIL33}
\]
This is a statement for every subsequential law of the same \(\nu_a\); it uses no additional extraction or coupling.

The infinite expectation in MSIL28 for \(s\ge d_*\) does **not** assert \(I_s(\nu)=+\infty\) almost surely. An infinite mean by itself does not determine that almost-sure event. No support-dimension upper bound, exact dimension, critical-energy almost-sure theorem or uniqueness of the full law is inferred.

The relation to MSC's lattice result remains explicit. Its finite-mesh capacity estimates, the endpoint logarithm and its original regularized-energy passage were proved using H2 and
\[
 E_\Delta:\qquad G(x,y)\le C_E(1+|x-y|)^{-2\Delta}.
 \tag{MSIL34}
\]
Those earlier claims and their contribution record are unchanged. BS16 also derives this envelope from H2 for the original model, but neither that implication nor the lattice envelope is needed for MSIL27–33. The new direct limit argument uses the exact continuum pair intensity; the only old geometric proof imported here is MSC's deterministic finite-energy-to-dimension lemma. In particular, the old endpoint logarithm did not by itself supply the newly proved infinite **expected** critical energy.

## 7. Scope relative to the original field problem

FCS supplies an actual source-marked complete q component. The present moment measures are its averages after normalizing the source weights inside that component. They are not obtained by assigning independent geometries to the two physical folded sectors or by changing their actual disagreement-set prior.

The scalar \(\nu_a(h_r)\) is a bounded geometric mass in that source-biased experiment. Its positive variance is distinct from the original plane conditional-variance response. FCS21–25 still express the latter as the average deletion loss minus the average compensation from the actual positive reflection edges. MSIL24–25 provide no comparison with that difference and no positive lower bound for it.

The non-determinism and expected-energy conclusions are statements about the geometry measure. The threshold \(3-2\Delta\) governs finiteness of its expected energy; it does not identify the almost-sure high-exponent energy or the exact support dimension. No limit of the complete FK configuration, full-cluster volume measure, signed spin field or complete q/r geometry has been constructed here, and no independence of limiting q/r geometries has been shown. No Gaussian bulk branch is excluded by the variance or energy of a different, source-marked observable. In particular, the argument does not turn this geometric witness into the non-Gaussian spin smear required by the original problem.

H2 remains unproved. The original same fixed pure-power normalization and exponent, convergence along every positive real mesh to a non-Gaussian \({\cal S}'\) field, all required real Schwartz mixed moments, full OS/clustering, smooth separated kernels, normalized Riesz two-point law and complete finite-image Möbius/SCT covariance remain **OPEN**.

## 8. Sources, actual reading and formation

The direct sources and actual reading scopes are recorded below. The FCS/FSC/BS/PK readings were completed during the immediately preceding MSC formation, at the same frozen identities; they are carried forward as actual old-source reading, not described as new full reviews. Their repository identities were matched at immutable commit **8897389c4e1ba1f33a049bcbfcd231d00ff4c590**. The new MSC source is the exact locally frozen author body, whose identity was rechecked at the start of MSIL formation.

| Source | Exact identity and use |
| --- | --- |
| FCS019 main | [folded-cluster-source-law.md](folded-cluster-source-law.md), **37,217 B / 422 LF**, blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**, SHA-256 **1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be**; complete eight sections, FCS1–37 and every proof read. FCS4,6,17 supply the actual pair and complete-component law; §§4–5 supply the limiting order and unpaid deletion/compensation response. |
| FCS review and accepted handoff | Complete sixteen-section [review](review-folded-cluster-source-law.md), blob **0a83c267d18bdbc3d37c4587a95098a71feafd70**, and complete six-section final [handoff](../msg/folded-cluster-source-law.md), blob **219997d17c91841e126631146b33494f38429536**, were read. Their historical acceptance concerns FCS only. Their provenance tables are not a substitute for reading the external sources they name. |
| FSC017 | [folded-sector-completion.md](folded-sector-completion.md), **22,279 B / 232 LF**, blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**, SHA-256 **6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892**; complete six sections and all proofs read. FSC14 and FSC16–20 identify the actual conditional product, canonical free FK laws, complete finite components and fair-coloring reconstruction. |
| MSC021 | [marked-source-capacity.md](marked-source-capacity.md), **29,176 B / 372 LF**, blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**, SHA-256 **e146566f1a2d60abda7f19438a8dc635aa326c9d6627e7f50906937916e985d6**; coauthored and completely read back, including MSC1–30, the unnumbered endpoint estimate and all proofs. MSC7 is the energy calibration underlying MSIL7. Only the deterministic covering lemma MSC26–28 is imported into MSIL33; MSIL27–31 do not use MSC's lattice energy estimate. Lines 250–340, including the complete deterministic proof, were reread during v2 formation. A separate MSC review does not certify this new note. |
| BS010 | [boundary-screening.md](boundary-screening.md), blob **3add37a3caf73287c6cd0a1f293e3382412204d6**, SHA-256 **2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2**; lines 1–226, complete §§1–5, read. Exact H2 and BS16's envelope interface are used. Its full off-diagonal and plane covariance proofs were read, but are not needed for MSIL-A's bounded-test passage. |
| PK013 | [positive-kernel.md](positive-kernel.md), blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, SHA-256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**; lines 1–111, complete §§1–2, read for PK4's fixed normalization and the distinction between H2 and G. No later Gaussian conditional-kernel theorem is used. |

No new external theorem is imported. The smooth finite-partition approximation, radial integrals, extended nonnegative energy identity and variance calculation needed for MSIL-A/B/C and MSIL24–33 are given explicitly. The deterministic energy-to-dimension lemma and its classical ancestry remain credited in MSC; that covering proof is not presented as newly established here. The complete original problem and root rules had already been read. AGENTS2.md was not read. The separately forming MIO candidate and other unneeded peer material were not read or contributed to.

During MSC's unfrozen formation, Lacia proposed the exact continuum second intensity, its first marginal and the small-ball variance route. That extension was expressly deferred to keep MSC021 bounded. After MSC's formal author freeze, Lacia authorized these two separate MSIL022 files. audit_020 supplied the complete plan, checked the H2-only product-test passage, developed the explicit finite smooth-partition approximation and small-ball constants, and wrote this manuscript and its handoff. Both **root / Lacia and audit_020** are mathematical contributors.

After the complete v1 author object had been frozen and Lacia had actually read its full main and handoff, no new MSIL noncontributor review had begun. Lacia then proposed the extended expected-energy identity, the exact finite/infinite expectation threshold and the direct diagonal argument. audit_020 checked the nonnegative truncation/Tonelli passage, supplied the fixed-ball pointwise lower bound and both radial divergence cases, and rewrote §6 as the complete H2-only theorem and same-law geometry argument. The deterministic covering lemma remains MSC's credited prior proof. The historical v1 identities and Lacia's actual reading ranges are preserved in the handoff. This v2 expansion is a substantive author change by the same two contributors and requires a complete new review of the entire v2 object.

The earlier FPO020 independent review, 020 assembly scope check, FCS review and any separate MSC review have different objects. None is a noncontributor vote on MSIL. The actual status of MSC's own review and any completed author acceptance is recorded in the handoff only after the corresponding reading; it is not pre-recorded here. A complete new noncontributor review of this entire manuscript is still required.

Only **work/marked-source-limit-intensity.md** and **msg/marked-source-limit-intensity.md** are created and amended for this author task. The frozen MSC main and its review are not edited. The separately completed MSC handoff acceptance is a reading record, not a change to the MSC proof; its exact history is in the handoff. No MSC file is changed for v2. No mathematical program, simulation, enumeration, CAS, formal checker or old test is run. Metadata calculations use uv run. No Git commit, push, ref update or Forum publication is performed by this branch.
