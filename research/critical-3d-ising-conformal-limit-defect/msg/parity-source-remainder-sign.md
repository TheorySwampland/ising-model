# Actual-source remainder sign and conditional covariance

Research date: 2026-10-08. On a finite ferromagnetic tree, the actual positive parity-source lift makes the higher-replica remainder nonnegative in mean for every even spin character. The statement retains four independently weighted source legs. Its proof uses the exact source-conditioned edge factors, rather than replacing the positive lift by an unprojected signed clock insertion.

There is no corresponding graph-uniform sign theorem, even with four distinct source marks and a probe edge disjoint from them. A fused-source identity identifies the remainder mean with an off-diagonal conditional covariance discarded by the parity observation. That covariance is negative on a strongly coupled four-vertex complete graph. An exact pendant reduction converts this calibration to four distinct marks while preserving the entire source lift on the core graph. The counterexample is finite, noncubic, and outside the critically dominated coupling range; it makes no claim about the original cubic critical source.

## Actual positive lift

Let \(G\) be a finite connected free zero-field ferromagnetic graph with positive finite couplings. Take four independent Ising replicas with law \(\mathbb V=\mu^{\otimes4}\), grouped into two clock copies \(\Theta,\Phi\), and put \(p_x=\prod_{j=1}^4\sigma_x^{(j)}\), with parity marginal \(\pi\). For the four nonnegative weight arrays \(w_i\), retain

\[
A_i=\sum_xw_i(x)>0,\qquad A=\prod_iA_i,\qquad
F(\Theta)=\operatorname{Re}\prod_{i=1}^4
\left[A_i^{-1}\sum_xw_i(x)e^{i\Theta_x}\right],
\qquad X=\frac{F(\Theta)+F(\Phi)}2.
\tag{1}
\]

Here \(M_i=\sum_xw_i(x)\sigma_x\) and \(D=-\operatorname{cum}(M_1,M_2,M_3,M_4)\). Work where the source mean \(c\) below is positive, as it is in the tree theorem and finite calibration.

The [accepted Gram construction](../work/charged-cut-parity-response.md#common-parity-kernel) gives

\[
P(p)=\mathbb E_{\mathbb V}(X\mid p)\ge0,\qquad
c=\mathbb E_{\mathbb V}X=\frac{D}{2A}>0,\qquad
\frac{d\widehat\mu}{d\mathbb V}=\frac{P(p)}c,
\qquad
\frac{d\mu^{\rm par}}{d\pi}=\frac{P(p)}c.
\tag{2}
\]

In particular, \(\widehat\mu\) retains the vacuum conditional law given the entire parity field. All source means below are taken in this actual positive lift.

For an even vertex set \(B\), define

\[
Y_B^{(j)}=\prod_{x\in B}\sigma_x^{(j)},\qquad
m_B=\mathbb E_\mu Y_B,\qquad
H_B=\prod_{j=1}^4Y_B^{(j)}-m_B^4
-m_B^3\sum_{j=1}^4(Y_B^{(j)}-m_B),\qquad
q_B=\mathbb E_{\widehat\mu}H_B.
\tag{3}
\]

For \(B=\partial e\), this is exactly the higher-replica bond remainder already used in [the local-score theorem](../work/parity-local-score.md#replica-order-remainder). The present result concerns its sign under the source lift, not another estimate of its previously proved moment norm.

## Tree source factorization

First suppose \(G\) is a tree and the source consists of one fixed ordered tuple \(\boldsymbol x=(x_1,x_2,x_3,x_4)\), allowing repeated vertices. Root and orient the tree. For an edge \(a\), let \(r_a\in\mathbb Z/4\mathbb Z\) be the number of source marks in its descendant component, counted with multiplicity. Write \(t_a=\tanh J_a\), so \(0<t_a<1\).

For one clock copy the root angle is uniform and the edge angle increments are independent. Their character means are

\[
c_r(t)=\mathbb E e^{ir(\Theta_{a_+}-\Theta_{a_-})},
\qquad
(c_0,c_1,c_2,c_3)=(1,t,t^2,t).
\tag{4}
\]

The total source charge is four, so its root factor is one. Thus \(F_{\boldsymbol x}=\cos(\sum_ar_a(\Theta_{a_+}-\Theta_{a_-}))\), and \(c_{\boldsymbol x}=\prod_ac_{r_a}(t_a)>0\).

Under the two-clock vacuum, the full site parity is equivalently its root parity together with all edge parities \(p_a\). The two-clock increment pairs are independent over edges. Conditioning on the entire parity field therefore only fixes the parity of each increment pair separately. Reversing either increment preserves that constraint and its probability, so its conditional character mean is real. A direct two-point parity conditioning gives

\[
P_{\boldsymbol x}(p)=\prod_aP_{r_a,t_a}(p_a),\qquad
P_{r,t}(s)=\frac{c_r(t)+s\,t^2c_{r+2}(t)}{1+s\,t^4},
\quad s\in\{-1,1\}.
\tag{5}
\]

Here and below character indices are modulo four. In units of \(\pi/2\), let \(\delta=2(\Theta_{a_+}-\Theta_{a_-})/\pi\) and \(\delta'=2(\Phi_{a_+}-\Phi_{a_-})/\pi\), modulo four. The numerator follows by inserting \((1+s(-1)^{\delta+\delta'})/2\): the first clock character changes from \(r\) to \(r+2\), and the second clock contributes \(c_2=t^2\). Formula (5) is nonnegative for every \(r,s\); for \(r=2,s=-1\) it is zero.

