# Forest native projection, the fourth deficit, and a leaf-source scalar CLT

2026-10-08 UTC. Unit Ising 3.3.2. New author-side work by frontier_intake and this unit's coordinating investigator. The coordinator proposed the finite-forest mixed-cumulant identity, its original-native average, the exact fourth-deficit calculation for the old NT/TB tree, and the layer-martingale CLT. Frontier_intake independently reconstructed all proofs, checked the optional physical record identity and the moment algebra, supplied the self-contained conditional exponential/characteristic-function argument below, conducted the bounded source comparison, and wrote this manuscript. Both are contributors, not nonauthor reviewers of this work. No independent review of this new manuscript is claimed at author freeze. The canonical links the [complete nonauthor review](review-forest-native-projection-binder-identity.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The binary leaf-source tree is an OLD NT example. Its accessible-boundary potential, adaptive positive capacity and full nonlinear prediction were compared explicitly in the OLD TB calculation. This note proves a general finite-forest identity and uses that identity to evaluate the Binder deficit of the same example. It also proves convergence of its normalized leaf sum to a scalar Gaussian, with all fixed moments. It does not introduce a new critical cubic model or a continuum field limit.

## 1. Finite law, marked paths and the theorem

Let H be a finite forest, with free zero-field Ising measure and finite edge couplings J_e>=0. Put t_e=tanh J_e and G(x,y)=E(sigma_x sigma_y). Zero-coupling edges may be removed: they carry zero current and separate independent positive-coupling components. Products along the unique remaining path give G(x,y); correlations between distinct components are zero. A direct construction chooses independent fair root signs and independent edge signs eta_e with P(eta_e=+1)=(1+t_e)/2, then sets each child spin equal to its parent times eta_e. The product of these probabilities is exactly the normalized free Ising weight, since the edge sign has probability exp(J_e eta_e)/(2 cosh J_e). This proves the representation and the path-correlation rule used below. All spins have variance one.

Take a nonzero nonnegative source f on the vertices. A real, possibly signed, target g is allowed. Define
\[
 X_f=\sum_x f_x\sigma_x,\qquad V_f=E X_f^2>0,\qquad
 X_g=\sum_x g_x\sigma_x,\qquad F_g(x)=E(X_g\sigma_x),
 \qquad
 \delta_f=\frac{3V_f^2-E X_f^4}{2V_f^2}.
 \tag{FB1}
\]
All sums are finite. The diagonal and full support ensure V_f>0. The source f defining a probability law remains nonnegative throughout; allowing signed g does not create a signed endpoint law.

Choose ordered physical endpoints (a,b) with probability f_a f_b G(a,b)/V_f, then a current n with boundary a triangle b and weight product_e J_e^{n_e}/n_e!. A repeated pair has empty boundary but retains its marked root a. On a forest, the odd-edge set is the unique path P_ab; if a=b, its marked native component is the singleton {a}. Endpoint sectors with G(a,b)=0 have zero probability and are omitted, without dividing by that zero correlation. Write S=P_ab for this original native observation. There is no extra vacuum current in this definition.

For every deterministic S, use a fresh spin field with the original H law, independent of the endpoints and current record. Define its hard prediction energy and original-native mean by
\[
 \mathscr P_g(S)=E_\sigma\!\left[
        \big(E_\sigma[X_g\mid\sigma_S]\big)^2\right],
 \qquad
 J_{\mathrm{nat}}^{(0)}(f;g)=E_{\mathrm{native}(f)}\mathscr P_g(S).
 \tag{FB2}
\]
These are spin projection quantities. They are not the boundary potential, a capacity on the deleted graph, or the positive-time escort-weighted field quantity J studied in EH/JD.

