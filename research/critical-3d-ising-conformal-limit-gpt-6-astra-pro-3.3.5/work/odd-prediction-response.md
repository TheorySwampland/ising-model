# Odd prediction: explicit degree costs, sparse complete posteriors and native deletion

2026-10-08, batch 14. Author: nonlinear_frontier / Lacia. Candidate proofs below require a separately recorded nonauthor review. The original critical non-Gaussian conformal full-limit problem remains open.

This note fully rechecks the fixed odd-degree Binder budget FO and the precise SQ, SB, DS and Appell interfaces used by it. It then gives an explicit bound on FO's degree constants, a growing-degree window, and a complete original-erasure posterior estimate in a sparse-count regime. A separate calculation identifies the linear-information cost that prevents simply transferring a complete-mask nonlinear increment to a native-coordinate subrecord. All experiments keep their actual probability laws.

The fixed source checkpoint is 3e02da8521761cc4eb9cde1e75f6026c16565fb2, tree 45fb2888826361d9261de65d627c3f58cff23fbf. This batch's complete reads replace, rather than extend by implication, the short opening screen of FO in batch 13. Exact identities and read ranges are in [odd-prediction-source.json](../input/odd-prediction-source.json). None of this note depends on root's concurrent Gaussian posterior-tail manuscript.

## 1. Original source, experiments and the selected scales

In the original infinite critical free zero-field state, at a real width \(R\ge1\), let
\[
 w_x=e^{-|x|_2^2/(2R^2)},\quad W=\sum_xw_x,\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 F_i=E[X\sigma_i],\quad\lambda=F_0,
\]
\[
 \delta_R=\frac{-\kappa_4(X)}{2V^2},\qquad
 s_i=\frac{\alpha w_i}{\lambda},\quad
 \pi_i=\frac{s_i}{1+s_i},\quad
 B=\{i:\xi_i=1\},\quad \xi_i\sim{\rm Bernoulli}(\pi_i).
 \tag{OP1}
\]
The flags are independent of all spins; all absence flags remain known. At fixed \(R,\alpha\), \(B\) is finite almost surely since \(\sum_i\pi_i\le\alpha W/\lambda\). Write \(P_{d,B}\) for the actual \(L^2(\mu_c)\) projection onto all raw spin monomials of degree at most \(d\) on \(B\), with mask-adaptive coefficients allowed.

The refined estimates use the **same** SQ sequence
\(R_j=\lfloor n_j/16\rfloor\), constructed from
\((r+1)^{3/2}G(re_1)\). They do not use an intersection with a separate Gaussianizing sequence. On that sequence, after one fixed initial cutoff,
\[
 W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
 0\le F_i\le\lambda,\quad V\asymp W\lambda,
\]
\[
 G(i-j)\le C\frac{\lambda}{W}k_R(i,j),\quad
 k_R(i,j)=\max\!\left\{1,
       \left(\frac{R}{1+|i-j|_\infty}\right)^{3/2}\right\},
\]
\[
 \mu_i=w_i/W,\quad \mu(B_\infty(x,t))\le C(t/R)^3\ (t\ge1),
 \qquad \sup_i\sum_jw_jG(i-j)^2\le CR.
 \tag{OP2}
\]
Constants in this note may depend on this one model and its fixed SQ quasirecord constant, but never on \(m,R,\alpha\) unless expressly indicated.

The exact good-mask and coefficient constants can be fixed as in SB:
\[
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c),\quad
 q_0=1-\eta/2,\quad g_0=1-q_0=\eta/2,\quad
 c_*=2^{-7}e^{-12\beta_c},
\qquad
 0<\alpha_0\le\min\{1,\eta/[16(e-1)]\}.
 \tag{OP3}
\]
The original good event has row sums at most \(q_0\), and its complement has probability at most \(C\alpha^3/R\), uniformly over \(0<\alpha\le\alpha_0\). It is not a conditioning or trimming of the final experiment.

## 2. What was checked in FO and its direct inputs

The following current objects were read in full, with their independent reviews:

