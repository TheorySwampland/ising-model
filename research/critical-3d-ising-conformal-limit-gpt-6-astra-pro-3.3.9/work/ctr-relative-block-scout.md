# A paid relative-occurrence block for the actual response-current contact

**Scratch research candidate; author /root/survey_scale; 2026-10-12 UTC.**
This is a new analytical scout, not an accepted theorem or a repository change. It uses the original model and source throughout. No mathematical program, enumeration, or simulation was run. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Statement and precise scope

Use the original infinite critical free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\), with coupling \(\beta_c>0\). At every real \(N\ge1\), let
\[
 w_N(x)=e^{-|x|_2^2/(2N^2)},\qquad
 M_N=\sum_xw_N(x)\sigma_x,\qquad
 V_N=EM_N^2,\qquad a=u/\sqrt{V_N},\quad u>0,
\]
\[
 L_N(u)=E e^{uM_N/\sqrt{V_N}},\qquad
 M_1=u(\log L_N)'(u).
 \tag{CRB1}
\]
All sources in the probability law remain the full \(w_N\), at this original normalization.

Let \(\widehat{\mathsf Q}_{N,u}\) be the actual response-root law augmented by its complete ordered ghost-occurrence record, as in the accepted own CTR3. The distinguished root is \(X_1\); the even total \(J\ge2\) includes its reattached marked occurrence. Define
\[
 C=J^{-1}\sum_{i=1}^JX_i,\qquad
 \mathcal R=\max_{1\le i\le J}|X_i-C|_2.
\]
Let \(H_{\rm con}\) be the unchanged event that the distinguished root's complete positive physical-current component contains at least three sites of the residual odd ghost set. Write
\[
 q_N(u)=\widehat{\mathsf Q}_{N,u}(H_{\rm con}).
 \tag{CRB2}
\]
The event includes all positive even physical-edge counts; the residual ghost record retains all multiplicities. Contact implies \(J\ge4\).

Set
\[
 c_0=(\sinh\beta_c)^2e^{-16\beta_c-1}
                   (\pi/2)^{3/2}>0,\qquad
 \alpha=1-3e^{-4}>0.
 \tag{CRB3}
\]
The candidate conclusions, for every fixed \(U>0\), every \(0<u\le U\), and every real \(N\ge1\), are
\[
 \boxed{\quad
 q_N(u)\ge c_0e^{-U^2/2}\frac{u^2N^3}{V_N^2}.
 \quad}
 \tag{CRB4}
\]
For every \(R\ge2\),
\[
 \boxed{\quad
 \widehat{\mathsf Q}_{N,u}
       (H_{\rm con},\mathcal R>RN)
 \le \frac{6e^{U^2/2}}{\alpha}u^2
               e^{-(R-2)^2/4}.
 \quad}
 \tag{CRB5}
\]
Combining the two gives the relative event bound
\[
 \widehat{\mathsf Q}_{N,u}
       (H_{\rm con},\mathcal R>RN)
 \le q_N(u)\,
   \frac{6e^{U^2}V_N^2}{\alpha c_0N^3}
               e^{-(R-2)^2/4}.
 \tag{CRB6}
\]
The denominator in CRB6 has been paid by the explicit original-model construction CRB4. It is not an assumption that the contact probability or a scaling amplitude is bounded away from zero.

In particular, for any \(0<\delta<1\), define the deterministic, variance-free radius
\[
 R_{N,U,\delta}
 =2+2\sqrt{\log\!\left(
       1+\frac{6\cdot16^4e^{U^2}N^9}{\alpha c_0\delta}
                         \right)}.
 \tag{CRB7}
\]
Then
\[
 \boxed{\quad
 \widehat{\mathsf Q}_{N,u}
  (H_{\rm con},\mathcal R\le N R_{N,U,\delta})
 \ge(1-\delta)q_N(u)
 \qquad(0<u\le U).
 \quad}
 \tag{CRB8}
\]
For fixed \(U,\delta\), this is a relative occurrence block of radius \(N\,O(\sqrt{\log N})\) as \(N\to\infty\). Setting \(\delta=N^{-p}\), for any fixed \(p>0\) and \(N>1\), retains \(1-N^{-p}\) of the actual contact probability with the same order of radius. The harmless \(1+\) inside CRB7 avoids any additional numerical hypothesis on the logarithm.

CRB8 controls every ghost occurrence relative to \(C\), including the distinguished root. Every residual odd ghost site lies among those occurrences. It does not control the physical paths joining those sites or the diameter of the physical component. It does not give a fixed multiple of \(N\), a positive macroscopic contact amplitude, or a non-Gaussian scaling limit.

