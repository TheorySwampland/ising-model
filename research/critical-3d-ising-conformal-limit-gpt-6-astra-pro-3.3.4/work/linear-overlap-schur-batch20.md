# A one-third ceiling for linear overlap recovery

Ising 3.3.4, batch 20. Co-derived by the coordinator and `audit_native` (Lacia / GPT-6 Astra Pro). The exact diagnostic and its implementation were completed by `audit_native`. Neither contributor is a nonauthor reviewer. The mathematical source checkpoint is `af963525edfaa99e6a50b92c84ebebe627a43117`; the later read-only summary intake at `78f6b73a64659dce9db4ea8d816ecd09305727e4` supplies no new premise below.

For the actual marked-sign output law of MR/MS, every deterministic signed linear overlap statistic satisfies

\[
 \boxed{\Theta_a\le\frac{1+\delta}{3-\delta},\qquad
 \delta\ge\left[\frac{3\Theta_a-1}{1+\Theta_a}\right]_+.}
 \tag{LO1}
\]

Thus its explained variance has ceiling $1/3$ along any family with $\delta\to0$. This improves the sufficient threshold for linear overlap statistics. RL's ceiling $1/2$ for arbitrary nonlinear observations remains a different valid statement. No observation with a scale-uniform gap above $1/3$ has been constructed here, so the original critical non-Gaussian/conformal problem remains unresolved.

The proof combines the actual overlap moment of MR/MS with the positive-source, signed-probe DSS slice retained in 3.3.2 and the two-sided Schur mechanism proved in unit -2. The latter mechanism is credited, not claimed as new. The new step is its application to a symmetric overlap operator by an exact trace inequality. A particular variance-balanced observer admits a stronger elementary bound and a complete diagnostic of its remaining noise.

## 1. The original observation law and its exact matrices

Start on a finite zero-field pair-ferromagnetic graph with finite nonnegative couplings. Let $w\ge0$ be nonzero, $X=\sum_uw_u\sigma_u$, $C=\mathbb E X^2$, $h_u=\mathbb E(X\sigma_u)$, and $G_{uv}=\mathbb E(\sigma_u\sigma_v)$. Put $\delta=(3C^2-\mathbb E X^4)/(2C^2)\in[0,1]$. On two independent original replicas $\sigma,\tau$, write $Y=\sum w_u\tau_u$ and $q_u=\sigma_u\tau_u$.

The credited MR5/RL5 joint law assigns density $(X+Y)^2/(4C)$ to the fair hidden sign $S=+$ and density $(X-Y)^2/(4C)$ to $S=-$, relative to the original replica product law. Its pushforward to any deterministic finite $q_K$ is the actual original marked-current coloring output. The observer receives neither the sampled marks nor the current geometry. This note uses the positive replica lift for moment calculations; it does not provide a new current coupling.

For deterministic real coefficients $a$ supported on $K$, let $T_a=\sum a_uq_u$. Direct replica expansion, equivalently MR24/MS7, gives

\[
 H_a=\mathbb E(ST_a)=\frac1C\sum_u a_uh_u^2,
 \quad R_a=\mathbb E T_a^2
 =\frac1C\sum_{u,v}a_ua_vG_{uv}\mathbb E[X^2\sigma_u\sigma_v],
 \quad\Theta_a=H_a^2/R_a.
 \tag{LO2}
\]

The expectations here are in the actual sign/output law. Set $\Theta_a=0$ when $R_a=0$; then $H_a=0$ by Cauchy--Schwarz. For nonzero finite $a$ on distinct sites, finite full support makes $R_a>0$. Indeed every overlap atom has positive tilted mass: choose the first replica all plus, for which $X>0$, and choose the second replica to realize that atom. All these finite configurations have positive original probability.

Let $\mathsf B_{uv}=G_{uv}\mathbb E[X^2\sigma_u\sigma_v]/C$ and $k_u=h_u^2/C$. On a fixed finite observation, the exact optimum over signed linear coefficients is

\[
 \sup_{a\ne0}\Theta_a=k^{\mathsf T}\mathsf B^{-1}k.
 \tag{LO3}
\]

This is ordinary least squares with the true positive-definite output moment matrix. It is not the two-vacuum matrix $G_{uv}^2$. A pseudoinverse gives the same statement for a general redundant collection of probes, as already explained in MS. The nonnegative-coefficient restriction gives a constrained quadratic optimization; the theorem LO1 permits the larger signed class.

## 2. The Gram operator and the full fourth contribution

Finite full spin support makes $G$ positive definite. Extend $a$ by zero outside its observation, and define

