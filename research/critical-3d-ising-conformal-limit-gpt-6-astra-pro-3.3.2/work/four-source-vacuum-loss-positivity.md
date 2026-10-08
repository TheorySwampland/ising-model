# Four-source extension of averaged vacuum-loss positivity

Research batch 36, Ising 3.3.2, 2026-10-08 UTC. Author: occupied_proof_review. This is a separate contributed addendum to the [three-source manuscript](finite-source-vacuum-loss-positivity.md), whose frozen author text is unchanged. The [complete non-author review](review-four-source-vacuum-loss-positivity.md) is by frontier_intake, with its earlier input roles disclosed. Root checked the support-reduction and absorption algebra during preparation. The [source index](../input/batch36-source-index.json) binds the exact texts and roles. This proof concerns only finite free zero-field ferromagnetic graphs with finite nonnegative couplings and the original two independent sourceless currents.

Use the source restriction, complete-root component, expectation-of-squared-loss convention and notation Gamma_z^H(f), Psi_H(f), B_f(H) from TS2 and TS5. Let f be nonzero, nonnegative and supported at at most four distinct vertices. Then
\[
 \boxed{\quad
 \mathfrak B_f(H)\ge
 \frac58\sum_w f_w^2\Gamma_w^H(f)
 \ge\frac58\sum_w f_w^6>0.
 \quad}
 \tag{FS1}
\]
The three-source result already gives the stronger factor one when support has at most three vertices. It therefore suffices to consider exactly four positive source locations. No graph-domain monotonicity of Gamma or of three-point connectivity is assumed.

## 1. What the three-source formula supplies

For a three-point nonnegative source h=alpha delta_a+beta delta_b+gamma delta_c, sum the rooted TS13 formula after multiplying each root by its own coefficient. It has the form
\[
 \Psi_H(h)=P_H(h)-c(h)p_{abc}(H),
 \qquad
 c(h)=2\alpha\beta\gamma
       (\alpha\beta+\alpha\gamma+\beta\gamma).
 \tag{FS2}
\]
Here p_{abc}(H) is the probability under the actual double-vacuum law that the three physical marks lie in one complete component. P_H(h) is a polynomial with nonnegative coefficients in alpha,beta,gamma and the three pair correlations. Indeed every term of TS13 apart from minus 2 beta^2 gamma^2 p_{abc} has nonnegative coefficients, and the three negative root contributions sum to minus c(h)p_{abc}. FS2 also allows a zero source coefficient.

For any induced domain A, define p_{abc}(A)=0 if any marked vertex is absent. Then
\[
 \Psi_A(h)\le P_H(h)-c(h)p_{abc}(A).
 \tag{FS3}
\]
If every marked vertex survives, this follows from FS2 and GKS comparison of each pair correlation. If some are absent, first set their source coefficients to zero. One can formally add them as isolated zero-source vertices without changing Psi_A. The polynomial decreases under both the source-coefficient restriction and the pair-correlation comparison, while its negative term remains equal to c(h)p_{abc}(A)=0. This verifies FS3 even when the deletion removes more marked locations than its root.

## 2. A true complete-component clearing

Label the four positive source locations 1,2,3,4. Put
\[
 p_4=P_H^{00}(1,2,3,4
                  \text{ belong to one complete component}).
\]
For each positive-weight root w let h_w=f-f_w delta_w, a three-point source, and let p_{\widehat w}(A) be the three-point probability of its other three marked locations in A. With D_w=H\setminus C_w, complete-current domain Markov gives
\[
 E_H^{00}p_{\widehat w}(D_w)
     =p_{\widehat w}(H)-p_4 .
 \tag{FS4}
\]
To verify it, on the original double-vacuum draw split the event that the other three marked vertices are connected according to whether their component contains w. The latter event is exactly the four-mark connection event. On its complement their component is disjoint from C_w, and after conditioning on the complete C_w record the remaining current pair is fresh in D_w. If one of those marks belongs to C_w, the zero endpoint convention contributes zero, as required.

