# Local critical heating at every fixed strength

Date: 2026-10-12. Unit: **Ising 3.3.2**, batch 103. Coauthors: the continuing
root agent and `survey_early`. The independent reviewer is `survey_late`;
the [review](review-local-energy-heating-continuation.md) records its actual scope.
The original [fixed-lattice problem](../input/problem.md) remains **OPEN**.

The new step is a two-replica fourth-moment estimate that lets a Gaussian
quadratic Laplace bound be reused after each actual increase of the couplings.
It extends the already established local critical cooling result to **every
fixed local heating strength**, then to bounded signed profiles. The conclusion
concerns the entire original spin probability law. It supplies no anomalous
exponent, positive fourth-cumulant amplitude, uniqueness of the field limit,
or special-conformal identity.

## 1. Exact original-model statement and inherited input

Let \(\mu_c\) be the prescribed infinite-volume free critical, zero-field,
nearest-neighbor Ising state on \(\mathbb Z^3\), with edge coupling \(\beta_c\).
For each real \(R\to\infty\), let \(F_R\) be any finite set of nearest-neighbor
edges with endpoints in a translate of a cube of diameter at most \(LR\).
Fix \(K,L<\infty\); allow an arbitrary profile
\(|a_{R,e}|\le K\), depending on \(R\). Put
\[
 H_R=R^{-2}\sum_{e\in F_R}a_{R,e}\sigma_e,
 \qquad Y_R=H_R-\mu_c H_R,
 \qquad g_R(s)=\log\mu_c e^{sY_R},
 \qquad d\mu_{R,s}=e^{sY_R-g_R(s)}d\mu_c.                 \tag{1}
\]
Here \(\sigma_{\{x,y\}}=\sigma_x\sigma_y\). The actual perturbed coupling is
\(\beta_c+s a_{R,e}/R^2\). At every fixed \(R\), (1) is a bounded local
likelihood on the full configuration space; no infinite homogeneous Gibbs
likelihood is used.

**Theorem LHC.** With the critical energy-collapse input (3) below adopted,
for every fixed \(S<\infty\),
\[
 \sup_{|s|\le S}|g_R(s)|\longrightarrow0.                  \tag{2}
\]
This is uniform over all the profiles and translated cubes just specified,
and holds along all real scales. Both directions of \(\chi^2\), both relative
entropies, and full-configuration total variation tend to zero. Every fixed
positive or negative likelihood moment tends to one. Precise formulas and
the mixed-moment consequence are in §§6–7.

The substantial inherited input is
\[
 R^{-4}\operatorname{Var}_{\mu_c}
       \left(\sum_{e\in F_{B_R}}\sigma_e\right)\longrightarrow0,           \tag{3}
\]
where \(F_{B_R}\) contains every nearest-neighbor edge touching a fixed
macroscopic cube, including its boundary edges. Its source is legacy unit
3, [crossover-energy-response.md](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-3/work/crossover-energy-response.md),
equation (25) at zero cooling. The sharper positive-amplitude critical bound
is in that unit's [native-energy-curvature.md](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-3/work/native-energy-curvature.md),
(1), (15)–(16).

For clarity, the dependency is not hidden by a review label. On the branch
\(A_c=0\), the adopted direction-uniform \(|x|G_c(x)\to0\) and the Lebowitz
energy covariance bound give (3) by a bubble shell sum. On \(A_c>0\), the
source proof uses its classical Gaussian field theorem, the native energy
response bound, and the positive-semidefinite marked-pair fourth-cumulant
matrix deduced from DSS. These in turn inherit the repository's Euclidean
tangent argument. This batch checks the new continuation in full; it does
not claim a new independent audit of that entire upstream theorem chain.
The abstract theorem below separates this dependency explicitly.

The other critical input is the usual infrared pointwise bound
\(0\le G_c(x)\le C(1+|x|)^{-1}\). The finite Ising tools are GKS,
repeated-label Wick domination, and their free-volume passages.

## 2. An abstract positive-heating theorem

