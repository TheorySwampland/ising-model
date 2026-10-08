# Independent review of the bulk cubic budget on axial regular scales

Ising 3.3.1. Reviewer: survey_stress. Review date: 2026-10-07 UTC.

**PASS for BR1–BR19, with their stated selected-scale, complete-cubic, original-mask scope.** I am not the author of the reviewed manuscript. I previously reviewed UB and the relevant own finite and source-comparison interfaces; that prior work is disclosed below. This is an independent mathematical review, not formal verification or a new literature-priority claim. No mathematical revision was required. One source-manifest repository path was corrected by the author during review.

## 1. Exact objects and reading boundary

I read the complete [author manuscript](bulk-cubic-budget-on-plane-records.md), all BR1–BR19 and its source/limit discussion, and its complete companion JSON. The frozen author has 20,349 bytes, SHA256 `200a6003b19aadd0e289e9249bb4d76562a4dc86ca2aeb4f573fdaa9e70306af`, Git blob `fd02042a9b9a10c937295baa60cac8e0521b967d`. The final companion JSON has 12,941 bytes, SHA256 `ad8d2e9b3e79d6015285d35d73b1ec230dd142a71d9976fcb63a032c87cae875`, Git blob `03e3e486fa1b019450396007c15c74fbb9ed48d5`.

The initial JSON, SHA256 `cc7e54534f070d618b6a735e68e05d6e537d5d2e75c6b95ecac90f0f0310eb26`, incorrectly placed `all-degree-top-schur.md` under 3.3.4. Its correct pinned path is under **3.3.3**. I reported this, and the author changed that one path; there was no URL field to correct. The manuscript bytes did not change. This review binds the corrected JSON.

The source reading is explicit and bounded:

- At `d8e193435e166080505cf25d84a2390e8a26f89d`, I directly reopened 3.3.4 PL's actual proof through its plane balance and norm conversion, and read the complete PL review. I reopened RC's definitions, endpoint scale selection and envelope, and read its complete review including its added close-pair calculation. Only the lower bound for the axial weighted sum and the endpoint scale condition are premises here; the plane observation theorem is not.
- I had read the complete BCU author, complete review and complete source audit at `995e3259167d8cbda3e8b6b28ae0d73178d0737a` for the preceding UB review in this session. I reconstructed its same-source interpolation, full-lattice labeled-tree count and complete regression decomposition again at the changed exponent. Their historical identities are preserved, not replaced by a later status wrapper.
- I directly reopened the full published FB proof, MS's fixed-dilation and fixed-profile variance proof, PC1–PC5, GHSC1–GHSC4, and the DS definitions, conditional-block proof and constant needed for degree three. Their remaining historical chains retain their prior review boundaries. I previously read the complete DS author/review for the AB intake and the complete UB author as its independent reviewer.
- I did not newly reopen all upstream primary papers for this review. In particular the critical Duminil-Copin–Panis theorem, MMS, infrared bound, finite four-point switching, DSS fourth-root convexity and finite-energy inputs retain the precise adopted primary scopes recorded in PL/RC, BCU and the own source records. I independently checked how their printed mathematical statements are used here. No new theorem about those primary results is being asserted.

Concurrent source navigation needs care. The live peer BCU author path advanced to 20,903 bytes / blob `706494dcd194dbb2ec16f751b160143dec847d57` during review. The BR derivation's historical 995 object is the 20,540-byte blob `fe18197ec4188a365584950d4d4101d1eaa21055`, available in the fixed connector cache and exact own archive `input/peer-audits/binder-cubic-995-source.txt`. I compared that archive with the cached 995 bytes. The JSON's historical `local_cache` path must not be taken to assert that the now-updated peer path still has the old bytes. This changes neither the adopted proof nor its credited origin.

## 2. Original model and scale selection

All spatial quantities belong to the prescribed infinite critical free, zero-field nearest-neighbor Ising state. The Gaussian mask probabilities, their complete absence flags and their independence of spins are exactly BR3. Changing the target to a fixed nonnegative compact profile does not change these probabilities. The gain is the difference of projections onto all raw degrees at most three and all raw degrees at most one on each realized mask; arbitrary coefficients depending on the mask remain permitted.

For the critical PL input, the printed primary specialization is

\[
q(n)\ge c/(\chi_{4n}+nH_{4n}).
\]

