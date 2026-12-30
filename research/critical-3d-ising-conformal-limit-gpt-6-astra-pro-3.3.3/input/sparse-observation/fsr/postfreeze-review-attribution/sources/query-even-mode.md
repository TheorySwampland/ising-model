# Actual tree sources: path overlap and a failure of the 7/3 bound

Unit: Ising 3.3.6. This is new work in the present unit. The hidden-mark source theorem in [query-bridge.md](../../../../allocation-variance/mp/author/sources/query-bridge.md) is frozen and is not changed by this calculation. The [complete nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/query-even-mode-review.md) passed (T1)–(T36), including the exact depth-six certificate, fixed-parameter asymptotic, and bound uniform in depth.

## Results and scope

For an arbitrary finite free ferromagnetic tree and a nonnegative source, the actual pair-Ising allocation admits two exact path formulas. If two independently sampled ordered source pairs have their original two-point weights, the even allocation variance is an exponential moment of their common edges. The physical fourth deficit is instead the squared-correlation weight of the connector between the two paths. Both formulas retain the original source normalization.

These identities lead to a seven-moment subtree recursion. Applied to a full binary tree with coupling \(J=\log 2\), source weight one on every leaf, and zero on every internal vertex, they give the exact finite certificate

\[
\frac{\operatorname{Var}(f)}{\delta}
=\frac{51751429856444685400925536120241}
       {22113085611404703300185221755527}
>\frac73
\tag{T1}
\]

at depth \(6\), with \(127\) vertices and \(64\) source vertices. Depth is the graph distance from the root to a leaf. In this particular family and at this particular coupling, depths \(0\) through \(5\) are below \(7/3\). This is not a search for a smallest counterexample among all graphs and weights.

At this same fixed coupling, as the tree depth tends to infinity,

\[
\boxed{
\delta_h\longrightarrow0,\qquad
\frac{\operatorname{Var}(f_h)}{\delta_h}
\longrightarrow \frac{108509}{26973}
=4.022874726578430\ldots .
}
\tag{T2}
\]

Thus \(7/3\), which is a necessary lower bound on a universal comparison constant from the [free-chain calculation](../../postfreeze-author-tree-intake/physical-even-mode-calibration.md), is not a universal upper bound. Any bound \(\operatorname{Var}(f)\le K\delta\) asserted for all finite free ferromagnets, all their couplings, and all nonnegative source weights must have \(K\ge108509/26973\).

Every graph here is an actual finite Ising graph, with its original spin law and an independent replica. No abstract replacement allocation law is used. However, these are abstract trees. A maximum degree of three does **not** make this arbitrarily deep family a unit-edge subgraph of \(\mathbb Z^3\): exponential tree volume inside graph distance \(h\) is incompatible with the polynomial size of a cubic-lattice ball of radius \(h\). The sources in (T1)–(T2) are concentrated on the boundary leaves. Neither the fixed coupling \(J=\log2\) nor these sources identify the full cubic critical model or a smooth bulk smearing.

In particular, this note does not disprove a bound restricted to the full critical \(\mathbb Z^3\) law. It does not produce a nonzero macroscopic fourth deficit, a scaling limit, or conformal covariance. It also makes no claim about another unit's distinct current-component quantity \(A_w\) or its proposed comparison with \(2\delta_w\).

## 1. Exact allocation law on a free tree

Let \(T=(V,E)\) be a finite tree. The free, zero-field Ising weight is

\[
\mathbb P(\sigma)=Z^{-1}
 \exp\left\{\sum_{e=\{x,y\}}J_e\sigma_x\sigma_y\right\},
\qquad 0\le J_e<\infty .
\]

Fix a root \(o\), take an independent replica \(\tau\), and write

\[
t_e=\tanh J_e,\quad
\theta_e=\sigma_x\sigma_y,\quad
\theta'_e=\tau_x\tau_y,\quad
q_x=\sigma_x\tau_x,\quad
\kappa_e=q_xq_y=\theta_e\theta'_e.
\tag{T3}
\]

The map from a spin configuration to its root sign and edge products is a bijection on a tree. Its weight factors over edges. Consequently the \(\theta_e\) are independent, have means \(t_e\), and are independent of the fair root sign. The second replica has the independent identical construction. It follows that the \(\kappa_e\) are independent and

