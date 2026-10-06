# Summable marked interactions and a local current comparison for the complete surplus law

Research date: 2026-10-06 UTC. Ising unit 3.3.2, batch 14. This complete analytical manuscript has a separately retained independent review. Every native statement concerns the fixed critical, zero-field, infinite-volume free nearest-neighbor Ising state on Z³. The original fixed-power and full-field conformal-limit problem remains open.

The complete-source separation theorem supplies a positive coefficient inequality for the actual surplus-selected index. The complete odd Taylor density theorem supplies a boundary partial-pairing estimate in a finite defect. This note combines those different statements without identifying their probability laws. The exact surplus weight correlates the two currents; it is bounded before the reference product law is used.

## 1. Complete record, local projection, and reference

Use
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
V_N=E(w_N\cdot\sigma)^2,\quad
f_N=V_N^{-1/2}w_N,\quad
B_N=-\kappa_4(f_N\cdot\sigma)>0.
\tag{ML1}
\]
Write \(M_f(z)=E e^{z f\cdot\sigma}\), \(v_f=E(f\cdot\sigma)^2\), and
\[
D_f(z)=z^2v_f-zM_f'(z)/M_f(z),\qquad
W_f(z)=M_f(z)D_f(z).
\tag{ML2}
\]
For \(f=f_N\), the exact positive surplus series has quartic coefficient \(B_N/6\), hence
\[
W_{f_N}(z)\ge z^4 B_N/6,\qquad z>0.
\tag{ML3}
\]
This lower bound uses positivity of the complete coefficients, rather than a truncation of a signed Taylor expansion.

The complete probability \(\mathcal R_{N,z}\) has ordered labels \(p_1,\ldots,p_m\), even \(m\ge4\), two full integer currents \(n_{\rm v},n_{\rm s}\) with sources respectively \(\varnothing\) and \(A(P)=\triangle_i\{p_i\}\), and a selected index \(I\). Its raw weight at a fixed list and current pair is proportional to
\[
\frac{z^m}{m!}\prod_i f_N(p_i)\,
g_{A(P)}\,d\mu_\varnothing(n_{\rm v})\,d\mu_{A(P)}(n_{\rm s})\,(c_I-2),
\tag{ML4}
\]
with denominator \(W_{f_N}(z)\). Here \(c_I\) counts every occurrence in the component of \(p_I\) in the union current, including repetitions at one physical site. Every marked component has even occurrence count, so \(c_I-2\ge0\).

Let \(u=p_I\). For an integer \(R\ge1\), set \(W(u,R)=u+\Lambda_R\), and define the local projection
\[
J_R=(u,\ n_{\rm v}|_{E(W(u,R))},\
             n_{\rm s}|_{E(W(u,R))}).
\tag{ML5}
\]
This projection keeps both full integer count records on the internal edges, and the position of the selected mark. It does not include the remaining source list or the currents outside the window.

For real \(d\ge R\), let
\[
\mathsf F_{I,d}=\{\|p_j-p_I\|_\infty>d\text{ for every }j\ne I\}.
\tag{ML6}
\]
Let \(q^{\rm far}_{N,z;R,d}\) be the pushforward of \(\mathcal R_{N,z}(\,\cdot\,;\mathsf F_{I,d})\) by \(J_R\), and let \(q_{N,z;R}\) be the pushforward without restriction.

For \(c>0\), define the normalized Gaussian mark law
\[
\nu_N^{(c)}(u)=
\frac{e^{-|u|^2/(2c^2N^2)}}{\sum_x e^{-|x|^2/(2c^2N^2)}}.
\tag{ML7}
\]
Let \(\omega_{u,R}\) be the internal-count marginal of the sourceless current, and let \(\pi_{u,R}\) be the internal-count marginal of the full-space root-current IIC \(\mu_{u\infty}\). Their product is a reference measure:
\[
\Pi^{(c)}_{N,R}(du,dn_{\rm v},dn_{\rm s})
=\nu_N^{(c)}(u)\,
\omega_{u,R}(dn_{\rm v})\,\pi_{u,R}(dn_{\rm s}).
\tag{ML8}
\]
No independence of the two currents under the original surplus law is asserted by (ML8).

## 2. Native local domination

