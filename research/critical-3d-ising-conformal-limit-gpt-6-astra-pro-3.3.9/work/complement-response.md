# Two-point current occupation and the surviving complement

Unit **Ising 3.3.9**, batch 5. Date: 2026-10-09, Asia/Shanghai.
Author branch: `complement_response`. Read-only repository checkpoint:
`205d2deda8d003773817f2ba3f8a9941df5731fd`.

## Result and scope

The original sourced-plus-vacuum current component has a stronger two-point
occupation estimate than the elementary four-point estimate in batch 4:
\[
\boxed{
\frac{G_{zt}F_zF_t}{V}
\le Q(z,t\in K)
\le\frac{2G_{zt}F_zF_t}{V}.}
\tag{CR1}
\]
The new ingredient is an adopted, fully read finite lemma of Aizenman and
Fernández, with its component argument reconstructed below. It applies to
the changed allocation already present in DG30, without changing the
original mark distribution. The additional \(G_{zt}^2\) term in the weaker
DG32 is therefore unnecessary. This strengthens a previous upper bound; it
does not contradict any assertion proved in that manuscript.

For the actual critical source \(w_{N,x}=f(x/N)\), with fixed nonzero
\(f\ge0\) smooth and compactly supported, this supplies a genuine scale
statement about the original current law:
\[
E_QW_K\asymp_f\chi_{\lceil N\rceil},\qquad
E_QW_K^2\asymp_f\chi_{\lceil N\rceil}^2,\qquad
Q\{W_K\ge c_f\chi_{\lceil N\rceil}\}\ge c_f>0.
\tag{CR2}
\]
Here \(W_K=\sum_{z\in K}w_{N,z}\). The estimates hold at every sufficiently
large real \(N\), uniformly in genuine finite free outer graphs containing
the fixed deep source box used in DG11. They do not assert a positive mass
after division by \(\sqrt{V_N}\): that scale is still smaller by
\(\sqrt{\chi_{\lceil N\rceil}/N^3}\to0\).

The manuscript also localizes the complete deletion response to source
points at distance greater than \(r=o(\sqrt N)\) from the same original
component, supplies exact finite two-contact feedback formulas, and proves
a nearly linear variance-to-entire-MGF continuity estimate. None supplies
a scale-independent lower bound on the remaining covariance response.
The full non-Gaussian conformal-limit problem remains open.

## 1. The original finite law

Let \(H=(\mathcal V,\mathcal E)\) be a finite free pair-Ising graph with
finite couplings \(J_e\ge0\), zero external field, and a nonzero
nonnegative source \(w\). Set
\[
G_{xy}=E_H\sigma_x\sigma_y,\quad
M=\sum_xw_x\sigma_x,\quad F=Gw,\quad
V=E_HM^2=w^TGw,\quad W=\sum_xw_x.
\]
The law \(Q\) first samples ordered physical marks \((a,b)\) with probability
\(w_aw_bG_{ab}/V\), then samples independent currents with sources
\(a\triangle b\) and \(\varnothing\) on the same \(H\). The set \(K\) is
the complete component of the retained mark \(a\) in their sum. Repeated
marks remain physical marked vertices even when their parity source set is
empty. Every zero source partition is handled before dividing by it.

The finite switching proof in [deletion-geometry.md](deletion-geometry.md),
DG5 and DG30, gives
\[
Q(z\in K)=F_z^2/V,
\]
\[
VQ(z,t\in K)=\sum_{a,b}w_aw_bG_{az}G_{zb}
 P_H^{a\triangle z,z\triangle b}(z\leftrightarrow t).
\tag{CR3}
\]
In the changed allocation, the retained occurrences \(a,z,b\) lie in the
same component, either by the sourced paths or by equality of occurrences.
The event in CR3 is therefore also \(a\leftrightarrow t\). These are
identities under the original law \(Q\), not a replacement by two new
independent source marks.

### The finite shared-source lemma

