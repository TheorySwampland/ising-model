# Ordinary-leg current bridge count and cooling transport

Research date: 2026-10-08. This note retains the complete current-bridge identity and the complete finite cubic test of cooling transport. The original critical ordinary-leg sum is an expected support-bridge count under actual infinite-current laws, with critical outer-box approximation error \(CR^5/L\). The finite example shows that coefficient-one transport from integrated loss to the initial response cannot follow from a cubic embedding, uniform critical initial couplings, and a complete source-excluding cut alone. This note alone did not supply a polynomial critical-endpoint lower bound.

The subsequent [polynomial critical support-bridge floor](pair-critical-bridge-floor.md) proves that every original pair's actual critical support-bridge expectation, and the unchanged weighted ordinary-leg sum, are at least \(cR^{-8}\). The charged-leg inequality then gives \(\delta_R(0;W_R)\ge cR^{-27}\) in the same collar. The finite cooling test below retains its stated scope; the later endpoint floor does not establish a nonzero continuum fourth amplitude.

Equation namespace CB belongs to the current component; namespace CU belongs to the finite-cube component. Each component retains its own local notation. Explicitly attributed unprefixed equation numbers refer to the cited external document.

## Current support-bridge identity

Research date: 2026-10-08. Baseline: `5a18681`. This note gives an exact positive representation of the ordinary two-point logarithmic response in a sourced current plus an independent vacuum current. In the original tangent-cooling coordinate, the response is exactly the expected number of physical support edges whose removal disconnects the source pair.

The identity retains the complete current normalizers and includes positive even vacuum multiplicities. At each fixed scale, accepted critical fixed-source current laws and a finite-window change of density give the actual cooled current laws. Convergence in total variation of their complete finite root-component records then identifies the response with the actual infinite-current bridge expectation. At criticality the record error is at most \(CR^2/L\) in a larger outer box of radius \(L\); no source-scale tightness or uniform cooled tail is asserted.

This identifies the statistic missing from a source-path argument: a path crossing the collar need not contain an edge pivotal in the union support. The result is a normalized mechanism identity, not a polynomial critical-endpoint lower bound. Its integrated same-path consequence below is a credited reformulation of the existing thermal barrier.

### Finite current law and physical support

Let \(H=(V,E)\) be a finite simple graph with finite ferromagnetic couplings \(J_f\ge0\). Fix vertices \(a,b\) with \(G_J(a,b)>0\), and a physical edge \(e=uv\) with \(J_e>0\). For an even vertex set \(A\), use the current notation

\[
w_J(n)=\prod_{f\in E}\frac{J_f^{n_f}}{n_f!},\qquad
\mathfrak Z_A(J)=\sum_{\partial n=A}w_J(n),\qquad
G_J(A)=\frac{\mathfrak Z_A(J)}{\mathfrak Z_\varnothing(J)}.
\tag{CB1}
\]

Repeated spin labels cancel modulo two. In particular, set \(A=\{a\}\mathbin\triangle\{b\}\), and write \(G_J(a,b)=G_J(A)\). Let \(\mathbb P_J^{A,\varnothing}\) be the probability law of two independent currents \(n_1,n_2\) with respective boundaries \(A,\varnothing\), normalized by \(\mathfrak Z_A(J)\mathfrak Z_\varnothing(J)\).

Let \(\mathscr U(n_1,n_2)\) be the simple physical support graph, with edge set \(\{f:n_{1,f}+n_{2,f}>0\}\). For \(a\ne b\), its sourced current already connects \(a\) to \(b\). Define

\[
\mathcal B_e(a,b)
=\{a\not\leftrightarrow b\text{ in }\mathscr U(n_1,n_2)\setminus\{e\}\}.
\tag{CB2}
\]

Thus \(e\) is an \(a\)--\(b\) pivotal edge of the physical support, not merely a bridge in an unrelated component. The operation removes the whole physical edge, including every current copy on it. It does not remove one unit of multiplicity. If \(a=b\), define \(\mathcal B_e(a,a)=\varnothing\); then all response identities below vanish.

