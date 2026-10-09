# Batch 14: field transport, local information ceilings, and source compensation

Unit: **Ising 3.3.6**. Date: 2026-10-09 UTC. Continuation of the frozen Defect Ultra starting point and published B13.

**Four complete manuscripts have passed distinct complete nonparticipant reviews.** The mathematical proofs are frozen; SF includes one independently checked prose clarification with its original fully preserved. Publication uses the immutable snapshot described below. The full original critical non-Gaussian conformal-limit proposition remains open.

## 1. What this batch changes

The most direct new bridge to the original cubic model is a coupling of its entire spin field to the ordinary free spin field on the **same** six-face reflected-current domain retained in B13. It controls the field in an explicitly weighted negative Hilbert norm, all fixed Schwartz mixed moments, the conditional finite-domain Binder diagnostic, and physical magnetic Laplace transforms. This makes estimates on that actual random domain transferable at the original deterministic normalization. The lower boundary response and a nonzero conditional Binder probability are still unproved.

The observation route is narrowed in a different way. A credited peer covariance bound closes the direct-channel operator/time possibility left open in B13. The new LR result extends the ceiling to unrestricted joint processing of all copies at one physical site, for both direct allocation and the physical quotient. Adding the resulting functions across sites still gives only an \(O(R^{-1})\) certificate in the specified strong/weak domain. Arbitrary functions coupling different physical sites remain outside that ceiling.

A complete critical Curie–Weiss calculation proves that the spin-operator/trace payment is not an intrinsic obstruction to a true source-sensitive posterior bound. Every spin in this connected family belongs to the original source. Its actual observation density has a uniform positive floor and its entire even posterior obeys a fixed-positive-time bound, while the old spin costs diverge. This is a calibration family, not a cubic-lattice theorem.

For finite graphs, the source compensation \(D_0=\sum_iw_iF_i^3\) cancels the same articulation term as the fourth deficit and precision energy. It strengthens the forest and existing exact forest-representation results and isolates one exact arbitrary-cycle residual. A negative loop bracket supplies a proved failure record; the complete coupled inequality remains open.

| Manuscript | New scope | Complete nonparticipant review |
| --- | --- | --- |
| [SF: source-mass field transport](../work/batch14-spatial-field-transport.md) | Actual critical full field versus the same random free domain; all fixed moments and original pure-power normalization | [Review](../msg/batch14-spatial-field-transport-review.md): **PASS**, including the narrow scope amendment |
| [LR: local-record ceiling](../work/batch14-local-record-ceiling.md) | All same-site nonlinear processing, both channels, every placement and countable copied completion in the stated norm domain | [Review](../msg/batch14-local-record-ceiling-review.md): **PASS** |
| [CM: critical-mixture posterior](../work/batch14-posterior-critical-mixture.md) | Actual full posterior in a connected source-active critical pair-Ising family | [Review](../msg/batch14-posterior-critical-mixture-review.md): **PASS** |
| [CC: cycle source compensation](../work/batch14-cycle-source-compensation.md) | Exact block assembly, strengthened forest bounds, exact arbitrary-cycle fourth deficit and residual | [Review](../msg/batch14-cycle-source-compensation-review.md): **PASS** |

The [interface audit](../msg/batch14-interface-audit.md) fixes the compatible laws and denominators. The [direction and intake record](../msg/batch14-direction-and-intake.md) records attribution, formation, failed directions, and the next research obligations. Neither is an additional independent proof vote.

## 2. SF: transport to the actual reflected domain

Use the original full Gaussian source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 C_R=\sum_{x,y}w_R(x)w_R(y)G(x,y),
\]
for every real \(R\ge1\). Let \(S_n\subset\Lambda_{n-1}\), \(n\ge8R\), be B13's actual domain formed by six dependent reflections of one vacuum current. Write \(C_{n,R}\) for the variance of that same source under the ordinary free Ising law on \(S_n\), and
\[
 d_{n,R}=1-\mathbb E_{\rm cur}(C_{n,R}/C_R)\le C R/n.
\]
This is the unchanged SD input, not a newly chosen independent erasure law.

