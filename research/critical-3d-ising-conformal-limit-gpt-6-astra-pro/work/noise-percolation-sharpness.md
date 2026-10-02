# Sharpness, a square obstruction, and the cost of cycle conditioning

Written 2026-10-03. This note audits the scope of the [cycle-syndrome comparison](cycle-syndrome-information-comparison.md). It gives exact obstructions to three proposed simplifications. None is a counterexample to the critical-lattice target or to the desired weighted general-tree information inequality.

## 1. Exact two-pin comparison on a tree

Fix two selected vertices u,v of a finite tree, set g=G(u,v), and let U=X_u X_v. The channel description allows an arbitrary first-spin law, while equations (1)-(2) below use matched Ising replicas; the second replica is the zero-field tree noise. Its endpoint product has mean g and its remaining global sign is independent and fair. Thus the only informative overlap datum is U U', with U' independent of (X,H) and E U'=g.

When the two replicas use the same Ising law, E U=g. Binary regression gives

\[
J_{\{u,v\}}(H)=\frac{g^2\operatorname{Cov}(H,U)^2}{1-g^4}.
\tag{1}
\]

In the squared-bond experiment the pins are connected with probability g^2. When connected their relative first-spin product U is known; otherwise neither component has two pins. Hence

\[
K_{\{u,v\}}(H)=\frac{g^2\operatorname{Cov}(H,U)^2}{1-g^2}
=(1+g^2)J_{\{u,v\}}(H).
\tag{2}
\]

For g=0 both values vanish; finite couplings between distinct vertices give g<1. On two-pin experiments the new tree comparison loses a factor of at most two, independently of depth and of the position of the source. Formula (1) uses the matched first-spin mean E U=g; it is not asserted unchanged for an arbitrary first prior.

## 2. Squared edge-opening probabilities are depth-uniformly optimal

Take a homogeneous path of length L, with edge tanh coupling t in (0,1), source M=X_0+X_L, target H=M^2, and only the two endpoints observed. Then g=t^L and

\[
\operatorname{Var}(H)=4(1-g^2),\qquad
J=\frac{4g^2(1-g^2)}{1+g^2}.
\tag{3}
\]

Suppose the coefficient-one comparison were to use independent edge opening p(t) instead of t^2. Its right side would be 4 p(t)^L(1-g^2). Therefore validity for every L requires

\[
p(t)^L\ge\frac{t^{2L}}{1+t^{2L}},\qquad
p(t)\ge\frac{t^2}{(1+t^{2L})^{1/L}}.
\tag{4}
\]

Sending L to infinity proves p(t)>=t^2. The squared choice is optimal among such independent, homogeneous, coefficient-one comparisons, even for matched Ising replicas and nonnegative two-site sources. In fact any prefactor bounded independently of L gives the same necessary asymptotic threshold.

Full observation of every vertex is different. Each first edge sign is then observed through an independent noisy product, whose explained fraction in the matched model is t^2/(1+t^2). Substituting that smaller number into a partial-vertex comparison fails: already on a path of length two with t=1/2, the true information is 15/68, while the endpoint-only percolation expression at p=1/5 is 3/20. Coarse-graining the observed edge products into endpoint products does not preserve that stronger coordinatewise comparison.

## 3. A finite nearest-neighbor square disproves the uncorrected cycle extension

Let G be a cycle of length m, all edges have tanh coupling t, and choose adjacent vertices 0,1. Set M=X_0+X_1 and observe only their overlaps. The elementary high-temperature expansion gives

\[
g=G(0,1)=\frac{t+t^{m-1}}{1+t^m}.
\tag{5}
\]

The overlap information is again (3). Independent squared bonds connect the selected neighbors either by their direct edge, or by the complementary path when the direct edge is absent. Thus the naive coefficient-one expression is

\[
K=4(1-g^2)\left[t^2+(1-t^2)t^{2(m-1)}\right].
\tag{6}
\]

For a square and t=1/3, exact arithmetic gives

\[
g=\frac{15}{41},\qquad
J=\frac{655200}{1601993},\qquad
K=\frac{4292288}{11029041},
\]

\[
\boxed{J-K=\frac{208216736}{10510676073}>0.}
\tag{7}
\]

This square is the induced graph on (0,0,0), (1,0,0), (1,1,0), (0,1,0) in the cubic lattice, with free boundary. The coupling here is the illustrative finite value arctanh(1/3), not the critical inverse temperature of the infinite Z^3 model.

The failure is not isolated. Writing b=t^2, the difference between the required connection fraction g^2/(1+g^2) and the squared-bond connection probability on a square is

\[
\frac{b^2\left(1-4b-b^2-4b^3+3b^4+b^6\right)}
{1+b+4b^2+b^3+b^4}.
\tag{8}
\]

