# Unbounded retained cover growth

Date: 2026-10-07. The peer retained-cover calculation disproves a termwise fusion bound with coefficient two. The argument below strengthens that obstruction: **no finite universal coefficient works**, even on connected trees of maximum degree three with one fixed positive edge coupling, strictly positive source weights, and arbitrarily small original fourth defect.

**Theorem.** For every finite \(C>0\) and \(\eta>0\), there exist a finite connected tree \(H\), a strictly positive source \(w\) on every vertex, and a connected induced set \(U\subset H\), such that every vertex has degree at most three, every edge has coupling \(K=\operatorname{atanh}(1/2)\), and

\[
\boxed{\delta_w<\eta,\qquad
\Lambda_U(H)>C B_{4,w}(U).}
\tag{1}
\]

The quantities in (1) use the original full integer currents and retain all ambient partition ratios. The construction does not refute the source-averaged global comparison and supplies no lower bound for the fourth defect of the original critical cubic model.

## Finite definition

Work in a finite free zero-field Ising ferromagnet. The source coefficients specify an observed magnetization in this unchanged zero-field law. For a nonzero source \(w\ge0\), set

\[
M_w=\sum_xw_x\sigma_x,\qquad
V=E_HM_w^2>0,\qquad
D=3V^2-E_HM_w^4,\qquad
\delta_w=\frac{D}{2V^2}.
\tag{2}
\]

Source coefficients are restricted without retuning on every induced graph. For an induced vertex set \(A\), put

\[
\omega_A(n)=\prod_{e\in E(A)}\frac{K_e^{n_e}}{n_e!},\qquad
Z_0(A)=\sum_{\partial n=\varnothing}\omega_A(n),\qquad
W(A)=Z_0(A)^2,\qquad W(\varnothing)=1.
\tag{3}
\]

Thus \(Z_0(A)=2^{-|A|}Z_{\mathrm{spin}}(A)\); all hyperbolic edge factors remain in the current partition. Define the intrinsic activities

\[
\begin{aligned}
B_{2,w}(A)
&=\sum_{a,b\in A}w_aw_b
\sum_{\substack{\partial n_1=\{a\}\triangle\{b\}\\
                 \partial n_2=\varnothing}}
\omega_A(n_1)\omega_A(n_2)
\mathbf1\{\operatorname{supp}(n_1+n_2)\text{ is connected and spans }A\},\\
B_{4,w}(A)
&=\sum_{a,b,c,d\in A}w_aw_bw_cw_d
\sum_{\substack{\partial n_1=\{a\}\triangle\{b\}\\
                 \partial n_2=\{c\}\triangle\{d\}}}
\omega_A(n_1)\omega_A(n_2)
\mathbf1\{\operatorname{supp}(n_1+n_2)\text{ is connected and spans }A\}.
\end{aligned}
\tag{4}
\]

All source marks are ordered. Repeated marks cancel in the parity boundary but remain marked vertices; a singleton is connected. Set both activities to zero on the empty set. These are the activities of [annealed defect deletion](annealed-defect-deletion.md), equations (3)–(6). In particular, \(B_4\) uses two currents, not four.

The full component law \(Q_{w,H}\) first chooses ordered marks \(a,b\) with probability \(w_aw_bG_H(a,b)/V\), then draws a sourced current and an independent vacuum current, and records the complete positive-support component of the marked \(a\). Complete-component factorization gives

\[
Q_{w,H}(C=A)=\frac{B_{2,w}(A)W(H\setminus A)}{VW(H)}.
\tag{5}
\]

The retained cover quantity of the [peer note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/retained-cover-fusion-obstruction.md) is

\[
\Lambda_U(H)=
\sum_{\substack{S,T\subseteq U\\S\cup T=U\\S\cap T\ne\varnothing}}
B_{2,w}(S)B_{2,w}(T)
\frac{W(H\setminus S)W(H\setminus T)}
     {W(H)W(H\setminus U)}.
\tag{6}
\]

The covers are ordered. No ambient factor in (6) will be bounded or discarded. For brevity write \(B_2,B_4\) when the source is fixed.

## Binary tree

Let \(T_h\) be the complete rooted binary tree of height \(h\), with \(T_0\) a singleton. Give every edge coupling \(K=\operatorname{atanh}(1/2)\), and initially put unit source only at its root \(o\). Write