### Exact edge cavity and switching

Delete only \(e\), and denote the resulting current sums and spin expectations by a superscript or subscript zero. Put

\[
t=\tanh J_e,\qquad E_e=\{u,v\},\qquad
g=G_0(A),\quad h=G_0(A\mathbin\triangle E_e),\quad
\gamma=G_0(u,v).
\tag{CB3}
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
\tag{CB4}
\]

Here all deleted-background quantities are fixed when \(J_e\) varies. Differentiation yields

\[
\partial_{J_e}\log G_J(a,b)
=\frac{(1-t^2)(h-g\gamma)}{(g+th)(1+t\gamma)}.
\tag{CB5}
\]

The deleted background need not connect the source pair; \(g=0\) is allowed. The original assumption \(G_J(a,b)>0\) makes the denominator in (CB5) positive.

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
\tag{CB6}
\]

The full undivided mass of those source pairs is \((\mathfrak Z_\varnothing^0)^2h\). Subtracting (CB6) gives the exact disconnected mass

\[
\sum_{\substack{\partial m_1=A\mathbin\triangle E_e\\
\partial m_2=\varnothing}}
w_0(m_1)w_0(m_2)
\mathbf1_{\{u\not\leftrightarrow v\text{ in }m_1+m_2\}}
=(\mathfrak Z_\varnothing^0)^2(h-g\gamma).
\tag{CB7}
\]

When the four vertices are distinct, (CB7) is exactly the sum of the two crossed source-partition masses \(\{a,u\}\mid\{b,v\}\) and \(\{a,v\}\mid\{b,u\}\). Formula (CB6), and hence (CB7), also covers a probe incident to one source or equal to \(ab\). For example, if \(e=ab\), then \(h=1\), \(g=\gamma\), and the disconnected mass is \((\mathfrak Z_\varnothing^0)^2(1-\gamma^2)\). If \(a=b\), then \(g=1\), \(h=\gamma\), and (CB7) is zero.

### The support-bridge numerator

Suppose first that \(a\ne b\) and \(\mathcal B_e(a,b)\) occurs. In the union support with \(e\) removed, take the component containing \(a\). The only occupied physical edge of the original union crossing its boundary is \(e\), and it separates \(a\) from \(b\). Source parity across this component gives

\[
n_{1,e}\text{ odd},\qquad n_{2,e}\text{ even}.
\tag{CB8}
\]

Removing those multiplicities leaves current boundaries \(A\mathbin\triangle E_e,\varnothing\), with \(u,v\) disconnected in the remaining union.

Conversely, take any pair in (CB7), add an odd positive multiplicity on \(e\) to the first current, and add an arbitrary even multiplicity there to the second. The two components containing \(u\) and \(v\) have even \(A\mathbin\triangle E_e\) parity. Since they contain exactly one endpoint of \(e\) each, each contains an odd number of the original two sources. They therefore contain one of \(a,b\) each. Adding \(e\) connects them, and removing it again disconnects \(a,b\). This proves the required equivalence, including probes meeting a source.

The even vacuum multiplicity in (CB8) may be positive. Its complete sum is \(\cosh J_e\), not one. The odd sourced multiplicities sum to \(\sinh J_e\). Consequently the exact bridge numerator is

\[
\sinh J_e\cosh J_e\,
(\mathfrak Z_\varnothing^0)^2(h-g\gamma).
\tag{CB9}
\]

Divide by the complete normalizer in (CB4). This proves

\[
\mathbb P_J^{A,\varnothing}(\mathcal B_e(a,b))
=\frac{t(h-g\gamma)}{(g+th)(1+t\gamma)}.
\tag{CB10}
\]

Combining (CB5) and (CB10) gives the finite normalized identity

\[
\boxed{
\partial_{J_e}\log G_J(a,b)
=\frac{1-t_e^2}{t_e}
\mathbb P_J^{A,\varnothing}(\mathcal B_e(a,b)),
\qquad t_e=\tanh J_e>0.}
\tag{CB11}
\]

