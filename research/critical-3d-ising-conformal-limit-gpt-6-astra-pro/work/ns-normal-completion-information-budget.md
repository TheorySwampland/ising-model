# A delta-paid entropy budget for unsuccessful original NS prefixes

Ising 3.3.1, P27. Author: p27_native. Complete addendum prepared after the first prefix-chain manuscript was frozen for independent review. It does not change that freeze. It gives a stronger bound for its explicitly retained unsuccessful-history remainder, using the actual ordinary variance loss. No upper bound for the successful predictable cost, positive amplitude, or O1–O5 is proved.

The first prefix-chain freeze is p27-native-prefix-chain.md, 26,198 bytes, Git blob 20a46f1520944cf769ff1b7f05be05c2660df841, SHA256 dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19. Its complete proof and this addendum require the designated independent review. Only its established original laws and exact entropy mixture identity are used below; the elementary new proof is supplied in full.

## 1. Unchanged laws and the actual variance ratio

Keep IH's original four-mark probability \(P_U=\pi(a,b)\pi(x,y)\), ordinary NS stopped-prefix kernel K^u, and the prefix time T immediately before the first target-separating query or at ordinary completion. Let E denote the former event. The conditional unconditioned changed-source prefix law has
\[
\frac{d\widehat K^u}{dK^u}=r_T/r_0,\qquad
k_u=\widehat K^u(E),\qquad
d\Gamma=(r_0/G_{xy})\,dP_U.
\tag{UF1}
\]
Its total four-source mass is \(c=3-2\delta\), and
\[
m=\int k_u\,d\Gamma=2-2\delta+l,\qquad
l=E_\mu[1-V_{H_\tau}(w)/V]\in[0,\delta].
\tag{UF2}
\]
All physical labels, feasible residual sources, target weights and the original V are unchanged. Assume \(0<\delta\le1/2\), so \(0\le l\le1/2\).

Let \(P_O=P_UK^u\) be the ordinary marked early-prefix law. It contains the terminal flag. Define the unsuccessful finite measure
\[
\mathfrak F(du,do)=\Gamma(du)\widehat K^u(do)\mathbf1_{E^c}.
\tag{UF3}
\]
On \(E^c\), the observed prefix is ordinary completion and its first residual source is empty. Thus \(r_T=g_{H_\tau}(x\triangle y)\). Multiplying the two densities in UF1 proves directly on this same prefix space
\[
\frac{d\mathfrak F}{dP_O}
=z(u,o):=\mathbf1_{E^c}\frac{g_{H_\tau}(x\triangle y)}{G_{xy}},
\qquad 0\le z\le1 .
\tag{UF4}
\]
The value on E is zero and requires no post-separation answer or future record.

For computing its mass only, restore the ordinary completed record under the original law P. Once x,y separate, later edge deletions cannot reconnect them, so \(g_{H_\tau}(x\triangle y)=0\) on E. Hence z is also the pushforward of the actual final covariance ratio on every ordinary record. The independent original target-pair average gives
\[
E_{P_O}z
=E_\mu\sum_{x,y}\frac{w_xw_yG_{xy}}V
                 \frac{g_{H_\tau}(x\triangle y)}{G_{xy}}
=E_\mu\frac{V_{H_\tau}(w)}V
=1-l .
\tag{UF5}
\]
All sums are nonnegative. Repeated x=y contributes its unchanged diagonal term; it is never in E. Formula UF5 also agrees with \(\Gamma(\mathcal U)-m=c-m=1-l\).

This is more than an abstract likelihood bound: the missing mass is exactly the ordinary source variance lost to the actual NS query deletions.

## 2. Domination, total variation and joint relative entropy

Let \(q=1-l>0\), and normalize
\[
F_*=\mathfrak F/q.
\]
From UF4–5 the difference \(P_O-\mathfrak F\) is a nonnegative measure of total mass l. If l>0 let
\(\Lambda=(P_O-\mathfrak F)/l\). Then
\[
\boxed{\quad P_O=(1-l)F_*+l\Lambda,\qquad
d_{\rm TV}(F_*,P_O)\le l\le\delta. \quad}
\tag{UF6}
\]
If l=0, set \(F_*=P_O\) and ignore Lambda. The convention is
\(d_{\rm TV}(P,Q)=\sup_A|P(A)-Q(A)|\).

Also \(dF_*/dP_O=z/q\le1/q\). Therefore the relative entropy is finite and
\[
\boxed{\quad
0\le D(F_*\Vert P_O)
\le\log\frac1{1-l}.
\quad}
\tag{UF7}
\]
For completeness its expression is
\(q^{-1}E_{P_O}[z\log z]-\log q\), with \(0\log0=0\).
The first term is nonpositive and integrable since \(|z\log z|\le1/e\).
No reverse entropy bound is asserted. In particular F_* assigns zero mass
to E, so \(D(P_O\Vert F_*)\) need not be finite.

These results use the whole joint original marks/prefix law. They are not inferred from total variation alone and do not require an H envelope.