\[
p_e:=\mathbb P(\kappa_e=+1)=\frac{1+t_e^2}{2},\qquad
\mathbb E\kappa_e=t_e^2,
\tag{T4}
\]

while \(q_o\) is a fair sign independent of all edges.

Conditional on the complete \(q\), the remaining \(\sigma\) weight is

\[
\exp\left\{\sum_e J_e(1+\kappa_e)\theta_e\right\}.
\]

Thus its edges are again independent: an edge with \(\kappa_e=+1\) has conditional coupling \(2J_e\), and an edge with \(\kappa_e=-1\) has coupling zero. Put

\[
a_e=\tanh(2J_e)=\frac{t_e}{p_e},
\qquad I_e=\mathbf1_{\{\kappa_e=+1\}},
\qquad z_e=a_eI_e.
\tag{T5}
\]

Then

\[
\mathbb Ez_e=t_e,\qquad
\mathbb Ez_e^2=v_e:=\frac{t_e^2}{p_e}.
\tag{T6}
\]

The allocation in the source theorem is \(\eta_x=(1+q_x)/2\). The complete \(q\) and complete \(\eta\) generate the same sigma field.

Let \(w_x\ge0\) be nonzero, and define

\[
X=\sum_xw_x\sigma_x,\quad
Y=\sum_xw_x\tau_x,\quad
C=\mathbb EX^2>0,\quad
P=\frac{X+Y}{2},\quad Q=\frac{X-Y}{2}.
\]

The normalized physical allocation sources and their even and odd parts are

\[
f=\frac{2\mathbb E(P^2\mid q)}C,\quad
g=\frac{2\mathbb E(Q^2\mid q)}C,\quad
m=\frac{f+g}{2},\quad d=\frac{f-g}{2}.
\tag{T7}
\]

The exact source theorem gives

\[
\delta=\frac{3C^2-\mathbb EX^4}{2C^2}
=1-\mathbb E(fg)
=\mathbb Ed^2-\operatorname{Var}(m),\qquad
\operatorname{Var}(f)=\delta+2\operatorname{Var}(m).
\tag{T8}
\]

Color interchange changes \(d\) to \(-d\) and leaves \(m\) unchanged, so their covariance is zero.

For vertices \(i,j\), write \(P_{ij}\) for their unique simple path, including both endpoints. If \(i=j\), this is a single vertex and has no edges. Define

\[
T(P_{ij})=\prod_{e\in E(P_{ij})}t_e,\qquad
Z(P_{ij})=\prod_{e\in E(P_{ij})}z_e .
\]

Empty products equal one. The original correlation is \(T(P_{ij})\), hence

\[
C=\sum_{i,j}w_iw_jT(P_{ij}).
\tag{T9}
\]

The conditional covariance between vertices of the same allocation color is the product of the \(a_e\) along their path if all its edges have \(I_e=1\), and zero otherwise. Along such an open path the endpoint signs \(q_i,q_j\) agree. Therefore

\[
\boxed{
Cm=\sum_{i,j}w_iw_jZ(P_{ij}),\qquad
Cd=\sum_{i,j}w_iw_jq_i Z(P_{ij}).
}
\tag{T10}
\]

The ordered double sums include diagonal source labels. In particular, they cannot be dropped to make a rare long-path source dominate artificially.

## 2. Two exact path functionals

Sample an ordered pair \((i,j)\) with probability

\[
\pi(i,j)=\frac{w_iw_jT(P_{ij})}{C},
\tag{T11}
\]

and sample \((k,l)\) independently under the same law. Let \(P=P_{ij}\), \(Q=P_{kl}\). This is a probability distribution by (T9). It is the original same-source two-point weighting; it is not a newly chosen distribution on path lengths.

The independence in \(\pi\otimes\pi\) is a way to sum the deterministic product of two correlation sums \(C^2\). It does not assert independence of two source-biased allocation configurations, or identify their FK components with these simple paths.

Let \(\operatorname{conn}(P,Q)\) denote the unique shortest connector between their vertex sets. If the paths share a vertex, this connector has no edges. Set

