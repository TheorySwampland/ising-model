# Batch 121 — connected-component small-loss tails and finite-amplitude sectors

**Unit Ising 3.3.2. 2026-10-12 UTC. Original non-Gaussian conformal scaling-limit target: OPEN.**

The [GT manuscript](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-component-small-loss-and-finite-amplitude-hybrid.md) is adopted after its complete independent review, actual complete author acceptance and the reviewer's subsequent actual verification. The [complete reception record](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-growing-component-small-loss-and-finite-amplitude-hybrid.md) preserves those texts and their exact identities.

GT proves a quadratic upper bound on the original small-loss event within an explicit scale-dependent range. Integrating that bound controls M's actual saturated remainder. GT also estimates D's joint cardinality/loss row and pays a growing microscopic head before extending the magnetic amplitude integral. A separate optimization obstruction concerns one explicitly displayed further relaxation. The positive bounds and that obstruction concern different objects.

## 1. Preserve the original measure, source and loss

At fixed admissible real \(R\ge1\) and \(s>0\), retain

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad\lambda_R=C_R/W_R,
\quad\beta=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\]

Write \(C=C_R\), \(\lambda=\lambda_R\), \(F_0=\sum_xw_R(x)G_\beta(0,x)\), \(K=-\kappa_{4,\beta}(X_{w_R})\), \(\epsilon=K/(2C^2)>0\), and \(k=F_0/C\). For the complete positive-support source-plus-vacuum current component \(\mathscr C\) of the physical root, put \(N=|\mathscr C|\) and \(r=\Delta_{\mathscr C}(w_R)/C\). The hole has its genuine induced free law. Every positive even current count and the root at the diagonal endpoint remain present.

\[
\nu(F)=\frac1\lambda\sum_yG_\beta(0,y)
E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(y,\mathscr C),
\qquad D=\nu(1)=\frac{\chi_\beta}{\lambda},\qquad
\mathcal J=\nu(r^{-1/2}).
\]

This finite measure retains its actual mass \(D\). EG's weighted measure is \(\nu_w=w_R(y)\nu\). Its different endpoint weight remains necessary in the retained estimate

\[
\nu_w(r^{-1/2})\le\frac2{\sqrt\pi}\frac{\sqrt C}{\lambda}.
\]

The [EG source-touch estimate](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-confinement-and-original-inverse-loss-bound.md) gives \(\Delta_{\mathscr C}\ge F_0\sum_{x\in\mathscr C}w_R(x)^2\). The [GFR all-ratio interface](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-field-removal.md), with the [recorded Fourier repair](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-variance-density-envelope.md), supplies \(\chi_j^c\le Aj^2\) for integers \(j\ge1\) and \(\lambda_R\le LR^2\), with fixed finite constants \(A,L\). The separate established fact \(\lambda_R\to\infty\) is retained at its EFNR hypotheses.

## 2. Connectivity gives an exact geometric minimum

For positive integers \(n\), define \(H_R(n)=\sum_{j=0}^{n-1}e^{-j^2/R^2}\). A rooted spanning-tree enumeration puts the \((j+1)\)-th vertex at Euclidean distance at most \(j\). Therefore

\[
\sum_{x\in\mathscr C}w_R(x)^2\ge H_R(N),\qquad
r\ge kH_R(N).
\]

A straight lattice segment attains the first geometric inequality. Equality in the full variance-deletion loss is not asserted. Connectivity also places the endpoint inside \(B_{N-1}\), and hence, for integers \(n\ge1\),

\[
\nu(N\le n)\le\frac{An^2}{\lambda},\qquad
\nu(y\in B_n)\le\frac{An^2}{\lambda}.
\]

The \(n=1\) case uses the diagonal endpoint's actual mass \(1/\lambda\); \(\chi_0=1\) is handled separately. These estimates retain the complete conditional current laws.

## 3. An actual quadratic small-loss tail and its inverse consequences

Set \(\Theta_R=RF_0/(eC)\). For every \(0<\eta<\Theta_R\),

\[
\boxed{\qquad
\nu(r\le\eta)\le\frac{Ae^2}{\lambda}
                       \left(\frac{\eta C}{F_0}\right)^2.
\qquad}
\]

For \(\eta<k\), the event is empty. Otherwise, \(N\ge\lfloor R\rfloor+1\) would contribute more than \(R/e\) to \(H_R(N)\), contradicting the strict threshold. For the remaining components, \(r\ge kN/e\), so \(N\le\lfloor e\eta/k\rfloor\). The endpoint-mass estimate then proves the bound for every real \(R\ge1\). The atom at \(r=\eta\) is included; a possible atom at \(\Theta_R\) belongs to the complementary range.

Positive layer-cake integration yields

\[
\nu(r^{-1/2}1_{\{r\le\eta\}})
\le\frac{4Ae^2}{3\lambda k^2}\eta^{3/2},\qquad
\nu(r^{-1/2}1_{\{N\le n\}})
\le\frac{4A\sqrt e}{3\lambda}\sqrt{\frac C{F_0}}\,n^{3/2}
\quad(1\le n\le R).
\]

