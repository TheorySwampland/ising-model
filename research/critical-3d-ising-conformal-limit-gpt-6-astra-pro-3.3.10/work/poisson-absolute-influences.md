# Absolute trajectory influences and Gevrey bounds at low interlacement intensity

Unit **Ising 3.3.10**, batch **B42 / PAI42**, 2026-10-13 UTC. **Mathematical adoption complete: one full independent noncontributor review, scoped PASS with zero mathematical R1.** Contributors are **/root** and **/root/protected_patterns_continuation**; the sole reviewer is **/root/batch42_independent_review**. Root actually received the complete review175 and handoff398 by 2026-10-12 23:46:29 UTC; the writing author did so by 23:46:40 UTC, and root received the complete 154-LF author receipt by 23:58:23 UTC. The mathematical inputs remain the primary DRS low-intensity theorem and the published PWS39 proof at commit 54ab23a3a690e6184f685e2f95419444d56e91ce. Only this paragraph and the final adoption paragraph changed. Reception and integration add zero independent votes. Actual B42 publication awaits remote write and readback. The original problem remains **OPEN**.

## 1. Result and its precise scope

We work with ordinary random interlacements on the original lattice \(\mathbb Z^3\), in the directed-edge-rate-one normalization. Let \(F_\infty(\omega)\) indicate that the origin belongs to no infinite vacant component of the complete trajectory cloud \(\omega\), with an occupied origin counted as failure, and set \(q(u)=E_uF_\infty\). For a whole trajectory \(v\), write \(\Delta_vF(\omega)=F(\omega+\delta_v)-F(\omega)\).

The primary small-level finite-cluster tail supplies constants \(b,A,a>0\) and an exponent that we may weaken to a fixed \(0<\eta<1\). For every \(0<b_0<b\), the proof below gives constants \(C_0,K<\infty\), independent of the integer \(m\ge1\) and \(u\in[0,b_0]\), such that
\[
\sup_{0\le u\le b_0}
 E_u\int_{(W^*)^m}
 \left|\Delta_{v_1}\cdots\Delta_{v_m}F_\infty(\omega)\right|
 \,\nu_g^{\otimes m}(d\mathbf v)
 \le C_0K^m(m!)^{1/\eta}.
\tag{PAI1}
\]
Thus these are absolutely convergent integrals over the complete trajectory measure, and
\[
q^{(m)}(u)=
 E_u\int_{(W^*)^m}
 \Delta_{v_1}\cdots\Delta_{v_m}F_\infty(\omega)
 \,\nu_g^{\otimes m}(d\mathbf v),
\qquad 0\le u\le b_0.
\tag{PAI2}
\]
At zero the derivatives are the compatible right derivatives established in PWS39, and the base cloud is empty. At positive intensity, absolute integrability is in the joint measure \(P_u\otimes\nu_g^{\otimes m}\); it implies almost surely absolute convergence of the inner integral for each fixed pair \(u,m\).

In particular \(q\) is Gevrey of order \(s=1/\eta>1\) on each such interval, in the sense of uniform bounds on all ordinary derivatives together with their right endpoint values. There is no asserted extension to negative intensities. With \(\beta=\eta/(1-\eta)\), the Taylor polynomial of degree \(n(u)-1\), where
\[
n(u)=\left\lfloor(2Ku)^{-\beta}\right\rfloor,
\tag{PAI3}
\]
has error at most \(C\exp(-c u^{-\beta})\) for sufficiently small positive \(u\). The same conclusions hold for the finite-vacant-component probability \(f(u)=q(u)-(1-e^{-u/\gamma})\), where \(\gamma=g(0)\). The chosen tail exponent and Gevrey order are not asserted optimal. No analyticity or convergence of the infinite Taylor series is claimed.

The new estimate is an unsigned bound on differences of finite-window add-one kernels. The finite Poisson derivative formula is proved before passage to the full measure; absolute integrability is proved before Fubini is used for the infinite-volume formula.

