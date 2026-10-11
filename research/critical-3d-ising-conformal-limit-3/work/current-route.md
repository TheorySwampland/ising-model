# Block boundary response and the physical fourth defect

Date: 2026-10-12. This branch reads the complete [entry](../ENTRY.md) and [target](../input/problem.md), and uses predecessor units read-only. The complete target remains unresolved.

The new result is an original-state lower certificate obtained from a partition into finite blocks. It gives an unconditional improvement over the inherited pinned-GHS scale, although no rate or positive limiting defect follows. A second, conditional result promotes the predecessor's bounded boundary-to-bulk ratio to a strictly positive physical fourth defect under either a two-sided critical power envelope or susceptibility regular variation of index greater than one.

## Result

For a finite nonnegative source \(M=\sum_xw_x\sigma_x\) in the prescribed infinite critical free state, put

\[
 V=\mathbb E M^2>0,\qquad W=\sum_xw_x,\qquad
 \delta=\frac{3V^2-\mathbb E M^4}{2V^2}.
 \tag{1}
\]

Partition its support into pairwise disjoint finite blocks \(Q_i\), allowing zero source weights elsewhere in each block. All block measures below use the actual coupling \(\beta_c\). Define

\[
 M_i=\sum_{x\in Q_i}w_x\sigma_x,\qquad
 A=\frac{\sum_i\langle M_i\rangle_{Q_i}^{+}}{\sqrt V},\qquad
 B=\frac{\sum_i\langle M_i^2\rangle_{Q_i}^{\mathrm f}}{V}.
 \tag{2}
\]

Here plus means every exterior nearest-neighbor spin is fixed to plus, while free means all crossing edges are deleted. These are two distinct finite measures. In particular \(B\) uses a zero-field free second moment, not a plus-connected variance. If \(B<1\), then \(A>0\), and

\[
 \boxed{\displaystyle
 \delta\ge\frac29\frac{(1-B)^3}{A^2}.}
 \tag{3}
\]

For every diffuse positive source family satisfying, for fixed \(a_0,\kappa>0\),

\[
 \operatorname{supp}w_N\subseteq\Lambda_N,\qquad
 0\le w_{N,x}\le a_0,\qquad W_N\ge\kappa N^3,
 \quad\Lambda_N=[-N,N]^3\cap\mathbb Z^3,
 \tag{4}
\]

the actual critical model obeys the unconditional all-scale conclusion

\[
 \boxed{\displaystyle
 \frac{\delta_NW_N^2}{V_N}\longrightarrow\infty.}
 \tag{5}
\]

A fixed nonzero nonnegative smooth compactly supported \(f(x/N)\), after choosing one fixed containing cube, satisfies (4). Equation (5) improves the inherited bound \(\delta_N\ge V_N/W_N^2\) by an unbounded factor. It does not assert a rate for that factor, and remains compatible with \(\delta_N\to0\).

The exact positive-limit requirement exposed by (3) is simultaneous control of \(B\le1-\varepsilon\) and \(A=O(1)\) for one block partition family. Neither condition alone suffices. Below, a critical power envelope supplies the first at a fixed small block-to-source ratio; a wired-boundary estimate is still needed for the second.

## Relation to the inherited route

The predecessor's [native boundary interaction theorem](../../critical-3d-ising-conformal-limit-2/msg/native-boundary-interaction.md) bounds the original physical meeting probability by a source-deletion loss plus a nonnegative quadratic source response on the boundary of an actual native component. The later native–augmented collision estimate improves its power, but that power still vanishes. Its remaining missing input is a nonvanishing boundary covariance quotient under the original random-component law.

The present argument instead uses deterministic spin blocks and the nonlinear source response of the original Gibbs state. It does not expose a native component, replace a random deleted-domain correlation by a full-domain correlation, or add an extra vacuum current to the physical experiment. The random-current identity still interprets the resulting \(\delta\) as physical meeting of two original sourced currents, with their unchanged source-pair weights \(w_aw_bG(a,b)/V\). The inherited marked-pairing theorem also transfers the lower bound to direct intersection of the marked odd components, up to its factor \(2/3\).

