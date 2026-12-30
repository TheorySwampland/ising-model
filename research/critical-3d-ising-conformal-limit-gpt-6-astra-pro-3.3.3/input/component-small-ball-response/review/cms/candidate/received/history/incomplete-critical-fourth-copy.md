# Critical fourth-amplitude attempt: the exact remaining loop compensation

Scratch continuation checkpoint, 2026-10-07. Investigator: current-mixing,
unit Ising 3.3.3. This record is not a new published mathematical batch.
It modifies no repository manuscript, index, or peer unit.

**Outcome.** This attempt did not establish an actual critical macroscopic
fourth-amplitude lower bound. The source-averaged augmented collision
second moment, the induced-partition compensation identity, the
same-source forest comparison, and the pinned-GHS positive decomposition
are all already established in the sources below. They are explicitly
credited and are not re-entered as new results. What follows records the
original normalization, independently checked deductions, two invalid
intermediate comparisons with finite counterexamples, and the exact
unproved loop estimate needed to continue this particular route.

The fixed-polynomial boundary collision estimate in §7 is a
two-dimensional adaptation of the existing cross-pairing budget. Its role
here is to exclude a particular attempt to extract a macroscopic cubic
signal from repeated or microscopically close plane spins. It is not a
new positivity mechanism.

## 1. Sources actually read and proof scope

The principal finite identities were read in full, and recalculated
without relying on their historical review labels:

| Source | Pinned commit and Git blob | Scope used |
| --- | --- | --- |
| [Original unit, source-averaged-current-transfer.md](https://github.com/TheorySwampland/ising-model/blob/ba9afde9f5d20f2fc6641e636dccfa7d51f17833/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md) | Commit ba9afde9f5d20f2fc6641e636dccfa7d51f17833; blob edbc0fe9b40466c788cbda2c66021c358ae8aa7a | §§1–5: complete augmented-component law, exact compensation, endpoint obstruction, full forest proof, and its explicitly unproved extension to loops |
| [Original unit, pinned-ghs-macroscopic-defect.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/pinned-ghs-macroscopic-defect.md) | Commit f245ef496b4de1c8fba44871c6b1f1f2afa9163c; blob 1f87808f431124106d803016a70bf63693fd09af | §1 read directly: conditional third cumulant, anchored lower bound, exact positive decomposition and fixed-source volume passage. Its later macroscopic source theorem is not a proof dependency of this record. |
| [Original unit, magnetic-saturation-mesoscopic-defect.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-saturation-mesoscopic-defect.md) | Same commit; blob b84f5e26273e79c259537f97cc5d2a623e756882 | Full note read; §4 contains the original-normalization cross-pairing collision budget. Its decaying critical lower certificate is not an order-one lower bound. |
| [3.3.4, schwinger-measure.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/schwinger-measure.md) | Same commit; blob e854a54698f3607080dd9816aad6651ba0316af8 | Full note read, including its correction; §§1 and 4 supply repeated-label fourth domination and the prior three-dimensional near-collision argument. No withdrawn higher-order inequality is used. |
| [Unit 2, retained-cover-growth.md](https://github.com/TheorySwampland/ising-model/blob/8f1c8991fef2bbb57c8de0a54c35ba5771723568/research/critical-3d-ising-conformal-limit-2/msg/retained-cover-growth.md) | Commit 8f1c8991fef2bbb57c8de0a54c35ba5771723568; blob cd477d2c2d086f8e88d25ea2d458739b6aa86c3b | Full finite counterexample proof: universal term-by-term retained-cover domination fails even on fixed-coupling degree-three trees with positive sources. It does not refute the complete forest comparison. |

The source-averaged current-transfer bytes read have SHA256
8eb5d5cb1df4ed449dda2c0c931a46aa248c3caed370317ec5019669bf97ed01.
The three f245 source copies have, respectively, SHA256
bf8bcd594abf6a1079e51d0e37852cc05ebc061bac2bddb85176ea47d59d6d0e,
7f07ee3fa2f673d55131cef6403727d5c8abd08896ee7dec202ce9addb729059,
and 95cee133200b94144f81af479ed730d98b058ab54bdb28875ff30b4ca19660f7.
Their scratch copies reproduce the listed Git blobs exactly.

Primary checks made during this attempt:

* [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
  (3.11) and Proposition A.3, (A.10)–(A.11): the four-point current
  identity and the marked one-hit/two-hit bounds used below. Only the
  corresponding finite identities are used.
* [Lebowitz, GHS and other Inequalities](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf),
  printed pp. 87–91, especially (1.8): third cumulants are nonpositive
  for finite ferromagnetic pair interactions in nonnegative fields.
  Pinning one spin and the repeated-label cases are derived below.
* [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
  Corollary 1.3: covariance with arbitrary imposed fields is bounded
  entrywise by the zero-field covariance of the same remaining graph.
  In §6 it is only applied after multiplying by nonnegative source
  weights.

Own frozen sources are used only within their stated premises:
linear-plane-projection.md, SHA256
c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40,
defines (P), (R) and the same-sequence linear regression problem;
the cubic-boundary-extension candidate, SHA256
b96713be0e45da589c5d38b2f51200ea038cb0973ddab1131c8a654447c8e0b0,
contains the conditional fixed-cubic detector; and the Gaussian
heat/scale candidate, SHA256
0a35de9a775f82b0d69c17b06f8696eb43f2ca8d38139686d81724ab1e4309b7,
contains the original Gaussian radial identity. This record neither
changes nor independently re-approves those complete manuscripts.

## 2. Exact original source law

Start in a finite free zero-field ferromagnetic graph \(H\), with finite
couplings \(K_e\ge0\). Denote its vertex set by \(V(H)\), its covariance
by \(G_H\), and a fixed nonnegative, nonzero source by \(w\). Define

\[
 M_w=\sum_xw_x\sigma_x,\qquad
 F_x=\sum_yG_H(x,y)w_y,\qquad
 V_w=\sum_xw_xF_x,\qquad
 D_w=-\kappa_4(M_w),\qquad
 \delta_w=\frac{D_w}{2V_w^2}.
 \tag{LCN1}
\]

The probability measure \(Q_{H,w}\) first draws an **ordered** pair
\((a,b)\) with mass \(w_aw_bG_H(a,b)/V_w\). It then draws the independent
currents \(\mu_H^{\{a\}\triangle\{b\}}\otimes\mu_H^\varnothing\) and retains
the complete vertex component \(C\) of the marked vertex \(a\) in their
total support. When \(a=b\), the source parity cancels, but the marked
vertex remains. Integer multiplicities have not been truncated.

Two independent samples from \(Q_{H,w}\) use four currents, including
two vacuum currents. Put

\[
 A_{H,w}=Q_{H,w}^{\otimes2}(C_1\cap C_2\ne\varnothing).
 \tag{LCN2}
\]

In contrast, \(\delta_w\) is the same ordered-pair average of the
connection probability in the union of the **two sourced currents**
from the ordinary fourth switching identity. It is not defined by
intersecting two independently augmented components.

For the intended Gaussian source, there is no magnetic retuning:

\[
 w_N(x)=e^{-|x|_2^2/(2N^2)},\qquad N\ge1\text{ real}.
 \tag{LCN3}
\]

In a finite outer box \(H_L=[-L,L]^3\cap\mathbb Z^3\), restrict exactly
this source to the box. Its moments converge, for each fixed real \(N\),
to those of the prescribed infinite critical free state. Indeed the
source is in \(\ell^1\), so finite-support approximation and local
free-volume convergence suffice. We take \(L\to\infty\) first.

All induced-subset partition calculations below remain finite-box
identities. No infinite subset sum involving the partition ratio is
asserted, and no finite box of size proportional to \(N\) is silently
substituted for this ordered outer-volume limit.

## 3. The collision moment calculation and its actual scope

For the augmented marked component, the one-hit and two-hit identities
give, after the original ordered-source average,

\[
 \rho_z:=Q_{H,w}(z\in C)=\frac{F_z^2}{V_w},\qquad
 Q_{H,w}(z,v\in C)\le
       \frac{2F_zF_vG_H(z,v)}{V_w}.
 \tag{LCN4}
\]

The second bound follows by summing the two orders in (A.11). When
\(z=v\), its right side is twice the one-hit probability and still
dominates it. Repeated endpoint marks are retained throughout.

Let \(\Lambda_N=[-N,N]^3\cap\mathbb Z^3\) and
\(I_N=|C_1\cap C_2\cap\Lambda_N|\). Independence of the two complete
augmented components gives the finite, exact first moment and the
second-moment upper bound

\[
 E I_N=\frac{\sum_{z\in\Lambda_N}F_z^4}{V_w^2},\qquad
 E I_N^2\le
 \frac4{V_w^2}
 \sum_{z,v\in\Lambda_N}F_z^2F_v^2G_H(z,v)^2.
 \tag{LCN5}
\]

These are the existing source-averaged collision estimates, not a new
source-transfer theorem.

For the scaling audit assume, explicitly, \(p=2\Delta\in(1,3/2]\),

\[
 G(x)\le C(1+|x|_\infty)^{-p},\qquad
 c^2a^{-p}G(x)\longrightarrow |ax|_2^{-p}
 \quad\text{locally uniformly off zero},
 \tag{LCN6}
\]

with the second limit restricted to one specified real-mesh sequence
\(a\downarrow0\), and \(N=1/a\). These are (P)+(R), not established
premises of the original problem.

For \(g(u)=e^{-|u|^2/2}\), define
\[
 \mathcal F(u)=\int_{\mathbb R^3}g(v)|u-v|^{-p}\,dv,\qquad
 v_p=\int_{\mathbb R^3}g(u)\mathcal F(u)\,du.
\]
Singularity truncation using \(p<3\), Gaussian tail truncation, and
LCN6 give
\[
 F_N(z)=c^{-2}N^{3-p}\bigl(\mathcal F(z/N)+o(1)\bigr)
 \quad\text{uniformly on fixed scaled compact sets},\qquad
 V_N=c^{-2}N^{6-p}\bigl(v_p+o(1)\bigr).
 \tag{LCN7}
\]
The uniform upper bound \(F_N(z)\le C N^{3-p}\) follows already from
(P). On \(\Lambda_N\), (R) supplies a positive lower constant.

For each fixed \(N\), finite-box \(F_{H_L,N}\) and \(V_{H_L,N}\)
converge to these infinite-state quantities. The finite-box
covariances obey \(G_{H_L}\le G\) by GKS. Thus, for all sufficiently
large outer boxes depending on \(N\), LCN5 implies
\[
\begin{array}{ll}
 E I_N\asymp N^{3-2p},\quad
 E I_N^2\le C N^{6-4p},&
 1<p<3/2,\\[2mm]
 E I_N\asymp1,\quad E I_N^2\le C\log(2N),&
 p=3/2.
\end{array}
\tag{LCN8}
\]

For example,
\(\sum_{z,v\in\Lambda_N}G(z-v)^2\le C N^{6-2p}\)
when \(2p<3\), and is at most \(C N^3\log(2N)\) when \(2p=3\).
This proves the upper bounds after multiplication by
\(F_z^2F_v^2/V_N^2\le C N^{-2p}\).

Paley–Zygmund consequently gives
\[
 \liminf_{L\to\infty}A_{H_L,w_N}\ge c_p>0
 \quad(1<p<3/2),
 \tag{LCN9}
\]
along the specified \(N=1/a\) sequence, for large \(N\). At \(p=3/2\)
the displayed second moment proves only \(c/\log(2N)\).
No bound on \(\delta_N\) follows from LCN9 without an additional
transfer estimate. In particular, the two vacuum currents are not
removed by this second-moment argument.

## 4. The already known exact compensation and the missing inequality

For an induced set \(S\subset V(H)\), write
\[
 Z_0(S)=2^{-|S|}Z_{\mathrm{spin}}(S),\qquad
 W(S)=Z_0(S)^2.
\]
Let \(B_w(S)\) be the complete connected two-current activity with one
ordered \(w\)-weighted source pair and one empty source on \(S\).
For a singleton, \(B_w(\{x\})=w_x^2\).

Decomposing the complete marked component gives the existing finite
identities
\[
 W(S)V_w(S)=\sum_{\varnothing\ne T\subseteq S}
              B_w(T)W(S\setminus T),\qquad
 Q_{H,w}(C=S)=
       \frac{B_w(S)W(V(H)\setminus S)}{W(V(H))V_w}.
 \tag{LCN10}
\]
The sum in the first formula includes \(T=S\). All crossing current
values are zero, with weight one; both outside currents are sourceless.

For disjoint nonempty \(S,T\), set
\[
 R_H(S,T)=
 \frac{W(V(H))W(V(H)\setminus(S\cup T))}
 {W(V(H)\setminus S)W(V(H)\setminus T)}\ge1.
 \tag{LCN11}
\]
Log-supermodularity follows either from the GKS vertex-addition
expansion of \(E\cosh(\sum K\sigma)\), or from the ferromagnetic
induced-partition inequality. Substituting LCN10 into the exact
free-deletion identity yields
\[
\begin{split}
 \delta_w
 &=E_{Q_{H,w}}\!\left[1-\frac{V_w(V(H)\setminus C)}{V_w}\right],\\
 1-\delta_w
 &=\sum_{S\cap T=\varnothing}
  \frac{B_w(S)B_w(T)W(V(H)\setminus(S\cup T))}
       {V_w^2W(V(H))},\\
 \delta_w&=A_{H,w}-\mathcal C_{H,w},\qquad
 \mathcal C_{H,w}
 =E_{Q_{H,w}^{\otimes2}}
       [1_{\{C_1\cap C_2=\varnothing\}}(R_H(C_1,C_2)-1)].
\end{split}
\tag{LCN12}
\]
Here \(0\le\mathcal C_{H,w}\le A_{H,w}\). The two-sided component
sum is ordered; no factor \(1/2\) is inserted.

The following would be sufficient for the original Gaussian source
under \(1<p<3/2\):
\[
 \mathcal C_{H_L,w_N}\le (1-\eta) A_{H_L,w_N}+o_N(1)
 \quad\text{with some }\eta\in(0,1),
 \tag{LCN13}
\]
uniformly for sufficiently large outer boxes at each fixed large \(N\).
The error must tend to zero on the same source-scale sequence.
LCN9 and LCN12 would then give a positive lower limit of \(\delta_N\).
A convenient error-free form of this target is
\(\mathcal C_{H,w}\le C_0\delta_w\) with a scale-independent finite
\(C_0\), since it gives \(A_{H,w}\le(1+C_0)\delta_w\).

**LCN13 is unproved for the full cubic critical model.** A theorem for
every finite ferromagnetic graph is not required; a comparison with
the exact original \(w_N\), state, and ordered limit would suffice.
No estimate in this record rules out the cancellation
\(\mathcal C_{H_L,w_N}=A_{H_L,w_N}-o(1)\).

For completeness, a small exact consequence of LCN12 was checked.
If \(\delta_w<1\), normalize its disjoint-pair submeasure to a
probability measure \(\nu\). Its density relative to \(Q_{H,w}^{\otimes2}\)
is \(1_{\mathrm{disjoint}}R_H/(1-\delta_w)\), at least one on the
disjoint set. Hence
\[
 d_{\mathrm{TV}}(\nu,Q_{H,w}^{\otimes2})=A_{H,w},\qquad
 E_\nu[1-R_H^{-1}]
      =\frac{A_{H,w}-\delta_w}{1-\delta_w}.
 \tag{LCN14}
\]
This follows from an existing identity and is not being proposed as
a separate research batch. In particular, small \(\delta_w\) does
not imply independence of these two complete component records.

### Why pointwise partition bounds cannot substitute for LCN13

Even a fixed-coupling degree-three ladder rules out a uniform bound
on \(R_H(S,T)\). Let \(S\) and \(T\) be its two rows of \(m\) vertices,
with all horizontal and vertical couplings equal to a fixed \(K>0\).
They are connected induced sets partitioning \(H\), and there are
\(m\) cross edges. The independent zero-field row measures give
\[
 \frac{Z_0(H)}{Z_0(S)Z_0(T)}
 =(\cosh K)^m
 E_S E_T\prod_{i=1}^m(1+\tanh K\,\sigma_i\tau_i)
 \ge(\cosh K)^m.
 \tag{LCN15}
\]
Every term in the expansion is nonnegative by GKS; the empty term
is one. Consequently \(R_H(S,T)\ge(\cosh K)^{2m}\).
For strictly positive \(w\), both exact component events \(C=S\)
and \(C=T\) have positive probability, since a connected support
inside either row with all crossing currents zero has positive weight.

This rejects a pointwise constant bound on the partition interaction.
Those component events can be rare, so LCN15 does not disprove the
averaged estimate LCN13. A ladder free measure, even when \(K=\beta_c\),
is not a finite marginal of the prescribed full cubic critical state.
The peer retained-cover counterexample rules out a different
term-by-term fusion bound even on trees; its scope is similarly not
a counterexample to a globally compensated source average.

## 5. What the forest proof really uses, and why pinning has not replaced it

For a finite forest, write \(t_e=\tanh K_e\). Cutting an edge \(e=ij\)
gives the two nonnegative cavity potentials
\[
 a_e=\sum_{x\in V_i(e)}w_xG_{V_i(e)}(i,x),\qquad
 b_e=\sum_{x\in V_j(e)}w_xG_{V_j(e)}(j,x).
\]
The complete existing proof gives
\[
\begin{split}
 \mathcal C_{H,w}
 &=\frac2{V_w^2}\sum_e
       t_e^2(1-t_e^2)a_e^2b_e^2,\\
 D_w
 &=2\sum_iw_iF_i^3+
   2\sum_e t_e(1-t_e^2)(a_e^3b_e+a_eb_e^3).
\end{split}
\tag{LCN16}
\]
The second line is obtained by the exact tree cavity recursion
and its cubic Taylor coefficient. Since
\(a^3b+ab^3\ge2a^2b^2\), it proves
\[
 \delta_w\le A_{H,w}\le(1+t_{\max})\delta_w<2\delta_w.
 \tag{LCN17}
\]
The same nonnegative source appears on both ordered pairs, including
diagonal pairs. With prescribed distinct pairs on a homogeneous path,
the exact comparison is instead
\[
 p_{\mathrm{native}}=q^\ell,\qquad
 p_{\mathrm{aug}}=q^\ell[1+\ell(1-q)],\qquad q=\tanh^2 K,
 \tag{LCN18}
\]
whose ratio is unbounded. It does not refute LCN17.

On a general finite graph, pinning \(\sigma_i=+1\) produces the
vertex-deleted graph with nonnegative neighbor fields \(K_{ij}\).
Let \(\kappa_{3,i}^+\) refer to this pinned law. Zero-field spin flip
gives, for arbitrary labelled \(a,b,c\),
\[
 \kappa_{3,i}^+(\sigma_a,\sigma_b,\sigma_c)
 =\kappa_4(\sigma_i,\sigma_a,\sigma_b,\sigma_c)
          +2G_{ia}G_{ib}G_{ic}\le0.
 \tag{LCN19}
\]
For a repeated label, the third cumulant is
\(-2E\sigma_a\,\operatorname{Cov}(\sigma_a,\sigma_b)\le0\);
a pinned constant contributes zero. Thus all ordered terms in the
following sum are covered:
\[
 D_w=2\sum_iw_iF_i^3+\mathcal G_w,\qquad
 \mathcal G_w:=-\sum_iw_i\kappa_{3,i}^+(M_w,M_w,M_w)\ge0.
 \tag{LCN20}
\]
This is exactly the predecessor's pinned-GHS decomposition, not a
new loop theorem. On a forest, LCN16 proves the stronger relationship
\[
 \mathcal C_{H,w}\le
        t_{\max}\frac{\mathcal G_w}{2V_w^2}.
 \tag{LCN21}
\]
An analogous bound with a uniform constant on the right for the
original full-graph sources would imply LCN13. GHS alone gives the
sign of \(\mathcal G_w\), not this upper bound on the partition
compensation. The tree cavity recursion ceases to be an exact
independent-branch formula once cycles are present.

The attempt to replace that recursion by retaining only visibly
strict pinned cumulants also has the wrong scale. From the diagonal
terms in the positive expansion of
\(-\kappa_{3,i}^+(M_w,M_w,M_w)\),
\[
 \mathcal G_w\ge
 2\sum_i\sum_{j\ne i}w_iw_j^3G_{ij}(1-G_{ij}^2).
 \tag{LCN22}
\]
This is strictly positive if some two positively weighted sites are
connected by positive finite couplings. It is still only a finite
strictness certificate.

Under LCN6 for the original Gaussian \(w_N\), LCN7 implies
\[
 \frac{\sum_iw_{N,i}F_N(i)^3}{V_N^2}
 \sim c^{-2}N^{-p}
      \frac{\int g(u)\mathcal F(u)^3\,du}{v_p^2}.
 \tag{LCN23}
\]
For \(v_{13}=\iint g(u)g(v)^3|u-v|^{-p}\,du\,dv>0\), the normalized
quantity on the right of LCN22, after division by \(2V_N^2\), is
\[
 \frac{\sum_{i\ne j}w_{N,i}w_{N,j}^3G_{ij}(1-G_{ij}^2)}
      {V_N^2}
 \sim c^2N^{p-6}\frac{v_{13}}{v_p^2}.
 \tag{LCN24}
\]
The term with \(G^3\), and removing the diagonal, cost only \(O(N^3)\)
before normalization because \(3p>3\); this is lower order than
\(N^{6-p}\). The dominant term is an ordinary Riesz Gaussian-source
sum. Both LCN23 and LCN24 vanish. These are the sizes of particular
lower certificates, not upper bounds on \(D_w\) or \(\delta_w\).

## 6. A failed capacity/conditional-variance route

A proposed shortcut was to lower-bound the free-deletion loss by
the linear regression energy onto the deleted set. This inequality
is false even with strictly positive sources and fixed coupling.

Take the two-vertex graph \(x\!-\!z\), \(t=\tanh K\in(0,1)\), and
\[
 M=\sigma_x+\epsilon\sigma_z,\qquad \epsilon>0,\qquad
 K_{\mathrm{del}}=\{z\}.
\]
Then
\[
 V=1+2\epsilon t+\epsilon^2,\qquad
 V_{H\setminus K_{\mathrm{del}}}=1,\qquad
 \|\operatorname{Proj}_{\mathrm{span}(\sigma_z)}M\|_2^2
      =(t+\epsilon)^2.
 \tag{LCN25}
\]
Thus
\[
 \frac{V-V_{H\setminus K_{\mathrm{del}}}}
      {\|\operatorname{Proj}_{\mathrm{span}(\sigma_z)}M\|_2^2}
 =\frac{2\epsilon t+\epsilon^2}{(t+\epsilon)^2}
 \longrightarrow0.
 \tag{LCN26}
\]
There is no graph-uniform positive factor in such a lower bound.
The limiting source supported only at \(x\) gives exact zero deletion
loss and a strictly positive linear prediction energy \(t^2\).

For a deterministic deleted set \(K_{\mathrm{del}}\) in any finite
graph and nonnegative \(w\), conditioning on its spins imposes
possibly signed fields on the complement. DSS and total variance
give the o