\[
B(P,Q)=\prod_{e\in E(P)\cap E(Q)}p_e^{-1},
\qquad
H(P,Q)=\prod_{e\in E(\operatorname{conn}(P,Q))}t_e^2.
\tag{T12}
\]

If the paths have an edge in common, they meet, so \(H=1\). If they do not meet, \(B=1\). In either case

\[
(B-1)(H-1)=0.
\tag{T13}
\]

Independent edge products and (T6) give

\[
\mathbb E[Z(P)Z(Q)]=T(P)T(Q)B(P,Q).
\]

For the odd product in (T10), all edges of \(P\cup Q\) are constrained to have \(\kappa_e=+1\). In \(q_iq_k\), the remaining unconstrained edges lie precisely on the connector. Each of their means is \(t_e^2\). Hence

\[
\mathbb E[q_iq_k Z(P)Z(Q)]
=T(P)T(Q)B(P,Q)H(P,Q).
\]

Summing with the original weights yields

\[
\operatorname{Var}(m)=\mathbb E_{\pi\otimes\pi}(B-1),
\qquad
\mathbb Ed^2=\mathbb E_{\pi\otimes\pi}(BH).
\]

Subtracting and using (T13) proves the main path identities:

\[
\boxed{
\begin{aligned}
\delta&=\mathbb E_{\pi\otimes\pi}H(P,Q),\\
\operatorname{Var}(m)&=\mathbb E_{\pi\otimes\pi}[B(P,Q)-1],\\
\operatorname{Var}(f)
&=\mathbb E_{\pi\otimes\pi}H(P,Q)
+2\mathbb E_{\pi\otimes\pi}[B(P,Q)-1].
\end{aligned}}
\tag{T14}
\]

For homogeneous \(t\), these become

\[
\boxed{
\delta=\mathbb E_{\pi\otimes\pi}
 t^{2\operatorname{dist}(P,Q)},\qquad
\operatorname{Var}(m)=
\mathbb E_{\pi\otimes\pi}
 \left[p^{-|E(P)\cap E(Q)|}-1\right].
}
\tag{T15}
\]

In the first identity, \(t^0=1\), also when \(t=0\); equivalently use the empty-product definition in (T12).

The probability that the two simple paths meet is at most \(\delta\). It is generally strictly smaller: when two mandatory paths are disjoint, the physical deficit still includes the connector factor. Thus replacing \(\delta\) with plain mandatory-path intersection would lose part of the actual Ising quantity.

A universal comparison \(\operatorname{Var}(f)\le K\delta\) would require control of the exponential common-edge moment in (T14) by the connector moment, after the complete same-\(w\) average. There is no pointwise comparison with a fixed constant: when a common path contains many edges, \(B-1\) can be arbitrarily large while \(H=1\). This observation alone does not refute an averaged inequality; the endpoint law (T11) has to be retained. The next calculation does retain it.

## 3. Exact subtree recursion

For a rooted subtree with weights inherited from \(w\), define the allocation variables

\[
R=\sum_x w_x Z(P_{ox}),\qquad
M=\sum_{x,y}w_xw_yZ(P_{xy}).
\tag{T16}
\]

Track their five moments

\[
r=\mathbb ER,\quad H=\mathbb ER^2,\quad
C=\mathbb EM,\quad S=\mathbb EM^2,\quad U_M=\mathbb E(MR).
\]

The notation \(C\) is consistent with (T9). If two disjoint rooted subtrees \(A,B\) are joined by an edge from the root of \(A\) to the root of \(B\), the resulting root is the root of \(A\). The exact random-variable recursion is

\[
R'=R_A+zR_B,\qquad
M'=M_A+M_B+2zR_AR_B.
\tag{T17}
\]

The joining \(z=aI\) is independent of both subtree environments, and the two subtree environments are independent. With \(t=\mathbb Ez\) and \(v=\mathbb Ez^2=t^2/p\), expansion gives

\[
\begin{aligned}
r'&=r_A+tr_B,\\
H'&=H_A+2tr_Ar_B+vH_B,\\
C'&=C_A+C_B+2tr_Ar_B,\\
S'&=S_A+S_B+2C_AC_B
 +4vH_AH_B+4t(U_{M,A}r_B+r_AU_{M,B}),\\
U_M'&=U_{M,A}+tC_Ar_B+C_Br_A+tU_{M,B}
 +2tH_Ar_B+2vr_AH_B.
\end{aligned}
\tag{T18}
\]