Both currents and their coupling field in (CB11) are the original ones at the displayed parameter. The vacuum subtraction has not been dropped: switching turns it into the disconnected mass in (CB7).

### Original collar and tangent coordinate

Return to the original source-excluding collar \(W_R\) and the unchanged path in [Charged-leg response](parity-charged-leg-response.md#the-unchanged-thermal-path). At fixed \(R\), work first in a finite free box containing the collar, every source, and a fixed connecting path. Let

\[
N_{W_R}(a,b)=\sum_{e\in W_R}\mathbf1_{\mathcal B_e(a,b)}.
\]

In tangent cooling, \(t_e(u)=t_e(0)e^{-u}\) on \(W_R\), and \(-\partial_uJ_e=t_e/(1-t_e^2)\). Summing (CB11) cancels this coefficient exactly:

\[
\boxed{
-\partial_u\log G_{\Lambda,J(u)}(a,b)
=\mathbb E_{\Lambda,J(u)}^{A,\varnothing}N_{W_R}(a,b).}
\tag{CB12}
\]

For physical cooling \(J_e(s)=\beta_c-s\) on the window, put \(a(s)=\tfrac12\sinh(2(\beta_c-s))\). The equivalent statement is

\[
-\partial_s\log G_{\Lambda,J(s)}(a,b)
=a(s)^{-1}
\mathbb E_{\Lambda,J(s)}^{A,\varnothing}N_{W_R}(a,b).
\tag{CB13}
\]

There is no averaging of ordinary path length or total current multiplicity on the right of (CB12).

Use the exact original normalized profile weights \(\rho_{i,R}\) from the charged-leg theorem. For \(j=2,3,4\), define the finite-volume average

\[
\mathcal N_{R,\Lambda}^{(j)}(u)
=\sum_{a\in S_{1,R}}\sum_{b\in S_{j,R}}
\rho_{1,R}(a)\rho_{j,R}(b)
\mathbb E_{\Lambda,J(u)}^{ab,\varnothing}N_{W_R}(a,b).
\tag{CB14}
\]

The source pair is not reweighted by \(G(a,b)\). Each current law inside the sum has its own exact \(\mathfrak Z_{ab}\mathfrak Z_\varnothing\) normalizer. The remaining two source weights in the original fourfold mixture sum to one, which is why (CB14) is precisely the pair marginal appearing in its leg-response sum.

At fixed \(R,u,a,b,e\), the derivative on the left of (CB11) is the bounded local spin expression

\[
\partial_{J_e}\log G_J(a,b)
=\frac{\langle\sigma_a\sigma_b\sigma_u\sigma_v\rangle_J
-G_J(a,b)G_J(u,v)}{G_J(a,b)}.
\tag{CB15}
\]

The original critical state and its prescribed finite-window tilts are the fixed-scale limits of free boxes. All moments in (CB15) converge. Their limiting denominator is positive; along a compact part of the original path a fixed finite connecting path supplies a positive lower bound. The next argument identifies the corresponding limit with an actual current event, rather than only a limit of its probabilities.

### Actual current record at fixed scale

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
\tag{CB15a}
\]

Only finitely many current counts occur in this density, and each is a finite integer almost surely. Thus its strict positivity and positive expectation require no infinite product. In a finite box the identical density relation is immediate from the two current weights, with expectation taken in that box. Moreover \(L_J=L_J^{(1)}L_J^{(2)}\), and the critical pair is independent. Its normalizer therefore factors into the two one-current expectations. The law in (CB15a) is the product of the two individually tilted current laws, not a new dependence between current colors.

For any fixed finite edge set \(F\), apply the accepted critical total-variation convergence on \(F\cup W_R\). Multiplication by the bounded finite-edge function \(L_J\) preserves convergence of these finite measures. Their total masses converge to the strictly positive \(Z_{A,J}^{\rm tilt}\); division by these masses consequently gives

\[
\boxed{
\mathbb P_{\Lambda,J}^{A,\varnothing}\big|_F
\longrightarrow
\mathbb P_J^{A,\varnothing}\big|_F
\quad\text{in total variation}.}
\tag{CB15b}
\]

