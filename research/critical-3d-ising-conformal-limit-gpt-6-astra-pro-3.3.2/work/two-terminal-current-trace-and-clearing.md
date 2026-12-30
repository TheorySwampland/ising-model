# Two-terminal reduction and passive decorations for finite current clearing

Research date: 2026-10-08. Unit Ising 3.3.2. New author manuscript by branch_energy_audit, developed from a full reading of the published Ising 3.3.3 KH calculation. Root supplied a substantive clarification of the reachable-domain classification after a complete component is deleted, suggested stating the full finite-history intertwining, and emphasized the limits concerning individual-color odd connectivity and parallel-edge counts. Those inputs are incorporated below. This is an author contribution, not its own independent review. At the author freeze no complete nonauthor review had yet occurred; the subsequent full raw review was separately frozen by frontier_intake. See the [complete non-author review and final binding](review-two-terminal-current-trace-and-clearing.md) and [batch47 source index](../input/batch47-source-index.json). All statements are finite-volume. No remote write, numerical search or checker replay was performed to produce this manuscript.

## 1. Original finite law and statements

Let H be a finite loopless multigraph, with finite nonnegative edge couplings, free boundary and zero external field. Keeping parallel edges separate is convenient and does not change the usual simple-graph setting. For each induced vertex domain A, use its actual induced interactions and the original factorial current weights
\[
 w_A(n)=\prod_{e\in E(A)}\frac{J_e^{n_e}}{n_e!},\qquad
 Z_0(A)=\sum_{\partial n=\varnothing}w_A(n),\qquad
 \Xi(A)=Z_0(A)^2.
 \tag{TR1}
\]
The two currents sampled under P_A^{00} are independent sourceless integer currents. Their components are the complete positive-union components, including isolated physical vertices. They are not components of a single current's odd edges. All sums below include every integer count, without a cutoff.

Fix f>=0 and restrict the same coefficients to every descendant. Write
\[
 V_A(f)=E_A\left(\sum_{x\in A}f_x\sigma_x\right)^2,\quad
 \Gamma_z^A(f)=E_A^{00}\left[(V_A(f)-V_{A\setminus C_z}(f))^2\right],
\]
\[
 \Psi_A(f)=\sum_{z\in A}f_z\Gamma_z^A(f),\qquad
 B_f(A)=\sum_{z\in A}f_z
 \left(\Psi_A(f)-E_A^{00}\Psi_{A\setminus C_z}(f)\right).
 \tag{TR2}
\]
The square in Gamma is inside the expectation. Fresh descendant currents are those of the original free law on that actual induced graph. No domain monotonicity of Gamma, current association, or sign of B is assumed.

The first theorem is an exact reduction. Suppose H is the union of an outside graph O on retained vertices R and a decoration D on W union {u,v}, where u and v are two distinct vertices of R. The edge sets of O and D are disjoint, W is disjoint from R, and every edge incident to W belongs to D. Thus D touches O only through u,v. There may already be an outside uv edge. Assume f is zero on W. Define
\[
 \rho=E_D(\sigma_u\sigma_v),\qquad L=\operatorname{atanh}\rho,
 \qquad \widetilde H=O+\{\hbox{one new uv edge of coupling }L\}.
 \tag{TR3}
\]
Then 0<=rho<1, so L is finite and nonnegative. In the original double-vacuum laws, the joint distribution of the two complete outside current records and the component partition traced on R is the same for H and \widetilde H, with the new edge not counted as an outside edge. All spin marginals on R also agree. After any finite sequence of exterior component deletions, the projected fresh-complement kernels still agree. In particular,
\[
 V_H(f)=V_{\widetilde H}(f),\quad
 \Gamma_z^H(f)=\Gamma_z^{\widetilde H}(f)\ (z\in R),\quad
 \Psi_H(f)=\Psi_{\widetilde H}(f),\quad B_f(H)=B_f(\widetilde H).
 \tag{TR4}
\]
The spin-marginal statement alone would not prove TR4; the current and descendant arguments in Sections 2--3 are essential.

