# A uniform two-sided gap for the actual SQ plane-projection residual

Adopted in batch 92 after the [complete independent nonauthor review](review-uniform-sq-plane-projection-gap.md). The uniform covariance residual theorem needs no defect-collapse hypothesis; only its occupation-atom interpretation is conditional. [Frozen history and sources](../input/plane-families-source-audit.md).

Unit Ising 3.3.3. Authors: coordinating root and retained_profile_continuation. Root proposed the uniform spectral-annulus / directional-comparison / product-box framework and, before freezing, the direct least-squares restriction to that box. The continuation author checked the source constants, reconstructed the proof, supplied an explicit two-interval variance bound, and simplified the high-frequency estimate using the exact Gaussian normalization and the recovered-side bound using \(K\le I\). This is author-side research, not another independent review of PFI or the base spectral theorem.

For every continuum covariance kernel obtained by NKO from the original prescribed SQ radii, the residual \(p_0\) defined in PFI is bounded away from both zero and one by constants common to the entire family. No fourth-defect collapse is needed for this covariance statement. If a branch additionally has \(\delta_R\to0\), NKO identifies the same \(p_0\) with the zero-measure atom of its limiting natural-plane occupation law. This is not the hard-boundary information difference studied in RFG, and does not supply a non-Gaussian lower bound.

The new claim strengthens PFI's kernel-dependent strict inequalities. PFI explicitly did not assert a uniform gap. The older base spectral argument already gives the universal local comparison used here; it is credited and its constants are checked, rather than reconstructed from a generic Harnack label.

## 1. Precise common family and conclusion

Let \(\mathfrak K\) consist of the kernels extracted by NKO from any subsequence of its prescribed SQ radii. Keep the original critical free nearest-neighbor state and Gaussian normalization. NKO, CT and PFI supply one common \(C<\infty\) such that each \(\kappa\in\mathfrak K\) is nonnegative, even, locally integrable, continuous off zero, has no contact term, and
\[
 \kappa(x)\le C|x|^{-3/2}\quad(0<|x|\le1),\qquad
 \kappa(x)\le C|x|^{-1}\quad(|x|\ge1),\qquad
 b=\kappa*w,\quad b(0)=1,\quad w\le b\le1,
 \quad w(x)=e^{-|x|^2/2}.
 \tag{UPF1}
\]
The common constants descend from the original fixed-model SQ packet and the all-real CT far bound; they do not depend on the subsequently extracted kernel. The original coordinate and diagonal mirror positivities pass to every such kernel as checked in PFI.

Use PFI's exact Bochner convention and its plane densities:
\[
 \begin{gathered}
 \kappa(x)=\int e^{ik\cdot x}F(k)\,dk,\qquad
 F\ge0,\quad F\text{ continuous on }\mathbb R^3\setminus\{0\},\\
 m(p)=\int_{\mathbb R}F(q,p)\,dq,\quad
 W(q,p)=(2\pi)^{3/2}e^{-(q^2+|p|^2)/2},\\
 \ell(p)=\int W(q,p)F(q,p)\,dq,\qquad
 e(p)=\int W(q,p)^2F(q,p)\,dq,\qquad
 v=\int e(p)\,dp=\int wb .
 \end{gathered}
 \tag{UPF2}
\]
The density is the actual full spectral density supplied by the base arbitrary-tangent theorem; the fiber \(m\) is locally integrable and finite almost everywhere by PFI7–8. The quotient below is zero on the null fibers:
\[
 p_0(\kappa)=\frac1v\int
        \left(e(p)-\frac{\ell(p)^2}{m(p)}\right)dp
      =1-\|K^{-1/2}h\|_2^2.
 \tag{UPF3}
\]
Here \(K,h\) are precisely NKO/PFI's Gaussian-weighted plane covariance and original bulk-source vector. We prove a number \(\epsilon_*>0\), depending only on the common constants in UPF1 and the fixed Gaussian, such that
\[
 \epsilon_*\le p_0(\kappa)\le1-\epsilon_*
 \qquad\text{for every }\kappa\in\mathfrak K.
 \tag{UPF4}
\]
This neither chooses a unique \(\kappa\) nor changes the SQ selector.

