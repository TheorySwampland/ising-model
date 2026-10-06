# Independent full audit of the deleted-domain and three-port annular inputs

Research date: 2026-10-06 UTC. Reviewer: independent unit 3.3.2, radial branch, batch 15. This review accepts the four frozen peer documents listed below within their stated mathematical scopes. The exact current normalizers, zero-record cases, compensation, three-port multiplicity, critical passage, buffer costs and exterior-tail denominators were reconstructed independently. No mathematical correction to those frozen documents is requested.

The accepted conclusions are a deleted-domain recursion with a retained response, and a three-port annealing formula that bounds that response by actual pair-current exterior discrepancies. Neither supplies a growing-scale rate for that discrepancy or the signed macroscopic source-position cancellation needed in the original radial flow. The original fixed pure-power, all-real-mesh, non-Gaussian conformal-field target remains open.

## 1. Exact sources and reading scope

All four documents were fetched read-only through the GitHub connector. The complete nontruncated recursive tree at checkpoint 6a427f00b537682e2eef2cadf3c0a1dd7f38467f was fetched separately and associates each canonical path with the blob and byte count below. The SHA256 values and Git blob hashes were independently computed from the saved bytes. Paths in this table are within peer research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/.

| Canonical document | Bytes; lines | Git blob | SHA256 |
|---|---:|---|---|
| three-port-annealed-annular-response.md | 30002; 568 | fc59796fe4e631397afe94d9ba9c8b37b8a4a2ea | 06d695d8612e8d86da352cab2f0ebc4682f1ccbb54b5ffb2ee5da137c3a68be5 |
| review-three-port-annealed-annular-response.md | 28154; 424 | a590361266394ae21394dc9b943e3a621001f951 | 9cc464d266d57c41943fe098a80dd44735924deae292899a025d4bc640db9d75 |
| annular-deficit-deleted-domain-recursion.md | 24507; 487 | e8350191c91225589b4b6cc5fc0ec433eafed158 | a119847567137d07ef839624e003b8b2d12a7f3416c520aceed2f8e4175fdf7e |
| review-annular-deficit-deleted-domain-recursion.md | 22860; 389 | 3b12bbc7ad1db0ace03f917350849be60531acbf | fcc5f245f038bf00ab344a1dc4f55b7353d217844f2cf3eb3f577bc1614ba46d |

All four complete documents were read, including the proofs, caveats, dependency tables, and collaboration disclosures. This review does not infer validity from their author or review labels. The author's source snapshots dd9339ece1da808d4b62cc8e0d4a739f8e8a7ed3 and 8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61 are historical provenance; the present checkpoint association is the separately verified 6a427f00 tree. No later checkpoint is used.

The local read-only copies are the four scratch files with prefixes batch15-radial-source-three-port-annealed, batch15-radial-source-three-port-review, batch15-radial-source-deleted-recursion and batch15-radial-source-deleted-review. Their full absolute paths and all additional fingerprints are recorded in batch15-radial-sources.json.

Required auxiliary proofs were read to the following scopes:

| Input | Blob | Actual reading and adopted scope |
|---|---|---|
| annealed-domain-mixing.md | 4cefe26a41baa4b5a3ba434c6cd6aa2c6892b7f8 | Complete §§1–3: common hole record, annealed avoidance identity, exterior measurability and fixed-source critical passage. Later sections are not claimed fully read. |
| source-multiplicity-response.md | ed714c80d02efcaac1d3136261465a64e5869dd6 | Complete §§1–2: root-excluded source hit, two-switch argument, first-entry boundary cost and critical passage. Later sections are not adopted by label. |
| odd-source-total-current-mixing.md | d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4 | Complete document: positive mixture, inverse exterior tilt, TV normalization, finite-source passage, actual fixed-near-box pair modulus, marked partition and scope. |
| quadratic-annular-source-comparison.md | 69250e88477e475c0659aa22615b92fb5910a8e0 | Complete document: conditioned component gain, colored exterior switch, two-stage chain, quadratic corrector, diagonal moment, normalized weight transport, critical passage and tail factors. |
| adaptive-spectral-regularity.md | 7680484a096691cdb42b0691ca1bca5cd16af385 | Complete document: adjustable additive gradient, integer log-convex interpolation, every exponent below \(1/3\), comparable and separated bridge branches, endpoints and transport scope. |
| three-dimensional-flux-input-budget.md | 08d00f899783503b3b47649dd83276124418fe71 | Initial conventions and complete §1, including the derivation of (6)–(8). The adopted content is the source-normalized sphere estimate and its squared-susceptibility and bubble upper budgets. |
| source-normalized-return-flux.md | 9b34dd1fa00137e1210e3dd0ef1dc438a76767c7 | Complete document read. For this four-document audit the adopted direct input is the pair-source normalization and cylinder first-exit scope in its one-hit estimate (18). Its additional stopped-backbone theorem is not required to validate the sphere budget below. |

The complete native work/review-concurrent-odd-source-deficit.md, AD1–AD42, was also read and its explicit source-degree and actual-susceptibility bookkeeping reconstructed. It provides the native reconstruction of the odd annular second moment and the precise nonlinear deficit used here. The complete native even-taylor-surplus-radial-flow.md and marked-source-local-comparison.md were read for the later selected-law application; no local marginal statement from them is substituted for a joint source-position estimate.

The Hardy lower-growth assertion is used in the three-port manuscript only to distinguish lower information from the upper tail estimate needed there. This audit checks that direction without treating it as a new upper input. A separate complete Hardy-source and amplitude-branch audit is being undertaken; it will retain its own exact source identities and reading scope.

## 2. Finite component records and the deleted-domain recursion

Use a finite connected ferromagnetic graph \(\Gamma\), full integer weights \(w(n)=\prod_eJ_e^{n_e}/n_e!\), current partitions \(Z_A^\Gamma\), and \(g_A=Z_A^\Gamma/Z_0^\Gamma\). Let \(P\) be a fixed distinct odd set of \(k\) remote ports and \(u\notin P\). Set
\[
Q_x=\mu_{xP}\otimes\mu_0,\qquad f_x=g_{xP},\qquad
K_x=|P\cap C_x|,\qquad \Omega_x=E_{Q_x}K_x .
\]
Component parity gives \(1\le K_x\le k\), with \(K_x\) odd. The one-port switching sum is exactly
\[
S_x=\sum_{p\in P}G_{xp}g_{P\setminus p}=f_x\Omega_x.
\tag{RA1}
\]
For a marker \(z\), put \(I_z=\mathbf1_{\{u\leftrightarrow z\}}\),
\[
a_z=E_{Q_u}I_z=G_{uz}f_z/f_u,\qquad
\gamma_z=\mu_{uz}\otimes\mu_{zP},\qquad
\alpha_z=E_{\gamma_z}K_z-\Omega_z\ge0.
\]
With \(A_j=\sum_{\mathcal A_j}a_z\), \(V_j=\sum_{\mathcal A_j}G_{uz}\),
\[
U_j=A_j^{-1}\sum_{\mathcal A_j}I_z,\quad
d_j=V_j/A_j,\quad
t_j=\frac{\sum_{\mathcal A_j}G_{uz}S_z}{V_jS_u},
\]
switching gives
\[
\operatorname{Cov}_{Q_u}(K_u,U_j)
-\sum_{z\in\mathcal A_j}\frac{a_z}{A_j}\alpha_z
=\Omega_u(d_jt_j-1).
\tag{RA2}
\]
The normalization \(E U_j=1\) belongs to this one finite law. No martingale relation across \(j\) is implied.

### Raw record and support

