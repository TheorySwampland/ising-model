# Native path capacity gives an all-scale fourth-defect lower bound

Ising 3.3.1. Research date: 2026-10-06. Inspected remote baseline: `21bffd256553e5c1d07b0ba5a71c80418b238a84`. Original obligation investigated: O3. The original non-Gaussian conformal-limit proposition remains unresolved.

The last two local batches transported random-hole records and occupation moments without producing a positive spatial signal. This note returns to a forced feature of the original native geometry: a marked odd component connecting separated marks contains a nearest-neighbor path. A coordinate transversal of its first-exit segment has a controlled correlation energy. The independently sampled augmented component's two-visit inequality turns that energy into contact, and the recently proved native/augmented comparison turns contact into the ORIGINAL fourth defect.

The strongest unconditional conclusion is the following quantitative relation in the prescribed infinite-volume free critical nearest-neighbor Ising state on Z^3. Put

\[
 g(n)=\langle\sigma_0\sigma_{ne_1}\rangle_{\beta_c}^{\mathrm f},\qquad
 L_N=1+2\sum_{j=1}^N g(j),\qquad
 w_{N,x}=f(x/N),\qquad
 \delta_N=\frac{3V_N^2-\langle M_N^4\rangle}{2V_N^2},
 \quad V_N=\langle M_N^2\rangle,\quad M_N=\sum_xw_{N,x}\sigma_x.
\]

**Theorem.** For every fixed nonzero nonnegative `f in C_c^infinity(R^3)`, there are `c_f>0` and `N_f<infinity` such that, for EVERY integer `N>=N_f`,

\[
 \boxed{\delta_N\ge c_f\,\frac{N g(N)}{L_N}.}                 \tag{1}
\]

No power law, Gaussian branch, current scaling limit, selected regular scale, or boundary magnetization estimate is a premise. The right side is evaluated using the ACTUAL two-point function, not a free-box substitute. It is not asserted bounded below uniformly in N.

Under an additional two-sided power law `G(x) comparable to (1+|x|)^(-p)` with fixed `1<p<3/2`, this yields

\[
 \boxed{\delta_N\ge c_{f,p}N^{1-p}.}                        \tag{2}
\]

The power is `p-1`, rather than the power `p` from bounded-source magnetic saturation. Relative to the peer's stronger boundary estimate, the new term improves the currently recorded power when `1<p<1.398724...`; closer to `3/2` that peer bound is stronger. Equation (2) still tends to zero and does not prove non-Gaussianity. The condition `p>1` cannot be omitted when summing the axial correlation.

[Sources](../input/sources/native-path-capacity-defect.json) | [Self-review](review-native-path-capacity-defect.md) | [Exact checks](../checks/check_native_path_capacity.py)

## 1. Finite original-source capacity certificate

Let H be a finite free zero-field pair-ferromagnetic graph with arbitrary finite nonnegative couplings. Let `w,v>=0` be nonzero sources, with

\[
 V_w=\langle M_w^2\rangle_H,\quad V_v=\langle M_v^2\rangle_H,
 \quad F_v(x)=\langle M_v\sigma_x\rangle_H,
\]
\[
 \delta_{w,v}=\frac{V_wV_v+2\langle M_wM_v\rangle_H^2
                         -\langle M_w^2M_v^2\rangle_H}{2V_wV_v}.
                                                               \tag{3}
\]

Draw the original ordered source pairs with probabilities `w_a w_b G_H(a,b)/V_w` and `v_c v_d G_H(c,d)/V_v`, and their independent sourced currents. Ordinary switching identifies their physical meeting probability with (3). Source repetitions cancel in parity but remain marked.

Let `S` be the marked odd-edge component of the FIRST current, with original full native record law `Q_w`. Independently of this first record, draw `K` as the full marked component of a sourced v-current plus a sourceless current, both on H. Write

\[
 \theta^{\rm na}_{w,v}=P(S\cap K\ne\varnothing).
\]

The peer `critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md`, equations (7)--(10), proves

\[
 \theta^{\rm na}_{w,v}\le2\delta_{w,v}-\delta_{w,v}^2
                         \le2\delta_{w,v}.                  \tag{4}
\]

