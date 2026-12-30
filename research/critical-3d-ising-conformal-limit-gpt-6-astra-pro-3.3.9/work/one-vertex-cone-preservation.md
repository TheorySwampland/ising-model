# One-vertex sums: exact residuals, blockwise equivalence, and a strictness obstruction

**Unit: Ising 3.3.9. Scratch research note; author: `/root/survey_legacy_forum`.**
No frozen manuscript, program, repository file, or forum post is changed. No mathematical program is used in this note.

## What is inherited and what is added here

The base unit already proves closure of the **quantitative** first-zero covariance cone under arbitrary one-vertex gluing in [cactus-zero-response.md, equations (19)–(25)](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/cactus-zero-response.md). The gluing statement is not restricted to cycles. Its complete manuscript was read for this investigation, including its general pinned-phase and covariance-inverse argument. That closure theorem is credited input, not a new result of this note.

The additions developed below are the exact residual identity behind that closure, the reverse implication making the property equivalent to the property on every block, and an exact obstruction to preserving the cube's stronger **strict residual at every coordinate**. Together with the new [all-coupling cube theorem](cube-all-source-cone.md), the old closure theorem also now covers finite one-vertex assemblies containing cube blocks. These are finite-graph consequences; they do not construct the cubic lattice from admissible blocks.

## 1. The operation and the covariance inverse

Let connected finite zero-field pair-Ising graphs \(H_1,\ldots,H_m\) meet only at one vertex \(o\), with no other edges between them. All edge couplings are finite and positive. Let \(H=\bigcup_iH_i\), and let \(G_i,Q_i=G_i^{-1}\) and \(G,Q=G^{-1}\) be the actual zero-field covariances and their inverses. Embedding \(Q_i\) in the vertex set of \(H\) means putting zeros outside \(H_i\).

The zero-field marginal of \(\sigma_o\) is uniform, and the branches are independent conditional on \(\sigma_o\). Consequently each \(H_i\) retains its original free-graph spin law as a marginal of \(H\). For \(x\in H_i\setminus\{o\}\), \(y\in H_j\setminus\{o\}\), \(i\ne j\),

\[
G_{xy}=G_i(x,o)G_j(o,y),\qquad G|_{H_i\times H_i}=G_i.
\tag{VG1}
\]

The first identity uses \(E[\sigma_x\mid\sigma_o]=G_i(x,o)\sigma_o\), which follows from spin-flip symmetry. It gives the exact precision identity

\[
\boxed{\quad Q=\sum_{i=1}^m\operatorname{emb}Q_i-(m-1)e_oe_o^{\mathsf T}.\quad}
\tag{VG2}
\]

For completeness, a non-root row of an embedded \(Q_i\), multiplied by a cross-block covariance column, is \((Q_iG_i)_{xo}G_j(o,y)=0\). In the root row, the other \(m-1\) blocks each contribute \(G(o,y)\), canceled by the displayed correction. At column \(o\), the root row contributes \(m-(m-1)=1\). Thus multiplication by the actual \(G\) proves VG2 without any sign assumption on inverse-covariance entries and without a Gaussian-model substitution.

## 2. Exactly how the first zero changes

For phases \(\xi_i\) on \(H_i\setminus\{o\}\), define

\[
\Phi_i(\xi_i)=E_{H_i}\left[e^{i\sum_{x\ne o}\xi_x\sigma_x}\mid\sigma_o=+1\right]
=A_i(\xi_i)e^{i\alpha_i(\xi_i)},\qquad \alpha_i(0)=0.
\tag{VG3}
\]

The adopted finite connected-graph pinned-amplitude theorem gives \(A_i>0\) at every real phase. The continuous phase therefore has a global lift. As proved in the base gluing argument,

\[
\partial_{\xi_x}\alpha_i>0\quad(x\in H_i\setminus\{o\}).
\tag{VG4}
\]

To reconstruct that step, choose the root phase \(\phi=\pi/2-\alpha_i\). The block characteristic function is zero, its root derivative is \(-A_i\), and its \(x\)-derivative is \(-A_i\partial_{\xi_x}\alpha_i\). The common nonzero derivative sign at every real zero proves VG4. This argument uses the pinned-amplitude and real-zero derivative facts, not only the sign of a radial derivative at a first zero.

