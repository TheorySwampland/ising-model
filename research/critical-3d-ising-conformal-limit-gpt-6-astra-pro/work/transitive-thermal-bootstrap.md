# A restart-free thermal bootstrap on vertex-transitive finite graphs

**Source qualification.** The conclusions here that import CJN coupling monotonicity (7) are conditional on an unresolved proof input; (7) itself is not refuted. The strengthened upper model is controlled; disputed raw domination and the lower-model weakening proof cannot be smuggled back into the signed result. See the [source reassessment](reassessment-2026-10-04.md) and [current registry](../input/research-plan.json) (`SIGNED_WINDOWS`).

Research date: 2026-10-04. This is a conditional extension beyond the previous one-shot strengthening resolvent. An exact symmetry closure supplies an intrinsic susceptibility clock. The finite theorem below is valid on the stated symmetric graphs; its logarithmic-window corollary assumes a small original defect and a bubble/susceptibility comparison. Neither premise is proved for critical three-dimensional periodic boxes, and the theorem is not transferred to the specified infinite-volume free state.

## 1. Finite model, symmetry, and fixed normalization

Let a finite simple graph have n vertices and degree d>=1. Suppose a group acts transitively on its vertices and preserves its edge set E and its finite positive couplings K_e. Uniform couplings on a vertex-transitive graph are a special case. Choose a>0 with a<=min_e K_e. The zero-field Ising law is the usual law on this graph, with no external boundary spins. A periodic nearest-neighbor box is such a finite graph, but it is NOT a free-boundary box with the same vertices.

Write G_t for the covariance when EVERY edge in E is strengthened by t/chi_0:

\[
 K_e(t)=K_e+t/\chi_0,\qquad
 \chi_0=\sum_jG_0(i,j),\qquad
 M=(n\chi_0)^{-1/2}\sum_i\sigma_i.                         \tag{1}
\]

Transitivity makes the row sum independent of i at all t. The source and chi_0 are never renormalized along the path. Define

\[
 v(t)=E_tM^2=\chi_t/\chi_0,\quad
 D(t)=3v(t)^2-E_tM^4,\quad D_0=D(0),
\]
\[
 B(t)=\|G_t\circ G_t\|_{op}=n^{-1}\operatorname{tr}(G_t^2),
 \quad B_0=B(0),\quad m_0=\chi_0^2/n.                     \tag{2}
\]

The symbol d denotes graph degree, not space dimension. The equality defining B uses equal row sums of G_t circ G_t and its nonnegative entries; the trace identity then uses symmetry. In particular v(0)=1 and 0<D_0<=2. Positivity of D_0 also follows from raw Ursell monotonicity and the nonzero independent-site contribution.

Inputs are finite GKS, alternating fourth/sixth Ursell signs, and the already proved source-localized sparse-bond bound. The fourth/sixth signs are equation (6), attributed to Shlosman, in Camia--Jiang--Newman, arXiv:2207.12247v2. Their Theorem 1 (7) supplies raw-defect monotonicity for the later sandwiches. Repeated labels are allowed. These are published inputs, not new sign theorems or conclusions certified by the finite tests. The sparse-bond note explicitly records its additional current/dilution inputs and its Liu--Panis--Slade Appendix B provenance.

## 2. A closed differential system without a comparison pole

Set S(t)=int_0^t v(u) du. Direct differentiation and symmetry give