Its finite argument needed here is reconstructed in Section 2. The comparison concerns one native and one independent augmented component. Two augmented components are not substituted for them.

For a deterministic vertex set T, define the nonnegative-source quadratic quotient

\[
 \mathcal C_H(v;T)
 =\sup_{\substack{c\ge0,\ c\ne0\\\operatorname{supp}c\subset T}}
       \frac{(\sum_x c_xF_v(x))^2}
            {\sum_{x,y}c_xc_yG_H(x,y)},\qquad
 \mathcal C_H(v;\varnothing)=0.                            \tag{5}
\]

The covariance diagonal is included. A nonzero nonnegative c has positive denominator; spin Cauchy--Schwarz gives `0<=C_H(v;T)<=V_v`. This is a trial-energy definition and requires no inverse covariance or unconstrained minimizer.

**Finite certificate.**

\[
 \boxed{\delta_{w,v}\ge\frac1{4V_v}
               E_{Q_w}\mathcal C_H(v;S).}                  \tag{6}
\]

Indeed ADC Proposition A.3, after summing the original v-pair coefficients, gives

\[
 P(x\in K)=F_v(x)^2/V_v,\qquad
 P(x,y\in K)\le2G_H(x,y)F_v(x)F_v(y)/V_v.                  \tag{7}
\]

Zero correlations in a source-pair denominator have zero original weight. Repeated labels in (7) are retained, and the diagonal inequality is only an upper bound. Given any trial c in (5), discard its zero-F_v coordinates. This leaves the numerator unchanged and cannot increase the denominator, since c and G are nonnegative. Set

\[
 Y=\sum_{x:F_v(x)>0}\frac{c_x}{F_v(x)}1_{\{x\in K\}}.
\]

Then `E Y=(c.F_v)/V_v` and `E Y^2<=2(c^T G_H c)/V_v`. The second-moment inequality therefore yields

\[
 P(K\cap T\ne\varnothing)\ge\frac{\mathcal C_H(v;T)}{2V_v}.
                                                               \tag{8}
\]

Apply this CONDITIONAL ON the independent first native record and use (4). This proves (6). The trial-energy mechanism and (7) are inherited mathematics; the new use is of (4) for a connected native path, rather than a statement about the capacity of two augmented clusters.

## 2. Finite proof of the adopted upper comparison

For clarity, this proof needs only the upper half of the peer comparison, not a stochastic ordering of current supports or an even-partition ratio inequality. Let `D=H minus S`, `V_D=<M_(v|D)^2>_D`, and `ell=1-V_D/V_v`. GKS gives `0<=ell<=1`. Let rho(S) be conditional physical meeting, so `E rho=delta_(w,v)`.

If V_D=0, every second source mark is in S and `rho=h=1`, where `h=P(K intersects S | S)`. Otherwise, let A_D be the correctly source-normalized augmented law with both currents on D. For a complete record of its component T, set

\[
 r_U(T)=Z_{U\setminus T}/Z_U,\qquad a(T)=r_H(T)/r_D(T),
 \qquad b(T)=\prod_{e:T\leftrightarrow S}\operatorname{sech}K_e.
\]

Here `Z_U=sum_(partial n=empty) product_e K_e^(n_e)/n_e!` is the CURRENT partition, including all cosh factors. Complete-component factorization gives the exact avoidance identity for a fresh independent full-H augmented component,

\[
 1-h(S)=(1-\ell)E_{A_D}a(T)^2.                             \tag{9}
\]

On physical nonmeeting, the second pair lies in D and has a connecting path there. Switch its two sources from the second current into the first D-current. At fixed total current, toggle a deterministic path of distinguished links; all total supports, crossing counts and original endpoint coefficients are preserved. The ratio of source normalizers is `V_D/V_v`. The first current's crossing counts from D to S are independent EVEN counts, with zero probability sech K_e. Hence

\[
 1-\rho(S)=(1-\ell)E_{A_D}[a(T)b(T)].                       \tag{10}
\]

