# Boundary-screened deletion response in the original critical model

Ising 3.3.1. Research date: 2026-10-07. Read-only baseline: `e51eef63b1cb869c7d8d9c64b97d4762eaa749e9`. The original O1--O5 conjunction remains open.

## Research decision

The preceding two batches tested the sensitivity of an arbitrary-coupling transport lower certificate. They did not supply the missing critical contact estimate. This continuation returns to the actual free-deletion response, with its original spin and current laws. A deletion supported inside a region can be screened by that region's boundary. Complete-component factorization gives a boundary-VERTEX kernel, sharper than an edge-interpolation envelope. In the actual critical cubic model this replaces a volume cost by a surface cost, both for far-source amplitudes and for a complete first-exit record. A separate source-contracted bound retains source mass inside the region.

The screening mechanism is an elementary finite-graph consequence of existing current and GKS identities; no literature-wide priority is claimed. The new application preserves the original critical normalization, arbitrary pre-existing finite edge deletions and the finite-volume/far-source limit order. There is no positive limiting fourth defect, no comparable-scale contraction and no claim of full field convergence.

[Source record](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/screened-deletion-response.json) | [Exact checker](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_screened_deletion_response.py) | [Self-review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-screened-deletion-response.md)

## 1. Finite exterior screening with both source labels outside

Let H be a finite free zero-field pair ferromagnet, with finite nonnegative dimensionless couplings J_e. For a set L of edges, G_H^L denotes the spin covariance after setting exactly those couplings to zero; the vertex set is unchanged. Vertex deletion H minus U instead removes U and its incident edges, with free boundary. All source weights on surviving vertices retain their original values.

For a vertex set U define its edge cut F=partial_E U and its inner vertex boundary in the L-deleted graph,

\[
 B_L(U)=\{u\in U:\exists v\notin U,\ uv\notin L,\ J_{uv}>0\}.
 \tag{1}
\]

Let K be ANY edge set contained in E_H(U). Let x,z be outside U. There is no disjointness requirement between L and K, or between L and the screen F.

**Theorem 1.** With the superscripts interpreted as edge deletion,

\[
\boxed{\begin{aligned}
0\le G_H^L(x,z)-G_H^{L\cup K}(x,z)
&\le G_H^L(x,z)-G_{H\setminus U}^L(x,z)\\
&\le\sum_{u\in B_L(U)}G_H^L(x,u)G_H^L(u,z)\\
&\le\sum_{u\in B_\varnothing(U)}G_H(x,u)G_H(u,z).
\end{aligned}}
\tag{2}
\]

The intermediate free-deleted covariance equals G_H^{L union F}(x,z). The inequality does not equate the law with K deleted to the law with F deleted. It is valid on disconnected graphs, with zero couplings and with x=z.

### 1.1 The screen encloses all further modifications

Removing F isolates U. Any additional changes to interactions strictly inside U are invisible to observables supported outside U: the independent interior spin partition cancels from their expectation. Thus

\[
G_H^{L\cup F\cup K}(x,z)=G_H^{L\cup F}(x,z)
=G_{H\setminus U}^L(x,z).
\tag{3}
\]

Ordinary GKS under coupling removal then gives the first two comparisons in (2). This argument allows arbitrarily many deleted edges inside U and arbitrary finite L outside it. It does not fix interior spins to plus or assume conditional independence without the cut.

### 1.2 The boundary-vertex estimate from a complete current component

Work for the moment in the graph H^L and write G for its covariance. When G(x,z)>0, let Q_xz be the law of the full marked component of an xz-sourced current and an independent vacuum current. Both source marks are retained, including x=z. For an induced vertex set A let Z(A) be the VACUUM CURRENT partition, W(A)=Z(A)^2. In particular Z_spin(A)=2^{|A|}Z(A), and all cosh factors are present in Z.

Let B_xz(C) be the raw weight of a sourced-plus-vacuum pair on C whose marked component spans C. It is zero unless C contains both physical marks, including the repeated mark convention. Exact complete-component factorization gives

\[
Q_{xz,H}(C)=\frac{B_{xz}(C)W(H\setminus C)}{W(H)G_H(x,z)}.
\tag{4}
\]

