# Frozen-parity sprinkling: a positive response for the physical defect

Research date: 2026-10-04. Baseline: `4762072426dc8b56d4044a2166da812ff9f02d77`. This is the companion to `even-bridge-contact.md`. It realizes the native contact identity as a Bernoulli connection derivative. The interpolation changes only the even decorations while FREEZING the original endpoint/parity law. Except at its physical endpoint, it is not claimed to be an Ising model at another temperature.

## 1. Exact separation of parity and support

Write t_e=tanh K_e. Conditional on the parity set xi={e:n_e odd} of a single current with sources A, its edge counts are independent with their prescribed parity. Summing counts gives

\[
 P(\xi)=\frac{\prod_{e\in\xi}t_e}{Z_{HT}(A)},\qquad\partial\xi=A,
 \quad Z_{HT}(A)=\sum_{\partial\xi=A}\prod_{e\in\xi}t_e.
 \tag{1}
\]

Every odd edge is occupied. On an even edge the probability of count zero is sech K_e. This is the standard support/parity decomposition; see Marcin Lis, *The Planar Ising Model and Total Positivity*, J. Stat. Phys. 166 (2017), Section 3, Lemma 3.1, DOI 10.1007/s10955-016-1690-x. That section explicitly allows arbitrary finite graphs; none of its later planar positivity conclusions is used here. Its proof is the direct sums of sinh and cosh, repeated above to fix conventions.

In the physical two-current experiment P_w of the companion, first draw the two ordered source pairs and their two parity sets xi_1,xi_2 according to their ORIGINAL K law. Conditional on this complete base information, put Omega_0=xi_1 union xi_2. Edges outside Omega_0 are absent from both supports exactly with probability sech^2 K_e. Therefore the total occupied support is

\[
 \boxed{\Omega=\Omega_0\cup\omega,\qquad
 P(\omega_e=1)=t_e^2\quad(e\notin\Omega_0),}
 \tag{2}
\]

with independent omega_e conditional on the base. All parity loops are retained, not just a chosen source path. Each original source pair is already connected by its own parity subgraph (or is a repeated marked vertex). This fact identifies the correct pivotal edges below.

For transparency, the joint weight of one source pair and one parity set is

\[
 {w_xw_y\over V Z_{HT}(\varnothing)}\prod_{e\in\xi}t_e\,
 1_{\partial\xi=x\triangle y}.
 \tag{3}
\]

The endpoint correlation G_xy in its sampling probability has canceled the parity partition denominator. Repeated endpoints retain their root label. Formula (3) is also how the independent exact checker organizes its first construction.

## 2. The positive connection response

Keep the base law (3) fixed, but change the conditional decoration probabilities in (2) to lambda t_e^2, for 0<=lambda<=1. Let

\[
 \Theta_H(\lambda)=P(x\leftrightarrow z\text{ in }\Omega_0\cup\omega_\lambda).
 \tag{4}
\]

It is a polynomial in lambda on each finite graph, is nondecreasing, and satisfies

\[
 \boxed{0\le\Theta_H(0)\le\Theta_H(\lambda)\le\Theta_H(1)=\delta.}
 \tag{5}
\]

No Gaussian or spatial assumption enters. The physical endpoint follows from (2) and the fourth-Ursell switching identity. The initial value records connection already present in the union of the two parity subgraphs.

Let B_sep(lambda) count OPEN decoration edges whose removal disconnects the two marked source pairs while leaving each pair together. They are bridges of the occupied support in the sense specified in the companion. They are not every graph bridge, and not pivotal edges for splitting an individual original pair.

Condition on the base and on every decoration except e. The difference of the increasing connection indicator between e open and e closed is its zero/one pivotal indicator. Differentiating the finite product measure, then averaging the frozen base, gives

\[
 \Theta_H'(\lambda)=\sum_e t_e^2 E[1_{e\notin\Omega_0}1_{e\text{ pivotal}}]\ge0.
 \tag{6}
\]

The pivotal indicator is independent of e's status conditional on the other data. Its OPEN occurrence has probability lambda t_e^2 times that indicator. Every source pair remains connected in Omega_0, so open pivotal edges are exactly the pair-separating bridges. Thus