\[
 \boxed{D'(t)\le4d\,v(t)D(t),\qquad
        B'(t)\le2d\,v(t)B(t).}                            \tag{3}
\]

For completeness, the exact fourth derivative is

\[
 D'(t)=4d\,v(t)D(t)
 -\chi_0^{-1}\sum_{e=ij}\kappa_t(M,M,M,M,\sigma_i,\sigma_j).
                                                                    \tag{4}
\]

The last term is nonnegative before its minus sign, by positive source contraction of the sixth sign. To see the factor, let A_E be graph adjacency and H=A_E/chi_0. The tensor identity of `ursell-resolvent-strengthening.md` contracts each of four slots with HG_t w=d v(t)w, where w is the constant source in (1). This is an exact all-t eigenvector identity, not an original-model bound assumed to persist.

The covariance identity gives G_t'<=G_tHG_t ENTRYWISE. Multiplication by the nonnegative entries of G_t and summation gives

\[
 B'(t)\le(2/n)\operatorname{tr}(H G_t^3)
 \le(2d/(n\chi_0))\operatorname{tr}(G_t^3)
 \le2d\,v(t)B(t).                                        \tag{5}
\]

Here G_t is PSD, its operator norm is its positive row sum chi_t, and ||H||=d/chi_0. The middle trace bound follows from H<=(d/chi_0)I in Loewner order and G_t^3 PSD. NO commutation between H and G_t is needed, and no Loewner order is imposed on G_t'. Integrating (3) yields

\[
 D(t)\le D_0e^{4dS(t)},\qquad B(t)\le B_0e^{2dS(t)}.        \tag{6}
\]

The additional relation comes from the full-probability sparse-bond inequality at the CURRENT model. Define Q_e(t)=Cov_t(M^2,sigma_i sigma_j)>=0 and F_i(t)=E_t M sigma_i. Equal row sums imply

\[
 F_i(t)^2=(\chi_0/n)v(t)^2,\quad
 A(t)=\sum_iF_i(t)^4=m_0v(t)^4,\quad
 v'(t)=\chi_0^{-1}\sum_eQ_e(t).                            \tag{7}
\]

With constant comparison amplitude a on every edge, k=ad, the sparse theorem and its endpoint-safe inversion give

\[
 \mathcal A(t):=a\sum_eF_i(t)^2Q_e(t)
 \le D(t)+4ad\sqrt{B(t)A(t)D(t)}.
\]

Since mathcal A=a m_0 v(t)^2 v'(t), division by v(t)>=1 gives

\[
 \boxed{0\le v'(t)
 \le {D(t)\over a m_0v(t)^2}
           +4d\sqrt{B(t)D(t)/m_0}
 \le \alpha e^{4dS(t)}+\beta e^{3dS(t)},}                  \tag{8}
\]
\[
 \alpha={D_0\over a m_0},\qquad
 \beta=4d\sqrt{B_0D_0/m_0}.                               \tag{9}
\]

The endpoint-safe inversion is important: no assumption about the optimizing bond-selector probability is made. Amplitude a is admissible for every t>=0 because this is strengthening. The mechanism absent from a pure Riccati comparison is the small D(t) on the right side of (8).

## 3. An explicit finite first-crossing certificate

For any chosen barrier r>1 set

\[
 E_r(t)= {\alpha\over4dr}(e^{4drt}-1)
            +{\beta\over3dr}(e^{3drt}-1).                 \tag{10}
\]

**Theorem 1.** If E_r(T)<r-1 for some finite T>=0, then, for every 0<=t<=T,

\[
 \boxed{1\le v(t)\le1+E_r(t)<r,\quad
 D(t)\le D_0e^{4drt},\quad B(t)\le B_0e^{2drt}.}           \tag{11}
\]

**Proof.** Before a first crossing v=r one has S(t)<=rt. Integrating (8) then bounds v(t)-1 by E_r(t). If a crossing occurred by T, continuity would give r-1<=E_r(T), contrary to the hypothesis. Thus no crossing occurs, and (6) proves the other bounds. QED.

All quantities in the test E_r(T)<r-1 are ORIGINAL ones. No inaccessible intermediate covariance is an input. This is a finite sufficient certificate, not an assertion that it passes for all graphs or all T.

For comparison, the original matrix G_0(A_E/chi_0) has constant row sum d and spectral radius d. Its one-shot Neumann resolvent has the exact comparison restriction t<1/d. The new certificate has no such restriction. Its validity at a larger T depends instead on (10). Crossing t=1/d says nothing by itself about a physical transition. General covariance-matrix monotonicity assumptions, explored during this batch but not proved, are not used in (3)--(11).

## 4. A logarithmically growing strengthening interval

**Theorem 2.** Consider a sequence as above, with n_N->infinity, 1<=d_N<=d_*, a fixed a>0 admissible on every original edge, and

\[
 B_{0,N}\le C_Bm_{0,N},\quad m_{0,N}=\chi_{0,N}^2/n_N,
 \qquad D_{0,N}\longrightarrow0.                         \tag{12}
\]

These are explicit premises. In particular the bubble comparison and vanishing defect are not newly established at a three-dimensional critical point. Since B_0>=1, (12) entails m_0>=1/C_B.

For every FIXED 0<gamma<1/(6d_*), put

\[
 T_N=\gamma\log(1/D_{0,N}).                               \tag{13}
\]

For all sufficiently large N, uniformly in 0<=t<=T_N,

\[
 \boxed{v_N(t)-1\le C_\gamma D_{0,N}^{1/2-3d_*\gamma},}
\]
\[
 \boxed{D_N(t)\le C_\gamma D_{0,N}^{1-4d_*\gamma},\qquad
 B_N(t)\le C_\gamma B_{0,N}D_{0,N}^{-2d_*\gamma}.}          \tag{14}
\]

All exponents relevant to the variance and defect are positive. The numerical coefficient 1/(6d_*) is a sufficient bootstrap coefficient, not claimed optimal.

**Proof.** Choose r>1 so that 6d_*r gamma<1. Uniformly, alpha_N<=C D_0 and beta_N<=C sqrt(D_0). Formula (10) implies

\[
 E_r(T_N)\le C[D_0^{1-4d_*r\gamma}
                  +D_0^{1/2-3d_*r\gamma}]=o(1).
\]

Theorem 1 applies eventually. In particular sup(v-1)<=C D_0^eta for eta=1/2-3d_*r gamma>0, and

\[
 0\le S(t)-t\le T_N C D_0^eta=o(1) \quad(0<=t<=T_N).
\]

Return to (6) and (8), replacing e^{kdS(t)} by at most 2e^{kdt} for sufficiently large N. Integrating (8) now gives (14) WITHOUT r in the exponents. This second pass is why the final coefficient is stated with gamma, not r gamma. QED.

For the explicit choice gamma=1/(12d_*), equation (14) reads

\[
 T_N={\log(1/D_{0,N})\over12d_*},\qquad
 \sup_{t\le T_N}(v_N(t)-1)\le C D_{0,N}^{1/4},\quad
 \sup_{t\le T_N}D_N(t)\le C D_{0,N}^{2/3},\quad
 \sup_{t\le T_N}B_N(t)\le C B_{0,N}D_{0,N}^{-1/6}.
\]

In particular every fixed strengthening multiplier is eventually allowed, and every t_N=o(log(1/D_0,N)) has vanishing source loss. No uniform exponential integrability of the full microscopic Gibbs density at these growing strengths is required or asserted.

## 5. Arbitrary signed profiles on the same growing interval

Take any deterministic u_(N,e) with |u_(N,e)|<=T_N/chi_0,N. The upper bounding model K+T_N/chi_0 is homogeneous along E and obeys (14); the middle sign pattern need not preserve any symmetry. For the lower homogeneous model K-T_N/chi_0, use the PREVIOUS complete-weakening metric with n=n_N, comparison amplitude a, and all |E|=nd/2 edges:

\[
 0\le1-v_-\le T_N\left[
 2\sqrt{dD_0/(a m_0)}+2d\sqrt{B_0/m_0}\,D_0^{1/4}\right]. \tag{15}
\]

The original source normalization is retained in both bounding models. The lower path stays ferromagnetic eventually. Indeed 1<=chi_0<=n, and raw monotonicity down to independent spins gives

\[
 D_0\ge2/(n\chi_0^2)\ge2/n^3.
\]

Together with chi_0>=sqrt(n/C_B), this proves T_N/chi_0=O(log n/sqrt n)->0. Complete weakening from the cited metric is valid even before this simplification if its endpoint is ferromagnetic.

Entrywise GKS and raw CJN monotonicity then imply, uniformly over EVERY sign pattern in this growing box,

\[
 \boxed{|V(K+u)-1|\le L_N,\qquad D(K+u)\le C_\gamma D_0^{1-4d_*\gamma},}
\]
\[
 L_N:=C_\gamma[D_0^{1/2-3d_*\gamma}
                   +\log(1/D_0)D_0^{1/4}]\longrightarrow0. \tag{16}
\]

The actual normalized defect is at most C_gamma D_0^{1-4d_*gamma}/(1-L_N)^2 when L_N<1. Raw monotonicity is NOT normalized-defect monotonicity.

For fixed real or complex probe coefficients |z_i^j|<=c_j/(sqrt(n chi_0)), one coupling preserving both full spin marginals satisfies

\[
 \boxed{E\sum_j|M_{z^j}(K+u)-M_{z^j}(K)|^2
          \le4 L_N\sum_jc_j^2.}                          \tag{17}
\]

To construct it, couple K+ with K, and K+ with K+u, by the inherited positive-source FK construction; glue through the common upper spin marginal. Each monotone coupling has entrywise nonnegative error covariance and exact positive-source squared cost equal to the variance drop. The squared triangle inequality gives (17). This is not a signed-source martingale, a bound on a test supremum, or microscopic total-variation convergence. Conditional on an externally sampled profile, the same argument holds with fresh spin sampling; a profile chosen from that very spin realization is not automatically covered.

## 6. Periodic-field consequence and the boundary limitation

For a nearest-neighbor periodic box (Z/NZ)^3, N>=3, n=N^3 and d=6. Use the cell-smoothed field on the unit torus

\[
 \Psi_N(x)=\sqrt{n/\chi_0}\,\sigma_i
 \quad\hbox{on the cell belonging to }i.
\]

For the explicit degree-six choice above, T_N=log(1/D_0,N)/72 and L_N=O(D_0,N^(1/4) log(1/D_0,N)). Each Fourier test has coefficients of modulus at most (n chi_0)^(-1/2). The SAME coupling in (17), followed by a nonnegative Fourier-mode sum, gives for every s>3/2

\[
 \boxed{E\|\Psi_N^{u}-\Psi_N\|_{H^{-s}(\mathbb T^3)}^2
 \le4L_N\sum_{k\in\mathbb Z^3}(1+4\pi^2|k|^2)^{-s}\to0.} \tag{18}
\]

No short-distance power envelope is needed for this coarse topology. Tightness in H^{-s} follows by first choosing 3/2<s_0<s, obtaining a uniform second moment in H^{-s_0}, and using compact Sobolev embedding on the torus. Any existing subsequential field law and its fixed smooth mixed moments are preserved. Mixed moment passage uses (17), Holder, and finite Ising pairing bounds under V_+<=1+o(1). Vanishing D_0 makes convergent dominated finite probe vectors Gaussian by the inherited finite Wick-deficit inequality. The constant Fourier mode is exactly M, and has variance one with uniformly bounded higher moments, so its limit is N(0,1). The full spatial covariance, uniqueness, and existence of nonconstant spatial fluctuations are not identified here; a constant Gaussian field is not excluded by these conclusions alone.

This application is CONDITIONAL on (12) for those periodic graphs. It is not a theorem asserting (12) at beta_c. In particular it is NOT a result for the unit's specified infinite-volume free critical state, nor for finite boxes with free boundaries. A three-vertex free path already has unequal susceptibility rows (1+t+t^2,1+2t,1+t+t^2), so the closure F_i(t)^2=(chi_0/n)v(t)^2 fails there. Bulk-to-boundary control sufficient to replace this symmetry is still missing. The earlier general-graph fixed signed window and growing one-sided weakening window remain valid and are not superseded by this symmetry-restricted statement.

## 7. Evidence and unresolved task

The checker independently enumerates original/deformed spin laws, differentiates moments with a bond-energy score, and computes the sixth mixed cumulant through even partitions. It checks the exact symmetry closure, the scalar defect differential identity, the trace/bubble inequality, the endpoint-safe sparse inversion and finite barrier certificates. Signed profiles are tested by their actual endpoint laws, not by assuming middle-model symmetry. Exponential and radical comparisons use rational enclosures. An independent one-dimensional high-temperature expansion checks cycle susceptibilities and bubbles; algebraic small-defect parameter examples test the logarithmic bootstrap but are NOT presented as realized Ising sequences.

The matrix-order avenue explored during this batch did not produce a general proof and is not used. The new positive result instead depends on exact transitivity. No uniform three-dimensional response lower bound, extension to free boxes, optimal logarithmic coefficient, or completion of the original conformal-limit target is claimed. The contribution is a finite bootstrap and its carefully scoped growing TWO-sided window, not a new published Ursell sign theorem or a claim of independent-agent/proof-assistant verification.