For 0<b<=1/9, the numerator polynomial in parentheses is at least 1-4/9-1/81-4/729=392/729>0. Thus the uncorrected comparison fails for every 0<t<=1/3 on this fixed nearest-neighbor square.

The corrected theorem pays p_plus=(1+t^4)/2. At t=1/3 this is 41/81, so its valid upper bound is K/p_plus=4292288/5582601. For a smaller algebraic diagnostic, a triangle at t=1/2 gives J=80/117, K=95/144, and J-K=5/208. The square is the relevant bipartite, nearest-neighbor obstruction; the triangle is only an additional check.

## 4. The conditioning cost grows exponentially on cubic boxes

The factor 1/p_plus has an exact limitation. In the free cubic box {0,...,L-1}^3 with homogeneous t in (0,1), choose all horizontal 2-by-2 vertex squares at even lower-left x,y coordinates, separately in each z plane. There are

\[
m_L=L\lfloor L/2\rfloor^2
\tag{9}
\]

edge-disjoint plaquettes. Their products of the independent edge-noise signs are independent, each with probability (1+t^4)/2 of equaling +1. The all-positive fundamental syndrome event implies a positive product around every cycle, hence around all these plaquettes. Consequently

\[
\boxed{p_+\le\left(\frac{1+t^4}{2}\right)^{m_L},\qquad
\frac{2^r}{Z_{\rm HT}}\ge\left(\frac{2}{1+t^4}\right)^{m_L}.}
\tag{10}
\]

At any fixed t<1 this particular worst-sector conditioning cost is at least exponential in volume. This does not refute a more localized or averaged loop estimate. It shows why the scalar inequality p_plus J <= A, by itself, cannot be treated as a volume-independent bridge from trees to critical cubic boxes. An improved loop-sensitive comparison must retain information about the target, rather than bound every positive syndrome sector solely by its probability.

## 5. Independent parity groups can cooperate strongly

Even on a tree, the random-partition functional K must not be replaced by the sum of the separate groups' exact information. Consider the path 0-1-2-3 with tanh couplings epsilon, r, epsilon, where 0<epsilon,r<1. Put M=X_0+X_3 and suppose the retained bond set is B={01,23}, with all vertices selected. The two informative groups reveal the independent first-edge signs eta_1=X_0 X_1 and eta_3=X_2 X_3. The middle edge remains unobserved and has mean r. Therefore

\[
\mathbb E[M^2\mid\eta_1,\eta_3]=2+2r\eta_1\eta_3,
\]

\[
I_{\rm joint}=4r^2(1-\epsilon^4),\qquad
I_{\rm left}+I_{\rm right}=8r^2\epsilon^2(1-\epsilon^2),
\]

\[
\boxed{\frac{I_{\rm joint}}{I_{\rm left}+I_{\rm right}}
=\frac{1+\epsilon^2}{2\epsilon^2}\longrightarrow\infty.}
\tag{11}
\]

At epsilon=1/10 and r=1/2 the values are 9999/10000 and 99/5000, with ratio 101/2. Independence of the parity groups as random variables does not imply additivity for a target containing their product.

This example also rules out a deterministic, per-partition charge by a constant times the sum of F_u^2 F_v^2 over pin pairs in the same B-component. Here F_0=F_3=1+r epsilon^2 and F_1=F_2=epsilon(1+r), so that sum is

\[
2(1+r\epsilon^2)^2\epsilon^2(1+r)^2,
\tag{12}
\]

which vanishes while I_joint stays positive. The corresponding bond pattern has probability epsilon^4(1-r^2) in the actual squared-bond experiment. Its rarity must be retained in an averaged estimate. Equations (11)-(12) do not disprove the desired bound on the fully averaged K or on the original overlap information.

## 6. Resulting research obligation and checks

The positive advance is an all-tree, arbitrary-source comparison and a precisely repaired finite-cycle version. Two shortcuts are now rigorously excluded: dropping the cycle-sector cost, and bounding each parity group separately before averaging. The next possible estimate must keep multi-group source terms together with their bond probabilities, while the cubic-lattice version needs a source-sensitive treatment of cycle conditioning. No such uniform weighted estimate is established here.

The [exact obstruction checker](../checks/check_noise_percolation_obstructions.py) verifies these formulas against direct spin enumeration on the displayed finite graphs, checks the two-pin factor on trees with additional source-bearing branches, and checks the rational square identity and path thresholds over finite parameter grids. Its [report](../output/noise-percolation-obstruction-checks.json) hashes both the script and the independently enumerating helper. The limiting and all-size conclusions follow from (4), (8), (10), and (11), not from finite tests. This is self-reviewed work without independent-agent or proof-assistant certification.