For every fixed finite \(Z>0\) and \(\theta\ge0\), define a positive, generally unnormalized measure
\[
q^{\theta,\rm far}_{N,z;R,d}(E)
=E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}
 \mathbf1_{\mathsf F_{I,d}}\mathbf1_{\{J_R\in E\}}\right],
\qquad Q_N=\sum_i |p_i|^2/N^2.
\tag{ML9}
\]
There is \(C_{Z,\theta}\) such that, for all large real \(N\), all integer \(R\ge1\), every \(d\ge R\), and \(0<z\le Z\),
\[
\boxed{
\frac{dq^{\theta,\rm far}_{N,z;R,d}}
     {d\Pi^{(\sqrt2)}_{N,R}}
\le
\frac{C_{Z,\theta}R^{35}}{B_N}
\left(1+R^{36}\frac{\chi_N}{N^3}\right)
\exp\left(C_{Z,\theta}R^{18}
                 \sqrt{\frac{\chi_N}{N^3}}\right).
}
\tag{ML10}
\]
The derivative is a one-sided density bound for the indicated projected measure. It is uniform over all positions \(u\in\mathbb Z^3\), without a restriction to a fixed macroscopic ball.

There is also an unweighted version relative to \(\Pi^{(1)}_{N,R}\), with the same form of bound:
\[
\boxed{
\frac{dq^{\rm far}_{N,z;R,d}}{d\Pi^{(1)}_{N,R}}
\le
\frac{C_ZR^{35}}{B_N}
\left(1+R^{36}\frac{\chi_N}{N^3}\right)
\exp\left(C_ZR^{18}
                 \sqrt{\frac{\chi_N}{N^3}}\right).
}
\tag{ML11}
\]
The native infrared bound \(\chi_N\le CN^2\) shows that, for every fixed finite \(b\),
\[
1\le R\le bN^{1/36}
\quad\Longrightarrow\quad
\frac{dq^{\rm far}}{d\Pi^{(1)}}
\le \frac{C_{Z,b}R^{35}}{B_N},
\qquad
\frac{dq^{\theta,\rm far}}{d\Pi^{(\sqrt2)}}
\le \frac{C_{Z,\theta,b}R^{35}}{B_N}.
\tag{ML12}
\]
The inverse Binder factor is retained. This theorem does not supply a positive lower bound on \(B_N\), a lower local density, or a local mixing estimate for the surplus law.

## 3. The fixed defect and coefficientwise partial pairing

At a fixed mark \(u\) and radius \(R\), delete exactly the internal edges \(E(W(u,R))\), keeping crossing edges, to obtain \(H\). Let
\[
F_W=\exp\left(-\beta_c\sum_{e\in E(W)}
                  \sigma_{e^-}\sigma_{e^+}\right),
\qquad a_W=E F_W>0.
\]
For odd \(T\subset u+\partial\Lambda_R\), the exact boundary response is
\[
\lambda_H(T)=
\lim_{p\to\infty}\frac{g^H_{T\cup\{p\}}}{G(u,p)}.
\tag{ML13}
\]
The normalization is the bulk two-point function. The existence of this limit is obtained from the fixed-support bulk odd response functional, as in the fully stated source-density theorem. An IIC theorem for the inhomogeneous graph \(H\) is not assumed.

The finite-cube reflection proof gives
\[
\kappa_R=\frac{t^{18}}{6^{16}(4R+5)^{32}},
\quad t=\tanh\beta_c,\qquad
\lambda_H(U)\ge c_0R^{-1}\kappa_R^{(|U|+1)/2}
\tag{ML14}
\]
for every odd \(U\subset u+\partial\Lambda_R\), and GKS gives
\[
\lambda_H(T)\ge
g^H_{T\setminus U}\lambda_H(U)
\quad\text{for odd }U\subset T.
\tag{ML15}
\]
Every such even residual moment is positive. Under the IIC,
\[
\pi_{u,R}(T)=Z^W_{\{u\}\triangle T}a_W\lambda_H(T),
\tag{ML16}
\]
and the conditional internal count law is \(\mu^W_{\{u\}\triangle T}\). Its parity recovers \(T=\{u\}\triangle\partial n_{\rm in}\), so these conditional kernels have disjoint supports.

