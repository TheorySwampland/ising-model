# Contact mass, internal FK clusters, and the remaining localization gap

Unit: **Ising 3.3.8**. Date: 2026-10-08 UTC. Batch 03.

**Status.** This note proves an exact original-model decomposition of the grid contact mass into an internal-cluster color variance and a nonnegative boundary-geometry variance. The first term has an explicit root-cluster placement formula. It supplies a native lower bound, identifies a precise susceptibility remainder, and distinguishes what a finite-size criterion would have to estimate. It does **not** prove a polynomial lower bound for the contact mass, comparability with the original susceptibility at the same scale, or a new critical exponent. A final obstruction shows why the already proved double-positive finite-range decomposition, considered on its own, cannot supply such a rate.

The unit's `ENTRY.md`, `input/problem.md`, and `input/README.md` were read in full again. The read-only remote snapshot for this batch is `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`, tree `487c33ff33e4b396047ca1400705222cbec38764`. No other unit is edited. The previous proofs, particularly [curvature-batch-02.md](curvature-batch-02.md), are not changed.

## 1. Original measure and two distinct observations

Let `mu` be the prescribed infinite-volume critical free nearest-neighbor Ising measure, and let `phi` be its free Edwards--Sokal FK marginal, with `p=1-exp(-2 beta_c)` and cluster weight two. At criticality all its clusters are finite almost surely. Conditional on the FK configuration `omega`, the cluster colors are independent fair signs. The critical continuity input and its original primary source were checked in [the source addendum](../msg/curvature-source-addendum.md); none of the quantitative conclusions below assumes a one-arm exponent.

Retain the grid notation

\[
C_r=\{1,\ldots,r-1\}^3,\qquad
\Sigma_r=\{x:\text{some }x_i\in r\mathbb Z\},\qquad
\mathcal F_r=\sigma(\sigma|_{\Sigma_r}),
\]
\[
q_r(x,y)=E\operatorname{Cov}(\sigma_x,\sigma_y\mid\mathcal F_r),
\qquad
m_r=r^{-3}\sum_{x,y\in C_r}q_r(x,y).
\tag{CM1}
\]

There are two different observations:

* `F_r` reveals only the actual grid spins;
* `H_r=F_r vee sigma(omega)` additionally reveals the entire FK geometry.

The second record is strictly richer in general. Replacing the first record by the second changes the conditional variance. This distinction is the source of the remainder below.

For a deterministic real vector `a=(a_x)_{x in C_r}`, put

\[
S_a=\sum_{x\in C_r}a_x\sigma_x,
\qquad A_K(a)=\sum_{x\in K\cap C_r}a_x.
\tag{CM2}
\]

A cluster that meets `C_r` and avoids `Sigma_r` is entirely contained in `C_r`, since a nearest-neighbor path leaving this cell must meet its grid boundary. For a cluster hitting the grid, its color `epsilon_K` is measurable from `H_r`; choose any deterministic representative of its nonempty grid intersection. Consequently

\[
b_a=E[S_a\mid\mathcal H_r]
=\sum_{K:K\cap\Sigma_r\ne\varnothing}A_K(a)\epsilon_K,
\qquad
\operatorname{Var}(S_a\mid\mathcal H_r)
=\sum_{K\subset C_r}A_K(a)^2.
\tag{CM3}
\]

All sums with nonzero `A_K` have at most `|C_r|` terms, so no exchange of an infinite nonintegrable cluster sum is involved. The conditional-color assertions follow first for finitely many clusters and then for the countable product coloring. Finiteness of the clusters also permits measurable representatives without treating an infinite-cluster color.

## 2. Exact variance decomposition and native lower bound

Apply conditional total variance to `F_r subset H_r` and average:

\[
\boxed{
E\operatorname{Var}(S_a\mid\mathcal F_r)
=E_\phi\sum_{K\subset C_r}A_K(a)^2
 + E\operatorname{Var}(b_a\mid\mathcal F_r).
}
\tag{CM4}
\]

Thus the following is a matrix inequality in the positive-semidefinite order:

\[
q_r\succeq k_r,\qquad
k_r(x,y)=\phi(x\leftrightarrow y,\ K(x)\subset C_r).
\tag{CM5}
\]

The matrix difference is the averaged conditional covariance matrix of the vector `b_x=E[sigma_x|H_r]` given `F_r`. This proves positive semidefiniteness, but does not by itself prove entrywise nonnegativity of `q_r-k_r`. No such entrywise assertion is used. Both `q_r` and `k_r` separately have nonnegative entries.