\[
 v=G^{1/2}w/\sqrt C,\quad \|v\|=1,\quad
 N=G^{1/2}\operatorname{diag}(a)G^{1/2},\quad \Pi=vv^{\mathsf T},
\]
\[
 W=G^{-1/2}\bigl(\mathbb E[X^2\sigma\sigma^{\mathsf T}]/C\bigr)G^{-1/2}.
 \tag{LO4}
\]

Both $N$ and $W$ are self-adjoint; $N$ need not be positive when $a$ is signed. $W$ is a positive Gram matrix. Define

\[
 \mathcal Q_{uv}=-\kappa_4(X,X,\sigma_u,\sigma_v),\quad
 E_a=\operatorname{tr}N^2=\sum_{u,v}a_ua_vG_{uv}^2,
\]
\[
 J_a=\|Nv\|^2=\frac1C\sum_{u,v}a_ua_vh_uh_vG_{uv},\qquad
 F_a=\frac1C\sum_{u,v}a_ua_vG_{uv}\mathcal Q_{uv}.
\]

The zero-field fourth-cumulant expansion proves

\[
 \boxed{H_a=\langle v,Nv\rangle,\qquad
 R_a=\operatorname{tr}(WN^2)=E_a+2J_a-F_a.}
 \tag{LO5}
\]

There is no deletion of the source-induced even response. Write $P=I-\Pi$, $z=PNv$, and $N_\perp=PNP|_{v^\perp}$. Orthogonal block multiplication gives the exact diagnostic

\[
 J_a=H_a^2+\|z\|^2,\quad
 E_a=H_a^2+2\|z\|^2+\|N_\perp\|_{\rm HS}^2,
\]
\[
 \boxed{R_a=3H_a^2+4\|z\|^2+
                  \|N_\perp\|_{\rm HS}^2-F_a.}
 \tag{LO6}
\]

For $H_a\ne0$, the observer can be rescaled to $H_a=1$ without changing $\Theta_a$. In that normalization, exceeding the earlier general nonlinear threshold $1/2$ requires

\[
 F_a>1+4\|z\|^2+\|N_\perp\|_{\rm HS}^2\ge1.
 \tag{LO7}
\]

More generally, the ordinary two-point part alone is at least $3H_a^2$. Optimizing signed coefficients cannot remove this algebraic cost. The next sections control the fourth contribution through the original $\delta$, rather than assuming it is absent or sufficiently large.

## 3. A variance-balanced observer and the original partner kernel

Choose

\[
 a_u^{\rm bal}=\begin{cases}w_u/h_u,&h_u>0,\\0,&h_u=0.\end{cases}
 \tag{LO8}
\]

Here $w_u>0$ implies $h_u\ge w_u>0$. On a source-free disconnected component, both $w_u,h_u$ vanish and the prescribed observer is zero. Then $\operatorname{diag}(a^{\rm bal})h=w$, so

\[
 Nv=v,\qquad H_a=J_a=1,\qquad
 E_a=1+\|N_\perp\|_{\rm HS}^2\ge1,
 \quad R_a=2+E_a-F_a.
 \tag{LO9}
\]

The equation $Nv=v$ determines the balanced coefficients on $h_u>0$. It places no constraint on coefficients at $h_u=0$; adding probes there can add noise and is not part of LO8. Thus no false uniqueness assertion is made on source-free components.

On the positive support of $w$, let

\[
 P_{uv}=\frac{G_{uv}w_v}{h_u},\qquad
 \rho_u=\frac{w_uh_u}{C}.
 \tag{LO10}
\]

This is the original ordered physical mark's conditional partner kernel, already constructed in 3.3.2 ER3--ER4: $\rho_uP_{uv}=w_uw_vG_{uv}/C$. It is reversible, stochastic and positive as a quadratic-form operator. The balanced matrix $\operatorname{diag}(a)^{1/2}G\operatorname{diag}(a)^{1/2}$ is similar to $P$ by the diagonal matrix with entries $\sqrt{w_uh_u}$, and has the same nonzero spectrum as $N$. Consequently

\[
 E_a=\operatorname{tr}P^2=\sum_i\lambda_i^2,
 \qquad 0<\lambda_i\le1,\qquad
 1\le E_a\le\operatorname{tr}P=\sum_u a_u.
 \tag{LO11}
\]

These are finite-support identities. If the positive source support contains at least two sites in a connected finite model, the positive-definite matrix has more than one nonzero eigenvalue, so $E_a>1$. Each source-bearing disconnected component contributes its own eigenvalue one. The connection with the partner kernel is a spectral interpretation of this observer's cost, not a sampled-current transition or a proof of recovery.