MMS and axial monotonicity give \(\chi_{4n}\le CnH_{4n}\), \(H_{4n}\le CH_n\), and \(q(n)\le CH_n/n^2\). Thus \(H_n^2\ge cn\). The critical sharp-length hypothesis in the adopted source is infinite, so this is an all-large-integer lower bound in that single infinite state. It is not a finite-box susceptibility bound.

The endpoint alternative is valid. If \(H_n/\sqrt n\) is unbounded, strict records give BR2 with constant one. If its supremum is finite, the same supremum and PL's positive lower constant give BR2 on all sufficiently large integers with one finite constant. The proof need not determine which branch holds. In either case one unbounded scale set is chosen from the original covariance alone, before choosing a target, mask, strength or optimizer. No intersection with the different BCU/UB record set is needed.

I independently checked the shell comparison in BR6. Max-norm shells have order \((k+1)^2\) sites and give the upper bound. The three-dimensional taxicab shell at integer radius \(k\le N\) lies in the max-norm cube and has order \((k+1)^2\) sites; MMS gives the lower bound using the same \(q(k)\). Choose fixed \(\epsilon\) so \(C_H\sqrt\epsilon\le1/2\). For \(m=\lfloor\epsilon N\rfloor\ge1\), BR2 gives \(H_m\le H_N/2\), and every \(k>m\) obeys

\[
(k+1)^2\ge k(k+2)>\epsilon N(k+2).
\]

The retained annulus therefore contributes at least \(c\epsilon NH_N\) to \(\chi_N\). The upper bound \(\chi_N\le CNH_N\) follows term by term. This proves BR7 with constants independent of the selected large integer \(N\), but potentially dependent on the fixed endpoint constant. It does not prove the corresponding lower bound on arbitrary scales.

Axial monotonicity also proves the all-scale upper dilation bound used for the Gaussian tails: \(q(N)\le C\chi_N/N^3\), followed by summation of the shells beyond \(N\), gives \(\chi_R\le C(R/N)^3\chi_N\). The Gaussian core gives \(\lambda_N\ge e^{-3/2}\chi_N\); Gaussian annuli and this dilation bound give the reverse comparison. Hence BR8 follows, including \(cN^{3/2}\le\lambda_N\le CN^2\) on the selected set. The upper bound is the actual infrared estimate.

## 3. Gaussian envelope and the full-space normalized kernel

The Gaussian-potential argument does not assume summability of \(G\). The finite positive spectral measure of \(G\), multiplied by the positive lattice Gaussian Fourier series, remains a finite positive measure. Its Fourier coefficients have modulus at most their value at zero, proving \(F_g(z)\le\lambda\). Evenness and the Gaussian cosh identity prove \(F_g(z)\ge g_z\lambda\). Therefore

\[
\lambda\sum_z g_z^2\le V_g\le\lambda W,
\qquad V_g\asymp W\lambda.
\]

The squared-potential sum BR10 follows by splitting at distance \(N\): the near infrared-square shell sum is \(O(N)\); outside that ball, \(G^2\le CN^{-2}\), so the Gaussian weight sum gives the same bound. The split is centered at the arbitrary point \(z\), so the resulting bound is uniform in \(z\).

For \(1\le r\le N\), combine \(q(r)\le CH_r/(1+r)^2\), BR2 and \(W/\lambda\asymp N^2/H_N\). This gives the normalized exponent \(3/2\) in every bulk direction. The diagonal is paid by \(H_N\ge c\sqrt N\). At every distance \(r>N\), \(G\le q(N)\le CH_N/N^2\) gives the constant envelope. BR11 is consequently a full-lattice upper estimate using the same bulk normalization, including arbitrarily distant Gaussian tails. It is neither a plane-only bound nor a two-point asymptotic exponent.

## 4. Same-source interpolation and repeated labels

The actual zero-field four-point minimum gives \(U\ge0\) and \(U_g(i,j,k)\le2\min\{F_g(i)G_{jk},F_g(j)G_{ik},F_g(k)G_{ij}\}\). It holds with coincident formal marks. With \(d=WU_g/\lambda^2\), BR11 bounds \(d\) by the decreasing envelope of the diameter of its three labels.

For sufficiently large fixed threshold \(T\), the event \(d>T\) forces each remaining point to lie within radius \(L=N(C/T)^{2/3}\) of the anchored point. Since \(\sup\mu_x\le CN^{-3}\), its \(\mu^{\otimes3}\) mass is at most \(C(L/N)^6=CT^{-4}\). If the radius drops below one, the event is empty; otherwise the discrete cube count covers the all-coincident atom as well. There is no discarded diagonal remainder.