Let \(D\) be a component meeting \(P\), avoiding the source root, let \(P_D=P\cap D\), \(P'=P\setminus D\), and \(O=\Gamma[V\setminus D]\). Its connected inside integer weight is
\[
\mathcal I_D=
\sum_{\substack{\partial m_1=P_D,\ \partial m_2=0\\
                m_1+m_2\ {\rm connected\ on}\ D}}
w_{\Gamma[D]}(m_1)w_{\Gamma[D]}(m_2).
\]
All crossing counts are zero and have weight one. The exact record probability is
\[
q_x(D)=
\frac{\mathcal I_D Z_{xP'}^O Z_0^O}
     {Z_{xP}^\Gamma Z_0^\Gamma}.
\tag{RA3}
\]
The denominator retains the full graph, including the crossing couplings. A positive nonroot record has \(2\le |P_D|\le k-1\), even, and \(P'\) is odd with at most \(k-2\) ports. Summing the same record once for each contained port is necessary because the observable is a port count.

Conditioning a positive \(q_u(D)\) record leaves exactly the two outside currents with source sets \(uP'\) and \(0\) on \(O\). Hence its conditional insertion mean is
\[
a_z^D=G_{uz}^O\,\frac{g_{zP'}^O}{g_{uP'}^O}
\]
when the sites and source sectors survive, and zero when \(z\in D\). Its division-free form is
\[
q_u(D)a_z^D=
\frac{\mathcal I_D Z_{uz}^O Z_{zP'}^O}
     {Z_{uP}^\Gamma Z_0^\Gamma}.
\tag{RA4}
\]
This formula, not a quotient between two potentially zero record laws, handles every zero sector.

### What augmentation cancels

In the augmented pair law the record has probability \(q_z(D)r_z(D)\), where \(r_z(D)=G_{uz}^O/G_{uz}^\Gamma\) on surviving sectors and zero if \(u\in D\). Domain monotonicity gives \(0\le r_z\le1\). Multiplying the raw factors gives the exact compensation
\[
a_zq_z(D)r_z(D)=q_u(D)a_z^D.
\tag{RA5}
\]
It remains valid when \(q_u(D)=0<q_z(D)\); then both displayed products are zero. The compensation removes the pair-domain insertion loss. The unmatched change of the root source remains. Records containing \(u\) or \(z\) are retained in the respective boundary terms, rather than being excluded as inconvenient support failures.

### Common buffer and exact response

Take a connected buffer \(B\) containing \(u\) and all markers, avoiding \(P\). On a good record \(D\cap B=\varnothing\), the sites \(u,z\) stay in the same component of \(O\). This is the reason the residual source sectors have common feasible support. On positive records set
\[
R_z(D)=\frac{g_{zP'}^O}{g_{uP'}^O},\qquad
b_j(D)=\sum_{z\in\mathcal A_j}\frac{G_{uz}^\Gamma}{V_j}R_z(D),
\]
\[
\beta_B=\sum_{p,D:\,D\cap B=\varnothing}q_u(D),\qquad
\tau_j(B)=\sum_{p,D:\,D\cap B=\varnothing}q_u(D)[1-b_j(D)].
\tag{RA6}
\]
The weights in \(b_j\) are full-graph weights. The sum is not conditioned on the good event.

Let \(M_B^{x,P}\) count nonroot ports in original components meeting \(B\). The exact remaining bad-record term is
\[
\mathcal R_j(B)=
E_{Q_u}M_B^{u,P}
-\sum_z\frac{a_z}{A_j}E_{Q_z}M_B^{z,P}.
\tag{RA7}
\]
Combining the covariance record sum with (RA5) gives
\[
\boxed{
(\Omega_u+\beta_B)(d_j-1)
=d_j\tau_j(B)+\mathcal R_j(B)
-\Omega_ud_j(t_j-1),
\qquad
\Omega_u+\beta_B=k-E_{Q_u}M_B^{u,P}\in[1,k].
}
\tag{RA8}
\]
Every sign and coefficient follows from summing
\(q_u(D)(1-d_jb_j(D))\) on good records. The favorable denominator is a count identity, so no small source correlation or rare-good-event probability is being divided out.

## 3. Critical budget and the genuine merger statement

At the specified critical free state, retain fixed \(0<\kappa<1/3\), the native source distance \(N\), regular separated radii \(R_j\le M/2\), and sufficiently small \(C_\kappa MN^{-\kappa}\). Root-excluded two-switch bounds and first entry give, with the original proportional buffer \(B_j=\Lambda_{3R_j}\),
\[
\limsup_{\Gamma\uparrow\mathbb Z^3}|\mathcal R_j^\Gamma(B_j)|
\le C_{k,\kappa}R_j^2N^{-\kappa}.
\tag{RA9}
\]
The degree in \(k\) is not claimed optimized in that manuscript. Its annular sum is
\[
\sum_{j<L}\frac{2(L-j)}{L^2}R_j^2
\le C M^2/L^2.
\]
This is a geometric sum in the selected-order index, not a count of all dyadic radii.

For this general odd-source recursion the remaining random-hole response is deliberately a finite-volume limsup of the weighted positive \(\tau_j^\Gamma\)'s. The proof passes the finite spin quantities first and keeps that limsup. Its finiteness follows from \((\tau_j^\Gamma)_+\le k-1\); no ordinary random-hole limit or smallness is assumed. The response does decrease the number of residual ports, but its deleted domain depends on the record. It is not induction on a fixed family of full-lattice laws.

The separate merger estimate is valid. For nested windows \(W_j\) in one fixed \(Q_u\) total, let
\[
H_j=\widehat K_{W_j},\qquad \Delta_j=H_{j+1}-H_j\ge0.
\]
Each nonroot component enters at most once, so \(\sum_j\Delta_j\le k-1\). For deterministic \(b_j\ge0\), the pathwise Cauchy–Schwarz inequality and \(\Delta_j\le k-1\) give
\[
\sum_jb_jE(\Delta_jU_j)
\le(k-1)\left(\sum_jb_j^2EU_j^2\right)^{1/2}.
\tag{RA10}
\]
It is the second moment \(EU_j^2\) that occurs. Replacing it by a variance would lose the mean-one contribution. With the native annular second moment and \(b_j=L-j\), the stated normalized budget has a term of order \(L^{-1/2}\) and a source correction of order \(M^{5/6}N^{-\kappa/2}/L^2\). This controls those nonnegative merger increments. It does not telescope the original \(K_u\)-covariance, and a component avoiding all windows can still contribute to every deleted-domain response through its spin ratio.

These observations agree with the complete frozen deleted-domain review. Its acceptance is supported by the reconstructed factors (RA3)–(RA8), the boundary sum, and the pathwise count argument, rather than by reliance on the review's status label.

## 4. Exact three-port annealing

Now let \(P=\{p,a,b\}\) have three distinct ports. A nonroot component contains exactly two of them. For the opposite pair \(\{a,b\}\), use the common reference \(Q_{ab}=\mu_0\otimes\mu_{ab}\), and let \(D=C_a\). Its raw mass is
\[
q_{ab}(D)=
\frac{\mathcal I_{ab}(D)(Z_0^{O_D})^2}
     {Z_0^\Gamma Z_{ab}^\Gamma}.
\]
Factoring (RA3) then gives, including zero sectors,
\[
q_u(D)=\frac{G_{ab}}{f_u}\,q_{ab}(D)G_{up}^{O_D}.
\tag{RA11}
\]
The factor \(G_{up}^{O_D}\) is essential. It cancels a deleted-domain denominator only after multiplication by this actual record mass; it cannot be omitted before averaging.

Define
\[
\mathcal K_B^{ab}(x,p)=
E_{Q_{ab}}\!\left[
\mathbf1_{\{D\cap B=\varnothing\}}G_{xp}^{O_D}\right].
\]
The ordinary total-current switch gives
\[
\mathcal K_B^{ab}(x,p)
=G_{xp}A_B(x,p;ab),\qquad
A_B(x,p;ab)=Q^{xp,ab}(C_a\cap B=\varnothing).
\tag{RA12}
\]
The second law has exactly the two stated currents. No additional vacuum has been inserted into the original avoidance total.

Let \(\zeta_p(z)=G_{zp}/G_{up}\) and \(\omega_p=G_{up}G_{ab}/f_u\). Substituting (RA11)–(RA12) in the good-record response gives
\[
\boxed{
\tau_j(B)=
2\sum_{p\in P}\omega_p
\left[
A_B(u,p;ab)-
\sum_z\frac{G_{uz}}{V_j}\zeta_p(z)A_B(z,p;ab)
\right].
}
\tag{RA13}
\]
The factor two counts the two ports in each nonroot component. Moreover
\[
\sum_{p\in P}\omega_p=S_u/f_u=\Omega_u\in[1,3].
\]
These are positive weights of total \(\Omega_u\), not a probability vector.

Fixing the independent \(\mu_{ab}\) current, avoidance of \(B\) is a bounded function of the moved pair current on \(E\setminus E(B)\). A first-entry path to \(B\) uses no internal edge of \(B\), which establishes exterior measurability with crossing edges retained. If
\[
\epsilon=\max_{p,z}\operatorname{TV}
(\mu_{up}|_{\mathcal E_B},\mu_{zp}|_{\mathcal E_B}),\qquad
\eta=\max_{p,z}|\zeta_p(z)-1|,
\]
then the decomposition
\[
A_u-\zeta A_z=(A_u-A_z)+(1-\zeta)A_z
\]
gives
\[
|\tau_j(B)|\le2\Omega_u(\epsilon+\eta)\le6(\epsilon+\eta).
\tag{RA14}
\]
There is no additional reference-hit term here: \(\tau_j\) already restricts to good records. Bad records belong to (RA7). Also no extra \(\zeta\) factor multiplies the TV term in this decomposition.

## 5. The critical limit and buffer hierarchy are correctly separated

For a fixed finite \(D\), the event \(C_a=D\) is a cylinder event: it checks connected positive support inside \(D\) and zero crossing counts. Under each relevant fixed finite-source two-current law, the component is almost surely finite. Thus its limiting record distribution on finite \(D\)'s has mass one. Pointwise convergence and a finite family carrying nearly all limiting mass imply TV convergence of these countable record laws.

For fixed \(D\), removing all edges incident to it is a bounded local spin reweighting. Its finite collection of spin correlations converges, with a positive denominator depending on this fixed \(D\). This proves convergence of \(G_{xp}^{O_D}\), retaining zero when an endpoint is deleted or separated. Truncating to a finite family of \(D\)'s and using \(0\le G^{O_D}\le1\) passes the annealed expectation in (RA12). Only finitely many markers and opposite pairs occur.

Consequently \(\tau_j^\Gamma(B_j)\) has an ordinary limit in the three-port fixed-geometry setting. The earlier general-odd limsup can be evaluated as that limit here. No uniformity in moving sources, growing buffers, or growing number of annuli is inferred.

The exterior TV bound is then applied directly in the actual infinite-volume laws. Local convergence alone gives no bound of a finite-volume exterior-TV limsup by the infinite-volume exterior TV, and neither author nor reviewer uses such a step.

For generic buffers \(B_j=\Lambda_{s_j}\), \(2R_j<s_j\le N/2\), the consequence of (RA8), (RA14), \(\Omega_u+\beta_B\ge\Omega_u\), and \(d_j\le3/(1-\eta_j)\) is the stated bound with coefficients \(12\) on the pair modulus, \(18\) on \(\eta_j\), and the retained bad-record error when \(\eta_j\le1/2\). The bad-record boundary cost is
\[
C_\kappa s_j^2(N-s_j)^{-\kappa}.
\tag{RA15}
\]
One may average these actual costs. Enlarging every buffer to one common scale does not preserve the earlier \(M^2/L^2\) proportional-buffer gain.

The quadratic pair exterior theorem requires further radii. In the three-port application with near roots in \(\Lambda_{2R_j}\), its lower comparison radius must be at least \(12R_j\), its upper comparison radius at least twice that, and its observation radius at least six times the upper radius. A buffer of radius \(3R_j\) cannot meet those hypotheses. The complete three-port review correctly retains this separate hierarchy.

## 6. The quadratic exterior estimate retains the source-tail denominator

The complete quadratic author proof was reconstructed, including its conditioned gain with a retained first-color observable. A component avoiding the added pair roots has the exact conditional deletion factor \(G_{xz}^{\Gamma\setminus D}/G_{xz}^\Gamma\). Records containing one pair root contribute their full forbidden-source probability rather than being dropped. This gives a nonnegative conditional gain; integrating it and comparing with the double vacuum yields the pair two-hit upper bound.

The exterior switch is a colored-strand toggle conditioned on a total-current feasibility event. It transfers the retained exterior first-color test to the other color. It is not an identity obtained by treating a colored observable as a function of the total. The proof of the two successive switches retains both complete source partitions, and the normalized chain weights cancel the common far-source denominator exactly.

For the mean-one annular variable \(U\), the corrector is \(V=2U-U^2\). The identity \(1-V=(U-1)^2\) bounds the replacement error by the variance, giving a \(C/L\) loss rather than its square root. The same-annulus diagonal contribution is controlled by the pair two-hit bound and its susceptibility sum; repeated markers are included. The regular-scale concentration and normalized source-weight comparison are the ones actually proved, with the dimension-three qualitative decoupling supplied by Panis.

The theorem therefore has the retained form
\[
\mathfrak m_n(N)
\le C\left[
\frac{n}{m}+\frac1L+
\frac{\rho_H(N)}{g_*(H)}\right],
\tag{RA16}
\]
for its stated scale hierarchy, where
\[
g_*(H)=\min_{a\ne b\in\Lambda_H}G_{ab},\qquad
\rho_H(N)=\max_{a\ne b\in\Lambda_H}
\mu_{ab}(C_a\not\subset\Lambda_N).
\]
The coefficient arising from the normalized annular counts is bounded by \(C/g_*(H)\), not by an absolute constant. The proof does not cancel that factor. The single-current escape event is a cylinder first-exit event at fixed \(N\), so its fixed-parameter critical passage is legitimate.

A critical FK comparison gives
\[
\rho_H(N)\le\frac{\pi_{\rm FK}(H,N)}{g_*(H)},\qquad
\frac{\rho_H(N)}{g_*(H)}
\le\frac{\pi_{\rm FK}(H,N)}{g_*(H)^2}.
\tag{RA17}
\]
This uses support domination by FK conditioned on the pair connection. It is not equality of current and FK crossings. The second factor of \(g_*^{-1}\) in the last expression is unavoidable in this substitution.

The direct source-hit identity gives, for \(N\) separated from \(H\),
\[
\rho_H(N)
\le\frac1{g_*(H)}
\max_{a,b\in\Lambda_H}
\sum_{y\in\partial\Lambda_{N+1}}G_{ay}G_{yb}.
\tag{RA18}
\]
The audited sphere/MMS and susceptibility estimates bound its numerator by \(C(\chi_N/N^2)^2\). Cauchy–Schwarz gives \(\chi_N^2\le C N^3\mathcal B_N\). Thus the full budgets are
\[
\frac{\rho_H(N)}{g_*(H)}
\le\frac{C}{g_*(H)^2}
\left(\frac{\chi_N}{N^2}\right)^2
\le\frac{C\mathcal B_N}{N g_*(H)^2}.
\tag{RA19}
\]
The source denominators in (RA16)–(RA19) are retained. The general infrared upper bounds \(\chi_N\le CN^2\) and \(\mathcal B_N\le CN\) do not make these growing-\(H\) expressions small. A lower bound on \(\mathcal B_N\), including the separate Hardy lower-growth result if adopted, cannot replace the upper estimate required here.

## 7. The finite cut calculation does not supply a missing sign

The three-port manuscript's finite cut appendix was checked directly. For a cut window \(B\) and a fixed exterior current, the inside parity data are all feasible odd boundary subsets \(T\), not only singleton endpoints. With the full exterior weight \(W_{\rm ext}(T)\), the raw source partition is
\[
Z_{xp}^O=\sum_{T\ {\rm odd}}W_{\rm ext}(T)Z_{\{x\}\triangle T}^{B}.
\tag{RA20}
\]
There is no extra spin-volume factor in this current partition identity. Dividing two positive such sums gives a convex mixture only with the actual corresponding source weights.

When a corridor joins the outside domain to a single boundary vertex \(a\), the exact factorization is \(G_{xp}^O=t^\ell G_{xa}^{B}\). The corridor attenuation cancels in a relative root ratio. An absolute influence estimate alone therefore does not control that ratio. This finite example diagnoses why some uniform-domain shortcuts fail. It is not a counterexample to the original homogeneous critical-lattice target.

The all-odd consequence in batch15-radial-complete-odd-annular-bound.md instead compares relative multiplicities through the positive pair mixture and retains a third source-order moment. The actual selected-surplus consequence in batch15-radial-pair-palm-signed-flow.md sums the nonroot correction before dividing by its original normalization. Both still expose a remaining actual pair-law quantity; neither turns (RA20) or the finite corridor diagnosis into a signed conformal conclusion.

## 8. Primary-source checks and final status

The direct primary checks in this continuation were:

- [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §§3.1–3.2, Lemma 3.3, (3.6), footnote 3 and (3.10): complete finite current weights, total-current switching, the stated fixed-finite-source two-current component finiteness and infinite switching. The critical continuity theorem behind that footnote was not reproved here.
- The same version, Appendix A.2, especially (A.10)–(A.18), including the complete two-hit proof; and Proposition 6.6's annular setup and complete ordered-scale and same-scale second-moment calculation through (6.30). The peer quadratic proof supplies its own retained-color extension. No four-dimensional quantitative Gaussianity conclusion is imported.
- [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), §2.1 switching conventions, Theorem 2.4, (2.8)–(2.10), and Proposition 2.5. In §5 the regular-scale definitions and abundance statement, concentration lemma, good-event definition, its full decoupling proof, and the final source-weight comparisons through (5.37) were checked. The source distinguishes the qualitative \(d=3\) conclusion from the higher-dimensional quantitative result.

The displayed Panis (5.10) has a complement mismatch between its two sides in the inspected v1 rendering. The switching identity equates the same feasibility event, or its same complement, on the two switched sides; the decoupling estimate concerns the complement. The peer quadratic manuscript proves its own finite feasibility identity and does not use the mixed-event display literally. This typographical point supplies no new estimate.

The exterior convention is checked explicitly: choose the Panis outer box, then enlarge the observation window by one lattice layer. Every edge not wholly in the enlarged window has both endpoints outside the former box. This matches complete crossing-edge exterior counts without deleting an uncharged layer. It gives no rate as the near box grows.

This is a full review of the four named peer documents, with the declared auxiliary and primary scopes. It is not a claim that every historically cited theorem or whole primary paper was newly read. The author and reflected investigator's disclosed collaboration remains part of the provenance; this separate radial reconstruction is another internal independent review.

No mathematical executable, graph enumeration, current-count truncation, simulation, or numerical extrapolation was run. Byte and tree scripts checked source identities only. New source copies were initially placed in the own unit, then moved, at root's request, to the absolute scratch root; only those newly created batch15 copies were moved. The existing repository files, all peer units, canonical files and indices were left unchanged. No commit was made.

The four documents are accepted at the exact identities above. Their useful conclusion is the retained annealed response formula and its correct interface to the actual exterior-current modulus. The signed far radial first moment, fixed pure-power normalization, full-sequence mixed-test field law, persistent non-Gaussianity, OS structure and full separated smooth conformal covariance remain unresolved.
