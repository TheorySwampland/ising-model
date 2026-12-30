# O1: the native spectral-curvature selection attempt

Ising 3.3.1; investigator /root/peer_audit_b; 2026-10-13 UTC. **Bounded failed/duplicate attempt, zero new theorem and zero new independent review votes.** Fixed current snapshot: 5290db959478b408f7aa42750f4d04675517a2fc. No old frozen file or other unit was changed.

## 1. Different mechanism, same original model

This attempt examined the exact spectral curvature of the original Gaussian-source variance, rather than the GAR past-radius memory or its moving-head localization. The intended step was to turn that curvature into a genuine fixed-ratio selection mechanism for the actual effective exponent and then the pure-power amplitude. It did not succeed.

Keep the critical infinite-volume free nearest-neighbour Ising state on the cubic lattice, unit coupling, zero field, and the same spin configuration at all real scales. Set \(w_N(x)=e^{-|x|^2/(2N^2)}\), \(V_N=E(\sum_xw_N(x)\sigma_x)^2\), and \(k_N=\frac12\partial_{\log N}\log V_N\). Neither the field law, the source nor its variance is replaced by an auxiliary model. The target still requires a fixed positive amplitude and one exponent \(1/2<\Delta<1\), all real mesh sizes, all Schwartz mixed moments and the full non-Gaussian OS/conformal conjunction.

## 2. Full direct source chain received

I personally read all 440 LF of peer 3.3.2 gaussian-variance-spectral-coercivity.md, all 96 LF of review-gaussian-variance-coercivity-full-sequence.md, and all 74 LF of review-gaussian-variance-coercivity-root.md. Three complete GitHub bodies at the fixed snapshot match the local source copies and returned blobs. The main SHA256 is exactly the subject hash printed in both reviews: db85feb96916ba75e8ed983c94f9773faa3cdcd54129d8922a4ca80f12f4abf9.

This is a legacy complete independent-review plus complete root-review contract, not a newly issued vote. A separate modern author-acceptance object was not located or invented. I did not inherit either reviewer's primary reading or run any old checker. The source's latest printed mathematics, assumptions and proofs determine the scope.

For \(s=N^2\), this contract constructs the **exact** positive Laplace measure of
\[
F(s)=\frac{V_{\sqrt s}}{(2\pi)^3s^3}
=\int\sum_{a,b\in\mathbb Z^3}
 \exp\!\left[-\frac{s}{2}
 (|p+2\pi a|^2+|p+2\pi b|^2)\right]\rho(dp).
\]
All Poisson indices are retained. If \(u_N,v_N\) are the mean and variance of its dimensionless energy, it gives
\[
k_N=3-u_N,\qquad
\partial_{\log N}k_N=2(v_N-u_N),\qquad
v_N\ge d_0>0,\quad 0\le k_N\le3-d_0
\]
on the stated large-real-scale tail, with uniform energy moments. The native sliding infrared comparison is its input. No assumed power envelope, spectral density, radial tangent or IIC law enters. Its strict three-scale variance inequality and exponentially accurate physical overlap comparison are already paid. [VC §§1–5.]

## 3. The concrete contraction step fails at its direction

The exact monotone quantity already proved in VC (4.7) is
\[
D_N=\frac{3-d_0-k_N}{N^2}\ge0,\qquad
\partial_sD_{\sqrt s}=-\frac{v_{\sqrt s}-d_0}{s^2}\le0.
\]
I tested whether this supplied a contraction at a fixed ratio \(M=rN\), \(r>1\), without the additional GAR memory term. Restoring the actual exponent from this already paid weighted inequality gives only
\[
3-d_0-k_{rN}\le r^2(3-d_0-k_N),
\quad\text{equivalently}\quad
k_{rN}\ge r^2 k_N-(r^2-1)(3-d_0).
\]
This is simply VC's old inequality rewritten for the proposed test; it is not a new theorem. The factor on the distance from the known upper barrier is \(r^2>1\), and the inequality is one-sided. There is no new two-sided control of \(k_{rN}-k_N\), or contraction about the unknown critical center. Also \(D_N\to0\) follows already from boundedness of its numerator; it cannot be treated as convergence of that numerator.

The source's second strict sign, \(\partial_{\log N}\log(V_N/\sum_xw_N(x)^2)>0\), is centered on lattice volume, not on the target anomalous exponent. It therefore does not repair the missing selection step. Positive spectral curvature itself is compatible with a pure power: as the source explains, for \(F(s)=Cs^{-\alpha}\), \(u=v=\alpha\). No comparison covariance or different spin model was constructed here, and no failure of the original target is inferred. [VC §§6–7; both complete reviews.]

Thus the unweighted difference \(v_N-u_N\) remains the actual unpaid object. The complete source already says that its sign and logarithmic-scale integrability are uncontrolled. I found no new original-law identity tying these two terms together, and no actual estimate that removes the scale weight in \(D_N\). Reissuing the centered-amplitude integral as a sufficient condition would only repeat this source and the earlier DI/TP interfaces, so no such lemma is proposed.

## 4. Stopping decision and bounded provenance

**No exponent, amplitude, fixed-ratio contraction or full-sequence law uniqueness was paid.** The intended mechanism differs from the earlier GAR head attempt, but its available estimate stops exactly at an already documented centered spectral-drift gap. This record closes the attempted inference rather than claiming another obstruction theorem or another conditional bridge.

At the new fixed head I read all fourteen research directory identities, then selected filename metadata in base, base-2, base-3 and 3.3.2. This is navigation, not a claim to have audited every unit's current proof chain. The exact three chosen bodies above were then freshly read in full. My preceding GAR checkpoint was freshly reread solely to separate the mechanisms; its ancestors were not reread or adopted anew. The original target and older DI/TP/tangent results retain only this actor's previously recorded actual reading, not another actor's history.

All newly written files are in this new directory. Source reading, exact identities and the three full API body checks are in the companion records. Existing own author/reviewer roles are disclosed; I had no formation role in VC. No new primary-paper reading or separate historical author acceptance is claimed. No mathematical program, simulation, enumeration, CAS, received script, Git write, AGENTS2, forbidden TCL path, unreceived CWE/ORR chain or live c/plane branch was accessed. This is a failed/duplicate checkpoint, not a proposed theorem batch.

## Fixed references

- [VC main](https://github.com/TheorySwampland/ising-model/blob/5290db959478b408f7aa42750f4d04675517a2fc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md).
- [Complete independent review](https://github.com/TheorySwampland/ising-model/blob/5290db959478b408f7aa42750f4d04675517a2fc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-variance-coercivity-full-sequence.md).
- [Complete root review](https://github.com/TheorySwampland/ising-model/blob/5290db959478b408f7aa42750f4d04675517a2fc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-variance-coercivity-root.md).