The four-replica bond increment vectors consequently remain independent over edges in the actual lift \(P_{\boldsymbol x}/c_{\boldsymbol x}\). Their source parity mean \(\nu_r(t)\) and single-replica mean \(\mu_r(t)\) are

\[
\begin{array}{c|ccc}
r&0&1,3&2\\ \hline
\nu_r(t)&t^4&t^2&1\\[2pt]
\mu_r(t)&t&
\displaystyle\frac{t(1+t^2+2t^4)}{1+t^2+t^4+t^6}&
\displaystyle\frac{t(1+t^2)}{1+t^4}.
\end{array}
\tag{6}
\]

Indeed, multiplying the vacuum parity probability \((1+s t^4)/2\) by \(P_{r,t}(s)/c_r(t)\) gives mean \(\nu_r=t^2c_{r+2}/c_r\). For four independent bond signs of vacuum mean \(t\),

\[
\mathbb E(Y^{(1)}\mid p_a=s)=\frac{t+s t^3}{1+s t^4}.
\]

Averaging this exact conditional mean against the source parity probabilities gives the second row of (6). This computation uses the unchanged vacuum conditional distribution; the source replicas are not asserted to be independent of one another.

The entries satisfy

\[
0<\mu_r(t)\le\nu_r(t)^{1/4}.
\tag{7}
\]

For \(r=0\) there is equality, and for \(r=2\) this is just \(\mu_2\le1\). For \(r=1,3\), put \(s=\sqrt t\), \(N=1+t^2+2t^4\), and \(Q=1+t^2+t^4+t^6\). The required \(\mu_1\le\sqrt t\) is \(Q-sN\ge0\), and

\[
Q-sN
=1-s+s^4-s^5+s^8-2s^9+s^{12}
=(1-s)\big[(1-s^{11})+s^4(1-s^6)+s^8(1-s)\big]\ge0.
\tag{8}
\]

This is an elementary positive factorization on \(0<s<1\).

## Every even character on a tree

For an even vertex set \(B\), there is a unique edge subset \(E_B\) of the tree whose odd boundary is \(B\). The exact spin identity is \(Y_B^{(j)}=\prod_{a\in E_B}Y_a^{(j)}\). For a fixed source tuple, independence of the edge vectors in the lift gives

\[
x_{B,\boldsymbol x}:=\mathbb E_{\widehat\mu_{\boldsymbol x}}Y_B^{(1)}
=\prod_{a\in E_B}\mu_{r_a}(t_a),\qquad
y_{B,\boldsymbol x}:=
\mathbb E_{\mu^{\rm par}_{\boldsymbol x}}\prod_{v\in B}p_v
=\prod_{a\in E_B}\nu_{r_a}(t_a)
\ge x_{B,\boldsymbol x}^{\,4}.
\tag{9}
\]