At a single vertex of weight \(w\), these five moments are
\(r=w,H=C=w^2,S=w^4,U_M=w^3\).

The original spin fourth moment can be computed at the same time without using the allocation law. Let \(Z\) be the weighted spin sum conditional on the subtree root spin being \(+1\), and track \(z_j=\mathbb EZ^j\), \(0\le j\le4\). The joining edge spin \(\theta\), with mean \(t\), is independent of \(Z_A,Z_B\), so

\[
Z'=Z_A+\theta Z_B,\qquad
z'_k=\sum_{j=0}^k\binom kj z_{k-j,A}z_{j,B}
 \begin{cases}1&j\text{ even},\\t&j\text{ odd}.\end{cases}
\tag{T19}
\]

The free root sign is independent and fair, so the original even moments are \(z_2,z_4\). In particular \(z_2=C\) supplies an independent consistency check. The quantities of interest are exactly

\[
\delta=\frac{3C^2-z_4}{2C^2},\qquad
\operatorname{Var}(m)=\frac{S-C^2}{C^2}.
\tag{T20}
\]

Equations (T18)–(T20) work for arbitrary tree shapes, nonnegative vertex weights, and nonuniform edge couplings. They are finite sums and products; no limiting approximation is involved.

## 4. Centered recurrences for regular leaf sources

Fix an integer \(b\ge2\). Let \(T_h\) be the full rooted \(b\)-ary tree of depth \(h\), with all edges of coupling \(J\). Set \(t=\tanh J\), \(p=(1+t^2)/2\), \(v=t^2/p\). Give every leaf weight one and every internal vertex weight zero. The graph has
\((b^{h+1}-1)/(b-1)\) vertices and \(b^h\) source vertices.

Let \(R_h,M_h,Z_h\) be as in (T16), (T19). For efficient exact recurrences, use

\[
\begin{aligned}
r_h&=\mathbb ER_h=\mathbb EZ_h,&
C_h&=\mathbb EM_h=\mathbb EZ_h^2,&
H_h&=\mathbb ER_h^2,\\
U_h&=3r_hC_h-\mathbb EZ_h^3,&
K_h&=3C_h^2-\mathbb EZ_h^4,\\
L_h&=\operatorname{Cov}(M_h,R_h),&
V_h&=\operatorname{Var}(M_h).
\end{aligned}
\tag{T21}
\]

Here \(U_h\) is a mixed third-moment deficit; it is not \(U_M\) from (T18). Define, from the preceding depth,

\[
D_h=vH_h-t^2r_h^2
=\operatorname{Var}(zR_h)\ge0.
\tag{T22}
\]

At depth zero,
\[
r_0=C_0=H_0=1,\qquad U_0=K_0=2,\qquad L_0=V_0=0.
\]

Writing an unprimed variable for depth \(h\) and a primed variable for depth \(h+1\), the exact recursion is

\[
\boxed{
\begin{aligned}
r'&=btr,\\
C'&=bC+b(b-1)t^2r^2,\\
H'&=bvH+b(b-1)t^2r^2,\\
U'&=btU+2b(b^2-1)t^3r^3,\\
K'&=bK+4b(b-1)t^2rU
 +2b(b-1)(b^2+b-3)t^4r^4,\\
L'&=btL+2b(b-1)trD,\\
V'&=bV+4b(b-1)t^2rL
 +4b(b-1)^2t^2r^2D+2b(b-1)D^2.
\end{aligned}}
\tag{T23}
\]

For completeness, the two centered allocation recurrences follow directly without subtracting large fourth moments. Put \(B_i=z_iR_h^{(i)}\) for the \(b\) independent child branches. Then

\[
R'=\sum_iB_i,\qquad
M'=\sum_iM_h^{(i)}+2\sum_{i<j}B_iB_j,\quad
\mathbb EB_i=tr,\quad \operatorname{Var}(B_i)=D.
\]

Also \(\operatorname{Cov}(M_h^{(i)},B_i)=tL\). The covariance with \(R'\) gives the stated formula for \(L'\). For the variance, the \(M_i\) terms give \(bV\), their covariance with the pair sum gives \(4b(b-1)t^2rL\), and

