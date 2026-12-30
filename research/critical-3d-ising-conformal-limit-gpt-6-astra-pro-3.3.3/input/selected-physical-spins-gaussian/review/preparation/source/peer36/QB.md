# Hidden-mark allocation source and bounded information

Research date: 2026-10-09. Unit: Ising 3.3.6. The [complete nonparticipant review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/query-bridge-review.md) passed the finite theorem and exact critical extension. The predecessor freeze is 11f4cb071a9f4fc96087f31676fd34b64c152979.

## Result and scope

For one nonnegative finitely supported spin smearing, the four source marks can be integrated out before revealing the allocation. This preserves the original fourth cumulant and both pair normalizers. The resulting allocation source has relative entropy at most \(\log 3\), uniformly in the source diameter and number of observed vertices. Its squared query-bias budget is consequently bounded. The logarithmic budget in the predecessor's revealed-mark connection-certification experiment does not survive this change of observation.

In a finite free Ising graph, complete allocation observation accounts for the entire fourth deficit, before any FK edge or realized mark is revealed. At the actual critical free state, a finite FK boundary-coupling approximation and the previously proved colored-cluster nonpercolation establish the needed full-allocation source factorization. This step does not infer infinite conditional independence merely from finite conditional independence.

Color interchange gives an exact square at the first allocation query. For two observed vertices, a common even response must be subtracted. The exact formula gives a two-query lower estimate in ordinary Ising correlations and shows why color symmetry alone does not give an additive many-vertex estimate.

No macroscopic positive deficit, full scaling limit, exponent, OS reconstruction, or Möbius covariance is proved here. One nonnegative smooth probe would suffice for the original non-Gaussianity requirement if its normalized fourth deficit stays positive and its second and fourth moments subsequently converge with nonzero variance.

## Normalization and delayed mark

First let \(G=(V,E)\) be a finite free, zero-field Ising graph with nonnegative finite pair couplings. For the query finite-energy constants, specialize to an induced cubic graph with uniform coupling \(\beta>0\). For nonzero \(w:V\to[0,\infty)\), write

\[
W=\sum_xw_x,\quad X=\sum_xw_x\sigma_x,\quad
C=\mathbb EX^2>0,\quad m_{2j}=\mathbb EX^{2j}.
\tag{1}
\]

Take an independent replica \(\tau\), put \(Y=\sum_xw_x\tau_x\), and define

\[
P=\frac{X+Y}{2},\qquad Q=\frac{X-Y}{2},\qquad
\eta_x=\frac{1+\sigma_x\tau_x}{2}.
\tag{2}
\]

The original physical coupling is \(\beta\). Conditional on the allocation, the two color spin systems are independent zero-field ferromagnets at coupling \(2\beta\) on their respective induced domains. Define their normalized source variances

\[
f(\eta)=\frac2C\mathbb E(P^2\mid\eta),\qquad
g(\eta)=\frac2C\mathbb E(Q^2\mid\eta).
\tag{3}
\]

Both are nonnegative and have mean one. GKS and nonnegative weights make \(f\) increasing in the plus allocation and \(g\) decreasing.

Independently sample the four original marks with prior \(\prod_iw(x_i)/W\). Let \(A=A^+_{x_1x_2}\) and \(B=A^-_{x_3x_4}\), including allocation at repeated marks. Conditional FK sign averaging gives

\[
q:=\mathbb P(A=1)=\mathbb P(B=1)=\frac{C}{2W^2},
\qquad
\frac{\mathbb P(A=1\mid\eta)}q=f,\quad
\frac{\mathbb P(B=1\mid\eta)}q=g,\quad
\frac{\mathbb P(A=B=1\mid\eta)}{q^2}=fg.
\tag{4}
\]

Thus the marks have been integrated with their original product prior; they have not been identified, relocated, or sampled under independent tilted configurations. A full-spin tilt by \(P^2\) is a useful positive lift with the same allocation marginal. It is not identified with the entire marked FK-and-spin source law.

The original deficit is

