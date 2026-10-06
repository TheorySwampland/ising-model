# Independent review of the complete selected-surplus local comparison

Research date: 2026-10-06 UTC. Reviewer: amplitude branch, Ising unit 3.3.2, batch 14.

**Mathematical verdict: PASS for ML1–ML43, with the recorded display correction and conditioning qualification.** The actual surplus-selected law has the stated one-sided local domination. Its two current colors are not treated as independent before the surplus weight is bounded. The complete normalizer remains \(W_f=MD\). The new native-flow restriction cancels that mass exactly and has the enlarged radius range stated in ML40–ML43.

The root manuscript supplied as batch14-root-marked-local-comparison.md was first read completely at 20,350 bytes, SHA-256 2e63511124497f6d60fdfb2319b2a8adbe75827c4637babfae487b89b3960c46, Git blob 275651627e7bdce90045a67dce692a9c7136df60. This review identified the missing addition sign in ML29. The author restored that sign and supplied the complete ML40–ML43 extension, which was read and independently reconstructed at 23,240 bytes, SHA-256 f01792df203487b62e4078004e935bca1e4a82534b035e0c0f5b54d503c25835, Git blob 490a3ac6a05c9295642a87000c74ec23fb27c7f7.

The complete final manuscript was then reread after the conditioning qualification, source-provenance completion and correction log were added. Its accepted fingerprint is:

| Quantity | Accepted value |
| --- | --- |
| Bytes | 23,870 |
| SHA-256 | c5e167eac6d5cfc1e9c774eef749e18ae834041f5a0e657585dede49d8663f96 |
| Git blob | ebc87fe90cb5138ab45c9da8ae18ecc71472cfb9 |

The review below covers all sections of that final file, including all forty-three mathematical displays. The final conditioned-entropy sentence explicitly requires \(\delta_{N,z;d_N}\to0\) and retains the general \(\log(K/p)\) cost otherwise.

## 1. The probability being compared

All native claims concern the prescribed critical, zero-field, infinite-volume free nearest-neighbor Ising state on \(\mathbb Z^3\), with real observation widths \(N\). For
\[
f_N=V_N^{-1/2}w_N,\qquad
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
B_N=-\kappa_4(f_N\cdot\sigma)>0,
\]
the source has variance one. For a general positive source, the exact total surplus is
\[
D_f(z)=z^2v_f-zM_f'(z)/M_f(z),\qquad
W_f(z)=M_f(z)D_f(z).
\]
The variance factor \(v_f\) is retained for the wider Gaussian source later.

An even ordered list \(P=(p_1,\ldots,p_m)\) and two currents with boundaries \(\varnothing,A(P)\) have their ordinary weight multiplied by \(c_I-2\), and counting measure is used over the selected index \(I\). The total denominator is \(W_f(z)\). Every marked component has even occurrence count, including coincident labels; \(c_I-2\ge0\). The complete probability is supported on even \(m\ge4\). It is distinct from both the original even Taylor law and the odd law rooted at a prescribed external site.

The equality \(W_f=MD_f\), all source normalizers, and this selected-index convention were reconstructed from the full retained even-surplus, complete-center and complete-cloud proofs. Expanding the scalar expression at variance one gives the quartic coefficient
\[
\frac12-\frac{E(f_N\cdot\sigma)^4}{6}=\frac{B_N}{6}.
\]
Every complete surplus coefficient is nonnegative. Thus
\[
W_{f_N}(z)\ge z^4B_N/6
\]
holds for every positive \(z\), without treating a signed Taylor remainder as positive. This is ML3.

The local projection retains \(u=p_I\) and both full internal current count records in \(u+\Lambda_R\). The reference
\[
\Pi_{N,R}^{(c)}(du,dn_{\rm v},dn_{\rm s})
=\nu_N^{(c)}(u)\,\omega_{u,R}(dn_{\rm v})\,\pi_{u,R}(dn_{\rm s})
\]
is an explicitly chosen product. It has a Gaussian selected-location factor, a vacuum local current, and the root-current IIC local law. This definition makes no claim of independence under the original measure.

## 2. The source-density input and the coefficientwise derivative

The complete source-density manuscript was read in full at its corrected final SHA-256 c6f15e69ce5b1f6c8fc27b29f92fce7526007f81877889f415c3a912cbb8aa00. Its finite-cube and defect inputs were independently reconstructed in the companion review.

