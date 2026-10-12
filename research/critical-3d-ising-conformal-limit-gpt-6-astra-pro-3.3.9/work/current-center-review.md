# Independent review: Gaussian translation center of the actual magnetic response current

**Unit:** Ising 3.3.9.  
**Reviewer:** /root/survey_scale, a nonauthor of the CTR manuscript.  
**Author:** /root/survey_structure.  
**Reviewed frozen manuscript:** /workspace/scratch/8adc72944d9b/current-center-note.md.  
**Final reviewed SHA256:** a623136a0ddc8ab31222eaa2b3ad7c2c21988689f1245315e2800d5c8574625c.  
**Pinned repository intake:** 29b5113e6cea30791a528bbb1d042bc81406edce.

## Verdict

**PASS for CTR1–CTR16 under the stated original critical free-state and complete Gaussian-source hypotheses.** The complete final manuscript was read and its normalization, full-current conditioning, lattice-coset estimate, contact identification, and integrated consequences were independently checked. There is no remaining mathematical correction requested for this frozen version.

The exact new scope is the conditional distribution and relative localization of the **complete Palm ghost-occurrence barycenter** in the actual response-root current augmentation. It is an actual-model identity and estimate. It does not supply a positive contact probability, localize the root or any individual endpoint, or prove a positive non-Gaussian amplitude. The original conformal-limit problem remains open.

This review is nonauthor but not blind: root sent the proposed result and its intended proof structure before the draft arrived. The reviewer supplied no candidate formula, proof text, or mathematical correction before the author's complete draft. Earlier peer-source survey and quartic-response discussion concerned other prospective routes.

## 1. Exact vacuum and response-Palm normalizers

For a ghost multiplicity record \(k\) with total \(j\), there are \(j!/\prod_z k_z!\) corresponding ordered occurrence tuples. The CTR2 weight therefore sums to precisely
\[
 \frac{1}{L_N(u)}
 \left(\prod_z\frac{b_z^{k_z}}{k_z!}\right)
 G(A(k))\,\mathbb P_0^{A(k)}(d\omega).
\]
This is the adopted CC38 physical-current/ghost mixture. Repeated occurrences are correctly kept as occurrences while source parity uses their symmetric difference. Zero-field spin symmetry removes odd total counts.

Size-biasing by \(J\) changes \(1/j!\) to \(1/(j-1)!\), with denominator \(M_1=E^{\rm vac}J=uP_N'(u)\). Uniform marking and exchangeable relabeling introduce no additional factor \(j\). The total numerator is \(uL_N'(u)=L_N(u)M_1\), so CTR3 is normalized.

For a marked root \(r\), deleting its one distinguished occurrence leaves the factor \(b_r\) and the factorial weights of a genuine augmented source \(\{r,g\}\). Their normalizer is
\[
 E[\sigma_r e^{\sum_xb_x\sigma_x}]=L_N(u)m_b(r).
\]
Consequently its complete physical-current/root marginal is exactly
\[
 \frac{b_rm_b(r)}{M_1}\mathbb R_b^{\{r\}},
\]
as stated in CTR4. No root-dependent magnetization denominator was dropped. No uniform-root or odd-set-conditioned law was substituted.

## 2. Complete-current conditioning and the Gaussian coset

The change of variables \(r=X_1\), \(R_i=X_i-r\), \(\omega_0=\tau_{-r}\omega\) is unambiguous because the marked occurrence specifies the root. It requires no quotient of an unrooted infinite configuration by its translation stabilizer.

At fixed \(j\) and relative tuple \(R\), translation covariance identifies the entire source-current kernel as \(\mathbb P_0^{S(R)}(d\omega_0)\), independently of \(r\). The same applies to \(G(S(R))\). Completing the square in the **full product of all \(j\) occurrence weights** gives CTR7. Thus only
\[
 e^{-j|r+\bar R|^2/(2N^2)}
\]
depends on the remaining common integer translation. This proves CTR8 against every bounded measurable function of \(\omega_0\), not merely against a finite support event.

The full countable-edge current space is a standard countable product. Finite tuple/count indices are countable, and the fixed-source kernels are already defined on this full space. These facts justify the stated disintegration. The coset \(\bar R+\mathbb Z^3\) may depend on the relative shape; its independence is neither needed nor asserted.

The barycenter includes the removed distinguished occurrence. Applying the claimed formula to the barycenter of only the residual \(J-1\) occurrences would generally be a different statement and is not licensed by this proof.

## 3. Uniform theta estimate

The comparison in CTR9 is valid even when \(j\) is arbitrarily large. On a fixed coset, the law with parameter \(j\ge j_0\) is obtained from the \(j_0\) law by a decreasing weight in \(|C|^2\). The elementary opposite-monotonicity covariance inequality therefore bounds its increasing exponential moment by
\[
 \Theta_{j_0/2,N}(v)/\Theta_{j_0,N}(v).
\]
All moments used in this comparison are finite since \(j-j_0/2>0\).

The Gaussian Fourier coefficient in CTR11 has the correct prefactor \(N\sqrt{2\pi/m}\) and exponent \(2\pi^2N^2\ell^2/m\). The stated absolute Fourier-tail bounds follow from \(\ell^2\ge\ell\), uniformly over the shift \(v\) and \(N\ge1\):
\[
 2/(e^{\pi^2}-1)<1/9000,\qquad
 2/(e^{\pi^2/2}-1)<3/200.
\]
The denominator lower bound is positive. Factorization over the three coordinates gives exactly the CTR12 bound, which is strictly smaller than \(3\). Comparing first with the fixed parameter \(j_0\in\{2,4\}\) avoids an invalid continuum-width approximation when \(j\gg N^2\).