\[
\boxed{\delta=\frac{3C^2-m_4}{2C^2}=1-\mathbb E(fg),\qquad 0\le\delta\le1.}
\tag{5}
\]

The upper bound uses \(m_4\ge C^2\), and the lower is the ferromagnetic fourth-cumulant sign. Direct replica expansion also gives

\[
\mathbb EP^4=\frac{m_4+3C^2}{8}
=\frac{C^2}{4}(3-\delta),\qquad
\mathbb E(P^2Q^2)=\frac{m_4-C^2}{8}
=\frac{C^2}{4}(1-\delta).
\tag{6}
\]

## Constant information ceiling

Let \(\mu\) be the allocation law and \(\mu_A=f\mu\). Conditional Jensen gives

\[
\mathbb Ef^2\le\frac4{C^2}\mathbb EP^4=3-\delta.
\tag{7}
\]

Applying Jensen under \(\mu_A\) to \(\log f\) proves

\[
\boxed{
\chi^2(\mu_A\Vert\mu)=\operatorname{Var}_\mu f\le2-\delta,\qquad
D(\mu_A\Vert\mu)=\mathbb E(f\log f)
\le\log(3-\delta)\le\log3.
}
\tag{8}
\]

The same statements hold for \(g\). No lower bound on \(q\) or an individual long-distance connection probability enters this estimate.

More generally, for every integer \(k\ge2\),

\[
\mathbb Ef^k\le(2k-1)!!,\qquad
D_k(\mu_A\Vert\mu)\le\frac{\log((2k-1)!!)}{k-1}.
\tag{9}
\]

Indeed \(P\) is a positive Ising smearing on the disjoint union of the two replica graphs, with variance \(C/2\). Wick domination gives
\(\mathbb EP^{2k}\le(2k-1)!!(C/2)^k\), and conditional Jensen proves (9). The repeated-label Wick domination used here follows from the nonnegative remainder in the frozen work/wick-increment-comparison.md, equations (9)–(11) and its induction. No higher-Ursell sign is assumed. Summing the nonnegative moment series also gives

\[
\mathbb E e^{\lambda f}\le(1-2\lambda)^{-1/2},\qquad 0\le\lambda<1/2.
\tag{10}
\]

This is a likelihood tail estimate, not a bound on cluster size or query count.

For different nonnegative smearings within a source pair, let \(C_{ij}=\mathbb E(X_iX_j)\) and assume \(C_{12}>0\). Conditional FK connections make
\(f_{12}=2\mathbb E(P_1P_2\mid\eta)/C_{12}\ge0\), although \(P_1P_2\) need not be pointwise nonnegative. Jensen and fourth-order Wick domination give the finite bound

\[
\boxed{
D(f_{12}\mu\Vert\mu)
\le\log\left(2+\frac{C_{11}C_{22}}{C_{12}^2}\right).
}
\tag{11}
\]

Uniformity across source scale in (11) requires a bound on its displayed correlation ratio. Cauchy–Schwarz does not supply that bound. The same-smearing estimate (8) has no such extra assumption.

## Allocation reveal

Choose the next unknown allocation vertex from the full previous allocation transcript and an optional independent observed policy seed. Do not reveal the marks or any FK edge. Let \(\mathcal F_t\) be this history. Before the next allocation query, put

\[
a_t=\mathbb E(f\mid\mathcal F_t),\quad
b_t=\mathbb E(g\mid\mathcal F_t),\quad
h_t=\mathbb E(fg\mid\mathcal F_t),\quad
p_t=\mathbb P(\eta_v=1\mid\mathcal F_t).
\tag{12}
\]

The allocation lattice condition is preserved by fixed allocation pins. Thus for the two child means,
\(u_t=a_t^1-a_t^0\ge0\) and \(d_t=b_t^0-b_t^1\ge0\). Define

\[
c_t=p_t(1-p_t)u_td_t,\qquad
r_t=a_tb_t-h_t\ge0.
\tag{13}
\]

Total covariance and Bayes' formula yield

