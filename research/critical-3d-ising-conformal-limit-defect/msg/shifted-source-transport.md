# Full-correlator source transport and its seed budget

Research date: 2026-10-08. The sharper intermediate inequality in the [fixed-pivot current theorem](../work/current-localization.md) proves the full-correlator source comparison that was left exploratory in [the neighboring transport note, Section 7](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/scale-transfer.md). This strengthens deterministic edge-path transport to polynomial transport in the actual critical state. Positive iteration from exact repeated-label seeds nevertheless gives precisely the previously bounded arbitrary-hub envelope.

## Finite source comparison

Use a finite zero-field ferromagnetic Ising model and write \(G_{xy}=\langle\sigma_x\sigma_y\rangle\), \(Q(a,b,c,d)=-U_4(a,b,c,d)\). Labels are marked occurrences; all statements include repetitions. Define the unnormalized current mass

\[
T_z=G_{ab}G_{cd}\,\mathbb P^{ab,cd}(a,b,c,d,z\text{ all connected}).
\]

The fixed-pivot theorem gives \(2T_z\ge G_{az}Q(z,b,c,d)\). The all-five-connected event is contained in the all-four-connected event, whose unnormalized mass is \(Q(a,b,c,d)/2\). Consequently

\[
\boxed{Q(a,b,c,d)\ge G_{az}Q(z,b,c,d).}
\tag{1}
\]

Permuting the distinguished source gives the same statement for every coordinate. Reversing the move gives the reverse comparison. The proof requires no coupling monotonicity of \(Q\), no current positive-association assertion, and no nonlocal event limit. Vanishing source partition sums are handled by the unnormalized identities of the fixed-pivot theorem.

The coefficient is sharp in this finite-graph class. Attach a leaf \(a\) to \(z\), leave \(b,c,d\) in the remaining graph, and set \(t=\tanh K_{az}\). Conditional expectation of the leaf gives \(G_{az}=t\) and \(Q(a,b,c,d)=tQ(z,b,c,d)\).

For positive denominators put \(p_{ab\mid cd}=Q(a,b,c,d)/(2G_{ab}G_{cd})\). Equation (1) retains the exact denominator ratio:

\[
p_{ab\mid cd}
\ge G_{az}\frac{G_{zb}}{G_{ab}}p_{zb\mid cd}
\ge G_{az}^2p_{zb\mid cd}.
\tag{2}
\]

The last step uses GKS, \(G_{zb}\ge G_{za}G_{ab}\). The squared coefficient is also sharp with marked coincidences: on the two-vertex graph \(a,z\), writing \(g=G_{az}\), one has \(p_{aa\mid zz}=g^2\) and \(p_{za\mid zz}=1\).

## Exact transport envelope

For ordered quadruples \(\mathbf x,\mathbf y\), iteration of (1) gives

\[
Q(\mathbf x)\ge K(\mathbf x,\mathbf y)Q(\mathbf y),
\qquad K(\mathbf x,\mathbf y)=\prod_{i=1}^4G(x_i,y_i).
\tag{3}
\]

Because \(Q\) is symmetric, the strongest coefficient from direct coordinate moves is

\[
K_*(\mathbf x,\mathbf y)=\max_{\pi\in S_4}\prod_{i=1}^4G(x_i,y_{\pi(i)}).
\tag{4}
\]

Intermediate moves do not enlarge this coefficient. Along any trajectory of one marked occurrence, GKS gives

\[
\prod_{j=1}^mG(v_{j-1},v_j)\le G(v_0,v_m).
\tag{5}
\]

Tracking the four occurrences through a sequence of moves and permutations reduces its coefficient to at most one matching in (4). This remains true when labels temporarily coincide.

Suppose lower seeds \(0\le L(\mathbf y)\le Q(\mathbf y)\) are available on a set \(\mathcal S\). For nonnegative target weights \(W(\mathbf x)=\prod_iw_i(x_i)\), the exact supremum over positive seed selection and averaging is

\[
\boxed{
\mathcal E_{\mathcal S}(W,L)
=\sum_{\mathbf x}W(\mathbf x)
\sup_{\mathbf y\in\mathcal S}K_*(\mathbf x,\mathbf y)L(\mathbf y)
\le Q(M_1,M_2,M_3,M_4).
}
\tag{6}
\]