In particular (CB15a) constructs the actual cooled free-exhaustion current pair. Absolute continuity with respect to the critical pair preserves the almost-sure finiteness of every union component. Local source parities are preserved as well. The finite union component rooted at \(a\) therefore contains \(b\) when \(a\ne b\); the physical root is still retained when \(a=b\).

Let \(\mathscr R_a\) be the complete root record consisting of its finite vertex set \(C_a\), both exact current arrays on all edges internal to \(C_a\), and the fact that every boundary-crossing edge has count zero in both colors. These records form a countable set: the lattice has countably many finite vertex sets, and each finite internal edge set has countably many integer arrays. A valid fixed record is a finite cylinder event. Its internal union must connect exactly its stated vertices, its internal counts are specified, and its finitely many boundary counts are zero. Those conditions certify the full component without inspecting a remote edge.

It follows from (CB15b) that the probability of every record atom converges. The finite-box record probabilities sum to one. So do the limiting record probabilities, because the actual limiting root component is finite almost surely. If these atom probabilities are \(p_\Lambda(r)\) and \(p(r)\), the elementary countable-space identity
\(\sum_r|p_\Lambda(r)-p(r)|=2-2\sum_r\min\{p_\Lambda(r),p(r)\}\), with the minimum dominated by \(p(r)\), proves

\[
\boxed{
\operatorname{Law}_{\mathbb P_{\Lambda,J}^{A,\varnothing}}(\mathscr R_a)
\longrightarrow
\operatorname{Law}_{\mathbb P_J^{A,\varnothing}}(\mathscr R_a)
\quad\text{in total variation}.}
\tag{CB15c}
\]

This is convergence of complete internal records, not only of their component vertex sets. The critical component-set argument in [Collision-component escape](collision-component-escape.md#a-critical-component-set-law) by itself did not assert that stronger conclusion; here it follows from the accepted actual current law, finite components, and the countable atom argument.

The support-bridge event for any physical edge is measurable from this root record. An edge outside the root component is not pivotal for \(a,b\); for an edge inside it, the exact internal support determines whether removal disconnects them. Also \(0\le N_{W_R}\le|W_R|\). Therefore (CB15c), together with the local spin limit in (CB15), passes the finite identity to the actual critical and cooled laws:

\[
\boxed{
-\partial_u\log G_{J(u)}(a,b)
=\mathbb E_{J(u)}^{A,\varnothing}N_{W_R}(a,b),
\qquad
\mathcal N_R^{(j)}(u)
=\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)
\mathbb E_{J(u)}^{ab,\varnothing}N_{W_R}(a,b)
=\lim_{\Lambda}\mathcal N_{R,\Lambda}^{(j)}(u).}
\tag{CB15d}
\]

The original pair-label sum is finite at fixed \(R\), so it passes through this limit with its unchanged weights. Every statement in (CB15a)--(CB15d) fixes the sources, window, and parameter before exhaustion. No estimate uniform in \(R\) for the cooling-tilt normalizer or the cooled component tail is asserted.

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
There is no factor of two: \(\mathfrak Z_\varnothing\) is the current partition sum in (CB1), equivalently the spin partition function divided by \(2^{|V|}\). Isolated spins created by deletion contribute one under that convention.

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
\tag{CB15e}
\]

The accepted pair reflected screen in [Collision-component escape, equation (6)](collision-component-escape.md#the-reflected-screen-used-here) bounds the finite-box source-component hitting mass by \(2\sum_{k=1}^6G_c(a-\theta_kb)\), where the six reflections are in the faces at distance \(L\). Choose a fixed \(C_0\) containing the rescaled original sources and window. For \(L\ge2C_0R+1\), the six displacements have sup norm at least \(L\). The critical infrared bound, (CB15c), and \(G_{\Lambda_N}(a,b)\to G_c(a,b)\) therefore pass that screen to the actual critical law and give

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
\tag{CB15f}
\]