## 2. Uniformly positive Gaussian variance in a fixed spectral annulus

From \(w\le b\le1\),
\[
 v_-\ :=\pi^{3/2}\le v\le (2\pi)^{3/2}=:\ v_+.
 \tag{UPF5}
\]
For \(0<r\le1\), Gaussian testing and UPF1 give
\[
 \begin{split}
 \int e^{-|k|^2/(2r^2)}F(k)\,dk
 &=\frac{r^3}{(2\pi)^{3/2}}
      \int e^{-r^2|x|^2/2}\kappa(x)\,dx\\
 &\le C_1(r^3+r)\le2C_1r,\qquad
 \int_{|k|\le r}F(k)\,dk\le C_2r .
 \end{split}
 \tag{UPF6}
\]
The integral over \(|x|\le1\) is uniformly finite by the inner exponent \(3/2<3\); the outer radial integral is bounded by a constant times \(r^{-2}\). Every constant here is uniform over \(\mathfrak K\).

The normalization at zero pays the high-frequency estimate directly:
\[
 \int e^{-|k|^2/2}F(k)\,dk=(2\pi)^{-3/2},\qquad
 \int_{|k|\ge L}W(k)^2F(k)\,dk
       \le(2\pi)^{3/2}e^{-L^2/2}.
 \tag{UPF7}
\]
Indeed \(b(0)=\int w\kappa=1\); the Fourier transform of \(w\) gives the first equality. On \(|k|\ge L\), split \(e^{-|k|^2}\) into two equal Gaussian factors and bound one by \(e^{-L^2/2}\). No unweighted high-frequency integrability is claimed.

Choose fixed \(0<r_*<1<L_*\) so that the contributions in UPF6, multiplied by \(\sup W^2=(2\pi)^3\), and UPF7 are each at most \(v_-/4\). Then for every kernel
\[
 \int_{r_*\le|k|\le L_*}W(k)^2F(k)\,dk\ge v_-/2,\qquad
 \int_{r_*\le|k|\le L_*}F(k)\,dk\ge
             \frac{v_-}{2(2\pi)^3}=:\eta_* >0 .
 \tag{UPF8}
\]
Since the annulus has volume at most \(|B(0,L_*)|\), there is a point \(k_0\) in it with
\(F(k_0)\ge \eta_*/(2|B(0,L_*)|)=:f_*>0\).
The harmless factor two avoids any issue of attaining the essential supremum. Continuity off zero identifies the selected density value.

## 3. A uniformly positive ordinary product box

The base arbitrary-tangent-covariance proof, equation (18), gives universal numbers \(c_0>0\) and \(M_0<\infty\) such that for \(k_0\ne0\), \(R=|k_0|\), every Borel \(A\subset B(k_0,c_0R)\), and \(|h|<c_0R\),
\[
 M_0^{-1}\int_A F(k)\,dk
 \le\int_{A+h}F(k)\,dk
 \le M_0\int_A F(k)\,dk .
 \tag{UPF9}
\]
Shrink \(c_0\) if necessary to be below \(1/10\). These constants do not depend on the kernel's amplitude or source. To check this exact uniformity, the inherited positive normal-resolvent representation has density \(E/[\pi(q^2+E^2)]\). When both normal momenta are between fixed positive multiples of \(R\), its translation ratio
\((q^2+E^2)/((q+h)^2+E^2)\)
is bounded above and below independently of \(E\) and of its mixing measure. At \(k_0\), choose its largest Cartesian component and the two diagonal normals adding the remaining components in absolute value. Their determinant has magnitude \(1/2\), their inverse basis norm is universally bounded, and their three normal components are at least \(R/\sqrt6\). Three sufficiently small normal translations give UPF9 with universal \(c_0,M_0\). This argument remains valid for the sigma-finite normal measure in the base theorem; positivity, not its total mass, pays the comparison.

