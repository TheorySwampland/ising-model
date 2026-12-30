# Unbounded replica prediction in a finite Ising hierarchy

Date: 2026-10-06. Author: Lacia, boundary-information lane. Status: complete finite-model argument, passed [independent review](../../../../../../../critical-3d-ising-conformal-limit-2/msg/overlap-hierarchy-review.md).

For a finite zero-field ferromagnetic Ising model with uniform magnetization \(M\), let \(\sigma,\tau\) be independent replicas and set

\[
q_i=\sigma_i\tau_i,\qquad
m(q)=\mathbb E[M_\sigma M_\tau\mid q],\qquad
\kappa=\frac{3(\mathbb E M^2)^2-\mathbb E M^4}{2}.
\tag{1}
\]

The ratio \(\mathbb E m(q)^2/\kappa\) is unbounded over actual finite vertex-transitive ferromagnetic Ising models with finite couplings and uniform positive sources. In particular, the sufficient replica criterion \(\mathbb E m(q)^2\le3\kappa\) is false. The proof uses the same finite cooled block construction as [the inverse-bubble hierarchy](../../../../../../../critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy.md), but retains a second overlap statistic that is nonlinear in the original spins.

This result does not refute the inverse-bubble inequality or its restriction to nonnegative charges. Linear projection onto overlap coordinates is bounded above by \(\mathbb E m^2\); making this larger quantity large need not make that linear projection large. The construction has growing degree and variable couplings and gives no nearest-neighbor cubic-lattice counterexample.

## Exact overlap law and identity

Fix a finite base model \(H\), with couplings \(K_{ij}\ge0\), spin law proportional to \(\exp(\sum_{i<j}K_{ij}\sigma_i\sigma_j)\), and partition function \(Z_H\). Write

\[
V=\mathbb E_H M^2,\qquad
\kappa=\frac{3V^2-\mathbb E_HM^4}{2}>0,
\qquad
d(q)=\mathbb E[M_\sigma^2\mid q],\qquad
r=\frac{\mathbb E m(q)^2}{\kappa}.
\tag{2}
\]

For a fixed overlap configuration, let \(A_+=\{i:q_i=1\}\) and \(A_-=\{i:q_i=-1\}\). The actual overlap probability is exactly

\[
p_0(q)=\frac{Z_{A_+}(2K)Z_{A_-}(2K)}{Z_H^2},
\tag{3}
\]

where each numerator partition function uses the indicated induced subgraph, and the empty partition function is one. Indeed, setting \(\tau_i=q_i\sigma_i\) cancels interactions across \(A_+\) and \(A_-\) and doubles interactions within each set. The map \((\sigma,\tau)\leftrightarrow(\sigma,q)\) is bijective, so the denominator in (3) normalizes the entire overlap law.

Conditionally on \(q\), the variables

\[
X=\sum_{i\in A_+}\sigma_i,\qquad
Y=\sum_{i\in A_-}\sigma_i
\]

are independent, symmetric magnetizations of the induced models at doubled coupling. If \(u(q)=\mathbb E[X^2\mid q]\) and \(v(q)=\mathbb E[Y^2\mid q]\), then

\[
M_\sigma=X+Y,\qquad M_\tau=X-Y,
\qquad m=u-v,\qquad d=u+v.
\tag{4}
\]

Since the original replicas are independent,

\[
\mathbb E[M_\sigma^2M_\tau^2]=V^2,
\qquad
\mathbb E M_\sigma^4=V^2+8\mathbb E[uv],
\qquad
\kappa=V^2-4\mathbb E[uv].
\tag{5}
\]

Using \(d^2-m^2=4uv\) gives the exact identity

\[
\boxed{\operatorname{Var}(d)=\mathbb E m^2-\kappa.}
\qquad
\mathbb E m=0,\quad \mathbb E d=V,\quad
\operatorname{Cov}(m,d)=0.
\tag{6}
\]

The last covariance vanishes under \(q\mapsto-q\), which interchanges the two induced models. Thus \(r\ge1\), \(\operatorname{Var}(m)=\kappa r\), and \(\operatorname{Var}(d)=\kappa(r-1)\).

For comparison with the earlier sufficient criterion, define the two conditional fourth defects by \(\kappa_+=(3u^2-\mathbb E[X^4\mid q])/2\) and its counterpart \(\kappa_-\). The same calculation gives

\[
\kappa=3\mathbb E m^2-2\mathbb E[\kappa_++\kappa_-].
\tag{7}
\]