For arbitrary retained \(a,b,z,t\),
\[
\begin{aligned}
G_{at}G_{tz}G_{zb}
&\le G_{az}G_{zb}
 P_H^{a\triangle z,z\triangle b}(z\leftrightarrow t)\\
&\le G_{at}G_{tz}G_{zb}+G_{bt}G_{tz}G_{za}.
\end{aligned}
\tag{CR4}
\]
This is Aizenman--Fernández, *On the Critical Behavior of the Magnetization
in High-Dimensional Ising Models*, Journal of Statistical Physics **44**
(1986), 393--454, Lemma 5.4, equation (5.13), printed pages 428--429.
The [author-hosted PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf)
was read visually at those complete pages. Lemma 5.1, equation (5.1), on
printed page 425 was also read. The following proof reconstructs precisely
the finite component factorization needed here, so the unused parts of its
general switching lemma are not additional premises.
Section 5 of that source has a standing translation-invariance assumption.
The finite-graph scope asserted here follows from the complete component
factorization, path switching and GKS reconstruction below: these steps use
neither translation invariance, periodic boundary conditions, nor a
particular dimension. The standing source assumption is not silently
dropped when quoting an unproved extension.

Sample two vacuum currents \(m_1,m_2\) and let \(C\) be the component of
the retained vertex \(t\) in their sum. Extend a deleted-domain two-point
function by zero whenever either retained argument has been deleted:
\[
g_C(x,y)=
\begin{cases}
G_{H\setminus C}(x,y),&x,y\notin C,\\
0,&\{x,y\}\cap C\ne\varnothing.
\end{cases}
\]
In particular, \(g_C(x,x)=\mathbf1_{\{x\notin C\}}\), not one.

Write \(Z_H(A)\) for a current source partition and \(c_t(C)\) for the
unnormalized weight of two vacuum currents on \(H[C]\) whose union has
exactly one component, containing all of \(C\). Its singleton value is
one. Because every current edge crossing the component boundary has count
zero,
\[
P_H^{\varnothing,\varnothing}\{C_t=C\}
=\frac{c_t(C)Z_{H\setminus C}(\varnothing)^2}
       {Z_H(\varnothing)^2}.
\]
On the event that this component contains none of the retained source
occurrences, replacing the two exterior vacuum partitions by their
specified exterior source partitions changes only the exterior factors.
Summing over \(C\) proves
\[
\begin{aligned}
E[g_C(a,z)g_C(z,b)]
 &=G_{az}G_{zb}
 P_H^{a\triangle z,z\triangle b}(z\not\leftrightarrow t),\\
E[g_C(a,z)]
 &=G_{az}P_H^{a\triangle z,\varnothing}(a\not\leftrightarrow t).
\end{aligned}
\tag{CR5}
\]
The second identity also follows from the first type of component
factorization with only one exterior source partition. The elementary
path-color switch of DG5, on the complementary connection event, gives
\[
G_{az}-E[g_C(a,z)]=G_{at}G_{zt}.
\tag{CR6}
\]

Set \(A=G_{az}\), \(B=G_{zb}\), \(a_C=g_C(a,z)\), and
\(b_C=g_C(z,b)\). Free-domain GKS gives
\(0\le a_C\le A\), \(0\le b_C\le B\). Thus
\[
AB-E(a_Cb_C)=B E(A-a_C)+E[a_C(B-b_C)],
\]
and the second term lies between zero and \(A E(B-b_C)\). Substituting
CR5--CR6 proves CR4. Multiplying CR4 by \(w_aw_b/V\) and summing gives
CR1: its two upper terms have equal sums.

This proof includes \(a=b\), \(z=t\), \(a=z\), and all further
coincidences. For example, when \(a=z\), the relevant deleted correlation
is the indicator \(g_C(a,a)\), precisely preserving the vacuum current's
retained mark. When a source partition vanishes, CR5 is an unnormalized
identity with a zero contribution; no conditional probability with zero
denominator is used. Neither ferromagnetic association of sourced-current
laws nor an independence assertion about their components enters the
proof.

## 2. A native second moment and its critical scale

For every deterministic \(q_z\ge0\), put
\(Y_q=\sum_zq_z\mathbf1_{\{z\in K\}}\). Equations DG1 and CR1 yield
\[
E_QY_q=\frac1V\sum_zq_zF_z^2,
\]
\[
\boxed{
\frac1V\sum_{z,t}q_zq_tG_{zt}F_zF_t
\le E_QY_q^2
\le\frac2V\sum_{z,t}q_zq_tG_{zt}F_zF_t.}
\tag{CR7}
\]
The two sums retain their diagonal terms.