The exact first-moment normalization is

\[
\int d\,d\mu^3=D_g/(W^2\lambda^2)
=2\delta_g(V_g/(W\lambda))^2\le2\delta_g.
\]

Here all four source legs are the same Gaussian. No positive-cone fourth-root loss enters this identity. Layer cake converts the \(T^{-4}\) value tail into a \(CT^{-2}\) square tail, and \(d^2\mathbf1_{d\le T}\le Td\). Taking \(T=C_0\delta_g^{-1/3}\) gives the stated \(\delta_g^{2/3}\) power. The exact conversion back is \(A_{3,g}=W\lambda^4\int d^2\). Nonnegativity handles a hypothetical zero defect directly; for the stated nonzero positive sources, the repeated diagonal contribution makes the finite-scale defect positive.

## 5. Four-label square budget: the endpoint has no logarithm

I reconstructed the matching claim for a minimum spanning tree on four formal labels, with distances \(1+|x_a-x_b|_\infty\). Tree exchange implies that every direct edge is at least the largest edge on its tree path. Removing a longest tree edge gives either a two/two split, where two matching edges cross it, or a one/three split. In the latter case, split the triple at its larger remaining edge, match its singleton across that split and match the remaining vertex to the original singleton. Thus one matching has edge lengths at least \(t_2,t_3\), as used in BR15. Repeated physical sites cause no difficulty for this labeled construction.

Enumerating the finitely many labeled trees, two edges of length at most \(s\) and a third of length at most \(r\) cost at most \(C(s/N)^6(r/N)^3\) under \(\mu^4\). The analogous two-edge forest estimate holds independently of the third distance. At \(p=3/2\), a dyadic bin \(s\le r\le N\) has contribution bounded by

\[
C(s/N)^{6-2p}(r/N)^{3-2p}=C(s/N)^3.
\]

It is essential to sum over \(s\le r\) first: this gives \(C(r/N)^3\), whose subsequent dyadic sum is bounded. Summing a constant over the \(r\)-bins first would introduce an artificial logarithm. The forest bound deals with \(t_3>N\), and the integrand is bounded when also \(t_2>N\). This proves \(A_4\le C\lambda^4\) with every repeated index present. No continuum square-integrability assumption is used.

## 6. Compact target and complete regression bookkeeping

A fixed nonzero nonnegative compact smooth \(f\) obeys \(f_N\le A_fg_N\), with a constant independent of scale. Thus \(F_f\le A_f\lambda\) and \(U_f\le A_fU_g\) by coefficient positivity. The fixed positive core and the MS original-state cube argument give \(V_f\asymp_fN^3\chi_N\asymp_fV_g\). PC2 gives \(D_g\le L_f^4D_f\). Consequently

\[
\delta_g\le L_f^4(V_f/V_g)^2\delta_f\le C_f\delta_f.
\]

The variance factor is indispensable and is present. Neither the fourth-root comparison nor pointwise source domination proves an ordering of projection increments; the manuscript correctly recomputes the target residual instead.

On a good mask, the nonnegative off-diagonal matrix \(C_B\) has row norm at most \(q_0<1\). The inverse of \(I+C_B\) can have signed entries, but its absolute Neumann series is bounded by \((I-C_B)^{-1}\). Hence the actual regression coefficients satisfy \(|b_f|\le A_f\lambda/(1-q_0)\). Wick-pairing terms cancel using \(G_Bb_f=(F_f)_B\), giving exactly

\[
r_S^f=-U_f(S)+\sum_{\ell\in B}(b_f)_\ell U(\ell,S).
\]

DS3 with \(D=6,J_*=\beta_c,\theta=1/2,d=3\) gives the ordinary spin-\(L^2\) Schur constant \(c_3=2^{-21}e^{-36\beta_c}\). This applies to the complete observation marginal through the original bounded-degree graph, not through a fictitious sparse interaction graph on the observed set. Zero-field parity removes the even degrees; all lower-degree cancellations are allowed. The resulting inverse Schur bound is the one used for the complete cubic gain.

After paying the three-part square inequality and the signed coefficient bound, the good indicator may be dropped from nonnegative sums. The remaining averaging uses the original independent mask bits, conditioned only on the three feature bits when needed. I recomputed all four contributions:

| Stratum | Bound before dividing by \(\alpha^3V_f\) | Normalized cost |
| --- | --- | --- |
| Direct target residual | \(C_f\alpha^3W\lambda\delta_g^{2/3}\) | \(C_f\delta_f^{2/3}\) |
| Outside indices, squared mean | \(C_f\alpha^5W\lambda\delta_g^{2/3}\) | \(C_f\alpha^2\delta_f^{2/3}\) |
| Equal outside indices | \(C_f\alpha^4\lambda^2\) | \(C_f\alpha\lambda/W\) |
| Regression index in its triple | \(C_f\alpha^3WN^2/\lambda\) | \(C_f(N/\lambda)^2\) |

In the third row a repeated outside bit has one inclusion factor, through \(\pi_\ell(1-\pi_\ell)\), not two. In the fourth row \(U(i,i,j,k)=2G_{ij}G_{ik}\); each feature bit is still counted once, and BR10 pays the two squared-correlation row sums. The outside squared mean uses the unchanged Gaussian observation profile even for target \(f\). These facts establish BR17 without conditioning independence on the good event and without an unproved optimizer monotonicity.

## 7. Raw FB substitution and uniform strengths

The raw FB11 probability formula depends on the original Gaussian potential bound, off-diagonal finite-energy gap, infrared upper bound and independent mask. Its proof does not require the previously substituted \(N^{4/3}\) lower rate except when evaluating its older corollary. It is legitimate to re-evaluate the raw formula with BR8.

With \(L=\lceil N^{1/12}\rceil\), the two terms are

\[
WL^6/\lambda^3\le CN^{3+1/2-9/2}=CN^{-1},
\qquad
WL^2\lambda^{-1}e^{-cL}
\le CN^{5/3}e^{-cN^{1/12}}\le CN^{-1}
\]

on one sufficiently large common tail. The factorial argument has a cubic strength factor before any substitution. Its requirement \(sh\ge3\) removes only a spatial initial segment, while the small-strength upper constant depends only on the model. It imposes no positive lower cutoff on \(\alpha\).

Projection contraction gives \(0\le\Delta_B^f\le V_f\) on every mask, so the bad contribution is at most \(C\alpha^3V_f/N\). On good masks, BR8 gives \(\alpha\lambda/W\le C/N\) and \((N/\lambda)^2\le C/N\), uniformly for all permitted strengths. This proves BR5 with \(\alpha_0\) independent of the fixed target and constants/initial scale potentially depending on that target. There is no residual error depending only on \(\alpha\) that would require \(\alpha\to0\).

## 8. Limits, consequences and what remains open

The limiting construction is correctly ordered. Start with finite source and observation sets; pass finite spin identities and finite-dimensional projections through free outer-box exhaustion. Finite energy makes the required finite Gram matrices nonsingular. Then remove the Gaussian source cutoff at fixed \(N\) using its deterministic summable tail and projection contraction. A compact target already has finite lattice support. Spatial lower bounds and positive-core comparisons are used only after obtaining the prescribed infinite state.

At fixed \(N,\alpha>0\), the full mask has finite expected size and is finite almost surely. Increasing observation windows under the same mask eventually gives the exact full set, its complete polynomial spaces and its original-covariance good indicator. The gain is dominated by \(V_f\). Division by \(\alpha^3\) occurs at fixed positive strength; uniform constants in the resulting inequality then allow arbitrary strengths in the stated interval and subsequent scale limits. No uniform rate of free-box exhaustion, uniform bound on optimizer coefficients for bad masks, or exchange of scale and outer limits is needed.

The vanishing implication and BR19 follow directly from BR5 on the same selected set. A separately established positive normalized cubic gain would force a positive defect there even at fixed allowed strength. Such a positive gain is not proved. An arbitrary unbounded vanishing-defect sequence need not meet this scale set; the manuscript explicitly preserves that obstruction. The result is an upper budget for a complete degree-three class in the actual Gaussian-profile bulk mask. It gives no upper bound for the whole nonlinear posterior, no current-law identification, no positive ordinary-fold connector amplitude, no count-law entropy control and no resolution of the original O1–O5 problem.

No numerical enumeration, repository gate or assembly script was run for this review. Hash checks were used only to bind the exact read objects. No author, peer or repository file was modified.
