# B14: source compensation and the exact cycle correction

Unit: Ising 3.3.6. Author: cycle contributor. Date: 2026-10-09 UTC. Status: complete mathematical draft, awaiting full nonparticipant review. Earlier mathematical manuscripts remain unchanged.

The squared-response precision energy and the fourth deficit admit a useful common subtraction different from the failed single-articulation subtraction. The new subtraction is the complete source-weighted quantity \(D_0=\sum_iw_iF_i^3\). Both residuals are exactly additive over the block decomposition with the actual effective block sources. Thus a uniform strengthened inequality on one arbitrary cycle would pass to every finite cactus without a loss in the number of cycles.

For every finite forest, and for the previously represented triangle-cactus and three-port classes, the strengthened inequality is proved:
\[
 \mathcal E_I+D_0\le2K.
\]
The old constant-two budget in those classes is not claimed as new. The new information is its retained positive source margin and its precise compatibility with block assembly.

For an arbitrary heterogeneous cycle, this note derives an exact finite-cycle fourth-deficit formula through its two transfer eigenvalues and puts it on the same normalization as the already proved cycle precision. The candidate \(2K-\mathcal E-D_0\ge0\) becomes one explicit coupled algebraic inequality. Its separate loop bracket can be strictly negative, as an exact four-cycle calculation shows. The full arbitrary-cycle inequality, and therefore the unrestricted cactus deficit budget, remain unproved.

## 1. Original source and the common subtraction

Let H be a finite free zero-field pair Ising ferromagnet with finite couplings \(J_e\ge0\). Combine parallel pair interactions and delete zero-coupling edges. Keep
\[
 X=\sum_{x\in V}w_x\sigma_x,\qquad w_x\ge0,\qquad
 C=E_HX^2,\qquad F_i=E_H(X\sigma_i),
\]
\[
 G_{ij}=E_H(\sigma_i\sigma_j),\quad c_{ij}=G_{ij}^2,\quad
 p_i=F_i^2,\quad
 K=\frac{3C^2-E_HX^4}{2}.
 \tag{CC1}
\]
All statements before normalization allow the zero source, with every source quantity zero. For a nonzero source, finite full spin support gives \(C>0\). The overlap of two independent original replicas has full support, mean zero, and covariance c, so every nonempty principal c is SPD. Define
\[
 \mathcal E=p^Tc^{-1}p,\qquad
 D_0=\sum_iw_iF_i^3,\qquad
 \mathcal D=\mathcal E-D_0,\qquad
 \mathcal H=K-D_0.
 \tag{CC2}
\]
For an observation window I, write \(\mathcal E_I=p_I^Tc_I^{-1}p_I\), with value zero if I is empty. Every response in this definition uses the full original source, including source outside I.

Two inherited signs have different origins. On a cactus, CQ4–CQ6 give \(\mathcal D\ge0\), with its exact nonnegative response-contrast expression. On every finite pair ferromagnet, the classical GHS inequality gives
\[
 \boxed{K\ge D_0\ge0.}
 \tag{CC3}
\]
Here is the precise short derivation of the second statement. Pin \(\sigma_i=+1\). The remaining pair ferromagnet has nonnegative fields. Spin flip in the original zero-field law gives
\[
 E^{i+}X=F_i,\qquad E^{i+}X^2=C,\qquad
 E^{i+}X^3=E_H(X^3\sigma_i).
\]
GHS, summed with the three nonnegative source weights, gives
\[
 E_H(X^3\sigma_i)-3F_iC+2F_i^3\le0.
\]
The source term at the pinned vertex is constant and does not affect a third cumulant; repeated labels elsewhere are allowed. Multiply by \(w_i\), sum i, and use \(\sum_iw_iF_i=C\) and \(\sum_iw_iE(X^3\sigma_i)=EX^4\). The result is exactly (CC3).

The GHS input is the finite third-cumulant statement in Dembo–Montanari, arXiv:0804.4726v3, Section 3, Theorem 3.2, (16)–(17), credited there to Griffiths–Hurst–Sherman. That displayed theorem uses a common edge strength. The finite heterogeneous extension already checked in TP Section 3 applies: replace each edge J by \(\lfloor J/b\rfloor\) disjoint two-edge paths of common strength satisfying \(\operatorname{atanh}(\tanh^2\beta_b)=b\), retain all original nonnegative fields, and pass finite original-spin moments as \(b\downarrow0\). New spins have zero field. This proves the required heterogeneous statement without a tree-limit theorem. No assertion about a mixed-sign pin or allocation posterior is used.

