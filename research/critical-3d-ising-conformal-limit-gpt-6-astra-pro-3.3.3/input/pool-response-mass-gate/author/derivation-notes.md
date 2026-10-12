# A uniform mass gate for the actual pool response: derivation record

Ising 3.3.3. Root new proof, first recorded after the clock reading 2026-10-12 02:25:20 UTC. This is a derivation record, not a frozen candidate, independent verdict or adopted theorem. MCE-v1 is root-authored and undergoing separate complete review. PPD-v1 is selected_spin_route-authored and has been received/read in full by root but has no independent verdict. The old frozen objects are unchanged. No MCE formula has been sent to the PPD author in this phase.

## 1. An elementary probability estimate

Let P be a probability measure and let Z,Y be nonnegative random variables such that

\[
 E Z^2\le K,\qquad E e^{Y/c}\le A,
 \qquad K<\infty,\quad c>0,\quad 1\le A<\infty.
 \tag{G1}
\]

Let j be a nonnegative, not necessarily normalized density. For q in (2,infinity], put

\[
 q'=q/(q-1),\quad r=2q/(q-2),\quad b=1-2/q=2/r,
 \quad J_q=\|j\|_{L^q(P)},
 \tag{G2}
\]

with q'=1 and r=2 at q=infinity. For L>=1 choose T=2cr log(eL). Then