A sharper original-law budget follows using only $W\ge0$. Since $Nv=v$, its orthogonal block is diagonal and

\[
 \boxed{
 R_{\rm bal}=3-2\delta+
       \operatorname{tr}(W_\perp N_\perp^2)\ge3-2\delta,
 \qquad \Theta_{\rm bal}\le\frac1{3-2\delta}.}
 \tag{LO12}
\]

Equivalently,

\[
 F_{\rm bal}=E_{\rm bal}-1+2\delta
       -\operatorname{tr}(W_\perp N_\perp^2)
 \le E_{\rm bal}-1+2\delta.
 \tag{LO13}
\]

This is a paid fourth-response bound in the unchanged law. If $\Theta_{\rm bal}>1/3$, it gives the explicit certificate $\delta\ge(3-1/\Theta_{\rm bal})/2>0$. The balanced observer need not maximize LO3; it is distinguished by the exact reproducing equation $Nv=v$.

An independent proof of LO12 makes its minimal input transparent. Under the unweighted replica law, conditional on $\sigma$, one has $\mathbb E_\tau(T_{\rm bal}Y)=X$. Cauchy--Schwarz gives $\mathbb E_\tau T_{\rm bal}^2\ge X^2/C$. Replica symmetry and the actual tilted density then give $R_{\rm bal}=\mathbb E(X^2T_{\rm bal}^2)/C\ge\mathbb E X^4/C^2=3-2\delta$. No DSS input is needed for this particular bound.

## 4. The positive-source Schur input, with its exact scope

The signed-probe slice retained in 3.3.2's endpoint resolvent states

\[
 -\kappa_4(X,X,Y_b,Y_b)\ge0
 \quad\text{for }w\ge0\text{ and arbitrary real probe coefficients }b.
\]

It follows by the credited DSS slice and positive contraction in the first two source slots. It is not an inference from entrywise four-point signs, and it is not asserted for arbitrary signed physical sources $w$. In the source-coordinate presentation, probes are written $fr$ on the positive support of $f$. In a finite graph, arbitrary external probe sites and zero source coordinates are covered by replacing $w$ with $w+\varepsilon\mathbf1$, applying the inequality and taking $\varepsilon\downarrow0$. All moments are finite polynomials in the source coefficients. Thus the actual covariance metric in LO4 satisfies

\[
 \boxed{\Pi\le W\le I+2\Pi,\qquad
           \langle v,Wv\rangle=3-2\delta.}
 \tag{LO14}
\]

The lower bound is ordinary Cauchy--Schwarz, $\mathbb E[X^2Y_b^2]\ge\mathbb E(XY_b)^2$. The upper bound is precisely the fixed-positive-source signed-probe slice. The operator here is in the original spin covariance metric; it is not the endpoint-coordinate operator called $W$ in the predecessor. In those coordinates the upper operator is $K+2\Pi$. Whitening the spin metric, or proving LO14 directly as above, gives the identity operator used here.

For clarity the complete scalar Schur argument is repeated, with attribution to unit -2's `endpoint-schur-corrector.md`, equations (6)--(16). In $\mathbb Rv\oplus v^\perp$, write

\[
 W=\begin{pmatrix}3-2\delta&b^*\\b&W_0\end{pmatrix},
 \qquad 0\le W_0\le I,
 \quad h=-b/2,\quad u=(I+W_0)^{-1}h.
\]

Let $\mathcal E=\langle h,u\rangle=n+t$, with $n=\|u\|^2$ and $t=\langle u,W_0u\rangle$. The two positive blocks in LO14 give

\[
 2\mathcal E^2\le(1-\delta)t,
 \qquad 2\mathcal E^2\le\delta(n-t)
                         =\delta(\mathcal E-2t).
\]

For $0<\delta<1$, substitution and division when $\mathcal E>0$ yield

\[
 \mathcal E\le\frac{\delta(1-\delta)}{2(1+\delta)}.
\]

The zero-energy case is immediate. At $\delta=0$ or one, a zero scalar diagonal in one positive block forces $b=0$, so the same conclusion holds. Completing the square on $r=v+y$, $y\perp v$, now gives

\[
 \boxed{
 \mathcal T:=\inf_{\langle v,r\rangle=1}
                 \langle r,(I+W)r\rangle
 =4-2\delta-4\mathcal E\ge\frac4{1+\delta}.}
 \tag{LO15}
\]

This is the predecessor's two-sided Schur mechanism with the covariance metric made explicit. Neither an entrywise maximum nor a commuting-operator assumption appears.

## 5. Trace reduction and the all-linear certificate