The algebraic inputs are credited to the predecessor's [pinned-GHS certificate](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/pinned-ghs-macroscopic-defect.md), [Lee–Yang product repair](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md), and [boundary-window equivalence](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/boundary-window-boundedness-equivalence.md). The new deduction is the block certificate (3), its unconditional amplification (5), and the direct positive-defect consequence of the existing bounded-boundary-ratio premise. No literature-wide priority claim is made.

## Finite block comparison

**Proposition.** For every \(t\ge0\),

\[
 \log\mathbb E\exp(tM/\sqrt V)
 \le At+\frac B2t^2.
 \tag{6}
\]

**Proof.** First work in a genuine finite zero-field free outer box containing every block and its nearest-neighbor shell. Conditional on all spins outside \(Q_i\), its interior law is the Ising model with those fixed exterior spins. Its boundary fields need not be positive. Ferromagnetic boundary comparison nevertheless dominates this conditional law by the block law with every exterior spin plus. Since \(w\ge0\), \(\exp(sM_i)\) is increasing for \(s\ge0\), and

\[
 \mathbb E[\exp(sM_i)\mid\sigma_{Q_i^c}]
 \le\langle\exp(sM_i)\rangle_{Q_i}^{+}.
 \tag{7}
\]

The product of the other block exponentials is measurable outside \(Q_i\). Remove one factor using (7), then repeat under the same original outer-box expectation. This proves

\[
 \mathbb E\exp(sM)
 \le\prod_i\langle\exp(sM_i)\rangle_{Q_i}^{+}.
 \tag{8}
\]

This iteration does not assert that original blocks are independent, does not change their mutual couplings inside the original expectation, and does not assert that a marginal left after a step is a free block law. Each conditional inequality is taken in the same original measure. Adjacent blocks are permitted; no separating lattice layer is discarded.

The plus boundary is represented by finite nonnegative fields on \(Q_i\). For \(u\ge0\), the added field \(uw_x\) is also nonnegative. GHS, contracted against the nonnegative weights twice, says that the source variance decreases as any such field increases. Consequently,

\[
 \frac{d^2}{du^2}\log\langle e^{uM_i}\rangle_{Q_i}^{+}
 =\operatorname{Var}_{Q_i,+,uw}(M_i)
 \le\langle M_i^2\rangle_{Q_i}^{\mathrm f}.
 \tag{9}
\]

Integrating twice from zero and inserting \(s=t/\sqrt V\) in (8) gives (6). The specific GHS input is the third-cumulant inequality in nonnegative fields, stated in [Lebowitz, equation (1.8)](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf). This is not the disputed coupling-monotonicity claim for fourth cumulants.

For the prescribed infinite state, keep the finite source and blocks fixed and exhaust the outer free box. The left MGF is a bounded finite-spin observable for each fixed \(t\); every source moment and its normalization converge. The finite block quantities on the right are already fixed. This proves (6) in the required state without a growing-volume interchange. Alternatively the same proof applies directly to its Gibbs conditional distributions. QED.

## Lee–Yang conversion

Let \(X=M/\sqrt V\). In each finite outer free box, the weighted Lee–Yang theorem and boundedness of \(X\) give the paired product

\[
 L(t)=\mathbb E e^{tX}=\prod_j(1+r_jt^2),\qquad
 \sum_jr_j=\tfrac12,\qquad
 \sum_jr_j^2=\frac{3-\mathbb E X^4}{12}=\frac\delta6.
 \tag{10}
\]

The exact product and its weighted-source scope are reconstructed in the inherited repair cited above. For a bounded symmetric source the entire MGF is of exponential type; pairing the imaginary zeros cancels the genus-one exponentials, and evenness removes the remaining linear exponential. There is no independent quadratic Gaussian factor. Applying \(\log(1+u)\ge u-u^2/2\) to finite partial products and then taking their locally uniform limit gives

