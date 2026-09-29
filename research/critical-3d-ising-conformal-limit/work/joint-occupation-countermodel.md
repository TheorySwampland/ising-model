# A connected random-set countermodel for the joint occupation inequality

Fix \(1<p\le 3/2\). This construction tests the retained joint inequality from [the original-IIC mass note](original-iic-mass.md):

\[
 G(z)-\alpha(z)\le \sum_{u\in\mathbb Z^3}H(z-u)
 \bigl[\alpha(u)-\alpha_2(u,z)\bigr],
 \qquad H(v)=K G(v)\sum_{\delta:\,|\delta|_1=1}G(v-\delta).
 \tag{J}
\]

For every preassigned \(K>1/6\), it supplies a genuine random connected, one-ended vertex set \(C\ni0\), with its actual joint occupation probabilities \(\alpha_2(u,z)=P(u,z\in C)\), for which (J), \(0\le\alpha\le G\), and an isotropic asymptotic \(G(z)\sim A|z|_2^{-p}\) with \(A>0\) hold, while \(\alpha\in\ell^2(\mathbb Z^3)\). The construction is not an Ising model and does not assert the current Palm identities or Ising criticality. The coupling may nevertheless be fixed at the critical nearest-neighbor Ising value, which exceeds \(1/6\); see the [root-parity bound](original-iic-mass.md#avoidance-as-an-infinite-pivotal-edge).

Thus the joint comparison, even combined with connectedness, one-endedness, and cubic symmetry of the random set, cannot by itself establish divergence of the original occupation bubble. Its extra term may still be useful in combination with genuinely current-specific information.

## Random ray

Choose an orthant \(\epsilon\in\{-1,1\}^3\) uniformly. Independently choose \(P=(P_1,P_2,P_3)\) uniformly on the probability simplex. Conditional on these choices, take independent increments \(\epsilon_i e_i\) with probabilities \(P_i\). Write \(\Gamma=(\Gamma_n)_{n\ge0}\) for the resulting ray from zero.

The ray is nearest-neighbor, self-avoiding, and \(|\Gamma_n|_1=n\). If \(z\ne0\), set \(r=|z|_1\) and let \(k(z)\in\{1,2,3\}\) be its number of nonzero coordinates. Dirichlet integration gives the exact endpoint probability

\[
 P(\Gamma_r=z)
 =2^{-k(z)}\frac{2}{(r+1)(r+2)}.
 \tag{1}
\]

Indeed, conditional on a compatible orthant, the coordinate counts at time \(r\) are uniform over the \(\binom{r+2}{2}\) weak compositions of \(r\) into three parts. The orthant compatibility probability is \(2^{-k(z)}\). Consequently

\[
 P(z\in\Gamma)\asymp (1+r)^{-2},\qquad
 P(z\in\Gamma)\le\frac16\quad(z\ne0).
 \tag{2}
\]

All comparison constants below are independent of the direction of \(z\).

## Finite decoration

Set

\[
 a=3-p,\qquad \eta=\frac34,\qquad s=a+3\eta>3,
 \qquad
 L(r)=\begin{cases}1,&p<3/2,\\ \log(e+r),&p=3/2.\end{cases}
\]

Independently of \(\Gamma\), choose a nonnegative integer \(N\) with

\[
 P(N=0)=\frac12,\qquad
 P(N=n)=c\,\frac{n^{2-s}}{L(n)}\quad(n\ge1),
 \tag{3}
\]

where the positive constant \(c\) makes the remaining probabilities sum to \(1/2\). This is possible since \(s>3\). Let \(Y=\Gamma_N\), let \(b(n)=\lfloor n^\eta\rfloor\), and let \(\Lambda_t=\{x:|x|_\infty\le t\}\). Define

\[
 D=\{\Gamma_0,\ldots,\Gamma_N\}\cup(Y+\Lambda_{b(N)}).
\]

Finally take an independent copy \(\Gamma'\) of the infinite ray and put

\[
 C=D\cup\{\Gamma'_n:n\ge0\}.
 \tag{4}
\]

The set is almost surely connected, contains zero, and is invariant in law under coordinate permutations and reflections. It is one-ended as a nearest-neighbor induced graph: the induced graph on \(\Gamma'\) is exactly a ray, because its vertices have distinct successive \(\ell^1\) levels, and adding the finite set \(D\) cannot change its number of ends.

For \(y\ne0\), (1) and (3) yield

\[
 P(Y=y)\asymp \frac{(1+|y|_1)^{-s}}{L(|y|_1)}.
 \tag{5}
\]

For \(r=|z|_1\to\infty\), if \(z\in Y+\Lambda_{b(N)}\), then \(|r-N|\le3N^\eta\), so \(N\asymp r\). There are at most \(C r^{3\eta}\) possible centers \(Y\), each having probability at most \(C r^{-s}/L(r)\). Conversely, all centers in a sufficiently small cube of radius \(c_1r^\eta\) about \(z\) have \(N\asymp r\) and their own decoration cubes contain \(z\). There are at least \(c_2r^{3\eta}\) such centers. Hence

\[
 P(z\in Y+\Lambda_{b(N)})\asymp\frac{r^{3\eta-s}}{L(r)}
 =\frac{r^{-a}}{L(r)}.
 \tag{6}
\]

The finite path has occupation

\[
 P(z\in\{\Gamma_0,\ldots,\Gamma_N\})
 =P(N\ge r)P(\Gamma_r=z)
 \asymp\frac{r^{1-s}}{L(r)}.
 \tag{7}
\]

Both (7) and the independent infinite-ray occupation \(O(r^{-2})\) are smaller than (6), since \(s-1>a\) and \(a<2\). Therefore, writing \(\alpha(z)=P(z\in C)\),

\[
 \alpha(z)\asymp\frac{(1+r)^{-a}}{L(r)}.
 \tag{8}
\]

For every \(z\ne0\), the independent event \(N=0\) and \(z\notin\Gamma'\) gives

\[
 1-\alpha(z)\ge\frac12\cdot\frac56=\frac5{12}.
 \tag{9}
\]

In particular \(\alpha\in\ell^2\): below the endpoint \(2a>3\), and at the endpoint its squared radial sum is comparable to \(\sum_{r\ge2}r^{-1}(\log r)^{-2}<\infty\). Its mass has precisely the orders

\[
 \sum_{|z|_1\le R}\alpha(z)\asymp
 \begin{cases}R^p,&p<3/2,\\ R^{3/2}/\log R,&p=3/2.\end{cases}
 \tag{10}
\]

## The genuine joint deficit

Define

\[
 \Delta(u,z)=P(u\in C,z\notin C)
 =\alpha(u)-\alpha_2(u,z).
\]

Let \(r=|z|_1\) be large and choose a coordinate \(j\) with \(|z_j|\ge r/3\). For integers \(t\) in the range

\[
 D_0r^\eta\le t\le r/12,
 \tag{11}
\]

take \(w_j=\operatorname{sgn}(z_j)t\) and \(\sum_{i\ne j}|w_i|\le t/4\), and set \(u=z-w\). Then

\[
 r-\frac54t\le |u|_1\le r-\frac34t.
 \tag{12}
\]

Fix a sufficiently small \(\kappa>0\), for example \(\kappa=1/20\), and restrict the random center to \(|Y-u|_\infty\le\kappa r^\eta\). For large \(r\), all such centers satisfy \(N=|Y|_1\asymp r\) and \(b(N)\ge\kappa r^\eta\), so \(u\in Y+\Lambda_{b(N)}\). Taking \(D_0\) as a sufficiently large fixed constant, (11)–(12) also imply

\[
 N+3b(N)
 \le r-\frac34t+(3\kappa+3)r^\eta<r.
 \tag{13}
\]

Every vertex of the finite ray prefix has \(\ell^1\) norm at most \(N\), and every vertex of its attached cube has norm at most \(N+3b(N)\). Thus (13) ensures \(z\notin D\). The restricted-center probability is at least \(c r^{3\eta-s}/L(r)=c r^{-a}/L(r)\) by (5). Independently, \(P(z\notin\Gamma')\ge5/6\). Hence throughout this inward cone,

\[
 \Delta(z-w,z)\ge c\frac{r^{-a}}{L(r)}.
 \tag{14}
\]

For any positive kernel \(h\) with \(h(w)\asymp(1+|w|_1)^{-2p}\), each fixed \(t\) admits at least \(ct^2\) lattice points in this cone. Thus

\[
 \begin{split}
 \sum_u h(z-u)\Delta(u,z)
 &\ge c\frac{r^{-a}}{L(r)}
 \sum_{D_0r^\eta\le t\le r/12}t^{2-2p}\\
 &\ge c r^{-p}.
 \end{split}
 \tag{15}
\]

For \(p<3/2\), the sum is comparable to \(r^{3-2p}\), and \(a=3-p\). At \(p=3/2\), it is comparable to \((1-\eta)\log r\), which cancels \(L(r)\). This cancellation is why a remote localized decoration, rather than just a random ball about zero, is used.

The matching upper bound follows from \(\Delta(u,z)\le\alpha(u)\) and (8):

\[
 \sum_u h(z-u)\Delta(u,z)
 \le\sum_u h(z-u)\alpha(u)\le C r^{-p}.
 \tag{16}
\]

For completeness, divide the last sum into \(|u|_1\le r/2\), \(|u-z|_1\le r/2\), and their complement. Below the endpoint the first part is at most \(Cr^{-2p}r^{3-a}=Cr^{-p}\), the second is at most \(Cr^{-a}r^{3-2p}=Cr^{-p}\), and dyadic annuli bound the third by \(Cr^{3-a-2p}=Cr^{-p}\). At the endpoint the first and third are at most \(Cr^{-3/2}/\log r\), while the second is at most \(Cr^{-3/2}(\log r)^{-1}\sum_{|w|\le r}(1+|w|)^{-3}\le Cr^{-3/2}\). The finitely many small values of \(r\) are absorbed into the constants. In particular every convolution in (15)–(16) is finite.

## Exact global comparison

Fix any \(K>1/6\). For a scale \(T\ge1\), put

\[
 G_T(z)=(1+|z|_2/T)^{-p}.
 \tag{17}
\]

For all sufficiently large \(T\), \(G_T\ge\alpha\) everywhere. Indeed, (8) gives \(\alpha(z)/(1+|z|_1)^{-p}\to0\) uniformly in direction, since \(a>p\) below the endpoint and the logarithmic denominator supplies the decay at the endpoint. Since \(|z|_2\le|z|_1\), the comparison already holds outside a finite ball with \(T=1\). Inside that ball, use (9), increase \(T\), and note \(G_T(0)=\alpha(0)=1\). Also \(G_T(z)\sim T^p|z|_2^{-p}\) uniformly in direction as \(|z|_2\to\infty\).

Put

\[
 H_{0,T}(v)=G_T(v)\sum_{|\delta|_1=1}G_T(v-\delta),\qquad
 S_T(z)=\sum_u H_{0,T}(z-u)\Delta(u,z).
 \tag{18}
\]

Uniformly for \(T\ge1\),

\[
 H_{0,T}(v)\asymp(1+|v|_1/T)^{-2p}.
\]

Choose a small \(c_K>0\) such that \(6K(1+2c_K)^{-p}>1\). For \(T\) sufficiently large and \(r\le c_KT\), every neighbor \(\delta\) satisfies \(|z-\delta|_1/T\le2c_K\). The term \(u=0\), together with \(G_T\le1\), then gives

\[
 K S_T(z)\ge K H_{0,T}(z)(1-\alpha(z))
 \ge G_T(z)(1-\alpha(z))\ge G_T(z)-\alpha(z).
 \tag{19}
\]

It remains to control \(r\ge c_KT\). The part of the inward cone with \(r/24\le t\le r/12\) has at least \(cr^3\) sites and is admissible in (11) for all sufficiently large \(r\). Equations (14) and (18) imply, with constants independent of \(T\),

\[
 \frac{S_T(z)}{G_T(z)}
 \ge c\frac{r^{3-a}(1+r/T)^{-p}}{L(r)}
 =c\frac{[r/(1+r/T)]^p}{L(r)}.
 \tag{20}
\]

If \(p<3/2\), the right side is at least \(c_K'T^p\) throughout \(r\ge c_KT\), and hence tends uniformly to infinity as \(T\to\infty\). At \(p=3/2\), (20) is at least \(c_K'T^p/\log T\) in the range \(c_KT\le r\le T^{1/\eta}\). In the remaining range \(r\ge T^{1/\eta}\), all the radii \(t\ge D_0r^\eta\) in (11) satisfy \(t\ge T\). The full cone therefore gives

\[
 S_T(z)\ge c\frac{r^{-p}}{\log(e+r)}
 T^{2p}\sum_{D_0r^\eta\le t\le r/12}t^{2-2p}
 \ge c T^{2p}r^{-p},
 \qquad p=3/2.
 \tag{21}
\]

Since \(G_T(z)\le 3^{p/2}T^p r^{-p}\), the ratio in this range is at least \(cT^p\). Here and in (20), \(|z|_2\asymp r=|z|_1\) changes only constants independent of \(T\). Combining (20)–(21),

\[
 \inf_{|z|_1\ge c_KT}\frac{S_T(z)}{G_T(z)}\longrightarrow\infty
 \quad\text{as }T\longrightarrow\infty.
 \tag{22}
\]

Choose \(T\) large enough that \(G_T\ge\alpha\), the inner estimate (19) holds, and \(K S_T\ge G_T\) on the outer range. Then (J) holds globally with \(G=G_T\) and \(H=K H_{0,T}\). At \(z=0\) both sides are zero since \(0\in C\) surely. The model therefore satisfies the full joint inequality at the preassigned coupling exactly, with an actual consistent two-point occupation law, and not merely an inequality for a formal one-point profile.

The graph and probability law above do not satisfy the current model's full specification. The infinite Pólya ray has a random asymptotic direction visible in its tail, so this construction also lacks Panis tail triviality and local-to-outer mixing. In particular, the proof does not decide whether (J) together with current-specific parity, switching, Palm, mixing, or criticality constraints forces a divergent occupation bubble or determines the sign of two-IIC union avoidance.

## Verification

The current-mixing helper constructed the random set and proved the joint deficit estimate. The local-projection helper and the drafting agent independently reviewed the full construction, including the endpoint logarithm, direction-uniform counting, connectedness, one-endedness, and the exact global comparison. The drafting agent and the current-mixing helper independently derived the fixed-coupling refinement (19)–(22); the local-projection helper passed the complete written refinement. Replacing the comparison kernel by the Euclidean radial kernel only uses uniform equivalence of the two norms, as made explicit above. The root coordinator separately read and passed the full written proof, including the endpoint estimates and the fixed-coupling comparison with the Euclidean kernel. This is an inequality countermodel with the stated scope, not a counterexample to the prescribed Ising model.
