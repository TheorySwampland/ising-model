# Gaussian translation center of the actual magnetic response current

**Unit Ising 3.3.9; batch 15; author: /root/survey_structure.**
Pinned source intake: `29b5113e6cea30791a528bbb1d042bc81406edce`.
CTR1–CTR16 passed designated nonauthor review and were accepted; see [review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/current-center-review.md). The original problem remains **OPEN**.

For the original complete Gaussian source, the actual response-root current admits an exact conditional translation law. Its complete Palm ghost-occurrence barycenter is a discrete Gaussian on a lattice coset after conditioning on the entire rooted current and relative occurrence geometry. Requiring **this barycenter** to lie in a fixed physical ball consequently retains a fixed fraction of any actual translation-invariant contact event, even when that event's probability tends to zero. This statement does not localize the individual source points or the component diameter, and it supplies no contact amplitude.

## 1. Original source and actual Palm augmentation

Use the original infinite critical free zero-field nearest-neighbor Ising state on \(\mathbb Z^3\). For every real \(N\ge1\) set
\[
 w_N(x)=e^{-|x|_2^2/(2N^2)},\quad M_N=\sum_xw_N(x)\sigma_x,
 \quad V_N=E M_N^2>0,\quad a=u/\sqrt{V_N},\quad b_x=aw_N(x),\quad u>0,
\]
\[
 L_N(u)=E e^{uM_N/\sqrt{V_N}},\qquad
 P_N(u)=\log L_N(u),\qquad
 M_1=uP_N'(u)=\sum_x b_xm_b(x)>0.
 \tag{CTR1}
\]
All fields are coefficients in the Gibbs exponent. The source is never truncated in a conclusion; \(N,u\) are fixed before the thermodynamic/source constructions.

Write \(G(S)=E\sigma_S\) and \(\mathbb P_0^S\) for the actual zero-field physical integer-current law with finite even boundary \(S\), including \(S=\varnothing\). Its unique fixed-source construction is the adopted CC §6.2. If \(x=(x_1,\ldots,x_j)\), let \(S(x)\) be the set of sites occurring an odd number of times. Repetitions are retained in the tuple and cancel only in \(S(x)\).

The CC38 factorial expansion gives the actual augmented vacuum law, represented by its total ghost count \(J=j\), a uniformly ordered list of the \(j\) occurrences, and the complete physical integer current \(\omega\):
\[
 \mathbb P^{\rm vac}(J=j,X=x,d\omega)
 =\frac{a^j}{j!L_N(u)}\prod_{i=1}^j w_N(x_i)\,
 G(S(x))\,\mathbb P_0^{S(x)}(d\omega),\qquad j\ge0\text{ even}.
 \tag{CTR2}
\]
For \(j=0\), this is the empty tuple and the zero-source current. Summing over ordered tuples groups exactly into \(\prod_z b_z^{k_z}/k_z!\); thus CTR2 is a representation of the actual ghost record, with no independent-source replacement.