For fixed \(u,R\), the deleted-bond graph \(H\) retains crossing edges and deletes exactly \(E(u+\Lambda_R)\). Its boundary response is normalized by the bulk \(G(u,p)\). For odd \(U\subset T\) on the inner cube boundary,
\[
\lambda_H(U)\ge c_0R^{-1}\kappa_R^{(|U|+1)/2},
\qquad
\lambda_H(T)\ge g^H_{T\setminus U}\lambda_H(U),
\]
where \(\kappa_R=t^{18}/[6^{16}(4R+5)^{32}]\). The local IIC mass is
\[
\pi(T)=Z^W_{\{u\}\triangle T}a_W\lambda_H(T).
\]
The raw internal partition and finite-defect factor \(a_W\) are part of this formula. The reference conditional internal kernel is \(\mu^W_{\{u\}\triangle T}\); its parity recovers \(T\).

For a nonnegative source \(h\) outside the window, the source proof gives the coefficientwise inequality
\[
\mathcal H_{T,h}(\tau)
\le_{\rm coeff} e^{\tau^2v_h^H/2}
\sum_{\substack{U\subset T\\j=|U|\ {\rm odd}}}
\tau^j\prod_{v\in U}\ell_h^H(v)\,g^H_{T\setminus U}.
\tag{RM1}
\]
It is coefficientwise because at each odd order \(r=j+2q\) its proof counts exactly \(r!/(2^q q!)\) partial pairings of occurrence indices, leaving the residual boundary moment unexpanded. Repeated physical sites are included in the one-mark pairing recurrence.

Every power in RM1 is odd and at least one. The operator \(\tau\partial_\tau-1\) multiplies its coefficient by \(r-1\ge0\), so it preserves that coefficient ordering and kills the complete linear sector. Applying it to each term of the right side gives the exact factor
\[
(j-1)+\tau^2v_h^H.
\]
This proves ML18. It would not follow from differentiating only a pointwise inequality, and the manuscript correctly uses the stronger coefficientwise fact.

## 3. Discarding the nonlocal surplus before factorization

Fix a selected location \(u\) and let \(r=m-1\) be the odd number of other occurrences. Relabeling the selected index in the complete symmetric sum supplies
\[
\frac{m}{m!}=\frac1{r!}.
\]
This relabeling includes the location-dependent observation window and its far event. It does not choose a new uniform label under the selected-surplus probability.

The deterministic inequality
\[
0\le c_I-2\le r-1
\]
holds on each full current record. Only after this upper bound is applied does the remaining weight stop depending on the currents. The vacuum current can then be integrated independently, and the source-current restriction can be factorized through the defect graph. This supplies a dominating measure, not the conditional internal law of the original surplus measure.

With \(h=g\mathbf1_{(u+\Lambda_d)^c}\), the boundary mass of this majorant is precisely
\[
\frac{\tau g(u)}{W_{f_N}(z)}
Z^W_{\{u\}\triangle T}a_W
(\tau\partial_\tau-1)\mathcal H_{T,h}(\tau).
\tag{RM2}
\]
The choice \(g=f_N,\tau=z\) gives the unweighted numerator. The weighted choice is
\[
g=V_N^{-1/2}w_{\sqrt2N},\qquad \tau=e^\theta z.
\]
Multiplying every original source coefficient by
\(e^{\theta+|p_i|^2/(4N^2)}\) produces exactly this latter pair. The original denominator remains \(W_{f_N}(z)\). No re-normalization of the wider source is made.

Set \(F_g=\sum_xg(x)\). The Gaussian reference mark distribution is exactly \(g(u)/F_g\): its width is \(N\) or \(\sqrt2N\) in the two cases. Dividing RM2 by this mark factor, the vacuum marginal, and the IIC boundary mass gives
\[
\frac{\tau F_g}{W_{f_N}(z)\lambda_H(T)}
(\tau\partial_\tau-1)\mathcal H_{T,h}(\tau).
\tag{RM3}
\]
The factors \(g(u)\), \(Z^W_{\{u\}\triangle T}\), and \(a_W\) have canceled in a specified quotient. Neither \(W_f\) nor a far-event mass was dropped. This also explains why the resulting bound can be uniform over all \(u\), with no macroscopic-root lower bound for \(\ell_N(u)\).

