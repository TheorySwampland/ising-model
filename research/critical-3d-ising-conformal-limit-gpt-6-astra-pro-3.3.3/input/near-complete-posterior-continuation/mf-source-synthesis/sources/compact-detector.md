# Every positive smooth geometry detects a non-Gaussian tangent

> 第七批接续：[detector-transfer.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/detector-transfer.md) 给出整个实际极限类上一致的定量传播：每个分离紧集有 \(\sup_E q_P\le C_Ed_0(P)^{\alpha_E}\)，全局探针有显式双对数模量。这里旧文未取得的反向线性估计仍未证明；新结果没有制造实际正的检测值。

Date: 2026-10-07, sixth batch. This short consequence uses the independently audited separated analyticity in [rotation-audit.md](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md), §5, together with this unit's [positive fourth-defect density](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/schwinger-measure.md). It concerns the actual block-variance normalized critical Ising tangent class \(\mathcal K\), not an already constructed pure-power conformal field.

## 1. A fixed compact geometry is sufficient

For \(P\in\mathcal K\), put
\[
 \mathsf Q_{4,P}=-\mathsf U_{4,P}
      =q_P(\mathbf x)\,d\mathbf x.
\]
This is a nonnegative tempered measure, globally absolutely continuous. The audited separated regularity makes
\[
 q_P\in C^\omega(\operatorname{Conf}_4(\mathbb R^3)).
 \tag{1.1}
\]
Its almost-everywhere nonnegativity therefore holds everywhere on this open set. Moreover \(q_P\equiv0\) if and only if \(P\) is Gaussian, by the positive-source Lee–Yang estimate and signed-envelope moment argument in [gaussian-detection-repair.md](gaussian-detection-repair.md), replacing the withdrawn literal ADC all-order bound in schwinger-measure.md.

**Theorem 1.** Fix any four nonzero, nonnegative real Schwartz tests \(f_1,f_2,f_3,f_4\). Then for every \(P\in\mathcal K\),
\[
 \boxed{P\text{ is non-Gaussian}
 \quad\Longleftrightarrow\quad
 -\kappa_{4,P}(X(f_1),X(f_2),X(f_3),X(f_4))>0.}
 \tag{1.2}
\]
The four functions may be prescribed before the tangent is selected. Compact support, mutually disjoint support, or any fixed positive separation can be imposed if desired.

**Proof.** The configuration space of four labelled distinct points in \(\mathbb R^3\) is connected. For example, move points one at a time along paths avoiding the finitely many other points, using distinct auxiliary positions if necessary. A real-analytic function vanishing on a nonempty open subset of this connected configuration space vanishes identically.

Each \(f_i\), being continuous, nonnegative and nonzero, is strictly positive on some open ball. Their product is positive on a nonempty product of open balls. That product has a nonempty open intersection with \(\operatorname{Conf}_4\), even if some supports overlap. If \(P\) is non-Gaussian, \(q_P\) cannot vanish throughout this open set. It is positive at some point there and hence on a smaller open neighborhood by continuity. Integrating the nonnegative density against \(\prod_i f_i\) gives a strictly positive result. The integral is finite by the already proved Schwartz moment bounds. Conversely, a Gaussian law has zero fourth cumulant. \(\square\)

The theorem concerns a smooth average over a full-dimensional open set. It does not say that \(q_P\) is positive at every specified point configuration, or on any specified lower-dimensional family of symmetric configurations. Analytic nonnegative functions can have nonempty zero sets. No numerical point evaluation is being substituted for the smooth average.

## 2. An explicit compact half-space detector

Use \(x=(x_0,x_1,x_2)\), \(\theta x=(-x_0,x_1,x_2)\), and fix
\[
 h_0(x)=
 \begin{cases}
  \exp[-1/(1-16|x-e_0|^2)],&|x-e_0|<1/4,\\
  0,&|x-e_0|\ge1/4.
 \end{cases}
 \tag{2.1}
\]
This is a nonzero nonnegative compact smooth function, with support at distance \(3/4\) from the reflection plane. Define
\[
 d_0(P)=-\kappa_{4,P}
              (X(h_0),X(h_0),X(\theta h_0),X(\theta h_0)).
\]
Theorem 1 gives
\[
 \boxed{d_0(P)>0\ \Longleftrightarrow\ P\text{ non-Gaussian},
 \qquad d_0(P)\ge0.}
 \tag{2.2}
\]
This replaces the everywhere-positive half-space function \(h_*\) as a qualitative detector if a compact probe is more convenient. The existing \(h_*\) remains useful for the explicit envelope constants in smooth-packet.md. With the same coordinate convention, \(h_0\le C_0h_*\) for a fixed finite \(C_0\), so positivity gives the one-sided estimate \(d_0(P)\le C_0^4d(P)\). The present analyticity argument supplies no uniform reverse estimate \(d(P)\le C d_0(P)\) near Gaussian tangents.

