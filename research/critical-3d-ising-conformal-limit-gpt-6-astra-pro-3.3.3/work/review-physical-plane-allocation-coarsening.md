# Independent review: physical natural-plane allocation coarsening

Batch 93 adoption, 2026-10-08 UTC: exact completed review raw blob 523764904c8dde0800b1730099441c59801ac307, concerning author raw 2c4dab90aaa9f4d809e6d78e52a909418804ee5e; this insertion adds no review vote and changes no frozen proof. See [the adoption audit](../input/total-dose-and-quotient-source-audit.md).

Unit Ising 3.3.3. Reviewer: retained_profile_continuation. 2026-10-08 UTC. **PASS, with no mandatory mathematical or scope correction.** This is a complete nonauthor review of PAI1–PAI13 and the unnumbered proof and limit statements in the frozen 204-LF manuscript, Git blob 2c4dab90aaa9f4d809e6d78e52a909418804ee5e. Its accompanying 342-LF source-and-freeze object was also read completely. Neither author object was altered.

The new PAI proof is current_six_degree_continuation's. Root supplied task/source navigation but no new proof, according to the frozen author record. The task subsequently assigned this review to retained; the author's earlier metadata naming root as a prospective reviewer is retained as historical scheduling, not a completed review. I had no prefreeze proof access, contribution or repair role. My earlier authorship of HG/CS, RP, DX/SHF/FP/UT and related upstream work, and my prior reviews including RLS and NDT, are disclosed. They are neither new ancestor votes nor participation in this proof. The newly completed NDT review is a separate frozen object: its PASS is not a premise here.

## 1. Source and physical experiment

