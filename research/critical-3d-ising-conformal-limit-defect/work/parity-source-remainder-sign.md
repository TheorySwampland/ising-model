# Actual-source remainder sign and finite calibration

Research date: 2026-10-08. The actual positive parity-source lift has a nonnegative higher-replica remainder mean for every even spin character on a finite ferromagnetic tree, with an explicit nonlinear lower bound and all four independently weighted source legs retained. A conditional-covariance representation and exact pendant reduction also produce a negative remainder mean on a strongly coupled noncubic graph with four distinct source marks. The complete structural proof appears as (S1)–(S26).

A separate homogeneous four-cycle calculation, retained in full as (C1)–(C18), gives strictly positive remainder, lifted energy shift, and mean kernel response at every finite positive coupling. Its actual source kernel nevertheless has a negative Walsh coefficient at sufficiently strong coupling. These finite results describe the actual conditional Gram lift; they neither establish nor refute a sign theorem for the original full cubic critical source, improve its complete thermal-response order, or change its prescribed profiles, window, and cooling path.

## Tree sign and conditional-covariance obstruction

Research date: 2026-10-08. On a finite ferromagnetic tree, the actual positive parity-source lift makes the higher-replica remainder nonnegative in mean for every even spin character. The statement retains four independently weighted source legs. Its proof uses the exact source-conditioned edge factors, rather than replacing the positive lift by an unprojected signed clock insertion.

There is no corresponding graph-uniform sign theorem, even with four distinct source marks and a probe edge disjoint from them. A fused-source identity identifies the remainder mean with an off-diagonal conditional covariance discarded by the parity observation. That covariance is negative on a strongly coupled four-vertex complete graph. An exact pendant reduction converts this calibration to four distinct marks while preserving the entire source lift on the core graph. The counterexample is finite, noncubic, and outside the critically dominated coupling range; it makes no claim about the original cubic critical source.

### Actual positive lift

Let \(G\) be a finite connected free zero-field ferromagnetic graph with positive finite couplings. Take four independent Ising replicas with law \(\mathbb V=\mu^{\otimes4}\), grouped into two clock copies \(\Theta,\Phi\), and put \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\), with parity marginal \(\pi\). For the four nonnegative weight arrays \(w_i\), retain

\[
A_i=\sum_xw_i(x)>0,\qquad A=\prod_iA_i,\qquad
F(\Theta)=\operatorname{Re}\prod_{i=1}^4
\left[A_i^{-1}\sum_xw_i(x)e^{i\Theta_x}\right],
\qquad X=\frac{F(\Theta)+F(\Phi)}2.
\tag{S1}
\]

Here \(M_i=\sum_xw_i(x)\sigma_x\) and \(D=-\operatorname{cum}(M_1,M_2,M_3,M_4)\). Work where the source mean \(c\) below is positive, as it is in the tree theorem and finite calibration.

The [accepted Gram construction](charged-cut-parity-response.md#common-parity-kernel) gives

\[
P(p)=\mathbb E_{\mathbb V}(X\mid p)\ge0,\qquad
c=\mathbb E_{\mathbb V}X=\frac{D}{2A}>0,\qquad
\frac{d\widehat\mu}{d\mathbb V}=\frac{P(p)}c,
\qquad
\frac{d\mu^{\rm par}}{d\pi}=\frac{P(p)}c.
\tag{S2}
\]

In particular, \(\widehat\mu\) retains the vacuum conditional law given the entire parity field. All source means below are taken in this actual positive lift.

For an even vertex set \(B\), define

\[
Y_B^{(j)}=\prod_{x\in B}\sigma_x^{(j)},\qquad
m_B=\mathbb E_\mu Y_B,\qquad
H_B=\prod_{j=1}^4Y_B^{(j)}-m_B^4
-m_B^3\sum_{j=1}^4(Y_B^{(j)}-m_B),\qquad
q_B=\mathbb E_{\widehat\mu}H_B.
\tag{S3}
\]

For \(B=\partial e\), this is exactly the higher-replica bond remainder already used in [the local-score theorem](parity-local-score.md#replica-order-remainder). The present result concerns its sign under the source lift, not another estimate of its previously proved moment norm.

### Tree source factorization

First suppose \(G\) is a tree and the source consists of one fixed ordered tuple \(\boldsymbol x=(x_1,x_2,x_3,x_4)\), allowing repeated vertices. Root and orient the tree. For an edge \(a\), let \(r_a\in\mathbb Z/4\mathbb Z\) be the number of source marks in its descendant component, counted with multiplicity. Write \(t_a=\tanh J_a\), so \(0<t_a<1\).

For one clock copy the root angle is uniform and the edge angle increments are independent. Their character means are

\[
c_r(t)=\mathbb E e^{ir(\Theta_{a_+}-\Theta_{a_-})},
\qquad
(c_0,c_1,c_2,c_3)=(1,t,t^2,t).
\tag{S4}
\]

The total source charge is four, so its root factor is one. Thus \(F_{\boldsymbol x}=\cos(\sum_ar_a(\Theta_{a_+}-\Theta_{a_-}))\), and \(c_{\boldsymbol x}=\prod_ac_{r_a}(t_a)>0\).

Under the two-clock vacuum, the full site parity is equivalently its root parity together with all edge parities \(p_a\). The two-clock increment pairs are independent over edges. Conditioning on the entire parity field therefore only fixes the parity of each increment pair separately. Reversing either increment preserves that constraint and its probability, so its conditional character mean is real. A direct two-point parity conditioning gives

\[
P_{\boldsymbol x}(p)=\prod_aP_{r_a,t_a}(p_a),\qquad
P_{r,t}(s)=\frac{c_r(t)+s\,t^2c_{r+2}(t)}{1+s\,t^4},
\quad s\in\{-1,1\}.
\tag{S5}
\]

Here and below character indices are modulo four. In units of \(\pi/2\), let \(\delta=2(\Theta_{a_+}-\Theta_{a_-})/\pi\) and \(\delta'=2(\Phi_{a_+}-\Phi_{a_-})/\pi\), modulo four. The numerator follows by inserting \((1+s(-1)^{\delta+\delta'})/2\): the first clock character changes from \(r\) to \(r+2\), and the second clock contributes \(c_2=t^2\). Formula (S5) is nonnegative for every \(r,s\); for \(r=2,s=-1\) it is zero.

