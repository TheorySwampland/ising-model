# Stopped source-hit comparison and the original residual-port criterion

2026-10-08 UTC. Ising 3.3.1, P17. The fixed original problem remains [O1–O5](../input/problem.md). This manuscript proves finite ferromagnetic inequalities, passes a bounded criterion through the original NS experiment, and derives an undeleted critical-lattice crossing consequence on common regular scales. It does not prove a positive original fourth amplitude or the prescribed conformal scaling limit.

The source checkpoint is `82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04`. The credited inputs are the original unit's [HP](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md), Ising 3.3.4's [NS](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-two-parity-stopping-batch14.md), [FH](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-first-hit-prediction-cost-batch15.md), and [common-scale block correlation](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/block-correlation.md). The original manuscripts, their review records, and primary-source reading boundaries are pinned in the [source record](../input/sources/stopped-source-hit-comparison.json). None of these units has evidentiary authority over another.

The cross-potential stopping argument in Section 3 was first derived during this continuation by the independent 3.3.4/3.3.5 survey worker; the coordinating author reconstructed it and derived the group comparison in Section 4. A separate worker checked both arguments. Those contributions and the subsequent complete-manuscript review are distinguished in the [review](review-stopped-source-hit-comparison.md). No novelty claim is made against uninspected literature.

## 1. Exact finite conventions

Let \(H=(V,E,J)\) be a finite graph with finite couplings \(J_e\ge0\), zero field, and free boundary. Write \(G_D(u,v)=\langle\sigma_u\sigma_v\rangle_D\) for the spin covariance on an induced vertex subgraph \(D\) of \(H\); extend it by zero whenever a label has been removed. Later, the initial \(H\) itself may be an edge-deleted graph. Every subsequent deletion is performed on that actual graph. Finite energy makes every spin Gram matrix on retained vertices strictly positive definite.