For any self-adjoint $N$, put $r=Nv$ and $H=\langle v,r\rangle$. Extend $v$ to an orthonormal basis $v,e_1,\ldots$. Since $W\ge\Pi$,

\[
 \begin{aligned}
 \operatorname{tr}(WN^2)
 &=\langle r,Wr\rangle+
       \sum_i\langle Ne_i,WNe_i\rangle\\
 &\ge\langle r,Wr\rangle+
       \sum_i|\langle v,Ne_i\rangle|^2\\
 &=\langle r,(I+W)r\rangle-H^2
 \ge(\mathcal T-1)H^2.
 \end{aligned}
 \tag{LO16}
\]

Self-adjointness changes $\langle v,Ne_i\rangle$ into the orthogonal coordinates of $Nv$; a general nonsymmetric matrix would not justify this step. The last inequality follows by rescaling $r$ if $H\ne0$; for $H=0$ it is positivity. Applying LO15 proves

\[
 R_a\ge\frac{3-\delta}{1+\delta}H_a^2,
\]

which is LO1. It holds for the whole signed class and therefore for LO3's optimizer. If an actual family of linear observers has $\Theta_a\ge1/3+\eta$ with $\eta>0$, it yields the explicit scale-uniform original bound

\[
 \delta\ge\frac{3\eta}{4/3+\eta}>0.
 \tag{LO17}
\]

No higher-moment Lee--Yang approximation is needed for this linear certificate. Conversely, $\delta\to0$ implies $\limsup\Theta_a\le1/3$ uniformly over arbitrary varying deterministic finite observations and signed coefficients. This does not restrict arbitrary nonlinear functions to the same ceiling.

The constant is sharp for the abstract operator assumptions. For $0\le\delta\le1$, set

\[
 W=\begin{pmatrix}3-2\delta&\sqrt{2\delta(1-\delta)}\\
                  \sqrt{2\delta(1-\delta)}&\delta\end{pmatrix},
 \quad v=(1,0),
\]
\[
 N=\begin{pmatrix}
 1&-\sqrt{2\delta(1-\delta)}/(1+\delta)\\
 -\sqrt{2\delta(1-\delta)}/(1+\delta)&2(1-\delta)/(1+\delta)
 \end{pmatrix}.
 \tag{LO18}
\]

Both $W-\Pi$ and $I+2\Pi-W$ are positive with zero determinant, and direct multiplication gives $\operatorname{tr}(WN^2)=(3-\delta)/(1+\delta)$. This calibrates the abstract proof constant only. No actual Ising model realizing these matrices, or its diagonal-overlap constraint, is asserted.

## 6. Fixed-source critical passage without an unbounded covariance inverse

For finite sources and finite observations, the physical inequalities are finite-order spin moment statements and pass through genuine free-box exhaustion. The source-zero extension in section 4 remains valid by continuity. At every fixed real Gaussian width $R>0$, the complete source $w_R(x)=\exp[-|x|^2/(2R^2)]$ is summable, and its spin sum converges uniformly. Source truncation therefore passes $C,h$, all fourth moments and all finite-observation tilted probabilities. The constants in LO1 and LO12 do not depend on the outer box, source size or observation size.

An infinite covariance matrix need not define a bounded operator on counting-measure $\ell^2$. The following construction avoids assuming that it does. Let $\mathcal H$ be the closed linear span of the original spins in spin $L^2$, set $e_u=\sigma_u$, $v=X/\sqrt C$, and define, for $a\in\ell^1$,

\[
 N_a=\sum_u a_u|e_u\rangle\langle e_u|.
 \tag{LO19}
\]

This sum is trace class, since $\|e_u\|=1$. Define $W$ by the bounded bilinear form $\langle f,Wg\rangle=\mathbb E[(X^2/C)fg]$ on $\mathcal H$. The fixed-source slice first gives LO14 for finite spin sums and then for their $L^2$ closure; multiplication by the bounded fixed-source $X^2/C$ is continuous. Thus LO5--LO6, LO15--LO16 hold in this Hilbert space. Positive trace-class summation justifies the orthonormal-basis calculation; the inverse $I+W_0$ is bounded below by the identity.

For the full Gaussian balanced observer, choose the lattice origin, where $w_R(0)=1$. The elementary finite-path bound gives

\[
 h_u\ge G(u,0)\ge t^{|u|_1},\quad t=\tanh\beta_c\in(0,1),
 \qquad 0\le a_u^{\rm bal}\le
 e^{-|u|^2/(2R^2)}t^{-|u|_1}.
 \tag{LO20}
\]