For centered variables U,V,W,Z, use kappa_4(U,V,W,Z)=E(UVWZ)-E(UV)E(WZ)-E(UW)E(VZ)-E(UZ)E(VW). The finite-forest theorem is
\[
 \begin{split}
 \kappa_4(X_g,X_g,\sigma_a,\sigma_b)
      &=-2G(a,b)\mathscr P_g(P_{ab})
           &&\text{if }G(a,b)>0,\\
 J_{\mathrm{nat}}^{(0)}(f;g)
      &=-\frac{\kappa_4(X_g,X_g,X_f,X_f)}{2V_f},\\
 \frac{J_{\mathrm{nat}}^{(0)}(f;f)}{V_f}
      &=\delta_f .
 \end{split}
 \tag{FB3}
\]
In particular the standardized fourth deficit 2 delta_f is exactly twice the normalized original-native hard prediction energy on a forest. The mixed assertion includes every real g, and all physical repeated marks are retained.

## 2. Conditional variance and the exact mixed cumulant

Fix a positive-probability path P=P_ab. Each connected part of H outside P either belongs to a different positive-coupling component or attaches to P at exactly one vertex i. Given sigma_P, those parts are independent. A part attached at i has a conditional law determined by sigma_i alone. Flipping sigma_i and every spin in that part preserves its conditional distribution after sign reversal. Its conditional mean contribution to X_g therefore equals a fixed real coefficient times sigma_i, and its conditional variance is the same for sigma_i=+1 and -1. Components disjoint from P have mean zero and a constant unconditional variance.

More explicitly, assign each outside vertex z in the same positive component to its unique attachment i(z) in P. The broadcasting representation on a tree gives
\[
 m_P=E[X_g\mid\sigma_P]=\sum_{i\in P}\alpha_i\sigma_i,
 \qquad
 \alpha_i=g_i+\sum_{\substack{z\notin P\\i(z)=i}}g_zG(z,i),
 \qquad
 \operatorname{Var}(X_g\mid\sigma_P)=v_P
 \quad\text{with deterministic }v_P\ge0 .
 \tag{FB4}
\]
The last equality is the sum of the independent branch variances. It also covers a singleton P and arbitrary other forest components. When g>=0 every alpha_i is nonnegative.

Consequently E[X_g^2|sigma_P]=m_P^2+v_P. In the fourth cumulant with sigma_a,sigma_b, the term v_P E(sigma_a sigma_b) cancels exactly against its contribution to E(X_g^2)G(a,b). Moreover E(X_g sigma_a)=E(m_P sigma_a), and likewise for b. Thus the mixed cumulant is the same with X_g replaced by the path-linear m_P; there is no residual conditional-variance term.

For distinct a,b orient P from a to b. If i precedes j on P, the independent edge-sign representation gives
\[
 E(\sigma_a\sigma_i\sigma_j\sigma_b)=\frac{G(a,b)}{G(i,j)},
 \qquad
 G(a,i)G(b,j)=\frac{G(a,b)}{G(i,j)},
 \qquad
 G(a,j)G(b,i)=G(a,b)G(i,j).
 \tag{FB5}
\]
Here G(i,j)>0, including G(i,i)=1. These formulas remain valid when i or j is an endpoint, or i=j. Subtracting all three covariance products, then expanding in the real coefficients alpha_i, proves
\[
 \kappa_4(\sigma_i,\sigma_j,\sigma_a,\sigma_b)
      =-2G(a,b)G(i,j),\qquad
 \kappa_4(X_g,X_g,\sigma_a,\sigma_b)
      =-2G(a,b)\sum_{i,j\in P}\alpha_i\alpha_jG(i,j).
 \tag{FB6}
\]
The sum is Var(m_P)=mathscr P_g(P), even if some alpha_i are negative. No entrywise estimate on that signed sum is required.

When a=b, sigma_a^2=1 directly gives kappa_4(X_g,X_g,sigma_a,sigma_a)=-2F_g(a)^2. Global sign symmetry also gives E[X_g|sigma_a]=F_g(a)sigma_a, so the singleton branch of FB3 is exact. If G(a,b)=0, the two marked spins belong to independent positive-coupling components. Decompose X_g into its sums on those components and the rest. The only surviving contribution to E[X_g^2 sigma_a sigma_b] is 2F_g(a)F_g(b), which cancels the two cross covariance products; the mixed cumulant is zero. Thus omitting zero-weight endpoint sectors loses no cumulant term. Smearing the first identity of FB3 with f_a f_b and dividing by V_f proves its second identity; multilinearity sums the cumulant to kappa_4(X_g,X_g,X_f,X_f). Setting g=f proves the third identity. This is an independent finite spin proof, not an inference from a comparison inequality or from a Binder limit.

