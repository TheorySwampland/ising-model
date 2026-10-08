# Actual magnetic response: a local thermal input and the finite-forest case

**Unit:** Ising 3.3.9. **Batch:** 04. **Status:** finite statements proved below; no new positive critical fourth amplitude. This note keeps the actual spin measure with its exponential field tilt. It does not replace that measure by a frozen zero-field FK distribution.

The usable outputs are an explicit microscopic lower bound on the fourth-Ursell contraction at an existing edge, its exact appearance in the thermal derivative, and joint magnetic concavity on finite forests. The last result implies covariance monotonicity in the Loewner order for every signed test on those forests. An elementary lattice calculation shows why the corresponding infinite regular-tree response already has a nonzero intercept at the cubic critical coupling. Neither the forest theorem nor that tree response closes the original finite-free cubic magnetic-amplitude problem.

## 1. Conventions and the actual thermal derivative

Let \(H=(\mathcal V,\mathcal E)\) be a finite graph with free boundary and pair interactions \(j_e\ge0\). All spins take values in \(\{-1,1\}\). Write
\[
 \mu_{\beta,h}(\sigma)=Z(\beta,h)^{-1}
 \exp\left\{\beta\sum_{e=uv}j_e\sigma_u\sigma_v
                 +\sum_xh_x\sigma_x\right\},
 \qquad h_x\ge0.
 \tag{MA1}
\]
The field variable is the coefficient in this exponential, without an additional factor of \(\beta\). Thus a derivative in \(\beta\) below holds this field fixed. All cumulants are derivatives of this finite partition function. At zero field let \(w_x\ge0\), \(M=\sum_xw_x\sigma_x\), and set
\[
 G_{xy}=\langle\sigma_x\sigma_y\rangle_{\beta,0},\quad
 V=\langle M^2\rangle_{\beta,0},\quad
 F_u=\langle M\sigma_u\rangle_{\beta,0},\quad
 D_{uv}=-\kappa_4(M,M,\sigma_u,\sigma_v).
 \tag{MA2}
\]
Here \(D\) denotes a matrix; the scalar fourth deficit is
\(D_M=-\kappa_4(M,M,M,M)=\sum_{u,v}w_uw_vD_{uv}\).

Differentiation of a finite expectation and the zero-field moment-cumulant identity give, edge by edge,
\[
 \begin{split}
 \partial_\beta V
 &=\sum_{e=uv}j_e\operatorname{Cov}(M^2,\sigma_u\sigma_v)\\
 &=2\sum_{e=uv}j_eF_uF_v-\sum_{e=uv}j_eD_{uv}.
 \end{split}
 \tag{MA3}
\]
There is no translation-invariance hypothesis in MA3. In particular, \(F_u\) need not be spatially constant in a finite free box.

There is also a useful exact positive-field version. Let \(m_i=\langle\sigma_i\rangle_{\beta,h}\), let \(C_{ij}\) be the connected covariance, and let \(\mathsf J\) be the symmetric matrix with off-diagonal entries \(j_{uv}\) on edges and zero diagonal. Then
\[
 \partial_\beta m_i=(C\mathsf Jm)_i-\mathcal T_i,
 \qquad
 \mathcal T_i=-\sum_{e=uv}j_e\kappa_3(\sigma_i,\sigma_u,\sigma_v)\ge0.
 \tag{MA4}
\]
Indeed,
\[
 \operatorname{Cov}(\sigma_i,\sigma_u\sigma_v)
 =\kappa_3(\sigma_i,\sigma_u,\sigma_v)+m_uC_{iv}+m_vC_{iu}.
\]
The two endpoint terms sum to \(C\mathsf Jm\); the sign of the remaining term is the ordinary GHS inequality at nonnegative fields. It is an entrywise cumulant sign, not a matrix-order assertion.

For the actual positive source \(h=tw\), finite analyticity and spin-flip symmetry imply
\[
 \sum_iw_i\mathcal T_i(\beta,tw)
 =t\sum_{e=uv}j_eD_{uv}+O_{H,w,\beta}(t^3),\qquad t\longrightarrow0.
 \tag{MA5}
\]
To check the coefficient, differentiate \(\kappa_3(\sigma_i,\sigma_u,\sigma_v)\) in the direction \(w\), obtaining \(\kappa_4(M,\sigma_i,\sigma_u,\sigma_v)\), and then sum \(w_i\). Oddness in \(t\) removes the quadratic term. The remainder in MA5 is only a fixed-finite-graph statement. No uniform window in the source scale has been proved.

## 2. A two-current insertion bound on an actual edge