## 2. Actual trajectory law and the two inputs

Let \(G_{\rm SRW}\) be the discrete-time simple-random-walk Green function. Our continuous-time walk jumps at rate one along each directed nearest-neighbor edge, and hence
\[
g=\frac16G_{\rm SRW},\qquad
\operatorname{cap}_g=6\operatorname{cap}_{\rm SRW},\qquad
\nu_g=6\nu_{\rm SRW}.
\tag{PAI4}
\]
Native intensity \(u\) therefore means standard interlacement level \(6u\). An atom \(v\in W^*\) is a complete transient doubly infinite nearest-neighbor trajectory modulo time shift, including all its returns. For the closed lattice box \(Q_L=\{x:\|x\|_\infty\le L\}\), integer \(L\ge1\), put
\[
E_L=\{v\in W^*:\operatorname{range}(v)\cap Q_L\ne\varnothing\},
\quad
\mu_L=\nu_g|_{E_L},\quad
c_L=\nu_g(E_L)=\operatorname{cap}_g Q_L.
\tag{PAI5}
\]
The sets \(E_L\) increase to \(W^*\) and have finite measure, so \(\nu_g\), and every finite product of it, are sigma finite. The cloud at intensity \(u\) is the actual Poisson point process with intensity \(u\nu_g\). Its restriction to \(E_L\) is finite almost surely and, conditional on its count, has independent atom law \(\mu_L/c_L\), independent of \(u\). The cloud is countable, since it is the union of these finite restrictions. All add-one operations retain trajectory multiplicities.

We use the configuration space of counting measures having finite restriction to each \(E_L\). It contains the cloud with probability one and is preserved by adding finitely many trajectories. Hitting indicators of a vertex, finite-window connectivity, and their countable limits are measurable in the resulting configuration sigma field.

Write \(\partial_{\rm int}Q_L\) for its internal vertex boundary. Define
\[
F_L(\omega)=
\mathbf1\{0\text{ has no vacant path inside }Q_L
                  \text{ to }\partial_{\rm int}Q_L\}.
\tag{PAI6}
\]
If \(0\) is visited, this indicator equals one. It depends only on the entire trajectories in \(E_L\); replacing them by their first excursions would change the model. A path reaching the boundary of a larger box first reaches that of a smaller box. Moreover, a vacant origin component reaches every such boundary exactly when it is infinite. Consequently, for every configuration in the stated space, including after any finite collection of insertions,
\[
F_L\uparrow F_\infty
=\mathbf1\{0\text{ belongs to no infinite vacant component}\},
\qquad q_L(u):=E_uF_L\uparrow q(u).
\tag{PAI7}
\]
No uniqueness assertion about infinite vacant components is needed here.

The first input is DRS, Theorem 1.1 and Corollary 1.2, in their uniform small standard-level range, with the definitions and trajectory law of Sections 2.1–2.3. If \(F_\infty-F_L=1\), the origin is vacant and has a finite vacant component of diameter at least \(L\). The cited tail therefore yields some \(\eta_*>0\) and, after the conversion (PAI4), constants \(b,A,a>0\) such that
\[
0\le q(u)-q_L(u)\le A e^{-aL^\eta},
\qquad 0\le u\le b,\quad L\ge1,
\tag{PAI8}
\]
where we fix any \(0<\eta<1\) with \(\eta\le\eta_*\), enlarging constants if necessary. In particular \(6b\) is within the standard uniform range. At \(u=0\) both probabilities vanish, so this endpoint is included. We invoke the stated primary theorem, rather than claim a new proof of its renormalization argument.

For clarity the needed capacity bound follows directly from the same primary potential theory. Its actual equilibrium measure \(e_{Q_L}^g\) is nonnegative and satisfies the last-exit identity at \(0\). The three-dimensional Green lower bound gives \(g(0,y)\ge c/L\) for \(y\in Q_L\), with a fixed \(c>0\) for \(L\ge1\). Hence
\[
1=\sum_{y\in Q_L}g(0,y)e_{Q_L}^g(y)
\ge \frac cL\operatorname{cap}_g Q_L,
\quad c_L\le A_0L,\quad c_{2L}\le CL,
\qquad C:=2A_0.
\tag{PAI9}
\]
This uses the actual nonnegative equilibrium measure, not a generic positive-definite matrix argument.