The original internal source-color kernel may be modified by its surplus weight. That fact does not obstruct RM2–RM3: the weight was bounded pointwise before any product or conditional-kernel assertion was used.

## 4. Direct reconstruction of the density constant

Write \(L_g=\sup_x(Gg)_x\), \(s=|T|\le s_R=24R^2+2\), and
\(x=\tau L_g\kappa_R^{-1/2}\). Domain monotonicity gives
\(v_h^H\le v_g\) and \(\ell_h^H\le L_g\). For each boundary subset, first cancel the positive residual moment using the product bound for \(\lambda_H(T)\), then use the lower bound for \(\lambda_H(U)\). The numerator of RM3 is at most
\[
CRe^{\tau^2v_g/2}\kappa_R^{-1/2}
\sum_{\substack{1\le j\le s\\j\ {\rm odd}}}
\binom sjx^j[(j-1)+\tau^2v_g].
\]
The two elementary sums satisfy
\[
\sum_{j\ {\rm odd}}\binom sjx^j\le sx e^{sx},
\qquad
\sum_{j\ {\rm odd}}(j-1)\binom sjx^j
\le s^3x^3e^{sx}.
\]
For the second, the sum begins at \(j=3\); bound \(j-1\) by
\(j(j-1)(j-2)\), sum the third derivative of \((1+x)^s\), and bound it by \(s^3e^{sx}\). When \(s<3\), that sum is zero.

Substitution into RM3 gives exactly ML25:
\[
\frac{C\tau^4F_gL_g}{W_{f_N}(z)}
R s_R\kappa_R^{-1}
\left[v_g+s_R^2L_g^2\kappa_R^{-1}\right]
\exp\!\left(\tau^2v_g/2+\tau L_gs_R\kappa_R^{-1/2}\right).
\tag{RM4}
\]
The two terms before factorization are
\(\tau^4F_gR s_R^3L_g^3\kappa_R^{-2}/W_f\) and
\(\tau^4F_gR s_RL_gv_g\kappa_R^{-1}/W_f\).
This checks every power and shows directly why no \(z^{-2}\) loss occurs as \(z\downarrow0\). The vanished two-label sector is essential.

For both Gaussian choices,
\[
F_gL_g\le C,\qquad
L_g^2\le C\chi_N/N^3,\qquad v_g\le C.
\]
Indeed \(F_g\le CV_N^{-1/2}N^3\),
\(L_g\le CV_N^{-1/2}\chi_N\), and
\(V_N\asymp N^3\chi_N\); the fixed wider-source variance ratio is bounded. These estimates were read in the native Gaussian source proofs.

The remaining powers are
\[
R s_R\kappa_R^{-1}=O(R^{35}),\qquad
s_R^2\kappa_R^{-1}=O(R^{36}),\qquad
s_R\kappa_R^{-1/2}=O(R^{18}).
\]
Using \(W_f(z)\ge z^4B_N/6\), and
\(\tau^4/z^4=1\) or \(e^{4\theta}\), proves ML10–ML11. Since
\(\chi_N\le CN^2\), both the extra bracket and exponential are bounded at
\(R\le bN^{1/36}\), proving ML12.

The final \(B_N^{-1}\) factor is real and remains in this normalized local comparison. There is no uniform lower density or TV mixing conclusion for the surplus law.

## 5. The selected-index deletion input

The complete radial separation manuscript was read in full, including CS1–CS38 and all finite/source-limit arguments. For the local comparison and its interaction consequences, the decisive selected-index calculation is shorter than the all-pair theorem.

Let \(P=(x,y,B)\), with the selected index at \(x\), and define
\[
K_{m,1}=g_P E(c_1-2).
\]
Ordinary indexed pair switching gives
\[
K_{m,1}
=G_{xy}g_B+
\sum_{a\in B}G_{xp_a}g_{(y,B\setminus\{a\})}-g_{(x,y,B)}.
\]
GKS cancels the first and final terms with the correct inequality direction. Pair the distinguished \(y\) in each remaining moment. Thus
\[
K_{m,1}
\le\sum_{\substack{a,b\in B\\a\ne b}}
G_{xp_a}G_{yp_b}g_{B\setminus\{a,b\}}.
\tag{RM5}
\]
All selections concern indices, so repeated physical sites cause no change. The two-label sector gives zero.