The first line uses the original critical bound \(G_c(a,b)\ge cR^{-2}\), only after the outer limit in the reflected screen. The second uses (CB15e) and the oscillation bound \(0\le N_{W_R}\le|W_R|\). The last averages over the unchanged pair weights, whose masses are one for each \(j\). These are polynomial outer-box approximation bounds for the actual critical leg statistic. They are not lower bounds for that statistic and do not assert a matching estimate uniformly over the cooled path.

If \(\Lambda_{R,e}\) is the original critical ordinary-leg sum in equation (14) of the charged-leg theorem, then

\[
\boxed{
a_c\sum_{e\in W_R}\Lambda_{R,e}
=\sum_{j=2}^4\mathcal N_R^{(j)}(0),
\qquad a_c=\frac{t_c}{1-t_c^2}.}
\tag{CB16}
\]

Thus the unresolved critical leg sum is exactly the weighted support-bridge count under the actual infinite critical current laws just identified. Equation (CB16) evaluates its mechanism; it supplies no lower critical estimate for that count.

### Credited same-path integral and endpoint gap

For each \(j\), integration of (CB12) and averaging with the original pair weights give

\[
\int_0^{\tau_R}\mathcal N_R^{(j)}(u)\,du
=\sum_{a,b}\rho_{1,R}(a)\rho_{j,R}(b)
\log\frac{G_c(a,b)}{G_{J(s_R)}(a,b)}.
\tag{CB17}
\]

This passage can also be made directly from finite boxes: (CB15c)--(CB15d) give convergence for each fixed parameter, and the bridge count is bounded by \(|W_R|\), so dominated convergence in the fixed path interval suffices. Source and window sums are finite before any growing-scale limit.