The second input is the published PWS39 result: \(q\) is \(C^\infty\) throughout this low-level interval, with compatible right derivatives at zero, and for each fixed integer \(m\), \(q_L^{(m)}\to q^{(m)}\) uniformly on every \([0,b_0]\subset[0,b)\). PWS39 paid this through finite Poisson differentiation, one-sided interpolation, dyadic convergence, and the fundamental theorem of calculus. It did not assert absolute convergence of the full \(\nu_g^{\otimes m}\) integral or any bound uniform in \(m\). We use its derivative convergence only after establishing a new absolute bound.

## 3. A complete finite Poisson add-one formula

For \(m\ge1\) and \([m]=\{1,\ldots,m\}\), define
\[
K_{m,L}(\omega;\mathbf v)=
\sum_{S\subseteq[m]}(-1)^{m-|S|}
 F_L\left(\omega+\sum_{i\in S}\delta_{v_i}\right).
\tag{PAI10}
\]
If some \(v_i\notin E_L\), pair subsets that differ only in \(i\). In each pair the two values of \(F_L\) agree, so \(K_{m,L}=0\). Therefore
\[
\operatorname{supp}_{\mathbf v}K_{m,L}\subseteq E_L^m,
\qquad |K_{m,L}|\le2^m,\qquad
E_u\int|K_{m,L}|\,d\nu_g^m\le(2c_L)^m.
\tag{PAI11}
\]
Here and below \(\nu_g^m\) denotes the product measure, not a convolution. This support cancellation is applied before any unused insertion coordinate is integrated.

Let \(T_1,T_2,\ldots\) be independent with law \(\mu_L/c_L\), and let
\[
a_n=E\,F_L\left(\sum_{i=1}^n\delta_{T_i}\right),\qquad 0\le a_n\le1.
\]
The empty sum defines \(a_0\). With \(c=c_L>0\), the finite Poisson count law gives
\[
q_L(u)=e^{-cu}\sum_{n=0}^{\infty}a_n\frac{(cu)^n}{n!}.
\tag{PAI12}
\]
This scalar series defines an entire function; each fixed derivative converges locally uniformly, by the exponential-series bound and \(0\le a_n\le1\). If \((\nabla a)_n=a_{n+1}-a_n\), differentiation once gives \(c e^{-cu}\sum_n(\nabla a)_n(cu)^n/n!\). Iterating this finite-order calculation yields
\[
q_L^{(m)}(u)
=c^m e^{-cu}\sum_{n=0}^{\infty}(\nabla^m a)_n\frac{(cu)^n}{n!},
\quad
(\nabla^m a)_n=\sum_{j=0}^m(-1)^{m-j}\binom mj a_{n+j}.
\tag{PAI13}
\]
Conditional on a base count \(n\), integration of a term of (PAI10) having \(|S|=j\) against \(\mu_L^m\) gives \(c^m a_{n+j}\): the \(m-j\) unused coordinates contribute \(c^{m-j}\), and the \(j\) used coordinates together with the \(n\) base atoms have the stated independent, level-independent law. Summing the \(\binom mj\) terms, then averaging the base count, proves
\[
q_L^{(m)}(u)=E_u\int K_{m,L}(\omega;\mathbf v)\,\nu_g^m(d\mathbf v),
\qquad u\ge0.
\tag{PAI14}
\]
The deterministic bound (PAI11) justifies every integral and rearrangement in this calculation. The formula holds at zero by the same series, without division by \(u\). The unrestricted notation on the right is legitimate precisely because of the finite support already proved. No infinite-volume differentiation formula has been assumed.