The four-replica bond increment vectors consequently remain independent over edges in the actual lift \(P_{\boldsymbol x}/c_{\boldsymbol x}\). Their source parity mean \(\nu_r(t)\) and single-replica mean \(\mu_r(t)\) are

\[
\begin{array}{c|ccc}
r&0&1,3&2\\ \hline
\nu_r(t)&t^4&t^2&1\\[2pt]
\mu_r(t)&t&
\displaystyle\frac{t(1+t^2+2t^4)}{1+t^2+t^4+t^6}&
\displaystyle\frac{t(1+t^2)}{1+t^4}.
\end{array}
\tag{S6}
\]

Indeed, multiplying the vacuum parity probability \((1+s t^4)/2\) by \(P_{r,t}(s)/c_r(t)\) gives mean \(\nu_r=t^2c_{r+2}/c_r\). For four independent bond signs of vacuum mean \(t\),

\[
\mathbb E(Y^{(1)}\mid p_a=s)=\frac{t+s t^3}{1+s t^4}.
\]

Averaging this exact conditional mean against the source parity probabilities gives the second row of (S6). This computation uses the unchanged vacuum conditional distribution; the source replicas are not asserted to be independent of one another.

The entries satisfy

\[
0<\mu_r(t)\le\nu_r(t)^{1/4}.
\tag{S7}
\]

For \(r=0\) there is equality, and for \(r=2\) this is just \(\mu_2\le1\). For \(r=1,3\), put \(s=\sqrt t\), \(N=1+t^2+2t^4\), and \(Q=1+t^2+t^4+t^6\). The required \(\mu_1\le\sqrt t\) is \(Q-sN\ge0\), and

\[
Q-sN
=1-s+s^4-s^5+s^8-2s^9+s^{12}
=(1-s)\big[(1-s^{11})+s^4(1-s^6)+s^8(1-s)\big]\ge0.
\tag{S8}
\]

This is an elementary positive factorization on \(0<s<1\).

### Every even character on a tree

For an even vertex set \(B\), there is a unique edge subset \(E_B\) of the tree whose odd boundary is \(B\). The exact spin identity is \(Y_B^{(j)}=\prod_{a\in E_B}Y_a^{(j)}\). For a fixed source tuple, independence of the edge vectors in the lift gives

\[
x_{B,\boldsymbol x}:=\mathbb E_{\widehat\mu_{\boldsymbol x}}Y_B^{(1)}
=\prod_{a\in E_B}\mu_{r_a}(t_a),\qquad
y_{B,\boldsymbol x}:=
\mathbb E_{\mu^{\rm par}_{\boldsymbol x}}\prod_{v\in B}p_v
=\prod_{a\in E_B}\nu_{r_a}(t_a)
\ge x_{B,\boldsymbol x}^{\,4}.
\tag{S9}
\]

Now restore all four independently weighted legs in (S1). Their original tuple weights are \(\omega(\boldsymbol x)=\prod_iw_i(x_i)/A\). The positive lift is the exact mixture of the fixed-tuple lifts with posterior weights

\[
\rho(\boldsymbol x)=\frac{\omega(\boldsymbol x)c_{\boldsymbol x}}
{\sum_{\boldsymbol z}\omega(\boldsymbol z)c_{\boldsymbol z}},
\qquad \sum_{\boldsymbol x}\rho(\boldsymbol x)=1.
\tag{S10}
\]