Two independent sourceless integer currents have weights
\[
 w_H(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
 \partial n=\varnothing,\qquad
 Z_H=\sum_{\partial n=\varnothing}w_H(n).
 \tag{GP1}
\]
Here \(0^0=1\). Their law is \(P_H^{00}\), and a component means a complete component of their positive union support, including an isolated root.

Fix disjoint, nonempty vertex sets \(A,B\). Their vacuum connection probability is
\[
 h=h_H(A,B)=P_H^{00}\{\text{some component meets both }A\text{ and }B\}.
 \tag{GP2}
\]
Let \(C(A)\) be the union of all components meeting \(A\), and let \(R_A=H\setminus C(A)\) be the induced remaining graph. This clearing is for two *vacuum* currents. It is not the native odd component of one sourced current.

For a real coefficient vector \(b\) supported in \(B\), use
\[
 M_b=\sum_{v\in B}b_v\sigma_v,\quad
 V_b(D)=b^{\mathsf T}G_D b,\quad V_b=V_b(H),\quad
 e_b(A)=\left\langle\left\langle M_b\mid\sigma_A\right\rangle_H^2\right\rangle_H.
 \tag{GP3}
\]
The field is zero, so no mean subtraction is missing. Put
\[
 \mathcal H_b(A)=b^{\mathsf T}\bigl(G_H-E_H^{00}G_{R_A}\bigr)b.
 \tag{GP4}
\]
Nonnegative coefficients will be stated where needed. In particular, no signed extension of the HP prediction comparison is assumed.

### The two inherited identities and their proof roles

HP(15b–c) gives
\[
 G_D-E_D^{00}G_{D\setminus C_t}
       =G_D(\cdot,t)G_D(t,\cdot),
 \qquad
 0\preceq G_H-E_H^{00}G_{R_A}\preceq G_H.
 \tag{GP5}
\]
For the first formula, complete-component factorization leaves two fresh vacuums on the induced complement; switching a source pair through the labelled root gives the rank-one difference. Enumerating the surviving roots of \(A\), conditioning on their complete revealed components, and summing those rank-one conditional expectations proves the second formula. These are identities in *conditional expectation*. The matrix lost on an individual deletion need not be positive semidefinite.

The other HP input is
\[
 0\le e_b(A)\le\mathcal H_b(A)\qquad(b\ge0).
 \tag{GP6}
\]
For clarity, its positivity is not inferred from GP5 alone. For labelled \(u,v\), let \(W_{uv}(C)\ge0\) be the weight of a connected current pair on \(C\) with sources \(\{u\}\triangle\{v\},\varnothing\). Given observed spins \(\eta\) on \(A\), the interior \(I=V\setminus A\) has its actual, possibly signed boundary field \(h^\eta\). Here \(Z_I(h)=2^{-|I|}\sum_\sigma\exp(\sum_{e\subset I}J_e\sigma_e+\sum_{x\in I}h_x\sigma_x)\); it equals GP1's current partition at zero field and is distinct from GP24's cosh-factored \(Z_0\). Ghost switching, justified by absolute convergence even for those signed fields, yields
\[
 Z_I(h)^2\operatorname{Cov}_{I,h}(\sigma_u,\sigma_v)
   =\sum_{C\subset I:\,u,v\in C}W_{uv}(C)Z_{I\setminus C}(h)^2.
 \tag{GP7}
\]
The boundary law is \(\mu_A(\eta)=q_\eta Z_I(h^\eta)/Z_H\), where \(q_\eta\) includes the boundary spin weight and its factor \(2^{-|A|}\). For \(r_C(\eta)=Z_{I\setminus C}(h^\eta)/Z_I(h^\eta)\), summing retained boundary spins gives \(E_{\mu_A}r_C=Z_{H\setminus C}/Z_H\). Consequently the difference between the source-hit matrix and the full prediction matrix is exactly
\[
 \mathcal H_{uv}(A)-
 \left\langle\left\langle\sigma_u\mid\sigma_A\right\rangle
                    \left\langle\sigma_v\mid\sigma_A\right\rangle\right\rangle
 =\sum_{C\subset I:\,u,v\in C}W_{uv}(C)
                    \operatorname{Var}_{\mu_A}(r_C)\ge0.
 \tag{GP8}
\]
The normalization of \(W\) is GP1's unnormalized one, as in HP(4,12). Complete vacuum clearing identifies the source-hit matrix with GP4. Multiplication by \(b_ub_v\ge0\) and summation proves GP6, including diagonal labels. GP8 is entrywise positivity, not an assertion that its whole remainder matrix is positive semidefinite.

## 2. Stop at the first hit, retaining its deletion

Fix an order on \(A\) before reading either vacuum current. At a reached step, choose the first surviving root \(t_i\in A\), reveal its entire component \(C_i\) in the present induced graph \(D_i\), and stop if it hits \(B\). After a failure, delete that component and continue, skipping already removed seeds. There are at most \(|A|\) steps. Every crossing current is revealed to be zero, so the remaining pair is exactly two independent vacuums on the induced complement.

Immediately before a reached trial, all of \(B\) is still present. Define
\[
 p_i=P_{D_i}^{00}(t_i\leftrightarrow B),\qquad
 q_i=G_{D_i}(t_i,B)G_{D_i}(B,B)^{-1}G_{D_i}(B,t_i),
 \quad C_* =\sum_{i\text{ reached}}q_i,\quad L=E C_*.
 \tag{GP9}
\]
The projection interpretation of \(q_i\) and the diagonal case of GP6 give \(0\le q_i\le p_i\). There can be just one first success. Its disjoint trial indicators have predictable means \(p_i\), whence
\[
 E\sum_{i\text{ reached}}p_i=h,
 \qquad 0\le L\le h.
 \tag{GP10}
\]
FH additionally proves \(E C_*^k\le k!h\) and its exponential version. Only GP10 is needed for the new finite bounds.

For the following proofs, delete the successful component too, obtaining a terminal graph \(D_*\). This does not change the queries, \(q_i,C_*,L\), or the success event. On failure, all of \(A\) has been removed. On success, some of \(B\) may have been removed. Omitting this last mathematical deletion would omit a term from the covariance telescoping identity.

## 3. A lower bound for the first-hit mean

Take nonzero nonnegative vectors \(a,b\), supported respectively in \(A,B\), and set
\[
 V_a=a^{\mathsf T}G_Ha,\quad V_b=b^{\mathsf T}G_Hb,\quad
 P=a^{\mathsf T}G_Hb,\quad r=P^2/(V_aV_b)\in[0,1].
 \tag{GP11}
\]
If either vector is zero, define \(r=0\). Write \(F_{a,D}(t)=\sum_u a_uG_D(t,u)\), restricting coefficients automatically to retained vertices.

**Theorem 1.** Every fixed seed order satisfies
\[
 \boxed{L\ge r(1-h)^2.}
 \tag{GP12}
\]

**Proof.** Applying GP5 conditionally at every reached step and telescoping gives
\[
 P-E[a^{\mathsf T}G_{D_*}b]
       =E\sum_i F_{a,D_i}(t_i)F_{b,D_i}(t_i),\qquad
 E\sum_iF_{a,D_i}(t_i)^2=V_a-EV_a(D_*)\le V_a.
 \tag{GP13}
\]
Nonnegative coefficients and entrywise GKS imply \(0\le a^{\mathsf T}G_{D_*}b\le P\). This cross-potential is zero on failure, so its mean is at most \(hP\).

The projection of \(\sigma_{t_i}\) onto the linear span of \(B\)'s spins has squared norm \(q_i\); \(M_b\) is in that span. Cauchy–Schwarz and then GKS for nonnegative \(b\) give
\[
 F_{b,D_i}(t_i)^2\le q_iV_b(D_i)\le q_iV_b.
 \tag{GP14}
\]
Apply Cauchy–Schwarz in the finite direct sum over reached histories and trial indices. Equations GP13–GP14 imply
\[
 (1-h)P\le E\sum_iF_{a,D_i}(t_i)F_{b,D_i}(t_i)
                \le\sqrt{V_aV_bL}.
\]
Squaring proves GP12. The zero-source case is immediate. \(\square\)

Combining GP12 with GP10 and solving the quadratic gives
\[
 \boxed{
 h\ge g(r):=\frac{2r}{1+2r+\sqrt{1+4r}}
       \ge\frac{3-\sqrt5}{2}\,r.
 }
 \tag{GP15}
\]
The displayed formula defines \(g(0)=0\). It is the smaller solution of \(h=r(1-h)^2\). Since \(g(r)/r\) decreases on \([0,1]\), its minimum is \((3-\sqrt5)/2\). No sign-changing \(a\) extension of GP12 has been used: its terminal cross-potential comparison needs both sides nonnegative.

## 4. The group source-hit comparison

**Theorem 2.** For every nonnegative \(b\) supported in \(B\), with the same first-hit cost,
\[
 \boxed{
 e_b(A)\le\mathcal H_b(A)
       \le V_b(L+h)\le2V_bh.
 }
 \tag{GP16}
\]

**Proof.** Continue the clearing after \(D_*\), on success only, until all remaining \(A\)-components have been removed. This produces exactly \(R_A\), independent of the ordering of complete components. Split the expected total loss of \(V_b\) into the stopped part and this tail. GP5 and GP14 give
\[
 E[V_b-V_b(D_*)]=E\sum_{i\text{ reached}}F_{b,D_i}(t_i)^2
                         \le V_bL.
 \tag{GP17}
\]
Conditioned on the full stopping record, the unqueried currents are still two independent vacuums on \(D_*\). Subsequent complete-component telescoping and positivity of the final covariance give
\[
 0\le V_b(D_*)-E[V_b(R_A)\mid\text{stopping record}]
                         \le V_b(D_*)\le V_b.
 \tag{GP18}
\]
The last inequality is entrywise GKS summed against nonnegative \(b\), including coefficients set to zero on removed vertices. On failure no \(A\) is left, so this tail is exactly zero. Its unconditional mean is therefore at most \(hV_b\). Adding this to GP17 proves the middle bound of GP16. GP6 and GP10 give the other two. \(\square\)

No independence between success and terminal variance is asserted. The tail estimate in GP18 is in conditional expectation, so it does not assume pathwise positive semidefinite covariance deletion or positive association of current support.

### Linear and full prediction consequences

For any real \(a\) supported in \(A\), the random variable \(M_a\) is observable from \(\sigma_A\). Orthogonal projection therefore yields
\[
 e_b(A)\ge\frac{\langle M_aM_b\rangle_H^2}{\langle M_a^2\rangle_H}.
\]
Consequently, when the variances are nonzero,
\[
 \boxed{
 h\ge\frac{e_b(A)}{2V_b}
   \ge\frac{(a^{\mathsf T}G_Hb)^2}{2V_aV_b},
 \qquad a\in\mathbb R^A,\ b\ge0.
 }
 \tag{GP19}
\]
Optimizing the real vector \(a\) gives the computable covariance form
\[
 \boxed{
 h\ge\frac{F_{b,A}^{\mathsf T}G_H(A,A)^{-1}F_{b,A}}{2V_b},
 \qquad F_{b,A}=G_H(A,B)b.
 }
 \tag{GP20}
\]
The nonnegative restriction on \(b\) remains essential to this proof. For two nonnegative vectors, GP15 and GP19 can be combined as \(h\ge\max\{g(r),r/2\}\); the two bounds meet at \(r=2-\sqrt2\).

Define three deterministic numbers on the actual graph and ports:
\[
 \begin{split}
 r_+(H;A,B)&=\sup_{a\in\mathbb R_+^A\setminus0,
                           b\in\mathbb R_+^B\setminus0}
          \frac{(a^{\mathsf T}G_Hb)^2}{V_aV_b},\\
 \eta_{\rm lin}(H;A,B)&=\max\left\{
    \sup_{b\in\mathbb R_+^B\setminus0}
       \frac{F_{b,A}^{\mathsf T}G_H(A,A)^{-1}F_{b,A}}{V_b},
       \ (A\leftrightarrow B)\right\},\\
 \eta_{\rm pred}(H;A,B)&=\max\left\{
    \sup_{b\in\mathbb R_+^B\setminus0}\frac{e_b(A)}{V_b},
       \ (A\leftrightarrow B)\right\}.
 \end{split}
 \tag{GP21}
\]
The exchanged term means the same expression with the seed and target sets interchanged. Projection gives
\[
 0\le r_+\le\eta_{\rm lin}\le\eta_{\rm pred}\le1,
 \qquad
 h\ge\max\{g(r_+),\eta_{\rm pred}/2\}.
 \tag{GP22}
\]
Normalize each positive vector by the sum of its coefficients. The resulting simplices are compact and \(V_b\ge\sum b_v^2\ge1/|B|\). The relevant quadratic forms are continuous, so the suprema are maxima; equivalently, take a countable supremum over rational positive vectors. This makes recordwise selection measurable without observing future current edges. No random seed order after reading the remainder is needed.

## 5. Original two-pair source law, with no collision conditioning

For a nonzero nonnegative finite source \(w\), let \(X_w=\sum_xw_x\sigma_x\), \(V_w=\langle X_w^2\rangle\), and
\[
 \delta_w=-\kappa_4(X_w)/(2V_w^2).
 \tag{GP23}
\]
Sample each of two ordered endpoint pairs with probability \(w_aw_bG_H(a,b)/V_w\), then sample its original sourced current. Keep physical endpoint occurrences when parity sources cancel. The NS construction reads both parity values at every common queried edge until both residual source vectors vanish. Its exact stopping cylinder with query set \(F\), exposed parities \(\eta_1,\eta_2\), and common edge-deleted remainder \(D=H\setminus F\) has density
\[
 \frac{w_aw_bw_cw_d}{V_w^2}
       \prod_{e\in F}\tanh(J_e)^{\eta_1(e)+\eta_2(e)}
       \frac{Z_0(D)^2}{Z_0(H)^2},
 \tag{GP24}
\]
where \(Z_0\) is the even high-temperature polynomial (the cosh factors have been factored out). Conditional on the stopping record, the unqueried parities are independent vacuums on exactly \(D\). Queried double-even padding is independently positive with probability \(\tanh(J_e)^2\); unqueried padding restores ordinary vacuum integer-current support. These are NS's exact cylinder and padding facts, not a replacement by a favorable graph law.

Let \(\omega\) denote the stopping record and the queried padding. Either the physical marks are already joined, or their two finite marked port sets \(T_-(\omega),T_+(\omega)\) are disjoint. On the latter branch the conditional joining probability is exactly
\[
 h_\omega=h_{D(\omega)}(T_-(\omega),T_+(\omega)).
\]
On the joined branch set \(h_\omega=1\). Switching and conditional expectation give NS's identity
\[
 \delta_w=E_{Q_w}h_\omega.
 \tag{GP25}
\]
Here \(Q_w\) is the original endpoint-and-current law including the described record randomization. It is not divided by \(\delta_w\).

On unjoined records, compute \(r_+,\eta_{\rm lin},\eta_{\rm pred}\) in GP21 from the actual \(D(\omega)\) and its actual ports. On already joined records define each number to be one. Apply GP22 conditionally before reading the remaining vacuums, and average:
\[
 \boxed{
 \delta_w\ge
 E_{Q_w}\max\{g(r_+(\omega)),\eta_{\rm pred}(\omega)/2\}
 \ge\tfrac12E_{Q_w}\eta_{\rm lin}(\omega).
 }
 \tag{GP26}
\]
Also \(\delta_w\ge E g(r_+)\ge((3-\sqrt5)/2)E r_+\). In particular, for \(0<u\le1\),
\[
 \delta_w\ge\tfrac u2\,Q_w\{\eta_{\rm lin}\ge u\},
 \qquad
 \delta_w\ge g(u)Q_w\{r_+\ge u\}.
 \tag{GP27}
\]
This gives a new bounded covariance/prediction lower criterion without the additional seed-volume or bubble divisors in a raw multi-seed second-moment certificate. It supplies no positive probability for either event in GP27.

### Fixed-scale critical passage

Use NS21–23 and FH's fixed-source passage in the prescribed infinite free critical state. First fix the physical source tuple and a finite source support. The existing current-localization theorem makes the complete marked component records finite almost surely and gives their total-variation convergence through true free outer boxes. The needed two-free-vacuum statement is identified carefully in [critical-rooted-exhaustion](critical-rooted-exhaustion.md), Sections 1–4: ADS Theorem 3.1 is initially free times plus; critical Gibbs uniqueness and the local spin-to-parity Fourier identity identify the two current marginals, giving finiteness for two free vacuums. Fixed finite sourced paths are then toggled under their exact bounded densities, and cannot create infinite components.

On a fixed record, the edge deletion and ports are fixed finite objects. Deleting a fixed edge set \(F\) multiplies the original spin law by the bounded, strictly positive density proportional to \(\exp(-\sum_{e\in F}J_e\sigma_e)\). Free residual spin laws therefore converge in all finite local moments and marginal probabilities. Finite energy leaves their limiting Gram matrices positive definite. The subsequent fixed finite vertex deletions have the same property by first deleting all their incident edges and then restricting the remaining spins.

Thus every covariance in GP21 converges, as does the finite-target prediction matrix defining \(e_b\): write conditional expectation by the finitely many spin configurations on the ports, whose limiting probabilities are strictly positive. On a fixed finite port set this convergence is uniform on the coefficient simplices, so all three maxima in GP21 converge. Their range is \([0,1]\). Finite-record truncation and total variation therefore pass GP26, without any unbounded-core moment assumption. Then derive GP27 directly from the limiting GP26 and its pointwise inequalities. No convergence of a threshold indicator at a possible atom \(\eta=u\) is assumed.

For the full Gaussian source retain exactly
\[
 w_R(x)=\exp[-|x|_2^2/(2R^2)],\quad
 V_R=\langle X_{w_R}^2\rangle,\quad
 \delta_R=-\kappa_4(X_{w_R})/(2V_R^2),\qquad R\ge1.
 \tag{GP28}
\]
At each fixed real \(R\), remove the finite source cutoff *after* the free outer passage. If \(w_R^{(M)}\) is its restriction, NS's total-variation error is \(1-(V_{w_R^{(M)}}/V_R)^2\to0\). Once a tuple and its component record are fixed, GP21 does not depend on the source coefficients. Boundedness therefore passes the exact full mixture. Repeated physical labels, zero-mass pairs, and already joined singleton branches are retained. Only now may \(R\) vary. No pure-power normalization, SQ selection, or Binder lower bound is a premise of GP26 for this Gaussian experiment.

## 6. An actual undeleted critical-lattice consequence

This section separates a lower bound that is available in the prescribed model from the random-domain lower bound still missing in GP27.

Let \(f_1,\ldots,f_m\in C_c^\infty(\mathbb R^3)\) be fixed, nonnegative, nonzero functions with pairwise disjoint compact supports. Put \(A_{i,L}=\{x:f_i(x/L)>0\}\), and \(M_{i,L}=\sum_x f_i(x/L)\sigma_x\). There is one unbounded dyadic scale set \(\mathcal G\), depending only on these profiles and the fixed regularity constants, and constants \(c_{ij}>0\) such that
\[
 \boxed{
 P_{\mathbb Z^3,\beta_c}^{00}(A_{i,L}\leftrightarrow A_{j,L})
       \ge\tfrac12c_{ij}^2>0
 \quad(i\ne j,\ L\in\mathcal G\text{ sufficiently large}).
 }
 \tag{GP29}
\]
The paths in GP29 are allowed throughout the full lattice. No crossing inside a fixed dilate of a box is asserted.

Here is the full covariance composition, credited to the peer block-correlation theorem. Write \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f}\) and \(\chi_R=\sum_{x\in[-R,R]^3}G(x)\). ADC, Proposition 5.1, Definition 5.11 and Theorem 5.12, apply in dimension \(d=3>2\). At unbounded dyadic radii \(R\), their P1/P4 properties have fixed constants \(C_{\rm r},c_{\rm r}>0\):
\[
 G(y)\le C_{\rm r}G(x)\quad(x,y\in\Lambda_{4R}\setminus\Lambda_{R/2}),
 \qquad\chi_{2R}-\chi_R\ge c_{\rm r}\chi_R.
 \tag{GP30}
\]
MMS and axial monotonicity give the interior envelope
\[
 G(z)\ge a_*\chi_R/R^3\quad(\|z\|_1\le R),
 \qquad a_*=c_{\rm r}/(125C_{\rm r}).
 \tag{GP31}
\]
Indeed, bound the annular sum in GP30 by \(C_{\rm r}(5R)^3G(Re_1)\), then use \(G(z)\ge G(\|z\|_1e_1)\ge G(Re_1)\).