## 4. Nonnegative Poisson coefficients pay for an unsigned difference

Put \(\delta_L=F_{2L}-F_L\). By (PAI7), this is a nonnegative indicator determined by trajectories in \(E_{2L}\), and (PAI8) gives
\[
0\le E_u\delta_L=q_{2L}(u)-q_L(u)\le A e^{-aL^\eta},
\qquad 0\le u\le b.
\tag{PAI15}
\]
It is not necessary that \(\delta_L\) be monotone under insertions. Its pointwise nonnegativity is the property used below.

Fix \(0<b_0<b\), and for \(j\ge0\) set
\[
A_{j,L}(u)=\int
 E_u\delta_L\left(\omega+\sum_{i=1}^j\delta_{v_i}\right)
 \,\mu_{2L}^{\,j}(d\mathbf v)\ge0.
\tag{PAI16}
\]
The convention at \(j=0\) is \(A_{0,L}(u)=E_u\delta_L\). This term generally does not vanish at positive \(u\). Add independently a finite Poisson cloud of intensity \(h\mu_{2L}\). On \(E_{2L}\) its superposition with the base cloud has exactly the ordinary law at intensity \(u+h\). The count expansion and nonnegative summation therefore give
\[
E_{u+h}\delta_L
=e^{-c_{2L}h}\sum_{j=0}^{\infty}\frac{h^j}{j!}A_{j,L}(u).
\tag{PAI17}
\]
Atoms outside \(E_{2L}\) cannot affect this identity. The restriction and the atom law are fixed before varying \(u\) or \(h\).

Choose once for this compact interval
\[
H=\min\{b-b_0,\ a/(2C),\ 1\}>0,\qquad
h_L=HL^{\eta-1},\qquad d=a/2.
\tag{PAI18}
\]
Since \(0<\eta<1\) and \(L\ge1\), \(0<h_L\le H\le b-b_0\). In particular \(u+h_L\le b\) even at \(u=b_0\), and
\(c_{2L}h_L\le CHL^\eta\le aL^\eta/2\).
Every term in (PAI17) is nonnegative. Isolating the \(j\)-th term and then using (PAI15) at \(u+h_L\) proves, simultaneously for all \(j\ge0\),
\[
A_{j,L}(u)
\le j!h_L^{-j}e^{c_{2L}h_L}E_{u+h_L}\delta_L
\le A j!H^{-j}L^{j(1-\eta)}e^{-dL^\eta},
\qquad 0\le u\le b_0.
\tag{PAI19}
\]
At zero \(A_{0,L}(0)=\delta_L(\varnothing)=0\), but (PAI19) and the following sums retain \(j=0\). No cancellation of signed coefficients or conditional regularity claim enters this estimate.

Now \(K_{m,2L}-K_{m,L}=\Delta_{v_1}\cdots\Delta_{v_m}\delta_L\). If any inserted coordinate avoids \(E_{2L}\), the subset terms cancel in pairs. Only after restricting the integral to \(E_{2L}^m\), take the absolute value and use \(\delta_L\ge0\). Tonelli and symmetry of the \(m\) insertion coordinates give
\[
\begin{aligned}
E_u\int|K_{m,2L}-K_{m,L}|\,d\nu_g^m
&\le \sum_{j=0}^m\binom mj c_{2L}^{m-j}A_{j,L}(u)\\
&\le A e^{-dL^\eta}
 \sum_{j=0}^m\frac{m!}{(m-j)!}
 C^{m-j}H^{-j}L^{m-j\eta}.
\end{aligned}
\tag{PAI20}
\]
The factor \(c_{2L}^{m-j}\) integrates unused coordinates over a finite region. It is never the total mass of the full trajectory space. The displayed refined sum will be essential for the all-order bound.