\[
 \boxed{\displaystyle
 \log\mathbb E e^{tX}\ge\frac{t^2}{2}-\frac{\delta t^4}{12}.}
 \tag{11}
\]

At each fixed source, (11) passes to the infinite free state through the same bounded finite-spin limit. Hence no zero theorem for an unbounded limiting field is required.

Subtract (6) from (11). For every \(t>0\),

\[
 \delta\ge12\left(\frac{1-B}{2t^2}-\frac A{t^3}\right).
 \tag{12}
\]

If \(A=0\), comparison at \(t\downarrow0\) forces \(B\ge1\). For \(B<1\), put \(t=3A/(1-B)\). Equation (12) becomes (3). This value is the maximizer of its right side. In particular a sequence with \(\delta_N\to0\) and \(B_N\le1-\varepsilon\) must satisfy

\[
 A_N\ge\sqrt{2/9}\,\varepsilon^{3/2}\delta_N^{-1/2}.
 \tag{13}
\]

## Critical block scale

Write

\[
 G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
 \chi_r=\sum_{x\in\Lambda_r}G(x),\qquad
 q_r=\frac1{|\Lambda_r|}\sum_{x\in\Lambda_r}
             \langle\sigma_x\rangle_{\Lambda_r}^{+}.
 \tag{14}
\]