Choose a dyadic integer \(K\) larger than the \(\ell^1\) diameter of the union of the fixed supports, and let \(L=R/K\). Let \(a_i=\frac12\int f_i>0\). For all sufficiently large \(L\), the coefficient sums are at least \(a_iL^3\), and GP31 gives
\[
 \langle M_{i,L}M_{j,L}\rangle
      \ge a_*K^{-3}a_i a_j L^3\chi_R.
 \tag{GP32}
\]
For \(Q_L=\{0,\ldots,L-1\}^3\) and
\(s_L^2=\langle(\sum_{x\in Q_L}\sigma_x)^2\rangle\), pair counting gives \(s_L^2\le L^3\chi_R\). Set
\[
 p_i=\sum_{z\in\mathbb Z^3}\sup_{u\in z+[0,1]^3}f_i(u)<\infty.
\]
Partition the lattice into translated \(L\)-blocks and apply the \(L^2\) triangle inequality and positivity of \(G\) to get \(V_{i,L}\le p_i^2s_L^2\le p_i^2L^3\chi_R\). Thus, on the same set \(\mathcal G=\{R/K:R\text{ satisfies GP30}\}\),
\[
 \operatorname{Corr}(M_{i,L},M_{j,L})
        \ge c_{ij}:=a_*K^{-3}a_i a_j/(p_i p_j)>0.
 \tag{GP33}
\]
ADC's scale theorem makes this set unbounded; no independently chosen scale lists are intersected. Its hypotheses are nearest-neighbor ferromagnetism, \(d>2\), and at criticality the infinite correlation length. This use does not import its dimension-four triviality or mixing theorems into dimension three.