For \(L_b^I=\sum_{j\ne I}b(p_I,p_j)\), select the ordered pair \((I,j)\) before summing. Its factorial is \(m(m-1)/m!=1/(m-2)!\). The two selected remaining indices in RM5 then give a further \(z^2\ell_x\ell_yM_f(z)\). Including the outside pair weights gives
\[
W_f(z)E_{\mathcal R_{f,z}}L_b^I
\le z^4M_f(z)C_b(f),
\qquad
C_b(f)=\sum_{x,y}b(x,y)f_xf_y(Gf)_x(Gf)_y.
\tag{RM6}
\]
This proves ML35 and the selected bad-event input. The proof uses no symmetry requirement on \(b\); a nonnegative ordered kernel is enough. The actual selected index is retained throughout.

After the wider-source substitution, the left weighted numerator is still divided by the original \(W_{f_N}(z)\). The indicator kernel for distance at most \(d\) satisfies
\[
C_b(g)\le C(1+d)^3/N^3,
\]
since \(\mu_g(x)=g(x)(Gg)_x\) has supremum \(CN^{-3}\) and total mass \(v_g\le C\). RM6, the scalar Gaussian MGF upper bound, and the positive quartic lower bound for \(W_f\) give ML27, including its exponential order/cloud weight. There is no \(\chi_d/\chi_N\) term for a pair that contains the actual selected index.

## 6. Repair, entropy, and the singular original law

Let \(\delta=P(\mathsf F_{I,d}^{\,c})\), \(p=1-\delta\), and
\(L=dq^{\rm far}/d\Pi\). The correct repaired probability is the sum
\[
\widetilde q=q^{\rm far}+\delta\Pi.
\]
The initial ML29 lacked that plus sign; all subsequent calculations required and used this sum. With the sign restored,
\(\operatorname{TV}(q,\widetilde q)\le\delta\) and
\(q(E)\le K\Pi(E)+\delta\).

Since \(0\le L\le K\) and \(E_\Pi L=p\),
\[
\frac{d\widetilde q}{d\Pi}-1=L-p,\qquad
\chi^2(\widetilde q\Vert\Pi)=\operatorname{Var}_\Pi L
\le p(K-p).
\]
The two centered parts have equal mean, namely the TV distance. Bounding their squares by \(K-p\) and \(p\) proves the sharp elementary factor
\[
\chi^2(\widetilde q\Vert\Pi)
\le K\operatorname{TV}(\widetilde q,\Pi).
\]
Also \(d\widetilde q/d\Pi\le K+1\), so its entropy is at most
\(\log(K+1)\). No TV decay follows from these bounded-density identities alone.

The retained actual-model Binder bound
\[
N^{3/4}\log(2+N)B_N\to\infty
\]
implies \(B_N^{-1}\le N^{3/4}\log(2+N)\) eventually. Therefore the weighted bad probability is logarithmically integrable for \(d=N^\alpha\), \(\alpha<3/4\). At
\(d=N^{3/4}/\log(2+N)^\gamma\), its dominant upper bound is
\(\log(2+N)^{1-3\gamma}\), integrable in \(dN/N\) when \(\gamma>2/3\). These are probability/normalized-law statements.

The same Binder estimate and \(R\le bN^{1/36}\) give ML33:
\[
D(\widetilde q\Vert\Pi)
\le35\log R+\frac34\log N+\log\log(2+N)+C.
\]
At the largest displayed power radius, \(35/36+3/4=31/18\), as stated.

For conditioning, the exact density is \(L/p\) and the entropy bound is
\(\log(K/p)\). The same leading ML33 bound therefore requires a choice of \(d_N\) for which \(\delta_{N,z;d_N}\to0\) uniformly, such as the preceding selected-isolation ranges. It is not valid uniformly for unrestricted \(d\ge R\) merely from the repaired-law entropy inequality. This review requested that qualification explicitly, and the accepted manuscript now states it.

The original unrestricted law has the stated singular part. For \(m=4\) with all labels at one \(u\), both currents are sourceless, but each of the four selected-index weights equals two. The total coefficient is \(4\cdot2/4!=1/3\), giving exactly
\[
\frac{z^4f_N(u)^4}{3W_{f_N}(z)}.
\]
The source-color root parity is then even on all six observed incident edges; the reference root IIC parity is odd. This proves singularity at fixed \(N,z>0\). It does not claim a positive limiting singular mass.

