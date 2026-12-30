# Independent review: terminal native-covariance refinement and theta graphs

**Reviewer:** /root/two_terminal_review. **Unit:** Ising 3.3.6. **Date:** 2026-10-12 UTC. **Current developers:** /root/native_covariance_development and /root.

## Verdict and complete scope

**PASS for the complete stated finite TG/TR1–32 scope. Blocking defects: 0. Required candidate corrections: 0. Unresolved steps within that scope: 0. Reviewer-supplied author-proof repairs: 0. Whole independent nonauthor votes: 1.**

I personally read the whole frozen [terminal-covariance-refinement-theta.md](sandbox:/workspace/scratch/99a2c69f634e/terminal-covariance-refinement-development/terminal-covariance-refinement-theta.md), every numbered and unnumbered argument, all eight formation/acquisition bodies, and all six complete bound source bodies. The proof below independently checks the exact original marginal, the three distinct native kernels, the actual posterior density, both positive path-baseline terms, the complete reduced remainder and its strictness criterion, the NQ inputs and the exhaustive theta case split.

The finite theorem fixes one kernel at the designated terminals of the theta graph. It proves its nonnegative covariance with every native pair kernel and, more generally, with every native even-set kernel supported in one branch. It does not give all pair-pair entries on that graph, association of the whole array, arbitrary spread-out even tests, arbitrary overlapping cores or general even-even property P. The unrestricted nonseparating disjoint-pair sign and the original full non-Gaussian conformal scaling-limit target remain **OPEN**.

The principal author bindings are:

| Object in terminal-covariance-refinement-development/ | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| terminal-covariance-refinement-theta.md | 30830 / 469 / 0 | c3023d6a4de882285ea1059d8c598f9d700d3b267f0041d801ad362be80b91d3 | 86cfde91951c06921a03f1cdb9eca657e048dc8f |
| source-ledger.md | 20556 / 125 / 0 | b16ea814a61fbd9747c597c0325dbd36fb2a58192ddad2dad71d552aa7bcb4a3 | 29832e27630b5f36460176bdf44b153d5a2da2f3 |
| source-manifest.json | 15838 / 407 / 0 | 70bdf566cee1383d08625b98088e0959d1665ecb3f69601eb169e65510a98e9e | eae55002e121c8207d73d4b61921f13e25a16563 |
| author-freeze.json | 9545 / 192 / 0 | ff252e962ac2581d6d7ed56cf1fabd7146e01fda853dfd9811913d38191f710d | 98f37c4a1cbe71da438b4962cf73592bff41b9fd |

The author freeze is **16:22:06 UTC**, with the delivered final author readback at **16:22:27 UTC**. These exact objects were not modified.

## 1. Independence, actual reading and provenance

Root supplied the present extraction of TT's existing positive class and the theta case split; the current continuation developer supplied the explicit compressed baseline and the closed path remainder. Both are authors of TG and supply zero independent votes. I had no TG development, live-formula, missing-premise or proof-repair role.

I previously completed independent TT and NQ reviews. Their complete published reports are two of the six source bodies freshly read in this task. Those earlier review roles do not make me a TG developer and do not provide extra current votes. No TG supplemental agent was spawned; the earlier NQ supplemental role remains a source-history disclosure only. The combined present review supplies one whole vote.

The eight formation/acquisition bodies and all six source bodies were read completely. The six distinct sources total **2299 LF / 176311 bytes / CR0**: TT 246 LF, TTR 412, CM 678, CMR 277, NQ 407 and NQR 279. The separate source-reading ledger records every range and role. A 109-token clipping in the first combined freeze display was resolved by the complete LF118–152 display. A 679-token clipping in the first combined TTR display was resolved by the complete LF140–260 display. No unresolved clipping is counted as reading. The TG author's own earlier CM clipping is a different, separately disclosed historical event.

All six complete UTF-8 canonical bodies were freshly retrieved at the fixed B31 or B30 commit. Returned blobs, recomputed blobs, retained copies and local canonical repository bodies agree. The audit verifies **51 declared identities, 10 explicit copy relations and 6 fresh complete response relationships**. It preserves **89 distinct inputs**, including the entire previous CN receipt guard set and its eight review outputs. Hashes establish text identity; they do not establish mathematical truth or a fresh reading of every older inventoried object.

The author's acquisition records retain the requested paths, commits and returned identities, not six full historical response payloads. I do not claim to have read those unretained payloads. My six fresh structured responses are preserved. Their complete decoded bodies agree with the separately fully read copies, and every saved structural/nonbody field was displayed and read. This reading mode is distinguished from a second literal display of long JSON-escaped source strings.