The two required critical facts are \(\chi_r\uparrow\infty\) and \(q_r\to0\). The first is divergence of critical susceptibility. The second follows from the established continuity of the three-dimensional critical Ising transition. A primary source for continuity is [Aizenman–Duminil-Copin–Sidoravicius](https://arxiv.org/abs/1311.1937). Here is the required conversion from central to average plus magnetization, including the boundary layer.

Let \(m_s=\langle\sigma_0\rangle_{\Lambda_s}^{+}\). At every site of \(\Lambda_r\) whose distance to the complement exceeds \(s\), domain comparison bounds its plus mean above by \(m_s\). The remaining sites occupy at most a fraction \(C(s+1)/r\). Thus, for fixed \(s\) and \(r>s\),

\[
 0\le q_r\le m_s+C(s+1)/r.
 \tag{15}
\]

First send \(r\to\infty\), then \(s\to\infty\). Critical continuity gives \(m_s\downarrow0\), proving \(q_r\to0\). This supplies no decay rate.

For sources (4), there exist constants \(c,C>0\), independent of \(N\), such that

\[
 cN^3\chi_N\le V_N\le CN^3\chi_N.
 \tag{16}
\]

For completeness, source covariance with \(T_N=\sum_{y\in\Lambda_{2N}}\sigma_y\) is at least \(W_N\chi_N\), while \(\mathbb ET_N^2\le|\Lambda_{2N}|\chi_{4N}\). Covariance Cauchy–Schwarz gives \(V_N\ge W_N^2\chi_N^2/(|\Lambda_{2N}|\chi_{4N})\). The dimension-three sliding infrared estimate

\[
 \chi_R\le K(R/r)^2\chi_r\qquad(R\ge r\ge1)
 \tag{17}
\]

then proves the lower bound, using (4); the upper bound follows from \(V_N\le a_0W_N\chi_{2N}\). Equation (17) is [Aizenman–Duminil-Copin, Theorem 5.6, equations (5.23)–(5.24)](https://arxiv.org/abs/1912.07973), whose scope is \(d>2\) and \(\beta\le\beta_c\). The predecessor's boundary-window note gives these finite source estimates with constants and the same normalization. No four-dimensional scaling theorem is imported.

Tile \(\mathbb Z^3\) by disjoint translates of \(\Lambda_r\), with spacing \(2r+1\), and retain the blocks intersecting \(\Lambda_N\). For \(1\le r\le N\), their total volume is at most \(CN^3\). All near-face and edge sites remain in their blocks. Translation of (14), \(w\le a_0\), and zero-field GKS domain comparison give

\[
 A_{N,r}\le C\frac{N^3q_r}{\sqrt{V_N}},\qquad
 B_{N,r}\le C\frac{N^3\chi_{2r}}{V_N}
             \le C\frac{\chi_{2r}}{\chi_N}.
 \tag{18}
\]

For the free block variance bound, each correlation row sum is at most the infinite-state \(\chi_{2r}\). Partial blocks of source support cause no difficulty: retain the full cube with zero weights at its unused sites.

## Unconditional amplification

For all sufficiently large \(N\), make the following deterministic choice, using the actual critical susceptibilities:

\[
 r_N=\max\left\{1\le r\le\lfloor\sqrt N\rfloor:
                       \chi_{2r}\le\sqrt{\chi_N}\right\}.
 \tag{19}
\]

The set is eventually nonempty. Every fixed integer \(r\) eventually belongs to it, because \(\chi_N\to\infty\); hence \(r_N\to\infty\). Moreover \(r_N\le\sqrt N\le N\) and (18) gives

\[
 B_{N,r_N}\le C\chi_N^{-1/2}\longrightarrow0.
 \tag{20}
\]

This is a scale selected from deterministic correlations, not after observing spins or currents. No pure-power assumption or effective numerical knowledge of \(\beta_c\) enters the proof.

For all large \(N\), \(B_{N,r_N}\le1/2\). Combining (3) and (18), and using \(W_N\ge\kappa N^3\), gives

\[
 \delta_N\ge c\frac{V_N}{N^6q_{r_N}^2},\qquad
 \boxed{\displaystyle
 \frac{\delta_NW_N^2}{V_N}\ge\frac{c}{q_{r_N}^2}
                  \longrightarrow\infty.}
 \tag{21}
\]

This proves (5) along every sequence of integer source scales tending to infinity. The constants can depend on \(a_0,\kappa\) and the fixed critical model, not on \(N\). For a smooth source with a real scale parameter, replacing its containing scale by the next integer leaves the same diffuse-source estimates, so the proof is not limited to dyadic or selected macroscopic scales.

The finite partition certificate includes every repeated-source contribution to \(\mathbb EM^4\). Equation (21) is a whole-source defect bound; no separated-four-point lower bound is asserted. It provides a physical current meeting lower bound through the standard exact switching identity, not through a comparison of different source laws.

## Conditional positive defect

Assume, additionally, fixed two-sided powers

\[
 c_-(1+|x|)^{-p}\le G(x)\le c_+(1+|x|)^{-p},
 \qquad 0<p<2.
 \tag{22}
\]

The target's remaining candidate range is \(1<p=2\Delta_\sigma<3/2\), so it lies inside this statement's range. Under (22), \(\chi_r\asymp r^{3-p}\) and \(V_N\asymp N^{6-p}\). Let

\[
 H_* =\limsup_{r\to\infty}\frac{r^3m_r^2}{\chi_r}.
 \tag{23}
\]

The following conclusion is conditional on \(H_*<\infty\):

\[
 \boxed{\displaystyle
 \liminf_{N\to\infty}\delta_N\ge\frac{c}{1+H_*}>0.}
 \tag{24}
\]

The constant \(c\) may depend on the fixed power bounds, \(p\), and the diffuse-source constants. It does not require a field limit or an assumed non-Gaussian branch.

To prove it, put \(\Delta=p/2<1\). For every sufficiently large integer \(s\), (22)–(23) imply \(m_s\le C\sqrt{1+H_*}\,s^{-\Delta}\). In a cube of radius \(r\), at most \(Cr^2\) vertices have each prescribed lattice distance \(s\) to the boundary. The mean at such a site is bounded by \(m_{s-1}\), or by one when \(s=0\). Therefore

\[
 \limsup_{r\to\infty}r^\Delta q_r
 \le C\sqrt{1+H_*}.
 \tag{25}
\]

Indeed, finitely many unboundedly normalized early layers contribute \(O(r^{-1})=o(r^{-\Delta})\), and the later layers contribute \(Cr^{-1}\sum_{s\le r}s^{-\Delta}\le Cr^{-\Delta}\). The restriction \(\Delta<1\) handles the actual boundary layer; center magnetization alone cannot be substituted for the whole block mean.

Choose a fixed sufficiently large integer \(k\) and use \(r=\lfloor N/k\rfloor\). Equation (18) gives

\[
 \limsup_N B_{N,r}\le Ck^{-(3-p)},\qquad
 \limsup_N A_{N,r}^2\le C(1+H_*)k^p.
 \tag{26}
\]

Choose \(k\) once so the first upper bound is less than \(1/2\); it is independent of \(N\). Equation (3) proves (24). For any eventual nondegenerate field-law limit of these normalized sources, the ordinary uniform Ising moment bounds give fourth-moment convergence along the law-convergent subsequence, so (24) excludes a Gaussian marginal there. This does not construct such a limit.

An optional stronger consequence of the same block bound is a super-Gaussian limiting tail. For a fixed smooth source and each fixed \(t\ge1\), choose \(r/N\asymp t^{-1/(3-\Delta)}\), then send \(N\to\infty\). Equation (6) gives

\[
 \limsup_{N\to\infty}\log\mathbb E e^{tM_N/\sqrt{V_N}}
 \le C t^{3/(3-\Delta)}.
 \tag{27}
\]

The constant depends on the bounded \(H\) premise. Spin-flip symmetry gives both tails, and Chernoff implies \(\mathbb P(|X|>u)\le2e^{-cu^{3/\Delta}}\) for sufficiently large \(u\) for any limiting marginal. The order of limits in (27) matters: it is not a claim uniform in \(t\) growing arbitrarily with \(N\). The finite certificate (3) already supplies the required conditional positive defect without this tail refinement.

## Regular-variation extension

The conditional conclusion (24) also holds for every diffuse source family (4) if the pointwise power premise (22) is replaced by

\[
 \frac{\chi_{\lfloor\lambda N\rfloor}}{\chi_N}
       \longrightarrow\lambda^\alpha
 \quad\text{for every fixed }\lambda>0,\qquad \alpha>1,
 \tag{28}
\]

while retaining \(H_*<\infty\). No constant power amplitude is required, and no pointwise covariance asymptotic is inferred. The actual sliding infrared estimate forces \(\alpha\le2\): apply it to each fixed large dilation, take \(N\to\infty\), and then let that dilation tend to infinity. The proof below needs only \(\alpha>1\).

Fix \(0<\varepsilon<\alpha-1\). The following elementary form of the Potter bound follows from (28):

\[
 \frac{\chi_s}{\chi_r}\le
 C\left(\frac sr\right)^{\alpha-\varepsilon}
 \qquad(r\ge s\ge s_0).
 \tag{29}
\]

To see the required uniformity, extend \(\chi_t=\chi_{\lfloor t\rfloor}\) to real \(t\). For all sufficiently large \(t\), (28) at \(\lambda=1/2\) gives \(\chi_{t/2}/\chi_t\le2^{-(\alpha-\varepsilon)}\). Iterate this inequality to the last dyadic scale at least \(s\), then use monotonicity; the final gap is at most a factor of two. This proves (29) with a constant independent of \(r,s\). Also \(\chi_r/r\to\infty\), either by this same dyadic argument or by taking an exponent strictly between one and \(\alpha\).

The bounded \(H\) premise gives \(m_s\le C\sqrt{1+H_*}\sqrt{\chi_s}/s^{3/2}\) for all sufficiently large \(s\). Use the boundary-layer count from (25), split off finitely many early layers, and then apply (29):

\[
 \begin{aligned}
 q_r
 &\le \frac{C_{s_0}}r+
 \frac{C\sqrt{1+H_*}}r
          \sum_{s=s_0}^{r}\frac{\sqrt{\chi_s}}{s^{3/2}}\\
 &\le \frac{C_{s_0}}r+
 C\sqrt{1+H_*}\sqrt{\chi_r}\,
 r^{-1-(\alpha-\varepsilon)/2}
          \sum_{s=s_0}^{r}s^{(\alpha-\varepsilon-3)/2}.
 \end{aligned}
 \tag{30}
\]

The exponent in the sum is greater than \(-1\), precisely because \(\alpha-\varepsilon>1\). Its sum is at most \(Cr^{(\alpha-\varepsilon-1)/2}\). The early-layer contribution is \(o(\sqrt{\chi_r}/r^{3/2})\), since \(\chi_r/r\to\infty\). Therefore

\[
 \limsup_{r\to\infty}
 \frac{r^3q_r^2}{\chi_r}\le C(1+H_*).
 \tag{31}
\]

Fix an integer \(k\ge3\) and use \(r=\lfloor N/k\rfloor\). Combining (16), (18), (28) and (31) gives

\[
 \limsup_N B_{N,r}\le C(2/k)^\alpha,\qquad
 \limsup_N A_{N,r}^2\le C(1+H_*)k^{3-\alpha}.
 \tag{32}
\]

The constants preceding the powers of \(k\) are independent of this fixed \(k\). Choose one sufficiently large \(k\) so that the first upper bound is strictly below \(1/2\), then apply (3). This again proves \(\liminf_N\delta_N\ge c/(1+H_*)>0\), with \(c\) allowed to depend on \(\alpha\), the fixed model and diffuse-source constants. The order is: choose \(k\) once, then send \(N\to\infty\). Neither slow variation nor integer rounding is discarded uniformly over a growing \(k\).

This extension applies to the original source normalization because (16) already holds for arbitrary diffuse positive sources in the actual state. Susceptibility regular variation is a separate unproved input here; it is not claimed to follow from free-field tightness or a Gaussian subsequential limit. The extension removes a constant-amplitude assumption from this conditional non-Gaussianity route.

## Remaining estimate

The predecessor proves that bounded \(H_*\) is equivalent to tightness of one diffuse uncentered plus-boundary source at one fixed finite dilation, normalized by its original infinite-free standard deviation. That premise was not proved there. The present result upgrades what it would imply, without proving it.

Under the power envelope (22), its needed plus bound is \(m_r\lesssim r^{-p/2}\), or equivalently, up to constants and fixed changes of scale, total plus-block magnetization \(\lesssim r^{3-p/2}\). One direction is the layer proof above. For the reverse direction, \(\Lambda_r\subset x+\Lambda_{2r}\) for \(x\in\Lambda_r\), so every plus mean in \(\Lambda_r\) is at least \(m_{2r}\), and \(m_{2r}\le q_r\).

Even bounded \(H_*\) without a power premise would imply \(m_r\lesssim r^{-1/2}\) by the infrared upper bound \(\chi_r\lesssim r^2\). The inspected primary paper [van Engelenburg–Garban–Panis–Severo, version 2, after Theorem 1.12](https://arxiv.org/html/2510.23423v2#S1.SS1.SSS2) explicitly leaves polynomial three-dimensional one-arm upper bounds open, including the finite wired measure. The cited higher-dimensional upper bounds cannot be applied here.

In FK language the block plus mean is expected source mass connected to the wired boundary. The missing estimate therefore concerns this boundary-connected mass relative to bulk fluctuations. A lower bound on a large free FK cluster does not supply it. The direct cluster identity \(\kappa_4(M)=3\operatorname{Var}(\sum_CW_C^2)-2\mathbb E\sum_CW_C^4\) retains competing terms and by itself does not replace (23).

The unconditional theorem (21) avoids that unproved rate by choosing microscopic-to-macroscopic blocks slowly. Its cost is that \(A_{N,r_N}\) need not stay bounded. A positive source-scale defect would follow from blocks for which the free variance fraction stays below one while the normalized total wired response remains bounded; proving that simultaneous estimate is the concrete unresolved obstruction on this route.

No exponent, pure-power amplitude, full scaling convergence, or special-conformal covariance is established here. The arguments above are analytic derivations, not claims inferred from numerical experiments. The block and Lee–Yang algebra was co-developed within the exploration branch; no additional independent review or formal certification is claimed.