## 2. Adopted exact law and moment inputs

Write \(G(S)=E\sigma_S\), and let \(\mathbb P_0^S\) be the actual complete zero-field integer-current law with finite even physical boundary \(S\), including the empty boundary. The adopted CTR3 law is
\[
 \widehat{\mathsf Q}_{N,u}(J=j,X=x,d\omega)
 =\frac{a^j}{(j-1)!L_N(u)M_1}
     \prod_{i=1}^jw_N(x_i)\,
     G(S(x))\,\mathbb P_0^{S(x)}(d\omega),
 \qquad j\ge2\text{ even}.
 \tag{CRB9}
\]
Here \(S(x)\) is the parity set of the entire tuple, including its marked occurrence. In particular
\[
 L_N(u)M_1=uL_N'(u).
\]
The distinction between the marked law and the unmarked vacuum law supplies the factor \(1/(j-1)!\), and the full normalizer is retained.

The already proved repeated-label Wick domination, own OSG17, implies for every nonnegative summable source \(f\)
\[
 E M_f^{2m}\le(2m-1)!!(E M_f^2)^m.
 \tag{CRB10}
\]
Indeed contract its nonnegative coordinate inequality against \(\prod f(x_i)\); every pairing contracts to the same variance power. Since \(EM_N^2=V_N\), the positive even expansion then gives
\[
 u^2\le uL_N'(u)\le u^2e^{u^2/2}.
 \tag{CRB11}
\]
All scalar odd moments vanish in the prescribed zero-field state.

The peer 3.3.3 comparison GHSC6–GHSC7 gives, uniformly for all real \(N\ge1\),
\[
 V_{\sqrt2N}\le9V_N,\qquad
 W_{1,N}:=\sum_xw_N(x)\le16N^3.
 \tag{CRB12}
\]
For completeness, the first inequality follows from the exact convolution identity
\[
 \frac{(w_N*w_N)(x)}{W_{1,N}}
 =w_{\sqrt2N}(x)
  \frac{\sum_y e^{-|y-x/2|^2/N^2}}
       {\sum_y e^{-|y|^2/(2N^2)}}.
\]
The quotient is at least \(1/3\), by the one-dimensional periodized-Gaussian bounds in GHSC6. Thus \(w_{\sqrt2N}\le3p_N*w_N\), where \(p_N=w_N/W_{1,N}\). Positivity of the two-point kernel makes the variance norm coordinatewise monotone on nonnegative sources; its ordinary \(L^2\) triangle inequality and translation invariance give \(\|M_{p_N*w_N}\|_2\le\sqrt{V_N}\). No critical exponent or quartic-amplitude hypothesis occurs here.

## 3. An actual microscopic contact with a paid probability

Fix the coordinate vector \(e=e_1\). For each possible root \(r\), let
\[
 D_r=\{r-e,r,r+e\},\qquad S_r=\{r-e,r+e\}.
\]
Let \(E_r\) be the physical-current cylinder event that both internal edges of this path have odd counts, and all edges leaving \(D_r\) have zero counts. Its root component is exactly \(D_r\). In a sufficiently large finite free graph \(\Lambda\), the total number of edges touching \(D_r\) is \(16\): two internal path edges and fourteen edges leaving the three sites.

Use the physical-current partition convention
\[
 Z_\Lambda^\varnothing
 =\sum_{\partial n=\varnothing}\prod_{e\in E_\Lambda}
                 \frac{\beta_c^{n_e}}{n_e!}
 =2^{-|\Lambda|}\sum_{\sigma\in\{\pm1\}^{\Lambda}}
              e^{\beta_c\sum_{\{x,y\}\in E_\Lambda}\sigma_x\sigma_y}.
\]
Removing the three sites and their touching edges gives
\[
 Z_\Lambda^\varnothing
 \le e^{16\beta_c}Z_{\Lambda\setminus D_r}^\varnothing.
 \tag{CRB13}
\]
To see this without an artificial spin-count factor, first average the touching-edge exponential over the three independent uniform spins, with the outside spins fixed. It is pointwise at most \(e^{16\beta_c}\). The remaining normalized spin average is exactly \(Z_{\Lambda\setminus D_r}^\varnothing\).

