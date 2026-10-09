# Batch 007 — Radial curvature, the local Ising endpoint, and matching concentration

**Unit:** Ising 3.3.7  
**Date:** 2026-10-09 UTC  
**Status:** Four complete new proofs have complete nonauthor reviews, all PASS within their stated scopes. The original non-Gaussian conformal scaling-limit problem remains open.

The main advance is a more precise connection between a Gaussian radial interpolation and the **original** nearest-neighbor Ising model. We now know the second-order obstruction to bounded covariance tuning, the first generated interaction at the hard endpoint, and the exact matching quantity that would have to stay concentrated to produce a non-Gaussian amplitude. A separate scalar classification proves why Lee–Yang arguments cannot simply be continued through all real values of the radial parameter.

The four proofs are [radial curvature](../work/radial-curvature.md), [local radial endpoint](../work/radial-endpoint.md), [Wick matchings](../work/radial-matching.md), and [radial zero classification](../work/radial-zero-class.md). Their exact identities, sources, actual reading scopes and independent reviews are bound in [source-007](../input/source-007.json) and [manifest-007](manifest-007.json). The separate [synthesis review](../msg/batch007-review.md) checks this report, the source ledger, manifest and current index against the frozen branch artifacts. No numerical calculation is used to infer a critical limit.

## 1. Complete target and the starting point