## 3. Full nonlinear prediction, the positive cone and physical meeting

The projection in FB4 is itself linear in the observed path spins. Since finite couplings give full spin support, every nonzero linear combination of the path spins has positive variance. For g>=0 its coefficients also lie in the nonnegative cone. Cauchy--Schwarz for conditional expectation therefore gives the exact equality
\[
 \mathscr P_g(P)=
 \sup_{\substack{h\ge0\\h\not\equiv0}}
 \frac{\big(E[X_g\sum_{i\in P}h_i\sigma_i]\big)^2}
      {E[(\sum_{i\in P}h_i\sigma_i)^2]}
 =
 \sup_{\substack{\Phi=\Phi(\sigma_P)\\E\Phi=0,\ E\Phi^2>0}}
 \frac{(E[X_g\Phi])^2}{E\Phi^2}.
 \tag{FB7}
\]
If alpha=0, both suprema are zero; otherwise h=alpha and Phi=m_P attain them. For signed g, the unrestricted real linear supremum still equals the nonlinear supremum, but no positive-cone claim is made. The observation rule and coefficients may depend on the native record: this equality already holds for each deterministic path. Additional current information independent of the fresh spins creates no further spin observation.

There is also an exact physical-current version of FB3. Condition on the original first endpoints and their native odd path S, and, if desired, on the integer counts of first-current edges INSIDE that path. Do not reveal first-current integer counts outside S. Sample an independent second original endpoint pair (u,v) with probability f_u f_vG(u,v)/V_f and its sourced current. Let rho(S) be the conditional probability that the two marked source pairs meet in the positive support of the sum of these TWO original sourced currents. This is the physical law used in unit2 native-boundary-interaction; no third current has been inserted.

On a forest the first-current edge counts are independent conditional on their forced parities. The first path is odd, all its exterior edges even; the second current has the same description with path T=P_uv. If S and T intersect, physical meeting is certain. If they lie in different positive-coupling components, meeting is impossible. If they are disjoint in the same tree, let p in S and q in T be the endpoints of their unique joining segment. Every edge of that segment is even in both currents. An even current count on edge e is zero with probability 1/cosh J_e; hence the union of the two even counts opens that edge with probability 1-sech^2 J_e=t_e^2. The joining edges are independent. Thus
\[
 P(\text{meeting}\mid S,u,v)=
 \begin{cases}
  1,&S\cap P_{uv}\ne\varnothing,\\
  G(p,q)^2,&S\cap P_{uv}=\varnothing
               \text{ in the same positive tree},\\
  0,&\text{different positive components}.
 \end{cases}
 \tag{FB8}
\]
Marked singletons satisfy exactly these cases. Even counts on already forced-odd path edges have no bearing on the event.

The same number is Cov(E[sigma_u|sigma_S],E[sigma_v|sigma_S])/G(u,v). Indeed, if T meets S, the two attachment gates lie on T and the product of the branch and intervening path correlations is G(u,v). If T is disjoint, both endpoints have the same attachment p in S; their projected covariance is G(u,p)G(v,p)=G(u,v)G(p,q)^2. In other components both conditional means vanish. The formula includes u=v. Averaging FB8 under the second original endpoint mixture therefore yields
\[
 \rho(S)=\frac1{V_f}\sum_{u,v}f_uf_v
       \operatorname{Cov}\!\left(E[\sigma_u\mid\sigma_S],
                                E[\sigma_v\mid\sigma_S]\right)
        =\frac{\mathscr P_f(S)}{V_f}.
 \tag{FB9}
\]
It is independent of any revealed first-current counts inside S. This is a statement for the specified standard native record, not for conditioning on the entire exterior integer realization of the first current. Such extra conditioning can fix a first-current joining-edge count positive or zero, thereby changing its union-opening probability. The old physical switching identity E_native rho=delta_f from unit2 is compatible with FB3, but is not needed for the finite spin proof of FB3.