For convergence at each fixed order a weaker consequence is convenient. Since \(L^{m-j\eta}\le L^m\) and \(j!\le m!\),
\[
\sup_{0\le u\le b_0}
 E_u\int|K_{m,2L}-K_{m,L}|\,d\nu_g^m
\le A m!B^mL^m e^{-dL^\eta},
\qquad B=C+H^{-1}.
\tag{PAI21}
\]
All constants in (PAI19)–(PAI21), apart from the displayed powers and factorials, are independent of \(j,m,u,L\).

## 5. Full-measure absolute convergence and every integer cutoff

Fix \(u\in[0,b_0]\) and an integer \(m\ge1\). Work in the genuine sigma-finite product measure \(P_u\otimes\nu_g^m\). For any starting integer \(L\ge1\), (PAI21) is summable over \(L,2L,4L,\ldots\). Together with (PAI11) this makes \(K_{m,2^nL}\) a Cauchy sequence in that \(L^1\) space.

For every base configuration under consideration and every finite inserted tuple, (PAI7) holds separately for the finitely many subsets of that tuple. Consequently the pointwise limit is the actual kernel
\[
K_{m,\infty}(\omega;\mathbf v)
=\sum_{S\subseteq[m]}(-1)^{m-|S|}
 F_\infty\left(\omega+\sum_{i\in S}\delta_{v_i}\right)
=\Delta_{v_1}\cdots\Delta_{v_m}F_\infty(\omega).
\tag{PAI22}
\]
For completeness, telescope to \(2^nL\) and use Fatou on the absolute difference from \(K_{m,L}\). This both identifies the \(L^1\) limit with (PAI22) and gives
\[
\sup_{0\le u\le b_0}
 E_u\int|K_{m,\infty}-K_{m,L}|\,d\nu_g^m
\le A m!B^m
 \sum_{n=0}^{\infty}(2^nL)^m e^{-d(2^nL)^\eta}.
\tag{PAI23}
\]
In particular the full kernel is absolutely integrable, since \(K_{m,L}\) is. This argument does not differentiate an infinite Poisson cloud.

There is an explicit fixed-order bound for every integer \(L\), not just powers of two. Let
\(M_m=\sup_{t\ge1}t^m e^{-(d/2)t^\eta}<\infty\).
For \(L\ge1\) and \(n\ge0\),
\[
(2^nL)^m e^{-d(2^nL)^\eta}
\le M_m e^{-(d/2)2^{n\eta}L^\eta}
\le M_m e^{-(d/4)L^\eta}e^{-(d/4)2^{n\eta}}.
\]
The last inequality uses \(2xy\ge x+y\) for \(x,y\ge1\). The remaining dyadic scalar sum is finite. Thus (PAI23) implies
\[
\sup_{0\le u\le b_0}
 E_u\int|K_{m,\infty}-K_{m,L}|\,d\nu_g^m
\le A_{m,b_0}e^{-(d/4)L^\eta},
\qquad L=1,2,\ldots.
\tag{PAI24}
\]
Its constant can depend on the fixed order \(m\). No monotonicity of the signed kernels is used.

For fixed \(u,m\), the established absolute integrability now permits Fubini. Combining (PAI14), (PAI24), and the actual derivative convergence from PWS39 yields
\[
q^{(m)}(u)
=E_u\int K_{m,\infty}(\omega;\mathbf v)\,d\nu_g^m
=\int E_uK_{m,\infty}(\omega;\mathbf v)\,d\nu_g^m.
\tag{PAI25}
\]
At zero this becomes the unrestricted absolutely convergent coefficient formula
\[
q^{(m)}(0)=
\int_{(W^*)^m}
 \sum_{S\subseteq[m]}(-1)^{m-|S|}
 F_\infty\left(\sum_{i\in S}\delta_{v_i}\right)
 \,\nu_g^m(d\mathbf v).
\tag{PAI26}
\]
At positive intensity the inner absolute integral is finite \(P_u\)-almost surely for each fixed \(u,m\). The uniform estimates above are suprema of expectations. They are not expectations of samplewise suprema over \(u\), and no exceptional set common to all uncountably many levels is asserted.