\[
r_t=\mathbb E(r_{t+1}\mid\mathcal F_t)+c_t,
\qquad
\alpha_t^A:=p_t^A-p_t=\frac{p_t(1-p_t)u_t}{a_t},
\qquad
\mathbb E_A(b_{t+1}-b_t\mid\mathcal F_t)=-\alpha_t^Ad_t.
\tag{14}
\]

Here \(a_t>0\) on source histories. At the end of the finite full-allocation reveal,
\(a_T=f,\ b_T=g,\ h_T=fg\). These terminal densities need not equal one. Nevertheless \(r_T=0\), so

\[
\boxed{
\delta=\mathbb E_\mu\sum_{t<T}c_t
=\mathbb E_A\sum_{t<T}\alpha_t^Ad_t.
}
\tag{15}
\]

Both original normalizers were included in (4), so no further \(q\) appears in (15). Source certification is unnecessary for this finite allocation identity.

The entropy chain rule ends at the soft density \(f\):

\[
\mathbb E_A\sum_{t<T}\operatorname{kl}(p_t^A\Vert p_t)
=D(\mu_A\Vert\mu).
\tag{16}
\]

For a uniform cubic coupling set
\(\epsilon_\beta=(1+e^{12\beta})^{-1}\) and
\(\varkappa_\beta=\epsilon_\beta(1-\epsilon_\beta)\).
Every original allocation-query probability is in
\([\epsilon_\beta,1-\epsilon_\beta]\). To see this, an unqueried vertex has no previously queried incident edge, and its two color insertion odds are between \(e^{-12\beta}\) and \(e^{12\beta}\); conditional averaging retains the interval. Bernoulli entropy comparison therefore gives

\[
\boxed{
\varkappa_\beta D(\mu_A\Vert\mu)
\le J_A^{\rm single}:=\mathbb E_A\sum_t(\alpha_t^A)^2
\le\frac12D(\mu_A\Vert\mu)
\le\frac12\log(3-\delta).
}
\tag{17}
\]

The predecessor's logarithmic lower budget concerns learned distant marks and eventual connection certification. It cannot be transferred to (17). There is also no proved positive lower bound on (17) at macroscopic scale.

## Shared predictor under coexistence

Assume \(\delta<1\), and put
\(\mu_\cap=fg\mu/(1-\delta)\) and \(L=-\log(1-\delta)\).
Define the opposite source bias and product normalization by

\[
\alpha_t^B=p_t-p_t^B=\frac{p_t(1-p_t)d_t}{b_t},\qquad
\Gamma_t=\frac{\alpha_t^A\alpha_t^B}{p_t(1-p_t)},\qquad
z_t=1-\Gamma_t.
\tag{18}
\]

For Bernoulli query laws \(P_t,P_t^A,P_t^B\), use the same shared-history predictor as the frozen two-source theorem:

\[
\widehat P_t(r)=\frac{P_t^A(r)P_t^B(r)}{P_t(r)z_t}.
\tag{19}
\]

Send the auxiliary process \(\mathbb Q\) to a cemetery state if \(z_t=0\). There is no initial revealed-mark density; \(a_0=b_0=1\). On a complete ordinary transcript, the Bayes factors telescope to \(fg\), and therefore

\[
\frac{d\mu_\cap}{d\mathbb Q}
=\frac1{1-\delta}\prod_{t<T}z_t.
\tag{20}
\]

The nonconstant terminal product \(fg\), rather than a claimed terminal value one for each density, cancels the coexistence density. Consequently

\[
\boxed{
L=D(\mu_\cap\Vert\mathbb Q)
+\mathbb E_\cap\sum_{t<T}[-\log z_t]
\ge4\,\mathbb E_\cap\sum_{t<T}\alpha_t^A\alpha_t^B.
}
\tag{21}
\]

The simultaneous response remains a genuine same-query product.

Both coexistence self-bias budgets are uniformly bounded when \(\delta\) stays below a fixed \(\delta_*<1\). The moment identities needed for explicit constants are

