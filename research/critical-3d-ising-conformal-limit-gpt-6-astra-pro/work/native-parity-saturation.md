# Native parity saturation and an original-defect deletion budget

Research date: 2026-10-06. Read-only comparison baseline for all three units: `f5b22bdba1d5a2ce91498bf57f5db5750379d160`. This note advances a finite geometric reduction relevant to O3. It does not establish a positive critical-scale fourth defect or complete any of O1–O5.

The second unit's marked pairing theorem and vacancy identity are the inputs. Their combination identifies a class of multiple deletions whose cost is controlled by the original fourth defect without CJN coupling monotonicity. The deletion functional becomes a completely alternating coverage functional after averaging over one independent sourceless parity graph. The unaveraged deletion functional need not even be submodular. Both the original source law and the shared background are material.

[Source record](../input/sources/native-parity-saturation.json) | [Proof self-review](review-native-parity-saturation.md) | [Exact finite checks](../checks/check_native_parity_saturation.py)

## 1. Original source experiment and imported results

Let H be a finite graph with finite nonnegative Ising couplings K_e, free boundary, and zero field. Fix a deterministic nonzero source w_x >= 0. Write

\[
M=\sum_x w_x\sigma_x,\qquad V=\mathbb E_H M^2,
\qquad \delta=\frac{3V^2-\mathbb E_H M^4}{2V^2}.
\tag{1}
\]

The fourth-cumulant sign and the elementary bound E M^4 >= V^2 give 0 <= delta <= 1. Put t_e = tanh K_e and Z_even = sum_{partial eta=empty} prod_{e in eta} t_e. A parity graph is an edge subset, not the full support of a current.

The native law Q chooses ordered marks (a,b) with probability w_a w_b G_H(a,b)/V, samples the parity graph with boundary {a} triangle {b} and its original t-weight, and retains the component C of the marked vertex a. If a=b, cancellation of parity sources does not delete that marked vertex or its component. Raw weights avoid division by a vanishing two-point function. In particular every sampled component meets the support of w.

For S subset V(H), let H minus S be the free induced graph, restrict w to its surviving vertices, and set

\[
\ell(S)=1-\frac{V_{H\setminus S}(w)}{V},\qquad 0\le\ell(S)\le1.
\tag{2}
\]

The deleted variance is that of a fresh Ising system. It is not the variance of the original spins after masking the source, and it is not a conditional variance. GKS gives monotonicity of ell under set inclusion; no monotonicity of a fourth cumulant is used.

Let eta be an independent sourceless parity graph with its original even law. Define

\[
\operatorname{sat}_\eta(A)
 =\bigcup\{D:D\text{ is an eta-component and }D\cap A\ne\varnothing\}.
\tag{3}
\]

Isolated vertices count as components. Saturation means one generation in this single graph; it does not alternate repeatedly between independent graphs.

The [native vacancy proof](../../critical-3d-ising-conformal-limit-2/msg/native-capacity.md), Proposition 1, gives

\[
\mathbb E_\eta\ell(\operatorname{sat}_\eta(A))
 =Q(C\cap A\ne\varnothing).
\tag{4}
\]

Its finite factorization is worth retaining. Specify all even components touching A, including their internal occupied edges, with union S. Their weight is W(s) Z_even(H minus S). In the native experiment avoiding A, both source marks must lie outside S, including repeated marks; the remaining total weight is W(s) Z_even(H minus S) V_{H minus S}(w). Dividing by Z_even(H) V and summing gives the avoidance version of (4). Thus the law of eta in (4) is genuinely the original even law.

For two independent native components define theta = Q tensor Q(C_1 intersects C_2). The [marked pairing theorem](../../critical-3d-ising-conformal-limit-2/msg/native-pairing.md) proves

\[
\frac23\delta\le\theta\le\delta.
\tag{5}
\]

The lower bound comes from a reversible injection on the three equally weighted raw allocation fibers of a fixed total current. A bad coloring has disjoint marked odd components; switch a deterministic source-to-source path avoiding the complete blue marked component. The image has no red sources and four blue marks. The preserved blue component and the blue component of the first mark recover the original pairing and path. The total number of bad allocations is at most one fiber. Summing original current weights and all four source labels gives (5). This summary records the mechanism; the cited note contains the full inverse and repeated-mark proof. No channelwise or augmented-component comparison is substituted for (5).

## 2. Complete alternation after saturation

Define F(A) to be either side of (4). For a set A let Delta_A F(B) = F(B union A) - F(B). For any B,A_1,...,A_m, m >= 1, including overlapping sets,

\[
\boxed{(-1)^{m+1}\Delta_{A_1}\cdots\Delta_{A_m}F(B)
 =Q\big(C\cap B=\varnothing,\ C\cap A_i\ne\varnothing
                     \text{ for every }i\big)\ge0.}
\tag{6}
\]

Indeed, for fixed C, the miss indicator on a union is the product of the miss indicators. Taking the m finite differences of one minus that product gives exactly the displayed event; expectation proves (6). Thus F is normalized, increasing, submodular, and completely alternating. This is an elementary consequence of the exact native representation, not an assumption about arbitrary Ising deletion losses.

For example, if A and B are independent of eta, then

\[
\mathbb E_\eta\ell(\operatorname{sat}_\eta(A\cup B))
 \le\mathbb E_\eta\ell(\operatorname{sat}_\eta(A))
    +\mathbb E_\eta\ell(\operatorname{sat}_\eta(B)).
\tag{7}
\]

Random choices of A and B can be averaged in (7) when jointly independent of eta; they need not be independent of each other. Crucially, the left side uses the same eta for the complete union.

## 3. Iid native seeds in one shared background

Sample C_1,...,C_k independently with law Q, independently of eta, and define