Here the allowed combinations have coefficients \(q(\mathbf x,\mathbf y)\ge0\) satisfying \(\sum_{\mathbf y}q(\mathbf x,\mathbf y)\le W(\mathbf x)\) for each original tuple. Their output is \(\sum_{\mathbf x,\mathbf y}q(\mathbf x,\mathbf y)K_*L\). This constraint proves the upper bound by the supremum; choosing a maximizing seed, or an approximate maximizer on a countable graph, proves equality of the optimization. Positive branching into intermediate tuples obeys the same conclusion: leaf coefficients have total mass at most the original tuple mass, and (5) collapses every leaf trajectory. Unnormalized summation over possible intermediate sites has no such justification.

There is a useful finite smooth version. Let \(v_i\ge0\) have positive total mass \(A_i=\sum_yv_i(y)\), and let \(F_i(y)=\sum_xw_i(x)G(x,y)\). Average (3) using the four independent probability weights \(v_i/A_i\), then sum the four target coordinates independently:

\[
\boxed{
Q(M_1,M_2,M_3,M_4)
\ge\frac{Q(v_1F_1,v_2F_2,v_3F_3,v_4F_4)}{\prod_iA_i}
\ge\prod_i\frac{\inf_{\operatorname{supp}v_i}F_i}{A_i}\,
Q(v_1,v_2,v_3,v_4).
}
\tag{7}
\]

The notation \(Q(v_1,\ldots,v_4)\) means the fourfold linear smear. Its coefficients are nonnegative because pointwise \(Q\ge0\). The same argument applies to any subset of moved legs, leaving the other legs unchanged. Equation (7) is one admissible average; (6) keeps all source-dependent choices.

## Repeated-label closure

Every repeated-label quadruple can be permuted into \((u,u,v,w)\), and direct spin algebra gives

\[
Q(u,u,v,w)=2G_{uv}G_{uw}.
\tag{8}
\]

Transporting this exact seed to \(\mathbf x\) gives, for any matching,

\[
\begin{aligned}
2G(x_1,u)G(x_2,u)G(x_3,v)G(x_4,w)G(u,v)G(u,w)
&\le2\prod_{i=1}^4G(x_i,u),
\end{aligned}
\tag{9}
\]

by two applications of (5). Conversely, for any hub \(h\), the repeated seed \((h,h,x_3,x_4)\), with only the first two sources moved, gives exactly \(2\prod_iG(x_i,h)\). Therefore the strongest pointwise transport output from all exact repeated-label seeds is

\[
\boxed{B(\mathbf x)=2\sup_h\prod_{i=1}^4G(x_i,h).}
\tag{10}
\]

The closure can also be checked without tracing paths. For every coordinate \(i\) and replacement \(z\),

\[
G(x_i,z)B(\mathbf x^{i\to z})\le B(\mathbf x),
\tag{11}
\]

because \(G(x_i,z)G(z,h)\le G(x_i,h)\) for each hub. Induction proves that arbitrary finite positive transport hierarchies seeded by (8), source stars, or hub products stay below (10). Monotone convergence covers countably many leaves subject to the same mass constraint. After source smearing, their exact supremum is the [arbitrary-hub envelope \(\mathcal H^*\)](hub-current-bound.md). Thus the stronger transport theorem does not enlarge that previously audited certificate class.

This is a statement about the specified seeds. A separately established lower bound on a genuinely separated \(Q(\mathbf y)\) can exceed its hub product; (1), (6), and (7) retain that stronger information. No ceiling on transport from all conceivable fourth-cumulant seeds, or on the actual fourth cumulant, is proved here.

## Actual critical scale

First pass (1), (3), and the finite sums in (7) through a free-box exhaustion at fixed lattice spacing, fixed vertices, and fixed finite source supports. All quantities are finite spin moments and therefore converge. Apply translation invariance and the critical estimates only in the resulting prescribed homogeneous state.

In dimension three, the classical Simon–Lieb/MMS bound is