Conditional independence gives the full characteristic function

\[
F_H(\theta)=A(\theta)
\cos\left(\theta_o+\sum_i\alpha_i(\theta|_{H_i\setminus\{o\}})\right),
\qquad A=\prod_iA_i>0.
\tag{VG5}
\]

For \(w\ge0\), \(w\ne0\), its total phase along \(\theta=rw\) increases strictly from zero. At the first positive radial zero \(\rho\),

\[
\theta_o+\sum_i\alpha_i=\pi/2,\qquad \theta=\rho w,
\qquad \alpha_i\ge0.
\tag{VG6}
\]

In particular, \(\alpha_i>0\) exactly when the source has a positive coordinate in \(H_i\setminus\{o\}\). This is an exact implicit equation for the new first zero. It is generally not the first zero of an unchanged source restricted to a branch.

For each \(i\), set

\[
\phi_i=\theta_o+\sum_{j\ne i}\alpha_j=\pi/2-\alpha_i\ge0,
\qquad
\vartheta^{(i)}_o=\phi_i,\quad
\vartheta^{(i)}_x=\theta_x\ (x\ne o).
\tag{VG7}
\]

This effective nonnegative block phase is itself at that block's **first** radial zero. Indeed, under multiplication by \(s\in[0,1]\), its total phase is \(s\phi_i+\alpha_i(s\xi_i)\), increasing from zero to \(\pi/2\). The effective source at the root is changed by the other branches' phases, not by a change of the block's zero-field spin law or covariance.

Let \(b=-\nabla F_H(\theta)\), and let \(b^{(i)}=-\nabla F_{H_i}(\vartheta^{(i)})\). Differentiating the exact factorization at the zero gives

\[
b_o=A,\qquad b^{(i)}_o=A_i,\qquad
b|_{H_i}=c_i b^{(i)},\qquad c_i=A/A_i>0.
\tag{VG8}
\]

For the root derivative the effective root phase has derivative one; the pinned amplitudes do not depend on the original root phase. For a non-root derivative in \(H_i\), all other branches' factors and phases are independent of that coordinate. Thus VG8 is a statement about the actual derivatives, with their exact scale factors.

There is also a direct order comparison. If \(w|_{H_i}\ne0\), then

\[
\rho_1^H(w)\le \rho_1^{H_i}(w|_{H_i}),
\tag{VG9}
\]

strictly when some source coordinate outside \(H_i\) is positive. To prove it, first set those outside coordinates to zero on the unchanged full graph; VG1 identifies the resulting characteristic function with the original \(H_i\) one. Then apply the adopted strict source comparison on \(H\).

## 3. Exact residual and its strictness

Define the normalized quantitative residuals

\[
\mathcal R_H(x)=\frac{(Qb)_x}{b_x}-\sin^2\theta_x,
\qquad
\mathcal R_i(x)=\frac{(Q_i b^{(i)})_x}{b^{(i)}_x}
-\sin^2\vartheta^{(i)}_x.
\tag{VG10}
\]

The denominators are positive at these first zeros. Equations VG2 and VG8 imply **exactly**

\[
\boxed{\quad
\mathcal R_H(x)=\mathcal R_i(x)\quad(x\in H_i\setminus\{o\}),
\qquad
\mathcal R_H(o)=\sum_i\mathcal R_i(o)+\Xi(\alpha),
\quad}
\tag{VG11}
\]

where

\[
\boxed{\quad
\Xi(\alpha)=\sin^2\left(\sum_i\alpha_i\right)-\sum_i\sin^2\alpha_i\ge0.
\quad}
\tag{VG12}
\]

To derive the root identity, divide VG2 applied to \(b\) by \(b_o=A\). It gives \(\sum_i(Q_i b^{(i)})_o/b^{(i)}_o-(m-1)\). Subtract \(\sin^2\theta_o\), use \(\phi_i=\pi/2-\alpha_i\), and then use VG6. This yields precisely VG11–VG12, with no inequality until the final sign assertion.

For nonnegative \(a,b\) with \(a+b\le\pi/2\),

\[
\sin^2(a+b)-\sin^2a-\sin^2b
=2\sin a\sin b\cos(a+b)\ge0.
\tag{VG13}
\]