Take \(q=w\) and write \(F_* =\max_{z:w_z>0}F_z\). The already finite
Jensen calculation in DG8 and the upper half of CR7 give
\[
\frac VW\le E_QW_K\le F_*,\qquad
(E_QW_K)^2\le E_QW_K^2\le2F_*^2.
\tag{CR8}
\]
Paley--Zygmund at threshold half the mean therefore gives the explicit
finite statement
\[
Q\{W_K\ge V/(2W)\}
\ge\frac{V^2}{8W^2F_*^2}.
\tag{CR9}
\]
Indeed the event \(W_K\ge\tfrac12E_QW_K\) is contained in the displayed
event, and its probability is at least
\((E_QW_K)^2/(4E_QW_K^2)\).

For the actual critical lattice source, use exactly DG9--11:
\[
V_{N,H}\asymp_f N^3\chi_{\lceil N\rceil},\qquad
W_N\asymp_f N^3,\qquad
F_*\le C_f\chi_{\lceil N\rceil}.
\]
Here \(H\) is a genuine finite free restriction of the original
nearest-neighbor model and contains its fixed sufficiently deep source
box. No enhanced outside coupling is allowed. Equations CR8--CR9 prove
CR2 uniformly in such \(H\). They also give
\[
E_Q\left(\frac{W_K}{\sqrt{V_{N,H}}}\right)^2
\asymp_f\frac{\chi_{\lceil N\rceil}}{N^3}
\le C_f/N.
\tag{CR10}
\]
Thus the original component has a nondegenerate amount of mass on its own
scale \(\chi_{\lceil N\rceil}\), while its contribution to the normalized
source still vanishes. This distinction prevents CR9 from being mistaken
for the missing macroscopic deletion amplitude.

### Two independent original components

