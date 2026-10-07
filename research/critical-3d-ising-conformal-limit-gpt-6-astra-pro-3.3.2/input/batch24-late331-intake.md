# Batch 24 intake: contact-count entropy and the typical branching remainder

Unit **Ising 3.3.2**. Read-only intake at immutable main **e539912cf0114839dc64fb69c521e57ed8b36bd0**. The source unit is Ising 3.3.1, whose actual directory has no version suffix. The original non-Gaussian conformal-limit target remains unresolved.

## 1. Exact sources and who read them

All paths in this table are relative to research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/. The copied bytes reproduce the listed remote Git blobs.

| Source | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| contact-count-entropy-reduction.md | 12555 | 8379eadfc3330b215ed8f063ff2614a8b74eef64 | fda163cd35608b1210c6dc3707f2fad60a85316867756c636e55455fcbb4f500 |
| low-branching-support-budget.md | 21351 | 8450dac03f86b39b0cc15fcb72c76109187a8665 | 0400ba6c94e097961e3ebb8eee61d737e16b59c94549b90291429cff7f7683bc |
| induced-path-likelihood-budget.md | 12248 | 67f769c0e42446e0d7588eb2cda35a109cc77cef | af43b5735ddc17dd31dc24946c71ff91ca708e9f82f2e3c48b21c2e0e98847ac |
| review-low-branching-support-budget.md | 15120 | 6906014d0c88afa40a6e1c670bdbaa9ecea71487 | 9836f50ce6953b05f8a0582986c07f3c0c02e5ad45f2571c5af088ce1ec7dbc5 |

The branch investigator completed a full read and reconstruction of C1–C16 and LB1–LB27, read the full IP1–IP16 input and the full branching review, and reported the activity, graph-count, scalar-gap, entropy and limit checks. Root drafted this synthesis from those completed findings and its own direct readings. Root subsequently read the complete C and LB main texts, including all 531 lines of LB, and the final IP scalar-gap/source section, lines 212–289. Root did not newly read the entire IP proof or the full peer review. No primary FSS paper or exact 1024-term certificate was rerun or newly audited in this batch. Their quantitative bound remains an explicitly imported IP input.

The source's stated research date is preserved as source metadata; adoption here is pinned to its actual published bytes. No peer manuscript, index or checker was edited or executed.

## 2. The entropy premise becomes a finite observable

Keep the original selected radius R, fixed plane-patch multiplier L, two opposite bulk sources u,v, plane source p, original ordered sourced-plus-vacuum laws and all normalizers of HE. Let M be the number of vertices of the complete component on that plane patch. Under the plane law M is in a finite set of positive integers; the bulk law may have M=0. Put

\[
q_k=Q_p(M=k),\quad \mu_k=Q_{uv}(M=k),\quad
\ell_{\mathrm{count}}(k)=\mu_k/q_k,\qquad k\ge1.
\]

Zero denominators are handled by the existing support absolute continuity. The bulk positive-contact measure is a submeasure of mass at most one. It is not normalized by its contact probability. The exact conditional identity is

\[
\ell_{\mathrm{count}}(M)
=E_{Q_p}[L_{\mathrm{support}}\mid M].
\tag{E1}
\]

For the convex function \(\phi(s)=s\log_+s\), conditional Jensen gives

\[
H_{\mathrm{count}}=E_q\phi(\ell_{\mathrm{count}})
\le E_{Q_p}\phi(L_{\mathrm{support}})=H_{\mathrm{support}}.
\tag{E2}
\]

The left side is finite at every fixed R,L, even if the right side is infinite. Finiteness at each scale supplies no sublogarithmic bound along increasing scales.

The original Laplace identity depends only on this count. The same cutoff at the square root of \(1+t/(32L)\) therefore gives

\[
E_{Q_{uv}}e^{-ta_RM}
\le C/L+
\frac{2H_{\mathrm{count}}}{\log(1+t/(32L))}
+(1+t/(32L))^{-1/2}.
\tag{E3}
\]

The constant, zero-contact mass and original plane reference law are unchanged. Thus the existing horizon \(T_R=\delta_R^{-1/336}\) and its reflected consequence need only

\[
H_{\mathrm{count}}(R,L)
=o(\log(1/\delta_R))
\quad\text{for each fixed sufficiently large }L.
\tag{E4}
\]

This is the new weaker sufficient input. It remains unproved in the actual critical model.

The strict distinction is visible on the source's finite path example: full-support entropy grows linearly with path length, whereas both laws have M=1 and count entropy is zero. That example is a finite ferromagnet with the actual current laws, not a critical cubic counterexample. In the critical model the singleton reference atom obeys \(q_1\ge c_La_R\), but this does not bound the bulk mass \(\mu_1\) or the full count density.

Root also reconstructed C12. Write \(\Delta_R\) for the source's original reflected Schur residual normalized by V, \(d=\log(1+T_R/(32L))\), and \(z=(1+T_R/(32L))^{-1/2}\). Its exact inequalities yield

\[
H_{\mathrm{count}}\ge
d\,[\Delta_R-C/(2L)-z/2-C_L\delta_R^{1/42}/2]_+.
\tag{E5}
\]

On a branch \(\delta_R\to0\) with positive limiting lower residual, this forces a positive rate proportional to \(\log(1/\delta_R)/336\). It is a necessary entropy lower bound, not a contradiction or an entropy upper bound. The source's separate finite count-law example verifies that the currently available tails, moments, quantiles and translated \(L^2\) modulus do not imply E4 by themselves; that scalar example does not impose every Ising current identity.

## 3. What the low-branching theorem really bounds