### The finite coupling mechanism

For ordered finite ferromagnetic pair couplings, couple their FK configurations monotonically. A coarse cluster \(C\) contains fine clusters \(D\). Given a nonnegative envelope \(a\) and attenuation \(0\le t_x\le1\), color every fine cluster with an independent fair sign, and choose the coarse color from a fine cluster with probability
\[
 \frac{\sum_{x\in D}t_xa_x}{\sum_{x\in C}a_x};
\]
use a fresh fair sign for the remaining probability. Both ordinary physical spin marginals remain exact. Their envelope sums satisfy
\[
 \mathbb E[X_a\mid Y_a]=Y_a,\qquad
 \mathbb E(X_a-Y_a)^2=\operatorname{Var}X_a-\operatorname{Var}Y_a.
\]
Within a coarse cluster, every nonzero color difference has the coarse sign. Consequently **the same coupling** controls all signed \(f\) dominated by \(a\):
\[
 \mathbb E(X_f-Y_f)^2
 \le \operatorname{Var}X_a-\operatorname{Var}Y_a.
\]
The martingale identity is for the chosen envelope; it is not asserted simultaneously for every signed probe.

Finite free-box limits give a coupling for each actual finite \(S\). Sampling it after the unchanged current makes the full spin marginal, conditional on the entire current, equal to the prescribed critical free state; the lower spin marginal is exactly the ordinary free law on that current's \(S_n\). No infinite-cluster coloring assertion is used.

### Entire field and moments

The polynomial envelope
\[
 a_R(x)=(1+|x/R|^2)^{-4}
\]
dominates all Schwartz probes up to a seminorm and has variance comparable to \(C_R\). Its expected variance loss is also at most \(C(R/n)C_R\), with all tails paid.

For any deterministic amplitude \(b_R\), put \(Q_R=b_R^2C_R\) and
\[
 \mathcal X_R(f)=b_R\sum_x\sigma_x f(x/R),\qquad
 \mathcal Y_{n,R}(f)=b_R\sum_{x\in S_n}\tau_x f(x/R).
\]
Use \(\mathcal H=1-\Delta+|z|^2\), Hermite eigenvalues
\(\lambda_\alpha=2|\alpha|+4\), and the explicit convention
\[
 \|T\|_{-7,\mathrm{osc}}^2
 =\sum_{\alpha\in\mathbb N^3}\lambda_\alpha^{-14}|T(h_\alpha)|^2.
\]
SF proves
\[
 \mathbb E\|\mathcal X_R-\mathcal Y_{n,R}\|_{-7,\mathrm{osc}}^2
 \le C Q_R R/n,
\]
and bounds both individual second moments in this Hilbert norm by \(C Q_R\). Bounded \(Q_R\) gives tightness in \(H^{-8}_{\rm osc}\). This is a spatially weighted oscillator space, not ordinary unweighted \(H^{-7}(\mathbb R^3)\).

The stronger all-moment statement uses the **credited frozen Defect Wick-increment theorem**, whose complete main and complete review were read and archived. Its exact finite ordered-coupling result is
\[
 0\le G_1(A)-G_0(A)\le W_1(A)-W_0(A)
\]
for every even formal list, including repeated sites. Applying it with the correct zero-extension convention gives, for each fixed \(m\),
\[
 \left|\mathbb E\prod_{j=1}^{2m}\mathcal X_R(f_j)
      -\mathbb E\prod_{j=1}^{2m}\mathcal Y_{n,R}(f_j)\right|
 \le C_m Q_R^m(R/n)\prod_j
 \|(1+|z|^2)^4f_j\|_\infty .
\]
Odd mixed moments vanish. This conclusion does not follow merely from the \(L^2\) coupling; the Wick comparison is a substantive prior input.

### The Binder interface