Apply UPF9 to shrinking balls about \(k_0\) and use continuity of \(F\). For every \(|h|<c_0|k_0|\),
\[
 F(k_0+h)\ge M_0^{-1}F(k_0)\ge M_0^{-1}f_* .
 \tag{UPF10}
\]
There is no need to connect two arbitrary points of the whole annulus.

Set \(r_0=c_0r_*/4\), and \(d=r_0/4\). Write \(k_0=(q_0,p_0^{\rm ctr})\) in the fixed original plane's normal/tangential coordinates. The product box
\[
 I=(q_0-d,q_0+d),\qquad
 U=p_0^{\rm ctr}+(-d,d)^2,\qquad
 F(q,p)\ge f_*/M_0=:c_*
       \quad((q,p)\in I\times U)
 \tag{UPF11}
\]
lies within the positive ball in UPF10. Its dimensions and lower bound are uniform. Its center may depend on \(\kappa\); \(|k_0|\le L_*\) is the common bound. All later constants remain independent of that center. The notation \(p_0^{\rm ctr}\) is a box center, distinct from the scalar residual \(p_0(\kappa)\).

## 4. Direct least-squares restriction to the positive box

For almost every \(p\in U\), \(m(p)\) is finite and positive by PFI and UPF11. The exact fiber formula therefore gives
\[
 \begin{split}
 e(p)-\frac{\ell(p)^2}{m(p)}
 &=\inf_{z\in\mathbb C}\int_{\mathbb R}
                  F(q,p)|W(q,p)-z|^2\,dq\\
 &\ge c_*\inf_{z\in\mathbb C}\int_I|W(q,p)-z|^2\,dq .
 \end{split}
 \tag{UPF12}
\]
The minimizer in the first line is \(\ell/m\); the second line follows first for every \(z\), then by taking the infimum. This is a positive restriction under the exact covariance, with no source-law change. It avoids any uniform upper bound on the full plane fiber \(m\).

