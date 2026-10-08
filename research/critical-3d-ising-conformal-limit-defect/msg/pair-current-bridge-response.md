# Ordinary leg response as a current support-bridge count

Research date: 2026-10-08. Baseline: `5a18681`. This note gives an exact positive representation of the ordinary two-point logarithmic response in a sourced current plus an independent vacuum current. In the original tangent-cooling coordinate, the response is exactly the expected number of physical support edges whose removal disconnects the source pair.

The identity retains the complete current normalizers and includes positive even vacuum multiplicities. At each fixed scale, accepted critical fixed-source current laws and a finite-window change of density give the actual cooled current laws. Convergence in total variation of their complete finite root-component records then identifies the response with the actual infinite-current bridge expectation. At criticality the record error is at most \(CR^2/L\) in a larger outer box of radius \(L\); no source-scale tightness or uniform cooled tail is asserted.

This identifies the statistic missing from a source-path argument: a path crossing the collar need not contain an edge pivotal in the union support. The result is a normalized mechanism identity, not a polynomial critical-endpoint lower bound. Its integrated same-path consequence below is a credited reformulation of the existing thermal barrier.

## Finite current law and physical support

Let \(H=(V,E)\) be a finite simple graph with finite ferromagnetic couplings \(J_f\ge0\). Fix vertices \(a,b\) with \(G_J(a,b)>0\), and a physical edge \(e=uv\) with \(J_e>0\). For an even vertex set \(A\), use the current notation

\[
w_J(n)=\prod_{f\in E}\frac{J_f^{n_f}}{n_f!},\qquad
\mathfrak Z_A(J)=\sum_{\partial n=A}w_J(n),\qquad
G_J(A)=\frac{\mathfrak Z_A(J)}{\mathfrak Z_\varnothing(J)}.
\tag{1}
\]

Repeated spin labels cancel modulo two. In particular, set \(A=\{a\}\mathbin\triangle\{b\}\), and write \(G_J(a,b)=G_J(A)\). Let \(\mathbb P_J^{A,\varnothing}\) be the probability law of two independent currents \(n_1,n_2\) with respective boundaries \(A,\varnothing\), normalized by \(\mathfrak Z_A(J)\mathfrak Z_\varnothing(J)\).

Let \(\mathscr U(n_1,n_2)\) be the simple physical support graph, with edge set \(\{f:n_{1,f}+n_{2,f}>0\}\). For \(a\ne b\), its sourced current already connects \(a\) to \(b\). Define

\[
\mathcal B_e(a,b)
=\{a\not\leftrightarrow b\text{ in }\mathscr U(n_1,n_2)\setminus\{e\}\}.
\tag{2}
\]

Thus \(e\) is an \(a\)--\(b\) pivotal edge of the physical support, not merely a bridge in an unrelated component. The operation removes the whole physical edge, including every current copy on it. It does not remove one unit of multiplicity. If \(a=b\), define \(\mathcal B_e(a,a)=\varnothing\); then all response identities below vanish.

## Exact edge cavity and switching

Delete only \(e\), and denote the resulting current sums and spin expectations by a superscript or subscript zero. Put

\[
t=\tanh J_e,\qquad E_e=\{u,v\},\qquad
g=G_0(A),\quad h=G_0(A\mathbin\triangle E_e),\quad
\gamma=G_0(u,v).
\tag{3}
\]

The symbol \(h\) is a four-spin moment when \(a,b,u,v\) are distinct. If the probe meets a source, its repeated labels cancel in \(A\mathbin\triangle E_e\). It can therefore be a two-spin moment or one. No four-distinct-source assumption is required in this proof.

Summing even and odd multiplicities on the deleted edge gives

\[
\begin{aligned}
\mathfrak Z_A(J)
&=\cosh J_e\,\mathfrak Z_\varnothing^0(g+th),\\
\mathfrak Z_\varnothing(J)
&=\cosh J_e\,\mathfrak Z_\varnothing^0(1+t\gamma),\\
G_J(a,b)&=\frac{g+th}{1+t\gamma}.
\end{aligned}
\tag{4}
\]

Here all deleted-background quantities are fixed when \(J_e\) varies. Differentiation yields

\[
\partial_{J_e}\log G_J(a,b)
=\frac{(1-t^2)(h-g\gamma)}{(g+th)(1+t\gamma)}.
\tag{5}
\]