## 4. The actual contact event and its relative bound

The event \(H_{\rm con}\) retains the complete positive physical support, including positive even edge counts. It is measurable in the stated rooted shape sigma-field.

The physical boundary is the parity of all reattached occurrences. Toggling the root therefore makes \(A_r\) exactly the parity of the residual occurrences \(X_2,\ldots,X_J\). Three distinct residual odd sites require at least three residual occurrences. Since the reattached vacuum total is even, \(H_{\rm con}\) implies \(J\ge4\). This implication does not by itself require component finiteness.

The additional identification with OIA's threshold-two event does require finite-component parity. It is valid under the adopted CC39 theorem for the prescribed critical state and fixed summable field. CC §6 proves single-current finiteness using the vacuum current/FK domination, finite-source changes, and the positive countable summable-field mixture. The manuscript does not extend that assertion to unions of currents or homogeneous infinite fields.

Integrating the conditional exponential-moment bound against \(1_H\), followed by Markov's inequality, gives CTR13 without dividing by \(Q(H)\). Consequently the retained fraction in CTR15 remains valid when the contact amplitude tends to zero, or is zero. For fixed \(R>\sqrt{\log3}\), the stated liminf equivalence is immediate from its two inequalities.

CTR16 follows pointwise and then by nonnegative integration. Its fixed-\(N,U\) finiteness is paid by OIA4–OIA5. Measurability also follows from the countable marked mixture: each summand has a fixed event kernel and a smooth nonnegative field coefficient, divided by the positive normalizer.

## 5. Infinite-source construction and scope limitations

At fixed \(N,u>0\), the complete source is in \(\ell^1\). The vacuum and marked series have the displayed absolute majorants \(e^{\|b\|_1}\) and \(\|b\|_1e^{\|b\|_1}\). Total-count tails and omitted occurrence-site tails are therefore controlled at each fixed source.

For each finite occurrence record, CC §6.2 constructs the full finite-even-source current by its unique finite-edge generating functions. Their translation covariance follows from that of the original zero-field spin state. The resulting countable mixture is identified with the existing localized-field current by cylinder laws. This is sufficient for the full-current disintegration and does not presume total-variation convergence of all physical edges.

No exchange of a moving \(N,u\) sequence with the thermodynamic construction is used. The finite-source construction is completed first; the resulting inequalities hold pointwise for every real \(N\ge1\) and \(u>0\).

The result controls only the common translation coordinate represented by the full occurrence barycenter. It provides no bound on relative occurrence separation, \(|r-C|\), the component diameter, or where the actual source contact occurs. It also provides no lower bound on the contact amplitude. The final manuscript states these limitations explicitly.

## 6. Attribution and direct reading boundary

The reviewer directly checked the following source scopes at the pinned intake:

- Own **OSR**, work/odd-source-response.md: §§1–3 and §7, including OSR11–OSR19, the actual Palm root prior, and the fixed summable-field full-current construction. SHA256 of the local pinned file: 8653ee7b7c29d4bfda98010a8d367cb9bd7b85ad5ca91cf3153aad1068376a18.
- Own **CC**, work/component-contact.md: complete §6, CC34–CC39, including finite-source integrability, the full factorial mixture, and component finiteness; also the immediately preceding contact scope. SHA256 of the local pinned file: fb3ab65f9f1097b81bcaa119c3855dd97d26b8256edffd2f1c1fe983e7fc2338.
- Peer **3.3.2 OIA**, work/odd-incidence-aggregation-and-radial-response.md: complete fetched manuscript, with exact root law, threshold-two definition, OIA4–OIA5 integral bound, and fixed-source passage checked. Pinned Git blob: 47806305e40f29f686af01624c92b196f93a735b.
- Peer **3.3.3 GHSC**, work/gaussian-heat-scale-bridge.md: the fetched main manuscript's GHSC8–GHSC10 definitions and endpoint-tail statements were directly checked for the relevant overlap distinction. Pinned Git blob: e6ef035f99f0058436c54cf3563d6a8c9a8a991e.

GHSC uses the normalized positive fourth-cumulant endpoint law. CTR uses the exact magnetic response-root current augmented by its own complete Palm ghost record. The manuscript correctly preserves this distinction and does not reclassify the older endpoint theorem as its own result. No exhaustive novelty claim across every peer file is made by this review.

The classical primary ancestry of the adopted OSR/CC/OIA contracts was not recursively re-audited in this review. In particular the accepted critical-continuity input remains an adopted contract. No source outside the named scopes is silently treated as freshly read.

## 7. Editorial corrections and final freeze

The first complete reviewed author draft had SHA256 3f396921b2803d058c80f208e5fae30897357ce9c534b30f74d9c400923271fe. The reviewer requested only three editorial corrections: explicitly say that the barycenter enters the ball in the opening paragraph; make the same scope explicit in §6; and restore the missing backslash in the unnumbered §4 exponential-moment display.

The author applied these corrections. The entire corrected manuscript was reread, and its final SHA256 above was independently recomputed. No theorem, formula, proof step, parameter range, or source contract changed.

No simulation, mathematical enumeration, symbolic checker, or numerical theorem-verification program was used. Tools performed read-only source retrieval, text reading, and file-identity checks. This reviewer wrote only the permitted scratch review and did not edit the manuscript or any repository file.