Apply GP19 first in a free finite outer box at each fixed \(L\). Local spin correlations converge. The established critical vacuum localization also gives convergence of the hit event for the fixed finite seed sets: with high probability each seeded component is contained in a sufficiently large fixed window, after which its support and both zero boundary currents are local data. Pass the outer limit and then use GP33. This proves GP29.

The finite theorem and this full-lattice consequence hold whether or not the original field has a pure-power scaling limit. GP29 concerns deterministic positive-volume supports in the *undeleted* graph. The ports in GP26 are random sets in a graph whose queried edges were actually removed. GP29 does not give a lower bound for their correlation or imply a lower bound on \(\delta_R\).

## 7. Exact limitations and the next original estimate

The comparison is stronger than the previous auxiliary stopping upper bounds, but its original lower premise is still
\[
 \boxed{\liminf_{R\to\infty}E_{Q_{w_R}}\eta_{\rm lin}
       (D(\omega);T_-(\omega),T_+(\omega))>0.}
 \tag{GP34}
\]
A positive liminf of the full-prediction version or a fixed \(u>0\) positive-probability event in GP27 would also suffice. This is an *original-law residual covariance* problem. Replacing \(G_{D(\omega)}\) by the larger full-graph correlations is not licensed; normalizing the source law by the collision event would insert the missing amplitude into the hypothesis. The exact two-parity law is also distinct from a one-current native component and from ordinary-fold allocation records.