The existing [thermal barrier](fourth-monotone-response.md#subcritical-ball-estimate) uses only that the second endpoint lies outside the fixed neighborhood of source 1. Its identical balls and boundary estimate therefore apply to each of the three original outer supports, with one common constant. On the unchanged staircase it gives \(G_{J(s_R)}(a,b)\le CR^{-8}\), while the standing critical lower propagator bound gives \(G_c(a,b)\ge cR^{-2}\). Consequently (CB17) has the credited consequence

\[
\int_0^{\tau_R}\mathcal N_R^{(j)}(u)\,du
\ge6\log R-C,
\qquad
\int_0^{\tau_R}\sum_{j=2}^4\mathcal N_R^{(j)}(u)\,du
\ge18\log R-C.
\tag{CB18}
\]

This is the existing same-path ordinary-pair mass loss expressed by the exact statistic in (CB12). It neither changes the staircase nor places that mass at \(u=0\).

A deterministic source-path argument cannot fill the endpoint gap. On a finite cycle, put the two distinct sources on the cycle. Give the sourced current multiplicity one on one source-to-source arc and zero elsewhere. Give the independent vacuum current multiplicity two on the other arc and zero elsewhere. Both current boundaries are correct, and this configuration has positive weight whenever all cycle couplings are positive. The union support is the full cycle. It has no source-to-source pivotal physical edge, although its sourced path crosses every separating cut. Removing one current copy would give a different question, which is why the physical-edge convention matters.

This single example tests only the proposed deterministic implication from path crossing to support bridges. It is not an averaged counterexample at the original cubic critical state. A polynomial lower bound in (CB16) would require quantitative control of how often the actual current union retains a source-separating physical support bridge in the original collar, or an independent endpoint transport estimate for that statistic. Neither is established by (CB18), source-path length, or ordinary connectivity alone.

### Review status

During development, a separate reader reconstructed the cavity derivative, the switching mass, the odd/even bridge characterization, and the \(\sinh J_e\cosh J_e\) factor. The bulk-bridge lead proposed the finite-cooling density and complete-record total-variation upgrade (CB15a)--(CB15d), and the research lead requested its application to the accepted current-law interface. The bulk-bridge lead subsequently proposed the critical atom domination and quantitative approximation (CB15e)--(CB15f), which the author reconstructed, including the current-partition normalization. The author read the cited peer sections and the unit's component-set result before writing these applications. The critical current existence and nonpercolation theorem and the pair reflected screen are credited inputs; no fresh ADS proof, new current-percolation assertion, or reproof of the reflected screen is claimed.

These derivations and checks are author-side development contributions. The complete [current proof source](../msg/pair-current-bridge-response.md), including all 24 tagged steps and the actual current-law upgrade, passed the [fresh nonparticipating review](../msg/pair-current-bridge-response-review.md). The research lead and the bulk-bridge lead also read the complete source and written review. This component retains that full proof, with equation namespace CB and destination-relative links. The [transfer audit](../msg/pair-current-bridge-integration-review.md) records full correspondence and the single endpoint pointer; its reviewer authored this current component, so that audit is not a new nonparticipating proof review.

## Finite cubic transport counterexample

Research date: 2026-10-08. A single induced cubic graph with all initial couplings equal to \(\beta_c(\mathbb Z^3)\) disproves the proposed tangent-cooling monotonicity \(\delta(u)\le\delta(0)\). The cooled edges form a complete source-separating cut and touch none of the four fixed source marks. Exact star summation shows \(\delta'(u)>0\) throughout the interval in which those couplings decrease from \(\beta_c\) to \(\beta_c/2\).

This is a finite-graph test of a structure-only transport shortcut. It is not a counterexample for the particular infinite-volume critical state and its prescribed macroscopic collar, and it supplies no new lower bound for that original endpoint problem.

### Cubic graph and fixed source

Let \(C=\{0,1\}^3\), with its twelve nearest-neighbor cube edges, and write

\[
o=(0,0,0),\qquad z=(1,1,1),\qquad
v_1=(1,0,0),\quad v_2=(0,1,0),\quad v_3=(0,0,1).
\tag{CU1}
\]

Add four source leaves

\[
x_1=(-1,0,0),\qquad x_2=(2,1,1),\qquad
x_3=(0,2,0),\qquad x_4=(0,0,2).
\tag{CU2}
\]

Take the induced nearest-neighbor graph on \(C\cup\{x_1,x_2,x_3,x_4\}\), with free boundary and zero field. The added edges are exactly \(x_1o\), \(x_2z\), \(x_3v_2\), and \(x_4v_3\). All four source sites are leaves, and every present edge initially has coupling \(\beta_c\). This is a finite positive subgraph of the cubic lattice, not a fully coupled infinite critical background.

The four marks can be realized by four fixed nonnegative smooth profiles supported in disjoint balls of radius less than \(1/4\) about the points (CU2), each taking value one at its center. At lattice scale one and common normalization one, the four independently smeared observables are exactly \(\sigma_{x_i}\). The profiles and their weights remain fixed during cooling. The two additional leaves \(x_3,x_4\) retain the four-source setting but do not affect \(G_{12}=\langle\sigma_{x_1}\sigma_{x_2}\rangle\): summing a zero-field leaf contributes a spin-independent factor.

Cool only

\[
W=\{ov_1,ov_2,ov_3\}.
\tag{CU3}
\]

This set touches none of the four source marks. It is the complete edge boundary of \(\{x_1,o\}\) in the graph, so deleting it separates \(x_1\) from each other source. In particular, source exclusion and complete separation are both satisfied. No claim identifies this three-edge cut with the original growing collar \(W_R\).

### Exterior constant

Remove \(o\) from the cube and let \(\langle\cdot\rangle_\circ\) denote the zero-field free Ising law on the resulting seven-vertex graph, with all nine remaining cube couplings fixed at \(\beta_c\). The source leaves have already been summed out. Coordinate permutations preserve this punctured cube, permute \(v_1,v_2,v_3\), and fix \(z\). Define

\[
\rho=\langle\sigma_{v_1}\sigma_{v_2}\rangle_\circ,
\qquad
g=\langle\sigma_{v_1}\sigma_z\rangle_\circ,
\qquad
H=\langle\sigma_{v_1}\sigma_{v_2}\sigma_{v_3}\sigma_z\rangle_\circ,
\qquad
\kappa=\frac{H}{3g}.
\tag{CU4}
\]

Every correlation between two distinct \(v_i\) is \(\rho\), and every correlation between \(v_i\) and \(z\) is \(g\). Connectivity and positive couplings give \(\rho,g>0\). GKS and the accepted zero-field four-spin pairing inequality give

\[
\rho g\le H\le3\rho g,
\qquad
0<\rho/3\le\kappa\le\rho\le1.
\tag{CU5}
\]

For the upper inequality, the three pairings each contribute \(\rho g\). The pairing inequality and its repeated-label convention are retained in [the Gaussian spin-moment input](line-moment-bound.md#gaussian-bound-for-each-color); only the four distinct vertices in (CU4) are used here. No explicit numerical evaluation of the exterior correlations is needed.

### Exact star summation

Put \(t_c=\tanh\beta_c\). Let all three edges in \(W\) have coupling \(J>0\), with \(t=\tanh J\), and leave every other graph edge at \(\beta_c\). Relative to the punctured-cube law and an independent uniform spin at \(o\), the nonconstant star factor is

\[
\prod_{i=1}^3(1+t\sigma_o\sigma_{v_i}).
\tag{CU6}
\]

Its mean is \(1+3\rho t^2\). Multiplying by \(\sigma_o\sigma_z\) before averaging leaves the odd powers of \(t\), with numerator \(3gt+Ht^3\). The common \(\cosh^3J\) factor cancels in the normalized correlation. The two fixed source-leaf edges each contribute one factor \(t_c\). Therefore the full finite-graph two-point function is exactly

\[
\boxed{
G_{12}(J):=\langle\sigma_{x_1}\sigma_{x_2}\rangle_J
=t_c^2\frac{3gt+Ht^3}{1+3\rho t^2}
=3g t_c^2\,t\frac{1+\kappa t^2}{1+3\rho t^2}.}
\tag{CU7}
\]

All dependence on the cooled couplings is displayed in (CU7). The exterior constants \(\rho,g,H,\kappa\) are fixed throughout the change. In particular the denominator is retained exactly.

### Tangent response

Use the same tangent-cooling coordinate as in the original problem:

\[
t(u)=t_c e^{-u},\qquad
J(u)=\operatorname{arctanh}(t_c e^{-u}),\qquad
0\le u\le u_*:=\log\frac{\tanh\beta_c}{\tanh(\beta_c/2)}.
\tag{CU8}
\]

Thus the graph is uniformly critical at \(u=0\), the three selected couplings lie in \([\beta_c/2,\beta_c]\), and all other couplings remain fixed. The complete logarithmic pair response for this cut is

\[
\begin{aligned}
\delta_{12}(u;W)
&=-\frac{d}{du}\log G_{12}(J(u))
=\frac{t(u)}{1-t(u)^2}
\sum_{e\in W}\partial_{J_e}\log G_{12}(J(u))\\
&=1+\frac{2\kappa t(u)^2}{1+\kappa t(u)^2}
-\frac{6\rho t(u)^2}{1+3\rho t(u)^2}.
\end{aligned}
\tag{CU9}
\]

This derivative changes all three selected couplings together; the fixed source-leaf factors in (CU7) contribute no derivative.

Set \(x=\kappa t(u)^2\) and \(y=3\rho t(u)^2\). Since \(x'=-2x\) and \(y'=-2y\), differentiation gives

\[
\boxed{
\delta_{12}'(u;W)
=4\left[\frac{y}{(1+y)^2}-\frac{x}{(1+x)^2}\right]>0,
\qquad 0\le u\le u_*.}
\tag{CU10}
\]

For the strict sign, (CU5) gives \(0<x\le\rho t^2<y\). The already used cubic-to-square-lattice critical comparison gives \(t_c\le\sqrt2-1<1/2\); its accepted use is recorded in [the earlier critical coupling calibration](../msg/critical-shell-response.md#curvature-calibration). Hence \(y\le3t_c^2<3/4<1\). The function \(r\mapsto r/(1+r)^2\) has derivative \((1-r)/(1+r)^3>0\) on \((0,1)\), proving (CU10) without a numerical scan. The same formula also gives \(0<\delta_{12}(u;W)<1\): its lower bound is at least \((1-y)/(1+y)>0\), and \(y>x\) gives the upper bound.

Consequently, for every \(u\in(0,u_*]\),

\[
\boxed{
\delta_{12}(u;W)>\delta_{12}(0;W),\qquad
\log\frac{G_{12}(J(0))}{G_{12}(J(u))}
>u\,\delta_{12}(0;W).}
\tag{CU11}
\]

Equivalently, \(u\mapsto\log G_{12}(J(u))\) is strictly concave on this interval, rather than satisfying the convexity that would force the tangent response to decrease. The naive transport of a mean logarithmic loss to the initial derivative with coefficient one fails on this graph.

### Three-leg response

The same graph gives the corresponding failure for the three ordinary legs from \(x_1\). Multiplying the star factor (CU6) by \(\sigma_o\sigma_{v_2}\) gives the linear coefficient \(1+2\rho\) and cubic coefficient \(\rho\); coordinate symmetry gives the same expression with \(v_3\). Including the two fixed source-leaf factors yields

\[
\begin{aligned}
G_{13}(J)=G_{14}(J)
&=t_c^2\,t\frac{1+2\rho+\rho t^2}{1+3\rho t^2}\\
&=t_c^2(1+2\rho)\,t
\frac{1+\kappa_{\mathrm{leaf}}t^2}{1+3\rho t^2},
\qquad
\kappa_{\mathrm{leaf}}=\frac{\rho}{1+2\rho}\in(0,\rho).
\end{aligned}
\tag{CU12}
\]

For each of these two legs, the response formulas (CU9)--(CU10) hold with \(\kappa\) replaced by \(\kappa_{\mathrm{leaf}}\). Their derivatives are therefore strictly positive on the same entire interval, since again \(0<x<y<1\). Consequently, setting \(P(u)=\prod_{j=2}^4G_{1j}(J(u))\),

\[
\boxed{
\delta_{\mathrm{star}}(u;W):=-\frac{d}{du}\log P(u)
=\sum_{j=2}^4\delta_{1j}(u;W),
\qquad
\delta_{\mathrm{star}}'(u;W)>0,
\qquad
\log\frac{P(0)}{P(u)}>u\,\delta_{\mathrm{star}}(0;W)
\quad(0<u\le u_*).}
\tag{CU13}
\]

Thus the coefficient-one endpoint transport fails for the three-leg sum itself on this single graph. This remains a finite calibration of that structural shortcut, with the same scope restriction as the pair example.

### Scope and review

The failure is present with uniform critical initial couplings, cubic embedding, fixed physical source leaves, and a complete source-excluding cooled cut. Those structural conditions alone therefore do not imply \(\delta'(u)\le0\) or \(\delta(u)\le\delta(0)\). The statement does not exclude a quantitatively controlled increase, nor a theorem using additional structure of the actual infinite critical state and its fixed thick collar.

No cooling path or source profile in the original research problem is replaced by this calibration. No conclusion is drawn about the size of its critical ordinary-leg response. This note treats one graph by exact symbolic summation and inequalities, without a finite catalog, numerical scan, isolated Gram sector, or new endpoint criterion.

The compact-contact lane derived the graph and normalized star formula. The bulk-bridge lead requested the completed single-example proof and its source-exclusion and scope qualifications, and derived the extension to the three-leg sum in (CU12)--(CU13); the compact-contact lane checked and incorporated that extension. The complete [cube proof source](../msg/pair-cut-response-nonmonotonicity.md), including all 13 tagged equations and the three-leg extension, passed the [fresh nonparticipating review](../msg/pair-cut-response-nonmonotonicity-review.md). The research lead and the bulk-bridge lead also read the complete source and written review. This component retains that full proof, with equation namespace CU and destination-relative links. The [transfer audit](../msg/pair-current-bridge-integration-review.md) records full correspondence and the single endpoint pointer; its reviewer authored the other, current component, and had independently reviewed this cube proof.