\[
t=\tanh K=\frac12,\qquad
\alpha=\sinh^2K=\frac13,\qquad
c=\cosh^2K=\frac43,\qquad
q=\frac{\alpha}{c}=t^2=\frac14.
\tag{7}
\]

Every empty-source current on a tree has even count on every edge, by parity across the edge cut. These counts have independent product weights. For two such currents, the edge weight for both counts zero is one, while the total weight for positive union support is \(\cosh^2K-1=\alpha\). This sums every integer multiplicity.

Consequently \(W(A)=c^{|E(A)|}\) on every induced forest. For a connected induced set \(S\) containing the root, the root-only source gives \(B_2(S)=B_4(S)=\alpha^{|E(S)|}\). Both activities vanish otherwise. Formula (5), with \(V=1\), therefore gives exactly

\[
Q(C=S)=q^{|E(S)|}(1-q)^{|\partial_E S|}.
\tag{8}
\]

Thus the marked component is the root cluster of independent bond percolation with parameter \(q\). The induced complement may contain edges; its partition factors are precisely what produces the boundary factor in (8).

For one such component \(C\) and two independent copies \(C_1,C_2\), define

\[
b_h=P(C=T_h),\qquad a_h=P(C_1\cup C_2=T_h).
\]

Both copies contain the root, so all their covers intersect. Equations (5)–(6) yield

\[
B_4(T_h)=W(T_h)b_h,\qquad
\Lambda_{T_h}(T_h)=W(T_h)a_h.
\tag{9}
\]

To cover one child subtree, either both copies use its root edge, with probability \(q^2\), and their two child clusters cover the subtree; or exactly one copy uses that edge, with probability \(2q(1-q)\), and its single cluster covers the subtree. The two child branches are independent. Hence

\[
a_0=b_0=1,\qquad
a_h=[q^2a_{h-1}+2q(1-q)b_{h-1}]^2,\qquad
b_h=(qb_{h-1})^2.
\tag{10}
\]

In particular \(b_h=q^{2^{h+1}-2}>0\). The exact retained ratio \(r_h=a_h/b_h\) satisfies

\[
\boxed{
r_0=1,\qquad
r_h=\left(\frac{r_{h-1}}4+\frac32\right)^2,\qquad
r_h-r_{h-1}
=\frac{(r_{h-1}-2)^2+32}{16}\ge2.
}
\tag{11}
\]

Thus \(r_h\ge1+2h\to\infty\). At height one, \(r_1=49/16\), recovering the peer's three-vertex example. The recursion, rather than a change to the component law, produces unbounded retained growth.

## Connected construction

Take \(m\) disjoint copies of \(T_h\), with roots \(o_1,\ldots,o_m\), and a backbone path with distinct vertices \(b_1,\ldots,b_m\). Join each \(o_i\) to \(b_i\) by a stem of \(L\ge1\) edges, with all stem interiors mutually disjoint. Every edge, including backbone and stem edges, keeps the same coupling \(K\). The resulting graph \(H\) is a connected tree of maximum degree three: a copy root has at most two child edges and one stem edge, and an internal backbone vertex has two backbone edges and one stem edge.

Initially put unit source at every \(o_i\) and zero elsewhere. Fix one complete copy \(U=T_h\), with root \(o_i\), and put \(X=H\setminus U\). Its unique boundary edge touches \(o_i\). Every nonzero cover term in (6) has \(o_i\in S\cap T\). Therefore

\[
\begin{aligned}
W(H\setminus S)&=W(U\setminus S)W(X),\\
W(H\setminus T)&=W(U\setminus T)W(X),\\
W(H)&=cW(U)W(X),\qquad W(H\setminus U)=W(X).
\end{aligned}
\tag{12}
\]

The internal activities retain only the original source at this copy's root. Substitution into (6) gives the exact one-edge attachment cost

\[
\boxed{
\Lambda_U(H)=c^{-1}\Lambda_{T_h}(T_h),\qquad
B_{4,w}(U)=B_4(T_h),\qquad
\frac{\Lambda_U(H)}{B_{4,w}(U)}=(1-q)r_h=\frac34r_h.
}
\tag{13}
\]

This ratio is independent of the stem length and of the exterior size. The global source and its original variance have not been replaced by a single-copy source law; (13) is the exact evaluation of their local activities and ambient factors.

The same construction makes the original defect small. In a free zero-field tree, choose one fair root spin and independent edge bond signs of mean \(t\); multiplying along paths gives the exact Ising spin law. Thus

