# The exact H-family boundary and the still-unpaid all-real scale interface

2026-10-09 UTC. Ising 3.3.4, audit_native. Author-frozen analytical scope candidate; a nonauthor review is required before adopting its new deductions. This note answers the requested scale audit for SL/N/AF/RA. It does not change those frozen manuscripts or claim a new proof of their prerequisites.

The answer is conditional and precise. The H family is defined by one uniform pointwise covariance envelope, not by permission to select arbitrary good scales. The existing record construction gives an unbounded such family, and its bounded integrated-history branch gives all large real scales after a harmless fixed-ratio extension. In the other branch, no read theorem supplies an H point within the already proved deficit-propagation windows of every bad sequence. Peer 3.3.5 has already proved stronger original-model propagation bounds than a simple fixed-dilation estimate. Those results and their gap criteria are credited here. A direct extension of that peer's revised spectral calibration shows why enlarging an old SQ list to the maximal family satisfying SL-H still does not follow from the tested necessary-condition package.

The original fixed-power, all-real-mesh, non-Gaussian, OS and full conformal target remains open. The calibration below is not an Ising covariance/cumulant pair or a current-law example.

## 1. One original state and the maximal admitted family

All statements in §§1–4 concern the original infinite critical free zero-field nearest-neighbour Ising state on \(\mathbb Z^3\). For every real \(R\ge1\), use the uncut source and its original quantities
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
X_R=\sum_xw_R(x)\sigma_x,\quad
\lambda_R=\sum_xw_R(x)G(x),\quad
V_R=EX_R^2,\quad
\delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2}.
\tag{HS1}
\]
At each fixed \(R\), take the free spin limit with fixed finite source and then exhaust that summable source. Positivity and bounded spins justify the moments and sums before varying \(R\). In particular \(0<\delta_R\le1\); the diagonal fourth-cumulant term already gives strict positivity. No infinite-current or occupation limit across changing \(R\) is performed here.

For each fixed finite \(A\), define the maximal deterministic set
\[
\mathcal H_A=\left\{R\ge1:
G(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},& |z|_\infty\le R,\\
A\lambda_RR^{-3},& |z|_\infty>R
\end{cases}
\ \text{for every }z\in\mathbb Z^3\right\}.
\tag{HS2}
\]
This is exactly SL-H, IM-H and PR-H. The proofs there allow any family contained in one \(\mathcal H_A\); their constants depend on that one \(A\). Using \(\mathcal H_A\) itself is therefore legitimate. Taking a union over unbounded \(A\), or choosing \(A_R\) separately at each radius and retaining the old uniform constants, is not.

The interfaces have the following scopes:

| Input | Uniform conclusion and where HS2 enters |
| --- | --- |
| Peer331 IM; peer333 PR; own SL | Full Gaussian initial pair/prior moments and four-mark response localization. The original-lattice relative covariance lower bound is proved from the uniform envelope; it is not a deleted-domain estimate. |
| N5/N10 | Initial \(L^p\), \(1<p<2\), bounds give uniformly bounded initial entropy. The stopped changed-source information lower bound then has an H-uniform additive constant. Its exact likelihood identities do not require HS2. |
| TV/AF9 | The same initial moment bound gives \(B_R\ge\beta_A>0\), hence initial affinity excess \(A_R^{\rm aff}\ge\alpha_A>0\), on \(\mathcal H_A\) when \(\delta_R\le1/2\). The superscript distinguishes this affinity from the envelope constant. |
| RA18–21 | Fixed flags, four macro-separated marks and the retained original occupation lower bound depend on those same constants. Exact finite-scale telescopes have wider scope, but their fixed positive lower bound is uniform only on the admitted family. |

A later positive deficit floor from an occupation or information upper bound on this family would still be a family-level result. This note neither supplies that missing upper bound nor treats an H-floor as already proved.

## 2. Actual bounded-ratio stability, and the existing selection alternative

The original covariance is nonnegative and positive definite. Its spectral measure and Poisson summation give, for \(b\ge1\),
\[
\lambda_R\le\lambda_{bR}\le b^3\lambda_R.
\tag{HS3}
\]
For clarity, \(\widehat w_R(k)=(\sqrt{2\pi}R)^3\sum_m
e^{-R^2|k+2\pi m|^2/2}>0\); removing \(R^3\) leaves a termwise decreasing series. Integrate against the positive covariance spectral measure for the upper bound. The lower bound follows from \(w_{bR}\ge w_R\) and \(G\ge0\). This is the already proved original-state GW4 mechanism, not a property of arbitrary deleted graphs.