\[
 E[jZY1_{\{Z>L\}}]
 \le J_q T\left[K^{1/q'}L^{-b}
       +\sqrt K A^{1/r}(eL)^{-2}\right].
 \tag{G3}
\]

To prove this, split at Y<=T. The low part is at most T J_q ||Z 1_{Z>L}||_(q'). Since q'<2, Z^(q')1_{Z>L}<=Z^2 L^(q'-2), and its q'-norm is at most K^(1/q') L^(1-2/q')=K^(1/q') L^(-b). On the high part use Holder with exponents q,2,r, whose reciprocals sum to one. The function y^r exp(-y/c) decreases for y>=cr. Here T>=2cr, so

\[
 E[Y^r1_{\{Y>T\}}]\le A T^r e^{-T/c}.
 \tag{G4}
\]

Its r-norm is at most A^(1/r)T(eL)^(-2). This proves G3 without independence, without conditioning j, and without normalizing j. It also yields finite E jZY by Holder and the same exponential moment. All norms refer to the original P.

For j<=B, q=infinity, c=8 and A=3, G3 reads

\[
 E[jZY1_{\{Z>L\}}]
 \le32B\log(eL)\left[\frac K L
             +\frac{\sqrt{3K}}{e^2L^2}\right].
 \tag{G5}
\]

## 2. Exact proposed application, with the current source status retained

On PPD's actual original probability, keep the same two original ordered source priors, the entire original integer-current history, its unchanged proper/ordinary rule, the actual complete-N physical kernel K_G, the original target normalizer V and the original channel profile. Define

\[
 Z=W_E/\lambda_R,\qquad
 Y=A_N/V,\qquad
 D_N=\frac{\mathcal T_N(w,w1_E)}{\lambda_R V W_E},
 \tag{G6}
\]

using the zero convention when W_E=0. PPD11–12 supplies 0<=D_N<=ZY. PPD19 supplies E Z^2<=2/p^2 using genuine queried padding and the old original fixed-source GM identity. MCE19–21 supplies E exp(Y/8)<=3 under the same original physical density. PPD and MCE remain separately review-pending at this derivation record; no review status is inherited from root's present calculation.

Consequently, with exactly PPD23/26's J_R and J_(R,L), the proposed bound is

\[
 0\le\mathcal J_R-\mathcal J_{R,L}
 \le32B\log(eL)
       \left[\frac{2}{p^2L}
             +\frac{\sqrt6}{p e^2L^2}\right]
 \longrightarrow0 \quad(L\to\infty).
 \tag{G7}
\]

The right side is independent of R and of the Gaussian intensity. It uses fixed p=tanh^2(beta_c)>0 and one uniform B. It neither changes j nor conditions the true padding on additional data. For a family of bounded Lq densities with fixed q>2, G3 gives the corresponding uniform gate error of order log(eL) L^(-1+2/q); that assertion concerns the response tail only. PPD's Gaussian-trial denominator and sine error were proved using j<=B; they do not automatically acquire the Lq extension.

If a separately proved positive lower bound J_R>=j0 holds on a scale family, choose one finite L>=1 making the explicit right side in G7 at most j0/2. The same L then gives J_(R,L)>=j0/2 on that entire family. Conversely a positive gated lower bound gives the ungated one by nonnegativity. Thus, in the fixed-B and fixed-p branch, a separate assumption of positive response on a bounded mass sector would be unnecessary once the ungated lower bound is genuinely paid. G7 does not itself pay that lower bound.

The same statement holds with liminf_R J_R>0: choose any smaller fixed positive j0 and apply the estimate on a tail of the scale family. The original all-positive-real scale is retained if it was the scale on which J_R's lower bound was actually established. No subsequence or fixed-power/conformal conclusion follows from a conditional positivity transfer.

## 3. Why a mere L2 density bound does not pay this gate from these inputs

This is an abstract sharpness example for G1, not an Ising counterexample. For n>=2 let P_n(A_n)=n^(-2). Put Z_n=n on A_n and zero outside; let Y_n=1; and let j_n=n on A_n and 1 outside. Then

\[
 E Z_n^2=1,\quad E e^{Y_n/8}=e^{1/8}<3,
 \quad \|j_n\|_2^2=2-n^{-2},\quad E j_n=1+n^{-1}-n^{-2},
 \tag{G8}
\]

but E[j_n Z_n Y_n]=1 and for every fixed L<n its entire value lies in {Z_n>L}. Every Lq norm with 1<=q<=2 is also bounded by sqrt2. Therefore these moment hypotheses alone cannot imply uniform response-tail decay for L2 or weaker density control. The total completed mass stays positive; vanishing total mass is not the cause. No realization of these abstract variables as actual Ising currents or a native completed density is asserted.

## 4. The same sources improve the unscaled actual-pool density cost

This is a separate use of MCE25–27, and does not divide an unscaled bound by the random pool mass. Keep MCE's X=C_N/V and d=E X, and PPD's exact unselected parity sigma-field H_par=sigma(barbeta,c,d). PPD5 gives the pointwise conditional bound

\[
 Z_E:=W_E^2/V\le p^{-2}\bar X,\qquad
 \bar X=E[X\mid\mathscr H_{\rm par}].
 \tag{G9}
\]

PPD12 gives 0<=T_N(w,v)/V^2<=Z_E Y for each actual record rule 0<=v<=w1_E. The variable Y=A_N/V is full-current measurable and need not be H_par measurable. MCE's conditional-average product theorem allows exactly this pair, by taking its second conditioning field to be the full original pre-color sigma-field. Hence, for 0<d<=1 and ell=log(e/d),

\[
 \kappa_R(v)\le p^{-2}D_1 B d\ell,
 \qquad D_1=32+768e^{-2},\qquad j\le B.
 \tag{G10}
\]

More generally, for any fixed q>1, q'=q/(q-1), and original density norm B_q=||j||_Lq(P),

\[
 \kappa_R(v)\le
 p^{-2}D_{q'}^{1/q'} B_q
 d^{1/q'}\ell^{2-1/q'},
 \quad
 D_s=(32s)^{2s-1}+3\,4^{-s}(32s)^{2s}e^{-2s}.
 \tag{G11}
\]

This is Holder on the original P after the pointwise conditional bound, not an assertion that j is parity-record measurable. No j is moved through a conditional expectation. The zero-d branch gives zero directly; if d>1 one retains the elementary finite exponential-moment bound rather than this logarithmic formula.

Combining with MPC's all-real-scale d_R<=C R^(-1/3), the eventual monotonicity of the entire function d^a log(e/d)^b gives

\[
 \kappa_R(v)\le C p^{-2}B_R R^{-1/3}\log R,
 \qquad
 \kappa_R(v)\le C_q p^{-2}B_q(R)
 R^{-1/(3q')}(\log R)^{2-1/q'}.
 \tag{G12}
\]

One must substitute into that whole function, not replace the logarithm alone by an upper bound from d_R<=C R^(-1/3). The bounded-density window B_R=o(R^(1/3)/log R) therefore suffices for disappearance of the original V^2-normalized mixed pool moment, with fixed p. Its nonnegative FCC four-component part has the same upper bounds through PPD14. This improves PPD's existing rate/density window; it does not first prove fixed-B disappearance, which is PPD's earlier contribution.

Neither G10 nor G12 controls the normalized actual response J_R: that quantity contains 1/W_E. The gate estimate G7 concerns its tail and is logically separate from unscaled moment decay. No step removes the outstanding positive weighted-response premise.

## 5. Contribution and next required work

G3–5, the application G7, and the exact conditional product application G9–12 are new root derivations made after root read all PPD296 LF, its46-LF ledger,25-LF request and11-LF author readback, independently verified its48 bound objects, and freshly read all SP278/P21 review239 and GM201/GM review114. Root has already authored/read MCE-v1. This work supplies no contribution to the older PPD or MCE proofs and no independent review vote for either. Source subsets and earlier reading histories will remain explicit in a prospective full candidate ledger. Root also subsequently read the complete unit3 bulk-observation-response444 LF and free-interior-response473 LF plus its README109 at fixed63a39; neither theorem is a premise here, and their inherited classical/ordered-comparison ancestry was not newly audited by this reading.

The immediate research problem is still actual positivity of J_R under the unchanged completed j; selected_spin_route is separately tracing the original LH/IRM source-target and conditional-future contracts. The original non-Gaussian conformal scaling-limit problem is OPEN. This note runs no mathematical program, simulation, symbolic computation or received helper. It is not yet a publication packet or a substitute for complete nonauthor review.