Now restore all four independently weighted legs in (1). Their original tuple weights are \(\omega(\boldsymbol x)=\prod_iw_i(x_i)/A\). The positive lift is the exact mixture of the fixed-tuple lifts with posterior weights

\[
\rho(\boldsymbol x)=\frac{\omega(\boldsymbol x)c_{\boldsymbol x}}
{\sum_{\boldsymbol z}\omega(\boldsymbol z)c_{\boldsymbol z}},
\qquad \sum_{\boldsymbol x}\rho(\boldsymbol x)=1.
\tag{10}
\]

No coordinates are identified in this mixture. Convexity of the fourth power and (9) show, with \(x_B=\mathbb E_{\widehat\mu}Y_B^{(1)}\) and \(y_B=\mathbb E_{\mu^{\rm par}}\prod_{v\in B}p_v\),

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
\tag{11}
\]

The empty character has \(H_\varnothing=0\). The theorem covers physical bond probes, absent chords through their two-vertex characters, and larger even vertex sets. Its mechanism is the exact tree increment factorization. A loop removes that factorization, so (11) is not a statement about the original full cubic model.

## A conditional covariance representation

On a general finite graph, choose two distinct core vertices \(a,b\) and the calibration source tuple \((a,a,a,b)\). The four-state clock identity gives

\[
F(\Theta)=\cos(3\Theta_a+\Theta_b)
=\cos(\Theta_b-\Theta_a)
=\frac{Y_f^{(1)}+Y_f^{(2)}}2,\qquad f=\{a,b\},
\tag{12}
\]

where \(Y_f=\sigma_a\sigma_b\); \(f\) may be a physical edge. Put \(T_f=\sum_{j=1}^4(Y_f^{(j)}-m_f)\), \(S_f^\pi=\mathbb E_{\mathbb V}(T_f\mid p)\), and \(m_f=\mu Y_f>0\). The two-clock average in (1) is \(X=\frac14\sum_jY_f^{(j)}\), so its actual kernel is

\[
P_f=m_f+\frac14S_f^\pi,\qquad c_f=m_f.
\tag{13}
\]

Its nonnegativity is also a case of the accepted Gram kernel. For a physical probe edge \(e\), let \(T_e,S_e^\pi\) be defined similarly. The exact representation is

\[
\boxed{
q_e=\frac{m_e^3}{4m_f}\,
\mathbb E_{\mathbb V}\operatorname{Cov}_{\mathbb V}(T_e,T_f\mid p).
}
\tag{14}
\]

To prove it, use \(\mathbb V H_e=0\), (13), and parity measurability of \(S_f^\pi\). Since \(H_e=p_e-m_e^4-m_e^3T_e\), replica independence gives

\[
\mathbb E(H_eS_f^\pi)
=4m_e^3\operatorname{Cov}_\mu(Y_e,Y_f)
-m_e^3\mathbb E(S_e^\pi S_f^\pi).
\]

The law of total covariance identifies the bracket with \(\mathbb E\operatorname{Cov}(T_e,T_f\mid p)\), because \(\operatorname{Cov}(T_e,T_f)=4\operatorname{Cov}_\mu(Y_e,Y_f)\). This proves (14) while retaining the parity projection.

For a family of bond probes, the matrix \(M_{ef}=\mathbb E_{\mathbb V}\operatorname{Cov}_{\mathbb V}(T_e,T_f\mid p)\) is positive semidefinite. Its diagonal entries are nonnegative, but this does not give the signs of its off-diagonal entries. Equation (11) shows that its bond entries are nonnegative on trees. The following calculation shows that loops can give a negative off-diagonal entry.

## Exact four-vertex calculation

Take the complete graph on vertices \(1,2,3,4\), with a common coupling \(J>0\), and write \(x=e^{2J}\). All edge means equal \(m\), and the four-spin moment is \(n\), where the three spin-count orbits give