No coordinates are identified in this mixture. Convexity of the fourth power and (S9) show, with \(x_B=\mathbb E_{\widehat\mu}Y_B^{(1)}\) and \(y_B=\mathbb E_{\mu^{\rm par}}\prod_{v\in B}p_v\),

\[
y_B\ge\sum_{\boldsymbol x}\rho(\boldsymbol x)
x_{B,\boldsymbol x}^{\,4}\ge x_B^4.
\]

Replica exchangeability of the vacuum and its parity-measurable source density makes all four single-replica means equal to \(x_B\). Consequently

\[
\boxed{
q_B=y_B-4m_B^3x_B+3m_B^4
\ge (x_B-m_B)^2(x_B^2+2m_Bx_B+3m_B^2)\ge0.
}
\tag{S11}
\]

The empty character has \(H_\varnothing=0\). The theorem covers physical bond probes, absent chords through their two-vertex characters, and larger even vertex sets. Its mechanism is the exact tree increment factorization. A loop removes that factorization, so (S11) is not a statement about the original full cubic model.

### A conditional covariance representation

On a general finite graph, choose two distinct core vertices \(a,b\) and the calibration source tuple \((a,a,a,b)\). The four-state clock identity gives

\[
F(\Theta)=\cos(3\Theta_a+\Theta_b)
=\cos(\Theta_b-\Theta_a)
=\frac{Y_f^{(1)}+Y_f^{(2)}}2,\qquad f=\{a,b\},
\tag{S12}
\]

where \(Y_f=\sigma_a\sigma_b\); \(f\) may be a physical edge. Put \(T_f=\sum_{j=1}^4(Y_f^{(j)}-m_f)\), \(S_f^\pi=\mathbb E_{\mathbb V}(T_f\mid p)\), and \(m_f=\mu Y_f>0\). The two-clock average in (S1) is \(X=\frac14\sum_jY_f^{(j)}\), so its actual kernel is

\[
P_f=m_f+\frac14S_f^\pi,\qquad c_f=m_f.
\tag{S13}
\]

Its nonnegativity is also a case of the accepted Gram kernel. For a physical probe edge \(e\), let \(T_e,S_e^\pi\) be defined similarly. The exact representation is

\[
\boxed{
q_e=\frac{m_e^3}{4m_f}\,
\mathbb E_{\mathbb V}\operatorname{Cov}_{\mathbb V}(T_e,T_f\mid p).
}
\tag{S14}
\]

To prove it, use \(\mathbb V H_e=0\), (S13), and parity measurability of \(S_f^\pi\). Since \(H_e=p_e-m_e^4-m_e^3T_e\), replica independence gives

\[
\mathbb E(H_eS_f^\pi)
=4m_e^3\operatorname{Cov}_\mu(Y_e,Y_f)
-m_e^3\mathbb E(S_e^\pi S_f^\pi).
\]

The law of total covariance identifies the bracket with \(\mathbb E\operatorname{Cov}(T_e,T_f\mid p)\), because \(\operatorname{Cov}(T_e,T_f)=4\operatorname{Cov}_\mu(Y_e,Y_f)\). This proves (S14) while retaining the parity projection.

For a family of bond probes, the matrix \(M_{ef}=\mathbb E_{\mathbb V}\operatorname{Cov}_{\mathbb V}(T_e,T_f\mid p)\) is positive semidefinite. Its diagonal entries are nonnegative, but this does not give the signs of its off-diagonal entries. Equation (S11) shows that its bond entries are nonnegative on trees. The following calculation shows that loops can give a negative off-diagonal entry.

### Exact four-vertex calculation

Take the complete graph on vertices \(1,2,3,4\), with a common coupling \(J>0\), and write \(x=e^{2J}\). All edge means equal \(m\), and the four-spin moment is \(n\), where the three spin-count orbits give

\[
m=\frac{x^4-1}{x^4+4x+3},\qquad
n=\frac{x^4-4x+3}{x^4+4x+3}.
\tag{S15}
\]

Indeed the partition function is \(2e^{6J}+8+6e^{-2J}\). For opposite edges \(f=12\) and \(e=34\), set

\[
V=1-m^2,\quad C_1=m-m^2,\quad C_0=n-m^2,\quad
h=mn^3(1-n),
\]

\[
A_+=1+6m^4+n^4,\qquad
A_{\rm o}=1-n^4,\qquad
A_-=1-2m^4+n^4.
\tag{S16}
\]

Fourier inversion of the four-replica parity law gives \(16\pi(p)=1+m^4\sum_{i<j}p_ip_j+n^4p_1p_2p_3p_4\). For \(r=p_1p_2\), \(s=p_3p_4\), \(u=(p_1+p_2)(p_3+p_4)\), and \(Q=rs\), differentiation with respect to the single physical coupling \(J_f\) gives