\[
\operatorname{Var}\left(\sum_{i<j}B_iB_j\right)
=\frac{b(b-1)}2D^2+b(b-1)^2t^2r^2D.
\]

This proves the last equation of (T23).

For the spin recurrences, the \(b\) branch sums are independent variables \(\theta_i Z_h^{(i)}\), whose first four raw moments are \(tr,C,t\mathbb EZ_h^3,\mathbb EZ_h^4\). Expanding the cube and fourth power of their sum and inserting the definitions in (T21) gives the \(U'\) and \(K'\) equations. In the fourth power, the partitions \(4\), \(3+1\), \(2+2\), \(2+1+1\), and \(1+1+1+1\) carry coefficients
\(b\), \(4b(b-1)\), \(3b(b-1)\), \(6b(b-1)(b-2)\), and \(b(b-1)(b-2)(b-3)\), respectively. Their substitution gives precisely the coefficient \(2b(b-1)(b^2+b-3)\).

All terms in the \(K,L,V\) recurrences are nonnegative at these initial values. The normalizations remain

\[
\boxed{
\delta_h=\frac{K_h}{2C_h^2},\qquad
\operatorname{Var}(m_h)=\frac{V_h}{C_h^2},\qquad
\frac{\operatorname{Var}(f_h)}{\delta_h}
=1+\frac{4V_h}{K_h}.
}
\tag{T24}
\]

## 5. An exact finite failure of the proposed 7/3 bound

Set \(b=2\) and \(t=3/5\), so \(J=\log2\), \(p=17/25\), and \(v=9/17\). The binary special case of (T23) is

\[
\begin{aligned}
r'&=2tr,& C'&=2C+2t^2r^2,& H'&=2vH+2t^2r^2,\\
U'&=2tU+12t^3r^3,&
K'&=2K+8t^2rU+12t^4r^4,\\
L'&=2tL+4trD,&
V'&=2V+8t^2rL+8t^2r^2D+4D^2 .
\end{aligned}
\tag{T25}
\]

With the rational initial conditions above, every entry is rational. At depth six,

\[
K_6=\frac{155461279842284367872}{59604644775390625},
\]

\[
V_6=\frac{30349664506920941671158081909467136}
          {34726991488323271274566650390625}.
\]

The claimed inequality \(\operatorname{Var}(f)\le(7/3)\delta\) is equivalent, by (T24), to \(3V\le K\). But

\[
\boxed{
3V_6-K_6
=\frac{473794856449160295915577417762816}
       {34726991488323271274566650390625}>0.
}
\tag{T26}
\]

This proves (T1) using integer arithmetic. It also disproves the equivalent general comparison
\(\operatorname{Var}(m)\le(2/3)\delta\). The mean conditional plus-color fourth deficit satisfies, by the source theorem,

\[
\mathbb E\!\left[3\mathbb E(P^2\mid q)^2-\mathbb E(P^4\mid q)\right]
=C^2\delta+\frac32C^2\operatorname{Var}(m).
\]

Since the original fourth deficit is \(K=2C^2\delta\), (T26) also disproves the proposed universal bound of this mean conditional deficit by \(K\). The conditional color coupling is \(2J\); ordinary source deletion at the original coupling \(J\) does not imply that comparison.

## 6. Fixed-parameter depth asymptotic

Write

\[
\lambda=bt,\qquad \alpha=bt^2,\qquad \gamma=b^3t^4=\frac{\lambda^4}{b}.
\]

These three combinations describe different recurrences. \(\lambda\) controls the root-to-leaf response \(r_h\); \(\alpha\) controls \(C_h/b^h\); and \(\gamma\) compares the forcing scale \(r_h^4\) with the homogeneous factor \(b\) in the \(K,V\) recurrences. The term “threshold” below refers to this moment-growth comparison, not a claim about a thermodynamic phase boundary of the target model.

Assume

\[
b^{-3/4}<t<b^{-1/2},
\quad\text{so}\quad \gamma>1,\ \lambda>1,\ \alpha<1.
\tag{T27}
\]

The following limit calculation also computes \(V_h/K_h\) for \(\gamma>1\) without \(\alpha<1\); the latter condition is used here to conclude \(\delta_h\to0\).

