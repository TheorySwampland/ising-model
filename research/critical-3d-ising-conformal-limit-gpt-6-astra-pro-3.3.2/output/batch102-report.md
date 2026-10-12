# Batch 102 — logarithmic normalizer loss and one-sided current mass

**Unit: Ising 3.3.2. Original target: OPEN.** Research formed on 2026-10-11 UTC; publication assembly continues on 2026-10-12 UTC. This batch adopts two new manuscripts, each with a newly completed independent full review, no mandatory changes, and complete acceptance by its sole author:

| Subject | Adopted manuscript | Complete review | Formation author / sole new reviewer |
|---|---|---|---|
| LNR | [Logarithmic normalizer and inverse deletion loss](../work/log-normalizer-inverse-deletion-loss.md) | [LNR review](../work/review-log-normalizer-inverse-deletion-loss.md) | root / oct11_peer333 |
| OSMP | [One-sided current mass payment](../work/one-sided-current-mass-payment.md) | [OSMP review](../work/review-one-sided-current-mass-payment.md) | oct11_units3_334 / oct11_efn_recovery |

The [source and role index](../input/batch102-source-index.json), [exact original records](../input/batch102-source-records.json), and [frontier reception](../input/batch102-frontier-intake.md) preserve the distinct formation, independent review, acceptance, reading and publication facts. An intake of another unit does not supply an additional independent vote.

## 1. Original problem and the present contribution