All probabilities in the new proof are those of two independent original critical free spin fields, their original full summable Gaussian source, and the explicitly drawn independent observation noises and locations. At fixed radius, put \(X=\sum w_x\sigma_x\), \(X'=\sum w_x\tau_x\), \(V=EX^2>0\), and \(q_x=\sigma_x\tau_x\). Replica interchange leaves \(q\) unchanged, so adding/subtracting the two source squares gives
\[
m=E(X^2/V\mid q),\qquad d=E(XX'/V\mid q),\qquad f=m+d,\quad g=m-d .
\]
Their means are \(Em=1,Ed=0\). Flipping the entire second replica sends \(q\) to \(-q\), leaves \(m\) even and makes \(d\) odd. The identity \(\delta=1-E(fg)=Ed^2-\operatorname{Var}m\) is the inherited actual complete-allocation source identity in GA/WA, not a newly asserted infinite spin disintegration. At finite volume, conditioning on \(q\) separates the plus and minus allocation domains; conditional independence of \(P=(X+X')/2\) and \(Q=(X-X')/2\) gives \(E(fg)=4E(P^2Q^2)/V^2=(EX^4/V^2-1)/2\). The actual critical source identity is accepted at GA/WA's stated, already constructed complete-allocation scope.

In particular \(d\in L^2\), since \(Ed^2\le E(XX'/V)^2=1\). At every fixed \(R\), \(X\) is uniformly bounded by \(\sum w_x\), so \(m\) is also square-integrable. No Gaussian replacement of the spin prior is used.

For each copied label \(\ell=(j,u)\), the physical precision is \(r_\ell=\alpha_j\zeta_R(u)/\Lambda_R\). The translated natural normalization has no factor \(e^{-s_j^2/(2R^2)}\): that factor cancels between the translated original profile and its plane covariance norm. This is precisely the physical experiment in RLS2–6. Distinct copies use independent noises even if their physical sites coincide. Within each replica they share that site's spin; the two entire spin fields are independent.

## 2. The quotient kernel and insertion of the original sources

For one coordinate, let \(S,T\) be its two unbiased independent spins and \(Y=\sqrt r S+N,\ Y'=\sqrt r T+N'\). The quotient \(Z=(|Y|,|Y'|,\operatorname{sgn}Y\operatorname{sgn}Y')\) is invariant under simultaneous reversal of both outputs. The Gaussian density for latent \((-S,-T)\) is the pushforward of the density for \((S,T)\) by this reversal. Hence the conditional quotient kernel depends only on \(ST\), before averaging over any other spins or any physical source insertion.

This point gives the needed stronger statement. On a finite set of copied coordinates, conditional on both full spin fields the noise law factors, and every factor is already a function only of its own \(q_{x_\ell}\). Conditioning on the full \(q\) therefore leaves exactly the same product. Cylinder uniqueness supplies the countable product kernel. It remains true with repeated physical sites: conditionally on the common allocation bit their separate noises still generate independent quotient copies.

Thus \(Z\) and \((\sigma,\tau)\) are conditionally independent given the full \(q\). For any integrable spin-pair observable \(F\),
\(E(F\mid Z)=E[E(F\mid q)\mid Z]\).
Taking \(F=XX'/V\) and \(X^2/V\) proves PAI4 with the actual source functions. A generic regular conditional law of the *raw* physical pair given \(q\) would not prove this insertion identity.

The local posterior means in the raw scalar channels are \(\tanh(\sqrt rY)\) and \(\tanh(\sqrt rY')\). Their product is measurable in \(Z\), so conditioning that raw posterior product on \(Z\) gives exactly PAI5. Equivalently, conditional on the two magnitudes \(A,B\), the sign product \(\xi\) has
\[
P(\xi=z\mid q,A,B)=\tfrac12(1+zq\,\rho(A,B)),
\qquad \rho(A,B)=\tanh(\sqrt r A)\tanh(\sqrt r B),
\]
and \(T_\ell=\xi\rho(A,B)\). The magnitudes' joint law is independent of the entire spin pair, including at repeated locations. They are valid independent channel metadata; they do not make the original allocation bits independent.

With \(b(r)=E\tanh^2(\sqrt r(\sqrt rS+N))\), replica/noise independence gives \(e_\ell=ET_\ell^2=b(r_\ell)^2\). Bit-flip symmetry and \(E(T_\ell q)=ET_\ell^2\) yield \(E(T_\ell\mid q)=e_\ell q\). For finite \(r>0\), \(0<e_\ell<1\); at \(r=0\), \(e_\ell=T_\ell=0\). This verifies PAI5–6 without identifying the local posterior with the posterior given all records.

For completeness, in the scalar Brownian experiment \(O_t=tS+B_t\), the endpoint posterior is \(a_t=\tanh O_t\). With innovation \(dW_t=dO_t-a_tdt\), Itô gives \(da_t=(1-a_t^2)dW_t\), so \(dEa_t^2/dt=E(1-a_t^2)^2\le1\). Starting from zero proves \(b(r)\le r\), and \(|a_t|\le1\) gives the bound by one. Hence \(e_\ell\le r_\ell^2\), as in PAI7. The optional sign-only bound follows from \(2\Phi(\sqrt r)-1\le\sqrt{2/\pi}\sqrt r\), then squaring. Neither argument assumes a new allocation posterior covariance inequality.

## 3. Complete optimal additive projection

Let the finite observer retain distinct copied labels, not just distinct physical sites. The source contractions are
\[
E(dq_x)=F_R(x)^2/V_R=:s_x,\qquad E[(m-1)q_x]=0,\qquad E(q_xq_y)=G(x,y)^2 .
\]
The first identity factors the two independent original replicas. The second follows from the global second-replica flip. Physical coincidences give covariance one and are retained.

For any centered \(h_\ell\in L^2(Z_\ell)\), its conditional mean given all allocation variables depends only on \(q_{x_\ell}\). Since this bit is unbiased, it equals \(\beta_\ell q_{x_\ell}\), where
\(\beta_\ell=E(q_{x_\ell}h_\ell)=E(T_\ell h_\ell)\).
When \(e_\ell>0\), set \(h_\ell^\perp=h_\ell-\beta_\ell T_\ell/e_\ell\). Then
\(E(h_\ell^\perp\mid q)=0\) and \(E(h_\ell^\perp T_\ell)=0\). Conditional product independence makes \(h_\ell^\perp\) orthogonal to every square-integrable function of another copied coordinate, even if that coordinate has the same physical site. It is also orthogonal to any square-integrable allocation observable, in particular \(d\) and \(m-1\). A zero-rate coordinate has only this ineffective remainder.

For a finite observer, its additive space therefore splits into the finite-dimensional span of the \(T_\ell\)'s and an orthogonal sum of remainder spaces. Each is closed; alternatively the same orthogonality passes directly to the closure of all finite sums. The projection of \(d\) onto the full additive class is exactly its projection onto the local posterior means. This proves the manuscript's claim for arbitrary single-coordinate nonlinear \(L^2\) functions, not merely output bits.

For \(U_\ell=T_\ell/\sqrt{e_\ell}\) on positive-rate indices, the diagonal covariance is one. Off the copied diagonal, conditional independence gives
\(E(U_\ell U_k)=\sqrt{e_\ell e_k}G(x_\ell,x_k)^2\).
Also \(E(dU_\ell)=\sqrt{e_\ell}s_\ell\). Consequently
\[
\Sigma=D_{\sqrt e}cD_{\sqrt e}+\operatorname{diag}(1-e_\ell),\qquad
J_{\mathrm{add},I}=(\sqrt e\,s)^T\Sigma^{-1}(\sqrt e\,s).
\]
The matrix \(c\) is positive semidefinite, including repeated rows, and every retained \(e_\ell<1\). Thus \(\Sigma\) is positive definite. Its lower diagonal bound reverses on inversion and proves
\(J_{\mathrm{add},I}\le\sum_{\ell\in I}e_\ell s_\ell^2/(1-e_\ell)\).
This is PAI8–9 with the correct diagonal and inverse direction.

The same decomposition and \(E[(m-1)q_x]=0\) prove PAI10: the entire additive projection of \(m-1\) is zero. They do not prove its full conditional expectation is zero. Products involving several coordinates remain outside the additive class.

At fixed \(R\), exhaust the countably many copied coordinates. Increasing closed Hilbert subspaces have projections converging strongly to the projection on the closure of their union. Their squared norms increase, and the upper budget is a nonnegative increasing sum. This proves the full-plane additive formula/bound without an infinite matrix inverse. The zero even projection also passes to that closure.

## 4. Physical precision budget and the prescribed growing schedule

Assume the explicitly stated \(\max_j\alpha_j/\Lambda_R\le1/\sqrt2\). Then \(e_\ell\le r_\ell^2\le1/2\), so the full budget is at most \(2\sum r_\ell^2s_\ell^2\). The exact Gaussian-source bounds are
\(F_R(x)\le\lambda_R\) and \(V_R\ge\lambda_R W_{R/\sqrt2}\ge cR^3\lambda_R\).
They are valid at every location. Using the full transverse Gaussian sum,
\[
2\sum_{j,u}r_{j,u}^2s_{j,u}^2
\le C\,\frac{\lambda_R^4 R^2}{\Lambda_R^2 V_R^2}\sum_j\alpha_j^2
\le C\,R^{-2}\sum_j\alpha_j^2
\]
on the same SQ with \(\Lambda_R\asymp\lambda_R/R\). This verifies PAI11, uniformly over normal locations, repeats and finite copy counts. The physical normalizer is the complete Gaussian-plane norm. QT30 first treats compact profiles; the required Gaussian extension is explicitly proved in PC6–9 and already adopted in RLS3, so it is not obtained by silently treating a Gaussian as compactly supported.

The same-SQ lower bound \(\lambda_R\ge cR^{3/2}\) gives \(\Lambda_R\ge c\sqrt R\). Thus each fixed per-copy strength eventually meets the small-precision assumption. A nonvanishing additive energy would require a nonvanishing lower bound for \(R^{-2}\sum_j\alpha_j^2\); this is only a necessary cost, not a sufficient deficit or information theorem.

The weak schedule estimate PAI12 is also correct. Expand the fourth cumulant with all ordered physical labels, keeping repeated labels. The original zero-field Lebowitz inequality makes every fourth connected kernel nonpositive; its completely diagonal value is \(1-3=-2\). Nonnegative source weights imply
\(-\kappa_4(X_R)\ge2\sum_xw_R(x)^4\).
The sums are absolutely convergent at fixed radius. Since \(V_R\le W_R^2\), \(W_R\asymp R^3\) and \(\sum w_R^4\asymp R^3\), division by \(2V_R^2\) yields \(\delta_R\ge cR^{-9}>0\) for \(R\ge1\). This bound does not assume the hypothesized small-deficit branch.

Accordingly \(\log(e^e/\delta_R)\le C+9\log R\), and the stated \(M_R=\lfloor\sqrt{\log\log(e^e/\delta_R)}\rfloor\) is \(O(\sqrt{\log\log(3+R)})=o(R^2)\). For fixed \(\alpha\), PAI11 then gives \(J_{\mathrm{add}}\to0\). This uses only the displayed deterministic schedule from NDT, not its output theorem or review verdict. Source recovery from the raw physical record is the separate exact RLS9–10 estimate \(C(1+\alpha^{-1})/M\), which applies whenever this count tends to infinity.

Random locations cause no hidden change of experiment. Condition on their ordered list, apply the bound uniformly, and average under their original Gaussian probability. Coefficients may depend on the observed list: the relevant Hilbert space is the direct integral of the conditional additive spaces. Pure functions of location metadata are orthogonal to \(d\) and \(m-1\), since locations are independent of both replicas. The same budget therefore holds for the averaged optimal additive energy. No restriction to a compact normal window is needed for this estimate.

## 5. Transport, limitations and limit order

For any fixed genuine component \(C\) and fixed location list, use two independent spin/noise replicas under the same original or deleted-domain law. The telescoping difference of product probabilities gives
\(d_{\rm TV}(P_C^{\otimes2},P_0^{\otimes2})\le2d_{\rm TV}(P_C,P_0)\).
The inequality holds on the complete countable record spaces, and measurable quotient maps contract TV. Integrating against the same original component and location marginals proves PAI13 at exactly that joint law. One does not resample an independent component for each replica. Nor does TV identify the deleted-domain allocation source functions with the original \(f,g\).

Although the raw pair may recover both physical sources, passing to this quotient need not preserve that information. The sigma-fields of the raw output and full allocation are not nested, and generic conditional expectations cannot be commuted. The special q-only kernel proved above is precisely what permits PAI4, and it comes with the displayed additive cost.

Conditional on all magnitudes, the quotient sign products have independent BSC kernels with reliabilities \(\rho\in[0,1)\). Their likelihood is a product of positive linear-field factors on the original allocation bits. Repeated sites simply add finite fields. Thus the finite-observer FKG sign mechanism inherited from GA/WA is applicable; it does not pay the even variance or any nonlinear odd remainder. The present proof makes no stronger posterior bound.

The construction first uses the actual spin law at each fixed radius, keeps the original full summable source, completes finite copied-coordinate observers, and only then invokes SQ spatial estimates or inserts a varying deterministic schedule. If one starts in finite free outer boxes, the finite-observer physical channels and bounded spin source truncations pass through ordinary local limits; the inherited complete-allocation identity is not reproved by exchanging infinite conditioning with that limit. Uniform convergence of the summable spin sums then supplies the same fixed-radius targets. Nothing in PAI requires a new current-law convergence theorem beyond the existing law in which its optional TV statement is averaged.

The accepted result is an exact channel/interface statement and a vanishing upper budget for its full additive odd class. It does not bound the full nonlinear allocation information, produce a native/thermal positive floor, or settle the original conformal-limit problem. It also does not prove that every allocation-compatible coarsening must fail.

## 6. Reading, provenance and operations

I freshly read the complete PAI main204 and metadata342. I also freshly fetched, identity-checked and read all eight listed 3.3.6 core mathematical objects and their full reviews: GA406/GAR224, DL260/DLR160, WS210/WSR104, WA377/WAR196, totaling1937 LF. Their source identities and actual scopes are recorded in the companion metadata. This is bounded source verification for PAI, not eight additional independent review votes. The batch overview OV and peer certificates were not fetched; no certificate/helper was executed.

The immediately preceding NDT review already read the exact RLS/PC/QT/ID bodies at its disclosed ranges. Here I freshly reread RLS1–107, PC1–116 and QT263–298; exact RLS raw-to-canonical adoption binding and my earlier full independent RLS review are retained. NDT itself was previously fully reviewed; only its displayed schedule is relevant here. Original query-bridge/current-color/FK ancestors and external papers cited by the peers were not newly fully read. In particular the peer reviewers' primary-paper or computational checks are not represented as mine.

All new PAI formulas were independently reconstructed above. The author/source Git identities were checked with my own previously frozen metadata helper, never an author-supplied executable. Only the two new review orphan objects are created. No original freeze, repository path, tree, branch, ref or Forum object is modified. The companion source-and-freeze records the exact roles, source identities, reading ranges, freeze preparation and verification protocol; final whole-string readback is reported externally.