The first two equations of (T23) give exactly

\[
r_h=\lambda^h,\qquad
\frac{C_h}{b^h}
=1+(b-1)t^2\sum_{j=0}^{h-1}\alpha^j
\longrightarrow c:=\frac{1-t^2}{1-bt^2}.
\tag{T28}
\]

Dividing the \(H,U,L\) recurrences by \(r_h^2,r_h^3,r_h^3\), respectively, gives scalar affine recurrences with contraction factors \(1/(bp)\), \(1/\lambda^2\), and \(1/\lambda^2\). Thus

\[
\frac{H_h}{r_h^2}\longrightarrow
\frac{p(b-1)}{bp-1},\qquad
\frac{D_h}{r_h^2}\longrightarrow
d_*:=\frac{bt^2(1-p)}{bp-1},
\tag{T29}
\]

\[
\frac{U_h}{r_h^3}\longrightarrow
u_*:=\frac{2(b^2-1)t^2}{\lambda^2-1},
\qquad
\frac{L_h}{r_h^3}\longrightarrow
\ell_*:=\frac{2(b-1)d_*}{\lambda^2-1}.
\tag{T30}
\]

For \(b\ge2,t>0\), \(bp>1\), so the first contraction is valid. Inserting these limits in the \(K,V\) equations and dividing by \(r_{h+1}^4\) gives a contraction factor \(b/\lambda^4=1/\gamma<1\). Therefore

\[
\begin{aligned}
\frac{K_h}{r_h^4}&\longrightarrow
k_*:=\frac{N_K}{\lambda^4-b},\\
\frac{V_h}{r_h^4}&\longrightarrow
v_*:=\frac{N_V}{\lambda^4-b},
\end{aligned}
\tag{T31}
\]

where

\[
\begin{aligned}
N_K&=4b(b-1)t^2u_*
+2b(b-1)(b^2+b-3)t^4,\\
N_V&=4b(b-1)t^2\ell_*
+4b(b-1)^2t^2d_*+2b(b-1)d_*^2 .
\end{aligned}
\tag{T32}
\]

All these limiting constants are positive. Combining (T24), (T28), and (T31),

\[
\boxed{
\delta_h\sim\frac{k_*}{2c^2}\alpha^{2h}\longrightarrow0,\qquad
\frac{\operatorname{Var}(f_h)}{\delta_h}
\longrightarrow1+\frac{4N_V}{N_K}.
}
\tag{T33}
\]

At \(b=2,t=3/5\),

\[
d_*=\frac{16}{25},\quad
u_*=\frac{54}{11},\quad
\ell_*=\frac{32}{11},\quad
N_K=\frac{107892}{6875},\quad
N_V=\frac{81536}{6875}.
\]

Equation (T33) gives exactly

\[
1+\frac{4N_V}{N_K}
=1+\frac{81536}{26973}
=\frac{108509}{26973},
\]

which proves (T2). Here \(\alpha=18/25\) and \(\gamma=648/625\). Since \(\gamma\) is close to one, convergence in depth is slow. For orientation, the recursion gives ratios approximately \(2.64924,3.64453,4.02287425\) at depths \(8,24,384\), respectively. These decimals illustrate the proved formula; they do not replace its rational and asymptotic proof.

For a binary tree, (T32) simplifies with \(s=t^2\) to

\[
\boxed{
1+\frac{4N_V}{N_K}
=1+\frac{4(1-s)(4s^2+7s-1)}
          {3s^2(4s+3)},\qquad 8t^4>1.
}
\tag{T34}
\]

The common factor \(\lambda^4-b\) in (T31) cancels in the ratio. Consequently the fixed-parameter formula (T34) has a finite limit as \(t\) decreases to \(2^{-3/4}\) from above. This calculation alone is not a statement about arbitrary coupled limits \(t=t_h\), nor about the subthreshold regime.

### A bound uniform in depth near the moment threshold