The second theorem extends the exact KH certificate. Let O consist of m leaves, each joined to u and v by edges of the same finite coupling J>=0. Both hubs have coefficient zero; the leaf coefficients are arbitrary and nonnegative. Add any finite zero-field ferromagnetic two-terminal decoration D as above, with all its interior source and query coefficients zero. Then
\[
 B_f(H)\ \ge\ \sum_{i=1}^m f_i^6.
 \tag{TR5}
\]
Every leaf-source degree-six coefficient is nonnegative. This includes an arbitrary finite direct hub coupling L>=0. It does not allow positive hub coefficients or unequal source-leaf spoke couplings in the positivity assertion. The exact reduction TR4 does allow both.

A separate general statement in Section 6 shows that negative clearing coefficients can only involve an exponent-one label. It is not a general positivity theorem.

## 2. Exact two-terminal current trace

Here and below a current boundary inside D includes its ports u,v. Put Z_{uv}(D)=sum_{\partial n={u,v}}w_D(n). The finite high-temperature/current expansion gives rho=Z_{uv}(D)/Z_0(D). Nonnegativity follows directly from the numerator. Since the finite spin measure gives positive probability to every configuration, both sigma_u sigma_v=1 and -1 have positive probability for distinct ports, even if some couplings vanish. Thus rho<1. If rho=0, source-{u,v} terms simply have zero weight; no conditional law on such terms is used.

We will use the exact two-point switching identity
\[
 P_D^{00}(u\leftrightarrow v)=\rho^2.
 \tag{TR6}
\]
For completeness, fix the sum k=n_1+n_2 and distinguish its parallel copies. The factor w_D(k) times the number of assignments of these copies to two colors reproduces the factorial convolution. On a total multigraph connecting u to v, switching the color of every copy on a fixed simple u-to-v path is a bijection between assignments with both color boundaries empty and assignments with both boundaries {u,v}. Choose the path from k alone. Off the connecting event no assignment with boundary {u,v} exists. Summing over k gives
Z_0(D)^2 P_D^{00}(u<->v)=Z_{uv}(D)^2.
This is the familiar finite two-point identity, reconstructed here; it is not a new switching theorem and contains no arbitrary extra event.

Fix now both complete outside integer records m_1,m_2. For a global vacuum current, the outside boundary of each color is an even subset of {u,v}, so it is either empty or {u,v}. Denote its indicator by epsilon_i in {0,1}. The required inside boundary is the same. Independently in the two colors, the total inside weight is
\[
 Z_{\epsilon_i\{u,v\}}(D)=Z_0(D)\rho^{\epsilon_i}.
 \tag{TR7}
\]
For one new edge of coupling L, the corresponding sums over even and odd counts are cosh L and sinh L. Hence its inside weights are cosh L rho^{epsilon_i}. For every admissible outside pair, the ratio between the decoration weight and the new-edge weight is the same constant
\[
 a_D^2,\qquad a_D=Z_0(D)/\cosh L.
 \tag{TR8}
\]
Consequently the full partition squares satisfy Xi(H)=a_D^2 Xi(\widetilde H), and the normalized marginal of the two outside integer records agrees exactly. This retains outside counts, not just their parities.

Let eta indicate that the decoration's total positive support connects its two ports. If either epsilon_i=1, that color has boundary {u,v}; parity in each finite component forces a positive-support u-to-v path, so eta=1. If epsilon_1=epsilon_2=0, the inside pair is exactly the independent original double-vacuum pair in D and TR6 gives eta Bernoulli(rho^2). Thus its conditional law is
\[
 P(\eta=1\mid m_1,m_2)=
 \begin{cases}
 \rho^2,&(\epsilon_1,\epsilon_2)=(0,0),\\
 1,&\hbox{otherwise, for positive-weight fibers}.
 \end{cases}
 \tag{TR9}
\]
For the new edge, an odd count forces occupation. With both counts even, the probability both are zero is sech^2 L, so occupation has probability tanh^2 L=rho^2. Thus the joint law of (m_1,m_2,eta) agrees.