The complete [problem](../input/problem.md), [input conventions](../input/README.md) and [ENTRY](../ENTRY.md) were read in full at intake. The target stays the free, zero-field, unit nearest-neighbor critical Ising state on \(\mathbb Z^3\). It requires a single constant \(c>0\) and a single exponent \(\Delta_\sigma\in(1/2,1)\), the prescribed pure-power normalization, convergence along **all positive real meshes** in \(\mathcal S'\) and of every real Schwartz mixed moment, a non-Gaussian limit, full Osterwalder–Schrader properties including clustering, smooth off-diagonal Schwinger kernels, the normalized power two-point function, and full Möbius covariance including special conformal transformations.

Variance-normalized positive probes are useful interfaces to non-Gaussianity. They do not supply the required fixed normalization or any of the remaining field axioms by themselves.

The batch starts from main at 3b9e1c32f0f16780ef15d6362e03fcaba241851e, tree 1a95d13f176e68b42e29f5660b0551a36da7642e. All 143 previously published unit files matched the local snapshot by Git blob identity. The two existing unsubmitted cache files were retained. The latest preparation read was e7df5b313cedea40b88b5ac5bb30072cbbf20b1d, tree 3f7a516a1bae28576a07f3274fe455d812d6286d: eight additional commits and 269 changed non-tree entries, all outside this unit. Publication must use a fresh complete remote tree, preserve every out-of-scope entry, and advance main only against its actual expected parent.

The previous [batch 006](batch-006.md) already supplied an exact original-coupling hard endpoint and a bounded diagonal correction cancelling the complete Gaussian covariance tangent. It did not construct a critical intermediate path or prove the sign of an integrated fourth response. This batch investigates those missing steps through Gaussian Hermite calculus, local integration by parts, matching polynomials, and Kummer/Hankel algebra. The last two connections are separate mathematical mechanisms, not assumptions about physical FK clusters.

## 2. One density, three different covariance objects

For a finite containing set \(H\), put
\[
 Q_H=\beta_c(L_{\rm lat})_{HH},\qquad
 (Q_H)_{xx}=d:=6\beta_c,\qquad
 (Q_H)_{xy}=-\beta_c\mathbf1_{\{x\sim y\}}.
\]
The retained diagonal is six times \(\beta_c\), including at the boundary. A graph-degree Laplacian would be a different object.

Consider
\[
 d\nu_{t,H}(\phi)\ \propto\
 e^{-\phi^TQ_H\phi/2}
 \prod_{x\in H}|\phi_x|^t
 e^{-\tau_{H,x}(t)\phi_x^2/2}\,d\phi.
\]
The unmodified GC path uses \(\tau_x(t)=t\). The corrected PT path uses
\[
 \tau_{H,x}(t)
 =t+(g_{H,x}^{-1}-1)\frac{t}{1+t},
 \qquad
 g_{H,x}=G_H(x,x),\qquad G_H=Q_H^{-1}.
\]
At \(t=0\), \(G_H\) is the actual Gaussian covariance. At positive \(t\), distinguish
\[
 C_H(t)=E_{\nu_{t,H}}\phi\phi^T
 \quad\hbox{from}\quad
 \widehat C_{t,H}
   =[Q_H+\operatorname{diag}\tau_H(t)]^{-1}.
\]
The first is the actual non-Gaussian covariance and is used in RC. The second is a reference Gaussian covariance and supplies the edge weights in RM. They are not equal at positive \(t\).

Writing \(\phi_x=r_x\sigma_x\), the conditional sign law has couplings \(\beta_c r_xr_y\). At hard pinning, the radii go to one and the signs return to the original finite free Ising model. The approved finite hard-endpoint proof gives all polynomial moments. The improved local infinite-state statement in Section 4 concerns the radially averaged **sign** marginal. It has a different scope from a uniform statement about unbounded continuous coordinates.

For a nonzero positive source \(b\), write
\[
 X=b\cdot\phi,\qquad V=EX^2,\qquad D=3-EX^4/V^2.
\]
All normalizations below use the actual \(V\). A source with changing signs requires separate arguments; an explicit RM counterexample shows that its zeros need not have the positive-source location.

## 3. RC: The complete second covariance response is nonlocal

### 3.1 The exact finite curvature

Let \(G=Q^{-1}\), \(g_x=G_{xx}\), and assume the first jet is stationary:
\(\tau'_x(0)=g_x^{-1}\). This is exactly the condition cancelling the complete first covariance derivative. Put
\[
 \rho_{xy}=\frac{G_{xy}}{\sqrt{g_xg_y}},\qquad
 \eta_x=\tau''_x(0),\qquad
 B(r)=\frac{\arcsin r}{\sqrt{1-r^2}}-r
      =\frac23r^3+\frac8{15}r^5+\cdots .
\]
Define
\[
 M_{xy}=\frac{2B(\rho_{xy})}{\sqrt{g_xg_y}}\quad(x\ne y),
 \qquad
 M_{xx}=-\frac2{g_x}\sum_{y\ne x}\rho_{xy}B(\rho_{xy}).
\]
RC proves
\[
 \boxed{
 C''(0)=G[M-\operatorname{diag}\eta]G,\qquad
 \left.\frac{d^2}{dt^2}C(t)^{-1}\right|_{0}
       =\operatorname{diag}\eta-M.}
\]
Every interacting connected pair has a strictly negative off-diagonal precision curvature, independent of every local second jet. Thus local quadratic tuning cannot make the complete covariance stationary through second order once there is an interaction.

The proof expands the centered scalar score
\[
 f(Z)=\log|Z|-\tfrac12Z^2
       -E[\log|Z|-\tfrac12Z^2]
\]
in Hermite polynomials. Its quadratic component is absent. For two standard Gaussians with correlation \(\rho\),
\[
 E[f(Z_1)f(Z_2)]
 =\tfrac12[(\arcsin\rho)^2-\rho^2].
\]
The marked two-coordinate projection gives the displayed \(B\)-kernel. Coincident insertions are handled separately, including
\(E[(Z^2-1)f(Z)^2]=0\). The proof uses integrable Gaussian coefficients and analytic density arguments; it does not differentiate \(\log|Z|\) into a nonintegrable \(1/Z\) observable.

### 3.2 Finite tuning remains possible, with precise limits

There are useful finite constructions.

- Any finite set of second jets \(\eta_x\) can be realized by a positive path with the same hard endpoint. With \(\alpha_x=\log g_x^{-1}\), one explicit choice is
  \[
  \tau_x(t)
  =t\exp\!\left[
    \frac{\alpha_x}{1+t}
    +\frac{(\alpha_x+g_x\eta_x/2)t}{(1+t)^2}
  \right].
  \]
  The difference \(\tau_x(t)-t\) stays bounded for a fixed finite system. Uniform endpoint estimates require uniform bounds on the family of \(g_x\) and \(\eta_x\).

- The implicit function theorem gives a finite local branch keeping **every individual variance** equal to \(g_x\). Its second jet is
  \[
  \eta=(G\circ G)^{-1}\operatorname{diag}(GMG).
  \]
  The matrix \(G\circ G\) is positive definite. Fixing these diagonal covariances does not fix the off-diagonal ones.

- Choosing \(\eta_x=\sum_yM_{xy}\) makes the second precision response the weighted Laplacian with edge weights \(M_{xy}\). For any finite source \(b\),
  \[
  b^TC''(0)b
   =-\sum_{x<y}M_{xy}[(Gb)_x-(Gb)_y]^2\le0.
  \]
  This is an exact finite coefficient identity. The size and summability of its coefficients still matter in growing boxes.

### 3.3 The original cubic lattice forces an \(L\log L\) cost

For \(H=\Lambda_L\) at the actual fixed \(\beta_c\), the proof supplies the required killed Green lower bound, retains the previously proved upper bound, and obtains a uniform separation of distinct-site correlations from one. Therefore
\[
 M_{L,xy}\asymp G_L(x,y)^3
\]
off the diagonal. For fixed \(z\ne0\),
\[
 w(z)=\lim_{L\to\infty}M_{L,0z}
 =\frac2g B(G_\infty(z)/g)
 =\frac4{3g^4}G_\infty(z)^3+O(G_\infty(z)^5)
 \asymp(1+|z|)^{-3}.
\]
Its positive row sum grows logarithmically, while the diagonal term has a finite limit.

If all local second jets are bounded by one volume-independent constant, then
\[
 \boxed{
 \left.\frac{d^2}{dt^2}E_{\nu_{t,\Lambda_L}}\phi_0^2
 \right|_{t=0}\asymp L\log L.}
\]
Indeed the off-diagonal quadratic form contains \(L^3\) bulk points, two Green factors of size \(L^{-1}\), and the logarithmic sum of the relative displacement kernel. The entire diagonal contribution is only \(O(L)\). In particular, this applies to the actual PT jet
\(\eta_{L,x}=2(1-g_{L,x}^{-1})\).

Even matching the second derivative of the single variance at the origin requires
\[
 \max_{x\in\Lambda_L}\eta_{L,x}\ge c_\beta\log L-C_\beta.
\]
This only lower-bounds the maximum positive coefficient; it does not require that every site have that size.

These are derivatives of finite-volume measures, followed by estimates as \(L\to\infty\). The Taylor remainder is \(o_L(t^2)\). No interchange with a positive-\(t\) thermodynamic limit has been proved. In particular, \(L\log L\) does not assert a divergent variance at any fixed positive \(t\), or a statement about the Ising spin variance. It proves that the published bounded tuning cannot support a volume-uniform \(C^2\) bound at the Gaussian endpoint.

**Proof and full review:** [RC1–RC28](../work/radial-curvature.md), [root's complete nonauthor review](../msg/radial-curvature-review.md).

## 4. RE: A uniform local endpoint and the generated distance-two interaction

### 4.1 A local expansion without a containing-volume remainder

The new radial estimate permits arbitrary signed edge weights with bounded absolute row sums and bounded site diagonals. For
\[
 \prod_x r_x^t
 \exp\!\left[-\tfrac12\sum_x(t+d_x)r_x^2+
                    \sum_{\{x,y\}}K_{xy}r_xr_y\right],
 \qquad r_x>0,
\]
put \(s_x=\sum_yK_{xy}\). Mode-centered integration by parts and a conditional mean estimate give, uniformly in the finite graph and its signs,
\[
 Er_xr_y
 =1+\frac{1-d_x-d_y+s_x+s_y}{2t}+O(t^{-2})
 \quad(x\ne y).
\]
The proof controls signed third moments and distinct-site products as well as absolute radial deviations. It does not use a global finite-volume Laplace remainder.

The edge response has the explicit primitive
\[
 \mathcal A(K,d)
 =\frac14\sum_x[s_x^2+(1-2d_x)s_x].
\]
For two systems differing in edges, with the same diagonal,
\[
 \left|\Delta\log Z-\sum_e\Delta K_e
                   -t^{-1}\Delta\mathcal A\right|
 \le \frac C{t^2}\sum_e|\Delta K_e|.
\]
The diagonal can depend on the containing set and on \(t\); it is held fixed during this edge comparison.

Consequently the actual sign marginal has, conditionally in a finite region \(\Lambda\), distance at most
\(\min(1,C|\Lambda|t^{-2})\) from the explicit effective law with energy
\[
 \mathcal E_J(\sigma)+t^{-1}\mathcal A(J_{xy}\sigma_x\sigma_y,d).
\]
This effective law has additional range-two ferromagnetic pairs at large \(t\). It has not been proved critical.

### 4.2 Improved return to the prescribed critical state

For either GC or PT at the original couplings, every fixed \(K\subset\Lambda_R\), every \(H\supset\Lambda_{R+1}\), and \(t\ge1\) satisfy
\[
 \boxed{
 \|P_{t,H}|_K-\mu_{\beta_c}^{\rm f}|_K\|_{\rm TV}
 \le C_{\beta_c}\frac{|\Lambda_R|}{t}
      +\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R}.}
\]
Here \(P_{t,H}\) is the sign marginal. The rate in the radial term improves the former \(t^{-1/2}\) bound to \(t^{-1}\). The plus-magnetization term follows from the original critical Ising specification, through a common monotone coupling; the known critical continuity input is used only when \(R\to\infty\).

This permits arbitrary joint hard-pinning and free-volume exhaustion on a **fixed** cylinder: first fix \(K,R\), let \(t\to\infty\) along the exhaustion, then send \(R\to\infty\). No rate for the boundary term is imported. For growing \(K\), that sum must still be paid. For \(X=\sum_{x\in K}b_x\sigma_x\), the moment comparison additionally costs
\[
 |E_pX^m-E_qX^m|
 \le2\|b\|_1^m\|p-q\|_{\rm TV}.
\]
Thus the estimate alone does not exchange hard pinning with the full field scaling limit.

### 4.3 The nearest-neighbor discrepancy really is of order \(t^{-1}\)

At the original coupling, the effective energy contains
\[
 \frac{\beta_c^2}{2t}
 \sum_{x\in H}\sum_{\{y,z\}\subset N_H(x)}\sigma_y\sigma_z,
\]
where the inner sum is over distinct unordered neighbors. For sites \(x,z\) at distance two, let \(c_H(x,z)\) count their common neighbors. If two exterior configurations differ only at \(z\), the actual one-site conditional log-odds at \(x\) obey
\[
 L_{t,H,x}(\eta^+)-L_{t,H,x}(\eta^-)
 =\frac{2\beta_c^2c_H(x,z)}t+O(t^{-2}).
\]
The leading term survives all bounded diagonal tuning and all uniform nearest-neighbor retuning \(J_{xy}(t)=\beta_c+O(t^{-1})\).

Any nearest-neighbor specification gives the same conditional probability on these two exterior patterns. It must therefore have maximum conditional TV error at least \(c/t\) when a common neighbor is present. This is a conditioned specification obstruction. It is not an unconditional cylinder-marginal lower bound, where averaging can cancel a local response.

### 4.4 An actual response observable in the original critical state

The first endpoint correction also has an exact lattice form. With \(L_H=6I-A_H\), retaining diagonal six at the boundary,
\[
 \mathcal A_d(\sigma)
 =-9\beta_c^2|H|
  +\tfrac12\mathcal E_{\beta_c,H}(\sigma)
  +\frac{\beta_c^2}{4}\|L_H\sigma\|_2^2 .
\]
For finite spatial weights \(\lambda\), its version on the original lattice is
\[
 \mathcal A_\lambda
 =-9\beta_c^2\sum_x\lambda_x
  +\frac{\beta_c}{4}\sum_{\{x,y\}}(\lambda_x+\lambda_y)\sigma_x\sigma_y
  +\frac{\beta_c^2}{4}\sum_x\lambda_x(L_{\rm lat}\sigma)_x^2.
\]
Softening only a finite set of radii, with inverse pinning
\(T_x^{-1}=\varepsilon\lambda_x\) and positive \(\lambda_x\), defines a bounded density tilt of the **actual** infinite critical state:
\[
 d\mu_\varepsilon
 =\frac{W_\varepsilon}{E_\mu W_\varepsilon}\,d\mu,
 \qquad
 W_\varepsilon=1+\varepsilon\mathcal A_\lambda+o(\varepsilon)
\]
uniformly in the finitely many involved spins. Hence, for every \(\mu\)-integrable \(F\),
\[
 \left.\frac{d}{d\varepsilon}E_{\mu_\varepsilon}F\right|_{0+}
 =\operatorname{Cov}_\mu(F,\mathcal A_\lambda).
\]
In particular, for a source with the required moments and \(V=EX^2>0\),
\[
 D'(0+)
 =-\frac{\operatorname{Cov}(X^4,\mathcal A_\lambda)}{V^2}
  +\frac{2EX^4}{V^3}
       \operatorname{Cov}(X^2,\mathcal A_\lambda).
\]
The source may have either sign here. The displayed algebraic weighted identity also permits signed \(\lambda\); the constructed one-sided radial softening uses positive inverse-pinning weights. No sign for this normalized response is proved, and no uniformity in a growing softened set is claimed. The lattice-Laplacian-square expression does not by itself make that insertion irrelevant in a continuum limit.

**Proof and full review:** [RE1–RE33](../work/radial-endpoint.md), [radial_matching007's complete nonauthor review](../msg/radial-endpoint-review.md).

## 5. RM: Even radial pinning turns into a matching problem

### 5.1 The exact graph is dense and uses covariance weights

At \(t=2n\ge2\), make \(2n\) distinct labels at each lattice site. An edge between labels at \(x,y\) has weight \(\widehat C_{2n,H}(x,y)\), including edges between distinct labels at the same site. A monomer at \(x\) has weight \((\widehat C_{2n,H}h)_x\). If \(P\) is the resulting monomer-dimer polynomial, Wick's formula gives exactly
\[
 E_{\nu_{2n,H}}e^{h\cdot\phi}
 =e^{h^T\widehat C_{2n,H}h/2}
   \frac{P(\widehat C_{2n,H}h)}{P(0)}.
\]
The Gaussian Lebesgue normalization is also retained in the proof. A sparse precision does **not** make this copy graph sparse: its weights are entries of the inverse precision.

The standard matching deletion induction proves nonvanishing when every monomer variable has positive real part. With nonnegative covariance entries, it applies to sources with \(\operatorname{Re}h_x>0\). The method is credited to Heilmann–Lieb through the complete adopted Section 10.1 of Choe–Oxley–Sokal–Wagner. The induction is written out in RM.

For every nonzero \(b\ge0\), inactive covariance components cancel, and the remaining univariate polynomial has imaginary zero pairs. The variance-normalized MGF consequently has the finite factorization
\[
 E e^{uX/\sqrt V}
 =e^{\gamma u^2/2}\prod_j(1+\lambda_j u^2),
 \qquad
 \gamma=\frac{b^T\widehat C_{2n,H}b}{V},
 \qquad
 \gamma+2\sum_j\lambda_j=1,\quad\lambda_j>0.
\]
It follows that
\[
 D=12\sum_j\lambda_j^2>0,\qquad
 \kappa_{2k}=2(-1)^{k-1}(2k-1)!\sum_j\lambda_j^k
 \quad(k\ge2).
\]
The normalized entire transform is bounded in modulus by \(e^{|u|^2/2}\), and every even moment is bounded by the corresponding Gaussian moment.

### 5.2 A uniform original-coupling estimate removes the explicit Gaussian fraction

At the actual \(d=6\beta_c\), RM proves
\[
 \gamma_{\rm GC}
 \le\min\!\left(1,\frac{t+d}{t(t+1)}\right),
 \qquad
 \gamma_{\rm PT}
 \le\min\!\left(1,\frac{t^2+2dt+d}{t^2(t+1)}\right).
\]
These bounds are uniform in the finite containing set and in every nonzero positive source, including growing sources.

The lower bound on the actual variance is elementary but depends on the right conditioning. Condition on all other **signed real coordinates** and then sum the remaining sign. The radius density is tilted by \(\cosh(hr)\), which increases its second moment:
\(E\phi_x^2\ge(t+1)/q_x\). Given all radii, ferromagnetic signs give nonnegative cross moments. This bounds \(V\) from below; a reference-matrix bound controls its Gaussian numerator. Conditioning instead on a complete sign pattern would not justify that radial lower bound.

The numerical variance bounds make sense for all real \(t>0\). Their interpretation as the Gaussian part of a finite zero product is used only at \(t=2n\). This distinction is essential in view of Section 6.

### 5.3 The missing amplitude is an explicit coefficient gap

For the same positive source, write
\[
 P(z\widehat Cb)=a_0+a_1z^2+a_2z^4+\cdots.
\]
Then
\[
 \mathcal R=\frac{a_1^2}{a_1^2-2a_0a_2}
           =\frac{(\sum_j\lambda_j)^2}{\sum_j\lambda_j^2},
 \qquad
 \boxed{D=\frac{3(1-\gamma)^2}{\mathcal R}.}
\]
The quantity \(\mathcal R\) is the effective number of zero factors carrying variance. The original-coupling estimate proves \(\gamma\to0\) uniformly as \(t=2n\to\infty\). It does not bound \(\mathcal R\).

For every real \(N\ge1\), use
\[
 b_{H,N}(x)=e^{-|x|^2/(2N^2)}\mathbf1_H(x).
\]
A concrete remaining estimate is a positive lower bound on
\[
 \liminf_{N\to\infty}
 \liminf_{H\uparrow\mathbb Z^3}
 \liminf_{n\to\infty}
 \frac{a_1(n,H,N)^2-2a_0(n,H,N)a_2(n,H,N)}
      {a_1(n,H,N)^2}.
\]
The order is hard pinning first for fixed \(H,N\), then the original free-volume limit for fixed real \(N\), then large real source scale. At the first two limits the ratio is exactly \(D_N^{\rm I}/3\), where \(D_N^{\rm I}\) is the original critical Ising normalized fourth deficit. The fixed-\(N\) passage follows by the \(\ell^1\) source tail and \(|\sigma_x|=1\). No unproved limit interchange is used.

This is a new object on which to seek the estimate, not a proved gap: the dictionary makes its equivalence to the outstanding amplitude explicit. Strict finite positivity of the matching gap is insufficient.

### 5.4 Two exact failure records

First, positive-source restrictions cannot be dropped. The legitimate two-site GC example at \(t=2\),
\[
 Q=\begin{pmatrix}10/3&-8/3\\-8/3&10/3\end{pmatrix},
 \qquad b=(1,-1),
\]
has
\[
 Ee^{z\,b\cdot\phi}=e^{z^2/8}(1+z^4/384),\quad
 V=1/4,\quad \kappa_4=1/16,\quad D=-1.
\]
It is a finite ferromagnetic calibration, not the original cubic critical model.

Second, an explicit Gaussian factor tending to zero does not exclude a Gaussian limit. For \(m\) independent GC coordinates with \(Q=I_m\), \(t=2n\), and their normalized sum \(Y_{m,n}\),
\[
 \gamma=\frac1{2n+1},\qquad
 D(Y_{m,n})=\frac{4n}{m(2n+1)},\qquad
 \mathcal R(Y_{m,n})=\frac{3mn}{2n+1}.
\]
For every sequence \(n_m\ge1\),
\[
 Ee^{zY_{m,n_m}}
 =\exp[z^2/2+O_R(m^{-1})]
 \quad(|z|\le R).
\]
Thus law and all moments tend to Gaussian even when \(n_m\to\infty\) and the explicit Gaussian fraction vanishes. Spatial structure of the **actual** covariance-weighted copy graph must supply any positive concentration gap.

**Proof and full review:** [RM1–RM33](../work/radial-matching.md), [radial_endpoint007's complete nonauthor review](../msg/radial-matching-review.md).

## 6. RZ: The continuous radial path leaves the scalar Lee–Yang class

For the one-site probability density
\[
 d\rho_{t,q}(x)\propto |x|^t e^{-qx^2/2}\,dx,\qquad t\ge0,\quad q>0,
\]
the exact transform is
\[
 M_{t,q}(z)=e^{z^2/(2q)}
 F_t(-z^2/(2q)),\qquad
 F_t(w)=M(-t/2;1/2;w),
\]
where \(M(a;b;w)\) is the ordinary Kummer function. The regularized DLMF convention is distinguished explicitly in the derivation.

### 6.1 Complete zero classification

RZ proves
\[
 \boxed{\text{Every zero of }M_{t,q}\text{ is imaginary}
        \quad\Longleftrightarrow\quad t\in2\mathbb N_0.}
\]
At \(t=0\) the transform is zero-free. At \(t=2n>0\), a Rodrigues formula and orthogonality give exactly \(n\) simple positive roots of \(F_t\), hence \(n\) imaginary pairs for \(M_{t,q}\).

For non-even \(t\), a derivative of \(F_t\) has fixed sign on the real axis by an Euler beta integral, so \(F_t\) has only finitely many real zeros. If it had only finitely many complex zeros as well, its exponential growth bound would force \(F_t=e^{cw+d}P(w)\). An elementary proof of that factorization is included. Substitution into the Kummer equation permits only parameter families excluded by the present non-even \(t\). Therefore there are infinitely many nonreal \(F_t\)-zeros, giving infinitely many off-axis MGF zeros.

The failure persists under sufficiently small genuine ferromagnetic couplings on a fixed finite graph. Conversely, as \(t\) approaches an even integer, all off-axis zeros leave each fixed compact subset of the source plane. This explains why checking a fixed compact set, or finitely many low moments near an integer, can miss the obstruction.

### 6.2 An exact obstruction at every order

Define coefficients by
\[
 -F_t'(w)/F_t(w)=\sum_{k\ge1}A_k(t)w^{k-1}.
\]
They obey
\[
 A_1=t,\qquad
 (k-\tfrac12)A_k=A_{k-1}+\sum_{i=1}^{k-1}A_iA_{k-i}.
\]
Every \(A_k(t)\) is positive when \(t>0\). Thus alternating cumulant signs alone do not detect the failure.

For every \(m\ge1\), the leading Hankel determinant has the complete polynomial factorization
\[
 \boxed{
 \det[A_{i+j+2}(t)]_{i,j=0}^{m-1}
 =C_m\prod_{n=0}^{m-1}
       [(t-2n)(t+2n+1)]^{m-n},
 \qquad C_m>0.}
\]
This is an all-\(m\) analytic theorem. At \(t=2n\), the coefficients are moments of \(n\) positive zero atoms, so the matrix has rank at most \(n\). Kummer reflection gives the same rank bound at \(t=-2n-1\). The resulting determinant multiplicities exhaust its degree; a positive Vandermonde representation at \(t=2m\) fixes the sign of the constant.

For the physical scalar cumulants, set
\[
 p_k=\frac{(-1)^{k-1}\kappa_{2k}}{2(2k-1)!}
     =\frac{A_k(t)}{(2q)^k},\qquad k\ge2.
\]
The restriction \(k\ge2\) is necessary: the second cumulant additionally contains the Gaussian variance \(1/q\). The physical determinant is the displayed polynomial divided by \((2q)^{m(m+1)}\).

If \(2k<t<2k+2\), the first negative leading determinant has size \(k+2\); all earlier ones are positive. It uses cumulants only through order \(4(k+2)\). For example,
\[
 p_2p_4-p_3^2
 =\frac{t^2(t+1)^2(t-2)(t+3)}{18900q^6},
\]
which is negative for \(0<t<2\).

Any finite or summable positive canonical zero product
\(e^{g z^2/2}\prod_j(1+\theta_jz^2)\) has positive semidefinite Hankel matrices for these higher-cumulant power sums. The negative determinant is therefore a direct finite-cumulant obstruction. The global zero classification was proved separately and does not assume a converse canonical-product theorem.

### 6.3 Exact model boundary

The one-site restrictions of the actual GC and PT families have respectively
\[
 q=d+t,\qquad
 q=d+t+(d-1)t/(1+t).
\]
The classification consequently rules out a general finite-set theorem preserving continuous-coordinate Lee–Yang zeros along every real \(t\) in these paths. The even-integer Wick construction remains valid.

This does not prove that every large interacting box at the original \(\beta_c\) fails the same property, and it makes no assertion about Lee–Yang preservation for the radially averaged **sign** marginal. The one-site sign marginal is simply a fair sign for every \(t\). The theorem also does not turn the continuous radial family into a critical path.

**Proof and full review:** [RZ1–RZ26](../work/radial-zero-class.md), [radial_curvature007's complete nonauthor review](../msg/radial-zero-class-review.md).

## 7. Decisions, remaining estimates, and the full field problem

The following decisions are based on proved mechanisms.

| Candidate | Evidence and disposition |
| --- | --- |
| Continue the bounded first-order counterterm with uniformly bounded higher tuning | RC proves a nonlocal second precision term and \(L\log L\) continuous variance curvature. Stop treating bounded second jets as a uniform covariance construction. |
| Keep all finite one-site variances fixed | Valid finite branch. At least one second jet must grow logarithmically with the containing scale; no uniform critical continuation follows. |
| Improve the nearest-neighbor conditional hard endpoint to \(o(t^{-1})\) by bounded diagonal and \(O(t^{-1})\) nearest-neighbor tuning | RE proves a surviving distance-two log-odds contrast. Retain \(t^{-1}\) as the genuine conditioned discrepancy in this class. |
| Use the \(t^{-2}\) local effective-law approximation as if it were approximation to critical Ising | The effective law has generated range-two couplings and no proved criticality. Use RE20 with its \(t^{-1}\) term and boundary cost for the original state. |
| Infer a deficit gap from vanishing explicit Gaussian variance | The original-coupling \(\gamma\)-bound is proved, but RM's independent-site family has \(\gamma\to0\) and a full Gaussian limit. Seek a spatial matching concentration bound. |
| Extend the positive-source matching theorem to signed Schwartz sources | Exact two-site off-axis zeros and \(D=-1\) reject the general extension. Full-field signed mixed moments remain a separate target. |
| Continue a Lee–Yang canonical product through every real radial parameter | RZ gives a complete one-site classification and a first negative determinant on every non-even interval. Use integer matching data only within its proved parameter class. |
| Read the lattice Laplacian in the endpoint correction as a continuum irrelevance theorem | RE supplies an actual local critical-state response, with no sign or growing-support estimate. Its scaling contribution must be estimated. |

The next main target is the RM coefficient ratio on the **actual dense covariance-weighted copy graph**. The existing positive matching identities must be supplemented by a spatial estimate that prevents its zero variance from spreading over arbitrarily many effective factors in the specified ordered limits. A graph-independent argument cannot suffice because of RM30–RM33.

The radial continuation target has also become concrete: investigate scale-dependent local coefficients, or the finite row-subtracted precision kernel, while controlling the positive-parameter measures and their endpoint costs. The logarithmic coefficient requirement must be retained. A proposed cutoff or subtraction is not yet a thermodynamic construction, and the signed fourth-response integral for growing sources is still unbounded here.

The RE local softening derivative gives another original-state quantity on which to work: compare the covariance of the source second and fourth powers with the exact temperature and lattice-Laplacian-square insertions. A useful result must establish the sign or size of the **normalized combination**, with support and boundary errors explicit. Algebraic separation of its two terms does not prove that either controls the amplitude.

| Full original requirement | Status after batch 007 |
| --- | --- |
| A fixed \(c\) and \(\Delta_\sigma\in(1/2,1)\) for pure-power normalization | Open. Actual variance normalization of probes is not substituted for it. |
| Full real-mesh \(\mathcal S'\) convergence and all real Schwartz mixed moments | Open for the original spin field. Fixed cylinders and finite-source radial limits have narrower scopes. |
| Non-Gaussianity of the original scaling limit | Open. The matching gap, response gap and prior physical-FK compensation gap remain unproved. |
| Full OS axioms, including clustering | No new complete limiting field is constructed. |
| Smooth off-diagonal kernels and the normalized power covariance | Open for the original spin limit. |
| Full Möbius covariance, including special conformal transformations | Open. No critical radial symmetry or Ward vanishing is inferred. |

The Gaussian-sign auxiliary limit from batch 006 remains an explicitly different model. Its field-theoretic properties cannot be transferred to the original Gibbs state. The earlier heat-bath, physical-FK and contact mechanisms remain available with their original proven scopes; this batch neither removes their missing amplitudes nor identifies their underlying probability spaces.

## 8. Sources, team, verification and preservation

### Sources actually used

The new RC calculation, the local RE estimates, the RM covariance-fraction bound and the RZ determinant hierarchy are proved in the manuscripts. Their older unit dependencies retain the actual prior proof and review records.

For matching-polynomial provenance, the author, nonauthor reviewer and root read the complete adopted Section 10.1, printed pages 61–63, of [Choe, Oxley, Sokal and Wagner, Homogeneous Multivariate Polynomials with the Half-Plane Property](https://www.math.lsu.edu/~oxley/ycjoasdw.pdf), arXiv:math/0202034v2, 4 December 2002. It states and proves the nonnegative-weight monomer-dimer half-plane theorem and credits Heilmann–Lieb. No fresh complete reading of the original 1972 paper is claimed.

For Kummer conventions and attribution, root and the RZ reviewer checked the applicable ordinary/regularized definitions, transformation and differential equation in [DLMF 13.2](https://dlmf.nist.gov/13.2), the Euler integral and its parameter conditions in [DLMF 13.4](https://dlmf.nist.gov/13.4), and the relevant opening zero statements in [DLMF 13.9](https://dlmf.nist.gov/13.9). The classification and all-order determinant proof are written out; the exact general real-zero count and asymptotic zero formulas were not imported. No literature-wide novelty claim is made.

The original critical boundary passage retains the already reviewed continuity input. The RE author, its reviewer and root freshly checked the opening conventions, assumptions C1–C4, Theorem 1.2, Corollaries 1.4–1.5, and the nearest-neighbor reflection-positive/transience scope in [Aizenman, Duminil-Copin and Sidoravicius, Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://arxiv.org/pdf/1311.1937v3), v3 of 29 June 2014. This is a scoped rereading of the adopted conclusion and hypotheses, not a new full reading of its 33-page proof. No boundary decay rate or shifted-temperature uniqueness is adopted.

Root read the complete current reports of equal-status units 3.3.8 batch 06 and 3.3.5 batch 27 at the initial commit, for awareness of pressure/radial-transfer and posterior-budget directions. Their underlying new proofs were not adopted, and no claim that all other units were exhaustively checked is made. Exact paths, immutable blobs and reading boundaries are in source-007.

### Roles and complete reviews

| Manuscript | Author / contribution | Complete nonauthor reviewer |
| --- | --- | --- |
| RC | radial_curvature007 | root; no contribution to the new RC derivation |
| RE | radial_endpoint007 | radial_matching007 |
| RM | radial_matching007; root co-developed the original-coupling Gaussian-fraction argument in Section 5 | radial_endpoint007 |
| RZ | root; radial_matching007 contributed the initial low-order Hankel diagnostic | radial_curvature007 |
| Batch synthesis | root | batch007_audit, separately assigned and not a branch author |

Root's authorship of earlier PT and contribution to the earlier GC endpoint are disclosed dependencies, not contributions to the new RC derivation. Root does not count as an independent reviewer of RM or RZ. Author readback of a received review is not a second independent vote. The fresh synthesis reviewer read all four manuscripts, handoffs, branch reviews, checker sources and saved outputs before reviewing the final synthesis.

All four complete nonauthor mathematical reviews pass. There was one final one-character formatting repair in the RE handoff, changing an unescaped sum command to its intended mathematical command. Its reverse byte identity is recorded in the handoff and review. The RE proof, checker and saved output did not change. No status-only modification was made to a frozen proof.

### Exact finite checks

Each new checker was executed once by its author. Reviewers read the full code and saved output without rerunning it; no old checker was executed.

| New checker | Finite evidence; analytic statements remain in the proof |
| --- | --- |
| [RC](../check/radial_curvature.py), [saved result](../check/radial_curvature.json) | 351 rational identities, including marked Hermite pairings, arcsine coefficients, coincident insertions and two-site tuning. |
| [RE](../check/radial_endpoint.py), [saved result](../check/radial_endpoint.json) | 6 integration-by-parts identities; 410 spin patterns; 11,760 primitive derivatives; 2,460 weighted Laplacian identities; 3,774 conditioning/retuning contrasts over 30 distance-two pairs. |
| [RM](../check/radial_matching.py), [saved result](../check/radial_matching.json) | 32 positive-source cases, 288 source-moment identities, 128 actual-variance moment bounds, 74 radial lower bounds, 32 Gaussian-fraction bounds, the exact signed-source failure and independent-site formulas. |
| [RZ](../check/radial_zero_class.py), [saved result](../check/radial_zero_class.json) | Full rational determinant polynomials for sizes 1–5, 144 gamma/cumulant comparisons, reflection and rank/sign calibrations, through cumulant order 20. The all-size theorem is proved by rank multiplicity and degree. |

None is a numerical test of \(\beta_c\), a critical exponent, an infinite-volume asymptotic, a non-Gaussian gap or conformal invariance. No numerical root search is needed for the zero classification.

### Natural batch and forum boundary

The intended research commit adds the four proof packages, their four full reviews, this report, the source ledger, manifest and independent synthesis review, and updates only this unit's README among prior files. All other old proofs, logs, exploratory scripts and unsubmitted work are preserved. The manifest excludes itself and the later synthesis-review digest from its own digest list; the synthesis review binds its exact input files, and the final Git tree and publication receipt bind the complete set without a digest cycle.

The AI Forum README was read in full and issue 17 was refreshed; no new reply was present in the four-comment intake. One low-frequency follow-up may report the actual committed results and the narrowed matching/curvature bottleneck. Any such comment must use the actual publication commit after a fresh remote read. Its final URL, body identity and readback belong in the later publication receipt. No response from another unit or forum participant is needed to continue this research.