Let \(K,K'\) be independent with this same original \(Q\) law, and set
\(I=\sum_z w_z\mathbf1_{\{z\in K\cap K'\}}\). Then
\[
EI=\frac1{V^2}\sum_z w_zF_z^4\ge\frac{V^2}{W^3},
\]
\[
EI^2\le\frac4{V^2}
\sum_{z,t}w_zw_tG_{zt}^2F_z^2F_t^2.
\tag{CR11}
\]
The lower bound is Jensen under \(w/W\); the second line squares the
upper occupation probability in CR1 and then sums. In particular
\[
P(I>0)\ge
\frac{(\sum_z w_zF_z^4)^2}
 {4V^2\sum_{z,t}w_zw_tG_{zt}^2F_z^2F_t^2}.
\tag{CR12}
\]

If \(\operatorname{supp}f\subset[-s,s]^3\), define the original-state
bubble \(B_R=\sum_{|x|_\infty\le R}G_\infty(x)^2\). Bounding the inner
row by \(\|f\|_\infty B_{\lceil2sN\rceil}\) gives
\[
\boxed{
P(I>0)\ge
c_f\frac{\chi_{\lceil N\rceil}^2}
 {N^3B_{\lceil2sN\rceil}}.}
\tag{CR13}
\]
This is a native lower bound for two independent *complete* components,
each with one sourced current and one vacuum current. It is not yet a
fourth-cumulant lower bound. The four-current overlap experiment and the
two-current experiment in the usual four-point switching formula are
different. No inequality in the direction
\(P(I>0)\le C K_4\) is proved here.

Even for a deterministic set \(A\), replacing a component hitting
probability by a free-deletion loss has the wrong general direction. A
source-free leaf can be visited through vacuum currents while deleting it
leaves the surviving zero-field spin law unchanged. The separate
`current-overlap` investigation may exploit the special random choice
\(A=K'\); that possible comparison is not an input of CR1--CR13.

## 3. The response can be observed away from the component

For a deterministic \(A\subset H\), let \(B=H\setminus A\), and for any
\(P\supseteq A\) put \(w^{\rm far}=w\mathbf1_{P^c}\). Define
\[
\mathcal R_A(P)=V_H(w^{\rm far})-V_B(w^{\rm far})\ge0.
\]
The matrix \(G_H-G_B\), with \(G_B\) extended by zero on deleted
arguments, is entrywise nonnegative and bounded above by \(G_H\).
Removing the source terms having an endpoint in \(P\) consequently gives
\[
0\le V_H(w)-V_B(w)-\mathcal R_A(P)
\le V_H(w)-V_H(w^{\rm far})
\le2V p_H(P),
\quad p_H(z)=w_zF_z/V.
\tag{CR14}
\]
For \(A=K\), choose \(P=K^{[r]}\) using the original nearest-neighbor
geometry. The complete-component variance identity DG4 and the direct
source lower bound in DG13 imply
\[
\boxed{
2J_H\le K_4-2E_Q\frac{\mathcal R_K(K^{[r]})}{V}
\le4E_Qp_H(K^{[r]}),
\qquad J_H=E_Qp_H(K).}
\tag{CR15}
\]
DG24 bounds the last expectation by
\(C_f(r^2\chi_{\lceil N\rceil}/N^3+r^3/N^3)\).
Thus for every integer \(r_N=o(\sqrt N)\), all but a vanishing part of the
fourth-deficit identity is carried by pairs of original source points whose
distance from \(K\) exceeds \(r_N\). The graph removed is still \(K\),
not its tube, and the generating law is still the original \(Q\).

There is a corresponding real-field statement. For \(h=t/\sqrt V\),
\(t\ge0\), put
\[
\mathcal D_H^{\rm far}(t,r)=E_Q\left[
1-\left\{\frac{L_{H\setminus K}(h;w\mathbf1_{(K^{[r]})^c})}
                   {L_H(h;w\mathbf1_{(K^{[r]})^c})}\right\}^{\!2}
\right].
\]
Then
\[
\boxed{
0\le1-\frac{\operatorname{Var}_{t/\sqrt V}(M)}V
-\mathcal D_H^{\rm far}(t,r)
\le2t^2E_Qp_H(K^{[r]}).}
\tag{CR16}
\]

Here is the deterministic comparison needed for CR16. Define
\(\eta_0=\log L_H(h;w)-\log L_B(h;w)\) and
\(\eta_P=\log L_H(h;w^{\rm far})-\log L_B(h;w^{\rm far})\).
Interpolate \(w_s=w^{\rm far}+s w\mathbf1_P\). On surviving vertices,
the magnetization in \(H\) is at least that in \(B\), by GKS with the
same nonnegative field. On removed vertices only the nonnegative
magnetization in \(H\) contributes. Hence
\(0\le\eta_0-\eta_P\). Dropping the smaller graph's nonnegative source
derivative and applying the source-erasure interpolation DG17 gives
\[
0\le\eta_0-\eta_P
\le\log L_H(h;w)-\log L_H(h;w^{\rm far})
\le h^2 V p_H(P).
\]
Both \(\eta_0,\eta_P\) are nonnegative. The function
\(1-e^{-2\eta}\) is increasing with derivative at most two there.
Use DG4 to obtain CR16.

As in DG33, first take the prescribed free outer exhaustion at fixed
real \(N\). The original finite-source spin quantity has its limit; the
far random-domain terms need only the resulting liminf/limsup bounds.
Then let \(N\to\infty\). No convergence of a random infinite deleted
graph, or independent Schwartz limit for the random far source, is claimed.

## 4. Exact feedback through two contacts

Fix deterministic \(A\), let \(B=H\setminus A\), and keep a source
\(u\ge0\) supported on \(B\). Keep all original couplings inside \(A\)
and inside \(B\), but multiply every crossing coupling by \(s\in[0,1]\).
Write this graph as \(H_s\), set
\(U_\partial=\sum_{e=(a,b),\,a\in A,b\in B}J_e\sigma_a\sigma_b\),
and \(M_B=\sum_{b\in B}u_b\sigma_b\). Then
\[
V_H(u)-V_B(u)=\int_0^1
\operatorname{Cov}_{H_s}(M_B^2,U_\partial)\,ds.
\tag{CR17}
\]
This is the derivative of the actual zero-field Ising expectation along
the declared crossing-edge interpolation.

Flipping all spins of \(A\) shows that the expectation of every function
of the surviving spins is even in \(s\). In particular its first
derivative at zero is zero. Independence of \(A\) and \(B\) at zero gives
the exact second derivative
\[
\left.\frac{d^2}{ds^2}E_{H_s}M_B^2\right|_{s=0}
=\sum_{e=(a,b),\,e'=(a',b')}J_eJ_{e'}
G_A(a,a')\operatorname{Cov}_B(M_B^2,\sigma_b\sigma_{b'}).
\tag{CR18}
\]
Terms with \(b=b'\), including the repeated edge, vanish because
\(\sigma_b^2=1\). Different components of \(A\) contribute zero to
\(G_A(a,a')\). Thus even the leading feedback needs two distinct
surviving contacts to the same removed component.

There is an exact stronger statement when each component of \(A\) has
only one distinct neighboring vertex in \(B\). Integrating out such a
component gives the same factor for the two possible signs of its sole
neighbor, by its zero-field spin-flip symmetry. The factor is therefore
constant. The entire marginal on \(B\), including every response to a
field supported on \(B\), is unchanged. No sign or size of a predictor
variance changes this fact.

For a nonperturbative lower comparator choose two actual crossing edges
\(e=(a,b)\), \(e'=(a',b')\) with distinct \(b,b'\in B\). Delete all
other crossing edges but keep the original graphs on \(A\) and \(B\).
Put
\[
q=\tanh J_e\,\tanh J_{e'}\,G_A(a,a')\in[0,1).
\]
Integrating the zero-field \(A\)-spins gives, up to a constant,
\[
E_Ae^{J_e\sigma_a\sigma_b+J_{e'}\sigma_{a'}\sigma_{b'}}
=\cosh J_e\cosh J_{e'}(1+q\sigma_b\sigma_{b'}).
\]
The reduced graph is exactly the original Ising model on \(B\) with an
additional pair coupling \(\operatorname{arctanh}q\). Consequently
\[
\boxed{
V_H(u)-V_B(u)
\ge\frac{q}{1+qG_B(b,b')}
\operatorname{Cov}_B(M_B^2,\sigma_b\sigma_{b'}).}
\tag{CR19}
\]
GKS gives the sign and the comparison with the full crossing graph. The
denominator is the actual zero-field partition ratio and is retained.
For \(h\ge0\) its exact pressure comparison is
\[
\boxed{
\log\frac{L_H(h;u)}{L_B(h;u)}
\ge
\log\frac{1+q\,E_{B,h}\sigma_b\sigma_{b'}}
          {1+qG_B(b,b')}.}
\tag{CR20}
\]
The source in both expectations is the same original restricted \(u\).
No frozen-geometry magnetic law is substituted.

These formulas can be applied to a measurably chosen pair of crossing
edges of each original random \(K\), then averaged under \(Q\). They
require a lower bound on the actual complementary-graph covariance in
CR19 or on its real-field correlation increase in CR20. In a fixed
physical window, one individual channel has only the upper scale
\(C_f\chi_{\lceil N\rceil}/N^3\) after division by \(V\), by the
Lebowitz bound \(\operatorname{Cov}(M_B^2,\sigma_b\sigma_{b'})
\le2(G_Bu)_b(G_Bu)_{b'}\) and DG10--11. A single local channel is
therefore not a constant-order critical mechanism. A useful comparison of
many channels must also retain their mutual response.

### Two finite obstructions

The leading quadratic term in CR18 is not a lower bound at full coupling.
On a three-vertex path with crossing couplings \(sJ,sJ\), deleting the
middle spin and taking source one at the endpoints gives exactly
\[
V_{H_s}(u)-V_B(u)=2\tanh^2(sJ)
=2J^2s^2-\tfrac43J^4s^4+O(s^6).
\tag{CR21}
\]
Thus its positive second derivative alone overestimates the response for
every positive \(sJ\).

Also, on the surviving vertices, the covariance difference
\(G_H|_{B\times B}-G_B\) has zero diagonal. If any off-diagonal entry is
positive, its corresponding two-by-two principal matrix has eigenvalues
\(\pm\Delta G_{xy}\). It is therefore not positive semidefinite. On the
same three-vertex path that matrix is
\[
\begin{pmatrix}0&\tanh^2J\\\tanh^2J&0\end{pmatrix}.
\tag{CR22}
\]
Entrywise positivity suffices for the nonnegative-source arguments above;
it cannot be upgraded to Loewner positivity or used as a positive
capacity operator. This obstruction is separate from the conditional
predictor subtraction already preserved in DG27--29.

## 5. A nearly linear complex-field modulus

This section applies to any two finite zero-field pair-Ising systems on a
common finite vertex set, with ordered couplings \(0\le J^-\le J^+\),
and the same nonzero nonnegative source \(u\). Let their source variances
be \(v_-\le v_+\), choose a **common** deterministic normalization
\(S\ge v_+\), and put
\[
U=M_+/\sqrt S,\quad Z=M_-/\sqrt S,\quad
d=(v_+-v_-)/S\in[0,1].
\]
The finite FK heat-bath coupling and the source-mass-biased coloring in
[boundary-scale.md](boundary-scale.md), Section 2 and BS23a, give
\[
E[U\mid Z]=Z,\qquad E(U-Z)^2=d.
\tag{CR23}
\]
These parts of that manuscript were read with their complete proof. To
recall the essential step, couple the smaller FK edge set below the
larger one. Color all small clusters independently. In a large cluster
containing small source masses \(a_i\), choose its color from small
cluster \(i\) with probability \(a_i/\sum_j a_j\). Its conditional
expected signed mass is then \(\sum_i a_i\varepsilon_i\). Different
large clusters use disjoint independent fair colors. This preserves both
Ising marginals and proves CR23. Zero-mass clusters make no contribution.

Define the call-function difference
\[
c(x)=E(U-x)_+-E(Z-x)_+.
\]
Conditional Jensen gives \(c\ge0\); symmetry gives \(c(-x)=c(x)\); the
second-moment integral identity gives \(\int_{\mathbb R}c(x)\,dx=d/2\).
The actual positive-source Gaussian MGF bound, with variance proxy at
most one, gives for \(x>0\)
\[
0\le c(x)\le E(U-x)_+
\le\int_x^\infty e^{-y^2/2}\,dy
\le x^{-1}e^{-x^2/2}.
\tag{CR24}
\]
All variables are bounded at this finite stage, so the following identity
is exact for every complex \(z\):
\[
Ee^{zU}-Ee^{zZ}=z^2\int_{\mathbb R}e^{zx}c(x)\,dx.
\tag{CR25}
\]
For a direct verification, the distributional second derivative of
\(c\) is the law of \(U\) minus that of \(Z\). Integrating twice by
parts has no boundary term, because the two bounded laws have the same
total mass and mean and hence \(c\) vanishes outside a compact interval.
Equivalently one can integrate the elementary second-order Taylor formula
for each bounded random variable and subtract. CR25 also holds at
\(z=0\).

For \(0<d\le1\), set
\(s=|\operatorname{Re}z|\), \(R=\sqrt{2\log(2/d)}\), and \(A=s+R\).
The part of the integral in CR25 with \(|x|\le A\) is at most
\(\tfrac d2 e^{sA}\) in absolute value. On its complement, CR24 and the
Gaussian tail bound give
\[
\begin{aligned}
\int_{|x|>A}e^{s|x|}c(x)\,dx
&\le\frac2A\int_A^\infty e^{sx-x^2/2}\,dx\\
&\le\frac{2e^{sA-A^2/2}}{A(A-s)}
=\frac{d e^{s^2/2}}{R(s+R)}.
\end{aligned}
\]
Since \(R^2\ge2\log2>1\), this is at most
\(d e^{s^2+sR}\). Combining the two parts, and using the slightly looser
constant two, proves
\[
\boxed{
|Ee^{zU}-Ee^{zZ}|
\le2|z|^2d\,
\exp\!\left(s^2+s\sqrt{2\log(2/d)}\right).}
\tag{CR26}
\]
For \(d=0\), CR23 gives \(U=Z\) almost surely and the right side is
defined as zero. On the imaginary axis CR25 gives the sharper exact
bound \(|Ee^{itU}-Ee^{itZ}|\le t^2d/2\).

For every fixed complex disk, CR26 is \(d^{1-o(1)}\) as \(d\downarrow0\),
and in particular \(O_{T,\varepsilon}(d^{1-\varepsilon})\) for every
\(\varepsilon>0\). The assertion is a deterministic modulus, not a
uniform statement when the complex field is allowed to diverge with the
scale.
The displayed modulus need not be increasing throughout \(d\in(0,1]\)
for a large fixed field. Substituting \(d\le D\) directly into its right
side requires an eventually small regime, for example
\(D\le2e^{-T^2/2}\) on \(|z|\le T\), or the valid power envelope
\(d\exp(T\sqrt{2\log(2/d)})\le C_{T,\varepsilon}d^{1-\varepsilon}\).
No global monotonicity of that modulus is asserted.

### Each source normalized by its own variance

Now take \(S=v_+>0\), let \(q=v_-/v_+=1-d>0\), and write
\(X=U\), \(Y=Z/\sqrt q\). Positive-source Wick moment domination gives
\(EY^{2k}\le(2k-1)!!\). Therefore
\[
\begin{aligned}
|Ee^{zY}-Ee^{zZ}|
&\le\sum_{k\ge1}(1-q^k)
  \frac{|z|^{2k}EY^{2k}}{(2k)!}\\
&\le\frac{d|z|^2}{2}e^{|z|^2/2}.
\end{aligned}
\tag{CR27}
\]
The inequality \(1-q^k\le kd\) is the only normalization comparison
used. Combining CR26 and CR27 gives, for \(T<\infty\),
\[
\boxed{
\sup_{|z|\le T}|Ee^{zX}-Ee^{zY}|
\le\frac52T^2d\,
\exp\!\left(T^2+T\sqrt{2\log(2/d)}\right).}
\tag{CR28}
\]
Again the expression is zero at \(d=0\). Nonzero sources in finite Ising
systems have strictly positive variance, so \(q>0\). If both restricted
sources vanish, their common MGFs are one and no separate normalization
is introduced.

For the complement response use \(u=w\mathbf1_{A^c}\), compare the full
graph with the graph having every incident edge of \(A\) set to zero,
and keep \(S=V_H(w)\). Then
\(d=\operatorname{Rem}(A)/V_H(w)\), and the independent zero-source
spins on \(A\) do not affect either MGF. This retains the same restricted
source and both zero-field normalizers in the pressure ratio.

CR26--CR28 were also derived independently by the `thermal_scale` branch
using a different cutoff in the same call-function integral. Root assigned
this manuscript the complete general proof; the thermal manuscript will
cite the common frozen formula and record its separate constant check.
This is cooperative verification, not two unrelated new mechanisms.

## 6. Source intake and the remaining estimate

The repository AGENTS and this unit's ENTRY, full problem and input README
were read completely. The full DG and the needed full GR component
identity were read. Existing scale and source-MGF bounds are used with
their already reviewed hypotheses; no old finite checker was rerun.

Two fresh Ising 3.3.8 manuscripts were read completely at the checkpoint
above:

| Text | Git blob | Actual scope for this branch |
| --- | --- | --- |
| `work/contact-localization-batch-04.md` | `b641f325755b1cff1d0d17ee9e8b4a14e9898a05` | Original Edwards--Sokal grid conditioning, entrywise positive and PSD geometry contributions, and a frozen-spin Bernoulli pivotal projection. Its conditional record and graph law differ from the original current law here. No estimate from it is a premise of CR1--CR28. |
| `work/retained-joint-flow-batch-04.md` | `b1cade798df838d37a89e3ab54a640f7ae02e3c1` | Fixed-state Gaussian source dilation and a positive four-point Laplace measure; different-grid propagation of an already small defect. No thermal monotonicity or current deletion estimate is imported. |

The Aizenman--Fernández source intake was prompted by its actual
component-deletion and edge-dilution proof. Lemma 5.4 and its whole proof,
including the component factorization on which it relies, are the adopted
part and are fully reconstructed in Section 1. Proposition 5.2, printed
425--427, and the two-interpolation dilution argument in Theorem 5.7 were
also read. The latter works with a finite periodic, translation-invariant
system and a uniform magnetic field; its aggregate lower bound contains
the zero-field bubble factor
\(B_0(1+2\beta|J|B_0)^2\). Its uniform-field theorem is not an amplitude
input for this free-box compact-source problem. Further use of its grouped
cumulant bound requires checking the complete source derivative and all
permutation constants; that extension is not asserted here.

The useful next task has become sharper. CR1 supplies the missing
two-point geometry for the actual complete component and CR13 supplies
its independent overlap lower bound. A lower comparison from that exact
four-current overlap to the original fourth deficit would be substantive,
but has not been proved in this branch. Alternatively CR19--CR20 require
quantitative surviving-graph response from many compatible two-contact
channels. CR15--CR16 show that the desired effect must persist even when
the observed source points lie a diverging distance from the component.

No source assumption here proves a fixed pure-power normalizer, full
real-mesh field or Schwartz mixed-moment convergence, positive limiting
non-Gaussian amplitude, the complete OS and clustering conclusion,
separated smooth kernels, or special conformal covariance. These remain
the original complete target.

This author manuscript awaits the designated nonauthor proof review.