The operative sources are [TT](https://github.com/TheorySwampland/ising-model/blob/6e8d611d948f763d39df4cc336813ea020f6e668/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch31-two-terminal-posterior-refinement.md), [CM](https://github.com/TheorySwampland/ising-model/blob/9d1170af23bfab7dde9eedc45d29d91cbf337d49/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch30-complete-cycle-coefficient.md) and [NQ](https://github.com/TheorySwampland/ising-model/blob/6e8d611d948f763d39df4cc336813ea020f6e668/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch31-native-kernel-covariance.md), with their complete paired reports. No source PASS replaces the current calculations below. Finite GKS and the positive finite FKG lattice theorem are explicit classical inputs. No new original proof or primary-paper reading of those classical theorems, and no recursive fresh reading of the entire BG/AD, GC/CE or WB/NK ancestry, is claimed.

## 2. The actual finite law: TR1–2

The graph is finite, all strengths are finite and nonnegative, the boundary is free and the field is zero. Every spin configuration has strictly positive weight. Parallel physical edges have the same spin product and may be replaced by an edge with the sum of their strengths. No self-edge is used.

With normalized counting measure, the empty partition is one. Repeated marks cancel by symmetric difference and the empty spin product is one. Global spin flip makes odd moments zero. Finite GKS gives the stated even-moment and monomial-covariance nonnegativity and monotonicity under nonnegative interaction increases.

For fixed overlap eta, the map from sigma to the compatible pair (sigma,eta sigma) is a bijection. The pair exponent becomes
\[
\sum_{ij}J_{ij}(1+\eta_i\eta_j)\sigma_i\sigma_j.
\]
It retains precisely the equal-overlap edges at strengths 2J. Summing the compatible first spins contributes \(2^{|V|}Z_{(V,E_\eta)}(2J)\), while the original normalized pair counting factor is \(2^{-2|V|}\). Division by the squared original partition gives exactly
\[
\rho_{H,J}(\eta)
=\frac{2^{-|V|}Z_{(V,E_\eta)}(2J)}{Z_H(J)^2}.
\]
This checks TR2's prefactor and both original normalizers. Every eta has positive mass.

The two sign sectors have independent finite free zero-field laws. Their product moment is the actual conditional mean \(K_A=E(\sigma_A\mid\eta)\). Its expectation is \(g_A\). Native GKS and the unit bound on a spin product give \(0\le K_A\le1\) for even A, including moments that vanish because a native component has odd marked parity. Reversing all eta signs changes neither the retained edges nor the kernel. If \(\eta_A=-1\), one sign sector contains an odd number of A marks and its factor vanishes; hence \(\eta_AK_A=K_A\). A pair with different endpoint overlap signs vanishes, while the diagonal convention gives \(K_{xx}=1\).

Detached components and zero-strength edges retain their full finite partition contributions. Nothing here uses a current law, an FK marginal, an endpoint bias or an infinite conditional state.

**Disposition:** TR1–2 and all accompanying normalization, symmetry and support assertions pass.

## 3. Exact original compression and the tower identities: TR3–5

Let \(T=\{u,v\}\), with distinct terminals, and write \(R=\sigma_T\). On isolated piece i, global spin flip gives
\[
P_i(\sigma_u=s_u,\sigma_v=s_v)=\frac{1+h_is_us_v}{4}.
\]
Multiplication of the fixed-terminal partition sums yields
\[
h=\frac{h_1+h_2}{1+h_1h_2}.
\]
In TR1's normalized convention the whole original partition is \(Z_G=Z_1Z_2(1+h_1h_2)\); the quarter appearing with unnormalized fixed-terminal sums cancels against the two shared vertex counting factors. Thus there is no mismatch with TT's unnormalized partition notation.

Integrating only piece 2 leaves the exact retained density
\[
\frac{d(\mu_G|_{V_1})}{d\mu_{G_1}}
=\frac{1+h_2R}{1+h_1h_2}.
\]
Since \(1+h_2R\) is proportional to \(e^{LR}\), \(L=\operatorname{arctanh}h_2\), this is the original free Ising law on the retained graph with L added at uv. Existing retained terminal strength adds to L.

Both signs of R have positive probability at finite strengths, so \(0\le h_i<1\). Consequently L is finite and nonnegative, and its native parameter is
\[
m=\tanh(2L)=\frac{2h_2}{1+h_2^2}.
\]
It is not h2 itself. The entire compressed vector \(\bar J\), including its added L, is doubled for the compressed native kernel.

The original replicas are independent before marginalization, and their restrictions remain independent with this exact common marginal. Accordingly,
\[
E_G(\sigma_T\mid\eta^1)=\bar K,\qquad
E_G(\sigma_S\mid\eta^1)=\bar K_S.
\]
The full-overlap conditional means are K and \(K_S\), so the tower property proves both equalities in TR5. The compared covariance of compressed kernels may therefore be computed under the full pair law with only the retained overlap observed.

These identities distinguish the isolated \(k,\kappa\), the full \(K,K_S\), and the compressed \(\bar K,\bar K_S\). No old isolated kernel is retained while silently changing its claimed conditional law.

**Disposition:** TR3–5 pass with their exact two-terminal, edge-assignment and original/native-strength hypotheses.

## 4. The affine mean and the existing TT positive class: TR6–9

Fix a retained overlap with equal terminal signs. In the isolated conditional native graph, R has mean k. Its two values both have positive probability because the native graph is finite with finite strengths. Thus \(k<1\) and \(1-k^2>0\).

For any even \(S\subset V_1\),
\[
E(\sigma_S\mid\eta^1,R=r)
=\frac{\kappa_S+r\kappa_{S\triangle T}}{1+rk}
=c_S+b_Sr.
\]
Solving this two-value identity gives exactly TR6. The inequalities
\[
\kappa_{S\triangle T}-k\kappa_S\ge0,\qquad
\kappa_S-k\kappa_{S\triangle T}\ge0
\]
are native GKS for the two pairs of monomials \((\sigma_S,\sigma_T)\) and \((\sigma_{S\triangle T},\sigma_T)\). Hence \(b_S,c_S\ge0\).

With the exterior overlap fixed, its native fixed-terminal sum is a function of R alone. With the exterior overlap integrated out, its two original fixed-terminal factors depend on R and \(\eta_TR\), which are both fixed. On the equal-terminal sector their product is
\[
(1+h_2R)^2=(1+h_2^2)(1+mR).
\]
Each exterior weight is therefore constant on the isolated conditioning classes just used. Zero field removes any dependence on the common terminal orientation. This proves that the same affine mean applies after either complete or partial exterior observation:
\[
K_S=c_S+b_SK,\qquad
\bar K_S=c_S+b_S\bar K.
\]

Total covariance under the actual full pair law gives
\[
C_G(T,S)-C_{\bar G_1}(T,S)
=E_G\bigl[\operatorname{Cov}(K,K_S\mid\eta^1)\bigr].
\]
On equal terminal overlaps the inner covariance is \(b_S\operatorname{Var}(K\mid\eta^1)\). On unequal overlaps K is identically zero and the inner covariance vanishes. This yields exactly TR8–9.

The sign is already present in **TT T11–13 with \(A=S,B=\varnothing\)**. The current conversion uses
\[
\operatorname{Cov}(K,\sigma_S)=\operatorname{Cov}(K,K_S)
\]
under each model's own exact conditional law. It is a useful identified corollary, not a new priority claim for the positive increment. For a general even-even test the TT character \(\eta_B\) survives and need not have a positive sign; it is absent here because the test is in one replica.

For \(S=\varnothing\), \(b_S=0\) and the remainder is zero. For \(S=T\), \(b_S=1,c_S=0\) and the formula is ordinary conditional variance refinement. No internal tree or sparsity condition is needed on either piece. Positivity of the increment alone still does not pay the sign of an arbitrary compressed baseline.

**Disposition:** TR6–9 and the TT credit/scope distinction pass.

## 5. The actual posterior and every normalizer: TR10–13

For isolated piece i, \(E k_i=h_i\), while replica independence gives
\[
P_i(\eta_u=\eta_v)=\frac{Q_i}{2},\qquad Q_i=1+h_i^2.
\]
Global eta reversal equates the two equal-color conditional kernel laws. The unequal-color kernel is zero, so
\[
E_{\lambda_i}k_i=m_i=\frac{2h_i}{Q_i}.
\]
The pinned event itself has probability \(Q_i/4>0\); every permitted pinned allocation has positive mass.

For a fixed positive equal color, multiply the complete native fixed-terminal factors. Summing the common terminal spins supplies \(1+k_1k_2\). After normalization this gives
\[
d\lambda_G=\frac{1+k_1k_2}{1+m_1m_2}\,d\lambda_1d\lambda_2,
\]
and the native terminal mean is \(f(k_1,k_2)\), where \(f(a,b)=(a+b)/(1+ab)\). Integrating piece 2 gives the local marginal density \((1+k_1m)/(1+m_1m)\) and the actual conditional exterior density
\[
dP_G(\eta^2\mid\eta^1)=\frac{1+kz}{1+km}\,d\lambda_2.
\]
This verifies all of TR11. In particular, the exterior kernel's mean under this tilted posterior is generally not m. The cancellation that matters is
\[
E_G[f(k,z)\mid\eta^1]
=\frac{E_{\lambda_2}(k+z)}{1+km}=f(k,m),
\]
which agrees with the tower identity and the compressed native parameter.

Subtracting these two native field values gives
\[
f(k,z)-f(k,m)
=\frac{(1-k^2)(z-m)}{(1+kz)(1+km)}.
\]
Squaring and multiplying by the actual density cancels one \(1+kz\) factor and introduces one further \(1+km\). Therefore
\[
\operatorname{Var}_G(K\mid\eta^1)
=\frac{(1-k^2)^2}{(1+km)^3}
E_{\lambda_2}\frac{(z-m)^2}{1+kz},
\]
precisely TR12. The third power is necessary. An independent product posterior would give a different expression.

Both equal colors contribute equally because every relevant native moment and even-set function is invariant under global overlap reversal. Directly,
\[
dP_G(\eta^1,\eta^2;\eta_u=\eta_v=+1)
=\frac{Q_1Q_2}{4d^2}(1+kz)\,d\lambda_1d\lambda_2.
\]
Equivalently,
\[
\frac{P_G(\eta_u=\eta_v)}{1+m_1m_2}
=\frac{Q_1Q_2}{2d^2}.
\]
One check is \(d^2+(h_1+h_2)^2=Q_1Q_2+4h_1h_2\), together with \(m_1m_2=4h_1h_2/(Q_1Q_2)\).

Multiplying the local marginal density, the affine slope and TR12 cancels exactly one \(1-k^2\) and one \(1+km\). This yields TR13's prefactor and integrand. All detached-component weights were included before normalization. Every surviving factor is nonnegative.

A constant z gives zero conditional variance and remainder, including a single exterior edge with arbitrary finite strength. If \(h_2=0\), then \(m=0\) and nonnegative z has zero \(\lambda_2\)-mean, so z vanishes almost surely and the same conclusion holds. No \(h_i\), original connected covariance or path product was divided out.

**Disposition:** TR10–13, the exact nonproduct posterior and all stated zero classes pass.

## 6. The path indicator formula and compressed normalization: TR14–18

On a nonempty retained path, \(u_e=\tanh J_e\) and \(t_e=\tanh(2J_e)\) belong to \([0,1)\). The identity
\[
t_e\frac{1+u_e^2}{2}=u_e
\]
gives \(a c_P=p\) by multiplication, including zero products. Every \(c_F\) is strictly positive at finite strengths.

When the terminal overlaps disagree, the compressed terminal kernel vanishes. When they agree but the complete path is not retained by the overlap, the path cannot provide a native terminal connection. The effective edge then gives m; dangling path pieces introduce no terminal field. When every path vertex has the same overlap, the native path and effective edge combine to \(f(a,m)\). Since
\[
f(a,m)-m=\frac{a(1-m^2)}{1+am},
\]
TR15 follows. Zero-strength path edges are harmless: if a vanishes, the complete-path indicator's coefficient vanishes.

For a path of one edge, \(I_P=\mathbf1_{\{W=1\}}\). The two terms combine to \(\tanh(2J+2L)\), which is precisely the native parameter after the original strengths are added. No simple two-edge cycle is assumed in this case.

Let D be the original covariance of \(\sigma_T,\sigma_S\). Exact retained marginal equality makes its full and compressed values identical. For \(W=\eta_T\), independent original replicas give
\[
E(W\sigma_S)=h\,g_{S\triangle T},\qquad EW=h^2.
\]
Consequently
\[
\operatorname{Cov}(\mathbf1_{\{W=1\}},\sigma_S)
=\frac h2(g_{S\triangle T}-h g_S)=\frac h2D,
\]
which proves TR16.

There are exactly two constant-overlap patterns on the retained path vertex set. Each has conditional first-replica law equal to the fully doubled compressed model. TR2 therefore gives
\[
\pi=2^{1-|V(P)|}\frac{Z_{\bar G_1}(2\bar J)}
                                   {Z_{\bar G_1}(\bar J)^2}.
\]
For path length at least two, the cycle partition has its empty and whole-cycle high-temperature terms:
\[
Z_{\bar G_1}(\bar J)
=\Bigl(\prod_{e\in P}\cosh J_e\Bigr)\cosh L(1+pq).
\]
At doubled strengths the path and effective products are a and m. The cosh ratios are \(1+u_e^2\) and \(1+q^2\), and \(2^{1-|V(P)|}=2^{-|E(P)|}\). These produce
\[
\pi=c_P(1+q^2)\frac{1+am}{(1+pq)^2}.
\]
For a single edge, the same expansion is the identity
\(\cosh(J+L)=\cosh J\cosh L(1+u q)\); it does not require a separate physical edge. As a check, this pi reduces to \((1+h^2)/2\), its correct terminal-overlap probability.

The two constant patterns give
\[
\operatorname{Cov}(I_P,\sigma_S)
=\pi\bigl(g_S^{\bar G_1,2\bar J}-g_S^{\bar G_1,\bar J}\bigr).
\]
Finally, multiplying pi by TR15's coefficient and using \(ac_P=p\) gives
\[
w(p,q)=\frac{p(1-q^2)^2}{(1+q^2)(1+pq)^2}.
\]
This derivation divides by neither a nor p.

**Disposition:** TR14–18 pass, including the one-edge graph, zero strengths, exact two-pattern probability and full compressed doubling.

## 7. The positive baseline and the original connected moment: TR19–22

The compressed kernel is overlap measurable, so its covariance with \(\bar K_S\) is its covariance with \(\sigma_S\). Insert TR15 and the two covariance computations above to obtain the full equality
\[
C_{\bar G_1}(T,S)
=\frac{mh}{2}D+
w(p,q)\bigl(g_S^{\bar G_1,2\bar J}-g_S^{\bar G_1,\bar J}\bigr).
\]
Finite original GKS gives \(D\ge0\). Finite GKS also raises the even S moment when every original compressed interaction, including L, is doubled. Both scalar coefficients are nonnegative. This proves TR19 directly, without using a source verdict or an arbitrary property-P hypothesis.

For every even S on a path there is a unique edge set F with \(\partial F=S\). Successive endpoint parities determine it, and the even total supplies the last vertex constraint. A path has no nonempty even edge subgraph, so the representative is unique and F is empty exactly when S is empty. For a pair, F is its intervening subpath.

Under the free original path, the bond signs are independent and \(\sigma_S=\tau_F\). The exact original compression reweights them by \(1+q\tau_P\), with denominator \(1+pq\). Thus
\[
g_S=\frac{\alpha+q\beta}{1+pq},\qquad
g_{S\triangle T}=\frac{\beta+q\alpha}{1+pq}.
\]
Replacing original path means by t and the effective parameter by m gives the doubled-compressed moment \((r+ms)/(1+am)\). This proves the moment formulas in TR20–21 at zero products as well.

Subtracting the original mean product has numerator
\[
(\beta+q\alpha)(1+pq)-(p+q)(\alpha+q\beta)
=(1-q^2)(\beta-p\alpha)
=\beta(1-\alpha^2)(1-q^2).
\]
The denominator is \((1+pq)^2\). Hence TR21's D formula is exact. It is a connected correlation in the original model, not a doubled native one.

Combining this baseline with the existing refinement equality retains both nonnegative remainders in TR22. The upper bound is the finite NQ entrywise half ceiling, independently checked below. No exterior property P is assumed; the only exterior constraint is the literal two-terminal attachment.

For \(q=0\), m vanishes, w equals p, the original and doubled moments become alpha and r, and the exterior variance vanishes. The complete covariance is consequently \(p(r-\alpha)\), exactly as stated in the endpoint discussion. For a sole physical edge and \(S=T\), this agrees with \(p^2(1-p^2)/(1+p^2)\).

**Disposition:** Theorem 2 and TR19–22 pass for every stated finite path, arbitrary attached exterior and even retained test.

## 8. Complete reduction of the posterior remainder: TR23–27

In the isolated conditional native path, every path bond is independent, with mean \(t_e\) when its overlap agrees and zero otherwise. The unique representative therefore gives
\[
\kappa_S=rI_F,\qquad
\kappa_{S\triangle T}=sI_{P\setminus F},\qquad
k=aI_P.
\]
Using \(a=rs\) and \(I_P=I_F I_{P\setminus F}\) yields
\[
\kappa_{S\triangle T}-k\kappa_S
=sI_{P\setminus F}(1-r^2I_F).
\]
This verifies TR23 even if a required path edge has zero strength.

Under the isolated original pair, the two sets of path bonds and the two root signs are independent before conditioning. Their overlap bonds \(\xi_e\) are independent, with mean \(u_e^2\) and positive-sign probability \((1+u_e^2)/2\). Pinning both terminal overlaps plus conditions the bond product to plus; the remaining root-color pin is independent and fair. The product event has probability \((1+p^2)/2\).

Full agreement therefore has conditional probability \(2c_P/Q_1\). Requiring agreement only on the complement of F leaves the product of the F bond overlaps to be plus, whose probability is \((1+\alpha^2)/2\). This gives
\[
P_{\lambda_1}(I_{P\setminus F}=1)
=\frac{c_{P\setminus F}(1+\alpha^2)}{Q_1}.
\]
All of TR24 is recovered, including F empty and F equal to P.

There are exactly two types of nonzero integrand contribution in TR13:

| Retained event | k | Connected native numerator | Conditional event probability |
|---|---:|---:|---:|
| \(I_{P\setminus F}=1,\ I_P=0\) | 0 | s | \(c_{P\setminus F}(1+\alpha^2-2c_F)/Q_1\) |
| \(I_P=1\) | a | \(s(1-r^2)\) | \(2c_Fc_{P\setminus F}/Q_1\) |

On the first event, the exterior factor in TR13 is \(U_0\). On the second, it is \(U_a\), with the remaining local factor \((1-a^2)/(1+am)^2\). Every other retained event has zero connected numerator. Substituting these two event probabilities and \(s c_{P\setminus F}=\beta\) cancels Q1 and gives exactly
\[
R_{P,G_2}(T,S)
=\frac{\beta(1+q^2)}{2(1+pq)^2}
\left[
(1+\alpha^2-2c_F)U_0+
2c_F\frac{(1-r^2)(1-a^2)}{(1+am)^2}U_a
\right].
\]
Thus TR26 keeps the actual posterior cost of TR13. No independent-exterior replacement has entered while eliminating the retained-path average.

The first coefficient is nonnegative because the event that every F bond overlap is plus lies inside the event that their product is plus. Their probabilities before the terminal pin are \(c_F\) and \((1+\alpha^2)/2\). This also explains why the first term is zero for a one-edge F: in that case the two events coincide.

The second coefficient is nonnegative. Since \(0\le z<1\) and \(0\le a<1\), the positive denominator in \(U_a\) implies
\[
U_a>0\quad\Longleftrightarrow\quad U_0
=\operatorname{Var}_{\lambda_2}(z)>0.
\]
For example \(U_0/(1+a)\le U_a\le U_0\), so no zero can be introduced by that weighting.

If S is nonempty, F is nonempty and its finite native product r is strictly less than one. The path is nonempty, so a is also strictly less than one; \(c_F>0\) at every finite strength. With \(\beta>0\) and \(U_0>0\), the second term is therefore strictly positive. Conversely, beta zero kills the prefactor, zero exterior variance kills both U terms, and S empty gives \(\alpha=r=c_F=1\), killing both coefficients. This proves both directions of TR27 exactly.

This is a criterion for the **remainder**, not an asserted strictness criterion for the entire covariance. A zero remainder can coexist with a positive compressed baseline. A positive original effective connection does not itself imply a positive remainder: a single exterior edge has constant pinned z.

**Disposition:** TR23–27, all event probabilities, the two nonnegative terms and the complete finite strictness criterion pass without added assumptions.

## 9. The finite NQ ingredients are checked at their actual law

### 9.1 The half ceiling

For every even S set \(Y_S=(\sigma_S+\sigma'_S)/2\). Independence of the original replicas gives
\[
\operatorname{Cov}(Y_S,Y_T)
=\tfrac12\operatorname{Cov}_{\mu}(\sigma_S,\sigma_T).
\]
Given eta, \(Y_S=\mathbf1_{\{\eta_S=1\}}\sigma_S\), and \(\eta_SK_S=K_S\) shows that its conditional mean is \(K_S\). Total covariance gives
\[
\tfrac12\operatorname{Cov}_{\mu}(\sigma_S,\sigma_T)
=\operatorname{Cov}_{\rho}(K_S,K_T)
+E_{\rho}\!\left[
 \mathbf1_{\{\eta_S=\eta_T=1\}}
 \operatorname{Cov}_{\nu_\eta}(\sigma_S,\sigma_T)
\right].
\]
Native finite GKS makes the residual entry nonnegative. This independently proves the upper bounds used throughout TG. The same residual is an average conditional covariance matrix and hence positive semidefinite, but matrix order alone would not have proved this entrywise sign. Neither statement gives an unrestricted entrywise lower sign for native covariances.

### 9.2 The pinned allocation law

With normalized finite partitions, the exact allocation weight is proportional to \(Z_A(2J)Z_{A^c}(2J)\). To prove the needed lattice inequality, take \(M=B\cap C\), \(X=B\setminus C\), \(Y=C\setminus B\). Scale the M–Y edges in the two relevant partitions together, and the X–Y edges only in the larger graph. At scale zero, Y factors and cancels. Differentiation of the log ratio gives nonnegative X–Y correlations and M–Y correlation differences between the larger and smaller graphs.

For each difference, add X as isolated vertices and turn on its nonnegative interactions. Finite GKS raises the marked edge correlation. Integrating the nonnegative derivative proves \(Z_BZ_C\le Z_{B\cup C}Z_{B\cap C}\). Normalized vertex powers cancel. Applying this inequality to both A and its complement makes their product log-supermodular.

Finite membership pins restrict the same strictly positive weight to a Boolean interval. The positive finite FKG lattice theorem therefore gives association of increasing real functions of the pinned allocation. This is the actual NQ6–9 proof, with no blue-edge or arbitrary-observation association assumption.

### 9.3 Own-pair pinning and the separator

Write \(r=g_T\), \(s=g_S\), \(b=g_{S\triangle T}\), \(D=b-rs\), and \(W=\eta_T\). Replica independence gives
\[
EW=r^2,\qquad E(K_SW)=r b,\qquad
E(K_S\mid W=\pm1)=\frac{s\pm rb}{1\pm r^2}.
\]
The terminal kernel vanishes on W minus and has plus-stratum mean \(2r/(1+r^2)\). Every denominator is positive because distinct finite-strength terminal spins have both products in their support. Multiplication of the two conditional-mean differences by the stratum probabilities yields the exact identity
\[
\operatorname{Cov}_{\rho}(K_T,K_S)
=\frac{1+r^2}{2}\operatorname{Cov}_{\rho}(K_T,K_S\mid W=1)
+\frac{r^2}{1+r^2}D.
\]
No sign is assumed for its first term in general.

For the NQ separator condition, delete T from the original positive-strength graph and require at most one S mark per remaining component. Global eta reversal identifies the W-plus invariant-kernel law with the law under both T vertices plus. On this pinned space, \(K_T\) increases with the plus sector.

If any S mark lies in the minus sector, its native component is contained in an original positive-strength component after removing T. That component contains exactly one S mark, so its independent free spin flip kills the entire S moment. If all S marks are plus, the kernel is the nonnegative free even moment in the growing plus domain, and native GKS raises it. Thus \(K_S\) increases over the entire pinned space. Pinned FKG makes the conditional covariance nonnegative and gives NQ19's lower bound. Zero edges must be deleted for this literal component condition.

For pairs with a common root, the plus-pin monotonicity is immediate; equivalently the separator condition is automatic. Exchanging the two pairs gives the maximum of the two original-correlation lower coefficients because their common original covariance is nonnegative. Repeating the pair gives the variance version; a diagonal is a constant kernel. These are precisely the finite NQ inputs used in TR30–31.

**Disposition:** The operative NQ ceiling, partition proof, pinning identity, separator and common-root bounds are valid under the current actual finite law; no source review label supplies a missing sign.

## 10. Generalized theta graphs: TR28–32

The graph is the union of a finite family of nonempty simple u–v paths whose edges and internal vertices are disjoint. Its vertex set is exactly that union. After any parallel physical edges are combined, at most one branch is a single edge.

An original free path contributes a fixed-terminal factor proportional to \(1+p_i\sigma_T\). Since \(p_i<1\) at finite strengths, this factor is proportional to \(e^{\operatorname{arctanh}(p_i)\sigma_T}\). Multiplication across the finitely many branches adds their effective original strengths. Hence
\[
h=\tanh\!\left(\sum_i\operatorname{arctanh}p_i\right),\qquad
q_i=\tanh\!\left(\sum_{j\ne i}\operatorname{arctanh}p_j\right),
\]
with \(m_i^{\mathrm{ext}}=2q_i/(1+q_i^2)\). This proves TR28 and keeps every parameter finite. Zero path products add zero strength. There is no division by a branch product.

For an even S contained in branch \(P_i\), retain that path and place all other branches, together with both terminals, in the exterior. The pieces meet exactly at T and satisfy every two-terminal hypothesis. The compressed model uses the exact effective strength \(L_i\). For branch length at least two it is a simple cycle; the selected CM50 case \(A=S,B=\varnothing\) is applicable. For length one the original strengths simply add.

More quantitatively, TR19 plus TR26 already gives the complete current direct proof:
\[
C_G(T,S)=\frac{h\,m_i^{\mathrm{ext}}}{2}D_{T,S}
+w(p_i,q_i)\Delta_i(S)+R_i(T,S),
\]
with both remainders nonnegative and retained. This proves TR32 and the stronger branch-contained even-test assertion. With one branch, the exterior is two isolated terminals, \(q_i=0\), and all formulas still apply.

If x and y are nonterminals on different branches, deleting T leaves their branch interiors in distinct connected components. Deleting zero-strength edges can split those components but cannot join them. The exact NQ separator hypothesis therefore holds for \(S=\{x,y\}\). The pinning proof in Section 9 supplies
\[
\frac{h^2}{1+h^2}D_{T,S}\le C_G(T,S)\le\frac12D_{T,S},
\]
which is TR30. It concerns the original positive-strength graph and the actual plus overlap pin; no sampled support or cactus substitution is used.

If a test endpoint is a terminal, the NQ common-root theorem applies. For \(S=\{u,x\}\), its original covariance is \(g_{vx}-h g_{ux}\). Interchanging the two shared-root pairs and retaining the nonnegative original covariance yields the maximum coefficient in TR31. For \(x=v\) this is the repeated-pair variance case. The diagonal \(x=y\) has constant native kernel one and covariance zero.

Every nonterminal vertex belongs to exactly one branch interior. Thus one-branch pairs, different-branch interior pairs, terminal pairs and diagonals exhaust all pairs in the stated vertex set. This completes Theorem 3 and TR29. Where a branch test also belongs to another proved common-root or separator class, the stronger applicable lower bound may be selected because D is nonnegative.

Three or more internally disjoint terminal paths do have cycles sharing an entire branch. The theorem therefore reaches this particular overlapping-cycle structure. It still fixes one kernel's roots at u,v. Choosing an arbitrary path inside a larger core does not satisfy the two-terminal attachment hypothesis if other edges meet its interior, so the argument does not extend to arbitrary cores by an unsupported path selection.

**Disposition:** TR28–32, the exhaustive pair classification, one-branch even tests and every stated quantitative coefficient pass.

## 11. Complete source proof reading and its exact limits

The whole [TTR](https://github.com/TheorySwampland/ising-model/blob/6e8d611d948f763d39df4cc336813ea020f6e668/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch31-review-two-terminal.md), [CMR](https://github.com/TheorySwampland/ising-model/blob/9d1170af23bfab7dde9eedc45d29d91cbf337d49/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch30-review-complete-cycle.md) and [NQR](https://github.com/TheorySwampland/ising-model/blob/6e8d611d948f763d39df4cc336813ea020f6e668/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch31-review-native-covariance.md) were read with their exact main bodies. Their older roles and qualified source scopes remain intact.

TT's operative T1–13 arguments were reconstructed in Sections 3–5. Its remaining signed square example and complete scope were also freshly read. The negative general even-even increment retains the character \(\eta_B\), while its full square coefficient is positive. That source distinction is compatible with TG's single-replica refinement and prevents importing a universal even-even increment sign. The current theorem does not use the square calculation as a lower-bound premise and does not issue a second entire TT vote.

CM's whole CM1–54 body and CMR's complete RCM1–17 analysis were read. I followed the actual finite proof: the original cycle bond law has one parity constraint per replica, the coefficient keeps \((1+pq)^2\), and the native root kernel keeps its negative complete-cycle correction. The eight original products determine the weak box; separate native-coordinate concavity, the three face types, the all-weak pair-minimum argument and the four three-weak cases close its corner reduction. The zero-product passage returns to the original rational coefficient before taking limits. It does not divide by a zero original product or assign an invented Gibbs law to a relaxed coordinate.

This directly checks the source's actual law and the scope of CM50 used here. In TG, only its adjacent-root, single-replica specialization on the compressed path cycle is needed, and Sections 6–7 independently derive that complete coefficient and its sign from the current frozen proof. The source label is therefore not carrying an unchecked current argument. CM51–54's nonnegative-source physical-exterior theorem was read for scope; its fixed internal native functional is not substituted for the full G native kernel. This TG review is not a new whole CM review or a claim to have freshly read all GC/CE formation packets.

NQ's full main and my own prior complete report were freshly read. The exact ceiling, allocation partition inequality, own-pair conditioning and separator/common-root proofs were independently reconstructed in Section 9. The remaining NQ disjoint remainder, fixed-old-kernel response and star theorem were read for law and scope consistency; they are not used to supply an unrestricted exterior sign in TG. Their WB/NK ancestry remains at its disclosed source depth. Prior personal WB/WBR readings from the NQ task are not relabelled as fresh TG full-source readings.

The previous CN theorem and HC obstruction are not mathematical premises here. Their packet and reception identities serve preservation context only. Likewise, my prior Lebowitz renderer and HJK readings remain prior readings with their original limitations. No fresh PDF identity, visual primary audit, whole classical GKS/FKG proof or exhaustive priority search is claimed.

The main's development attribution is consistent with its proofs: TT's positive class stays prior credit, root's extraction and case split remain developer contributions, and TR15–27 are attributed to the present author-side work. All source reports supply zero additional independent TG votes.

## 12. Consolidated finite endpoints and scope

| Case | Verified treatment |
|---|---|
| Empty S or repeated spin labels | Symmetric-difference convention; empty moment one, zero covariance and zero remainder. |
| S equal to T | Affine slope one and exact variance refinement; theta common-root bound includes the repeated pair. |
| Diagonal pair | \(K_{xx}=1\), hence covariance zero. |
| Zero original or native edge strength | Full finite overlap support persists; path products may vanish and no such product is divided out. |
| Detached pieces or isolated vertices | Full partition factors are included before normalization; no induced terminal field appears. |
| Retained path of one edge | Original strengths add; its native parameter doubles the sum; the two overlap indicators coincide. |
| Arbitrarily long but finite path | Unique edge representative, positive c factors and finite-product formulas remain valid. |
| Zero exterior terminal mean | Nonnegative pinned z has mean zero, so both exterior variance quantities and R vanish. |
| Constant exterior native kernel | R vanishes, including a single exterior edge; the original effective strength need not be zero. |
| Zero complementary path product beta | The reduced remainder and original connected D vanish; the entire proved branch covariance is zero. |
| Nonempty S and positive beta | At finite strengths \(r<1\), \(a<1\), \(c_F>0\); positive exterior variance makes the second remainder term strictly positive. |
| Whole original terminal mean zero | The nonnegative native terminal kernel has zero expectation and hence is zero at every allocation of the finite full-support law. |
| Original connected covariance zero | In the proved nonnegative classes, the half ceiling forces zero native covariance. No general lower sign is inferred outside those classes. |
| Single theta branch | Empty exterior effective-strength sum, two isolated exterior terminals and the exact free-path formula. |
| Zero-strength theta branch | Its original effective contribution is zero; deletion of its zero edges cannot invalidate a different-branch separator. |
| Existing/parallel physical terminal edge | Counted once in the original edge assignment or merged by adding strengths; compressed native strengths double the resulting original vector. |
| Large but finite strengths | Every required \(1-k^2\) is positive; no uniform lower bound on it is asserted. |
| Infinite strength, infinite branch family or infinite volume | Outside the stated theorem; no conditional-state identification or limiting denominator is invoked. |
| Even tests across several branches | Require a separately verified mark-separator condition; the one-branch proof alone does not cover them. |
| Arbitrary two native pairs on the theta graph | Unproved unless a separately applicable class covers them; designated terminals remain fixed in Theorem 3. |

In particular, neither the lower coefficients nor the two nonnegative remainders are given a uniform positive macroscopic size. The current identities do not establish a Gaussian retained fraction, a Binder floor, critical native-state convergence, full Schwartz moments, non-Gaussianity, OS axioms or Möbius covariance.

These are the candidate's existing hypotheses and limitations. None was added by this reviewer to make a proof pass.

## 13. Whole-claim disposition, preservation and final binding

| Current claim range | Independent disposition |
|---|---|
| TR1–2 and the unnumbered half-ceiling statement | PASS: actual finite overlap law, full normalized partition, native support and replica-average residual. |
| TR3–5 | PASS: exact original two-terminal compression and both nested conditional-kernel identities. |
| TR6–9 / Theorem 1 | PASS: affine native GKS slope and complete variance increment, explicitly TT's prior positive class. |
| TR10–13 | PASS: actual same-color density, conditional exterior tilt, cubic variance denominator, both colors and original normalizers. |
| TR14–18 | PASS: original/native path products, two overlap indicators, exact all-agreement probability and covariance weight. |
| TR19–22 / Theorem 2 | PASS: two positive compressed terms, original connected numerator and full retained covariance interval. |
| TR23–27 | PASS: exact path event reduction, two nonnegative terms and both directions of the finite remainder strictness criterion. |
| TR28–32 / Theorem 3 | PASS: exact branch effective strengths, exhaustive theta pair cases, one-branch even tests and all quantitative bounds. |
| Unnumbered zero/finite endpoints, credit and extension boundaries | PASS within their stated finite scope. |

**Blocking defects: 0. Required candidate corrections: 0. Unresolved in-scope steps: 0. Reviewer-supplied author-proof repairs: 0. Complete independent TG votes supplied: 1.** The additional calculations in this report check arguments already present in the frozen candidate; they supply no missing hypothesis or author repair.

Only **terminal-covariance-refinement-review/** was written during TG. The author candidate, sources, earlier TT/NQ/HC/CN packets, canonical repository objects, other units and Forum/external objects remained read-only. The permitted AGENTS.md and own ENTRY.md were read again; **AGENTS2.md was not read**. Python was invoked only as **uv run --no-project**, solely for text/file/JSON/byte/hash/count/timestamp work. No mathematical, numerical or symbolic program, configuration enumeration, parameter scan, simulation, fit, Actions run, old checker or received helper was executed.

The full report, source-reading ledger, checkpoint and provenance records are read back before formation of the final receipt. The receipt binds their exact saved bytes and all 89 protected inputs. Its own complete saved text is then read before the final external SHA256/blob identity and unchanged-binding check are delivered. Metadata certifies identity and scope; the analytic reconstruction above supplies the mathematical review. Root's actual reception of this TG packet remains a separate next act.

The complete stated finite terminal-versus-pair theorem passes. The general nonseparating disjoint-pair native covariance sign and the original full non-Gaussian conformal scaling-limit target remain **OPEN**.