\[
S_f^\pi(p)=
\frac{4[m^3(Vr+C_1u+C_0s)+hQ]}{16\pi(p)}.
\tag{S17}
\]

The formula for \(S_e^\pi\) exchanges \(r\) and \(s\). The derivative coefficients follow directly from the three energy covariances \(V,C_1,C_0\), and \(\partial_{J_f}n=m(1-n)\). Thus (S17) is the actual parity score, not a derivative that changes all six couplings together.

Define

\[
N_+=4[m^3(V+4C_1+C_0)+h],\qquad
N_{\rm a}=4[m^3(V-4C_1+C_0)+h],\qquad
N_{\rm b}=4[-m^3(V+C_0)+h].
\]

There are two all-equal parity configurations, eight configurations with an odd number of minus signs, and six configurations with exactly two minus signs. In the last class, two place the minus signs on one of the pairs \(12,34\), and four split them between the pairs. Summing (S17) on these orbits gives

\[
\begin{aligned}
I_{ef}:=\mathbb E_\pi(S_e^\pi S_f^\pi)
&=\frac{N_+^2}{8A_+}
+\frac{8[h^2-m^6(1-n)^2]}{A_{\rm o}}
+\frac{N_{\rm a}^2+2N_{\rm b}^2}{8A_-},\\
M_{ef}:=\mathbb E\operatorname{Cov}(T_e,T_f\mid p)
&=4C_0-I_{ef},\qquad
q_e=\frac{m^2}4M_{ef}.
\end{aligned}
\tag{S18}
\]

All three denominators are positive for finite \(J\), since they are sixteen times positive parity probabilities.

The sign can be read analytically at strong coupling. Put \(z=x^{-1}\). Substitution of (S15) into the three terms of \(I_{ef}\) in (S18), in their displayed order, gives

\[
\begin{array}{c|l}
\text{term}&\text{expansion through order }z^8\\ \hline
4C_0&32z^4-64z^6-256z^7-160z^8+O(z^9)\\
\text{first term of }I_{ef}&256z^6+512z^7+256z^8+O(z^9)\\
\text{second term of }I_{ef}&-512z^6+256z^7+O(z^9)\\
\text{third term of }I_{ef}&32z^4+192z^6-1024z^7-224z^8+O(z^9).
\end{array}
\tag{S19}
\]

These expansions follow by ordinary finite rational division; for example \(m=1-4z^3-4z^4+16z^6+28z^7+12z^8+O(z^9)\) and \(n=1-8z^3+32z^6+24z^7+O(z^9)\). Their subtraction proves

\[
M_{ef}=-192z^8+O(z^9),\qquad
q_e=-48z^8+O(z^9)<0
\quad\text{for all sufficiently small positive }z.
\tag{S20}
\]

An exact finite calibration is \(x=19\), equivalently \(\tanh J=9/10\), with source tuple \((1,1,1,2)\):

\[
q_{34}=
-\frac{1560955843773896993948281242440938889717919}
{601849059130962635586304783051013512445285642553800}<0.
\tag{S21}
\]

This value follows from (S15)–(S18). A separate exact calculation using all sixteen parity states and their conditional physical energy numerators gives the same fraction, retaining the actual projected source ratio.

### Exact separation of source marks

The repeated calibration can be converted to distinct source supports without taking a limit. More generally, start with any finite core graph and the four nonnegative weight arrays in (S1). For each leg \(i\) and each vertex \(v\) with \(w_i(v)>0\), attach a new leaf \(\ell_{i,v}\) to \(v\). Give every leaf of leg \(i\) the same tangent \(0<\tau_i<1\), and move its original weight without rescaling:

\[
\widetilde w_i(\ell_{i,v})=w_i(v).
\tag{S22}
\]

The four new supports are disjoint, even if the core supports overlap. Their individual total weights \(A_i\), and hence \(A\), are unchanged. A collection of unmodified legs may instead be retained if their core supports are pairwise disjoint; those supports are automatically disjoint from the new leaves. Each unmodified leg has attenuation factor one.

For each physical replica, write the leaf spin as its parent spin times an independent bond sign. All these leaf signs are independent of the entire core configuration and of one another. Their four-replica products \(z_{i,v}\) are therefore independent of the core, and

\[
p_{\ell_{i,v}}=p_vz_{i,v}.
\tag{S23}
\]

Thus observing the full extended parity field is equivalent to observing core parity and the independent leaf-parity noises. In particular, for any bounded four-replica core observable \(A_0\),

\[
\mathbb E_{\mathbb V_{\rm ext}}(A_0\mid p_{\rm ext})
=\mathbb E_{\mathbb V_{\rm core}}(A_0\mid p_{\rm core}).
\tag{S24}
\]

For either clock copy, its complex spin is linear in its two Ising spins. Conditional integration over a leaf gives \(\mathbb E(e^{i\Theta_{\ell_{i,v}}}\mid\text{core})=\tau_i e^{i\Theta_v}\). The four selected leaves are distinct in every source tuple, so their conditional expectations multiply. With \(\tau=\prod_i\tau_i\), retaining a factor one for every unmodified leg, this proves