Size-bias CTR2 by \(J\), mark one occurrence uniformly, and relabel the marked occurrence first while ordering the rest uniformly. The resulting probability law is
\[
 \widehat{\mathsf Q}_{N,u}(J=j,X=x,d\omega)
 =\frac{a^j}{(j-1)!L_N(u)M_1}\prod_{i=1}^j w_N(x_i)\,
 G(S(x))\,\mathbb P_0^{S(x)}(d\omega),\qquad j\ge2\text{ even}.
 \tag{CTR3}
\]
The series normalizes because \(E^{\rm vac}J=M_1\). Equivalently its numerator summed over \(j,x\) is \(uL_N'(u)=L_N(u)M_1\).

The distinguished root is \(r=X_1\). Delete this one marked occurrence from its ghost edge, leaving every physical count unchanged. The factorial identity \(k_r/k_r!=1/(k_r-1)!\) gives the OSR11–OSR13 marginal
\[
 (\omega,r)\sim\mathsf Q_{N,u}^{\rm resp}(d\omega,r)
 =\frac{b_rm_b(r)}{M_1}\,\mathbb R_b^{\{r\}}(d\omega).
 \tag{CTR4}
\]
Thus CTR3 is an **augmentation of the original response-root law**. The total \(J\) and barycenter below include the removed distinguished occurrence, or equivalently reattach it to the one-source current's residual ghost record. The residual count is \(J-1\), which is odd.

## 2. Exact conditional translation law

Set
\[
 R_i=X_i-r,\quad R_1=0,\quad
 \bar R=j^{-1}\sum_{i=1}^jR_i,\qquad
 C=j^{-1}\sum_{i=1}^jX_i=r+\bar R.
 \tag{CTR5}
\]
For a lattice translation \(z\), \(\tau_z\omega\) translates each physical edge and its entire integer count by \(z\). Let
\[
 \mathcal S=\sigma\bigl(J,(R_i)_{1\le i\le J},\tau_{-r}\omega\bigr)
 \tag{CTR6}
\]
be the complete rooted shape sigma-field. It retains all physical current counts, every repeated relative ghost occurrence, and the root at the origin. It forgets only the common integer translation. An event measurable in \(\mathcal S\) may depend on arbitrarily remote physical edges. It must not additionally refer to a fixed absolute window or the source weight at an absolute site.

Translation covariance of the actual fixed-source law gives
\(G(S(z+R))=G(S(R))\) and
\(\mathbb P_0^{S(z+R)}=(\tau_z)_*\mathbb P_0^{S(R)}\).
The Gaussian product is exactly
\[
 \prod_{i=1}^j w_N(z+R_i)
 =\exp\!\left[-\frac{j|z+\bar R|_2^2}{2N^2}\right]
  \exp\!\left[-\frac{\sum_i|R_i-\bar R|_2^2}{2N^2}\right].
 \tag{CTR7}
\]
After changing variables \((X,\omega)=(z+R,\tau_z\omega_0)\) in CTR3, every factor except the first exponential is independent of \(z\). Hence, almost surely,
\[
 \boxed{\quad
 \widehat{\mathsf Q}_{N,u}(C=z+\bar R\mid\mathcal S)
 =\frac{\exp[-J|z+\bar R|_2^2/(2N^2)]}
 {\Theta_{J,N}(\bar R)},\quad z\in\mathbb Z^3,\qquad
 \Theta_{m,N}(v)=\sum_{z\in\mathbb Z^3}e^{-m|z+v|_2^2/(2N^2)}.
 \quad} \tag{CTR8}
\]
For precision, the disintegration follows first against a fixed relative tuple and any bounded measurable function of \(\omega_0\), then against the generated sigma-field. The tuple/count indices are countable. There is no assumption that the coset is independent of the shape: \(\bar R+\mathbb Z^3\) can depend on it. Nor is \(C\) asserted to be a continuous Gaussian.

## 3. A uniform coset bound, including arbitrarily large counts

For \(j_0\in\{2,4\}\), every \(j\ge j_0\), every \(v\in\mathbb R^3\), and every \(N\ge1\), the coset law in CTR8 satisfies
\[
 \boxed{\qquad
 E_{j,N,v}\exp\!\left(\frac{j_0|C|_2^2}{4N^2}\right)<3.
 \qquad} \tag{CTR9}
\]
This includes \(N/\sqrt j\ll1\). To prove it, keep the coset fixed. Relative to the law with coefficient \(j_0\), increasing \(j\) multiplies its density by a decreasing function of \(|C|^2\). The covariance of an increasing function and a decreasing function of one real variable is nonpositive, as follows by using two independent copies. Therefore the left side is at most
\[
 \frac{\Theta_{j_0/2,N}(v)}{\Theta_{j_0,N}(v)}.
 \tag{CTR10}
\]
All sums converge absolutely. The three-dimensional theta function factors by coordinates. In one dimension, Fourier expansion of a periodized Gaussian gives
\[
 \theta_{m,N}(v)=N\sqrt{2\pi/m}\left[1+2\sum_{\ell\ge1}
 e^{-2\pi^2N^2\ell^2/m}\cos(2\pi\ell v)\right].
 \tag{CTR11}
\]
This identity follows by integrating the periodized Gaussian over one period: its \(\ell\)-th Fourier coefficient is its ordinary Gaussian Fourier transform at \(2\pi\ell\). Absolute convergence justifies summation.

For \(N\ge1\), the absolute correction when \(m\le2\) is at most
\(2/(e^{\pi^2}-1)<1/9000\), and when \(m\le4\) it is at most
\(2/(e^{\pi^2/2}-1)<3/200\), using \(\ell^2\ge\ell\).
Thus for either \(j_0\),
\[
 \frac{\Theta_{j_0/2,N}(v)}{\Theta_{j_0,N}(v)}
 \le\left[\sqrt2\,\frac{1+1/9000}{1-3/200}\right]^3<3.
 \tag{CTR12}
\]
The comparison with a fixed \(j_0\) is essential. Applying a continuum Gaussian tail at variance \(N^2/j\) uniformly in \(j\) would ignore the lattice coset's nearest point.

## 4. Relative localization of actual component contact

Let \(H\in\mathcal S\). If \(H\subseteq\{J\ge j_0\}\) for \(j_0\in\{2,4\}\), integrating CTR9 against \(1_H\) gives
\[
 E_{\widehat{\mathsf Q}_{N,u}}\!\left[1_H
 e^{j_0|C|_2^2/(4N^2)}\right]\le3\widehat{\mathsf Q}_{N,u}(H),
\]
\[
 \boxed{\quad
 \widehat{\mathsf Q}_{N,u}(H,|C|_2>RN)
 \le3e^{-j_0R^2/4}\widehat{\mathsf Q}_{N,u}(H),\qquad R\ge0.
 \quad} \tag{CTR13}
\]
There is no division by \(\widehat{\mathsf Q}(H)\), so the assertion also covers zero probability and arbitrarily rare events.

In particular, let \(C_r(\omega)\) be the root's complete positive physical support component, including all positive even counts, and put
\[
 A_r(\omega)=\partial\omega\triangle\{r\},\qquad
 H_{\rm con}=\{|A_r(\omega)\cap C_r(\omega)|\ge3\},\qquad
 q_N(u)=\mathsf Q_{N,u}^{\rm resp}(H_{\rm con}).
 \tag{CTR14}
\]
This is a rooted translation-invariant event. The odd set \(A_r\) is the parity of the actual residual ghost record \((X_2,\ldots,X_J)\). On \(H_{\rm con}\) that record has at least three occurrences, hence \(J\ge4\). The adopted CC39 finiteness theorem also identifies CTR14 with the OIA event having at least two such odd sites: its component count is odd almost surely. The stronger \(j_0=4\) form of CTR13 yields
\[
 \boxed{\quad
 q_{N,R}(u):=\widehat{\mathsf Q}_{N,u}(H_{\rm con},|C|_2\le RN),\qquad
 (1-3e^{-R^2})_+q_N(u)\le q_{N,R}(u)\le q_N(u).
 \quad} \tag{CTR15}
\]
Every original current, ghost field, source denominator and contact event is retained. The cutoff is applied only to the complete Palm occurrence barycenter. For each fixed \(R>\sqrt{\log3}\), positivity of a liminf of the contact probability on any common original scale/field sequence is equivalent to positivity of the localized one, with the explicit constants in CTR15.

Since the constants do not depend on \(u\), CTR15 integrates against every nonnegative deterministic field weight; in particular
\[
 (1-3e^{-R^2})_+\int_0^U q_N(u)\frac{du}{u}
 \le\int_0^U q_{N,R}(u)\frac{du}{u}
 \le\int_0^U q_N(u)\frac{du}{u}.
 \tag{CTR16}
\]
Tonelli permits these inequalities even as extended nonnegative integrals. The adopted OIA response bound makes the displayed integrals finite for each fixed \(N,U\).

## 5. Infinite-source and entire-current scope

The construction here is the fixed-source CC38 law, with its exact normalization. At fixed \(N,u\), \(\|b\|_1<\infty\). The unmarked factorial series has total absolute majorant \(e^{\|b\|_1}\); the marked series has majorant \(\|b\|_1e^{\|b\|_1}\). Its tails in total count and in occurrence sites outside an expanding box vanish. For a fixed count/site record, CC §6.2 supplies the unique actual finite-even-source current law on the entire countable edge set. Its finite-edge generating functions inherit exact translation covariance from the stationary original spin law. These facts justify the countable mixture, the marked version, and CTR7–CTR8 for the complete current.

This does not deduce a full-current total-variation limit from finite-edge convergence. Instead, the countable positive mixture defines the same full probability measure as the existing current construction, which is identified by its cylinder laws. Finite free-volume exhaustion is used to construct that measure at fixed source; translation invariance is used only afterwards. CTR8 is not an identity inside an arbitrary finite box, deletion remainder, or wired prefix.

## 6. Attribution, utility, and remaining gap

The current/ghost factorial mixture and full Campbell response-root construction are adopted from own [OSR](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-response.md), OSR11–OSR19 and §7, and [CC](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md), CC35–CC39. The contact and integrated radial-response interface is peer [3.3.2 OIA](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/odd-incidence-aggregation-and-radial-response.md). These are credited inputs; their old identities are not new claims.

The additional assertion is CTR8 and its relative contact localization CTR13–CTR16. This differs from peer [3.3.3 GHSC8–GHSC10](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md): that theorem controls the **four-defect-weighted endpoint law**, whereas CTR15 concerns the **actual magnetic response-root current** enriched only by its actual ghost record. GHSC already supplies stronger endpoint tails for its own different probability law; those tails are not reasserted here as new.

CTR15 permits restricting an actual contact event to configurations whose complete Palm occurrence barycenter lies in a fixed original physical region, with an explicit retained fraction of its probability. It gives no bound on \(\max_i|X_i-C|\), \(|r-C|\), the physical current diameter, or three-source attachment. In particular a bounded barycenter is compatible with arbitrarily separated points. No positive lower bound for \(q_N(u)\), no uniform real magnetic upper margin, and no non-Gaussian scaling amplitude follows. The full original conformal-limit problem remains open.

Direct reading for this draft: complete stored peer OIA and GHSC manuscripts; own OSR §§1–3 and §7, and CC §6 including all fixed-source/full-mixture passages, plus the directly relevant preceding contact statements. These are fresh reads of the named passages, not claims of a new complete primary audit of their ancestors. No simulation, enumeration, or mathematical checker was used.

## Author acceptance after the independent review

On 2026-10-12 UTC, the author fully read `/workspace/scratch/8adc72944d9b/response-review.md`, the designated nonauthor review by `/root/survey_scale`, frozen at SHA256 `1ebd8651edf96aac9ad53faa3471be0933721e5bc1538fff6f6530641dd8b0a3`. It gives **PASS for CTR1–CTR16** on the author core frozen at SHA256 `a623136a0ddc8ab31222eaa2b3ad7c2c21988689f1245315e2800d5c8574625c`. The author accepts its stated hypotheses, proof checks, attribution, and barycenter-only limitation. Three editorial corrections were completed and reread before that review freeze; no mathematical correction remains. The mathematical text of the 175-line reviewed core is retained unchanged. Publication only updates the opening status and this reception description. This author acceptance is not an additional independent review.