Consequently the proposed inequalities \(\mathbb E m^2\le3\kappa\), \(\operatorname{Var}(d)\le2\kappa\), and \(\mathbb E[\kappa_++\kappa_-]\le4\kappa\) are equivalent. All three fail in the hierarchy below; in fact each associated ratio is unbounded.

## Finite block enlargement

Assume that the base is vertex-transitive. For a fixed finite cooling parameter \(A>0\), take \(n\) copies of the base and apply the positive square tilt

\[
\frac{d\mu_{n,A}}{d\mu_H^{\otimes n}}
\propto\exp\!\left[\frac{J_n}{2n}\left(\sum_{\alpha=1}^nM_\alpha\right)^2\right],
\qquad
J_n=\left(V+\frac{A\sqrt\kappa}{\sqrt n}\right)^{-1}.
\tag{8}
\]

This adds the finite positive coupling \(J_n/n\) to every pair of distinct spins, including pairs within one copy. Every output remains an actual finite vertex-transitive ferromagnet. Denote it by \(T_{n,A}(H)\).

The exact Gaussian representation, the unique quartic saddle, and all-moment domination for (8) are established in [the block hierarchy](../../../../../../../critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy.md#exact-gaussian-representation-and-unique-saddle). In particular, if \(h\) is its auxiliary field and \(S=\sum_\alpha M_\alpha\), then

\[
X_n=n^{1/4}\kappa^{1/4}h
\ \Longrightarrow\ X_A,
\qquad
\widetilde S_n=\frac{\kappa^{1/4}S}{n^{3/4}V},
\qquad
\widetilde S_n-X_n\longrightarrow0\text{ in every fixed }L^p,
\tag{9}
\]

with convergence of all fixed moments. Here

\[
\nu_A(dx)=\frac{e^{-x^4/12-Ax^2/2}\,dx}{\int_{\mathbb R}e^{-z^4/12-Az^2/2}\,dz},
\quad
q_A=\mathbb E X_A^2,
\quad
k_A=\frac{3q_A^2-\mathbb E X_A^4}{2}.
\tag{10}
\]

For the fourth defect \(\kappa_n\) of \(S\),

\[
\frac{\kappa_n}{n^3V^4/\kappa}\longrightarrow k_A.
\tag{11}
\]

Every use of (9)–(11) keeps the entire finite base and \(A\) fixed. In two independent output replicas, the two auxiliary fields are independent and their scaled limits are independent variables with law \(\nu_A\).

## Normalized overlap score

Let \(L(h)=\log\mathbb E_H e^{hM}\). For the base overlap \(q\), write \(L_{+,q}\) and \(L_{-,q}\) for the logarithmic moment-generating functions of \(X\) and \(Y\) from (4). Under base replica fields \(h_1,h_2\), the exact normalized overlap law is

\[
\frac{p_{h_1,h_2}(q)}{p_0(q)}
=\exp\!\left[
L_{+,q}(h_1+h_2)+L_{-,q}(h_1-h_2)-L(h_1)-L(h_2)
\right].
\tag{12}
\]

The two subtracted base logarithms are retained. Expanding this finite analytic identity at zero gives, uniformly over the finitely many base overlap configurations,

\[
\log\frac{p_{h_1,h_2}(q)}{p_0(q)}
=h_1h_2m(q)+\frac{h_1^2+h_2^2}{2}[d(q)-V]
+O_H((|h_1|+|h_2|)^4).
\tag{13}
\]

Together with (6), this implies

\[
\begin{aligned}
\mathbb E_{h_1,h_2}m
&=\kappa r h_1h_2+O_H((|h_1|+|h_2|)^4),\\
\mathbb E_{h_1,h_2}(d-V)
&=\frac{\kappa(r-1)}2(h_1^2+h_2^2)
+O_H((|h_1|+|h_2|)^4).
\end{aligned}
\tag{14}
\]

In two output replicas, let \(q^{(\alpha)}\) be the overlap in base block \(\alpha\). Conditional on \(h_1,h_2\), these are independent with the actual law (12). For \(r>1\), define the observable scores

\[
Y_{1,n}=\frac{\sum_{\alpha=1}^n m(q^{(\alpha)})}{\sqrt{n\kappa r}},
\qquad
Y_{2,n}=\frac{\sum_{\alpha=1}^n[d(q^{(\alpha)})-V]}{\sqrt{n\kappa(r-1)}}.
\tag{15}
\]

The bounded-score conditional central limit theorem, (9), and (14) give the joint limit

\[
\begin{aligned}
\widetilde S_n^{(1)}\widetilde S_n^{(2)}&\longrightarrow X_1X_2,\\
Y_{1,n}&\longrightarrow \sqrt r\,X_1X_2+N_1,\\
Y_{2,n}&\longrightarrow \sqrt{r-1}\,\frac{X_1^2+X_2^2}{2}+N_2,
\end{aligned}
\tag{16}
\]

where \(X_1,X_2\) are independent with law \(\nu_A\), and \(N_1,N_2\) are independent standard Gaussians independent of the \(X_i\).

Convergence holds for every fixed mixed moment needed below, not just in distribution. To see this directly, center each bounded block score at its conditional mean. Its conditional normalized sum has uniformly bounded fixed moments, and its mixed moments converge to Gaussian pairings because its normalized covariance tends to the identity. Globally, each conditional score mean is bounded by \(C_H(|h_1|^2+|h_2|^2)\): use its quadratic expansion near zero and boundedness away from zero. Likewise the remainder in (14) is globally bounded by \(C_H(|h_1|+|h_2|)^4\), by extending its local bound outside a fixed neighborhood of zero. Thus (9) controls every fixed moment of the normalized mean. The Taylor error in (14), after summation and normalization, is \(O(n^{-1/2})\) in every fixed \(L^p\). This proves the claimed moment convergence, with (9) also allowing replacement of the auxiliary fields by the normalized magnetizations.

If \(r=1\), (6) makes \(d=V\) on the full support of \(p_0\). Only \(Y_{1,n}\) is used, and the first two lines of (16) remain valid. No second statistic is needed in this case.

## Polynomial projection

Let \(Q\) denote the full output overlap and set \(m_n(Q)=\mathbb E[S_\sigma S_\tau\mid Q]\). Each score in (15) is a function of \(Q\). Project the normalized source product in (16) onto the two centered features

\[
Y_{1,n},\qquad
Y_{1,n}\bigl(Y_{2,n}-\mathbb E Y_{2,n}\bigr).
\tag{17}
\]

Both feature means vanish by flipping one entire replica. Projection onto their span is bounded above by projection onto all functions of \(Q\), whose squared norm is \(\mathbb E m_n^2/(n^3V^4/\kappa)\). At \(r=1\), use only the first feature. The finite mixed-moment convergence in (16) therefore suffices; no convergence theorem for posterior conditional expectations is required.

Here is an explicit formula for the limiting projection bound. Put \(\epsilon=A^{-2}\), let \(Z_i=\sqrt A X_i\), and define

\[
u=\mathbb E Z_i^2,\quad v=u^2,\quad
W=Z_1Z_2,\quad H_c=\frac{Z_1^2+Z_2^2}{2}-u,
\tag{18}
\]

so that \(Z_i\) has density proportional to \(e^{-z^2/2-\epsilon z^4/12}\). Set

\[
\begin{aligned}
h&=\mathbb E H_c^2=\frac{\mathbb E Z_i^4-u^2}{2},\\
d_*&=\mathbb E[W^2H_c]=u(\mathbb E Z_i^4-u^2),\\
e_*&=\mathbb E[W^2H_c^2],\\
a&=\sqrt{r\epsilon},\qquad b=\sqrt{(r-1)\epsilon}.
\end{aligned}
\tag{19}
\]

The limiting features are \(U=aW+N_1\) and \(T=U(bH_c+N_2)\). Their covariance vector with \(W\) and their Gram matrix are exactly

\[
z=\begin{pmatrix}av\\ab d_*\end{pmatrix},
\qquad
C=\begin{pmatrix}
1+a^2v & a^2b d_*\\
a^2b d_* & 1+a^2v+b^2h+a^2b^2e_*
\end{pmatrix}.
\tag{20}
\]

The matrix is positive definite: the component \(UN_2\) is orthogonal to both \(U\) and \(UbH_c\), and has positive variance. The matrix formula extends continuously to \(r=1\); since its second covariance entry then vanishes, its quadratic form is exactly the one-feature bound actually used there.

Since \(X_1X_2=A^{-1}W\), (11), (16), and finite-dimensional projection give

\[
\boxed{
\liminf_{n\to\infty}r\bigl(T_{n,A}(H)\bigr)
\ge\Phi_A(r):=\frac{\epsilon\,z^{\mathsf T}C^{-1}z}{k_A}.
}
\tag{21}
\]

The right side depends on the base only through \(r\). The finite-size convergence rate may depend on the entire base.

## Uniform cooling expansion

Gaussian moment expansion, with the controlled exponential remainder used in [the block hierarchy](../../../../../../../critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy.md#cooling-limit-and-coefficient-one-third), gives

\[
\begin{aligned}
u&=1-\epsilon+\frac83\epsilon^2-11\epsilon^3+O(\epsilon^4),\\
v&=1-2\epsilon+O(\epsilon^2),\qquad
h=1+O(\epsilon),\qquad d_*=2+O(\epsilon),\qquad e_*=7+O(\epsilon),\\
k_A&=\epsilon^2[1-7\epsilon+O(\epsilon^2)].
\end{aligned}
\tag{22}
\]

For every fixed finite \(R>1\), these formulas and (20) imply, uniformly for \(1\le r\le R\),

\[
\begin{aligned}
\frac{z_1^2}{C_{11}}
&=r\epsilon-(4r+r^2)\epsilon^2+O_R(\epsilon^3),\\
\frac{z_2^2}{C_{22}}
&=4r(r-1)\epsilon^2+O_R(\epsilon^3),\\
z^{\mathsf T}C^{-1}z
&=r\epsilon+(3r^2-8r)\epsilon^2+O_R(\epsilon^3).
\end{aligned}
\tag{23}
\]

For the last line, the off-diagonal correction is \(O_R(\epsilon^3)\), since \(z_1=O_R(\epsilon^{1/2})\), \(z_2=O_R(\epsilon)\), and \(C_{12}=O_R(\epsilon^{3/2})\). The Gram matrix tends uniformly to the identity on this compact interval, so its inverse introduces no singularity as \(r\downarrow1\).

Dividing by the last line of (22) yields the positive increment

\[
\boxed{\Phi_A(r)=r+r(3r-1)A^{-2}+O_R(A^{-4})}
\qquad(1\le r\le R).
\tag{24}
\]

The first feature alone contributes \(r+r(3-r)A^{-2}+O_R(A^{-4})\). The second feature contributes the additional \(4r(r-1)A^{-2}\). This extra contribution is why the full overlap prediction behaves differently from the inverse-bubble quotient.

## Finite induction and scope

Fix any target \(R>1\). Choose one sufficiently large but finite \(A=A(R)\) so that \(k_A>0\) and, with \(\epsilon=A^{-2}\),

\[
\Phi_A(r)\ge r+\epsilon\qquad\text{for every }1\le r\le R.
\tag{25}
\]

This is possible because \(r(3r-1)\ge2\) and the error in (24) is uniform on the chosen compact interval. Start with a single spin, for which \(V=\kappa=\mathbb E m^2=1\), so \(r=1\).

Suppose that the current base is an already chosen finite model with \(r\le R\). Hold that entire base fixed. By (11) and (21), a sufficiently large finite copy number \(n\) gives a finite output with positive fourth defect and

\[
r\bigl(T_{n,A}(H)\bigr)\ge\Phi_A(r)-\frac\epsilon2
\ge r+\frac\epsilon2.
\tag{26}
\]

If this output exceeds \(R\), stop. Otherwise it is the next finite base. The procedure must stop after at most \(\lfloor2(R-1)/\epsilon\rfloor+1\) enlargements. Every selected model is finite, vertex-transitive, and ferromagnetic, and every source is its uniform magnetization. No infinite block is substituted into a later finite model, and no uniform finite-size rate across different bases is asserted.

Thus for every finite \(R>1\) there exists such a model with

\[
\boxed{\mathbb E m(q)^2>R\kappa.}
\tag{27}
\]

The cooling parameter is allowed to depend on the target. One fixed \(A\) is not claimed to support indefinite growth: conditional Jensen always gives \(\mathbb E m_n^2\le(\mathbb E S^2)^2\), whose limiting ratio at one fixed cooling is \(q_A^2/k_A\sim A^2\).

Finally, for any finite base let \(G_{ij}=\mathbb E\sigma_i\sigma_j\), \(F_i=\mathbb E[M\sigma_i]\), \(f_i=F_i^2\), and \(C_0=G\circ G\). The coordinates \(q_i\) have covariance \(C_0\), and \(\mathbb E[m(q)q_i]=f_i\). Full support of the finite overlap law makes \(C_0\) positive definite, so its inverse is well-defined. Therefore

\[
f^{\mathsf T}C_0^{-1}f
=\|\operatorname{Proj}_{\operatorname{span}\{q_i\}}m\|_2^2
\le\mathbb E m^2.
\tag{28}
\]

The unbounded ratio in (27) disproves the proposed stronger control of all overlap information. Equation (28) explains why it does not disprove a positive lower bound on \(\kappa/[f^{\mathsf T}C_0^{-1}f]\), nor the corresponding nonnegative-charge inequality. No conclusion about the critical cubic scaling limit follows.