## 3. The unsuccessful conditional-history remainder costs at most l

When \(1-k_u>0\), write
\[
F^u=\widehat K^u(\,\cdot\mid E^c).
\]
The mark marginal and conditional kernel of F_* are exactly
\[
F_{*,U}(du)=\frac{1-k_u}{q}\Gamma(du),\qquad
F_*(do\mid u)=F^u(do).
\]
Define the same nonnegative remainder retained in IH21/IH26:
\[
\mathcal R_R
=\int(1-k_u)D(F^u\Vert K^u)\,d\Gamma(u).
\tag{UF8}
\]
Zero coefficients are interpreted as zero, with arbitrary conditional kernels on those tuples.

The relative-entropy chain rule against the original reference \(P_UK^u\) gives
\[
D(F_*\Vert P_O)
=D(F_{*,U}\Vert P_U)+q^{-1}\mathcal R_R.
\tag{UF9}
\]
Both terms on the right are nonnegative. Since the left side is finite by UF7, there is no infinite-entropy subtraction. Consequently
\[
\boxed{\quad
0\le\mathcal R_R
\le(1-l)\log\frac1{1-l}
\le l\le\delta.
\quad}
\tag{UF10}
\]
The middle inequality is \(-q\log q\le1-q\) for \(0<q\le1\).

For every initial four-mark event B, the restricted remainder
\[
\mathcal R_R(B)
=\int_B(1-k_u)D(F^u\Vert K^u)\,d\Gamma(u)
\]
is nonnegative and at most \(\mathcal R_R\). Thus UF10 also pays it without conditioning the ordinary reference, renormalizing Gamma on B, or changing the original conditional NS kernel.

## 4. Consequence for the exact successful-prefix chain

Recall
\[
\mathcal C_R(B)
=E_P\mathbf1_{\{U\in B\}}\sum_{k<T}
          \frac{r_k}{G_{xy}}
          d_{\rm Ber}(\widehat p_k\Vert p_k),\qquad
\mathcal H_R(B)=\int_Bh_2(k_u)\,d\Gamma(u).
\]
Let \(\eta_B=Q_U(B)>0\), and
\(I_R(B)=E_{Q_U(\cdot\mid B)}D(Q^u\Vert K^u)\).
IH's exact disjoint-mixture identity now has the sharper paid remainder
\[
\boxed{
\mathcal C_R(B)+\mathcal H_R(B)
=m\eta_B I_R(B)+\mathcal R_R(B),
\qquad
0\le\mathcal R_R(B)\le\delta.
}
\tag{UF11}
\]
These are extended nonnegative identities; when the main quantities are finite,
\[
0\le\mathcal C_R(B)+\mathcal H_R(B)-m\eta_B I_R(B)
\le\delta .
\tag{UF12}
\]
For infinite main quantities the numerical difference in UF12 is not defined; UF11 remains the appropriate statement. IH's separate completion/GKS argument still gives
\(\mathcal C_R(B)\le m\eta_B I_R(B)\), and
\(\mathcal H_R(B)\le\Gamma(B)\log2\).

Thus the unsuccessful history remainder, previously bounded by a fixed binary-entropy allowance, is actually paid by the original ordinary deletion loss. On a small-deficit branch it vanishes. The remaining nonconstant cost is still the actual successful-prefix likelihood chain, equivalently C_R up to the explicit bounded initial success-conditioning term H_R.

This does **not** upper-bound C_R. IP's necessary logarithmic cost and the sufficient sublogarithmic criterion still require the exact H-envelope family; UF1–12 themselves hold at every fixed real critical Gaussian scale. Neither initial mark moment control nor this unsuccessful-sector payment supplies a positive original capture or a uniform fourth-deficit floor.

## 5. Limits and attribution

The probability laws and likelihood identities are those constructed in IH from the complete own IP, SE, KS, FB and HR sources at 3af9258c2ed93a138785e390683f4e04a6a35bc3. No additional manuscript, peer proof or external primary result is adopted here. Ordinary critical deletion monotonicity and the exact variance budget retain that source scope.

First fix the tuple and finite queried prefixes, pass genuine free outer boxes using KS, and construct the proper finite stopped original and changed critical laws. Then restore the nonnegative full Gaussian source sum at fixed real R. UF4 is a pointwise density on this actual countable prefix law; UF5 uses Tonelli and the actual ordinary final covariance. UF7–10 are proved directly on the resulting law, not by entropy continuity from finite boxes. No finite mean stopping time, scale-uniform source tilt or reversed order of limits is assumed.

The contributor derived UF3–12 after the first IH freeze and reported the candidate to root before writing this addendum. The basic likelihood and entropy identities are elementary and not claimed as new general information theory. The actual original-model contribution is the canceled unsuccessful joint density and its payment by l. Root and the designated reviewer will independently assess the full text; their later checks must not be described as preceding this derivation.

No canonical or peer file was edited, and no mathematical checker, numerical experiment or graph catalogue was run. All original O1–O5 remain open.