This is an identity of the nonmeeting submeasure. It does not identify the physical and switched laws on meeting records. Repeated second marks use the empty switch.

Because `a>0` and `0<b<=1`, Cauchy--Schwarz under A_D yields

\[
 1-h\ge(1-\ell)(E a)^2
       \ge\frac{(1-\rho)^2}{1-\ell}\ge(1-\rho)^2.
\]

Thus `h<=2rho-rho^2`. Averaging and `E rho^2 >= (E rho)^2` prove (4). This proof retains the independent even crossings. It uses neither CJN cumulant monotonicity nor a mixed-domain three-visit bound. Its origin and precise source pin are retained in the source record.

## 3. A coordinate transversal, not an arbitrarily indexed path

Suppose now H is a nearest-neighbor subgraph of Z^3. Assume a nonincreasing sequence `kappa(j)>=0`, `kappa(0)=1`, bounds `G_H(x,y)<=kappa(|x-y|_infinity)` on the needed region. Let a native record have marks a,b with `|a-b|_infinity>=r`, for an integer r>=1. Its odd component contains an a-to-b nearest-neighbor path. Select a deterministic simple one and stop it at its FIRST visit to `a+partial Lambda_r`.

Choose a signed coordinate attaining displacement r at that visit. For every `j=0,...,r`, choose the first vertex x_j of the stopped path at signed coordinate displacement j. Then

\[
 x_j\in S\cap(a+\Lambda_r),\qquad
 |x_j-x_k|_\infty\ge|j-k|.                                 \tag{11}
\]

There are r+1 distinct points. The entire original path can wind and return arbitrarily; (11) applies only to the selected coordinate transversal. An index separation along a winding path is NOT a lower Euclidean separation.

For `T={x_0,...,x_r}`, its energy obeys

\[
 \sum_{x,y\in T}G_H(x,y)
 \le(r+1)+2\sum_{j=1}^r(r+1-j)\kappa(j)
 \le(r+1)L_r^\kappa,\quad L_r^\kappa=1+2\sum_{j=1}^r\kappa(j).
                                                               \tag{12}
\]

If `F_v(x)>=m_*>0` throughout a deterministic region U containing the whole first-exit segment, the trial `c=1_T` in (5) gives

\[
 \mathcal C_H(v;S)\ge m_*^2(r+1)/L_r^\kappa.               \tag{13}
\]

Let E be any collection of ordered pairs (a,b) whose separation is at least r and for which `a+Lambda_r subset U`. Its original pair probability is

\[
 p_E=V_w^{-1}\sum_{(a,b)\in E}w_aw_bG_H(a,b).
\]

Every native record in that event has the witness above, so (6) gives the finite TWO-POINT certificate

\[
 \boxed{\delta_{w,v}\ge
 \frac{(r+1)m_*^2}{4V_wV_vL_r^\kappa}
             \sum_{(a,b)\in E}w_aw_bG_H(a,b).}             \tag{14}
\]

No lower bound for the probability of a particular preset odd path is needed. The transversal is chosen AFTER the first native record, independently of the second augmented query. The original physical source distribution is not conditioned or renormalized on E.

## 4. Critical infinite-state passage and the all-scale bound

Use exactly the infinite-volume free critical nearest-neighbor state prescribed by the problem. Write `G(x)=<sigma_0 sigma_x>`, `g(n)=G(ne_1)`, and `chi_N=sum_(x in Lambda_N)G(x)`. The named lattice inputs are MMS and the d>2 sliding infrared comparison:

\[
 g(|x|_1)\le G(x)\le g(|x|_\infty),\quad g(n+1)\le g(n),
 \qquad \chi_R\le K(R/r)^2\chi_r\quad(R\ge r\ge1).          \tag{15}
\]

They are ADC Proposition 5.1 and Theorem 5.6 at beta_c, with the fixed beta_c factor absorbed in K. Its four-dimensional Gaussian theorem is not used.

Choose z in R^3, m>0 and `0<alpha<=1/20` such that f>=m on `z+[-10alpha,10alpha]^3`. Such a choice exists for every f in the theorem. Let `z_N` be coordinatewise nearest-integer rounding of Nz and `r=floor(alpha N)`. For sufficiently large N define the lattice cubes