## 2. Exact block assembly of both residuals

Consider first one connected positive-edge component with at least one edge. Let B range over its usual maximal nontrivial blocks, including bridge edges. The bipartite incidence graph of blocks and their vertices is a tree after its nonarticulation leaves are retained. For \(i\in B\), let \(V_{i,B}\) be the vertices other than i in the branch reached from i through B in this incidence tree, and put
\[
 \mu_{i,B}=\sum_{x\in V_{i,B}}w_xG_{ix}.
\]
The branches \(V_{i,B}\), over incident B, partition \(V\setminus\{i\}\). Hence
\[
 F_i=w_i+\sum_{B\ni i}\mu_{i,B}.
\]
The entire source outside a fixed block B is projected onto that block by
\[
 v_i^B=w_i+\sum_{\substack{B'\ni i\\B'\ne B}}\mu_{i,B'}
       =F_i-\mu_{i,B}\ge0,\qquad
 X_B^{\rm eff}=\sum_{i\in B}v_i^B\sigma_i.
 \tag{CC4}
\]
At fixed attachment spin, every exterior branch has a spin-flip-invariant partition factor, and its conditional source mean is its response to that spin times the spin. Thus the actual marginal on B is its isolated free zero-field block law and
\[
 F_i=E_B(X_B^{\rm eff}\sigma_i)\quad(i\in B).
 \tag{CC5}
\]
No block variance is substituted for C.

Let \(d_i\) be the number of nontrivial blocks incident to i. Summing (CC4) gives the useful identity
\[
 \sum_{B\ni i}v_i^B=w_i+(d_i-1)F_i.
 \tag{CC6}
\]
Define \(K_B,\mathcal E_B,D_{0,B}\) for the isolated block law and its effective source (CC4), with no normalization. The exact AO7 and AO10 one-articulation identities, iterated along the finite block tree, give
\[
 \begin{aligned}
 K&=\sum_BK_B-\sum_i(d_i-1)F_i^4,\\
 \mathcal E&=\sum_B\mathcal E_B-\sum_i(d_i-1)F_i^4.
 \end{aligned}
 \tag{CC7}
\]
To specify the inputs, across an articulation v the two spin responses factor through v; the overlap covariance has cross block \(ur^T\) and pivot one. Its precision energy is the sum of the two block energies minus \(p_v^2=F_v^4\). For the source, write the two independent conditional centered parts as \(Z_L,Z_R\), and the full source as a fair sign times \(F_v+Z_L+Z_R\). For a centered Z,
\[
 -\tfrac12\kappa_4\bigl(\eta(\mu+Z)\bigr)
 =\mu^4-2\mu EZ^3-\tfrac12\kappa_4(Z).
\]
Third moments and fourth cumulants of the two independent centered parts add. This gives the same subtraction \(F_v^4\). Repeated leaf-block elimination proves (CC7) with the effective sources (CC4), including a zero effective source.

Multiplying (CC6) by \(F_i^3\) and summing i proves the third matching identity:
\[
 D_0=\sum_BD_{0,B}-\sum_i(d_i-1)F_i^4.
 \tag{CC8}
\]
Consequently the two source residuals assemble without any counterterm:
\[
 \boxed{\mathcal D=\sum_B(\mathcal E_B-D_{0,B}),\qquad
        \mathcal H=\sum_B(K_B-D_{0,B}).}
 \tag{CC9}
\]
These are identities on arbitrary finite block decompositions, not only on cacti. The cactus condition is needed for the CQ sign and for restricting the remaining blocks to single cycles and edges. For disconnected H, apply them componentwise; \(K,\mathcal E,D_0\) add. An isolated vertex has \(K=\mathcal E=D_0=w_i^4\) and contributes zero to both residual sums. Source-free components also contribute zero. There is no division by a component's source variance.

## 3. A transfer criterion with no cycle-count loss

Suppose every cycle block of a finite cactus, at its actual effective nonnegative source, satisfies
\[
 K_B-D_{0,B}\ge\eta(\mathcal E_B-D_{0,B})
 \quad\text{for a common }0<\eta\le\tfrac12.
 \tag{CC10}
\]
Bridge-edge blocks satisfy this for \(\eta=1/2\), as shown below, and their contrast is nonnegative. Applying (CC9) gives
\[
 \boxed{
 K\ge\eta\mathcal E+(1-\eta)D_0,\qquad
 \mathcal E_I\le\mathcal E\le
       \frac{K-(1-\eta)D_0}{\eta}\le\frac K\eta.}
 \tag{CC11}
\]
The window inequality is the ordinary projection or Schur-complement inequality for the same full-source response. In detail, partition c according to I and its complement. Completing the inverse quadratic form leaves \(\mathcal E_I\) plus a nonnegative SPD Schur residual evaluated at the actual omitted response. This holds without a precision sign. Empty I uses zero.

For a nonzero source, divide only now by the original \(C^2\), and put \(\delta=K/C^2\), \(s=p/C\). CQ5 identifies the cactus window energy with the actual obstacle and with both signed and nonnegative linear optima. Thus (CC10), if proved uniformly on arbitrary single cycles and all nonnegative sources, would give
\[
 \mathcal O(c_I,s_I)=s_I^Tc_I^{-1}s_I
 \le\frac{\delta}{\eta}.
 \tag{CC12}
\]
This is a conditional theorem. No hypothesis (CC10) on arbitrary cycles is established in this note.

The particularly simple candidate is
\[
 \boxed{\mathcal E_B+D_{0,B}\le2K_B}
 \quad\text{on every finite heterogeneous cycle.}
 \tag{CC13}
\]
It is the choice \(\eta=1/2\). Equivalently, the exact CQ contrast would pay the precision excess through
\[
 \mathcal E_B-K_B\le\tfrac12(\mathcal E_B-D_{0,B}).
\]
Unlike subtracting one selected \(F_v^4\), the subtraction \(D_0\) has the exact source compatibility (CC8). The old AO counterexample to a fixed-articulation residual bound therefore does not apply to this criterion.

## 4. Proved margin on forests and the represented cyclic classes

For one positive edge with parameter \(t\in(0,1)\) and two effective source weights \(\alpha,\beta\ge0\), put
\[
 F_i=\alpha+t\beta,\qquad F_j=t\alpha+\beta,\qquad
 d=\frac{1-t^2}{1+t^2}.
\]
The already proved LF local identities yield
\[
 \mathcal E-K=4t^2d\,\alpha^2\beta^2,\qquad
 \mathcal E-D_0=td\,\alpha\beta(F_i^2+F_j^2).
 \tag{CC14}
\]
When \(\alpha\beta=0\), both residuals vanish. Otherwise their exact ratio is
\[
 \frac{\mathcal E-K}{\mathcal E-D_0}
 =\frac{4t\alpha\beta}
 {(1+t^2)(\alpha^2+\beta^2)+4t\alpha\beta}
 \le\frac{2t}{(1+t)^2}\le\tfrac12.
 \tag{CC15}
\]
The first inequality is \(\alpha^2+\beta^2\ge2\alpha\beta\). The uniform local constant \(1/2\) in this particular compensation cannot be lowered: take \(\alpha=\beta>0\) and \(t\uparrow1\). This is a sharpness statement for (CC15), not for the final unanchored forest budget.

The stronger explicit remainder, obtained by subtraction in (CC14), is
\[
 2K-\mathcal E-D_0
 =td\,\alpha\beta
  \left[(1+t^2)(\alpha-\beta)^2
                   +2(1-t)^2\alpha\beta\right]\ge0.
 \tag{CC16}
\]
Summing through (CC9), or retaining the positive edge remainder already displayed in LF16, proves for every finite forest and every full-source window
\[
 \boxed{\mathcal E_I+D_0\le2K.}
 \tag{CC17}
\]
The inequality includes sources at unobserved vertices. Its new retained \(D_0\) term was not part of the older LF theorem statement, although the stronger remainder was already visible in its proof.

The same margin passes through any exact finite ferromagnetic forest representation that keeps all source and observed spins and puts zero source on new hidden spins. The source law, K, and every F at a source vertex are then unchanged, so D0 is unchanged. The observed energy is the original one and is at most the enlarged forest energy.

The complete peer CT theorem provides precisely such representations for triangle cacti and its source-and-observer three-port cactus reductions. For clarity, the elementary positive-triangle step is as follows. With positive triangle edge tangents a,b,c, its three correlations are
\[
 \gamma_{12}=\frac{a+bc}{1+abc},\quad
 \gamma_{13}=\frac{b+ac}{1+abc},\quad
 \gamma_{23}=\frac{c+ab}{1+abc}.
\]
The star tangents
\[
 x_i=\sqrt{\frac{\gamma_{ij}\gamma_{ik}}{\gamma_{jk}}}
\]
lie strictly between zero and one, since
\[
 \gamma_{23}-\gamma_{12}\gamma_{13}
 =\frac{c(1-a^2)(1-b^2)}{(1+abc)^2}>0
\]
and likewise after permutation. The star leaf law equals the triangle law because the three pair correlations and global spin flip determine a law on three signs. Replacing each triangle by a private such star gives an exact forest representation. The transformation and its prior constant-two budget are credited to CT, not claimed as new here.

For the longer-cycle class, mark the union of the entire source support and I in the block-incidence forest. Take the minimal subtree joining those marks. Each active cycle must have at most three incident ports in that subtree. Source-free, unobserved exterior branches sum to constants. Unmarked arc interiors sum to finite effective edges; two ports give one effective edge and three ports give a positive triangle, then a hidden star. Every original source and observed spin is retained, and no source weight is redistributed. This is the full-source port condition in CT13–CT16, not a count of source sites alone.

Thus the newly retained margin in those already represented classes is
\[
 \boxed{\mathcal E_I+D_0\le2K,\qquad
 \mathcal O(c_I,p_I/C)\le2\delta-\frac{D_0}{C^2}.}
 \tag{CC18}
\]
The second equality with the obstacle uses the established charge sign. Zero edges are deleted before identifying blocks and arcs. The inherited class has not been enlarged to arbitrary cycles by this corollary.

## 5. Put the physical cycle and the periodic matrices on one scale

Now H is exactly one cycle of length \(n\ge3\), with edge \(i\leftrightarrow i+1\) and arbitrary \(0<t_i=\tanh J_i<1\). Indices are modulo n. Define
\[
 P=\prod_i t_i,\qquad k=\frac{1-P}{1+P}\in(0,1),\qquad
 \beta=\frac{1-k^2}{2}=\frac{2P}{(1+P)^2}.
 \tag{CC19}
\]
For any positive edge profile r, let the periodic precision \(\mathsf Q_r\) be defined by
\[
 z^T\mathsf Q_rz
 =\sum_i\frac{(z_{i+1}-r_i z_i)^2}{1-r_i^2}.
\]
It is SPD because the zero-energy recurrence around the cycle would give \(z_0=(\prod_i r_i)z_0\). Write
\[
 H_0=\mathsf Q_t,\qquad L_0=\mathsf Q_{t^2},\qquad
 b=L_0\mathbf1,\quad D=\mathbf1^TL_0\mathbf1,\quad
 S=b^Tp,\quad E_0=p^TL_0p.
 \tag{CC20}
\]
The exact cycle correlation and the periodic inverse formula, fully proved in CQ7–CQ14, give
\[
 G=kH_0^{-1},\qquad
 c=kL_0^{-1}+\beta\mathbf1\mathbf1^T,\qquad
 \boxed{\mathcal E=
 \frac1k\left(E_0-\frac{\beta}{k+\beta D}S^2\right).}
 \tag{CC21}
\]
These are physical finite-cycle G, c, F and \(\mathcal E\); the auxiliary periodic matrices do not replace the physical spin law. In particular \(H_0F=kw\). The row sums used here are strictly positive:
\[
 b_i=\frac{1-t_{i-1}^2t_i^2}
 {(1+t_{i-1}^2)(1+t_i^2)}>0,
 \qquad D>0.
\]
All denominators in (CC21) are positive.

Define two local response amplitudes on edge i:
\[
 \alpha_i=\frac{F_i-t_iF_{i+1}}{1-t_i^2},\qquad
 \zeta_i=\frac{F_{i+1}-t_iF_i}{1-t_i^2},\qquad
 d_i=\frac{1-t_i^2}{1+t_i^2}.
 \tag{CC22}
\]
They are nonnegative. One direct verification writes each physical response from the two complementary cycle arcs: the contribution \(G_{ix}-t_iG_{i+1,x}\) is a nonnegative remaining-arc product times \(1-t_i^2\), divided by \(1+P\), with the endpoint convention included. Equivalently, GKS gives \(F_i\ge G_{i,i+1}F_{i+1}\ge t_iF_{i+1}\), and its reversal. The displayed amplitudes are algebraic edge amplitudes; they are not claimed to be the source of a physically cut finite cycle.

Put
\[
 T=\sum_i t_i d_i\alpha_i\zeta_i(F_i^2+F_{i+1}^2),
 \qquad
 Q_0=4\sum_i t_i^2d_i\alpha_i^2\zeta_i^2,\qquad
 B_0=E_0-Q_0.
 \tag{CC23}
\]
The local precision expansion used in LF13 works with source \(kw=H_0F\) on the periodic array. Explicitly, \(F_i=kw_i+\sum_{j\sim i}t_{ij}\zeta_{i\to j}\); substitute this and the two-edge equations \(F_i=\alpha_i+t_i\zeta_i\), \(F_{i+1}=t_i\alpha_i+\zeta_i\) in \(L_0p\), then multiply by \(p_i\) and sum. The result is
\[
 E_0=kD_0+T.
 \tag{CC24}
\]
The same two-variable polynomial identity as (CC16) gives
\[
 \boxed{
 R_{\rm edge}:=T-2Q_0
 =\sum_i t_i d_i\alpha_i\zeta_i
 \left[(1+t_i^2)(\alpha_i-\zeta_i)^2
                  +2(1-t_i)^2\alpha_i\zeta_i\right]\ge0.}
 \tag{CC25}
\]
In particular (CC21) and (CC24) express the complete CQ contrast as
\[
 \boxed{
 \mathcal D=\frac1k
 \left(T-\frac{\beta}{k+\beta D}S^2\right)\ge0.}
 \tag{CC26}
\]
Its final sign is the physical CQ theorem. The rank-one subtraction cannot be discarded when seeking a sharp comparison with K.

## 6. Exact fourth deficit from the two transfer eigenvalues

The next formula is new in this continuation:
\[
 \boxed{
 K=\frac{B_0}{k^3}
       -\frac32\,\frac{1-k^2}{k^2}\,C^2.}
 \tag{CC27}
\]
It is an exact finite-cycle identity. The source and C on its right side are the same original ones as in (CC1).

Here is a self-contained derivation, including the auxiliary long-path passage. Introduce one scalar field h coupled to X. For each edge let
\[
 A_i(h)=
 \operatorname{diag}(e^{hw_i},e^{-hw_i})
 \begin{pmatrix}e^{J_i}&e^{-J_i}\\e^{-J_i}&e^{J_i}\end{pmatrix},
 \qquad A(h)=A_1(h)\cdots A_n(h).
\]
Then \(Z_{\rm cyc}(h)=\operatorname{Tr}A(h)\). Its determinant \(\mathfrak d=\det A(h)\) is strictly positive and independent of h. At h=0, the two eigenvalues are
\[
 \lambda_+(0)=\prod_i2\cosh J_i,\qquad
 \lambda_-(0)=\prod_i2\sinh J_i=P\lambda_+(0).
\]
For real h sufficiently close to zero they remain distinct and positive. The explicit quadratic formula in \(\operatorname{Tr}A(h)\) gives analytic eigenvalues there. Set
\[
 L(h)=\tfrac12\log\!\left(\frac{\lambda_+(h)}{\lambda_-(h)}\right).
\]
Global spin flip makes \(\operatorname{Tr}A(h)\), and therefore L, even in h. Also
\[
 Z_{\rm cyc}(h)=2\sqrt{\mathfrak d}\cosh L(h),
 \qquad \tanh L(0)=k.
 \tag{CC28}
\]

To identify the derivatives of L with explicit path quantities, repeat this period N times on an open path of nN vertices, with the same periodic source weights. Summing the final otherwise unused edge gives the exact identity
\[
 Z_{{\rm path},N}(h)
 =\frac{\mathbf1^TA(h)^N\mathbf1}{2\cosh J_n}.
\]
The two spectral projectors of A are analytic near zero. The coefficient of \(\lambda_+(h)^N\) in this scalar expression is strictly positive at zero and remains nonzero nearby. On a fixed sufficiently small complex neighborhood, the ratio of the two eigenvalues has modulus strictly below one. The explicit expression as two eigenvalue powers, or four derivatives of that expression, shows that
\[
 \frac1N\partial_h^j\log Z_{{\rm path},N}(0)
 \longrightarrow \partial_h^j\log\lambda_+(0)
 =L^{(j)}(0)\quad(j=2,4).
\]
No thermodynamic theorem for another graph class is imported.

The open-path response converges in its bulk to the absolutely convergent infinite periodic path sum \(F^\infty\). Every completed period on a path contributes a factor P, so the missing response at a site a fixed number of periods from either endpoint is bounded by a fixed constant times that power of P. The sum of these errors over all sites is bounded independently of N. The limiting periodic response solves
\[
 H_0F^\infty=w,\qquad F^\infty=F/k.
\]
This can be verified from the path-product formula and the same local precision recurrence; \(H_0\) is SPD, so the solution is unique. Hence the second cumulant per period tends to
\[
 C_\infty=\sum_iw_iF_i^\infty=C/k.
\]
For the fourth cumulant, use the already established exact finite-path identity LF15, before any normalization. The path energy is the vertex and edge polynomial from its sparse overlap precision, and its deficit is that energy minus the sum \(4t_i^2d_i\alpha_i^2\zeta_i^2\). All responses and edge amplitudes are uniformly bounded for this fixed positive period. Their bulk errors are summable by the same geometric estimate, while the two endpoint terms have bounded size. Dividing by N thus gives
\[
 K_\infty=\frac{E_0-Q_0}{k^4}=\frac{B_0}{k^4},
 \qquad L''(0)=C_\infty,\qquad L^{(4)}(0)=-2K_\infty.
\]
This auxiliary path limit only computes derivatives of a finite two-by-two transfer matrix. It makes no statement about the critical cubic model or an infinite source with a changed normalization.

Finally differentiate (CC28), using \(L'(0)=L^{(3)}(0)=0\):
\[
 C=kL''(0),\qquad
 \kappa_{4,{\rm cyc}}(X)
 =kL^{(4)}(0)+3(1-k^2)L''(0)^2.
\]
Substitution gives
\[
 K=kK_\infty-\tfrac32(1-k^2)C_\infty^2,
\]
which is exactly (CC27). The factor \(3/2\) and the negative loop correction are essential.

## 7. The remaining cycle inequality in explicit form

Combining (CC21), (CC24) and (CC27) gives the exact residual
\[
 \boxed{
 \begin{aligned}
 k^3(2K-\mathcal E-D_0)
 &=R_{\rm edge}+(1-k^2)\mathcal L,\\
 \mathcal L
 &=E_0+kD_0-3kC^2
       +\frac{k^2S^2}{2k+(1-k^2)D}.
 \end{aligned}}
 \tag{CC29}
\]
All quantities on the right are specified by the actual nonnegative cycle source and its physical response F. For example, the coefficient of D0 before regrouping is \(2k(1-k^2)\), not \(k(1-k^2)\). Keeping both copies is necessary to obtain the displayed identity.

The proved edge term is nonnegative. The conjectural strengthened cycle budget is now precisely
\[
 R_{\rm edge}+(1-k^2)\mathcal L\ge0
 \quad\text{for }w\ge0,\quad F=kH_0^{-1}w.
 \tag{CC30}
\]
It is not a claim for an arbitrary unrestricted F. No sign of \(\mathcal L\) is part of the theorem.

A stricter tempting route, \(\mathcal L\ge0\) separately, is false. Take a four-cycle with every \(t_i=4/5\) and every source weight \(w_i=881/3321\). Then
\[
 k=\frac{369}{881},\qquad F_i=1,\qquad
 C=D_0=\frac{3524}{3321}.
\]
Direct substitution, or exact enumeration of its sixteen spin configurations, gives
\[
 E_0=\frac{36}{41},\qquad
 R_{\rm edge}=\frac{160}{29889},\qquad
 \boxed{\mathcal L=-\frac{157811264}{27507454443}<0.}
 \tag{CC31}
\]
The full physical residual remains positive:
\[
 K=\frac{1647451396804}{1501725251601},\qquad
 \mathcal E=\frac{3104644}{2760961},\qquad
 2K-\mathcal E-D_0
 =\frac{35129358060352160}{4146204852385548561}>0.
 \tag{CC32}
\]
Thus (CC31) refutes only the separate-sign simplification; it does not refute (CC30). The exact script and its saved result are [batch14-cycle-loop-identity.py](../check/batch14-cycle-loop-identity.py) and [its JSON](../check/batch14-cycle-loop-identity.json). The code computes K directly from the original sixteen-state source moments and \(\mathcal E\) from the actual overlap inverse, before checking the three analytic identities. Its arithmetic is rational throughout.

One bounded new discovery run considered the distinct candidate (CC13), with 800 cycles of lengths 3 through 12, unequal positive edge tangents, uniform, sparse, integer and nonuniform positive sources. The largest observed ratio \((\mathcal E-K)/(\mathcal E-D_0)\), among nonnegligible denominators, was 0.49992016169109577. This is floating discovery only. It establishes no sign certificate, no arbitrary-cycle theorem and no critical evidence. The complete program and result are [batch14-cycle-compensation-probe.py](../check/batch14-cycle-compensation-probe.py) and [its JSON](../check/batch14-cycle-compensation-probe.json). Neither old charge-sign scans nor the older two-terminal \(\nu_1\) search were rerun.

## 8. Provenance, development and exact stopping point

The complete current-unit ENTRY.md, input/problem.md and input/README.md, and root AGENTS.md were read before this work. No AGENTS2.md or other unit file was changed. Root assigned the finite-graph compensation direction and supplied no new proof step. The common D0 subtraction, the block identities, the cycle transfer calculation and the failed separate loop sign were developed in this branch. Root's own B14 local-record manuscript was not read during formation; its subsequent nonauthor review is a separate task.

The complete CQ main and full review, AO main and full review, LF main and full review, and TP main and full review were read. UC main was read for comparison and scope; its constant 32 is not a premise of the new identities. CQ's cycle inverse and full cactus charge retain their B13 attribution. AO's K and precision counterterms retain their B12 attribution. LF's tree identity and positive local remainder retain their B11 attribution. The new forest margin is an explicitly identified consequence of that retained remainder.

The complete peer CT main and its complete review were read from the previously saved byte-exact archive at repository ref ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0. Its triangle and retained-port forest representations, and the prior constant-two theorem, are credited inputs for (CC18). No later peer result or status-only report is a mathematical premise. Source identities and precise reading scopes are retained in [the B14 cycle source index](../input/batch14-cycle-source-index.json).

The original GHS publisher proof was not read anew. The exact finite statement and vertex-dependent nonnegative-field model were read directly in [Dembo–Montanari v3, Section 3](https://arxiv.org/html/0804.4726v3#S3), and the heterogeneous extension was checked in the complete TP proof and review. No tree-limit or algorithmic theorem from that paper is imported.

Proved here: the matching D0 counterterm and exact residual assembly; the conditional arbitrary-block transfer; the retained forest and represented-cycle margin; the finite heterogeneous cycle fourth-deficit identity; its same-scale precision and contrast formulas; the exact residual reduction; and failure of the separate loop-bracket sign. Still open: (CC30) for every finite cycle, any resulting fixed constant on unrestricted cacti, a uniform original-source posterior budget on the critical cubic graph, and the original non-Gaussian conformal scaling-limit proposition.

In field-theory language, the new subtraction keeps a local source insertion rather than choosing one articulation observable. Its block compatibility isolates the loop correction to the connected fourth response. The cycle calculation also shows that the transfer-mode contribution and the precision correction must remain coupled. Finite cactus control is a diagnostic bridge; it neither replaces the full critical \(\mathbb Z^3\) source nor constructs a continuum field.

Full nonparticipant review of all CC1–CC32 and Sections 1–8 is required before the new statements are adopted as batch premises.