For `a=1`, define

\[
\mathfrak m_r=r^{-3}E_\phi\sum_{K\subset C_r}|K|^2,
\qquad
g_r=r^{-3}E\operatorname{Var}(b_{\mathbf1}\mid\mathcal F_r).
\]

Then

\[
\boxed{m_r=\mathfrak m_r+g_r,\qquad g_r\ge0.}
\tag{CM6}
\]

Here `mathfrak m_r` is evaluated in the **original infinite-volume FK law**. It is not the susceptibility of a free finite cell and is not an FK model produced by deleting the boundary edges.

The geometry remainder admits an explicit upper budget. Given `omega`, distinct cluster colors have zero covariance and mean zero, so

\[
E b_a^2=E_\phi\sum_{K:K\cap\Sigma_r\ne\varnothing}A_K(a)^2.
\]

Since `E Var(b_a|F_r)<=E b_a^2`, CM4 gives

\[
0\le E\operatorname{Var}(b_a\mid\mathcal F_r)
\le E_\phi\sum_{K:K\cap\Sigma_r\ne\varnothing}A_K(a)^2.
\tag{CM7}
\]

In particular, writing `h_r` for the right-hand side with `a=1`, divided by `r^3`,

\[
0\le g_r\le h_r
=r^{-3}\sum_{x,y\in C_r}
\phi(x\leftrightarrow y,\ K(x)\cap\Sigma_r\ne\varnothing).
\tag{CM8}
\]

The unconditioned cell susceptibility has the exact split

\[
r^{-3}E S_{\mathbf1}^2=\mathfrak m_r+h_r,
\qquad
r^{-3}E\{E[S_{\mathbf1}\mid\mathcal F_r]^2\}=h_r-g_r.
\tag{CM9}
\]

The second identity follows from CM6 and total variance, and identifies precisely how much of the boundary-hitting cluster variance remains predictable from the grid spins alone. There is no claim that the boundary-cluster geometry is revealed by those spins.

## 3. Exact root-cluster placement and a localization remainder

Write `K=K(0)` and

\[
d_i(K)=\max_{x\in K}x_i-\min_{x\in K}x_i,
\qquad
w_r(K)=\prod_{i=1}^3\left(1-\frac{d_i(K)+1}{r}\right)_+.
\tag{CM10}
\]

Translation invariance and root counting give the exact formula

\[
\boxed{\mathfrak m_r=E_\phi[|K(0)|\,w_r(K(0))].}
\tag{CM11}
\]

Indeed,
`sum_{K subset C_r}|K|^2=sum_{x in C_r}|K(x)|1_{K(x) subset C_r}`.
After translation by `-x`, its expectation is
`E[|K(0)| sum_{x in C_r}1_{x+K(0) subset C_r}]`.
The number of allowable placements in coordinate `i` is exactly
`[r-1-d_i(K)]_+`; multiplying the three counts proves CM11. This is a finite nonnegative identity and Tonelli is harmless even though `E|K(0)|=infinity`.

In particular `mathfrak m_r` is nondecreasing for **every** increasing integer `r`, without a divisibility requirement. For `r>=4R+2`, a cluster contained in `B_R={x:|x|_infinity<=R}` has each `d_i<=2R`, so

\[
m_r\ge\mathfrak m_r
\ge\frac18 E_\phi[|K(0)|;K(0)\subset B_R].
\tag{CM12}
\]

This lower bound concerns the whole cluster cut off by its radius. It must not be replaced by

\[
\chi_R=E_\phi|K(0)\cap B_R|.
\tag{CM13}
\]

To state the exact missing term, for `T>=R` let

\[
\mathcal E(R,T)
=E_\phi[|K(0)\cap B_R|;K(0)\not\subset B_T].
\tag{CM14}
\]

For `r>=4T+2`, CM12 with `T` and restriction of the root-cluster mass to `B_R` imply the native estimate

\[
\boxed{m_r\ge\frac18[\chi_R-\mathcal E(R,T)].}
\tag{CM15}
\]

The remainder is an actual **mass-weighted escape event**, not just a bare one-arm probability. Elementary bounds give

\[
0\le\mathcal E(R,T)
\le (2R+1)^3\phi(K(0)\not\subset B_T),
\tag{CM16}
\]