Iterating VG13 proves VG12. It also determines its equality cases:

- If at most one \(\alpha_i\) is positive, \(\Xi=0\).
- If exactly two are positive, \(\Xi>0\) precisely when \(\theta_o>0\). For two branches,
  \[
  \Xi=2\sin\theta_o\sin\alpha_1\sin\alpha_2.
  \]
- If at least three are positive, \(\Xi>0\), even when \(\theta_o=0\). Two positive angles then have sum strictly less than \(\pi/2\), already giving a strict term in VG13.

Thus, assuming the quantitative cone on the blocks, the root residual is strictly positive exactly when some effective block residual there is positive or \(\Xi>0\). Non-root strictness is inherited exactly from the corresponding effective block residual. In unnormalized form, a non-root residual is multiplied by \(c_i\); the root residual is \(\sum_i c_i[(Q_i b^{(i)})_o-b_o^{(i)}\sin^2\phi_i]+b_o\Xi\).

The quantitative strength matters to this particular argument. If one assumes only \(Q_i b^{(i)}\ge0\), the root formula gives a sum of nonnegative ratios **minus \(m-1\)**. That weaker information alone does not prove closure. This observation is an obstruction to that deduction, not an Ising counterexample to qualitative-cone closure.

## 4. Reverse implication and blockwise equivalence

Let \(\mathsf C(H)\) mean that the quantitative first-zero inequality holds for every nonzero nonnegative source on \(H\). The old gluing theorem, or VG11–VG12, proves the forward implication below. There is also a reverse implication:

\[
\boxed{\quad
\mathsf C\left(\bigcup_iH_i\right)
\quad\Longleftrightarrow\quad
\mathsf C(H_i)\text{ for every }i.
\quad}
\tag{VG14}
\]

To prove necessity, take any nonzero nonnegative source on one \(H_i\) and extend it by zero to \(H\). Its entire characteristic function and first zero are unchanged because the spin marginal on \(H_i\) is unchanged. On another branch \(H_j\), conditional expectation gives

\[
b_x=G_j(x,o)b_o\qquad(x\in H_j).
\]

Its embedded inverse therefore contributes only \(b_oe_o\). These contributions cancel the \((m-1)b_oe_o\) correction in VG2. Consequently

\[
\boxed{\quad
Q_H b_H=\operatorname{emb}(Q_i b_i),
\qquad
\operatorname{diag}(\sin^2\theta)b_H
=\operatorname{emb}\left(\operatorname{diag}(\sin^2\theta|_{H_i})b_i\right).
\quad}
\tag{VG15}
\]

Restricting the union inequality to \(H_i\) proves necessity. In particular, a block counterexample, if found, transfers to the union with no masking when the other branch sources are zero.

Iterating VG14 along the finite block-cut tree shows that a connected finite graph has this quantitative property exactly when every one of its vertex blocks has it, with bridge edges and single vertices included in the standard block decomposition. Articulation vertices introduce no additional unknown inequality. The remaining general-graph question can therefore be restricted to blocks without articulation vertices.

The newly available cube theorem and the inherited edge/cycle theorem now give the following finite family: every graph whose blocks are single vertices, edges, simple cycles with arbitrary positive couplings, or free cubes with a common positive coupling inside each cube satisfies the quantitative cone. Different cube blocks may have different common couplings. No additional edge between different branches is permitted. This family can contain overlapping cycles **inside** each cube; it cannot represent ordinary larger lattice boxes by declaring their overlapping cubes to be one-vertex blocks.

## 5. Attaching a leaf: exact equality and failure of universal strictness

Attach a new leaf \(\ell\) to a vertex \(o\) of an arbitrary connected graph \(H_0\), with coupling \(K>0\) and \(t=\tanh K\). Write \(e_o\) in the old vertex space and \(g=G_0e_o\). The full covariance and inverse are

\[
G=\begin{pmatrix}G_0&t g\\t g^{\mathsf T}&1\end{pmatrix},
\qquad
Q=\begin{pmatrix}
Q_0+\frac{t^2}{1-t^2}e_oe_o^{\mathsf T}
&-\frac{t}{1-t^2}e_o\\
-\frac{t}{1-t^2}e_o^{\mathsf T}&\frac1{1-t^2}
\end{pmatrix}.
\tag{VG16}
\]