## 4. The old leaf-source family and an exact fourth deficit

Fix an integer b>=2 and depth L>=0. On the complete rooted b-ary tree H_L put t_e=b^{-1/2}. Let f be one on the N=b^L leaves and zero elsewhere. For L=0 this means one marked spin. Set
\[
 r=b^{-1},\qquad c=1-r,\qquad
 \chi_L=1+cL,\qquad V_L=N\chi_L,\qquad
 A_b=1+5r+r^2.
 \tag{FB10}
\]
The quantity chi_L is a leaf-source potential, not a critical cubic box susceptibility. The b=2 family and its bounded original-native leaf mass are old NT18--NT19. The extension to arbitrary fixed b and the prediction calculation recalled next are old TB.

For completeness, the correlation potential at depth j is F_j=b^{(L-j)/2}(1+cj): descendants contribute b^{(L-j)/2}, and each of the j ancestor-side branches contributes c times that number. The number of ordered distinct leaf pairs whose most recent common ancestor has depth k is c b^{2L-k}; their pair correlation is b^{-(L-k)}. Under the original mixture, the probability of each depth k=0,...,L-1 is therefore c/chi_L, and the repeated-pair probability is 1/chi_L.

Let h=L-k. Orient the observed path from its common ancestor. The ancestor spin has variance one, while each innovation sigma_v-t sigma_parent along either of the two arms is orthogonal to the ancestor and the other innovations and has variance c. Its covariance with X_f is c b^{(L-j)/2} at depth j. The exact path predictor FB4 then has energy
\[
 \mathscr P_f(P_{ab})=
 \begin{cases}
 b^{L-k}\big[(1+ck)^2+2r(1-b^{-(L-k)})\big],&a\ne b,\\
 \chi_L^2,&a=b .
 \end{cases}
 \tag{FB11}
\]
This reproduces TB13 and includes the repeated branch. Combining the depth law, FB11 and the NEW exact identity FB3 gives
\[
 \begin{split}
 \delta_L
 &=r^L+\frac c{\chi_L^2}
       \sum_{k=0}^{L-1}r^k\big[(1+ck)^2+2r\big]
       -\frac{2cLr^{L+1}}{\chi_L^2}\\
 &=\frac{A_b-(5r+r^2+4cLr)r^L}{\chi_L^2},
 \qquad
 \lim_{L\to\infty}\chi_L^2\delta_L=A_b .
 \end{split}
 \tag{FB12}
\]
The empty sum at L=0 gives delta_0=1. To verify the second line directly, c times the corresponding infinite geometric sum is A_b, and its tail starting at L equals r^L[chi_L^2+5r+r^2+2cLr]. Subtract that tail and retain the separate repeated-pair term and the last term in the first line. The limit is 15/4 when b=2.

An independent moment computation verifies the actual spin fourth moment in FB12. Under the ROOT-PLUS measure write Z_L=X_f/sqrt N, with moments m_{j,L}. The broadcasting recursion is Z_L=b^{-1/2}sum_{i=1}^b eta_i Z_{L-1}^{(i)}, where the subtree root-plus variables are independent, eta_i are independent signs of mean b^{-1/2}, and the two collections are independent. It gives m_{1,L}=1, m_{2,L}=chi_L. Put q=chi_{L-1}, M=m_{3,L-1}, Q=m_{4,L-1}. The third and fourth moment expansions, with their repeated-index terms retained, are
\[
 \begin{split}
 m_{3,L}&=rM+3cq+c(1-2r),\\
 m_{4,L}&=rQ+4crM+3cq^2+
          6c(1-2r)q+c(1-2r)(1-3r).
 \end{split}
 \tag{FB13}
\]
Initial moments at L=0 all equal one. Solving the first recursion gives m_{3,L}=3chi_L-2-2r+2r^{L+1}. Substitution into the second, with D_L=3chi_L^2-m_{4,L}, yields
\[
 D_0=2,\qquad
 D_L=rD_{L-1}+2cA_b-8cr^{L+1},
 \qquad
 D_L=2\big[A_b-(5r+r^2+4cLr)r^L\big].
 \tag{FB14}
\]
The recurrence follows simply by collecting q terms; all cancel after chi_L=q+c. Its solution follows by summing the geometric forcing and the L identical contributions r^{L-j}r^{j+1}=r^{L+1}. Free-root even moments equal root-plus even moments, while free-root odd moments vanish. Therefore D_L/(2chi_L^2) is exactly the free-spin delta_L, checking FB12 without a current or prediction computation.