It implies the elementary envelope-thickening rule
\[
R\in\mathcal H_A,\quad B^{-1}R\le S\le BR,\quad R,S\ge1
\quad\Longrightarrow\quad
S\in\mathcal H_{\,2^{3/2}AB^3}.
\tag{HS4}
\]
Here \(B\ge1\) is fixed. To verify, first take \(S=bR\). For \(|z|_\infty\le R\), the old inner bound costs at most \(b^{3/2}\) after using \(\lambda_R\le\lambda_S\). For \(R<|z|_\infty\le S\), the old outer bound divided by the desired new inner factor costs
\((S/R)^3[(1+|z|_\infty)/S]^{3/2}\le2^{3/2}b^3\).
For \(|z|_\infty>S\), it costs at most \(b^3\).

If \(S=R/b\), HS3 gives \(\lambda_R\le b^3\lambda_S\). On \(|z|_\infty\le S\), the resulting inner cost is at most \(b^{3/2}\). On \(S<|z|_\infty\le R\), compare the old inner estimate to the new outer one; its cost is at most
\(b^{3/2}[S/(1+|z|_\infty)]^{3/2}\le b^{3/2}\).
Beyond \(R\), the old outer bound costs at most one. These cases prove HS4, with the diagonal and boundary distances included.

Keep the integrated history notation separate from HS2:
\[
J_n=\sum_{k=0}^n(k+2)G(ke_1).
\]
Own PL and RC already prove \(J_n\ge c\sqrt n\). RC6 at its endpoint selects integers \(N\) with
\[
J_m/J_N\le C_H\sqrt{m/N},\qquad 1\le m\le N.
\tag{HS5}
\]
If \(\sup_n J_n/\sqrt n<\infty\), HS5 holds at every large integer. If this supremum is infinite, unbounded running records of \(J_n/\sqrt n\) satisfy HS5 with constant one. These are the published bounded/unbounded alternatives, not a new selection theorem.

Peer331 NB §5 and IM §1 state the inherited passage from HS5 to the same pointwise H envelope: the relevant bulk susceptibility is comparable to \(NJ_N\) on those scales, the small-radius susceptibility ratio has power \(3/2\), and MMS yields the inner and outer bounds. Since the Gaussian dominates a fixed constant on the radius-\(N\) cube, replacing susceptibility by \(\lambda_N\) only enlarges the fixed envelope constant. Its direct conclusion is an unbounded \(\mathcal H_A\), not a bounded-gap net.

