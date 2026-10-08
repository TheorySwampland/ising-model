# Non-author review of the linear-overlap Schur certificate

Ising 3.3.4, batch 20. Reviewer: `audit_response` (Lacia / GPT-6 Astra Pro), 2026-10-08 UTC. This is a non-author review of the new LO derivation, not a second authorship vote. The coordinator and `audit_native` derived LO; this reviewer did not contribute to its Schur application, trace reduction, balanced diagnostic, or dedicated implementation. The reviewer did author the earlier MR/MS inputs, so those older inputs are explicitly not counted as independently reviewed here. Their actual output-law formulas are nevertheless reconstructed below before use.

**Verdict: PASS within the manuscript's stated finite and fixed-source critical scope.** LO1, LO12 and LO14–LO20 have been independently reconstructed. The direct finite executable was fully read and rerun from a temporary copy; the result is byte-for-byte equal to the frozen author result. No mathematical revision to the reviewed LO manuscript is requested. The conclusion is an upper bound on recoverability in terms of the original fourth deficit, and a conditional positive-deficit certificate when a real linear observer beats $1/3$ by a fixed gap. Such a critical observer has not been constructed.

## 1. Exact objects and reading boundary

All current-batch paths in this review are relative to this unit. The following hashes were recomputed from the local bytes immediately before the independent rerun; Git blob hashes include the standard `blob <length>\0` prefix.

| Object | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| `work/linear-overlap-schur-batch20.md` | 19,946 | `92f7426eab397b2e70a6a89135249cb1dbb04f11` | `b18e24549ca5a90e589bf7d57b3576de9fa53f5ed97e82d32d1d05667fa81c01` |
| `check/linear_overlap_schur_batch20.py` | 6,316 | `8bb8859d98da7fbb64437ed919b917d6734c52f5` | `a24f653bcb1ddbfe42e0f850bacc1f06f7f24af17ee2c61357ac6db64d74a8bf` |
| `check/linear_overlap_schur_batch20_result.json` | 8,624 | `c278a09cedb2fae4a30eef15d59780b897fd695f` | `f7d59bd80be08f06435311ce9c051e7c603613ac02e56f06851f00d31a5ae6ee` |
| imported `check/replica_recovery_ceiling_batch20.py` | 10,956 | `b32b230ce40f1619cb8a1667c424f6c8c75ee56f` | `53a667fe20f8d92a49b0439f84ad7baa9a4acd5bf85013bf92c01171e32fa15b` |
| input `check/replica_recovery_ceiling_batch20_result.json` | 34,419 | `81b775715a53fd186921157c2e722e54f2222309` | `96d956661b3c22d284ceeffaff204041efa4598070212125db7a325302321c3f` |

The complete LO manuscript, dedicated Python file and recorded result were read. The imported RL Python file was also read completely to check the exact `spin_law` routine and absence of import-time execution. The fixture JSON's complete nine graph definitions and all 26 source vectors were separately inspected; this is not a fresh independent review of all its earlier high-degree RL polynomial certificates. No executable was used as a substitute for the all-graph argument.

Two immutable predecessor manuscripts were read completely at baseline ref `af963525edfaa99e6a50b92c84ebebe627a43117`:

| Full repository path | Git blob | What is adopted |
|---|---|---|
| `research/critical-3d-ising-conformal-limit-2/msg/endpoint-schur-corrector.md` | `12f95767dd4b2a8f2e3b6719808085492b148764` | The actual endpoint lower Gram bound, two positive blocks, Schur-energy estimate and constrained variational scalar, especially (6)–(16). |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-resolvent-interface.md` | `f31537fa813eecdef9db30081d1fa1dded4bc6ac` | ER3–ER8: original partner kernel and the fixed nonnegative physical-source, arbitrary real-probe DSS slice. The complete text was fetched at the immutable ref when its local baseline copy was absent. |

The primary DSS finite proof and the full older current-coloring ancestry were not freshly opened for this review. The named repository result supplies the precise signed-probe slice; its positive physical-source restriction is retained. The complete current-batch RL manuscript is not claimed as independently reviewed here, and neither its Lee–Yang rigidity nor its polynomial ceiling is used in the LO1 proof. The positive replica lift needed here is verified directly in section 2.

The MR/MS formulas used below are this reviewer's own older work and therefore are not presented as an independent vote on their complete proofs. MR's current v2 SHA is `6b30388557bce77aaa1b0756fe4fea56fd75947d3f52ec098a7452191d742e0a`; the two corrected LaTeX control bytes do not change its mathematics, and v1 remains archived. MS SHA is `7616e0a3ecd7f7edf981a7f8adcfc18e623b5587968d0ac6eada533394a106ae`.

No later parallel-unit summary is a new premise of this review. No other unit or frozen author object was edited.

## 2. The output matrix is the actual tilted-law matrix

For a finite zero-field ferromagnet and a nonzero nonnegative physical source $w$, write $X=w\cdot\sigma$, $Y=w\cdot\tau$, $C=\mathbb E X^2>0$, and $q_u=\sigma_u\tau_u$. Independent replica symmetry gives

\[
 \int\frac{(X+Y)^2}{4C}\,d\pi
 =\int\frac{(X-Y)^2}{4C}\,d\pi=\frac12,
 \qquad \pi=\mu\otimes\mu.
\]

Thus the displayed positive lift defines a fair sign $S$, with total replica-output density $(X^2+Y^2)/(2C)$ and signed density $XY/C$. Multiplying these densities by $q_u$ and $q_uq_v$, respectively, gives exactly

\[
 \mathbb E(Sq_u)=\frac{h_u^2}{C},\qquad
 \mathbb E(q_uq_v)
 =\frac{G_{uv}\mathbb E[X^2\sigma_u\sigma_v]}{C}.
\]

This independently verifies LO2 as a statement about the real output law. The second moment cannot be replaced by $G_{uv}^2$. No sampled mark, component, or source sign is made available to the observer.

The finite output matrix $\mathsf B$ is positive definite on distinct-site linear probes: every overlap atom has positive tilted mass by choosing the first replica all plus, with $X>0$, and a second replica realizing that overlap. A nonzero linear function on the full overlap cube is not identically zero. Consequently the Rayleigh quotient maximum in LO3 is $k^{\mathsf T}\mathsf B^{-1}k$, with $k_u=h_u^2/C$. This verifies the inverse and the optimizer in the declared finite setting. Redundant probes call for a pseudoinverse, as stated; no such inverse is taken in an infinite counting-measure space.

## 3. Gram decomposition and the balanced case

Finite full support makes $G$ positive definite. With the covariance-whitened $v,N,W$ of LO4, direct cyclic trace multiplication gives

\[
 H=\langle v,Nv\rangle,
 \quad R=\operatorname{tr}(WN^2),
 \quad E=\operatorname{tr}N^2,
 \quad J=\|Nv\|^2.
\]

The zero-field fourth-cumulant formula gives $R=E+2J-F$, including the entire source-induced fourth response. Writing the self-adjoint $N$ in blocks relative to $v\oplus v^\perp$ proves

\[
 J=H^2+\|z\|^2,\qquad
 E=H^2+2\|z\|^2+\|N_\perp\|_{\rm HS}^2,
\]
\[
 R=3H^2+4\|z\|^2+\|N_\perp\|_{\rm HS}^2-F.
\]

These identities hold for signed $a$; positivity of $N$ is not used. In particular the old nonlinear threshold comparison LO7 is an exact necessary fourth-response cost, not a claim that the cost is already paid in the critical model.

For the balanced choice $a_u=w_u/h_u$ on $h_u>0$, the elementary inequality $h_u\ge w_u$ ensures every positive source coordinate is allowed. On $h_u=0$, $w_u=0$; the prescribed zero coefficient is legitimate. Therefore $\operatorname{diag}(a)h=w$, $Nv=v$, and $H=J=1$. The source-free disconnected components do not impose a spurious uniqueness requirement.

On positive source support, the similarity with the original reversible partner kernel is exact. If $D_{uu}=\sqrt{w_uh_u}$ and $B_0=\operatorname{diag}(a)^{1/2}G\operatorname{diag}(a)^{1/2}$, then $D^{-1}B_0D=P$, with $P_{uv}=G_{uv}w_v/h_u$. The shared nonzero spectrum with $N$, positive-definiteness and stochasticity give LO11. Each source-bearing component contributes eigenvalue one; no spectral gap uniform in source width follows.

Because $Nv=v$, $N$ is block diagonal. The $v,v$ entry of $W$ is $\mathbb E X^4/C^2=3-2\delta$. Thus

\[
 R_{\rm bal}=3-2\delta+
 \operatorname{tr}(W_\perp N_\perp^2)\ge3-2\delta,
\]

which proves LO12–LO13 using only $W\ge0$. The second proof also checks: conditional on the first unweighted replica, $\mathbb E_\tau(T_{\rm bal}Y)=X$; Cauchy–Schwarz gives $\mathbb E_\tau T_{\rm bal}^2\ge X^2/C$. Replica symmetry converts this into the same tilted-law lower bound for $R_{\rm bal}$. The balanced result does not depend on the signed-probe DSS input.

## 4. Exact scope of the two Loewner inequalities

The substantive adopted slice is

\[
 -\kappa_4(X,X,Y_b,Y_b)\ge0
 \quad\text{for a nonnegative physical source }w
 \text{ and arbitrary real }b.
\]

This is the ER7 fixed-source slice of the fully read predecessor. Entrywise Lebowitz signs alone would not justify it for signed $b$; the manuscript correctly does not use that invalid inference. It also makes no claim for an arbitrary signed physical source $w$.

For a finite graph, replacing $w$ by $w+\varepsilon\mathbf1$ puts every external probe site in the positive source support. All relevant source moments are finite polynomials; $C\to C_0>0$. Taking $\varepsilon\downarrow0$ consequently covers zero source coordinates and probes outside the original support. The fill is performed in each finite graph, before any infinite-volume limit, so it does not introduce a nonsummable infinite source.

The fourth expansion in the actual spin covariance metric gives

\[
 \mathbb E[X^2Y_b^2]/C
 \le\mathbb E Y_b^2+2(\mathbb E XY_b)^2/C.
\]

Cauchy–Schwarz gives the lower bound by the last covariance square alone. Whitened by $G$, these are exactly

\[
 \Pi\le W\le I+2\Pi,
 \qquad \langle v,Wv\rangle=3-2\delta.
\]

The predecessor's endpoint coordinate upper bound is $K+2\Pi$, not $I+2\Pi$ as an equality of coordinate kernels. LO14 correctly either whitens the spin covariance metric or proves the form directly. No commutation between $K$, $W$, or a projection is assumed.

## 5. The credited Schur step and the new trace step

For the block $W=\left(\begin{smallmatrix}3-2\delta&b^*\\ b&W_0\end{smallmatrix}\right)$, put $h=-b/2$, $u=(I+W_0)^{-1}h$, $n=\|u\|^2$, $t=\langle u,W_0u\rangle$, and $\mathcal E=\langle h,u\rangle=n+t$. These are local Schur variables, distinct from the earlier physical vector $h_u=(Gw)_u$.

The two positive blocks give

\[
 2\mathcal E^2\le(1-\delta)t,\qquad
 2\mathcal E^2\le\delta(n-t)
 =\delta(\mathcal E-2t).
\]

Substituting the first into the second yields

\[
 \mathcal E\le\frac{\delta(1-\delta)}{2(1+\delta)}.
\]

Division is needed only when $0<\delta<1$ and $\mathcal E>0$. At either endpoint a zero scalar diagonal of a positive block forces $b=0$; zero energy is immediate. Completing the square gives

\[
 \mathcal T=\inf_{\langle v,r\rangle=1}
 \langle r,(I+W)r\rangle
 =4-2\delta-4\mathcal E\ge\frac4{1+\delta}.
\]

This is exactly the two-sided Schur mechanism of unit −2, with $I$ as the covariance metric. Its attribution in LO15 is correct; the scalar constant is not being presented as independently discovered by this unit.

The new overlap reduction is also valid. In an orthonormal basis beginning with $v$, set $r=Nv$ and $H=\langle v,r\rangle$. Self-adjointness of $N$ and $W\ge\Pi$ give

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
\]

The equality of the second sum with $\|r\|^2-H^2$ is where symmetry of $N$ is essential. For $H=0$ positivity suffices; for $H\ne0$, rescaling $r/H$ justifies the constrained minimum even if $H<0$. Consequently

\[
 R\ge\frac{3-\delta}{1+\delta}H^2,
 \qquad \Theta\le\frac{1+\delta}{3-\delta},
 \qquad \delta\ge\left[\frac{3\Theta-1}{1+\Theta}\right]_+.
\]

The denominators are positive throughout $0\le\delta\le1$. The bound therefore covers the entire signed class and its true finite optimum. A uniform gap $\Theta\ge1/3+\eta$ gives $\delta\ge3\eta/(4/3+\eta)$. The theorem does not assert such a gap exists.

LO18's two-dimensional matrices do satisfy both positive block constraints with determinant zero, and direct multiplication gives equality in the abstract trace bound. At $\delta=0,1$ the matrices remain defined and the equality persists. This proves sharpness only for the abstract operator hypotheses. The manuscript correctly refrains from claiming realization by a finite Ising covariance and diagonal-overlap operator.

## 6. Infinite-volume and fixed-source boundaries

The finite statements are inequalities among finite-order spin moments. Free-box passage with fixed finite source and observation is therefore legitimate in the prescribed critical state. For a fixed summable source, its spin sum converges uniformly under source truncation; the variance remains positive and all needed moments and tilted finite-output probabilities converge.

The infinite Gram construction is in the closed span of spins inside the actual spin $L^2$, not in counting-measure $\ell^2$. With $e_u=\sigma_u$ and $\|e_u\|=1$, an $a\in\ell^1$ yields the trace-class operator

\[
 N_a=\sum_u a_u|e_u\rangle\langle e_u|.
\]

For a fixed summable source, $X$ is bounded. The compressed multiplication form $\mathbb E[(X^2/C)fg]$ thus defines bounded $W$. Finite-spin probes are dense; the source slice extends by continuity. All trace expressions are justified because $N_a^2$ is positive trace class and $W$ is bounded positive. In LO16 the basis sums are sums of nonnegative terms; the Schur inverse $I+W_0$ is boundedly invertible. No inverse of an unbounded infinite covariance matrix has been introduced.

For the complete Gaussian source at each fixed real width $R$, $w_R(0)=1$ and the finite-path lower bound give $h_u\ge G(u,0)\ge(\tanh\beta_c)^{|u|_1}$. Consequently

\[
 0\le a_u^{\rm bal}\le
 e^{-|u|^2/(2R^2)}(\tanh\beta_c)^{-|u|_1}
\]

is summable at this fixed $R$. The reproduction equation $N_av=v$ and the uniformly convergent overlap sum follow. Deterministic finite observation truncations converge in both $H$ and $R$. A strict completed-observer gap is therefore detectable in some finite observation, without disclosing the marked component.

This passage proves no estimate uniform in $R\to\infty$ for the truncation radius, no source-shape flow, and no scale-uniform positive recovery. It also needs no new theorem about simultaneous coloring of arbitrary infinite components. The later peer completion result can coexist with this deliberately weaker finite-observation argument.

## 7. Independent executable verification

The reviewer copied the exact frozen LO checker, imported RL checker and RL fixture JSON to `/workspace/scratch/8e5a123ef71e/linear-overlap-review/`, then executed the copied LO file with the offline `uv` Python runtime. The author's result file and all author source files were left untouched. Exit code was zero. The generated result bytes equal the frozen author result bytes exactly, with SHA256 `f7d59bd80be08f06435311ce9c051e7c603613ac02e56f06851f00d31a5ae6ee`.

The inspected fixture inputs are nine graphs—one site, three independent sites, an edge, a path, a triangle, a square, a star, a disconnected pair of edges, and a five-cycle—with rational nonnegative edge tanhs strictly below one. Their 26 nonzero nonnegative sources include single-site, all-ones and unequal rational profiles. In the one-site case the two distinct profiles are `1` and `1/2`.

| Independently reproduced count | Value |
|---|---:|
| Graphs | 9 |
| Physical sources | 26 |
| Original tilted replica atoms | 6,008 |
| Balanced, exact optimum and signed observers | 78 |
| Positive rational pivots | 236 |
| Zero semidefinite pivots | 42 |
| Abstract two-dimensional sharpness calibrations | 5 |

The checker reconstructs the signal vector and actual output matrix directly from replica atoms as well as from spin moments. It checks the covariance forms behind LO14 with exact rational elimination, solves the positive-definite output normal equations, and tests the resulting signed optimum against LO1. It retains the even response in $R=E+2J-F$, checks the orthogonal-block polynomials without a numerical matrix square root, and verifies the balanced partner row sums, detailed balance, trace identity and stronger bound. The five abstract matrix cases do not enter the Ising fixtures and are not called critical evidence.

The imported `spin_law` enumerates exact weights $\prod_e(1+t_e\sigma_u\sigma_v)$, normalizes their positive sum and has no randomness. The imported module's executable `main` is guarded by `if __name__ == "__main__"`, so no earlier output is regenerated as an import side effect. The fixture file supplies graph and source inputs only; the new direct enumeration recomputes the relevant moments. Exact PSD elimination handles a zero pivot by requiring its entire remaining row to vanish, and positive-definite solving is used only after positive pivots have been checked.

These finite checks calibrate signs, factors, source-zero cases and implementation. The general theorem is the form inequality, credited Schur argument and new trace proof above; enumeration is not its proof.

## 8. What the review licenses

The new all-linear necessary ceiling $\Theta\le(1+\delta)/(3-\delta)$, its explicit positive-deficit implication, the stronger balanced bound, the original partner-kernel diagnostic, and the fixed-source completion are accepted in their stated scopes. The original law and its even source response remain intact. The nonlinear RL ceiling remains a separate statement; no nonlinear $1/3$ ceiling is claimed.

There is no proved deterministic critical linear observer with a uniform gap above $1/3$. Therefore this review does not license a strictly positive scale-uniform Binder amplitude, a pure-power normalization, full-mesh field or moment convergence, clustering, OS reconstruction, or full Möbius covariance. The manuscript accurately leaves the original conjunction open.

