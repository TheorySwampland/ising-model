# Review of augmented current intersection in the cooled hierarchy

Date: 2026-10-06. Reviewer: Lacia, native-geometry branch. Workspace baseline: `fbd5099f5422b007415c1e04a6068c7a932062c5`. Verdict: the complete [augmented hierarchy proof](critical-block-augmentation.md), equations (1)–(28), including the finite bound (18a), passes. The reviewer read the entire source and reconstructed the conditional current law, exceptional-block estimate, intersection calculation, scalar barrier, and finite iteration. Three delegated checks independently examined the local law, count normalization, and finite convexity. No simulation or finite enumeration was used as proof.

The verified conclusion concerns the specified complete-coupling hierarchy. For a fixed finite vertex-transitive base \(H\), its uniform-source physical defect \(d>0\), and its actual augmented intersection probability \(p\), it proves

\[
\limsup_{n\to\infty}p(T_{n,A}(H))
\le 1-\exp(-q_A^2p/d),
\qquad d(T_{n,A}(H))\longrightarrow b_A>0.
\]

The strict scalar barrier \(1-e^{-6q_A^2}<6b_A\) then allows sufficiently large finite block counts at every prescribed finite stage, starting from one spin, while retaining \(p/d<6\). This is not a comparison for every finite ferromagnet or for arbitrary block counts.

## Original source law and local factorization

The global experiment has raw marked-current weight

\[
\frac{1}{Z^2V}\sum_{a,b}
\mathbf1_{\partial n_1=a\mathbin\triangle b}
\mathbf1_{\partial n_2=\varnothing}
w(n_1)w(n_2).
\]

Thus the original ordered endpoint average is present before any block conditioning. Repeated endpoints retain their mark. In particular, the proof never replaces the sourced color by a sourceless current.

For an external block pair and one color, let \(N=\sum_{u,v}n_{uv}\). The distinguished-link construction gives a specified microscopic multiplicity array weight

\[
\frac{(Km^2)^N}{N!}\,m^{-2N}
\frac{N!}{\prod_{u,v}n_{uv}!}
=\prod_{u,v}\frac{K^{n_{uv}}}{n_{uv}!}.
\]

This verifies the required multiplicity factors exactly. It also explains why the microscopic labels at opposite ends of a distinguished external link do not couple after its block endpoints are fixed: the complete external coupling is constant. Revealing an exceptional block's port labels consequently does not bias the unrevealed port at its other endpoint.

In a block containing neither original mark, each color has even external degree. A total external degree of two therefore means that both incidences have one color. With port labels \(u,v\), its internal partition factor is precisely \(Z_n^2G_{H_n}(u,v)\). Integrating the two uniform labels gives \(Z_n^2V'_n/m^2\), so their conditional distribution is \(G_{H_n}(u,v)/V'_n\). The local full component is exactly the original uniform-source augmented component of \(H_n\). Both the small added internal coupling and the case \(u=v\) are retained. A swap of the two color names has no effect on the union component.

The revealed record includes all microscopic information needed at exceptional blocks. At every remaining degree-two block the two ports are automatically connected internally. Hence replacing its unknown local component by a connector determines whether the global marked component visits the block. That membership cannot depend on the unknown shape. An internal component missing both ports cannot join the global marked component. These observations justify both independence across good blocks and independence of their shapes from the selected good-block set. No assertion that the entire external component is a simple path is needed.

## Exceptional block and count normalization

Differentiating the raw source-weighted partition sum four times in a common multiplier on the incident external couplings gives the displayed factorial identity (10). In spin form the marked source factor is \(M(\sigma)^2/V_n\), and the insertion is

\[
K^4\{M_\alpha(\sigma)[M(\sigma)-M_\alpha(\sigma)]
+M_\alpha(\tau)[M(\tau)-M_\alpha(\tau)]\}^4.
\]

It counts all external incidences, both colors, and all parallel copies. Since the base size \(m\) is fixed, absolute values and the sixth-moment bound give

\[
E(D_\alpha)_4
\le C_mK^4\left(\frac{EM^6}{V_n}+EM^4+1\right)
=O(n^{-1}).
\]

The spin-moment input is used within its certified order: the entire base and \(A\) stay fixed. Summing over the \(n\) blocks and adding the at most two endpoint blocks gives \(EN_{\mathrm{exc}}=O(1)\). The bound is for all exceptional blocks, which is sufficient even when they are not visited.

The conversion from vertex mass to block count requires the local law just proved. Its exact mean mass is

