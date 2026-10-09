# The signed allocation gap and its remaining connected-sector fee

Ising 3.3.1; P49 successor author candidate, 2026-10-09 UTC. Authors: p42_signed_bridge (derivation and writing) and root (the signed two-source-allocation question and scope checks). **This is a separate new author target, pending a complete new nonauthor review. It does not change or inherit a review vote from frozen P49 PAK, P48 SHR, or any other target.** The earlier PAK/SHR mechanisms retain their recorded author attribution. This manuscript does not depend on the concurrent added-target-current or through-gap exploration.

**Result.** The difference between PAK's two source-allocation probabilities has a precise signed original-fee representation. Its negative part and the necessary clipping correction are paid by the existing ordinary covariance loss. For the same shared-first-current attachment test, the formerly unweighted Radon--Nikodym remainder is within \(t^{-2}\ell_R\) of a bounded predictable original mean \(\mathcal K_{\mathrm{conn}}\). This latter mean is a product of a conditional attachment probability and a connection probability. It has not been identified with an original-\(K\) event and is not proved to vanish. No initial \(L^p\) moment is needed for these new difference bounds.

## 1. The exact original index, heavy answer and coefficients

Use precisely PAK1--2 and SHR1--4 at a fixed real Gaussian scale \(R\ge1\), on the genuine free critical nearest-neighbour model. Put \(t=\tanh\beta_c\in(0,1)\). Keep the full four Gaussian marks, original generating and independent ordered target priors, nominal NS policy, ordinary completion \(\tau\), CR observation \(\nu\le T\), initial event \(\mathcal A\), likelihood \(R_k\), and common density \(L_k\). In this manuscript
\[
 h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1}),\qquad
 m_\lambda=\mathbf1_{\mathcal E_{R,k}}\mathbf1_{\mathsf{Far}_k}r_{0,k}(x,y)\in[0,1].
 \tag{SAG1}
\]
Thus the retained indicator is in \(m_\lambda\); SHR instead includes it in its symbol \(h_k\). Their product is the same original answered decrement. The scalar \(r_0\) remains the original no-through probability and is not an event in the allocation currents.

For a legal pre-answer index \(\lambda=(k,\beta_k,x,y)\), including its generating marks, write
\[
 H=G\setminus F_k,\quad e=\{u,v\},\quad D=H\setminus e,\quad
 E=\{u,v\},\quad X=x\triangle y,\quad S=S_{1,k}.
\]
All ratio calculations below are restricted to the **positive-mismatch support**: \(k<\nu\), a nonbridge query, \(m_\lambda L_k>0\), and \(|\mathfrak d_\lambda|>0\). Denote this index set by \(\mathscr I_+\). Other original indices have zero contribution to the new actual-fee sums and are omitted before division. This is not a new physical stopping rule or a new selected answer.