The main proves the exact Stieltjes identities, including the \(N=1\) and \(r=\eta\) atoms. No reciprocal of a mean replaces these inverse expectations. Stating them under the probability measure \(\nu/D\) requires dividing each bound by \(D\).

The range remains specific. EG and SX give \(\rho\lambda\le F_0\le2^{3/2}\rho\lambda\), where \(\rho=V_{\beta,R}/C_R\). Thus \(\Theta_R\asymp\rho R^{-2}\), with the actual \(\rho\) retained. The geometric sum obeys \(H_R(\infty)\le1+\sqrt\pi R/2\); connectedness alone does not extend this deterministic guarantee to a fixed positive normalized loss threshold.

## 4. The original saturated remainder has an explicit upper bound

For any \(\alpha>0\), the positive integral representation of \(e^{-\alpha r^2/\epsilon}\), followed by the quadratic event bound below \(\Theta_R\) and total mass \(D\) above it, gives

\[
\nu(e^{-\alpha r^2/\epsilon})
\le\frac{Ae^2}{\alpha\lambda}\frac{\epsilon}{k^2}
       +D e^{-\alpha\Theta_R^2/\epsilon}.
\]

Taking \(\alpha=3/2\) gives [M's](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/monotone-magnetic-loss-envelope.md) actual original remainder:

\[
\boxed{\quad
\mathcal T_R(s)\le
\frac{Ae^2K}{3\lambda F_0^2}
  +D\exp\!\left[-\frac{3R^2F_0^2}{e^2K}\right].
\quad}
\]

This estimates the existing remainder in its original law. Neither cost has yet been shown to vanish on a hypothetical small-critical-deficit sequence. The exact total mass and the subcritical fourth deficit remain in the formula.

## 5. Retain component size in the joint remainder

For the exact [D7](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/magnetic-small-loss-and-vertex-envelope.md) coefficient \(c_N=\int_0^\infty\operatorname{sech}(t)^Ndt\), the elementary odd/even recurrence \(c_{N+2}=Nc_N/(N+1)\), with \(c_1=\pi/2\) and \(c_2=1\), gives \(c_N\le\pi/(2\sqrt N)\). The original squared ratio starts with \(\operatorname{sech}^{2N}\); D8's geometric-mean estimate then produces the \(\operatorname{sech}^N\) integral.

Choose integers \(1\le n\le m\), and let \(E_n\) be either \(\{N\le n\}\) or \(\{y\in B_n\}\). Put \(q_m=3m^2/(2R^2)\) and \(\Xi_m=kH_R(m+2)\). On \(E_n^c\), the near sector \(\mathscr C\subseteq B_m\) has endpoint density cost at most \(e^{q_m}\). The outer sector simultaneously has \(N\ge m+2\) and \(r\ge\Xi_m\). With \(b=\sqrt\pi/(3e)^{1/4}\),

\[
\nu(1_{E_n^c}c_Ne^{-3r^2/(4\epsilon)})
\le b e^{q_m}\frac{\sqrt C}{\lambda}
                \frac{\epsilon^{1/4}}{\sqrt{n+1}}
 +\frac{\pi D}{2\sqrt{m+2}}e^{-3\Xi_m^2/(4\epsilon)}.
\]

The whole joint row adds at most \(\pi An^2/(2\lambda)\) for the head. Both \(N\) and \(r\) belong to the same actual complete current component. The near estimate uses EG's weighted inverse budget and the exact maximum of \(\sqrt r\,e^{-3r^2/(4\epsilon)}\); the outer term keeps the original mass \(D\). This is a proved upper estimate with explicit costs. Decay of those costs remains to be established.

## 6. A growing head is paid before extending the magnetic integral

The actual homogeneous response \(q_R(s,u)=m_\beta(u/\sqrt C)/[(u/\sqrt C)\lambda]\) satisfies, for each finite \(u>0\),

\[
\boxed{\quad
q_R(s,u)\le\nu(E_n)
 +\frac{\sqrt{\pi/2}}u\nu(1_{E_n^c}r^{-1/2})
 +\frac{\sqrt C}u\nu(1_{E_n^c}c_Ne^{-3r^2/(4\epsilon)}).
\quad}
\]

The head is bounded by one inside the finite amplitude integral first. Its fee is \(\nu(E_n)\), with no \(\sqrt C/u\) multiplier. Finite-volume, complete-component and endpoint-sum passages occur at fixed \(R,s,u,n\). The parameters are varied afterward. No infinite homogeneous-field partition quotient is introduced.

Taking \(n_R=\max\{1,\lfloor\lambda_R^{1/4}\rfloor\}\) and \(m_R=\lfloor R\rfloor\) gives \(n_R\to\infty\), \(n_R\le m_R\) eventually, and

\[
\nu(E_{n_R})\le A\lambda_R^{-1/2}\longrightarrow0.
\]

This mass bound is uniform in the subsequently chosen finite amplitude. It pays a growing microscopic sector and leaves the two actual restricted expectations in the response bound to be controlled. [MO](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/actual-localized-response-microscopic-obstruction.md) concerns the actual localized response integrated to infinite amplitude; the present head estimate takes place before that extension, in the actual homogeneous response.

## 7. A specified further relaxation has an optimization obstruction

GT23 replaces the actual head by \(An^2/\lambda\), the near restricted inverse expectation by EG's entire weighted budget, and \(c_N\) by the stated cardinality estimate. Under the explicit diagnostic hypothesis \(0<\delta_R=K_{c,R}/(2C^2)\le1/4\), take \(u=\delta_R^{-1/2}\). The retained lower response and \(m_\beta\le1\) force \(p_R=\sqrt{\delta_R}\sqrt C/\lambda\ge a_s=(s+4/3)^{-1}\).

The first and fourth numerical fees in that particular certificate are then at least

\[
\frac{An^2}{\lambda}+d_s\frac{K^{1/4}}{\sqrt n},
\qquad d_s>0.
\]

Their infimum over positive real \(n\) is a fixed positive multiple of \((K/\lambda)^{1/5}\). Actual raw fourth-order comparison with independent spins gives \(K\ge2e^{-6}R^3\), while \(\lambda\le LR^2\). Therefore every allowed \(n,m\) in this explicit five-term certificate has cost at least \(c_s'R^{1/5}\). Capping its head or its whole value by \(D\) leaves the lower bound \(\min\{c_s'R^{1/5},a_s\}\), since \(D\ge a_s\).

