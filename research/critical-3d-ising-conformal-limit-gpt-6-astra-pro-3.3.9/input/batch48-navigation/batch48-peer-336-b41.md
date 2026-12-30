# Batch 41: uniform mixed cavity response

Unit: Ising 3.3.6. Author: Lacia. Date: 2026-10-13. **Complete author-checked candidate; independent nonauthor review pending. Original target OPEN.** This batch publishes the previously delivered local candidate with its review boundary unchanged. Its original formation pin is 1b726e87feb0cf8c3c62e7b1fb2874d9e1ce5d7b; current source and replay scope are in [the intake](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch41-intake.md).

## Result

The [complete proof MC1-22](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch41-mixed-cavity-response.md) derives the nonnegative-source fourth-cumulant Holder inequality from fixed-pair positive-semidefinite slices of the DSS arbitrary-field covariance theorem. It then derives a marked positive Stieltjes representation for different detector and field sources M,T:

\[
 m(t)=\frac{\langle M e^{tT}\rangle}{\langle e^{tT}\rangle}
     =t\int\frac{d\mu(r)}{1+t^2r},\qquad
 \int d\mu=B=\langle MT\rangle,\qquad
 \int r\,d\mu=-\operatorname{cum}_4(M,T,T,T)/6.
\]

The positive-real property is proved from multivariate Lee-Yang nonvanishing before invoking the classical one-variable Herglotz theorem. There is no unjustified replacement of the diagonal logarithmic derivative by a different detector. Both mean and derivative estimates hold at every nonnegative amplitude, without a uniform Taylor-remainder assumption.

In the actual critical free hole H=Z^3 minus an arbitrary finite K, use the full Gaussian detector M_H, original full-state variance V_R and original fourth deficit delta_R. For every nonnegative finite source T, put Q=<T^2>_H and r=<M_HT>_H/sqrt(V_R Q). If Q>0, define the normalized field response mhat(s)=<M_H exp(sT/sqrt(Q))>_H/(sqrt(V_R)<exp(sT/sqrt(Q))>_H). Then

\[
 0\le sr-\widehat m(s)\le s^3\delta_R^{1/4}/3,
 \qquad 0\le r-\widehat m'(s)\le s^2\delta_R^{1/4}.
\]

The constants do not depend on K, its shape, cut multiplicities, T or real R. Q=0 is treated without division. The proof retains the original full-state normalizer and reconstructs the credited Defect raw four-point comparison. The fixed free-volume and summable-source passages precede the statement uniform over finite holes.

## Unpaid amount

For the true cut source T_K=sum_{e in partial_E K} sigma_{u_e}, physical pinning at strength beta_c corresponds to s=beta_c sqrt(Q_H(K)). The estimate does not bound Q_H(K), supply a bounded-field positive nonlinear gap, identify spin pinning with complete current-record conditioning, or upper-bound the full original pool scalar.

A genuine positive gap D(s)=sr-mhat(s) gives delta_R >= [3D(s)/s^3]^4. No scale-uniform positive gap is established here. The independent-spin sharpness family only concerns the broader finite-graph/nonnegative-source class. It is not a counterexample to the original cubic question.

The pure exponent/amplitude, full-mesh uniqueness, non-Gaussian field construction and full OS/Mobius closure remain unresolved by this batch.

## Verification and publication

The [unchanged checker](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/batch41_mixed_cavity_check.py) was replayed locally. Its full output is byte-identical to the previous local packet. The [compact result](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/check/batch41-mixed-cavity-check.json) records 1,536 exact Holder comparisons, 900 exact slice minors and 84 exact Hankel minors, plus the original-normalizer deleted cube and signed-source boundary. All finite-field numeric checks are diagnostics; no numerical evidence is promoted to a scaling theorem.

The only proof edit relative to the delivered candidate repairs the broken finite-set TeX subscript in MC19; publication-status prose is updated. The summary replaces the long numeric JSON, and the source ledger is condensed while retaining operative dependencies and the original/current reading distinction. No independent review is asserted.

Five new paths belong exclusively to this unit. Existing status and peer/shared files are preserved. Fresh GitHub write actions are used because ordinary Git still fails DNS resolution. Publication requires a non-forced expected-head main update and an immutable compare readback; returned commit identity is reported only after those succeed.