For an arbitrary nonnegative source \(h\) supported outside \(W\), put
\[
\mathcal H_{T,h}(\tau)
=\left\langle\sigma_T\sinh(\tau h\cdot\sigma)\right\rangle_H,\quad
\ell_h^H(v)=(G^Hh)_v,\quad v_h^H=E_H(h\cdot\sigma)^2.
\]
The partial pairing inequality, with all Taylor occurrences retained, is coefficientwise:
\[
\mathcal H_{T,h}(\tau)
\le_{\rm coeff}
e^{\tau^2v_h^H/2}
\sum_{\substack{U\subset T\\|U|\ {\rm odd}}}
\tau^{|U|}\left(\prod_{v\in U}\ell_h^H(v)\right)
g^H_{T\setminus U}.
\tag{ML17}
\]
For clarity, the inequality at each odd order \(r=j+2q\) follows by pairing every Taylor occurrence, while leaving the residual \(T\)-moment unexpanded. At a fixed \(j\)-element subset \(U\), the number of pairings is \(r!/(2^q q!)\). Dividing by the Taylor factorial and summing \(q\) gives (ML17). One-mark pairing applies to repeated physical sites; source occurrences have distinct indices throughout.

All powers in (ML17) are odd and at least one. Multiplication of the coefficient of \(\tau^r\) by \(r-1\) is therefore order preserving and kills the entire linear sector. Consequently
\[
\begin{split}
(\tau\partial_\tau-1)\mathcal H_{T,h}(\tau)
\le{}&
e^{\tau^2v_h^H/2}
\sum_{\substack{U\subset T\\j=|U|\ {\rm odd}}}
\tau^j\left(\prod_{v\in U}\ell_h^H(v)\right)
g^H_{T\setminus U}\\
&\hspace{22mm}\cdot\left[(j-1)+\tau^2v_h^H\right].
\end{split}
\tag{ML18}
\]
This step is justified coefficient by coefficient. Differentiating a mere pointwise inequality would not justify it.

## 4. Bound the actual surplus weight before using a product reference

Temporarily use an arbitrary strictly positive summable source \(g\), a tilt \(\tau>0\), and an original denominator \(W_{f_N}(z)\). The original unweighted theorem uses \(g=f_N,\tau=z\). The weighted theorem uses
\[
g=V_N^{-1/2}w_{\sqrt2N},\qquad \tau=e^\theta z.
\tag{ML19}
\]
The latter substitution multiplies every complete-record weight by exactly \(e^{\theta m+Q_N/4}\). It keeps the original denominator \(W_{f_N}(z)\); no variance-one normalization is imposed on \(g\).

Fix \(u=p_I\), and write \(r=m-1\) for the odd number of remaining occurrences. By permutation symmetry, the sum over selected indices supplies
\[
\frac{m}{m!}=\frac1{r!}.
\]
The root component contains \(c_I-1\) remaining occurrences. Thus, pointwise on the complete current record,
\[
0\le c_I-2\le r-1.
\tag{ML20}
\]
After restricting every remaining occurrence outside \(u+\Lambda_d\), put \(h=g\mathbf1_{(u+\Lambda_d)^c}\). The majorant \(r-1\) no longer depends on the currents. Only at this point do the vacuum current and sourced current factor. Finite current factorization and the complete Taylor sum then show that the local sourced boundary mass at \(T\) is at most
\[
\frac{\tau g(u)}{W_{f_N}(z)}
Z^W_{\{u\}\triangle T}a_W
(\tau\partial_\tau-1)\mathcal H_{T,h}(\tau).
\tag{ML21}
\]
This is an upper bound on the original measure, not an equality for its conditional internal current law. The nonlocal surplus weight in the original measure can change that conditional law.

Let \(F_g=\sum_xg(x)\) and \(L_g=\sup_x(Gg)_x\). Dividing the dominating kernel in (ML21) by the reference mark \(g(u)/F_g\), the vacuum marginal, and (ML16), gives
\[
\frac{\tau F_g}{W_{f_N}(z)\lambda_H(T)}
(\tau\partial_\tau-1)\mathcal H_{T,h}(\tau).
\tag{ML22}
\]
The common raw internal partition and \(a_W\) cancel in this quotient. No full-root magnetization or far-event probability has been substituted for \(W_{f_N}(z)\).