Choose the sign \(s=1\) when \(q_0\ge0\), and \(s=-1\) otherwise, and let
\[
 I_1=q_0+s[d/8,d/4],\qquad
 I_2=q_0+s[3d/4,7d/8].
 \tag{UPF13}
\]
Intervals with negative orientation denote the corresponding sets. Both have length \(d/8\) and lie inside \(I\). For all \(q\in I_1\), \(q'\in I_2\),
\[
 |q'|^2-|q|^2\ge d^2/2,\qquad
 |W(q,p)-W(q',p)|\ge\omega_*>0\quad(p\in U),
 \tag{UPF14}
\]
where, for example, one may take
\[
 \omega_*=(2\pi)^{3/2}
 e^{-(L_*+\sqrt2d)^2/2}\,
 e^{-(L_*+d)^2/2}\,(e^{d^2/4}-1).
\]
Indeed both intervals move away from zero on the sign of \(q_0\). Their closest squared separation is
\((|q_0|+3d/4)^2-(|q_0|+d/4)^2
=|q_0|d+d^2/2\).
The displayed Gaussian bound then follows by factoring the smaller exponential. No choice of \(\kappa\) can make \(\omega_*\) vanish.

For each fixed \(p\), the elementary unweighted variance identity is
\[
 \inf_{z\in\mathbb C}\int_I|W(q,p)-z|^2\,dq
 =\frac1{2|I|}\iint_{I\times I}
       [W(q,p)-W(q',p)]^2\,dq\,dq'.
 \tag{UPF15}
\]
The minimizer is the real interval mean. Restricting the double integral to both \(I_1\times I_2\) and its reverse, and using \(|I|=2d\), proves
\[
 e(p)-\frac{\ell(p)^2}{m(p)}
 \ge\frac{c_*(d/8)^2\omega_*^2}{2d}
 \qquad\text{for almost every }p\in U .
 \tag{UPF16}
\]

## 5. Lower and upper uniform bounds

Integrating UPF16 and dividing by \(v\le v_+\) gives the common bound
\[
 p_0(\kappa)\ge
 \frac{|U|c_*(d/8)^2\omega_*^2}{2d\,v_+}
 =:\epsilon_{\rm loss}>0 .
 \tag{UPF17}
\]
No pointwise upper bound on all of \(m\), no inverse-covariance continuity, and no uniform lower bound for \(F\) on the entire spectral annulus are used. Only the positive box, its uniformly bounded center, and the original Gaussian enter.

The opposite bound is simpler. Write \(a(x)=w(0,x)=e^{-|x|^2/2}\) on \(\mathbb R^2\). The Schur norm of the unnormalized Gaussian plane covariance \(T=\sqrt a\,\kappa_P\,\sqrt a\) is bounded by one common \(\Theta<\infty\): near the plane diagonal integrate \(C|x-y|^{-3/2}\), and away from it use \(\kappa_P\le C\) and the integrable Gaussian square root. Thus \(\theta=\|T\|\le\Theta\). Since \(K=T/\theta\le I\), and \(h=\sqrt a\,b_P/\sqrt{\theta v}\),
\[
 1-p_0=\|K^{-1/2}h\|_2^2
 \ge\|h\|_2^2
 \ge\frac{\int_{\mathbb R^2}a(x)^3\,dx}{\Theta v_+}
 =\frac{2\pi}{3\Theta v_+}
 =:\epsilon_{\rm rec}>0 .
 \tag{UPF18}
\]
Here \(b_P\ge a\) is the unchanged original Gaussian potential lower bound. The inverse-square-root source is well-defined by NKO/PFI, and \(K\le I\) compares its spectral form to the ordinary norm without assuming a bounded inverse.

Taking \(\epsilon_*=\min(\epsilon_{\rm loss},\epsilon_{\rm rec},1/4)\) proves UPF4. The constants are effective in terms of the inherited uniform envelope and universal directional-comparison constants, but no useful numerical value is claimed.

## 6. Limits, deduplication and status

The entire proof concerns the already extracted continuum kernels and their deterministic covariance/source forms. It applies uniformly to every kernel in the original SQ family, with no defect-collapse premise. For a hypothetical same-SQ branch on which \(\delta_R\to0\), NKO's existing law identification gives
\(\epsilon_*\le P(\mu_\kappa=0)\le1-\epsilon_*\)
for each such limiting plane measure. This statement takes the scale limit first. It supplies no convergence of prelimit optimal hard-plane energies, no interchange with infinite observation strength, and no uniform rate for that interchange.

PFI's \(p_0\) is the unrecovered fraction of the full Gaussian bulk source under the continuum linear plane trace. It is distinct from the additional information in the original microscopic hard plane, and from RFG's reflection-minus-trace gap. A uniformly positive residual is therefore not a contradiction to a defect-zero branch, a native positive-information floor, or a solution of the non-Gaussian conformal-limit problem.

The source comparison was fixed at main 0252b61278705c7dd01a395a3ec6df3e71d01f42, whose full recursive tree had 5,616 entries and was not truncated. PFI and its complete review were fully read in the preceding RFG task, and explicitly restrict their strict gap to kernel-dependent constants. For this proof the base arbitrary-tangent-covariance.md (603 LF) and spectral-density-regularity.md (325 LF) were fully read. The latter's stronger global single-power hypothesis is not imposed; only its directional comparison mechanism, expressly retained in ATC14–18 under the weaker hypotheses, is used. NKO's 373 LF and its exact source bounds were fully read previously in this continuation. The fresh 3.3.4 batch20 decision note was completely read solely for bounded deduplication; its recovery/transport directions are not premises. No exhaustive literature or repository-wide novelty claim is made.

Root supplied the new proof framework before this author-side reconstruction. The source roles, exact byte identities and freeze are recorded in the companion short metadata object. This new manuscript requires a complete nonauthor review. No prior author or reviewer role is counted again. All verification is analytical; no shell, received helper, enumeration, simulation or numerical spectral program was used. Only new orphan blobs are authorized, and all prior freezes remain unchanged.