Every crossing current count is zero in both copies. Hence the factorization retains every integer multiplicity, rather than only a parity graph. Vacuum partitions are vertex-set log-supermodular. A direct finite proof is to write the one-vertex ratio Z(A union {v})/Z(A) as E_A cosh(sum_{u in A} J_vu sigma_u). Its product expansion has nonnegative even-spin coefficients; enlarging A increases each old even correlation by GKS and adds nonnegative factors and terms. Thus one-vertex ratios increase, giving log-supermodularity, and the same holds for W.

Put D=H minus U. For C contained in D this implies

\[
\frac{W(H\setminus C)}{W(H)}
\le\frac{W(D\setminus C)}{W(D)}.
\]

Sum (4) over such C to obtain

\[
Q_{xz,H}(C\subset D)\le\frac{G_D(x,z)}{G_H(x,z)}.
\tag{5}
\]

This proof does not divide by G_D; if that correlation is zero the left side is zero. If G_H(x,z)=0, all covariances in the loss in (2) are zero by GKS, so (2) is immediate. For x=z, the loss is zero; the repeated marked component still obeys the formulas.

A connected marked component rooted at x outside U hits U if and only if it hits B_L(U). It must first enter U across a surviving cut edge. Finite switching gives the one-visit identity

\[
Q_{xz,H}(u\in C)=\frac{G_H(x,u)G_H(u,z)}{G_H(x,z)}.
\tag{6}
\]

This is ADC, arXiv:1912.07973v4, Appendix A.2 (A.10), used only as a finite-graph identity. The complete-component formula is its Appendix A.1. Combining (5), the boundary hitting union bound and (6) proves the third line of (2). GKS proves its last line. No samplewise comparison of physical and independently augmented two-cluster events is used.

### 1.3 An independent edge-kernel envelope

There is also the finite interpolation bound

\[
0\le G_H^L(x,z)-G_H^{L\cup K}(x,z)
\le\sum_{uv\in F\setminus L}J_{uv}
 [G_H^L(x,u)G_H^L(z,v)+G_H^L(x,v)G_H^L(z,u)].
\tag{7}
\]

For one edge with varying coupling s, direct finite differentiation yields the covariance of sigma_x sigma_z and sigma_u sigma_v. GKS bounds it below by zero; the finite Lebowitz inequality bounds it above by the two crossed products. All interpolated covariances are at most their values in H^L. Integrating from J_uv to zero and adding the edge losses proves (7), after (3). This provides a separate analytic screen without assuming a current-support FKG property. The sharper vertex kernel (2), rather than (7), is used below. There is no assertion that the two kernels have a universal ordering.

## 2. A whole-source screen retaining interior source mass

Let w>=0 be nonzero. In each graph use the same coefficients, restricting them only for vertex removal. Write V_H^L(w)=E_H^L(sum w_x sigma_x)^2 and F_H^L(x)=sum_y w_y G_H^L(x,y). Let V_{H minus U}^L(w) mean the variance of the restricted source in the genuine free exterior graph.

**Theorem 2.** For K contained in E_H(U),

\[
\boxed{\begin{aligned}
0\le V_H^L(w)-V_H^{L\cup K}(w)
&\le V_H^L(w)-V_{H\setminus U}^L(w)\\
&\le\sum_{u\in U}w_uF_H^L(u)
     +\sum_{u\in B_L(U)}F_H^L(u)^2\\
&\le\sum_{u\in U}w_uF_H(u)
     +\sum_{u\in B_\varnothing(U)}F_H(u)^2.
\end{aligned}}
\tag{8}
\]

No denominator involving the possibly weakened variance V_H^L occurs.

**Proof.** In H^L draw one full augmented marked component with its OWN pair law w_a w_b G_H^L(a,b)/V_H^L. Source contraction of the raw comparison leading to (5) gives

\[
1-\frac{V_{H\setminus U}^L}{V_H^L}
\le Q_w^L(C\cap U\ne\varnothing).
\tag{9}
\]

If the first mark a is outside U and C hits U, it hits B_L(U). Consequently

\[
Q_w^L(C\cap U\ne\varnothing)
\le Q_w^L(a\in U)+\sum_{u\in B_L(U)}Q_w^L(u\in C)
=\frac{\sum_{u\in U}w_uF_H^L(u)+\sum_{u\in B_L(U)}F_H^L(u)^2}{V_H^L}.
\tag{10}
\]