but the crude bound need not be sharp. For every fixed `R`, dominated convergence gives `mathcal E(R,T)->0` as `T->infinity`. It gives no rate when `R` grows with `T`. Equivalently, if `Q_R` is the probability measure obtained by weighting `phi` by `|K(0) cap B_R|/chi_R`, then

\[
\mathcal E(R,T)/\chi_R=Q_R(K(0)\not\subset B_T).
\tag{CM17}
\]

Thus a fixed-factor comparison `m_{cR}>=c' chi_R` through this lower bound asks for a localization estimate in a **size-biased original FK law**. It is stronger than almost-sure finiteness of an ordinary root cluster. It is also different from the complete sourced-plus-vacuum random-current component used in plane deletion identities.

The already known qualitative divergence follows directly by monotone convergence in CM11: `w_r(K) increases to 1` for every finite cluster, whereas `E|K|=sum_z G(z)=infinity` at criticality. Hence `mathfrak m_r->infinity`, and therefore `m_r->infinity`. This is an alternative mechanism for an old conclusion, not a new quantitative gain.

## 4. Native conditional susceptibility versus finite-cell susceptibility

The exact response represented by `m_r` is a quenched-boundary pressure derivative. Let `Z_{C_r}^tau(h)` be the Ising cell partition function with its actual boundary spins `tau`, and with field `h` only on `C_r`. The boundary law in the expectation below remains the original zero-field law; it is not tilted with `h`. Bounded finite sums permit two differentiations:

\[
r^3m_r
=\left.\frac{d^2}{dh^2}
 E_\mu\log\frac{Z_{C_r}^{\sigma|_{\Sigma_r}}(h)}
 {Z_{C_r}^{\sigma|_{\Sigma_r}}(0)}\right|_{h=0}.
\tag{CM18}
\]

By contrast, a free-cell susceptibility differentiates `log Z_C^free(h)`. The arbitrary-field inequality of Ding--Song--Sun bounds the conditional covariance **above** by the free-cell covariance. It supplies no lower comparison needed to transfer a free-boundary finite-size criterion to CM18.

Even at finite size the distinctions are strict. For the four-vertex path `0--1--2--3`, take the cell `{1,2}`, observe spins `{0,3}`, and set `tanh beta=1/3` (`p=1/2`). Exact enumeration gives

\[
q=\frac1{91}\begin{pmatrix}80&24\\24&80\end{pmatrix},
\qquad
k=\frac1{27}\begin{pmatrix}16&4\\4&16\end{pmatrix},
\]
\[
q-k=\frac1{2457}
\begin{pmatrix}704&284\\284&704\end{pmatrix}\succ0.
\tag{CM19}
\]

The free isolated two-vertex covariance instead is
`[[1,1/3],[1/3,1]]`, so the conditional cell-sum variance is `208/91`, the internal-cluster variance is `40/27`, and the free-cell variance is `8/3`. The geometry remainder is `1976/2457>0`. These are three distinct native finite-volume quantities at the same temperature. The example does not disprove a possible critical comparison on `Z^3`; it disproves treating these quantities as identities or interchanging their sources.

## 5. Why double positivity alone gives no mass growth rate

Batch 02 constructed the phase-averaged native kernels `bar q_{2^j}` and their increments

\[
D_j=\bar q_{2^j}-\bar q_{2^{j-1}},\qquad j\ge1,
\]

which are entrywise nonnegative, positive semidefinite, cubic invariant, and supported at distance at most `2^j-2`. They satisfy `sum_j D_j(z)=G(z)` and `sum_j D_j(0)=1`. Their masses telescope to `m_{2^j}`.

The following obstruction is only about inference from this abstract kernel structure. It does not alter the original DLR grid or produce another Ising state.

Let `F(n)>0` be any nondecreasing function tending to infinity. Choose increasing integers `N_j>=j` so large that

\[
F(N_j)\ge M_j:=\sum_{k\le j}\sum_zD_k(z).
\]

Delay the entire `j`th increment to level `N_j`, and put

\[
\widetilde q_n=\sum_{j:N_j\le n}D_j,
\qquad \widetilde D_n=\widetilde q_n-\widetilde q_{n-1}.
\tag{CM20}
\]

Every nonzero `tilde D_n` is still entrywise nonnegative, PSD, cubic invariant, and supported inside radius `2^n`. The kernels still increase to exactly the same `G` entrywise, and their Fourier multipliers increase in `L^1` to the same spectral density. Yet, on `N_j<=n<N_{j+1}`,