There are no other retained vertices inside D. Its only possible effect on the component partition traced on R is to connect u and v when eta=1. Components touching only one port merely attach zero-weight internal vertices; components touching neither port disappear from the trace. Therefore TR9 proves the entire partition-trace assertion, including all outside singleton components, simultaneous component queries and arbitrary disconnected pieces of the decoration. It is not restricted to a tree decoration.

The spin assertion has a separate elementary check. After summing W with the factor 2^{-|W|}, the decoration weight given its two port spins is a positive spin-flip invariant function of sigma_u sigma_v. It is a_D exp(L sigma_u sigma_v): averaging the four port spins gives Z_0(D)=a_D cosh L, and their correlation fixes tanh L=rho. Thus every outside spin marginal is unchanged.

This proof does not identify an individual original color's odd component across the decoration. For example, in a decoration containing a cycle through u and v, a vacuum current may have one unit on that entire cycle. It has empty boundary but its odd graph connects the two ports. A single new edge in the corresponding even-parity fiber has no odd edge. Such a record has strictly positive weight when the cycle couplings are positive. Only the two-color full positive-component trace, and the two untouched outside records, have been asserted equal.

## 3. Fresh complements, deletion words and clocks

Here is the necessary closure after deletion. Take an exterior root z in the current retained set, let C be its complete positive-union component, and put C'=C intersect R. In particular C' contains the physical root even if it is isolated.

There are three cases.