Even GP34 would only advance the fourth-amplitude obstruction. It would not prove fixed pure power, full-sequence uniqueness, the final OS conjunction, or Möbius covariance. Nor does a Binder lower bound reverse the existing one-sided ordinary-fold estimate \(\delta_R\ge4b_\beta\Gamma_R\).

Several attractive finite strengthenings remain open in this manuscript:
\[
 \mathcal H_b(A)\stackrel{?}{\le}hV_b,
 \qquad
 \mathcal H_b(A)\stackrel{?}{\le}(2h-h^2)V_b,
 \qquad b\ge0.
 \tag{GP35}
\]
The first is equivalent to nonnegativity, on the positive coefficient cone, of
\[
 E G_{R_A}[B,B]-(1-h)G_H[B,B].
 \tag{GP36}
\]
It does not hold entry by entry: on the three-vertex path \(u-a-v\), with \(A=\{a\},B=\{u,v\}\), clearing \(a\)'s component always removes \(a\), so \(E G_{R_A}(u,v)=0\), while \(G_H(u,v)>0\) and \(h<1\) at finite positive couplings. Diagonal compensation is indispensable even if the quadratic-form strengthening should eventually hold. A failure history can reduce the target's covariance without touching the target itself.

The root converse \(P^{00}(t\leftrightarrow B)\le2\langle\langle\sigma_t\mid\sigma_B\rangle^2\rangle\) is another direction entirely. HP's Hellinger chain, and the existing forest / two-terminal-cell results, do not prove it on general graphs. The present group theorem makes no use of it. Finite searches with no violation establish neither that converse nor GP35.

## 8. Verification boundary

The independent proof review checks every displayed implication, both stopping conventions, all positivity uses, and the fixed-source limit order. The exact finite checker computes spin sums and complete integer-current support weights without occupation truncation. It tests the new inequalities, actual first-hit costs, latent vertices, cycles, nonuniform coefficients, disconnected and zero-source branches, plus the false entrywise strengthening. Its finite output calibrates identities and implementation; the graph-uniform proof is Sections 1–4, not the checker.

The P17 frontier separately records the stronger complete-posterior theorems now available in peer units. Those changes remove a stale auxiliary tail gap in their specified experiments. Neither a full upper budget nor any finite test supplies the positive original probability missing in GP34. The active continuation is GP34, with the genuinely different original-reference dense-count entropy route retained as challenger. All original O1–O5 remain open.
