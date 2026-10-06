# Covariance reduction does not force spatial compactness

Date: 2026-10-06. This bounded follow-up tests the operator shortcut suggested by the [matched cubic estimate](matched-reference.md). It is an exact obstruction to deriving compactness from the listed snapshot inequalities. It is **not** a counterexample for the Ising Gaussian observation channel. No commit is made.

## Finding

Even when the deterministic covariance converges strongly in both Schatten three and Hilbert–Schmidt norm, the following simultaneous constraints do not force spatial Hilbert–Schmidt compactness of the random covariance reduction \(\Delta=K-D\):

\[
D\succeq0,\qquad 0\le D(x,y)\le K(x,y),\qquad
M:=\mathbb E\Delta\succeq K^2(I+K)^{-1}\succeq0,
\]
\[
M(x,y)\le (K^2)(x,y),\qquad \|K\|<1.
\tag{1}
\]

Here \(\succeq\) denotes Loewner order; inequalities between kernel values are pointwise. In particular, \(\Delta\preceq K\), \(M\preceq K\), and the actual MMSE lower bound on \(M\) are all retained. The example below also has the uniformly bounded cubic envelope

\[
\mathbb E\Delta(x,y)^2
\le K(x,y)M(x,y)
\le K(x,y)(K^2)(x,y).
\tag{2}
\]

Its high spatial Hilbert–Schmidt tail nevertheless stays strictly positive. The posterior covariance profile of a fixed, exactly Gaussian source also has a nonvanishing spatial tail. The kernels admit a genuine conditional-covariance realization with Gaussian limits for every fixed finite family of smooth fields; the observation in that realization is not an additive independent Gaussian channel. Thus uniform integrability of this envelope cannot replace a spatial modulus, even with these additional positivity and mean constraints.

The later [matched-Hessian theorem](wick-hessian-control.md) uses the actual channel's score identities and output log-Sobolev inequality to prove all fixed unmarked tensor bounds under a Riesz envelope. The [auxiliary bulk-record argument](source-filtering-anchor.md) then proves the original-source prediction theorem under the stated Gaussian branch. These results do not follow from the snapshot assumptions tested here and do not assert compactness of the example's source profile.

## Exact construction

Work on \(\mathcal D=[0,1]^2\) with Lebesgue measure. Let \(P_0=\mathbf1\otimes\mathbf1\), and use the mean-zero orthonormal Rademacher functions

\[
r_k(x_1,x_2)=(-1)^{\lfloor2^kx_1\rfloor},\qquad k\ge1.
\]

Dyadic endpoints are irrelevant. For \(I_n=\{n+1,\ldots,2n\}\), put

\[
\Pi_n=\sum_{k\in I_n}r_k\otimes r_k,
\qquad S_n(x,y)=\sum_{k\in I_n}r_k(x)r_k(y).
\]

Thus \(\Pi_n\) is an orthogonal projection of rank \(n\), \(P_0\Pi_n=0\), and \(|S_n|\le n\). Fix

\[
q=\frac14,\quad c=\frac1{20}=\frac{q^2}{1+q},
\quad \delta=\frac15=\frac q{1+q},
\quad b=\frac1{80},\quad a=\theta=h=\frac1{160},
\quad \lambda_n=\frac bn.
\tag{3}
\]

In particular, \(q=c+\delta\) and \(b=2a=a+\theta\). Choose \(J\) uniformly from \(I_n\) and an independent symmetric sign \(S\), and define

\[
K_n=qP_0+\lambda_n\Pi_n,
\]
\[
D_{n,J,S}=\delta P_0+a\,r_J\otimes r_J
+hS(\mathbf1\otimes r_J+r_J\otimes\mathbf1),
\]
\[
\Delta_{n,J,S}=K_n-D_{n,J,S}.
\tag{4}
\]

These are finite-rank real symmetric kernels. Both \(K_n\) and \(D_{n,J,S}\) are positive semidefinite. For the latter claim, its nonzero block on \(\operatorname{span}\{\mathbf1,r_J\}\) is

\[
\begin{pmatrix}\delta&hS\\hS&a\end{pmatrix},
\qquad \delta a-h^2>0.
\]

The row integral of \(K_n\) is \(q\), and \(\|K_n\|=q<1\). Pointwise,

\[
q-b\le K_n(x,y)\le q+b,
\qquad \delta-a-2h\le D_{n,J,S}(x,y)\le\delta+a+2h,
\]
\[
\Delta_{n,J,S}(x,y)\ge c-b-a-2h=\frac3{160}>0.
\tag{5}
\]