\[
\mathbb E(X_{\rm ext}\mid\text{four core replicas})
=\tau X_{\rm core},\qquad
c_{\rm ext}=\tau c_{\rm core}.
\tag{S25}
\]

Consequently the actual extended source parity law has core marginal \(\mu_{\rm core}^{\rm par}\): test against any core-parity function in (S2), then apply (S25). Combining this marginal identity with the unchanged conditional kernel (S24) proves the stronger physical-lift identity

\[
\boxed{
\widehat\mu_{\rm ext}\big|_{\text{four core replicas}}
=\widehat\mu_{\rm core}.
}
\tag{S26}
\]

This proof does not assert \(\mathbb E_{\widehat\mu}A_0=\mathbb E(XA_0)/c\) for a general physical observable. It first uses parity-measurable tests to identify the observed marginal, and then uses the retained vacuum conditional kernel. All four source coordinates remain independently summed throughout.

Apply (S26) to the complete graph calibration by attaching three leaves to vertex \(1\), placing one unit source on each leaf, and retaining the fourth unit source at vertex \(2\). For any positive finite leaf couplings, all four source marks are distinct and the source-free probe edge \(34\) has exactly the negative value in (S21). The base marginal and its means are unchanged by free leaf insertion. The resulting simple graph has maximum degree six, but contains the complete-graph triangles and retains its strong core coupling; it is not the nearest-neighbor cubic critical model.

### Scope and provenance

The tree theorem (S11) is an actual-source positive nonlinear inequality for every even character and arbitrary independent nonnegative weights. The general representation (S14) identifies a different obstruction: the off-diagonal conditional covariance discarded by parity need not be nonnegative. The exact separation theorem (S26) preserves the whole core lift, so the negative finite example cannot be dismissed solely because the intermediate calibration used repeated marks.

These results neither establish nor refute a sign theorem for the original full cubic critical source. They do not alter its four prescribed smooth profiles, source-excluding thermal window, or cooling path. They also do not improve the complete-response order or replace the previously proved compensated \(\ell^2\) bound.