The first term is the ORIGINAL first-mark marginal, while the second is the contracted one-visit identity. Only one mark term is needed: when a is outside, a path into U certifies a boundary visit regardless of where the second mark lies. This does not replace either mark distribution by the one-visit probability. Multiply by V_H^L; ordinary nonnegative-source GKS bounds the internal-deletion variance below by the exterior restricted variance and gives the final comparison. This proves (8), including the case that vertex removal erases all source weights.

Omitting the first term is false when the source lies inside the screen: a disconnected two-spin component can have its internal coupling deleted while its edge boundary is empty, with a strictly positive variance loss. Nonnegative w is essential for all source contractions and the entrywise GKS domination here.

## 3. Actual critical source-scale consequence

From now on, G is the prescribed infinite-volume free, zero-field, nearest-neighbor critical Ising covariance on Z^3, J=beta_c, and Lambda_N=[-N,N]^3 intersect Z^3. Finite edge modifications are defined by free exhaustion at fixed modified edge set; equivalently by the finite local spin tilt exp(-J sum_removed sigma_u sigma_v) with its positive partition denominator. No uniqueness theorem on arbitrary random deleted domains is needed.

Fix nonzero f>=0 in C_c^infinity(R^3), w_{N,x}=f(x/N), M_N=sum w_N sigma and V_N=E M_N^2. All denominators in this section are the ORIGINAL V_N. Put chi_N=sum_{Lambda_N}G.

The existing native source estimates are

\[
V_N\ge c_f N^3\chi_N,\qquad
\sup_x F_N(x)\le C_f\chi_N,\qquad
\chi_N\le C N^2.
\tag{11}
\]

For clarity, these do not assume a critical power law. A positive plateau cube inside f gives V_N>=c_f N^3 chi_(aN) by retaining displacements in a smaller cube. ADC Theorem 5.6, at d=3 and beta=beta_c, compares chi_(aN) to chi_N for this fixed a>0. For the upper source potential, w_N is bounded with O_f(N^3) support points. MMS bounds each G(y) by the decreasing axial g(||y||_infinity); the largest sum of that radial majorant over a set of this cardinality is achieved in a centered cube of radius O_f(N). The sphere counts 24k^2+2 in infinity norm and 4k^2+2 in one norm, together with the OTHER MMS bound G(y)>=g(||y||_1), compare that radial majorant sum to a constant times chi_(C_f N). Fixed-ratio sliding absorbs C_f. Finally the native infrared bound G(y)<=C/(1+||y||_infinity) gives chi_N<=CN^2. Bounded initial N are absorbed after the source has nonzero lattice sampling.

Apply (8) in actual finite free outer boxes and FIRST exhaust the box with N,L,K,U fixed. Every covariance is a finite-spin expectation; all RHS kernels are dominated by the undeleted infinite free covariance. The resulting statement is uniform over arbitrary finite pre-existing edge sets L, arbitrary finite U, and K contained in E(U):

\[
\boxed{
0\le\frac{V_N^L-V_N^{L\cup K}}{V_N}
\le\frac{V_N^L-V_{N,\,Z^3\setminus U}^{L}}{V_N}
\le C_f\left[\frac{|U\cap\operatorname{supp}w_N|}{N^3}
        +\frac{|B_\varnothing(U)|\chi_N}{N^3}\right].}
\tag{12}
\]

The trivial bound one may be inserted. For U=y+Lambda_r, uniformly in its center and in all such edge sets,

\[
\boxed{
\frac{V_N^L-V_N^{L\cup K}}{V_N}
\le\frac{V_N^L-V_{N,\,Z^3\setminus U}^{L}}{V_N}
\le C_f\left[\frac{(r+1)^3}{N^3}
          +\frac{(r+1)^2\chi_N}{N^3}\right]
\le C_f\left[\frac{(r+1)^3}{N^3}+\frac{(r+1)^2}{N}\right].}
\tag{13}
\]

Thus every deletion enclosed by r_N=o(sqrt(N)) has a vanishing original-normalized source-variance effect, at every sufficiently large integer source scale. The sharper actual-chi_N condition is retained in (13). A union of cubes can use the sum of their volumes and boundary areas; this is an upper bound, not an additivity claim for their responses.

