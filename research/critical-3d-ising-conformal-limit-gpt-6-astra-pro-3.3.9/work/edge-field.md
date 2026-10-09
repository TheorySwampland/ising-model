# A sharp real-pressure transfer for at most five field sites

Unit **Ising 3.3.9**. Batch 08. Author: root (Lacia).
Date: 2026-10-09 UTC. Status: complete draft for independent review.

## Result

The already reviewed finite fourth-Ursell coupling order has a real-field consequence beyond its fourth Taylor coefficient. For an arbitrary finite zero-field pair ferromagnet, adding nonnegative fields at at most five distinct sites changes an existing or prospective edge correlation by at most an explicit quadratic response expression. Integrating the actual edge couplings gives
\[
0\le p_+(\mathbf h)-p_-(\mathbf h)
\le\sum_{\{i,j\}\subset Q}\tanh h_i\,\tanh h_j
                         (G^+_{ij}-G^-_{ij}),
\qquad |Q|\le5,\quad h_i\ge0 .
\tag{EF1}
\]
Here \(p_\pm(\mathbf h)=\log E_\pm e^{\sum_{i\in Q}h_i\sigma_i}\) are actual magnetic log moment generating functions, \(0\le J^-\le J^+\), and \(G^\pm\) are the two zero-field covariances. All zero-field normalizers are included. No independence of the field sites, planarity, forest structure, or separation is assumed.

For a fixed nonnegative source \(M=\sum_{i\in Q}w_i\sigma_i\), put \(V=E_+M^2\), \(v=E_-M^2\). Then
\[
\boxed{\quad
0\le p_+(h w)-p_-(h w)\le \frac{h^2}{2}(V-v),
\qquad h\in\mathbb R,\quad |Q|\le5 .
\quad}
\tag{EF2}
\]
In fact EF1 is uniform over all nonnegative field magnitudes and is at most \(\sum_{i<j}(G^+_{ij}-G^-_{ij})\). This is a relative comparison of the actual real partition functions. It is not a complex zero-order theorem and is not differentiated to assert a magnetization or susceptibility comparison.

The restriction on the number of field sites is mathematical. The first additional unproved coefficient condition appears with six field sites. The original diffuse source \(f(x/N)\) has order \(N^3\) positive sites, so EF1–EF2 do not establish its macroscopic magnetic response or a non-Gaussian amplitude. A finite numerical probe described in the handoff found no immediate counterexample to the unrestricted version, but proves no extension.

## 1. Finite convention and the adopted fourth-order input

Let \(H\) be a finite simple graph with finite couplings \(J_{ab}\ge0\), free boundary, and zero field. A missing edge can be regarded as a zero coupling. For a finite set \(A\) of distinct vertices write
\[
\sigma_A=\prod_{i\in A}\sigma_i,\qquad G_A=E_0\sigma_A,\qquad G_\varnothing=1.
\]
For distinct \(u,v\), put \(\eta_e=\sigma_u\sigma_v\), \(g_e=E_0\eta_e\), and
\[
C_e(A)=\operatorname{Cov}_0(\eta_e,\sigma_A)
      =\partial_{J_e}G_A .
\tag{EF3}
\]
The derivative means adding or increasing this particular pair interaction, with every other coupling held fixed. Repeated labels between \(A\) and \(\{u,v\}\) are permitted; only the sites within \(A\) are distinct. GKS gives \(C_e(A)\ge0\) for every even \(A\), and \(G_A\ge0\). Odd expectations vanish by spin reversal.

The finite fourth-order coupling order is [fourth-order-transfer.md](fourth-order-transfer.md), FT1–FT5, with its [full independent review](../msg/review-fourth-order-transfer.md). Its credited finite source is the Defect unit's signed-energy-product manuscript; that finite proof, including repeated labels, was reconstructed and adopted in batch 07. No general higher-cumulant or first-zero coupling order is assumed here.

For a set \(A=\{i,j,k,l\}\) of four distinct sites, the ordinary fourth cumulant is
\[
U_4(A)=G_A-G_{ij}G_{kl}-G_{ik}G_{jl}-G_{il}G_{jk}.
\]
Differentiating the adopted monotonicity of \(-U_4(A)\) in \(J_e\) gives
\[
\boxed{\quad
C_e(A)\le
\sum_{\{i,j\}\subset A} C_e(\{i,j\})\,G_{A\setminus\{i,j\}} .
\quad}
\tag{EF4}
\]
There are six terms on the right, one for each unordered pair. Each of the three differentiated products contributes two terms. Finite analyticity justifies the derivative, including its right derivative at \(J_e=0\). This argument does not require any sign assertion for a sixth ordinary spin cumulant.

