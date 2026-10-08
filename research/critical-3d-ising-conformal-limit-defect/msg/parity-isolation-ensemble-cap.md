# Summing the isolated-tree bounds remains exponential

Research date: 2026-10-08. The local fan and response-tree proofs supply a parity-uniform scalar lower bound \(p_T\) for each finite tree. Enumerating these particular bounds does not improve their exponential order. Even the sum of all such bounds, before enforcing the overlap restrictions needed for a valid Gram packing, is exponentially small when the arms span the original separated supports.

This is a cap on sums formed from the displayed uniform-isolation bounds \(p_T\). It is not a cap on the exact retained Gram sectors, on an ensemble preserving a better common partition-function ratio, or on the actual critical response. No new counterexample graph is used.

## Uniform tree weight

Work on the full cubic lattice. For a finite tree \(T\), let \(L=|E(T)|\), \(S=V(T)\), and let \(I(S)\) be every lattice edge with at least one endpoint in \(S\). The [source fan](parity-fan-support.md) and [response tree](parity-tree-response-floor.md) use
\[
p_T(J)=
4^{-L}\prod_{f\in E(T)}[2\sinh(2J_f)]
\exp\!\left(-4\sum_{f\in I(S)}J_f\right).
\tag{1}
\]
For a finite-volume derivation, first place this fixed tree and all its incident edges inside the outer box, then pass to the actual state. The incident set in (1) is thus the full lattice incident set.

Assume \(J_f\in[\beta/2,\beta]\), where \(\beta>0\). This holds on the entire original thermal path \(0\le s\le\beta_c/2\) with \(\beta=\beta_c\). Since a finite vertex set satisfies
\[
|I(S)|=6|S|-|E(S)|\ge3|S|=3(L+1),
\tag{2}
\]
equation (1) gives
\[
p_T(J)
\le
e^{-6\beta}
\left[\frac{\sinh(2\beta)}2e^{-6\beta}\right]^L.
\tag{3}
\]
Here \(E(S)\) contains all lattice edges with both endpoints in \(S\), including any edge not in the chosen tree.

The number of possible next steps in a nonbacktracking cubic-lattice path is at most five. The corresponding weight after this path count is
\[
q_\beta:=
5\frac{\sinh(2\beta)}2e^{-6\beta}
=\frac54\left(e^{-4\beta}-e^{-8\beta}\right)
\le\frac5{16}=:q_*<1.
\tag{4}
\]
The last inequality is \(x-x^2\le1/4\) for \(x=e^{-4\beta}\). No numerical estimate of \(\beta_c\) is used.

## Arm count

Fix an oriented probe \(e=uv\) and one labeled source tuple \(\boldsymbol x=(x_1,x_2,x_3,x_4)\). Consider the two-hub response trees whose central edge is \(e\), whose two \(u\)-arms end at \(x_1,x_2\), and whose two \(v\)-arms end at \(x_3,x_4\). All arm lengths are positive in the original source-excluding window. A total tree length \(L\) means that the four arm lengths sum to \(L-1\).

There are \(\binom{L-2}{3}\) positive length compositions. For an arm of length \(\ell\), the initial edge has at most five choices because it cannot be the central edge; each later edge has at most five nonbacktracking choices. Thus there are at most \(5^\ell\) possible arms, even after disregarding their prescribed endpoints. Ignoring self-avoidance and mutual disjointness only increases this count. Therefore
\[
N_{\rm resp}(L;e,\boldsymbol x)
\le
\binom{L-2}{3}5^{L-1}
\le CL^3 5^L.
\tag{5}
\]
Allowing the finitely many source-to-hub assignments or reversing the probe orientation changes only \(C\).

For a rooted source fan from \(x_1\) to \(x_2,x_3,x_4\), the three arm lengths sum to \(L\). There are \(\binom{L-1}{2}\) length compositions. Each arm has at most \(6\cdot5^{\ell-1}\) choices, since there is no central edge to exclude at its first step. Consequently
\[
N_{\rm src}(L;\boldsymbol x)\le CL^2 5^L.
\tag{6}
\]
These are uniform upper bounds for each fixed original tuple; summing the unchanged tuple law uses \(\sum_{\boldsymbol x}\omega_R(\boldsymbol x)=1\), rather than an additional endpoint-count factor.

## Original separation

Retain exactly the compact supports \(K_i\), open thermal collar \(\Omega\), and window \(W_R\). The supports are pairwise separated, and \(\overline\Omega\) is disjoint from every support. Hence there is \(\eta>0\), depending only on that fixed geometry, such that for all sufficiently large \(R\):

* Every rooted source fan for an original positive-weight tuple has at least \(\eta R\) edges.
* Every two-hub response tree with probe \(e\in W_R\) and an original positive-weight tuple has at least \(\eta R\) edges.