\[
 A_N=z_N+\Lambda_r,\quad B_N=z_N+4r e_1+\Lambda_r,
 \quad U_N=z_N+\Lambda_{2r}.
\]

All of A_N,B_N and `x+Lambda_r` for x in U_N lie in the positive plateau, including the rounding margin. For a in A_N and b in B_N,

\[
 |a-b|_\infty\ge2r,\qquad |a-b|_1\le10r,\qquad
 a+\Lambda_r\subset U_N.
\]

Thus the source potential on U_N and the unnormalized separated-pair weight satisfy

\[
 \min_{x\in U_N}(Gw_N)_x\ge m\chi_r,\qquad
 \sum_{a\in A_N,b\in B_N}w_{N,a}w_{N,b}G(a-b)
       \ge m^2(2r+1)^6g(10r).                              \tag{16}
\]

To justify using the finite current argument here, first take a genuine outer free box H containing the source support and all these cubes. Its correlations are bounded above by the infinite free correlations, by GKS. Therefore kappa=g is a valid envelope in (12), even though H itself need not satisfy translation invariance or MMS. Apply (14) with its ACTUAL finite `G_H`, source potential and variance. At fixed N, all source and U_N sites are finite. Ordinary free-state finite-spin convergence passes these quantities and the fourth moment to the desired infinite state. The minimum over U_N is finite and also converges. Equations (16) then give

\[
 \delta_N\ge
 \frac{m^4(2r+1)^6(r+1)\chi_r^2g(10r)}{4V_N^2 L_r}.         \tag{17}
\]

This passage does not require convergence of the infinite path, a current invariance principle, uniqueness on a random deleted domain, or even a limiting infinite native record construction. It is a passage of a finite-spin inequality at each fixed N.

Since f has fixed compact support and bounded coefficients, `sum_x w_N(x)<=C_f N^3`, and all source displacements are at most `C_f N`. Positivity and (15) imply

\[
 V_N\le \|f\|_\infty(\sum_xw_{N,x})\chi_{\lceil C_fN\rceil}
       \le C_f' N^3\chi_N,
 \qquad \chi_r\ge K^{-1}(r/N)^2\chi_N.                    \tag{18}
\]

For large N, `r>=alpha N/2`, `10r<=N` and `L_r<=L_N`. Substitute (18) in (17). The susceptibilities cancel, the remaining power is N, and `g(10r)>=g(N)`. This proves (1) at EVERY sufficiently large integer scale. No selected-scale regularity or unknown pointwise power is inserted.

## 5. Power-law consequence and separated marks

If the additional actual-lattice two-sided power holds with fixed `1<p<3/2`, then `g(N)>=cN^(-p)` and

\[
 1\le L_N\le 1+2C\sum_{j=1}^\infty j^{-p}<\infty.
\]

Equation (1) proves (2). More generally, whenever the actual axial correlation is summable, (1) reads `delta_N>=c_f N g(N)`. At p=1 a comparable Coulomb bound gives only `delta_N>=c_f/log(2+N)` by THIS argument; replacing that logarithm by a constant would be false reasoning.

For comparison only, the pinned peer note records `delta_N>=c N^(-r_*(p))` with

\[
 r_*(p)=\frac{2(3-2p)(3-p)^2}{5p^2-18p+18}.
\]

Its conclusion is not a premise of (1) or (2). The difference `r_*(p)-(p-1)` has numerator `-(9p^3-53p^2+108p-72)` and positive denominator. The cubic is strictly increasing: its derivative `27p^2-106p+108` has negative discriminant and positive leading coefficient. Its unique real zero in (1,3/2) is approximately 1.39872402285. Thus the path term is the stronger lower bound below that threshold. At and near p=3/2 the peer's different small-exponent/logarithmic estimates are not superseded by (2).

The new lower bound can also be kept away from near-coincident four source labels. Define `D_4=-u_4>=0`, and let `delta_N^sep(s)` be its w_N^4 contraction restricted to tuples with ALL pair distances greater than s, retaining denominator `2V_N^2`. With `F_N=Gw_N` put `p_N(x)=w_N(x)F_N(x)/V_N`. The finite four-point bound `D_4<=2 min_pairings G_ij G_kl` gives