## 7. Full selected-mark inverse-distance interactions

For \(b_p(x,y)=(1+\|x-y\|_\infty)^{-p}\), \(p>0\), the measure \(\mu_g=g(Gg)\) above obeys \(\|\mu_g\|_\infty\le CN^{-3}\) and total mass at most \(C\). For each \(x\), split the \(y\)-sum at distance \(N\). The inner contribution is bounded by
\[
CN^{-3}\sum_{0\le r\le N}(1+r)^{2-p},
\]
and the outer contribution by \(CN^{-p}\). Summing against \(\mu_g(x)\) proves exactly
\[
C_{b_p}(g)\le C_p
\begin{cases}
N^{-p},&0<p<3,\\
N^{-3}\log(2+N),&p=3,\\
N^{-3},&p>3.
\end{cases}
\tag{RM7}
\]
The \(r=0\) term includes repeated occurrences.

Use RM6 with the wider source and the original normalization. The MGF is bounded because the wider variance is bounded, while the denominator has its positive quartic lower bound. This gives ML38 with precisely one \(B_N^{-1}\). Its logarithmic integral is finite for every \(p>3/4\). In particular \(p=1\) has upper bound
\(CN^{-1/4}\log(2+N)\), and the native infrared inequality transfers the same bound to the pair covariance \(G(p_I-p_j)\).

This is an estimate on source positions under the selected-surplus law. It does not factor physical current paths or their connectedness probabilities.

## 8. Exact cancellation in the native radial integrand

The new ML40–ML43 extension is stronger than multiplying a normalized estimate by a convenient Binder bound. The unnormalized selected-index inequality itself gives
\[
W_f(z)E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}L_b^I\right]
\le s^4M_g(s)C_b(g),\qquad s=e^\theta z.
\]
Multiplication by the exact ratio \(D_f(z)/W_f(z)=1/M_f(z)\) yields
\[
D_f(z)E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}L_b^I\right]
\le\frac{s^4M_g(s)}{M_f(z)}C_b(g).
\tag{RM8}
\]
Zero-field spin-flip symmetry gives \(M_f(z)\ge1\); pairing gives
\(M_g(s)\le e^{v_gs^2/2}\), with \(v_g\le C\). Thus RM8 is exactly ML40. It uses neither an upper nor a lower estimate for \(B_N\).

The native scale equation is
\[
\partial_{\log N}\log M_N(z)
=-D_f(z)E_{\mathcal R_{N,z}}a_N,\qquad
a_N=|p_I|^2/N^2-k_N.
\]
The retained Gaussian variance identity gives \(0\le k_N\le3\), and
\[
|a_N|\le Q_N+3\le Ce^{Q_N/4}.
\]
The bad selected-isolation indicator is bounded by the selected close-pair count. Apply RM8 with the distance-\(d\) indicator kernel to obtain
\[
\left|D_f(z)E[a_N;\mathsf F_{I,d}^{\,c}]\right|
\le C_Zz^4(1+d)^3/N^3.
\]
Splitting the expectation, without renormalizing its far part, proves ML41 with the stated sign and error.

Consequently the error is logarithmically integrable whenever
\[
\int^\infty(1+d_N)^3N^{-3}\,\frac{dN}{N}<\infty.
\]
For \(d_N=N^\alpha\), this is \(\alpha<1\). For
\(d_N=N/\log(2+N)^\gamma\), it is \(\gamma>1/3\).
The far law remains a subprobability. In these enlarged ranges, its mass need not tend to one, so dividing it by that mass would be a separate unproved step. No derivative of the moving event is taken.

Finally, combine RM7 with RM8. Each of \(N^{-p}\) for \(p>0\),
\(N^{-3}\log N\), and \(N^{-3}\) is integrable in \(dN/N\). This proves ML43 for every positive \(p\) after multiplication by \(D_f(z)\). The threshold \(p>3/4\) remains the correct sufficient range for the unmultiplied estimate ML38. The two statements have different normalizations and are correctly distinguished.

## 9. Source and limit-order audit