\[
 \boxed{E B_{sep}(\lambda)=\lambda\Theta_H'(\lambda),\qquad0<\lambda\le1.}
 \tag{7}
\]

This is the finite Russo differentiation argument, proved directly without an infinite-volume differentiation exchange. Integrating gives a nonnegative response formula

\[
 \boxed{\delta=\Theta_H(0)+\int_0^1\frac{E B_{sep}(\lambda)}\lambda\,d\lambda.}
 \tag{8}
\]

At zero the integrand has the finite limiting value Theta_H'(0), since Theta_H is a polynomial. In particular a uniform positive lower bound on the integral over any fixed [lambda_0,1], lambda_0>0, would give a positive physical defect. Neither such a bound nor a positive parity-core meeting lower bound is proved in this batch.

At lambda=1 a CLOSED pivotal e joins the two separate physical source components. Its probability is integral A_e dnu_H. Open/closed odds are t_e^2/(1-t_e^2)=sinh^2 K_e, recovering the bridge-contact identity through an independent conditional calculation. Combining (7) with the companion's actual deleted-potential formula gives

\[
 \boxed{\Theta_H'(1)
 ={1\over V}E_{q_H}\sum_{\{i,j\}\in E}\sinh^2K_{ij}
 [1_{i\in S}(F_j^S)^2+1_{j\in S}(F_i^S)^2].}
 \tag{9}
\]

Thus the derivative can be calculated without sampling connected physical configurations, by sampling the existing source law and recomputing a positive boundary-energy quantity in its induced complement. This is an identity, not a polynomial-time algorithm for large critical boxes.

## 3. Three guards against shortcut lower bounds

### 3.1 This is not thermal differentiation

For a single edge with t=tanh K=1/2 and source M=sigma_0+sigma_1, direct enumeration gives

\[
 \Theta_H(\lambda)=7/9+\lambda/18,\quad
 \delta=5/6,\quad\Theta_H'(1)=1/18.
\]

In contrast the actual normalized fourth defect along a coupling change is delta(K)=(1+3t)/(2(1+t)), with partial_K delta=1/3 at t=1/2. The endpoint/parity law, its normalizer and the original source variance all change under thermal differentiation. They were intentionally fixed in (4). CJN's raw zero-field Ursell monotonicity does not identify these two derivatives.

### 3.2 Monotonicity does not supply universal curvature

For the path 0-1-2 with tanh couplings (1/2,1/3) and source weights (1,0,2),

\[
 \Theta_H(\lambda)=217/289+(2/289)\lambda^2,
 \qquad \Theta_H''(1)=4/289>0.
\]

For the triangle with tanh couplings K_01:1/3, K_12:1/2, K_02:1/4 and source weights (1,2,1),

\[
 \Theta_H(\lambda)=4699/6075+(862/18225)\lambda
                  +(8/18225)\lambda^2-\lambda^3/4050,
\]

so Theta_H''(1)=-11/18225<0. These are complete nonnegative-source mixtures, not arbitrarily conditioned parity examples. Thus neither convexity nor concavity is universal, and the endpoint derivative alone cannot be integrated using either presumed curvature sign. Both finite polynomials are checked by two separately organized current constructions.

### 3.3 Pivotal multiplicity is not endpoint-uniform

On a path of L edges, all tanh K=t in (0,1), FIX the repeated source pairs at (x,x) and (y,y), with x,y the opposite endpoints. Both currents are sourceless. A tree has no nonempty even parity subgraph, so the frozen base is empty and

\[
 \Theta_{x,x;y,y}(\lambda)=(\lambda t^2)^L,
 \qquad E[B_{sep}\mid x\leftrightarrow y]=L.
\]

This has degree two and one fixed finite coupling for every L. It excludes a constant bound on the conditional bridge count uniform over all fixed endpoint choices. It does NOT disprove a bound after the specific four-endpoint nonnegative-source averaging in (2) of the companion. That averaging also includes other repeated-label choices; they cannot be suppressed when interpreting a spin fourth cumulant.

## 4. Relation to the remaining critical task

The pair-packing work supplied weak occupation refresh and positive smoothed contact in a hypothetical Gaussian branch. Here the native adjacency instead enters an exact PHYSICAL identity, with a bridge multiplicity that has not been bounded. The available routes are now explicit: obtain a positive native adjacency estimate together with bounded source-averaged bridge multiplicity, or obtain a positive integral in (8). A contact estimate only at a fixed macroscopic smoothing radius does not provide either one.

All formulas are finite and permit nonuniform couplings, hidden source sites, loops and repeated source labels. Applying them in critical outer free boxes involves no replacement of those boxes by observation-sized free models. No limit, critical exponent, Gaussian candidate or CFT assumption was used to establish them. They do not establish a critical positive-defect lower bound, pure-power normalization, full-limit uniqueness or special conformal covariance.

## Evidence

The standalone checker retains exact rational source weights. Spin enumeration on all induced graphs determines the component factors by a finite subset convolution. Separate parity graphs plus Bernoulli decorations produce the whole response polynomial. A third total-2K-current enumeration sums every edge multiplicity into zero, positive-even and odd classes, and independently reconstructs native disconnected source components and qualifying bridges. Exact polynomial differentiation is compared with direct pivotal counting at three strengths; the integral and finite guards are checked algebraically. No stochastic simulation, current-count cutoff, Gaussian quadrature or rounded spectral acceptance is used. General conclusions rest on the proofs above and the identified primary current input; the tests are regressions, not an all-size certification or independent-agent review.