Domain monotonicity gives \(v_h^H\le v_g\) and \(\ell_h^H(v)\le L_g\). Apply (ML14)--(ML15) to every term of (ML18), cancel the residual even moment, and let \(s=|T|\le s_R:=24R^2+2\) and \(x=\tau L_g\kappa_R^{-1/2}\). The quotient \((\tau\partial_\tau-1)\mathcal H/\lambda_H(T)\) is at most
\[
CRe^{\tau^2v_g/2}\kappa_R^{-1/2}
\sum_{\substack{1\le j\le s\\j\ {\rm odd}}}
\binom sj x^j[(j-1)+\tau^2v_g].
\tag{ML23}
\]
For all \(s\ge1,x\ge0\),
\[
\sum_{j\ {\rm odd}}\binom sjx^j\le sx e^{sx},
\qquad
\sum_{j\ {\rm odd}}(j-1)\binom sjx^j
\le s^3x^3e^{sx}.
\tag{ML24}
\]
The second sum starts at \(j=3\). For \(j\ge3\), use \(j-1\le j(j-1)(j-2)\), sum the third derivative of \((1+x)^s\), and bound the resulting expression by \(s^3x^3e^{sx}\). For \(s<3\), the sum is zero.

Combining (ML22)--(ML24) gives the explicit dominating density
\[
\frac{C\tau^4 F_gL_g}{W_{f_N}(z)}
R s_R\kappa_R^{-1}
\left[v_g+s_R^2L_g^2\kappa_R^{-1}\right]
\exp\left(\tau^2v_g/2+\tau L_gs_R\kappa_R^{-1/2}\right).
\tag{ML25}
\]
In particular its lowest order is \(\tau^4\), not \(\tau^2\). The vanished \(r=1\) term is what makes the comparison uniform as \(z\downarrow0\).

For both Gaussian choices of \(g\), the retained covariance and Gaussian sum estimates give
\[
F_gL_g\le C,\qquad
L_g^2\le C\chi_N/N^3,\qquad
v_g\le C.
\tag{ML26}
\]
Indeed \(F_g\le C V_N^{-1/2}N^3\), \(L_g\le C V_N^{-1/2}\chi_N\), and \(V_N\asymp N^3\chi_N\). These bounds are independent of the selected location \(u\), which explains the unrestricted mark range.

Finally \(R s_R\kappa_R^{-1}=O(R^{35})\), \(s_R^2\kappa_R^{-1}=O(R^{36})\), \(s_R\kappa_R^{-1/2}=O(R^{18})\), and (ML3) controls the original denominator. In the weighted case \(\tau^4/z^4=e^{4\theta}\) remains inside \(C_{Z,\theta}\). Equations (ML10)--(ML12) follow.

At finite graphs all count sums and Taylor sums are nonnegative. Fixed finite source correlations pass through the prescribed free exhaustion. At fixed \(R,u\), (ML13)--(ML16) provide the infinite-state reference. Summable sources are then obtained by increasing support truncations, retaining their original coefficients; Tonelli applies to the positive majorants. The finite right side of (ML25) supplies integrability. Only after these laws and inequalities are defined are \(N,R,d\) varied. Translation invariance makes the constants independent of \(u\), and positive summation over all \(u\) constructs the joint reference in (ML8).

## 5. A summable repair, with the actual source parity retained

The selected-index part of the complete-source separation theorem proves
\[
\delta_{N,z;d}:=
P_{\mathcal R_{N,z}}(\mathsf F_{I,d}^{\,c})
\le C_Z\frac{(1+d)^3}{N^3B_N}.
\tag{ML27}
\]
It also proves the same bound with \(e^{\theta m+Q_N/4}\) multiplying the bad-event indicator. There is no \(\chi_d/\chi_N\) term for the actual selected mark.

For example, \(\delta\) is logarithmically integrable uniformly in \(0<z\le Z\) for every \(d=N^\alpha\), \(\alpha<3/4\). A valid explicit endpoint is
\[
d_N=\frac{N^{3/4}}{\log(2+N)^\gamma},\qquad \gamma>2/3,
\tag{ML28}
\]
using \(B_N\ge [N^{3/4}\log(2+N)]^{-1}\) eventually. These choices are combined only with \(R\le d_N\).