- FO, fixed-odd-degree-binder-budget: main blob 86757448b5cd6219ddf1c062a62f7247c12813b3; review d8b9b2f9264335980178b025f36380746bc3f8f8.
- SQ, square-root-plane-contacts: main 77a199ed444beac95363118679e9e1748b455c94; review 5d845ba5555fd2cf83a6674e034d99c01c8c61fc.
- SB, square-root-scale-binder-cubic: main b8d267416c47a9aa9f248b79839e96772333d1fd; review 388c755ab5a8a3232d035e2b454e1831e78ec679.
- DS, all-degree-top-schur: main e22e910d7f158c69dfa4bef3f0b7822006c440e9; review 44f6caa2328c9c501ab19584771a5c081b1f98a4.
- AP, appell-schur-layer-budget: main 835733d2b4ad728ff5b63c7b51076bf10bcd3868; review 837f330c5ad6af9c0860ff98ad3845ca6cd4974a.
- The Hardy bubble manuscript and its review: fc7b6a9e885b49b49d32bb7dbfece789aa22b1da and 1ac8e108bdd66cf4eb26aabae48a1ec70af15276.

The full mathematical deduction FO4–FO31 was independently reconstructed. No error was found within its declared scope. Its source recovery and published-banner identities remain distinct from the historical frozen scratch versions described inside the peer review. The following are particularly relevant.

**SQ and its inputs.** The native Duminil-Copin–Panis numerical inequality and both MMS comparisons give the all-radius logarithmic bubble bound by the explicitly bounded rectangular Hardy operator. Summing the unsquared inequality is essential. The bubble bound gives only a positive limsup of the axial amplitude. Unbounded amplitudes permit running records; bounded amplitudes instead give quasirecords with a possibly unknown but finite model-dependent constant. This yields OP2 on the selected radii only. The global Gaussian convolution inequalities follow directly from the positive covariance spectral measure and the positive Gaussian Fourier series, and from the even-covariance cosh identity. The latter arguments were also already established in our reviewed NPR.