The research lead (/root) supplied the physical-edge tree-factor calibration. The finite_audit coordinating branch supplied the conditional-covariance representation, independently derived the exact pendant reduction, and proposed the extension to every even character and the positive factorization in (S8). The source author separately derived the pendant reduction after the finite negative calibration had been identified in a parallel branch. The gram-sign branch developed the tree path-probe factor calculation. The source author reconstructed the representation, factorization, independent weighted mixture, full-lift reduction, and complete-graph orbit calculation before writing this note. The gram-sign branch separately checked the exact value (S21) by the actual sixteen-state parity projection. These are development checks, not a nonparticipating manuscript review. The completed [nonparticipating actual-file review](../msg/parity-source-remainder-sign-review.md) passes all twenty-six equations and their stated scope. The [canonical structural section](parity-source-remainder-sign.md#tree-sign-and-conditional-covariance-obstruction) preserves the complete proof with labels (S1)–(S26).

The new rational simplification and single exact finite calibration did not rerun an old verifier or simulation. No shared navigation file or commit was changed by this source and its canonical integration.

## Four-cycle sign and Walsh coefficient

Research date: 2026-10-08. On a homogeneous four-cycle with one distinct positive source at each vertex, the higher-replica remainder has strictly positive mean under the actual positive parity lift, at every finite positive coupling. The proof evaluates the vacuum conditional score under the source parity law. It also gives an exact negative Walsh coefficient of the actual source kernel at sufficiently strong coupling, despite positivity of the remainder mean.

This is a finite-cycle calibration of the original Gram construction. Its four source sums are independent, with singleton supports and arbitrary positive weights. It does not replace the prescribed smooth profiles, the full cubic background, or the source-excluding thermal window. No sign theorem for the original cubic source law, or quantitative control of its leading thermal cancellation, follows from this example.

### A positive Walsh numerator

Let \(\mu\) be any probability law on spins on a finite vertex set, and take four independent copies. No graph, zero-field, or ferromagnetic assumption is needed in this paragraph. For a bond \(e=uv\), write

\[
Y_e^{(j)}=\sigma_u^{(j)}\sigma_v^{(j)},\qquad
m=\mathbb E_\mu Y_e,\qquad
p_x=\prod_{j=1}^4\sigma_x^{(j)},\qquad
H_e=\prod_{j=1}^4Y_e^{(j)}-m^4
-m^3\sum_{j=1}^4(Y_e^{(j)}-m).
\tag{C1}
\]

For a vertex subset \(T\), set \(\chi_T(p)=\prod_{x\in T}p_x\) and \(g_T=\mathbb E_\mu\prod_{x\in T}\sigma_x\). Independence of the four copies gives

\[
\boxed{
\begin{aligned}
\mathbb E_{\mu^{\otimes4}}[H_e\chi_T(p)]
&=(g_{T\triangle\{u,v\}}-mg_T)^2
\left[(g_{T\triangle\{u,v\}}+mg_T)^2+2m^2g_T^2\right]\\
&\ge0.
\end{aligned}}
\tag{C2}
\]

Indeed, with \(a=g_{T\triangle\{u,v\}}\) and \(b=g_T\), the left side is \(a^4-4m^3ab^3+3m^4b^4\), which factors as displayed. For \(T=\varnothing\), it vanishes.

Let \(\pi\) be the parity marginal of \(\mu^{\otimes4}\). For any actual parity source kernel \(P\) on this finite parity space, normalized by \(c=\mathbb E_\pi P>0\), its vacuum-conditional lift satisfies

\[
\mathbb E_{\widehat\mu}H_e
=\frac1c\sum_T\widehat P(T)
\mathbb E_{\mu^{\otimes4}}[H_e\chi_T(p)],\qquad
\widehat P(T)=2^{-|V|}\sum_pP(p)\chi_T(p).
\tag{C3}
\]

Thus nonnegative Walsh coefficients of \(P\) would suffice for a nonnegative remainder mean. Positivity of the function \(P\), or positivity of Fourier coefficients of its undivided source numerator, does not supply that additional property. The cycle below makes this distinction explicit.

### Four distinct sources and the actual lift

Take the cycle with vertices \(0,1,2,3\) and edges \(01,12,23,30\), all with coupling \(J>0\), zero field, and free boundary. Let

\[
t=\tanh J,\qquad
m=\frac{t(1+t^2)}{1+t^4},\qquad
h=\frac{2t^2}{1+t^4},\qquad
m^2=\frac{h(1+h)}2,\qquad 0<h<1.
\tag{C4}
\]

The single-copy adjacent correlation is \(m\), both diagonal correlations and the four-spin correlation are \(h\). These formulas follow by expanding the four factors \(1+t\sigma_i\sigma_j\): the even-subgraph denominator is \(1+t^4\), an adjacent pair has numerator \(t+t^3\), and a diagonal pair or all four vertices has numerator \(2t^2\).

Use \(M_i=w_i\sigma_i\) with arbitrary \(w_i>0\), and put \(\mathcal A=\prod_iw_i\). These are four independently summed nonnegative sources, each supported at its own marked vertex. Their deficit and normalized clock source mean are

\[
D=-\operatorname{cum}(M_0,M_1,M_2,M_3)
=\mathcal A(2m^2+h^2-h)=2\mathcal A h^2,
\qquad c=\frac{D}{2\mathcal A}=h^2.
\tag{C5}
\]

Let \(\Theta,\Phi\) be the two clock copies corresponding to the four Ising copies, and let \(F(\Theta)=\cos(\Theta_0+\Theta_1+\Theta_2+\Theta_3)\). Use exactly the accepted [positive common-parity construction](charged-cut-parity-response.md#common-parity-kernel):

\[
P(p)=\mathbb E_{\mathbb V}\left[
\frac{F(\Theta)+F(\Phi)}2\,\middle|\,p\right],\qquad
\nu(p)=\frac{P(p)}{c}\pi(p),\qquad
\frac{d\widehat\nu}{d\mathbb V}=\frac{P(p)}c,
\quad \mathbb V=\mu_J^{\otimes4}.
\tag{C6}
\]

Here \(0\le P\le1\) by the finite Gram construction, and \(\pi\) is the vacuum parity law. The lift \(\widehat\nu\) preserves the vacuum conditional law given parity. The signed unprojected function \(F\) is used only to compute the parity numerator, not as the density of this lift. The weights in (C5) cancel through precisely the original normalization.

### Exact parity law

For a parity configuration, abbreviate

\[
A_p=p_0p_1+p_1p_2+p_2p_3+p_3p_0,\qquad
B_p=p_0p_2+p_1p_3,\qquad C_p=p_0p_1p_2p_3.
\]

The vacuum Fourier coefficients are \(\mathbb E_\pi\chi_T=g_T^4\), so

\[
16\pi(p)=1+m^4A_p+h^4B_p+h^4C_p.
\tag{C7}
\]

The source numerator is

\[
16\pi(p)P(p)=h^2+m^4A_p+h^3B_p+h^4C_p.
\tag{C8}
\]

For completeness, this can be computed without conditional kernels. In one clock copy represented by two Ising spins, set \(h_T=\prod_{x\in T}\sigma_x\tau_x\). The normalized four-source expansion is

\[
F(\sigma,\tau)=-\frac14(\sigma_{0123}+\tau_{0123})
+\frac14\sum_{|I|=2}\sigma_I\tau_{I^c}.
\]

Consequently

\[
\mathbb E_{\rm clk}(Fh_T)
=\frac12\left[
\sum_{\{ij\}\mid\{kl\}}g_{T\triangle\{i,j\}}g_{T\triangle\{k,l\}}
-g_{T\triangle\{0,1,2,3\}}g_T\right].
\tag{C9}
\]

The sum has three unordered pairings. Independence of the clock copies gives \(\mathbb E_{\mathbb V}[P\chi_T]=\mathbb E_{\rm clk}(Fh_T)g_T^2\). For \(T\) empty, an adjacent pair, a diagonal pair, or all four vertices, (C9) gives respectively \(h^2,m^2,h,h^2\); multiplication by \(g_T^2\) gives the four coefficients in (C8). Odd subsets have zero coefficient by spin-flip symmetry.

Set

\[
A(h)=1+h^2+2h^3+4h^4.
\]

Equations (C7)–(C8) give the following complete parity-class table. The vacuum class probability is the multiplicity times its displayed denominator divided by \(16\).

| Parity class | Multiplicity | Vacuum denominator \(16\pi(p)\) | Source class probability \(\nu\) |
|---|---:|---|---|
| Constant | \(2\) | \(A(h)\) | \((1+h)^2/4\) |
| Three versus one | \(8\) | \(1-h^4\) | \((1-h^2)/2\) |
| Adjacent two versus two | \(4\) | \(1-h^4\) | \((1-h)^2/4\) |
| Alternating | \(2\) | \((1-h)^2(1+2h+2h^2)\) | \(0\) |

Every vacuum denominator is strictly positive for \(0<h<1\). The source masses sum to one. In particular, no division by a zero source amplitude is used below.

### Conditional score and remainder sign

For a fixed edge define the actual lifted score mean and remainder mean by

\[
v_e=\mathbb E_{\widehat\nu}\sum_{j=1}^4(Y_e^{(j)}-m),\qquad
q_e=\mathbb E_{\widehat\nu}H_e.
\]

Homogeneous differentiation of the vacuum parity probability gives

\[
\partial_J\log\pi_J(p)
=\mathbb E_{\mathbb V}\left[
\sum_{e}\sum_{j=1}^4(Y_e^{(j)}-m)\,\middle|\,p\right].
\]

Both the vacuum and source law are invariant under cycle rotations. Averaging the last display under \(\nu\), using the vacuum conditional lift in (C6), therefore gives

\[
v_e=\frac{h'}4\sum_{\mathcal C}\nu(\mathcal C)
\partial_h\log[16\pi(p_{\mathcal C})],\qquad
h'=\frac{dh}{dJ}=4m(1-h).
\tag{C10}
\]

The source probabilities in this expression are evaluated at the fixed coupling; they are not differentiated. Substituting the table, only its first three rows contribute, and yields

\[
\frac{v_e}{m}
=(1-h)\left[
\frac{(1+h)^2}{4}\frac{A'(h)}{A(h)}
-\frac{3-2h-h^2}{4}\frac{4h^3}{1-h^4}
\right]
=\frac{h(1-h)N(h)}{2(1+h)(1+h^2)A(h)},
\tag{C11}
\]

where \(N(h)=1+6h+15h^2+38h^3+41h^4+28h^5-h^6\). This is strictly positive: \(28h^5-h^6>0\), and every other coefficient is positive.

The adjacent source parity moment follows directly from (C8): \(\mathbb E_\nu p_up_v=m^4/h^2=(1+h)^2/4\). Hence its excess is

\[
\Delta_e=\mathbb E_\nu p_up_v-m^4
=\frac{(1-h)(1+h)^3}{4},\qquad
q_e=\Delta_e-m^3v_e.
\tag{C12}
\]

Substitution of (C11) and \(m^2=h(1+h)/2\) gives the exact formula

\[
\boxed{
q_e=\frac{(1-h)^2(1+h)}{8(1+h^2)A(h)}
\left(2+6h+12h^2+23h^3+39h^4+52h^5+40h^6+19h^7-h^8\right)>0.
}
\tag{C13}
\]

The positivity holds on the whole interval \(0<h<1\): the denominator and prefactor are positive, and \(19h^7-h^8>0\), with all remaining terms positive. This proves the sign under the actual positive lift, rather than under an unprojected insertion.

For comparison with the leading terms, put \(\ell_e=\partial_{J_e}\log D\) and let \(\mathcal B_e\) denote the sum of three products of pair-energy covariances of the weighted sources. Symmetry in (C5) gives \(\ell_e=h'/(2h)\). For unit weights at \(e=01\), the three products are

\[
(1-m^2)(h-m^2),\qquad m^2(1-h)^2,\qquad (h-m^2)^2.
\]

Their sum is \(2m^2(1-h)^2\); arbitrary weights multiply it by \(\mathcal A\). Therefore

\[
\frac{\ell_e}{m}=\frac{2(1-h)}h,\qquad
\frac{\mathcal B_e}{mD}=\frac{m(1-h)^2}{h^2}.
\tag{C14}
\]

The actual mean kernel term \(k_e=\ell_e-v_e\) is also positive on this cycle:

\[
\frac{k_e}{m}
=\frac{(1-h)^2\left(4+8h+15h^2+25h^3+38h^4+28h^5+11h^6-h^7\right)}
{2h(1+h)(1+h^2)A(h)}>0.
\tag{C15}
\]

Again the lone negative monomial is absorbed by the preceding positive term. These explicit formulas are a cycle calibration, not a general comparison between the leading source score and pair-covariance term.

### A negative coefficient of the actual kernel

The values of \(P\) on the four classes, in the order of the table, are

\[
\frac{2h^2(1+h)^2}{A(h)},\qquad
\frac{h^2}{1+h^2},\qquad
\frac{h^2(1-h)}{(1+h)(1+h^2)},\qquad 0.
\tag{C16}
\]

The four-site character is positive on every class except three versus one. Taking its uniform Walsh coefficient, with the multiplicities in the table, gives

\[
\boxed{
\widehat P(0123)=
\frac{h^4(3-h-7h^2-11h^3)}{4(1+h)(1+h^2)A(h)}.
}
\tag{C17}
\]

The cubic \(3-h-7h^2-11h^3\) decreases strictly from \(3\) to \(-16\) on \([0,1]\). Thus (C17) changes sign exactly once, at its unique root \(h_*\in(0,1)\). It is negative for \(h>h_*\), while (C13) remains positive. For an explicit rational example, \(t=2/3\) gives \(h=72/97\) and

\[
\widehat P(0123)=-\frac{37388876977152}{782311340820841}<0.
\tag{C18}
\]

This example is at strong coupling; it is not a negative-coefficient example in the original critical cooling range. Conversely, \(t\le1/3\) gives \(h\le9/41<1/4\), where the cubic is positive. Equations (C2)–(C3) identify a possible sufficient Fourier route, while (C17) excludes universal nonnegativity of the actual kernel's Walsh coefficients over all ferromagnetic couplings. It does not exclude another representation or a theorem in the prescribed cubic regime.

### Scope and provenance

The new conclusions are the exact positive Walsh numerator (C2), the complete actual-source cycle law and conditional-score calculation, the strict cycle signs (C13) and (C15), and the negative kernel coefficient (C17). The cycle proof holds for every \(J>0\); it is not a numerical extrapolation from a weak-coupling sample. The singleton source supports and finite graph are explicit. In particular, neither \(q_e\ge0\) on this cycle nor the positive numerator (C2) settles the leading cancellation in the original full-lattice response.

The `finite_audit` coordinating branch supplied the general Walsh numerator identity (C2). The `hidden_odds` branch developed the homogeneous-cycle class reduction and rational factorizations. The `planar_skeptic` author independently reconstructed the vacuum and source Fourier coefficients, all class masses, the conditional-score calculation, and the covariance normalization before writing this source. New exact rational calculations provided discovery and cross-checks; the proof above is the finite algebra itself. These are development contributions, not independent manuscript reviews. The completed [nonparticipating actual-file review](../msg/parity-cycle-remainder-sign-review.md) passes all eighteen equations and their stated scope. The [canonical cycle section](parity-source-remainder-sign.md#four-cycle-sign-and-walsh-coefficient) preserves the complete proof with labels (C1)–(C18). No shared navigation file, old verifier, or commit was changed by this source and its canonical integration.

## Canonical scope and review

Both complete source proofs, their class table and exact algebra, and their stated limitations are retained above. The [structural source](../msg/parity-source-remainder-sign.md) passed its [nonparticipating actual-file review](../msg/parity-source-remainder-sign-review.md), including the explicit covariance matrix in (S14), every tree and mixture step, the complete-graph calculation, and the entire-core-lift pendant identity. The [cycle source](../msg/parity-cycle-remainder-sign.md) passed the research lead's separate [nonparticipating actual-file review](../msg/parity-cycle-remainder-sign-review.md). The development contributions disclosed in each section are distinct from those completed manuscript reviews.

The tree theorem, strong-coupling noncubic obstruction, and positive cycle calibration have different domains. The negative complete-graph example and the negative cycle Walsh coefficient are not examples in the original critically dominated cubic setting. The general Walsh numerator identity requires no ferromagnetic assumption, while its nonnegative value alone does not prove a sign for the source mean. The original cubic critical sign question remains open.

This canonical transfer and the single scoped pointer in [the local-score note](parity-local-score.md#replica-order-remainder) passed the [complete nonauthor correspondence audit](../msg/parity-source-remainder-sign-review.md#scoped-canonical-integration-audit), including both source proofs, all forty-four equation labels, the source backlinks and provenance footers, and the pointer. No old proof, verifier, simulation, shared-navigation file, or commit was changed by this integration.