\[
m=\frac{x^4-1}{x^4+4x+3},\qquad
n=\frac{x^4-4x+3}{x^4+4x+3}.
\tag{15}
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
\tag{16}
\]

Fourier inversion of the four-replica parity law gives \(16\pi(p)=1+m^4\sum_{i<j}p_ip_j+n^4p_1p_2p_3p_4\). For \(r=p_1p_2\), \(s=p_3p_4\), \(u=(p_1+p_2)(p_3+p_4)\), and \(Q=rs\), differentiation with respect to the single physical coupling \(J_f\) gives

\[
S_f^\pi(p)=
\frac{4[m^3(Vr+C_1u+C_0s)+hQ]}{16\pi(p)}.
\tag{17}
\]

The formula for \(S_e^\pi\) exchanges \(r\) and \(s\). The derivative coefficients follow directly from the three energy covariances \(V,C_1,C_0\), and \(\partial_{J_f}n=m(1-n)\). Thus (17) is the actual parity score, not a derivative that changes all six couplings together.

Define

\[
N_+=4[m^3(V+4C_1+C_0)+h],\qquad
N_{\rm a}=4[m^3(V-4C_1+C_0)+h],\qquad
N_{\rm b}=4[-m^3(V+C_0)+h].
\]

There are two all-equal parity configurations, eight configurations with an odd number of minus signs, and six configurations with exactly two minus signs. In the last class, two place the minus signs on one of the pairs \(12,34\), and four split them between the pairs. Summing (17) on these orbits gives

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
\tag{18}
\]

All three denominators are positive for finite \(J\), since they are sixteen times positive parity probabilities.

The sign can be read analytically at strong coupling. Put \(z=x^{-1}\). Substitution of (15) into the three terms of \(I_{ef}\) in (18), in their displayed order, gives

\[
\begin{array}{c|l}
\text{term}&\text{expansion through order }z^8\\ \hline
4C_0&32z^4-64z^6-256z^7-160z^8+O(z^9)\\
\text{first term of }I_{ef}&256z^6+512z^7+256z^8+O(z^9)\\
\text{second term of }I_{ef}&-512z^6+256z^7+O(z^9)\\
\text{third term of }I_{ef}&32z^4+192z^6-1024z^7-224z^8+O(z^9).
\end{array}
\tag{19}
\]

These expansions follow by ordinary finite rational division; for example \(m=1-4z^3-4z^4+16z^6+28z^7+12z^8+O(z^9)\) and \(n=1-8z^3+32z^6+24z^7+O(z^9)\). Their subtraction proves

\[
M_{ef}=-192z^8+O(z^9),\qquad
q_e=-48z^8+O(z^9)<0
\quad\text{for all sufficiently small positive }z.
\tag{20}
\]

An exact finite calibration is \(x=19\), equivalently \(\tanh J=9/10\), with source tuple \((1,1,1,2)\):

\[
q_{34}=
-\frac{1560955843773896993948281242440938889717919}
{601849059130962635586304783051013512445285642553800}<0.
\tag{21}
\]

This value follows from (15)–(18). A separate exact calculation using all sixteen parity states and their conditional physical energy numerators gives the same fraction, retaining the actual projected source ratio.

## Exact separation of source marks

The repeated calibration can be converted to distinct source supports without taking a limit. More generally, start with any finite core graph and the four nonnegative weight arrays in (1). For each leg \(i\) and each vertex \(v\) with \(w_i(v)>0\), attach a new leaf \(\ell_{i,v}\) to \(v\). Give every leaf of leg \(i\) the same tangent \(0<\tau_i<1\), and move its original weight without rescaling:

\[
\widetilde w_i(\ell_{i,v})=w_i(v).
\tag{22}
\]

The four new supports are disjoint, even if the core supports overlap. Their individual total weights \(A_i\), and hence \(A\), are unchanged. A collection of unmodified legs may instead be retained if their core supports are pairwise disjoint; those supports are automatically disjoint from the new leaves. Each unmodified leg has attenuation factor one.