Consequently \(0\le D_{n,J,S}\le K_n\) and \(0\le\Delta_{n,J,S}\le K_n\) pointwise. Also \(\Delta_{n,J,S}\preceq K_n\), because \(K_n-\Delta_{n,J,S}=D_{n,J,S}\succeq0\). The random reduction is not positive semidefinite: its quadratic form on \(r_J\) equals \(\lambda_n-a<0\) for \(n>2\).

## Mean and cubic constraint

Taking expectations gives

\[
M_n=cP_0+\frac\theta n\Pi_n,
\qquad
\mathbb E D_{n,J,S}=\delta P_0+\frac an\Pi_n.
\tag{6}
\]

Thus \(0\preceq M_n\preceq K_n\). The Gaussian mean reduction at observation strength one is

\[
M_n^{\mathrm G}=K_n^2(I+K_n)^{-1}
=cP_0+\frac{\lambda_n^2}{1+\lambda_n}\Pi_n.
\]

The difference is positive semidefinite, since

\[
\frac\theta n-\frac{\lambda_n^2}{1+\lambda_n}
=\frac1n\left(\theta-\frac{b^2}{n+b}\right)>0.
\tag{7}
\]

The pointwise upper bound has a separate proof. Composition gives

\[
(K_n^2)(x,y)-M_n(x,y)
=b+\left(\frac{b^2}{n^2}-\frac\theta n\right)S_n(x,y)
\ge b-\theta+\frac{b^2}{n}>0.
\tag{8}
\]

This verifies the precise entrywise mean estimate without applying a signed spatial projection to it. Equation (2) now follows from the pointwise inequality \(\Delta^2\le K\Delta\). Since \(K_n\) and \(K_n^2\) are uniformly bounded kernels, this squared envelope is uniformly integrable on \(\mathcal D^2\); it has no near-diagonal singularity at all. Integration also gives

\[
\mathbb E\|\Delta_{n,J,S}\|_{\mathrm{HS}}^2
\le\operatorname{tr}(K_nM_n)
\le\operatorname{tr}K_n^3.
\tag{9}
\]

The scalar expression appearing in the actual matched Fisher identity is also bounded and remains positive here:

\[
\operatorname{tr}\bigl[(I+K_n)(M_n-M_n^{\mathrm G})\bigr]
=\theta-\frac{ab}{n}\longrightarrow\theta>0.
\tag{10}
\]

Equation (10) is an operator expression for this construction, not a claim that these kernels arise from a matched likelihood or have that Fisher information.

## Compact covariance and noncompact reduction

The deterministic kernels satisfy

\[
\|K_n-qP_0\|_{\mathrm{HS}}^2=\frac{b^2}{n}\to0,
\qquad
\|K_n-qP_0\|_{\mathfrak S_3}^3=\frac{b^3}{n^2}\to0.
\tag{11}
\]

In addition, \(S_n(x,y)/n\to0\) almost everywhere: under Lebesgue measure on \(\mathcal D^2\), the products \(r_k(x)r_k(y)\) are independent symmetric signs, and the strong law applied to the two initial partial sums gives the assertion for the moving block \(I_n\). Hence \(K_n(x,y)\to q\) almost everywhere as well.

Let \(P_m\) average over the dyadic squares of side \(2^{-m}\), and write \(Q_m=I-P_m\). For \(n\ge m\), \(P_m\mathbf1=\mathbf1\) and \(P_mr_k=0\) for every \(k\in I_n\). Therefore

\[
Q_m\Delta_{n,J,S}Q_m
=\lambda_n\Pi_n-a\,r_J\otimes r_J,
\]
\[
\boxed{\quad
\|Q_m\Delta_{n,J,S}Q_m\|_{\mathrm{HS}}^2
=n\lambda_n^2+a^2-2a\lambda_n
=a^2>0.
\quad}
\tag{12}
\]

The equality holds for every \(J,S\), not merely on average. The same limiting value holds for any fixed finite-rank orthogonal projection containing \(\mathbf1\), including a projection spanned by smooth functions: orthonormality gives \(\sup_{k\ge n}\|Pr_k\|\to0\). Thus changing the finite spatial approximation does not remove the escaping tail.

For comparison, every fixed pair of spatial test functions sees deterministic Gaussian-looking covariance entries:

\[
\langle f,D_{n,J,S}g\rangle
\longrightarrow\delta\langle f,\mathbf1\rangle
\langle\mathbf1,g\rangle
\]

uniformly in \(J\in I_n\) and \(S\). This is the posterior covariance of the rank-one Gaussian limit at strength one. It does not imply (12) tends to zero.

The operator norm can be made arbitrarily small while keeping a nonzero tail for each fixed choice. For \(0<q\le1/4\), instead set

