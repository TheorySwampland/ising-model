# Bernoulli triple fluctuations and the deterministic sixth-kernel mean

2026-10-07, Ising 3.3.3. BF1–BF24 have passed a
[complete non-author review](review-disjoint-triple-fluctuation.md).
This note proves a finite independent-mask variance inequality and
applies it to the sixth-cumulant part of the actual normal-ordered
cubic Gram. Its final comparison still uses the deterministic
**lattice** six-point kernel. No convergence of separated point
kernels or continuum field law is assumed in this note.

## 1. A finite Bernoulli inequality with unordered triples

Let \(\Lambda\) be any finite set, and let \((\xi_z)_{z\in\Lambda}\)
be independent Bernoulli variables with \(E\xi_z=\pi_z\in[0,1]\).
For \(A\subset\Lambda\), write
\[
 \xi_A=\prod_{z\in A}\xi_z,\qquad
 \pi_A=\prod_{z\in A}\pi_z,\qquad
 \xi_\varnothing=\pi_\varnothing=1,
 \qquad \lambda=\sum_{z\in\Lambda}\pi_z.
 \tag{BF1}
\]
Let \(\mathcal T=\binom\Lambda3\), with every unordered three-element
set included once. For disjoint \(S,T\in\mathcal T\), let
\(K_{S,T}\) be arbitrary deterministic real numbers. No symmetry
or positivity is assumed for this array. Let \(d_T\) be deterministic
real trial coefficients, with \(\sup_T|d_T|\le L\).

For each row \(S\), define
\[
 R_S=\sum_{T\in\mathcal T:T\cap S=\varnothing}
             K_{S,T}d_T(\xi_T-\pi_T),
 \qquad
 Q_K=\sum_{S\cap T=\varnothing}\pi_S\pi_T|K_{S,T}|^2.
 \tag{BF2}
\]
Then
\[
 \boxed{
 E\sum_{S\in\mathcal T}\xi_S|R_S|^2
 \le L^2\left(1+3\lambda+\frac32\lambda^2\right)Q_K.}
 \tag{BF3}
\]
The sum on the left is the ordinary squared Euclidean norm over the
actually observed triples. The probabilities of observed rows have
not been replaced by uniform or inverse weights. Degenerate choices
\(\pi_z=0,1\) and empty feature spaces are included.