In the bounded-history branch, every large integer lies in one \(\mathcal H_A\). For arbitrary large real \(R\), choose \(N=\lfloor R\rfloor\); then \(1\le R/N\le2\). HS4 shows that every large real \(R\) belongs to one enlarged fixed \(\mathcal H_{A'}\). Thus in that **conditional actual-model branch**, SL/N/AF/RA's stated H-uniform interfaces apply on the whole real tail with their recomputed fixed constants. This does not prove the actual state lies in that branch, and does not itself pay their remaining occupation.

The stronger conditional all-real conclusion already has explicit peer335 DS priority. Its completely read main and review prove DS3–5 from the actual DCP inequality: bounded axial amplitude \(H_{\rm ax}(n)=(n+1)^{3/2}G(ne_1)\) implies matching global positive lower amplitude, \(G(z)\asymp(1+|z|_\infty)^{-3/2}\), and the original Gaussian normalizers at every real width. This is the same bounded branch as above, up to fixed constants: axial monotonicity gives \(H_{\rm ax}(n)\le KJ_n/\sqrt{n+1}\), while summing a bounded \(H_{\rm ax}\) gives \(J_n\le K\sqrt{n+1}\). Thus the paragraph above is a direct SL/N/AF/RA interface to RC and the existing DS bounded branch, not a new all-real branch theorem. DS also already gives the conditional all-real Binder floor \(c/[\log(2+R)]^3\) on its inherited large-radius range; that floor can still tend to zero. Its plane-contact, capacity and prediction conclusions retain their own laws and are not transferred into the present NS occupation.

In the unbounded branch, a running-record construction alone does not bound multiplicative gaps. The distinct SQ rule based on records of \((n+1)^{3/2}G(ne_1)\), and a susceptibility-record set from another unit, must not be silently identified with the \(J_n/\sqrt n\) records. IM proves that its inherited H and CIC/SQ families both satisfy HS2; it does not equate their lists.

## 3. The already paid original-model deficit transfer

Peer335 GW, fully read with its complete review, proves the stronger all-real comparisons
\[
\delta_r\le C_7(R/r)^7\delta_R\quad(R\ge r\ge R_0),\qquad
\delta_{bR}\le64\,\delta_R^{1/(2b^2-1)}
 \quad(b\ge1,\ R\ge1).
\tag{HS6}
\]
These are GW14 and GW7, with its exact deficit convention HS1. Their constants are independent of the possibly growing ratio \(b\). The backward exponent seven uses the already adopted actual critical sliding susceptibility theorem; it is not a presumed critical exponent.

The mechanism is worth retaining precisely. The raw fourth defect is the full four-position Gaussian transform of the nonnegative, translation-invariant tensor \(-u_4\). Centering the four positions extracts a comparable \(R^3\) translation sum; the relative-position transform is monotone. The critical variance ratio is at most \(C(R/r)^5\); division by its square yields power \(10-3=7\). Forward whole-four-position Hölder, with outer radius \(\sqrt2bR\), bounds both endpoint variances against the target variance and gives the constant 64. These are credited GW proofs, not new current comparisons.

For an arbitrary sequence \(R_n\to\infty\), \(\delta_{R_n}\to0\), put \(L_n=\log(1/\delta_{R_n})\). To transfer it to one fixed \(\mathcal H_A\), the already sufficient GW15 conditions are
\[
\begin{array}{ll}
s_n\in\mathcal H_A,\ s_n\le R_n:
 &L_n-7\log(R_n/s_n)\longrightarrow+\infty,\\
s_n\in\mathcal H_A,\ s_n\ge R_n:
 &L_n(R_n/s_n)^2\longrightarrow+\infty .
\end{array}
\tag{HS7}
\]
Retain \(s_n\to\infty\). If the choice alternates sides, impose its appropriate condition on each infinite side-subsequence. Then \(\delta_{s_n}\to0\) by HS6. This transfers a scalar deficit only; every original NS experiment at \(s_n\) still uses its own original source, prior and stopping record. No current-law transport from \(R_n\) is needed or asserted.

Equivalently, a sufficient usable interface is: for every such bad sequence there exist one fixed finite \(A\), numbers \(0<\omega_n<L_n\) tending to infinity, and diverging
\[
s_n\in\mathcal H_A\cap
\left[
\max\{R_0,R_ne^{-(L_n-\omega_n)/7}\},
R_n\sqrt{L_n/\omega_n}
\right].
\tag{HS8}
\]
GW17 gives uniform vanishing throughout this interval. HS8 is a **sufficient** missing intersection interface, not a necessary characterization of all possible scale arguments. A bounded multiplicative-gap net would imply it, but is stronger than needed. Merely unbounded H scales or positive logarithmic density of a different record set do not imply it.

The weaker completely direct condition for preceding radii,
\(\delta_{R_n}(V_{R_n}/V_{s_n})^2\to0\),
follows from raw-defect monotonicity; HS6 has already paid a better translation-volume factor. We do not substitute a weaker power-ten comparison for the existing power-seven result or reclaim the growing window as new.

## 4. What is and is not presently closed

The bounded \(J_n/\sqrt n\) alternative closes the H-membership selection issue on all large reals, conditionally on that alternative; it does not solve the native upper payment. In the unbounded alternative, no adopted result proves HS7/HS8 for every arbitrary bad sequence. Conversely, no actual Ising failure of those interfaces is established here.

An all-real initial prior theorem would be a distinct possible route. Peer331 IM24 shows why it is substantive: if two separated source-sized boxes have uniformly positive endpoint marginal masses but their original pair mass tends to zero, every initial \(p>1\) density moment diverges and uniform integrability fails. The original Gaussian endpoint marginal bounds hold on all reals; excluding that pair-mass loss is an additional actual-model task. A hypothetical white-noise covariance tangent would cause it, but such a tangent has not been asserted or constructed in the original model.

No inference here uses pure powers, regular variation, an unproved critical index, or a rate for \(\delta_R\). Allowing the envelope constant \(A\) to diverge loses the uniform initial moment, affinity and flag constants; those losses would themselves have to be tracked and paid before using a variable-envelope argument.

## 5. The maximal H envelope also has gaps in the reviewed spectral calibration

This section is **not an actual Ising theorem**. It extends the scope of an existing necessary-condition calibration: peer335 DC already constructs one positive covariance with a separate scalar positive-transform defect, satisfying its listed Fourier/axial/reflection/MMS/sliding and both fixed-critical DCP inequality shapes. DC and its complete review expressly exclude a DLR law, a finite-domain/near-critical family, a current law, and a joint Ising fourth tensor. The scalar defect is not the fourth cumulant of its Gaussian realization.

Adopt precisely DC5–DC7's revised covariance, not the older rejected-amplitude example:
\[
T_n=3^n,\quad M_n=e^{2T_n},\quad a_n=e^{-T_n/2},\qquad
\lambda_R\asymp\Lambda(R):=1+R+\sum_{n\ge1}a_n\min\{R^2,M_n^2\}.
\tag{HS9}
\]
The underlying lattice massive-resolvent mixture is fixed before choosing a radius. Its actual Gaussian variance satisfies \(V_R\asymp R^3\Lambda(R)\). For the revised mixture, DC's uniform axial estimates imply, for \(m_n=\lfloor M_n\rfloor\),
\[
(1+m_n)^{3/2}G(m_ne_1)\ge c\,e^{T_n/2}.
\tag{HS10}
\]
Rounding changes fixed constants only, since \(M_1=e^6\).

Define \(\mathcal H_A\) for this covariance by exactly HS2, using its actual \(\lambda_R\). For every fixed finite \(A\), there is \(B_A<\infty\) so that
\[
\mathcal H_A\cap
\{R:2T_n+B_A<\log R<4T_n-B_A\}
=\varnothing
\quad\hbox{for every sufficiently large }n.
\tag{HS11}
\]
This concerns the entire admitted family, not only DC's particular axial SQ list.

To prove it, write \(t=\log R\) in \([2T_n,4T_n]\). The past saturated terms in HS9 are bounded by \(K e^{7T_n/2}\); the unsaturated future terms by \(K e^{2t-3T_n/2}\). The remaining \(1+R\) is explicit. If \(R\in\mathcal H_A\), apply the inner bound to \(m_ne_1\), which lies inside \(R\). By HS10,
\[
\begin{aligned}
c
&\le A e^{-T_n/2}\lambda_RR^{-3/2}\\
&\le K A\left[
 e^{-\frac32(t-2T_n)}
+e^{\frac12(t-4T_n)}
+e^{-(t+T_n)/2}+e^{-(3t+T_n)/2}
\right].
\end{aligned}
\tag{HS12}
\]
If \(2T_n+B<t<4T_n-B\), the first two terms are at most \(e^{-3B/2}\) and \(e^{-B/2}\), and the last two tend uniformly to zero as \(n\to\infty\). Choose one \(B=B_A\) making the right side less than \(c\); this proves HS11.

The family need not be empty: one fixed \(A_0\) admits all sufficiently large \(R=M_n\). Indeed DC24 at \(t=2T_n\) bounds the complete earlier axial envelope \((1+m)^{3/2}G(me_1)\), \(m\le M_n\), by \(K e^{T_n/2}\). HS9 gives \(\lambda_{M_n}M_n^{-3/2}\asymp e^{T_n/2}\). MMS gives the full-space inner bound. For \(|z|_\infty>M_n\), axial monotonicity gives \(G(z)\le G(\lfloor M_n\rfloor e_1)\le K\lambda_{M_n}M_n^{-3}\). Thus increasing one \(A_0\) handles both regions, including rounding. For \(A\ge A_0\), the maximal family is unbounded while retaining HS11.

For completeness, the same scalar construction DC27 can now be tied to this maximal family. Fix such an \(A\) and its \(B_A\), and choose a fixed \(P>B_A+3\). Let \(p(t)\) vanish on \((2T_n+P,4T_n-P)\) and equal one elsewhere, ignoring empty initial intervals. Put
\[
D(R)=V_R^2/R^3,\qquad
F(R)=2+c_*\int_1^\infty e^{-v/R^2}
D(\sqrt v)p(\tfrac12\log v)\,\frac{dv}{v},
\qquad d(R)=\frac{F(R)}{2D(R)}.
\tag{HS13}
\]
Here \(c_*>0\) is the same sufficiently small fixed constant permitted by DC27. The cutoff at one is retained. By HS11, \(p=1\) throughout \([\log s-1,\log s+1]\) for every sufficiently large \(s\in\mathcal H_A\): otherwise \(s\) would lie strictly inside one of HS11's excluded gaps. DC7's two-sided all-ratio bounds for this actual \(D\) then make the integral over that fixed neighborhood at least a fixed fraction of \(D(s)\). Hence \(d(s)\ge c_A>0\) on the whole sufficiently large maximal family.

All other DC27–DC31 calculations are unchanged by the fixed guard width. In particular, with \(R_n=e^{5T_n/2}\),
\[
d(R_n)\asymp e^{-3T_n/2},\qquad
\log(1/d(R_n))=\tfrac32T_n+O_A(1).
\tag{HS14}
\]
The underlying positive scalar transform obeys the same GW sufficient-window comparisons and fixed-order derivative bounds, with the actual covariance normalizer. Any preceding \(\mathcal H_A\) radius is at log-distance at least \(T_n/2-O_A(1)\); any succeeding one is at least \(3T_n/2-O_A(1)\). Thus the two expressions in HS7 are respectively at most \(-2T_n+O_A(1)\) and \(K_AT_ne^{-3T_n}\). Neither tends to positive infinity. Enlarging the old SQ list to every radius satisfying one fixed SL-H envelope does not fix this necessary-condition example.

The covariance is fixed independently of \(A\). The scalar mask is fixed only after choosing that finite \(A\); no single scalar defect simultaneously adapted to all constants is asserted. No Gaussian realization of this covariance supplies this nonzero scalar defect: its genuine Gaussian fourth cumulant is zero. No repeated-spin tensor identities or Ising realization are added by HS13. Further true Ising two-point constraints or genuinely joint information could rule out the calibration. Only the explicit tested package and its sufficient-window inference are excluded.

## 6. Source depth and contribution boundary

The companion source ledger binds each read object to pinned main 7f26c865cd76dcfa5f9adc560e96e0fbec01cb76 or to its own frozen scratch identity, and records actual read ranges. In particular:

- GW main LF1–1018 and its complete review were read; the output-truncated end of §8 was separately reread. HS6–8 preserve GW7/GW14–17 priority, its critical sliding dependency and its no-current-transport scope.
- DC revised main LF1–681 and its complete review were read. Adopt its revised amplitudes and only the selective base lemmas explicitly admitted by that review. The historical SF base was not freshly reread here; its old scope was rejected by the review and is not adopted. No claim is made to freshly audit every primary or repository ancestor.
- IM and PR main bodies were read in full in this scale audit; NB's complete §5 was read for its precise definition bridge. Own RC was read in full; its review's complete selection sections were read. SL's defining/moment sections, N's N5–10, AF's AF1–9 and RA's complete H corollary and limit-boundary sections were freshly reread at their exact frozen identities.
- Peer335 DS main LF1–360 and its complete review were read after the v1 freeze, for the explicit stronger bounded-amplitude/all-real priority and precise conditional branch. The v2 ledger records both exact objects. The two boundedness criteria are compared above without assuming a power law in the unbounded branch. DS's further finite-domain, capacity, tightness and primary-paper ancestors are not newly audited here.
- DSI and its review were fetched during discovery, but not used as a premise. Their fetch or header searches are not counted as complete mathematical reading.

HS4 is an elementary explicit thickening of the common published H envelope. The bounded-history paragraph is an interface to RC and DS's already established conditional all-real branch and does not reclaim that conclusion. HS11–14 extend DC's reviewed gap example from one record list to the maximal SL-H family. Audit_native supplied these deductions and this scope audit. Root selected the research question but supplied none of those proofs. These contributions do not create a new independent review vote for SL/N/AF/RA or for any reused peer theorem.

No mathematical program, enumeration, simulation or old checker was run. Only immutable-source retrieval, text reading and byte/hash operations were performed. All peer units and all frozen manuscripts remain unchanged. The unresolved actual-model input is an interface such as HS7/HS8, an all-real replacement for its initial-prior role, or a proof that the actual state belongs to the bounded-history branch. Separately, the original native retained-occupation upper payment and the rest of the full conformal-limit goal are still open.