The deleted background need not connect the source pair; \(g=0\) is allowed. The original assumption \(G_J(a,b)>0\) makes the denominator in (5) positive.

Apply switching in the graph with \(e\) deleted. For currents with boundaries \(A\mathbin\triangle E_e,\varnothing\), the admissibility event for the switched source set \(E_e\) is precisely that \(u,v\) belong to the same support component. Therefore

\[
\begin{aligned}
&\sum_{\substack{\partial m_1=A\mathbin\triangle E_e\\
\partial m_2=\varnothing}}
w_0(m_1)w_0(m_2)
\mathbf1_{\{u\leftrightarrow v\text{ in }m_1+m_2\}}\\
&\hspace{30mm}=\mathfrak Z_A^0\mathfrak Z_{E_e}^0
=(\mathfrak Z_\varnothing^0)^2g\gamma.
\end{aligned}
\tag{6}
\]

The full undivided mass of those source pairs is \((\mathfrak Z_\varnothing^0)^2h\). Subtracting (6) gives the exact disconnected mass

\[
\sum_{\substack{\partial m_1=A\mathbin\triangle E_e\\
\partial m_2=\varnothing}}
w_0(m_1)w_0(m_2)
\mathbf1_{\{u\not\leftrightarrow v\text{ in }m_1+m_2\}}
=(\mathfrak Z_\varnothing^0)^2(h-g\gamma).
\tag{7}
\]

When the four vertices are distinct, (7) is exactly the sum of the two crossed source-partition masses \(\{a,u\}\mid\{b,v\}\) and \(\{a,v\}\mid\{b,u\}\). Formula (6), and hence (7), also covers a probe incident to one source or equal to \(ab\). For example, if \(e=ab\), then \(h=1\), \(g=\gamma\), and the disconnected mass is \((\mathfrak Z_\varnothing^0)^2(1-\gamma^2)\). If \(a=b\), then \(g=1\), \(h=\gamma\), and (7) is zero.

## The support-bridge numerator

Suppose first that \(a\ne b\) and \(\mathcal B_e(a,b)\) occurs. In the union support with \(e\) removed, take the component containing \(a\). The only occupied physical edge of the original union crossing its boundary is \(e\), and it separates \(a\) from \(b\). Source parity across this component gives

\[
n_{1,e}\text{ odd},\qquad n_{2,e}\text{ even}.
\tag{8}
\]

Removing those multiplicities leaves current boundaries \(A\mathbin\triangle E_e,\varnothing\), with \(u,v\) disconnected in the remaining union.

Conversely, take any pair in (7), add an odd positive multiplicity on \(e\) to the first current, and add an arbitrary even multiplicity there to the second. The two components containing \(u\) and \(v\) have even \(A\mathbin\triangle E_e\) parity. Since they contain exactly one endpoint of \(e\) each, each contains an odd number of the original two sources. They therefore contain one of \(a,b\) each. Adding \(e\) connects them, and removing it again disconnects \(a,b\). This proves the required equivalence, including probes meeting a source.

The even vacuum multiplicity in (8) may be positive. Its complete sum is \(\cosh J_e\), not one. The odd sourced multiplicities sum to \(\sinh J_e\). Consequently the exact bridge numerator is

\[
\sinh J_e\cosh J_e\,
(\mathfrak Z_\varnothing^0)^2(h-g\gamma).
\tag{9}
\]

Divide by the complete normalizer in (4). This proves

\[
\mathbb P_J^{A,\varnothing}(\mathcal B_e(a,b))
=\frac{t(h-g\gamma)}{(g+th)(1+t\gamma)}.
\tag{10}
\]

Combining (5) and (10) gives the finite normalized identity

\[
\boxed{
\partial_{J_e}\log G_J(a,b)
=\frac{1-t_e^2}{t_e}
\mathbb P_J^{A,\varnothing}(\mathcal B_e(a,b)),
\qquad t_e=\tanh J_e>0.}
\tag{11}
\]

Both currents and their coupling field in (11) are the original ones at the displayed parameter. The vacuum subtraction has not been dropped: switching turns it into the disconnected mass in (7).

## Original collar and tangent coordinate