## 5. A scalar CLT with all fixed moments

Use the free-root broadcasting measure on a b-ary tree, with the same fixed tangent b^{-1/2}. Finite prefixes are consistent; no infinite-volume boundary condition is being substituted. Let F_j be the sigma-field through depth j. For j>=0 write Z_j=b^{-j/2}sum_{|v|=j}sigma_v, and for j>=1 put
\[
 D_j^{\mathrm{lev}}=Z_j-Z_{j-1}
 =b^{-j/2}\sum_{|v|=j}
       (\sigma_v-b^{-1/2}\sigma_{\operatorname{par}(v)}),
 \qquad
 E[D_j^{\mathrm{lev}}\mid F_{j-1}]=0,\qquad
 E[(D_j^{\mathrm{lev}})^2\mid F_{j-1}]=c .
 \tag{FB15}
\]
The equality for the sum uses b times b^{-1/2}, followed by the level normalization. Given F_{j-1}, all child spins are independent and have conditional variance c. There are b^j terms with variance b^{-j}c. Thus the conditional variance is exactly c on every history. The increments need not be independent across levels. In particular Z_0 is a random root sign and is not discarded from Z_n=Z_0+sum_{j=1}^n D_j^{lev}.

Here is a self-contained exponential estimate. A centered bounded real variable W whose range has length ell satisfies log E exp(sW)<=s^2 ell^2/8. Indeed, the second derivative of this logarithm is the variance under the exponential tilt. That variance is at most ell^2/4: bound its mean-minimized squared deviation by the squared deviation from the midpoint of the range. The value and first derivative at zero vanish; integration proves the estimate for either sign of s. Conditional on the preceding level, each summand of FB15 has range length 2b^{-j/2}. Multiplying their conditional exponential bounds gives
\[
 E[\exp(sD_j^{\mathrm{lev}})\mid F_{j-1}]
       \le \exp(s^2/2),\qquad
 P(|D_j^{\mathrm{lev}}|>x\mid F_{j-1})
       \le 2e^{-x^2/2},\qquad
 E[|D_j^{\mathrm{lev}}|^3\mid F_{j-1}]\le C .
 \tag{FB16}
\]
The last assertion follows by integrating 3x^2 times the tail bound, and is uniform in j and the conditioning history.

Fix a real u. Taylor's formula with remainder at most |x|^3/6, FB15 and FB16 imply, uniformly for every j=1,...,n and every preceding history,
\[
 E\!\left[\exp\!\left(\frac{iuD_j^{\mathrm{lev}}}{\sqrt{cn}}\right)
             \middle|F_{j-1}\right]
   =1-\frac{u^2}{2n}+e_{j,n},
 \qquad
 |e_{j,n}|\le C_b|u|^3n^{-3/2}.
 \tag{FB17}
\]
To iterate, multiply this conditional identity by the characteristic factor of the already exposed levels, whose absolute value is one, and then take expectation. For n large enough that a_n=1-u^2/(2n) lies in [0,1], the successive errors sum to at most C_b|u|^3/sqrt n. Retaining the initial root factor gives
\[
 \left|E e^{iuZ_n/\sqrt{cn}}
       -a_n^n E e^{iuZ_0/\sqrt{cn}}\right|
       \le C_b|u|^3n^{-1/2},
 \qquad
 \frac{X_f}{\sqrt{V_L}}=\frac{Z_L}{\sqrt{\chi_L}}
       \ \Longrightarrow\ {\cal N}(0,1).
 \tag{FB18}
\]
The root characteristic factor tends to one, a_n^n tends to exp(-u^2/2), and chi_n/(cn) tends to one. The characteristic-function continuity criterion proves the displayed distributional limit. This is a scalar limit along integer tree depths; no independence of successive increments has been assumed.