Equation (12) is a deterministic, uniform inequality between free modified models. It may be evaluated at a sampled finite set as a function of that set, but it does not identify the resulting modified model with the conditional spin/current law after observing that set. Nor does it bound a response normalized by V_N^L when that weakened variance is very small. It supplies no positive fourth-defect estimate.

## 4. Far-endpoint amplitudes: surface rather than volume cost

For each fixed finite edge set A define the zero-count cylinder D_A and its vacuum probability d_A. The ordinary single-current IIC at root x is denoted mu_(x infinity). Panis, arXiv:2406.15243v1, Theorem 3.1(3.1), supplies local current convergence in d>=3; only its s=t=1 case is used. Finite current reweighting and GKS give

\[
a_A(x):=\lim_{|z|\to\infty}\frac{G^A(x,z)}{G(x-z)}
=\frac{\mu_{x\infty}(D_A)}{d_A}\in[0,1],\qquad d_A>0.
\tag{14}
\]

This is the peer finite-deletion amplitude, not a newly constructed IIC. The numerator event is local: all edge counts in a fixed finite set are zero. The limit is not taken for a global connectivity event. The separate higher-dimensional one-visit assertion of Panis Proposition 3.2 is NOT used.

Also retain the established fixed-shift ratio

\[
G(z-u)/G(z-x)\longrightarrow1
\tag{15}
\]

for fixed x,u, independent of the direction to infinity. The needed proof was re-inspected in `work/fixed-endpoint-path-defect.md`, Section 4: MMS and Duminil-Copin--Panis Theorem 1.3 give c n^-2<=g(n)<=C n^-1; positive transverse quadratic transfer tests give axial log-convexity and |G(y+e)-G(y)|<=C_a n^-1 g(floor(an)). Interpolating g(floor(an)) between g(floor(lambda n)) and g(3n), with 0<lambda<a<1, yields a relative O(n^-kappa) difference for every kappa<1/3. Sum finitely many unit shifts to obtain (15). No positive spectral measure is assigned to an individual off-axis covariance, and no quantitative rate from (15) is needed below.

Take the fixed free-volume limit in (2), divide by G(x-z)>0, and THEN let z go to infinity while L,K,U,x remain fixed. For x outside U this proves

\[
\boxed{0\le a_L(x)-a_{L\cup K}(x)
\le\sum_{u\in B_L(U)}G(x-u)
\le\sum_{u\in B_\varnothing(U)}G(x-u).}
\tag{16}
\]

In particular a_emptyset=1. If U=y+Lambda_n and D=||x-y||_infinity>=2(n+1),

\[
\boxed{0\le a_L(x)-a_{L\cup K}(x)
\le\min\{1,C(n+1)^2/(1+D)\}.}
\tag{17}
\]

There are 24n^2+2 inner boundary vertices for n>=1, and one for n=0. The infrared bound proves (17). This replaces the peer DP5/DP9 bound proportional to |K| by the boundary size of an enclosing region. A tested history touching Lambda_n is enclosed by Lambda_(n+1), so its possible O(n^3) edges now incur O(n^2) at a distant root. The bound is uniform in arbitrary finite L but is an ADDITIVE amplitude difference relative to the original G, not a relative error after dividing by a_L(x).

Each fixed-parameter amplitude is defined before applying (17) to changing parameters. For n_D=D^alpha, any alpha<1/2 gives a vanishing bound. This does not assert uniform far-target convergence for a growing cylinder and does not allow x on or inside the enclosing region.

## 5. Complete first-exit records retain the improvement

Let A=x+Lambda_rho be a finite observation cube. Starting at x in a sourced current to a target outside A, test incident unexamined edges in a fixed order. Traverse the first odd edge, retaining every earlier tested-even edge, and stop on first leaving A. The trail may revisit vertices but not edges. Its prefix eta has tested set L_eta, traversed set T_eta and last endpoint v_eta. The family of prefixes is finite; after removing the used trail the residual odd vertices are the current endpoint and target, so the exploration cannot get stuck before exit.

Use the original critical coupling J and put

\[
P_\eta=(\sinh J)^{|T_\eta|}(\cosh J)^{|L_\eta\setminus T_\eta|},
\quad r_\eta=P_\eta d_{L_\eta},\quad
\Psi(A,x)=\sum_\eta r_\eta.
\tag{18}
\]