Define a probability on the local projection by
\[
\widetilde q_{N,z;R,d}
=q^{\rm far}_{N,z;R,d}
+\delta_{N,z;d}\Pi^{(1)}_{N,R}.
\tag{ML29}
\]
Then
\[
\operatorname{TV}(q_{N,z;R},\widetilde q_{N,z;R,d})
\le\delta_{N,z;d},
\qquad
q_{N,z;R}(E)\le K_{N,R}\Pi^{(1)}_{N,R}(E)+\delta_{N,z;d},
\tag{ML30}
\]
where \(K_{N,R}\) is the right side of (ML11), enlarged to be at least one.

If \(L=dq^{\rm far}/d\Pi^{(1)}\) and \(p=E_\Pi L=1-\delta\), then the repaired density minus one is exactly \(L-p\). Consequently
\[
\chi^2(\widetilde q\Vert\Pi)=\operatorname{Var}_\Pi L
\le p(K_{N,R}-p),
\quad
\chi^2(\widetilde q\Vert\Pi)
\le K_{N,R}\operatorname{TV}(\widetilde q,\Pi),
\tag{ML31}
\]
and
\[
D(\widetilde q\Vert\Pi)\le\log(K_{N,R}+1).
\tag{ML32}
\]
For the second bound in (ML31), the positive and negative parts of \(L-p\) have the same integral. Bound their squared integrals by \((K-p)\) and \(p\), respectively. This gives exactly \(K\) times total variation. These are general bounded-density consequences; their use does not assert that the TV on the right tends to zero.

For \(R\le bN^{1/36}\), the native Binder lower bound gives
\[
D(\widetilde q\Vert\Pi)
\le 35\log R+\frac34\log N+\log\log(2+N)+C_{Z,b}.
\tag{ML33}
\]
At \(R\) comparable to \(N^{1/36}\), the coefficient of \(\log N\) is \(31/18\). The upper bound is a local likelihood cost, not a mixing rate. For choices \(d_N\) with \(\delta_{N,z;d_N}\to0\) uniformly in the stated tilts, such as the choices in (ML27)--(ML28), the same leading bound holds for the far-conditioned probability: its density is at most \(K/p\), and then \(p\to1\). For unrestricted \(d\ge R\), the conditioned cost remains \(\log(K/p)\); no lower bound for \(p\) is supplied by the local density estimate alone.

The unrestricted law is in fact not absolutely continuous with respect to this reference at any fixed finite \(N,z>0\). Take \(m=4\) and all four occurrences at one site \(u\). Both currents are sourceless, but \(c_I=4\) for every \(I\), so this record has positive total mass
\[
\frac{z^4 f_N(u)^4}{3W_{f_N}(z)}.
\tag{ML34}
\]
All edges incident to \(u\) lie inside \(W(u,R)\), and the sourced color in this record has even parity there. Under the root IIC that parity is odd. Thus the displayed mass lies on a \(\Pi\)-null event. The far restriction and the repair in (ML29) have a mathematical role even though their error vanishes at large scales.

## 6. Summable interactions involving the selected mark

The separation theorem proves, for every nonnegative pair kernel \(b(x,y)\),
\[
E_{\mathcal R_{f,z}}\sum_{j\ne I}b(p_I,p_j)
\le \frac{z^4 C_b(f)}{D_f(z)},\qquad
C_b(f)=\sum_{x,y}b(x,y)f_xf_y(Gf)_x(Gf)_y.
\tag{ML35}
\]
The selected index is part of this statement. No uniform choice among all labels is substituted for it.

For \(p>0\), take \(b_p(x,y)=(1+\|x-y\|_\infty)^{-p}\). For either Gaussian source \(g=f_N\) or \(g=V_N^{-1/2}w_{\sqrt2N}\), the nonnegative measure
\(\mu_g(x)=g_x(Gg)_x\) satisfies
\[
\|\mu_g\|_\infty\le CN^{-3},\qquad
\sum_x\mu_g(x)=v_g\le C.
\tag{ML36}
\]
Split the inner convolution at radius \(N\). Its inner part is at most
\(CN^{-3}\sum_{r\le N}(1+r)^{2-p}\), and its outer part is at most \(CN^{-p}\). After summing against \(\mu_g(x)\), this proves
\[
C_{b_p}(g)\le C_p
\begin{cases}
N^{-p},&0<p<3,\\
N^{-3}\log(2+N),&p=3,\\
N^{-3},&p>3.
\end{cases}
\tag{ML37}
\]
The estimate includes repeated occurrences at zero distance.