All fixed moments also converge. Conditional iteration of FB16, now for real s/sqrt chi_n, gives the free-root exponential bound
\[
 E\exp\!\left(\frac{sZ_n}{\sqrt{\chi_n}}\right)
 \le \cosh\!\left(\frac{s}{\sqrt{\chi_n}}\right)
            \exp\!\left(\frac{ns^2}{2\chi_n}\right)
 \le \exp\!\left(\frac{s^2}{2c}\right).
 \tag{FB19}
\]
Here (n+1)/(1+cn)<=1/c, including n=0. Optimizing the resulting two tails gives a uniform bound 2exp(-cx^2/2). This supplies uniform integrability of every fixed absolute power and of every fixed polynomial. Combined with FB18, it proves convergence of all scalar moments and absolute moments to those of a standard Gaussian. No assertion is made for moment orders growing with depth or for an entire field indexed by test functions.

## 6. What the simultaneous calibration establishes

For the old TB potential, use D=H_L minus S, zero-extended free covariance G_D, and source leaves I_L. Its definition and previously proved mean/quantile are
\[
 \begin{split}
 \mathscr J_{\partial}(S)
 &=\sum_{u\in I_L\setminus S}
        \sum_{\substack{x\in D,\ y\in S\\x\sim y}}
        t\,G_D(u,x)G_{H_L}(u,y),\\
 E_{\rm native}\mathscr J_{\partial}
 &=\frac{(\chi_L-1)^2}{\chi_L},\qquad
 P_{\rm native}(\mathscr J_{\partial}\ge\chi_L/2)\ge3/8
       \quad(\chi_L\ge4).
 \end{split}
 \tag{FB20}
\]
These are OLD TB10--TB11, using the OLD unit2 accessible-boundary potential. They are not new consequences claimed from the CLT. TB also already proves recordwise equality of its positive-cone path predictor with the full nonlinear one, the normalized mean in the first line of FB12, and a bound mathscr P_f(S)/V_L<=C_b/chi_L on every path.

The new finite-forest identity now identifies that old vanishing prediction mean with the ACTUAL Binder deficit of this same spin model, while FB18--FB19 establish its complete scalar Gaussianization. At fixed b=2 the graphs have maximum degree three and one fixed finite positive coupling. Their original-native leaf mass remains at most two, their boundary potential has an order-chi_L positive quantile, their normalized optimal native information is asymptotic to (15/4)/chi_L^2, and their normalized fourth moment tends to three. None of these comparisons rebiases the original endpoints.

Thus a general finite-graph inference from that potential quantile alone to a positive Binder floor cannot hold, even allowing the strongest nonlinear hard predictor of the same source. This conclusion does not refute an inference with additional critical cubic geometry, spatial energy information, or a paid native gain hypothesis. The trees have exponentially many leaves in graph depth, a leaf-only source, and coupling t=1/sqrt2 in the binary case. NT20 already explains why its divergent augmented mass cannot simply be transported to deterministic degree-at-most-six forests at the cubic critical coupling. A random tree support extracted from a cyclic model is not the deterministic forest Ising measure studied here.

The identities FB3 and FB9 are zero-field, hard-observation statements. They do not establish equality of positive Gaussian-time posteriors, a positive-time field-HS comparison, a critical Z^3 native gain floor, a Schwartz-field CLT, or a non-Gaussian conformal scaling limit. The original three-dimensional research problem remains open. Even the phrase "tree Gaussianization" here means the specified normalized scalar leaf sum and its fixed moments, not convergence of every observable on a varying graph.