## 6. Keeping the combinatorial terms gives Gevrey order \(1/\eta\)

We now need constants uniform in the order. For this purpose retain (PAI20), rather than use its coarser consequence (PAI21). Put
\[
\rho=\eta^{-1}-1>0,\qquad
S_*=\sum_{n=0}^{\infty}e^{-(d/2)2^{n\eta}}<\infty.
\tag{PAI27}
\]
For \(0\le j\le m\), let \(k=m-j\), \(r=m-j\eta\), and \(p=r/\eta=\rho m+k>0\). Maximizing \(x^r e^{-(d/2)x^\eta}\) over \(x>0\) gives its maximum at \(x^\eta=2p/d\). Therefore
\[
\sum_{n=0}^{\infty}2^{nr}e^{-d2^{n\eta}}
\le S_*\left(\frac{2p}{de}\right)^p.
\tag{PAI28}
\]
This bound is valid with the same \(S_*\) for every \(m,j\).

The factorial comparison that preserves the useful dependence on \(j\) is
\[
\frac{p^p e^{-p}}{k!(m!)^\rho}
\le
\left(\frac{(\rho+t)^{\rho+t}}{t^t}\right)^m
\le \eta^{-m/\eta},
\qquad t=k/m\in[0,1].
\tag{PAI29}
\]
Here \(0^0=1\). To verify the first inequality, use
\(k!\ge(k/e)^k\) and \(m!\ge(m/e)^m\), with the usual convention at \(k=0\). The exponential factors cancel because \(p=k+\rho m\), and the powers of \(m\) cancel after substituting \(k=tm\). For the second inequality the logarithm of the middle base is
\(\psi(t)=(\rho+t)\log(\rho+t)-t\log t\).
It extends continuously to zero and has derivative
\(\log(1+\rho/t)>0\) for \(t>0\). Its maximum on \([0,1]\) is
\((\rho+1)\log(\rho+1)\), which gives the claimed factor. The elementary factorial lower bound itself follows, for example, by summing \(\log \ell\) and comparing with its integral; no asymptotic factorial formula is required.

Let
\[
U=\max\{1,C,H^{-1}\},\qquad
V=\max\{1,2/d\}^{1/\eta},\qquad
W=\eta^{-1/\eta}.
\tag{PAI30}
\]
Since \(p\le m/\eta\),
\[
C^kH^{-(m-k)}\frac{m!}{k!}
 \left(\frac{2p}{de}\right)^p
\le (UVW)^m(m!)^{1/\eta}.
\tag{PAI31}
\]
Indeed \(C^kH^{-(m-k)}\le U^m\), \((2/d)^p\le V^m\), and (PAI29) accounts for the remaining factors. This also proves the endpoint cases \(k=0\) and \(k=m\) without dropping either one.

Start (PAI23)'s telescoping argument at \(L=1\), but bound its increments by the refined sum (PAI20), then by (PAI28)–(PAI31). There are \(m+1\le2^m\) values of \(j\). The initial kernel has norm at most \((2c_1)^m\). It follows that
\[
\begin{aligned}
\sup_{0\le u\le b_0}E_u\int|K_{m,\infty}|\,d\nu_g^m
&\le (2c_1)^m+A S_*(2UVW)^m(m!)^{1/\eta}\\
&\le C_0K^m(m!)^{1/\eta},
\end{aligned}
\quad
\begin{cases}
C_0=1+A S_*,\\
K=\max\{1,2c_1,2UVW\}.
\end{cases}
\tag{PAI32}
\]
All displayed constants depend only on the chosen low-level interval and the fixed primary constants, and not on \(m,u\). Taking absolute values in (PAI25) proves the same bound for \(\sup_{u\le b_0}|q^{(m)}(u)|\). Order zero is bounded by one. This proves the announced Gevrey estimate in the explicitly stated one-sided sense.

The strict choice \(\eta<1\) was a permissible weakening of the primary tail, made before any estimates. It avoids claiming an exponent-one primary tail or an analytic conclusion from information that does not supply either. Even for the chosen exponent, no optimality of this Gevrey estimate is asserted.

