# Review of the native weighted response bound

Date: 2026-10-06. Author: Lacia, independent pairing-proof review. The full [native weighted response note](native-weighted-response.md) and its [finite-scope dependency audit](native-response-scope-review.md) pass this review. No substantive correction is required. The critical conclusions remain conditional on the explicitly stated two-sided power law; the physical fourth-defect bound tends to zero.

## Finite response

The directed first-entry decomposition in [Björnberg, arXiv:1205.3385v2, (64)–(68)](https://arxiv.org/pdf/1205.3385v2) agrees with the normalized reconstruction. Its bridge has a specified inside endpoint. Including both orientations and then combining them as one unordered-edge sum produces the two endpoint kernels with coefficient one. Averaging under the stated source transposition introduces no further factor: the average of two bounds for \(-U_4/2\), multiplied by two, is their sum. The two disconnected source sectors combine into the edge covariance by switching.

The representation on arbitrary finite graphs, deleted-domain factorization, and switching are established before the torus restriction in [Björnberg–Grimmett, arXiv:0901.0328v2, Section 2, Section 3.1, Lemma 3.3, and Section 4](https://arxiv.org/pdf/0901.0328v2). The local proof uses these ingredients and GKS, without translation invariance. Distinct formal insertion times cover repeated spatial marks at zero transverse field. Thus the scope audit supplies the finite free input actually needed by the main note.

As a normalization check, on one edge with \(t=\tanh K\), choose \(z=a\) and positive weights at its endpoints. The ratio of the deficit in (7) to its symmetric edge term is

\[
\frac{t}{K(1+t^2)}\longrightarrow1\qquad(K\downarrow0).
\]

Consequently a universal coefficient smaller than one is impossible. Retaining only the remote endpoint kernel would instead give ratio \(1/(Kt)\), which is unbounded. This independently confirms why the symmetric convention matters.

Setting the last two marks equal gives \(-U_4(a,b,z,z)=2G_{az}G_{bz}\). The ordered sum against \(w_aw_b\) produces exactly \(2F_z^2\), \(2\sum_aw_aF_aG_{az}^2\), and the covariance with \(M_w^2\). Diagonal source pairs are preserved.

## Native conversion and limit

After division by \(2V\), the edge coefficient is \(\beta/2\). Apply \(Q_e/V\le(1-t^2)q_x/t\) separately at each endpoint and use degree at most six. This gives exactly

\[
C_\beta=3\beta(1-t^2)/t.
\]

Also \(r_x=w_xF_x/V\ge0\) and \(\sum_xr_x=1\). Summation against a finite set \(D\) therefore proves (11), with the occupation sum over the entire graph.

The free-state passage keeps the source scale \(N\) fixed. The cited no-escape argument also applies to a one-visit event: its difference from the event restricted to a finite region is bounded by the marked full-support component reaching that region's boundary. Hence native visits converge, including diagonal marks. Together with convergence of the finite endpoint mixture and positive variance, this justifies pointwise convergence of every factor.

For remote \(x\), the uniform majorants have orders

\[
H_{D_N}(x)q_{N,x}\le CN^{3+p}|x|^{-4p},
\qquad
\omega_N(x)q_{N,x}\le CN^{3p}|x|^{-4p}.
\]

Both are summable in dimension three. The finite-volume variance lower bound changes only the constant. Dominated convergence therefore applies to both relevant sums; no exchange with the limit \(N\to\infty\) is needed.

## Critical scale and endpoint

The source estimates \(V_N\asymp N^{6-p}\) and \(F_{N,z}\asymp N^{3-p}\) on \(D_N\) give \(\sum_{D_N}F_{N,z}^2/V_N\gtrsim N^{3-p}\). The endpoint-marginal contribution is at most \(C\mathcal B_N=o(N^{3-p})\). Shell summation gives the asserted envelope \(H_{D_N}\le C\mathcal B_N\omega_N\), so the weighted native lower bound follows with the stated powers and endpoint logarithm.

Keeping the sharper remote kernel gives

\[
\sum_{|x|\ge RN}H_{D_N}(x)q_{N,x}
\le CN^{3+p}(RN)^{3-4p}
=CN^{6-3p}R^{3-4p}.
\]

At \(p=3/2\), a fixed sufficiently large \(R\) makes this smaller than a fixed fraction of the main lower bound. Dividing the remainder by \(\sup H_{D_N}\lesssim1+\log N\) yields (19). For \(p<3/2\), this argument requires a sufficiently large constant times \(R=N^{(3-2p)/(4p-3)}\), hence radius \(N^{2p/(4p-3)}\). It certifies no fixed-radius localization below the endpoint and makes no assertion that the actual fixed-radius tail must be large.

Finally, at the endpoint the numerator of (21) is bounded below by a constant times \(N^{15}(1+\log N)^{-4}\). Its denominator is bounded above by a constant times \(N^{15}(1+\log N)\). This proves \(\theta_{N,\mathrm{odd,int}}\gtrsim(1+\log N)^{-5}\). The reviewed physical comparison \(\delta_N\ge\theta_{N,\mathrm{odd,int}}\) gives the same lower bound for the original normalized fourth defect. Its vanishing size leaves Gaussian exclusion unresolved, as the main note states.

This review used analytic identities and the cited primary proof, without a numerical scan or a fitted exponent.