For a finite connected complete support S, form its **induced** nearest-neighbor graph. Let \(n=|S|\), \(\ell=n-1\), \(g=|E(S)|-\ell\), and let \(B(S)\) be the number of vertices of induced degree at least three. This B(S) is unrelated to the normalized fourth deficit \(B_N\).

The exact colored-total-current identity retains connected spanning support and its factorial weights. Summing over a contained spanning tree gives

\[
W_S(a,b)\le \tau(S)e^{2\beta_cg}
(\sinh\beta_c\cosh\beta_c)^\ell.
\]

A repeated marked plane root supplies the lower denominator \(\sinh(\beta_c)^{2\ell}\). A full ambient collar has \(4\ell+6-2g\) crossing edges; internal and crossing even-current factors together give the exterior partition bound

\[
Z_{H\setminus S}^2/Z_H^2
\le\cosh(\beta_c)^{-2(5\ell+6-g)}.
\]

The same crossing factor is not counted twice. Root checked these exponents and their use in the original unrenormalized component probability.

The degree sum gives \(g\le2B(S)+1\), while
\(\tau(S)\le\binom{\ell+g}{g}\). Rooting a canonical spanning tree at a positive bulk source and encoding its non-unary offspring positions bounds the number of supports by

\[
CR^3 5^\ell
\sum_{k\le5B(S)+6}\binom{\ell+1}{k}6^k.
\]

This is an upper count over all space: repeated embeddings and extra chords may be overcounted. The embedded vertex set determines the induced graph, so no additional unrestricted chord-placement factor is introduced.

The inherited IP scalar input is \(\beta_c<13/50\) and
\(5(13/50)^{\,2-101/100}(1-(13/50)^2)^4<1\).
The proof of the first bound imports the specified primary infrared normalization and a finite rational certificate. The new LB argument only uses that stated input and continuity of the entropy costs as the allowed branch density tends to zero.

It follows that some fixed \(\varepsilon_*>0\) and \(\Theta<1\) satisfy, for every fixed L and \(1\le q\le101/100\),

\[
E_{Q_p}[L_{uv}^{\,q};\,
B(S)\le\varepsilon_*(|S|-1),\,M>0]
\le C_{q,L}R^{1/2}\Theta^{4R}.
\tag{E6}
\]

These are the source's stated selected radii and opposite macroscopic source profiles. There is no spatial or length cutoff on the finite support family. Cyclic supports are included. The original critical component-finiteness and selected covariance assumptions remain the same as in the source.

## 4. What is removed, and what is typical

Restricting the bulk law to the low-branching and remaining families defines two count subdensities relative to the **same** q. Jensen and

\[
\phi(b)\le\phi(a+b)
\le\phi(a)+\phi(b)+(a+b)\log2
\]

give

\[
H_{\mathrm{rest,count}}\le H_{\mathrm{count}}
\le H_{\mathrm{rest,count}}+H_{\mathrm{low,count}}+\log2,
\qquad H_{\mathrm{low,count}}\to0.
\tag{E7}
\]

Therefore E4 is equivalent, on a vanishing-defect selected branch, to the same rate for the remaining subdensity. The reference count law is not conditioned on the remaining family.

At q=1, E6 is an actual bulk probability bound with positive contact. Add the uniform zero-contact bound C/L. For the low-branching event without any plane-contact restriction, take the selected-radius limsup for each fixed L, then let L grow. That event does not depend on L, so its bulk probability tends to zero. Thus its high induced-branch-density complement has asymptotically full original bulk mass **along the stated selected radii**, without assuming \(\delta_R\to0\). This is a meaningful typical-geometry statement. It does not control E4 for that typical class.

## 5. Why the existing source-mass theorem does not close the remainder

Induced graph degree, occupied current branching, first-current native capacity, and plane-contact count are distinct quantities. A support can contain two large dense blocks joined by a narrow bridge through the queried plane, with only one plane contact while having many induced branching vertices and large weighted source mass. Such a finite connected support can have positive current activity. This shows the absence of a deterministic geometric implication; it makes no assertion that these supports have significant probability in the critical law.

The WC lower-tail bound controls source mass under its actual sourced-plus-vacuum source law. The earlier positive-mixture comparison transfers that bound to the relevant bulk support law on the stated scales. Neither statement controls the likelihood of small contact counts relative to q. Replacing one mass by the other would lose the actual observable that E3 uses.

The source also locates an exact limit of its counting method. For the relaxed five-forward-slot tree majorant, the side-branch series satisfies \(T=z(1+T)^5\) with \(z=t^2(1-t^2)^4\). At the relevant t, its minimal solution is \(T=t^2/(1-t^2)\). Adding unrestricted side branches changes the marked backbone factor to

\[
5z\,t^{-q}(1+T)^4=5t^{\,2-q}.
\]

The critical susceptibility path criterion gives \(t_c\ge1/5\), so this factor is at least one for q=1 and greater than one for q>1. The unrestricted relaxed majorant diverges. This disproves that extension of the counting proof, not an actual lattice-tree entropy estimate. Actual embeddings, contact geometry or exterior interactions could still supply a better bound.

## 6. Adoption and next native estimate

The count pushforward and low-density support estimate are accepted at their stated interfaces and source assumptions. Their complete actual-model limits keep R,L and each finite support fixed during free outer-box exhaustion, use the full collar only once it is present, then sum the nonnegative fixed-law atoms and finally take the selected radius. No volume-uniform collar for boundary-touching supports or unproved interchange over all supports is used.

The next sufficient native estimate is E4 for the typical dense-branching remainder. It is weaker than full-support entropy and more specific than enumerating further isolated shapes. No present argument supplies it, a uniformly positive original fourth deficit, fixed pure-power field normalization or the full non-Gaussian conformal limit.