For every actual edge \(e=uv\),
\[
 \boxed{\quad
 2\tanh^2(\beta j_e)F_uF_v\ \le\ D_{uv}\ \le\ 2F_uF_v.
 \quad}
 \tag{MA6}
\]
The lower bound is local: it uses occupation of this one edge in a pair of integer currents. It is not a physical-FK cluster-mass estimate.

### Proof, including the insertion constant

Put \(K_e=\beta j_e\). For an even vertex set \(A\), let
\[
 Z_A^{\rm cur}=\sum_{\partial n=A}\prod_e\frac{K_e^{n_e}}{n_e!}.
\]
The standard finite switching identity, with marked vertices retained when marks coincide, gives
\[
 -U_4(a,b,u,v)
 =2G_{au}G_{bv}
   \mathbb P^{\{a\}\triangle\{u\},\,\{b\}\triangle\{v\}}
            (u\leftrightarrow v\text{ in }n_1+n_2).
 \tag{MA7}
\]
The two currents in this probability are independent and have precisely the displayed source sets. Terms with a zero source partition have zero unnormalized weight and are omitted before division. For four distinct marks, each individual source pair is already connected; the event says that the two source pairs join. The same identity covers repeated marks by switching with their symmetric-difference source sets. For example, \(a=u,b=v\) gives \(2G_{uv}^2=2\mathbb P^{\varnothing,\varnothing}(u\leftrightarrow v)\), while \(a=b\) makes the connection event certain whenever its weight is nonzero. These checks explain why no diagonal terms may be dropped.

Condition now on every current count outside \(e\), in both currents. In every conditional configuration of positive probability, the parity of the remaining count in each current is fixed by its source condition. If that parity is odd, the edge count is positive with probability one. If it is even, its law has weights \(K_e^{2r}/(2r)!\), so its conditional probability of being zero is
\[
 \frac1{\sum_{r\ge0}K_e^{2r}/(2r)!}=\operatorname{sech}K_e.
\]
The two conditional edge counts are independent, since the original current laws are independent and the conditioning separates between them. Consequently
\[
 \mathbb P(n_{1,e}=n_{2,e}=0\mid\text{all other counts})
 \le\operatorname{sech}^2K_e,
 \qquad
 \mathbb P(n_{1,e}+n_{2,e}>0)\ge\tanh^2K_e.
 \tag{MA8}
\]
An occupied edge \(uv\) forces the event in MA7. Multiply by \(w_aw_b\), sum the ordered marks, and use
\(\sum_aw_aG_{au}=F_u\). This proves the lower bound in MA6. The upper bound follows from replacing the probability in MA7 by one. Vanishing couplings are covered directly by the zero lower bound, or by finite continuity. No monotonicity of a current measure under a source change was used.

Combining MA3 and MA6 yields the finite-free response bound
\[
 0\le\partial_\beta V
 \le 2\sum_{e=uv}j_e\operatorname{sech}^2(\beta j_e)F_uF_v.
 \tag{MA9}
\]
The left inequality follows either from GKS applied to the expansion of \(M^2\), or from the upper bound in MA6 separately at every edge. For unit edge interactions and maximum degree \(d_{\max}\), this also implies
\[
 \partial_\beta V\le d_{\max}\operatorname{sech}^2\beta\,\|Gw\|_2^2
 \le d_{\max}\operatorname{sech}^2\beta\,\|G\|_{\rm op}\,V.
 \tag{MA10}
\]
The second step uses the positive semidefiniteness of the zero-field covariance matrix \(G\). This property of \(G\) does not assert positive semidefiniteness of the distinct matrix \(D\).

### What the local contraction supplies on the original critical boxes

Fix nonzero \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\), let \(w_N(x)=f(x/N)\), and enclose its support in \(H_N=\Lambda_{\lceil LN\rceil}\). Take a fixed \(L\) large enough for the already proved variance-loss bound in [boundary-scale.md](boundary-scale.md), BS2 and BS18, to give
\[
 V_{H_N}(w_N)\ge c_fN^3\chi_{\lceil N\rceil}.
 \tag{MA11}
\]
This invocation uses that earlier theorem; it does not reprove or strengthen finite-to-original transfer. Throughout this paragraph the coupling is the prescribed \(\beta_c\), all boundaries are free, and \(N\) may be real.