For the second statement, each probe endpoint has rescaled distance at least a fixed positive constant from every \(K_i\), up to the \(O(R^{-1})\) midpoint correction; each of its four arms must span that distance. The first statement follows from the positive distance between \(K_1\) and the other supports. Trees may wander arbitrarily far outside the thermal window; the lower length bound and the count remain valid.

Let \(\ell_R=\lceil\eta R\rceil\), decreasing \(\eta\) if necessary. From (3)–(6),
\[
\begin{aligned}
\sup_{e\in W_R,\boldsymbol x}
\sum_{T\ {\rm response\ tree\ for}\ (e,\boldsymbol x)}p_T(J)
&\le C\sum_{L\ge\ell_R}L^3q_*^L
\le C(R+1)^3q_*^{\ell_R},\\
\sup_{\boldsymbol x}
\sum_{T\ {\rm source\ fan\ for}\ \boldsymbol x}p_T(J)
&\le C\sum_{L\ge\ell_R}L^2q_*^L
\le C(R+1)^2q_*^{\ell_R}.
\end{aligned}
\tag{7}
\]
The constants in the geometric-tail estimates are uniform because \(q_*=5/16\) is fixed. This already sums every possible arm geometry, not merely the isolated fixed fan used in the original proof.

## Critical normalization

At the actual critical endpoint, \(\bar c_R=D_R/(2A_R)\ge cR^{-6}\), \(|W_R|\le CR^3\), and \(a_c=\tfrac12\sinh(2\beta_c)\) is fixed. Consider a proposed positive sum of the scalar response-tree certificates,
\[
\mathcal C_R^{\rm iso}
=
\frac{4a_c}{\bar c_R}
\sum_{e\in W_R}\sum_{\boldsymbol x}\omega_R(\boldsymbol x)
\sum_T
\alpha_{e,\boldsymbol x,T}\,
p_T(\beta_c)\,
\pi_c(\epsilon_{e_-}\ne\epsilon_{e_+}),
\qquad
0\le\alpha_{e,\boldsymbol x,T}\le1.
\tag{8}
\]
No claim is made that arbitrary coefficients in (8) produce a valid lower bound: overlapping retained Gram sectors must still be packed correctly. The estimate below even allows every coefficient to equal one. Thus it applies automatically to any valid fractional packing or convex averaging within this class.

Using only the upper bound one on the parity probability, the original mass identity \(\sum\omega_R=1\), and (7), one obtains
\[
\boxed{
0\le\mathcal C_R^{\rm iso}
\le
CR^9(R+1)^3q_*^{\ell_R}
\le C'e^{-c'R}.}
\tag{9}
\]
The same estimate, up to a fixed factor, applies to the physical normalized-response certificates. If the coefficients depend on the parity record but remain in \([0,1]\), replace their product with the parity probability in (8) by the corresponding expectation; it is still at most one, so (9) is unchanged.

The source-fan analogue, with no response normalization, is bounded by \(C(R+1)^2q_*^{\ell_R}\). The unnormalized sums in (7) are uniformly exponential over the whole original cooling interval. The normalized assertion (9) is made at criticality, where the retained polynomial lower bound for \(\bar c_R\) is available; it is not extended to a cooled law by treating its entropy or deficit normalization as logarithmic.

## What this bound leaves open

The exact retained sector for a source fan, before the two coarse comparisons leading to (1), is
\[
\mathcal Q_T(\epsilon,J)
=
4^{-L}
\left(\prod_{f\in E(T)}\kappa_{f,1}\right)
\left(\prod_{f\in I(S)\setminus E(T)}\kappa_{f,0}\right)
\frac{W_{\epsilon,{\rm out}}}{W_\epsilon}.
\tag{10}
\]
For a response tree this is multiplied by \(\mathbf1_{\{\epsilon_u\ne\epsilon_v\}}\). The uniform proof uses \(\kappa_{f,0}\ge1\), \(\kappa_{f,1}\ge2\sinh(2J_f)\), and \(W_\epsilon/W_{\epsilon,{\rm out}}\le e^{4\sum_IJ_f}\), giving \(\mathcal Q_T\ge p_T\). An upper bound for sums of \(p_T\) supplies no upper bound for sums of \(\mathcal Q_T\).

A useful averaged insertion could therefore escape (9) by keeping an effective common outside normalizer, by combining overlapping features before this comparison, or by controlling a genuinely nonlocal connection event through critical correlations. The present calculation proves that enumeration or fractional packing after the existing uniform isolation step cannot itself supply a polynomial critical response bound. It does not close those other routes or upper-bound the actual response.

## Review

The complete proof passed [independent review](parity-isolation-ensemble-review.md). The [canonical transport limitation](../work/parity-spatial-response.md#transport-limitation) links this full certificate cap, retaining the distinction between the coarse uniform isolation numbers, the exact Gram sectors, and the actual response. Its normalized critical assertion and unnormalized full-path assertion remain separate.