\[
c=\frac{q^2}{1+q},\quad\delta=\frac q{1+q},
\quad b=qc,\quad a=\theta=h=b/2,\quad\lambda_n=b/n.
\]

Then \(\|K_n\|=q\), the same calculations apply, and \(\Delta\ge c(1-5q/2)>0\). The tail remains \(a^2>0\) for fixed \(q\). This statement does not assert a tail uniform as \(q\downarrow0\).

## Conditional realization and fixed source

Let \(m_n\) be a centered Gaussian random vector in the finite-dimensional range of \(K_n\), with covariance \(M_n\), independent of \((J,S)\). Given \((J,S)\), let \(\xi_n\) be centered Gaussian with covariance \(D_{n,J,S}\), independent of \(m_n\). Set

\[
X_n=m_n+\xi_n,\qquad V_n=(m_n,J,S).
\tag{13}
\]

Then these kernels are genuine conditional covariance snapshots:

\[
\operatorname{Cov}(X_n)=M_n+\mathbb E D_{n,J,S}=K_n,
\quad \mathbb E[X_n\mid V_n]=m_n,
\quad \operatorname{Cov}(X_n\mid V_n)=D_{n,J,S}.
\tag{14}
\]

For each fixed finite family \(f_1,\ldots,f_l\in L^2(\mathcal D)\), all joint moments of \(\langle X_n,f_j\rangle\) tend to those of the centered Gaussian vector with covariance \(q\langle f_i,\mathbf1\rangle\langle\mathbf1,f_j\rangle\). Indeed, \(\sup_{k\ge n}|\langle f_j,r_k\rangle|\to0\), so the conditional covariance matrices given \((J,S)\) converge uniformly to that matrix. Gaussian moment formulas then give convergence of every fixed joint moment. This includes vanishing fourth cumulants for fixed smooth fields.

The fixed source \(U_n=\langle X_n,\mathbf1\rangle\) is exactly \(N(0,q)\) for every \(n\): its two independent Gaussian components have variances \(c\) and \(\delta\). Nevertheless its actual conditional covariance profile is

\[
\operatorname{Cov}(U_n,X_n\mid V_n)
=D_{n,J,S}\mathbf1=\delta\mathbf1+hS r_J.
\]

For every fixed dyadic projection and every \(n\ge m\),

\[
\boxed{\quad
\mathbb E\|Q_m\operatorname{Cov}(U_n,X_n\mid V_n)\|_2^2
=h^2>0.
\quad}
\tag{15}
\]

This also precludes the expected spatial translation modulus for that profile. SC is a sufficient criterion in our source argument, not a necessary condition for source prediction. Here \(\mathbb E[U_n\mid V_n]=\langle m_n,\mathbf1\rangle\) is already one coarse Gaussian coordinate, and its explained variance is \(c\), which agrees with the rank-one Gaussian value. No nonlinear source-prediction counterexample is claimed.

## Scope of the obstruction

The construction checks the simultaneous operator, pointwise, MMSE, small-operator, and cubic-envelope constraints in (1)–(2). Realization (13) also supplies genuine conditional covariances and Gaussian finite smooth-field moment limits. It does not supply an Ising prior or a coordinate Gaussian record \(Y=X+Z\): the observation \(V_n\) reveals the auxiliary Gaussian vector and the covariance label directly. Its kernels must not be substituted for the posterior of a diagonal Ising observation experiment. Gaussian fourth-defect convergence alone, divorced from that experiment and the native Ising inequalities, is therefore insufficient to justify the proposed shortcut.

In fact these snapshots cannot be the posterior of an additive independent Gaussian channel. If they were, their coarse reduction would give \(\operatorname{Var}(\mathbb E[U_n\mid Y])=c=q^2/(1+q)\), exactly the explained variance of the optimal linear predictor \(\delta\langle Y,\mathbf1\rangle\). Orthogonal projection would force equality with that linear predictor. The Gaussian differentiation identity would then give \(\operatorname{Cov}(U_n,X_n\mid Y)=\delta\mathbf1\) almost surely, contradicting the nonzero \(hS r_J\) term in (15). This identifies a specific channel identity omitted by the snapshot argument.

An actual posterior must also satisfy the coupled Gaussian filtering identities, the posterior-mean gradient identity, and the likelihood identities behind the matched Fisher estimate. Those requirements cannot be replaced by the snapshot inequalities checked here. This note leaves open whether their combination with Gaussian finite smooth-field limits rules out the oscillation in (12). It establishes only that the proposed positive-kernel and uniform-integrability shortcut does not itself do so.

The final construction passed [fresh independent review](posterior-kernel-review.md), including the mean MMSE bound, conditional realization, fixed-source tail, and exact incompatibility with an additive independent Gaussian channel. No commit is made.