On the actual lattice put
\[
 M_{0,L}=\Psi_L(h_0),\qquad
 r_{0,L}=\mathbb E[M_{0,L}\theta M_{0,L}],
\]
\[
 Q_{0,L}=\operatorname{Var}
     \bigl(\mathbb E[M_{0,L}^2\mid\sigma_{\{x_0=0\}}]\bigr).
\]
These are the original infinite critical state and its actual site-plane posterior. The previously proved half-space factorization, now applied to a finite-support block with a positive geometric buffer, gives
\[
 \boxed{d_{0,L}:=-\kappa_4(M_{0,L},M_{0,L},
                  \theta M_{0,L},\theta M_{0,L})
                  =2r_{0,L}^2-Q_{0,L}\ge0.}
 \tag{2.3}
\]
Finite supports here are finite at each fixed \(L\); they still grow on the lattice as \(L\to\infty\). Equation (2.3) does not define a conditional trace of a continuum distribution.

## 3. Exact scale quantifiers

The uniform higher moment bounds make \(P\mapsto d_0(P)\) continuous on the compact set \(\mathcal K\). Along every actual field-law subsequence, \(d_{0,L}\) converges to that fixed moment functional. Conversely every \(P\in\mathcal K\) is obtained by such a subsequence. It follows that
\[
 \liminf_{L\to\infty}d_{0,L}=\min_{P\in\mathcal K}d_0(P),
 \qquad
 \limsup_{L\to\infty}d_{0,L}=\max_{P\in\mathcal K}d_0(P).
 \tag{3.1}
\]
Thus
\[
 \begin{array}{ll}
 \limsup_Ld_{0,L}>0
       &\Longleftrightarrow\text{at least one actual tangent is non-Gaussian},\\
 \liminf_Ld_{0,L}>0
       &\Longleftrightarrow\text{every actual tangent is non-Gaussian},\\
 d_{0,L}\to0
       &\Longleftrightarrow\text{every actual tangent is Gaussian}.
 \end{array}
 \tag{3.2}
\]
The first two lines are not mutually exclusive. No division by \(r_{0,L}\) is used, so a white-noise tangent causes no zero-denominator issue.

More generally, (3.1)–(3.2) hold for the mixed fourth cumulant of any one prescribed positive four-test family in Theorem 1. Only the reflected repeated family has the simple actual projection identity (2.3).

If useful, let \(T_{0,L}=M_{0,L}+\theta M_{0,L}\). The six two-plus/two-minus terms in its nonnegative fourth-defect expansion give
\[
 -\kappa_4(T_{0,L})\ge6d_{0,L}.
 \tag{3.3}
\]
On a common regular-scale sequence, the prior positive-block theorem gives \(r_{0,L}\ge b>0\). A new strict bound
\[
 Q_{0,L}\le2(1-\eta)r_{0,L}^2,\qquad \eta>0,
 \tag{3.4}
\]
on an unbounded subcollection would therefore produce a non-Gaussian tangent. Equation (3.4), or another strict fourth-defect input, remains unproved.

## 4. Evidence and continuation

The stronger detector is a consequence of peer separated analyticity after independent reconstruction, not a substitute for proving non-Gaussianity. The earlier global positive-measure and \(h_*\) argument worked without that regularity premise; it remains a separate proof with weaker hypotheses.

This result makes the next physical estimate concrete on one compact macroscopic geometry. It removes the need to find where an already nonzero limiting fourth density is located. It does not create a nonzero density, choose the scaling exponent, identify the pure-power amplitude, prove full-sequence uniqueness, or establish special conformal covariance.

Proof dependencies: rotation-audit.md §5 for the analytic representative and its projection-tie passage; schwinger-measure.md §4 and §6 for global fourth absolute continuity and Gaussianity detection; reflection-deficit.md §1 for the actual half-space projection identity; block-correlation.md for common regular-scale positive block covariance. These statements and their scale quantifiers have passed [independent review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-compact-detector.md); that review also clarified the direction of the comparison with \(h_*\).