For each index \(N\), let \(\mu_{N,0}\) be a zero-field ferromagnetic pair
Ising law, finite with finite couplings or a bounded-local-observable limit
of finite free laws. Let \(A_N\) be a symmetric, finite-support, entrywise
nonnegative matrix. Define
\[
 H_N=\tfrac12\sigma^{\mathsf T}A_N\sigma,\qquad
 d\mu_{N,s}=\frac{e^{sH_N}}{\mu_{N,0}e^{sH_N}}d\mu_{N,0},\quad s\ge0,
 \qquad m_{N,s}=\mu_{N,s}H_N,\quad Y_{N,s}=H_N-m_{N,s}.
\]
All matrices below are restricted to the finite endpoint set of \(A_N\):
\[
 G_{N,s}(x,y)=\mu_{N,s}\sigma_x\sigma_y,\quad
 B_{N,s}=G_{N,s}^{1/2}A_NG_{N,s}^{1/2},\quad
 T_{N,s}=\operatorname{Tr}B_{N,s}^2.
\]
Assume only
\[
 Y_{N,0}\to0\text{ in }\mu_{N,0}\text{-probability},
 \qquad\limsup_N T_{N,0}<\infty.                            \tag{4}
\]
Then, for every fixed \(S\ge0\),
\[
 g_{N,0}(S):=\log\mu_{N,0}e^{S Y_{N,0}}\to0,
 \qquad \chi^2(\mu_{N,S}\Vert\mu_{N,0})\to0.               \tag{5}
\]
Also \(m_{N,S}-m_{N,0}\to0\) and
\(T_{N,S}-T_{N,0}\to0\). These conclusions are uniform on any fixed compact
positive parameter interval. No positive-semidefiniteness of \(A_N\) is assumed.

At each actual heated base, the couplings remain nonnegative and zero field
is preserved. In the infinite case, first exhaust by outer free boxes at
fixed \(N,s\). The local tilt is bounded, so the tilted limits are exactly
the normalized tilts above. Only afterward is \(N\) sent to infinity.

## 3. Small-step Gaussian Laplace estimate

At a fixed base \(s\), omit \(N\), and let \(b_s=\|B_s\|_{\rm op}\le\sqrt{T_s}\).
Repeated-label Wick domination says
\[
 \mu_s\prod_{i=1}^{2k}\sigma_{x_i}
 \le \sum_{\pi\text{ pairing}}\prod_{\{i,j\}\in\pi}G_s(x_i,x_j).
\]
For distinct labels this follows by switching the first source to each other
source and using that its double-current component contains an even number
of sources. Induct on the number of pairs. Coincident labels are handled by
\(\sigma_x^2=G_s(x,x)=1\) and the nonnegative subfamily that pairs those labels.

Because all coefficients of \(H^k\) are nonnegative, Wick comparison applies
term by term. For independent Gaussian \(\xi\) of covariance \(G_s\), the
comparison with \(\tfrac12\xi^{\mathsf T}A\xi\), including the equal first
moment, gives for \(u\ge0\), \(ub_s<1\),
\[
 \begin{split}
 0\le g_s(u)&:=\log\mu_s e^{u(H-m_s)}\\
 &\le-\tfrac12\log\det(I-uB_s)-\tfrac u2\operatorname{Tr}B_s
 \le\frac{u^2T_s}{4(1-ub_s)}.                              \tag{6}
 \end{split}
\]
The sufficient condition \(ub_s<1\) gives absolute convergence of the
Gaussian exponential series even when \(B_s\) has negative eigenvalues.
The last estimate sums the absolute trace remainder from order two.
In particular \(\operatorname{Var}_{\mu_s}H\le T_s/2\), by expansion at zero.
This does not differentiate a Laplace upper bound at a positive parameter.

This finite comparison, with a full switching proof and constants, is already
in equal-status unit 3.3.7, [thermal-geometry.md](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/thermal-geometry.md),
TG6–TG11. It is credited as an input, not claimed as a new theorem here.

## 4. Two replicas control the change of the trace budget

Let \(\sigma,\tau\) be independent with the actual law \(\mu_s\), and put
\(Z=\sigma^{\mathsf T}A\tau\). Direct contraction gives
\[
 \mathbb E Z^2=\operatorname{Tr}(AG_sAG_s)=T_s.              \tag{7}
\]
Apply four-spin Wick domination separately in each replica in the
nonnegative-coefficient expansion of \(Z^4\). For two independent Gaussian
replicas the fourth moment is exactly
\[
 \mathbb E Z^4
 \le3T_s^2+6\operatorname{Tr}B_s^4\le9T_s^2.               \tag{8}
\]
The Gaussian equality follows by conditioning on one replica or diagonalizing
\(B_s\); \(\operatorname{Tr}B_s^4\le(\operatorname{Tr}B_s^2)^2\) also holds
for an indefinite matrix.

Write \(L=d\mu_{s+\delta}/d\mu_s\) and
\(q_s(\delta)=\mu_s(L-1)^2\). The density on two replicas is
\(L(\sigma)L(\tau)\), so its squared likelihood error is
\((1+q_s)^2-1=2q_s+q_s^2\). Cauchy–Schwarz with (8) proves
\[
 \boxed{|T_{s+\delta}-T_s|
 \le3T_s\sqrt{2q_s(\delta)+q_s(\delta)^2}.}                \tag{9}
\]
This is the new estimate used to continue through the small-step radius.
It compares the same fixed matrix \(A\) at two successive actual laws.

## 5. Finite-step continuation, with the centering constants retained