The r_eta are raw vacuum-normalized weights, not a probability distribution. The exact peer PF/RV factorization is reconstructed here. In a finite outer graph and with target z outside A,

\[
 p_\eta=r_\eta\frac{G^{L_\eta}(v_\eta,z)}{G(x,z)}.
\tag{19}
\]

All tested multiplicities are summed through sinh/cosh, and the residual sources are v_eta,z. At fixed A the free-volume and then far-target limit, using (14)--(15), gives p_eta=r_eta a_(L_eta)(v_eta) with total mass one, including zero-probability branches.

Let the remote K be contained in E(U), disjoint from E(A) union partial_E A, and suppose a_K(x)>0. Also require all exit endpoints v_eta outside U. Conditioning the SAME ordinary IIC on D_K yields the prefix law

\[
 p_\eta^K=r_\eta q(K,L_\eta)
 \frac{a_{K\cup L_\eta}(v_\eta)}{a_K(x)},
\quad q(K,L)=\frac{d_{K\cup L}}{d_Kd_L}\ge1.
\tag{20}
\]

For disjoint edge sets K,L, the sign of q follows by integrating mixed derivatives of log Z_0 in their two coupling parameters. Those derivatives are sums of covariances of spin-edge products, nonnegative by GKS. Fixed finite-volume reweighting then gives the four-corner quotient, and local free exhaustion passes it to (20). This is not a postulate that arbitrary decreasing exponentials are associated.

Since 0<a_K(x)<=1, p_eta^K>=r_eta a_(K union L_eta)(v_eta). Both laws have mass exactly one, so one-sided probability total variation gives

\[
\begin{aligned}
\|p^K-p\|_{\rm TV}
&=\sum_\eta(p_\eta-p_\eta^K)_+\\
&\le\sum_\eta r_\eta
 [a_{L_\eta}(v_\eta)-a_{K\cup L_\eta}(v_\eta)]\\
&\le\sum_\eta r_\eta\sum_{u\in B_\varnothing(U)}G(v_\eta-u).
\end{aligned}
\tag{21}
\]

The second line is the prior RV4 comparison; applying the NEW screen (16) is the improvement. No lower bound for an individual branch amplitude or inverse conditioning probability enters (21). The condition a_K(x)>0 remains necessary to define p^K.

For completeness, the flux bound is Psi(A,x)<=t sum_(uv in partial_E A,u in A)G_A(x,u), t=tanh J. At finite volume differentiate log r_eta in an unused coupling: it is G_(H minus L_eta)(e)-G_H(e)<=0 for an untested edge, and tanh J_e-G_H(e)<=0 for a tested-even edge. Removing all unused edges outside A except the final edge only increases each prefix weight. The deterministic trail remains valid; distinct trails stay distinct. Summing those with a specified final edge uv is at most the complete correlation in the induced A with the single outside leaf v, namely t G_A(x,u). Sum exit edges and exhaust. For a cube, its O((rho+1)^2) cut edges, ordinary GKS and the native infrared bound give

\[
\Psi(x+\Lambda_\rho,x)\le C(\rho+1).
\tag{22}
\]

Now take U=y+Lambda_n and D=||x-y||_infinity>=2(n+rho+2). All tested edges avoid K and all exit endpoints are outside U, with distance at least D/2 from its boundary. Equations (21)--(22) prove

\[
\boxed{\|p^K-p\|_{\rm TV}
\le\min\{1,C(n+1)^2(\rho+1)/(1+D)\}.}
\tag{23}
\]

This bound includes the record enlarged by EVERY exact integer count on tested edges. Conditional on eta, under both laws that count vector has the identical probability kernel

\[
\kappa_\eta((m_e))=P_\eta^{-1}
 \prod_{e\in L_\eta}\frac{J^{m_e}}{m_e!}
 \mathbf1_{\{m_e\text{ has the prescribed odd/even parity}\}}.
\tag{24}
\]

Its sum is one. Hence adjoining it leaves the probability TV exactly unchanged, rather than requiring an unproved weak-to-TV passage. Untested edges or a complete exterior current cannot be appended this way.