\[
\mathbb EP^2Q^4=\frac{m_6-Cm_4}{32},\qquad
\mathbb EP^4Q^4=\frac{m_8-4Cm_6+3m_4^2}{128}.
\tag{22}
\]

Conditional independence and Jensen give

\[
\mathbb E(fg)^2\le\frac{16}{C^4}\mathbb EP^4Q^4\le\frac{33}{2},
\qquad
\mathbb E(fg^2),\,\mathbb E(f^2g)
\le\frac8{C^3}\mathbb EP^2Q^4\le\frac72.
\tag{23}
\]

For these convenient constants use \(m_8\le105C^4\), \(m_6\le15C^3\),
\(m_4\le3C^2\), and \(m_4\ge C^2\), discarding the negative term in the first numerator of (22).

Let \(K_0=D(\mu_\cap\Vert\mu)\), \(K_A=D(\mu_\cap\Vert\mu_A)\), and \(K_B=D(\mu_\cap\Vert\mu_B)\). Jensen under each first law gives

\[
K_0\le\log(33/2)+2L,\qquad
K_A,K_B\le\log(7/2)+2L.
\tag{24}
\]

For example,
\(\mathbb E_\cap[d\mu_\cap/d\mu_A]=\mathbb E(fg^2)/(1-\delta)^2\).
If \(s_t\) is the actual joint query prediction, Pinsker and the square inequality give

\[
(\alpha_t^A)^2\le
\operatorname{kl}(s_t\Vert p_t)+
\operatorname{kl}(s_t\Vert p_t^A).
\]

Summing the actual entropy chain rules proves

\[
\boxed{
J_A^{\rm co},\,J_B^{\rm co}
\le\log(231/4)+4L,
\qquad
J_i^{\rm co}=\mathbb E_\cap\sum_t(\alpha_t^i)^2.
}
\tag{25}
\]

There is no logarithmic lower budget in this experiment. Equations (21) and (25) change the information scale but do not lower-bound the product in (21).

## Even-mode correction

Global interchange of the two colors preserves the allocation law and exchanges \(f,g\). Write

\[
m=\frac{f+g}{2},\qquad d=\frac{f-g}{2}.
\]

Then \(m\) is even, \(d\) is odd, \(\mathbb Em=1\), \(\mathbb Ed=0\), and
\(\operatorname{Cov}(m,d)=0\). Hence

\[
\boxed{
\delta=\mathbb Ed^2-\operatorname{Var}m,\qquad
\operatorname{Var}f=\delta+2\operatorname{Var}m.
}
\tag{26}
\]

In physical variables,

\[
m=\mathbb E\left(\frac{X^2+Y^2}{2C}\,\middle|\,\eta\right),\qquad
d=\mathbb E\left(\frac{XY}{C}\,\middle|\,\eta\right).
\tag{27}
\]

Thus a prospective bound \(\operatorname{Var}f\le K\delta\) is a quantitative upper bound on the common even fluctuation. Global color symmetry does not prove it. Jensen only gives
\(\mathbb Ed^2\le1\) and \(\operatorname{Var}m\le1-\delta\).

For the conditional plus-color fourth deficit
\(\Delta_+(\eta)=3[\mathbb E(P^2\mid\eta)]^2-\mathbb E(P^4\mid\eta)\ge0\),
the exact finite-graph average is

\[
\boxed{\mathbb E\Delta_+
=\frac{C^2}{4}\,[3\operatorname{Var}f+\delta].}
\tag{28}
\]

Its sign alone provides no upper comparison of \(\operatorname{Var}f\) with the original deficit. The factor \(1/4\) uses precisely (2)–(3).

## One- and two-query estimate

For a finite observed set \(K\), set
\(f_K=\mathbb E(f\mid\eta_K)\), \(g_K=\mathbb E(g\mid\eta_K)\), and

\[
\mathcal D_K=1-\mathbb E(f_Kg_K).
\]

The coordinate covariance recursion and pinned allocation FKG give