Choose \(C\ge1\) such that \(T_{N,0}\le C\) eventually, and fix
\(\delta_0=(8\sqrt{2C})^{-1}\). Suppose at some fixed \(s\) that
\[
 T_{N,s}\le2C\text{ eventually},\quad
 Y_{N,s}\to0\text{ in }\mu_{N,s}\text{-probability},\quad
 m_{N,s}-m_{N,0}\to0,\quad g_{N,0}(s)\to0.                 \tag{10}
\]
For a fixed \(0<\delta\le\delta_0\), (6) at \(4\delta\) yields a uniform
bound on \(\mu_{N,s}e^{4\delta Y_{N,s}}\), since
\(4\delta b_{N,s}\le1/2\). Thus the exponentials at \(\delta,2\delta\)
are uniformly integrable and converge in probability to one. Hence
\[
 g_{N,s}(\delta),\ g_{N,s}(2\delta)\to0,\qquad
 q_{N,s}(\delta)
 =e^{g_{N,s}(2\delta)-2g_{N,s}(\delta)}-1\to0.              \tag{11}
\]
The center shift must be checked separately. Convexity and
\(g'_{N,s}(0)=0\), with bounded local energy at fixed \(N\), give
\[
 0\le m_{N,s+\delta}-m_{N,s}=g'_{N,s}(\delta)
 \le\frac{g_{N,s}(2\delta)-g_{N,s}(\delta)}{\delta}\to0.    \tag{12}
\]
The TV consequence of (11) transfers convergence of \(Y_{N,s}\) to the next
law, and (12) recenters it there. By (9),
\(T_{N,s+\delta}\le T_{N,s}(1+o(1))\). The exact normalizers telescope as
\[
 g_{N,0}(s+\delta)=g_{N,0}(s)
       +\delta(m_{N,s}-m_{N,0})+g_{N,s}(\delta)\to0.        \tag{13}
\]
Partition any prescribed finite interval \([0,S]\) into finitely many steps
of length at most \(\delta_0\). At each of these finitely many nodes,
\(T_{N,s_j}\le C\prod_{i<j}(1+o(1))\le2C\) eventually. The induction
therefore reaches \(S\). Running it to \(2S\) gives the likelihood error
relative to the original base,
\[
 \chi^2(\mu_{N,S}\Vert\mu_{N,0})
       =e^{g_{N,0}(2S)-2g_{N,0}(S)}-1\to0.                \tag{14}
\]
The trace differences and center shifts also sum to zero over these finitely
many steps. Uniformity follows from convexity for \(g\) and the centers,
and GKS monotonicity of the nonnegative-coefficient trace \(T_s\).
There is no iteration over an unbounded number of steps in this theorem.

## 6. Applying it to the critical model and signed profiles

First take \(0\le a_{R,e}\le K\). GKS positivity of all energy covariances
and (3) imply \(\operatorname{Var}_{\mu_c}H_R\to0\), uniformly in the
allowed profiles. Choose \(A_R(x,y)=R^{-2}a_{R,\{x,y\}}\) on the specified
edges; then \(H_R=\tfrac12\sigma^{\mathsf T}A_R\sigma\). Each row has at
most six nonzero entries. The infrared bound and three-dimensional shell
counting give
\[
 T_{R,0}\le\frac{C_{K}}{R^4}
      \sum_{x,z\in D_R}(1+|x-z|)^{-2}\le C_{K,L},          \tag{15}
\]
where \(|D_R|=O(R^3)\) and the inner shell sum is \(O(R)\). Bounded endpoint
shifts only alter the constant. The hypotheses (4) now hold uniformly.

For completeness, the already known cooling can be recovered from these
same two initial inputs. On the cooling path of fixed length \(S\), all
couplings remain nonnegative for large \(R\); GKS gives \(G_{R,-u}\le G_c\)
entrywise. Therefore its trace is at most \(T_{R,0}\), and (6) expanded at
that base gives \(\operatorname{Var}_{\mu_{R,-u}}H_R\le T_{R,0}/2\).
For \(\ell_R(u)=g_R(-u)\), integration from zero gives
\[
 0\le\ell_R(u)\le C_{K,L}u^2/4.                           \tag{16}
\]
The original \(Y_R\to0\) in probability and the bound at \(2S\) imply
uniform integrability at \(S\), so \(g_R(-S)\to0\). Together with (5),
this proves (2) for nonnegative profiles.

For a signed profile split \(a=a^+-a^-\) and write
\(Y_R=Y_R^+-Y_R^-\), with both parts centered under the same \(\mu_c\).
For every fixed real \(s\), Jensen and Cauchy–Schwarz give
\[
 1\le\mu_c e^{sY_R}
 \le\left(\mu_c e^{2sY_R^+}\,
           \mu_c e^{-2sY_R^-}\right)^{1/2}\to1.            \tag{17}
\]
Convexity gives compact-interval uniformity. The constants in (3), (15),
and (16) are uniform for the stated class. Equivalently, any sequence of
admissible profiles satisfies this proof with the same constants; the
sequential criterion proves the asserted uniformity over the class.

For \(L_{R,s}=d\mu_{R,s}/d\mu_c\), exact formulas now give
\[
 \begin{split}
 \chi^2(\mu_{R,s}\Vert\mu_c)&=e^{g_R(2s)-2g_R(s)}-1,\\
 \chi^2(\mu_c\Vert\mu_{R,s})&=e^{g_R(s)+g_R(-s)}-1,\\
 \mu_c L_{R,s}^{p}&=e^{g_R(ps)-p g_R(s)}\longrightarrow1
       \quad(p\in\mathbb R\text{ fixed}).                \tag{18}
 \end{split}
\]
The reverse likelihood moments under \(\mu_{R,s}\) use
\(\mu_{R,s}L_{R,s}^{-p}=e^{g_R((1-p)s)+(p-1)g_R(s)}\to1\).
Use \(D(P\Vert Q)\le\log(1+\chi^2(P\Vert Q))\) and
\(\operatorname{TV}(P,Q)\le\tfrac12\sqrt{\chi^2(P\Vert Q)}\).
This proves all probability-law claims of Theorem LHC. Two-sided exponential
uniform integrability also gives every fixed absolute moment of the original
centered \(Y_R\) tending to zero under each tilted law, uniformly on compact
parameter intervals; in particular its actual local energy variance vanishes.

## 7. Field maps and mixed moments: exact scope

For any deterministic measurable map \(\Psi_R\) from the full configuration
to any measurable observation or field space, data processing gives
\[
 \operatorname{TV}((\Psi_R)_*\mu_{R,s},(\Psi_R)_*\mu_c)\to0.                \tag{19}
\]
The same fixed normalization and the same collection of real Schwartz tests
can therefore be retained. For every observable \(F_R\in L^2(\mu_c)\),
\[
 |\mu_{R,s}F_R-\mu_c F_R|
 \le\sqrt{\chi^2(\mu_{R,s}\Vert\mu_c)}
                      \sqrt{\mu_c|F_R|^2}.              \tag{20}
\]
A useful completely finite formulation is the following. Let
\(M_i=\sum_x b_{i,x}\sigma_x\), with real coefficients satisfying
\(|b_{i,x}|\le c_i w_x\), \(w_x\ge0\), and let
\(V=\mu_c(\sum_xw_x\sigma_x)^2>0\). Repeated-label Wick and Hölder yield
\[
 \frac{|\mu_{R,s}\prod_{i=1}^mM_i-\mu_c\prod_{i=1}^mM_i|}{V^{m/2}}
 \le\sqrt{(2m-1)!!}\,\sqrt{\chi^2(\mu_{R,s}\Vert\mu_c)}\prod_i c_i.
                                                                  \tag{21}
\]
This uses an absolute-coefficient variance envelope, not a pointwise
inequality between signed spin sums. Absolutely summable Schwartz coefficient
lists follow by truncation at fixed \(R\). Thus all mixed moments transfer
under any normalization whose critical absolute-source envelope is bounded.
In the established variance-normalized tangent class that envelope is already
available. Equation (21) does not assert bounded moments at an as-yet unproved
fixed anomalous exponent; it preserves the existing correct-field-law to
required-moments implication.

The theorem keeps the perturbation in a finite region at every scale. It
does not identify the locally heated law with a homogeneous infinite-volume
supercritical state, remove a growing finite-box boundary error, or prove
irrelevance at the much larger actual variance-crossover scale. The sign of
\(A_c\), the fixed anomalous power and amplitude, a positive non-Gaussian
liminf, full field uniqueness, and complete Möbius covariance remain open.

## 8. Novelty boundary and finite algebra check

At the frozen remote main `070dcdf05c3784093e896738009e50a0c6670f56`, legacy
unit 3 already proved full-spin cooling and a growing cooling window. Its
auxiliary normalized insertion \(e^{tX^2/2}\) is rank-one source heating.
Unit 3.3.7 already proved (6) and the small spectral-radius positive energy
comparison. The present contribution is (9), its finite-step continuation
(10)–(14), and the resulting arbitrary fixed heating/signed-profile statement
on the same original law. No claim of priority outside this inspected record
is made.

The reproducible [finite check](../checks/local-energy-tilt-check.py) was run
with `uv run`; its [output](../checks/local-energy-tilt-check.json) covers
12 inhomogeneous zero-field ferromagnets on a 2×2×2 cube. Exact enumeration
of 256 configurations and 65,536 replica pairs verifies the contractions,
fourth-moment bounds, determinant comparison, likelihood identity, and (9),
including indefinite \(B\). It is an algebra regression check, not numerical
evidence for a critical exponent or for the inherited limit (3).