**Proof.** For fixed \(S\), all \(T\)'s in BF2 are disjoint from
\(S\), so \(\xi_S\) is independent of the variables used in \(R_S\).
Thus
\[
 E\sum_S\xi_S|R_S|^2
 =\sum_S\pi_S\sum_{T,T'\text{ disjoint from }S}
       K_{S,T}d_TK_{S,T'}d_{T'}\operatorname{Cov}(\xi_T,\xi_{T'}).
 \tag{BF4}
\]
No conditioning on a probability-zero row event is necessary.
The exact covariance is
\[
 \operatorname{Cov}(\xi_T,\xi_{T'})
 =\pi_{T\cup T'}(1-\pi_{T\cap T'})\ge0.
 \tag{BF5}
\]
It vanishes when \(T\cap T'=\varnothing\). If the intersection is
nonempty, it is at most \(\pi_T\pi_{T'\setminus T}\).

Taking absolute values of the deterministic coefficients, using
\(|d_Td_{T'}|\le L^2\), then
\(2|K_{S,T}K_{S,T'}|\le|K_{S,T}|^2+|K_{S,T'}|^2\), symmetry in
\(T,T'\) bounds BF4 by
\[
 L^2\sum_S\pi_S\sum_{T\cap S=\varnothing}|K_{S,T}|^2
       \sum_{\substack{T'\cap S=\varnothing\\T'\cap T\ne\varnothing}}
                  \operatorname{Cov}(\xi_T,\xi_{T'}).
 \tag{BF6}
\]
For a fixed \(T\) and intersection size \(r\in\{1,2,3\}\), choose
the shared \(r\)-element subset of \(T\), then the unordered
\((3-r)\)-element subset outside \(T\). Dropping the remaining
exclusions only increases the nonnegative sum. Therefore
\[
\begin{split}
 \sum_{T':|T'\cap T|=r}\pi_{T'\setminus T}
 &\le {3\choose r}
       \sum_{\substack{J\subset\Lambda\\|J|=3-r}}\pi_J\\
 &\le {3\choose r}\frac{\lambda^{3-r}}{(3-r)!}.
\end{split}
\tag{BF7}
\]
For \(r=3\), the one term is exactly \(T'=T\); it has not been
omitted or counted six times. The other two bounds are \(3\lambda\)
and \(3\lambda^2/2\). Substitution of BF5–BF7 proves BF3.

The deterministic-trial qualification is essential for this proof:
if the trial coefficients depend on the mask, BF4 is not in general
the covariance of the displayed centered sum. The later overlap
bound allows more coefficient adaptation, but that fact does not
alter the qualification of BF3.

## 2. Actual disjoint sixth cumulants under the power upper bound

Use one finite free critical Ising box containing the planar window,
and write \(U_{6,N}(S,T)\) for the same-law cumulant of the six
labelled unit spins. Now assume explicitly
\[
 G_\infty((0,z),(0,w))\le C_P(1+|z-w|_\infty)^{-p},
       \qquad 1<p<5/3.
 \tag{BF8-P}
\]
Let \(K\subset\mathbb R^2\) be fixed and bounded,
\(\Lambda_a=\{z:az\in K\}\), \(0<a\le1/2\), and suppose
\(\pi_{a,z}\le C_\pi a^{2-p}\). Then
\(\lambda_a\le Ca^{-p}\).
For a fixed symmetric bounded trial kernel \(h\), set
\[
 b_a=\frac{a^{p/2}}c,\qquad
 d_{a,T}=b_a^3h(aT),\qquad c>0.
 \tag{BF9}
\]
The notation \(h(aT)\) is independent of an ordering because
\(h\) is symmetric. Its boundedness implies \(L\le Ca^{3p/2}\).
The coefficients are deterministic at each mesh and outer box.

Take \(K_{S,T}=U_{6,N}(S,T)\) for \(S\cap T=\varnothing\).
The frozen six-cycle estimate NK12–NK22 gives
\[
\begin{split}
 Q_{a,N}
 &=\sum_{S\cap T=\varnothing}\pi_S\pi_T|U_{6,N}(S,T)|^2\\
 &\le C a^{12-6p}
        \sum_{z_1,\ldots,z_6\in\Lambda_a}
                      |U_{6,N}(z_1,\ldots,z_6)|^2
 \le C.
\end{split}
\tag{BF10}
\]
This is also the expected Hilbert–Schmidt square of the disjoint-triple
matrix on the realized mask. The bound in the middle safely enlarges
the unordered sum to a labelled sum; no equality without the ordering
factor is being used.

Define the deterministic **disjoint** row mean
\[
 q_{a,N}(S)=
   \sum_{T\cap S=\varnothing}\pi_Td_{a,T}U_{6,N}(S,T).
 \tag{BF11}
\]
BF3 and \(a^{3p}(1+\lambda_a+\lambda_a^2)\le Ca^p\) show
\[
 E_B\sum_{S\subset B,\ |S|=3}
 \left|\sum_{\substack{T\subset B,\ |T|=3\\T\cap S=\varnothing}}
               d_{a,T}U_{6,N}(S,T)-q_{a,N}(S)\right|^2
 \le Ca^p.
 \tag{BF12}
\]
The mean is the conditional mean of this disjoint portion when the
row \(S\) is observed. It is not asserted to be the conditional mean
of the full matrix, whose overlapping terms have different mask
probabilities.

## 3. Incorporating all observed-triple overlaps

Let \(\mathsf U_{6,N,B}(S,T)=U_{6,N}(S,T)\) on all unordered
observed triples, retaining repeated labelled sites between \(S,T\).
The independently proved CO8 applies to the deterministic trial BF9
because it satisfies the required uniform coefficient bound. It gives
\(E_B\|\mathsf U_{\rm ov}d_{a,B}\|^2\le Ca^p\) under BF8-P.
Here its range \(1<p<2\) is intersected with NK's \(p<5/3\).
By the sum of the two error bounds,
\[
 \boxed{
 E_B\left\|\mathsf U_{6,N,B}d_{a,B}
                      -q_{a,N}|_{\binom B3}\right\|_2^2
       \le Ca^p.}
 \tag{BF13}
\]
The original sixth-cumulant matrix and the source coefficients have
not been reweighted. All mask coincidences are included on the left.
Only the deterministic array BF11 remains on the right. No assertion
about the inverse Gram or optimal mask-dependent cubic coefficients
is necessary to prove BF13.

## 4. Exact normalization of the deterministic lattice mean

For this section specialize to the actual prescribed probabilities
\[
 \pi_{a,z}=1-\exp[-\alpha c^2a^{2-p}\rho(az)],
 \qquad \alpha,c>0,
 \tag{BF14}
\]
with fixed \(\rho\in C_c^\infty(\mathbb R^2)\), \(\rho\ge0\).
Choose the rectangle \(K\) with a fixed margin around its support,
and take \(a\) small enough for all relevant cells to stay in that
margin. Let \(K_a=\bigcup_{z\in\Lambda_a}a(z+[0,1)^2)\).
For \(y\in a(z+[0,1)^2)\), define
\[
 \rho_a(y)=\frac{\pi_{a,z}}{\alpha c^2a^{2-p}}.
 \tag{BF15}
\]
Extend this function by zero outside \(K_a\). The profile's support
margin ensures that this extension is harmless. For the kernel of
BF9 now take a fixed bounded symmetric smooth \(h\), with bounded
first derivatives on a neighborhood of \(K^3\), and put
\(h_a(y_1,y_2,y_3)=h(az_1,az_2,az_3)\) on the corresponding cells.

Use the piecewise constant original six-point kernel
\[
 u_{6,a,N}(x_1,\ldots,x_6)
      =c^6a^{-3p}U_{6,N}((0,z_1),\ldots,(0,z_6)).
 \tag{BF16}
\]
It is defined here on \(K_a^6\), in the same finite box as the
coefficients and correlations above. Let \(E_a(\mathbf x,\mathbf y)\)
mean that all six cell labels are different, and define
\[
 m_{a,N}(\mathbf x)=\frac{\alpha^3}{6}
   \int_{K_a^3}\mathbf1_{E_a(\mathbf x,\mathbf y)}
      u_{6,a,N}(\mathbf x,\mathbf y)h_a(\mathbf y)
          \prod_{j=1}^3\rho_a(y_j)\,d\mathbf y.
 \tag{BF17}
\]
For a row \(S\) with three distinct cell labels, direct substitution
of BF9 and BF14–BF16 gives the exact identity
\[
 \boxed{q_{a,N}(S)=b_a^3m_{a,N}(aS).}
 \tag{BF18}
\]
Indeed \(\pi_TU_{6,N}(S,T)=\alpha^3a^6
  \prod_{j\in T}\rho_a(aj)\,u_{6,a,N}(aS,aT)\).
The factor \(c^6\) cancels completely, and the ordered triple-cell
integral counts each unordered \(T\) exactly six times. This is the
origin of \(1/6\), not a normalization convention chosen afterwards.
For repeated row cell labels the right side of BF17 is zero, and
no such row is a feature in \(\binom B3\).

## 5. Removing cell exclusions without postulating a kernel limit

Still using the deterministic **lattice** kernel BF16, set
\[
 v_{a,N}(\mathbf x)=\frac{\alpha^3}{6}
   \int_{K_a^3}u_{6,a,N}(\mathbf x,\mathbf y)h(\mathbf y)
                    \prod_{j=1}^3\rho(y_j)\,d\mathbf y.
 \tag{BF19}
\]
This is constant on every row cell. It is not a continuum sixth
cumulant under a newly assumed or newly selected field law.

Fix any \(0<\eta<2-6p/5\). NK20–NK22 give
\[
 \|u_{6,a,N}\|_{L^2(K_a^6)}^2\le C,
 \qquad
 \|\mathbf1_{E_a^c}u_{6,a,N}\|_{L^2(K_a^6)}^2\le Ca^\eta.
 \tag{BF20}
\]
The second statement is the volume-weighted repeated-cell estimate,
not a new claim that repeated mask sites have independent factors.

The elementary exponential remainder and smooth sampling give
\[
 \|\rho_a-\rho\|_\infty\le C(a+a^{2-p})\le Ca^{2-p},
 \qquad
 \left\|h_a\prod_j\rho_a(y_j)-h\prod_j\rho(y_j)\right\|_2
      \le Ca^{2-p}.
 \tag{BF21}
\]
All supports lie in one fixed bounded region; the second norm is on
\(K_a^3\). For example,
\(0\le\rho(az)-(1-e^{-\delta_a\rho(az)})/\delta_a
 \le\delta_a\rho(az)^2/2\), where \(\delta_a=\alpha c^2a^{2-p}\),
and the spatial sampling adds \(O(a)\).

Cauchy–Schwarz in the three input variables, then integration in
the output variables, applies BF20 to the exclusion error and to
the density/test error separately. It proves
\[
 \|m_{a,N}-v_{a,N}\|_{L^2(K_a^3)}^2
       \le C(a^\eta+a^{4-2p})\le Ca^\eta.
 \tag{BF22}
\]
The last inequality uses \(\eta<2-6p/5<4-2p\) for \(1<p<5/3\).

There is also an exact identity for converting this deterministic
row norm to the original random coefficient norm:
\[
\begin{split}
 E_B\sum_{S\subset B,\ |S|=3}
       |q_{a,N}(S)-b_a^3v_{a,N}(aS)|^2
 &=\frac{\alpha^3}{6}\int_{K_a^3}
       \mathbf1_{\{\text{row cell labels distinct}\}}
       \prod_{j=1}^3\rho_a(x_j)
            |m_{a,N}(\mathbf x)-v_{a,N}(\mathbf x)|^2
                         \,d\mathbf x\\
 &\le Ca^\eta.
\end{split}
\tag{BF23}
\]
Here \(\pi_S b_a^6=\alpha^3a^6\prod_{i\in S}\rho_a(ai)\);
again the unordered row integral supplies the factor \(1/6\).
Only the bounded profile is used to bound the integral by BF22.

Combining BF13 and BF23, since \(\eta<p\) in this range, yields
\[
 \boxed{
 E_B\sum_{S\subset B,\ |S|=3}
 \left| (\mathsf U_{6,N,B}d_{a,B})_S
       -b_a^3\frac{\alpha^3}{6}
          \int_{K_a^3}u_{6,a,N}(aS,\mathbf y)h(\mathbf y)
                         \prod_{j=1}^3\rho(y_j)\,d\mathbf y
 \right|^2
       \le Ca^\eta,
 \quad 0<\eta<2-6p/5.}
 \tag{BF24}
\]
Every term on both sides is still defined from the same actual
lattice spin law. This proves the promised reduction of the full
masked sixth-cumulant action to its deterministic lattice-kernel
mean, with a quantitative annealed squared error.

## 6. Volume order, frozen inputs and the remaining mathematical step

BF3 is purely finite probability algebra. BF10–BF24 are uniform in
every finite free box containing the indicated fixed rescaled window.
At each fixed mesh the candidate site and mask sets are finite;
the deterministic integrals are finite linear combinations of its
spin moments with fixed cell weights. Free-box exhaustion passes
all these estimates to the prescribed infinite-state kernel at that
mesh. Only then may the mesh vary. All bounds hold for real meshes,
without choosing a reciprocal-integer or an extra probabilistic
subsequence.

The inputs beyond BF3 are the following frozen manuscripts, with
their displayed hypotheses rather than their review labels:

| Source | Used statements | Frozen SHA-256 / Git blob |
|---|---|---|
| `normal-ordered-kernel-notes.md` | NK12–NK22, the finite six-cycle envelope and common grid-volume \(L^2\) majorant under (P) | `772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51` / `93dc5cace74b63ef73d407937f148d9cff052f6f` |
| Native `audit-native/cubic-overlap-probe/overlapping-sixth-cumulants.md` | CO8 and its same-law overlap majorant, natural coefficient bound and fixed-intensity mask tail | `0233f3b2eb44f0760610ebca2b9d39232266be4a75285d3c09654d1800b93736` / `16dc631134eac31cc13eee0718def10d004d6ba5` |
| Own `work/sparse-plane-linear-observation.md` | SL8–SL12 observation normalization, used only to match the prescribed experiment | `5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19` / `7fc53abfeee95250f5fd8c4670724ccffe7121cc` |

The CO proof was independently read and recomputed by this author in
the separate frozen `review-overlapping-sixth-cumulants.md`. Its
finite source and all mask coincidence counts remain distinct from
the all-six-distinct volume bound used in BF10. The present variance
proof does not modify those manuscripts.

Using BF24 in a limiting normal equation requires a separate
identification of the strong action limit of \(u_{6,a}\) on the fixed
input \(h\rho^{\otimes3}\), on the intended same-law mesh sequence.
Bare weak convergence of moments does not prove that statement. If an
independent same-subsequence local kernel theorem supplies pointwise
or locally uniform convergence off the diagonals, NK's integrable
majorant can then be used to verify strong \(L^2\) convergence.
That additional source identification, the other Gram blocks and
the full continuum normal equation are outside this finite note.
No nonzero fourth amplitude, non-Gaussianity, full cubic optimum or
boundary sufficiency is asserted here.


The accompanying review records the frozen author identity and the
root's complete reading and recomputation. Adoption changes only the
opening status and this source-location note. The mathematical source
successors are [NK](normal-ordered-kernel-notes.md),
[CO](overlapping-sixth-cumulants.md) and [SR](sparse-row-norm.md);
their complete proofs and independent reviews retain the assumptions
used here.