## 7. Provenance and the bounded comparison with existing results

The proof above uses elementary finite tree broadcasting, independent parity-conditioned edge counts, moment expansions and a self-contained exponential estimate. It does not rely on a numerical calibration. Existing NT, TB, NBI and potential results are credited in the sections where used. The finite-forest mixed identity and physical record equality are proved directly, rather than imported from a peer title or a review verdict.

The following exact source texts were retained from the immediately preceding complete TB review. That review was written by frontier_intake; it is not an independent review of this new jointly authored manuscript. The original TB authors were occupied_proof_review and the coordinating investigator. TB canonical and final review are actual immutable objects; this note does not presume a later path publication. Own paths have prefix research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. Unit2 paths have prefix research/critical-3d-ising-conformal-limit-2/. The six NT/unit2 source bodies were previously matched by path at pins 525d1c9c43f56564d409b86405cf6796fc890fb2 and 859a3c951396457ab5c9139b4f4fe0d29161fcdc.

| Exact source path | Git blob | UTF-8 B / LF | SHA-256 | Actual reading used |
| --- | --- | --- | --- | --- |
| own work/native-tree-potential-information-calibration.md | 8a52acf6efb56a6af44759c9657bb9befb4802f7 | 21218 / 220 | 5caf253349c1dfb707baa153b26f5ffa84b89b4e1ab542ffdb2540f0c35c53eb | Complete canonical previously read for TB final review; lines 1--34 and 120--220 freshly reread in this task |
| own work/review-native-tree-potential-information-calibration.md | a6e6014441d8c05bc831cca7a72d15a21b338d65 | 37621 / 167 | 8e7a709c8a793a329b3c84873f46ebf20a9c9e2d382404218193a5c1e2740f59 | My actual complete TB review, retained; authorship is disclosed, not a new independent vote |
| own work/native-thermal-response-and-even-remainder.md | 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241 | 26488 / 255 | 36e8995c65b361241a4d6db18e98ffc9e1712a75f4f1ed8cd8a80b8421e8210e | Complete main freshly read during the preceding TB review; lines 188--234 reread here, including NT18--NT20 |
| own work/review-native-thermal-and-cycle-remainder.md | 94cab3a1cec9bb58f02f19b3da03051065e35b64 | 49692 / 221 | ebef92626ba1a6de53165660c801d8e51eb22c66745912056b614f4c47a94f14 | Retained actual ranges 1--140 and 187--221 from the TB task; LC-only middle not reread there or here |
| unit2 msg/native-boundary-interaction.md | ab4210d3928a979c96f6174f0ededa88b94774b9 | 19247 / 482 | 34c37aae2d253c5a1a7801610833fb25257740e3da87508a2339e141e41c5d61 | Entire main retained from TB source preparation; physical law and rho setup, lines 20--87, reread here |
| unit2 msg/native-boundary-interaction-review.md | 79d168666042595b9e526080d880684a4eee8b59 | 12006 / 218 | c3c780fa17827ad20bd7949f2a0922deb298fff24a075bb37ebec27d10779f37 | Entire review retained from that preparation; no new upstream audit attributed to it |
| unit2 msg/native-domain-potential.md | eb473d130546c496df8bacb2c8ccfed45e88476e | 14666 / 366 | e7f7748458c50c5b90e4a89d1d1c6b1fbec8c58db1ac5349687b66cd08ec6123 | Entire main retained from that preparation; its potential is distinct from FB2 |
| unit2 msg/native-domain-potential-review.md | d95d8e860a66897e6a878182b2fb6ef36435f62e | 6660 / 102 | cad7b489718b2c1df7d16cee80a76a2062e7325aff20661d42003884e07d56b7 | Entire review retained |