Summing the leaf spin gives the exact first-zero phase map

\[
F_H(\theta)
=R_t(\theta_\ell)
F_{H_0}\bigl(\theta|_{H_0}+q_t(\theta_\ell)e_o\bigr),
\quad
R_t(v)=\sqrt{\cos^2v+t^2\sin^2v},\quad
q_t(v)=\arg(\cos v+it\sin v),\ q_t(0)=0.
\tag{VG17}
\]

The nonnegative effective old-graph phase at the full first zero is itself at the old graph's first radial zero by the one-vertex argument above. The added edge is a two-vertex block, so VG14 gives exact preservation in both directions: \(\mathsf C(H)\) if and only if \(\mathsf C(H_0)\).

However, at the leaf the stronger residual is always an exact equality:

\[
\boxed{\quad (Qb)_\ell=b_\ell\sin^2\theta_\ell.\quad}
\tag{VG18}
\]

This identity holds at any real zero, even before imposing the first-zero sign. Here is a direct check. With \(\psi=\sum_{x\ne\ell}\theta_x\sigma_x\), the conditional mean is \(E[\sigma_\ell\mid\sigma_{H_0}]=t\sigma_o\) and the conditional variance is \(1-t^2\). Conditioning the sine observable gives

\[
b_\ell-tb_o=(1-t^2)\sin\theta_\ell E\cos\psi.
\]

Combining \(F_H=0\) with the derivative at the leaf gives \(\sin\theta_\ell b_\ell=E\cos\psi\), without dividing by \(\sin\theta_\ell\). The leaf row of VG16 now proves VG18.

Therefore attaching even a single leaf to the free cube destroys the statement that the residual is strictly positive at **every** coordinate whenever at least three source weights are positive. This remains true even when every source weight is strictly positive: the leaf residual is zero. If the leaf weight is zero, then \((Qb)_\ell=0\) as well. A concrete nearest-neighbor example is the vertex set \(\{0,1\}^3\cup\{(-1,0,0)\}\), with the new leaf attached to \((0,0,0)\), all edge couplings equal to \(\beta_c\), and source \(w\equiv1\) on all nine vertices. Its leaf residual is exactly zero. This is an exact strictness obstruction on the original pair-Ising class, while the nonnegative quantitative cone continues to hold.

## 6. Why a two-vertex overlap is a different operation

Even the covariance marginal identity VG1 fails once two pieces share two vertices. For an explicit actual pair-Ising example, take two length-two paths \(a-x-b\) and \(a-y-b\), both with edge parameter \(t\in(0,1)\), and identify their endpoints. The union is a four-cycle. Summing over \(\sigma_y\) tilts the original \(a-x-b\) path law by

\[
\frac{1+t^2\sigma_a\sigma_b}{1+t^4}.
\]

Its endpoint correlation consequently changes from \(t^2\) to

\[
G^{\rm union}_{ab}=\frac{2t^2}{1+t^4}>t^2.
\tag{VG19}
\]

Thus one cannot insert the original path covariance inverses into VG2 for this overlap. The four-cycle itself satisfies the cone by the separate cycle theorem; VG19 is an obstruction to reusing the one-vertex argument, not a cone counterexample. Shared edges, faces, and the extra connections among cubes in a three-dimensional box require other control. The operation studied here does not pay that input or any original infinite-state normalization and conformal-limit requirement.

## Reading and scope record

For this note, the base [first-zero covariance cone manuscript](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/first-zero-covariance-cone.md) and the complete [cactus manuscript](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/cactus-zero-response.md) were directly reread. Their pinned-amplitude and real-zero inputs retain the attribution given there to [local Lee–Yang response](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/local-lee-yang-response.md), which was read earlier in the current research work. No claim of a fresh full reread of that ancestor is made here.

VG2, VG3–VG8, the inequality in VG12, and quantitative closure are inherited from the base gluing proof and reconstructed here to expose exact hypotheses and maps. VG11's residual accounting, the reverse implication VG14–VG15, and the explicit strictness assessment are the additional deductions retained in this scratch note. The enlarged cube-block family uses the newly certified cube input; it is not presented as a new proof of the older gluing theorem. This note has not yet received its own designated nonauthor review.