On \(E_r\) the outside physical boundary is empty. The two odd-edge sums each equal \(\sinh\beta_c\); every cut-edge count is zero. Hence
\[
 G_\Lambda(S_r)\mathbb P_{\Lambda,0}^{S_r}(E_r)
 =(\sinh\beta_c)^2
   \frac{Z_{\Lambda\setminus D_r}^\varnothing}
        {Z_\Lambda^\varnothing}
 \ge(\sinh\beta_c)^2e^{-16\beta_c}=:k_\beta.
 \tag{CRB14}
\]
This is a statement about the actual physical current with boundary \(S_r\), not an independently planted current. The factor \(G_\Lambda(S_r)\) is the one in the exact source mixture. The adopted fixed-source construction passes this cylinder statement to the full infinite current, for each fixed \(r\).

Now retain in CRB9 just \(j=4\), with \(X_1=r\), and with the residual ordered triple a permutation of
\[
 (r,r-e,r+e).
\]
These three residual sites are distinct; there are exactly \(3!\) orderings. The root therefore occurs twice in the complete four-occurrence tuple. Its physical parity is \(S_r\), while the parity of the residual ghost record is precisely \(D_r\). On \(E_r\), all three residual odd sites belong to the root component, so the unchanged contact event occurs.

The six orderings cancel the \((j-1)!=3!\) in CRB9. Terms for different distinguished roots are disjoint events in the augmented law. Thus
\[
 q_N(u)\ge
 \frac{k_\beta a^4}{L_N(u)M_1}
 \sum_{r\in\mathbb Z^3}
    w_N(r)^2w_N(r-e)w_N(r+e).
 \tag{CRB15}
\]
The repeated root is legitimate actual ghost multiplicity and has not been removed from the factorial weight.

For the full Gaussian,
\[
 w_N(r)^2w_N(r-e)w_N(r+e)
 =e^{-1/N^2}e^{-2|r|_2^2/N^2}.
\]
The periodized-Gaussian identity at zero has nonnegative Fourier terms, so
\[
 \sum_r e^{-2|r|_2^2/N^2}
 \ge(\pi/2)^{3/2}N^3.
 \tag{CRB16}
\]
Using \(N\ge1\), \(a^4=u^4/V_N^2\), and the upper bound in CRB11 in CRB15 proves CRB4.

This lower bound comes entirely from a microscopic three-site component. It can tend to zero rapidly with \(N\). That limitation is essential when interpreting the subsequent relative-probability estimate.

## 4. A whole-record Gaussian exponential moment

Put \(\phi_N(x)=e^{|x|_2^2/(4N^2)}\), so \(w_N\phi_N=w_{\sqrt2N}\). If \(j=2m\), ordinary Hölder together with CRB10–CRB12 gives
\[
 \begin{split}
 \left|E[M_{\sqrt2N}M_N^{j-1}]\right|
 &\le (EM_{\sqrt2N}^{j})^{1/j}
             (EM_N^{j})^{(j-1)/j}\\
 &\le (j-1)!!\sqrt{V_{\sqrt2N}}\,
                  V_N^{(j-1)/2}\\
 &\le3(j-1)!!\,V_N^{j/2}.
 \end{split}
 \tag{CRB17}
\]
The mixed moment is itself nonnegative by expansion and the zero-field spin-product sign.

Summing CRB9 over the physical current and all tuples, and then summing \(\phi_N\) over the \(j\) occurrence slots, yields the exact identity
\[
 \begin{split}
 &E_{\widehat{\mathsf Q}_{N,u}}
       \left[1_{\{J\ge4\}}\sum_{i=1}^J\phi_N(X_i)\right]\\
 &\quad=
 \frac1{L_N(u)M_1}
 \sum_{\substack{j\ge4\\j\ {\rm even}}}
   \frac{j a^j}{(j-1)!}
                 E[M_{\sqrt2N}M_N^{j-1}].
 \end{split}
 \tag{CRB18}
\]
There is one factor \(j\) from the sum over slots, in addition to the marking already contained in \(1/(j-1)!\). Although the complete current and root are distinguished, the marginal tuple density after summing the current is symmetric, which is exactly what is needed here.

Since \((2m-1)!!=(2m)!/(2^m m!)\), CRB17 and the lower side of CRB11 give
\[
 \begin{split}
 E_{\widehat{\mathsf Q}_{N,u}}
       \left[1_{\{J\ge4\}}\sum_{i=1}^J\phi_N(X_i)\right]
 &\le\frac3{u^2}\sum_{m\ge2}
             \frac{(2m)^2u^{2m}}{2^m m!}\\
 &=3\left[u^2e^{u^2/2}
                     +2(e^{u^2/2}-1)\right]\\
 &\le6e^{U^2/2}u^2,\qquad 0<u\le U.
 \end{split}
 \tag{CRB19}
\]
For the last line use \(e^y-1\le ye^y\), \(y=u^2/2\). The cancellation of the \(j=2\) term is indispensable for the bound to have the correct \(u^2\) order uniformly down to \(u=0\).