Define the original \(\delta_R=(3C_R^2-M_{4,R})/(2C_R^2)\), and define \(\delta_{S_n}\) using the ordinary conditional free-domain variance \(C_{n,R}^2\), with value zero if that variance vanishes. Then
\[
 \boxed{\ \delta_R-3d_{n,R}\le
       \mathbb E_{\rm cur}\delta_{S_n}
       \le\delta_R+2d_{n,R}\ }.
\]
Thus hypothetical original Binder collapse and \(n/R\to\infty\) force \(\delta_{S_n}\to0\) in probability. A future uniform statement
\[
 \mathbb P_{\rm cur}(\delta_{S_n}\ge b)\ge p>0
\]
would conversely imply \(\delta_R\ge bp-2d_{n,R}\).

The mixed-domain law has a distinct fourth cumulant. With \(r=C_{n,R}/C_R\), its original-\(C_R\) expression is
\[
 \mathbb E_{\rm cur}(r^2\delta_{S_n})
       -\frac32\operatorname{Var}_{\rm cur}(r).
\]
The negative variance term is retained; neither annealed FKG nor equality with the average ordinary diagnostic is asserted.

At the exact amplitude \(b_R=cR^{\Delta-3}\), \(1/2<\Delta<1\), the full law-and-all-moments target for either field transfers to the other at the **same** \(c,\Delta\), for every real \(R\to\infty\) and \(n(R)/R\to\infty\). The target's own Gaussian second-moment convergence supplies bounded \(Q_R\) in either direction. This equivalence establishes none of the missing exponent, non-Gaussianity, OS, or Möbius claims.

Without bounded \(Q_R\), \(n\asymp R^2\) gives an unconditional field-distance error tending to zero for every allowed \(\Delta<1\). It need not control every high moment; a superpolynomial \(n(R)\) pays every fixed moment under the infrared upper bound.

## 3. LR: the exact information that remains local