If n_D=O(D^alpha) and rho_D=O(D^gamma), the error vanishes for 2alpha+gamma<1. For equal window exponents this allows alpha=gamma<1/3, compared with alpha<1/4 from the preceding |K|(rho+1)/D bound for a volume-sized history. These statements compare the already defined finite-prefix IIC laws; they are not a new growing-window convergence theorem from a finite target to the IIC.

An additional nearby history B would reintroduce a factor 1/a_B(x) in the known relative-prefix comparison, as explicitly retained in peer RV22. The additive bound (16) improves its numerator but does not cancel that denominator or prove comparable-scale mixing.

### A first-exit branch lower bound

For a history K_eta explored from Lambda_n, all its edges lie inside Lambda_(n+1). From its exit point v_eta, the outward coordinate ray is untested: after the first exit, both endpoints of each further ray edge are outside Lambda_n. Choose ell_n=ceil(C_0(n+2)^2), with a fixed sufficiently large native constant C_0. Equation (17) at y=v_eta+ell_n e_out gives a_(K_eta)(y)>=1/2. GKS and the surviving ray segment give G^(K_eta)(v_eta,z)>=t^ell_n G^(K_eta)(y,z). Divide by G(v_eta-z) and use (15) to obtain

\[
\boxed{a_{K_\eta}(v_\eta)\ge\tfrac12 t^{\lceil C_0(n+2)^2\rceil}>0.}
\tag{25}
\]

This improves the existing volume-exponent outward-ray bound to a surface exponent. It remains exponentially small and is not a useful constant lower bound or a contraction of scale transfer.

## 6. What the critical statements do and do not supply

The original model now has a uniform microscopic-hole variance estimate (13), a boundary-cost far-amplitude estimate (17), and a complete-prefix bound (23), all without assuming a critical exponent. They are estimates for the actual fixed critical coupling and selected free state, not for an auxiliary strip, complete graph, or wire realization. The old finite-deletion and one-sided-prefix formulas are credited to equal-status Ising 3.3.2 and reconstructed above; their review labels are not used as independent verification.

None of these quantities is the positive physical two-current meeting probability required for O3. Macroscopic current components are not confined to o(sqrt(N)) holes, and at comparable separation D of order n or rho the displayed bounds may be trivial. The old transport gap is not repaired by a small-response theorem at much smaller scales. The unresolved issue remains the source-preserving interaction or deletion response at the actual source scale, with the native-capacity route a distinct challenger. Fixed pure power, a unique full field limit, the final OS conjunction and full conformal covariance remain unproved.

## 7. Executed evidence and maintenance

The standalone checker separately enumerates spin configurations, evaluates their moments by an exact Walsh sum, and sums currents by exact hyperbolic parity classes. A second total-current calculation uses the 2K weights and the coloring factor 2^(number of support components minus number of vertices), keeping all integer multiplicities. No count cutoff, floating tolerance, or expected critical number is supplied.

Six response models check 2,816 pair-screen comparisons, 1,016 whole-source budgets and 6,593 finite edge-response identities, including repeated vertex insertions, already deleted boundary edges, zero couplings and disconnected components. On the smaller models the independent total-current law supplies 514 one-visit checks and 76 screen-hit comparisons. Four first-exit fixtures compare every actual prefix probability and every remote-deletion case with the exact changed normalizer; a zero conditioning mass is explicitly excluded. Cubic boundary counts are checked separately. These are finite regression counts, not a simulation of a critical source-scale limit.

A strict finite screen gap rejects replacing an inequality by equality. A source inside an isolated component rejects dropping the interior source term. An initial path fixture violated the stated exit-outside-U hypothesis; the checker rejected it, and the final separated path retains the genuine zero-conditioning case instead. The theorem hypothesis was not weakened. The Walsh transform changes only the organization of an independently enumerated spin sum, not any expected identity. Existing verifiers and peer files are unchanged.

Evidence is complete written derivation, analytic self-review and separately implemented exact finite computation, not independent-agent, external-referee or formal certification. The infinite-volume claims depend on the stated established primary inputs and the inspected fixed-shift argument, not on finite test success. Only five new own-unit files belong to this batch. Ordinary Git transport failed local DNS; full-checkout consistency and central generated views remain unrun. No partial-inventory substitute or weakened verifier is used. Actual publication and repeated-run hashes are recorded after execution.