In particular,
\[
 \widehat{\mathsf Q}_{N,u}
   \left(J\ge4,\max_i|X_i|_2>sN\right)
 \le6e^{U^2/2}u^2e^{-s^2/4},
 \qquad s\ge0.
 \tag{CRB20}
\]
This is an extra whole-record estimate, not a consequence of a barycenter tail alone.

## 5. Apply the exact center law to the relative-tail subevent

Let
\[
 B_R=H_{\rm con}\cap\{\mathcal R>RN\}.
\]
This event depends only on the complete rooted physical current and relative occurrence geometry. Hence it is measurable in the shape sigma-field of CTR6. Also \(B_R\subseteq\{J\ge4\}\). The accepted CTR13 bound, applied to \(B_R\) itself at center radius \(2N\), gives
\[
 \widehat{\mathsf Q}_{N,u}(B_R,|C|_2\le2N)
 \ge\alpha\widehat{\mathsf Q}_{N,u}(B_R).
 \tag{CRB21}
\]
For \(R\ge2\), the event on the left implies that some occurrence satisfies \(|X_i|_2>(R-2)N\). Applying CRB20 proves CRB5. This step uses no presumed independence of center and shape, no control of an individual endpoint by its barycenter, and no conditional division by a rare contact probability.

CRB4 then proves CRB6. Finally, \(|M_N|\le W_{1,N}\) implies
\[
 V_N\le W_{1,N}^2,\qquad
 \frac{V_N^2}{N^3}\le16^4N^9.
 \tag{CRB22}
\]
Substituting CRB7 in CRB6 bounds the fraction lost by
\[
 \frac{K_UN^9}{1+K_UN^9/\delta}<\delta,
 \qquad K_U=\frac{6\cdot16^4e^{U^2}}{\alpha c_0},
\]
which proves CRB8.

The same radius is uniform for every \(u\in(0,U]\). Consequently CRB8 integrates against any nonnegative deterministic field weight, including \(du/u\), retaining at least \(1-\delta\) of the integrated original contact. This follows by Tonelli; the existing OIA interface supplies finiteness for the original finite upper-field endpoint.

## 6. Limits, attribution, and possible next use

Every count and tuple sum above has nonnegative terms. At fixed \(N,u\), the source is summable. The actual full-current mixture and its marked version are precisely the already constructed own CC/OSR/CTR measures. The local lower event first passes through the fixed-source finite-edge cylinder laws; its constraints involve only sixteen physical edges. Increasing finite unions of allowed odd counts, followed by monotone convergence, also suffice if cylinder convergence is formulated initially for finitely many exact counts. There is no growing-source thermodynamic interchange.

Credited inputs:

- Own [OSG17](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-gas.md), including its repeated-label proof, supplies the Wick bound.
- Peer [3.3.3 GHSC6–GHSC7](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md) supplies the Gaussian variance-widening and lattice sum bounds. Its four-defect-weighted source law is a different law; no tail theorem for that law is transferred to the current law without proof.
- Own [CC §6](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md) and [OSR11–OSR19](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-response.md) are the original factorial mixture and response law.
- Accepted own batch-15 manuscript, work/current-center.md, CTR3, CTR6, CTR13 and CTR14, supplies the exact Palm law, shape sigma-field, and relative center tail. Its reviewed mathematical core has SHA256 a623136a0ddc8ab31222eaa2b3ad7c2c21988689f1245315e2800d5c8574625c.

Direct fresh reading for this scout: OSG17 and its complete adjacent proof, the complete accepted CTR manuscript, and the complete stored pinned GHSC manuscript. The exact CC/OSR passages were fully read during the preceding designated CTR review. There is no new claim of reauditing all ancestors.

The new proposed input is the paid microscopic contact lower bound, the marked whole-record moment estimate, and their relative-tail combination for the same actual contact event. It converts an unknown-amplitude conditional truncation into an explicit, slowly enlarged occurrence block on the original model. The cutoff remains an event restriction; it does not replace the Gaussian field or the physical current by a truncated-source model.

The unresolved stronger step is a fixed-\(RN\) relative block retaining a uniform fraction, or an additional critical-current estimate that lowers the \(V_N^2/N^3\) cost in CRB6 sufficiently. The present microscopic construction cannot establish that step. No bound on physical component diameter, multi-arm attachment probability, scale-uniform positive contact, or conformal covariance is supplied.