\[
 0\le\delta_N-\delta_N^{\rm sep}(s)
 \le6\sum_{|x-y|_\infty\le s}p_N(x)p_N(y).                 \tag{19}
\]

For a close pair use a CROSS pairing before summing the other two marks; all six labelled pairs, including repetitions, are covered by the union bound. This is the previously proved collision-removal argument in `magnetic-saturation-mesoscopic-defect.md`, not a new four-point identity.

Under the power hypothesis, `sup_x F_N(x)<=C N^(3-p)`, `V_N>=cN^(6-p)`, and `sup_x p_N(x)<=C N^(-3)`. Thus the loss in (19) is at most `C((s+1)/N)^3`. Taking a sufficiently small fixed a>0, the new quantitative consequence is

\[
 \boxed{\delta_N^{\rm sep}(\lfloor aN^{(4-p)/3}\rfloor)
              \ge cN^{1-p}.}                              \tag{20}
\]

The separation diverges on the lattice but still shrinks in continuum units, because `(4-p)/3<1`. This rules out attributing the entire displayed lower bound to repeated or bounded-distance labels; it does NOT establish a fixed macroscopic separated four-point defect.

## 6. What still prevents a positive limiting defect

Equation (6) identifies a concrete sufficient target: an original-law lower bound `E_Q C_H(w;S)>=cV`. Under two-sided powers and inside a fixed source-scale box, `F` is of order `N^(3-p)` and `V` of order `N^(6-p)`. An unweighted correlation capacity of order `N^p` for the native set would therefore suffice. The coordinate transversal only forces order N when the axial correlation is summable. The missing factor `N^(p-1)` is exactly the loss in (2).

Merely knowing a long nearest-neighbor path cannot supply that factor: for an actual straight segment and the deterministic power kernel `(1+|x-y|)^(-p)`, p>1, the capacity is at most its vertex count by the diagonal Cauchy--Schwarz bound, and at least a constant times that count by summing along the segment. Additional native branching, separated strands, or a comparably strong spatial energy estimate is needed. This deterministic observation does not assert that the typical critical native component is straight.

An earlier attempt in this session tried to control rare large intersections through all-order visiting-chain estimates. ADC explicitly states after (A.11) that its proof does not extend to k>2. No such unproved extension is used here. The source-color all-order bounds from preceding work control total occupation, not the sharper intersection scale automatically; that attempted shortcut produced no theorem. The proof above uses only the checked one-/two-visit result and forced geometry.

The original fixed pure-power normalization, full-sequence field law, positive limiting fourth defect and full conformal covariance remain unproved. A new unconditional lower RELATION for the actual model is not a positive N-independent constant. The full target and all O1--O5 remain open.

## 7. Verification and scope of review

The checker uses the pinned exact finite spin/current oracle without modifying it. Direct spin sums compute the physical mixed fourth defect; independent original two-sourced-current enumeration verifies it; independently sampled source-plus-sourceless currents test the contact comparison and the one-/two-visit identities. Trial capacities and first-exit coordinate transversals are checked record by record. Exact rational arithmetic includes zero couplings, distinct sources, repeated marks, hidden vertices and disconnected source components. Every integer current multiplicity is summed in the three exact zero/positive-even/odd classes.

A separate exhaustive nearest-neighbor walk check tests the transversal construction even with loops and backtracking. Negative controls retain the failures of deleting the covariance diagonal, replacing coordinate separation by path-index distance, and substituting unweighted independent source marks. General all-scale assertions rest on Sections 1--5, not on finite counts or extrapolation.

Review is self-review with independent finite oracles, not an independent-agent audit, external referee report or proof-assistant certification. The original path-capacity consequence deserves independent review before being treated as certified. Every other research unit is read-only and equal status. Only new Ising 3.3.1 files are part of this batch. The full-checkout consistency checker has not been replaced with a partial-inventory check. Actual publication and exact check hashes are recorded separately after read-back.