The coefficientwise source enlargement used in the weighted selected-mark theorem retains \(W_{f_N}(z)\) and yields
\[
\boxed{
E_{\mathcal R_{N,z}}\left[
e^{\theta m+Q_N/4}
\sum_{j\ne I}(1+\|p_I-p_j\|_\infty)^{-p}
\right]
\le\frac{C_{Z,\theta,p}}{B_N}
\begin{cases}
N^{-p},&0<p<3,\\
N^{-3}\log(2+N),&p=3,\\
N^{-3},&p>3.
\end{cases}
}
\tag{ML38}
\]
One can verify it directly by multiplying (ML35) by the changed-source mass \(W_g(e^\theta z)\), applying the unnormalized selected-index inequality, and using
\(M_g(e^\theta z)\le e^{v_ge^{2\theta}z^2/2}\) and (ML3). No inverse \(B_g\) enters.

By the native Binder lower bound, the right side of (ML38) is integrable in \(dN/N\) for every \(p>3/4\). In particular the full selected-mark Coulomb interaction, corresponding to \(p=1\), has an integrable bound \(C N^{-1/4}\log(2+N)\). The native infrared inequality \(G(x-y)\le C/(1+\|x-y\|_\infty)\) gives the same conclusion for \(\sum_{j\ne I}G(p_I-p_j)\).

This is a statement about pair kernels evaluated at source locations under a surplus-biased law. It does not make the current paths independent or remove the nonlocal connectivity weight that selects the law.

## 7. Interface with the unresolved scale equation

The exact scalar equation remains
\[
\partial_{\log N}\log M_N(z)
=-D_{f_N}(z)
\left[E_{\mathcal R_{N,z}}(|p_I|^2/N^2)-k_N\right],
\quad k_N=\tfrac12\partial_{\log N}\log V_N.
\tag{ML39}
\]
The selected-mark separation theorem allows its expectation to be restricted and renormalized on \(\mathsf F_{I,d_N}\) with a logarithmically integrable error at the ranges above. The new local domination (ML10) concerns the projected current record on that far event. It does not identify the remaining marked radial density, and it does not assert that an IIC product satisfies (ML39).

For the native integrand there is a stronger, unnormalized restriction. Before dividing by the complete mass, the weighted selected-index inequality is
\[
W_{f_N}(z)E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}L_b^I\right]
\le (e^\theta z)^4 M_g(e^\theta z)C_b(g),
\quad
g=V_N^{-1/2}w_{\sqrt2N}.
\]
Multiply by \(D_{f_N}(z)/W_{f_N}(z)=1/M_{f_N}(z)\). The zero-field symmetry gives \(M_{f_N}(z)\ge1\), and \(v_g\le C\) bounds the numerator. Therefore
\[
\boxed{
D_{f_N}(z)E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}L_b^I\right]
\le C_{Z,\theta}z^4 C_b(g).
}
\tag{ML40}
\]
The full mass cancels exactly. Neither a lower nor an upper estimate for \(B_N\) is needed for (ML40).

Put \(a_N(P,I)=|p_I|^2/N^2-k_N\), and let \(\mathsf E_{I,d}=\mathsf F_{I,d}^{\,c}\). Since \(0\le k_N\le3\), \(|a_N|\le Q_N+3\le C e^{Q_N/4}\). Also \(\mathbf1_{\mathsf E_{I,d}}\le L_{\mathbf1_{\{\|x-y\|_\infty\le d\}}}^I\). The Gaussian convolution estimate gives \(C_b(g)\le C(1+d)^3/N^3\) for this indicator kernel. Thus (ML39) becomes
\[
\partial_{\log N}\log M_N(z)
=-D_{f_N}(z)
 E_{\mathcal R_{N,z}}[a_N;\mathsf F_{I,d_N}]
 +e_{N,z},\qquad
|e_{N,z}|\le C_Zz^4\frac{(1+d_N)^3}{N^3}.
\tag{ML41}
\]
This keeps the far part as a subprobability under the original \(W_{f_N}(z)\). In particular,
\[
\int^\infty\sup_{0<z\le Z}|e_{N,z}|\frac{dN}{N}<\infty
\quad\text{if}\quad
\int^\infty\frac{(1+d_N)^3}{N^3}\frac{dN}{N}<\infty.
\tag{ML42}
\]
Examples are \(d_N=N^\alpha\) for every \(0\le\alpha<1\), and \(d_N=N/\log(2+N)^\gamma\) for every \(\gamma>1/3\). When a local window is used, impose only \(R_N\le d_N\) as before. These enlarged radii need not make \(P_{\mathcal R_{N,z}}(\mathsf E_{I,d_N})\) tend to zero. Dividing the far measure by its probability would introduce an additional uncontrolled term at this enlarged range. No derivative of the moving event is taken.