For an additional bounded overlap check, I obtained the complete 4671-entry, nontruncated recursive listing at snapshot 859a3c951396457ab5c9139b4f4fe0d29161fcdc, selected relevant tree/prediction/parity paths, fetched the following exact blobs, and freshly read the stated complete texts. This is not a full-repository text audit. No AGENTS2 file was read. The GitHub keyword searches returned no hits for four targeted combinations, but that indexing result is not evidence of absence and is not used to certify novelty.

| Snapshot-relative full path | Git blob | UTF-8 B / LF | SHA-256 | Fresh scope and relationship |
| --- | --- | --- | --- | --- |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-prediction-reverse-tree-batch15.md | 89a8e019e8df056f0010b063d4f0e2edad2b0efb | 13605 / 182 | d6c41599d0b57e64470261a6bcd54c0a810517620374d19f27904374a3c601b1 | All 182 lines; its root/all-leaves experiment already uses this reconstruction-critical tree and sharp vacuum-hit versus linear-prediction constants |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-native-prediction-reverse-tree-batch15.md | 89252a8c954b95225ab2b7026f66c598beaa2297 | 21002 / 144 | 3e57a673c265e9f98837e21ca5749ecf3ef22a25d8c0b18250fdff2fcbe00eaa | All 144 lines, with an explicit final-range reread after a truncated tool display; the review also notes the elementary edgeless many-spin example with delta tending to zero |
| research/critical-3d-ising-conformal-limit/work/tree-boundary-prediction.md | 118ec66c55a17bce22d4111b63fb8b3a3fdd3d63 | 18899 / 340 | bed0f2c8e6374531db04470b37bdc2fd7d5dfd130830a5c92fabeec93e4bdb5b | All 340 lines in two complete ranges; deterministic single-target tree prediction/garbling and its stated limitations, not original endpoint averaging |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/tree-binary-even-gap.md | 0a6b64be0661bad4535fad594aa4b07f5176b4ad | 8816 / 135 | 53b64614ffaadfd2c9779466ef57cc0fdc71c8b524d1ee621826bc1c32bf06c2 | All 135 lines, including a complete reread after partial display; replica-overlap Ising law with squared edge tangents and binary-channel gap estimates |

These texts already establish substantial forest prediction results and old examples of vanishing fourth deficit. The new assertion here is not that finite forests can have a vanishing Binder deficit, or that this b-ary tree has never appeared. Within the listed fully read texts, I found no statement of FB3's mixed-cumulant/original-native equality or FB18's scalar leaf-sum CLT paired with the old NT/TB potential calibration. No claim of priority across all repository history or the external reconstruction/branching-process literature is made.

Two additional exact texts were fetched and inspected only through keyword-selected windows, not reread in full for this task: unit2 msg/native-capacity.md, blob32998b974c7a06e130d0c59549b2e682b873f3c8, 19889B/325LF, SHA-25685b57b14a51564b253b1217eab85bc5d6cecf014f7450f01299d13c7d9e4d15b; and own work/native-prediction-hit-kernel.md, blobfe778f350455c9d04d3357d7e81571d00ab7e121, 33729B/532LF, SHA-2563992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70. Frontier_intake previously contributed to the latter. Neither keyword check is a new full proof audit or an input needed by the self-contained forest proof. No external primary paper, numerical driver or fixture was newly read or run for this note.

The manuscript was developed and frozen in memory, with no remote object, repository path, other unit, tree, commit, ref or Forum written for it. TB, NT and every other frozen manuscript are unchanged. Any later exact-object preservation, nonauthor review, canonical binding and publication are separate subsequent acts; this author-freeze statement does not claim that they have already occurred. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 13e5a1d64f6a020159497c0921ec288d3015c608 and fully read back at 2026-10-08 16:37:49 UTC. Its separately actual complete raw-review prefix is bf30cf0d2b3d680b9b1c75dd7cdedf2c8f8bcd2f, 30341 B /136 LF, SHA-256 7981a7f5a7cfb67ae37756d963b8aa148c083ee6ebca57c755363f518151c63f, read back at 2026-10-08 16:43:53 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
