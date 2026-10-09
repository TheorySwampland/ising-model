# B14: a critical mixture with a complete posterior budget

Unit: Ising 3.3.6. Author: B14 posterior contributor. Date: 2026-10-09 UTC. Development freeze for complete nonparticipant review. Earlier manuscripts remain unchanged.

A connected finite pair-Ising family admits a uniform positive-time bound for the complete allocation posterior, with the original source and actual output denominator. On this family the source coefficient stays positive while the PS spin-operator and spin-trace costs diverge. The mechanism is an exact latent-mixture lower bound on the denominator, followed by a sum of the actual distinct-subset source coefficients. No Gaussian replacement of the spins, independent replacement of the allocation, or limit of finite-degree Taylor estimates is used.

This is a calibration on the critical Curie–Weiss family, with all vertices carrying the original source and, in the full-window example, all vertices observed. Its graph and couplings vary with N. It supplies no statement about the prescribed critical nearest-neighbor cubic model.

## 1. Model, complete local records and statement

For each integer \(N\ge1\), let
\[
P_N(\sigma)=Z_N^{-1}
\exp\!\left(\frac{1}{2N}\Big(\sum_{i=1}^N\sigma_i\Big)^2\right),
\qquad \sigma\in\{-1,1\}^N .
\tag{CM1}
\]
The spin-independent diagonal term can be removed. Thus for \(N\ge2\) this is the connected complete graph with finite positive pair coupling \(J_{ij}=1/N\), zero field and free boundary. Keep
\[
X=\sum_{i=1}^N\sigma_i,\qquad C=E_NX^2,
\qquad q_i=\sigma_i\tau_i,
\qquad m=E(X^2/C\mid q),\quad d=E(XX'/C\mid q),
\tag{CM2}
\]
where \(\tau\) is an independent original replica and \(X'=\sum_i\tau_i\). The normalization is always this exact C.

Let \(I\subset\{1,\ldots,N\}\) be a set of distinct physical sites. At site i allow any binary-input probability kernel \(K_i(dy_i\mid q_i)\) on a standard Borel output space. Outputs at different physical sites are independent conditional on the complete original q. Define the balanced local reference and reliability by
\[
\mu_i=\tfrac12(K_i(\cdot\mid+1)+K_i(\cdot\mid-1)),\qquad
K_i(dy\mid\pm1)=(1\pm T_i(y))\mu_i(dy),
\]
\[
|T_i|\le1,\qquad E_{\mu_i}T_i=0,\qquad
e_i=E_{\mu_i}T_i^2,\qquad
\bar e=N^{-1}\sum_{i\in I}e_i,\qquad
\mu=\bigotimes_{i\in I}\mu_i .
\tag{CM3}
\]
Mutually singular local kernels are allowed; their reliability may equal one. The whole output at one physical site can itself be a finite or countable collection of copies, provided its conditional law depends only on that same bit. It is treated as one local kernel in CM3. It must not be counted as several conditionally independent physical sites.

The actual output density and centered source numerator are
\[
D=E_q\prod_{i\in I}(1+q_iT_i),\qquad
\mathcal N=E_q\!\left[(m-1)\prod_{i\in I}(1+q_iT_i)\right].
\]
Thus
\[
V_m(Y):=\operatorname{Var}E(m\mid Y)
=\int\frac{\mathcal N^2}{D}\,d\mu .
\tag{CM4}
\]

**Complete-record theorem.** There are numerical constants \(d_*>0\) and \(K_{\rm mix}<\infty\), independent of N, I and the kernels, such that
\[
\boxed{\quad
D\ge d_*\quad\mu\hbox{-almost everywhere},
\qquad
\bar e\le\frac1{24}\ \Longrightarrow\
V_m(Y)\le K_{\rm mix}\bar e^2 .
\quad}
\tag{CM5}
\]
The density lower bound has no small-reliability restriction. In particular, for every \(p>0\), every allowed local experiment has \(\int D^{-p}\,d\mu\le d_*^{-p}\). The variance bound concerns the complete joint posterior, including every interaction between different local records.

For the diagonal Gaussian allocation experiment, set
\[
Y_i(t)=\sqrt t\,u_iq_i+Z_i,\qquad
c_{ij}=E(q_iq_j)=G_{ij}^2,\qquad
M=D_uc_ID_u,\qquad
A=\sum_{i\in I}u_i^2s_i^2,\quad s_i=(EX\sigma_i)^2/C.
\tag{CM6}
\]
The noises are independent standard Gaussians. If \(\|M\|\le1\), then there are constants \(K_A<\infty\) and \(t_*>0\), independent of N, I and u, such that
\[
\boxed{\quad
0\le t\le\frac1{24}
\ \Longrightarrow\
V_m(t)\le K_{\rm mix}t^2
       \left(\frac{\sum_i u_i^2}{N}\right)^2
       \le K_A t^2 A .
\quad}
\tag{CM7}
\]
At one fixed \(t_*\in(0,1/24]\), the original fourth deficit satisfies
\[
\delta_N:=\frac{3C^2-EX^4}{2C^2}
\ge\frac14t_*A .
\tag{CM8}
\]
The implication CM8 uses the already reviewed original Gaussian allocation FKG and odd-projection interface; the general local-kernel variance theorem CM5 does not require that interface.

The proof provides all constants through finite one-dimensional integrals. Their optimization is not needed.

## 2. Exact augmentation and uniform latent estimates

Put
\[
V(h)=h^2/2-\log\cosh h,\qquad
\mathfrak Z_a=\int_{\mathbb R}e^{-aV(h)}\,dh .
\]
Completing a Gaussian square gives
\[
e^{X^2/(2N)}
=\sqrt{\frac N{2\pi}}\int_{\mathbb R}
 e^{-Nh^2/2+hX}\,dh .
\]
Consequently CM1 has an exact augmentation with
\[
H\sim\nu_N(dh)=\mathfrak Z_N^{-1}e^{-NV(h)}\,dh,
\qquad
P(\sigma_i=\pm1\mid H)=\frac{e^{\pm H}}{2\cosh H},
\tag{CM9}
\]
independently over the N sites. Conversely,
\[
H\mid\sigma\sim N(X/N,1/N).
\tag{CM10}
\]
Use independent augmentations H and \(H'\) for the original replicas. Given them, the q bits are independent with common mean
\[
R=\tanh H\,\tanh H'.
\tag{CM11}
\]
This is a statement on the augmented original law, not an independent-bit replacement of its marginal q law.

Here are elementary estimates valid at every N. Since \(V''(h)=\tanh^2h\), for \(|h|\le1\) the inequalities \(|h|/2\le|\tanh h|\le|h|\) give \(h^4/48\le V(h)\le h^4/12\). The upper bound remains valid for all h by \(\tanh^2h\le h^2\). For \(h>0\),
\[
\frac{d}{dh}\{hV'(h)-2V(h)\}
=\tanh h-h\,\operatorname{sech}^2h\ge0 ,
\]
because the derivative of the last expression is \(2h\,\operatorname{sech}^2h\,\tanh h\ge0\). Hence \(V(h)/h^2\) is increasing, so the lower quadratic bound at \(h=1\) extends to \(|h|\ge1\). We obtain
\[
V(h)\ge\frac1{48}\min(h^4,h^2),\qquad
V(h)\le h^4/12 .
\tag{CM12}
\]

Define the finite constants
\[
c_Z=2e^{-1/12},\qquad
I_p=2\int_0^\infty e^{-y^p/48}\,dy\quad(p=2,4),
\qquad C_Z=I_4+2^{1/4}I_2 .
\]
Integrating over \(|h|\le a^{-1/4}\) for the lower bound, and splitting at \(|h|=1\) for the upper bound, proves
\[
c_Za^{-1/4}\le\mathfrak Z_a\le C_Za^{-1/4}
\qquad(a\ge1/2).
\tag{CM13}
\]
In the upper estimate the tail is at most \(I_2a^{-1/2}\le2^{1/4}I_2a^{-1/4}\).

Set \(z=\tanh h\). Differentiation in z gives
\[
\frac{d}{dz}V(\operatorname{arctanh}z)
=\frac{\operatorname{arctanh}z-z}{1-z^2}
\ge z^3/3\qquad(0\le z<1).
\]
After integration and symmetry,
\[
V(h)\ge \frac1{12}\tanh^4h .
\tag{CM14}
\]
Fix \(\alpha=1/24\), and write
\[
Q=N^{1/4}\tanh H,\qquad B=\sqrt N\,H^2,\qquad
K_0=2^{1/4}C_Z/c_Z .
\]
Equations CM13–CM14 imply
\[
E e^{\alpha Q^4}
\le\frac{\mathfrak Z_{N/2}}{\mathfrak Z_N}
\le K_0 .
\tag{CM15}
\]
In particular, for every real \(k>0\), maximizing \(x^ke^{-\alpha x^4}\) gives
\[
E|Q|^k\le
K_0\left(\frac{k}{4\mathrm e\alpha}\right)^{k/4}.
\tag{CM16}
\]
Here \(\mathrm e\) is Euler's number, whereas \(e_i\) in CM3 is a reliability.

There is also a uniform second-moment bound on B. Let
\[
J_p=2\int_0^\infty y^4e^{-y^p/48}\,dy\quad(p=2,4),
\qquad K_H=(J_4+J_2)/c_Z .
\]
CM12–CM13 show
\[
EH^4\le
\frac{J_4N^{-5/4}+J_2N^{-5/2}}{c_ZN^{-1/4}}
\le K_H/N,\qquad
\operatorname{Var}(B)\le EB^2\le K_H .
\tag{CM17}
\]
The quartic exponential bound is asserted for \(N^{1/4}\tanh H\). It is not incorrectly asserted for \(N^{1/4}H\), whose remote tail is Gaussian.

Let \(g_N=E\tanh^2H\), even for \(N=1\), when it is only an auxiliary quantity. On the two intervals with \(N^{-1/4}/2\le|h|\le N^{-1/4}\), CM12 gives \(e^{-NV(h)}\ge e^{-1/12}\) and \(\tanh^2h\ge N^{-1/2}/16\). Combining this with CM13, and using CM15 for the upper bound, gives
\[
c_gN^{-1/2}\le g_N\le C_gN^{-1/2},\qquad
c_g=\frac{e^{-1/12}}{16C_Z},\qquad
C_g=\sqrt{K_0/\alpha}.
\tag{CM18}
\]
These inequalities need no asymptotic theorem.

Conditional independence in CM9 yields \(G_{ij}=g_N\) for distinct sites, so
\[
C=N+N(N-1)g_N,\qquad
c_CN^{3/2}\le C\le C_CN^{3/2},
\tag{CM19}
\]
where \(c_C=\min(1,c_g/2)>0\) and \(C_C=1+C_g\). For \(N\ge2\) use \(N-1\ge N/2\); the case \(N=1\), with \(C=1\), is included separately by the displayed choice of \(c_C\). No limiting equivalent has replaced the original C.

## 3. A lower bound on the actual denominator at every strength

CM11 and conditional independence give the exact density
\[
D(T)=E_R\prod_{i\in I}(1+RT_i).
\tag{CM20}
\]
The law of R is symmetric. For any fixed \(r\in(-1,1)\), pair its two signs:
\[
\begin{aligned}
\frac12\left\{\prod_i(1+rT_i)+\prod_i(1-rT_i)\right\}
&=\prod_i(1-r^2T_i^2)^{1/2}
  \cosh\!\left(\sum_i\operatorname{arctanh}(rT_i)\right)\\
&\ge (1-r^2)^{|I|/2}\ge(1-r^2)^{N/2}.
\end{aligned}
\tag{CM21}
\]
The identity remains valid when a reliability equals one, since \(|r|<1\). It uses no sign restriction on the observed T values.

Take \(a_0=2^{-1/4}\). CM12–CM13 imply
\[
P(|H|\le a_0N^{-1/4})
\ge \frac{2a_0e^{-a_0^4/12}}{C_Z}
=:p_0>0 .
\]
On the corresponding event for both independent latent variables, \(R^2\le1/(2N)\). Bernoulli's inequality gives
\[
(1-1/(2N))^{N/2}\ge2^{-1/2}.
\]
Thus
\[
D(T)\ge E(1-R^2)^{N/2}
\ge d_*:=2^{-1/2}p_0^2>0 .
\tag{CM22}
\]
This proves the first part of CM5 for every complete allowed local record, with no weak-to-strong degradation and no averaged replacement of the denominator. The same proof with exact q-bit outputs shows that the full allocation law itself dominates the uniform product bit law by this N-independent factor.

In particular, even a very strong experiment or a countable local record at each of the finitely many sites is covered by CM22. The only product reference here is across distinct physical sites. Splitting a local copy collection into fictitiously distinct independent physical latent bits would invalidate CM11 and is not done.

## 4. Exact source coefficients and the all-degree sum

The source is still \(X=\sum_i\sigma_i\). From CM10, conditional on the original spins and every record generated subsequently from q,
\[
E(H^2\mid\sigma,\tau,Y)=1/N+X^2/N^2.
\]
Consequently
\[
E(m\mid Y)-1
=\frac{N^2}{C}\{E(H^2\mid Y)-EH^2\},
\qquad
EH^2=1/N+C/N^2 .
\tag{CM23}
\]
This is an exact source-score identity. It does not normalize by the variance of H or of a new source.

For a distinct subset S of size k put \(a_k=E\tanh^kH\). Conditional independence, CM10 and replica independence give
\[
E q_S=a_k^2,\qquad
E[(m-1)q_S]
=\frac{N^2}{C}\operatorname{Cov}(H^2,\tanh^kH)\,a_k
=:b_k .
\tag{CM24}
\]
Both expressions vanish at odd k, and \(b_0=0\). These are the exact finite coefficients. In particular they retain every replica factor that is weakened in the PS determinant comparison.

Because the local reference variables are independent and centered, the products \(T_S=\prod_{i\in S}T_i\) are orthogonal, even if their distributions are not symmetric. Thus the finite polynomial expansion gives
\[
\int \mathcal N^2\,d\mu
=\sum_{S\subset I}e_S b_{|S|}^2,\qquad
\int D^2\,d\mu=\sum_{S\subset I}e_S a_{|S|}^4,
\qquad e_S=\prod_{i\in S}e_i .
\tag{CM25}
\]
If two different subsets are multiplied, an index in their symmetric difference has first power and mean zero; this proves the orthogonality. The products use distinct sites, including when a local kernel internally contains many copies.

Rewrite the centered coefficient using Q and B from Section 2:
\[
b_k=
\frac{N^{3/2}}C\,N^{-k/2}
\operatorname{Cov}(B,Q^k)\,EQ^k .
\tag{CM26}
\]
For even \(k\ge2\), Cauchy–Schwarz, CM16–CM19 give
\[
b_k^2\le
L_0N^{-k}
\left(\frac{\sqrt2\,k}{4\mathrm e\alpha}\right)^k,
\qquad
L_0=c_C^{-2}K_HK_0^3 .
\tag{CM27}
\]
Indeed \(\operatorname{Cov}(B,Q^k)^2\le K_HE|Q|^{2k}\), and the remaining factor is \((E|Q|^k)^2\). The two moment exponents combine into the \(\sqrt2\) in CM27. This step bounds a centered covariance, not a difference of separately bounded uncentered terms.

For nonnegative reliabilities, the elementary symmetric sum satisfies
\[
\sum_{\substack{S\subset I\\|S|=k}}e_S
\le\frac{(\sum_i e_i)^k}{k!}.
\]
The positive ordered sum on the right contains all distinct ordered tuples and possibly more. Using \(k!\ge(k/\mathrm e)^k\) in CM25–CM27 yields
\[
\int\mathcal N^2\,d\mu
\le L_0
\sum_{\substack{k\ge2\\k\ {\rm even}}}
\left(\frac{\sqrt2\,\bar e}{4\alpha}\right)^k .
\tag{CM28}
\]
This is an extension of a finite positive sum to a convergent geometric series. It is not a fixed-degree estimate with an unproved tail. If \(\bar e\le\alpha\), the squared ratio is at most \(1/8\), and hence
\[
\int\mathcal N^2\,d\mu
\le \frac{L_0}{7\alpha^2}\bar e^2 .
\tag{CM29}
\]
The calculation is \(z^2/(1-z^2)\le [\bar e^2/(8\alpha^2)](8/7)\).

For reference, the same exact coefficient organization gives
\[
\int D^2\,d\mu
\le 1+K_0^4\sum_{\substack{k\ge2\\k\ {\rm even}}}
\left(\frac{\bar e}{4\alpha}\right)^k
\le 1+K_0^4/15\qquad(\bar e\le\alpha).
\tag{CM30}
\]
This extra positive-moment estimate is not needed to infer CM29 divided by the true D. The lower bound CM22 already pays that denominator directly.

Combining CM4, CM22 and CM29 proves CM5 with
\[
K_{\rm mix}=d_*^{-1}L_0/(7\alpha^2).
\tag{CM31}
\]
Every constant is numerical and finite. No claim of a useful optimized numerical value is made.

## 5. Diagonal Gaussian time and an original deficit certificate

For the scalar unbiased Gaussian bit channel of precision r, the reliability is \(\tanh(\sqrt r\,Y)\), and its reference second moment b(r) obeys
\[
0\le b(r)\le\min(r,1).
\tag{CM32}
\]
This is the retained PS11 scalar identity: in the equivalent continuous observation, the posterior bit mean z satisfies \(dz=(1-z^2)dW\), so \((Ez^2)'=E(1-z^2)^2\le1\), with initial value zero. No Ising posterior covariance domination is invoked.

The permutation symmetry of CM1 gives \(EX\sigma_i=C/N\), and therefore
\[
s_i=C/N^2,\qquad
\theta=N^{-1}\sum_{i\in I}u_i^2,\qquad
A=\frac{C^2}{N^3}\theta,\qquad
c_C^2\theta\le A\le C_C^2\theta .
\tag{CM33}
\]
The diagonal of c equals one, so \(\|M\|\le1\) implies \(u_i^2\le1\). Thus \(0\le\theta\le1\), and at Gaussian time t,
\[
\bar e=N^{-1}\sum_i b(tu_i^2)\le t\theta .
\]
For \(t\le\alpha\), CM5 applies and gives
\[
V_m(t)\le K_{\rm mix}t^2\theta^2
\le (K_{\rm mix}/c_C^2)t^2A .
\]
This is CM7 with \(K_A=K_{\rm mix}/c_C^2\). There is also the stronger form \(V_m(t)\le(K_{\rm mix}/c_C^4)t^2A^2\); no positive lower bound on A is needed for either statement.

For the deficit conclusion, the actual diagonal Gaussian posterior is an original allocation field tilt, since each \(q_i^2=1\). The retained GA interface therefore gives
\[
\delta_N\ge E[E(d\mid Y(t))^2]-V_m(t),\qquad
E[E(d\mid Y(t))^2]
\ge t(us)^T(I+tM)^{-1}(us)
\ge\frac{tA}{1+t}.
\tag{CM34}
\]
The exact covariance of the raw Gaussian record is \(I+tM\); the original source covariance with it is \(\sqrt t\,us\). These identify the stated linear projection before the FKG comparison. The original source and C have not changed.

Take
\[
t_*=\min\{\alpha,(4K_A)^{-1}\}>0 .
\]
Since \(t_*\le1\), CM7 and CM34 give
\[
\delta_N\ge\frac12t_*A-K_At_*^2A\ge\frac14t_*A .
\]
This proves CM8, including the zero-profile case. It does not differentiate an upper bound on \(V_m(t)\) to make a Hessian-square claim.

For general local kernels CM5 is already a full posterior statement. This section uses the Gaussian interface only for the displayed deficit certificate; no new arbitrary-channel FKG assertion is required. Independent Gaussian copies of a physical site can equivalently be grouped first; their complete local likelihood is that of total precision equal to the sum of the copied precisions. The distinct-site reliability in CM3 is then the reliability of that complete local kernel.

## 6. A connected source-active regime outside the PS cost window

Observe every physical site and put
\[
L_N=1+(N-1)g_N^2,\qquad u_i=L_N^{-1/2}.
\tag{CM35}
\]
The overlap covariance is \(c=(1-g_N^2)I+g_N^2{\bf1}{\bf1}^T\), so \(\|D_ucD_u\|=1\). Its original source coefficient is
\[
A_N=\frac{C^2}{N^3L_N}.
\]
By CM18–CM19,
\[
1\le L_N\le1+C_g^2,\qquad
0<a_*:=c_C^2/(1+C_g^2)\le A_N\le C_C^2 .
\tag{CM36}
\]
Every observed site has \(F_i=C/N>0\). For \(N\ge2\), the physical graph is connected with every pair coupling positive; no disconnected spectator factor accounts for the result.

The spin covariance is \(G=(1-g_N)I+g_N{\bf1}{\bf1}^T\), with largest eigenvalue \(C/N\). The PS21 costs in this same experiment are exactly
\[
\rho_N=\|D_uGD_u\|=\frac{C}{NL_N}\asymp\sqrt N,
\qquad
\Xi_N=\operatorname{Tr}(D_uGD_u)^2=\frac{N}{L_N}\asymp N .
\tag{CM37}
\]
For the second identity use \(\operatorname{Tr}G^2=N+N(N-1)g_N^2=NL_N\). These are uniform two-sided comparisons derived from CM18–CM19, not numerical fits.

CM7 now supplies a fixed positive interval independent of N, and CM8 gives \(\delta_N\ge t_*a_*/4>0\). By comparison, the strict domain \(36t\rho_N<1\) in PS23 shrinks with N, and the particular PS24 certificate obeys
\[
\frac{A_N}{40000\sqrt{\Xi_N}}\asymp N^{-1/2}.
\tag{CM38}
\]
The latter is the numerical value of that certificate, not the actual deficit. No claim that the standard Curie–Weiss non-Gaussian phenomenon is new is intended.

This distinction identifies a real loss in the general PS comparison: replacing the exact distinct-site higher moments and then paying its spin determinant does not describe the available complete-posterior control on this source-active family. CM24–CM29 retain all replica factors, every centered source coefficient, and a summable order dependence. CM22 deals with the normalized density on the actual law. The proof does not establish a general cancellation theorem for arbitrary pair-Ising models.

## 7. Boundary, provenance and continuation

The special structure used here is explicit: a one-variable iid-spin mixture, a uniformly quartic-scaled latent magnetization, an exact quadratic-source augmentation identity, and at most N distinct physical observation sites. An arbitrary critical cubic Gibbs state has not been represented by this mixture, and none of CM13, CM22 or CM24 is transferred to it. The cubic Gaussian source also differs from the all-vertex source in CM2. The original full-mesh distribution and moment limit, pure-power normalization, positive non-Gaussian amplitude, OS package, smooth normalized separated kernels and complete Möbius covariance all remain open.

The density calculation uses the complete local likelihood. A statistic jointly involving several distinct q bits cannot be relabeled as one binary-input local channel, and adaptive kernels need not have the product reference in CM3. The theorem asserts no posterior comparison for those changed experiments. Its allowance for local copy collections preserves their actual joint kernel instead of assigning new independent latent bits to repeated physical labels.

Sources and actual use:

* [PS main](batch13-posterior-marked-source-budget.md), [complete review](../msg/batch13-posterior-marked-source-budget-review.md), [CB main](batch13-posterior-cost-boundary.md), [complete review](../msg/batch13-posterior-cost-boundary-review.md), and [interface audit](../msg/batch13-interface-audit.md) were read in full before development. CM25 uses their existing exact subset organization, with its short algebra reconstructed here. CM32 and CM37–CM38 use the retained scalar reliability and cost definitions. The final proof does not invoke PS10 or QNB: an earlier candidate intended that bridge, before the direct denominator floor CM22 was found.
* [GA](gaussian-allocation-observation.md) supplies the actual finite Gaussian field-tilt FKG and odd projection only at CM34. The exact used scope and its preserved full review are recorded in the development note. No raw single-spin posterior theorem is substituted for allocation.
* The Hubbard–Stratonovich identity and its Curie–Weiss use are standard. The original-author exposition by S. Friedli and Y. Velenik, [The Curie–Weiss Model, revised 22 August 2017](https://www.unige.ch/~velenik/smbook/Curie-Weiss_Model.pdf), Definition 2.1, Theorem 2.2 and Section 2.5.2 through its Gaussian-integral reformulation, was checked for model normalization and attribution. In their notation \(d\beta=1/2\) gives CM1. The exact square completion and all uniform bounds used here are proved in Sections 2–4. No unexamined critical-limit theorem or exercise from that exposition is a premise.
* Fresh peer routing at commit 6f6cab3242b246bdbd5736f7a11e0d06b87800ae led to 3.3.3 LP, 3.3.4's near-critical recovery example, 3.3.5's native-mass benchmark and 3.3.7's mean-field cancellation calculation. The complete LP main/review and the explicitly recorded limited scopes of the other three were read after the new mixture candidate and density mechanism had been derived. Their different Gaussian regimes, records and hypotheses are preserved in the [intake](../input/batch14-posterior-peer-intake.json). No peer result is a mathematical premise of CM1–CM38, and no new full proof review of those calibration examples is claimed.

No mathematical program, symbolic checker, enumeration, quadrature, simulation or old-test replay was run. Source retrieval and byte/hash bookkeeping are administrative only. This manuscript is submitted for complete independent nonparticipant review, with no completed original-model claim.