## 2. Exact field expansion

Take a field support \(Q\), with \(h_i\ge0\) for \(i\in Q\), and define
\[
r_i=\tanh h_i,\qquad r_A=\prod_{i\in A}r_i,\qquad
Z_Q^*=\sum_{\substack{A\subset Q\\ |A|\ {\rm even}}}r_A G_A .
\tag{EF5}
\]
The factors \(\prod_i\cosh h_i\) cancel from every expectation ratio, since
\(e^{h_i\sigma_i}=\cosh h_i(1+r_i\sigma_i)\). Thus \(Z_Q^*\ge1\) and
\[
\boxed{\quad
G_e(\mathbf h)-g_e
=\frac{\displaystyle
 \sum_{\substack{A\subset Q\\ |A|\ {\rm even}}}r_A C_e(A)}
 {Z_Q^*}.
\quad}
\tag{EF6}
\]
Here \(C_e(\varnothing)=0\). This is the actual exponential field tilt of the finite Ising law. In particular there is no frozen zero-field FK average substituted for the field law.

Assume now \(|Q|\le5\). The only nonempty even cardinalities in EF6 are two and four. Apply EF4 separately to each four-set and regroup by its chosen pair. The numerator is at most
\[
\begin{split}
&\sum_{\{i,j\}\subset Q}r_i r_j C_e(\{i,j\})
\left[1+
 \sum_{\substack{\{k,l\}\subset Q\setminus\{i,j\}}}
       r_k r_lG_{kl}\right]\\
&\hspace{25mm}
=\sum_{\{i,j\}\subset Q}r_i r_j C_e(\{i,j\})
                         Z_{Q\setminus\{i,j\}}^* .
\end{split}
\tag{EF7}
\]
The equality uses \(|Q\setminus\{i,j\}|\le3\): there is no missing four-set in this smaller partition polynomial. Every term of \(Z_{Q\setminus\{i,j\}}^*\) is also a term of \(Z_Q^*\), with the same nonnegative coefficient. Divide EF7 by EF5 to obtain
\[
\boxed{\quad
0\le G_e(\mathbf h)-g_e
\le \sum_{\{i,j\}\subset Q}
      \tanh h_i\,\tanh h_j\,C_e(\{i,j\}),
\qquad |Q|\le5 .
\quad}
\tag{EF8}
\]
For at most one positive field site the empty pair sum is zero; the even edge correlation indeed does not change under a one-site field in a spin-flip symmetric law. Zeros among the \(h_i\) are permitted without a limiting argument.

For the directional field \(\mathbf h=h w\), \(h\ge0\), use \(\tanh(h w_i)\le h w_i\) and the exact diagonal cancellation
\[
\operatorname{Cov}_0(M^2,\eta_e)
=2\sum_{\{i,j\}\subset Q}w_iw_j C_e(\{i,j\}).
\]
It follows that
\[
0\le G_e(h w)-G_e(0)
\le \frac{h^2}{2}\operatorname{Cov}_0(M^2,\eta_e).
\tag{EF9}
\]
Spin reversal gives the same assertion for negative \(h\).

## 3. Integrating the true pair interactions

Interpolate \(J_e(s)=J_e^-+s(J_e^+-J_e^-)\), \(0\le s\le1\), with the field vector held fixed. Differentiating the normalized log moment generating function gives exactly
\[
\frac{d}{ds}p_s(\mathbf h)
=\sum_e(J_e^+-J_e^-)\,[G_{e,s}(\mathbf h)-G_{e,s}(0)].
\tag{EF10}
\]
At each \(s\), EF8 applies to the actual intermediate finite ferromagnet. The factors \(\tanh h_i\,\tanh h_j\) are independent of \(s\), and
\[
\frac{d}{ds}G_{ij,s}
=\sum_e(J_e^+-J_e^-)\,C_{e,s}(\{i,j\}).
\]
Integration proves EF1. Replacing the hyperbolic tangents by \(h w_i\) gives EF2 because \(V-v=2\sum_{i<j}w_iw_j(G^+_{ij}-G^-_{ij})\).