Return to the original source-excluding collar \(W_R\) and the unchanged path in [Charged-leg response](../work/parity-charged-leg-response.md#the-unchanged-thermal-path). At fixed \(R\), work first in a finite free box containing the collar, every source, and a fixed connecting path. Let

\[
N_{W_R}(a,b)=\sum_{e\in W_R}\mathbf1_{\mathcal B_e(a,b)}.
\]

In tangent cooling, \(t_e(u)=t_e(0)e^{-u}\) on \(W_R\), and \(-\partial_uJ_e=t_e/(1-t_e^2)\). Summing (11) cancels this coefficient exactly:

\[
\boxed{
-\partial_u\log G_{\Lambda,J(u)}(a,b)
=\mathbb E_{\Lambda,J(u)}^{A,\varnothing}N_{W_R}(a,b).}
\tag{12}
\]

For physical cooling \(J_e(s)=\beta_c-s\) on the window, put \(a(s)=\tfrac12\sinh(2(\beta_c-s))\). The equivalent statement is

\[
-\partial_s\log G_{\Lambda,J(s)}(a,b)
=a(s)^{-1}
\mathbb E_{\Lambda,J(s)}^{A,\varnothing}N_{W_R}(a,b).
\tag{13}
\]

There is no averaging of ordinary path length or total current multiplicity on the right of (12).

Use the exact original normalized profile weights \(\rho_{i,R}\) from the charged-leg theorem. For \(j=2,3,4\), define the finite-volume average

\[
\mathcal N_{R,\Lambda}^{(j)}(u)
=\sum_{a\in S_{1,R}}\sum_{b\in S_{j,R}}
\rho_{1,R}(a)\rho_{j,R}(b)
\mathbb E_{\Lambda,J(u)}^{ab,\varnothing}N_{W_R}(a,b).
\tag{14}
\]

The source pair is not reweighted by \(G(a,b)\). Each current law inside the sum has its own exact \(\mathfrak Z_{ab}\mathfrak Z_\varnothing\) normalizer. The remaining two source weights in the original fourfold mixture sum to one, which is why (14) is precisely the pair marginal appearing in its leg-response sum.

At fixed \(R,u,a,b,e\), the derivative on the left of (11) is the bounded local spin expression

\[
\partial_{J_e}\log G_J(a,b)
=\frac{\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle_J
-G_J(a,b)G_J(u,v)}{G_J(a,b)}.
\tag{15}
\]

The original critical state and its prescribed finite-window tilts are the fixed-scale limits of free boxes. All moments in (15) converge. Their limiting denominator is positive; along a compact part of the original path a fixed finite connecting path supplies a positive lower bound. The next argument identifies the corresponding limit with an actual current event, rather than only a limit of its probabilities.

## Actual current record at fixed scale

The accepted read-only result [Full-plane Hilbert reconstruction, sections 2--3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md#2-no-infinite-component-in-the-actual-fixed-source-law), equations (IHR6)--(IHR12), supplies the actual homogeneous critical current laws \(\mathbb P_{\beta_c}^A\) for every fixed finite even source set. Their restrictions to any finite edge set are the total-variation limits of free-box currents. For two independent fixed-source currents, every union component is finite almost surely. These are credited inputs, not new percolation claims here.

That source proves the critical vacuum statement by critical spin uniqueness, the ADS uniqueness theorem for the mixed free/plus current pair, and decay of its two-point connectivity bound. It extends the result to fixed sources by a finite path-parity involution and a uniformly integrable density. Its finite-edge parity convergence and fixed parity-conditioned Poisson kernels give the stated finite-edge total-variation convergence. All source-dependent constants and paths are fixed before outer exhaustion; no uniformity over increasing source separations is imported. Equations (IHR13)--(IHR15) there explain the passage from local component atoms to a complete finite-component law. The present application retains the exact internal current counts as well as the vertex set.

Fix \(R,u,a,b\) and put \(A=\{a\}\mathbin\triangle\{b\}\). The actual field \(J=J(u)\) differs from \(\beta_c\) on the finite set \(W_R\), with \(\beta_c/2\le J_e\le\beta_c\) there throughout the prescribed path. On the actual independent critical pair define

\[
L_J(n_1,n_2)=
\prod_{e\in W_R}\left(\frac{J_e}{\beta_c}\right)^{n_{1,e}+n_{2,e}},
\qquad
0<L_J\le1,\qquad
Z_{A,J}^{\rm tilt}:=
\mathbb E_{\beta_c}^{A,\varnothing}L_J>0,
\]
\[
\boxed{
d\mathbb P_J^{A,\varnothing}
=\frac{L_J}{Z_{A,J}^{\rm tilt}}
\,d\mathbb P_{\beta_c}^{A,\varnothing}.}
\tag{15a}
\]

Only finitely many current counts occur in this density, and each is a finite integer almost surely. Thus its strict positivity and positive expectation require no infinite product. In a finite box the identical density relation is immediate from the two current weights, with expectation taken in that box. Moreover \(L_J=L_J^{(1)}L_J^{(2)}\), and the critical pair is independent. Its normalizer therefore factors into the two one-current expectations. The law in (15a) is the product of the two individually tilted current laws, not a new dependence between current colors.

For any fixed finite edge set \(F\), apply the accepted critical total-variation convergence on \(F\cup W_R\). Multiplication by the bounded finite-edge function \(L_J\) preserves convergence of these finite measures. Their total masses converge to the strictly positive \(Z_{A,J}^{\rm tilt}\); division by these masses consequently gives

\[
\boxed{
\mathbb P_{\Lambda,J}^{A,\varnothing}\big|_F
\longrightarrow
\mathbb P_J^{A,\varnothing}\big|_F
\quad\text{in total variation}.}
\tag{15b}
\]

In particular (15a) constructs the actual cooled free-exhaustion current pair. Absolute continuity with respect to the critical pair preserves the almost-sure finiteness of every union component. Local source parities are preserved as well. The finite union component rooted at \(a\) therefore contains \(b\) when \(a\ne b\); the physical root is still retained when \(a=b\).

Let \(\mathscr R_a\) be the complete root record consisting of its finite vertex set \(C_a\), both exact current arrays on all edges internal to \(C_a\), and the fact that every boundary-crossing edge has count zero in both colors. These records form a countable set: the lattice has countably many finite vertex sets, and each finite internal edge set has countably many integer arrays. A valid fixed record is a finite cylinder event. Its internal union must connect exactly its stated vertices, its internal counts are specified, and its finitely many boundary counts are zero. Those conditions certify the full component without inspecting a remote edge.

It follows from (15b) that the probability of every record atom converges. The finite-box record probabilities sum to one. So do the limiting record probabilities, because the actual limiting root component is finite almost surely. If these atom probabilities are \(p_\Lambda(r)\) and \(p(r)\), the elementary countable-space identity
\(\sum_r|p_\Lambda(r)-p(r)|=2-2\sum_r\min\{p_\Lambda(r),p(r)\}\), with the minimum dominated by \(p(r)\), proves

\[
\boxed{
\operatorname{Law}_{\mathbb P_{\Lambda,J}^{A,\varnothing}}(\mathscr R_a)
\longrightarrow
\operatorname{Law}_{\mathbb P_J^{A,\varnothing}}(\mathscr R_a)
\quad\text{in total variation}.}
\tag{15c}
\]

This is convergence of complete internal records, not only of their component vertex sets. The critical component-set argument in [Collision-component escape](../work/collision-component-escape.md#a-critical-component-set-law) by itself did not assert that stronger conclusion; here it follows from the accepted actual current law, finite components, and the countable atom argument.

The support-bridge event for any physical edge is measurable from this root record. An edge outside the root component is not pivotal for \(a,b\); for an edge inside it, the exact internal support determines whether removal disconnects them. Also \(0\le N_{W_R}\le|W_R|\). Therefore (15c), together with the local spin limit in (15), passes the finite identity to the actual critical and cooled laws:

\[
\boxed{
-\partial_u\log G_{J(u)}(a,b)
=\mathbb E_{J(u)}^{A,\varnothing}N_{W_R}(a,b),
\qquad
\mathcal N_R^{(j)}(u)
=\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)
\mathbb E_{J(u)}^{ab,\varnothing}N_{W_R}(a,b)
=\lim_{\Lambda}\mathcal N_{R,\Lambda}^{(j)}(u).}
\tag{15d}
\]

The original pair-label sum is finite at fixed \(R\), so it passes through this limit with its unchanged weights. Every statement in (15a)--(15d) fixes the sources, window, and parameter before exhaustion. No estimate uniform in \(R\) for the cooling-tilt normalizer or the cooled component tail is asserted.

There is a quantitative strengthening at the homogeneous critical endpoint. Write \(\Lambda_L=\{x\in\mathbb Z^3:|x|_\infty<L\}\). For a valid complete record \(\varpi\) on a finite component \(C\subseteq\Lambda_N\), define its intrinsic two-current weight and the normalized vacuum partition ratio by

\[
w_C(\varpi)=\prod_{f\in E(C)}
\frac{\beta_c^{n_{1,f}+n_{2,f}}}{n_{1,f}!n_{2,f}!},
\qquad
r_N(C)=\frac{\mathfrak Z_\varnothing(\Lambda_N\setminus C)}
{\mathfrak Z_\varnothing(\Lambda_N)}.
\]

All boundary counts are zero, and the original source set lies in \(C\). The two outside currents therefore have empty source sets. Exact component factorization gives
\(p_N(\varpi)=w_C(\varpi)r_N(C)^2/G_{\Lambda_N}(a,b)\).
There is no factor of two: \(\mathfrak Z_\varnothing\) is the current partition sum in (1), equivalently the spin partition function divided by \(2^{|V|}\). Isolated spins created by deletion contribute one under that convention.

For fixed \(C\), the ratio \(r_N(C)\) decreases as the exterior graph is enlarged. To check this, embed both graphs on a common vertex set, initially giving the additional edges coupling zero. For any edge coupling being increased, the logarithmic derivative of the ratio is \(G_{G\setminus C}(f)-G_G(f)\le0\) by GKS, with the first term zero if the edge meets \(C\). Its limit \(r_\infty(C)\) is also the critical expectation of the bounded local observable deleting every interaction incident to \(C\). The same coupling comparison gives \(G_{\Lambda_N}(a,b)\le G_c(a,b)\). Passing the fixed record atom to its actual limit yields
\(p_\infty(\varpi)=w_C(\varpi)r_\infty(C)^2/G_c(a,b)\), and hence \(p_N(\varpi)\ge p_\infty(\varpi)\) on every record contained in \(\Lambda_N\). Outside that set of records, \(p_N=0\).

Both record laws have total mass one. Thus their positive discrepancy inside the box equals the limiting mass outside it. With total variation defined as the supremum over events, this proves the exact identity

\[
\boxed{
\left\|\operatorname{Law}_{\mathbb P_{\Lambda_N,\beta_c}^{ab,\varnothing}}
(\mathscr R_a)
-\operatorname{Law}_{\mathbb P_{\beta_c}^{ab,\varnothing}}
(\mathscr R_a)\right\|_{\rm TV}
=\mathbb P_{\beta_c}^{ab,\varnothing}(C_a\not\subseteq\Lambda_N).}
\tag{15e}
\]

The accepted pair reflected screen in [Collision-component escape, equation (6)](../work/collision-component-escape.md#the-reflected-screen-used-here) bounds the finite-box source-component hitting mass by \(2\sum_{k=1}^6G_c(a-\theta_kb)\), where the six reflections are in the faces at distance \(L\). Choose a fixed \(C_0\) containing the rescaled original sources and window. For \(L\ge2C_0R+1\), the six displacements have sup norm at least \(L\). The critical infrared bound, (15c), and \(G_{\Lambda_N}(a,b)\to G_c(a,b)\) therefore pass that screen to the actual critical law and give

\[
\begin{aligned}
\mathbb P_{\beta_c}^{ab,\varnothing}(C_a\not\subseteq\Lambda_L)
&\le\min\left\{1,\frac{12K_{\rm IR}}{L\,G_c(a,b)}\right\}
\le\min\{1,CR^2/L\},\\
\left|\mathbb E_{\Lambda_L,\beta_c}^{ab,\varnothing}N_{W_R}
-\mathbb E_{\beta_c}^{ab,\varnothing}N_{W_R}\right|
&\le |W_R|\min\{1,CR^2/L\}\le CR^5/L,\\
\left|\sum_{j=2}^4\mathcal N_{R,\Lambda_L}^{(j)}(0)
-\sum_{j=2}^4\mathcal N_R^{(j)}(0)\right|
&\le CR^5/L.
\end{aligned}
\tag{15f}
\]

The first line uses the original critical bound \(G_c(a,b)\ge cR^{-2}\), only after the outer limit in the reflected screen. The second uses (15e) and the oscillation bound \(0\le N_{W_R}\le|W_R|\). The last averages over the unchanged pair weights, whose masses are one for each \(j\). These are polynomial outer-box approximation bounds for the actual critical leg statistic. They are not lower bounds for that statistic and do not assert a matching estimate uniformly over the cooled path.

If \(\Lambda_{R,e}\) is the original critical ordinary-leg sum in equation (14) of the charged-leg theorem, then

\[
\boxed{
a_c\sum_{e\in W_R}\Lambda_{R,e}
=\sum_{j=2}^4\mathcal N_R^{(j)}(0),
\qquad a_c=\frac{t_c}{1-t_c^2}.}
\tag{16}
\]

Thus the unresolved critical leg sum is exactly the weighted support-bridge count under the actual infinite critical current laws just identified. Equation (16) evaluates its mechanism; it supplies no lower critical estimate for that count.

## Credited same-path integral and endpoint gap

For each \(j\), integration of (12) and averaging with the original pair weights give

\[
\int_0^{\tau_R}\mathcal N_R^{(j)}(u)\,du
=\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)
\log\frac{G_c(a,b)}{G_{J(s_R)}(a,b)}.
\tag{17}
\]

This passage can also be made directly from finite boxes: (15c)--(15d) give convergence for each fixed parameter, and the bridge count is bounded by \(|W_R|\), so dominated convergence in the fixed path interval suffices. Source and window sums are finite before any growing-scale limit.

The existing [thermal barrier](../work/fourth-monotone-response.md#subcritical-ball-estimate) uses only that the second endpoint lies outside the fixed neighborhood of source 1. Its identical balls and boundary estimate therefore apply to each of the three original outer supports, with one common constant. On the unchanged staircase it gives \(G_{J(s_R)}(a,b)\le CR^{-8}\), while the standing critical lower propagator bound gives \(G_c(a,b)\ge cR^{-2}\). Consequently (17) has the credited consequence

\[
\int_0^{\tau_R}\mathcal N_R^{(j)}(u)\,du
\ge6\log R-C,
\qquad
\int_0^{\tau_R}\sum_{j=2}^4\mathcal N_R^{(j)}(u)\,du
\ge18\log R-C.
\tag{18}
\]

This is the existing same-path ordinary-pair mass loss expressed by the exact statistic in (12). It neither changes the staircase nor places that mass at \(u=0\).

A deterministic source-path argument cannot fill the endpoint gap. On a finite cycle, put the two distinct sources on the cycle. Give the sourced current multiplicity one on one source-to-source arc and zero elsewhere. Give the independent vacuum current multiplicity two on the other arc and zero elsewhere. Both current boundaries are correct, and this configuration has positive weight whenever all cycle couplings are positive. The union support is the full cycle. It has no source-to-source pivotal physical edge, although its sourced path crosses every separating cut. Removing one current copy would give a different question, which is why the physical-edge convention matters.

This single example tests only the proposed deterministic implication from path crossing to support bridges. It is not an averaged counterexample at the original cubic critical state. A polynomial lower bound in (16) would require quantitative control of how often the actual current union retains a source-separating physical support bridge in the original collar, or an independent endpoint transport estimate for that statistic. Neither is established by (18), source-path length, or ordinary connectivity alone.

## Review status

During development, a separate reader reconstructed the cavity derivative, the switching mass, the odd/even bridge characterization, and the \(\sinh J_e\cosh J_e\) factor. The bulk-bridge lead proposed the finite-cooling density and complete-record total-variation upgrade (15a)--(15d), and the research lead requested its application to the accepted current-law interface. The bulk-bridge lead subsequently proposed the critical atom domination and quantitative approximation (15e)--(15f), which the author reconstructed, including the current-partition normalization. The author read the cited peer sections and the unit's component-set result before writing these applications. The critical current existence and nonpercolation theorem and the pair reflected screen are credited inputs; no fresh ADS proof, new current-percolation assertion, or reproof of the reflected screen is claimed.

These derivations and checks are author-side development contributions. The complete saved manuscript, including all 24 tagged steps and the actual current-law upgrade, passed the [fresh nonparticipating review](pair-current-bridge-response-review.md). The research lead and the bulk-bridge lead also read the complete source and written review. The complete proof is retained in the [canonical current component](../work/pair-current-bridge-response.md#current-support-bridge-identity), with equation namespace CB. The [transfer audit](pair-current-bridge-integration-review.md) records full correspondence and the single endpoint pointer; its reviewer authored this current component, so that audit is not a new nonparticipating proof review. Only this review-status footer changed after the proof-review freeze. No shared navigation, source profile, thermal window, staircase, or commit is changed.