By GKS volume comparison and the fixed-ratio susceptibility comparison already used in that note,
\[
 \max_{u\in H_N}F_u\le
 \|f\|_\infty\chi_{\lceil(L+s_f)N\rceil}
 \le C_{f,L}\chi_{\lceil N\rceil},
\]
where \(s_f\) encloses the support of \(f\). There are \(O_L(N^3)\) edges. Thus MA6 gives the rigorous upper estimate
\[
 0\le
 \frac{\displaystyle\sum_{e=uv\in H_N}D_{uv}}
      {V_{H_N}(w_N)^2}
 \le C_{f,L}N^{-3}.
 \tag{MA12}
\]
In contrast, the desired normalized fourth deficit is
\[
 K_{H_N}(w_N)=
 \frac{\displaystyle\sum_{u,v\in H_N}w_N(u)w_N(v)D_{uv}}
      {V_{H_N}(w_N)^2}.
 \tag{MA13}
\]
MA12 isolates the scale issue. The local thermal sum directly controls only a contact contribution. Using it as a substitute for the double source sum in MA13 cannot yield a positive limiting amplitude. A thermal integration argument might still be useful, but it would need a new comparison with the nonlocal contraction or a new uniform localization estimate; none is supplied by MA6 or MA9 alone.

## 3. Joint concavity and matrix covariance order on a finite forest

For this section let \(H\) be a finite forest with arbitrary finite couplings \(K_e\ge0\), and keep the actual exponential field measure. Then for every vertex \(o\),
\[
 h\longmapsto m_o(h)=\langle\sigma_o\rangle_h
 \quad\text{is jointly concave on }[0,\infty)^{\mathcal V}.
 \tag{MA14}
\]

### Complete recursion proof

Root the component of \(o\) at \(o\), and write \(r_{vz}=\tanh K_{vz}\in[0,1)\). Integrating a child subtree gives its exact effective field recursively:
\[
 H_{v\to p}=h_v+\sum_{z\text{ child of }v}A_{r_{vz}}(H_{z\to v}),
 \qquad
 A_r(x)=\operatorname{arctanh}(r\tanh x).
 \tag{MA15}
\]
To see the formula directly, if the child subtree has partition functions proportional to \(e^{H_{z\to v}\sigma_z}\), summing \(\sigma_z\) produces \(2\cosh(K_{vz}\sigma_v+H_{z\to v})\). Half the logarithm of its ratio at \(\sigma_v=1\) and \(-1\) equals \(A_r(H_{z\to v})\). A leaf starts with \(H=h_v\). All messages are nonnegative when all fields are nonnegative.

With \(y=\tanh x\),
\[
 A_r'(x)=\frac{r(1-y^2)}{1-r^2y^2}\ge0,
 \qquad
 A_r''(x)=
 -\frac{2r(1-r^2)y(1-y^2)}{(1-r^2y^2)^2}\le0
 \quad(x\ge0).
 \tag{MA16}
\]
A nondecreasing concave scalar function composed with a nonnegative jointly concave function is jointly concave: first use the inner concavity and monotonicity, then the outer concavity. Sums and addition of a coordinate field preserve concavity. Induction in MA15 therefore proves joint concavity of every effective field. Finally
\[
 m_o(h)=\tanh\left[h_o+\sum_{z\text{ child of }o}
                             A_{r_{oz}}(H_{z\to o})\right].
\]
The outer \(\tanh\) is nondecreasing and concave on \([0,\infty)\), proving MA14. Other components contribute no field dependence to \(m_o\). Re-rooting proves the assertion at every vertex.

### The full signed-test consequence and its derivative direction

Let \(C_h\) be the covariance matrix of the finite forest at field \(h\). Joint concavity means that its Hessian matrix
\[
 [\partial_{h_i}\partial_{h_j}m_o(h)]_{ij}
 =[\kappa_3(\sigma_o,\sigma_i,\sigma_j)]_{ij}
\]
is negative semidefinite in the interior of the nonnegative orthant. Finite analyticity and continuity give the same matrix inequality at its boundary.