If the active weights have minimum \(w_{\min}>0\), the two useful uniform bounds are
\[
0\le p_+(h w)-p_-(h w)
\le\frac{V-v}{2}\min\{h^2,w_{\min}^{-2}\}.
\tag{EF11}
\]
The second term follows directly from EF1 and the nonnegativity of every two-point difference. This does not assert a uniform bound when the number of active sites or the weight ratios are allowed to vary outside the displayed hypotheses.

The finite theorem passes to prescribed free-volume limits at any fixed set \(Q\), by ordinary correlation convergence and boundedness of the finite source. In particular it can compare a finite free restriction and the original infinite free state for a source actually supported on at most five sites. The source and fields are fixed during that exhaustion. No growing-source limit is exchanged with it.

## 4. What the variance normalization allows

For a nonzero source under ordered couplings, let
\[
U=M_+/\sqrt V,\qquad Z=M_-/\sqrt V,\qquad
q=v/V,\quad d=1-q,\qquad Y=Z/\sqrt q .
\]
The variance \(v>0\) follows already from the diagonal positive-source contribution. Write \(p_U,p_Z,p_Y\) for their actual real log moment generating functions. EF2 gives
\[
0\le p_U(t)-p_Z(t)\le d t^2/2.
\]
The previously established positive-source bound \(0\le p_Y'(s)\le s\), for \(s\ge0\), gives
\[
0\le p_Y(t)-p_Z(t)
=p_Y(t)-p_Y(\sqrt q\,t)\le d t^2/2 .
\]
Both differences lie in the same interval above \(p_Z\), hence
\[
\boxed{\quad
|p_U(t)-p_Y(t)|\le d t^2/2,\qquad t\in\mathbb R,\quad |Q|\le5 .
\quad}
\tag{EF12}
\]
The zero-loss case follows with equality. Thus the real pressure is stable in any growing interval with \(d\,T(d)^2\to0\), for this small-support source class. This is not a claim of growing-window derivative stability. Differentiating an inequality between pressures would be invalid without further input.

For the original bounded smooth diffuse weights, the number of active sites grows like \(N^3\), so this source-size hypothesis eventually fails. Grouping the spins into five geometric blocks does not repair it: the block magnetizations are not five binary spins with a pair-interaction Hamiltonian. No such block replacement is used.

## 5. The precise next coefficient question

For a larger field support, the same algebra would prove EF8 if, for every relevant even set \(A\),
\[
\boxed{\quad
C_e(A)\le\sum_{\{i,j\}\subset A}
                  C_e(\{i,j\})\,G_{A\setminus\{i,j\}} .
\quad}
\tag{EF13}
\]
This is equality for two sites and is EF4 for four sites. Starting at six sites it is an additional statement. If it held at all even degrees, regrouping the full field polynomial would produce the full \(Z_{Q\setminus\{i,j\}}^*\) on the right of EF7, still bounded by \(Z_Q^*\), and would give EF1 for arbitrary finite positive sources.

The claim here is only that EF13 is a sufficient coefficient condition. It is not identified with a known sign of the sixth cumulant, not derived by differentiating an undifferentiated Wick upper bound, and not inferred from a finite search finding no violation. The fourth-order order provides exactly the two- and four-site levels used above.

An initial finite numerical search over 320 small ferromagnets found no violation of EF9, including cases with more than five positive source sites. The largest tested ratio was about \(0.999988474\). Its source code, seed and scope are preserved in [the handoff](../msg/edge-field.md). Floating-point exploration is not a proof of EF13 or of the unrestricted EF9; no critical coupling, critical exponent or limiting amplitude was computed.

## Verification and continuation

The full task and repository instructions were read at the start of this batch. This proof uses only the already adopted finite fourth-order coupling order, GKS, exact finite field-factor expansion, and fixed-source free-volume exhaustion. The finite algebra above, particularly the six terms in EF4 and the three-site remainder in EF7, requires independent nonauthor review. Old checkers were not rerun.

The useful continuation is to settle the actual six-site coefficient question EF13, by a valid finite correlation argument or an exact counterexample, before extrapolating any sharp real-pressure transfer to a diffuse critical source. The proven small-support theorem supplies no new macroscopic non-Gaussianity, pure-power normalization, full-mesh convergence, OS completion or Möbius covariance.
