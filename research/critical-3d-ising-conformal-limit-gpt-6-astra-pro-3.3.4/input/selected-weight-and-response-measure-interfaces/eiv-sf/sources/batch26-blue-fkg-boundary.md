# A four-site free-path obstruction to blue strong FKG

Unit **Ising 3.3.6**. Date: 2026-10-12 UTC. Root proposed the four-path joint probabilities and conditional covariance. `/root/conformal_os_bridge` independently derived them as a coauthor and supplied the direct all-rest conditional comparison below. This is author development, not independent review. The original continuum problem remains open.

## 1. Finite graph, actual law and claim

Let \(H\) be the induced cubic graph on \(\{0,e_1,2e_1,3e_1\}\), with its three consecutive edges labeled \(a,b,c\). There are no exterior interactions: the boundary condition is free on this finite path. For every finite \(\beta>0\), take two independent replicas from
\[
 \mu_{H,\beta}^{\mathrm f}(\sigma)
 =\frac{1}{2(2\cosh\beta)^3}
       \exp\left(\beta\sum_{i=1}^3\sigma_{i-1}\sigma_i\right).
 \tag{SF1}
\]
Set \(q_i=(\sigma_i-\sigma_i')/2\) and append independent coins \(\xi_i\) of parameter \(p_\beta=1-e^{-4\beta}\), independent of the replicas. Edge \(i\) is blue exactly when \(\xi_i=1\) and \(q_{i-1}=q_i\ne0\). Let \(A,B,C\) be its three blue indicators. This is the ordinary zero-field single-color kernel of the Defect colored-cluster note (CN) and the preceding blue-tail proof (BT), on the stated finite free graph. There is no source tilt or root conditioning.

**Claim.** For every \(0<\beta<\infty\), this three-edge marginal fails strong FKG. In fact the conditional covariance of \(A,C\) given \(B=0\) is strictly negative, and the all-other-edge opening probability of \(A\) strictly decreases when \(C\) changes from zero to one while \(B=0\). Every conditioned pattern used below has positive probability.

The claim concerns a finite free induced path. It does not determine strong FKG for the ordinary blue marginal in the actual infinite critical state. Section 5 explains the distinction directly at the local coupling level.

## 2. Free-path increments and the disagreement chain

Write \(t=\tanh\beta\in(0,1)\), and let \(X_i=\sigma_{i-1}\sigma_i\), \(X_i'=\sigma_{i-1}'\sigma_i'\). The map from a path configuration to its initial spin and three increments is a bijection. SF1 therefore says that the initial spin is fair, the increments are independent with \(\mathbb P(X_i=1)=(1+t)/2\), and these variables are mutually independent. The second replica is an independent copy.

Let \(D_i=\mathbf1_{\{\sigma_i\ne\sigma_i'\}}\). Then \(D_0\) is fair and independent of the increment sequences. Across edge \(i\), disagreement is unchanged exactly when \(X_iX_i'=1\). Hence \((D_i)\) is a stationary symmetric two-state Markov chain, with
\[
 \mathbb P(D_i=D_{i-1}\mid D_{i-1})
 =\frac{(1+t)^2+(1-t)^2}{4}
 =\frac{1+t^2}{2},\qquad
 \mathbb P(D_i=1)=\frac12.
 \tag{SF2}
\]
Given disagreement at the left endpoint, a blue edge opens precisely when both increments are positive and its independent coin succeeds. Moreover,
\[
 p_\beta=\frac{4t}{(1+t)^2},\qquad
 p_\beta\left(\frac{1+t}{2}\right)^2=t.
 \tag{SF3}
\]
Thus, conditional on the full preceding increment/coin history and on \(D_{i-1}=1\), the next opening probability is \(t\); opening also forces \(D_i=1\). These statements come from independent future increments, not from an independence assumption about the blue edges themselves.

## 3. The exact joint probabilities

A run of \(k\) prescribed consecutive open edges, \(1\le k\le3\), has probability \(t^k/2\). For the separated edges \(a,c\), opening \(a\) supplies \(D_1=1\); the unconditioned middle edge preserves disagreement with the probability in SF2; and the next blue opening has conditional probability \(t\). The middle coin is integrated out. Therefore
\[
 \begin{aligned}
 &\mathbb P(A=1)=\mathbb P(B=1)=\mathbb P(C=1)=t/2,\\
 &\mathbb P(A=B=1)=\mathbb P(B=C=1)=t^2/2,\\
 &\mathbb P(A=B=C=1)=t^3/2,\\
 &\mathbb P(A=C=1)
    =\frac t2\frac{1+t^2}{2}t
    =\frac{t^2(1+t^2)}4.
 \end{aligned}
 \tag{SF4}
\]
These are exact probabilities under SF1 and the original blue kernel for every positive finite coupling. No parameter sampling or enumeration of configurations is used.

Since \(\mathbb P(B=0)=(2-t)/2>0\), subtracting the appropriate joint probabilities in SF4 gives
\[
 \begin{aligned}
 \mathbb P(A=C=1\mid B=0)
 &=\frac{t^2(1-t)^2}{2(2-t)},\\
 \mathbb P(A=1\mid B=0)
 =\mathbb P(C=1\mid B=0)
 &=\frac{t(1-t)}{2-t},\\
 \operatorname{Cov}(A,C\mid B=0)
 &=-\frac{t^3(1-t)^2}{2(2-t)^2}<0.
 \end{aligned}
 \tag{SF5}
\]
For example, the unconditioned numerator of the first expression is
\(\mathbb P(A=C=1)-\mathbb P(A=B=C=1)=t^2(1-t)^2/4\). The covariance follows by subtracting the product of the next two conditional marginals. The unconditional pair covariance is instead \(\operatorname{Cov}(A,C)=t^4/4>0\); SF5 concerns the stated edge pin. No general conclusion about all unconditioned increasing-function covariances is drawn from these pair calculations.

## 4. Direct violation of the strong-FKG hypothesis

The exact strong-FKG condition in [Duminil-Copin–Ioffe–Velenik, (1.2)](https://www.ihes.fr/~duminil/publi/quantitative%20BK.pdf) requires a single-edge conditional opening probability to be nondecreasing when the configuration of every other edge increases coordinatewise. Here those other edges are exactly \(b,c\).

Put \(d(t)=t^2-2t+2=(1-t)^2+1>0\). SF4 and inclusion–exclusion give
\(\mathbb P(B=0,C=0)=d(t)/2\) and
\(\mathbb P(A=1,B=0,C=0)=t(1-t)(t^2-t+2)/4\).
They also give \(\mathbb P(B=0,C=1)=t(1-t)/2>0\). Consequently
\[
 \boxed{\begin{aligned}
 \mathbb P(A=1\mid B=0,C=1)
   &=\frac{t(1-t)}2,\\
 \mathbb P(A=1\mid B=0,C=0)
   &=\frac{t(1-t)(t^2-t+2)}{2d(t)},\\
 \mathbb P(A=1\mid B=0,C=0)
 -\mathbb P(A=1\mid B=0,C=1)
   &=\frac{t^2(1-t)}{2d(t)}>0.
 \end{aligned}}
 \tag{SF6}
\]
The larger outside configuration \((B,C)=(0,1)\) therefore has the strictly smaller conditional opening probability. This directly contradicts the strong-FKG condition, without relying on an unproved inheritance principle for conditional association.

All blue patterns have positive probability: choose the first replica identically plus and the second identically minus, an event of positive SF1 probability. Then every edge is eligible, and every coin pattern has positive probability because \(0<p_\beta<1\). Thus there is no zero-probability conditional event behind SF5–6. The finite-path obstruction is compatible with CN's stronger uniform all-rest finite-energy result. Finite energy controls positivity; it does not provide the conditional monotonicity tested in SF6.

## 5. Exact boundary of the counterexample

The result excludes a universal assertion that ordinary single-color blue marginals on all finite free induced cubic graphs have strong FKG. It applies at every finite \(\beta>0\), and in particular at the value \(\beta=\beta_c\) when used in the finite graph SF1. It does not identify that free-path law with the three-edge marginal, or with an edge-pinned conditional law, of the infinite critical model.

Closing exterior blue edges is not the same operation as deleting the original spin interactions. On any one boundary edge \(uv\), conditioning its blue indicator to be zero contributes, before integrating the endpoint spins, the factor
\[
 e^{\beta(\sigma_u\sigma_v+\sigma_u'\sigma_v')}
 \left[1-p_\beta\,
     \mathbf1_{\{q_u=q_v\ne0\}}\right].
 \tag{SF7}
\]
When each endpoint has agreeing replicas, the indicator vanishes automatically. The factor is \(e^{2\beta}\) if their common signs agree and \(e^{-2\beta}\) if their common signs disagree. It is therefore not the constant factor produced by deleting this edge's two spin couplings. Exterior integration can also retain interactions among the path vertices. No reduction of that infinite-law conditional distribution to SF1 is established here.

Membership-domain FKG concerns the variables \(D_i\) and pins of those membership variables. SF5–6 instead condition a blue edge, after integrating the spins and domain. These are distinct conditional distributions. The result does not invalidate a membership-domain association statement or the actual marginal finite-energy estimate. It supplies no decision on strong FKG for the infinite critical blue marginal; that question remains unresolved by this finite example.

The preceding BT logarithmic-tail proof already avoids strong FKG and stays unchanged. The added conclusion here is the explicit all-coupling finite free-path obstruction to a general strong-FKG shortcut. It supplies no new continuum construction or positive macroscopic response lower bound.

The [source ledger](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch26-blue-fkg-boundary-ledger.md) records complete canonical CN/CNR reading, the exact prior BT source boundary and this author's direct primary reading. No mathematical program, parameter scan, simulation or finite configuration enumeration was used. Root and this author are co-developers; a separate nonauthor full review must bind the frozen text before adoption. Only the assigned scratch directory was written, with no repository or Forum mutation.