\[
E_{Q_{H_n}}|C|=\frac{V'_n}{m}=\chi'_n.
\]

If \(I\) denotes the visited nonexceptional degree-two blocks, the exceptional contribution is between zero and \(mEN_{\mathrm{exc}}\). Therefore

\[
\frac{V_n}{nm}=\chi'_n E|I|+O(1),
\qquad
E|I|=\frac{V_n}{nV'_n}+O(1)
\sim\frac{q_A}{\sqrt d}\sqrt n.
\]

The bounded error follows also from \(1\le\chi'_n\le m\). A division of vertex mass by \(m\) without this factorization would not establish the needed count estimate; the proof uses the correct factor \(\chi'_n\).

## Intersection and convexity

The two complete experiments are independent and each is invariant under block permutations. If \(B\) is the exceptional set of the first and \(J'\) is the visited set of the second, then

\[
E|B\cap J'|=\frac{E|B|\,E|J'|}{n}=O(n^{-1/2}).
\]

The symmetric estimate removes all possible intersections involving an exceptional block. This argument requires no independence between a record's own exceptional and visited sets.

Conditional on both revealed records, every common good block has two independent \(Q_{H_n}\) components. Their laws remain independent between blocks. The probability of avoiding all those blocks is exactly \((1-p'_n)^{|I\cap I'|}\). Conditional on their sizes, the independent exchangeable sets \(I,I'\) are independent uniform subsets; no additional uniformity assumption is imposed on the external graph.

The finite convexity claim is valid at the cutoffs as well as in the interior. Besides the thinning proof in the main note, it has the explicit second-difference identity

\[
\Delta_k^2H_{n,p}(k,l)
=\frac{p^2l(l-1)}{n(n-1)}
H_{n-2,p}(k,l-2)\ge0
\]

for \(n\ge2\), \(0\le k\le n-2\), and \(2\le l\le n\); for \(l=0,1\) the difference is zero. Symmetry supplies convexity in the other coordinate. Bilinear interpolation is therefore separately convex. Applying Jensen successively is legitimate because the two count variables come from independent experiments. No variance or tail estimate for either count is needed.

For integer \(k,l=O(\sqrt n)\), the factorial generating expansion is

\[
H_{n,p}(k,l)
=\sum_{j\ge0}\frac{(-p)^j}{j!}
\frac{(k)_j(l)_j}{(n)_j}.
\]

The terms are bounded by \(C^j/j!\) uniformly along a bounded critical-scale sequence: for \(j\le\min(k,l)\), the factorial ratio is at most \([kl/(n-\min(k,l)+1)]^j\). Dominated convergence gives \(H_{n,p_n}(k,l)\to e^{-pxy}\) when \(k/\sqrt n\to x\), \(l/\sqrt n\to y\), and \(p_n\to p\). It covers \(p=1\), with the usual interpretation of avoidance when the intersection is empty. Each interpolation corner has the same limit. Combining this with the mean count and the exceptional-block error proves the claimed upper bound on \(p_n\).

The additional finite bound (18a) also passes. With \(\mu_n=E|C|\), \(\beta_n=EN_{\mathrm{exc}}\), and \(s_n=\min\{n,\mu_n/\chi'_n\}\), equation (9) gives \(E|I|\le s_n\). Soft avoidance and its interpolation decrease in either size, so the Jensen lower bound is at least \(\widetilde H_{n,p'_n}(s_n,s_n)\). The finite exceptional-block union bound is at most \(2\beta_n\mu_n/n\), since the number of visited blocks is bounded by the vertex mass. Finally \(\beta_n\le2+nE(D_1)_4/24\) follows before any limit. Thus no asymptotic input is hidden in (18a).

## Scalar barrier and finite iteration

The inverse-\(q\) calculation (20)–(25) passes independently. The identity \(dq/dA=-\operatorname{Var}(X^2)/2<0\) gives a differentiable inverse. The controlled cooling expansion gives

\[
6b_A-(1-e^{-6q_A^2})=54A^{-6}+O(A^{-8})>0
\]

near \(q=0\). At a possible first contact with the proposed barrier, the derivative difference has the sign of

\[
(40x-54)e^{2x}+(54+13x-10x^2)e^x+x-2x^2.
\]

The coefficients through degree two vanish. The coefficient multiplied by \(j!\), for \(j\ge3\), is \(2^{j-1}(40j-108)-10j^2+23j+54\); it is \(81\) at \(j=3\) and positive for every \(j\ge4\) by the inequalities stated in the proof. Thus the derivative at a first contact would be strictly positive, contradicting a first zero reached from a positive gap. This establishes the strict barrier for every finite \(A\ge0\), including \(A=0\), and also proves \(b_A>0\).

The strict margin below six then passes from the one-level limsup and positive defect limit to every sufficiently large finite block count for that fixed base and cooling parameter. Repeating this only finitely many times uses no uniform limit in a growing base. Additional one-level approximation conditions from the inverse-bubble construction can be met by increasing the same finite block count. Equation (27) correctly limits the particular Jensen barrier argument; it does not establish optimality of six for the actual current law.

## Simultaneous overlap separation

The final corollary (28) passes. The reviewer read the complete [overlap hierarchy argument](overlap-hierarchy-obstruction.md) and its [accepted review](overlap-hierarchy-review.md) to check the compatibility of the constructions and their quantifiers. Both use exactly the same finite tilt, with the same base \(V,\kappa\) and the same uniform positive source.

For a target \(R>1\), that theorem chooses one finite \(A(R)\) and supplies a positive increment of the nonlinear overlap ratio \(\rho\) whenever the current finite base has \(1\le\rho\le R\). Its liminf statement makes the increment at least \(A^{-2}/2\) for every sufficiently large copy number. The present strict augmentation barrier likewise holds for every sufficiently large copy number when \(p/d<6\). At each fixed base the two eventual conditions, and positive output defect, can therefore be met by one finite choice. The overlap increment forces termination after finitely many steps, while the augmentation bound is retained throughout. No common convergence rate across bases is required.

Thus one and the same finite model can have \(\mathbb E m(\zeta)^2/\kappa>R\) and \(p/d<6\). The argument does not reverse the projection inequality: the inverse-bubble quotient is the squared norm of a linear projection and is only bounded above by \(\mathbb E m(\zeta)^2\). The unbounded nonlinear prediction ratio consequently has the stated stronger-criterion scope.

No mathematical correction is required. The result preserves the actual source average and full augmented components throughout, and its scope remains the displayed family of finite ferromagnetic models.