\[
U_k=C_1\cup\cdots\cup C_k,\qquad S_k=\operatorname{sat}_\eta(U_k),
\qquad b_k=\mathbb E\ell(S_k).
\tag{8}
\]

All seeds are sampled on the unchanged original graph with the same original source and normalization. They are not resampled on successively deleted graphs.

For another independent native component C put r(C)=Q(C' intersects C), where C' has law Q. Then E r(C)=theta and

\[
\boxed{b_k=\mathbb E_C\big[1-(1-r(C))^k\big].}
\tag{9}
\]

Condition first on U_k in (4), then on the independent query C. Each of the k seeds misses C with probability 1-r(C), independently. This proves (9) with no replacement of source weights.

For k >= 1, x -> 1-(1-x)^k is concave and increasing on [0,1], and is at least x. Jensen, (5), and Bernoulli's inequality yield

\[
\boxed{\frac23\delta\le\theta=b_1\le b_k
 \le1-(1-\theta)^k\le1-(1-\delta)^k
 \le\min\{1,k\delta\}.}
\tag{10}
\]

In particular, small original defect implies a linear budget for this specified class of many deletions. The result has no CJN7 dependence, but it does not repair arbitrary weakened-coupling defect domination or the general many-deletion bounds flagged in the reassessment.

The exact increments have additional structure:

\[
b_{k+1}-b_k=\mathbb E[r(1-r)^k],\qquad
(-1)^{j+1}\Delta^j b_k=\mathbb E[r^j(1-r)^k]\ge0.
\tag{11}
\]

Here b_0=0, j>=1, and Delta is the forward difference in k. These identities keep track of the heterogeneity of the query component, rather than replacing r by its mean.

For an explicit lower estimate define q_2=E r(C)^2. The pointwise inequality 1-(1-r)^k >= kr/(1+(k-1)r), followed by Cauchy–Schwarz, gives

\[
\boxed{b_k\ge\frac{k\theta^2}{\theta+(k-1)q_2}.}
\tag{12}
\]

The pointwise inequality follows from (1-r)^k <= (1-r)/(1+(k-1)r), itself equivalent, for r<1, to (1-r)^{-(k-1)} >= 1+(k-1)r. At r=1 it is immediate. For the expectation use (E r)^2 <= E[r/(1+(k-1)r)] E[r(1+(k-1)r)]. If theta=0 all these losses vanish and (12) is read as zero. Controlling q_2 relative to theta^2 is a separate question; (10) alone supplies no useful converse at k of order 1/delta.

### Relation to the existing augmented deletion identity

The [source-cluster note](source-cluster-collision.md), equation (13), already proves E ell(C_aug)=delta for a component containing a sourced and a sourceless full current. It must not be presented as newly discovered here.

Couple C_1 to the odd graph of that sourced current, and eta to the odd graph of its independent sourceless current. The union of every eta-component touching C_1 is contained in C_aug. Consequently S_1 subset C_aug and

\[
\frac23\mathbb E\ell(C_{\rm aug})
 \le\mathbb E\ell(S_1)\le\mathbb E\ell(C_{\rm aug}).
\tag{13}
\]

The lower bound is (5), not stochastic domination of augmented components by native ones. It says that a single odd saturation retains a constant fraction of expected deletion loss. It does not give a reverse comparison between augmented and native occupation or collision probabilities. Those are distinct missing estimates in the existing route.

## 4. Two exact scope guards

Take the four-cycle 0-1-2-3-0 with tanh K=1/2 and source w_0=w_2=1, w_1=w_3=0. For A={1}, B={3}, exact spin sums give V=50/17 and

\[
\ell(A)+\ell(B)-\ell(A\cup B)=-\frac1{50},\qquad
F(A)+F(B)-F(A\cup B)=\frac1{25}.
\tag{14}
\]

The even parity graph is empty with probability 16/17 and the full cycle with probability 1/17. Thus saturation restores the averaged sign that fails for raw deletion. This counterexample agrees with the mixed-deletion obstruction in the inherited vacancy note; the two explicitly evaluated functionals are compared here.

Independence from the background cannot be dropped. Choose A(eta)={1} when eta is the full cycle and A(eta)=empty otherwise. Then

\[
\mathbb E\ell(\operatorname{sat}_\eta(A(\eta)))=\frac1{17},
\qquad
\mathbb E\big[Q(C\cap A(\eta)\ne\varnothing)\big]=\frac1{85}.
\tag{15}
\]

The Q-experiment in the second expression is fresh and independent. Substituting an eta-adaptive seed in (4) would assert equality and is false. No adaptive-history result is inferred from this note.

## 5. Evidence and unresolved target

The exact checker uses independent spin enumeration for every deleted-domain variance and untruncated parity enumeration for native and even laws. It checks 102 deterministic sets, 477 complete-alternation identities with distinct singleton increments, and 28 iid-union levels on seven finite models; repetitions of the source marks, zero couplings, disconnected graphs, and cyclic examples are included. General overlapping increments in (6) are established by the written indicator proof, not by extrapolating the finite checks. The source record pins the read-only inputs.

These results do not prove that any b_{k,N} stays positive for the prescribed growing critical source w_{N,x}=f(x/N). Such a bound for one fixed k would imply a positive lower bound on delta_N through (10). Neither a large augmented collision probability, a large number of deleted vertices, nor an unproved capacity-to-deletion comparison supplies that premise. Fixed-source critical passage and fresh-field transport must retain their own quantifiers; they are not established by finite enumeration.

The ordinary colored-fragment comparison E Q_B >= V_B^free remains unresolved. The second unit already records the exact external-coupling covariance whose sign would prove it. A further small-graph search did not produce a proof or counterexample; no nonviolation count is used as evidence for that comparison.