\[
\sigma_{o_i}=\sigma_{b_i}\xi_i,\qquad E\xi_i=t^L,
\]

where the stem products \(\xi_i\) are mutually independent and independent of the backbone spins. For every nonempty subset \(I\subseteq\{1,\ldots,m\}\),

\[
E\prod_{i\in I}\sigma_{o_i}
=t^{L|I|}E\prod_{i\in I}\sigma_{b_i}
\longrightarrow0\qquad(L\to\infty).
\tag{14}
\]

At fixed \(m,h\), these are all nonconstant spin-product moments of the finite root-spin vector. Its joint law therefore tends to that of \(m\) independent fair signs. With the unchanged source observable \(M_w=\sum_{i=1}^m\sigma_{o_i}\), this proves

\[
V\longrightarrow m,\qquad
E M_w^4\longrightarrow3m^2-2m,\qquad
D\longrightarrow2m,\qquad
\delta_w\longrightarrow\frac1m.
\tag{15}
\]

No coupling is sent to zero; the length of each stem increases while its edge coupling remains fixed.

## Positive source

Given \(C,\eta>0\), first choose \(h\) with \(3r_h/4>C\). Next choose an integer \(m>1/\eta\), and then choose a sufficiently large finite \(L\) so that (15) gives \(\delta_w<\eta\). Equation (13) already gives \(\Lambda_U(H)-CB_{4,w}(U)>0\) on this same finite connected graph.

Now retain source weight one at every copy root and give every other vertex weight \(\varepsilon>0\). At fixed graph and coupling, \(B_{2,w}(S)\) is a quadratic polynomial in the source weights, \(B_{4,w}(S)\) is quartic, and \(\Lambda_U(H)\) is quartic with fixed positive partition denominators. The moments in (2) are polynomial in the weights and \(V\) stays positive. Consequently both strict inequalities persist for every sufficiently small positive \(\varepsilon\). The source is then strictly positive everywhere, while \(U\), all degrees, and every coupling remain unchanged. This proves (1).

The perturbation is chosen after the finite graph. There is no uniform lower bound on its source weights and no fixed smooth source profile. A common positive rescaling of all coefficients changes neither \(\delta_w\) nor \(\Lambda_U(H)/B_{4,w}(U)\), so variance normalization does not remove the obstruction.

## Scope and provenance

For two independent original \(Q_{w,H}\) components, let \(A_w=P(C_1\cap C_2\ne\varnothing)\). Complete-component grouping and the positive quartic activity identity give

\[
\sum_{U\ne\varnothing}W(H\setminus U)
[\Lambda_U(H)-2B_{4,w}(U)]
=W(H)V^2(A_w-2\delta_w).
\tag{16}
\]

Large positive individual terms do not determine the sign of this sum. Indeed, the established [same-source forest theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md), equation (18), gives \(\delta_w\le A_w\le(1+t)\delta_w=3\delta_w/2\) on every tree used here, including after the positive-source perturbation. The global factor-two comparison is therefore respected. The new theorem excludes every universal constant in a termwise retained-cover argument; it does not exclude a proof using compensation between unions or another grouping.

These are actual finite Ising models, but their tree geometry is not the full cubic lattice geometry. The coupling \(\operatorname{atanh}(1/2)\) is not asserted to be the original cubic critical coupling, and the sources are not its prescribed fixed-profile scaling sequence. No cubic-lattice embedding, marked-plane clearing estimate, positive critical fourth-defect amplitude, or conformal-limit conclusion is claimed.

The complete peer proof [retained cover-fusion obstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/retained-cover-fusion-obstruction.md) and its [independent review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-retained-cover-fusion-obstruction.md) were read at commit `ba9afde9f5d20f2fc6641e636dccfa7d51f17833`, with respective blobs `8d7c0c6b41ec8d0a08c1d3b97da634e4a5380f78` and `f7d4c485896d07baca0f765ebca48355004e25b8`. They supply the retained definition and the height-one example, including its global compensation. The intrinsic activities and quartic factorization are those of the own-unit annealed deletion note cited above. The predecessor source-transfer note has blob `edbc0fe9b40466c788cbda2c66021c358ae8aa7a` at the same pin.

The new deductions are the unbounded binary recursion and the connected, homogeneous-coupling construction with arbitrarily small defect and strictly positive source. The edge sums, attachment factors, and stem limit were reconstructed separately before this manuscript. No numerical enumeration, current cutoff, parameter sweep, or peer-file edit was used.