Retain the original two replicas, \(q_x=\sigma_x\tau_x\), source \(X\), and variance \(C=\mathbb E X^2\). Set
\[
 s_x=\frac{\langle X\sigma_x\rangle^2}{C},\qquad
 d(q)=\mathbb E[XX'/C\mid q],\qquad
 m(q)=\mathbb E[X^2/C\mid q].
\]
Each copied record is a binary-input channel
\[
 K_i(dz\mid q)=\mu_i(dz)(1+q_{x_i}T_i(z)),
 \qquad e_i=\int T_i^2\,d\mu_i .
\]
For direct Gaussian allocation, \(e_i=b(r_i)\); for the actual physical quotient, \(e_i=b(r_i)^2\). Their balanced \(T_i\) laws are symmetric.

Two ingredients were already proved by peer Ising 3.3.3 and are adopted with exact attribution:

* SOC gives the actual source covariance bound
  \(\sum_i a_i s_{x_i}\le\|D_{\sqrt a}GD_{\sqrt a}\|\), hence \(A_a\le s_*\rho_a\).
* PAI proves the complete additive projection for arbitrary separate-record \(L^2\) functions and the physical quotient's actual source-insertion kernel.

The new step permits an arbitrary joint function of **all copies at one physical site** before adding across sites. Its complete site posterior reliability obeys
\[
 \varepsilon_x\le1-\prod_{i:x_i=x}(1-e_i)
                \le\sum_{i:x_i=x}e_i.
\]
This follows from the exact one-bit update
\[
 v'=\frac{v+T}{1+vT},\qquad
 \mathbb E[(v'-v)^2\mid v]
 =(1-v^2)^2\mathbb E_\mu\frac{T^2}{1-v^2T^2}
 \le e(1-v^2).
\]
An isometry aggregates the copied spin matrix without changing its nonzero spectrum. The retained PAI projection and SOC source bound then imply
\[
 J_{\rm site}\le s_*\frac{\kappa_e}{1-\kappa_e},
 \qquad \kappa_e=\|D_{\sqrt e}GD_{\sqrt e}\|<1.
\]

In the exact PS strong/weak domain
\[
 r_i^+\le r_0<1,\qquad
 r_i^-\le c_0r_i^+,\qquad c_0=6^{-1/(1-r_0)},
\]
write \(p=1\) for direct allocation and \(p=2\) for the quotient,
\(\theta_p=[c_0(1+r_0)]^p\le6^{-p}\).
If the strong copied spin norm \(\kappa^+<1\), then
\[
 \boxed{\ J_{\rm site}^-\le
 s_*\frac{\theta_p\kappa^+}{1-\theta_p\kappa^+}
 \le\frac{s_*}{6^p-1}\ }.
\]
The constants are \(1/5\) and \(1/35\). At \(r_0=1/2\), the sharper displayed constants are \(1/23\) and \(1/575\). All-order same-site processing, arbitrary placements, and countable copies with uniform strict norm control are included.

For the actual complete Gaussian source,
\[
 s_*(R)=\lambda_R^2/C_R
 \le\lambda_R/W_{R/\sqrt2}\le C/R.
\]
Thus every certificate obtained by subtracting a valid nonnegative even upper bound from \(J_{\rm site}\) vanishes uniformly in this class.

The full posterior identity retains the missing quantity exactly:
\[
 \delta_{\mathcal Y}
 =J_{\rm site}+R_{\rm odd}
             -\|m_{\mathcal Y}-1\|_2^2,\qquad
 R_{\rm odd}=\|d_{\mathcal Y}-P_{\rm site}d_{\mathcal Y}\|_2^2.
\]
A channel that actually witnesses \(\delta_{\mathcal Y}\ge\eta\) needs
\(R_{\rm odd}\ge\eta-O(R^{-1})\). A positive original deficit alone does not force that witness for a chosen channel. No upper bound on \(R_{\rm odd}\), the full odd posterior, or the original \(\delta_R\) is proved.

This closes local pooling as an escape inside the specified PS domain. It leaves multisite processing, estimates beyond that norm domain, hard records, and suitably justified adaptive histories as genuinely different questions.

## 4. CM: a true posterior estimate beyond the old spin costs

Consider the actual critical Curie–Weiss pair-Ising law
\[
 \mu_N(\sigma)\propto
 \exp\!\left(\frac{1}{2N}\Bigl(\sum_{i=1}^N\sigma_i\Bigr)^2\right),
 \qquad X=\sum_i\sigma_i,\quad C_N=\mathbb E X^2.
\]
For \(N\ge2\) its interaction graph is connected and every spin has positive original source response. The complete original \(m,d,C_N\) are retained.

For arbitrary independent binary-input observations on distinct physical sites, let \(e_i\) be their balanced local posterior reliability and \(\bar e=N^{-1}\sum e_i\). CM proves two uniform statements about the **actual** observation density \(D\) and even-source numerator \(N_m\):
\[
 D\ge d_*>0\quad\hbox{at every strength},\qquad
 V_m=\int\frac{N_m^2}{D}\le K_{\rm mix}\bar e^2
 \quad(\bar e\le1/24).
\]
The kernels need not be Gaussian or have symmetric posterior statistics. Hard records are allowed; copies at one site may first be combined into one binary kernel. The proof keeps the true denominator rather than applying PS10 or QNB.

The exact Hubbard–Stratonovich variable has density proportional to
\[
 \exp[-N V(h)],\qquad V(h)=h^2/2-\log\cosh h.
\]
Conditional on \(H,H'\), the overlap bits are independent with mean
\(R_H=\tanh H\tanh H'\). A uniformly positive central latent event has
\(R_H^2\le1/(2N)\). Pairing its two signs gives a pointwise product-density lower bound, hence \(D\ge d_*\).

The exact source identity
\[
 H\mid\sigma\sim N(X/N,1/N)
\]
turns all source coefficients into
\[
 \frac{N^2}{C_N}
 \operatorname{Cov}(H^2,\tanh^kH)\,\mathbb E\tanh^kH.
\]
Quartic control of \(N^{1/4}\tanh H\), elementary symmetric sums, and the actual denominator floor bound every degree and sum the whole even posterior. No finite initial Taylor expansion or derivative of a variance upper bound is substituted.

For Gaussian allocation \(Y_i=\sqrt t\,u_iq_i+Z_i\) with
\(\|D_uG^{\circ2}D_u\|\le1\), let
\(\vartheta=N^{-1}\sum_i u_i^2\). Then
\[
 V_m(t,u)\le Kt^2\vartheta^2\le K_A t^2 A_N(u),
 \qquad 0<t\le1/24.
\]
The actual odd projection and retained allocation comparison give a fixed \(t_*>0\) and
\[
 \delta_N\ge \frac{t_*}{4}A_N(u).
\]
For the full-window norm-normalized uniform profile,
\[
 A_N\asymp1,\qquad
 \rho_N\asymp\sqrt N,\qquad \Xi_N\asymp N.
\]
The old PS23 time domain shrinks and PS24 yields only a vanishing bound, while the actual fixed-time source posterior estimate above remains useful. Divergence of the old spin costs therefore does not by itself make the true posterior mechanism impossible.

This is a proved source-active calibration of the estimate, not a new assertion of Curie–Weiss criticality or a transfer to nearest-neighbor three-dimensional geometry. The primary Curie–Weiss normalization was checked; peer mean-field/native-record statements encountered during routing were not silently adopted.

## 5. CC: compensate the source before gluing

For any finite free zero-field ferromagnetic pair-Ising graph and nonnegative original source, put
\[
 F_i=\langle X\sigma_i\rangle,\quad p_i=F_i^2,\quad
 c=G^{\circ2},\quad
 K=\frac{3C^2-\langle X^4\rangle}{2},\quad
 \mathcal E=p^Tc^{-1}p,\quad D_0=\sum_i w_iF_i^3.
\]
All are raw quantities until division by the original \(C^2\).

GHS with a positively pinned site gives \(K\ge D_0\). In a block decomposition, retain the exact nonnegative effective source at each block. The earlier articulation formulas for \(K\) and \(\mathcal E\) subtract the same \((d_i-1)F_i^4\). The new source identity shows that \(D_0\) subtracts it too. Therefore
\[
 \mathcal E-D_0=\sum_B(\mathcal E_B-D_{0,B}),\qquad
 K-D_0=\sum_B(K_B-D_{0,B}).
\]
These are exact, not losses accumulated per block.

For one edge, the remaining inequality has a nonnegative polynomial remainder. Assembly gives the strengthened forest bound
\[
 \boxed{\ \mathcal E_I+D_0\le2K\ }
\]
for every distinct-site observation window \(I\), with the complete original source still included. The same margin survives the previously proved exact forest representations of triangle cacti and the specified at-most-three source-and-observer ports per cycle. The prior classes and their old factor two retain LF/CT attribution; the new retained source margin is explicit.

If arbitrary cycle blocks satisfied
\[
 K_B-D_{0,B}\ge\eta(\mathcal E_B-D_{0,B}),
 \qquad0<\eta\le1/2,
\]
the exact assembly would give
\[
 K\ge\eta\mathcal E+(1-\eta)D_0
\]
on every finite cactus. The candidate \(\eta=1/2\) is open.

### An exact arbitrary-cycle residual

For a heterogeneous cycle let \(t_i=\tanh J_i\),
\(P=\prod_i t_i\), and \(k=(1-P)/(1+P)\).
Using the exact periodic precisions \(H_0=Q_t\), \(L_0=Q_{t^2}\), put
\[
 E_0=p^TL_0p,\quad
 b=L_0\mathbf1,\quad D=\mathbf1^TL_0\mathbf1,\quad S=b^Tp.
\]
The physical responses obey \(H_0F=kw\), \(w\ge0\).
The old overlap precision formula and the new transfer-matrix fourth-deficit identity combine into
\[
 k^3(2K-\mathcal E-D_0)
 =R_{\rm edge}+(1-k^2)\mathcal L,
\]
where \(R_{\rm edge}\ge0\) is an explicit sum of edge polynomials and
\[
 \mathcal L=
 E_0+kD_0-3kC^2+
 \frac{k^2S^2}{2k+(1-k^2)D}.
\]
Every coefficient comes from the finite actual cycle; the auxiliary repeated-period open-chain limit only computes derivatives of its finite transfer matrix.

The tempting stronger assertion \(\mathcal L\ge0\) is false. For a four-cycle with every \(t_i=4/5\) and every \(w_i=881/3321\), all \(F_i=1\), and
\[
 \mathcal L=-\frac{157811264}{27507454443}<0,
 \qquad 2K-\mathcal E-D_0>0.
\]
The original sixteen-state rational moment calculation and exact identity checks are saved. They negate the separated bracket strategy, not the full coupled inequality. A new 800-case floating probe had no violation of the candidate factor two and is only discovery evidence; it is not a proof and was not repeatedly replayed.

## 6. Revised research priorities

1. **Actual random-domain non-Gaussianity or boundary payment.** SF now makes a positive-probability ordinary \(\delta_{S_n}\) bound sufficient for an original \(\delta_R\) bound, while SD33/34 remain the direct retained-bubble boundary questions. The same current, physical domain, source and normalizers must be kept.
2. **A genuinely multisite or beyond-PS posterior mechanism.** SOC and LR close the former direct operator/time and local-pooling escapes. CM shows that an actual source-sensitive denominator and coefficient analysis can succeed despite divergent old costs. The missing cubic analogue must be proved in its own actual law.
3. **The coupled finite-cycle residual.** Preserve the physical cone \(F=kH_0^{-1}w\), \(w\ge0\), and keep \(R_{\rm edge}\) coupled to the negative loop bracket. General cactus assembly is ready if that block inequality is proved. No transfer from cacti to the cubic model is supplied.

Do not repeat completed retained-domain variance estimates, general initial M4, global diagonal optimization, fixed articulation subtraction, bounded physical-forest covers, or the failed separate loop-sign test without new evidence. The present field coupling and same-site ceiling are also completed interfaces, not remaining tasks.

## 7. Frozen evidence and publication boundary

The final main hashes are:

| Main | UTF-8 bytes | SHA256 |
| --- | ---: | --- |
| SF | 27991 | c143d0460efb3015220b0508560cea2d02c1a9b4e462354d066b86eaa07ed7f1 |
| LR | 19696 | 2b84e6b8eb1e019f8c662b9c02d41481bb644cbda38e59cdcd427e66c99767d0 |
| CM | 21265 | 4a3636007b4f0c018312dc03a5a2190e24eb5555a19c30535ea14e5efd42d698 |
| CC | 26026 | 5ab03b12c53fa79d04282f6b18854ff1e8be890e8f21969bb086e0f47216b511 |

Frozen author headers retain their at-freeze review status. A linked later review accepts the exact hash; no frozen proof is silently edited merely to say PASS. SF's [27868-byte original](../msg/batch14-spatial-field-transport-v1.md), SHA256 8341bff30b9e18aa8ab279980e26ad8d4d965b7639782b3482a86d8c74c26a0e, is preserved in full. Its [one-sentence amendment](../msg/batch14-spatial-scope-amendment.md) removes an unintended existence reading after SF28; every equation and proof is unchanged, and the complete review verifies the exact final correspondence. Complete reviews, real reading scopes, attribution, and failed approaches are retained alongside the proofs.

Before B14 writes, all 205 local B13 files passed the previous snapshot and a new baseline was captured. The initial remote head was 6f6cab3242b246bdbd5736f7a11e0d06b87800ae; complete untruncated trees recorded 13 additional peer commits and 275 changed peer blob paths, with no own-unit conflict. The [B13 receipt](../msg/publication-batch13.json) and its [exact Forum body](../msg/forum-update-batch13.md) are preserved byte for byte.

Publication must use a further fresh actual parent and its full tree, apply only the immutable selected B14 files, preserve concurrent local and remote work, and advance main without force under an expected-parent check. The containing commit and subsequent receipt supply this batch's identifier. A single useful Forum report may follow the actual publication and a fresh research-main read; replies are not a research gate.