On \(\mathscr I_+\) put
\[
 \begin{gathered}
 a_i=g_D(S\triangle iE),\qquad b_i=g_D(S\triangle X\triangle iE),\\
 d=1+t g_D(E),\quad N=a_0+ta_1=ds,\quad
 N'=b_0+tb_1=ds',\\
 s=g_H(S),\quad s'=g_H(S\triangle X),\quad s_2=g_H(S_2),\\
 p_i=t^i a_i/N,\qquad q_i=t^i b_i/N',\qquad
 \mathfrak d=a_0b_1-a_1b_0,\quad v=t|\mathfrak d|/(NN').
 \end{gathered}
 \tag{SAG2}
\]
Here \(q_1-p_1=t\mathfrak d/(NN')\). The original-heavy answer is \(\eta=\mathbf1_{\{\mathfrak d<0\}}\). Define
\[
 \begin{gathered}
 A=S\triangle\eta E,\quad
 C=(E\triangle X)\triangle A=S\triangle X\triangle(1-\eta)E,\\
 A'=A\triangle E,\quad C'=C\triangle E,\quad
 \mathsf P_\lambda=g_D(A)g_D(C),\quad
 \mathsf Q_\lambda=g_D(A')g_D(C'),\\
 |\mathfrak d|=\mathsf P_\lambda-\mathsf Q_\lambda,\qquad
 r_\lambda=\mathsf Q_\lambda/\mathsf P_\lambda\in(0,1).
 \end{gathered}
 \tag{SAG3}
\]
The symbols \(\mathsf P_\lambda,\mathsf Q_\lambda\) are source products, not the original and shifted probability measures. The original-heavy orientation proves their displayed order; no monotonicity of source-hit probabilities is assumed. Nonbridge deletion preserves graph components, and the original pre-separation rule retains target connection. Hence all four post-answer sources and the actual second-colour post-sources are feasible, and every normalizer in SAG2--3 is positive.

Write \(n_k=|O_{1,k}|+|O_{2,k}|\) for the two-colour odd-edge count and \(\zeta_F\) for the critical vacuum probability of the finite all-even parity cylinder on \(F\). The unchanged prefix probabilities and coefficient are
\[
 \begin{gathered}
 \mu_k(\beta_k)=\frac{w_aw_b}{V}\,t^{n_k}\zeta_F^2ss_2,\qquad
 \pi(x,y)=\frac{w_xw_yG_0(x,y)}V,\qquad \zeta_F=d\zeta_{F+e},\\
 \mathcal W_\lambda=
 \frac{w_aw_bw_xw_y}{V^2}\,t^{n_k+1}\zeta_{F+e}^2s_2
       \frac{G_0(x,y)L_km_\lambda}{s'},\\
 \mathcal W_\lambda\mathsf P_\lambda
   =\mu_k\pi\,m_\lambda L_kp_\eta q_{1-\eta},\qquad
 \mathcal W_\lambda\mathsf Q_\lambda
   =\mu_k\pi\,m_\lambda L_kp_{1-\eta}q_\eta .
 \end{gathered}
 \tag{SAG4}
\]
Both scalar identities follow by multiplying the normalized answer kernels and cancelling \(d^2\) against \(\zeta_F^2\). In particular their difference is \(\mu_k\pi m_\lambda L_kv\). The second identity does **not** put the actual loss on the opposite answer: the genuine \(h_k\) is supported on the original-heavy answer \(\eta\), where \(h_k=L_kv/p_\eta\). Its value on the other answer is zero.

For a nonnegative predictable score \(q_\lambda\), define only the original fee
\[
 \mathsf H_R(q)=E_P\sum_k h_km_\lambda q_\lambda
       =\sum_{\lambda\in\mathscr I_+}
          \mathcal W_\lambda|\mathfrak d_\lambda|q_\lambda .
 \tag{SAG5}
\]
The equality is the original predictable compensator, first for nonnegative scores. In particular \(\mathsf H_R(1)=J_{0,R}\le3\). All source probabilities below are fixed-prefix scalar scores. Full original histories and all ordered \((a,b,x,y)\) remain in SAG4--5; neither ordered target coefficient is replaced by its transpose or by a factor of two.

## 2. What the full negative allocation sector is

First work on a finite free \(D\). Let
\(\mathbb P_+=P_D^{A,C}\), \(\mathbb P_-=P_D^{A',C'}\), and \(B=E\triangle X=A\triangle C=A'\triangle C'\).
In either law let \(K_u,K_v\) be the complete components of the total positive support, \(U=K_u\cup K_v\), and \(\mathcal D_{uv}=\{u\not\leftrightarrow v\}\). These components are recomputed in the law being used.
In this finite paragraph \(\mathsf w_D(n)=\prod_e\beta_c^{n_e}/n_e!\), \(Z_T(D)=\sum_{\partial n=T}\mathsf w_D(n)\), and \(g_D(T)=Z_T(D)/Z_\varnothing(D)\). Dividing an unnormalized two-current allocation identity by \(Z_\varnothing(D)^2\) gives the source products in SAG8--9.

For a total integer current \(\mathsf n\), \(F_T(\mathsf n)\) means that every component of its positive support contains an even number of vertices of \(T\). It is exactly the feasibility of assigning boundary \(T\) to one colour. On each component with \(m\) distinguishable edge copies and \(r\) vertices, the number of assignments is \(2^{m-r+1}\) if feasible and zero otherwise. Since
\[
 \mathsf w_D(n_1)\mathsf w_D(n_2)
  =\mathsf w_D(\mathsf n)\prod_e{\mathsf n_e\choose n_{1,e}},
 \qquad n_1+n_2=\mathsf n,
\]
every feasible prescribed first-source set has the same summed unnormalized weight at that fixed total current. This is PAK3's exact integer allocation, including all source intersections.

Under the auxiliary law \(P_D^{B,\varnothing}\), all of \(B\) lies in \(U\) on \(\mathcal D_{uv}\). To check overlaps as well, count the four physical occurrences \(u,v,x,y\) before taking symmetric differences. Each component contains an even number of these occurrences. Each query-root component contains exactly one query-root occurrence, so it must contain exactly one target occurrence whenever \(\mathcal D_{uv}\) is possible. If \(x=y\) this is impossible and the event is empty. In every case both target occurrences, and hence all of \(B\), lie in \(U\). Thus the exterior initially has two vacuum currents. Integrating its allocation feasibility for \(A\setminus U\) gives exactly
\(g_{\mathrm{out}}^2=g_{D\setminus U}(A\setminus U)^2\).
The equality \(A\setminus U=S\setminus U\) uses \(E\subset U\). After allocation both exterior source sets are \(A\setminus U\); the square is not dropped.

Let \(\mathcal H=g_D(B)\). The nonnegative PAK masses are
\[
 \begin{aligned}
 M^+&=\mathcal H E_D^{B,\varnothing}
 [\mathbf1_{\mathcal D_{uv}}\mathbf1_{\{A\cap U\ne\varnothing\}}
       \mathbf1_{\{|A\cap K_u|\ {\rm even}\}}g_{\mathrm{out}}^2],\\
 M^-&=\mathcal H E_D^{B,\varnothing}
 [\mathbf1_{\mathcal D_{uv}}
       \mathbf1_{\{|A\cap K_u|\ {\rm odd}\}}g_{\mathrm{out}}^2],\\
 M^0&=\mathcal H E_D^{B,\varnothing}
 [\mathbf1_{\mathcal D_{uv}}\mathbf1_{\{A\cap U=\varnothing\}}
                              g_{\mathrm{out}}^2].
 \end{aligned}
 \tag{SAG6}
\]
The full negative sector after allocation is
\[
 \begin{aligned}
 \mathcal B^-={}&\mathcal D_{uv}\cap
 \{A\cap U\ne\varnothing,\
       |A\cap K_u|\equiv|A\cap K_v|\equiv1\pmod2\}\\
 &{}\cap F_{A\setminus U}
           (\mathsf n|_{D\setminus U}),
 \end{aligned}
\]
where the last factor is the exterior total-current feasibility event defined above. Under \(\mathbb P_-\) every component has even \(A'\)-parity. On \(\mathcal D_{uv}\), toggling \(E\) changes that parity in each of \(K_u,K_v\) once, and leaves every exterior component unchanged. Consequently the two odd parities, the hit, and exterior feasibility are automatic:
\(\mathbb P_-(\mathcal B^-\triangle\mathcal D_{uv})=0\).
**For this exact unweighted sector** the negative probability is simply that of \(\mathcal D_{uv}\). An additional path or attachment test would not become automatic.

Define
\[
 \begin{gathered}
 \mathcal B^+=\mathcal D_{uv}\cap\{A\cap U\ne\varnothing\},\qquad
 \varpi_\lambda=\mathbb P_+(\mathcal B^+),\qquad
 \varpi_{-,\lambda}=\mathbb P_-(\mathcal D_{uv}),\\
 c_\lambda^{\mathrm{conn}}=\mathbb P_+(u\leftrightarrow v).
 \end{gathered}
 \tag{SAG7}
\]
The allocation just described proves
\[
 \begin{gathered}
 M^+=\mathsf P_\lambda\varpi_\lambda,\qquad
 M^-=\mathsf Q_\lambda\varpi_{-,\lambda},\\
 M^0=\mathsf P_\lambda
    \mathbb P_+(\mathcal D_{uv},A\cap U=\varnothing),\\
 M^0+M^+-M^-=\mathsf P_\lambda-\mathsf Q_\lambda
                       =|\mathfrak d_\lambda|.
 \end{gathered}
 \tag{SAG8}
\]
For clarity the last equality is also the signed SHR7 identity with the actual heavy-post-source \(A\). It is not an assertion that either source-hit probability is monotone.

There is a second, useful part of the same allocation. On \(\{u\leftrightarrow v\}\), feasibility for \(A\) and \(A'=A\triangle E\) is identical, because both toggled vertices lie in the same component. Equal copy-allocation counts therefore give
\[
 \mathsf P_\lambda\,c_\lambda^{\mathrm{conn}}
  =\mathsf Q_\lambda\,\mathbb P_-(u\leftrightarrow v),\qquad
 c_\lambda^{\mathrm{conn}}=r_\lambda(1-\varpi_{-,\lambda}).
 \tag{SAG9}
\]
The proof is an equality at each total integer current, not a coupling order of the two sourced unions.

## 3. Exact signed gap and clipping, at one actual prefix

Suppress \(\lambda\) temporarily and write \(c=c_\lambda^{\mathrm{conn}}\). Put
\[
 z=\frac{M^0}{|\mathfrak d|},\qquad
 d_0=\frac{M^0}{\mathsf P}=(1-r)z,\qquad
 \omega=\frac{[M^+-M^-]_+}{|\mathfrak d|}=(1-z)_+ .
 \tag{SAG10}
\]
Here \(z\) is an unbounded no-hit-to-mismatch ratio; it is not SHR11's bounded coefficient \(mL/R_k\). The fraction \(\omega\) is exactly PAK6's residual fraction, with its positive part after the auxiliary mean. From SAG8--9 and the partition of the positive pair,
\[
 0\le c\le r<1,\quad 0\le d_0\le1-c,\qquad
 \varpi=1-c-(1-r)z .
 \tag{SAG11}
\]

Define a signed scalar and a nonnegative clipping correction by
\[
 \begin{gathered}
 \zeta^{\mathrm{gap}}
    =\frac r{1-r}(\varpi-\varpi_-)=c-rz,\\
 \kappa^{\mathrm{gap}}
    =c-\omega+\varpi=rz-(z-1)_+
    =\begin{cases}
        rz,&0\le z\le1,\\
        1-(1-r)z,&z>1.
      \end{cases}
 \end{gathered}
 \tag{SAG12}
\]
The notation \(\zeta^{\mathrm{gap}}\) is distinct from the parity-cylinder factor \(\zeta_F\); \(\kappa^{\mathrm{gap}}\) is distinct from the original target-correlation process \(\kappa_k\). The two expressions for \(\kappa^{\mathrm{gap}}\) agree at \(z=1\).

The following inequalities are all pointwise on the positive-mismatch support:
\[
 \begin{gathered}
 0\le\kappa^{\mathrm{gap}}\le\min\{1,z\},\qquad
 \kappa^{\mathrm{gap}}\le rz,\qquad
 (z-1)_+\le rz,\\
 (\zeta^{\mathrm{gap}})_+\le c,\qquad
 (\zeta^{\mathrm{gap}})_-\le rz,\\
 \omega-\varpi=\zeta^{\mathrm{gap}}+(z-1)_+,\qquad
 (\omega-\varpi)_+=(\zeta^{\mathrm{gap}})_+ .
 \end{gathered}
 \tag{SAG13}
\]
For \(z\le1\) these follow directly from SAG12. For \(z>1\), \(d_0\le1\) gives \(1-(1-r)z\ge0\) and \(z-1\le rz\); the nonnegative \(\varpi\) in SAG11 gives \(c-rz\le1-z<0\). Hence both positive parts in the last identity are zero. No bound on \(r/(1-r)\) is asserted, and \(\zeta^{\mathrm{gap}}\) can be large in magnitude before averaging.

## 4. Establish both sign budgets before any signed full-history sum

The two nonnegative original budgets are
\[
 \mathsf H_R(1)=J_{0,R}\le3,\qquad
 \mathsf H_R(z)=
       \sum_{\lambda\in\mathscr I_+}\mathcal W_\lambda M^0_\lambda
       =:\mathcal N_{R,+}^0\le t^{-2}\ell_R .
 \tag{SAG14}
\]
The second identity is only over \(\mathscr I_+\). SHR's full \(\mathcal N_R^0\) may also contain zero-mismatch indices with \(M^0>0\); thus \(\mathcal N_{R,+}^0\le\mathcal N_R^0\), not an automatic equality with it.

Here is the exact inherited ordinary-loss payment with its normalizers present. Set
\[
 C^{EX}=g_D(E\triangle X)-g_D(E)g_D(X)\ge0,\qquad
 \Delta=G_H(x,y)-G_D(x,y)=tC^{EX}/d .
\]
SHR10 gives \(M^0\le g_D(A)^2C^{EX}\) and \(g_D(A)\le s/t\). Its proof keeps the actual no-hit exterior: \(g_{\mathrm{out}}\le g_D(A)\), while the real edge and GKS give the last source bound. The original ordinary covariance-loss measure is
\[
 \begin{aligned}
 d\mathsf L_R(\lambda)
  &=\mu_k(\beta_k)\frac{w_xw_y}{V}\Delta\\
  &=\frac{w_aw_bw_xw_y}{V^2}
       t^{n_k+1}d\,\zeta_{F+e}^2ss_2C^{EX},
       \qquad \sum_{\rm ordinary\ indices}d\mathsf L_R=\ell_R\le\delta_R .
 \end{aligned}
\]
Multiplying by SAG4, and using \(R_k=s'/(G_0s)\), proves, including \(C^{EX}=0\) without division,
\[
 \mathcal W_\lambda M^0_\lambda
 \le \frac{m_\lambda L_k/R_k}{d}\,
             \frac{g_D(A)^2}{s^2}\,d\mathsf L_R(\lambda)
 \le t^{-2}d\mathsf L_R(\lambda).
 \tag{SAG15}
\]
This is the SHR11 payment, not a new estimate of a source-free occupation sum. In particular \(G_0Lm_\lambda/s'\), \(s_2\), both source sums \(N,N'\) and both parity-cylinder factors have been retained. Summation is nonnegative.

Applying SAG13 to SAG14 now establishes, before defining any signed integral,
\[
 \begin{gathered}
 \mathsf H_R((\zeta^{\mathrm{gap}})_+)\le J_{0,R},\qquad
 \mathsf H_R((\zeta^{\mathrm{gap}})_-)\le\mathcal N_{R,+}^0,\\
 \mathsf H_R(|\zeta^{\mathrm{gap}}|)
      \le J_{0,R}+\mathcal N_{R,+}^0\le3+t^{-2}\ell_R,\\
 \mathsf H_R(\kappa^{\mathrm{gap}})\le\mathcal N_{R,+}^0,\qquad
 \mathsf H_R((z-1)_+)\le\mathcal N_{R,+}^0 .
 \end{gathered}
 \tag{SAG16}
\]
Every score is predictable. These bounds require no second moment, no initial \(L^p\) hypothesis and no mean-lifetime estimate.

Only after SAG16, for any predictable \(0\le f_\lambda\le1\), the following signed identity is a finite, absolutely convergent prefix sum:
\[
 \begin{aligned}
 \mathsf H_R(f\zeta^{\mathrm{gap}})
 &=\sum_{\lambda\in\mathscr I_+}
       \mathcal W_\lambda\mathsf Q_\lambda
                         f_\lambda(\varpi_\lambda-\varpi_{-,\lambda})\\
 &=\mathsf H_R(fc)
       -\sum_{\lambda\in\mathscr I_+}
                 \mathcal W_\lambda f_\lambda r_\lambda M^0_\lambda .
 \end{aligned}
 \tag{SAG17}
\]
Indeed the sum of absolute values in the first line is exactly
\(\mathsf H_R(f|\zeta^{\mathrm{gap}}|)\).
Its unabridged coefficient is
\[
 \mathcal W_\lambda\mathsf Q_\lambda
 =\frac{w_aw_bw_xw_y}{V^2}\,
 t^{n_k+1}\zeta_{F+e}^2s_2
 \frac{G_0L_km_\lambda}{s'}\,g_D(A')g_D(C').
\]
The coefficient without the difference of the two probabilities is not an actual mismatch fee. Neither \(\sum\mathcal W\mathsf Q\) nor the separate sums with \(\varpi\) and \(\varpi_-\) are proved finite here. SAG17 subtracts the probabilities at each fixed prefix before summation; it does not subtract infinite carrier masses or establish absolute integrability of an enlarged signed current integrand.

Two direct consequences, still in the same original mean, are
\[
 \begin{gathered}
 0\le\mathsf H_R(fc)
       -\mathsf H_R(f(\zeta^{\mathrm{gap}})_+)
   =\mathsf H_R(f\min\{c,rz\})\le t^{-2}\ell_R,\\
 \mathsf H_R(f\omega)=\mathsf H_R(f\varpi)
       +\mathsf H_R(fc)-\varepsilon_f,\qquad
 \varepsilon_f:=\mathsf H_R(f\kappa^{\mathrm{gap}})
                    \in[0,t^{-2}\ell_R].
 \end{gathered}
 \tag{SAG18}
\]
Thus the ordinary budget pays a correction to a connected-sector mean. It does not pay that mean itself.

## 5. Apply the identity to the unchanged original attachment completion

Retain PAK8--16's count-level original extension. At the actual heavy first answer and actual second answer \(\epsilon\in\{0,1\}\), put \(T_\epsilon=S_2\triangle\epsilon E\). Then
\[
 \begin{gathered}
 p^{(2)}_\epsilon=\frac{t^\epsilon g_D(T_\epsilon)}{d s_2},\\
 \Pi_\lambda^{\mathrm{orig}}
 =\sum_{\epsilon=0}^1p^{(2)}_\epsilon
       Q_{\lambda,\eta,\epsilon}\otimes P_D^A\otimes P_D^{T_\epsilon},
 \qquad
 \widetilde\Pi_\lambda
       =\Pi_\lambda^{\mathrm{orig}}\otimes P_D^C .
 \end{gathered}
 \tag{SAG19}
\]
Here \(Q_{\lambda,\eta,\epsilon}\) is the product of the actual queried magnitude laws
\(\mathbf1_{\{j\equiv\varepsilon_e\ (2)\}}\beta_c^j/[j!\phi_{\varepsilon_e}(\beta_c)]\),
with \(\phi_0=\cosh,\phi_1=\sinh\), for each exposed colour-edge parity \(\varepsilon_e\).
Gluing these queried counts to the remaining currents restores the original boundaries \((a\triangle b,\varnothing)\) and every original answer. Future NS answers are the parities of these same currents. The first \(P_D^A\) current is shared with the test pair \(P_D^{A,C}\); the actual second current is \(P_D^{T_\epsilon}\), never \(P_D^C\). The independent test \(C\)-current is not added to the original complete generating component \(K\).

This is PAK's original full-count marginal, not a new law. In particular the factor \(s_2\) cancels only against its actual normalized \(p^{(2)}_\epsilon\) when that answer is fixed; summing \(\epsilon\) restores it. The counts and the true heavy answer stay present for every future-\(K\) comparison. The extension can be made simultaneously at all actual eligible prefixes by attaching the prescribed independent test draws to the already sampled full original currents.

Use PAK17's same \(T_L\): inside \(U\), a positive path of the shared original first current goes from some vertex of \(A\cap U\) into \(Q_L(x)\cup Q_L(y)\). It is a coloured path, not a path using the test current. Let
\[
 f_{\lambda,L}
 =\begin{cases}
     \mathbb P_+(\mathcal B^+\cap T_L)/\varpi_\lambda,
                                           &\varpi_\lambda>0,\\
     0,&\varpi_\lambda=0.
   \end{cases}
 \tag{SAG20}
\]
This is a predictable scalar in \([0,1]\), defined even if the residual fraction is zero. No conditional law on a null \(\mathcal B^+\) is requested.

All the following original or carrier fees are finite. In this section \(f=f_{\lambda,L}\):
\[
 \begin{gathered}
 \mathcal C_{\mathrm{attach}}=\mathsf H_R(f\omega),\qquad
 \mathcal P_{\mathrm{attach}}=\mathsf H_R(f\varpi\omega),\\
 \mathcal U_{\mathrm{RN}}
      =\mathcal C_{\mathrm{attach}}-\mathcal P_{\mathrm{attach}}
      =\mathsf H_R(f\omega(1-\varpi))\ge0,\\
 \mathcal B_{\mathrm{attach}}:=\mathsf H_R(f\varpi),\qquad
 \mathcal K_{\mathrm{conn}}:=\mathsf H_R(fc)\in[0,J_{0,R}].
 \end{gathered}
 \tag{SAG21}
\]
The first three are exactly PAK20's unweighted allocated attachment, paid canonical residual attachment and nonnegative RN remainder. To verify their identification, PAK's carrier has density \(\mathbf1_{\mathcal B^+}/\varpi\) relative to its canonical residual completion. The conditional probability of \(T_L\) in that carrier is \(f\), whereas the unchanged original extension gives probability \(\varpi f\). This proves SAG21 without using a predictable compensator inside a future indicator.

The new baseline \(\mathcal B_{\mathrm{attach}}\) is also an actual original-completion subfee:
\[
 \mathcal B_{\mathrm{attach}}
   =E_{\widetilde P}\sum_k h_km_\lambda
                         \mathbf1_{\mathcal B^+_\lambda}\mathbf1_{T_L}
   \le\min\{J_{0,R},\Lambda b_R(L)\},\qquad
 b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
 \tag{SAG22}
\]
Here the actual post-answer source \(A\) lies in the original queried positive rooted core. Hence \(\mathcal B^+\cap T_L\) implies
\(\operatorname{dist}_\infty(\{x,y\},K)\le L\).
The same original \(K\) is used at all prefixes, and the extension preserves its law. Pull back the original cap
\(\sum_k h_k\le\mathbf1_{\mathcal A}\min\{\xi,\Lambda\}\)
to this full-current space and multiply by that single event. CGN7's bound, which also bounds the larger radius-\(L+1\) event, proves SAG22. No compensator is inserted into this future score. The baseline is a subfee of \(h m\); it is not in general a subfee of \(h m\omega\), and it must be distinguished from \(\mathcal P_{\mathrm{attach}}\).

Taking \(f=f_L\) in SAG18 yields
\[
 \begin{gathered}
 \mathcal C_{\mathrm{attach}}
   =\mathcal B_{\mathrm{attach}}
           +\mathcal K_{\mathrm{conn}}-\varepsilon_L,\qquad
 0\le\varepsilon_L\le t^{-2}\ell_R,\\
 -t^{-2}\ell_R\le
       \mathcal C_{\mathrm{attach}}-\mathcal K_{\mathrm{conn}}
                         \le\Lambda b_R(L).
 \end{gathered}
 \tag{SAG23}
\]
There is a stronger comparison for the RN remainder itself which needs no neighbourhood error. At each prefix,
\[
 \omega(1-\varpi)-c
      =\varpi(1-\omega)-\kappa^{\mathrm{gap}}.
\]
Both quantities on the right before subtraction belong to \([0,\min\{1,z\}]\): for \(z\le1\), \(1-\omega=z\); for \(z>1\), \(1-\omega=1\). SAG13 handles \(\kappa^{\mathrm{gap}}\). Thus
\[
 \boxed{\quad
 \mathsf H_R\!\left(f\left|\omega(1-\varpi)-c\right|\right)
         \le\mathcal N_{R,+}^0\le t^{-2}\ell_R,\qquad
 |\mathcal U_{\mathrm{RN}}-\mathcal K_{\mathrm{conn}}|
         \le t^{-2}\ell_R .
 \quad}
 \tag{SAG24}
\]
The quantities being compared are finite: \(\mathcal U_{\mathrm{RN}}\le\mathcal R_R^{\mathrm{post}}\le J_{0,R}\le3\) and \(\mathcal K_{\mathrm{conn}}\le J_{0,R}\). There is no subtraction of divergent positive masses.

The factor \(f_{\lambda,L}c_\lambda^{\mathrm{conn}}\) is **not identified with an original-\(K\) event**. The conditional kernel \(f\) comes from the disconnected, source-hit sector \(\mathcal B^+\); \(c\) is the connection probability in the unconditioned positive source pair. Those two sectors are disjoint on a single pair sample. Their product is a product of fixed-prefix probabilities, not their joint event. Neither an independent replication nor the connected event itself has been shown to produce the original attachment required by SAG22. Therefore the completed cap and \(P(\mathrm{Bad}_L)\) cannot be applied to \(\mathcal K_{\mathrm{conn}}\) on the basis of this algebra.

At the already available logarithmic radius, \(\Lambda=\delta_R^{-\theta}\), \(0<\theta<1\), SAG22 is \(O(\delta_R^{1-\theta}\log^3(1/\delta_R))\). Together with \(\ell_R\le\delta_R\), SAG23--24 compare the fees up to vanishing errors along the same positive-deficit collapse family. They do not prove that any of \(\mathcal U_{\mathrm{RN}},\mathcal C_{\mathrm{attach}},\mathcal K_{\mathrm{conn}}\) tends to zero. No radius or original hypothesis is reselected here.

## 6. Boundary conventions and passage

The precise support conventions used above are as follows.

| Case | Exact interpretation |
|---|---|
| Supported nonbridge with positive mismatch | All \(g_D(A),g_D(C),g_D(A'),g_D(C')\) are strictly positive; \(0<\mathsf Q<\mathsf P\). All displayed normalized laws and ratios exist. |
| Heavy tie \(\mathfrak d=0\) | The original actual loss is zero. Ratios \(z,r/(1-r)\) and their new cost summands are not evaluated there. The source laws may still exist and \(M^0\) may be positive; SAG14 keeps this distinction. |
| Answered common bridge | Its two laws give the same forced first answer and zero disagreement. A target-separating answer is outside \(\nu\le T\). Neither case is charged through a nonbridge source ratio. |
| A formal zero \(\mathsf P\) after heavy orientation | Since \(\mathsf P\ge\mathsf Q\ge0\), both products are zero and the determinant is zero. No normalized law with that infeasible source is requested. Such an index is absent from \(\mathscr I_+\). |
| A formal \(0=\mathsf Q<\mathsf P\) | This cannot occur on the actual nonbridge support. In the finite unnormalized allocation identity its negative mass and connected mass are zero. One may set \(r=0,c=0,z=1-\varpi\in[0,1]\), so \(\omega=\varpi\) and \(\kappa^{\mathrm{gap}}=0\), but one must not define an infeasible normalized minus law or interpret \(\varpi_-\). The normalized SAG12 gap formula is not asserted there. |
| \(\varpi=0\) | Then \(M^+=0\), the residual \(\omega=0\), and \(f_L=0\). Every attachment fee and \(\mathcal K_{\mathrm{conn}}\) contribution at this index is zero. There is no conditioning on a null event. |
| \(A=\varnothing\) | \(\mathcal B^+\) is empty. The opposite first source is \(E\); component parity forces \(u,v\) into one first-current component, so \(\varpi_-=0\). Hence \(z=1,\omega=\varpi=0,c=r,\zeta^{\mathrm{gap}}=0,\kappa^{\mathrm{gap}}=r\), and \(f_L=0\). |
| \(C=\varnothing\), \(A=C\), or intersections among the sources | Use the displayed symmetric differences exactly. An empty test source is dictated by SAG3, not a vacuum reset. Equal sources still denote two independent currents. Feasibility and the connected allocation count require no source disjointness. |
| Repeated physical marks | Repetitions are retained in both ordered Gaussian priors. For \(x=y\), \(a_i=b_i\) and the mismatch is zero. For \(a=b\), the nominal algorithm completes at zero and has no queried fee, while its original complete \(K\) remains defined. Other overlaps are handled as sets by symmetric difference. The endpoints \(u,v\) of a lattice edge are distinct. |
| A queried root already in \(A\) | If \(u\in A\) or \(v\in A\), the no-hit event is impossible and \(M^0=z=0\). Then \(\omega=1,\varpi=1-c,\kappa^{\mathrm{gap}}=0\), so the RN score equals \(fc\) exactly. This does not make the hit distant or rare. |

These boundary facts use the finite source sets of the actual prefix. They neither construct a full-cubic/full-Gaussian counterexample nor assert an obstruction to the original research problem. The zero-source algebra outside \(\mathscr I_+\) is included only to state where normalized probabilities may not be used; it is not a new experiment or a new budget.

All allocation equalities are first proved on a finite free graph. At a fixed critical prefix, use PAK's established fixed-source and fixed finite-deletion construction through KS/SG. The complete components meeting the finitely many sources and query roots are finite, their countable complete rooted data pass in total variation, and the integer allocation kernel is a function of those data. The events in SAG6--9 and the coloured attachment event are thereby identified in the critical laws with their original source normalizers and exterior square. No infinite partition-function ratio is taken. Probability values are first defined in the critical law; only then are the strict heavy sign and the ratios on their positive support evaluated.

At fixed \(R\), restore the full summable Gaussian only after this fixed-source construction. The original fees and SAG14--16 are summed nonnegatively first. The absolute bounds then permit exactly the signed fixed-prefix sum SAG17 and the finite differences SAG18/23/24. No claim is made about absolute summability before the source-current expectations, about \(\sum\mathcal W\mathsf Q\), or about an infinite-horizon finite-volume interchange. The nominal likelihood is not extended beyond its original observation.

## 7. Source and status boundary

The direct mathematical inputs are the immutable frozen PAK main (306 LF), SHR main (322 LF), and CGN main (193 LF). They were freshly read in full for this successor; initial truncated combined displays were completed by the subsequent explicit PAK full read and SHR LF100--232 read. This totals 821 unique direct-source lines. Their source ledgers were earlier fully read in this same author session; this successor recomputed their identities and inspected only their top-level structure, not a fresh full semantic read.

| Direct frozen source | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| p49-post-answer-allocation-original-completion.md | 28275 / 306 | 97719f2cf355dfbc50407d382cc0f6b18bfb36c15bf498e625f010aa07e261e8 | 0d61dc4531128255c0ea20e5c87cb46593c2f1cd |
| p48-signed-post-answer-source-hit.md | 21976 / 322 | 4f3b5d2b732f2dde202ec39f67cbe1ec6d27886a8de5e2c3c8b877d0173a17d0 | ca478f4a25da407df7b7176eed08f55fbb4b8b24 |
| p47-capped-original-target-neighbourhood.md | 14861 / 193 | e1f9319f2c4d8fa8f5e7308321b36ae65b14b46610bf06b21c197a08acfb35a9 | 4e6934acc869258f221bc9c9e3b3313378217c04 |

The source ledger binds these exact files and their ledgers, with the previously read SG/OC/KS/SP ancestry and newly recomputed local identities clearly distinguished from fresh body reads. No new external primary paper, peer theorem, numerical example, simulation or mathematical checker was used. The bounded SAG-label search returned no match in the selected own work and three direct mains; it was not a universal deduplication claim.

The new calculation pays the signed allocation correction and identifies its remaining bounded mean. It does not pay the complementary PAK carrier, prove a positive lower bound for \(J_{0,R}\), or make controlling this one source fee equivalent to the original O3 obligation. The original \(n_A\), full Gaussian priors, actual \(h\), stopping and original lower-bound moment hypotheses remain as before. All O1--O5 obligations remain open. No independent-review, adoption or publication result for this new target is asserted.