More generally, (ML37) and (ML40) prove, for every fixed \(p>0\),
\[
\int^\infty\sup_{0<z\le Z}
D_{f_N}(z)
E_{\mathcal R_{N,z}}\left[
e^{\theta m+Q_N/4}
\sum_{j\ne I}(1+\|p_I-p_j\|_\infty)^{-p}
\right]\frac{dN}{N}<\infty.
\tag{ML43}
\]
This is an absolute integrability statement after multiplication by the coefficient appearing in the native flow. The unmultiplied probability estimate in (ML38) still has the previously stated threshold \(p>3/4\). The two conclusions have different normalizations.

In particular the reference mark law \(\nu_N^{(1)}\) is chosen to give a uniform dominating measure. It is not claimed to equal or approximate the actual selected-mark marginal. The centered radial primitive still needs a sign, cancellation, or Cauchy estimate. The native fixed-amplitude primitive \(\int(k_N-\kappa)dN/N\), the existence of a persistent non-Gaussian defect, full joint field uniqueness, and the final OS and Möbius statements remain open.

## 8. Source and collaboration record

The complete-surplus record and source enlargement come from the unchanged own-unit full-source-gaussian-center.md, full-list-gaussian-tail.md and even-taylor-surplus-radial-flow.md at commit 838bf2522e1695c77efdb9f81b54dd37334822e6. The new selected-index inequality and its weighted bad-event theorem are in the frozen batch14-radial-complete-source-separation.md, SHA256 52f35479e684217b5fdd5e2bfe284c6adb93c7c798091df56dd97b8cffb721f3. Root independently reconstructed the chosen-pair deletion before that proof was completed, and read the selected-index statement before deriving this local application.

The partial pairing and exact IIC defect kernel are in batch14-source-full-taylor-polynomial-density.md, with the pinned peer finite-cube-reflection-polynomial-density.md and radius-cost-local-source-density.md at commit 9996b6f663059cc14f1e9d1d6adf0dee2839449c. Root read the full finite-cube manuscript and the full initial odd-density derivation before this proof. Root then read the complete final unified theorem (29,769 bytes, SHA256 c6f15e69ce5b1f6c8fc27b29f92fce7526007f81877889f415c3a912cbb8aa00), including its lower density, limit order, mixing budget and corrected constant dependence, and the complete source adoption audit. The exact scopes are retained in the batch source record.

Root derived (ML18), the Gaussian mark reference, (ML25), and the selected-surplus application. The source investigator independently checked the selected-index factorial and the conditional-independence boundary during development; the amplitude investigator identified the same issue for final audit. This collaboration is disclosed, with the final complete-document review recorded separately. The inverse-distance consequence uses the radial investigator's general-kernel theorem and suggested two-point application; the full shell estimate is supplied here.

The source investigator pointed out that the bad-event bound improves after multiplication by the native radial coefficient. Root then retained the exact identity \(D=W/M\) to obtain the mass cancellation (ML40), the near-macroscopic subprobability restriction (ML41)--(ML42), and the general interaction consequence (ML43). The missing addition sign in the initial display (ML29) was identified during independent review and corrected before publication; its surrounding definition and subsequent calculation already used the sum. The same review requested the explicit condition on \(d_N\) after (ML33); that condition is now stated, and the general \(\log(K/p)\) cost is retained.

No mathematical checker, finite enumeration or numerical scaling experiment is used for this analytic note. Source-byte checks and publication verification do not certify its mathematical assertions.