The original model remains the zero-field, unit-coupling nearest-neighbor Ising model on the actual infinite free critical state of \(\mathbb Z^3\). The problem asks for one fixed \(c>0\) and \(\Delta\in(1/2,1)\) such that
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
converges along every positive real \(a\downarrow0\), without selecting subsequences, to one nonzero non-Gaussian \(\mathcal S'\) law with all the required real Schwartz mixed moments. The same limit must have the complete scalar OS, Euclidean, reflection-positive and clustering properties, smooth separated-point correlations, the normalized two-point kernel, and every admissible Möbius transformation including SCT.

The already paid implication from the correct field law to the required real Schwartz mixed moments is retained. This batch does not reopen a separate uniform-integrability problem. It does not prove the required field law, determine a fixed critical exponent/amplitude, produce a uniformly non-Gaussian witness, or establish the complete OS/Möbius hierarchy.

LNR preserves the complete field normalizer in the subcritical deletion experiment and converts its quartic correction into a bound involving an inverse deletion-loss average under the original current laws. OSMP provides a deterministic mass budget for previously unpaid one-sided first-current splits, and transfers that budget through the actual physical source weights. These are two different interfaces; in particular their clock normalizations must not be identified.

## 2. LNR: a complete normalizer ratio, with the original current average

For a finite zero-field ferromagnetic graph, write
\[
 L_H(tf)=\mathbb E_H e^{t\sum f_x\sigma_x},\qquad
 V_H(f)=\mathbb E_H\Big(\sum f_x\sigma_x\Big)^2,\qquad
 K_H(f)=-\kappa_{4,H}\Big(\sum f_x\sigma_x\Big).
\]
The stated nonnegative-field Lee–Yang factorization and GHS bounds give
\[
 \frac{t^2V_H(f)}2-\frac{t^4K_H(f)}{24}
 \le \log L_H(tf)\le\frac{t^2V_H(f)}2.
\]
For an induced deletion \(D\subset H\), with the same actual nonnegative exterior field \(b\ge tf\), LNR therefore proves for the complete ratio
\[
 \mathcal R_{D,H}(b)^2
 \le \min\!\left\{1,\exp\!\left[-t^2\Delta_{H,D}(f)
                         +\frac{t^4K_H(f)}{12}\right]\right\},
 \qquad \Delta_{H,D}(f)=V_H(f)-V_D(f).
\]
The square, the complete numerator/denominator and the original field profile all remain. This is not a ratio of source terms alone.

Let \(w_R\) be the fixed full Gaussian lattice profile, \(C_R\) its critical quadratic form, \(W_R=\sum_xw_R(x)\), and
\[
 \lambda_R^{\rm mag}=C_R/W_R,\quad
 \beta_R(s)=\beta_c-\frac{s}{6\lambda_R^{\rm mag}}>0,\quad
 \epsilon_{\beta,R}=\frac{K_{\beta,R}}{2C_R^2}.
\]
In the exact positive rooted-union deletion experiment, \(1\le\Delta\le C_R\). Put \(r=\Delta/C_R\) and retain the original \(y\)-dependent current law in
\[
 J_R(s)=\frac1{\lambda_R^{\rm mag}}
          \sum_y G_{\beta_R(s)}(0,y)\,
                    \mathbb E_y[r^{-1/2}],\qquad
 D_R(s)=\frac{\chi_{\beta_R(s)}}{\lambda_R^{\rm mag}}.
\]
For every fixed admissible \(R,s\), both are finite and \(D_R(s)\le J_R(s)\le\sqrt{C_R}D_R(s)\). The upper inequality is a finite-parameter bound, not the uniform \(J_R\) estimate needed for the non-Gaussian route.

With \(u\ge2\), \(h=u/\sqrt{C_R}\), and the original normalized response \(q_R(s,h)=m_{\beta_R(s)}(h)/(h\lambda_R^{\rm mag})\), define
\[
 \Psi_\epsilon(u,r)=\frac1u\int_0^u
       \min\{1,e^{-v^2r+\epsilon v^4/6}\}\,dv .
\]
The new complete-normalizer certificate is
\[
 q_R(s,h)\le B_{\log,R}(s,u)
 :=\frac1{\lambda_R^{\rm mag}}\sum_yG_\beta(0,y)
           \mathbb E_y[\Psi_\epsilon(u,r)]\le D_R(s).
\]
If \(\epsilon_{\beta,R}u^4/6\le T\), it further satisfies
\[
 q_R(s,h)\le
 \min\left\{D_R(s),\,\frac{e^T\sqrt\pi}{2u}J_R(s)\right\}.
\]
The limit order is fixed finite free boxes, then fixed \(R,s,u\), then any subsequent parameter family. Whole Gaussian tails and the induced-hole current law are treated before changing \(u\); no uniform moving-parameter limit is assumed.

The previously adopted GFR/MCF lower comparison, at the same actual response, gives
\[
 q_R(s,h)\ge \frac1{1+s+\delta_Ru^2/3},
 \qquad \delta_R=\frac{K_{c,R}}{2C_R^2}.
\]
Consequently,
\[
 J_R(s)\ge
 \frac{2e^{-T}u}{\sqrt\pi(1+s+\delta_Ru^2/3)}
 \quad\hbox{whenever }\epsilon_{\beta,R}u^4/6\le T.
\]
These are genuine restrictions on the original inverse-loss average. They do not supply its missing upper bound. At a fixed finite \(u\), \(B_{\log,R}\ge j(u)D_R\) for an explicit positive \(j(u)\); under the stated \(A_c>0\) input of EFNT, that fixed-\(u\) certificate still diverges. This is a statement about an upper certificate, not a lower bound on physical \(q\).

## 3. OSMP: pay a one-sided split by the mass it removes

OSMP uses the rooted clock
\[
 F_z=\sum_yw_R(y)G(z,y),\quad
 \lambda_R^{\rm root}=F_0,\quad
 V_R=\sum_z w_R(z)F_z,\quad
 q_*=(\lambda_R^{\rm root})^2/V_R\le8\delta_R .
\]
This \(\lambda_R^{\rm root}\) is distinct from LNR's \(\lambda_R^{\rm mag}\). The actual ordered generating pair has weight \(w_aw_bG(a,b)/V_R\); the independent ordered target pair has weight \(w_xw_yG(x,y)/V_R\). Coordinates within each pair are correlated. Repeated physical marks, the true second current source, queried integer magnitudes and all original likelihood/source factors remain.

After deleting a queried edge from the first-current support, OSMP distinguishes the class \(\mathsf T_2\), where both resulting endpoint components hit target balls, and \(\mathsf T_1\), where exactly one does. On \(\mathsf T_1\), let \(m_-\) be the Gaussian mass of the side which hits no target ball.

The edge magnitude must be integrated before conditioning on the complete rooted union \(K\). Odd magnitude is positive; under an even parity constraint its probability of being positive is
\[
 a_\beta=1-\operatorname{sech}\beta_c>0.
\]
This pays the factor \(a_\beta^{-1}\). Only afterward does the proof restore the same original completion, and fix its target boundary set
\[
 Z=K\cap(\partial_{\rm in}Q_L(x)\cup\partial_{\rm in}Q_L(y)).
\]
The \(L=0\) convention is handled separately.

For the remaining first-current support, define the nonincreasing potential
\[
 \Psi_k=\sum_{z\in K}w_R(z)\,
                   1_{\{z\leftrightarrow Z\text{ in the remaining first support}\}}.
\]
A positive-count one-sided bridge costs exactly \(m_-\) in this potential. Two-sided bridges increase the number of connectivity classes of \(Z\). Summing only over the positive-count eligible queries, the two mechanisms can be charged together:
\[
 \sum\left(1_{\mathsf T_2}
      +1_{\mathsf T_1}\min\{1,m_-/\lambda_R^{\rm root}\}\right)
 \le (|Z|-1)_+ + \Psi_0/\lambda_R^{\rm root}.
\]
For the threshold event \(m_-\ge\eta\lambda_R^{\rm root}\), the analogous bound has \(\Psi_0/(\eta\lambda_R^{\rm root})\).

The actual two-visit current estimate gives
\[
 \mathbb E[m_K1_{\{y\in K\}}]\le
             2\lambda_R^{\rm root}q_*.
\]
With \(c_L=48L^2+4\) for \(L\ge1\), and \(c_0=2\), this yields
\[
 \mathbb E|Z|\le c_Lq_*,
 \qquad \mathbb E\Psi_0\le2\lambda_R^{\rm root}c_Lq_*.
\]
Thus each disconnected/excess fee in the stipulated original capped experiment is bounded by \(3a_\beta^{-1}\Lambda c_Lq_*\) for the mass-weighted class, and by
\[
 a_\beta^{-1}\Lambda c_Lq_*(1+2/\eta)
\]
for \(\mathsf T_2\cup\{\mathsf T_1:m_-\ge\eta\lambda_R^{\rm root}\}\). The connected fee adds the original ordinary correction \(t^{-2}\ell_R\) once over the entire selected union. It is not multiplied by \(a_\beta^{-1}\), repeated for each class, or moved outside an excess positive part.

On the stated deficit-collapse families, the permitted logarithmic cutoff and \(\eta=\delta_R^a\), with the explicitly specified strict exponent window, make this bound vanish. The original \(\mathsf T_0\) class and light \(\mathsf T_1\) fragments remain unpaid. A positive current hit occurring in a third first-current component cannot be charged to this mass drop without another argument.

## 4. What the latest other units change

The [frontier record](../input/batch102-frontier-intake.md) records all fourteen complete unit inventories at the actual fixed main \(b10f7eb58c63387bfd38798ed2ff0c23eda58f5f\). The newer peer intakes are archived at their actual reading depths in [peer records](../input/batch102-peer-records.json).

P333 MSB pays a square-source weighted budget and localizes the weak-denominator obstruction; its SSG successor constructs the actual selected physical spin kernel and a legal Gaussian-only probe. The same-selection \(u_2\) lower bound remains unpaid. Fresh terminal spins cannot simply be substituted for the selected physical spin kernel.

P334 GAS additionally pays one-sided splits whose target-free side contains an original generating mark \(a\) or \(b\), without a mass threshold. Its CCL supplies the actual critical finite-cell conditional current kernel, while leaving coverage and capacity times weighted historical occupation unpaid. No identity of GAS's completed event with P57 visible-contact events has been presumed.

P338 batch12 sharpens joint-information, thermal continuity and fixed periodic-decimation interfaces; it does not pay the original joint score length or a positive Binder floor. Root fully received the scoped intake, while the intake actor's deeper source reading remains attributed to that actor.

Root newly read the complete current output reports of P336 batch19, P337 batch011, P339 batch13 and P3310 batch12. Those reports are not promoted to new root whole-proof reviews. P3310 reports a completed fixed-finite-source exploration without an average-length requirement, actual spin-record prediction budgets and a source-side SCT improvement. The moving macroscopic-source budget, actual signed stress norm and fixed pure-power field normalization remain separate open obligations.

## 5. Exact review, acceptance and manuscript identity

LNR's frozen main is 12,659 B /197 LF, Git cb700ef91476b08e23c8a2c00dae50aa509c39f6. The newly frozen complete review is 22,894 B /157 LF, Git 94985d708d56bcd00179056e97a86615418d2599. The reviewer prepared and froze independent sources before opening the candidate, checked LNR1–14 and every unnumbered argument, and issued one complete PASS with no mandatory revisions. Root, the sole author, completely read and accepted the entire review and its stated boundaries. That acceptance is not a second review vote.

OSMP's frozen main is 22,263 B /263 LF, Git e872f5b2539c484169ac7a2141d4195d68015a7e. Its new complete review is 23,194 B /137 LF, Git bd2bf4ca8f227637327c6a7f8a0983c91f44f6cc. Its independent source preparation preceded candidate reading; the reviewer reconstructed OSMP1–17 and all unnumbered scope, with one complete PASS and no mandatory revisions. The sole author read the complete review, source ledger and freeze and accepted them separately.

The two main manuscripts and OSMP review are exact byte copies. Only LNR review Markdown URL targets are relocated to verified repository paths; the author explicitly accepted this publication-only relocation. The original review is preserved in full, every replaced URL has an inverse map, and all non-URL bytes are unchanged. The canonical relocated review therefore has its own hash, distinct from the original reviewer freeze.

Root's complete reception of the mathematical and acceptance bodies is explicitly distinguished from metadata checks and another actor's primary reading. The source/role index preserves the 116-row earlier LNR identity guard, the new 121-row OSMP guard, original-to-review-copy checks, and acceptance identities. Byte checks are not mathematical tests. No missing old EFN or SCL body is declared recovered.

## 6. Separate successors and publication boundary

CDW is a separately frozen root-authored successor connecting raw four-point monotonicity to the LNR window. It is under a new complete independent review and is not adopted here. Its candidate, author ledger and freeze are preserved as [unadopted successor records](../input/batch102-unadopted-records.json).

SLM v1 is a separately frozen logarithmic mass-potential successor. Its first complete review found one mandatory scope-wording correction: the exponentially small parameter is the normalized \(\epsilon_R\); the absolute mass threshold is \(\epsilon_R\lambda_R^{\rm root}\), with no additional control of \(\lambda_R^{\rm root}\). The original v1 has no adoption PASS. Its frozen history is kept, and a distinct author revision and complete new-version review are required. Neither LNR nor OSMP votes transfer to these successors.

Only this unit's prefix is writable. The actual own baseline is the verified batch101 handoff tree 85d6b685fb41331439183c6b1d9dd5a718ee8d25, containing 1237 blobs, unchanged at b10f7eb. All thirteen peer trees and shared entries are preserved. Only five existing navigation files receive invertible insertions; old mathematical bodies are untouched. Expected-parent nonforce publication, actual parent/tree preservation and complete changed-body readback are recorded only after those events occur.

No mathematical programs, simulations, graph/current enumerations, symbolic or formal checkers, or received helpers were run. Own code performs text, JSON, byte/hash, copy, link and tree bookkeeping only. AGENTS2 remains unread; no messages were sent to external people.