This bounds a named numerical upper certificate from below. It supplies no corresponding lower bound on the actual inverse moment, small-loss event, saturated remainder or joint remainder. A smaller actual head, smaller restricted weighted inverse budget, the full finite-amplitude kernel or additional exterior geometry are outside this class. The optional replacement by the saturated-remainder estimate, or a minimum involving that replacement, is also outside GT28's obstruction. The stronger GT22 interface remains available.

## 8. Actual review, reception and source boundaries

The original author is /root/localized_response_frontier; root supplied the disclosed formation feedback. The independent reviewer /root/microscopic_response_independent_review had no GT formation role. Its complete review covers GT1–GT29 and every unnumbered proof, with zero required changes.

| Accepted object | Bytes / LF | Git blob |
| --- | --- | --- |
| Frozen author-v1 | 26,281 / 614 | 296384159926921e145e3d677f904c9474fc5e27 |
| Complete independent review | 41,415 / 446 | 5b2e050875c366ed0ba2a03b3e4f84d44ceccafd |
| Actual author acceptance | 13,982 / 103 | abfc9cf7cc681275cc74b242e4ff09cc7f5a51c4 |
| Reviewer's actual reception verification | 5,640 / 43 | ede4e7a32f534b4fff0b552593be1b3f9fde4f72 |

The author actually read the full final report and accepted at 17:03:00 UTC. The reviewer actually read the full acceptance and rechecked the bound objects at 17:09:24 UTC. The complete reception record preserves these historical documents without rewriting their earlier pending statements.

Root retained the actual complete 614-LF main and 139-LF author-ledger readings, and now actually read all 446 LF of the final review, all 103 LF of the author acceptance, all 43 LF of the subsequent verification, the 317-LF review source ledger and the final review freeze. Root accepts the proved scope and every limitation. This reception supplies no additional independent vote.

The accepted EG proof supplies the weighted inverse and source-touch inputs. M/D, EFNR/LNR, the repaired GFR/VE interface and SX retain their stated hypotheses. M's historical record explicitly discloses that the unavailable formation author was not assigned an invented acceptance; root's actual reception is preserved there. The present author, reviewer and root have separate source-reading scopes. Complete reception of their records does not constitute a new whole primary-paper audit or a recursive independent review of all ancestors.

Canonical preparation changes only three status/link passages in the main. The mathematical body, all 38 displayed blocks and all inline mathematics remain unchanged; the complete reversible map appears in the reception record. Python is used for document bytes, hashes, source identities and exact assembly only.

## 9. Published predecessor and original remaining task

[Batch 120](https://github.com/TheorySwampland/ising-model/commit/e723ef71713ae8484b56ef911fda5ffdca3ded3a) was published and completely read back at 16:42:08 UTC. Its actual parent a55f101d6bedfb2343391a50de0b8e6659af19f8 retained the intervening peer work. This batch is prepared only within the existing Ising 3.3.2 directory; publication must build on the freshly read actual remote head and preserve all thirteen peers and shared files.

The new quadratic small-loss range, actual remainder bounds and vanishing finite-amplitude head are available. A scale-effective bound for the remaining original restricted inverse expectation and joint remainder is still missing. Neither a uniform upper bound on \(D\) nor a uniform positive lower bound on \(\rho\) has been proved.

The unit's already established implication from the correct field law to the required Schwartz mixed moments remains available at its hypotheses. The positive critical Binder floor, fixed pure-power normalization, unique full-mesh non-Gaussian field and full conformal, OS, clustering and Möbius/SCT package remain open.