Fix any nonnegative direction \(w\), any base field \(h\ge0\), and any **signed** real test vector \(q\). Differentiation along the nonnegative ray gives
\[
 \begin{split}
 \frac{d}{dt}\,q^TC_{h+tw}q
 &=\sum_ow_o\sum_{i,j}q_iq_j
             \kappa_3(\sigma_o,\sigma_i,\sigma_j)_{h+tw}\\
 &=\sum_ow_o\,q^T(\operatorname{Hess}m_o)(h+tw)q\le0,
 \qquad t\ge0.
 \end{split}
 \tag{MA17}
\]
Only the direction \(w\) is restricted to be nonnegative; the test \(q\) is arbitrary. Integrate with base field zero and direction equal to the desired vector \(h\). Since every covariance matrix is positive semidefinite,
\[
 0\preceq C_h\preceq C_0\qquad(h\ge0)
 \quad\text{on every finite forest.}
 \tag{MA18}
\]
More generally \(C_{h'}\preceq C_h\) for \(h'\ge h\ge0\). This is the Loewner order, not just an entrywise covariance comparison.

At zero field, fix \(w\ge0\) and use the actual field \(tw\). Spin-flip symmetry and finite analyticity give
\[
 (C_{tw})_{ij}=(C_0)_{ij}
 +\frac{t^2}{2}\kappa_4(M,M,\sigma_i,\sigma_j)+O_{H,w}(t^4).
\]
For every signed \(q\), MA18 implies
\(q^T(C_0-C_{tw})q/t^2\ge0\). Taking \(t\downarrow0\) proves
\[
 [-\kappa_4(M,M,\sigma_i,\sigma_j)]_{ij}\succeq0
 \qquad\text{on finite forests, for }w\ge0.
 \tag{MA19}
\]
The finite remainder is harmless for this derivative statement and does not provide a uniform magnetic scale. These arguments establish no corresponding matrix inequality on cubic graphs containing cycles.

For a one-site source on any zero-field graph, \(M=\sigma_a\) gives
\(D_{ij}=2G_{ai}G_{aj}\), an automatically positive semidefinite rank-one matrix. Such a source cannot test the distinction between MA19 and the unproved extension to general graphs.

## 4. Why the infinite six-regular-tree response is already too large

The forest theorem suggested comparing a cubic system with its regular-tree cover. Even if an appropriate magnetic upper comparison were independently established, the usual infinite-tree uniform-field response has the wrong intercept at the cubic critical coupling. This can be checked without a numerical enclosure for \(\beta_c\).

### An elementary strict separation of the two critical couplings

Let \(c_n\) be the number of nearest-neighbor self-avoiding walks of length \(n\) from zero in \(\mathbb Z^3\). For \(n=1+4k+r\), \(0\le r<4\),
\[
 c_n\le6\,(5^4-20)^k5^r=6\,605^k5^r.
 \tag{MA20}
\]
Indeed, after the first step there are at most five choices at each step without immediate reversal. From any nonempty self-avoiding prefix, twenty distinct members of the \(5^4\) four-step nonbacktracking continuations follow a unit plaquette and return to the prefix endpoint: choose the first direction \(a\) different from the reverse of the last prefix step (five choices), then choose a perpendicular direction \(b\) (four choices), and follow \(a,b,-a,-b\). These twenty sequences have no immediate reversal and are distinct. Each fails self-avoidance, whether or not it meets the earlier prefix before returning. There are therefore at most \(605\) admissible extensions of length four. Iterate and bound the final \(r\) steps by \(5^r\).

For completeness, the zero-field high-temperature expansion in a finite free box gives
\[
 \langle\sigma_0\sigma_x\rangle_{\beta,0}
 \le\sum_{\gamma:0\to x\text{ self-avoiding}}
                         (\tanh\beta)^{|\gamma|}.
 \tag{MA21}
\]
To verify the inequality, expand every edge factor as
\(\cosh\beta(1+\tanh\beta\,\sigma_u\sigma_v)\). In the numerator the chosen edge set has odd boundary \(\{0,x\}\). It contains a simple path \(\gamma\) joining those vertices. Select one by a deterministic rule and remove its edges. The remainder has even boundary, and the weight factors into the path weight and the remainder weight. The map from an edge set to its selected path and remainder is injective. For each path, enlarging the allowed remainders to all even edge sets bounds their total by the denominator. This proves MA21, with \(x=0\) treated by the empty path. Monotone free-volume convergence then proves the same susceptibility upper bound in the infinite free state.

By MA20--MA21, the susceptibility is finite whenever
\(\tanh\beta<605^{-1/4}\). The already established critical susceptibility divergence used in [magnetic-scale.md](magnetic-scale.md), Section 2, consequently implies
\[
 \tanh\beta_c\ge605^{-1/4}>\frac15,
 \qquad
 \beta_c>\operatorname{arctanh}(1/5).
 \tag{MA22}
\]
Only divergence, not its quantitative lower rate, is needed here.

### The resulting positive intercept

Put \(r=\tanh\beta_c\). On a finite ball in the six-regular tree with free boundary and uniform field \(h>0\), all inward cavity magnetizations satisfy the iteration
\[
 u_{k+1}=\tanh\{h+5\operatorname{arctanh}(ru_k)\},
 \qquad u_0=\tanh h.
 \tag{MA23}
\]
The sequence is nondecreasing and bounded by one, so it converges to a fixed point \(u(h)>0\). At \(h=0\), the right side of MA23 has derivative \(5r>1\) at zero. Hence there is a fixed \(\epsilon>0\) for which
\[
 \tanh\{5\operatorname{arctanh}(ru)\}>u\quad(0<u\le\epsilon).
\]
The right side only increases with \(h\). Thus no positive fixed point \(u(h)\) lies in \((0,\epsilon]\). The root magnetization of the limiting free-ball law at \(h>0\) satisfies
\[
 m_{\rm tree}(h)=\tanh\{h+6\operatorname{arctanh}(ru(h))\}
 \ge\tanh\{6\operatorname{arctanh}(r\epsilon)\}=:m_*>0.
 \tag{MA24}
\]
In particular its limit as \(h\downarrow0\) is bounded below by \(m_*\). The order of limits matters: finite depth first tends to infinity at positive field; the zero-field finite free balls themselves are spin-flip symmetric.

For a fixed positive smooth source, \(W_N=\sum_xw_N(x)\asymp_fN^3\). The available infrared variance upper bound is \(V_N\le C_fN^5\). Therefore a hypothetical upper bound of the form
\(m_{w_N}(h)\le W_Nm_{\rm tree}(h\|f\|_\infty)\)
would have an intercept whose normalization obeys
\[
 \frac{W_Nm_*}{\sqrt{V_N}}\ge c_f\sqrt N\longrightarrow\infty.
 \tag{MA25}
\]
The same conclusion holds with finite-free source variance, which is no larger than the original-state variance. This is an obstruction to using this particular infinite-tree uniform-field upper response as a bounded normalized intercept. No graph-to-tree magnetic comparison is asserted here, and no alternative finite-depth comparison is excluded.

## 5. A zero-field sixth sign cannot be carried through the actual tilt

An exact one-spin example already prevents one tempting use of a sixth-Ursell sign. If a spin has actual field \(h\) and \(m=\tanh h\), repeated differentiation of \(\log\cosh h\) gives
\[
 \kappa_6(h)=(1-m^2)(16-120m^2+120m^4).
 \tag{MA26}
\]
At zero field this is \(16>0\), whereas at \(m=1/2\), equivalently \(h=\operatorname{arctanh}(1/2)\), it is exactly \(-39/8\). Similarly,
\(\kappa_4(h)=-2(1-m^2)(1-3m^2)\) changes sign at a positive field. Thus a zero-field sixth-order sign cannot simply be used at every point of the actual positive-field interpolation. This example is a finite scope counterexample; it is not the critical cubic model and gives no conclusion about that model's limiting amplitude.

## 6. Source scope, unresolved extension, and next input

The general extension of the finite-forest concavity statement led to Sylvester, *Magnetization concavity in ferromagnets*, J. Stat. Phys. **33** (1983), 91--98, [DOI 10.1007/BF01009750](https://link.springer.com/article/10.1007/BF01009750). The original publisher abstract describes the joint-concavity assertion as a conjecture and reports only partial results and a numerical survey. The full article was not obtained in this batch. This is a historical source lead, not a theorem adopted for general graphs, nor a claim about the conjecture's present resolution. The forest proof above is independent; no novelty or priority claim is made for that special case.

The existing GHS sign of every individual third cumulant and the zero-field sign of every fourth Ursell entry do not prove a signed quadratic-form inequality. Numerical positive semidefiniteness checks also do not fill this gap. The finite-forest recursion is the complete additional argument supporting MA17--MA19. It cannot be applied to a graph with cycles without a new representation and a proof that the relevant field domain and derivatives are preserved.

Two other magnetic upper-bound source routes were screened. The dimension-dependent estimates in Aizenman--Fernández, [*On the critical behavior of the magnetization in high-dimensional Ising models*](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), require bubble control not supplied here in dimension three; the inspected finite differential theorem uses a translation-invariant periodic graph. The higher-dimensional discussion of Borgnia--Chung--Shapiro, [arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1), separately assumes the critical magnetic upper estimate needed for its matching Lee--Yang-gap upper route. Neither supplies the missing original finite-free input. Exact read scopes and the peer intake are in [the handoff](../msg/magnetic-amplitude.md).

The remaining useful target is a genuinely scale-sensitive estimate for the **actual** finite-free tilted law. Examples are a uniform normalized-field loss, a bounded normalized first Lee--Yang zero, or a positive double-source contraction in MA13. MA3--MA12 retain a local thermal contribution without assuming a Binder bound; MA14--MA19 close the forest matrix-order question; MA22--MA25 explain why the simplest infinite-tree upper response is too large. None establishes those cubic scale-sensitive estimates. Fixed-power normalization, the whole real-mesh field limit and moments, a positive non-Gaussian amplitude, OS/clustering, smooth separated kernels, and full Möbius covariance all remain subject to the original unit problem.