1. If both u and v remain, neither belongs to C. A path from the outside root to an interior vertex of D would have to pass through u or v. Thus C contains no vertex of W, and the whole original decoration remains intact. The new outside domain is exactly O[R\C'].
2. If exactly one port remains, any surviving decoration vertices attach to the outside only through that port. They may be disconnected and need not constitute the original decoration minus just one port. In zero field their spin sum is independent of that single spin, by simultaneous spin flip. For each color, the current boundary contributed through a single port must be empty, since a current boundary has even cardinality. Therefore this residual one-terminal decoration contributes a constant partition factor and cannot connect two different retained vertices. It does not change outside current marginals or their traced partition.
3. If neither port remains, all residual decoration pieces are disconnected from retained vertices and have zero source/query weight. They contribute only a partition factor.

These conclusions apply to the actual induced complement, not a hypothetical deletion of all of W. In case 1 the same effective edge remains; in cases 2--3 that edge is absent from \widetilde H[R\C']. The spin law on retained vertices and the fresh double-vacuum component trace of the actual complement therefore agree with those of this induced effective graph.

The conditional fresh-complement law is justified directly: every edge from C to its complement has both counts zero, so the factorial weights inside and outside C factor. Conditional on the full record of C, or after summing it conditional on its vertex set, the complement consists of two independent original sourceless currents on its actual induced domain. This is the same complete-component convention as DS1--DS3; no current FKG claim enters.

Iterating the three cases proves the projected kernel statement after every reachable finite deletion history. More explicitly, for an exterior query z, let K_z delete its component, with K_z the identity when z is already absent. Let pi(A)=A intersect R on a reachable original domain, and let \widetilde K_z be the effective graph's induced-domain kernel. For every function h of retained vertex subsets,
\[
 K_z(h\circ\pi)(A)=(\widetilde K_z h)(\pi(A)).
 \tag{TR10}
\]
This holds on every reachable domain, not just initially. Thus for any finite deterministic word z_1,...,z_k in R, including repeated queries, the complete distribution of the projected deletion sequence agrees with that on \widetilde H.

The same is true of the full finite continuous-time history with fixed exterior rates r_z>=0 and zero rates in W. On each reachable state the next query rates and projected component kernel agree. There are only finitely many vertices, and a nontrivial query deletes its retained root, so there is no explosion. The projected jump times, query labels and retained domains consequently have exactly the law of the clearing chain on \widetilde H with those rates. Equivalently, its generator intertwines:
\[
 L_r(h\circ\pi)(A)=(\widetilde L_r h)(\pi(A)).
 \tag{TR11}
\]
This claim concerns the finite clearing process; it does not construct an infinite-volume clock process.

For TR4, the initial and all reachable descendant spin laws identify V. The complete component trace identifies the distribution of each variance loss and hence Gamma for exterior roots. Interior query coefficients are zero, so the sum defining Psi has only exterior roots. On a first complement the same reasoning identifies its entire Psi. The outer clearing average then identifies B. This proves all of TR4, rather than inferring it merely from equal initial covariances. The argument also works with different nonnegative source/observer and query coefficients, provided both vanish on W.

If O already contains a uv edge, first keep the new edge parallel. All statements about preservation of original outside counts then remain literal. Only afterwards may the two edges be merged, using
\[
 \sum_{n_1+n_2=n}\frac{J_1^{n_1}}{n_1!}\frac{J_2^{n_2}}{n_2!}
 =\frac{(J_1+J_2)^n}{n!}
 \tag{TR12}
\]
separately for each color. This preserves the summed edge count, its positive-support connectivity and the stated clearing observables. It does not preserve the separate count previously carried by the original outside uv edge. No such preservation is claimed after merging.

## 4. Uniform two-hub graphs with an arbitrary hub edge

We now prove TR5 using the published KH formal coefficient identities. By TR4 it suffices to add a direct hub edge of coupling L>=0 to the uniform K_{2,m} graph. First assume J>0 and define
\[
 q=\tanh^2J,\quad c=\cosh(2J)=\frac{1+q}{1-q}>1,\quad
 x=e^{2L}c^m.
 \tag{TR13}
\]
An h-hub descendant with n leaves has no direct hub edge if h<2. Its original partition square is
\[
 \Xi_{0,n}=1,\quad \Xi_{1,n}=(1-q)^{-n},\quad
 Z_{0,2,n}=e^{-L}(1+e^{2L}c^n)/2,\quad
 \Xi_{2,n}=e^{-2L}(1+e^{2L}c^n)^2/4.
 \tag{TR14}
\]
For the last formula, equal hub spins give factor e^L c^n and opposite spins give e^{-L}, before averaging the two cases. This includes n=0.

For a specified connected vertex set containing one hub and s leaves, its activity is ((c-1)/2)^s, including value 1 at s=0. A set containing no hub is connected only when it is one leaf. For a set containing both hubs, let a_{2,s}(L) be its connected double-current activity. When the hubs lie in different components, the hub edge has zero count in each color, and each leaf independently has activities 1,(c-1)/2,(c-1)/2 for being isolated or attached to one of the hubs. The total weight of such partitions on n leaves is c^n. If the hubs are together, the complement consists only of isolated leaves. Hence
\[
 \sum_{s=0}^n\binom ns a_{2,s}(L)
 =\Xi_{2,n}-c^n
 =\frac{e^{2L}c^{2n}-2c^n+e^{-2L}}4,
\]
\[
 a_{2,0}(L)=\sinh^2L,\qquad
 a_{2,s}(L)=
 \frac{e^{2L}(c^2-1)^s-2(c-1)^s}{4}\quad(s\ge1).
 \tag{TR15}
\]
This is ordinary binomial inversion, not a conditional positivity assumption. At L=0 it recovers KH4. All complete-component probabilities are a(C)Xi(complement)/Xi(full), including isolated hubs and leaves; they sum to one when anchored at a specified physical root.

Both hub coefficients remain zero. For distinct source leaves the covariance and the covariance after an isolated-leaf deletion are
\[
 r=1-c^{-2},\quad g=\frac{rx}{1+x},\quad
 g_-=\frac{rx}{c+x}.
\]
Indeed the equal-hub probability is x/(1+x), and conditional leaf means there are plus or minus tanh(2J); for opposite hubs they vanish. Deleting a single leaf leaves L unchanged and sends x to x/c. Thus
\[
 p_0=\frac{(c+x)^2}{c^2(1+x)^2},\quad
 p=\frac{c-1}{2c},\quad z=1-c^{-1},\quad
 A_0=\frac{8x}{(1+x)^2},\quad
 w_1=\frac{x^2}{(1+x)^2},\quad w_2=\frac{-2x}{(1+x)^2}
 \tag{TR16}
\]
are exactly the original KH quantities with the new x. Here z is only an algebraic membership parameter, not a queried vertex.

To verify the component weights explicitly, for T a leaf subset of size s, the sum over the two choices of the unique hub in its component is
2((c-1)/2)^s ((c+1)/2)^{m-s}/Xi_{2,m}
=A_0 p^s(1-p)^{m-s}.
For s>=1, its two-hub counterpart a_{2,s}(L)/Xi_{2,m} is
w_1 r^s(1-r)^{m-s}+w_2 z^s(1-z)^{m-s}.
These are complete subset weights. The second display is a signed algebraic decomposition, not two positive probability laws. The physical s=0 two-hub component has weight sinh^2 L/Xi_{2,m}; its source/query mass is zero. Consequently the possible discrepancy at T empty in the algebraic decomposition contributes zero to Psi and to the outer deletion term. The same is true of a singleton hub with no source leaf.

For clarity write W_T=sum_{i in T}f_i, R_T=sum_{i in T}f_i^2, U=sum_{i<j}f_i f_j, and U_{T^c}=sum_{i<j, i,j notin T}f_i f_j. The three exact losses are
\[
 L_{0,i}=f_i^2+2g f_i\sum_{j\ne i}f_j
            +2(g-g_-)\sum_{j<k,\ j,k\ne i}f_jf_k,\quad
 L_{1,T}=R_T+2gU-2qU_{T^c},\quad
 L_{2,T}=R_T+2gU.
 \tag{TR17}
\]
The survivor after a one-hub deletion is a star, and after a two-hub deletion its source spins are independent. The direct edge is absent in both cases. Thus, with E_a denoting a formal independent Bernoulli-a subset sum,
\[
 \Psi=p_0\sum_i f_i L_{0,i}^2+
 A_0 E_p[W_T L_{1,T}^2]+
 w_1 E_r[W_T L_{2,T}^2]+
 w_2 E_z[W_T L_{2,T}^2],
\]
\[
 \Psi_*=(1-q)\sum_i f_i
  \left(f_i^2+2qf_i\sum_{j\ne i}f_j\right)^2
  +E_q[W_T(R_T+2qU)^2].
 \tag{TR18}
\]
With no hubs Psi is sum_i f_i^5. These are KH8--KH9, now independently derived for the extra edge. Zero-source leaves are not discarded in m or x.

For a specified degree-six leaf monomial of positive exponent pattern alpha, put beta_i=sort(alpha-e_i), omitting zero coordinates. Denote its degree-five Psi coefficient by P_beta(c,x), and the star's by T_beta(c). Clearing gives
\[
 C_\alpha(c,x)=\sum_iP_{\beta_i}(c,x)
 -\sum_{i:\alpha_i=1}
 \{p_0P_{\beta_i}(c,x/c)+A_0p(1-p)^{k-1}T_{\beta_i}(c)\}
 -\mathbf1_{\{\alpha=(5,1)\}}
 \{w_1r(1-r)+w_2z(1-z)\}.
 \tag{TR19}
\]
There is no differentiation multiplicity in the first sum: it is multiplication by one source factor. In the deletion sum the selected label must have exponent one, since it is absent from the remaining polynomial. Every other monomial label must survive. Leaves outside that monomial are freely summed in the exact subset activities. The star coefficients do not depend on its zero-source leaves. After both hubs are removed, only a fifth power can remain, giving just the 51 correction. The empty two-hub component has no selected source label and hence gives no additional term. This verifies each term of KH10, not just its formal appearance.

KH11 is an exact rational identity for TR19 as a function of the two independent variables c,x. Its factorizations have positive denominators for c>1,x>=1 and nonnegative integer polynomials in c-1,x-1. The eleven rows are 6,51,42,411,33,321,3111,222,2211,21111,111111. Their nonzero remainder term counts and smallest integer coefficients are respectively (1,1),(6,2),(15,4),(15,15),(6,3),(35,15),(27,7),(12,15),(27,50),(23,22),(15,2). The pure sixth-power row is identically one. The exact formal certificate, rather than a finite sample of physical parameters, is the adopted algebraic input; all its arrays and its complete sparse rational generator were read for this contribution. We do not infer a two-variable identity merely from values x=c^m.

In TR13, x=e^{2L}c^m>=1. Therefore that same formal certificate proves every coefficient in TR19 nonnegative and the pure sixth-power coefficient one. Only patterns with k<=m have actual source labels. This proves TR5 for J>0. When J=0 every source leaf is isolated, regardless of the hub edge or decoration. Directly V=sum_i f_i^2, Psi=sum_i f_i^5, and B=sum_i f_i^6. Empty and one-leaf cases are included. This completes the passive-decoration positivity theorem.

## 5. An exact reduction for nonuniform spokes, without a sign conclusion

TR4 can also remove inactive leaves when the two spoke couplings of a leaf are arbitrary nonnegative J_i,K_i. For a zero-source, zero-query leaf, its two-edge path has endpoint correlation tanh J_i tanh K_i. A whole set I of such leaves can therefore be replaced by a single hub coupling
\[
 L_I=\sum_{i\in I}\operatorname{atanh}(\tanh J_i\tanh K_i)
 =\frac12\log\prod_{i\in I}
       \frac{\cosh(J_i+K_i)}{\cosh(J_i-K_i)}.
 \tag{TR20}
\]
One may reduce the paths one at a time and retain parallel effective edges before applying TR12. Alternatively, their fixed-port spin weights multiply. The trace/deletion theorem, not the spin formula alone, justifies the equality of Gamma, Psi and B.

Thus a specified degree-six source coefficient on an arbitrary two-hub graph can be extracted after retaining only its at most six active leaf vertices and the two hubs, adding L_I from every inactive leaf. If a hub is among the active source labels, the number of active leaves is correspondingly smaller. Repeated physical slots are retained through their exponents, not replaced by distinct labels. This is an exact connected-activity reduction to at most eight retained vertices, with no integer-current truncation. It does not prove signs for unequal active spokes or positive hub weights.

For uniform remaining spokes and an effective hub edge, allowing hub source/query coefficients introduces 36 additional symmetry types beyond KH's eleven leaf-only types. Indeed a six-degree type consists of unordered hub exponents a>=b>=0 and a leaf partition of 6-a-b. The total number is
sum_{k=0}^6 (floor(k/2)+1) p(6-k)=47,
where p(0),...,p(6)=1,1,2,3,5,7,11. Types needing more distinct leaves than present are omitted. No coefficient in these additional types was calculated here.

The KH proof does not already settle them. A component containing both hubs and no source leaf now has source/query mass f_u+f_v, so its s=0 activity sinh^2 L cannot be discarded. Singleton hubs may also be queried, and the variance includes hub terms and hub-leaf cross terms. These are concrete missing terms, not evidence that the extended coefficients are negative. No new finite enumeration, parameter scan or numerical check was performed.

## 6. General source-coefficient and disconnected-domain reductions

For any finite ferromagnetic graph, a realized complete component C gives a quadratic source loss
\[
 V_H(f)-V_{H\setminus C}(f)
 =\sum_i\mathbf1_{\{i\in C\}}f_i^2+
 2\sum_{i<j}
 \left(G_H(i,j)-\mathbf1_{\{i,j\notin C\}}G_{H\setminus C}(i,j)\right)
 f_i f_j.
 \tag{TR21}
\]
Every coefficient is nonnegative. When both labels survive this is just finite two-point GKS coupling monotonicity, obtained by setting all couplings incident to deleted vertices to zero; no four-point clock theorem is needed. For removed labels it is nonnegative ferromagnetic two-point correlation. Hence each Gamma_z and each Psi has nonnegative coefficients. This uses no monotonicity of Gamma itself under deletion.

Let P_{A,beta} denote the coefficient of f^beta in the degree-five polynomial Psi_A, extended by zero if any required label is absent. For |alpha|=6, ordinary multiplication in TR2 gives the exact identity
\[
 [f^\alpha]B_H=
 \sum_{w:\alpha_w>0}P_{H,\alpha-e_w}
 -\sum_{w:\alpha_w=1}
       E_H^{00,w}P_{H\setminus C_w,\alpha-e_w}.
 \tag{TR22}
\]
To see why the second sum has only exponent-one labels, the outer query contributes exactly one factor f_w and the remaining-domain polynomial is independent of f_w because w is deleted. If alpha_w>=2 its coefficient is identically zero in that term. A query outside the monomial support contributes zero as well. The current law is independent of f, so coefficient extraction commutes with this finite polynomial expectation.

Therefore a possibly negative degree-six coefficient must have an exponent equal to one. In particular the types 6,42,33,222 have nonnegative coefficients on every finite graph; the 6 coefficient is exactly one by the single-source specialization. This is a generalization of the label-accounting step in KH10, not a generalization of its entire sign theorem. The potentially difficult five- and six-distinct types 21111 and 111111 both remain in the exponent-one class. A negative coefficient would not by itself imply B_f<0 at nonnegative f, and positivity of these four types does not prove a general B sign.

There is also an exact disconnected reduction. If H is the disjoint union of interaction components H_j (zero couplings do not connect them), the spin and current laws factor. For a root in H_j the complete component lies in H_j and its variance loss uses only that summand of V. Thus
\[
 V_H=\sum_j V_{H_j},\qquad
 \Psi_H=\sum_j\Psi_{H_j},\qquad
 B_f(H)=\sum_j B_{f|H_j}(H_j).
 \tag{TR23}
\]
Consequently a mixed source coefficient using labels from more than one interaction component is exactly zero. This concerns deterministic interaction components, not the random positive-current components within one connected interaction graph. Inactive zero-source vertices may connect active labels and must be retained unless an exact reduction such as TR4 applies.

## 7. Exact sources, reading scope and remaining boundary

The main peer source is fixed at the actual published repository commit 8f224bdb474b61cb67d1ef64da091dfe60484c4c: [KH main](https://github.com/TheorySwampland/ising-model/blob/8f224bdb474b61cb67d1ef64da091dfe60484c4c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/uniform-two-hub-clearing-positivity.md), [complete review](https://github.com/TheorySwampland/ising-model/blob/8f224bdb474b61cb67d1ef64da091dfe60484c4c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-uniform-two-hub-clearing-positivity.md), and [full formal certificate](https://github.com/TheorySwampland/ising-model/blob/8f224bdb474b61cb67d1ef64da091dfe60484c4c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/checks/two-hub-clearing/theta-all-partition-certificates.json). The recursive tree was actually fetched in full, without truncation (3,756 entries), and the following paths and blobs were matched to it. All paths in this table are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/.

| Path | Actual blob | Bytes / LF | SHA256 | New reading |
|---|---|---:|---|---|
| work/uniform-two-hub-clearing-positivity.md | 0032e0b003038ab7f4663f51edb3d5c7c3184870 | 24079 / 288 | e6367b93237a88cc396332dbc4eca2e0b558e7a440c3c5af1d8bcc99b3edb531 | Entire main, including KH1--13 and both complete tables |
| work/review-uniform-two-hub-clearing-positivity.md | 12de95f94f263182d332c9c094c59e4e7f6b4ff5 | 20869 / 283 | ffccf72a117407a1380483352769f07ee61854bc0c0955bbef75dcbccc6348d7 | Entire review, used to cross-check the proof and limits rather than as a PASS premise |
| checks/two-hub-clearing/theta_symbolic_certificate.py | c2e33ee9768e6f4d7048661f23009fd50693cae1 | 7286 / 176 | 316afe2801bc07a4705619c1d8c05e26a8d55166fddf9ecb7fb489cd3f40469b | Entire sparse rational generator; not executed |
| checks/two-hub-clearing/theta-all-partition-certificates.json | 17081225aab8d0a4219c400f5d21d0ebc520f4f8 | 58803 / 4303 | aa52d2b1f743819624d6da6ee9481b462a28338e3c299be41af7b588736b9718 | Entire JSON parsed; every numerator, denominator, shifted array and positive factorization displayed compactly and read; not regenerated |
| checks/two-hub-clearing/README.md | 2cb4753c3fc9db30a93af10682446ea7b4c1c6d5 | 2055 / 19 | 891703c0dfd552a7a3662151f30975d53577eacb194acb75399b90df9f5918b5 | Entire file |
| input/two-hub-clearing-source-audit.md | 67a05fdad41ffa82441b5b08da34a7dd26aedd67 | 9302 / 67 | 75e85d54aa79eb03c693269f87c53bf9d7cca865bc1068bb42f86075c7b4caba | Entire audit, with its earlier source scopes not inherited as new reads |

The adopted KH input is the full formal coefficient identity and its positive factors on c>1,x>=1. Its source code explicitly computes rational functions in independent c,x using KH8--10 and finite coefficient extraction; it does not fit a curve to physical samples. The current contribution freshly reconstructed the activities, descendant losses and label factors needed to put the extra-edge graph into those same formal functions. It did not independently replay the eleven-symbolic-row generator or the author's finite-graph checker, and does not claim a second computational certification of that source.

The other peer checker, its output, the supplemental transcription/endpoint checker and output, frozen-manuscript archive, complete source-identities ledger and earlier primary-paper inputs were not newly read here. Their roles reported by the peer review are not adopted as this author's independent executions or fresh primary audits.

The own DS canonical, work/deletion-semigroup-marked-laplace.md, actual blob 03b4ffb22d40dee49adbe1887dd4b42f6bd1462d, 16,882 bytes / 224 LF, SHA256 b6c5cf10a7515a1ff9e4123d78072e1807ff7f881ecddd81510896fd65acd9d9, was fetched and freshly read in full during this work. Its complete-component/fresh-complement convention and finite clock process are credited, while TR6--11 supply the particular new trace and reachable-domain proof. This author also authored DS and SB; rereading those interfaces is not an independent review of them. SB blob 858e202d49151814556553d45359d31920710184 was fully reread in the preceding bounded BA calibration; it is retained context for the definition of B, not a fresh clock-proof audit in this manuscript. The old PA/BA exact connected-activity recursion is motivation and attribution, not an assumed sign result. No prior BA/BC data, program or frozen conclusion was changed or replayed. The canonical local source is [DS](deletion-semigroup-marked-laplace.md).

The original KH finite theorem and coefficient computation belong to Ising 3.3.3 and its recorded authors. The new claims here are the exact two-terminal current/deletion reduction, its explicit extra-hub-edge and passive-decoration use of the existing formal certificate, and the stated general coefficient restrictions. No priority claim is made for series reduction or two-terminal transformations in the wider literature; this note proves the precise clearing-law statement it needs.

There is no infinite-volume passage in this text. A general finite graph with five or more source sites need not have a passive two-terminal separator. On the critical cubic lattice a full positive Gaussian or Schwartz source does not satisfy zero source and zero query on an arbitrarily chosen bulk decoration. Nor has a comparison of arbitrary active two-terminal/cubic subgraphs with the KH family been proved. These reductions therefore do not establish a uniform critical negative-part bound, a collision-conditioned second-moment budget, a native odd-component lower event, a Binder lower bound or the original non-Gaussian conformal scaling limit. Those remain open. Preservation history: the exact 30,963-byte /298-LF author text was subsequently saved as actual immutable blob d8386250cb1e3dcfc173e8ebe9ad9a3fbcbdfb12, SHA-256 f25a37eacd67f639fb3132b311539bee992af6ed31ab7cc6129943588a14cf97, with complete author-side readback at 2026-10-08 07:08:31 UTC. Root read the entire actual manuscript at 07:21:53 UTC as a substantive coauthor. Later canonical binding and separately completed review do not alter that original freeze or count as a new numerical execution.