\[
\sum_z\widetilde q_n(z)=M_j\le F(N_j)\le F(n).
\tag{CM21}
\]

Their mass can therefore grow more slowly than any prescribed divergent envelope in the logarithmic scale index. Their total diagonal budget is unchanged. This preserves the actual limiting two-point function and all the listed double-positive finite-range properties; it does **not** preserve the conditional projection identity defining the native `q_r` or its grid finite-energy lower bound at every radius. Those extra native facts must be used if a proof is to rule out delayed mass allocation. In particular, merely summing the positive innovation masses supplies monotonicity and a finite diagonal budget, not a quantitative association between mass and physical radius.

The distinction between `r|s` and physical observation scale `L` also remains: `m_s-m_r>=0` is a nested-grid identity, while differentiating a smooth observation scale keeps the grid fixed. Neither gives a derivative of `m_{r(L)}`.

## 6. Attempts and source boundaries

1. **Finite-size criterion.** A free finite-volume two-point lower bound has the wrong boundary prescription for CM18. No lower comparison of the annealed conditional susceptibility with a free-cell susceptibility has been proved here. The bound CM15 instead gives a precise original-cluster escape remainder to control.
2. **Forcing a surrounding FK cut.** Closing all edges of a deterministic box boundary has only a finite-energy lower cost of the form `exp(-C r^2)`. Multiplying a polynomial susceptibility by this cost gives no growing lower bound and does not improve the batch-02 finite-energy constant. It is not used.
3. **One-arm substitution.** CM16 and the batch-02 plus-boundary estimate both need an upper escape rate to make a radius grow quantitatively. The checked primary source [van Engelenburg--Garban--Panis--Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), immediately after Theorem 1.12, explicitly records the absence there of a polynomial upper bound for free or wired one-arm probability in dimension three. Theorem 1.12 is a lower bound, conditional on the existence of `eta`; it has the wrong direction here. This is a version-specific source boundary, not an exhaustive claim about all 2026 literature.
4. **Signed boundary replacement.** No assertion that an all-plus boundary minimizes every connected covariance is adopted. [Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3 and Remark 1.4](https://arxiv.org/html/2107.09243v3) were inspected: their usable comparison is the free zero-field upper bound, and general monotonicity with arbitrary signed fields cannot simply be inserted.
5. **Sparse reconstruction comparison.** [Galicza--Pete, *Sparse reconstruction in spin systems II*, Section 6](https://link.springer.com/article/10.1007/s00440-025-01395-4) was inspected around Proposition 1.12 and Theorem 6.3. Its divide-and-color revelation mechanism explains the same basic information distinction between cluster geometry and spins. No theorem from it is required for CM4, which is proved directly here; its finite-graph size-moment upper bounds do not supply the missing critical localization in CM17.
6. **Fresh peer plane mass.** The full `3.3.3/work/random-natural-plane-recovery-and-section-mass.md`, blob `f01bc9dac11709684ee0bc990962e7ddac299feb`, was read at the frozen batch-03 commit. Its physical noisy-plane reconstruction calculation and clipped section-mass theorem concern the complete ordered sourced-plus-vacuum current component, with uniform comparison inputs on its stated SQ radii. They do not give confinement of the original FK cluster under CM17, and are not adopted as a lower bound for `m_r`. The proof inputs behind its inherited SQ comparisons were not re-reviewed because no such conclusion is used.

## 7. Validation and precise open output

The new exact checker [check_contact_mass_fk.py](../check/check_contact_mass_fk.py) enumerates both the Ising spin marginal and the joint FK/color law for two small graphs at `p=1/2`. It verifies CM4 entry by entry and for signed sources, checks the nonzero geometry remainder and the different free-cell variance in CM19, and checks the placement factor by direct integer translations of several finite cluster shapes. This targets the two actual risks: incorrectly discarding the boundary-geometry term and miscounting the period-volume factor. No old batch-02 checker is rerun, and no finite test is treated as evidence for a critical exponent.

The unclosed model estimate is now the confinement of **mass**, not just the presence of some finite interior clusters. CM15 isolates `mathcal E(R,T)`, while CM8 isolates the independent possibility that boundary-hitting clusters contribute a useful geometric conditional variance. A same-scale lower bound can come from either mechanism or both. This batch proves the exact decomposition and those native restrictions, but does not presently control either term at a critical rate. Fixed pure-power normalization, the remaining retained-field scale response, and full-sequence conformal field uniqueness are still open.