There is a direct bound that also rules out an unbounded finite-depth peak when the coupling is allowed to approach the moment threshold with \(h\). Fix \(b\ge2\) and assume only \(bt>1\). The normalized \(H\) recurrence starts at one, below its fixed point in (T29). The normalized \(U\) recurrence starts at two, below \(u_*\), because
\[
u_*-2=\frac{2(1-t^2)}{b^2t^2-1}>0.
\]
The nonnegative normalized \(L\) recurrence starts at zero and is driven by \(D_h/r_h^2\le d_*\). Therefore, at every depth,
\[
0\le\frac{D_h}{r_h^2}\le d_*,
\qquad
0\le\frac{L_h}{r_h^3}\le\ell_*,
\qquad
\frac{U_h}{r_h^3}\ge2.
\tag{T35}
\]

Consequently the forcing term in the \(V\) equation is at most \(N_Vr_h^4\), while that in the \(K\) equation is at least
\[
\underline N_K r_h^4,\qquad
\underline N_K=
8b(b-1)t^2+2b(b-1)(b^2+b-3)t^4>0 .
\]
The two equations have the same homogeneous factor \(b\). Starting with \(V_0=0,K_0=2\), induction gives
\[
\boxed{
V_h\le\frac{N_V}{\underline N_K}K_h,\qquad
\frac{\operatorname{Var}(f_h)}{\delta_h}
\le1+\frac{4N_V}{\underline N_K}
\quad\text{for every }h.
}
\tag{T36}
\]

This coefficient is continuous on \(1/b<t<1\), and hence bounded on every compact subinterval. The point \(t=b^{-3/4}\) lies strictly inside this interval. Thus the ratio cannot diverge along any sequence \(h\to\infty\), \(t_h\to b^{-3/4}\) within the stated regular-tree leaf-source family. No order-of-limits assumption is needed for this local boundedness result. The estimate is deliberately coarse and does not claim a sharp constant for all depths.

## 7. Verification, provenance, and next boundary

The computation is fully reproducible within this unit:

- [tree-even-mode-probe.py](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/tree-even-mode-probe.py) and its [output](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/tree-even-mode-probe.json) derive the generic moments through (T18)–(T20). Three small actual graphs—a weighted path, a six-arm star, and a binary fork—were checked by exact enumeration of the original spins and their independent replica. Their path formulas (T14), generic recursion, source variance, and fourth deficit all agree exactly.
- [tree-even-mode-exact.py](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/tree-even-mode-exact.py) and its [output](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/tree-even-mode-exact.json) compare all seven centered quantities in (T23) with the generic recursion in exact rational arithmetic. The comparisons cover the binary family through depth eight and additional branch numbers three and five. They verify the exact fraction in (T26), the first crossing within the stated binary family, and the rational limiting constant.
- The large-depth Decimal evaluations use 100-digit arithmetic and centered recurrences. They are not interval-arithmetic certificates. Theorems (T14), (T23), (T26), and (T33) rely on the algebraic proofs and rational certificates.
- The earlier 294-case Decimal table in the exploratory probe output is retained as discovery provenance. The decisive follow-up is targeted at the single coupling and source family in (T1)–(T2); no broad scan is used as evidence for a universal statement.

The formulas in this note were derived from the finite-tree spin law, rather than imported from another unit. Their only source-theorem input is the explicitly normalized relation (T8), whose finite proof and critical extension are in the frozen [query-bridge.md](../../../../allocation-variance/mp/author/sources/query-bridge.md). The [free-chain calibration](../../postfreeze-author-tree-intake/physical-even-mode-calibration.md) provides an independently derived comparison family. The abstract product-block construction in [soft-source-information-boundary.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/soft-source-information-boundary.md) remains a separate obstruction outside the physical pair-Ising cone.

**Failure record.** A universal upper coefficient \(7/3\), suggested by the sharp long-chain calibration, fails even for a bounded-degree actual tree and a nonnegative source. The failure is not caused by a change of allocation law or pair normalization. A pointwise common-path comparison also fails, but is weaker evidence: it discards the compensating same-source endpoint sum.

**Remaining bridge.** For a physically relevant family of sources, the exact tree comparison asks whether the averaged exponential common-edge moment can be bounded by its connector moment with a controlled constant. This note has not proved any universal finite upper constant, and has not disproved all such constants. A lattice-specific statement would require geometric input that rules out or quantifies the leaf-source and branching effects exhibited here. The original critical three-dimensional target remains open.