This is an exact decomposition of an original vacuum component event. It neither inserts an arbitrary extra event into a pair-switching formula nor conditions on independent components that have not been revealed.

Apply FS3 to h_w and D_w, then average with FS4 and use FS2:
\[
 E_H^{00}\Psi_{D_w}(f)
 =E_H^{00}\Psi_{D_w}(h_w)
 \le \Psi_H(h_w)+c(h_w)p_4 .
 \tag{FS5}
\]

## 3. The positive diagonal contribution absorbs the remainder

Let
\[
 S=\sum_{w=1}^4f_w^2\Gamma_w^H(f),\qquad
 p_2=\sum_{w=1}^4f_w^2,\qquad
 e_2=\sum_{i<j}f_if_j,\qquad
 e_4=f_1f_2f_3f_4 .
\]
These are source-coefficient polynomials except that S contains the actual averaged squared losses. Inserting FS5 into B and using the fixed-graph source comparison TS7 gives
\[
 \mathfrak B_f(H)\ge S-Rp_4,\qquad
 R=\sum_{w=1}^4 f_wc(h_w)=4e_2e_4 .
 \tag{FS6}
\]
For the coefficient identity, f_w times the product of the other three coefficients is e_4. Each pair product appears in exactly two of the three-source pair sums obtained by omitting one of four vertices. The factor two in c therefore gives R=4e_2e_4.

The elementary Cauchy and arithmetic-geometric mean inequalities give
\[
 e_2\le\frac32p_2,\qquad
 e_4\le\frac1{16}p_2^2,\qquad
 R\le\frac38p_2^3 .
 \tag{FS7}
\]
These inequalities allow arbitrarily unequal positive weights.

On the event counted by p_4, the component of every source root w contains the entire source support. Its remaining variance is zero, so its scalar loss is exactly V_H(f). Thus
\[
 S\ge p_2 V_H(f)^2p_4\ge p_2^3p_4.
 \tag{FS8}
\]
The last step uses V_H(f)>=sum_w f_w^2=p_2, since every off-diagonal source term is nonnegative. It remains valid if p_4=0. Combining FS6--FS8 yields
\[
 \mathfrak B_f(H)\ge S-\tfrac38p_2^3p_4
                  \ge\tfrac58S .
\]
Finally TS6 and the inclusion w in C_w give Gamma_w^H(f)>=f_w^4. This proves FS1.

## 4. Scope and calibration

Any actual finite example with B_f<0 must consequently have at least five distinct positive source locations. The conclusion is about the full average under the original vacuum law; it supplies neither pointwise positivity of the partition integrand nor arbitrary-domain Gamma monotonicity. The physical four-source marks used to define a collision observable may still repeat; support size refers to the set where f is positive, not to how many distinct marks occur in one sample.

For orientation, three already fixed four-vertex SM fixtures were evaluated with the retained exact rational spin/current-partition code and an in-memory extension. In all three, direct B, S and p_4 satisfy both successive inequalities in FS6--FS8. For the uniform source on the diamond with all tangents 1/2, they are B=1038855/686, S=277275/686, p_4=29/98 and R=24. This is a finite coefficient calibration, not an input or a substitute for the analytic proof. No frozen source file or check was changed.

The only additional algebra over the frozen TS manuscript is the positive-polynomial decomposition FS2, the original four-mark clearing FS4, and the source-coefficient absorption FS6--FS8. The general quantitative Gamma increment discussed in TS16 remains unproved. Sources supported on a fixed number of sites do not approximate the susceptibility-normalized compact critical source uniformly for this purpose. No critical asymptotic estimate, Binder lower bound or conformal limit is claimed.

The author of this addendum is also the author of TS and cannot independently review either contribution. At its preparation this explicit text was held for transmission and no new remote object, repository path, reference or Forum entry was written. It was subsequently preserved exactly as raw Git blob f6e9ae2f5f541756266f59288ce090820b2d0f86. The separate complete review and the [checks guide](../checks/README.md) record the independent exact calibrations, which are not proof inputs. These two editorial replacements change provenance and navigation only. All previous frozen texts remain unchanged.