\[
\boxed{0\le\mathcal D_K\le\mathcal D_{K'}\le\delta
\quad (K\subset K').}
\tag{29}
\]

Define
\(q_v=2\eta_v-1=\sigma_v\tau_v\),
\(b_v=\mathbb E(X\sigma_v)\), and \(s_v=b_v^2/C\).
One independent-replica expansion gives

\[
\mathbb P(q_v=\pm1)=\frac12,\qquad
f_{\{v\}}=1+s_vq_v,\qquad g_{\{v\}}=1-s_vq_v.
\]

The two initial source biases are exactly equal to \(s_v/2\), and

\[
\boxed{\mathcal D_{\{v\}}=s_v^2=\frac{b_v^4}{C^2}\le\delta.}
\tag{30}
\]

For two distinct vertices \(u,v\), write

\[
t=G(u,v),\qquad r=t^2<1,\qquad
\ell=\frac{t}{C}\operatorname{Cov}(X^2,\sigma_u\sigma_v).
\tag{31}
\]

Finite coupling gives \(r<1\). The exact marginal and source densities are

\[
\begin{aligned}
\mu(q_u,q_v)&=\frac14(1+r q_uq_v),\\
f_{\{u,v\}}&=
\frac{1+(r+\ell)q_uq_v+s_uq_u+s_vq_v}{1+r q_uq_v},\\
g_{\{u,v\}}&=
\frac{1+(r+\ell)q_uq_v-s_uq_u-s_vq_v}{1+r q_uq_v}.
\end{aligned}
\tag{32}
\]

For the odd coefficients,
\(\mathbb E[fq_u]=b_u^2/C\).
For the even coefficient, replica independence gives
\(\mathbb E[fq_uq_v]=t\,\mathbb E(X^2\sigma_u\sigma_v)/C=r+\ell\).
These four Fourier coefficients prove (32). Summing its four assignments yields

\[
\boxed{
\mathcal D_{\{u,v\}}
=\frac{s_u^2+s_v^2-2r s_us_v-\ell^2}{1-r^2}.
}
\tag{33}
\]

The first three terms are the squared odd projection; \(\ell^2/(1-r^2)\) is the common even variance. It cannot be dropped. GKS and the fourth-cumulant sign give

\[
0\le\operatorname{Cov}(X^2,\sigma_u\sigma_v)\le2b_ub_v.
\]

The upper bound follows by summing the two Wick cross-pair terms with weights \(w_xw_y\), including repeated physical labels. Therefore

\[
\boxed{
\delta\ge\mathcal D_{\{u,v\}}
\ge\frac{s_u^2+s_v^2-6r s_us_v}{1-r^2}
\ge\frac{1-3r}{1-r^2}(s_u^2+s_v^2)
\quad\text{if }r\le1/3.
}
\tag{34}
\]

This is an actual two-query estimate without a conditional arm probability. Separated vertices make \(r\) small. A sum over many such pairs is not justified: later pins generate further even modes, and each pair cannot be restarted at the empty-history law without their cost.

## Exact passage to the actual critical state

Keep \(w\) finitely supported while passing from free boxes to the prescribed actual critical free state. For a finite observed allocation set \(K\), define directly from the physical replicas

\[
f_K=\mathbb E(R_A\mid\eta_K),\quad
g_K=\mathbb E(R_B\mid\eta_K),\quad
h_K=\mathbb E(H\mid\eta_K),
\quad
R_A=\frac{2P^2}{C},\ R_B=\frac{2Q^2}{C},\
H=R_AR_B.
\tag{35}
\]

Every numerator here is a local spin observable. The finite conditional identities and inequalities therefore pass at every positive-probability allocation cylinder. In particular \(f_Kg_K-h_K\ge0\), the query signs are unchanged, and the finite-observation lower certificates survive. The original normalization is \(\mathbb EH=1-\delta\).

A further argument is required to identify \(h=fg\) after conditioning the complete infinite allocation. The following finite-box approximation supplies it; finite-volume conditional independence by itself would not.

### Finite free-boundary coupling

Let \(L\subset\Lambda\) be finite induced boxes, with the specified roots strictly inside \(L\), and first fix the entire allocation in \(\Lambda\). Let \(F_\Lambda(\eta)\) be the plus-FK connection probability between fixed roots \(x,y\) in the full allocated domain, at conditional coupling \(2\beta_c\) and free outer boundary. Let \(F_L(\eta_L)\) be the corresponding probability in the allocated induced graph inside \(L\), with free boundary. Absent roots give zero; a repeated root retains its allocation requirement. Define \(G_\Lambda,G_L\) similarly for a fixed minus pair \(z,w\). Domain monotonicity gives

\[
0\le F_L\le F_\Lambda\le1,\qquad
0\le G_L\le G_\Lambda\le1.
\]

There is a coupling of the large-domain FK law and the free inner law in which their rooted connection records agree unless a large-domain root cluster reaches the inner vertex boundary of \(L\). Here is the finite construction needed for that assertion. Condition the large-domain law on its exterior bonds; its inner law has the resulting FK boundary wiring. Couple that law above the free inner law using FK monotonicity. Explore, in the upper configuration, the union of all clusters meeting the interface vertices. Use the monotone single-edge coupling during this exploration. Every edge on the final outer boundary of that revealed union is closed in the upper configuration and therefore closed in the lower configuration. Conditional on the recorded cut, the unqueried complement has the same free FK specification in both copies: no boundary wiring reaches it. Use identical draws there. Thus any root outside the upper interface cluster has identical connection information in the two copies. No comparison of unrestricted allocation-conditioned source laws is involved.

Let \(E_x^+(L)\) be the event that the actual plus cluster from \(x\) reaches the inner vertex boundary of \(L\), using a path inside \(L\). Define the other typed-root events in the same way. For fixed \(L\) these are local events. A full-domain path reaching that boundary has a first hit, and its prefix is entirely inside \(L\), so the event has no hidden dependence on the far exterior. Integrating the coupling first over the exterior bonds and then the original allocation law \(\mu_\Lambda\) gives

\[
\begin{aligned}
0\le\mathbb E_{\mu_\Lambda}(F_\Lambda-F_L)
&\le\mathbb P_\Lambda(E_x^+(L))+\mathbb P_\Lambda(E_y^+(L)),\\
0\le\mathbb E_{\mu_\Lambda}(G_\Lambda-G_L)
&\le\mathbb P_\Lambda(E_z^-(L))+\mathbb P_\Lambda(E_w^-(L)).
\end{aligned}
\tag{36}
\]

Only the root of the connection might suffice; the displayed union is convenient and remains valid at repeated roots. The pointwise elementary inequality
\(0\le F_\Lambda G_\Lambda-F_LG_L\le(F_\Lambda-F_L)+(G_\Lambda-G_L)\)
gives the corresponding product estimate.

### Conditional source factorization

For any bounded allocation-cylinder function \(\psi\), finite conditional independence and FK sign averaging give

\[
\begin{aligned}
\mathbb E_\Lambda[\psi P_xP_y]
&=\mathbb E_{\mu_\Lambda}[\psi F_\Lambda],\\
\mathbb E_\Lambda[\psi Q_zQ_w]
&=\mathbb E_{\mu_\Lambda}[\psi G_\Lambda],\\
\mathbb E_\Lambda[\psi P_xP_yQ_zQ_w]
&=\mathbb E_{\mu_\Lambda}[\psi F_\Lambda G_\Lambda],
\end{aligned}
\tag{37}
\]

where \(P_x=(\sigma_x+\tau_x)/2\) and \(Q_x=(\sigma_x-\tau_x)/2\).
The physical observables on the left are local. Their free-box limits thus require no passage of an infinite conditional disintegration.

Replace \(F_\Lambda,G_\Lambda\) on the right by \(F_L,G_L\). The absolute errors are bounded by \(\|\psi\|_\infty\) times the gaps in (36). Now first send \(\Lambda\) to the whole lattice with \(L\) fixed. All error probabilities are local, and \(F_L,G_L,\psi\) are allocation-cylinder functions, so this limit is the actual critical law.

For a fixed infinite allocation, \(F_L\) and \(G_L\) increase with \(L\), remaining bounded by one. Let their limits be \(F_\infty,G_\infty\). The frozen work/colored-cluster-nonpercolation.md proves that the actual critical typed root clusters are finite almost surely. Therefore each root-to-boundary probability on the right of (36), after the first limit, tends to zero as \(L\) increases. Bounded convergence then turns (37) into the corresponding identities with \(F_\infty,G_\infty,F_\infty G_\infty\).

The identities hold against every bounded allocation cylinder. The monotone class theorem identifies the conditional expectations given the full allocation:

\[
\begin{aligned}
\mathbb E(P_xP_y\mid\eta)&=F_\infty(\eta),\\
\mathbb E(Q_zQ_w\mid\eta)&=G_\infty(\eta),\\
\mathbb E(P_xP_yQ_zQ_w\mid\eta)&=F_\infty(\eta)G_\infty(\eta).
\end{aligned}
\tag{38}
\]

Finite nonnegative smearing over all original source coordinates proves

\[
\boxed{
\mathbb E(P^2Q^2\mid\eta)
=\mathbb E(P^2\mid\eta)\mathbb E(Q^2\mid\eta),
\qquad h=fg.
}
\tag{39}
\]

This proves the factorization needed for the source observables. It does not assume an infinite quenched DLR theorem, or uniqueness on every possible deterministic color domain. The calculation uses a finite FK boundary coupling, local free-box convergence, and the actual averaged absence of infinite colored clusters, in that order. The existing critical marked-source identification agrees with this same physical moment limit, so all four original source weights and both pair normalizers remain intact.

### Full allocation scan

Enumerate the lattice vertices by finite shells and reveal only their allocation bits. For each fixed finite smearing, \(f,g\) are bounded; their bounds may depend on \(w,C\), which is harmless in this fixed-source passage. Allocation martingale convergence and (39) give
\(a_t\to f,\ b_t\to g,\ h_t\to fg\).
The nonnegative covariance increments pass by monotone convergence, and the terminal conditional covariance vanishes. Thus the exact complete-allocation identities (5), (15), and (26), with the original physical \(\delta\), hold in the actual critical law.

The source entropy is the increasing limit of its finite-prefix entropies. Conditional Jensen supplies the same uniform ceiling, so (16)–(17) hold without an expected query-count hypothesis. This is deliberately an infinite allocation scan, not an almost-surely finite cluster-certification stopping time.

For the shared predictor the finite-prefix density is

\[
\frac{d(\mu_\cap)|_{\mathcal F_t}}{d\mathbb Q|_{\mathcal F_t}}
=\frac{h_t}{a_tb_t}\frac{\prod_{j<t}z_j}{1-\delta}
\le\frac1{1-\delta}.
\tag{40}
\]

It is uniformly integrable. On the actual coexistence law \(fg>0\), and by (39) the first ratio tends to one. Hence the limiting density is (20), now with an infinite product, and the exact entropy decomposition (21) follows. Any cemetery or singular auxiliary mass is retained in \(\mathbb Q\). There is no claim that the full allocation scan terminates.

The constant coexistence entropy bounds also admit a direct check by data processing from the physical positive lifts. The actual allocation law is the projection of
\(H\mathbb P_{\sigma,\tau}/(1-\delta)\), and its source reference is the projection of \(R_A\mathbb P_{\sigma,\tau}\). Jensen bounds their lifted entropies by
\(\log(\mathbb EH^2/(1-\delta)^2)\) and
\(\log(\mathbb E[R_AR_B^2]/(1-\delta)^2)\).
The moments in (22) give the constants in (24); the entropy chain rules and (25) then pass monotonically.

Only after this fixed-smearing critical passage may \(w=w_R\) grow with source scale. The ceilings remain uniform under their displayed hypotheses. None supplies a positive macroscopic lower bound.

### Repaired limit step

The first draft conservatively retained a possible nonnegative residual
\(r_\infty=fg-\mathbb E(H\mid\eta)\) and proved only an allocation lower certificate. The invalid shortcut would have been to commute finite conditional independence with conditioning an entire infinite allocation. Equations (36)–(39) close that specific gap by an averaged finite-box approximation. The initial residual route remains a valid fallback for states without the required colored-cluster nonpercolation; it is no longer an unresolved condition in the actual critical free state considered here.

## Failure record and next question

* Hidden marks do not retain the logarithmic information lower bound of a revealed distant connection; the uniform ceiling (17) directly precludes that transfer.
* Color interchange equates the initial one-bit biases. Later pins do not preserve it. The common even-mode cost in (26) and (33) remains.
* A source-information ceiling does not yield a positive same-query product. Equations (15) and (21) retain the positive-response quantities whose macroscopic lower estimate is still missing.
* Summing empty-history one-site or two-site certificates over many vertices is unproved. The even-mode subtraction must be controlled, and the predecessor has an actual distinct-four-source capacity counterexample.
* The finite graph conditional variance identity (28) is not by itself an estimate of the original fourth deficit.

The coordinator's separate [soft-source information boundary](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/soft-source-information-boundary.md) gives an abstract symmetric FKG example showing that the moment and information ceilings alone do not force a positive same-query overlap. It is not an actual pair-Ising-source counterexample.

A concrete next target is a useful comparison between the actual same-smearing source variance and its original deficit, or a bound on the common even mode on a suitable mesoscopic allocation observation. The exact decomposition (26) identifies that additional input; the current bounded-information theorem does not supply it.

## Source ledger

The following predecessor files were read through GitHub at the explicit freeze 11f4cb071a9f4fc96087f31676fd34b64c152979, under research/critical-3d-ising-conformal-limit-defect/:

* work/source-cluster-exploration-drift.md: marked normalization, pinned-history FKG, Bayes drift, and finite-energy/entropy comparison. The old source-certification terminal entropy was not copied.
* work/two-source-exploration-entropy.md: product predictor, Bernoulli normalization, and coexistence entropy bookkeeping. The present experiment has no revealed-mark density and retains soft terminal factors.
* work/legal-query-arm-response.md and work/source-query-spatial-spread.md: checked to locate the previous geometric target. No unproved arm-frequency or marked-log-budget transfer is adopted.
* work/colored-cluster-nonpercolation.md: critical nonpercolation, used in the finite-box approximation (36)–(39). Infinite full-allocation factorization is proved here from that averaged input and the finite free-FK coupling.
* work/wick-increment-comparison.md: repeated-label nonnegative Wick remainder and finite-list critical passage.
* msg/overlap-capacity-fourpoint-obstruction.md: pre-existing distinct-four-source two-pivot obstruction. The present same-smearing calculation retains its own even term explicitly.

The literature search found quantitative correlation inequalities for product measures, including [Kalai–Keller–Mossel](https://arxiv.org/abs/1511.04600) and [De–Nadimpalli–Servedio](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2021.69). Their product-measure hypotheses do not apply directly to the dependent critical allocation law. Neither is a proof input.

The exact finite rational-coupling development check is check/query-bridge-check.py with its recorded output. It tests source normalization, finite allocation factorization, query telescoping, entropy ceilings, and the two-bit correction. It is not an independent review or a critical-scale experiment.

The research coordinator supplied the finite-box factorization argument (36)–(39). The query-bridge contributor independently checked its monotone boundary coupling, local-event scope, order of limits, and monotone-class step before integrating it. These are development contributions. The separate nonparticipant endpoint reviewer subsequently reconstructed the complete finite proof, all constants, the finite-observation correction, and the exact critical extension, accepting them in the [full review record](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/query-bridge-review.md). Its two requested clarifications, the condition \(C_{12}>0\) in (11) and an obsolete equation reference, were incorporated.

