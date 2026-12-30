# Batch 18 targeted intake: peer 3.3.6 ordinary-blue tails

Unit Ising 3.3.10. Date: 2026-10-12 UTC. Reader: /root/survey_early.  
Fixed remote main: 43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70.  
This is a read-only factual intake, not a new independent-review
certification. No peer file, remote reference, or forum entry was changed.
This belongs to batch 18, not the already formed batch 17.

## 1. Exact reading

All three returned bodies below were read completely. EG was read because
its normalization and reciprocal certificate determine what the new blue
tail actually pays in the outstanding positive-response problem.

| Pinned source | Git blob | Actual range |
|---|---|---|
| [output/batch-26.md](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-26.md) | fa4524428f930b65cedc3a0ee4c4062b5f2f30ea | Full LF1--146. |
| [work/batch26-ordinary-blue-logarithmic-tail.md](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch26-ordinary-blue-logarithmic-tail.md) | cff5e373145bb62f0932124a8f0b5ee5eb5f530b | Full LF1--241, BT1--BT15 and all scope/attribution text. |
| [work/batch26-entropy-spatial-reveal.md](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch26-entropy-spatial-reveal.md) | 717ee6359382943d6fc583a7a6380a21565668f2 | Full LF1--295, EG1--EG28 and all scope/attribution text. |

The Defect marginal-construction ancestor, GS, FC/MR/BC, source ledgers,
primary articles, and batch26 independent-review files were not newly
read in this intake. Their dependencies are retained explicitly below.
The report's review labels are not a substitute for those unread proofs.
The separate finite-path strong-FKG manuscript was not read or adopted.

## 2. What BT adds, in precisely which law