## 7. A growing Taylor order and all real scaling parameters

For every integer \(n\ge1\), the ordinary integral Taylor formula, using the compatible right derivatives at zero, gives
\[
q(u)-\sum_{j=0}^{n-1}\frac{q^{(j)}(0)}{j!}u^j
=\frac1{(n-1)!}\int_0^u(u-t)^{n-1}q^{(n)}(t)\,dt.
\]
By (PAI32), for all \(0\le u\le b_0\),
\[
\left|q(u)-\sum_{j=0}^{n-1}\frac{q^{(j)}(0)}{j!}u^j\right|
\le C_0(Ku)^n(n!)^\rho,
\qquad \rho=\eta^{-1}-1.
\tag{PAI33}
\]
Thus the truncation polynomial here has degree \(n-1\), and its remainder is controlled by the derivative of order \(n\).

Put \(\beta=1/\rho=\eta/(1-\eta)\), choose
\(u_*=\min\{b_0,2^{-\rho}/(2K)\}>0\), and for \(0<u\le u_*\) let
\(x(u)=(2Ku)^{-\beta}\), \(n(u)=\lfloor x(u)\rfloor\).
Then \(x(u)\ge2\), \(x(u)/2\le n(u)\le x(u)\), and \(n!\le n^n\) yields
\[
(Ku)^{n(u)}(n(u)!)^\rho
\le\bigl(Ku\,n(u)^\rho\bigr)^{n(u)}
\le 2^{-n(u)}
\le \exp\{-c_*u^{-\beta}\},
\quad c_*=\frac{\log2}{2}(2K)^{-\beta}>0.
\tag{PAI34}
\]
Together with (PAI33) this proves the claimed exponential error in \(u^{-\beta}\) for the growing-order finite truncation. At \(u=0\), \(q(0)=0\) and every finite Taylor equality has zero remainder; no value of \(n(0)\) is needed.

For fixed \(\alpha>0\), take \(u=\alpha/R\) for any sufficiently large real \(R\), and set
\[
n_R=\left\lfloor\left(\frac{R}{2K\alpha}\right)^\beta\right\rfloor.
\]
Then \(n_R\) is of order \(R^\beta\), and
\[
\left|q(\alpha/R)-
 \sum_{j=0}^{n_R-1}\frac{q^{(j)}(0)}{j!}(\alpha/R)^j\right|
\le C_0e^{-c_*\alpha^{-\beta}R^\beta}.
\tag{PAI35}
\]
This is a statement for every sufficiently large real \(R\), without a common-\(R\) coupling or a mesh subsequence. The coefficients are the actual infinite-window derivatives, now represented by (PAI26). The proof does not assert that a selected finite window approximates all these coefficients simultaneously at the growing order \(n_R\).

Bounds (PAI33)–(PAI35) concern a sequence of finite polynomials whose degree increases as the argument decreases. They do not imply convergence of the infinite Taylor series, specify the signs of higher coefficients, or evaluate those coefficients.

## 8. Finite-vacant-component probability

Let \(O_0(\omega)=\mathbf1\{0\text{ is visited by }\omega\}\). The trajectory measure of the set of paths hitting \(0\) is \(\operatorname{cap}_g\{0\}=\gamma^{-1}\), so
\[
E_uO_0=1-e^{-u/\gamma},
\qquad
f(u):=E_u(F_\infty-O_0)=q(u)-(1-e^{-u/\gamma}).
\tag{PAI36}
\]
This \(f\) is exactly the probability that \(0\) is vacant and belongs to a finite vacant component. In particular it includes no occupied-origin contribution.