At finite graph and finite support, the coefficientwise pairing and deterministic surplus majorant concern complete nonnegative integer-current sums. Finite-source critical passage is used before changing the physical width or source cardinality. The selected-surplus measure is the already constructed actual law, whose fixed-list marked-component passage is stated in the retained even-surplus proof.

The Gaussian source truncation keeps its original \(V_N^{-1/2}\). The unnormalized positive lists increase under source-support exhaustion; scalar MGFs and moments converge by \(\ell^1\) convergence of the source. The dominating expression RM4 is finite at every fixed \(N,R,z\), supplying the needed integrability. Boundary responses are constructed at fixed \(u,R\), before their escaping-source limit. Translation invariance applies to the infinite critical law, not to a finite box falsely declared translation invariant.

For the weighted selected interaction, the positive change of source operates on the complete numerator. RM6 and the finite Gaussian right side justify its limit; its integrability is not assumed to justify itself. Summation over the selected location is positive and gives the normalized Gaussian reference. No arbitrary-source current mixing theorem, growing-window IIC rate or finite-defect IIC existence theorem is used.

## 10. What has and has not been established

The new marked-local theorem gives a one-sided comparison of the actual far-selected local record with a chosen Gaussian-mark/vacuum/IIC reference, including the full integer counts of both colors. It keeps the inverse Binder cost and the singular excluded part. The flow-weighted selected interaction theorem gives an exact mass cancellation and removes near-selected configurations from the original radial integrand with a summable error at the enlarged scales.

The Gaussian reference mark is not the actual selected-mark marginal. The latter retains the original nonlinear response and is represented in the retained even-surplus proof by
\[
D_f(z)\nu^\star_{N,z}(x)
=z^2f_N(x)(Gf_N)(x)(1-\rho_{N,x}(z)).
\]
There is no conclusion that this measure approaches the Gaussian reference or that its centered radial expectation approaches \(k_N\). A growing polynomial density bound does not prove such a statement.

The surviving signed far contribution still needs a sign, cancellation, or Cauchy estimate. Fixed pure-power normalization, persistence of a non-Gaussian limit, full joint-field uniqueness and the final OS/Möbius conjunction remain unresolved. The analysis here provides new actual-model local and truncation constraints without replacing those original obligations.

## 11. Read scopes and collaboration

The following batch-14 sources were read completely:

- The final complete odd Taylor density manuscript, all D/L/B statements, at SHA-256 c6f15e69ce5b1f6c8fc27b29f92fce7526007f81877889f415c3a912cbb8aa00.
- The complete radial separation manuscript, all CS1–CS38 statements and proofs, at SHA-256 52f35479e684217b5fdd5e2bfe284c6adb93c7c798091df56dd97b8cffb721f3.
- The six pinned peer finite-cube, finite-cube review, radius-density, source-normalized return-flux, local odd-source channel and boundary-parity manuscripts listed in the companion density review. Their exact checkpoint is 9996b6f663059cc14f1e9d1d6adf0dee2839449c.

The complete retained own-unit files read for the selected-surplus law were even-taylor-surplus-radial-flow.md, full-source-gaussian-center.md and full-list-gaussian-tail.md. The complete weighted-radial-moment-growth.md was already read in this branch and its Binder consequence reread for this review. The Gaussian radius-memory and strict susceptibility adoption proofs were also read completely in this batch. The source-multiplicity Gaussian Section 7 and positive-tilt radial Sections 1–3 were targeted complete-section reads, not fresh full-document reads.

Exact source bytes and Git blobs, including the unchanged own-unit snapshot from 838bf2522e1695c77efdb9f81b54dd37334822e6, are retained in the companion marked-local review source record. No fresh complete rereading of every upstream primary paper is claimed.

During development the source and amplitude investigators independently identified the same conditional-independence boundary: the surplus weight must be discarded or otherwise controlled before using an unweighted odd-current internal kernel. Root preserved that boundary in ML20–ML22. This review separately identified the missing ML29 addition sign and requested the explicit conditioning range following ML33. The source investigator suggested the flow-weighted bad-event improvement; root derived the exact \(D/W=1/M\) cancellation, and this reviewer reconstructed it independently from the unnormalized selected-index theorem.

No mathematical checker, finite enumeration, current-count cutoff or numerical scaling experiment was used. Metadata computations only record bytes and source identities. No canonical unit or other-unit source file was changed by this reviewer.