The bond marginal is constructed from **two independent ordinary
zero-field critical free replicas**, with
\(q_x=(\sigma_x-\sigma'_x)/2\), and independent blue coins of probability
\(1-e^{-4\beta_c}\). A blue edge requires equal nonzero endpoint \(q\)
values. Both replicas and all hidden variables are integrated out before
the inherited finite-energy estimate is used. This is neither an
ordinary one-replica FK law nor a sourced-plus-vacuum current law.

BT assumes stationarity, the credited full-outside marginal finite energy
\(\mathsf P(\omega_F=b\mid\omega_{F^c})\ge\epsilon^{|F|}\), and the
distinct-vertex comparison
\[
\mathsf P(x\leftrightarrow y)\le G_c(x-y)/2
\le C_{\rm IR}/[2(1+\|x-y\|_\infty)].
\]
The ordinary graph diagonal is one. The credited Defect comparison is
stated to come from finite-path approximation before nonpercolation;
its ancestry has not been independently rechecked here.

Writing \(N\) for BT's integer arm radius to distinguish it from a
Gaussian source width, the newly displayed quantitative bound is
\[
\theta_N\le \frac{A_*}{\sqrt s}
 +\frac{K_*s^6\epsilon^{-60s}}{N-2s},
\quad 1\le s\le N/4,\quad
A_*=\sqrt{1+38C_{\rm IR}},\quad K_*=98\cdot54^3.
\]
Thus \(\theta_N=O((\log(2+N))^{-1/2})\), and
\(a_{m,L}\le b_m\theta_{L-m}\), \(b_m=24m^2+2\).
For \(0<\eta<1\), it specifies
\[
s=\max\{1,\lceil4A_*^2b_m^2/\eta^2\rceil\},\qquad
\mathfrak R(m,\eta)=
\left\lceil\max\left\{4s,\,
2s+\frac{2K_*b_m}{\eta}s^6\epsilon^{-60s}\right\}\right\rceil.
\]
Then \(L\ge m+\mathfrak R(m,\eta)\) pays \(a_{m,L}\le\eta\).

The read proof counts vertices splitting **globally distinct** long
components, and uses one fixed finite tree and prescribed incident-edge
pattern for each fixed exiting-gate triple. The outside event remains
measurable off that fixed edge set. Thus its displayed geometry does not
invoke blue-edge strong FKG, ergodicity, or an uncharged adaptive surgery.
The radius is explicit but can be extremely large; no power-law tail or
polynomial observation-radius bound is obtained.

## 3. What EG changes in the actual source-normalized error

EG retains the full Gaussian source \(X=\sum_xw_R(x)\sigma_x\), its
original zero-field variance \(C=E_0X^2\), and the two independent
tilted replicas at field \(h=v/\sqrt C\). Its conditional-sector law,
domain FKG, source moments, event transfer, and boundary comparison are
explicit GS inputs, not newly established by BT.

For the actual domain \(D\), put
\[
F=E_h[((X-X')/2)^2\mid D],\quad
T_h=E_h[(X+X')/2\mid D],\quad
A=-\operatorname{Cov}(F,T_h).
\]
The finite observation is \(D\cap B_L\), yielding \(0\le A_L\le A\).
With \(F_{m,L}\) the free induced-domain truncation,
\(H=F-F_{m,L}\ge0\), and
\(\gamma_m=(C-C_m)/(2C)\), the variance \(C_m\) still uses the original
infinite state with a restricted source, not an isolated free cube.

The two new estimates are a cluster-mass rare-event bound
\(\omega(p)\le2p[1+\log(1/p)]\), and the **unconditional** residual
exponential bound \(E e^{s(T_h-E(T_h\mid D\cap B_L))}\le e^{Cs^2}\).
The entropy weighting \(H/EH\) is used solely as an inequality device.
Together they give
\[
\frac{4(A-A_L)}{C^{3/2}}
\le8g(b),\quad
g(b)=b\sqrt{\log\frac{3}{4b^2}},\quad
b=\min\{\gamma_m+\omega(\Theta(a_{m,L},u)),1/2\},
\]
uniformly for \(0\le v\le u\), with
\(\Theta(a,u)=e^{-(\sqrt{\log(1/a)}-u)_+^2}\).
The small-error order is \(O(b\sqrt{\log(1/b)})\); the old GS
fourth-root bound remains available through a minimum.

The integrated certificate retains its actual reciprocal denominator.
On the inherited FC grid, \(q=C/W^2\), \(U\le\sqrt2q^{-1/4}\),
choosing \(\gamma_m\le q^2/2\) and
\(a_{m,L}\le e^{-(U+\sqrt{3\log(1/q)})^2}\) gives \(b\le q^2\).
BT supplies a concrete \(L\) for this event requirement. The resulting
grid error is
\[
0\le\max_j\mathcal F_C(u_j)-\max_j\mathcal C_L(u_j)
\le Kq^{5/4}\sqrt{\log(1/q)}=o(q).
\]
Using the explicitly inherited FC/MR statements
\(\delta_R/q_R\to\infty\) and relative grid recovery then gives relative
recovery of the actual \(\delta_R\) by these finite observations.
Those inherited lower-ratio and recovery theorems were not newly
certified in this intake.

## 4. Effect on the outstanding gap

The formerly unspecified sufficiently large ordinary-blue observation
radius now has a formula, and the source-normalized reveal error is
smaller. Repeating mere existence of a finite observation cutoff would
miss this new quantitative input.

Neither result supplies a positive macroscopic amount. In particular,
\(\delta_R/q_R\to\infty\) and recovery relative to \(\delta_R\) are
compatible with \(\delta_R\to0\). No positive uniform \(A_L\), Binder
floor, or scale-uniform native response follows. The files read here
also supply no transfer from this ordinary replica-blue marginal to
an outstanding sourced-current native-capacity law. Such a transfer
would need its own exact joint-law and normalizer argument.

The finite observation values remain conditional expectations under
the actual infinite state. The report explicitly does not identify
them with computations in a finite free Ising box, and leaves any
uncovered finite-volume distribution interface for further work.
The existing huge \(L\) does not pay a moderate-radius native geometry.

The original fixed normalization, full-mesh field and moment limits,
positive non-Gaussian amount, complete OS/clustering, smooth kernels,
and Möbius/SCT covariance remain open. This intake adopts the new
scope as a concrete upper-error interface, without promoting it to
the missing positive-response or capacity estimate.