For each physical replica, write the leaf spin as its parent spin times an independent bond sign. All these leaf signs are independent of the entire core configuration and of one another. Their four-replica products \(z_{i,v}\) are therefore independent of the core, and

\[
p_{\ell_{i,v}}=p_vz_{i,v}.
\tag{23}
\]

Thus observing the full extended parity field is equivalent to observing core parity and the independent leaf-parity noises. In particular, for any bounded four-replica core observable \(A_0\),

\[
\mathbb E_{\mathbb V_{\rm ext}}(A_0\mid p_{\rm ext})
=\mathbb E_{\mathbb V_{\rm core}}(A_0\mid p_{\rm core}).
\tag{24}
\]

For either clock copy, its complex spin is linear in its two Ising spins. Conditional integration over a leaf gives \(\mathbb E(e^{i\Theta_{\ell_{i,v}}}\mid\text{core})=\tau_i e^{i\Theta_v}\). The four selected leaves are distinct in every source tuple, so their conditional expectations multiply. With \(\tau=\prod_i\tau_i\), retaining a factor one for every unmodified leg, this proves

\[
\mathbb E(X_{\rm ext}\mid\text{four core replicas})
=\tau X_{\rm core},\qquad
c_{\rm ext}=\tau c_{\rm core}.
\tag{25}
\]

Consequently the actual extended source parity law has core marginal \(\mu_{\rm core}^{\rm par}\): test against any core-parity function in (2), then apply (25). Combining this marginal identity with the unchanged conditional kernel (24) proves the stronger physical-lift identity

\[
\boxed{
\widehat\mu_{\rm ext}\big|_{\text{four core replicas}}
=\widehat\mu_{\rm core}.
}
\tag{26}
\]

This proof does not assert \(\mathbb E_{\widehat\mu}A_0=\mathbb E(XA_0)/c\) for a general physical observable. It first uses parity-measurable tests to identify the observed marginal, and then uses the retained vacuum conditional kernel. All four source coordinates remain independently summed throughout.

Apply (26) to the complete graph calibration by attaching three leaves to vertex \(1\), placing one unit source on each leaf, and retaining the fourth unit source at vertex \(2\). For any positive finite leaf couplings, all four source marks are distinct and the source-free probe edge \(34\) has exactly the negative value in (21). The base marginal and its means are unchanged by free leaf insertion. The resulting simple graph has maximum degree six, but contains the complete-graph triangles and retains its strong core coupling; it is not the nearest-neighbor cubic critical model.

## Scope and provenance

The tree theorem (11) is an actual-source positive nonlinear inequality for every even character and arbitrary independent nonnegative weights. The general representation (14) identifies a different obstruction: the off-diagonal conditional covariance discarded by parity need not be nonnegative. The exact separation theorem (26) preserves the whole core lift, so the negative finite example cannot be dismissed solely because the intermediate calibration used repeated marks.

These results neither establish nor refute a sign theorem for the original full cubic critical source. They do not alter its four prescribed smooth profiles, source-excluding thermal window, or cooling path. They also do not improve the complete-response order or replace the previously proved compensated \(\ell^2\) bound.

The research lead (/root) supplied the physical-edge tree-factor calibration. The finite_audit coordinating branch supplied the conditional-covariance representation, independently derived the exact pendant reduction, and proposed the extension to every even character and the positive factorization in (8). The source author separately derived the pendant reduction after the finite negative calibration had been identified in a parallel branch. The gram-sign branch developed the tree path-probe factor calculation. The source author reconstructed the representation, factorization, independent weighted mixture, full-lift reduction, and complete-graph orbit calculation before writing this note. The gram-sign branch separately checked the exact value (21) by the actual sixteen-state parity projection. These are development checks, not a nonparticipating manuscript review. The completed [nonparticipating actual-file review](parity-source-remainder-sign-review.md) passes all twenty-six equations and their stated scope. The [canonical structural section](../work/parity-source-remainder-sign.md#tree-sign-and-conditional-covariance-obstruction) preserves the complete proof with labels (S1)–(S26).

The new rational simplification and single exact finite calibration did not rerun an old verifier or simulation. No shared navigation file or commit was changed by this source and its canonical integration.