There are two direct ways to justify transfer of the full integral formula. First, the order-\(m\) kernel of \(O_0\) vanishes unless every inserted trajectory hits \(0\), by the same pair cancellation. If the base cloud visits \(0\), it is zero. Otherwise, on that product hitting event, summing the nonempty subsets gives \((-1)^{m+1}\). Thus its absolute integral and its expectation are finite, and its expectation is the derivative of the explicit function \(1-e^{-u/\gamma}\). Subtracting it from (PAI25) is legitimate.

For the uniform bounds, define \(F_L^{\rm cav}=F_L-O_0\). Since an occupied origin already makes \(F_L=1\), this is again a \(\{0,1\}\)-valued function determined by \(E_L\). It increases to \(F_\infty^{\rm cav}=F_\infty-O_0\), and
\[
F_{2L}^{\rm cav}-F_L^{\rm cav}=\delta_L.
\tag{PAI37}
\]
Its finite Poisson calculation and initial kernel bound are identical in form to (PAI11)–(PAI14); all the increment estimates (PAI19)–(PAI24) use the same \(\delta_L\). Therefore the same constants in (PAI32) bound its full absolute kernels, and
\[
f^{(m)}(u)=E_u\int
 \Delta_{v_1}\cdots\Delta_{v_m}F_\infty^{\rm cav}(\omega)\,d\nu_g^m
=q^{(m)}(u)-(-1)^{m+1}\gamma^{-m}e^{-u/\gamma}.
\tag{PAI38}
\]
Its Gevrey bound and the Taylor estimates (PAI33)–(PAI35) follow with \(f\) and its own coefficients in place of \(q\). This argument requires no first-order coefficient identification or positivity result from another batch.

## 9. Sources, roles, and remaining boundary

The inputs are:

- **[DRS]** A. Drewitz, B. Ráth and A. Sapozhnikov, [Local percolative properties of the vacant set of random interlacements with small intensity, arXiv:1206.6635v3](https://arxiv.org/pdf/1206.6635v3), Theorem 1.1, Corollary 1.2, and the potential-theoretic and trajectory-process definitions in Sections 2.1–2.3. The actual source range is uniform in sufficiently small standard levels, including zero. The conversion to native level is (PAI4).
- **[PWS39]** [Poisson finite-window smoothness, fixed published commit 54ab23a3a690e6184f685e2f95419444d56e91ce](https://github.com/TheorySwampland/ising-model/blob/54ab23a3a690e6184f685e2f95419444d56e91ce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/poisson-window-smoothness.md). Its entire reviewed mathematical candidate was actually read by this author, followed by the exact two-paragraph status mapping and the actual publication receipt. The receipt is not a new remote audit by this author.

The source record distinguishes these actual readings from the unreviewed B42 formation supplied jointly by root and this author, including the refinement from a coarser factorial bound to (PAI29)–(PAI32). The source record and initial-freeze record retain the precise identities and reading clocks. Previous review votes are not transferred to B42, and documentary or author receptions add no independent vote.

This is a proof for the ordinary complete-trajectory process throughout a fixed low-intensity interval. It supplies neither regularity at critical intensity nor a statement over the whole subcritical phase. It makes no literature-priority claim. Its probability derivatives are not derivatives of an Ising covariance or a native response amplitude, and it supplies no positive Ising response, non-Gaussian scaling limit, or solution of the original fixed-pure-power, all-real-mesh OS/clustering/Möbius problem.

**Freeze/adoption boundary.** The complete initial 411-LF candidate, source, freeze and byte-identical mirror preceded the sole complete independent noncontributor review. Their historical pending states remain preserved in the exact originals. The entire candidate received scoped PASS, zero mathematical R1, and actual complete acceptance by both forming authors; root also received the full writing-author receipt. The only two changed status paragraphs have an exact inverse to the reviewed initial bytes. No formula, proof, source restriction, constant, integration domain, endpoint or limit order changed. B38, B40, B41 and B43 are not mathematical premises. Documentation and navigation add no independent vote. Actual B42 publication awaits remote write and readback. Positive Ising response and the original fixed-pure-power, all-real-mesh non-Gaussian OS/clustering/Mobius problem remain **OPEN**.