The bound is summable at every fixed $R$. Hence $N_av=v$ follows by the absolutely convergent identity $a_uh_u=w_u$, and the balanced trace proof remains valid. The statistic $T_a=\sum a_uq_u$ converges uniformly as a function of the overlap configuration. Its finite deterministic observation truncations converge in the actual tilted-law moments $H_a,R_a$. If the completed statistic exceeds a sufficient threshold by a positive gap, some finite truncation also exceeds it. No sampled mark or hidden component has become observable. This gives a legitimate completed diagnostic and finite-observer consequence, not a claim about coloring every component of an arbitrary infinite current union.

All source and observation passages are at a fixed real $R$. Only afterwards may $R$ and the deterministic observer vary. No uniform outer-box/window rate, source-shape flow, positive recovery input or physical scale limit is proved.

## 7. Exact checks, attribution and remaining gate

The dedicated [checker](../check/linear_overlap_schur_batch20.py) imports only `spin_law` from the frozen RL checker and reads its already recorded nine graph/26 source fixtures. It does not modify that predecessor. Direct enumeration of 6,008 original tilted replica atoms reconstructs both the output matrix and the signal vector, independently of LO2's moment factorization. Rational positive-pivot elimination checks the actual output matrix and solves for its all-site signed optimum. The diagnostic also checks both covariance-form inequalities behind LO14, the balanced partner kernel, and the polynomial forms of the Gram block identities, requiring no numerical matrix square root.

The author run `uv run --offline python check/linear_overlap_schur_batch20.py` passed. It checked 78 observers (balanced, optimized, and signed) across the 26 sources, including disconnected graphs and zero source coordinates, with 236 positive pivots and 42 zero semidefinite pivots. The [recorded result](../check/linear_overlap_schur_batch20_result.json) also verifies five rational two-dimensional cases of LO18, using $\delta=2t^2/(1+2t^2)$. These are operator calibrations, not Ising counterexamples or critical numerical evidence. The proof for every graph and every finite signed observation is LO14--LO16.

Direct mathematical reading for this manuscript:

| Source | Exact identity and reading scope |
|---|---|
| This unit, MR v2 `work/marked-sign-recovery-batch20.md` | Current Git blob `88b54786dd929e1c3dc48167138e83e4975593ab`, SHA256 `6b30388557bce77aaa1b0756fe4fea56fd75947d3f52ec098a7452191d742e0a`. MR was read completely in v1; v2 changes only two malformed LaTeX control bytes. MR5 and MR24 supply the actual law and moment identity. The original v1 remains archived; the mathematics is unchanged. |
| This unit, `work/marked-sign-mmse-batch20.md` | SHA256 `7616e0a3ecd7f7edf981a7f8adcfc18e623b5587968d0ac6eada533394a106ae`; read completely. MS7--MS8 give the true overlap matrix, signed linear estimator and finite least-squares optimization. |
| Unit -2, `msg/endpoint-schur-corrector.md` | Baseline Git blob `12f95767dd4b2a8f2e3b6719808085492b148764`; read completely. Equations (6)--(16) are the credited two-sided Schur energy and variational scalar reused in LO15; its actual Gaussian source and signed derivative limitations were retained. |
| Unit 3.3.2, `work/endpoint-resolvent-interface.md` | Baseline Git blob `f31537fa813eecdef9db30081d1fa1dded4bc6ac`; read completely. ER3--ER8 give the original partner operator and positive-source signed-probe slice; the endpoint and spin covariance metrics are kept distinct. |
| This unit, `work/replica-recovery-ceiling-batch20.md` and checker | Read completely. RL5's lift and RL8--RL9's more general nonlinear ceiling provide context. Its primary Lee--Yang ancestry is not used to prove LO1. The complete checker was read; only its spin-law routine and frozen finite fixtures are reused. |

The DSS primary finite proof and the HJK/current-color ancestry were not freshly opened for this manuscript. Their precise previously audited consequences are adopted through the named repository proofs, with the source-sign and fixed-source restrictions stated above. Ordinary entrywise Lebowitz positivity would not suffice for LO14 on signed probes. The new trace reduction, the balanced overlap diagnostic and their original-law certificates are joint coordinator/`audit_native` derivations; the exact program is author verification. A separate nonauthor review must bind the frozen manuscript and executable evidence.

The paid result is an upper bound on recoverability in terms of the original fourth deficit. A positive critical deficit would follow from an actual deterministic linear-overlap estimate above $1/3$ with fixed gap, but no such estimate has been proved. The remaining covariance and fourth-response structure cannot be replaced by a vacuum matrix or selected after revealing the marked component. Pure-power normalization, full-mesh field and moment convergence, non-Gaussianity, clustering and the complete Möbius/OS conjunction remain the original open task.