\[
G(x,y)\ge\frac{c}{(1+\lVert x-y\rVert_\infty)^2}.
\tag{12}
\]

This is the all-direction statement in [Duminil-Copin–Panis, equation (1.7)](https://arxiv.org/html/2404.05700v2), alongside the infrared upper bound (1.6). Consequently, a source displacement of at most \(CR\) obeys the uniform polynomial comparison

\[
c'R^{-2}Q(z,b,c,d)\le Q(a,b,c,d)\le C'R^2Q(z,b,c,d),
\tag{13}
\]

and the normalized comparison (2) has the lower factor \(c'R^{-4}\). Moving \(k\) coordinates has the unnormalized lower factor \(c_kR^{-2k}\). This improves the exponential lower factor obtained from products of nearest-neighbor \(\tanh\beta_c\), and it requires no positive normalized four-point amplitude as an assumption.

For a concrete two-scale smooth consequence, let \(w_{s,i}(x)=b_s f_i(x/s)\), with \(b_s>0\), where the four fixed nonzero nonnegative smooth tests have bounded pairwise disjoint supports, and put \(D_s=Q(w_{s,1},\ldots,w_{s,4})\). If \(R\ge r\) and both scales are sufficiently large, the source masses at scale \(r\) satisfy \(A_i(r)\asymp b_rr^3\), while (12) gives \(F_{R,i}(y)\ge cb_RR\) on the scale-\(r\) seed supports. Equation (7) yields

\[
\boxed{D_R\ge c\left(\frac{b_RR}{b_rr^3}\right)^4D_r.}
\tag{14}
\]

The constants depend only on the fixed tests. This is a coarse universal consequence of the exact kernel estimate, not its optimized value. In particular, it makes no assertion that this coefficient is sharp when source supports overlap.

An unconditional separated-source lower estimate follows more efficiently by using (8) with \(u=x_1\): for tuples of diameter at most \(CR\),

\[
Q(\mathbf x)\ge2G(x_1,x_2)G(x_1,x_3)G(x_1,x_4)\ge cR^{-6}.
\]

Separate summation of the four smooth legs gives

\[
D_R\ge cb_R^4R^6.
\tag{15}
\]

At \(R=a^{-1}\), \(b_R=c_0R^{\Delta-3}\), this is \(D_R\ge ca^{6-4\Delta}\). It exactly recovers the existing [credited source-star order](../work/collective-response-transfer.md); the new theorem is the transport of arbitrary shifted fourth cumulants, not a stronger unconditional power in (15).

For the entire repeated-label transport class, the existing hub-envelope budget gives, with \(V_{R,i}=\langle M_{R,i}^2\rangle\), \(V_{*,R}=\sqrt{\prod_iV_{R,i}}\), and \(\chi_R=\sum_{x\in[-R,R]^3}G(0,x)\),

\[
\frac{\mathcal H_R^*}{V_{*,R}}
\le C\frac{\chi_R}{R^3}\le\frac CR.
\tag{16}
\]

This uses the actual infrared upper bound and the positive-cube variance estimate proved in the linked hub note. It is an upper bound on the optimal stated certificate, not on \(D_R/V_{*,R}\).

Finally, geometric scale recursion cannot improve a transport coefficient with fixed initial and final marked tuples: (5) bounds every multiscale path by the direct full-correlator move. If a normalized pointwise quantity is used, the pair-correlation denominators telescope exactly. Writing \(A_j=G_{a_jb_j}G_{c_jd_j}\), a chain \(Q_{j+1}\ge m_jQ_j\) gives

\[
p_n\ge\left(\prod_{j=0}^{n-1}m_j\right)\frac{A_0}{A_n}p_0.
\tag{17}
\]

Replacing the \(m_j\) separately by coarse critical estimates cannot create amplification absent from this exact coefficient. A nonvanishing normalized conclusion requires stronger separated seeds or occupation information beyond positive source transport from (8).

## Review

The independent shifted-seed operator worker checked (1)–(11), including the sharp normalized example, matching-path reduction, smooth averaging normalization, all repeated-label cases, and hub-envelope invariance. The mathematical audit passed; one typographical superscript was corrected. The critical statements use only (12), finite source counting, and the previously audited hub budget.