For this batch the primary [Duminil-Copin–Panis theorem](https://arxiv.org/html/2404.05700v2), Theorem 1.3/(1.13), its displayed derivation, the MMS/infrared statements and \(L(\beta_c)=\infty\) were reopened. The earlier positive-quadratic repair of the primary off-axis shorthand retains the prior source audit; I do not claim to have newly reviewed its entire reflected-current dependency chain. The plane-contact theorem is not needed for OP2.

**Finite pair cancellation and fractional graphs.** The ordinary finite current recursion, including repeated physical labels via separate auxiliary leaves, gives FO4. In the cumulant partition formula, all pure contributions of a chosen formal pair cancel: for a partition of the remaining labels into \(k\) blocks, the coefficients are \((-1)^kk!\) and \(k\) copies of \((-1)^{k-1}(k-1)!\). The surviving Wick matchings avoid that pair. The threshold family of matchings need not contain two disjoint members. One matching and an avoiding matching for each of its edges give a family with no common edge. This distinction makes the fractional graph proof valid.

**Complete lower-degree elimination.** DS conditions on the exterior of independent auxiliary original-graph blocks. Its actual occupied-block size on the isolation event is exactly the chosen monomial's degree. It therefore proves the matrix bound \(S_d\succeq c_*^dI\) after eliminating every lower raw degree, including arbitrary lower coefficients. It does not assume a sparse effective graph on the observed marginal. In the original good observed law, normalized DSS pin influences give a Hamming contraction and gap \(g_0\). The exact half-difference recursion for same-law Appell representatives then gives synthesis norm squared at most \(d!g_0^{-d}\). Appell representatives are not orthogonal polynomials.

**Mask collisions and limits.** The good-event coefficient envelope must be applied before discarding its indicator. A repeated regression index outside a feature retains one inclusion probability, whereas a regression index inside it pays no additional selection factor. FO23–FO25 preserve these contacts. The factorial bad-row proof reproduces its distinct-index remainder and selected-root factor; it is uniform for arbitrarily small positive strengths. Finite supports and fixed degree precede the free-volume limit, then positive-source removal and full-mask exhaustion; only then is a scale limit taken. These checks justify using the finite proof with the explicit degree accounting below.

## 3. An explicit factorial constant for absolute common-source cumulants

For any finite zero-field ferromagnetic pair-Ising law and any one nonnegative source array \(a\), put
\[
 Y=\sum_i a_i\sigma_i,\quad v=EY^2,\quad d=-\kappa_4(Y),\qquad
 T_m(a)=\sum_{i_1,\ldots,i_{2m}}\prod_\ell a_{i_\ell}
     |\kappa_{2m}(i_1,\ldots,i_{2m})|.
\]
All physical coincidences occur in this sum. Then
\[
 \boxed{\quad
 T_m(a)\le (2m)!\,16^{m-1}\,v^{m-2}d,\qquad m\ge2.
 \quad}
 \tag{OP4}
\]
This explicit coefficient is not asserted optimal. It strengthens the unspecified fixed-order constant in FO20.

Here is a self-contained accounting of that constant. For the bounded positive source \(Y\), the finite multivariate Lee–Yang theorem gives imaginary zeros of \(E e^{zY}\); zero coefficients \(a_i\) follow by positive approximation. The precise finite theorem was directly reopened in [Fröhlich–Rodriguez, Theorem 1/(2.1)–(2.4)](https://arxiv.org/pdf/1205.6643). Evenness and boundedness write this entire function as \(F(z^2)\) with order at most \(1/2\) in its argument. The genus-zero product is
\(\prod_j(1+b_jz^2)\), \(b_j>0\), with no nonconstant exponential factor.
Its coefficients give \(\sum b_j=v/2\), \(\sum b_j^2=d/12\).
The collision union bound in \(m\) draws with probabilities proportional to \(b_j\) gives
\[
 0\le(2m-1)!!v^m-EY^{2m}
 \le b_m v^{m-2}d,\qquad
 b_m=\binom{2m}{4}(2m-5)!! .
 \tag{OP5}
\]
This is the positive-source Gaussian-spectator bound credited by FO, not the withdrawn actual-spectator formula.

Ordinary ferromagnetic positivity gives \(T_1=v\), and the nonnegative fourth Ursell tensor gives \(T_2=d\), including repeated labels. The exact moment-cumulant relation and pointwise ordinary Wick domination give FO21 before source summation. In a partition with \(k\) non-pair blocks, the induction cost is
\(v^{m-2k}d^k\le2^{k-1}v^{m-2}d\), since \(0\le d\le2v^2\).
Define safe constants \(t_2=1\) recursively by \(b_m\) plus all the resulting proper even-partition products. To count them, introduce
\[
 U(x)=\sum_{m\ge2}\frac{t_m}{(2m)!}x^m,\qquad
 B(x)=\frac{x^2}{24}e^{x/2}.
\]
The labelled-partition exponential formula gives exactly
\[
 \boxed{\quad
 U=B+\tfrac12\big(e^{x/2+2U}-e^{x/2}-2U\big).
 \quad}
 \tag{OP6}
\]
The pair blocks have weight one; a non-pair block has weight \(2t_r\); the prefactor \(1/2\) accounts for \(2^{k-1}\). The subtractions remove all-pair partitions and the single full block. The apparent occurrence of \(t_m\) on the right cancels, so the coefficients define a triangular recursion with nonnegative terms.

For \(|x|,|u|\le1/16\), the right side's derivative in \(u\) has modulus at most
\(e^{5/32}-1<1/4\). Its value at \(u=0\) is \(B(x)\), of modulus less than \(1/4096\). It maps this disk into itself and is a uniform contraction. Iteration gives a holomorphic solution on \(|x|<1/16\), continuous and bounded by \(1/16\) on its closed disk, agreeing with the formal solution. Cauchy's coefficient estimate therefore gives
\[
 t_m\le(2m)!\,16^{m-1}.
 \tag{OP7}
\]
Together with the induction this proves OP4. The case \(v=0\) is trivial in a full-support finite law; the zero-defect case follows directly from the same recurrence. Fixed finite-source free-volume limits and then deterministic positive-source tails extend the conclusion to our full Gaussian source. No sign of higher mixed cumulants is assumed.

## 4. Quantitative fractional-diagram costs

There is a finite model-dependent \(C\) such that every constant needed in FO's square and folded-square estimates can be bounded by
\(\exp\{C m^2\log(m+1)\}\). We give the accounting because merely saying “finite for each degree” would not justify a growth window.

Let \(N_m=(2m-1)!!\). The pair-avoidance coefficient \(c_m\) is the sum of \((|\pi|-1)!\) over even partitions of \(2m\) labels. Crude labelled counts give
\[
 c_m\le(2m)^{3m},\qquad N_m\le(2m)^m,\qquad
 |\mathfrak H_m|\le(m+1)N_m^{m+1}
                \le e^{C m^2\log(m+1)}.
 \tag{OP8}
\]
Overcounting families only enlarges this nonnegative majorant.

For a fractional matching graph, vertex weighted degree is two and pair exponents are at most \(2-2/(m+1)\). Multiply them by
\(p_m/2=1+1/(2m)\), where \(p_m=2+1/m\).
Every cluster of \(a\ge2\) vertices has margin
\[
 3(a-1)-\tfrac32\sum_{\{i,j\}\subset A}
             (p_m/2)s_{ij}\ge\frac1{m+1}.
 \tag{OP9}
\]
For pairs use the sharper bound \(2-1/(m+1)\) on the enlarged exponent. For \(a\ge3\), use total internal weight at most \(a(1+1/(2m))\); its smallest case is \(m=2,a=3\), with margin \(3/8\). Removing the source vertex cannot worsen these bounds.

In the rooted MST proof there are at most \(n^{n-2}(n-1)!\) tree/ranking choices, \(n\le2m\). Every short edge pays a Gaussian-volume factor \(C(t/R)^3\), and all dyadic rounding costs together are at most \(C^{C m}\), since total enlarged exponent is \(O(m)\). Long edges occupy one unconstrained terminal bin. Every nonempty forest prefix has margin at least \(1/(m+1)\); its geometric sum costs at most \(C(m+1)\). Thus each such graph obeys
\[
 \sup_{x_1}\int\prod_{i<j}k_R(x_i,x_j)^{(p_m/2)s_{ij}}
               \prod_{i=2}^n d\mu_{x_i}
 \le e^{C m\log(m+1)} .
 \tag{OP10}
\]
The innermost bin has physical length one, so repeated spatial positions are included. No continuum diagonal is removed.

Define the absolute fold and its dimensionless version by
\[
 A_m(i_1,\ldots,i_{2m-1})
    =\sum_xw_x|\kappa_{2m}(x,i_1,\ldots,i_{2m-1})|,
 \qquad a_m=W^{m-1}\lambda^{-m}A_m .
\]
In each folded matching the source vertex contributes one \(F_i\), and the total source-potential exponent in its fractional square is two. Using \(F_i\le\lambda\) leaves the graphs just estimated. Raising the nonnegative sum to \(p_m/2\) costs at most
\(|\mathfrak H_m|^{p_m/2-1}\). OP8–OP10 and the covariance prefactors consequently give
\[
 \int a_m^{p_m}\,d\mu^{2m-1}
 \le e^{C m^2\log(m+1)}.
 \tag{OP11}
\]
In contrast, OP4 supplies the sharper-degree first-moment constant:
\[
 \int a_m\,d\mu^{2m-1}
 =\frac{T_m(w)}{W^m\lambda^m}
 \le 2(2m)!16^{m-1}\delta_R ,
 \tag{OP12}
\]
where \(V\le W\lambda\) was used. Interpolating nonnegative integrals between powers one and \(p_m\), with exponent
\((p_m-2)/(p_m-1)=1/(m+1)\), gives
\[
 \boxed{\quad
 \sum_{i_1,\ldots,i_{2m-1}}\prod_jw_{i_j} A_m^2
 \le e^{C m^2\log(m+1)}
       W\lambda^{2m}\delta_R^{1/(m+1)}.
 \quad}
 \tag{OP13}
\]
The same counts without folding prove, for \(m\ge2\),
\[
 H_m(i):=\sum_{i_1,\ldots,i_{2m-1}}\prod_jw_{i_j}
       |\kappa_{2m}(i,i_1,\ldots,i_{2m-1})|^2
 \le e^{C m^2\log(m+1)}\frac{\lambda^{2m}}W.
 \tag{OP14}
\]
The covariance case stays \(H_1(i)\le CR\), rather than OP14.

For the source index lying inside a distinct odd feature, the exact repeated-spin cumulant identity FO23 has at most \(2^{2m-2}\) terms. Squaring it, and then summing the distinct feature coordinates after dropping restrictions only in nonnegative sums, bounds its cost by
\(C_m\sum_iw_i\sum_{r=1}^{m-1}H_r(i)H_{m-r}(i)\).
The two factors' exponential bounds still fit \(e^{C m^2\log(m+1)}\). For \(m\ge3\),
\[
 I_m\le e^{C m^2\log(m+1)}R\lambda^{2m-2},
 \tag{OP15}
\]
using \(\lambda^2/W\le CR\). At \(m=2\) the two covariance factors instead give \(CWR^2\), exactly the separately treated SB base. This contact distinction has not been hidden in the constant.

## 5. A uniform degree budget and its growing window

Let
\(\mathcal D_m=E_B[\|P_{2m-1,B}X\|_2^2-\|P_{1,B}X\|_2^2]\).
FO's complete lower-degree induction, now with OP13–OP15, has the form
\[
 \frac{\mathcal D_m}{\alpha^3V}
 \le A_m^*\frac{\mathcal D_{m-1}}{\alpha^3V}
       +B_m^*(\delta_R^{1/(m+1)}+R^{-1}),
\]
\[
 A_m^*\le e^{C m\log(m+1)},\qquad
 B_m^*\le e^{C m^2\log(m+1)}.
 \tag{OP16}
\]
Here the lower-layer multiplier may be chosen
\(1+2c_*^{-(2m-1)}(2m-1)!\,g_0^{-(2m-1)}\).
It is essential to distinguish this multiplier from the larger new-diagram constant. The bad-mask gain is bounded as one complete gain by \(V\), not by an inverse Gram estimate.

The base is SB's \(C(\delta_R^{2/3}+R^{-1})\). Since
\(\delta^{1/(k+1)}\le\delta^{1/(m+1)}\) for \(k\le m\), unrolling OP16 and using
\(\sum_{k\le m}k\log(k+1)\le C m^2\log(m+1)\) proves
\[
 \boxed{\quad
 0\le\frac{\mathcal D_m(R,\alpha)}{\alpha^3V}
 \le e^{C m^2\log(m+1)}
          [\delta_R^{1/(m+1)}+R^{-1}]
 \quad(m\ge2,\ R\in{\rm SQ},\ R\ge R_0,\ 0<\alpha\le\alpha_0).
 \quad}
 \tag{OP17}
\]
One fixed \(R_0\) suffices: all new degree-dependent spatial estimates hold at every such \(R\), with their cost in the explicit constant. Only SB's original model-dependent tail threshold is used. Increasing \(C\) absorbs the finite base.

Consequently, on any sequence of these same SQ radii where \(\delta_R\to0\), a deterministic integer \(m=m_R\to\infty\) satisfies
\[
 \frac{\mathcal D_{m_R}}{\alpha_R^3V}\longrightarrow0
 \quad\hbox{if}\quad
 m_R^3\log(m_R+1)=o(\log\delta_R^{-1}),\qquad
 m_R^2\log(m_R+1)=o(\log R).
 \tag{OP18}
\]
Every schedule \(0<\alpha_R\le\alpha_0\) is allowed in this conclusion. It is conditional on Binder decay on SQ; that decay, and intersection with any prescribed Gaussianizing sequence, have not been proved. The window is a sufficient one for this proof, not an optimal-degree assertion.

At each fixed scale \(m_R\) is finite. The free-volume/source/mask limits are performed at that fixed degree before evaluating OP17. Its uniform constants then permit the scale-dependent choice. No simultaneous convergence of arbitrary optimizing coefficients is being invoked.

## 6. A complete posterior bound from the actual sparse mask

Define the complete nonlinear gain above the maskwise optimal linear predictor:
\[
 \mathcal G_\infty(R,\alpha)
 =E_B\!\left[\|E[X\mid\sigma_B]\|_2^2-\|P_{1,B}X\|_2^2\right].
\]
Since the original law and the conditional mean are odd under simultaneous spin flip, the complete posterior on a realized finite \(B\) lies in its odd raw polynomial span. If \(|B|\le2m\), every such odd monomial has degree at most \(2m-1\). Thus
\[
 0\le\mathcal G_\infty-\mathcal D_m
 \le V\,P(|B|\ge2m+1)
 \le \frac{V}{(2m+1)!}
          \left(\frac{\alpha W}{\lambda}\right)^{2m+1}.
 \tag{OP19}
\]
The last inequality is the exact independent-Bernoulli factorial-moment bound, followed by \(\sum\pi_i\le\alpha W/\lambda\). It holds for the countable mask by monotone convergence. It does not delete any observed site.

Combining with OP17 gives the actual complete-posterior theorem
\[
 \boxed{\quad
 \frac{\mathcal G_\infty}{\alpha^3V}
 \le e^{C m^2\log(m+1)}
       [\delta_R^{1/(m+1)}+R^{-1}]
  +\frac{\alpha^{2m-2}}{(2m+1)!}
                    \left(\frac W\lambda\right)^{2m+1}.
 \quad}
 \tag{OP20}
\]
This is a posterior theorem without a raw-degree-tail hypothesis, but its useful window from counting is sparse.

For any fixed \(\varepsilon>0\), choose a fixed integer
\(m>1+3/(2\varepsilon)\) and suppose
\[
 0<\alpha_R\le(\lambda_R/W_R)^{1+\varepsilon}.
\]
Then the last term in OP20 is at most
\[
 \frac{(\lambda_R/W_R)^{\,\varepsilon(2m-2)-3}}
           {(2m+1)!}\longrightarrow0,
 \tag{OP21}
\]
because \(\lambda/W\le C/R\). If also \(\delta_R\to0\) on the same SQ radii, the entire complete gain is \(o(\alpha_R^3V)\).

This does not cover a regime with bounded nonzero expected mask cardinality, much less a growing cardinality at a polylogarithmic strength. For example, if \(\alpha\asymp\lambda/W\), dividing a Poisson-type cardinality tail by \(\alpha^3\) introduces the growing factor \((W/\lambda)^3\). The window OP18 alone does not absorb that factor. The failed extrapolation is explicit in OP20, not hidden in a qualitative diagonal argument. The conditional conclusion also supplies no positive lower gain and hence no positive Binder amplitude.

## 7. A coefficient-free witness certificate

The estimates apply to arbitrary measurable mask-adaptive coefficients. They can be expressed as an approximation requirement for a proposed nonlinear witness.

Allow an extra geometry \(C\) sampled independently of spins and the Bernoulli mask, with the same original conditional spin law at every geometry. Let \(Z=Z(C,B,\sigma_B)\) satisfy
\(E_{C,B}\|Z\|_2^2\le1\) and be orthogonal to the full \(B\)-linear space on each fiber. Let
\(\epsilon_m^2=E_{C,B}\|Z-P_{2m-1,B}Z\|_2^2\).
Cauchy–Schwarz and complete projection give
\[
 \frac{|E[XZ]|}{\sqrt V}
 \le \sqrt{\mathcal D_m/V}+\epsilon_m.
 \tag{OP22}
\]
No bound on the raw coefficients of \(Z\) is needed. The geometry may choose the witness, but may not reveal spin information before its law is specified.

If \(\gamma=|E[XZ]|/\sqrt V\), OP17 therefore implies the inverse certificate
\[
 \delta_R\ge
 \left[
  e^{-C m^2\log(m+1)}
    \frac{(\gamma-\epsilon_m)_+^2}{\alpha^3}
       -R^{-1}
 \right]_+^{m+1},
 \tag{OP23}
\]
whenever the bracket is positive. This is a sufficient observable certificate; it is not an existing positive witness. At cubic correlation scale \(\gamma\asymp\alpha^{3/2}\), approximation error must be \(o(\alpha^{3/2})\), not merely \(o(1)\).

## 8. Deleting to native coordinates has a separate linear cost

For deterministic finite \(A\subset B\), set
\(D_d(A)=\|P_{d,A}X\|^2-\|P_{1,A}X\|^2\) and
\(L_1(A,B)=\|P_{1,B}X\|^2-\|P_{1,A}X\|^2\).
Nested linear projections and the triangle inequality give
\[
 \boxed{\quad
 \sqrt{D_d(A)}
 \le \sqrt{D_d(B)}+\sqrt{L_1(A,B)} .
 \quad}
 \tag{OP24}
\]
Indeed decompose
\(X-P_{1,A}X=(X-P_{1,B}X)+(P_{1,B}-P_{1,A})X\)
and project onto \(V_{d,A}\ominus V_{1,A}\).
For the first term, testing against this subspace costs at most
\(\|(P_{d,B}-P_{1,B})X\|\), since it lies in \(V_{d,B}\) and the full-\(B\) residual is orthogonal to \(V_{1,B}\).
The second term costs at most \(\sqrt{L_1}\).
The same bound after averaging follows from Minkowski. It holds when \(A\) is any geometry-dependent subset of the realized \(B\).

There is no general inequality \(D_d(A)\le D_d(B)\), even for actual finite ferromagnetic nearest-neighbor marginals in a weak-row regime. Use the three-leaf star already employed in AP's nonorthogonality calibration. Let \(t=\tanh J\in(0,1)\), \(A\) be the leaves, \(B\) all four vertices, and \(X\) the sum of all four spins. Then
\[
 D_3(B)=0,\qquad
 D_3(A)=\frac{4t^6(1-t^2)}{(1+3t^2)(1+2t^2)}>0,\qquad
 L_1(A,B)=\frac{1-t^2}{1+2t^2}.
 \tag{OP25}
\]
To check it, the center posterior is
\[
 E[\sigma_0\mid\sigma_A]
 =a\sum_{i=1}^3\sigma_i+b\sigma_1\sigma_2\sigma_3,\quad
 b=-\frac{2t^3}{1+3t^2}.
\]
The leaf linear Gram has diagonal one and off-diagonal \(t^2\).
The cubic monomial's Schur variance is
\((1-t^2)(1+3t^2)/(1+2t^2)\).
Multiplying by \(b^2\) proves OP25. The leaf row sum \(2t^2\) can be arbitrarily small. This is a finite-class obstruction to the proposed monotonicity, not a counterexample about the original critical native geometry.

There is an actual-model quantitative reason the linear loss cannot just be declared negligible. Normalize \(\widehat X=X/\sqrt V\), set \(d_i=F_i/\sqrt V\), and
\[
 D_E=\sum_i\pi_i d_i^2,\qquad
 D_G=\sum_i s_i d_i^2.
\]
The positive covariance matrix gives \(dd^{\mathsf T}\preceq G\), while weighted Schur gives
\(\|\sqrt S\,G\sqrt S\|_{\rm op}\le\alpha\).
The full-erasure linear predictor
\(Z_B=\sum_i\xi_i d_i\sigma_i\) satisfies
\[
 E[\widehat X Z_B]=D_E,\qquad
 E Z_B^2\le(1+\alpha)D_E,
\qquad
 q_{\rm lin,E}:=E_B\|P_{1,B}\widehat X\|^2
 \ge\frac{D_E}{1+\alpha}.
 \tag{OP26}
\]
All sums converge in \(L^2\); they may first be finite. The covariance estimate uses the actual independent flags and then
\(\|\sqrt\Pi G\sqrt\Pi\|_{\rm op}\le\alpha\), not an independent-spin replacement.

Since \(s_i\le\alpha/\lambda\le\alpha\),
\[
 D_E\ge\frac{D_G}{1+\alpha},\qquad
 D_G=\frac{\alpha}{\lambda V}\sum_iw_iF_i^2
 \ge\frac{\alpha V}{\lambda W}\ge c\alpha.
 \tag{OP27}
\]
The middle inequality is weighted Cauchy–Schwarz applied to \(V=\sum_iw_iF_i\).
Thus \(q_{\rm lin,E}\ge c\alpha/(1+\alpha)^2\), on every real scale, without SQ.

Now sample the original full native current geometry \(C_R\) independently of the spins and flags, as in the frozen NPR convention, and let \(S(C_R)\) be its complete marked odd-edge component. The diagonal two-mark root remains present and may be isolated. Put \(A=B\cap S(C_R)\); retain the complete geometries and flags. This subrecord is a garbling of the hard native spin record. The previously reviewed original-native estimate gives posterior energy at most
\(\theta_R=2\delta_R-\delta_R^2\) for \(\widehat X\). Therefore the exact annealed linear deletion loss obeys
\[
 \boxed{\quad
 E_{C,B}L_1(A,B;\widehat X)
 =q_{\rm lin,E}-E_{C,B}\|P_{1,A}\widehat X\|^2
 \ge \frac{c\alpha}{(1+\alpha)^2}-\theta_R .
 \quad}
 \tag{OP28}
\]
When \(\delta_R=o(\alpha)\), this loss has order at least \(\alpha\). It is consequently not an \(o(\alpha^3)\) error that can be discarded when attempting to transfer FO's relative nonlinear gain. This does not assert that the native nonlinear gain itself is large. It identifies the missing term in that attempted argument.

OP22 can still be applied to native-coordinate witnesses after orthogonalizing them against the **complete \(B\)-linear space**. That orthogonalization generally uses coordinates outside the native set. Calling the result a function of the native spin record alone would change its measurability and is not permitted.

## 9. A direct deterministic-weight interface for Gaussian observations

For use by a separate Gaussian-channel argument, OP13 already includes every repeated tuple and every source collision. With \(s_i=\alpha w_i/\lambda\), it implies
\[
 \sum_{i_1,\ldots,i_{2m-1}}\prod_js_{i_j}
 \left|\sum_xa_x\kappa_{2m}(x,i_1,\ldots,i_{2m-1})\right|^2
 \le A^2e^{C m^2\log(m+1)}
       \alpha^{2m-1}\delta_R^{1/(m+1)}
 \tag{OP29}
\]
whenever \(|a_x|\le A w_x/\sqrt V\).
There are no Bernoulli inclusion probabilities in this deterministic coefficient inequality. Repeated Gaussian/Hermite coordinates are included; there is no distinct-site restriction.

At \(m=2\), the sharper already-proved SB16, using nonnegativity of the fourth Ursell tensor, improves the right side of OP29 to
\(C A^2\alpha^3\delta_R^{2/3}\).
That result uses \(\delta_R=-\kappa_4(X)/(2V^2)\) exactly as in OP1; its source index and all three feature indices may coincide.

The corresponding quadratic channel budget has the following precise currently established SQ bound. For \(K=\sqrt S\,G\sqrt S\),
\[
 \operatorname{Tr}K^2
 =\frac{\alpha^2}{\lambda^2}\sum_{i,j}w_iw_jG(i-j)^2
 \le C\alpha^2
       \min\!\left\{\log(2+R),\frac{WR}{\lambda^2}\right\}.
 \tag{OP30}
\]
The second alternative is the infrared bound in OP2 summed over the first coordinate. For the logarithmic alternative, use the normalized envelope there. For every fixed root, each dyadic shell of \(k_R^2\) at distances \(1\) through \(R\) contributes at most a constant under \(\mu\); there are \(O(\log(2+R))\) shells, including the innermost lattice atom. The far region contributes at most one. Integrating the root proves the first alternative.

These are inputs to a future complete Gaussian-posterior analysis, not a theorem here that the erasure and Gaussian experiments have identical nonlinear residuals. Their complete energies, their own optimal linear baselines, their observation laws and their exact likelihood denominators have to be treated separately. OP29–OP30 do not make the \(\log R\) disappear.

## 10. Finite checks, failures and the original remaining target

The scratch calibration uses exact rational arithmetic in two independent coefficient representations: even set-partition multiplicities and the formal EGF in OP6. They agree through \(m=12\); \(t_2,t_3,t_4,t_5=1,30,1330,100800\). The same partition enumeration reproduces FO's \(c_2,c_3,c_4,c_5=4,46,1114,46246\). Four rational values of \(\tanh J\) were checked by summing all sixteen star configurations and solving the actual linear and cubic Gram systems. At \(t=1/3\), OP25 gives exactly \(D_3(A)=8/2673\), \(D_3(B)=0\), and linear loss \(8/11\).

The first checker run failed because its exponential-series constant was initialized as the Python integer one, leading to floating division in one coefficient. Replacing it by Fraction(1) made the entire computation exact; the corrected run passed. This implementation failure is retained in the source record. No critical simulation or proof by finite enumeration is claimed.

The failed or unclosed steps remain precise:

- Fixed-degree convergence cannot be summed without paying degree constants; OP17–OP18 give only the displayed sufficient window.
- A Gaussianizing sequence need not intersect SQ.
- Complete posterior closure by OP19 is useful only where its actual cardinality remainder is small; it does not cover the dense observation regime by assertion.
- Relative nonlinear increments are not monotone under deletion. OP24 and the actual lower loss OP28 prevent omitting that term.
- Independent native geometry is retained throughout; conditioning on already revealed native spins would alter the background law and the available row bounds.
- No positive nonlinear witness at the required scale has been constructed here. In particular no positive Binder amplitude, fixed-power full-field limit, nonzero stress amplitude, Ward closure or Möbius covariance has been proved.

The most direct continuation is a positive witness satisfying OP22 at cubic scale, or a separate complete-posterior tail theorem in the dense Gaussian or erasure experiment with its exact linear baseline retained. Either would have to preserve the same original source and sequence before it could affect the non-Gaussian target.

